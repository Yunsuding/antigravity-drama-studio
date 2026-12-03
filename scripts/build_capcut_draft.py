#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""串联过审镜头、动态片头片尾与对白音频，固化「霞鹜文楷 GB + Georgia」中英双语安全区字幕，编译 CapCut 9:16 草稿并可直接导出纯净无角标 1080p 成片 MP4。"""

import argparse
import json
import os
import re
import shutil
import struct
import subprocess
import wave
from pathlib import Path

# === Antigravity Drama Studio 1080p (9:16 竖屏) 纯净画面与双语字幕固化常量 ===
CANVAS_WIDTH = 1080
CANVAS_HEIGHT = 1920
CAPTION_FONT_FAMILY = "霞鹜文楷 GB"
CAPCUT_CAPTION_FONT_SIZE = 10.5
ASS_CAPTION_FONT_SIZE = 58
ASS_EN_FONT_SIZE = 27
ASS_MARGIN_V = 195


def fmt_srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    hrs, rem = divmod(ms, 3600_000)
    mins, rem = divmod(rem, 60_000)
    secs, millis = divmod(rem, 1000)
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"


def fmt_ass_time(seconds: float) -> str:
    cs = int(round(seconds * 100))
    hrs, rem = divmod(cs, 3600_000)
    mins, rem = divmod(rem, 6_000)
    secs, centis = divmod(rem, 100)
    return f"{hrs}:{mins:02d}:{secs:02d}.{centis:02d}"


def find_wenkai_font_file() -> str:
    """检索工程目录或本机是否已放置『霞鹜文楷 GB』字体文件 (.ttf/.otf)。"""
    repo_root = Path(__file__).resolve().parent.parent
    candidates = [
        repo_root / "assets" / "fonts",
        Path("assets/fonts"),
        Path(r"C:\Windows\Fonts"),
        Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts",
    ]
    for folder in candidates:
        if folder.exists():
            for f in folder.rglob("*"):
                if f.suffix.lower() in (".ttf", ".otf", ".ttc") and any(
                    k in f.name.lower() for k in ("wenkaigb", "lxgwwenkaigb", "霞鹜文楷")
                ):
                    return str(f.resolve())
    return ""


