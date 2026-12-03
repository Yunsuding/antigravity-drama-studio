#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""使用 Pillow + FFmpeg 渲染 1080x1920 @ 24fps 国风动态水墨片头（3.0s）与悬念片尾（4.0s）。"""

import argparse
import json
import math
import os
import random
import shutil
import struct
import subprocess
import tempfile
import wave
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

WIDTH = 1080
HEIGHT = 1920
FPS = 24
TIMESCALE = 12288


def find_wenkai_font() -> str:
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


def find_georgia_font(italic: bool = False) -> str:
    win_fonts = Path(r"C:\Windows\Fonts")
    names = ["georgiai.ttf", "georgia.ttf"] if italic else ["georgia.ttf", "georgiab.ttf"]
    for n in names:
        p = win_fonts / n
        if p.exists():
            return str(p)
    return find_wenkai_font()


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    if path and Path(path).exists():
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    tracking: int = 0,
    shadow_alpha: int = 160,
):
    """居中绘制带字间距与柔和墨影的中英文排版文字。"""
    if tracking == 0:
        bbox = draw.textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x = cx - tw / 2.0 - bbox[0]
        y = cy - th / 2.0 - bbox[1]
        if shadow_alpha > 0:
            draw.text((x + 3, y + 4), text, font=font, fill=(8, 10, 14, int(shadow_alpha * fill[3] / 255)))
        draw.text((x, y), text, font=font, fill=fill)
        return

    widths = []
    for ch in text:
        bb = draw.textbbox((0, 0), ch, font=font)
        widths.append(bb[2] - bb[0])
    total_w = sum(widths) + tracking * max(0, len(text) - 1)
    # 测定整体行高
    full_bb = draw.textbbox((0, 0), text, font=font)
    th = full_bb[3] - full_bb[1]
    cur_x = cx - total_w / 2.0
    y = cy - th / 2.0 - full_bb[1]
    for ch, cw in zip(text, widths):
        if shadow_alpha > 0:
            draw.text((cur_x + 3, y + 4), ch, font=font, fill=(8, 10, 14, int(shadow_alpha * fill[3] / 255)))
        draw.text((cur_x, y), ch, font=font, fill=fill)
        cur_x += cw + tracking


def build_base_canvas(bg_path: str | None, temp_dir: Path, seed: int = 42) -> Image.Image:
    """加载可选底图（支持图片或 MP4 截帧）或生成宋代暗黑水墨宣纸底图，预留 10% 推镜余量。"""
    pad_w, pad_h = int(WIDTH * 1.12), int(HEIGHT * 1.12)
    base: Image.Image | None = None

    if bg_path and Path(bg_path).exists():
        bp = Path(bg_path)
        if bp.suffix.lower() in (".mp4", ".mov", ".mkv"):
            frame_png = temp_dir / f"bg_{bp.stem}.png"
            subprocess.run(
                ["ffmpeg", "-y", "-ss", "0.5", "-i", str(bp), "-frames:v", "1", str(frame_png)],
                check=True,
                capture_output=True,
            )
            bp = frame_png
        img = Image.open(bp).convert("RGB")
        # 等比覆盖 pad_w x pad_h
        scale = max(pad_w / img.width, pad_h / img.height)
        nw, nh = int(round(img.width * scale)), int(round(img.height * scale))
        img = img.resize((nw, nh), Image.Resampling.LANCZOS)
        left = (nw - pad_w) // 2
        top = (nh - pad_h) // 2
        base = img.crop((left, top, left + pad_w, top + pad_h))
        # 保留宋画云纹宣纸细节并适度压暗底调，突出烫金楷书与朱砂篆印
        base = ImageEnhance.Color(base).enhance(0.75)
        base = ImageEnhance.Brightness(base).enhance(0.52)
        base = base.filter(ImageFilter.GaussianBlur(radius=0.8))
    else:
        rng = random.Random(seed)
        base = Image.new("RGB", (pad_w, pad_h), (12, 16, 22))
        overlay = Image.new("RGBA", (pad_w, pad_h), (0, 0, 0, 0))
        d = ImageDraw.Draw(overlay)
        # 多重暗青水墨山峦晕染层
        for layer, col in enumerate(
            [(22, 30, 38, 95), (16, 23, 30, 115), (10, 14, 19, 140)]
        ):
            y_base = int(pad_h * (0.48 + layer * 0.13))
            pts = [(0, pad_h)]
            for x in range(0, pad_w + 80, 80):
                ridge = math.sin(x * 0.004 + layer * 1.7) * 90 + rng.randint(-28, 28)
                pts.append((x, int(y_base + ridge)))
            pts.append((pad_w, pad_h))
            d.polygon(pts, fill=col)
        overlay = overlay.filter(ImageFilter.GaussianBlur(radius=28))
        base = Image.alpha_composite(base.convert("RGBA"), overlay).convert("RGB")

    # 叠加上下深墨暗角与居中聚光墨韵
    vignette = Image.new("RGBA", (pad_w, pad_h), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vignette)
    for y in range(0, pad_h, 4):
        ny = abs((y / pad_h) - 0.5) * 2.0
        a = int(min(220, 75 + (ny ** 1.6) * 145))
        vd.line([(0, y), (pad_w, y)], fill=(8, 10, 14, a), width=4)
    base = Image.alpha_composite(base.convert("RGBA"), vignette).convert("RGB")
    return base


