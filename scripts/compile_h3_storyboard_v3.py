#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
V3 官方 MiniMax-H3 六段式 (Ref2VA) & 三段式 (I2VA/FL2VA) 编译器（0 CCU 本地执行）。

严格对齐 MiniMax-AI/MiniMax-H3 官方技能规范 (ref-en.txt / base-en.txt) 并吸收
ArcReel、Jellyfish、shuohao-skills、zenstory-ai 与 Miller 实战管线精华：
1. 强制校验 01c_assets + 01d_staging + 02_shotlist_v3 三位一体一致性；
2. 铁律校验：
   - 帧数公式 F = 17k + 5 <= 226 (24fps <= 9.417s) 与 TTS 时长冗余 (>= tts + 1.40s, >= chars/4.5 + 2.0s)；
   - 每个 Ref2VA 任务最多且只能绑定 1 张匹配机位角度的场景空镜母版；
   - 近景/特写 (MCU/CU/ECU) 自动路由至 768x1344 高像素面部特写板 (Char_*_Face_V3.png)；
   - 多人场景自动切换 INT8-ConvRot 防串脸；
   - 官方 ref-en.txt 六段式：retention_analysis 显式 (appears in [Shot k]) 且不含 (Sx)；
   - detailed_description 使用 [Shot 1] / [Shot 2] At MM:SS.mmm, ... + <d>[Chinese] ...</d>；
   - 严禁英文正文出现中文、角色专名拼音 (Lin Zhi/Chen Mo/Zhou Man 等) 及编辑触发词；
   - 有声近景/特写镜头强制锁定 Static Shot 固定机位保口型。
3. 同时输出 epXX_v3_g4_batch_config.json 与断点账本 epXX_v3_checkpoint.json。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

PINYIN_TAG_RE = re.compile(r"\[[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü0-9]+\]")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
D_BLOCK_RE = re.compile(r"<d>.*?</d>", re.DOTALL)
QUOTED_VISIBLE_TEXT_RE = re.compile(r'"[^"]*"')

BANNED_PROPER_NAMES_RE = re.compile(
    r"\b(?:Lin\s+Zhi|Lin\s+Zhixia|Chen\s+Mo|Zhou\s+Man|Lu\s+Zhengming|Lu\s+Zhenhua|Director\s+Wang|Vice\s+President\s+Wang|Shen\s+Yan|Lin\s+Shu)\b",
    re.IGNORECASE,
)
VALID_REROLL_REASONS = [
    "IDENTITY_DRIFT",
    "AXIS_JUMP",
    "LIP_SYNC_OR_OPEN_MOUTH",
    "MULTI_PERSON_CROSSTALK",
    "HAND_PROP_DEFORM",
    "PROP_GARBLED_TEXT",
    "PACING_STORY_CUT",
    "SHORT_ARM_CLIPPING",
    "STYLE_DRIFT_2D",
    "OTHER",
]
_TITLE_PREFIX_PAT = r"(?:Director|Manager|President|Vice\s+President|Chairman|CEO|Mr\.?|Ms\.?|Miss|Mrs\.?|Magistrate|Coroner|Inspector|Doctor|Dr\.?|Lady|Lord|Sister|Brother)"


def build_banned_proper_names_re(assets_doc: dict[str, Any] | None) -> re.Pattern[str]:
    """根据当前剧集 01c_assets 动态构建英文正文禁用的角色专名/头衔称谓正则。"""
    patterns: list[str] = [
        r"Lin\s+Zhi",
        r"Lin\s+Zhixia",
        r"Chen\s+Mo",
        r"Zhou\s+Man",
        r"Lu\s+Zhengming",
        r"Lu\s+Zhenhua",
        r"Director\s+Wang",
        r"Vice\s+President\s+Wang",
        r"Shen\s+Yan",
        r"Lin\s+Shu",
    ]
    if assets_doc:
        for ch in assets_doc.get("characters", []):
            if not isinstance(ch, dict):
                continue
            explicit: list[str] = []
            for key in ("pinyin_name", "name_en"):
                if ch.get(key):
                    explicit.append(str(ch[key]).strip())
            for item in ch.get("banned_en_names") or []:
                if item:
                    explicit.append(str(item).strip())
            for name_s in explicit:
                if len(name_s) >= 3:
                    patterns.append(r"\s+".join(re.escape(tok) for tok in name_s.split()))

            short_raw = str(ch.get("short_code") or "").strip()
            code_tok = short_raw.split("_")[0] if short_raw else ""
            if len(code_tok) >= 2 and code_tok.isalpha() and code_tok.lower() not in {"vo", "os", "lead", "char", "role", "extra"}:
                patterns.append(rf"{_TITLE_PREFIX_PAT}\s+{re.escape(code_tok)}")

    deduped = list(dict.fromkeys(patterns))
    return re.compile(r"\b(?:" + "|".join(deduped) + r")\b", re.IGNORECASE)
BANNED_EDIT_VERBS_RE = re.compile(
    r"\b(?:modify|modified|modifying|replace|replaced|replacing|remove|removed|removing|delete|deleted|deleting|extend|extended|extending)\b",
    re.IGNORECASE,
)
UNSAFE_CU_MOTION_RE = re.compile(
    r"\b(?:whip\s+pan|rapid\s+pan|fast\s+pan|fast\s+zoom|orbit|arc\s+shot|handheld\s+shake|shake\s+strongly)\b",
    re.IGNORECASE,
)
UNSAFE_CHIBI_ARM_RE = re.compile(
    r"\b(?:hands?\s+raised\s+(?:high\s+)?(?:over|above)\s+(?:the\s+)?head|"
    r"arms?\s+raised\s+(?:high\s+)?(?:over|above)\s+(?:the\s+)?head|"
    r"both\s+(?:hands?|arms?|paws?)\s+(?:high\s+)?above\s+(?:the\s+)?head|"
    r"five\s+fingers|human\s+hands)\b",
    re.IGNORECASE,
)


def strip_pinyin(text: str) -> str:
    return PINYIN_TAG_RE.sub("", text or "").strip()


def count_cjk_chars(text: str) -> int:
    clean = strip_pinyin(text)
    return len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", clean))


def is_valid_h3_frames(frames: int) -> bool:
    return 22 <= frames <= 226 and (frames - 5) >= 17 and (frames - 5) % 17 == 0


def fmt_mm_ss_mmm(sec: float) -> str:
    sec = max(0.0, float(sec))
    whole_ms = int(round(sec * 1000))
    mm = whole_ms // 60000
    ss = (whole_ms % 60000) // 1000
    mmm = whole_ms % 1000
    return f"{mm:02d}:{ss:02d}.{mmm:03d}"


