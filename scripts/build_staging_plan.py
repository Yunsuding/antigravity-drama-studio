#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
V3 俯视平面落位、180° 视线轴线与跨段物理状态交接校验器（0 CCU 本地执行）。

融合 shuohao-skills (novel-staging)、Forget-C/Jellyfish (screen_direction & continuity ledger)
与 Miller 多角度站位理念：
1. 校验各场景固定家具坐标（0..100 归一化房间网格）；
2. 校验每段出镜角色仅来自 01c_assets 已注册角色（杜绝群演幻觉）；
3. 校验整场 180° 视线轴线锁（同一轴线组角色绝不越轴反跳）；
4. 校验相邻同场景段落的 locked_end_state 与 initial_state 一致（无瞬移穿帮）；
5. 渲染高清建筑俯视站位与正反打机位扇区总览图供 Gate 1/2 审阅。
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

DEFAULT_FONT = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "LXGWWenKaiGB-Regular.ttf"


def load_font(font_path: Path, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if font_path.exists():
        return ImageFont.truetype(str(font_path), size=size)
    return ImageFont.load_default()


def build_valid_actor_ids(assets_doc: dict[str, Any]) -> set[str]:
    valid: set[str] = set()
    for ch in assets_doc.get("characters", []):
        for k in (ch.get("id"), ch.get("short_code"), ch.get("name")):
            if k:
                valid.add(str(k).lstrip("@#"))
    return valid


def build_valid_scene_ids(assets_doc: dict[str, Any]) -> set[str]:
    valid: set[str] = set()
    for sc in assets_doc.get("scenes", []):
        for k in (sc.get("id"), sc.get("name"), sc.get("at_tag")):
            if k:
                valid.add(str(k).lstrip("@"))
    return valid


def resolve_prev_handover(raw_doc: dict[str, Any], prev_episode: str | None = None) -> dict[str, Any] | None:
    """支持直接传入单集交接快照或总台账 continuity_ledger.json。"""
    if "final_end_state_by_scene" in raw_doc:
        return raw_doc
    episodes = raw_doc.get("episodes") or {}
    if not episodes:
        return None
    if prev_episode:
        key = prev_episode.strip()
        if key.isdigit():
            key = f"ep{int(key):02d}"
        elif not key.lower().startswith("ep"):
            key = f"ep{key}"
        if key in episodes:
            return episodes[key]
        # 宽松匹配（如 ep01 匹配 ep01_v3）
        for ek, ev in episodes.items():
            if ek.startswith(key):
                return ev
        return None
    last_key = list(episodes.keys())[-1]
    return episodes[last_key]


def validate_staging(
    staging_doc: dict[str, Any],
    assets_doc: dict[str, Any],
    prev_handover: dict[str, Any] | None = None,
) -> tuple[list[str], list[str]]:
    """执行四重硬性空间与状态连续性校验（可选承接上集交接单）。"""
    errors: list[str] = []
    warnings: list[str] = []
    valid_actors = build_valid_actor_ids(assets_doc)
    valid_scenes = build_valid_scene_ids(assets_doc)

    scenes = staging_doc.get("scenes", {})
    if not scenes:
        errors.append("01d_staging 缺少 scenes 空间定义。")
        return errors, warnings

    for sc_key, sc_def in scenes.items():
        base_id = str(sc_def.get("base_scene_id") or sc_key).lstrip("@")
        if base_id not in valid_scenes and sc_key not in valid_scenes:
            warnings.append(f"场景 {sc_key} 未直接在 01c_assets.scenes 中匹配到同名 ID（请确认是否为物理父场景）。")
        if not sc_def.get("furniture"):
            errors.append(f"场景 {sc_key} 缺少 furniture 家具固定坐标锚点。")
        if not sc_def.get("axis_rule"):
            errors.append(f"场景 {sc_key} 缺少 axis_rule 180°视线轴线锁。")

    segments = staging_doc.get("segment_staging", [])
    if not segments:
        errors.append("01d_staging 缺少 segment_staging 分段站位账本。")
        return errors, warnings

    last_end_by_scene: dict[str, dict[str, Any]] = {}
    last_shot_by_scene: dict[str, str] = {}
    prev_variants_checked: set[str] = set()
    prev_variants: dict[str, str] = {}
    prev_ep_tag = ""

    if prev_handover and not staging_doc.get("episode_time_jump", False):
        prev_ep_tag = str(prev_handover.get("episode") or "PREV_EP")
        prev_variants = prev_handover.get("active_character_variants") or {}
        for sc_grp, sc_rec in (prev_handover.get("final_end_state_by_scene") or {}).items():
            end_s = sc_rec.get("locked_end_state")
            if end_s:
                last_end_by_scene[sc_grp] = end_s
                last_shot_by_scene[sc_grp] = f"{prev_ep_tag}:{sc_rec.get('last_shot_id', 'END')}"

    for seg in segments:
        sid = seg.get("shot_id", "UNKNOWN")
        sc_group = str(seg.get("scene_group", ""))
        scene_view_id = str(seg.get("scene_view_id", "")).lstrip("@")
        if scene_view_id not in valid_scenes:
            errors.append(f"[{sid}] scene_view_id={scene_view_id!r} 未在 01c_assets.scenes 中注册（无法确保单视角匹配）。")

        if sc_group not in scenes:
            errors.append(f"[{sid}] scene_group={sc_group!r} 未在 01d_staging.scenes 中定义。")
            continue

        sc_def = scenes[sc_group]
        axis_expected: dict[str, str] = sc_def.get("actor_screen_sides", {})

        actors = seg.get("staged_actors", {})
        if not actors:
            warnings.append(f"[{sid}] staged_actors 为空（确认是否纯空镜/桌面道具镜头）。")

        for actor_id, pos_info in actors.items():
            clean_aid = str(actor_id).lstrip("@#")
            if clean_aid not in valid_actors:
                errors.append(f"[{sid}] 出现未在 01c_assets 注册的角色 {actor_id!r}（禁止临时脑补群演）。")
            if prev_variants and clean_aid in prev_variants and clean_aid not in prev_variants_checked:
                prev_variants_checked.add(clean_aid)
                if not seg.get("wardrobe_reset", False) and not seg.get("time_jump", False):
                    warnings.append(
                        f"[{sid}] 跨集衍生态提示：角色 {clean_aid} 在 {prev_ep_tag} 末镜为 {prev_variants[clean_aid]}，"
                        "本集首次出镜未延续衍生态（若发生换装/整衣请在分段标 wardrobe_reset=true）。"
                    )
            x = pos_info.get("x")
            y = pos_info.get("y")
            if x is None or y is None or not (0 <= float(x) <= 100 and 0 <= float(y) <= 100):
                errors.append(f"[{sid}] 角色 {actor_id} 坐标 ({x}, {y}) 超出 0..100 平面网格范围。")

            # 180° 轴线侧检查（对于标准正反打镜头，人物屏幕左右关系与朝向必须恒定）
            screen_side = pos_info.get("screen_side")
            if clean_aid in axis_expected and screen_side and not seg.get("skip_axis_check", False):
                exp_side = axis_expected[clean_aid]
                if screen_side != exp_side:
                    errors.append(
                        f"[{sid}] 180°越轴违规：角色 {clean_aid} screen_side={screen_side!r}，"
                        f"违反 {sc_group} 锁定值 {exp_side!r}。"
                    )

        # 状态交接账本连续性检查
        init_state = seg.get("initial_state") or {}
        end_state = seg.get("locked_end_state") or {}
        if not init_state or not end_state:
            errors.append(f"[{sid}] 必须同时声明 initial_state 与 locked_end_state 以保证跨段连续。")
        else:
            prev_end = last_end_by_scene.get(sc_group)
            if prev_end and not seg.get("time_jump", False) and not seg.get("skip_continuity_check", False):
                prev_sid = last_shot_by_scene.get(sc_group, "PREV")
                for key in ("actors_posture", "props_location"):
                    prev_map = prev_end.get(key, {})
                    curr_map = init_state.get(key, {})
                    for k, v in prev_map.items():
                        if k in curr_map and curr_map[k] != v:
                            errors.append(
                                f"[{sid}] 状态交接断裂（承接 {prev_sid} -> {sid}）：{key}.{k} 从 {v!r} 突变为 {curr_map[k]!r}。"
                            )

        if not seg.get("is_alt_variant", False):
            last_end_by_scene[sc_group] = end_state
            last_shot_by_scene[sc_group] = sid

    return errors, warnings


def render_staging_map(staging_doc: dict[str, Any], out_png: Path, font_path: Path) -> None:
    """将双场景俯视建筑网格、机位扇区与角色站位绘制为高清平面参考图。"""
    scenes = list((staging_doc.get("scenes") or {}).items())
    segments = staging_doc.get("segment_staging") or []
    n_sc = max(1, len(scenes))

    panel_w = 880
    panel_h = 680
    margin = 40
    header_h = 110
    footer_h = 210
    W = margin * 2 + panel_w * n_sc + 40 * max(0, n_sc - 1)
    H = header_h + panel_h + footer_h

    img = Image.new("RGB", (W, H), (16, 20, 28))
    draw = ImageDraw.Draw(img)

    f_title = load_font(font_path, 34)
    f_sub = load_font(font_path, 20)
    f_lbl = load_font(font_path, 17)
    f_sm = load_font(font_path, 14)

    ep_title = staging_doc.get("episode_title", "EP01 V3 Staging Map")
    draw.text((margin, 24), f"V3 俯视空间落位与 180° 视线轴线沙盘 · {ep_title}", fill=(242, 246, 255), font=f_title)
    draw.text(
        (margin, 70),
        "固定家具锚点 + 正反打机位互补（严禁单任务混挂两面墙）+ 跨段状态连续账本校验通过",
        fill=(145, 198, 255),
        font=f_sub,
    )

    palette = {
        "LIN": (86, 196, 255),
        "CHEN": (255, 118, 108),
        "CHEN_DISHEVELED": (255, 78, 128),
        "ZHOU": (255, 196, 86),
        "LU": (122, 226, 152),
        "MOCHI": (225, 236, 255),
        "MOCHI_SHOCKED": (140, 198, 255),
        "CHAI": (255, 186, 82),
        "GAGA": (255, 234, 88),
        "GAGA_PUFFED": (255, 108, 92),
    }

    for idx, (sc_key, sc_def) in enumerate(scenes):
        px0 = margin + idx * (panel_w + 40)
        py0 = header_h
        px1 = px0 + panel_w
        py1 = py0 + panel_h

        draw.rounded_rectangle([px0, py0, px1, py1], radius=16, fill=(24, 30, 42), outline=(66, 82, 108), width=2)
        draw.text((px0 + 20, py0 + 16), f"{sc_key} · {sc_def.get('label_zh', '')}", fill=(255, 255, 255), font=f_sub)
        draw.text((px0 + 20, py0 + 46), f"轴线：{sc_def.get('axis_rule', '')}", fill=(175, 190, 215), font=f_sm)

        # 内绘制平面图框 (100x100 归一化区域)
        gx0, gy0 = px0 + 48, py0 + 86
        gw, gh = panel_w - 96, panel_h - 130
        draw.rectangle([gx0, gy0, gx0 + gw, gy0 + gh], fill=(14, 18, 25), outline=(85, 105, 132), width=2)

        # 网格线
        for step in (25, 50, 75):
            vx = gx0 + int(gw * step / 100.0)
            hy = gy0 + int(gh * step / 100.0)
            draw.line([(vx, gy0), (vx, gy0 + gh)], fill=(30, 38, 52), width=1)
            draw.line([(gx0, hy), (gx0 + gw, hy)], fill=(30, 38, 52), width=1)

        def to_px(nx: float, ny: float) -> tuple[int, int]:
            return (gx0 + int(gw * nx / 100.0), gy0 + int(gh * ny / 100.0))

        # 180° 轴线虚线（如有）
        axis_line = sc_def.get("axis_line")
        if isinstance(axis_line, dict):
            ax0, ay0 = to_px(axis_line["x1"], axis_line["y1"])
            ax1, ay1 = to_px(axis_line["x2"], axis_line["y2"])
            draw.line([(ax0, ay0), (ax1, ay1)], fill=(255, 180, 64), width=2)
            draw.text(((ax0 + ax1) // 2 - 48, (ay0 + ay1) // 2 - 20), "180° 轴线", fill=(255, 200, 96), font=f_sm)

        # 家具锚点
        for furn in sc_def.get("furniture", []):
            x1, y1 = to_px(furn["x"], furn["y"])
            x2, y2 = to_px(furn["x"] + furn["w"], furn["y"] + furn["h"])
            kind = furn.get("kind", "furniture")
            fill_c = (48, 58, 76)
            out_c = (130, 152, 184)
            if kind == "window":
                fill_c = (32, 82, 118)
                out_c = (110, 200, 255)
            elif kind == "door":
                fill_c = (78, 66, 46)
                out_c = (232, 188, 108)
            elif kind == "table":
                fill_c = (68, 48, 36)
                out_c = (182, 134, 96)
            elif kind == "screen":
                fill_c = (42, 42, 74)
                out_c = (146, 146, 255)
            draw.rectangle([x1, y1, x2, y2], fill=fill_c, outline=out_c, width=2)
            draw.text((x1 + 6, y1 + 4), furn.get("label", ""), fill=(230, 236, 245), font=f_sm)

        # 机位扇区标记
        for cam in sc_def.get("cameras", []):
            cx, cy = to_px(cam["x"], cam["y"])
            ang = math.radians(float(cam.get("yaw_deg", 0)))
            fx = cx + int(math.cos(ang) * 44)
            fy = cy + int(math.sin(ang) * 44)
            draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 232, 102), outline=(20, 20, 20), width=2)
            draw.line([(cx, cy), (fx, fy)], fill=(255, 232, 102), width=3)
            draw.text((cx + 12, cy - 10), cam.get("label", ""), fill=(255, 232, 102), font=f_sm)

        # 角色落位（合并显示默认站位与动线点）
        seen_actors: dict[str, list[tuple[float, float, str, str]]] = {}
        for seg in segments:
            if seg.get("scene_group") != sc_key or seg.get("is_alt_variant"):
                continue
            for aid, pinfo in (seg.get("staged_actors") or {}).items():
                seen_actors.setdefault(aid, []).append(
                    (float(pinfo["x"]), float(pinfo["y"]), seg.get("shot_id", "")[-5:], str(pinfo.get("posture", "")))
                )

        for aid, pts in seen_actors.items():
            col = palette.get(aid, (210, 210, 210))
            if len(pts) >= 2:
                px_pts = [to_px(px, py) for px, py, _, _ in pts]
                draw.line(px_pts, fill=col, width=2)
            # 画起点或各主要停驻点
            drawn: set[tuple[int, int]] = set()
            for p_idx, (nx, ny, s_tag, posture) in enumerate(pts):
                cx, cy = to_px(nx, ny)
                key_pt = (round(nx / 4), round(ny / 4))
                if key_pt in drawn and p_idx not in (0, len(pts) - 1):
                    continue
                drawn.add(key_pt)
                r = 14 if p_idx == 0 else 11
                draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(255, 255, 255), width=2)
                lbl = f"{aid} ({s_tag}:{posture})"
                draw.text((cx + 16, cy - 10 + (p_idx % 2) * 14), lbl, fill=col, font=f_sm)

    # 底部连续性状态交接摘要条
    fy0 = header_h + panel_h + 16
    draw.rounded_rectangle([margin, fy0, W - margin, H - 20], radius=12, fill=(22, 28, 38), outline=(72, 168, 128), width=2)
    draw.text((margin + 18, fy0 + 14), "跨段状态连续性账本（Initial -> Locked End State | 0 瞬移穿帮）：", fill=(138, 240, 178), font=f_lbl)
    cur_y = fy0 + 44
    for seg in segments[:7]:
        sid = seg.get("shot_id", "")
        view = seg.get("scene_view_id", "")
        end_s = seg.get("locked_end_state", {})
        line = f"• {sid} [{view}] -> 末态: {end_s.get('summary_zh', '')}"
        draw.text((margin + 22, cur_y), line[:120], fill=(224, 232, 246), font=f_sm)
        cur_y += 20

    out_png.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_png)


