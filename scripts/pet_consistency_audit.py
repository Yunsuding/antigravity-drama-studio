#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
3D 萌宠 CGI 专轨 0-CCU 视觉一致性、跨物种防串色与同场景光影审计工具（替代人类 ArcFace）。

用法示例：
  py -3.12 scripts/pet_consistency_audit.py \
    --series-root "workspace/series/Demo_3D_Pet_Series" \
    --assets "workspace/series/Demo_3D_Pet_Series/00_docs/01c_assets_ep01_v3.json" \
    --out-json "workspace/series/Demo_3D_Pet_Series/05_compliance_logs/pet_asset_audit_ep01_v3.json"
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any

from PIL import Image

TARGET_768 = (768, 1344)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def cosine_sim_vec(v1: list[float], v2: list[float]) -> float:
    dot = sum(a * b for a, b in zip(v1, v2))
    n1 = math.sqrt(sum(a * a for a in v1))
    n2 = math.sqrt(sum(b * b for b in v2))
    if n1 == 0.0 or n2 == 0.0:
        return 0.0
    return round(dot / (n1 * n2), 4)


def rgb_hist_vec(img_path: Path) -> list[float]:
    with Image.open(img_path) as im:
        rgb = im.convert("RGB").resize((256, 256), Image.Resampling.BILINEAR)
        return [float(x) for x in rgb.histogram()]


def thumb_struct_vec(img_path: Path) -> list[float]:
    with Image.open(img_path) as im:
        rgb = im.convert("RGB").resize((32, 48), Image.Resampling.BILINEAR)
        raw = list(rgb.getdata())
        return [float(c) for px in raw for c in px]


def mean_luminance(img_path: Path) -> float:
    with Image.open(img_path) as im:
        rgb = im.convert("RGB").resize((128, 128), Image.Resampling.BILINEAR)
        pxs = list(rgb.getdata())
        if not pxs:
            return 0.0
        total = sum(0.299 * r + 0.587 * g + 0.114 * b for r, g, b in pxs)
        return round(total / len(pxs), 2)