def normalize_chinese_dialogue(text: str) -> str:
    """标准化对白标点并确保句末有合法终结符（对齐 ref-en.txt 5.4）。"""
    s = strip_pinyin(text).strip()
    if not s:
        return ""
    if s[-1] not in ("。", "？", "！", ".", "?", "!"):
        s += "。"
    return s


def build_asset_indexes(assets_doc: dict[str, Any]) -> tuple[dict[str, dict], dict[str, dict], dict[str, dict]]:
    char_idx: dict[str, dict] = {}
    for ch in assets_doc.get("characters", []):
        for k in (ch.get("id"), ch.get("short_code"), ch.get("name"), ch.get("at_tag")):
            if k:
                char_idx[str(k).lstrip("@#")] = ch

    scene_idx: dict[str, dict] = {}
    for sc in assets_doc.get("scenes", []):
        for k in (sc.get("id"), sc.get("name"), sc.get("at_tag")):
            if k:
                scene_idx[str(k).lstrip("@")] = sc

    prop_idx: dict[str, dict] = {}
    for pr in assets_doc.get("props", []):
        for k in (pr.get("id"), pr.get("name"), pr.get("at_tag")):
            if k:
                prop_idx[str(k).lstrip("@")] = pr

    return char_idx, scene_idx, prop_idx


def lint_english_body(
    sid: str,
    prompt_text: str,
    is_ref2va: bool,
    banned_names_re: re.Pattern[str] | None = None,
    is_3d_pet: bool = False,
) -> list[str]:
    """对最终编译生成的 MiniMax-H3 Prompt 执行官方合规扫描。"""
    errs: list[str] = []
    names_re = banned_names_re or BANNED_PROPER_NAMES_RE
    # 剥离合法的 <d>...</d> 与场景中引号内的可见汉字，检查剩余正文是否有中文泄漏
    no_d = D_BLOCK_RE.sub("<D_TAG>", prompt_text)
    no_visible_quotes = QUOTED_VISIBLE_TEXT_RE.sub("<VIS_TXT>", no_d)
    if CJK_RE.search(no_visible_quotes):
        leftovers = "".join(CJK_RE.findall(no_visible_quotes))[:24]
        errs.append(f"[{sid}] 英文提示词正文泄漏中文字符（仅允许 <d>...</d> 内出现中文）: {leftovers!r}")

    if names_re.search(no_d):
        m = names_re.search(no_d)
        errs.append(f"[{sid}] 提示词包含禁用角色专名 {m.group(0)!r}（须改用 <Subject N> 与通用外貌特征描述）。")

    if BANNED_EDIT_VERBS_RE.search(no_d):
        m = BANNED_EDIT_VERBS_RE.search(no_d)
        errs.append(f"[{sid}] 提示词包含禁用编辑触发动词 {m.group(0)!r}（ArcReel 规程禁止 modify/replace/remove/delete/extend）。")

    if is_3d_pet:
        m = UNSAFE_CHIBI_ARM_RE.search(no_d)
        if m:
            errs.append(
                f"[{sid}] 3D 萌宠短手防穿模违规：禁止出现 {m.group(0)!r}（请改用 'balanced atop head'、'hugging against chest' 或 'clamped in beak'）。"
            )

    if is_ref2va:
        # 检验官方六段式顺序及 retention_analysis 不含 (S1) 等说话人标记
        required_headers = (
            "subject_definitions:",
            "summary:",
            "retention_analysis:",
            "detailed_description:",
            "overall_soundscape:",
            "non_diegetic_music:",
        )
        last_pos = -1
        for hdr in required_headers:
            pos = prompt_text.find(hdr)
            if pos <= last_pos:
                errs.append(f"[{sid}] Ref2VA 缺少或乱序官方章节头 {hdr!r}")
                break
            last_pos = pos

        if "retention_analysis:" in prompt_text and "detailed_description:" in prompt_text:
            ret_block = prompt_text.split("retention_analysis:", 1)[1].split("detailed_description:", 1)[0]
            if re.search(r"\(S\d+\)", ret_block):
                errs.append(f"[{sid}] retention_analysis 违反官方 ref-en.txt 5.4 红线：禁止写入 (Sx) 编号。")
    else:
        for hdr in ("integrated_multimodal_description:", "overall_soundscape:", "non_diegetic_music:"):
            if hdr not in prompt_text:
                errs.append(f"[{sid}] I2VA/FL2VA 缺少官方章节头 {hdr!r}")

    return errs


