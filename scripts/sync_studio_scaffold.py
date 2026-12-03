#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Antigravity 短剧制片厂脚手架自动同步与“自我进化”校验工具。

功能：
1. --sync（默认）: 扫描当前仓库内 AGENTS.md、.agents/、scripts/*.py、.env.example，
   无损保留 setup_antigravity_studio.py 中的 workspace/* 种子模板，
   全量重写 FILES 字典，并执行往返一致性校验与全量 py_compile。
2. --check: 只读校验 setup_antigravity_studio.py 与磁盘实时文件是否完全一致、无遗漏、且通过 py_compile。
3. --append-lesson: 向 .agents/rules/lessons-learned.md 追加结构化经验条目并自动触发 --sync。
"""

import argparse
import ast
import datetime as dt
import py_compile
import sys
from pathlib import Path


def discover_live_files(root: Path) -> list[Path]:
    """按固定确定性顺序收集所有需要打入 setup_antigravity_studio.py 的脚手架与文档文件。"""
    items: list[Path] = []
    agents_md = root / "AGENTS.md"
    if agents_md.exists():
        items.append(agents_md)

    for rel_dir in (".agents/rules", ".agents/agents"):
        d = root / rel_dir
        if d.exists():
            items.extend(sorted(d.glob("*.md")))

    skills_dir = root / ".agents" / "skills"
    if skills_dir.exists():
        items.extend(sorted(skills_dir.glob("*/SKILL.md")))

    scripts_dir = root / "scripts"
    if scripts_dir.exists():
        items.extend(sorted(scripts_dir.glob("*.py")))

    env_ex = root / ".env.example"
    if env_ex.exists():
        items.append(env_ex)

    return items


def load_files_dict_from_setup(setup_path: Path) -> dict[str, str]:
    """通过 AST 从 setup_antigravity_studio.py 中安全提取 FILES 字典内容。"""
    src = setup_path.read_text(encoding="utf-8")
    mod = ast.parse(src, filename=str(setup_path))
    for node in mod.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "FILES":
                    val = ast.literal_eval(node.value)
                    if not isinstance(val, dict):
                        raise ValueError("setup_antigravity_studio.py 中的 FILES 不是 dict。")
                    return {str(k): str(v) for k, v in val.items()}
    raise ValueError("未在 setup_antigravity_studio.py 中找到 FILES 字典。")


def format_py_string_literal(text: str) -> str:
    """优先使用直观的 r'''...''' 字面量；若含三单引号或以反斜杠/单引号结尾则回退为 repr()。"""
    if "'''" not in text and not text.endswith(("\\", "'")):
        return f"r'''{text}'''"
    return repr(text)


def compile_all_python(root: Path) -> list[str]:
    """对 setup_antigravity_studio.py 与 scripts/*.py 执行语法预编译检查。"""
    targets = [root / "setup_antigravity_studio.py"] + sorted((root / "scripts").glob("*.py"))
    compiled = []
    for p in targets:
        py_compile.compile(str(p), doraise=True)
        compiled.append(p.relative_to(root).as_posix())
    return compiled


def check_sync(root: Path) -> int:
    setup_path = root / "setup_antigravity_studio.py"
    if not setup_path.exists():
        print(f"[ERR] 未找到 {setup_path}", file=sys.stderr)
        return 2

    try:
        files_dict = load_files_dict_from_setup(setup_path)
    except Exception as exc:
        print(f"[ERR] 解析 setup_antigravity_studio.py 失败: {exc}", file=sys.stderr)
        return 2

    live_paths = discover_live_files(root)
    drifts: list[str] = []
    for p in live_paths:
        rel = p.relative_to(root).as_posix()
        disk_text = p.read_text(encoding="utf-8").lstrip("\n")
        if rel not in files_dict:
            drifts.append(f"MISSING_IN_SETUP: {rel}")
            continue
        setup_text = files_dict[rel].lstrip("\n")
        if setup_text != disk_text:
            drifts.append(f"OUT_OF_SYNC: {rel} (disk={len(disk_text)} chars, setup={len(setup_text)} chars)")

    # 同时检查 setup 中除 workspace/ 之外是否有已删除的孤儿条目
    live_rels = {p.relative_to(root).as_posix() for p in live_paths}
    for k in files_dict:
        if not k.startswith("workspace/") and k not in live_rels:
            drifts.append(f"STALE_IN_SETUP: {k}")

    try:
        compiled = compile_all_python(root)
    except Exception as exc:
        print(f"[ERR] py_compile 失败: {exc}", file=sys.stderr)
        return 3

    if drifts:
        print("[DRIFT] 发现以下文件与 setup_antigravity_studio.py 不同步:", file=sys.stderr)
        for d in drifts:
            print(f"  - {d}", file=sys.stderr)
        return 1

    print(
        f"[OK] sync_studio_scaffold --check 通过：全部 {len(live_paths)} 个脚手架/规则/技能/脚本文件已同步，"
        f"{len(compiled)} 个 Python 文件 py_compile 通过。"
    )
    return 0


