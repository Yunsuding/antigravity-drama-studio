#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
下载开源商用字体「霞鹜文楷 GB (LXGW WenKai GB, SIL OFL 1.1)」至 assets/fonts/LXGWWenKaiGB-Regular.ttf。

避免将 18MB+ 字体二进制直接塞入 Git 仓库，克隆仓库后运行一次本脚本即可：
  py -3.12 scripts/download_fonts.py
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
import urllib.request
from pathlib import Path

DEFAULT_URL = "https://github.com/lxgw/LxgwWenKaiGB/releases/latest/download/LXGWWenKaiGB-Regular.ttf"
REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = REPO_ROOT / "assets" / "fonts" / "LXGWWenKaiGB-Regular.ttf"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="自动下载 SIL OFL 1.1 免费商用字幕字体 LXGWWenKaiGB-Regular.ttf")
    parser.add_argument("--url", default=DEFAULT_URL, help="字体下载地址（可替换为国内镜像或自定义发布链接）")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="本地保存路径")
    parser.add_argument("--timeout", type=int, default=90, help="请求超时时间（秒）")
    parser.add_argument("--force", action="store_true", help="强制重新下载覆盖已有字体")
    args = parser.parse_args()

    out_path = args.out.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if out_path.exists() and not args.force and out_path.stat().st_size > 1_000_000:
        print(f"[SKIP] 已存在有效字体文件: {out_path} ({out_path.stat().st_size / (1024 * 1024):.2f} MB)")
        return 0

    tmp_path = out_path.with_suffix(".ttf.download")
    print(f"[INFO] 正在下载 LXGWWenKaiGB-Regular.ttf -> {out_path}")
    print(f"[INFO] 下载源: {args.url}")

    try:
        req = urllib.request.Request(args.url, headers={"User-Agent": "antigravity-drama-studio/1.0"})
        with urllib.request.urlopen(req, timeout=args.timeout) as resp, tmp_path.open("wb") as fout:
            shutil.copyfileobj(resp, fout, length=1024 * 128)
        size = tmp_path.stat().st_size
        if size < 1_000_000:
            raise RuntimeError(f"下载文件体积异常偏小 ({size} B)，可能命中网关拦截页。")
        tmp_path.replace(out_path)
    except Exception as exc:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        print(f"[ERR] 字体下载失败: {exc}", file=sys.stderr)
        print(
            "[HINT] 若直连 GitHub Releases 受限，可开启系统代理或手动从 "
            "https://github.com/lxgw/LxgwWenKaiGB/releases 下载 LXGWWenKaiGB-Regular.ttf 放入 assets/fonts/ 目录。",
            file=sys.stderr,
        )
        return 1

    digest = sha256_file(out_path)
    mb = out_path.stat().st_size / (1024 * 1024)
    print(f"[OK] 下载成功: {out_path} ({mb:.2f} MB, SHA-256={digest[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
