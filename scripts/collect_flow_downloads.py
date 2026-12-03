#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动归集并清空 Antigravity 内置浏览器沙盒下载目录 (browser_sandbox/downloads)：
1. 自动从 workspace/00_project_state.json 读取当前活跃剧集名，定位到 workspace/series/<剧名>/；
2. 智能识别角色定妆图、常驻场景道具图、分集首尾帧 (自动提纯最新版并归档历史版)、以及正片/备选 MP4 视频；
3. 基于 SHA-256 自动去重，写入溯源清单 flow_download_manifest.json，并彻底清空临时沙盒下载目录。
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import time
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sanitize_dirname(name: str) -> str:
    cleaned = re.sub(r'[<>:"/\\|?*]+', "_", name.strip())
    return cleaned or "Untitled_Series"


def strip_flow_hash(stem: str) -> str:
    """剥离 Flow 下载自动追加的 _8位hex 后缀（如 Widow_Front_f728d2cc -> Widow_Front）。"""
    return re.sub(r"_[0-9a-fA-F]{8}(?:_\d+)?$", "", stem)


def ensure_series_dirs(series_root: Path, episode: int | None = None) -> dict[str, Path]:
    dirs = {
        "docs": series_root / "00_docs",
        "characters": series_root / "01_assets" / "characters",
        "scenes_props": series_root / "01_assets" / "scenes_props",
        "episodes": series_root / "02_episodes",
        "drafts": series_root / "03_drafts",
        "exports": series_root / "04_exports",
    }
    if episode is not None:
        ep_tag = f"ep{episode:02d}"
        ep_root = dirs["episodes"] / ep_tag
        dirs.update(
            {
                "ep_root": ep_root,
                "frames": ep_root / "frames",
                "frames_history": ep_root / "frames" / "_history",
                "renders": ep_root / "renders",
                "qa_grids": ep_root / "renders" / "_qa_grids",
                "raw_takes": ep_root / "renders" / "_raw_takes",
                "audio": ep_root / "audio",
                "subtitles": ep_root / "subtitles",
            }
        )
    for d in dirs.values():
        d.mkdir(parents=True, exist_ok=True)
    return dirs


def discover_sandbox_download_dirs(
    subagent_id: str | None, explicit_dir: str | None, all_sandboxes: bool
) -> list[Path]:
    brain_root = Path.home() / ".gemini" / "antigravity" / "brain"
    if explicit_dir:
        p = Path(explicit_dir)
        return [p] if p.exists() else []
    if subagent_id:
        p = brain_root / subagent_id.strip() / "browser_sandbox" / "downloads"
        if p.exists() and any(p.iterdir()):
            return [p]
        # Antigravity 内置 browser 子代理实际常将下载写入父会话 brain/<parent_id>/browser_sandbox/downloads
        transcript = brain_root / subagent_id.strip() / ".system_generated" / "logs" / "transcript.jsonl"
        if transcript.exists():
            txt = transcript.read_text(encoding="utf-8", errors="ignore")
            parent_ids = re.findall(r"brain[/\\]+([0-9a-fA-F-]{36})[/\\]+browser_sandbox[/\\]+downloads", txt)
            found: list[Path] = []
            for uid in dict.fromkeys(parent_ids):
                cand = brain_root / uid / "browser_sandbox" / "downloads"
                if cand.exists() and any(cand.iterdir()) and cand not in found:
                    found.append(cand)
            if found:
                return found
        return []
    if all_sandboxes:
        if not brain_root.exists():
            return []
        return sorted(dl for dl in brain_root.glob("*/browser_sandbox/downloads") if dl.is_dir() and any(dl.iterdir()))
    raise SystemExit(
        "安全拦截: 为避免干扰其他正在并行运行的会话，请指定 --subagent-id <浏览器子代理ID>，"
        "或在确认无其他会话运行时显式传入 --all-sandboxes。"
    )


def index_existing_hashes(series_root: Path) -> dict[str, str]:
    """扫描当前剧集目录下已有媒体文件的 SHA-256，用于秒级去重。"""
    hash_map: dict[str, str] = {}
    media_exts = {".mp4", ".mov", ".webm", ".jpg", ".jpeg", ".png", ".webp"}
    if not series_root.exists():
        return hash_map
    for p in series_root.rglob("*"):
        if p.is_file() and p.suffix.lower() in media_exts and "03_drafts" not in p.parts:
            try:
                hash_map[sha256_file(p)] = p.relative_to(series_root).as_posix()
            except OSError:
                pass
    return hash_map