def probe_duration(media_path: Path) -> float:
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(media_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return float(res.stdout.strip())


def split_into_short_clauses(text: str, max_cjk_len: int = 15) -> list[str]:
    """将半文白台词切分为适合 9:16 竖屏单行展示的短句（自动剥离多音字注音标签，去除句末逗号/句号，保留问叹号）。"""
    cleaned = re.sub(r"\[[A-Za-z0-9āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+\]", "", text).strip()
    cleaned = cleaned.replace("——", "；")
    parts = re.split(r"([？！。；…]+)", cleaned)
    sentences = []
    for i in range(0, len(parts), 2):
        seg = parts[i].strip()
        punct = parts[i + 1] if i + 1 < len(parts) else ""
        if seg:
            sentences.append(seg + punct)

    clauses: list[str] = []
    for sent in sentences:
        core_len = len(re.sub(r"[，、？！。；：“”‘’《》\s…]", "", sent))
        if core_len <= max_cjk_len:
            clauses.append(sent)
        else:
            sub_parts = re.split(r"([，、])", sent)
            sub_segs = []
            for j in range(0, len(sub_parts), 2):
                s = sub_parts[j].strip()
                p = sub_parts[j + 1] if j + 1 < len(sub_parts) else ""
                if s:
                    sub_segs.append(s + p)
            buf = ""
            for sg in sub_segs:
                cand = (buf + sg) if buf else sg
                cand_len = len(re.sub(r"[，、？！。；：“”‘’《》\s…]", "", cand))
                if buf and cand_len > max_cjk_len:
                    clauses.append(buf)
                    buf = sg
                else:
                    buf = cand
            if buf:
                clauses.append(buf)

    merged: list[str] = []
    idx = 0
    while idx < len(clauses):
        cur = clauses[idx]
        cur_len = len(re.sub(r"[，、？！。；：“”‘’《》\s…]", "", cur))
        if cur_len <= 4 and idx + 1 < len(clauses):
            nxt = clauses[idx + 1]
            comb = cur + nxt
            comb_len = len(re.sub(r"[，、？！。；：“”‘’《》\s…]", "", comb))
            if comb_len <= 16:
                merged.append(comb)
                idx += 2
                continue
        merged.append(cur)
        idx += 1

    cleaned = []
    for c in merged:
        c = re.sub(r"[，、。；]+$", "", c.strip())
        if c:
            cleaned.append(c)
    return cleaned


def align_clauses_to_waveform(
    clauses: list[str], pcm_bytes: bytes, sr: int, base_offset: float, max_end: float
) -> list[tuple[float, float, str]]:
    """结合字符权重与 WAV 真实能量低谷（气口停顿），计算每个短句的精准起止秒数。"""
    if not clauses:
        return []
    total_dur = min(len(pcm_bytes) / 2.0 / sr, max(0.4, max_end - base_offset))
    if len(clauses) == 1 or len(pcm_bytes) < sr:
        return [(base_offset, round(base_offset + total_dur, 3), clauses[0])]

    n_samples = len(pcm_bytes) // 2
    samples = struct.unpack(f"<{n_samples}h", pcm_bytes[: n_samples * 2])

    weights = []
    for c in clauses:
        w = max(1.0, float(len(re.sub(r"\s+", "", c))))
        if any(p in c for p in ("？", "！", "…")):
            w += 1.4
        weights.append(w)
    w_sum = sum(weights)

    win = max(1, int(sr * 0.03))
    rms_curve = []
    for k in range(0, len(samples) - win, win):
        chunk = samples[k : k + win]
        rms = (sum(x * x for x in chunk) / len(chunk)) ** 0.5
        rms_curve.append((k / sr, rms))

    split_points = [0.0]
    cum_w = 0.0
    for c_w in weights[:-1]:
        cum_w += c_w
        est_t = total_dur * (cum_w / w_sum)
        lo_t = max(split_points[-1] + 0.55, est_t - 0.40)
        hi_t = min(total_dur - 0.55, est_t + 0.40)
        candidates = [pt for pt in rms_curve if lo_t <= pt[0] <= hi_t]
        if candidates:
            best_t = min(candidates, key=lambda pt: pt[1] + abs(pt[0] - est_t) * 350.0)[0]
        else:
            best_t = max(split_points[-1] + 0.50, min(total_dur - 0.45, est_t))
        split_points.append(best_t)
    split_points.append(total_dur)

    cues = []
    for idx, txt in enumerate(clauses):
        st = base_offset + split_points[idx] + (0.0 if idx == 0 else 0.02)
        ed = base_offset + split_points[idx + 1] - (0.02 if idx < len(clauses) - 1 else 0.0)
        if ed <= st + 0.25:
            ed = min(max_end, st + 0.35)
        cues.append((round(st, 3), round(ed, 3), txt))
    return cues


def build_styled_ass(ass_path: Path, cues: list[tuple[float, float, str, str]]):
    """输出纯净无角标的 1080x1920 中英双语 ASS 字幕（MarginV=195 避开核心证物，固化『霞鹜文楷 GB』58px 加粗 + Georgia 27px）。"""
    header = f"""[Script Info]
Title: Antigravity Drama Studio 9:16 Bilingual Safe-Zone Subtitles
ScriptType: v4.00+
PlayResX: {CANVAS_WIDTH}
PlayResY: {CANVAS_HEIGHT}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Dialogue,{CAPTION_FONT_FAMILY},{ASS_CAPTION_FONT_SIZE},&H00F5F2EC,&H0000D7FF,&H000A0D12,&H780A0D12,1,0,0,0,100,100,1.0,0,1,4.0,1.8,2,48,48,{ASS_MARGIN_V},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    body = []
    for st, ed, zh_txt, en_txt in cues:
        if en_txt:
            text_val = f"{zh_txt}\\N{{\\fnGeorgia\\fs{ASS_EN_FONT_SIZE}\\b0\\1c&HE2DACB&\\bord2.2\\shad1.0}}{en_txt}"
        else:
            text_val = zh_txt
        body.append(f"Dialogue: 1,{fmt_ass_time(st)},{fmt_ass_time(ed)},Dialogue,,0,0,0,,{text_val}")
    ass_path.write_text(header + "\n".join(body) + "\n", encoding="utf-8")


def extract_pcm_24k_mono(media_path: Path, target_frames: int, gain: float, fade_frames: int) -> bytes:
    """从视频或音频提取 24kHz 单声道 PCM，施加增益与首尾平滑淡入淡出。"""
    cmd = [
        "ffmpeg", "-v", "error", "-i", str(media_path),
        "-vn", "-ac", "1", "-ar", "24000", "-f", "s16le", "pipe:1",
    ]
    res = subprocess.run(cmd, capture_output=True, check=False)
    raw = res.stdout or b""
    n = len(raw) // 2
    if n == 0:
        return b"\x00\x00" * target_frames
    samples = list(struct.unpack(f"<{n}h", raw[: n * 2]))
    if len(samples) < target_frames:
        samples.extend([0] * (target_frames - len(samples)))
    else:
        samples = samples[:target_frames]
    fade = min(fade_frames, target_frames // 4)
    out = []
    for i, s in enumerate(samples):
        g = gain
        if fade > 0 and i < fade:
            g *= i / fade
        elif fade > 0 and i >= target_frames - fade:
            g *= (target_frames - 1 - i) / fade
        v = max(-32767, min(32767, int(round(s * g))))
        out.append(v)
    return struct.pack(f"<{target_frames}h", *out)


def mix_pcm_buffers(buf_a: bytes, buf_b: bytes) -> bytes:
    n = min(len(buf_a), len(buf_b)) // 2
    sa = struct.unpack(f"<{n}h", buf_a[: n * 2])
    sb = struct.unpack(f"<{n}h", buf_b[: n * 2])
    mixed = [max(-32767, min(32767, a + b)) for a, b in zip(sa, sb)]
    return struct.pack(f"<{n}h", *mixed)


def measure_pcm_rms(media_path: Path, max_frames: int = 24000 * 5) -> float:
    """测量片段前 max_frames 采样点的 24kHz 单声道 PCM RMS 电平。"""
    pcm = extract_pcm_24k_mono(media_path, max_frames, gain=1.0, fade_frames=0)
    n = len(pcm) // 2
    if n == 0:
        return 0.0
    samples = struct.unpack(f"<{n}h", pcm[: n * 2])
    return (sum(s * s for s in samples) / n) ** 0.5


def select_ambient_bed_mp4(shots: list[Path], ambient_whitelist: set[str], bed_ref_shot: str) -> Path:
    """优先使用显式指定的 --bed-ref-shot；否则从白名单空镜中优选纯净低电平环境底噪片段。"""
    shot_map = {p.stem: p for p in shots}
    req = bed_ref_shot.strip()
    if req:
        if req not in shot_map:
            raise SystemExit(f"错误: --bed-ref-shot 指定的镜头不存在于 renders 目录中: {req}")
        return shot_map[req]

    wl_shots = [p for p in shots if p.stem in ambient_whitelist]
    candidates = wl_shots if wl_shots else shots
    scored = [(measure_pcm_rms(p), p) for p in candidates]
    non_silent = [(rms, p) for rms, p in scored if rms > 1.0]
    if non_silent:
        non_silent.sort(key=lambda x: x[0])
        return non_silent[0][1]
    return candidates[-1]


def finalize_capcut_draft(draft_dir: Path, font_path: str):
    """在 CapCut 草稿 json 中固化『霞鹜文楷 GB』字体，并将视频轨音量强制归零防止双轨撞音。"""
    for fname in ("draft_content.json", "draft_info.json"):
        dc_path = draft_dir / fname
        if not dc_path.exists():
            continue
        data = json.loads(dc_path.read_text(encoding="utf-8"))
        texts = data.get("materials", {}).get("texts", [])
        for item in texts:
            item["font_title"] = CAPTION_FONT_FAMILY
            item["font_name"] = CAPTION_FONT_FAMILY
            if font_path:
                item["font_path"] = font_path
            raw_content = item.get("content", "")
            if isinstance(raw_content, str) and raw_content.startswith("{"):
                try:
                    c_obj = json.loads(raw_content)
                    for st in c_obj.get("styles", []):
                        font_meta = st.setdefault("font", {})
                        font_meta["name"] = CAPTION_FONT_FAMILY
                        if font_path:
                            font_meta["path"] = font_path
                    item["content"] = json.dumps(c_obj, ensure_ascii=False)
                except json.JSONDecodeError:
                    pass

        for trk in data.get("tracks", []):
            if trk.get("type") == "video":
                for seg in trk.get("segments", []):
                    seg["volume"] = 0.0
                    seg["last_nonzero_volume"] = 0.0

        dc_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


# 兼容旧函数名引用
stamp_wenkai_font_on_draft = finalize_capcut_draft


def export_finished_mp4(
    merged_video: Path, master_audio: Path, ass_file: Path, font_path: str, export_path: Path
):
    """直接渲染烧录『霞鹜文楷 GB + Georgia』双语安全区字幕、-16 LUFS 广播级响度的 1080x1920 纯净成片 MP4（无片头 AI 角标）。"""
    export_path.parent.mkdir(parents=True, exist_ok=True)
    repo_root = Path.cwd()
    try:
        ass_rel = ass_file.resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        ass_rel = ass_file.resolve().as_posix().replace(":", r"\:")

    vf_expr = f"ass=filename='{ass_rel}'"
    if font_path:
        fdir = Path(font_path).resolve().parent
        try:
            fdir_rel = fdir.relative_to(repo_root.resolve()).as_posix()
        except ValueError:
            fdir_rel = fdir.as_posix().replace(":", r"\:")
        vf_expr = f"ass=filename='{ass_rel}':fontsdir='{fdir_rel}'"

    cmd = [
        "ffmpeg", "-y",
        "-i", str(merged_video),
        "-i", str(master_audio),
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-vf", vf_expr,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "17",
        "-pix_fmt", "yuv420p",
        "-r", "24",
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "48000",
        "-ac", "2",
        "-movflags", "+faststart",
        "-shortest",
        str(export_path),
    ]
    subprocess.run(cmd, check=True)
    print(f"[OK] 1080x1920 纯净版双语成片 MP4 导出完成: {export_path}")


def main():
    parser = argparse.ArgumentParser(
        description="自动拼接镜头/片头片尾、固化中英双语安全区字幕、编译 CapCut 9:16 草稿并可选直接导出 1080p 成片 MP4"
    )
    parser.add_argument("--episode", type=int, required=True, help="集数编号")
    parser.add_argument("--renders", required=True, help="过审 MP4 目录 (如 workspace/renders/ep01)")
    parser.add_argument("--audio", required=True, help="TTS 音频目录 (如 workspace/audio/ep01)")
    parser.add_argument("--script", required=True, help="剧本 JSON 路径")
    parser.add_argument("--draft-out", required=True, help="输出的 CapCut 草稿目录路径")
    parser.add_argument("--bilingual", default="", help="可选：中英双语字幕映射 JSON 路径")
    parser.add_argument("--intro-after-hook", default="", help="可选：插在 shot_01 钩子后的动态片头 MP4 路径 (方案 A)")
    parser.add_argument("--outro", default="", help="可选：追加在全集末尾的悬念片尾 MP4 路径")
    parser.add_argument(
        "--ambient-whitelist",
        default="shot_01,shot_15,shot_18",
        help="允许保留原生环境音效的无对白空镜白名单（逗号分隔，默认 shot_01,shot_15,shot_18，封杀 shot_09 杂音）",
    )
    parser.add_argument(
        "--bed-ref-shot",
        default="",
        help="可选：指定用于提取 -26dB 连续环境底噪的镜号（如 shot_01）；留空则自动从 --ambient-whitelist 中优选最纯净空镜",
    )
    parser.add_argument("--export-mp4", default="", help="可选：直接渲染导出的 1080p 成片 MP4 路径")
    args = parser.parse_args()

    renders_dir = Path(args.renders)
    audio_dir = Path(args.audio)
    draft_out = Path(args.draft_out)
    draft_out.parent.mkdir(parents=True, exist_ok=True)

    shots = sorted(renders_dir.glob("shot_*.mp4"))
    if not shots:
        raise SystemExit(f"错误: 在 {renders_dir} 中未找到任何 shot_*.mp4 镜头文件。")

    ambient_whitelist = {s.strip() for s in args.ambient_whitelist.split(",") if s.strip()}

    # 载入可选中英双语映射（若未显式传入则自动探测同目录下 02b_epXX_bilingual_subtitles.json）
    bilingual_shots: dict[str, list[dict[str, str]]] = {}
    bilingual_path = Path(args.bilingual) if args.bilingual else (
        Path(args.script).parent / f"02b_ep{args.episode:02d}_bilingual_subtitles.json"
    )
    if bilingual_path.exists():
        b_data = json.loads(bilingual_path.read_text(encoding="utf-8"))
        bilingual_shots = b_data.get("shots", {})

    # 组装方案 A 时间轴序列：shot_01 -> [intro] -> shot_02..N -> [outro]
    timeline_clips: list[tuple[str, Path]] = []
    timeline_clips.append(("shot", shots[0]))
    if args.intro_after_hook:
        intro_p = Path(args.intro_after_hook)
        if not intro_p.exists():
            raise SystemExit(f"错误: 未找到片头视频 {intro_p}")
        timeline_clips.append(("intro", intro_p))
    for s in shots[1:]:
        timeline_clips.append(("shot", s))
    if args.outro:
        outro_p = Path(args.outro)
        if not outro_p.exists():
            raise SystemExit(f"错误: 未找到片尾视频 {outro_p}")
        timeline_clips.append(("outro", outro_p))

    # 1. 生成无音频流的无损拼接画面轨（强制 -an，杜绝原片错词人声与杂音泄漏）
    work_tmp = draft_out.parent / f"_build_ep{args.episode:02d}"
    work_tmp.mkdir(parents=True, exist_ok=True)
    concat_txt = work_tmp / "concat_list.txt"
    concat_txt.write_text(
        "\n".join(f"file '{clip.resolve().as_posix()}'" for _, clip in timeline_clips), encoding="utf-8"
    )
    merged_video = work_tmp / f"ep{args.episode:02d}_visual_track.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c:v", "copy", "-an", str(merged_video)],
        check=True,
    )

    # 从指定镜号或白名单最纯净空镜中提取极低电平 (-26dB) 连续环境底噪参考，避免对白间隙出现死寂断层
    rain_ref_mp4 = select_ambient_bed_mp4(shots, ambient_whitelist, args.bed_ref_shot)
    rain_bed_unit = extract_pcm_24k_mono(rain_ref_mp4, 24000 * 5, gain=0.045, fade_frames=1200)
    print(f"[OK] 环境底噪参考源 (-26dB): {rain_ref_mp4.name}")

    # 2. 对齐音频、白名单融合空镜原生音效，并生成波形级中英双语短句 SRT / ASS
    script_data = json.loads(Path(args.script).read_text(encoding="utf-8"))
    ep_list = [e for e in script_data.get("episodes", []) if e.get("episode") == args.episode]
    beat_map = {b["shot_id"]: b for b in (ep_list[0].get("beats", []) if ep_list else [])}

    srt_entries = []
    cue_tuples: list[tuple[float, float, str, str]] = []
    cursor = 0.0
    idx = 1
    aligned_dialogue_chunks = []
    master_mix_chunks = []
    target_sr = 24000
    fade_samples = int(0.08 * target_sr)

    for kind, mp4 in timeline_clips:
        shot_id = mp4.stem
        v_dur = probe_duration(mp4)
        target_frames = max(1, int(round(v_dur * target_sr)))

        if kind in ("intro", "outro"):
            aligned_dialogue_chunks.append(b"\x00\x00" * target_frames)
            card_pcm = extract_pcm_24k_mono(mp4, target_frames, gain=0.88, fade_frames=fade_samples)
            master_mix_chunks.append(card_pcm)
            cursor += v_dur
            continue

        wav = audio_dir / f"{shot_id}.wav"
        repeats = (target_frames * 2 // len(rain_bed_unit)) + 2
        bed_pcm = (rain_bed_unit * repeats)[: target_frames * 2]

        body_pcm = b""
        if wav.exists():
            with wave.open(str(wav), "rb") as wf:
                sr = wf.getframerate()
                ch = wf.getnchannels()
                raw_pcm = wf.readframes(wf.getnframes())
            if sr != target_sr or ch != 1:
                conv_wav = work_tmp / f"_conv_{shot_id}.wav"
                subprocess.run(
                    ["ffmpeg", "-y", "-i", str(wav), "-ar", str(target_sr), "-ac", "1", str(conv_wav)],
                    check=True, capture_output=True,
                )
                with wave.open(str(conv_wav), "rb") as wf2:
                    raw_pcm = wf2.readframes(wf2.getnframes())
            lead_pad_frames = int(round(0.05 * target_sr))
            max_body_frames = max(0, target_frames - lead_pad_frames)
            body_pcm = raw_pcm[: max_body_frames * 2]
            used_frames = lead_pad_frames + (len(body_pcm) // 2)
            tail_pad_frames = max(0, target_frames - used_frames)
            dlg_chunk = (b"\x00\x00" * lead_pad_frames) + body_pcm + (b"\x00\x00" * tail_pad_frames)
            aligned_dialogue_chunks.append(dlg_chunk)
            master_mix_chunks.append(mix_pcm_buffers(dlg_chunk, bed_pcm))
        else:
            aligned_dialogue_chunks.append(b"\x00\x00" * target_frames)
            if shot_id in ambient_whitelist:
                ambient_pcm = extract_pcm_24k_mono(mp4, target_frames, gain=0.38, fade_frames=fade_samples)
                master_mix_chunks.append(ambient_pcm)
            else:
                # 非白名单空镜（如 shot_09）彻底屏蔽原生音轨，仅铺连续微弱雨声底噪
                master_mix_chunks.append(bed_pcm)

        # 优先使用双语映射表中精确分句；若缺失则回退至自动切分
        shot_zh_clauses: list[str] = []
        shot_en_clauses: list[str] = []
        if shot_id in bilingual_shots:
            for pair in bilingual_shots[shot_id]:
                zh_c = pair.get("zh", "").strip()
                en_c = pair.get("en", "").strip()
                if zh_c:
                    shot_zh_clauses.append(zh_c)
                    shot_en_clauses.append(en_c)
        else:
            beat = beat_map.get(shot_id, {})
            for item in beat.get("dialogue", []):
                raw_t = item.get("text", "")
                for tag in ("<sigh>", "<gasp>", "<laughs>", "<cough>", "<whisper>", "<pause>"):
                    raw_t = raw_t.replace(tag, "")
                if raw_t.strip():
                    for c in split_into_short_clauses(raw_t.strip()):
                        shot_zh_clauses.append(c)
                        shot_en_clauses.append("")

        if shot_zh_clauses:
            if body_pcm:
                shot_cues = align_clauses_to_waveform(
                    shot_zh_clauses,
                    body_pcm,
                    target_sr,
                    base_offset=cursor + 0.05,
                    max_end=cursor + v_dur - 0.06,
                )
            else:
                step = max(0.5, (v_dur - 0.12) / len(shot_zh_clauses))
                shot_cues = [
                    (round(cursor + 0.05 + k * step, 3), round(cursor + 0.05 + (k + 1) * step - 0.03, 3), txt)
                    for k, txt in enumerate(shot_zh_clauses)
                ]
            for c_idx, (st_t, ed_t, zh_txt) in enumerate(shot_cues):
                en_txt = shot_en_clauses[c_idx] if c_idx < len(shot_en_clauses) else ""
                srt_body = f"{zh_txt}\n{en_txt}" if en_txt else zh_txt
                srt_entries.append(f"{idx}\n{fmt_srt_time(st_t)} --> {fmt_srt_time(ed_t)}\n{srt_body}\n")
                cue_tuples.append((st_t, ed_t, zh_txt, en_txt))
                idx += 1

        cursor += v_dur

    srt_file = work_tmp / f"ep{args.episode:02d}_captions.srt"
    srt_file.write_text("\n".join(srt_entries), encoding="utf-8")

    ass_file = work_tmp / f"ep{args.episode:02d}_captions.ass"
    build_styled_ass(ass_file, cue_tuples)

    merged_audio = work_tmp / f"ep{args.episode:02d}_dialogue.wav"
    master_audio = work_tmp / f"ep{args.episode:02d}_master_mix.wav"
    for out_wav, chunks in ((merged_audio, aligned_dialogue_chunks), (master_audio, master_mix_chunks)):
        with wave.open(str(out_wav), "wb") as wf_out:
            wf_out.setnchannels(1)
            wf_out.setsampwidth(2)
            wf_out.setframerate(target_sr)
            for chunk in chunks:
                wf_out.writeframes(chunk)

    # 3. 调用 capcut-cli 构建纯净无角标的 9:16 (1080x1920) 原生草稿并固化『霞鹜文楷 GB』双语字幕 + 视频轨静音
    capcut_bin = shutil.which("capcut")
    wenkai_font_path = find_wenkai_font_file()
    if capcut_bin:
        if draft_out.exists():
            shutil.rmtree(draft_out)
        qs_cmd = [
            capcut_bin, "quickstart", draft_out.name,
            "--drafts", str(draft_out.parent),
            "--width", str(CANVAS_WIDTH),
            "--height", str(CANVAS_HEIGHT),
            "--video", str(merged_video),
            "--audio", str(master_audio),
        ]
        subprocess.run(qs_cmd, check=True)

        subprocess.run(
            [
                capcut_bin, "import-srt", str(draft_out), str(srt_file),
                "--track-name", "subtitle_wenkai",
                "--font-size", str(CAPCUT_CAPTION_FONT_SIZE),
                "--color", "#F5F2EC",
                "--align", "1",
                "--x", "0",
                "--y", "-0.78",
                "--border-width", "0.07",
                "--border-color", "#0A0D12",
            ],
            check=True,
        )

        finalize_capcut_draft(draft_out, wenkai_font_path)
        subprocess.run([capcut_bin, "sync-timelines", str(draft_out), "--apply", "--force-write"], check=False)
        subprocess.run([capcut_bin, "lint", str(draft_out)], check=False)
        print(f"[OK] CapCut 9:16 (1080x1920) 纯净双语草稿构建完成（视频轨已静音，固化『{CAPTION_FONT_FAMILY}』）: {draft_out}")
    else:
        print(f"[提示] 未检测到全局 capcut 命令。已生成合轨素材与 ASS/SRT 字幕于: {work_tmp}")

    # 4. 若指定 --export-mp4，直接渲染导出 1080x1920 成品 MP4
    if args.export_mp4:
        export_finished_mp4(merged_video, master_audio, ass_file, wenkai_font_path, Path(args.export_mp4))


if __name__ == "__main__":
    main()
