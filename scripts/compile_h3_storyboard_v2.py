#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
V2 多子镜头分镜校验与 MiniMax-H3 3秒切片双绑定编译器（0 CCU 本地执行）。

融合 chatfire-AI/huobao-drama 工业规范与 Colab 96GB G4 MiniMax-H3 原生特性：
1. 严格校验 01c_assets 与 02_shotlist_v2 的空间/角色/三问道具一致性、F=17k+5<=226、
   台词时长下限 (>= cjk_chars/4.5 + 2.0s 且 >= tts_s + 1.4s)、多子镜头数量、result 连续态与禁用抽象情绪词；
2. 确定性解析 @形象（字符三视图 + 空间沙盘空镜 + 白底道具图）为 ref_images (<Picture 1..K>)，
   修复 V1 漏挂 Env 场景参考图导致的漂移问题；
3. 按发言出现顺序解析行内 #角色名 音色标记，去重挂载 ref_audios (<Audio 1..M>)，
   并在多人同框/段内切人交锋时自动锁定 INT8-ConvRot 防串脸；
4. 输出完整校验报告、结构化 6 段式 h3_structured_prompt 及 epXX_v2_g4_batch_config.json。
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

PINYIN_TAG_RE = re.compile(r"\[[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü0-9]+\]")
SUBSHOT_RE = re.compile(r"【镜头\d+】")
SLICE_LINE_RE = re.compile(r"^(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*秒[：:]\s*(.+)$")
HASH_VOICE_RE = re.compile(r"#([\u4e00-\u9fffA-Za-z0-9_]+)")
AT_REF_RE = re.compile(r"@([\u4e00-\u9fffA-Za-z0-9_]+)")
SPOKEN_LINE_RE = re.compile(r"#([\u4e00-\u9fffA-Za-z0-9_]+)[^「]*说[：:]「([^」]+)」")
BANNED_ABSTRACT_EMOTIONS = (
    "很伤心",
    "非常伤心",
    "气氛紧张",
    "气氛十分紧张",
    "非常愤怒",
    "十分压抑",
    "极其绝望",
    "心里冷笑",
    "内心得意",
    "心情沉重",
)


def strip_pinyin(text: str) -> str:
    """移除仅供 TTS 校音的拼音中括号标记。"""
    return PINYIN_TAG_RE.sub("", text or "").strip()


def count_cjk_spoken_chars(text: str) -> int:
    """统计去掉拼音注解与标点后的中文及数字实际口播字数。"""
    clean = strip_pinyin(text)
    return len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", clean))


def is_valid_h3_frames(frames: int) -> bool:
    """校验 MiniMax-H3 甜点帧公式 F = 17k + 5 且不超过 226 帧。"""
    return 22 <= frames <= 226 and (frames - 5) >= 17 and (frames - 5) % 17 == 0


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def build_asset_indexes(assets_doc: dict[str, Any]) -> tuple[dict[str, dict], dict[str, dict], dict[str, dict]]:
    """构建角色、场景、道具的双向索引（同时支持 id、name 与 alias 查表）。"""
    char_idx: dict[str, dict] = {}
    for ch in assets_doc.get("characters", []):
        for k in (ch.get("id"), ch.get("name"), ch.get("short_code"), ch.get("at_tag")):
            if k:
                char_idx[str(k).lstrip("@#")] = ch

    scene_idx: dict[str, dict] = {}
    for sc in assets_doc.get("scenes", []):
        for k in (sc.get("id"), sc.get("name"), sc.get("location"), sc.get("at_tag")):
            if k:
                scene_idx[str(k).lstrip("@")] = sc

    prop_idx: dict[str, dict] = {}
    for pr in assets_doc.get("props", []):
        for k in (pr.get("id"), pr.get("name"), pr.get("at_tag")):
            if k:
                prop_idx[str(k).lstrip("@")] = pr

    return char_idx, scene_idx, prop_idx