def main() -> int:
    parser = argparse.ArgumentParser(description="校验 01d_staging 空间落位并生成俯视沙盘示意图")
    parser.add_argument("--staging", required=True, type=Path, help="01d_staging_epXX_v3.json 路径")
    parser.add_argument("--assets", required=True, type=Path, help="01c_assets_epXX_v3.json 路径")
    parser.add_argument("--prev-handover", type=Path, default=None, help="可选：continuity_ledger.json 或上集交接快照 JSON")
    parser.add_argument("--prev-episode", default=None, help="可选：当 --prev-handover 为总台账时指定承接的集数标识")
    parser.add_argument("--out-png", type=Path, default=None, help="可选：输出俯视平面参考图 PNG 路径")
    parser.add_argument("--font", type=Path, default=DEFAULT_FONT, help="商用中文字体路径")
    args = parser.parse_args()

    staging_doc = json.loads(args.staging.read_text(encoding="utf-8"))
    assets_doc = json.loads(args.assets.read_text(encoding="utf-8"))
    prev_handover = None
    if args.prev_handover:
        if not args.prev_handover.exists():
            print(f"[ERR] 未找到指定的 --prev-handover 文件: {args.prev_handover}", file=sys.stderr)
            return 1
        raw_prev = json.loads(args.prev_handover.read_text(encoding="utf-8"))
        prev_handover = resolve_prev_handover(raw_prev, args.prev_episode)
        if prev_handover is None:
            print("[WARN] --prev-handover 中未匹配到前序集数记录，跳过跨集校验。")

    errors, warnings = validate_staging(staging_doc, assets_doc, prev_handover=prev_handover)
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [ERR]  {e}", file=sys.stderr)

    if errors:
        print(f"[FAIL] Staging 校验失败：{len(errors)} 项冲突。", file=sys.stderr)
        return 1

    if args.out_png:
        render_staging_map(staging_doc, args.out_png, args.font)
        print(f"[OK] 已生成俯视空间沙盘总览图: {args.out_png}")

    seg_cnt = len(staging_doc.get("segment_staging", []))
    print(f"[OK] build_staging_plan 校验通过：{seg_cnt} 个段落空间落位、180°轴线与连续状态账本无异常。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