def main() -> int:
    parser = argparse.ArgumentParser(description="3D 萌宠 CGI V3 母版存在性、分辨率与视觉一致性审计（0 CCU）")
    parser.add_argument("--series-root", required=True, type=Path, help="剧集根目录")
    parser.add_argument("--assets", required=True, type=Path, help="01c_assets_*.json 路径")
    parser.add_argument("--out-json", required=True, type=Path, help="输出审计 JSON 路径")
    args = parser.parse_args()

    series_root = args.series_root.resolve()
    assets_doc = json.loads(args.assets.resolve().read_text(encoding="utf-8"))

    errors: list[str] = []
    warnings: list[str] = []
    asset_records: list[dict[str, Any]] = []
    checked_paths: set[str] = set()

    def verify_asset_file(asset_id: str, role_slot: str, rel_path: str | None, expect_768: bool) -> Path | None:
        if not rel_path:
            return None
        full = series_root / rel_path
        if not full.exists():
            errors.append(f"MISSING_FILE: [{asset_id}.{role_slot}] {rel_path}")
            return None
        with Image.open(full) as im:
            w, h = im.size
        if expect_768 and (w, h) != TARGET_768:
            errors.append(f"BAD_RESOLUTION: [{asset_id}.{role_slot}] {rel_path} is {w}x{h}, expected {TARGET_768[0]}x{TARGET_768[1]}")
        norm_rel = rel_path.replace("\\", "/")
        if norm_rel not in checked_paths:
            checked_paths.add(norm_rel)
            asset_records.append(
                {
                    "asset_id": asset_id,
                    "slot": role_slot,
                    "path_rel": norm_rel,
                    "size": [w, h],
                    "is_768x1344": (w, h) == TARGET_768,
                    "mean_luminance": mean_luminance(full),
                    "sha256": sha256_file(full),
                }
            )
        return full

    chars_by_id: dict[str, dict[str, Any]] = {}
    for ch in assets_doc.get("characters", []):
        cid = str(ch.get("id", "UNKNOWN"))
        chars_by_id[cid] = ch
        verify_asset_file(cid, "turnaround_master_rel", ch.get("turnaround_master_rel"), expect_768=False)
        verify_asset_file(cid, "front_path_768x1344", ch.get("front_path_768x1344"), expect_768=True)
        verify_asset_file(cid, "face_path_768x1344", ch.get("face_path_768x1344"), expect_768=True)

    scenes_list = assets_doc.get("scenes", [])
    for sc in scenes_list:
        sid = str(sc.get("id", "UNKNOWN"))
        verify_asset_file(sid, "master_rel", sc.get("master_rel"), expect_768=False)
        verify_asset_file(sid, "path_768x1344", sc.get("path_768x1344"), expect_768=True)

    for pr in assets_doc.get("props", []):
        pid = str(pr.get("id", "UNKNOWN"))
        verify_asset_file(pid, "master_rel", pr.get("master_rel"), expect_768=False)
        verify_asset_file(pid, "path_768x1344", pr.get("path_768x1344"), expect_768=True)

    intra_char_metrics: dict[str, Any] = {}
    inter_species_metrics: dict[str, Any] = {}
    scene_lighting_metrics: dict[str, Any] = {}

    # 1. Intra-character consistency: Front vs Face_V3 & Parent vs Derivative
    for cid, ch in chars_by_id.items():
        front_rel = ch.get("front_path_768x1344")
        face_rel = ch.get("face_path_768x1344")
        if front_rel and face_rel and front_rel != face_rel:
            pf, pface = series_root / front_rel, series_root / face_rel
            if pf.exists() and pface.exists():
                intra_char_metrics[f"{cid}_Front_vs_Face"] = {
                    "rgb_hist_cosine": cosine_sim_vec(rgb_hist_vec(pf), rgb_hist_vec(pface)),
                    "spatial_struct_cosine": cosine_sim_vec(thumb_struct_vec(pf), thumb_struct_vec(pface)),
                    "luminance_delta": round(abs(mean_luminance(pf) - mean_luminance(pface)), 2),
                }
        if ch.get("is_derivative") and ch.get("parent_id"):
            parent = chars_by_id.get(str(ch["parent_id"]))
            if parent:
                p_front_rel = parent.get("front_path_768x1344")
                if p_front_rel and front_rel:
                    pa, pb = series_root / p_front_rel, series_root / front_rel
                    if pa.exists() and pb.exists():
                        intra_char_metrics[f"{ch['parent_id']}_vs_{cid}_Front"] = {
                            "rgb_hist_cosine": cosine_sim_vec(rgb_hist_vec(pa), rgb_hist_vec(pb)),
                            "spatial_struct_cosine": cosine_sim_vec(thumb_struct_vec(pa), thumb_struct_vec(pb)),
                            "luminance_delta": round(abs(mean_luminance(pa) - mean_luminance(pb)), 2),
                        }
                p_face_rel = parent.get("face_path_768x1344")
                if p_face_rel and face_rel:
                    pa, pb = series_root / p_face_rel, series_root / face_rel
                    if pa.exists() and pb.exists():
                        intra_char_metrics[f"{ch['parent_id']}_vs_{cid}_Face"] = {
                            "rgb_hist_cosine": cosine_sim_vec(rgb_hist_vec(pa), rgb_hist_vec(pb)),
                            "spatial_struct_cosine": cosine_sim_vec(thumb_struct_vec(pa), thumb_struct_vec(pb)),
                            "luminance_delta": round(abs(mean_luminance(pa) - mean_luminance(pb)), 2),
                        }

    # 2. Inter-species palette separation (base non-derivative characters)
    base_chars = [
        ch for ch in assets_doc.get("characters", [])
        if not ch.get("is_derivative", False) and ch.get("front_path_768x1344")
    ]
    for i in range(len(base_chars)):
        for j in range(i + 1, len(base_chars)):
            ca, cb = base_chars[i], base_chars[j]
            pa = series_root / ca["front_path_768x1344"]
            pb = series_root / cb["front_path_768x1344"]
            if pa.exists() and pb.exists():
                rgb_cos = cosine_sim_vec(rgb_hist_vec(pa), rgb_hist_vec(pb))
                pair_key = f"{ca['id']}_vs_{cb['id']}"
                inter_species_metrics[pair_key] = {
                    "rgb_hist_cosine": rgb_cos,
                    "spatial_struct_cosine": cosine_sim_vec(thumb_struct_vec(pa), thumb_struct_vec(pb)),
                    "palette_separated": rgb_cos <= 0.92,
                }
                if rgb_cos > 0.92:
                    warnings.append(
                        f"PALETTE_OVERLAP_WARN: {pair_key} rgb_hist_cosine={rgb_cos} > 0.92 (注意多宠同框防串色)."
                    )

    # 3. Same-scene multi-angle lighting cohesion
    by_group: dict[str, list[dict[str, Any]]] = {}
    for sc in scenes_list:
        grp = str(sc.get("scene_group") or "DEFAULT")
        by_group.setdefault(grp, []).append(sc)

    for grp, sc_items in by_group.items():
        for i in range(len(sc_items)):
            for j in range(i + 1, len(sc_items)):
                sa, sb = sc_items[i], sc_items[j]
                ra, rb = sa.get("path_768x1344"), sb.get("path_768x1344")
                if not ra or not rb:
                    continue
                pa, pb = series_root / ra, series_root / rb
                if pa.exists() and pb.exists():
                    lum_delta = round(abs(mean_luminance(pa) - mean_luminance(pb)), 2)
                    scene_lighting_metrics[f"{sa['id']}_vs_{sb['id']}"] = {
                        "scene_group": grp,
                        "rgb_hist_cosine": cosine_sim_vec(rgb_hist_vec(pa), rgb_hist_vec(pb)),
                        "spatial_struct_cosine": cosine_sim_vec(thumb_struct_vec(pa), thumb_struct_vec(pb)),
                        "mean_luminance_delta": lum_delta,
                    }

    report = {
        "audit_type": "3D_PET_CGI_V3_ASSET_AND_CONSISTENCY_AUDIT",
        "audited_at": dt.datetime.now().astimezone().isoformat(),
        "series_title": assets_doc.get("series_title"),
        "episode": assets_doc.get("episode"),
        "total_verified_files": len(asset_records),
        "total_768x1344_tensors": sum(1 for r in asset_records if r["is_768x1344"]),
        "all_768x1344_verified": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "consistency_metrics": {
            "intra_character": intra_char_metrics,
            "inter_species_palette_separation": inter_species_metrics,
            "scene_multi_angle_lighting": scene_lighting_metrics,
        },
        "assets": asset_records,
    }

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(
        f"[PetAudit] files={len(asset_records)}, 768x1344={report['total_768x1344_tensors']}, "
        f"errors={len(errors)}, warnings={len(warnings)} -> {args.out_json}"
    )
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [ERR]  {e}", file=sys.stderr)

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