def validate_and_compile_segment(
    seg: dict[str, Any],
    char_idx: dict[str, dict],
    scene_idx: dict[str, dict],
    prop_idx: dict[str, dict],
    durations_map: dict[str, Any],
    project_meta: dict[str, Any],
) -> tuple[list[str], list[str], dict[str, Any]]:
    """校验单个 V2 分镜段落并编译 H3 多参考图/多音色结构化任务节点。"""
    errors: list[str] = []
    warnings: list[str] = []
    sid = seg.get("shot_id", "UNKNOWN_SHOT")
    tier = seg.get("segment_tier", "NARRATIVE")
    engine = seg.get("g4_engine_tier", "H3_SINGULARITY_REF2VA")
    fps = int(seg.get("fps", 24))
    h3_frames = int(seg.get("h3_frames", 0))
    gen_dur_s = round(h3_frames / float(fps), 3) if h3_frames > 0 else 0.0

    # 1. 帧数公式校验
    if not is_valid_h3_frames(h3_frames):
        errors.append(f"[{sid}] h3_frames={h3_frames} 不满足 F=17k+5 且 <=226")

    # 2. 场景/角色/道具绑定核验
    scene_id = str(seg.get("scene_id", "")).lstrip("@")
    scene_obj = scene_idx.get(scene_id)
    if not scene_obj:
        errors.append(f"[{sid}] scene_id={scene_id!r} 未在 01c_assets 中定义")

    bound_chars: list[dict] = []
    for cid in seg.get("character_ids", []):
        ch_obj = char_idx.get(str(cid).lstrip("@#"))
        if not ch_obj:
            errors.append(f"[{sid}] character_id={cid!r} 未在 01c_assets 中定义")
        else:
            bound_chars.append(ch_obj)

    bound_props: list[dict] = []
    for pid in seg.get("prop_ids", []):
        pr_obj = prop_idx.get(str(pid).lstrip("@"))
        if not pr_obj:
            errors.append(f"[{sid}] prop_id={pid!r} 未在 01c_assets 中定义")
        else:
            bound_props.append(pr_obj)

    # 3. 子镜头与 result 校验
    desc = seg.get("description", "").strip()
    subshots = SUBSHOT_RE.findall(desc)
    if not subshots:
        errors.append(f"[{sid}] description 缺少 【镜头N】 标记")
    elif tier in ("NARRATIVE", "CLIMAX") and len(subshots) < 2 and engine == "H3_SINGULARITY_REF2VA":
        errors.append(f"[{sid}] {tier} 叙事/高潮段必须包含至少 2 个同场子镜头，当前仅 {len(subshots)} 个")

    result_state = str(seg.get("result", "")).strip()
    if not result_state:
        errors.append(f"[{sid}] 缺少必填的 result 画面结果态（断续接戏锚点）")

    # 4. video_prompt 3秒切片结构校验
    vprompt = str(seg.get("video_prompt", "")).strip()
    vlines = [ln.strip() for ln in vprompt.splitlines() if ln.strip()]
    if not vlines or not vlines[0].startswith("出场人物"):
        errors.append(f"[{sid}] video_prompt 第 1 行必须是以 '出场人物：…；场景：…' 开头的信息头")

    slice_entries: list[dict[str, Any]] = []
    for ln in vlines[1:]:
        m = SLICE_LINE_RE.match(ln)
        if not m:
            errors.append(f"[{sid}] 时间切片行格式不规范: {ln!r}")
            continue
        t0, t1, body = float(m.group(1)), float(m.group(2)), m.group(3).strip()
        if t1 <= t0:
            errors.append(f"[{sid}] 切片时间范围无效: {t0}-{t1}秒")
        slice_entries.append({"t0": t0, "t1": t1, "text": body})

    expected_slices_min = math.ceil(max(0.1, gen_dur_s - 0.5) / 3.0) if gen_dur_s > 0 else 1
    expected_slices_max = math.ceil(gen_dur_s / 3.0) if gen_dur_s > 0 else 1
    if not (expected_slices_min <= len(slice_entries) <= expected_slices_max):
        errors.append(
            f"[{sid}] gen_duration_s={gen_dur_s:.2f}s 应对应 {expected_slices_min}..{expected_slices_max} 个 3 秒切片行，当前 {len(slice_entries)} 行"
        )

    if slice_entries:
        if abs(slice_entries[0]["t0"] - 0.0) > 0.05:
            errors.append(f"[{sid}] 首段切片必须从 0 秒开始")
        if abs(slice_entries[-1]["t1"] - gen_dur_s) > 0.25:
            errors.append(
                f"[{sid}] 末段切片结束时间 {slice_entries[-1]['t1']}s 需覆盖总时长 {gen_dur_s:.2f}s (±0.25s)"
            )
        if scene_obj:
            sc_name = scene_obj.get("name", "")
            sc_tag = scene_obj.get("at_tag", sc_name).lstrip("@")
            if f"@{sc_name}" not in slice_entries[0]["text"] and f"@{sc_tag}" not in slice_entries[0]["text"]:
                errors.append(f"[{sid}] 0-3秒首段必须包含场景引用 @{sc_name} 建立空间几何")
        for idx in range(1, len(slice_entries)):
            if abs(slice_entries[idx]["t0"] - slice_entries[idx - 1]["t1"]) > 0.05:
                errors.append(
                    f"[{sid}] 切片时间不连续: {slice_entries[idx-1]['t1']} -> {slice_entries[idx]['t0']}"
                )

    if len(subshots) >= 2 and not any(("切到" in sl["text"] or "切回" in sl["text"]) for sl in slice_entries[1:]):
        errors.append(f"[{sid}] 多子镜头段落的后续切片必须使用显式 '切到/切回' 硬切提示词")

    combined_zh = f"{desc}\n{vprompt}"
    for bad in BANNED_ABSTRACT_EMOTIONS:
        if bad in combined_zh:
            errors.append(f"[{sid}] 出现禁止的抽象情绪词 {bad!r}，必须转译为具体物理动作")

    # 5. 台词字数下限与实测 TTS 时长校验
    dialogue_turns = seg.get("dialogue_turns", [])
    spoken_total_text = "".join(str(t.get("dialogue_zh", "")) for t in dialogue_turns)
    if not spoken_total_text and seg.get("dialogue_zh"):
        spoken_total_text = str(seg.get("dialogue_zh", ""))
    cjk_chars = count_cjk_spoken_chars(spoken_total_text)
    has_live_speech = bool(dialogue_turns) and seg.get("audio_mode", "REF2VA_NATIVE") == "REF2VA_NATIVE"

    if cjk_chars > 0:
        min_formula_s = round(cjk_chars / 4.5 + 2.0, 2)
        if gen_dur_s < min_formula_s:
            errors.append(
                f"[{sid}] 台词共 {cjk_chars} 字，按公式(字数/4.5+2s)至少需 {min_formula_s:.2f}s，"
                f"当前 {gen_dur_s:.2f}s (h3_frames={h3_frames}) 不足，需拆段或增帧"
            )
        if has_live_speech and cjk_chars > 33:
            warnings.append(f"[{sid}] 单段口播 {cjk_chars} 字偏多，建议 <=32 字以保留切镜表演呼吸")

    tts_rec = durations_map.get(sid)
    tts_s = float(tts_rec.get("duration_s")) if isinstance(tts_rec, dict) and tts_rec.get("duration_s") else None
    if tts_s is not None and has_live_speech:
        required_with_margin = round(tts_s + 1.4, 2)
        if gen_dur_s < required_with_margin:
            errors.append(
                f"[{sid}] 实测 TTS 时长 {tts_s:.3f}s，加 1.4s 首尾表演/切镜余量需 >= {required_with_margin:.2f}s，"
                f"当前 {gen_dur_s:.2f}s"
            )

    # 6. 解析 @视觉参考图（角色 + 场景 + 道具，上限 4 张）与 #音色绑定
    ref_images_list: list[dict[str, str]] = []
    seen_img_paths: set[str] = set()

    def push_ref_image(label: str, rel_path: str, kind: str, desc_en: str) -> None:
        if not rel_path or rel_path in seen_img_paths:
            return
        if len(ref_images_list) >= 4:
            warnings.append(f"[{sid}] 参考图已达 4 张上限，跳过 {label}")
            return
        seen_img_paths.add(rel_path)
        ref_images_list.append(
            {
                "slot": f"<Picture {len(ref_images_list) + 1}>",
                "label": label,
                "kind": kind,
                "path_768x1344": rel_path,
                "desc_en": desc_en,
            }
        )

    if engine == "H3_FL2VA_I2V":
        f0_path = seg.get("first_frame_rel", f"02_episodes/ep01_v2/frames/{sid}_f0.png")
        push_ref_image(f"{sid}_f0", f0_path, "first_frame", seg.get("first_frame_summary_en", "the opening macro frame"))

    include_char_refs = not (engine == "H3_FL2VA_I2V" and seg.get("omit_char_ref_in_fl2va", True))
    if include_char_refs:
        for ch in bound_chars:
            master_rel = ch.get("front_768_rel") or ch.get("turnaround_768_rel")
            push_ref_image(ch["name"], master_rel, "character", ch.get("visual_en", ch["name"]))

    if scene_obj:
        push_ref_image(
            scene_obj["name"],
            scene_obj.get("master_768_rel", ""),
            "scene",
            scene_obj.get("spatial_en", scene_obj["name"]),
        )

    for pr in bound_props:
        push_ref_image(pr["name"], pr.get("master_768_rel", ""), "prop", pr.get("visual_en", pr["name"]))

    # 按 #角色名 在 video_prompt 中首次出现的顺序构建 ref_audios (<Audio 1..M>)
    speaker_order: list[str] = []
    if has_live_speech:
        for m in HASH_VOICE_RE.finditer("\n".join(ln["text"] for ln in slice_entries)):
            tag = m.group(1)
            if tag in char_idx:
                cname = char_idx[tag]["name"]
                if cname not in speaker_order:
                    speaker_order.append(cname)
        if not speaker_order and dialogue_turns:
            for t in dialogue_turns:
                sp = t.get("speaker_id") or t.get("speaker")
                if sp and str(sp) in char_idx:
                    cname = char_idx[str(sp)]["name"]
                    if cname not in speaker_order:
                        speaker_order.append(cname)
        if spoken_total_text and not speaker_order:
            errors.append(f"[{sid}] 有对白台词但 video_prompt 中缺少 #角色名 行内音色标注")

    ref_audios_list: list[dict[str, str]] = []
    for sp_name in speaker_order:
        ch = char_idx[sp_name]
        if ch.get("voice_seed_rel"):
            ref_audios_list.append(
                {
                    "slot": f"<Audio {len(ref_audios_list) + 1}>",
                    "character_name": ch["name"],
                    "character_id": ch["id"],
                    "voice_seed_rel": ch["voice_seed_rel"],
                    "vocal_label_en": ch.get("vocal_label_en", "natural Chinese voice timbre"),
                }
            )

    # 双人及以上强制锁定 INT8-ConvRot 防串脸
    precision_mode = "INT8-ConvRot" if (len(bound_chars) >= 2 or len(speaker_order) >= 2) else "NVFP4"

    # 7. 编译 MiniMax-H3 六段式多子镜头英文提示词
    picture_map = {item["label"]: item["slot"] for item in ref_images_list}
    audio_map = {item["character_name"]: item["slot"] for item in ref_audios_list}

    subj_defs: list[str] = []
    retention_lines: list[str] = []
    char_subj_idx: dict[str, str] = {}

    if not include_char_refs and engine == "H3_FL2VA_I2V":
        f0_summary = seg.get("first_frame_summary_en", "the exact opening macro frame and wardrobe sleeve")
        subj_defs.append(
            f"<Subject 1> is the exact tactile foreground prop geometry, hands/sleeves, and tabletop framing anchored at frame 0 by <Picture 1> ({f0_summary})."
        )
        retention_lines.append(
            "<Subject 1> (from frame 0 across cuts): fully_preserved - consistent prop geometry, unbranded cuffs/sleeves, clean surface, and zero garbled text from <Picture 1>."
        )
        for ch in bound_chars:
            char_subj_idx[ch["name"]] = "<Subject 1>"
    else:
        for idx, ch in enumerate(bound_chars, start=1):
            sub_tok = f"<Subject {idx}>"
            char_subj_idx[ch["name"]] = sub_tok
            pic_tok = picture_map.get(ch["name"], "<Picture 1>")
            subj_defs.append(
                f"{sub_tok} is {ch['visual_en']} anchored strictly to {pic_tok} (768x1344 portrait master derived from V2 full-body turnaround)."
            )
            retention_lines.append(
                f"{sub_tok} (across all internal sub-shots): fully_preserved - exact face, immutable marks, hairstyle, and wardrobe creases from {pic_tok}."
            )

    if scene_obj and scene_obj["name"] in picture_map:
        env_pic = picture_map[scene_obj["name"]]
        env_spatial = scene_obj.get("spatial_en", scene_obj["name"])
        subj_defs.append(
            f"<Environment> is {env_spatial} anchored by {env_pic}."
        )
        retention_lines.append(
            f"<Environment>: fully_preserved - entrance doorway, window skyline, and furniture coordinates remain spatially locked to {env_pic} across internal cuts."
        )

    for pr in bound_props:
        if pr["name"] in picture_map:
            pr_pic = picture_map[pr["name"]]
            subj_defs.append(f"<Prop: {pr['name']}> is {pr['visual_en']} isolated in {pr_pic}.")
            retention_lines.append(f"<Prop: {pr['name']}>: fully_preserved - consistent shape, material, and clean surface from {pr_pic}.")

    for au in ref_audios_list:
        sp_tok = char_subj_idx.get(au["character_name"], "<Subject 1>")
        subj_defs.append(
            f"{au['slot']} is the 32kHz voice-timbre reference for {sp_tok} ({au['character_name']}), providing only {au['vocal_label_en']} and not source words."
        )
        retention_lines.append(
            f"{au['slot']}: reference - strictly guides {sp_tok}'s newly performed Mandarin dialogue without cross-talk."
        )

    shot_blocks: list[str] = []
    slices_en = seg.get("slices_en") or []
    for idx, sl in enumerate(slice_entries):
        t0 = max(0.0, sl["t0"])
        t1 = min(gen_dur_s, sl["t1"]) if idx == len(slice_entries) - 1 else sl["t1"]
        en_visual = slices_en[idx] if idx < len(slices_en) else ""
        has_inline_d = "<d>" in en_visual
        # 提取该切片里的说话台词
        speech_parts: list[str] = []
        for sm in SPOKEN_LINE_RE.finditer(sl["text"]):
            sp_key, line_txt = sm.group(1), strip_pinyin(sm.group(2))
            cname = (
                char_idx[sp_key]["name"]
                if sp_key in char_idx
                else next(
                    (
                        char_idx[k]["name"]
                        for k in sorted(char_idx, key=len, reverse=True)
                        if isinstance(char_idx.get(k), dict) and sp_key.startswith(k)
                    ),
                    sp_key,
                )
            )
            sp_sub = char_subj_idx.get(cname, "<Subject 1>")
            au_slot = audio_map.get(cname, "<Audio 1>")
            speech_parts.append(f'{sp_sub} speaks in crisp Mandarin guided by {au_slot}: <d>[Mandarin]{line_txt}</d>')

        cut_prefix = "Opening establishing shot: " if idx == 0 else (
            "Hard cut to " if ("切到" in sl["text"] or "切回" in sl["text"]) else "Smoothly continuing "
        )
        speech_suffix = (
            ""
            if has_inline_d
            else (
                (" " + " ".join(speech_parts))
                if speech_parts
                else " No talking mouth movement during this beat; keep closed lips when silent."
            )
        )
        if en_visual:
            en_clean = en_visual.rstrip()
            if speech_suffix or en_clean.endswith((".", "!", "?", "。", "</d>")):
                shot_blocks.append(f"[Shot {idx + 1}] ({t0:05.2f}s–{t1:05.2f}s) {en_clean}{speech_suffix}")
            else:
                shot_blocks.append(f"[Shot {idx + 1}] ({t0:05.2f}s–{t1:05.2f}s) {en_clean}.{speech_suffix}")
        else:
            shot_blocks.append(
                f"[Shot {idx + 1}] ({t0:05.2f}s–{t1:05.2f}s) {cut_prefix}{sl['text']}.{speech_suffix}"
            )

    summary_mode = "[reference generation + audio reference]" if ref_audios_list else "[reference generation]"
    realism_header = (
        "r34l1sm, Facial Realism, unretouched 9:16 vertical live-action cinema drama shot on ARRI Alexa Mini LF / Sony A7R V, "
        "authentic skin microtexture with visible pores, natural fabric creases, anatomically accurate five fingers, "
        "strict 180-degree eye-line geometry, zero oily plastic shine, zero logos, zero garbled text, zero subtitles, zero watermarks."
    )
    h3_structured_prompt = (
        "subject_definitions:\n"
        + "\n".join(subj_defs)
        + "\n\nsummary:\n"
        + f"{summary_mode} Vertical 9:16 multi-subshot continuous segment inside @{(scene_obj or {}).get('name', 'Scene')}. "
        + f"{seg.get('summary_en', seg.get('shot_title', sid))} End state: {seg.get('result_en', result_state)}\n\n"
        + "retention_analysis:\n"
        + "\n".join(retention_lines)
        + "\n\ndetailed_description:\n"
        + realism_header
        + "\n"
        + "\n".join(shot_blocks)
        + f"\nEnd visual hold ({max(0.0, gen_dur_s - 0.3):.2f}s–{gen_dur_s:.2f}s): All characters close lips cleanly, settle into result pose: {seg.get('result_en', result_state)}\n\n"
        + "overall_soundscape:\n"
        + f"{seg.get('soundscape_en', 'Realistic indoor corporate conference room acoustic with crisp natural voice.')}\n\n"
        + "non_diegetic_music:\nN/A"
    )

    compiled_task = {
        "shot_id": sid,
        "shot_title": seg.get("shot_title", sid),
        "beat_tag": seg.get("beat_tag", ""),
        "segment_tier": tier,
        "scene_id": scene_id,
        "subshot_count": len(subshots),
        "seed": int(seg.get("seed", 2026111700)),
        "g4_engine_tier": engine,
        "precision_mode": precision_mode,
        "width": int(seg.get("width", 768)),
        "height": int(seg.get("height", 1344)),
        "fps": fps,
        "frames": h3_frames,
        "gen_duration_s": gen_dur_s,
        "dialogue_cjk_chars": cjk_chars,
        "tts_duration_s": tts_s,
        "audio_mode": seg.get("audio_mode", "REF2VA_NATIVE" if ref_audios_list else "SILENT_OR_POST_VO"),
        "ref_images": ref_images_list,
        "ref_audios": ref_audios_list,
        "first_frame_local": seg.get("first_frame_rel") if engine == "H3_FL2VA_I2V" else None,
        "dry_audio_local": tts_rec.get("path_rel") if isinstance(tts_rec, dict) else None,
        "output_mp4_local": f"02_episodes/{project_meta.get('episode_dir_name', 'ep01_v2')}/renders/{sid}.mp4",
        "av_latent_local": f"02_episodes/{project_meta.get('episode_dir_name', 'ep01_v2')}/latents/{sid}.latent",
        "result_state": result_state,
        "face_refine": engine == "H3_SINGULARITY_REF2VA",
        "save_av_latent": True,
        "h3_structured_prompt": h3_structured_prompt,
    }
    return errors, warnings, compiled_task