def make_seal_image(wenkai_path: str, lines: tuple[str, str] = ("提刑", "勘验")) -> Image.Image:
    """绘制宋代朱砂篆印方章（透明 RGBA）。"""
    size = 156
    seal = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(seal)
    cinnabar = (176, 36, 28, 240)
    pad = 8
    d.rounded_rectangle([pad, pad, size - pad, size - pad], radius=10, outline=cinnabar, width=6, fill=(145, 24, 18, 28))
    d.rounded_rectangle([pad + 9, pad + 9, size - pad - 9, size - pad - 9], radius=6, outline=cinnabar, width=2)
    font = load_font(wenkai_path, 48)
    # 竖排古印（右列 line0，左列 line1，或上下两行）
    draw_tracked_text(d, size * 0.5, size * 0.34, lines[0], font, (186, 38, 30, 248), tracking=6, shadow_alpha=0)
    draw_tracked_text(d, size * 0.5, size * 0.67, lines[1], font, (186, 38, 30, 248), tracking=6, shadow_alpha=0)
    return seal


def synthesize_intro_audio(wav_path: Path, duration: float = 3.0, sr: int = 48000):
    """合成沉重堂鼓（0.08s）+ 惊堂木清脆拍案（0.45s）+ 远雷微雨底噪（48kHz 立体声）。"""
    n_frames = int(round(duration * sr))
    rng = random.Random(101)
    pcm = bytearray()
    lp_rain = 0.0
    for i in range(n_frames):
        t = i / sr
        # 1. 远雨微风环境底噪
        lp_rain = 0.92 * lp_rain + 0.08 * rng.uniform(-1.0, 1.0)
        rain = lp_rain * 0.06 * min(1.0, t / 0.3) * min(1.0, max(0.0, (duration - t) / 0.4))

        # 2. 堂鼓深沉一击 (t >= 0.06)
        drum = 0.0
        if t >= 0.06:
            dt = t - 0.06
            freq = 44.0 + 48.0 * math.exp(-dt * 14.0)
            env = (1.0 - math.exp(-dt * 120.0)) * math.exp(-dt * 2.1)
            drum = (math.sin(2.0 * math.pi * freq * dt) * 0.72 + math.sin(2.0 * math.pi * freq * 2.02 * dt) * 0.18) * env * 0.58

        # 3. 惊堂木清脆拍案（与朱砂盖印 0.45s 同步）
        clapper = 0.0
        if t >= 0.45:
            ct = t - 0.45
            c_env = math.exp(-ct * 28.0)
            wood = (
                math.sin(2.0 * math.pi * 880.0 * ct) * 0.45
                + math.sin(2.0 * math.pi * 1460.0 * ct) * 0.35
                + math.sin(2.0 * math.pi * 2320.0 * ct) * 0.20
                + rng.uniform(-0.25, 0.25) * math.exp(-ct * 60.0)
            )
            clapper = wood * c_env * 0.48
            # 厅堂单次短回声
            if ct >= 0.14:
                rt = ct - 0.14
                clapper += math.sin(2.0 * math.pi * 820.0 * rt) * math.exp(-rt * 16.0) * 0.12

        val = rain + drum + clapper
        s_l = max(-24000, min(24000, int(round(val * 28000))))
        s_r = max(-24000, min(24000, int(round((val + lp_rain * 0.01) * 28000))))
        pcm.extend(struct.pack("<hh", s_l, s_r))

    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(bytes(pcm))


