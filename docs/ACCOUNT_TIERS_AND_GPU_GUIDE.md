# Google 账号档位与多显卡弹性调度指南（AI Pro / Ultra 5x / Ultra 20x）

不同 Google 账号订阅等级在 **Colab Compute Units（CCU）配额、高阶显卡（`96GB G4` / `80GB A100`）可分配权限、Google Drive 云盘容量与 Flow 视频积分**上存在显著差异。本制片厂支持按档位自适应降级调度，避免强行索要无权限机型导致阻塞报错。

---

## 一、三档订阅对比与默认路由策略

| 维度 | **Google AI Pro** | **Google AI Ultra 5x** | **Google AI Ultra 20x** |
| :--- | :--- | :--- | :--- |
| **Colab CCU 算力** | 约 `100 CCU / 月` | 约 `1,000 CCU / 月` | 约 `2,000+ CCU / 月` |
| **Google Drive 容量** | `2 TB` | `20 TB` | `30 TB` |
| **Google Flow 积分** | 约 `1,000 点 / 月` | 更高配额池 | `25,000 点 / 月` + 每日 `50` 刷新 |
| **高阶显卡可用性** | `T4` / `L4` 为主，`A100` / `G4` 常受区域配额或排队限制 | `G4 (96GB)` + `A100 (80GB)` + `L4` 常规可用 | `G4 (96GB RTX PRO 6000 Blackwell)` 满配稳定可用 |
| **推荐主战轨道** | **Track B（Flow 60% 零积分漫剧混流）** 或 **Track A-Lite** | **Track A（`G4 MiniMax-H3` 主力）**，高潮二阶段精修控 `<= 2–3` 镜/集 | **Track A + Track B 满血双轨并行**（多剧并发、全集高潮潜空间精修） |
| **理论月产估值（90s/集）** | ~8–10 集（Track A-Lite）或 ~15–20 集（Track B） | ~40–60 集（Track A `96GB G4`） | ~80–120+ 集（Track A `96GB G4`） |

---

## 二、显卡规格与故障降级链路（`G4 -> A100 -> L4 -> Flow`）

执行阶段 3 前，先运行健康探针查看账户实时状态与系统建议：

```powershell
py -3.12 scripts/check_pipeline_health.py
```

脚本会读取 `colab usage` 余额（或在 `workspace/00_project_state.json` 中显式设置 `"account_tier": "pro" | "ultra_5x" | "ultra_20x" | "auto"`），并输出 `account_tier_advisory` 建议：

1. **首选 `G4`（`NVIDIA RTX PRO 6000 Blackwell 96GB` | `~8.7–10.05 CCU/h`）**
   - 唯一可全量常驻 `MiniMax-H3 Singularity v1.3` + `32B NVFP4` 编码器 + 二阶段潜空间精修的满配显卡，无须频繁换出权重。
   - **重要命令约束**：执行 `colab new -s <session> --gpu G4` 时**严禁附加 `--high-mem`**（G4 实例固定提供单一 `96GB VRAM + ~188GB RAM` 规格，传 `--high-mem` 会直接触发 `Backend rejected accelerator 'G4'` 拒配）。
2. **一号备选 `A100`（`80GB VRAM` | 适合 AI Pro 偶发无 G4 或 G4 售罄）**
   - **必改配置**：关闭批跑参数里的 `latent_second_pass` 二阶段精修并开启适量显存卸载，防止 `80GB` 边界 OOM，同样可完成 `768×1344` 原生音画输出。
3. **二号备选 `L4`（`22.5GB VRAM` | `~1.71 CCU/h`）**
   - `22.5GB` 显存不足以直接全量承载 33B `MiniMax-H3`，适合作为轻量开源视频模型（如 `Wan2.1-1.3B`、`LTX-Video`）或纯语音/超分辅助节点。
4. **零显卡兜底 `Track B (Google Flow)`**
   - 当账户剩余 `CCU < 15` 或连续建机无高显存配额时，直接切回 **Track B**，利用 0 积分 `Nano Banana` 定妆 + `>= 60%` 0 积分 `Veo 3.1 Lite` 低优模式低成本出片。

---

## 三、Google AI Pro（2TB Drive）省空间权重清单

`2TB` 空间不宜存入动辄 `125GB+` 的全套测试备份模型，建议仅保留最小可用核心栈（约 `35–45 GB`）：
- **底座**：`Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8.safetensors` + `minimax_h3_fl2va_pruned_fp8_scaled.safetensors`
- **编码器**：单文件 `qwen3vl_32b_heretic_minimax_h3_nvfp4.safetensors`（`14.61GB`，切勿只存拆分 tail 文件）
- **LoRA 栈**：8 步加速 Turbo LoRA + 写实微距 LoRA（仅真人剧下载）
- **配音**：日常优先用本地 `0 CCU` `gemini-3.8-flash-tts`（走 Cloud 赠金或 API Key），云盘按需装 `IndexTTS-2.5`（优先含 `torchaudio 2.9+` 防爆音修复版）处理少数多音字。

> **严格禁令**：一切大模型下载与解压**必须在免费 `CPU (0 CCU/h)` 实例上完成**，严禁开着 `G4` 或 `A100` 从 HuggingFace 慢速拉取几十 GB 权重空烧 CCU。

---

## 四、多账号协同与跨号共享 Drive（基于 `colab-ext v0.3.0+` 与最新 `google-colab-cli`）

当用户同时持有 **Google AI Pro**（用来补算力或做轻量预演）与 **Ultra 5x/20x**（拥有 20TB/30TB Drive 存储大权重），强烈建议安装最新工具链实现“多账号隔离 + 跨号共享大云盘 + 全局防泄漏巡检”：

1. **安装工具链**：
   ```bash
   uv tool install --with socksio google-colab-cli
   curl -fsSL https://raw.githubusercontent.com/deluxebear/colab-ext/main/install.sh | sh
   colab ext doctor
   ```
   *(最新版 `google-colab-cli` 已支持 `colab start` 作为 `colab new` 别名、无 `--gpu` 即开 `0 CCU` 免费 CPU 节点、502/503/504 报错增强与 `sys.exit(0)` 正常退出修复。)*
2. **首次一次性 Google Drive OAuth 授权避坑**：
   ```bash
   # 如走本地代理，务必保留 localhost,127.0.0.1 直连；在浏览器弹出页务必手动勾选 Drive 权限复选框！
   https_proxy=http://127.0.0.1:7890 http_proxy=http://127.0.0.1:7890 no_proxy="localhost,127.0.0.1" colab drive consent
   colab drive show
   ```
   *(注意：`colab drive show` 会展示邮箱摘要，请勿将其原始输出公开提交到仓库或 Issue。)*
3. **跨账号绑定大云盘与全局收工核验**：
   ```bash
   # 注册多账号并让算力号（如 pro_acct）共享存储号（如 ultra_acct）的 20TB/30TB 云盘
   colab account add ultra_acct --email ultra@example.com
   colab account add pro_acct --no-drive --drive-account ultra_acct
   colab account set-drive ultra_acct -a pro_acct

   # 全局并发巡检配额与活跃会话（防遗忘某账号挂着 GPU 烧 CCU）
   colab account status
   colab sessions --all
   colab usage --all
   ```
   `scripts/check_pipeline_health.py` 已内置对 `colab sessions --all --json` 的兼容探测：只要任一账号在 Gate 待审或空闲状态下仍挂载活跃 GPU，都会立刻触发 `CRITICAL_GPU_IDLE_LEAK` 告警。