def compile_ref2va_segment(
    seg: dict[str, Any],
    series_root: Path,
    char_idx: dict[str, dict],
    scene_idx: dict[str, dict],
    prop_idx: dict[str, dict],
    durations_map: dict[str, Any],
    staging_seg: dict[str, Any] | None,
    project_meta: dict[str, Any],
) -> tuple[list[str], list[str], dict[str, Any]]:
    errors: list[str] = []
    warnings: list[str] = []
    is_anime = bool(project_meta.get("_is_anime", False))
    is_3d_pet = bool(project_meta.get("_is_3d_pet", False))
    sid = seg["shot_id"]
    fps = int(seg.get("fps", 24))
    h3_frames = int(seg["h3_frames"])
    gen_dur_s = round(h3_frames / float(fps), 3)

    # 1. 场景单角度图唯一性检查
    scene_views = seg.get("scene_view_ids")
    if isinstance(scene_views, list) and len(scene_views) != 1:
        errors.append(f"[{sid}] Ref2VA 单任务只能绑定 1 张场景图，当前 scene_view_ids={scene_views}")
    scene_view_id = str(seg.get("scene_view_id") or seg.get("scene_id") or "").lstrip("@")
    if staging_seg and staging_seg.get("scene_view_id") and str(staging_seg["scene_view_id"]) != scene_view_id:
        errors.append(
            f"[{sid}] shotlist scene_view_id={scene_view_id!r} 与 01d_staging={staging_seg['scene_view_id']!r} 不一致。"
        )
    scene_obj = scene_idx.get(scene_view_id)
    if not scene_obj:
        errors.append(f"[{sid}] 未找到 scene_view_id={scene_view_id!r}。")
        return errors, warnings, {}

    # 2. 确定性构建 ref_images 与 <Subject N> 注册表
    ref_images_list: list[dict[str, Any]] = []
    subj_defs: list[str] = []
    ret_lines: list[str] = []

    char_subj_map: dict[str, str] = {}   # canonical char id -> "<Subject N>"
    char_pic_map: dict[str, str] = {}    # canonical char id -> "<Picture k>"
    prop_subj_map: dict[str, str] = {}
    subj_counter = 0
    pic_counter = 0

    use_face_plates = bool(seg.get("use_face_plates", False))
    char_ids = [str(c).lstrip("@#") for c in (seg.get("character_ids") or [])]

    # 先确定哪些角色是发言者，分配全局 (S1), (S2) ...（仅针对交由 H3 原生音频触发或画外声的角色）
    turns = seg.get("dialogue_turns") or []
    native_turns = [t for t in turns if not t.get("post_only", False)]
    speaker_sid_map: dict[str, str] = {}  # canonical char_id -> "(S1)"
    speaker_order: list[str] = []
    for t in native_turns:
        cid = str(t.get("speaker_key", "")).lstrip("@#")
        if cid and cid not in speaker_sid_map:
            idx = len(speaker_order) + 1
            speaker_sid_map[cid] = f"(S{idx})"
            speaker_order.append(cid)

    # 注册出镜角色 -> ref_image + <Subject N>
    subshots = seg.get("subshots") or []
    if not subshots:
        errors.append(f"[{sid}] 缺少 subshots 多子镜头数组。")
        return errors, warnings, {}

    # 预先统计每个主体出现在哪些 [Shot k]
    char_shot_appearances: dict[str, list[str]] = {cid: [] for cid in char_ids}
    prop_ids = [str(p).lstrip("@") for p in (seg.get("prop_ids") or [])]
    prop_shot_appearances: dict[str, list[str]] = {pid: [] for pid in prop_ids}

    for s_idx, ss in enumerate(subshots, start=1):
        shot_tag = f"[Shot {s_idx}]"
        on_screen_chars = [str(x).lstrip("@#") for x in (ss.get("on_screen_char_ids") or [])]
        for cid in on_screen_chars:
            if cid in char_shot_appearances:
                char_shot_appearances[cid].append(shot_tag)
            else:
                errors.append(f"[{sid}] {shot_tag} 出现了未在段落 character_ids 注册的演员 {cid!r}。")
        for pid in [str(x).lstrip("@") for x in (ss.get("on_screen_prop_ids") or [])]:
            if pid in prop_shot_appearances:
                prop_shot_appearances[pid].append(shot_tag)

    for cid in char_ids:
        ch = char_idx.get(cid)
        if not ch:
            errors.append(f"[{sid}] 角色 {cid!r} 未在 01c_assets 中定义。")
            continue
        # 选择正面锚点或胸上面部特写板
        rel_img = (
            ch.get("face_path_768x1344")
            if (use_face_plates and ch.get("face_path_768x1344"))
            else ch.get("front_path_768x1344")
        )
        if not rel_img or not (series_root / rel_img).exists():
            errors.append(f"[{sid}] 角色 {cid} 缺少有效 768x1344 资产图: {rel_img}")
            continue
        pic_counter += 1
        subj_counter += 1
        pic_tok = f"<Picture {pic_counter}>"
        subj_tok = f"<Subject {subj_counter}>"
        char_pic_map[cid] = pic_tok
        char_subj_map[cid] = subj_tok

        ref_images_list.append(
            {
                "slot": f"ref_image_{pic_counter - 1}",
                "picture_token": pic_tok,
                "asset_type": "character_face" if (use_face_plates and ch.get("face_path_768x1344")) else "character_front",
                "asset_id": ch["id"],
                "path_768x1344": rel_img,
            }
        )
        sx = speaker_sid_map.get(cid, "")
        sx_suffix = f" {sx}" if sx else ""
        generic_desc = ch.get("generic_desc_en", ch.get("appearance_en", "adult professional character"))
        apps = char_shot_appearances.get(cid) or ["[Shot 1]"]
        app_str = ", ".join(apps)
        if is_3d_pet:
            subj_defs.append(
                f"{subj_tok}{sx_suffix} is {generic_desc}, whose exact species silhouette, fur or feather palette, expressive eyes, and signature accessory match {pic_tok}."
            )
            ret_lines.append(
                f"{subj_tok} (appears in {app_str}): fully_preserved - stylized 3D CGI proportions, plush fur or feather shading, expressive eye highlights, and exact signature accessory from {pic_tok} remain strictly consistent across {app_str}."
            )
        else:
            subj_defs.append(f"{subj_tok}{sx_suffix} is {generic_desc}, whose exact face, hair, and wardrobe match {pic_tok}.")
            texture_clause = "crisp 2D cel-shaded linework" if is_anime else "skin microtexture"
            ret_lines.append(
                f"{subj_tok} (appears in {app_str}): fully_preserved - facial identity, hairstyle, {texture_clause}, and exact wardrobe from {pic_tok} remain strictly consistent across {app_str}."
            )

    # 注册出镜道具 -> ref_image + <Subject N>
    for pid in prop_ids:
        pr = prop_idx.get(pid)
        if not pr:
            errors.append(f"[{sid}] 道具 {pid!r} 未在 01c_assets 中定义。")
            continue
        rel_img = pr.get("path_768x1344")
        if not rel_img or not (series_root / rel_img).exists():
            errors.append(f"[{sid}] 道具 {pid} 缺少有效 768x1344 资产图: {rel_img}")
            continue
        pic_counter += 1
        subj_counter += 1
        pic_tok = f"<Picture {pic_counter}>"
        subj_tok = f"<Subject {subj_counter}>"
        prop_subj_map[pid] = subj_tok
        ref_images_list.append(
            {
                "slot": f"ref_image_{pic_counter - 1}",
                "picture_token": pic_tok,
                "asset_type": "prop",
                "asset_id": pr["id"],
                "path_768x1344": rel_img,
            }
        )
        phys_dim = pr.get("physical_dimensions_en", "compact realistic physical size")
        prop_desc = pr.get("appearance_en", "clean physical prop with no garbled text")
        subj_defs.append(f"{subj_tok} is the key prop from {pic_tok} ({phys_dim}): {prop_desc}.")
        apps = prop_shot_appearances.get(pid) or ["[Shot 1]"]
        app_str = ", ".join(apps)
        ret_lines.append(
            f"{subj_tok} (appears in {app_str}): fully_preserved - exact real-world scale ({phys_dim}), material finish, and clean surface details from {pic_tok} are preserved."
        )

    # 注册唯一场景背景 -> 1 张 ref_image + <Subject E>
    sc_rel = scene_obj.get("path_768x1344")
    if not sc_rel or not (series_root / sc_rel).exists():
        errors.append(f"[{sid}] 场景 {scene_view_id} 缺少有效 768x1344 空镜图: {sc_rel}")
        return errors, warnings, {}
    pic_counter += 1
    subj_counter += 1
    sc_pic_tok = f"<Picture {pic_counter}>"
    sc_subj_tok = f"<Subject {subj_counter}>"
    ref_images_list.append(
        {
            "slot": f"ref_image_{pic_counter - 1}",
            "picture_token": sc_pic_tok,
            "asset_type": "environment_single_angle",
            "asset_id": scene_obj["id"],
            "path_768x1344": sc_rel,
        }
    )
    sc_desc_en = scene_obj.get("spatial_en", "empty corporate architectural interior")
    env_type = str(scene_obj.get("environment_type", "")).strip().lower()
    _desc_low = sc_desc_en.lower()
    _outdoor_kw = (
        "savanna", "outdoor", "landscape", "canyon", "river", "sky", "meadow",
        "forest", "cliff", "desert", "beach", "mountain", "plain", "grassland",
        "wilderness", "courtyard", "street", "sunlit exterior",
    )
    _indoor_kw = (
        "office", "room", "apartment", "kitchen", "lobby", "interior",
        "hallway", "bedroom", "studio", "living room", "conference",
    )
    is_outdoor_env = (
        env_type == "outdoor"
        or bool(scene_obj.get("is_outdoor"))
        or (
            env_type != "indoor"
            and any(k in _desc_low for k in _outdoor_kw)
            and not any(k in _desc_low for k in _indoor_kw)
        )
    )
    all_shot_tags = ", ".join(f"[Shot {i}]" for i in range(1, len(subshots) + 1))
    if is_outdoor_env:
        subj_defs.append(
            f"{sc_subj_tok} is the wide open sunlit natural outdoor landscape environment defined by {sc_pic_tok}: {sc_desc_en}. "
            "Strictly 100% open-air sunlit exterior wilderness under wide natural open sky, rocky canyon terrain, dust trails, and savanna foliage."
        )
        ret_lines.append(
            f"{sc_subj_tok} (appears in {all_shot_tags}): fully_preserved - single-angle outdoor landscape horizon, open sky, terrain contours, boulders, acacia foliage, and natural sunlight direction from {sc_pic_tok} remain strictly locked outdoors."
        )
    else:
        subj_defs.append(
            f"{sc_subj_tok} is the empty architectural room setting and natural lighting environment defined by {sc_pic_tok}: {sc_desc_en}."
        )
        ret_lines.append(
            f"{sc_subj_tok} (appears in {all_shot_tags}): fully_preserved - single-angle architectural layout, wall finish, furniture positions, and side-key light direction from {sc_pic_tok} remain locked."
        )

    # 注册非画内人物的画外音 speaker (例如 LU_VO, WANG_VO) 以及所有 <Audio N>
    offscreen_speaker_desc: dict[str, str] = {}
    ref_audios_list: list[dict[str, Any]] = []
    audio_map: dict[str, str] = {}  # canonical char_id -> "<Audio M>"

    for a_idx, cid in enumerate(speaker_order, start=1):
        ch = char_idx.get(cid)
        if not ch:
            errors.append(f"[{sid}] 说话人 {cid!r} 未在 01c_assets 中定义。")
            continue
        voice_rel = ch.get("voice_seed_32k")
        if not voice_rel or not (series_root / voice_rel).exists():
            errors.append(f"[{sid}] 说话人 {cid} 缺少 32kHz Stereo 声纹种子: {voice_rel}")
            continue
        au_tok = f"<Audio {a_idx}>"
        sx = speaker_sid_map[cid]
        audio_map[cid] = au_tok
        ref_audios_list.append(
            {
                "slot": f"ref_audio_{a_idx - 1}",
                "audio_token": au_tok,
                "speaker_id": sx,
                "character_id": cid,
                "voice_seed_rel": voice_rel,
            }
        )
        if cid in char_subj_map:
            subj_defs.append(
                f"{au_tok} is the clean 32kHz voice-timbre reference for {char_subj_map[cid]} {sx}."
            )
            ret_lines.append(
                f"{au_tok}: reference - guides vocal timbre and natural pacing for {char_subj_map[cid]} without copying seed words."
            )
        else:
            vdesc = ch.get("offscreen_voice_desc_en", "an off-screen phone caller with a tense, urgent voice")
            offscreen_speaker_desc[cid] = vdesc
            subj_defs.append(
                f"{au_tok} is the 32kHz voice-timbre reference for {vdesc} {sx}."
            )
            ret_lines.append(
                f"{au_tok}: reference - guides off-screen vocal timbre and natural pacing without copying seed words."
            )

    # 3. 检查对白时序、Static Shot 特写约束，组装 detailed_description
    if is_3d_pet:
        default_lighting_lock = (
            "The video is in a Pixar-grade stylized 3D CGI cute pet animation style with soft tactile plush fur, "
            "rounded 3-head-tall chibi proportions, warm 45-degree sunlit studio global illumination, "
            "crisp eye catchlights, and zero 2D flat illustration look."
        )
    elif is_anime:
        default_lighting_lock = (
            "The video is in a 2D Neo-Guochao cel-shaded impasto anime style, lit by 45-degree warm vermilion lantern sidelight and cool lapis-blue rain shadow."
        )
    else:
        default_lighting_lock = (
            "The video is in a live-action vertical cinema drama style shot on ARRI Alexa Mini LF with 45-degree cool overcast window side-key lighting from screen-right and crisp eye catchlights."
        )
    lighting_lock_en = seg.get("lighting_lock_en", default_lighting_lock)
    shot_texts: list[str] = []
    turn_lookup = {int(t["turn_index"]): t for t in turns if "turn_index" in t}
    spoken_turn_indices_emitted: set[int] = set()

    for s_idx, ss in enumerate(subshots, start=1):
        t_cut = float(ss.get("start_s", 0.0))
        scale = str(ss.get("scale", "MCU")).upper()
        cam_en = ss.get("camera_motion_en", "The camera holds a static shot")
        vis_en = ss.get("visual_action_en", "")
        turn_indices = [int(x) for x in (ss.get("dialogue_turn_indices") or [])]

        # 检查有声近景/特写镜头是否错误使用了剧烈运镜
        has_onscreen_speech = any(
            turn_lookup.get(ti, {}).get("vocal_mode", "ON_SCREEN") == "ON_SCREEN"
            and not turn_lookup.get(ti, {}).get("post_only", False)
            for ti in turn_indices
        )
        if has_onscreen_speech and scale in ("CU", "MCU", "ECU"):
            if UNSAFE_CU_MOTION_RE.search(cam_en) or "static" not in cam_en.lower():
                errors.append(
                    f"[{sid}] [Shot {s_idx}] ({scale}) 为在画说话特写镜头，必须锁定 Static Shot（当前 camera_motion_en={cam_en!r}）。"
                )

        # 替换模板占位符 {{SUBJ:CID}}, {{PROP:PID}}, {{SCENE}}, {{SP:CID}} 等（如果有），同时拼接台词
        resolved_vis = vis_en
        for cid, stok in char_subj_map.items():
            resolved_vis = resolved_vis.replace(f"{{{{{cid}}}}}", stok)
        for pid, ptok in prop_subj_map.items():
            resolved_vis = resolved_vis.replace(f"{{{{{pid}}}}}", ptok)
        resolved_vis = resolved_vis.replace("{{SCENE}}", sc_subj_tok)

        # 生成标准 [Shot k] 前缀
        if s_idx == 1:
            prefix = f"[Shot 1] {resolved_vis.strip()}"
        else:
            prefix = f"[Shot {s_idx}] At {fmt_mm_ss_mmm(t_cut)}, {resolved_vis.strip()}"

        # 追加运镜（如未在 visual_action_en 内自然写出）
        if cam_en and cam_en.lower() not in resolved_vis.lower():
            prefix = prefix.rstrip(".") + f". {cam_en.rstrip('.')}."

        # 拼接本子镜头内激活的原生对白 / VO / 静默闭唇句
        speech_clauses: list[str] = []
        for ti in turn_indices:
            t_obj = turn_lookup.get(ti)
            if not t_obj:
                errors.append(f"[{sid}] [Shot {s_idx}] 引用了不存在的 dialogue_turn index={ti}")
                continue
            spoken_turn_indices_emitted.add(ti)
            if t_obj.get("post_only", False):
                continue
            cid = str(t_obj["speaker_key"]).lstrip("@#")
            sx = speaker_sid_map.get(cid, "(S1)")
            au = audio_map.get(cid, "<Audio 1>")
            vmode = t_obj.get("vocal_mode", "ON_SCREEN")
            line_clean = normalize_chinese_dialogue(t_obj["dialogue_zh"])
            delivery_en = t_obj.get("delivery_en", "with crisp, measured restraint")

            mouth_lock = "mouth/beak remains naturally closed" if is_3d_pet else "lips remain completely closed"
            if vmode == "VO_INNER":
                # 画中人物闭嘴 + off-screen voiceover
                s_ref = char_subj_map.get(cid, "the character")
                speech_clauses.append(
                    f"{s_ref} {sx} says in an off-screen voiceover ({delivery_en}, guided by {au}): "
                    f"<d>[Chinese] {line_clean}</d> while {s_ref}'s {mouth_lock}."
                )
            elif vmode == "OS_PHONE":
                # 不在画电话免提 / 画外人声
                s_ref = char_subj_map.get(cid) or offscreen_speaker_desc.get(cid, "the urgent off-screen caller")
                silent_onscreen = [
                    char_subj_map[c]
                    for c in (ss.get("on_screen_char_ids") or [])
                    if c in char_subj_map
                ]
                closed_clause = (
                    f" while {' and '.join(silent_onscreen)}'s {mouth_lock}"
                    if silent_onscreen
                    else ""
                )
                os_prefix = str(t_obj.get("os_channel_en") or "Through the phone speaker").rstrip(", ")
                speech_clauses.append(
                    f"{os_prefix}, {s_ref} {sx} says in an off-screen voiceover ({delivery_en}, guided by {au}): "
                    f"<d>[Chinese] {line_clean}</d>{closed_clause}."
                )
            else:
                # 在画开口说话
                s_ref = char_subj_map.get(cid, "<Subject 1>")
                if ss.get("continues_from_prev", False):
                    speech_clauses.append(
                        f"<scenetrans> {s_ref} {sx} continues seamlessly across the cut, saying ({delivery_en}, guided by {au}): "
                        f"<d>[Chinese] {line_clean}</d>"
                    )
                else:
                    speech_clauses.append(
                        f"{s_ref} {sx} speaks ({delivery_en}, guided by {au}): <d>[Chinese] {line_clean}</d>"
                    )

        # 若本子镜头无任何在画开口台词，显式锁定所有在画角色闭唇/闭喙（除非显式开启 allow_open_mouth_expression）
        allow_open_mouth = bool(ss.get("allow_open_mouth_expression", False))
        mouth_lock = "mouth/beak remains naturally closed" if is_3d_pet else "lips remain completely closed"
        on_screen_all = [char_subj_map[c] for c in (ss.get("on_screen_char_ids") or []) if c in char_subj_map]
        any_onscreen_speaker = {
            str(turn_lookup[ti]["speaker_key"]).lstrip("@#")
            for ti in turn_indices
            if ti in turn_lookup and turn_lookup[ti].get("vocal_mode", "ON_SCREEN") == "ON_SCREEN" and not turn_lookup[ti].get("post_only", False)
        }
        silent_listeners = [char_subj_map[c] for c in (ss.get("on_screen_char_ids") or []) if c in char_subj_map and c not in any_onscreen_speaker]
        if not allow_open_mouth:
            if silent_listeners and not any(turn_lookup.get(ti, {}).get("vocal_mode") in ("VO_INNER", "OS_PHONE") for ti in turn_indices):
                speech_clauses.append(
                    f"During this shot, {' and '.join(silent_listeners)}'s {mouth_lock}."
                )
            elif on_screen_all and not speech_clauses:
                speech_clauses.append(
                    f"{' and '.join(on_screen_all)}'s {mouth_lock} throughout this silent beat."
                )

        block_txt = prefix + (" " + " ".join(speech_clauses) if speech_clauses else "")
        shot_texts.append(block_txt)

    # 确认没有漏掉 dialogue_turns
    missing_turns = [int(t["turn_index"]) for t in turns if int(t["turn_index"]) not in spoken_turn_indices_emitted]
    if missing_turns:
        errors.append(f"[{sid}] 以下 dialogue_turns 未被任何子镜头认领: {missing_turns}")

    summary_prefix = "[reference generation + audio reference]" if ref_audios_list else "[reference generation]"
    summary_en = seg.get("summary_en", f"Vertical 9:16 multi-subshot drama scene set in {sc_subj_tok}.")

    default_soundscape = (
        "Warm cozy sunlit domestic interior room tone with playful tactile paw pats, soft fabric rustle, and crisp cartoon foley."
        if is_3d_pet
        else (
            "Clean antique wooden interior ambiance with subtle fabric rustle and crisp mechanical clicks."
            if is_anime
            else "Clean indoor corporate conference room tone with subtle clothing rustle and paper handling."
        )
    )
    h3_structured_prompt = (
        "subject_definitions:\n"
        + "\n".join(subj_defs)
        + "\n\nsummary:\n"
        + f"{summary_prefix} {summary_en}\n\n"
        + "retention_analysis:\n"
        + "\n".join(ret_lines)
        + "\n\ndetailed_description:\n"
        + lighting_lock_en.strip()
        + "\n"
        + "\n".join(shot_texts)
        + "\n\noverall_soundscape:\n"
        + seg.get("soundscape_en", default_soundscape).strip()
        + "\n\nnon_diegetic_music:\nN/A"
    )

    precision_mode = "INT8-ConvRot" if (len(char_ids) >= 2 or seg.get("force_int8_convrot", False)) else "NVFP4"
    compiled = _assemble_task_payload(
        seg, sid, fps, h3_frames, gen_dur_s, precision_mode, ref_images_list, ref_audios_list, h3_structured_prompt, durations_map, project_meta
    )
    return errors, warnings, compiled