def main() -> int:
    parser = argparse.ArgumentParser(description="校验并编译 V2 多子镜头 3秒切片 H3 分镜工程")
    parser.add_argument("--shotlist", required=True, type=Path, help="02_shotlist_epXX_v2.json 路径")
    parser.add_argument("--assets", required=True, type=Path, help="01c_assets_epXX_v2.json 路径")
    parser.add_argument("--durations", type=Path, default=None, help="可选 TTS 实测 durations.json 路径")
    parser.add_argument("--out-config", type=Path, default=None, help="输出 epXX_v2_g4_batch_config.json 路径")
    parser.add_argument("--validate-only", action="store_true", help="仅做严格校验，不写出配置文件")
    args = parser.parse_args()

    shotlist_doc = load_json(args.shotlist)
    assets_doc = load_json(args.assets)
    durations_map: dict[str, Any] = load_json(args.durations) if args.durations and args.durations.exists() else {}

    char_idx, scene_idx, prop_idx = build_asset_indexes(assets_doc)
    project_meta = shotlist_doc.get("project_meta", {})

    all_errors: list[str] = []
    all_warnings: list[str] = []
    compiled_tasks: list[dict[str, Any]] = []

    for seg in shotlist_doc.get("segments", []):
        errs, warns, task = validate_and_compile_segment(
            seg, char_idx, scene_idx, prop_idx, durations_map, project_meta
        )
        all_errors.extend(errs)
        all_warnings.extend(warns)
        compiled_tasks.append(task)

    total_subshots = sum(t["subshot_count"] for t in compiled_tasks)
    main_tasks = [t for t in compiled_tasks if not t["shot_id"].endswith("_ALT_B")]
    total_dur_s = round(sum(t["gen_duration_s"] for t in main_tasks), 2)
    est_ccu = round(sum(0.38 if t["g4_engine_tier"] == "H3_FL2VA_I2V" else (0.78 if t["precision_mode"] == "INT8-ConvRot" else 0.56) for t in compiled_tasks), 2)

    print(f"[CompileV2] Segments={len(compiled_tasks)} (Main={len(main_tasks)}, Subshots={total_subshots}, MainDur={total_dur_s}s, EstCCU={est_ccu})")
    for w in all_warnings:
        print(f"  [WARN] {w}")
    for e in all_errors:
        print(f"  [ERR]  {e}", file=sys.stderr)

    if all_errors:
        print(f"[FAIL] 共 {len(all_errors)} 项校验未通过，中止编译。", file=sys.stderr)
        return 1

    if not args.validate_only and args.out_config:
        args.out_config.parent.mkdir(parents=True, exist_ok=True)
        out_payload = {
            "schema_version": "H3_V2_MULTI_SUBSHOT_3S_SLICE",
            "series_title": project_meta.get("series_title"),
            "episode": project_meta.get("episode"),
            "episode_title": project_meta.get("episode_title"),
            "models": {
                "singularity_ref2va": "Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8.safetensors",
                "fl2va_i2v": "minimax_h3_fl2va_pruned_fp8_scaled.safetensors",
                "latent_upscaler": "minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors",
            },
            "summary": {
                "total_tasks": len(compiled_tasks),
                "main_segments": len(main_tasks),
                "total_subshots": total_subshots,
                "main_duration_s": total_dur_s,
                "estimated_g4_ccu": est_ccu,
                "int8_convrot_tasks": sum(1 for t in compiled_tasks if t["precision_mode"] == "INT8-ConvRot"),
                "nvfp4_tasks": sum(1 for t in compiled_tasks if t["precision_mode"] == "NVFP4"),
            },
            "tasks": compiled_tasks,
        }
        args.out_config.write_text(json.dumps(out_payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] 已生成 V2 批处理配置: {args.out_config}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