def load_shot_map(raw_arg: str | None) -> dict[str, str]:
    if not raw_arg:
        return {}
    p = Path(raw_arg)
    if p.exists() and p.is_file():
        return json.loads(p.read_text(encoding="utf-8"))
    return json.loads(raw_arg)


def match_shot_target(filename: str, shot_map: dict[str, str]) -> str | None:
    for key, val in shot_map.items():
        if key == filename or key in filename:
            shot_stem = Path(val).stem
            return f"{shot_stem}.mp4"
    return None


def main():
    parser = argparse.ArgumentParser(description="自动将 Flow 浏览器沙盒下载文件按剧集与资产类型归档并清空沙盒")
    parser.add_argument("--series", default=None, help="剧集名称（默认自动读取 workspace/00_project_state.json）")
    parser.add_argument("--episode", type=int, default=1, help="默认归属集数编号（如 1 -> ep01）")
    parser.add_argument("--subagent-id", default=None, help="仅收割指定 browser 子代理 conversationId 的沙盒（并发安全推荐）")
    parser.add_argument("--downloads-dir", default=None, help="指定单个 browser_sandbox/downloads 路径")
    parser.add_argument("--all-sandboxes", action="store_true", help="扫描并清空全部历史沙盒（仅在无其他会话并发下载时使用）")
    parser.add_argument("--shot-map", default=None, help="视频文件名到 shot_XX 的映射 JSON 字符串或文件路径")
    parser.add_argument("--dry-run", action="store_true", help="仅打印拟执行的归档动作，不实际移动文件")
    args = parser.parse_args()

    state_file = Path("workspace/00_project_state.json")
    state_data = {}
    if state_file.exists():
        state_data = json.loads(state_file.read_text(encoding="utf-8"))

    series_name = args.series or state_data.get("project_title") or "Default_Series"
    locked_assets = [str(x).lower() for x in state_data.get("locked_flow_assets", [])]
    series_dir_name = sanitize_dirname(series_name)
    series_root = Path("workspace/series") / series_dir_name
    dirs = ensure_series_dirs(series_root, episode=args.episode)

    dl_dirs = discover_sandbox_download_dirs(args.subagent_id, args.downloads_dir, args.all_sandboxes)
    if not dl_dirs:
        print("[INFO] 目标 browser_sandbox/downloads 已干净无残留文件。")
        return

    existing_hashes = index_existing_hashes(series_root)
    shot_map = load_shot_map(args.shot_map)

    manifest_path = dirs["raw_takes"] / "flow_download_manifest.json"
    manifest: list[dict] = []
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            manifest = []

    TEMP_EXTS = {".crdownload", ".part", ".tmp", ".download"}
    all_files: list[Path] = []
    for d in dl_dirs:
        for p in sorted(d.rglob("*")):
            if p.is_file() and p.suffix.lower() not in TEMP_EXTS:
                all_files.append(p)

    moved_count = 0
    dedup_count = 0
    IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
    VID_EXTS = {".mp4", ".mov", ".webm"}

    frame_re = re.compile(r"(?i)^ep(\d+)_s(\d+)_(frame|start|end|zoom)(?:_v(\d+))?")
    char_re = re.compile(r"(?i)(_front|_full|_side|_profile|^lead_|^char_|^shen_|^lin_|^zhao_|^widow_|^clerk_|^coroner_)")
    scene_re = re.compile(r"(?i)(^loc_|^scene_|^hall_|^morgue_|^ref_|_court|_pit|_yard|_bg|scroll_|room_|street_)")

    def _sort_priority(p: Path) -> tuple[int, float, str]:
        """优先处理已规范命名的资产/首尾帧/映射镜头，避免改名前下载的同哈希临时图抢先落入 _history。"""
        ext_l = p.suffix.lower()
        stem_clean = strip_flow_hash(p.stem)
        is_named = False
        if ext_l in IMG_EXTS:
            is_named = bool(
                frame_re.match(p.stem)
                or char_re.search(stem_clean)
                or scene_re.search(stem_clean)
                or stem_clean.lower() in locked_assets
            )
        elif ext_l in VID_EXTS:
            is_named = match_shot_target(p.name, shot_map) is not None
        return (0 if is_named else 1, p.stat().st_mtime, p.name)

    # 规范命名优先 + 按修改时间升序，确保同槽位首尾帧的新版本后处理并成为主文件
    all_files.sort(key=_sort_priority)

    for src in all_files:
        ext = src.suffix.lower()
        f_hash = sha256_file(src)

        # 1. 全局精确去重：如果完全相同的文件已在剧集目录中，记录溯源后直接清理沙盒副本
        if f_hash in existing_hashes:
            matched_rel = existing_hashes[f_hash]
            print(f"[DEDUP] {src.name} == {matched_rel} (清理沙盒重复副本)")
            manifest.append(
                {
                    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
                    "source_sandbox": src.parent.parent.parent.name,
                    "original_name": src.name,
                    "sha256": f_hash,
                    "action": "deduplicated",
                    "target_rel": matched_rel,
                }
            )
            if not args.dry_run:
                src.unlink(missing_ok=True)
            dedup_count += 1
            continue

        target_path: Path | None = None
        mapped_shot: str | None = None
        category = "misc"

        if ext in IMG_EXTS:
            m_frame = frame_re.match(src.stem)
            clean_stem = strip_flow_hash(src.stem)
            if m_frame:
                ep_n = int(m_frame.group(1))
                shot_n = int(m_frame.group(2))
                role_cap = m_frame.group(3).capitalize()
                ep_dirs = ensure_series_dirs(series_root, episode=ep_n)
                canonical_name = f"Ep{ep_n:02d}_S{shot_n:02d}_{role_cap}{ext}"
                canonical_target = ep_dirs["frames"] / canonical_name
                if canonical_target.exists() and not args.dry_run:
                    # 将旧版首尾帧退入 _history 保留备查（防同秒命名冲突）
                    prev_hash6 = sha256_file(canonical_target)[:6]
                    hist_name = f"Ep{ep_n:02d}_S{shot_n:02d}_{role_cap}_prev_{int(canonical_target.stat().st_mtime)}_{prev_hash6}{canonical_target.suffix}"
                    shutil.move(str(canonical_target), str(ep_dirs["frames_history"] / hist_name))
                target_path = canonical_target
                category = f"ep{ep_n:02d}_frame"
            elif char_re.search(clean_stem) or any(
                clean_stem.lower().startswith(a) and ("front" in a or "full" in a) for a in locked_assets
            ):
                target_path = dirs["characters"] / f"{clean_stem}{ext}"
                category = "character_asset"
            elif scene_re.search(clean_stem) or clean_stem.lower() in locked_assets:
                target_path = dirs["scenes_props"] / f"{clean_stem}{ext}"
                category = "scene_prop_asset"
            else:
                target_path = dirs["frames_history"] / src.name
                category = "frame_misc_history"

        elif ext in VID_EXTS:
            mapped_shot = match_shot_target(src.name, shot_map)
            if mapped_shot:
                cand = dirs["renders"] / mapped_shot
                if cand.exists() and not args.dry_run:
                    prev_name = f"{cand.stem}_prev_{int(cand.stat().st_mtime)}{cand.suffix}"
                    shutil.move(str(cand), str(dirs["raw_takes"] / prev_name))
                target_path = cand
                category = f"ep{args.episode:02d}_render_shot"
            else:
                target_path = dirs["raw_takes"] / src.name
                category = f"ep{args.episode:02d}_raw_take"
        else:
            target_path = dirs["raw_takes"] / src.name
            category = "other"

        # 防止同目录文件名意外覆盖
        if target_path.exists() and category not in {c for c in [f"ep{args.episode:02d}_render_shot"] if mapped_shot} and not category.endswith("_frame"):
            target_path = target_path.with_name(f"{target_path.stem}_{f_hash[:6]}{target_path.suffix}")

        rel_dest = target_path.relative_to(series_root).as_posix()
        print(f"[MOVE ] [{category}] {src.name} -> {series_root.as_posix()}/{rel_dest}")

        if not args.dry_run:
            target_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(target_path))
            existing_hashes[f_hash] = rel_dest

        manifest.append(
            {
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "source_sandbox": src.parent.parent.parent.name,
                "original_name": src.name,
                "sha256": f_hash,
                "action": "moved",
                "category": category,
                "target_rel": rel_dest,
            }
        )
        moved_count += 1

    if not args.dry_run:
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=" * 68)
    print(f"[完成] 剧集《{series_name}》资产归集完毕：归档新文件 {moved_count} 个，清理重复沙盒副本 {dedup_count} 个。")
    print(f"[目录] {series_root.resolve()}")
    print("=" * 68)


if __name__ == "__main__":
    main()