def compile_fl2va_segment(
    seg: dict[str, Any],
    series_root: Path,
    char_idx: dict[str, dict],
    durations_map: dict[str, Any],
    project_meta: dict[str, Any],
) -> tuple[list[str], list[str], dict[str, Any]]:
    """按照 base-en.txt 规范编译 I2VA（单首帧）或 FL2VA（首尾双帧）三段式提示词。"""
    errors: list[str] = []
    warnings: list[str] = []
    is_anime = bool(project_meta.get("_is_anime", False))
    is_3d_pet = bool(project_meta.get("_is_3d_pet", False))
    sid = seg["shot_id"]
    fps = int(seg.get("fps", 24))
    h3_frames = int(seg["h3_frames"])
    gen_dur_s = round(h3_frames / float(fps), 3)

    f0_rel = seg.get("first_frame_rel")
    f_last_rel = seg.get("last_frame_rel")
    if not f0_rel or not (series_root / f0_rel).exists():
        errors.append(f"[{sid}] FL2VA/I2VA 缺少有效首帧 first_frame_rel={f0_rel!r}")
        return errors, warnings, {}

    ref_images_list: list[dict[str, Any]] = [
        {
            "slot": "ref_image_0",
            "picture_token": "<Picture 1>",
            "asset_type": "first_frame",
            "asset_id": f"{sid}_f0",
            "path_768x1344": f0_rel,
        }
    ]
    subshots = seg.get("subshots") or [{"visual_action_en": seg.get("motion_desc_en", ""), "dialogue_turn_indices": []}]
    if f_last_rel:
        if not (series_root / f_last_rel).exists():
            errors.append(f"[{sid}] 声明了 last_frame_rel={f_last_rel!r} 但文件不存在。")
            return errors, warnings, {}
        ref_images_list.append(
            {
                "slot": "ref_image_1",
                "picture_token": "<Picture 2>",
                "asset_type": "last_frame",
                "asset_id": f"{sid}_f_last",
                "path_768x1344": f_last_rel,
            }
        )
        n_shots = len(subshots)
        align_line = (
            f"How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; "
            f"Picture 2 (from Shot {n_shots}) aligns with the {gen_dur_s:.2f}-second mark of the target video."
        )
    else:
        align_line = (
            "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced."
        )

    # 如有声纹辅助（例如 SEG06 或 SEG09 免提电话）
    turns = seg.get("dialogue_turns") or []
    native_turns = [t for t in turns if not t.get("post_only", False)]
    ref_audios_list: list[dict[str, Any]] = []
    speaker_sid_map: dict[str, str] = {}
    for t in native_turns:
        cid = str(t["speaker_key"]).lstrip("@#")
        if cid not in speaker_sid_map:
            ch = char_idx.get(cid)
            if ch and ch.get("voice_seed_32k") and (series_root / ch["voice_seed_32k"]).exists():
                idx = len(ref_audios_list) + 1
                speaker_sid_map[cid] = f"(S{idx})"
                ref_audios_list.append(
                    {
                        "slot": f"ref_audio_{idx - 1}",
                        "audio_token": f"<Audio {idx}>",
                        "speaker_id": f"(S{idx})",
                        "character_id": cid,
                        "voice_seed_rel": ch["voice_seed_32k"],
                    }
                )

    turn_lookup = {int(t["turn_index"]): t for t in turns if "turn_index" in t}
    shot_lines: list[str] = []
    for s_idx, ss in enumerate(subshots, start=1):
        t_cut = float(ss.get("start_s", 0.0))
        motion_en = (ss.get("visual_action_en") or "").strip()
        cam_en = (ss.get("camera_motion_en") or "").strip()
        if is_3d_pet:
            style_prefix = "Pixar-grade stylized 3D CGI cute pet animation, soft tactile plush fur, cinematic"
        elif is_anime:
            style_prefix = "2D cel-shaded impasto anime, cinematic"
        else:
            style_prefix = "Live-action, cinematic"
        if s_idx == 1:
            line = f"[Shot 1] {style_prefix}, {motion_en}"
        else:
            line = f"[Shot {s_idx}] At {fmt_mm_ss_mmm(t_cut)}, {motion_en}"
        if cam_en and cam_en.lower() not in line.lower():
            line = line.rstrip(".") + f". {cam_en.rstrip('.')}."
        for ti in (ss.get("dialogue_turn_indices") or []):
            t_obj = turn_lookup.get(int(ti))
            if t_obj and not t_obj.get("post_only", False):
                cid = str(t_obj["speaker_key"]).lstrip("@#")
                sx = speaker_sid_map.get(cid, "(S1)")
                vmode = t_obj.get("vocal_mode", "ON_SCREEN")
                d_txt = normalize_chinese_dialogue(t_obj["dialogue_zh"])
                if vmode in ("VO_INNER", "OS_PHONE"):
                    os_via = str(t_obj.get("os_via_en") or "via phone speaker").strip()
                    line += f" An off-screen voice {sx} speaks {os_via}: <d>[Chinese] {d_txt}</d>"
                else:
                    line += f" The speaker {sx} says firmly: <d>[Chinese] {d_txt}</d>"
        shot_lines.append(line)

    default_fl_soundscape = (
        "Crisp bouncy cartoon foley impacts, playful paw taps, and warm sunlit home interior room tone."
        if is_3d_pet
        else (
            "Crisp antique bronze mechanism clicks and rain-lit wooden hall room tone."
            if is_anime
            else "Crisp tactile paper and metal badge impacts with clean indoor corporate room tone."
        )
    )
    h3_structured_prompt = (
        f"{align_line}\n\n"
        + "integrated_multimodal_description: "
        + " ".join(shot_lines)
        + "\n\noverall_soundscape: "
        + seg.get("soundscape_en", default_fl_soundscape).strip()
        + "\n\nnon_diegetic_music: N/A"
    )

    compiled = _assemble_task_payload(
        seg, sid, fps, h3_frames, gen_dur_s, "FP8_FL2VA", ref_images_list, ref_audios_list, h3_structured_prompt, durations_map, project_meta
    )
    return errors, warnings, compiled