def synthesize_outro_audio(wav_path: Path, duration: float = 4.0, sr: int = 48000):
    """合成低沉宋代古钟余韵（0.15s 撞钟）+ 苍凉雨夜尾音（48kHz 立体声）。"""
    n_frames = int(round(duration * sr))
    rng = random.Random(202)
    pcm = bytearray()
    lp_rain = 0.0
    partials = [(98.0, 0.55, 0.85), (196.4, 0.26, 1.15), (235.0, 0.16, 1.45), (352.0, 0.10, 1.9), (492.0, 0.06, 2.5)]
    for i in range(n_frames):
        t = i / sr
        lp_rain = 0.93 * lp_rain + 0.07 * rng.uniform(-1.0, 1.0)
        rain = lp_rain * 0.07 * min(1.0, t / 0.4) * min(1.0, max(0.0, (duration - t) / 0.6))

        bell = 0.0
        if t >= 0.12:
            bt = t - 0.12
            attack = 1.0 - math.exp(-bt * 55.0)
            beat = 0.88 + 0.12 * math.sin(2.0 * math.pi * 1.35 * bt)
            for freq, amp, decay in partials:
                bell += math.sin(2.0 * math.pi * freq * bt) * amp * math.exp(-bt * decay)
            bell *= attack * beat * 0.62
            # 结尾柔和淡出
            if t > duration - 0.6:
                bell *= max(0.0, (duration - t) / 0.6)

        val = rain + bell
        s_l = max(-24000, min(24000, int(round(val * 28000))))
        s_r = max(-24000, min(24000, int(round((val - lp_rain * 0.01) * 28000))))
        pcm.extend(struct.pack("<hh", s_l, s_r))

    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(bytes(pcm))


def render_clip(
    frames_dir: Path,
    audio_wav: Path,
    out_mp4: Path,
    total_frames: int,
    base_canvas: Image.Image,
    draw_overlay_fn,
):
    """逐帧合成水墨呼吸推镜、薄雾粒点与排版叠加，并由 FFmpeg 封装高码率 H.264 MP4。"""
    rng = random.Random(77)
    mist_seeds = [(rng.uniform(0, WIDTH), rng.uniform(250, HEIGHT - 250), rng.uniform(0.4, 1.3), rng.randint(18, 45)) for _ in range(28)]

    for f_idx in range(total_frames):
        p = f_idx / max(1, total_frames - 1)
        # 呼吸式缓推镜：从 1.00x 平滑推至 1.07x
        ease = p * p * (3.0 - 2.0 * p)
        zoom = 1.0 + 0.07 * ease
        cw = base_canvas.width / zoom
        ch = base_canvas.height / zoom
        x0 = (base_canvas.width - cw) * 0.5
        y0 = (base_canvas.height - ch) * 0.5
        frame = base_canvas.crop((x0, y0, x0 + cw, y0 + ch)).resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR).convert("RGBA")

        # 轻微水墨尘雾与细雨丝
        fx_layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
        fd = ImageDraw.Draw(fx_layer)
        for mx, my, spd, alpha in mist_seeds:
            cur_x = (mx + f_idx * spd * 1.4) % WIDTH
            cur_y = (my - f_idx * spd * 0.6) % HEIGHT
            fd.ellipse([cur_x - 3, cur_y - 3, cur_x + 3, cur_y + 3], fill=(226, 218, 203, alpha))
        frame = Image.alpha_composite(frame, fx_layer)

        # 绘制片头/片尾专属文字与印章动画
        frame = draw_overlay_fn(frame, f_idx, f_idx / FPS, total_frames / FPS)

        # 首尾 0.25s 极短黑场过渡保护
        fade_in = min(1.0, (f_idx + 1) / 6.0)
        fade_out = min(1.0, (total_frames - f_idx) / 6.0)
        vis_alpha = min(fade_in, fade_out)
        if vis_alpha < 0.999:
            black = Image.new("RGBA", (WIDTH, HEIGHT), (8, 10, 14, int(round((1.0 - vis_alpha) * 255))))
            frame = Image.alpha_composite(frame, black)

        frame.convert("RGB").save(frames_dir / f"f_{f_idx+1:04d}.png")

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-framerate", str(FPS),
            "-i", str(frames_dir / "f_%04d.png"),
            "-i", str(audio_wav),
            "-c:v", "libx264", "-profile:v", "high", "-level", "5.0",
            "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-video_track_timescale", str(TIMESCALE),
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-shortest", "-movflags", "+faststart",
            str(out_mp4),
        ],
        check=True,
        capture_output=True,
    )


