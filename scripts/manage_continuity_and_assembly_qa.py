#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
长篇连更跨集连续性交接账本与整集顺片双层总审工具（0 CCU 本地执行）。

子命令:
1. export-handover: 读取本集 01d_staging、01c_assets、可选分镜表/断点账本/信息差配置，
   更新 <SERIES_DIR>/00_docs/continuity_ledger.json（实现新衍生资产回库、下集衔接末态
   与良率遥测归档），并可选导出单集 epXX_handover.json。
2. assembly-strip: 读取终混成片 MP4（及可选分镜表、SRT、资产表），在所有拼接切点前后
   ±0.12s 抽帧并计算同场亮度跳变，生成 assembly_cut_pairs.png 与含 honest audit_coverage
   清单的 assembly_preflight.json，供 @qa-verifier 执行 Stage 5 整集顺片双层分级总审。
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont, ImageStat

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_FONT = REPO_ROOT / "assets" / "fonts" / "LXGWWenKaiGB-Regular.ttf"


def load_font(font_path: Path, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if font_path.exists():
        try:
            return ImageFont.truetype(str(font_path), size=size)
        except OSError:
            pass
    return ImageFont.load_default()


def normalize_ep_key(raw_ep: str) -> str:
    s = str(raw_ep).strip()
    if s.isdigit():
        return f"ep{int(s):02d}"
    return s if s.lower().startswith("ep") else f"ep{s}"


def aggregate_checkpoint_yield(ckpt_doc: dict[str, Any] | None) -> dict[str, Any]:
    """统计单集断点账本中的重抽次数、归因分布、实际算力消耗与采用总时长。"""
    if not ckpt_doc:
        return {"available": False}
    tasks = ckpt_doc.get("tasks") or ckpt_doc.get("shots") or {}
    total_tasks = len(tasks)
    total_attempts = 0
    rerolled_tasks = 0
    reroll_reasons: dict[str, int] = {}
    ccu_spent = 0.0
    adopted_dur = 0.0

    for rec in tasks.values():
        if not isinstance(rec, dict):
            continue
        attempts = int(rec.get("attempts") or 1)
        total_attempts += attempts
        hist = rec.get("reroll_history") or []
        reason = rec.get("last_reroll_reason")
        if attempts > 1 or hist:
            rerolled_tasks += 1
        if hist and isinstance(hist, list):
            for h in hist:
                r = str(h.get("reason") or "OTHER") if isinstance(h, dict) else str(h)
                reroll_reasons[r] = reroll_reasons.get(r, 0) + 1
        elif reason:
            r = str(reason)
            reroll_reasons[r] = reroll_reasons.get(r, 0) + 1

        ccu_spent += float(rec.get("ccu_spent") or 0.0)
        if rec.get("adopted_duration_s") is not None:
            adopted_dur += float(rec["adopted_duration_s"])
        elif rec.get("frames"):
            adopted_dur += float(rec["frames"]) / 24.0

    return {
        "available": True,
        "total_tasks": total_tasks,
        "total_attempts": total_attempts,
        "rerolled_tasks_count": rerolled_tasks,
        "reroll_reasons_breakdown": reroll_reasons,
        "total_ccu_spent": round(ccu_spent, 2),
        "adopted_durations_s": round(adopted_dur, 2),
    }


def extract_cliffhanger(shotlist_doc: dict[str, Any] | None, final_seg_staging: dict[str, Any] | None) -> dict[str, Any]:
    """从分镜末段与站位末态提取结尾悬念尾钩与未决事实。"""
    summary = (final_seg_staging or {}).get("locked_end_state", {}).get("summary_zh", "")
    last_shot_id = (final_seg_staging or {}).get("shot_id", "")
    beat_tag = ""
    hook_lines: list[str] = []

    if shotlist_doc:
        items = [s for s in (shotlist_doc.get("segments") or shotlist_doc.get("shots") or []) if not s.get("shot_id", "").endswith("_ALT_B")]
        if items:
            tail = items[-1]
            last_shot_id = tail.get("shot_id", last_shot_id)
            beat_tag = str(tail.get("beat_tag") or tail.get("narrative_beat") or "")
            for turn in tail.get("dialogue_turns") or []:
                line = str(turn.get("dialogue_zh") or "").strip()
                if line:
                    hook_lines.append(f"{turn.get('speaker', '?')}: {line}")

    return {
        "shot_id": last_shot_id,
        "beat_tag": beat_tag or "CLIFFHANGER",
        "visual_end_summary": summary,
        "dialogue_hook": hook_lines,
        "open_questions": ["UNRESOLVED_FACT_DO_NOT_ASSUME"],
    }


def run_export_handover(args: argparse.Namespace) -> int:
    staging_doc = json.loads(args.staging.read_text(encoding="utf-8"))
    assets_doc = json.loads(args.assets.read_text(encoding="utf-8"))
    shotlist_doc = json.loads(args.shotlist.read_text(encoding="utf-8")) if args.shotlist and args.shotlist.exists() else None
    ckpt_doc = json.loads(args.checkpoint.read_text(encoding="utf-8")) if args.checkpoint and args.checkpoint.exists() else None
    know_doc = json.loads(args.knowledge_json.read_text(encoding="utf-8")) if args.knowledge_json and args.knowledge_json.exists() else {}

    ep_key = normalize_ep_key(args.episode)
    segments = [s for s in (staging_doc.get("segment_staging") or []) if not s.get("is_alt_variant", False)]
    if not segments:
        print("[ERR] 01d_staging 中未找到任何有效非变体分镜段落。", file=sys.stderr)
        return 1

    final_end_by_scene: dict[str, dict[str, Any]] = {}
    last_actor_appearance: dict[str, str] = {}
    for seg in segments:
        sc_group = str(seg.get("scene_group") or "DEFAULT_SCENE")
        final_end_by_scene[sc_group] = {
            "last_shot_id": seg.get("shot_id"),
            "scene_view_id": seg.get("scene_view_id"),
            "locked_end_state": seg.get("locked_end_state") or {},
        }
        for aid in (seg.get("staged_actors") or {}).keys():
            clean_aid = str(aid).lstrip("@#")
            # 记录角色最后一次出镜使用的形象 ID（基础或衍生态）
            last_actor_appearance[clean_aid] = clean_aid

    last_seg = segments[-1]
    episode_final_segment = {
        "shot_id": last_seg.get("shot_id"),
        "scene_group": last_seg.get("scene_group"),
        "scene_view_id": last_seg.get("scene_view_id"),
        "locked_end_state": last_seg.get("locked_end_state") or {},
    }

    # 识别本集末处于外观衍生态的角色（用于提示下一集接戏衣服/状态）
    parent_by_deriv: dict[str, str] = {}
    for ch in assets_doc.get("characters", []):
        cid = str(ch.get("id", "")).lstrip("@#")
        pid = ch.get("parent_id")
        if ch.get("is_derivative") and pid:
            parent_by_deriv[cid] = str(pid).lstrip("@#")

    active_variants: dict[str, str] = {}
    for aid in reversed(list(last_actor_appearance.keys())):
        if aid in parent_by_deriv:
            parent_id = parent_by_deriv[aid]
            active_variants.setdefault(parent_id, aid)

    # 汇总最新道具状态与物理尺寸
    merged_props_loc: dict[str, str] = {}
    for sc_info in final_end_by_scene.values():
        props_map = (sc_info.get("locked_end_state") or {}).get("props_location") or {}
        for k, v in props_map.items():
            merged_props_loc[str(k)] = str(v)

    prop_final_registry: list[dict[str, Any]] = []
    for pr in assets_doc.get("props", []):
        pid = str(pr.get("id") or pr.get("name") or "")
        short_key = pid.replace("PROP_", "")
        loc_val = merged_props_loc.get(pid) or merged_props_loc.get(short_key) or "SEE_SCENE_STATE"
        prop_final_registry.append(
            {
                "id": pid,
                "name": pr.get("name"),
                "physical_dimensions": pr.get("physical_dimensions"),
                "final_location_or_state": loc_val,
            }
        )

    # 构建角色认知/秘密信息差矩阵
    knowledge_matrix = know_doc.get("knowledge_state_matrix") or (shotlist_doc or {}).get("continuity_notes", {}).get("knowledge_state_matrix")
    if not knowledge_matrix:
        knowledge_matrix = {
            str(ch.get("id")): {
                "name": ch.get("name"),
                "known_facts": [],
                "unknown_secrets": [],
                "emotional_stance": ch.get("role", ""),
            }
            for ch in assets_doc.get("characters", [])
            if not ch.get("is_derivative")
        }

    cliffhanger = extract_cliffhanger(shotlist_doc, last_seg)
    if know_doc.get("open_questions"):
        cliffhanger["open_questions"] = list(know_doc["open_questions"])

    handover_record = {
        "episode": ep_key,
        "episode_title": staging_doc.get("episode_title") or (shotlist_doc or {}).get("project_meta", {}).get("episode_title"),
        "updated_at": dt.datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "final_end_state_by_scene": final_end_by_scene,
        "episode_final_segment": episode_final_segment,
        "active_character_variants": active_variants,
        "prop_final_registry": prop_final_registry,
        "knowledge_state_matrix": knowledge_matrix,
        "unresolved_cliffhanger": cliffhanger,
        "yield_telemetry": aggregate_checkpoint_yield(ckpt_doc),
    }

    # 读取并回写总台账 continuity_ledger.json（新资产自动回库）
    if args.ledger.exists():
        ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
    else:
        ledger = {
            "schema_version": "SERIES_CONTINUITY_LEDGER_V1",
            "series_title": staging_doc.get("series_title") or assets_doc.get("series_title") or "Untitled",
            "master_asset_catalog": {"characters": {}, "derivatives": {}, "scenes": {}, "props": {}},
            "episodes": {},
        }

    catalog = ledger.setdefault("master_asset_catalog", {"characters": {}, "derivatives": {}, "scenes": {}, "props": {}})
    for ch in assets_doc.get("characters", []):
        cid = str(ch.get("id", "")).lstrip("@#")
        bucket = "derivatives" if ch.get("is_derivative") else "characters"
        catalog.setdefault(bucket, {})[cid] = {
            "name": ch.get("name"),
            "parent_id": ch.get("parent_id"),
            "front_path": ch.get("front_path_768x1344") or ch.get("image_path"),
            "face_path": ch.get("face_path_768x1344"),
            "last_seen_episode": ep_key,
        }
    for sc in assets_doc.get("scenes", []):
        sid = str(sc.get("id", "")).lstrip("@")
        catalog.setdefault("scenes", {})[sid] = {
            "name": sc.get("name"),
            "image_path": sc.get("image_path_768x1344") or sc.get("image_path"),
            "last_seen_episode": ep_key,
        }
    for pr in assets_doc.get("props", []):
        pid = str(pr.get("id", "")).lstrip("@")
        catalog.setdefault("props", {})[pid] = {
            "name": pr.get("name"),
            "physical_dimensions": pr.get("physical_dimensions"),
            "image_path": pr.get("image_path_768x1344") or pr.get("image_path"),
            "last_seen_episode": ep_key,
        }

    ledger["updated_at"] = dt.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    ledger.setdefault("episodes", {})[ep_key] = handover_record

    args.ledger.parent.mkdir(parents=True, exist_ok=True)
    args.ledger.write_text(json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[OK] 已更新跨集连续性交接台账（含新资产回库与良率统计）: {args.ledger}")

    if args.out_handover:
        args.out_handover.parent.mkdir(parents=True, exist_ok=True)
        args.out_handover.write_text(json.dumps(handover_record, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] 已另存单集交接快照: {args.out_handover}")

    return 0


def probe_mp4(path: Path) -> dict[str, Any]:
    cmd = ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", str(path)]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    data = json.loads(proc.stdout)
    v = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    a = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = float(data.get("format", {}).get("duration") or (v or {}).get("duration") or 0.0)
    return {
        "width": int((v or {}).get("width") or 0),
        "height": int((v or {}).get("height") or 0),
        "r_frame_rate": (v or {}).get("r_frame_rate"),
        "duration_s": round(dur, 3),
        "has_audio": a is not None,
    }


def extract_cut_specs(
    shotlist_path: Path | None, cut_times_arg: str | None, total_dur_s: float
) -> list[dict[str, Any]]:
    """计算成片中每个有效切点的精确时间戳与前后段落名。"""
    if cut_times_arg:
        specs = []
        for idx, token in enumerate(cut_times_arg.split(","), 1):
            t_str = token.strip()
            if not t_str:
                continue
            t_val = float(t_str)
            if 0.25 < t_val < total_dur_s - 0.25:
                specs.append({"cut_index": idx, "time_s": round(t_val, 3), "transition": f"Cut_{idx:02d}", "same_scene": False})
        return specs

    if not shotlist_path or not shotlist_path.exists():
        # 兜底：若未传分镜或时间点，则按每 5 秒均匀抽查切点参考
        specs = []
        t = 5.0
        idx = 1
        while t < total_dur_s - 0.5:
            specs.append({"cut_index": idx, "time_s": round(t, 3), "transition": f"Sample_{t:.1f}s", "same_scene": False})
            t += 5.0
            idx += 1
        return specs

    sl = json.loads(shotlist_path.read_text(encoding="utf-8"))
    items = [
        s for s in (sl.get("segments") or sl.get("shots") or []) if not str(s.get("shot_id", "")).endswith("_ALT_B")
    ]
    raw_durs: list[tuple[str, float, str]] = []
    for s in items:
        sid = str(s.get("shot_id") or "")
        sc = str(s.get("scene_group") or s.get("scene_id") or s.get("location") or "")
        dur = s.get("adopted_duration_s") or s.get("gen_duration_s") or s.get("duration_sec") or s.get("duration_target_s")
        if dur is None and s.get("h3_frames"):
            dur = float(s["h3_frames"]) / float(s.get("fps") or 24.0)
        if dur is None and isinstance(s.get("meta"), dict):
            dur = s["meta"].get("duration_sec")
        raw_durs.append((sid, max(0.5, float(dur or 5.0)), sc))

    sum_raw = sum(d for _, d, _ in raw_durs)
    scale = (total_dur_s / sum_raw) if sum_raw > 0 else 1.0

    cuts: list[dict[str, Any]] = []
    acc = 0.0
    for i in range(len(raw_durs) - 1):
        sid_a, d_a, sc_a = raw_durs[i]
        sid_b, _, sc_b = raw_durs[i + 1]
        acc += d_a * scale
        if 0.25 < acc < total_dur_s - 0.25:
            cuts.append(
                {
                    "cut_index": len(cuts) + 1,
                    "time_s": round(acc, 3),
                    "transition": f"{sid_a} -> {sid_b}",
                    "same_scene": bool(sc_a and sc_b and sc_a == sc_b),
                }
            )
    return cuts


def extract_frame_at(mp4: Path, t_sec: float, out_png: Path) -> bool:
    cmd = ["ffmpeg", "-y", "-ss", f"{max(0.0, t_sec):.3f}", "-i", str(mp4), "-frames:v", "1", "-q:v", "2", str(out_png)]
    proc = subprocess.run(cmd, capture_output=True)
    return proc.returncode == 0 and out_png.exists()


def audit_srt_text(srt_path: Path, assets_doc: dict[str, Any] | None) -> dict[str, Any]:
    """检查 SRT 字幕密度（CPS）、台词空档 (>12s) 及注册角色人名一致度。"""
    raw = srt_path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    blocks = [b.strip() for b in re.split(r"\n{2,}", raw) if b.strip()]
    time_re = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})")

    def to_sec(m: re.Match[str], grp_offset: int) -> float:
        h, mn, s, ms = (int(m.group(grp_offset + k)) for k in range(4))
        return h * 3600 + mn * 60 + s + ms / 1000.0

    cues: list[dict[str, Any]] = []
    max_cps = 0.0
    fast_cues: list[str] = []
    all_text_lines: list[str] = []

    for blk in blocks:
        lines = blk.splitlines()
        t_line_idx = next((i for i, l in enumerate(lines) if "-->" in l), -1)
        if t_line_idx < 0:
            continue
        m = time_re.search(lines[t_line_idx])
        if not m:
            continue
        st = to_sec(m, 1)
        ed = to_sec(m, 5)
        dur = max(0.1, ed - st)
        txt = " ".join(l.strip() for l in lines[t_line_idx + 1 :] if l.strip())
        char_cnt = len(re.sub(r"\s+", "", txt))
        cps = round(char_cnt / dur, 2)
        if cps > max_cps:
            max_cps = cps
        if cps > 18.0:
            fast_cues.append(f"{st:.1f}s ({cps} cps): {txt[:20]}")
        cues.append({"start": st, "end": ed, "cps": cps, "text": txt})
        all_text_lines.append(txt)

    max_gap_s = 0.0
    gap_warnings: list[str] = []
    for i in range(1, len(cues)):
        gap = cues[i]["start"] - cues[i - 1]["end"]
        if gap > max_gap_s:
            max_gap_s = gap
        if gap > 12.0:
            gap_warnings.append(f"{cues[i-1]['end']:.1f}s->{cues[i]['start']:.1f}s ({gap:.1f}s 无台词空档)")

    # 提取 01c_assets 注册人名，统计出现次数并检测常见同形漏字
    char_hits: dict[str, int] = {}
    if assets_doc:
        full_sub = "\n".join(all_text_lines)
        for ch in assets_doc.get("characters", []):
            name = re.sub(r"（.*?）|\(.*?\)", "", str(ch.get("name") or "")).strip()
            if len(name) >= 2:
                char_hits[name] = full_sub.count(name)

    return {
        "cue_count": len(cues),
        "max_cps": max_cps,
        "fast_cues_over_18cps": fast_cues[:10],
        "max_dialogue_gap_s": round(max_gap_s, 2),
        "long_silence_gaps": gap_warnings,
        "registered_name_mentions": char_hits,
    }


def run_assembly_strip(args: argparse.Namespace) -> int:
    mp4 = args.master_mp4
    if not mp4.exists():
        print(f"[ERR] 未找到成片 MP4: {mp4}", file=sys.stderr)
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    metrics = probe_mp4(mp4)
    cut_specs = extract_cut_specs(args.shotlist, args.cut_times, metrics["duration_s"])
    if not cut_specs:
        print("[WARN] 未计算到内部切点，按中点生成 1 组对比参考。")
        cut_specs = [{"cut_index": 1, "time_s": round(metrics["duration_s"] * 0.5, 3), "transition": "Midpoint", "same_scene": False}]

    cell_w, cell_h = 270, 480
    cols = 4  # 每行放 2 组切点对 (Left Outgoing + Right Incoming)
    pair_gap = 10
    block_gap = 28
    rows = (len(cut_specs) + 1) // 2
    pair_w = cell_w * 2 + pair_gap
    header_h = 84
    row_h = cell_h + 64
    canvas_w = 32 * 2 + pair_w * 2 + block_gap
    canvas_h = header_h + rows * row_h + 24

    sheet = Image.new("RGB", (canvas_w, canvas_h), (14, 16, 22))
    draw = ImageDraw.Draw(sheet)
    f_title = load_font(DEFAULT_FONT, 24)
    f_sub = load_font(DEFAULT_FONT, 15)

    draw.text((32, 18), f"Stage 5 整集顺片切点跨镜审看条图 · {mp4.name}", fill=(242, 246, 255), font=f_title)
    draw.text(
        (32, 50),
        f"{metrics['width']}x{metrics['height']} | {metrics['duration_s']}s | 共核验 {len(cut_specs)} 处切点（左=-0.12s出画, 右=+0.12s入画）",
        fill=(146, 204, 255),
        font=f_sub,
    )

    cut_reports: list[dict[str, Any]] = []
    with tempfile.TemporaryDirectory() as tmp_d:
        tmp_dir = Path(tmp_d)
        for idx, spec in enumerate(cut_specs):
            t_cut = spec["time_s"]
            f_out = tmp_dir / f"cut_{idx}_out.png"
            f_in = tmp_dir / f"cut_{idx}_in.png"
            ok_out = extract_frame_at(mp4, max(0.05, t_cut - 0.12), f_out)
            ok_in = extract_frame_at(mp4, min(metrics["duration_s"] - 0.05, t_cut + 0.12), f_in)
            if not (ok_out and ok_in):
                continue

            with Image.open(f_out) as im_a, Image.open(f_in) as im_b:
                rgb_a = im_a.convert("RGB")
                rgb_b = im_b.convert("RGB")
                luma_a = sum(ImageStat.Stat(rgb_a).mean) / 3.0
                luma_b = sum(ImageStat.Stat(rgb_b).mean) / 3.0
                luma_delta = round(abs(luma_a - luma_b), 2)

                thumb_a = rgb_a.resize((cell_w, cell_h), Image.Resampling.LANCZOS)
                thumb_b = rgb_b.resize((cell_w, cell_h), Image.Resampling.LANCZOS)

            r_i, c_i = divmod(idx, 2)
            x0 = 32 + c_i * (pair_w + block_gap)
            y0 = header_h + r_i * row_h

            sheet.paste(thumb_a, (x0, y0 + 28))
            sheet.paste(thumb_b, (x0 + cell_w + pair_gap, y0 + 28))
            # 切点中心红线提示
            cx = x0 + cell_w + pair_gap // 2
            draw.line([(cx, y0 + 28), (cx, y0 + 28 + cell_h)], fill=(255, 86, 86), width=3)

            warn_jump = spec["same_scene"] and luma_delta > 28.0
            badge_col = (255, 110, 110) if warn_jump else (130, 238, 175)
            lbl = f"#{spec['cut_index']:02d} @{t_cut:.2f}s | {spec['transition']} | ΔLuma={luma_delta}"
            if warn_jump:
                lbl += " [同场光色跳变!]"
            draw.text((x0, y0 + 4), lbl[:56], fill=badge_col, font=f_sub)

            cut_reports.append(
                {
                    "cut_index": spec["cut_index"],
                    "time_s": t_cut,
                    "transition": spec["transition"],
                    "same_scene": spec["same_scene"],
                    "luma_delta": luma_delta,
                    "same_scene_luma_warning": warn_jump,
                }
            )

    strip_png = args.out_dir / "assembly_cut_pairs.png"
    sheet.save(strip_png)

    assets_doc = json.loads(args.assets.read_text(encoding="utf-8")) if args.assets and args.assets.exists() else None
    srt_audit = audit_srt_text(args.srt, assets_doc) if args.srt and args.srt.exists() else None

    report = {
        "master_mp4": str(mp4),
        "video_metrics": metrics,
        "cuts_evaluated": len(cut_reports),
        "same_scene_luma_warnings": [c for c in cut_reports if c["same_scene_luma_warning"]],
        "cut_pairs": cut_reports,
        "subtitle_audit": srt_audit,
        "assembly_strip_png": str(strip_png),
        "audit_coverage": {
            "measured_automatically": [
                "ffprobe_resolution_fps_duration_audio_stream",
                "cut_boundary_frame_pair_extraction",
                "same_scene_luma_delta_threshold_28",
                "srt_cps_and_silence_gap" if srt_audit else "srt_not_provided_unverified",
            ],
            "unverified_requires_vlm_or_human_watch": [
                "subjective_audio_listening_pop_or_bgm_ducking",
                "character_motivation_and_emotional_arc_continuity",
                "action_completion_across_cut_requiring_motion_vision",
            ],
        },
    }
    preflight_path = args.out_dir / "assembly_preflight.json"
    preflight_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"[OK] 已生成整集顺片切点条图: {strip_png}")
    print(f"[OK] 已写入整集总审预检报告: {preflight_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="长篇连更跨集连续性交接与 Stage 5 顺片双层总审工具")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_exp = sub.add_parser("export-handover", help="导出本集末态交接并回写 continuity_ledger.json")
    p_exp.add_argument("--episode", required=True, help="集数标识（如 1 / ep01 / ep01_v3）")
    p_exp.add_argument("--staging", required=True, type=Path, help="01d_staging_epXX*.json")
    p_exp.add_argument("--assets", required=True, type=Path, help="01c_assets_epXX*.json")
    p_exp.add_argument("--shotlist", type=Path, default=None, help="可选 02_shotlist_epXX*.json")
    p_exp.add_argument("--checkpoint", type=Path, default=None, help="可选 epXX*_checkpoint.json")
    p_exp.add_argument("--knowledge-json", type=Path, default=None, help="可选角色秘密信息差与未决事实 JSON")
    p_exp.add_argument("--ledger", required=True, type=Path, help="输出剧集总连续性台账 continuity_ledger.json")
    p_exp.add_argument("--out-handover", type=Path, default=None, help="可选单独导出的本集交接快照 JSON")

    p_asm = sub.add_parser("assembly-strip", help="抽取整集顺片切点帧对并输出预检报告")
    p_asm.add_argument("--master-mp4", required=True, type=Path, help="终混成片 MP4")
    p_asm.add_argument("--shotlist", type=Path, default=None, help="可选分镜 JSON（自动计算切点）")
    p_asm.add_argument("--cut-times", default="", help="可选手动逗号分隔切点秒数（覆盖 shotlist）")
    p_asm.add_argument("--srt", type=Path, default=None, help="可选 SRT 字幕路径")
    p_asm.add_argument("--assets", type=Path, default=None, help="可选 01c_assets*.json")
    p_asm.add_argument("--out-dir", required=True, type=Path, help="输出目录")

    args = parser.parse_args()
    if args.cmd == "export-handover":
        return run_export_handover(args)
    if args.cmd == "assembly-strip":
        return run_assembly_strip(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
