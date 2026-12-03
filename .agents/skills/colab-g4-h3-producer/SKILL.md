---
name: colab-g4-h3-producer
description: Executes Track A live-action short drama production on Colab 96GB G4 (RTX PRO 6000 Blackwell) with 30TB Google Drive MiniMax-H3 (Singularity REF2VA + FL2VA), orchestrating 0-CCU local cast turnaround / face plates / 3-angle empty env / physical-size white-bg prop prep, top-down staging audit, ArcFace turnaround auditing, official 6-section H3 compilation, zero-idle G4 batch rendering with optional climax 2nd-pass latent refinement, timeout=25 safe polling, and clean zero-AI-badge 1080p film-grade mastering with 180-day SHA-256 provenance.
---
# Colab 96GB G4 (`MiniMax-H3`) 真人短剧制片标准作业规程（V3 电影工业多子镜头版）

本技能为 **Track A（国内/海外真人短剧主力默认管线）** 的核心执行手册，通过“**本地 `0 CCU` 全量备片（`△` 舞台剧本 -> 三视图 + 面部特写板 + 衍生体 + 正反打多角度空镜 + 物理尺寸道具 -> `01d_staging` 俯视站位与 180° 轴线校验 -> 官方六段式 `Ref2VA` / 三段式 `I2VA/FL2VA` 编译）-> 无头 CLI 极速启动 96GB G4 批跑（含高潮特写二阶段潜空间精修与 `timeout=25` 防挂死轮询）-> 立即断连并本土 1080p 同色调 L-Cut 母带封装**”三阶段闭环，将单集 85–100s 算力压低至 **`9~12 CCU`**，全面对齐影视级运镜、口型与色调一致性。

## 硬性前提约束
- **账号档位与显卡弹性路由（Pro / Ultra 5x / Ultra 20x）**：
  | 账号档位 | 典型资源 | 推荐管线与显卡探测顺序 | 关键调整 |
  | :--- | :--- | :--- | :--- |
  | **Google AI Pro** | ~100 CCU/月 + 2TB Drive | `A100 (80GB)` -> `L4 (22.5GB)` -> `Track B (Flow)` | 若无 G4 配额，切 `A100` 且**关闭 `latent_second_pass`**；Drive 仅放精简版核心权重 (~40GB) |
  | **Google AI Ultra 5x** | ~1,000 CCU/月 + 20TB Drive | `G4 (96GB)` -> `A100 (80GB)` -> `L4` | 主力跑 `96GB G4 MiniMax-H3`，二阶段精修控 `<= 2–3` 镜/集 |
  | **Google AI Ultra 20x** | ~2,000+ CCU/月 + 30TB Drive | `G4 (96GB)` 满配 + `Track B` 并行 | 全量 `125GB` 满配栈 + 多剧并行，遇 G4 队列售罄平滑降级 `A100` |
- **GPU 零空转铁律**：在 Phase A 全部完成并拿到用户 **Gate 1 / Gate 2 开拍审批**前，严禁调用 `colab` 分配或连接 GPU；一旦发现处于空闲状态，立即断开并确认 `colab usage` 输出 `Active assignments: 0`。
- **`colab exec` 硬超时铁律（`LL-10`）**：所有对 Colab 执行命令的 `subprocess.run(["colab", "exec", ...])` 调用**必须强制传入 `timeout=25`（或 `30`）并在异常块捕获超时后重连读取状态文件**，严禁无超时阻塞；主控发起后台批跑必须同回合挂载 `schedule` 看门狗，出片拉回同命令链立即 `colab stop`。
- **硬件与模型栈**：Google Drive 预装 `MiniMax-H3 Singularity v1.3 int8`（`NVFP4` 单人 / `INT8-ConvRot` 多人同框）+ `minimax_h3_fl2va_pruned_fp8_scaled` + `FaceRefine` + `H3SaveAVLatent` + `Qwen3-TTS-12Hz-1.7B-VoiceDesign` / `IndexTTS-2.5`（含 `torchaudio 2.9+` 防削波与尾部 20ms 淡出修复；单文件 CLIP 锁定 `qwen3vl_32b_heretic_minimax_h3_nvfp4.safetensors` + `BunnyH3ConditioningBridge V2 alpha=0.10`；下载权重必须先用免费 `CPU` 实例 `0 CCU` 完成）。
- **`colab-ext v0.3.0+` 与最新 `google-colab-cli` 工具链规范**：推荐使用 `colab-ext`（原 `colab-dfs-ext`）执行 `colab drive consent / show / mount`、`colab ext doctor`，并支持多账号 `-a <acct>`、跨账号共享 Drive（`colab account set-drive <storage> -a <compute>`）与全局防泄漏巡检（`colab sessions --all` / `colab usage --all`）；最新 `google-colab-cli` 支持 `colab start` 别名、502/503/504 可操作报错增强与 `sys.exit(0)` 修复。
- **`MiniMaxH3JoinMatch` 防起雾发灰参数锁**：多段续接严禁使用默认 `tuning="auto", strength=1.0`（易造成对比度压灰起雾），必须显式锁定 `tuning="manual", strength=0.35, min_excess=2.5, match_spread=False, match_detail=False`。
- **二阶段 2K 扩散精修强制成本门禁（源自 `colab-ultra-workstation v3.0` 铁律 H）**：区分「高潮单镜 `768×1344` 低去噪潜空间锐化（Ultra 5x/20x 控 `<= 2-3` 镜/集）」与「全幅 Tessera 2K 扩散重绘（30s 高达 `~18.75 CCU` / ~102 分钟）」；**严禁未经用户明确交互确认擅自启动全幅 2K 扩散精修**，必须先请用户在 `local_cas (0 CCU)` / `g4_turbo_face (~2 CCU)` / `g4_fast_face (~5.8 CCU)` / `g4_optimal (~18.75 CCU)` 四档中确认。
- **规格铁律**：原生分辨率 **`768×1344`**、帧数公式 **`F = 17k + 5`**（最高 `226` 帧 / `9.417s`）、配音统一 **`32000Hz / 2ch / 16-bit PCM WAV`**。

