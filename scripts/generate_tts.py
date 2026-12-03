#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""调用 Google Vertex AI / AI Studio (gemini-3.8-flash-tts) 批量合成短剧多角色对白并自动切除首尾静音气口。"""

import argparse
import io
import json
import os
import struct
import time
import wave
from pathlib import Path


def load_dotenv_if_present():
    env_path = Path(".env")
    if env_path.exists():
        for raw in env_path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def extract_pcm16_meta(raw_audio: bytes, default_rate: int = 24000) -> tuple[bytes, int, int]:
    """兼容裸 PCM16 与带 RIFF/WAVE 头的音频字节流，返回 (pcm_bytes, sample_rate, channels)。"""
    if len(raw_audio) >= 12 and raw_audio[:4] == b"RIFF" and raw_audio[8:12] == b"WAVE":
        try:
            with wave.open(io.BytesIO(raw_audio), "rb") as wf:
                return wf.readframes(wf.getnframes()), wf.getframerate(), wf.getnchannels()
        except wave.Error:
            # 兼容流式 WAV (data chunk 长度为 0xFFFFFFFF 的情况)
            pos = 12
            channels = 1
            sample_rate = default_rate
            while pos + 8 <= len(raw_audio):
                chunk_id = raw_audio[pos : pos + 4]
                chunk_size = struct.unpack("<I", raw_audio[pos + 4 : pos + 8])[0]
                pos += 8
                if chunk_id == b"fmt " and pos + 8 <= len(raw_audio):
                    channels = struct.unpack("<H", raw_audio[pos + 2 : pos + 4])[0]
                    sample_rate = struct.unpack("<I", raw_audio[pos + 4 : pos + 8])[0]
                elif chunk_id == b"data":
                    end = len(raw_audio) if chunk_size == 0xFFFFFFFF else min(len(raw_audio), pos + chunk_size)
                    return raw_audio[pos:end], sample_rate, channels
                pos += chunk_size + (chunk_size % 2)
    return raw_audio, default_rate, 1


def trim_pcm16_silence(
    pcm_bytes: bytes, sample_rate: int = 24000, channels: int = 1, threshold: int = 350, pad_ms: int = 50
) -> bytes:
    """切除首尾多余静音气口（默认保留约 50ms 自然缓冲），避免短视频节奏拖沓。"""
    frame_bytes = 2 * max(1, channels)
    total_frames = len(pcm_bytes) // frame_bytes
    if total_frames < 2:
        return pcm_bytes
    usable = pcm_bytes[: total_frames * frame_bytes]
    samples = struct.unpack(f"<{total_frames * channels}h", usable)
    if channels == 1:
        non_silent = [i for i, s in enumerate(samples) if abs(s) > threshold]
    else:
        non_silent = [
            f for f in range(total_frames)
            if max(abs(samples[f * channels + c]) for c in range(channels)) > threshold
        ]
    if not non_silent:
        return usable
    pad_frames = int(sample_rate * pad_ms / 1000)
    start_f = max(0, non_silent[0] - pad_frames)
    end_f = min(total_frames, non_silent[-1] + pad_frames + 1)
    return usable[start_f * frame_bytes : end_f * frame_bytes]


