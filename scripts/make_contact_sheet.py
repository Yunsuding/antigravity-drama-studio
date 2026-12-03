#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""将单个镜头 MP4 均匀抽取 16 帧拼合为 4x4 接触印相图，供 @qa-verifier 一次识图排查穿模与变脸。"""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path


def get_duration(video_path: Path) -> float:
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(video_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return max(0.5, float(res.stdout.strip()))


def probe_video_metrics(video_path: Path) -> dict:
    """获取单镜 MP4 的精确分辨率、帧率与时长指标。"""
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate",
        "-show_entries", "format=duration",
        "-of", "json",
        str(video_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    info = json.loads(res.stdout)
    streams = info.get("streams", [])
    stream = streams[0] if streams else {}
    width = int(stream.get("width", 0) or 0)
    height = int(stream.get("height", 0) or 0)
    r_fps = str(stream.get("r_frame_rate", "0/1"))
    if "/" in r_fps:
        num, den = r_fps.split("/", 1)
        fps = round(float(num) / max(1.0, float(den)), 3)
    else:
        fps = round(float(r_fps or 0), 3)
    dur = round(float(info.get("format", {}).get("duration", 0) or 0), 3)
    return {"width": width, "height": height, "fps": fps, "video_sec": dur}


def load_audio_durations(audio_dir: Path | None) -> dict[str, float]:
    """兼容 list[dict] 与 dict 格式的 durations.json（duration_sec/duration_s），并回退探测所有 wav。"""
    if audio_dir is None or not audio_dir.exists():
        return {}
    durations: dict[str, float] = {}
    dur_file = audio_dir / "durations.json"
    if dur_file.exists():
        raw = json.loads(dur_file.read_text(encoding="utf-8"))
        if isinstance(raw, list):
            for item in raw:
                if isinstance(item, dict) and item.get("shot_id"):
                    durations[str(item["shot_id"])] = float(
                        item.get("duration_sec", item.get("duration_s", item.get("duration", 0.0)))
                    )
        elif isinstance(raw, dict):
            for k, v in raw.items():
                if isinstance(v, dict):
                    durations[str(k)] = float(v.get("duration_sec", v.get("duration_s", v.get("duration", 0.0))))
                elif isinstance(v, (int, float)):
                    durations[str(k)] = float(v)
    for wav in sorted(audio_dir.glob("*.wav")):
        if not wav.name.startswith("_") and wav.stem not in durations:
            durations[wav.stem] = round(get_duration(wav), 3)
    return durations


def render_one_grid(video_path: Path, out_path: Path, force: bool = False):
    if not force and out_path.exists() and out_path.stat().st_size > 1024:
        print(f"[SKIP] 已存在 16 宫格图，断点跳过: {out_path}")
        return
    out_path.parent.mkdir(parents=True, exist_ok=True)
    dur = get_duration(video_path)
    fps_expr = f"16/{dur:.3f}"
    vf_chain = f"fps={fps_expr},scale=360:-1,tile=4x4"
    cmd = [
        "ffmpeg", "-y", "-i", str(video_path),
        "-vf", vf_chain,
        "-frames:v", "1",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)
    print(f"[OK] 已生成 16 宫格质检图 ({dur:.2f}s): {out_path}")


def discover_batch_videos(b_dir: Path, pattern: str | None) -> list[Path]:
    """支持自定义 --pattern；若未指定则优先匹配 shot_*.mp4，否则自动收集所有非临时 *.mp4。"""
    if pattern:
        return sorted(p for p in b_dir.glob(pattern) if p.is_file() and not p.name.startswith("_"))
    shot_files = sorted(p for p in b_dir.glob("shot_*.mp4") if p.is_file())
    if shot_files:
        return shot_files
    return sorted(p for p in b_dir.glob("*.mp4") if p.is_file() and not p.name.startswith("_"))


def main():
    parser = argparse.ArgumentParser(description="生成 4x4 十六宫格视频抽帧质检图（支持单文件或整集批量断点抽帧）")
    parser.add_argument("--video", default=None, help="单镜模式：输入 MP4 文件路径")
    parser.add_argument("--out", default=None, help="单镜模式：输出 PNG 网格图路径")
    parser.add_argument("--batch-dir", default=None, help="批量模式：包含待检 MP4 的目录路径")
    parser.add_argument("--pattern", default=None, help="可选：批量匹配文件通配符（如 EP01_V3_*.mp4）")
    parser.add_argument("--out-dir", default=None, help="批量模式：输出 _qa_grids 目录路径（默认 <batch-dir>/_qa_grids）")
    parser.add_argument(
        "--audio-dir",
        default=None,
        help="可选：TTS 音频目录，在批量模式下同时核验 Track A(768x1344)/Track B(1080x1920) 与 video_sec >= audio_sec + 0.30s",
    )
    parser.add_argument("--force", action="store_true", help="强制覆盖重绘已存在的宫格图")
    args = parser.parse_args()

    if args.batch_dir:
        b_dir = Path(args.batch_dir)
        o_dir = Path(args.out_dir) if args.out_dir else (b_dir / "_qa_grids")
        audio_dir = Path(args.audio_dir) if args.audio_dir else None
        shots = discover_batch_videos(b_dir, args.pattern)
        if not shots:
            raise SystemExit(f"错误: 在 {b_dir} 下未找到匹配的 *.mp4 文件（pattern={args.pattern!r}）。")
        audio_durs = load_audio_durations(audio_dir)
        metrics: list[dict] = []
        failures = 0
        allowed_res = {(1080, 1920), (768, 1344)}
        for mp4 in shots:
            render_one_grid(mp4, o_dir / f"{mp4.stem}_grid.png", force=args.force)
            m = probe_video_metrics(mp4)
            a_sec = audio_durs.get(mp4.stem, 0.0)
            margin = round(m["video_sec"] - a_sec, 3) if a_sec > 0 else round(m["video_sec"], 3)
            res_ok = (m["width"], m["height"]) in allowed_res
            sync_ok = True if a_sec <= 0 else (m["video_sec"] >= a_sec + 0.30)
            passed = res_ok and sync_ok
            if not passed:
                failures += 1
            metrics.append({
                "shot_id": mp4.stem,
                "width": m["width"],
                "height": m["height"],
                "fps": m["fps"],
                "video_sec": m["video_sec"],
                "audio_sec": round(a_sec, 3) if a_sec > 0 else None,
                "margin_sec": margin if a_sec > 0 else None,
                "res_ok": res_ok,
                "sync_ok": sync_ok,
                "preflight_ok": passed,
            })

        o_dir.mkdir(parents=True, exist_ok=True)
        preflight_path = o_dir / "preflight_metrics.json"
        summary = {
            "total_shots": len(metrics),
            "passed_shots": len(metrics) - failures,
            "failed_shots": failures,
            "audio_checked": bool(audio_durs),
            "shots": metrics,
        }
        preflight_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
        print(
            f"[PREFLIGHT] 共检查 {len(metrics)} 镜：通过 {len(metrics) - failures}/{len(metrics)}，"
            f"异常 {failures} 镜（详情见 {preflight_path}）。"
        )
        return

    if not args.video or not args.out:
        raise SystemExit("错误: 请提供 (--video 与 --out) 或 (--batch-dir [--out-dir])。")

    render_one_grid(Path(args.video), Path(args.out), force=args.force)


if __name__ == "__main__":
    main()