---

## Phase A：`0 CCU` V3 标准锚点备片、俯视站位与官方六段式编译（Gate 1 & Gate 2 前置）
1. **格式化舞台剧本与资产清单（`0 CCU`）**：
   - 第 `N (N >= 2)` 集开写前先读取 `<SERIES_DIR>/00_docs/continuity_ledger.json`；落盘顶部含 6 行【分集剧本卡】且收敛核心人物/场景数的 `01b_script_epXX_v3.md`（不含景别词，含 `△` 可拍摄动作、`[说]`/`[内心独白/VO]`/`[画外音/OS]` 三态标定、三轮筹码升级博弈）及 `01c_assets_epXX_v3.json`。
2. **V3 四类标准母版图生成（`0 CCU`）**：
   - **角色三视图 + 正面锚点 + 高清面部特写板 + 状态衍生体**：
     - 保持 `Char_<Role>_Turnaround.png` 与裁切 `768×1344` `Char_<Role>_Front.png`；
     - 同步裁切/精修 **胸上/头肩面部特写板 `Char_<Role>_Face_V3.png`（`768×1344`）** 专供 `MCU`/`CU`/`ECU` 特写段挂载；
     - 剧变状态（如 `ROLE_DISHEVELED` 冷汗歪领带）独立生成衍生参考图，不靠文本硬掰干净定妆照。
   - **正反打多角度空间空镜（严守“单任务最多 1 张匹配场景图”）**：
     - 同一对白空间按视角准备 `Env_<Loc>_A_V3.png`（正打）、`Env_<Loc>_B_REVERSE_V3.png`（180° 反打）、`Env_<Loc>_WIDE_V3.png`（全景调度），辅以过渡视角如 `Env_ElevatorCab_Interior_V3.png`；统一同侧阴天/自然主光方向与 `no people, empty room, zero human silhouettes, no text` 硬锁。
   - **物理厘米尺寸白底道具**：标明精确厘米尺度（如 `21×29.7cm`、`7×11cm`、`15cm`），纯白底无手无字。
3. **俯视平面落位图与 ArcFace 审计**：
   - 编写 `01d_staging_epXX_v3.json` 并运行 **`py -3.12 scripts/build_staging_plan.py --staging ... --assets ... --out-png ...`**（第 `N >= 2` 集必传 **`--prev-handover <SERIES_DIR>/00_docs/continuity_ledger.json`**），校验家具坐标、180° 视线轴线、零群演子集与单集/跨集连续账本，产出可视化平面调度图。
   - 运行 `arcface_audit.py` 校验同人自洽与防撞脸，连同总览图呈交 **Gate 1**。
4. **本地 `0 CCU` 备声、无字关键帧与官方六段式编译**：
   - 调用 Vertex AI `gemini-3.8-flash-tts` 合成 `32kHz Stereo` 声纹种子与单段干声（记录 `ON_SCREEN`/`VO_INNER`/`OS_PHONE`），输出 `durations.json`；准备无字 `I2VA`/`FL2VA` 首尾关键帧。
   - 运行 **`py -3.12 scripts/compile_h3_storyboard_v3.py`**（历史 V2 保留 `compile_h3_storyboard_v2.py`）：
     - 严格输出 `MiniMax-H3` 官方 **`ref-en.txt` 六段式英文提示词**（`subject_definitions` + `summary` + `retention_analysis` 含精确 `(appears in [Shot k])` 且不写 `(Sx)` + `detailed_description` 含 `At MM:SS.mmm`、`<d>[Chinese]...</d>`、`while <Subject M>'s lips remain completely closed`、`<scenetrans>` 与单侧主光锁，零英文正文中文专名与编辑违禁词）以及 **`base-en.txt` `I2VA`/`FL2VA` 三段式对齐提示词**；
     - 强制校验：单段仅挂载 **1 张**匹配机位空镜图、近景/特写优先挂 `Face_V3.png`、说话特写锁 `Static Shot`、`F=17k+5<=226`、`margin_s >= +1.40s`、多人锁 `INT8-ConvRot`、高潮段标注 `latent_second_pass: true`。
     - 输出 `epXX_v3_g4_batch_config.json` 与 `epXX_v3_checkpoint.json`，连同预算单提交 **Gate 2 开拍审批**。