def save_wav(out_path: Path, pcm_bytes: bytes, sample_rate: int = 24000, channels: int = 1):
    with wave.open(str(out_path), "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(pcm_bytes)


def build_genai_client():
    from google import genai

    use_vertex = os.getenv("GOOGLE_GENAI_USE_VERTEXAI", "").strip().lower() in ("1", "true", "yes")
    gcp_project = os.getenv("GOOGLE_CLOUD_PROJECT", "").strip()
    gcp_location = os.getenv("GOOGLE_CLOUD_LOCATION", "global").strip() or "global"
    api_key = os.getenv("GEMINI_API_KEY", "").strip() or os.getenv("GOOGLE_API_KEY", "").strip()

    if use_vertex or (gcp_project and gcp_project != "your_gcp_project_id_here"):
        if not gcp_project or gcp_project == "your_gcp_project_id_here":
            raise SystemExit(
                "错误: 已启用 Vertex AI 模式，但未在 .env 中设置有效的 GOOGLE_CLOUD_PROJECT。"
                "请先复制 .env.example 为 .env 并填入你的 GCP 项目 ID（同时运行 gcloud auth application-default login）。"
            )
        # 移除 API Key 环境变量防止与 ADC Vertex AI 鉴权互斥冲突
        os.environ.pop("GEMINI_API_KEY", None)
        os.environ.pop("GOOGLE_API_KEY", None)
        return genai.Client(
            vertexai=True,
            project=gcp_project,
            location=gcp_location,
        )

    if api_key and api_key != "your_google_ai_studio_api_key_here":
        return genai.Client(api_key=api_key)

    raise SystemExit(
        "错误: 未检测到有效鉴权配置。请在 .env 中配置 Vertex AI (GOOGLE_GENAI_USE_VERTEXAI=true + GOOGLE_CLOUD_PROJECT) "
        "或 AI Studio (GEMINI_API_KEY)。"
    )


def main():
    parser = argparse.ArgumentParser(description="批量调用 Gemini 3.8 Flash TTS 生成短剧分镜对白音频")
    parser.add_argument("--script", required=True, help="剧本 JSON 路径 (如 workspace/02_episodes_script.json)")
    parser.add_argument("--episode", type=int, required=True, help="目标集数编号 (如 1)")
    parser.add_argument("--out-dir", required=True, help="输出音频目录 (如 workspace/series/<剧名>/02_episodes/ep01/audio)")
    parser.add_argument("--lite", action="store_true", help="使用高性价比 gemini-3.8-flash-lite-tts 模型")
    parser.add_argument("--force", action="store_true", help="强制重新合成已存在的有效音频文件（默认自动断点跳过）")
    args = parser.parse_args()

    load_dotenv_if_present()
    from google.genai import types

    model_id = "gemini-3.8-flash-lite-tts" if args.lite else "gemini-3.8-flash-tts"
    client = build_genai_client()

    data = json.loads(Path(args.script).read_text(encoding="utf-8"))
    voice_map = data.get("voice_cast", {"Narrator": "Charon", "Lead_A": "Kore", "Lead_B": "Puck"})
    episodes = [ep for ep in data.get("episodes", []) if ep.get("episode") == args.episode]
    if not episodes:
        raise SystemExit(f"未在 {args.script} 中找到第 {args.episode} 集数据。")

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    durations_report = []

    for beat in episodes[0].get("beats", []):
        shot_id = beat.get("shot_id", "shot_00")
        lines = beat.get("dialogue", [])
        if not lines:
            continue

        wav_file = out_dir / f"{shot_id}.wav"
        if not args.force and wav_file.exists() and wav_file.stat().st_size > 1024:
            try:
                with wave.open(str(wav_file), "rb") as wf:
                    sec = round(wf.getnframes() / max(1, wf.getframerate()), 2)
                durations_report.append({"shot_id": shot_id, "wav": str(wav_file), "duration_sec": sec})
                print(f"[SKIP] {shot_id} 已存在有效音频 ({sec}s)，断点跳过")
                continue
            except wave.Error:
                pass

        speakers_in_shot = []
        for item in lines:
            spk = item["speaker"]
            if spk not in speakers_in_shot:
                speakers_in_shot.append(spk)

        if len(speakers_in_shot) == 1:
            spk = speakers_in_shot[0]
            v_name = voice_map.get(spk, "Kore")
            text_body = " ".join(item["text"] for item in lines)
            prompt = text_body
            speech_cfg = types.SpeechConfig(
                voice_config=types.VoiceConfig(
                    prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=v_name)
                )
            )
        else:
            # 原生双人对话模式 (MultiSpeakerVoiceConfig 最多支持 2 个独立角色同场对话)
            active_speakers = speakers_in_shot[:2]
            script_lines = []
            for item in lines:
                spk = item["speaker"] if item["speaker"] in active_speakers else active_speakers[0]
                script_lines.append(f"{spk}: {item['text']}")
            prompt = "\n".join(script_lines)
            speech_cfg = types.SpeechConfig(
                multi_speaker_voice_config=types.MultiSpeakerVoiceConfig(
                    speaker_voice_configs=[
                        types.SpeakerVoiceConfig(
                            speaker=s,
                            voice_config=types.VoiceConfig(
                                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                                    voice_name=voice_map.get(s, "Kore")
                                )
                            ),
                        )
                        for s in active_speakers
                    ]
                )
            )

        resp = None
        for attempt in range(5):
            try:
                resp = client.models.generate_content(
                    model=model_id,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_modalities=["AUDIO"],
                        speech_config=speech_cfg,
                    ),
                )
                break
            except Exception as e:
                err_msg = str(e)
                if "429" in err_msg or "RESOURCE_EXHAUSTED" in err_msg:
                    backoff = (attempt + 1) * 6
                    print(f"[RETRY 429] {shot_id} 触发频控，等待 {backoff} 秒后重试 (第 {attempt+1} 次)...")
                    time.sleep(backoff)
                else:
                    raise
        if resp is None:
            raise RuntimeError(f"镜头 {shot_id} 语音合成重试 5 次后仍失败。")

        # 每次调用后平滑等待 2 秒，避免打满 Vertex AI RPM
        time.sleep(2)
        raw_audio = resp.candidates[0].content.parts[0].inline_data.data
        pcm_raw, sample_rate, channels = extract_pcm16_meta(raw_audio)
        trimmed_audio = trim_pcm16_silence(pcm_raw, sample_rate=sample_rate, channels=channels)
        wav_file = out_dir / f"{shot_id}.wav"
        save_wav(wav_file, trimmed_audio, sample_rate=sample_rate, channels=channels)
        sec = round(len(trimmed_audio) / (sample_rate * 2 * max(1, channels)), 2)
        durations_report.append({"shot_id": shot_id, "wav": str(wav_file), "duration_sec": sec})
        print(f"[OK] {shot_id} -> {wav_file} ({sec}s)")

    (out_dir / "durations.json").write_text(
        json.dumps(durations_report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"全部语音合成完毕，时长报告已保存至 {out_dir / 'durations.json'}")


if __name__ == "__main__":
    main()