def main():
    parser = argparse.ArgumentParser(description="渲染 9:16 动态国风水墨片头与悬念片尾")
    parser.add_argument("--episode", type=int, default=1, help="集数编号")
    parser.add_argument("--series-title-zh", default="《示例短剧》", help="中文剧名（带书名号）")
    parser.add_argument("--series-title-en", default="ANTIGRAVITY DRAMA STUDIO", help="英文剧名副标题")
    parser.add_argument("--bg-image", default="", help="可选片头背景图或 MP4 路径")
    parser.add_argument("--bg-outro", default="", help="可选片尾背景图或 MP4 路径")
    parser.add_argument("--out-intro", default="", help="片头 MP4 输出路径")
    parser.add_argument("--out-outro", default="", help="片尾 MP4 输出路径")
    parser.add_argument("--intro-dur", type=float, default=3.0, help="片头时长（秒，默认 3.0）")
    parser.add_argument("--outro-dur", type=float, default=4.0, help="片尾时长（秒，默认 4.0）")
    parser.add_argument("--script", default="workspace/02_episodes_script.json", help="可选剧本 JSON 路径")
    parser.add_argument("--ep-title-en", default="", help="可选：覆盖本集英文副标题")
    parser.add_argument("--next-title-en", default="", help="可选：覆盖下集预告英文副标题")
    parser.add_argument("--outro-hook-zh", default="", help="可选：覆盖片尾中文悬念文案")
    parser.add_argument("--outro-hook-en", default="", help="可选：覆盖片尾英文悬念文案")
    args = parser.parse_args()

    out_intro = Path(args.out_intro or f"workspace/renders/ep{args.episode:02d}/_intro_ep{args.episode:02d}.mp4")
    out_outro = Path(args.out_outro or f"workspace/renders/ep{args.episode:02d}/_outro_ep{args.episode:02d}.mp4")

    wenkai_path = find_wenkai_font()
    georgia_reg = find_georgia_font(italic=False)
    georgia_it = find_georgia_font(italic=True)

    f_title_zh = load_font(wenkai_path, 96)
    f_sub_zh = load_font(wenkai_path, 44)
    f_hook_zh = load_font(wenkai_path, 56)
    f_next_zh = load_font(wenkai_path, 42)
    f_badge_zh = load_font(wenkai_path, 34)
    f_title_en = load_font(georgia_reg, 26)
    f_sub_en = load_font(georgia_it, 28)
    f_hook_en = load_font(georgia_it, 30)

    CN_NUMS = {1: "一", 2: "二", 3: "三", 4: "四", 5: "五", 6: "六", 7: "七", 8: "八", 9: "九", 10: "十"}
    EP_META = {
        1: ("业火端坐", "Seated in Karmic Fire", "荒冢孤棺，所葬何人？", "Whose bones lie in the three-year-old grave?", "第二卷《发底藏钉》", "Next: Ep.2 · The Nail Beneath the Hair"),
        2: ("发底藏钉", "The Nail Beneath the Hair", "酒醋蒸骨，血痕何消？", "Steamed in wine and vinegar—why is the bone snow-white?", "第三卷《红伞显骨》", "Next: Ep.3 · Crimson Umbrella Reveals the Bone"),
        3: ("红伞显骨", "Crimson Umbrella Reveals the Bone", "玄鸟秘印，谁发灭口毒箭？", "The Dark Bird seal surfaces—who loosed the silencing arrow?", "第四卷《水落石出》", "Next: Ep.4 · Truth Beneath the Well"),
        4: ("水落石出", "Truth Beneath the Well", "旱井浮尸，沉香牌自何人？", "Drowned in a dry well—whose Imperial wooden tally is this?", "第五卷《银钗皂角》", "Next: Ep.5 · Silver Hairpin & Soap-Pod"),
        5: ("银钗皂角", "Silver Hairpin & Soap-Pod", "银钗黑退，内鬼竟在同僚？", "The blackened silver clears—a traitor inside the Court?", "第六卷《竹膜验痕》", "Next: Ep.6 · Bamboo Membrane"),
    }

    ep_cn = CN_NUMS.get(args.episode, str(args.episode))
    next_cn = CN_NUMS.get(args.episode + 1, str(args.episode + 1))
    if args.episode in EP_META:
        ep_title_zh, ep_title_en, outro_hook_zh, outro_hook_en, next_title_zh, next_title_en = EP_META[args.episode]
    else:
        ep_title_zh = f"第{ep_cn}卷"
        ep_title_en = f"Episode {args.episode}"
        outro_hook_zh = "荒冢孤棺，所葬何人？"
        outro_hook_en = "What secret lies beneath the cold white bones?"
        next_title_zh = f"第{next_cn}卷"
        next_title_en = f"Next: Ep.{args.episode + 1}"

    script_path = Path(args.script)
    if args.script == "workspace/02_episodes_script.json" and not script_path.exists():
        state_file = Path("workspace/00_project_state.json")
        if state_file.exists():
            try:
                st = json.loads(state_file.read_text(encoding="utf-8"))
                sdir = st.get("series_dir") or (f"workspace/series/{st['project_title']}" if st.get("project_title") else "")
                if sdir:
                    cand = Path(sdir) / "00_docs" / "02_episodes_script.json"
                    if cand.exists():
                        script_path = cand
            except Exception:
                pass

    if script_path.exists():
        try:
            sdata = json.loads(script_path.read_text(encoding="utf-8"))
            for ep in sdata.get("episodes", []):
                if ep.get("episode") == args.episode and ep.get("title"):
                    ep_title_zh = ep["title"]
                if ep.get("episode") == args.episode + 1 and ep.get("title"):
                    next_title_zh = f"第{next_cn}卷《{ep['title']}》"
        except Exception:
            pass

    if args.ep_title_en:
        ep_title_en = args.ep_title_en
    if args.next_title_en:
        next_title_en = args.next_title_en
    if args.outro_hook_zh:
        outro_hook_zh = args.outro_hook_zh
    if args.outro_hook_en:
        outro_hook_en = args.outro_hook_en

    seal_intro = make_seal_image(wenkai_path, ("提刑", "勘验"))
    seal_outro = make_seal_image(wenkai_path, ("未完", "待续"))

    with tempfile.TemporaryDirectory(prefix="intro_outro_") as tmp_str:
        tmp_dir = Path(tmp_str)
        intro_frames = tmp_dir / "intro_frames"
        outro_frames = tmp_dir / "outro_frames"
        intro_frames.mkdir()
        outro_frames.mkdir()

        bg_intro_canvas = build_base_canvas(args.bg_image or None, tmp_dir, seed=11)
        bg_outro_canvas = build_base_canvas((args.bg_outro or args.bg_image) or None, tmp_dir, seed=29)

        intro_wav = tmp_dir / "intro.wav"
        outro_wav = tmp_dir / "outro.wav"
        synthesize_intro_audio(intro_wav, args.intro_dur)
        synthesize_outro_audio(outro_wav, args.outro_dur)

        def draw_intro(frame: Image.Image, f_idx: int, t: float, dur: float) -> Image.Image:
            ov = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)

            # 标题渐入与微上浮
            a_title = int(255 * min(1.0, max(0.0, (t - 0.15) / 0.55)))
            dy_title = int(14 * (1.0 - min(1.0, max(0.0, (t - 0.15) / 0.55))))

            draw_tracked_text(d, WIDTH * 0.5, 760 + dy_title, args.series_title_zh, f_title_zh, (245, 239, 228, a_title), tracking=10)
            draw_tracked_text(d, WIDTH * 0.5, 860 + dy_title, args.series_title_en, f_title_en, (216, 198, 162, a_title), tracking=3)

            # 细金墨分割线
            a_sub = int(255 * min(1.0, max(0.0, (t - 0.55) / 0.50)))
            line_w = int(340 * min(1.0, max(0.0, (t - 0.40) / 0.45)))
            if line_w > 0:
                d.line([(WIDTH * 0.5 - line_w, 932), (WIDTH * 0.5 + line_w, 932)], fill=(196, 169, 120, int(a_sub * 0.78)), width=2)

            draw_tracked_text(d, WIDTH * 0.5, 1002, f"第{ep_cn}卷 · {ep_title_zh}", f_sub_zh, (238, 226, 204, a_sub), tracking=4)
            draw_tracked_text(d, WIDTH * 0.5, 1068, f"Episode {args.episode}: {ep_title_en}", f_sub_en, (206, 192, 168, a_sub), tracking=1)

            # 朱砂篆印〔提刑勘验〕盖印动画 (0.35s -> 0.50s 砸印落稳)
            if t >= 0.35:
                sp = min(1.0, (t - 0.35) / 0.15)
                s_scale = 1.65 - 0.65 * (sp * sp)
                s_alpha = min(1.0, sp * 1.15)
                sw = max(1, int(round(seal_intro.width * s_scale)))
                sh = max(1, int(round(seal_intro.height * s_scale)))
                s_img = seal_intro.resize((sw, sh), Image.Resampling.LANCZOS)
                if s_alpha < 0.999:
                    r, g, b, a = s_img.split()
                    a = a.point(lambda p: int(p * s_alpha))
                    s_img = Image.merge("RGBA", (r, g, b, a))
                # 落印瞬间朱砂光晕涟漪
                if 0.44 <= t <= 0.85:
                    rp = (t - 0.44) / 0.41
                    rad = int(85 + rp * 75)
                    ra = int(130 * (1.0 - rp))
                    d.ellipse([WIDTH * 0.5 - rad, 550 - rad, WIDTH * 0.5 + rad, 550 + rad], outline=(186, 40, 32, ra), width=3)
                ov.alpha_composite(s_img, (int(WIDTH * 0.5 - sw / 2), int(550 - sh / 2)))

            return Image.alpha_composite(frame, ov)

        def draw_outro(frame: Image.Image, f_idx: int, t: float, dur: float) -> Image.Image:
            ov = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)

            a_hook = int(255 * min(1.0, max(0.0, (t - 0.15) / 0.60)))
            a_next = int(255 * min(1.0, max(0.0, (t - 0.85) / 0.60)))
            a_end = int(255 * min(1.0, max(0.0, (t - 1.35) / 0.55)))

            draw_tracked_text(d, WIDTH * 0.5, 720, outro_hook_zh, f_hook_zh, (245, 239, 228, a_hook), tracking=4)
            draw_tracked_text(d, WIDTH * 0.5, 795, outro_hook_en, f_hook_en, (216, 204, 182, a_hook), tracking=1)

            line_w = int(300 * min(1.0, max(0.0, (t - 0.65) / 0.45)))
            if line_w > 0:
                d.line([(WIDTH * 0.5 - line_w, 880), (WIDTH * 0.5 + line_w, 880)], fill=(196, 169, 120, int(a_next * 0.75)), width=2)

            draw_tracked_text(d, WIDTH * 0.5, 955, f"下集预告 · {next_title_zh}", f_next_zh, (228, 201, 148, a_next), tracking=3)
            draw_tracked_text(d, WIDTH * 0.5, 1020, next_title_en, f_sub_en, (206, 192, 168, a_next), tracking=1)

            draw_tracked_text(d, WIDTH * 0.5, 1185, "未完待续 · TO BE CONTINUED", f_badge_zh, (226, 218, 203, a_end), tracking=4)

            if a_end > 10:
                s_small = seal_outro.resize((112, 112), Image.Resampling.LANCZOS)
                r, g, b, a = s_small.split()
                a = a.point(lambda p: int(p * (a_end / 255.0)))
                s_small = Image.merge("RGBA", (r, g, b, a))
                ov.alpha_composite(s_small, (WIDTH // 2 - 56, 1255))

            return Image.alpha_composite(frame, ov)

        render_clip(intro_frames, intro_wav, out_intro, int(round(args.intro_dur * FPS)), bg_intro_canvas, draw_intro)
        render_clip(outro_frames, outro_wav, out_outro, int(round(args.outro_dur * FPS)), bg_outro_canvas, draw_outro)

    print(f"[OK] 动态水墨片头生成完成: {out_intro}")
    print(f"[OK] 动态水墨片尾生成完成: {out_outro}")


if __name__ == "__main__":
    main()