---

## Phase B：30TB Drive 资产镜像、96GB G4 无头批跑与二阶段潜空间精修
1. **Drive / ComfyUI Input 同步**：将 `masters_v3_768x1344/`、`voice_seeds_32k/`、`epXX_v3/frames/` 与编译批跑负载推入 Colab/Drive 工作区。
2. **连接 Colab GPU 并执行批跑（按账号档位弹性建机 + 高潮二阶段精修）**：
   - **账号档位弹性建机**：先运行 `py -3.12 scripts/check_pipeline_health.py` 检查账户 CCU 与档位；优先尝试 `colab new -s <session> --gpu G4`（**严禁附加 `--high-mem`**，G4 单一 96GB+188GB 规格传 `--high-mem` 会触发后端拒配）。若当前为 **AI Pro 账号**遇到无 G4 配额 / 后端拒配，按 `A100 -> L4 -> Track B Flow` 自动降级（`A100` 上关闭 `latent_second_pass` 控显存与 CCU）。
   - `H3_SINGULARITY_REF2VA`：按 `NVFP4` / `INT8-ConvRot`（多人）跑 Pass 1 生成基础音画并保存 `H3SaveAVLatent`；若为 Ultra 5x/20x 且分段标注 **`latent_second_pass: true`**，紧随 Pass 1 在 GPU 内存内执行低去噪（`denoise=0.26`）视频潜空间二次采样并**100% 沿用 Pass 1 原生音频流**解码保存（带自动异常回退 Pass 1 兜底）。
   - `H3_FL2VA_I2V`：支持单首帧（`frame_idx=0`）或首尾双帧（`frame_idx=0` + `frame_idx=-1`）精准插值。
3. **双层非阻塞巡检与即时断连**：开跑同时挂载外层 `schedule(CronExpression="*/2 * * * *", MaxIterations=25)` 周期防断连心跳，配合 `timeout=25` 安全轮询与 `py -3.12 scripts/check_pipeline_health.py`；下载回收包并校验完整性后**立即断开销毁 GPU 运行时、核验 `Active assignments: 0`（已装 `colab-ext` 时同时运行 `colab sessions --all` 核查跨账号实例归零）并 `manage_task kill` 撤防心跳**。

---

## Phase C：16 宫格 / ArcFace 质检、分层热修、顺片总审与交接归档
1. **抽帧与单镜连续性审计**：运行 `py -3.12 scripts/make_contact_sheet.py --batch-dir ... --audio-dir ...`（已原生兼容 `768×1344` 与自定义文件前缀）与 `arcface_audit.py`，交由 `@qa-verifier` 核查 180° 轴线、闭唇状态、同场光影一致性与道具比例；缺陷按“0 CCU 精剪 / 定格首帧 -> `H3SaveAVLatent` 单变量热修（多人同框失败强制降维拆为全景 + 单人静态近景） -> 2 秒 `FL2VA` 补帧”分级处置并记入 `checkpoint` 归因统计，返工后必联审前后相邻镜头。
2. **1080p 电影感封装**：执行 **70% 同场自动色彩对齐**、`noise=alls=4:allf=t+u` 微颗粒（3D 萌宠禁加颗粒）、**L-Cut 听者反应画面压画**、连续 Room Tone 环境底噪床 + `OS_PHONE` 电话滤波 + `VO_INNER` 混响、**画面严禁压制任何「AI生成」字样/角标**、后台 180 天 `SHA-256` 溯源台账与 CapCut 9:16 草稿。
3. **Stage 5 顺片双层总审与跨集交接单导出（Gate 3 前必经）**：
   - 运行 **`py -3.12 scripts/manage_continuity_and_assembly_qa.py assembly-strip ...`** 生成 `assembly_cut_pairs.png` 与 `assembly_preflight.json`，由 `@qa-verifier` 核清全部 `BLOCKER` 阻断项（诚实标明未实测项）；
   - 运行 **`py -3.12 scripts/manage_continuity_and_assembly_qa.py export-handover --episode XX --staging ... --assets ... --shotlist ... --checkpoint ... --ledger <SERIES_DIR>/00_docs/continuity_ledger.json`** 沉淀下集交接单、秘密信息差矩阵、良率统计与新衍生资产回库，随后呈交 **Gate 3 用户终审**。