def sync_scaffold(root: Path) -> int:
    setup_path = root / "setup_antigravity_studio.py"
    raw_setup = setup_path.read_text(encoding="utf-8")
    mod_orig = ast.parse(raw_setup, filename=str(setup_path))

    files_node = None
    main_node = None
    for node in mod_orig.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "FILES":
                    files_node = node
        elif isinstance(node, ast.FunctionDef) and node.name == "main":
            main_node = node

    if files_node is None or main_node is None:
        raise RuntimeError("无法在 setup_antigravity_studio.py 顶层 AST 中定位 FILES 与 def main()。")

    existing_val = ast.literal_eval(files_node.value)
    if not isinstance(existing_val, dict):
        raise RuntimeError("setup_antigravity_studio.py 中的 FILES 不是 dict。")
    existing_dict = {str(k): str(v) for k, v in existing_val.items()}

    raw_lines = raw_setup.splitlines(keepends=True)
    prefix = "".join(raw_lines[: files_node.lineno - 1])
    suffix = "".join(raw_lines[main_node.lineno - 1 :])

    live_paths = discover_live_files(root)
    new_entries: list[tuple[str, str]] = []
    for p in live_paths:
        rel = p.relative_to(root).as_posix()
        content = p.read_text(encoding="utf-8")
        new_entries.append((rel, content))

    # 保留既有 workspace/* 种子模板
    for k, v in existing_dict.items():
        if k.startswith("workspace/"):
            new_entries.append((k, v))

    lines = ["FILES = {\n"]
    for rel, content in new_entries:
        lit = format_py_string_literal(content)
        lines.append(f'    {json_or_repr_key(rel)}: {lit},\n\n')
    lines.append("}\n\n\n")

    candidate_src = prefix + "".join(lines) + suffix

    # 写入前强制在内存中完成 AST 与往返一致校验，绝不写出损坏文件
    mod = ast.parse(candidate_src, filename=str(setup_path))
    parsed_dict = None
    for node in mod.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id == "FILES":
                    parsed_dict = ast.literal_eval(node.value)
    if not isinstance(parsed_dict, dict):
        raise RuntimeError("生成的 candidate FILES 解析失败。")

    for rel, content in new_entries:
        if parsed_dict.get(rel, "").lstrip("\n") != content.lstrip("\n"):
            raise RuntimeError(f"往返一致性校验失败: {rel}")

    setup_path.write_text(candidate_src, encoding="utf-8")
    compiled = compile_all_python(root)
    print(
        f"[OK] 已将 {len(live_paths)} 个实时文件 + {len(new_entries) - len(live_paths)} 个工作区模板同步写入 "
        f"{setup_path.name}，并完成 {len(compiled)} 个脚本 py_compile 校验。"
    )
    return 0


def json_or_repr_key(key: str) -> str:
    escaped = key.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def append_lesson(root: Path, title: str, symptom: str, cause: str, fix: str) -> int:
    ledger = root / ".agents" / "rules" / "lessons-learned.md"
    if not ledger.exists():
        raise FileNotFoundError(f"未找到经验台账文件: {ledger}")
    date_str = dt.date.today().isoformat()
    block = (
        f"\n## {title}（{date_str}）\n"
        f"- **问题现象**：{symptom}\n"
        f"- **根因定位**：{cause}\n"
        f"- **永久修复与规范**：{fix}\n"
    )
    cur = ledger.read_text(encoding="utf-8").rstrip() + "\n"
    ledger.write_text(cur + block, encoding="utf-8")
    print(f"[OK] 已记录新经验条目至 {ledger.relative_to(root).as_posix()}: {title}")
    return sync_scaffold(root)


def main() -> int:
    parser = argparse.ArgumentParser(description="同步脚手架到 setup_antigravity_studio.py 并校验一致性")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent), help="仓库根目录")
    parser.add_argument("--check", action="store_true", help="只读校验是否同步与通过 py_compile")
    parser.add_argument("--sync", action="store_true", help="同步实时文件到 setup_antigravity_studio.py（默认行为）")
    parser.add_argument("--append-lesson", default="", help="追加一条结构化经验标题（需配合 --symptom/--cause/--fix）")
    parser.add_argument("--symptom", default="", help="问题现象")
    parser.add_argument("--cause", default="", help="根因定位")
    parser.add_argument("--fix", default="", help="永久修复与规范")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if args.append_lesson:
        if not (args.symptom and args.cause and args.fix):
            raise SystemExit("错误: 使用 --append-lesson 时必须同时提供 --symptom、--cause 与 --fix。")
        rc = append_lesson(root, args.append_lesson.strip(), args.symptom.strip(), args.cause.strip(), args.fix.strip())
        if rc != 0:
            return rc
        return check_sync(root)

    if args.check and not args.sync:
        return check_sync(root)

    rc = sync_scaffold(root)
    if rc != 0:
        return rc
    return check_sync(root)


if __name__ == "__main__":
    raise SystemExit(main())