def _assemble_task_payload(
    seg: dict[str, Any],
    sid: str,
    fps: int,
    h3_frames: int,
    gen_dur_s: float,
    precision_mode: str,
    ref_images: list[dict[str, Any]],
    ref_audios: list[dict[str, Any]],
    h3_structured_prompt: str,
    durations_map: dict[str, Any],
    project_meta: dict[str, Any],
) -> dict[str, Any]:
    turns = seg.get("dialogue_turns") or []
    all_text = "".join(t.get("dialogue_zh", "") for t in turns)
    cjk_chars = count_cjk_chars(all_text)
    tts_rec = durations_map.get(sid)
    tts_s = float(tts_rec.get("duration_s", 0.0)) if isinstance(tts_rec, dict) else float(tts_rec or 0.0)
    ep_dir = project_meta.get("episode_dir_name", "ep01_v3")
    return {
        "shot_id": sid,
        "shot_title": seg.get("shot_title", sid),
        "beat_tag": seg.get("beat_tag", ""),
        "segment_tier": seg.get("segment_tier", "NARRATIVE"),
        "scene_group": seg.get("scene_group", ""),
        "scene_view_id": seg.get("scene_view_id", ""),
        "subshot_count": len(seg.get("subshots") or []),
        "seed": int(seg.get("seed", 2026112000)),
        "g4_engine_tier": seg.get("g4_engine_tier", "H3_SINGULARITY_REF2VA"),
        "precision_mode": precision_mode,
        "use_face_plates": bool(seg.get("use_face_plates", False)),
        "latent_second_pass": bool(seg.get("latent_second_pass", False)),
        "disable_human_realism_lora": bool(project_meta.get("_is_3d_pet", False) or project_meta.get("_is_anime", False)),
        "bound_char_keys": [str(c).lstrip("@#") for c in (seg.get("character_ids") or [])],
        "width": int(seg.get("width", 768)),
        "height": int(seg.get("height", 1344)),
        "fps": fps,
        "frames": h3_frames,
        "gen_duration_s": gen_dur_s,
        "dialogue_cjk_chars": cjk_chars,
        "tts_duration_s": round(tts_s, 3),
        "ref_images": ref_images,
        "ref_audios": ref_audios,
        "first_frame_local": seg.get("first_frame_rel"),
        "last_frame_local": seg.get("last_frame_rel"),
        "dry_audio_local": tts_rec.get("path_rel") if isinstance(tts_rec, dict) else None,
        "l_cut_plan": seg.get("l_cut_plan"),
        "output_mp4_local": f"02_episodes/{ep_dir}/renders/{sid}.mp4",
        "av_latent_local": f"02_episodes/{ep_dir}/latents/{sid}.pt",
        "h3_structured_prompt": h3_structured_prompt,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="校验并编译 V3 官方 MiniMax-H3 六段式/三段式分镜工程")
    parser.add_argument("--series-root", required=True, type=Path, help="剧集根目录")
    parser.add_argument("--shotlist", required=True, type=Path, help="02_shotlist_epXX_v3.json 路径")
    parser.add_argument("--assets", required=True, type=Path, help="01c_assets_epXX_v3.json 路径")
    parser.add_argument("--staging", required=True, type=Path, help="01d_staging_epXX_v3.json 路径")
    parser.add_argument("--durations", type=Path, default=None, help="可选 TTS 实测 durations.json 路径")
    parser.add_argument("--out-batch", type=Path, default=None, help="输出 epXX_v3_g4_batch_config.json 路径")
    parser.add_argument("--out-checkpoint", type=Path, default=None, help="输出 epXX_v3_checkpoint.json 路径")
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()

    series_root = args.series_root.resolve()
    shotlist_doc = json.loads(args.shotlist.read_text(encoding="utf-8"))
    assets_doc = json.loads(args.assets.read_text(encoding="utf-8"))
    staging_doc = json.loads(args.staging.read_text(encoding="utf-8"))
    durations_map = json.loads(args.durations.read_text(encoding="utf-8")) if args.durations and args.durations.exists() else {}

    char_idx, scene_idx, prop_idx = build_asset_indexes(assets_doc)
    dynamic_names_re = build_banned_proper_names_re(assets_doc)
    staging_by_sid = {s["shot_id"]: s for s in (staging_doc.get("segment_staging") or [])}
    project_meta = dict(shotlist_doc.get("project_meta", {}))
    style_preset_low = str(assets_doc.get("style_preset_global", "")).lower()
    vstyle_low = str(project_meta.get("visual_style_mode", "")).lower()
    project_meta["_is_3d_pet"] = (
        any(k in style_preset_low for k in ("3d_pet", "3d pet", "pixar", "plush", "chibi 3d", "3d cgi"))
        or vstyle_low in ("3d_pet_cgi", "3d_pet", "3d_cgi")
    )
    project_meta["_is_anime"] = (
        not project_meta["_is_3d_pet"]
        and ("anime" in style_preset_low or vstyle_low in ("2d_anime", "anime", "3d_anime"))
    )

    all_errors: list[str] = []
    all_warnings: list[str] = []
    compiled_tasks: list[dict[str, Any]] = []

    for seg in shotlist_doc.get("segments", []):
        sid = seg.get("shot_id", "UNKNOWN")
        fps = int(seg.get("fps", 24))
        h3_frames = int(seg.get("h3_frames", 0))
        if not is_valid_h3_frames(h3_frames):
            all_errors.append(f"[{sid}] h3_frames={h3_frames} 不满足 F=17k+5 且 <=226")
            continue

        gen_dur_s = round(h3_frames / float(fps), 3)
        turns = seg.get("dialogue_turns") or []
        spoken_chars = count_cjk_chars("".join(t.get("dialogue_zh", "") for t in turns))
        tts_rec = durations_map.get(sid)
        tts_s = float(tts_rec.get("duration_s", 0.0)) if isinstance(tts_rec, dict) else float(tts_rec or 0.0)
        if spoken_chars > 0:
            min_by_chars = round(spoken_chars / 4.5 + 2.0, 2)
            if gen_dur_s < min_by_chars:
                all_errors.append(f"[{sid}] gen_dur_s={gen_dur_s}s < 字数下限 {min_by_chars}s ({spoken_chars} 字)")
        if tts_s > 0:
            if gen_dur_s < tts_s + 1.40:
                all_errors.append(f"[{sid}] gen_dur_s={gen_dur_s}s < tts_s + 1.40s ({tts_s + 1.40:.2f}s)")

        engine = seg.get("g4_engine_tier", "H3_SINGULARITY_REF2VA")
        if engine == "H3_FL2VA_I2V":
            errs, warns, task = compile_fl2va_segment(seg, series_root, char_idx, durations_map, project_meta)
        else:
            errs, warns, task = compile_ref2va_segment(
                seg, series_root, char_idx, scene_idx, prop_idx, durations_map, staging_by_sid.get(sid), project_meta
            )
        all_errors.extend(errs)
        all_warnings.extend(warns)
        if task:
            all_errors.extend(
                lint_english_body(
                    sid,
                    task["h3_structured_prompt"],
                    is_ref2va=(engine != "H3_FL2VA_I2V"),
                    banned_names_re=dynamic_names_re,
                    is_3d_pet=bool(project_meta.get("_is_3d_pet", False)),
                )
            )
            compiled_tasks.append(task)

    main_tasks = [t for t in compiled_tasks if not t["shot_id"].endswith("_ALT_B")]
    total_subshots = sum(t["subshot_count"] for t in main_tasks)
    main_dur = round(sum(t["gen_duration_s"] for t in main_tasks), 2)
    est_ccu = 0.0
    for t in compiled_tasks:
        if t["g4_engine_tier"] == "H3_FL2VA_I2V":
            est_ccu += 0.40
        else:
            est_ccu += 0.78 if t["precision_mode"] == "INT8-ConvRot" else 0.56
        if t.get("latent_second_pass"):
            est_ccu += 0.22
    est_ccu = round(est_ccu, 2)

    print(
        f"[CompileV3] Tasks={len(compiled_tasks)} (Main={len(main_tasks)}, Subshots={total_subshots}, "
        f"MainDur={main_dur}s, SecondPass={sum(1 for t in compiled_tasks if t.get('latent_second_pass'))}, EstCCU={est_ccu})"
    )
    for w in all_warnings:
        print(f"  [WARN] {w}")
    for e in all_errors:
        print(f"  [ERR]  {e}", file=sys.stderr)

    if all_errors:
        print(f"[FAIL] V3 校验未通过：{len(all_errors)} 处错误。", file=sys.stderr)
        return 1

    if not args.validate_only and args.out_batch:
        args.out_batch.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "schema_version": "H3_V3_OFFICIAL_REF_EN_6SEC",
            "series_title": project_meta.get("series_title"),
            "episode": project_meta.get("episode", "1_v3"),
            "episode_title": project_meta.get("episode_title"),
            "models": {
                "singularity_ref2va": "Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8.safetensors",
                "fl2va_i2v": "minimax_h3_fl2va_pruned_fp8_scaled.safetensors",
                "clip": "qwen3vl_32b_heretic_minimax_h3_nvfp4.safetensors",
                "disable_human_realism_lora": bool(project_meta.get("_is_3d_pet", False) or project_meta.get("_is_anime", False)),
            },
            "summary": {
                "total_tasks": len(compiled_tasks),
                "main_segments": len(main_tasks),
                "total_subshots": total_subshots,
                "main_duration_s": main_dur,
                "estimated_g4_ccu": est_ccu,
                "latent_second_pass_tasks": [t["shot_id"] for t in compiled_tasks if t.get("latent_second_pass")],
                "int8_convrot_tasks": sum(1 for t in compiled_tasks if t["precision_mode"] == "INT8-ConvRot"),
                "nvfp4_tasks": sum(1 for t in compiled_tasks if t["precision_mode"] == "NVFP4"),
            },
            "tasks": compiled_tasks,
        }
        args.out_batch.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] 已写入 V3 G4 批处理配置: {args.out_batch}")

    if not args.validate_only and args.out_checkpoint:
        args.out_checkpoint.parent.mkdir(parents=True, exist_ok=True)
        prev_ckpt_doc: dict[str, Any] = {}
        if args.out_checkpoint.exists():
            try:
                prev_ckpt_doc = json.loads(args.out_checkpoint.read_text(encoding="utf-8"))
            except Exception:
                prev_ckpt_doc = {}
        prev_tasks = prev_ckpt_doc.get("tasks") or {}

        ckpt_tasks: dict[str, dict[str, Any]] = {}
        for t in compiled_tasks:
            sid = t["shot_id"]
            old = prev_tasks.get(sid) if isinstance(prev_tasks.get(sid), dict) else {}
            old_status = old.get("status")
            ckpt_tasks[sid] = {
                "status": old_status if old_status and old_status != "PENDING" else "READY_FOR_G4",
                "engine": t["g4_engine_tier"],
                "precision": t["precision_mode"],
                "frames": t["frames"],
                "latent_second_pass": t["latent_second_pass"],
                "output_mp4_local": t["output_mp4_local"],
                "attempts": int(old.get("attempts") or 0),
                "adopted_duration_s": old.get("adopted_duration_s", t["gen_duration_s"]),
                "ccu_spent": float(old.get("ccu_spent") or 0.0),
                "last_reroll_reason": old.get("last_reroll_reason"),
                "reroll_history": list(old.get("reroll_history") or []),
            }

        ckpt = {
            "schema_version": "EP01_V3_CHECKPOINT",
            "episode": project_meta.get("episode", "1_v3"),
            "status": prev_ckpt_doc.get("status") or "PREFLIGHT_COMPILED_0_CCU",
            "reroll_reason_enum": VALID_REROLL_REASONS,
            "tasks": ckpt_tasks,
        }
        args.out_checkpoint.write_text(json.dumps(ckpt, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] 已写入 V3 断点账本（含良率遥测字段）: {args.out_checkpoint}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
