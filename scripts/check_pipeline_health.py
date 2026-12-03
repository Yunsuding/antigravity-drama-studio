#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
长链路防断连与 GPU 空转防泄漏健康检查探针 (<1s 本地执行)。

供周期心跳 Cron 任务唤醒后第一时间核对：
1. 读取 workspace/00_project_state.json 当前主状态与活跃分集断点进度；
2. 带 timeout=15 安全查询 `colab usage`（Current balance / Usage rate / Active assignments）；
3. 自动判定是否存在断连中断（未到 GATE 态）或 GPU 闲置泄漏（处于 GATE 态但 Active assignments > 0），并给出下一步明确动作。
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any


def safe_colab_usage(timeout_s: int = 15) -> dict[str, Any]:
    """带硬超时安全调用 colab usage 解析算力余额与活跃分配数。"""
    try:
        proc = subprocess.run(
            ["colab", "usage"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
            timeout=timeout_s,
        )
        raw = (proc.stdout or "") + "\n" + (proc.stderr or "")
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": f"colab usage timed out after {timeout_s}s"}
    except FileNotFoundError:
        return {"ok": False, "error": "colab CLI not installed"}

    bal_m = re.search(r"Current balance:\s*([0-9.]+)", raw)
    rate_m = re.search(r"Usage rate:\s*([0-9.]+/hr)", raw)
    act_m = re.search(r"Active assignments:\s*(\d+)", raw)
    return {
        "ok": proc.returncode == 0,
        "balance_ccu": float(bal_m.group(1)) if bal_m else None,
        "usage_rate": rate_m.group(1) if rate_m else None,
        "active_assignments": int(act_m.group(1)) if act_m else None,
    }


def safe_colab_all_accounts(timeout_s: int = 15) -> dict[str, Any]:
    """若已安装 colab-ext v0.3.0+，汇总所有账号的活跃 Colab GPU 会话防跨号泄漏。"""
    try:
        proc = subprocess.run(
            ["colab", "sessions", "--all", "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
            timeout=timeout_s,
        )
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return {"supported": False}

    if proc.returncode != 0 or not (proc.stdout or "").strip():
        return {"supported": False}

    try:
        parsed = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {"supported": False}

    if isinstance(parsed, list):
        sessions = parsed
    elif isinstance(parsed, dict) and isinstance(parsed.get("sessions"), list):
        sessions = parsed["sessions"]
    else:
        return {"supported": False}

    active_sessions = [
        s for s in sessions
        if isinstance(s, dict) and str(s.get("status", "active")).lower() not in {"stopped", "terminated", "deleted"}
    ]
    return {
        "supported": True,
        "active_count": len(active_sessions),
        "sessions": active_sessions,
    }


def summarize_latest_checkpoint(repo_root: Path, state: dict[str, Any]) -> dict[str, Any]:
    """读取主项目最新分集断点状态摘要。"""
    eps = state.get("episodes_status") or {}
    preferred = ("ep01_v3", "ep01_v2", "ep01", "ep02", "ep03")
    chosen_key = next((k for k in preferred if k in eps and str(eps[k].get("status", "")).startswith(("GATE_2", "STAGE_", "RENDER"))), None)
    if not chosen_key and eps:
        chosen_key = list(eps.keys())[-1]
    if not chosen_key:
        return {"episode_key": None}

    ep_info = eps[chosen_key]
    ckpt_rel = ep_info.get("checkpoint_path")
    ckpt_summary: dict[str, Any] = {
        "episode_key": chosen_key,
        "episode_status": ep_info.get("status"),
        "checkpoint_path": ckpt_rel,
    }
    if ckpt_rel and (repo_root / ckpt_rel).exists():
        ckpt_doc = json.loads((repo_root / ckpt_rel).read_text(encoding="utf-8"))
        tasks = ckpt_doc.get("tasks") or ckpt_doc.get("shots") or {}
        counts: dict[str, int] = {}
        total_attempts = 0
        rerolled_tasks = 0
        reroll_reasons: dict[str, int] = {}
        ccu_spent = 0.0
        for t in tasks.values():
            st = str(t.get("status", "UNKNOWN"))
            counts[st] = counts.get(st, 0) + 1
            att = int(t.get("attempts") or 1)
            total_attempts += att
            if att > 1 or t.get("reroll_history"):
                rerolled_tasks += 1
            r_code = t.get("last_reroll_reason")
            if r_code:
                reroll_reasons[str(r_code)] = reroll_reasons.get(str(r_code), 0) + 1
            ccu_spent += float(t.get("ccu_spent") or 0.0)
        ckpt_summary["task_counts"] = counts
        ckpt_summary["total_tasks"] = len(tasks)
        ckpt_summary["yield_telemetry"] = {
            "total_attempts": total_attempts,
            "rerolled_tasks": rerolled_tasks,
            "reroll_reasons": reroll_reasons,
            "recorded_ccu_spent": round(ccu_spent, 2),
        }
    return ckpt_summary


def resolve_tier_advisory(account_tier: str, balance_ccu: float | None) -> dict[str, Any]:
    """根据 Google AI 订阅档位（Pro / Ultra 5x / Ultra 20x）与当前 CCU 余额给出显卡路由建议。"""
    tier = (account_tier or "auto").strip().lower()
    if tier == "auto" and balance_ccu is not None:
        if balance_ccu >= 1200:
            tier = "ultra_20x"
        elif balance_ccu >= 300:
            tier = "ultra_5x"
        else:
            tier = "pro"

    profiles: dict[str, dict[str, Any]] = {
        "pro": {
            "label": "Google AI Pro (~100 CCU/月 + 2TB Drive)",
            "gpu_priority": ["L4", "A100", "G4_IF_AVAILABLE", "FLOW_FALLBACK"],
            "recommended_track": "Track B (Google Flow 0 积分 Veo 3.1 Lite 混流) 或 Track A-Lite (A100 关二阶段精修 / L4 轻量模型)",
            "second_pass_allowed": False,
            "cross_account_drive_tip": "若同时拥有 Ultra 5x/20x 大容量云盘号，可用 colab-ext 的 `colab account set-drive <storage> -a <pro_acct>` 跨号挂载共享 20TB/30TB 权重，无需重复占用 2TB 空间。",
        },
        "ultra_5x": {
            "label": "Google AI Ultra 5x (~1,000 CCU/月 + 20TB Drive)",
            "gpu_priority": ["G4", "A100", "L4"],
            "recommended_track": "Track A 主力 (96GB G4 MiniMax-H3, 高潮二阶段精修控 <=2-3 镜/集，月产约 40-60 集)",
            "second_pass_allowed": True,
        },
        "ultra_20x": {
            "label": "Google AI Ultra 20x (~2,000+ CCU/月 + 30TB Drive)",
            "gpu_priority": ["G4", "A100", "L4"],
            "recommended_track": "Track A + Track B 满血双轨并行 (96GB G4 满配 + 高潮二阶段精修 + 25,000 Flow 积分)",
            "second_pass_allowed": True,
        },
    }
    info = dict(profiles.get(tier, profiles["ultra_5x"]))
    info["resolved_tier"] = tier
    if balance_ccu is not None:
        info["est_remaining_h3_episodes"] = round(balance_ccu / 11.0, 1)
        info["low_ccu_warning"] = balance_ccu < 15.0
    else:
        info["est_remaining_h3_episodes"] = None
        info["low_ccu_warning"] = False
    return info


def main() -> int:
    parser = argparse.ArgumentParser(description="检查 AI 短剧制片管线断连、账号档位与 GPU 算力健康状态")
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--skip-colab", action="store_true", help="离线快速自检，不查 colab usage")
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    state_path = repo_root / "workspace" / "00_project_state.json"
    if not state_path.exists():
        print(json.dumps({"ok": False, "error": f"Missing {state_path}"}, ensure_ascii=False, indent=2))
        return 1

    state = json.loads(state_path.read_text(encoding="utf-8"))
    proj_status = str(state.get("status", "UNKNOWN"))
    ep_summary = summarize_latest_checkpoint(repo_root, state)
    colab_info = {"ok": True, "skipped": True} if args.skip_colab else safe_colab_usage()
    if not args.skip_colab:
        colab_info["multi_account_sessions"] = safe_colab_all_accounts()
    tier_info = resolve_tier_advisory(str(state.get("account_tier", "auto")), colab_info.get("balance_ccu"))

    active_gpu = colab_info.get("active_assignments")
    multi_active = (colab_info.get("multi_account_sessions") or {}).get("active_count") or 0
    effective_active = max(active_gpu or 0, int(multi_active))
    is_gate_state = proj_status.startswith("GATE_") or proj_status == "UNINITIALIZED"
    gpu_leak_alert = bool(effective_active > 0 and is_gate_state)

    if gpu_leak_alert:
        action = "CRITICAL_GPU_IDLE_LEAK: 当前处于待审/空闲状态但仍有活跃 GPU！立即运行 colab stop（及 colab sessions --all 检查跨号实例）归零 Active assignments。"
    elif is_gate_state:
        action = "AT_HUMAN_GATE: 已到达人工审批闸门，核对闸门报告已呈交用户后请调用 manage_task kill 撤防周期心跳（零空转）。"
    elif effective_active > 0:
        action = "G4_RENDER_IN_PROGRESS: 阶段 3 批跑进行中，请运行对应 poll 脚本检查远端状态并在结束后立即 colab stop。"
    elif tier_info.get("low_ccu_warning"):
        action = "LOW_CCU_FALLBACK: 当前 CCU 余额低于 15，建议切换 Track B (Flow 0 积分低优) 或补充算力后再开启 G4。"
    else:
        action = "RESUME_LOCAL_PIPELINE: 未到人工闸门且无 GPU 占用，按 checkpoint 未完成节点从断点继续推进。"

    report = {
        "project_title": state.get("project_title"),
        "project_status": proj_status,
        "is_human_gate": is_gate_state,
        "gpu_leak_alert": gpu_leak_alert,
        "recommended_action": action,
        "account_tier_advisory": tier_info,
        "active_episode": ep_summary,
        "colab": colab_info,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 2 if gpu_leak_alert else 0


if __name__ == "__main__":
    raise SystemExit(main())
