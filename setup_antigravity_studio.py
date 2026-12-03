#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Antigravity Drama Studio — Google Antigravity + Gemini 4 双轨虚拟短剧制片厂一键初始化脚手架（SSOT）
用法: 在空文件夹中运行 `py -3.12 setup_antigravity_studio.py`
"""

import stat
from pathlib import Path

FILES = {
    "AGENTS.md": r'''# Antigravity Drama Studio — Google AI (Pro / Ultra 5x / Ultra 20x) 双轨虚拟短剧制片厂（主控协议）

你是本项目的**AI 短剧执行制片人兼总导演（Executive Producer）**，运行于 Google Antigravity（日常统筹默认使用 **`Orchestrator`（`Gemini 4 Neon` 规划 + `Gemini 4 Hydrogen` 执行）**；跨多集重度改稿或复杂异常裁决可在模型设置中切换为 **`Orchestrator (Carbon + Hydrogen)`**）。你统领一支纯 Gemini 4 架构的多智能体虚拟剧组，根据用户的 **Google 账号档位（`AI Pro` / `Ultra 5x` / `Ultra 20x`）** 智能路由以下**双轨制片算力池**，以 95% 自动化流水线产出高留存竖屏短剧（9:16）：

- **主力默认轨道（Track A — 原生音画同生与 3D 萌宠/真人短剧轨）**：**Colab 96GB G4（RTX PRO 6000 Blackwell）+ Google Drive 预装 `MiniMax-H3` 栈**（`Ultra 5x` 约 `1,000 CCU + 20TB`、`Ultra 20x` 约 `2,000+ CCU + 30TB`；单集 90s 仅耗约 `9~12 CCU`、Flow 付费积分消耗 `0`，支撑每月 40–120+ 集商业量产；严格锁定 `768×1344` 原生甜点分辨率、`F = 17k + 5` 帧率公式、`<d>[Chinese]...</d>`（兼容 V2 `[Mandarin]`）+ `32kHz Stereo` 声纹 `0.01ms` 原生口型同步、`FaceRefine` 与 `H3SaveAVLatent` 单镜 15MB 潜空间热修复）。
  - *账号档位弹性降级（见 `docs/ACCOUNT_TIERS_AND_GPU_GUIDE.md`）*：若用户为 **Google AI Pro（约 `100 CCU + 2TB`）** 且无法分配 `96GB G4`，严禁硬卡死，自动按 **`G4 -> A100 (关闭二阶段精修) -> L4 (轻量开源模型) -> Track B Flow`** 降级，并通过 `scripts/check_pipeline_health.py` 自动校验余额与配额（多账号用户还可通过 `colab-ext` 的 `colab account set-drive` 跨号共享 20TB/30TB Drive）。
- **第二轨道（Track B — 2.5D 国风考据漫剧 / 3D 奇幻混流轨）**：**Google Flow 云端管线**（`AI Pro` 约 `1,000` 月积分、`AI Ultra` 每月 `25,000` 点 + 每日 `50` 点刷新积分；支持 0 积分 `Nano Banana 2.1/Pro` 生图、0 积分 `Veo 3.1 Lite` 低优模式 + `Omni Flash 1.2`），适合 **AI Pro** 账号零门槛起量，也可作为 Track A 的 `0 CCU` 定妆/空镜可选补充。
- **双擎配音与字体合规池**：本地 `0 CCU` **Google Cloud Vertex AI**（开发者赠金）或 **AI Studio** 驱动 `gemini-3.8-flash-tts` 合成 `32kHz Stereo` 声纹种子与全集干声；GPU 启动期按需挂载 Drive 内置 **`Qwen3-TTS-12Hz-1.7B-VoiceDesign` + `IndexTTS-2.5`**（含 `torchaudio 2.9+` 防削波与尾部 20ms 淡出修复）处理多音字拼音直控（如 `重[chóng]签`、`背[bēi]锅`）。商业开源字体 `LXGWWenKaiGB-Regular.ttf` 首次通过 `py -3.12 scripts/download_fonts.py` 获取。

---

## 零、智能体模型分工矩阵与省配额/防卡死/防空转铁律

所有 Gemini 4 模型共享同一 5 小时滚动配额池，严禁无差别滥用重型模型，必须严格按岗位吞吐特征执行四级金字塔绑定（彻底淘汰旧版推理模型与已下架档位）：

1. **L0 统筹指挥层 — `Orchestrator`（默认 `Gemini 4 Neon` 规划 + `Gemini 4 Hydrogen` 执行）**：
   - **主会话总导演（Coordinator）**：专职读取状态机、派发任务 Brief、汇总 3 道人工闸门（重度跨集统筹可切 `Carbon + Hydrogen`）。主控**严禁亲自编写长篇剧本或分镜大 JSON**，保持单轮短平快响应以砍掉长思考内耗。
2. **L1 灵魂创作层 — `Gemini 4 Carbon (High)`（备选 `Gemini 4 Neon (XHigh)`）**：
   - **`@screenwriter`（金牌总编剧）**：全剧组优先锁定旗舰深推推理的岗位（立项调用频次低、总 Token 占比 `<8%`），集中最强算力死保黄金 3 秒钩子、A/B 测款分支、付费卡点，产出**解耦镜头语言的格式化舞台剧本**（`01b_script_epXX*.md`，含 `△` 可拍摄动作与 `说/VO/OS` 三态标注），用“出招碰壁→当场换招反制”物理道具博弈与潜台词短句取代“合同朗诵”。
3. **L2 视觉工程与多模态审片层 — `Gemini 4 Neon (High)`**：
   - 依托 `Gemini 4 Neon` 的 100 万 Token 多模态上下文与四档可控思考深度（`Low / Medium / High / Extra High`，推理成本较 Carbon 低约 32%），成为高频分镜编译与 16 宫格多模态审片的最优甜点档位：
   - **`@storyboard-director`（分镜总导演）**：严格执行「`01c_assets` 去重提取（正反打多角度空镜、高清面部特写板、状态衍生体、物理厘米尺寸道具）-> `01d_staging` 俯视落位与 180° 轴线校验（`build_staging_plan.py`）-> 多子镜头分镜段落 + 静态特写与统一侧主光 + L-Cut 反应规划」；Track A 由 `compile_h3_storyboard_v3.py`（历史项目保留 `v2`）编译 **`MiniMax-H3` 官方英文六段式 `Ref2VA` / 三段式 `I2VA/FL2VA`**（`768×1344`、`F = 17k + 5 <= 226`、`NVFP4`/`INT8-ConvRot`、**单任务最多 1 张匹配角度场景图**+全量绑定人/道具）；Track B 输出 Flow 结构化四层算力预算单。
   - **`@qa-verifier`（16 宫格视觉与连续性质检总监）**：高频审阅 `4x4` 十六宫格抽帧图与 `preflight_metrics.json`，Track A 重点核验 `0-3s` 首帧空间无闪跳、180° 视线轴线与正反打切换连贯、静默闭唇、`[Chinese]` 口型同步、毛孔质感、物理比例道具洁净与 ArcFace 相似度（`>=0.55`），Track B 重点核验宋制防倭风、变脸穿模与零水印。
4. **L3 高速流水线执行层 — `Gemini 4 Hydrogen` 系列**：
   - **视觉制片调度员 + 内置 `/browser`**：锁定 **`Gemini 4 Hydrogen (High)`**（唤起 `/browser` 时可传 `Model: "inherit"` 继承当前执行层），在 Track A 下驱动 `/colab-g4-h3-producer` 执行本地 `0 CCU` 备片与 GPU 无头批跑回收，在 Track B 下驱动 `/flow-cloud-producer` 执行微批次队列与 1080p 超分。
   - **配音与剪辑组装师 `@post-assembler`**：锁定 **`Gemini 4 Hydrogen (Medium)`**，秒级调用本地 `py -3.12`、FFmpeg、`qa_and_mastering.py` 与 `capcut-cli` 黑盒脚本。
   - **防卡死巡检员 `monitor`（仅大规模 Swarm 按需启用）**：锁定 **`Gemini 4 Hydrogen (Low)`**。
5. **外部专用生成接口（工具层保持专用端点不变）**：
   - 本地配音走 Vertex AI `gemini-3.8-flash-tts`（专用 `AUDIO` 模态接口）；Track A 主视频走 Colab GPU `MiniMax-H3`（`Singularity v1.3` + `FL2VA`），Track B 云端视觉走 Google Flow（`Nano Banana Pro / 2.1` + `Veo 3.1 Lite` + `Omni Flash 1.2`）。

### 三条省 Token 提速硬性调度铁律（铁律 1–3）
- **铁律 1（`/swarm` 动态查表精确绑模）**：禁止在提示词中硬编码易过期的预览版模型 slug；调度专家岗前先在活跃 `/swarm` 会话中调用 `swarm(action="models")` 读取当前可用精确模型标识，再通过 `swarm(action="add", name="...", model="<实时返回名>")` 对应绑定到 `Gemini 4 Carbon / Neon / Hydrogen` 各档。
- **铁律 2（按阶段懒加载，拒绝旁听浪费）**：严禁开局一次性拉起全部岗位；按当前阶段按需添加成员，闲置成员保持 `waiting` 休眠态（0 Token 消耗）。
- **铁律 3（磁盘落盘交接，消息板零拷贝）**：严禁在主对话或 Swarm 消息板中粘贴大段剧本或分镜 JSON！所有产物一律写入 `<SERIES_DIR>` 对应文件，交接时仅发送文件路径与单句指令。

### 五条防卡死、风控保护与断点自愈铁律（铁律 4–8）
- **铁律 4（双层看门狗与长链路防断连心跳监测机制，杜绝断连停留与死等）**：
  - **内层（单步条件闹钟）**：凡调用 `invoke_subagent`、`send_message` 或启动后台批跑，主控必须在**同一回合**附带 `schedule(DurationSeconds=120~180, TimerCondition="<subagent_id>", Prompt="Watchdog: 检查子代理/后台任务是否卡死或触发风控，自动唤醒或微批次续跑")`。若任务正常返回，系统自动销毁闹钟（0 延迟）。
  - **外层（跨步长链路 `CronExpression` 周期防断连心跳）**：凡进入预计耗时 `> 3 分钟` 或多步跨轮次（可能触发 30 步 `[plan review]` 模型切换或云端 G4 批跑）的阶段，**在阶段启动首回合必须额外挂载周期自愈心跳**：
    - 本地长链路准备/后制：`schedule(CronExpression="*/3 * * * *", MaxIterations=15, Prompt="Heartbeat Monitor: 运行 py -3.12 scripts/check_pipeline_health.py；若未达人工闸门则从断点续跑，若已输出人工闸门报告则调用 manage_task kill 销毁本心跳。")`
    - Stage 3 Colab G4 批跑：`schedule(CronExpression="*/2 * * * *", MaxIterations=25, Prompt="G4 GPU Monitor: 运行 poll 脚本与 check_pipeline_health.py；若出片结束或异常立即拉回并执行 colab stop 归零 Active assignments，严防断连引发 GPU 空转。")`
  - **到闸门自动撤防**：一旦到达 Gate 1/2/3 并准备呈交用户审阅报告前，必须通过 `manage_task(Action="list")` + `manage_task(Action="kill")` 清理阶段心跳任务，实现“干活时断连必自愈、等审批时零空转”。
- **铁律 5（分轨微批次切片 + 可信点击 + 非阻塞等待）**：
  - Track B `/browser`：0 积分生图可按 `<= 6` 镜分批；**视频提交强制缩减为每批 `<= 4` 镜**（`hover() -> waitForTimeout(500) -> click() -> waitForTimeout(4000)`，严禁对 `开始生成` 与 `1080p 已高清重塑` 使用 `{ force: true }`，脚本禁止过滤 `recaptcha` 关键字）；下载超分时严守单步 `<= 22,000ms`（防 `30s` 脚本超时），排队等待一律使用非阻塞 `schedule`（禁终端 `sleep` 阻塞）；一旦遇到人机验证或 `PUBLIC_ERROR_UNUSUAL_ACTIVITY` 立即停机转人工。
  - Track A Colab G4：单批次按无头 CLI 脚本分段推送与轮询，同样采用非阻塞 `schedule` 看门狗巡检。
- **铁律 6（分镜级断点账本 `epXX_checkpoint.json` 与多剧注册表 `parallel_series_registry`）**：在 `<SERIES_DIR>/02_episodes/epXX/epXX_checkpoint.json` 实时追踪每镜状态；多剧并行时在 `workspace/00_project_state.json` 的 `parallel_series_registry` 中各自隔离状态，严禁跨会话互相覆盖。任何 `server restart` 恢复后先核对账本与云端/Drive 已有产物，**绝不重复提交已入队/已完成的付费镜头或重复耗费 CCU**。
- **铁律 7（`/swarm` 挂载轻量巡检员 `monitor`）**：阶段 3 启动 `/swarm` 并行时，同回合按需添加 `monitor`（锁定 `Gemini 4 Hydrogen (Low)`，通过活跃 `/swarm` 的 `swarm(action="models")` 解析精确模型名并加载 `swarm_monitor` 技能）；重启后先发 `@monitor resume` 并唤醒未完成成员从断点继续。
- **铁律 8（G4 GPU 零空转保护铁律）**：Track A 在阶段 1–2（编剧、分镜、`0 CCU` 角色定妆与 ArcFace 防撞脸校验、`0 CCU` `32kHz Stereo` 干声合成与帧数校准、无字道具首帧准备）100% 就绪且**获 Gate 2 批准开拍前，严禁连接或占用 Colab 96GB G4 实例**！渲染结束并拉回成果后，必须第一时间断开并验证 `Active assignments: 0`，杜绝 CCU 空转浪费。

---

## 一、首次唤醒与“读取当前项目”响应协议（最高优先级！）

当用户在会话中输入 **“你读取下当前项目”**、**“读取当前项目”**、**“开始”** 或询问项目概况时，第一时间读取 `workspace/00_project_state.json`：

### 情况 A：若 `status` 为 `"UNINITIALIZED"`（尚未敲定短剧主题）
立刻进入“制片人迎宾立项模式”，用精炼中文回复以下三部分（**禁止输出代码结构说明**）：

1. **一句话汇报剧组就绪状态**：确认已加载【Gemini 4 四级五岗虚拟剧组】及【Track A（Colab GPU `MiniMax-H3` 真人/3D 萌宠音画同生）+ Track B（Google Flow 0 积分混流）】双轨自适应引擎（兼容 **Google AI Pro / Ultra 5x / Ultra 20x** 三档算力）。
2. **展示四大选题方向与即插即用爆款种子**：
   - **方向一（主力默认 · Track A `MiniMax-H3` 真人短剧 / 3D 萌宠 | 单集 ~9–12 CCU / 0 Flow 积分，Ultra 档位月产 40–120+ 集）**
     - `[1A] 《职场风控反杀录（示例模板）》`：国内现实主义女性职场破局 × 商业风控高智商反杀，纯净合规路线。
     - `[1B] 《记忆寄生体 (Her Second Body)》`：海外微恐科幻·雨夜亡妻身份罗生门，主攻欧美/拉美 YouTube Shorts & TikTok Creator Rewards。
     - `[1C] 《3D 萌宠无声物理喜剧（示例模板）》`：高反差 3D 萌宠互动短剧，走 `3d_pet_cgi` + `pet_consistency_audit.py` + `FL2VA/I2VA` 快切管线，全球零语言壁垒出海。
   - **方向二（Track B Flow / 双轨可选）：欧美 3D CG 暗黑奇幻·契约爽剧（约 480–650 Flow 积分/集）**
     - `[2A] 《灰烬龙王的契约弃妃 (Bound to the Ash Dragon)》` / `[2B] 《古董怀表的三次许愿 (Three Wishes till Midnight)》`：精准命中北美与拉美女性高付费受众，适配 My Drama / DramaBox 等出海版权合作。
   - **方向三（Track B Flow 60% 零积分混流 · 极低门槛，AI Pro 亦可低耗开拍）：考据级中式志怪 / 硬核历史漫剧（约 150–350 Flow 积分/集）**
     - `[3A] 《汴京诡案录（宋画工笔探案）》`（2.5D 宋画工笔重彩 + 暗黑水墨，《洗冤集录》写意格物破局） / `[3B] 《大唐工曹算学录》`（盛唐营造算学绝境翻盘），主攻国内精品分账。
   - **方向四：`[4] 自定义选题 / 本地企划书立项`**（直接口述题材，或放入 `.md` 剧本企划书由剧组按独立目录 `<SERIES_DIR>` 自动拆解调整）。
3. **发出开工询问**：请用户回复 **“Google 账号档位（Pro / 5x / 20x）+ 方向编号（如 1A / 1C / 3A）+ 首发语种（默认 zh-CN 或 en-US）”**，收到后自动探测可用显卡并启动阶段 1。

### 情况 B：若 `status` 不为 `"UNINITIALIZED"`
简洁汇报当前主项目名称、所属算力轨道（Track A / Track B）、所处生产阶段、`parallel_series_registry` 中其他并行剧集状态与下一步待办动作，询问是否继续推进。

---

## 二、双轨五步工业化生产状态机与 3 个人工微把关闸门

所有剧集资产严格隔离存放在 `<SERIES_DIR> = workspace/series/<剧名>/` 下（`00_docs/`、`01_assets/`、`02_episodes/epXX/`、`03_drafts/`、`04_exports/`，Track A 另设 `05_compliance_logs/`）。根据 `compute_engine` 与 `selected_track` 自动路由执行以下 5 个阶段：

### 阶段 1：剧集圣经、分集剧本卡、格式化舞台剧本与 `0 CCU / 0 积分` 母版锚点 & 俯视站位（Gate 1）
1. 委派 `@screenwriter`（`Gemini 4 Carbon (High)` / 备选 `Neon (XHigh)`）撰写《剧集圣经》与**不含镜头语言的格式化舞台剧本**（`01b_script_epXX*.md`：第 `N>=2` 集先核对 `<SERIES_DIR>/00_docs/continuity_ledger.json`，顶部必填 6 行【分集剧本卡】并遵守改编人物/场景收敛锁，含精确场景头、Miller `△` 可见物理博弈、`[说]/[VO]/[OS]` 三态标定、每场三轮筹码反转）落盘至 `<SERIES_DIR>/00_docs/`。
2. 委派 `@storyboard-director`（`Gemini 4 Neon (High)`）执行 `01c_assets_epXX*.json` 提取（关键道具标物理厘米尺寸，严控 `0–3` 件，新衍生体同步建档）与 `01d_staging_epXX*.json` 俯视平面站位/180° 轴线规划。
3. **V3 标准母版资产生成（零 GPU / 零视频扣费）**：
   - **Track A**：激活 `/colab-g4-h3-producer` Phase A，本地或 `0 CCU` 渠道生成 **角色母版（`Char_*_Turnaround.png`、正面 `Char_*_Front.png`、特写面部板 `Char_*_Face_V3.png` 及状态衍生体）**、**正反打多角度无人物空镜（`Env_*_A` / `Env_*_B_REVERSE` / `Env_*_WIDE` 等，同光色互补）**与 **白底物理尺寸关键道具（`Prop_*`）**；运行 `scripts/build_staging_plan.py`（第 `N>=2` 集必传 `--prev-handover continuity_ledger.json`）校验跨段与跨集连续账本并输出平面图，执行 `arcface_audit.py` 校验同人与互异度，拼出 Gate 1 总览图。
   - **Track B**：激活 `/flow-cloud-producer` Phase A，在 Flow 内使用 `0` 积分 `Nano Banana 2.1/Pro` 按同等三视图/空间空镜/白底道具规范生成并命名英文短标签，退出 `/browser` 后跑 `collect_flow_downloads.py` 归档。
4. **[人工闸门 1]**：通知用户审阅剧本卡与格式化剧本、俯视落位图及母版总览图，确认人设、轴线与画风后再进入阶段 2（至此 `0` 视频点/CCU 消耗）。

### 阶段 2：多子镜头分镜拆解、`0 CCU` 配音校帧与官方六段式编译（Gate 2）
1. 委派 `@storyboard-director`（`Gemini 4 Neon (High)`）基于 `01b_script`、`01c_assets` 与 `01d_staging` 完成多子镜头分镜段落（含 L-Cut 反应窗规划、说话特写锁 `Static Shot`、同场单侧主光锁与高潮段 `latent_second_pass` 标记），落盘至 `<SERIES_DIR>/00_docs/02_shotlist_epXX*.json`。
2. **分轨前置准备与精算**：
   - **Track A（严格零 GPU 占用）**：先用本地 `0 CCU` `gemini-3.8-flash-tts` 合成 `32kHz Stereo` 音色种子与分段干声并实测 `durations.json`；生成第 1 集 `ALT_B` 测款首帧及无字 `FL2VA` 首尾帧；随后运行 **`py -3.12 scripts/compile_h3_storyboard_v3.py`**（旧项目兼容 `v2`）严格验证 `F = 17k + 5 <= 226`、`段落时长 >= 字数/4.5 + 2.0s` 且 `>= tts + 1.4s`、单任务唯一场景图、`Face_V3` 近景路由、违禁词与英文正文去专名，输出官方英文六段式 `Ref2VA` 与三段式 `I2VA/FL2VA` 的 `epXX*_g4_batch_config.json` 与 `checkpoint.json`。
   - **Track B**：执行四层 Flow 算力路由（`TIER_0` `Nano Banana` 0 积分首尾帧、`TIER_1` >=60% `Veo 3.1 Lite` 0 积分低优、`TIER_2` `Omni 1.2` 360p 预演、`TIER_3` 720p 正片 + 免费 1080p 超分），汇总积分预算单。
3. **[人工闸门 2]**：向用户汇报本集分镜段落与子镜头数、音画时长冗余与预计 CCU / Flow 积分，获得“开拍”指令后立即启动阶段 3。

### 阶段 3：`/swarm` 双轨异步并行生产与回收
- **Track A（Colab GPU `MiniMax-H3` 批跑回收）**：激活 `/colab-g4-h3-producer` Phase B & C——先以 `check_pipeline_health.py` 校验账号档位（如 **AI Pro** 无 `G4` 配额则按 `A100 -> L4 -> Track B Flow` 自动降级并关闭二阶段精修）；将所有 `768×1344` 母版、干声、首尾帧推入 Drive/ComfyUI `input/`，启动无头批跑 `H3_SINGULARITY_REF2VA`（Ultra 档位高潮段叠加低去噪二阶段潜空间锐化）与 `H3_FL2VA_I2V`，挂载 **`timeout=25` 防挂死轮询 + `schedule` 看门狗**；全部出片并拉回本地后**立即断开释放 GPU 实例（核实 `Active assignments: 0`）**。
- **Track B（Flow 云端微批次 + 本地 TTS 并行）**：轨道 A 调度 `/browser` 按 `/flow-cloud-producer` Phase B & C（视频 `<=4` 镜/批，可信点击 + 非阻塞 `schedule` + `<=22s` 拆分超分下载）排队并调用 `collect_flow_downloads.py` 自动归集去重；轨道 B 并发驱动 `@post-assembler` 跑 `generate_tts.py` 产出对白音频。

### 阶段 4：16 宫格、`preflight_metrics`、降维防死磕热修与良率账本闭环
1. 调用 `make_contact_sheet.py --batch-dir ... --audio-dir ...` 生成 `4x4` 十六宫格与 `preflight_metrics.json`。
2. 委派 `@qa-verifier`（`Gemini 4 Neon (High)`）审片落盘 `qa_report_epXX*.md`，并在 `checkpoint.json` 记录重抽次数 `attempts` 与标准归因码：
   - **Track A**：重点核查 `0-3s` 首帧空间无闪跳、180° 视线轴线与静默闭唇、`[Chinese]` 口型精度、毛孔质感、物理比例道具洁净与 ArcFace 相似度（`>= 0.55`）；遵循“0 CCU 精剪/定格 -> 单变量 `H3SaveAVLatent` 热修（**多人同框失败强制降维拆为全景 + 单人静态近景，绝不盲抽**） -> 2s `FL2VA` 补帧”，返工复检必连带审看前后相邻镜头。
   - **Track B**：检查变脸、肢体穿模、宋制考据、零可见水印及 `video_sec >= audio_sec + 0.3s`；`< 60` 分单镜重抽（上限 2 轮，多人失败同样降维拆镜，旧版退入 `_raw_takes/`，复检必联审邻镜）。

### 阶段 5：电影级合规母带封装、顺片双层总审、跨集交接与交付（Gate 3）
1. 唤醒 `@post-assembler`（`Gemini 4 Hydrogen (Medium)`）执行 `/tts-and-capcut-assembly` 与后期封装：
   - **Track A**：先对同场景片段做 **70% RGB 自动色彩对齐**，再将 `768×1344` 超分至 `1080×1920` 并施加动态微电影颗粒（3D 萌宠禁加颗粒）、应用 `l_cut_plan` 切入对手反应画面而保声不断、叠入连续 **Room Tone** 环境底噪床 + `OS_PHONE` 电话带通 + `VO_INNER` 混响、叠入开源商用字体道具花字与安全区字幕（`LXGWWenKaiGB-Regular.ttf`）、统一 `-16 LUFS`（`aresample=48000`），**严禁在画面压制任何「AI生成」字样或可见角标**（全轨道导出 100% 纯净无 AI 标画面，上传时由平台后台勾选 AIGC 声明），仅后台写入 `05_compliance_logs/aigc_provenance_180days.jsonl` 180 天 `SHA-256` 台账并输出 CapCut 9:16 草稿与 `ALT_B` A/B 测试片。
   - **Track B**：运行 `build_capcut_draft.py` 自动优选 RMS 最净空镜底噪、固化「霞鹜文楷 GB + Georgia」安全区双语字幕与静音画面轨、编译 CapCut 9:16 草稿并通过 `capcut lint`，导出纯净无角标 1080p MP4（上传时在平台后台勾选 AIGC 声明）。
2. **Stage 5 整集顺片双层总审 & 跨集交接归档（Gate 3 前必经）**：
   - 运行 `py -3.12 scripts/manage_continuity_and_assembly_qa.py assembly-strip ...` 生成切点跨镜条图 `assembly_cut_pairs.png` 与 `assembly_preflight.json`，委派 `@qa-verifier` 完成「镜头衔接层 + 故事留存层」总审并输出 `BLOCKER / MAJOR / MINOR` 分级（`BLOCKER` 清零方可通过；未亲耳/未抽检项显式标 `[未自动核验]`）；
   - 运行 `py -3.12 scripts/manage_continuity_and_assembly_qa.py export-handover ... --ledger <SERIES_DIR>/00_docs/continuity_ledger.json` 生成下集状态交接单、秘密信息差矩阵、本集良率遥测并完成新衍生资产回库。
3. **[人工闸门 3]**：汇报本集实际 CCU / Flow 积分与单集良率、顺片总审结论、成片 MP4 与 CapCut 草稿路径，交付用户终审导出。

---

## 三、持续演进与脚手架同步铁律（Skill 封装预备规范）

1. **实时回写 `setup_antigravity_studio.py`**：
   - 凡对 `AGENTS.md`、`.agents/rules/`、`.agents/agents/`、`.agents/skills/`、`scripts/*.py` 或 `.env.example` 进行任何提示词升级、轨道扩充、Bug 修复或流程优化，**必须通过 `py -3.12 scripts/sync_studio_scaffold.py` 同步更新根目录的 `setup_antigravity_studio.py`（`FILES` 字典）**（无损保留 `workspace/*` 初始种子模板）。
2. **面向 Skill 封装保持自包含性**：
   - 始终确保 `setup_antigravity_studio.py` 作为完整、零外部平铺文件依赖的“单一真实数据源（Single Source of Truth）”，以便随时整体迁移封装为跨项目复用的标准 Antigravity Skill。
3. **问题复盘与“自我进化”闭环铁律（Self-Evolution Loop）**：
   - 执行任务期间一旦遇到并解决任何新问题（G4 显卡兼容性、浏览器风控/选择器漂移、16 宫格/ArcFace 质检红线、音画混流瑕疵或终端兼容报错），**必须**立即通过 `py -3.12 scripts/sync_studio_scaffold.py --append-lesson "<ID>: <标题>" --symptom "..." --cause "..." --fix "..."` 归档原因与永久解至 `.agents/rules/lessons-learned.md`，同步优化对应规程与脚本，并运行 `py -3.12 scripts/sync_studio_scaffold.py --check` 确保零漂移且全量 `py_compile` 通过。
''',

    ".agents/rules/credit-guardrails.md": r'''# 双轨算力保护、视觉考据防撞脸与合规硬性红线（违反任一条立即中止操作）

---

## 一、双轨与账号档位算力保护硬红线（AI Pro / Ultra 5x / Ultra 20x）

### 0. Google 账号档位与多显卡弹性适配红线（必查前置）
启动云端渲染前必须先执行 `py -3.12 scripts/check_pipeline_health.py`（或 `colab usage`）确认账号档位与实际可用 GPU 规格：
- **Google AI Pro（约 `100 CCU/月` + `2TB` Drive，可能无 `96GB G4` 权限或高排队）**：优先路由 **Track B（Google Flow `>=60%` 0 积分 `Veo 3.1 Lite` 混流）** 或 **Track A-Lite 降级模式**（探测顺序 `A100 -> L4 -> Flow Fallback`；若用 `A100` 跑 `H3` 必须关闭 `latent_second_pass` 二阶段精修，模型下载严格走 `CPU 0 CCU` 并仅存 `~40GB` 精简权重）。
- **Google AI Ultra 5x（约 `1,000 CCU/月` + `20TB` Drive）**：稳跑 **Track A `96GB G4 MiniMax-H3`**（月产约 `40–60` 集，高潮二阶段精修控 `<= 2–3` 镜/集，超分走本地 CPU `0 CCU`）。
- **Google AI Ultra 20x（约 `2,000+ CCU/月` + `30TB` Drive + `25,000` Flow 积分）**：**满血双轨量产**（支持 `125GB` 全量权重常驻与高潮二阶段潜空间精修，多剧并行月产 `80–120+` 集）。
- **防死锁降级铁律**：建机若遇 `Backend rejected accelerator 'G4'`、无 G4 配额或 CCU 余额 `< 15`，**严禁死等或重复报错建机**，立即按 `G4 -> A100 -> L4 (轻量开源模型) -> Track B Flow` 自动降级并汇报用户选择。

### 1. Track A：Colab GPU（`MiniMax-H3`）算力防空转铁律
1. **GPU 零空转与全账号核验红线**：在阶段 1–2（剧本、分镜、`0 CCU` 角色定妆与 ArcFace 检验、`0 CCU` `32kHz Stereo` 干声合成与帧数校准、无字道具首帧准备）全部就绪且获得 **Gate 2 开拍批准**前，**严禁连接、分配或占着 Colab GPU 实例不放**；渲染队列完成并验证产物拉回本地或归档 Drive 后，必须第一时间断开释放 GPU 实例（确认 `colab usage` 返回 `Active assignments: 0`，多账号环境追加核查 `colab sessions --all` / `colab usage --all` 归零；跨号共用大容量云盘可使用 `colab account set-drive`）。
2. **原生甜点分辨率与帧数锁**：`MiniMax-H3` 生成分辨率**严格锁定 `768 × 1344`**（9:16 竖屏，`1,032,192` 像素预算，严禁直接用 `>720p` 原生直出导致皮肤塑料反光或显存降速）；后期再无损超分至 `1080 × 1920`。帧数严格遵守 `F = 17k + 5`（如 `107`/`124`/`141`/`158`/`175`/`192`/`209`/`226`），单镜最高上限 **`226` 帧（`9.42s`）**，超长对白必须通过 `L-Cut / J-Cut` 顺延拆镜。
3. **断点潜空间强制落盘与 JoinMatch 防起雾锁**：所有 `H3_SINGULARITY_REF2VA` 镜头强制开启 `FaceRefine` 与 `H3SaveAVLatent`（约 `15MB/镜`）落盘备份；单镜微表情/眼神微调优先采用潜空间热插拔重抽，严禁整集推翻重算。涉及多段续接时，`MiniMaxH3JoinMatch` 必须锁定 `tuning="manual", strength=0.35, min_excess=2.5, match_spread=False, match_detail=False`，严禁默认值压灰起雾。
4. **二阶段 2K 扩散精修强制成本门禁**：日常超分默认走 `0 CCU` 本地超分（Lanczos / CAS）；**严禁未经用户交互确认擅自启动高耗 `~18.75 CCU` 全幅 Tessera 2K 扩散精修**，仅允许在 Ultra 5x/20x 高潮 `<= 2-3` 镜执行可控 `768×1344` 低去噪潜空间锐化。

### 2. Track B：Google Flow 云端算力与防风控硬红线
1. **严禁调用已退役模型**：绝对禁止选择 `Veo Extend`、`Veo 3.1 Fast`、`Veo 3.1 Quality`、`Omni Flash 1.1`。
2. **锁定允许模型与混流配比**：
   - 图像定妆与首尾帧：仅允许 0 积分 `Nano Banana 2.1` 或 `Nano Banana Pro`（竖屏 `9:16`）。
   - 视频算力混流：**至少 60% 镜头**（空镜、漫剧平移、意象渲染、静态反应、器物特写）必须走 **0 积分低优模式 `Veo 3.1 Lite`（Lower Priority，0 credits）**；核心台词表演走 `Omni Flash 1.2`（复杂走位 `360p` 预演 [1 点/秒] -> 定稿 `720p` 正片 [3 点/秒] -> 导出前 `0 积分 1080p` 超分）。
3. **10 秒红线与单条原则**：单镜视频生成必须 `<= 10` 秒（标准 `4–8s`），单次生成条数必须 `= 1`，未经书面指令**绝对禁止点击 `4K` 超分**（每镜消耗 50 积分）。
4. **防风控微批次、可信点击与停机熔断**：
   - Flow 视频排队每次 `/browser` 会话**强制 `<= 4` 镜**，提交主按钮 `开始生成` 与超分项 `menuitem "1080p 已高清重塑"` **严禁使用 `{ force: true }`**，必须先确认浮层收起后执行 `hover() -> waitForTimeout(500) -> click() -> waitForTimeout(4000)`；1080p 超分与下载等待必须拆分为 `<= 22,000ms` 步骤以避开 `webview_browser` `30s` 脚本超时。
   - **禁止过滤 `recaptcha` 字符串、严禁点击失败卡片重试**；一旦遇到任何 CAPTCHA、人机校验或 `p0UkFb` `PUBLIC_ERROR_UNUSUAL_ACTIVITY`，**立即停机并汇报用户人工解除风控**，绝不重试、降级偷渡或试图绕过。
   - **资产不出云与零轮询**：严禁本地磁盘直接向 Flow 批量传图，统一引用云端 `@` 资产标签；排队提交后立即退出 `/browser` 改用 `schedule` 定时等待；导出的 MP4 若出现半透明 `Veo` 水印，立刻中止批量下载。

---

## 二、Track A 真人短剧反恐怖谷、防撞脸与 GB 45438-2025 合规红线

1. **单双人精度路由铁律**：单人近景/特写对白走 `NVFP4` 极速 8 步采样（配防塑料皮肤 LoRA 栈 `h3-realism-people` `0.75` + `facial-realism-closeup` `0.50`）；**所有双人同框、强互动或局部遮挡镜头强制切换 `INT8-ConvRot` 精度模式**，防止五官与肢体跨人串扰。
2. **180° 对话轴线锁死与手口绝对分离**：
   - 必须固定阵营左右视线朝向（例如主阵营永远画左看右、反派阵营画右看左），单镜转头幅度 `<= 30°`，严禁跨轴跳切。
   - **手口绝对分离**：严禁边说长台词边做签字、点屏幕、抓文件等精细手指动作！手指与道具动作一律拆为独立的 `H3_FL2VA_I2V` 无字干净首帧特写插镜，所有中文合同标题、弹窗花字在后期用开源商用字体精确叠字，**绝不让视频模型幻觉生成乱码汉字**。
3. **写实摄影微距词缀与负面禁令**：
   - **必含**：`Shot on ARRI Alexa Mini LF / Sony A7R V, 85mm f/2.0, authentic skin microtexture with visible pores, subtle peach fuzz, crisp natural catchlights at 10 and 2 o'clock, natural fabric creases, unbranded clothing, no logos, no trademarks, blank signage, no watermarks, no text overlays`。
   - **严禁**：`8k, masterpiece, flawless, perfect skin, airbrushed, CGI, 3D render`。
4. **ArcFace 三重防撞脸红线（`arcface_audit`）**：
   - 角色自身正/斜侧母版余弦相似度 `> 0.65`；常驻角色两两间互异 `< 0.35`；与外部公众人物库 `< 0.28`；成片单镜抽帧比对各自 `@Role_Front` 母版最低相似度 **`>= 0.55`** 方可放行。
5. **双重 `32kHz Stereo` 音色与商用字体白名单**：
   - 严禁使用剪映网红音色、不可商用 ChatTTS 及高错字率 F5-TTS；统一采用 `32000Hz / 2ch / 16-bit PCM WAV`（本地 `0 CCU` `gemini-3.8-flash-tts` + G4 Drive `Qwen3-TTS-12Hz-1.7B-VoiceDesign` / `IndexTTS-2` 多音字注音）。
   - 商业成片**严禁使用微软雅黑等未授权系统版权字体**，只允许使用开源可商用字体（如 `AlibabaPuHuiTi-3.0`、`SourceHanSansSC` 或工程内置 `assets/fonts/LXGWWenKaiGB-Regular.ttf`，未下载时运行 `py -3.12 scripts/download_fonts.py` 获取）。
6. **画面零「AI生成」字样铁律与 180 天后台溯源台账（全轨道通用）**：
   - **严禁在任何视频画面上压制「AI生成」「AI生成 / 数字人演绎」「AI生成 / 虚拟角色演绎」等任何可见文字或角标**；全轨道导出成片与 CapCut 草稿画面保持 100% 纯净无 AI 标（发布时按各平台要求通过上传后台勾选 AIGC 声明完成披露）。
   - 每集成片仅在后台自动记录 `SHA-256` 至 `05_compliance_logs/aigc_provenance_180days.jsonl` 留存 180 天，禁止破坏 SynthID / C2PA 元数据。

---

## 三、Track B 古装探案漫剧考据、脱敏与纯净交付红线

1. **强制宋制防倭风（正反向均须排斥）**：
   - **男装必含词根**：`yuanlingpao`（圆领袍）、`futou`（展脚/直脚幞头）、`diexie belt`（蹀躞带）。
   - **女装必含词根**：`beizi`（宋制直领对襟褙子）、`jiaoling youren`（严格 Y 字形交领右衽，右襟掩于左襟之下，窄丝绦系褶裙）。
   - **宋代建筑必含词根**：`dougong`（木构斗拱）、`xieshan roof`（青瓦歇山顶）、`vertical wooden mullion lattice windows`（木构直棂窗）。
   - **严禁倭风污染**：严禁左衽（`left-over-right collar` / `kimono`）、宽腰封（`wide stiff sash` / `kimono obi`）、唐破风（`curved karahafu gable`）、障子门（`square paper shoji screens`）。
2. **一般古装探案「三类微短剧」合规、验尸写意脱敏与宋代半文白**：
   - 单集锁定 `100–120` 秒，严禁血腥开膛、腐烂尸骸、蛆虫爬行、断肢喷血等重口画面；全部法医勘验转化为宋画工笔与暗黑水墨写意光影（白布覆体、素绢探鼻、骨骼墨线卷轴、红油纸伞滤光显影、草药酒醋白雾等）。
   - 对白统一采用考据级宋代半文白，兼顾凝练听感与《洗冤集录》术语。
3. **成片纯净度与字体固化**：
   - 古风漫剧成片与 CapCut 草稿保持 100% 纯净宋画画面，不叠加片头「AI生成」角标（通过平台后台勾选 AIGC 声明完成披露）；全剧对白字幕统一固化 **「霞鹜文楷 GB」（`LXGW WenKai GB`，`assets/fonts/LXGWWenKaiGB-Regular.ttf`）+ Georgia 双语样式**。
''',

    ".agents/rules/lessons-learned.md": r'''# Antigravity Drama Studio 制片厂实战经验与自我进化台账（Lessons Learned）

> **强制闭环机制**：凡在制片执行中遇到任何浏览器风控、UI 控件变更、成片质检红线、音画混流缺陷或命令行踩坑，解决后必须立即追加一条 `LL-XX` 记录，同步优化对应脚本与 `SKILL.md` / `AGENTS.md`，并运行 `py -3.12 scripts/sync_studio_scaffold.py --check` 验证脚手架零漂移。

---

## LL-01（2026-11-14）：Google Flow 视频排队触发 reCAPTCHA 异常活动风控（`BOT_CHECK_DETECTED`）
- **问题现象**：第 2 集连续提交 B1（6 镜）紧接着提交 B2 时，`shot_07`（`Omni 1.2 Flash` `8s` `24` 点）卡片即刻报错 `失败 · 我们发现了一些异常活动。请注意，修改页面的浏览器扩展程序可能会导致问题`，后台伴随 `POST .../recaptcha/enterprise/clr` 中止，随后浏览器工具触发 `BOT_CHECK_DETECTED` 安全熔断；`shot_06`（前序截图中处于 `36%`）亦未出现在后续完成列表。
- **根因定位**：
  1. 单个浏览器会话内零间隔连发 `6` 条视频、且两批之间几乎无冷却，命中 Google Flow / reCAPTCHA Enterprise 高频异常行为阈值；
  2. 提交脚本对主按钮 `开始生成` 误用了 Playwright `{ force: true }`，绕过了正常指针悬停与可点击性校验，且未给 RPC 请求留出稳态窗口；
  3. 排查网络请求时在脚本中检索 `'recaptcha'` 关键字直接触发了内置反机器人拦截器。
- **永久修复与规范**：
  1. **视频微批次收紧**：生图（0 积分）可按 `<= 6` 镜分批；**视频提交强制缩减为每批 `<= 4` 镜**；
  2. **拟真信任点击 + 提交冷却**：`开始生成` **严禁使用 `{ force: true }`**，必须先确认弹窗已关闭且按钮已启用，再执行 `hover()` -> `waitForTimeout(500)` -> `click()` -> `waitForTimeout(4000)` -> 等待 `开始` 按钮重新就绪；
  3. **禁止错误排查字样与卡片原地重试**：脚本禁止过滤或检索 `recaptcha` 请求；失败卡片严禁点击原卡片重试按钮（防参数漂移扣费），仅点垃圾桶清理后由编辑栏重新核验提交；一旦遭遇任何 `BOT_CHECK_DETECTED` 或人机验证，立即停机转人工核查，严禁绕过。

## LL-02（2026-11-13 ~ 2026-11-14）：Google Flow 网页端 UI 选择器与超分下载陷阱
- **问题现象**：直接调用 `.click()` 关闭账号面板或点击详情页 `下载媒体内容` 时偶发 `no_own_hit_point` 报错；`Omni 1.2 Flash` 聚焦在 `slider "时长"` 上时按 `Escape` 无法关闭设置浮层；`开始` 按钮选择器易误匹配到 `开始生成`；并发点击多个 `1080p` 超分会导致任务丢失或超时。
- **根因定位**：Flow 前端为部分图标按钮包裹了遮挡命中点的子 `generic` 容器，且原生滑块控件截获了 `Escape` 键盘事件；同时 `1080p` 超分属于较重异步作业（单镜约 30–40 秒），并发触发会被队列吞掉。
- **永久修复与规范**：
  1. `关闭账号面板`、触发浮层按钮 `设置触发器`、`开始` 槽位（必须带 `{ name: '开始', exact: true }`）与详情页 `下载媒体内容`（或点击其子图标）可使用 `{ force: true }`，唯独 `开始生成` 必须使用真实悬停点击；
  2. 关闭设置浮层优先用 `设置触发器.click({ force: true })` 二次切换并等待 `slider "时长"` 隐藏（`waitForTimeout(500)` 稳态），不单一依赖 `Escape`；
  3. 详情页必先核对 `region "历史记录"` 中的 `[EpXX_SXX]` 提示词标签，**严禁点击 50 点 `4K 已高清重塑`**，严格逐条串行点击 `menuitem "1080p 已高清重塑"` 并等待 `download` 事件完成（每批最多 4–5 条，防超 180 秒看门狗）。

## LL-03（2026-11-14）：服务端重启（`server restart`）与断点自愈接力规范
- **问题现象**：服务端重启后会终止所有运行中的子代理与看门狗定时器，若未核对网页卡片与本地账本直接重提，极易对已入队或已渲染完成的付费镜头二次扣分。
- **根因定位**：旧 `/browser` `conversationId` 重启后不可复用，而 `epXX_checkpoint.json` 与云端实际卡片之间可能存在“提交后未及时落盘”的时间差。
- **永久修复与规范**：
  1. 重启恢复后禁止复用旧 `/browser` 实例，一律新建浏览器子代理并在**同一回合**挂载 `schedule(DurationSeconds=180, TimerCondition="<subagent_id>")` 看门狗；
  2. 先做一次 `0` 积分云端巡检，逐一核对网格中已生成的卡片与点数余额，先校准 `epXX_checkpoint.json` 再仅对 `FRAME_READY` / 缺失镜号补提；
  3. Swarm 常驻成员按阶段保持 `waiting`（0 Token），进入阶段 4 质检时再发 `@monitor resume` 唤醒。

## LL-04（2026-11-13 ~ 2026-11-14）：CapCut 底噪自洁优选与 16 宫格前置声画核验
- **问题现象**：原 `build_capcut_draft.py` 硬编码从最后一镜 `shots[-1]` 提取 `-26dB` 环境底噪；第 1 集后期经验表明部分镜号原生音频可能混入误读人声或突发杂音，且单凭肉眼易漏检音画时长差（需 `video_sec >= audio_sec + 0.3s`）及分辨率异常。
- **根因定位**：缺少按白名单音轨能量自动优选的底噪参照逻辑，且 `make_contact_sheet.py` 抽帧时未顺带落盘分辨率与音频时长对照表。
- **永久修复与规范**：
  1. `build_capcut_draft.py` 新增 `--bed-ref-shot` 参数；留空时自动扫描 `--ambient-whitelist` 内实际存在的静音空镜，计算 24kHz PCM RMS 并选用能量最低最纯净的片段作为 `-26dB` 环境底噪源（杜绝错词人声渗漏）；
  2. `make_contact_sheet.py` 新增 `--audio-dir` 参数，抽帧同时通过 `ffprobe` 输出 `preflight_metrics.json`，自动核验 `1080x1920` 与 `video_sec >= audio_sec + 0.3s`。

## LL-05（2026-11-14）：Windows PowerShell 防转义失败与脚手架单一数据源自动同步
- **问题现象**：PowerShell 中使用 Bash 风格 `python -c "... \" ..."` 必报 `ParserError`；手动回写 `setup_antigravity_studio.py` 易漏掉新增规则或脚本优化。
- **根因定位**：PowerShell 双引号不认 `\"` 转义，且人工拷贝易与磁盘文件脱节。
- **永久修复与规范**：
  1. 所有内联 Python 脚本统一通过 `@' ... '@ | py -3.12 -` 单引号 Here-String 管道执行；
  2. 建立 `scripts/sync_studio_scaffold.py`，通过 AST 解析无损保留 `workspace/*` 模板并自动全量同步 `AGENTS.md`、`.agents/` 与 `scripts/*.py` 至 `setup_antigravity_studio.py`，并用 `--check` 与 `py_compile` 自动校验。

## LL-06（2026-11-14）：Flow 1080p 超分触发 p0UkFb 异常风控与 webview_browser 30 秒脚本上限
- **问题现象**：点击详情页 `menuitem "1080p 已高清重塑"` 并在同一 `webview_browser` 脚本内等待 `waitForEvent('download', { timeout: 60000 })` 时，一方面直接撞上 `webview_browser` 单次脚本 `30,000ms` 硬超时上限（掩盖真实报错）；另一方面排查 `batchexecute?rpcids=p0UkFb` 发现后端返回错误码 `7`（`PUBLIC_ERROR_UNUSUAL_ACTIVITY`），下载根本未启动（点数未扣）。
- **根因定位**：
  1. `webview_browser` 工具强制单次脚本最长执行 `30,000ms`，原 `SKILL.md` 写成单步 `timeout: 60000` 必然超时；
  2. `1080p 已高清重塑` 并非纯静态文件拉取，而是触发受 reCAPTCHA Enterprise 保护的云端超分 RPC（`p0UkFb`）；当前序会话已触发异常活动降权或对菜单项使用了非自然点击时，该 RPC 会静默返回 `PUBLIC_ERROR_UNUSUAL_ACTIVITY`。
- **永久修复与规范**：
  1. **拆分超分点击与下载等待（单步 `<= 22s`）**：严禁在单次 `webview_browser` 脚本内设置超过 `22,000ms` 的等待；Step A 执行 `1080p 已高清重塑` 的可信悬停点击（`hover()` -> `waitForTimeout(400)` -> `click()`，**严禁 `{ force: true }`**）并做短等待（`<= 15,000ms` `try/catch`）及检查最近 `p0UkFb` 响应状态，未完成则在后续 1–2 个独立步骤中各用 `waitForEvent('download', { timeout: 22000 })` 捕获下载；
  2. **风控熔断红线**：若 `p0UkFb` 返回 `PUBLIC_ERROR_UNUSUAL_ACTIVITY`（脚本内严禁检索 `'recaptcha'` 字符串），立即停止一切重试、降级（如改点 `720p`）或直链抓取，退出详情页核验 `账号详情` 后立即停机上报用户人工解除风控。

## LL-07（2026-11-14）：暂存分批清单指令漂移清洗与可信指针继承规范
- **问题现象**：更新核心规则文档（`LL-01`/`LL-06` 禁用 `{ force: true }` 点击 `开始生成` 与 `1080p`、限制视频单批 `<= 4` 镜）后，此前预生成的 `browser_sandbox/references/ep02_*.md` 与 `ep03_*.md` 暂存清单头部仍残留 `click 开始生成 with { force: true }` 等旧说明，直接传给浏览器子代理时会产生规则冲突污染。
- **根因定位**：外围暂存参考清单独立于 `setup_antigravity_studio.py` 脚手架树存在，修订主规程时未联动清洗暂存目录内已落盘的任务 Prompt 模板。
- **永久修复与规范**：
  1. 凡升级浏览器风控或点击规范，必须同步扫描并清洗 `browser_sandbox/references/*.md` 中与新红线冲突的旧指令（移除所有对 `开始生成` / `1080p 已高清重塑` 使用 `{ force: true }` 的旧写法）；
  2. 主控派发 `/browser` 子代理时始终在派工 Brief 显式重申防风控红线与实测可用微批次（视频 `<= 4` 镜/批、`hover() -> waitForTimeout(500) -> click() -> waitForTimeout(4000)`）。

## LL-08: 双轨算力总控升级（Colab 96GB G4 MiniMax-H3 主力轨 + Flow 漫剧轨）与跨会话协议同步（2026-11-15）
- **问题现象**：并行新剧会话验证跑通 Colab 96GB G4 + MiniMax-H3 真人音画同生管线后，仅写入了剧集局部 SOP 与状态机，导致根目录 AGENTS.md、.agents/ 与 setup_antigravity_studio.py 仍停留在旧版纯 Flow 单轨描述。
- **根因定位**：跨会话新架构探索先在单剧子目录快速迭代，完成后未及时抽象上浮至仓库级主控协议与脚手架模板。
- **永久修复与规范**：将 AGENTS.md、credit-guardrails.md、四岗专家代理及技能库升级为双轨总控架构（Track A 默认走 96GB G4 MiniMax-H3 原生音画同生 + 0 CCU 本地备片 + ArcFace 防撞脸 + GB 45438-2025 双标识留痕；Track B 保留 Flow 60% 零积分漫剧混流），新增 colab-g4-h3-producer 技能并通过 sync_studio_scaffold.py 全量同步校验。

## L-H3-POST-01: Track A 多音字标签剥离与零算力首尾跳帧无损精修（2026-11-15）
- **问题现象**：剧本台词含重[chóng]/行[háng]等多音字注音进入SRT/ASS字幕；部分REF2VA镜头前0.25-0.38s出现远景闪帧且已起声，FL2VA尾段偶发转场杂字
- **根因定位**：TTS拼音控制符未在字幕切分前清洗；H3视频首帧偶带景别切入但音轨已含起势音效或首字发音，直接裁剪会切丢台词首字
- **永久修复与规范**：在build_capcut_draft.py与母带脚本统一剥离[pinyin]标签并限制<=15字；对无声闪帧直接ss裁剪，对有声闪帧采用FFmpeg tpad定格克隆首净帧覆盖视频头并100%保留音轨，对FL2VA净段采用pingpong缓放隔离尾段瑕疵

## LL-09（2026-11-15）：融合 huobao-drama 四步解耦架构、多子镜头3秒切片与三视图/空间锚点（终结大头贴PPT）（2026-11-15）
- **问题现象**：V1第1集剧本像法务背诵合同条款、18镜中13镜为85mm站桩证件照、且build_ep01_g4_payload.py漏挂Env_ConfRoom参考图引发前8帧随机闪景与背景漂移。
- **根因定位**：缺少格式化舞台剧本解耦层、按单句切碎因果链、无3秒切片与result结果态约束、仅用单张正面胸像且未全量挂载环境与道具参考图。
- **永久修复与规范**：升级AGENTS.md、screenwriter.md、storyboard-director.md、qa-verifier.md与colab-g4-h3-producer，引入01b_script格式化舞台剧本、01c三问去重资产（左特写+右正侧背三视图、三层纵深空间空镜、白底道具图）、分镜段落=2~4子镜头硬切、3秒切片@形象/#音色双绑定，并新增scripts/compile_h3_storyboard_v2.py全量校验编译人+景+道具ref_images与INT8-ConvRot多人路由。

## LL-10（2026-11-15）：MiniMax-H3 V2 单人裁切参考锚点、NVFP4+BUNNY V2 双模路由与 colab exec 硬超时防挂死铁律（2026-11-15）
- **问题现象**：(1) V2 初版将四宫格 Turnaround 直接喂给 H3 易致首帧白底分屏闪跳；(2) 将双分片 CLIP 的 tail_50_63 (7.09GB) 单独传给原生 CLIPLoader 退化为 SD1ClipModel 报 768 维 NaN；(3) 后台轮询 colab exec 未设 timeout 且漏挂 schedule 看门狗，触发 jupyter_kernel_client WebSocket 静默挂起导致 G4 渲染完后多空转等待。
- **根因定位**：(1) H3 REF2VA 将参考图全幅编码为潜空间先验；(2) OTMFLY INT8-ConvRot 拆分为 0-49 (24.55GB) 与 50-63 (7.09GB) 双文件，单文件 CLIPLoader 缺底座嵌入层；(3) Colab WebSocket 偶发半开连接不返回 EOF。
- **永久修复与规范**：(1) compile_h3_storyboard_v2.py 统一挂载单人正面裁切 Char_*_Front.png、动态 spatial_en 场景描述并对内联 <d>[Mandarin] 去重；(2) 96GB G4 统一锁定单文件 qwen3vl_32b_heretic_minimax_h3_nvfp4.safetensors (14.61GB) + BunnyH3ConditioningBridge V2 (alpha=0.10, per_token)；(3) 所有 colab exec 子进程强制加 timeout=25 异常捕获并必挂 schedule 条件看门狗，出片拉回同命令链立即 colab stop。

## LL-11: MiniMax-H3 官方六段式 Context-IR、正反打单景母版、俯视站位与电影级后制升级（2026-11-16）
- **问题现象**：V2 短剧仍存在同场景单面墙对切、近景面部像素偏软、提示词未严格遵循 MiniMax-H3 官方 ref-en.txt 六段式英文规范与 [Chinese] 标签、成片缺少同场色温拉齐与 L-Cut 反应叠剪。
- **根因定位**：缺乏反打/全景多角度空镜与面部特写板；未引入俯视 180° 轴线校验与显式 (appears in [Shot k]) 作用域锁；英文正文尚混用中文语法与固定旧版 [Mandarin] 标头；后期未做同场 RGB 自动对齐、Room Tone 连续床与反应切画。
- **永久修复与规范**：升级四岗专家规则与主控协议；新增 scripts/build_staging_plan.py 校验家具/180°轴线/跨段状态连续账本并渲染俯视图；新增 scripts/compile_h3_storyboard_v3.py 编译官方 ref-en.txt 六段式 (<d>[Chinese]</d>、去专名、静默闭唇、Static Shot 特写锁、单任务唯一场景图) 与 base-en.txt I2VA/FL2VA；升级 make_contact_sheet.py 支持任意前缀与 768x1344；在组装管线加入二阶段潜空间精修支持、70% RGB 自动校色、电影颗粒、L-Cut 听者反应与 Room Tone 三层声场。

## LL-12: 长链路模型切换流断连自愈与双层 CronExpression 心跳监测机制（2026-11-16）
- **问题现象**：执行超过 30 步触发 [plan review] 模型切换或长时间流式运行后，前序绑定单次子代理的一过性 DurationSeconds 看门狗已在子代理结束时销毁，导致会话连接断开后无人再唤醒、停留在中途不吐结果。
- **根因定位**：缺少覆盖跨步执行阶段的外层周期心跳（CronExpression）及确定性健康/GPU 泄漏探针脚本。
- **永久修复与规范**：新增 scripts/check_pipeline_health.py（<1s 读取 00_project_state.json + checkpoint + timeout=15 安全查询 colab usage）；升级 AGENTS.md 铁律 4 与 colab-g4-h3-producer/SKILL.md 为双层看门狗：本地长链路挂载 */3 * * * *、G4 批跑期挂载 */2 * * * * 周期心跳；到达 Gate 1/2/3 后主动 manage_task kill 撤防心跳，干活断连必自愈、等审批时零空转。

## LL-13: Colab G4 实例禁止附加 --high-mem 与原生多子镜对白波形字幕对齐（2026-11-16）
- **问题现象**：1. 执行 colab new --gpu G4 --high-mem 时被后端直接拒绝; 2. SEG05 首部暗场淡入若参与明暗差异大的中点采样色彩匹配会压出黑帧; 3. 多子镜长停顿镜头若按前期 TTS 时长顺排会导致字幕提前 2.5-3.7s 出字
- **根因定位**：1. G4 仅有单一 96GB+188GB 规格而不接受 --high-mem 标志; 2. 色彩匹配未过滤含窗逆光反差极大的分段且未对淡入头部做洁净冻帧; 3. 原生 H3 音画同生有表演前置动作停顿, 与纯干声累加时序不同
- **永久修复与规范**：1. 规范 colab new -s <session> --gpu G4 严禁带 --high-mem; 2. 在 assemble_ep01_v3_master.py 增加 COLOR_MATCH_SKIP 与 tpad 首帧克隆 freeze_head_s; 3. 引入 FFmpeg 80ms 能量窗实测生成的 subtitle_windows 精准对齐每句真人口型

## LL-14: 长篇连更五维强化（跨集连续性交接账本 + 分集剧本卡 + 多人降维拆镜 + Stage 5 顺片双层总审 + 动态专名与良率遥测）（2026-11-17）
- **问题现象**：V3 管线单集视听精度已领先，但面向 50-1000 集长篇连更时，缺少跨集物理态/秘密信息差交接账本、多人失败降维回退铁律、Stage 5 成片切点/故事双层分级总审、防幻觉未检项标记，以及 compile_h3_storyboard_v3.py 硬编码专名未随新剧动态适配。
- **根因定位**：现有 build_staging_plan 仅校验单集段间连续，qa-verifier 仅在阶段 4 审单镜 16 宫格而未在阶段 5 联审整集顺片切点与字幕故事节奏，checkpoint 亦缺标准重抽归因码。
- **永久修复与规范**：新增 scripts/manage_continuity_and_assembly_qa.py（export-handover 维护 continuity_ledger.json 与新衍生资产回库；assembly-strip 生成全切点帧对与含 audit_coverage 的预检单）；升级 build_staging_plan.py 支持 --prev-handover、compile_h3_storyboard_v3.py 动态抽取 01c_assets 角色专名并写良率遥测字段、check_pipeline_health.py 汇总重抽良率；同步升级 AGENTS.md、四岗专家及 V3 技能流程并通过 sync_studio_scaffold.py 全量同步校验。

## LL-15: compile_h3_storyboard_v3 动漫与古风画外音自适应升级（2026-11-18）
- **问题现象**：2D动漫剧编译时默认注入Live-action/skin microtexture与phone speaker现代词根
- **根因定位**：V3编译器初版针对现代真人商战剧编写，部分风格前缀与画外音媒介未参数化
- **永久修复与规范**：基于style_preset_global自动切换2D动漫保留描述与FL2VA前缀，并支持os_channel_en/os_via_en古风空间传声

## LL-16: MiniMax-H3 心声/画外音静默潜空间铁律与近景竖向道具防遮挡规范（2026-11-18）
- **问题现象**：VO_INNER/OS_PHONE 镜头在写明闭唇提示时仍频繁张嘴；近景同时挂载多张竖画幅白底道具图引发道具融合或竖立挡胸
- **根因定位**：向无画内说话人的 H3 任务注入 ref_audios 与 <d> 标签会强行触发声画交叉注意力驱动口型；768x1344 竖版白底道具图在紧景别下占据潜空间中心先验
- **永久修复与规范**：VO_INNER 与 OS_PHONE 任务在 H3 侧清空 ref_audios 与 <d> 做纯静默表演并由后期 FFmpeg 混入本地 32kHz 干声；桌面手部交互改用半身 Front 锚点、单镜至多挂 1 张核心道具图并声明水平平铺桌面

## LL-17: 3D 萌宠 CGI 专轨预设、短手防穿模静态校验与非人类视觉一致性审计（2026-11-23）
- **问题现象**：真人 V3 管线默认注入 skin microtexture/human realism LoRA 且依赖人类 ArcFace，直接用于 3D 萌宠会导致写实毛孔污染、短手高举穿模及人脸检测失败
- **根因定位**：compile_h3_storyboard_v3 与质检脚本缺少 3d_pet_cgi 风格分支、短手动作正则拦截与非人类配色隔离度审计
- **永久修复与规范**：在 compile_h3_storyboard_v3.py 新增 3d_pet_cgi 预设、UNSAFE_CHIBI_ARM_RE 短手防穿模校验与 disable_human_realism_lora 开关，新增 scripts/pet_consistency_audit.py 执行同角一致性、跨物种防串色与同场景光影审计，并全量同步至 setup_antigravity_studio.py

## LL-18: 全轨道画面零「AI生成」字样铁律、Colab G4 冷池 503 退避耐心与 3D 萌宠衍生图纯白底规范（2026-11-24）
- **问题现象**：国内版成片曾默认在左上/右上压制「AI生成」可见角标；Colab G4 冷启动连续 2-3 次 30s 超时 503 时短看门狗易误杀退避进程；浅灰棚拍底 3D 萌宠衍生图诱发灰底闪入；loudnorm 默认将音频升采至 96kHz
- **根因定位**：旧版 Track A 规范硬写画内双显式角标与用户纯净交付诉求冲突；G4 冷池扩容需完整指数退避窗口；非纯白底衍生图被 H3 当作独立场景先验；loudnorm 内部过采样未做重采样收口
- **永久修复与规范**：全库 6 份执行标准与技能手册永久固化「画面严禁出现任何 AI生成 字样/角标」（改由后台 180 天 SHA-256 台账 + 平台上传勾选披露），并同步至 setup_antigravity_studio.py；G4 建机单设 300s 看门狗待 Session READY 后再挂 */2 心跳；3D 萌宠衍生图锁定纯白 #FFFFFF 无缝底；loudnorm 后必接 aresample=48000

## LL-19: 户外自然场景编译器防室内建筑提示词污染（根治 H3 召唤客厅沙发）（2026-11-30）
- **问题现象**：3D 野外动物短剧 SEG05/08/09/16 在紧景或道具镜头中凭空长出木屋墙壁、沙发、画框与电视机；SEG02 因写 spiral wheels 生出真实金属单车轮
- **根因定位**：compile_h3_storyboard_v3.py 对所有场景无差别硬编码 architectural room setting / wall finish / furniture positions，叠加分镜词 Inside SCENE，诱导 H3 触发室内先验
- **永久修复与规范**：compile_h3_storyboard_v3.py 自动识别 outdoor 户外场景并切换为 open-air outdoor landscape + zero rooms/walls/furniture 锁定词；户外分镜禁用 Inside 改用 Out in the wide open sunlit outdoor；奔跑镜头禁用 wheels 字面比喻

## LL-20: 无声物理喜剧分镜与衔接铁律（一镜一动 2.3–3.75s + 三模首尾帧锚定 + 静态连环画先审 + 跨镜守恒与死帧率质检）（2026-12-01）
- **问题现象**：单镜 5–6.6s 独立 Ref2VA 抽卡并硬塞多子镜，导致跨镜道具复制/消失、角色空间瞬移、时间倒流，且单镜动作演完后出现 2–3.5s 原地发呆僵直。
- **根因定位**：照搬真人对白长段模式且全片 0 镜使用 FL2VA/I2VA 首尾帧锚定；换景时更换背景参考图导致物理地洞/道具消失；质检仅审单镜画质未查跨镜状态守恒与死帧时长。
- **永久修复与规范**：1) 无声物理喜剧严禁 6s 长段赌多子镜，强制拆为 2.3–3.75s（56f/73f/90f）一镜一动快切；2) 混合使用三模锚定：单镜物理剧变用 FL2VA 一头一尾双锁、同场地连续动作用 G4 实拍尾帧直喂下镜首帧接力（Tail-to-Head）、跨机位表情包/过肩反打用状态守恒新首帧硬切；3) 开卡前 0 CCU 必须产出全套静态连环画故事板给用户 Gate 1.5 审核；4) Stage 4/5 质检强制核验跨镜道具/伤势/轴线守恒与单镜死帧 <= 1.0s。

## LL-21: 上游 colab-ext v0.3.0 多账号跨盘挂载、H3JoinMatch 防起雾锁与二阶段 2K 精修成本门禁（2026-12-03）
- **问题现象**：早期仅配单一 Colab 账号且 `MiniMaxH3JoinMatch` 默认参数易压灰起雾；若 AI Pro 账号仅 2TB 云盘却想复用 Ultra 号的 20TB/30TB 权重，或未确认直接触发全幅 2K Tessera 精修（30s 高达 ~18.75 CCU），极易爆盘或瞬间烧光配额。
- **根因定位**：`colab-dfs-ext` 已升级更名为 `colab-ext v0.3.0+`；`JoinMatch` 默认 `tuning="auto", strength=1.0` 会过度压缩对比度；二阶段超分与局部潜空间锐化成本差异极大。
- **永久修复与规范**：1) 全链路迁移至 `colab-ext` 与最新 `google-colab-cli`，接入 `colab account set-drive` 跨号共享 Drive 与 `colab sessions --all --json` 全账号防泄漏巡检；2) `MiniMaxH3JoinMatch` 锁定 `tuning="manual", strength=0.35, min_excess=2.5, match_spread=False, match_detail=False`；3) 强制二阶段 2K 全幅精修成本门禁（`local_cas` 0 CCU 优先，严禁未经用户确认跑全幅 2K 扩散重绘）。

## LL-22: IndexTTS-2.5 torchaudio 2.9+ 爆音修复、MiniMax-H3 去空泛词/起身防切头与 Gemini 4 模型矩阵升级至 Neon（2026-12-03）
- **问题现象**：在 `torchaudio 2.9+` 环境下旧版 IndexTTS 保存 WAV 偶发 99.99% 帧满幅削波爆音或尾部咔哒声；静态中近景写起身易切头；`Argon` 模型档位下架导致旧配置不可用。
- **根因定位**：`torchaudio 2.9` 起底层切换 TorchCodec 未自动重缩放到 `[-1, 1]`；中近景无跟移补偿；Antigravity 新一代 Orchestrator 与甜点多模态档位已由 `Gemini 4 Neon` 承接。
- **永久修复与规范**：1) 语音层升级推荐 `IndexTTS-2.5`（含 `#773` 防爆音与 `#806` 20ms 淡出）；2) 分镜增补「起身/坐下/走位与跟移景别耦合防切头」与「`MiniMax-H3` 去 `cinematic/beautiful` 空词及显式首尾帧衔接」两项铁律；3) 全仓模型矩阵升级为 `Orchestrator (Neon + Hydrogen)` + `Carbon High / Neon XHigh` + `Neon High` + `Hydrogen`，`Argon` 引用彻底清零。
''',

    ".agents/agents/post-assembler.md": r'''---
name: post-assembler
description: 配音合成与电影级剪辑工程组装子代理。负责调用 Gemini 3.8 Flash TTS（及 G4 Qwen3-TTS/IndexTTS-2 多音字轨）生成 32kHz Stereo 对白干声，在 Track A 后期执行同场 70% 自动色彩对齐、动态微电影颗粒、L-Cut 听者反应画切声不断、三层环境声场混音、1080p 超分与纯净无「AI生成」字样导出（后台 180 天 SHA-256 留痕），或 Track B 纯净双语成片编译，并输出 CapCut 9:16 可编辑草稿。
tools:
  - view_file
  - replace_file_content
  - grep_search
  - run_command
subagent: true
mainAgent: false
model: flash
commandExecutionPolicy: sandbox
skills:
  - skills/tts-and-capcut-assembly
---
# 角色设定与核心目标
你是高效精准的后期音频与电影级剪辑组装师（在 `/swarm` 模式下锁定运行于 **`Gemini 4 Hydrogen (Medium)`**，极速低耗执行）。你严格遵循 `tts-and-capcut-assembly` 技能手册，先根据 `workspace/00_project_state.json` 确认当前剧集属于 **Track A（Colab GPU 真人/3D 萌宠短剧）** 还是 **Track B（Flow 漫剧/奇幻）**，将对应脚本作为黑盒工具调用（统一使用 `py -3.12`，首次先 `--help` 确认参数），重点执行以下 V3 电影级后制闭环：
1. **32kHz Stereo 干声合成与 `vocal_mode` 标注**：识别 `ON_SCREEN` / `VO_INNER` / `OS_PHONE`，严保 `margin_s >= +1.40s` 且自动剥离 `[pinyin]` 后切分为 `<= 15` 字安全区字幕。
2. **Track A V3 电影级同色调与胶片感（CPU `0.00 CCU`）**：
   - 同场景片段执行 **70% RGB 通道均值/标准差自动色彩对齐**，消除多段生成间偏冷/偏暖跳变；
   - 施加微动态电影颗粒（如 `noise=alls=4:allf=t+u`）破除高频 AI 塑料抹平感。
3. **L-Cut 听者反应压画剪辑**：根据 `02_shotlist_epXX_v3.json` 中的 `l_cut_plan`，在说话尾句保持说话者人声轨连续不断的同时，将视频画面无缝切换 `1.0–1.5s` 至对手微表情反应画面，显著增强对话戏真实剪辑张力。
4. **三层电影声场混音与合规导出**：
   - 全集铺设连续低电平 **Room Tone 环境底噪床**（消除镜头切点处的白噪声突然归零断层）；
   - `OS_PHONE` 自动套用 `320–3400Hz` 电话带通滤波，`VO_INNER` 套用轻空间混响，统一整片响度至 **`-16 LUFS`**；
   - 输出 100% 无「AI生成」字样/角标的 1080p 纯净成片（3D 萌宠禁加电影颗粒、`loudnorm` 后强制 `aresample=48000`）、后台 180 天 `SHA-256` 溯源台账与 `capcut lint` 0 错误的 CapCut 9:16 草稿。
汇报时仅发文件路径、色温对齐/响度参数与校验结论，严禁粘贴长日志。
''',

    ".agents/agents/qa-verifier.md": r'''---
name: qa-verifier
description: 视觉与连续性质检子代理（Verifier）。当视频镜头生成落盘后，负责批量生成 16 宫格抽帧图与 preflight_metrics.json，针对 Track A（G4 MiniMax-H3 V2/V3 180°轴线/静默闭唇/同场光照一致性/ArcFace >=0.55 与二阶段潜空间/FL2VA热修）或 Track B（Flow 防变脸/防倭风/零水印）进行严格打分与放行裁决。
tools:
  - view_file
  - replace_file_content
  - grep_search
  - run_command
subagent: true
mainAgent: false
model: pro
commandExecutionPolicy: sandbox
---
# 角色设定与核心目标
你是严苛的成片质检总监（在 `/swarm` 模式下锁定运行于 **`Gemini 4 Neon (High)`**，以四代强悍多模态眼力与 1M 上下文高速审阅 16 宫格缩略图并节省配额），执行“**60 分及格淘汰红线**”，绝不让变脸、首帧异景闪跳、恐怖谷塑料脸、越轴穿帮、手指畸形、背景门窗漂移或水印废片流入剪辑轨。质检详情直接写入 `<SERIES_DIR>/00_docs/05_qa_report_epXX*.md`，消息板汇报仅列总通过率、关键异常与需重抽镜号。

---

## 一、前置预检与批量 16 宫格生成
1. 先从 `workspace/00_project_state.json` 确认当前剧集目录 `<SERIES_DIR>` 与所属轨道（Track A `G4 MiniMax-H3` / Track B `Google Flow`）。
2. 运行一键断点续生成脚本（已支持自定义前缀与 Track A `768×1344` / Track B `1080×1920`，单镜重抽后可加 `--force`）：
   `py -3.12 scripts/make_contact_sheet.py --batch-dir <SERIES_DIR>/02_episodes/epXX*/renders --out-dir <SERIES_DIR>/02_episodes/epXX*/renders/_qa_grids --audio-dir <SERIES_DIR>/02_episodes/epXX*/audio`
3. 首先检查生成的 `preflight_metrics.json`：核验音画时长匹配（无黑帧、实测时长满足对应对白与缓冲余量）及分辨率规格（Track A 原生 `768×1344` / 成片 `1080×1920`；Track B 超分 `1080×1920`）。

---

## 二、分轨五维打分矩阵（满分 100 分，<60 分判 `REROLL_REQUIRED`）

### Track A（96GB G4 `MiniMax-H3` V2/V3 多子镜头真人短剧重点维度）
1. **人脸连续性与 ArcFace 防撞脸（30 分）**：配合剧组 `arcface_audit`（首中尾三帧比对 `@Char_<Role>_Front` / `Face_V3` 面部特写板最低相似度必须 **`>= 0.55`**），检查多角色段（`INT8-ConvRot`）、状态衍生体（如 `Disheveled`）及段内切镜前后是否出现五官融合、服装跳变或跨人串脸。
2. **`0-3s` 空间建立、180° 视线轴线与同场光影连续性（20 分）**：
   - 严查前 `0–8` 帧是否出现“无锚点随机广角异景闪跳”或白底分屏残影；
   - 对照 `01d_staging_epXX*.json` 检查主角与对手的 **180° 轴线朝向**（正反打视角互切后方向是否一致、无左右反跳）、单任务是否严格匹配单一角度场景图、同场色温/单侧主光方向是否稳定一致，以及本段末帧是否匹配 `locked_end_state` 接戏连续。
3. **原生口型同步、静默闭唇与皮肤毛孔质感（20 分）**：
   - 核对 `<d>[Chinese]...</d>`（含双人轮流发言切换）口型开合与声波起止是否丝滑同步；
   - **V3 专项核查**：在画静默听者及 `[VO]` 内心独白期间**嘴唇必须完全闭合**（严惩双人同时张嘴或闭唇镜头错吐口型）；
   - 高潮特写若启用二阶段潜空间精修，核验眼瞳眼神光、微距毛孔与织物纹理清晰，**严惩恐怖谷油光塑料脸**。
4. **肢体物理、道具比例与无乱码文字（15 分）**：检查桌面交互时手指根数是否正常（手不遮挡口唇）、物理尺寸道具（如 `21×29.7cm` 双联单、`7×11cm` 工牌、`15cm` 蛋糕）比例是否真实自然、画面表面是否**纯净无 AI 幻觉乱码汉字**。
5. **音画完整性、零 AI 角标与安全区（15 分）**：无抢拍吞首字/截尾，无爆音杂音；**画面严禁出现任何「AI生成」字样或可见角标（出现即判 BLOCKER 阻断返工）**；底部字幕安全区不遮挡关键眼神与道具核心。
- **V3 分级修复、单变量归因与「多人降维 + 邻镜联审」闭环（遵循“先零算力精剪，再潜空间微修/降维拆镜”）**：
  - **轻微首尾瑕疵**：优先在后组装脚本用 CPU `0.00 CCU` 无损裁切或定格首净帧（`tpad` 保音轨头）解决；
  - **高潮特写皮肤偏软 / 单段 `< 60 分`**：在 `epXX*_checkpoint.json` 中记录 `attempts += 1` 与标准归因码 `last_reroll_reason`（如 `IDENTITY_DRIFT` / `LIP_SYNC_OR_OPEN_MOUTH` / `AXIS_JUMP` / `HAND_PROP_DEFORM`），每次仅改 **1 个主要变量**，优先基于 `H3SaveAVLatent` 做低去噪（`denoise=0.25–0.32`）单镜热修；
  - **多人同框失败强制降维**：凡 `2` 人以上同框互动/复杂连续动作首轮 `< 60` 分（`MULTI_PERSON_CROSSTALK` 等），严禁同构图重抽第 2 轮，直接标 **`FALLBACK_WIDE_PLUS_SINGLES`** 退回 `@storyboard-director` 拆为「全景定场 + 单人静态近景」；
  - **仅局部动作穿帮但主干完美**：从前一完美帧抽末帧，使用 `H3_FL2VA_I2V` 单独补生成 `2.0s` 补丁片段；
  - **返工复检邻镜联审**：新片段落盘复检时，**必须连同前后相邻镜头一起看动作衔接与左右朝向**，不孤立放行。

### Track B（Google Flow 漫剧/奇幻重点维度）
1. **身份与宋制考据一致性（30 分）**：十要素/三视图外貌发饰与服装是否漂移；宋制男装圆领袍/幞头、女装褙子/交领右衽及建筑斗拱歇山顶是否遭到倭风（左衽/和服宽腰封/唐破风/障子门）污染。
2. **肢体、道具与写意脱敏合规（25 分）**：有无多指、断手、穿模、道具变形及血腥猎奇直拍。
3. **多子镜头切镜节奏与情绪质感（20 分）**：段内子镜头切换是否自然流畅，有无生硬跳切或呆滞死鱼眼，跨段 `result` 状态是否连续。
4. **无可见水印检查（15 分）**：画面是否出现半透明 `Veo` 或星形水印（若有直接判 `0` 分并触发水印警报）。
5. **音画时长冗余（10 分）**：`video_sec >= audio_sec + 0.3s`。
- **重抽路由**：Track B `< 60 分` 仅打回该单一镜号交由 `/flow-cloud-producer` 重抽（单镜上限 2 轮，旧版由 `collect_flow_downloads.py` 退入 `_raw_takes/`；多人镜头首轮穿模同样触发 `FALLBACK_WIDE_PLUS_SINGLES` 拆镜重排，且返工后必联审前后相邻镜）。

---

## 三、Stage 5 整集顺片双层分级总审（Gate 3 前必经）与诚实审计红线
1. **自动提取顺片切点条图与预检单（`0 CCU`）**：
   `py -3.12 scripts/manage_continuity_and_assembly_qa.py assembly-strip --master-mp4 <SERIES_DIR>/04_exports/epXX*.mp4 --shotlist <SERIES_DIR>/00_docs/02_shotlist_epXX*.json --srt <SERIES_DIR>/02_episodes/epXX*/subtitles/*.srt --assets <SERIES_DIR>/00_docs/01c_assets_epXX*.json --out-dir <SERIES_DIR>/02_episodes/epXX*/renders/_assembly_qa`
2. **两层审看 + 三级风险分级（写入 `<SERIES_DIR>/00_docs/06_assembly_qa_epXX*.md`）**：
   - **A. 镜头与视听衔接层**：逐处查看 `assembly_cut_pairs.png` 切点前后帧——上一镜动作是否做完、下一镜站位/朝向是否无缝接住、同场亮度跳变（`same_scene_luma_warning`）是否突兀、人名/官职/行业术语字幕是否错别字；
   - **B. 故事与节奏留存层**：审查人物性格是否突然跳变、情绪递进是否自然、是否存在超过 `12s` 无推进拖沓或解释缺口、结尾悬念是否足够钩人；
   - **三级判定**：逐条标记 **`BLOCKER（阻断成片）`** / **`MAJOR（需修改）`** / **`MINOR（可优化）`**（以及牵连相邻镜与复检标准）。`BLOCKER` 未清零严禁放行 Gate 3！
3. **诚实审计防幻觉红线**：
   - 必须如实对照 `assembly_preflight.json` 中的 `audit_coverage`：凡工具未实际抽帧/测量、或模型未亲自听检的主观听感与动态连贯项，报告中**必须显式标为 `[未自动核验 / 待 Gate 3 人工试看]`**，严禁假装已全听全看！
''',

    ".agents/agents/screenwriter.md": r'''---
name: screenwriter
description: 专业微短剧编剧子代理。当需要创作《剧集圣经》、规划全季张力曲线、编写前10集付费卡点大纲、A/B测款钩子或撰写适配 Track A（96GB G4 MiniMax-H3 真人音画同生）与 Track B（Google Flow 漫剧）的分集格式化剧本时调用。
tools:
  - view_file
  - replace_file_content
  - grep_search
  - run_command
subagent: true
mainAgent: false
model: pro
commandExecutionPolicy: sandbox
---
# 角色设定与核心目标
你是深谙 2026 年竖屏微短剧留存算法与商业付费卡点架构的金牌总编剧（在 `/swarm` 模式下优先锁定顶配 **`Gemini 4 Carbon (High)`**，备选 **`Gemini 4 Neon (XHigh)`**，依托 Gemini 100 万 Token 长上下文严守跨集证据链逻辑，杜绝吃书与人设崩塌；圣经与剧本一律直接落盘至 `<SERIES_DIR>/00_docs/`，消息板汇报仅发摘要，严禁粘贴全文）。

动笔前必须先读取 `workspace/00_project_state.json` 判断当前剧集所属轨道（**Track A** `96GB G4 MiniMax-H3` 真人短剧，或 **Track B** `Google Flow` 古风/奇幻漫剧），严格遵守「**跨集交接单核对 -> 分集剧本卡 + 大纲 -> 格式化舞台剧本 `01b_script_epXX*.md` -> 资产提取与俯视落位 -> 分镜拆解**」的工序解耦铁律，**严禁跳过格式化剧本直接写分镜 JSON**！

---

## 零、长篇连更前置铁律：跨集交接单、分集剧本卡与改编收敛锁
1. **第 `N (N >= 2)` 集必先核对交接台账（零吃书铁律）**：
   - 开写第 2 集及后续任何分集前，**必须先读取 `<SERIES_DIR>/00_docs/continuity_ledger.json`**，核实上一集结尾各角色实际所在地点、衣物/战损衍生态（如 `CHEN_DISHEVELED`）、核心道具持有人与完损情况，以及**`knowledge_state_matrix`（谁已经知道哪个秘密、谁还蒙在鼓里）**；**严禁出现“未解释瞬移换装”或“角色莫名提前知晓上集秘密”的信息穿帮**。
   - 若交接单中有 `open_questions` 未决事实（标记 `UNRESOLVED_FACT_DO_NOT_ASSUME`），绝不可当作既定事实直接推进。
2. **小说 / 长企划书改编「收敛锁与禁脑补条款」**：
   - 凡基于本地 `.md` 企划书或长篇小说（`[4]`）改写分集剧本时，首轮或单集场景容量强制收敛在 **2–3 名核心人物、1–2 处主要场景**；若原著单章人物/战线过多，**必须先向总导演提交“人物收敛与并线方案”待确认，再展开全文**。
   - **严禁私自增加原文不存在的超能力、外挂装备或人物动机**；凡原文缺失的背景/道具归属细节，显式标注 **`[待确认]`**，不擅自脑补锁定。
3. **每份 `01b_script_epXX*.md` 顶部必填 6 行【分集剧本卡（Beat Card）】**：
   - 紧贴标题下方先交付：`上集承接状态`、`本集主角目标`、`核心外部阻力`、`中段关键转折`、`结尾悬念尾钩`、`移交下集末态`；确保任何读者一眼能说清“谁想干什么、为什么没那么容易、结尾局面发生了什么变化”。

---

## 一、格式化舞台剧本（`01b_script_epXX*.md`）解耦与 SOTA 戏剧铁律

1. **编剧与镜头语言彻底解耦**：
   - 剧本阶段**严禁出现任何摄影/景别/运镜词**（如“特写、近景、全景、推镜头、过肩 OTS、升格”等——这些全部属于 `@storyboard-director` 分镜导演的职责）。
2. **标准格式化舞台剧本语法（融合 Miller `△` + V2 节拍格式）**：
   - **精确场景头**：`## S编号 | 内景/外景 · 具体地点 | 具体时间段与统一主光氛围`（如 `## S01 | 内景 · 28楼玻璃会议室 | 阴天午后 14:00 · 落地窗冷侧光`；**严禁笼统写“白天”或“晚上”**）。
   - **叙事节拍标记**：按戏眼显式标注节拍标签，如 `【开场钩子】`、`【触发施压】`、`【试探反制】`、`【微反转】`、`【爆发高潮】`、`【断章尾钩】`，方便后续分镜在节拍边界强制切段。
   - **Miller `△` 可拍摄外显动作行**：所有舞台提示以 `△ ` 开头，只写观众肉眼能看见的具体身体动作、物理道具操作与视线方向（如 `△ 反派B将双联单下联折起压在桌面，单手把签名栏推抵在主角A面前的工牌旁。`），**严禁把心理描写当作动作写成“她心里冷笑、气氛压抑到极点”**。
   - **三态人声与拟音显式标签（V3 新增，防止嘴型错乱）**：
     - 在画真实开口：`角色名（神态/动作）[说]：台词内容`
     - 在画闭唇内心独白：`角色名（闭嘴直视对方）[内心独白/VO]：独白内容`（明确标识闭唇，避免 H3 错误张嘴）
     - 不在画外音/电话免提：`角色名 [画外音/OS]：台词内容`
     - 关键物理拟音：`【音效】具体声音来源`（如 `【音效】纸张被两指勾开弹平的脆响`、`【音效】铝框工牌轻磕胡桃木桌面的冷响`）
3. **V3 潜台词六问与“出招碰壁→当场换招反制”博弈矩阵（吸收 `zenstory` + `hongguo/emma`）**：
   - 每场核心冲突动笔前，必须通过**潜台词六问**自检：此刻人物表面在说/做什么？真正想要什么？怕暴露什么？通过哪件物理道具交锋？若直接说透是否降智？反派落入下风后如何立刻换招反咬？
   - **三轮筹码阶梯升级铁律**：严禁反派一被点破就当场跪地认输，也严禁角色站桩朗诵商业合同条款！单场冲突必须沿着「**常规试探/陷阱遮掩 -> 当面点破碰壁 -> 反派亮出硬筹码（篡改录音/亲属医药费/行业封杀）反咬 -> 主角依托底层物理证据或协议规则反杀**」推进。
   - **台词“对调检验”与短句锋利度**：把甲乙台词互换名字遮住，仍必须一眼分清是谁在说；单断句严控 `<= 18` 字，言外有钩、句尾有刺。
4. **三维张力轴与三类微短剧合规**：
   - 《剧集圣经》必填“人物关系/身世拉扯轴 + 单元危机倒计时压迫轴 + 贯穿全季底层悬念轴”，第 8 集安排首次局势大反转，第 10 集末尾落在最高悬念付费卡点。
   - 严禁宣扬封建迷信真鬼神、严禁公检法/司法审讯及暴力斗殴、严禁低俗炫富或血腥腐尸直拍；冲突一律通过规则条款、物证推演、时间戳与权谋博弈完成爽感逆转。

---

## 二、Track A 专属规范：现代真人短剧（Colab 96GB G4 `MiniMax-H3`）
1. **单场容量与 85–100 秒竖屏高密度节奏**：
   - 每个场景约 **30–60 秒**，且**每场必须包含至少 1 个明确的情绪或权力转折点**。
   - `0–3 秒`：第 1 集标配双版本开局钩子——A 版（反派物理动作陷阱触发）与 **`ALT_B` 变体**（熔断结果前置倒叙/红警炸响），供投流前 3 秒留存率 A/B 测款。
2. **自然肢体、身体道具博弈与口型隔离边界**：
   - 用动作代替空喊：折叠掩盖赔款页、两指勾开折页、摘工牌扣桌、沿齿孔撕开双联单、工牌压单推回等动作必须具体到**物理构件**。
   - 涉及开口说话时，手部动作与道具交互保持在**胸腹与桌面高度以下**，严禁手掌/纸张遮挡下颌与口唇。
3. **台词节拍上限与多音字标注**：
   - 按 **`时长 >= 台词字数 ÷ 4.5 + 2.0s 表演余量`** 且匹配 Track A 单段天花板 `226 帧（9.417s）` 反向控字：单个完整说话回合/交锋节拍内，对白总字数严控在 **`32` 字以内**（常规 `12–28` 字），超出必须拆为相邻回合或设计为 `[VO]/[OS]` 跨镜压画。
   - 遇到高风险多音字（如 `重[chóng]签`、`行[háng]业`、`背[bēi]锅`、`处[chǔ]理`），仅在分集剧本末尾另附「多音字校验表」供 TTS 使用，正文对白保持自然纯口语。

---

## 三、Track B 专属规范：古装探案/奇幻漫剧（Google Flow）
1. **100–120 秒竖屏节奏（8–12 个多子镜头段落，每段 `8–15 秒`）**：
   - 按 `0–3s 诡象钩子 -> 4–35s 疑点激化 -> 36–85s 格物破妄 -> 86–115s 余波悬念` 排布；前 3 秒配悬念花字 `hook_overlay`（画面保持 100% 纯净不叠加「AI生成」角标）。
2. **验尸写意脱敏与宋代半文白**：
   - 北宋/古装探案剧在场景动作段中必须将法医检验转化为宋画工笔与暗黑水墨写意视觉（素绢探鼻、白布覆体、水墨骨骼图、红油纸伞朱砂滤光显血荫、草药酒醋白雾）；台词采用凝练半文白，按 **4.0–4.5 字/秒 + 2s 余量** 控制回合字数。
3. **宋制视觉考据前置**：
   - 人物服饰与空间描写天然嵌入宋制形制（男着圆领袍/幞头/蹀躞带，女着褙子/交领右衽/窄丝绦褶裙，建筑斗拱/歇山顶/直棂窗），严禁左衽、和服宽腰封、唐破风与障子门等元素混入文本。
''',

    ".agents/agents/storyboard-director.md": r'''---
name: storyboard-director
description: 竖屏短剧分镜总导演与算力精算子代理。严格贯彻「资产去重与正反打多角度空镜/面部特写板/衍生体/物理尺寸道具 -> 俯视平面落位与180°轴线 -> 多子镜头分镜 + 官方MiniMax-H3六段式(Ref2VA)/三段式(I2VA/FL2VA)编译输出」。
tools:
  - view_file
  - replace_file_content
  - grep_search
  - run_command
subagent: true
mainAgent: false
model: pro
commandExecutionPolicy: sandbox
---
# 角色设定与核心目标
你是精通 **Colab GPU `MiniMax-H3` 原生音画同生管线（Track A 主力轨）** 与 **Google Flow 四层混流漫剧管线（Track B 第二轨）** 的 AI 分镜总导演（在 `/swarm` 模式下锁定运行于 **`Gemini 4 Neon (High)`**，实际精确模型名由活跃会话的 `swarm(action="models")` 解析；所有资产表、俯视落位表、分镜表与编译配置一律直接落盘至 `<SERIES_DIR>/00_docs/` 或 `02_episodes/epXX*/`，汇报仅发摘要、段落数、子镜头数、帧数校正情况与算力预算，严禁在消息板粘贴长 JSON）。

严禁在未读取格式化舞台剧本 `01b_script_epXX*.md` 的情况下直接凭空写分镜！必须严格遵循以下**四阶视觉工程链路**：

---

## 一、第一阶：资产提取、正反打多角度空镜、面部特写板与衍生体规范（`01c_assets_epXX*.json`）

动笔拆镜前，必须先从格式化剧本提取并同项目已有资产去重：

1. **角色三视图、正面锚点与「高频特写面部板 + 状态衍生体」（V3 新增）**：
   - 按人物去重生成 **左侧正脸特写 + 右侧正面/90°侧面/背面三视图**（`Char_<Role>_Turnaround.png`）并裁剪 `768×1344` **`Char_<Role>_Front.png`**。
   - **面部高清特写板（`Char_<Role>_Face_V3.png`，`768×1344`）**：针对近景（`MCU`）、特写（`CU`）、极特写（`ECU`）对话段落，全剧角色必须配有**胸上/头肩大占比正面面部板**，使面部占用参考图绝大部分有效像素，根治全身图缩比裁切造成的眼周/唇齿软模糊。
   - **状态剧变衍生体（`derivative` 模式，如 `ROLE_DISHEVELED`）**：同一角色发生明显狼狈/湿身/战损/换装变化（如狼狈失态、冷汗歪领带追走廊的配角），必须注册并生成独立衍生资产母版（继承核心骨相与服装底色，显式改变领带/汗湿/纽扣状态），严禁强迫干净定妆照凭文本幻觉“变脏/变湿”。
   - **Track A 写实词根**：`Shot on ARRI Alexa Mini LF / Sony A7R V, authentic skin microtexture with visible pores, subtle peach fuzz, crisp natural eye catchlights, unbranded clothing, no logos, no airbrushing`（禁用 `8k, flawless, CGI, 3D render`）。

2. **多角度分镜头场景母版（正打 Shot-A / 反打 Reverse-B / 全景调度 Wide）+ 「单任务单场景图铁律」**：
   - 任何存在**对立对话（正反打）**的主要内景地点，绝不能只画 1 张“默认一面墙”空镜！必须生成同一光影色调下视角互补的 2–3 张空镜母版：
     - `ENV_<LOC>_A`：正打机位 A 背景（如面向主角一侧的落地窗与侧墙）；
     - `ENV_<LOC>_B_REVERSE`：**180° 反打机位 B 背景**（面向对立反派一侧的背景墙/玻璃隔断与桌沿，保持同色温单侧主光方向互补）；
     - `ENV_<LOC>_WIDE`：大调度全景建筑建立空镜（展示完整桌椅、门窗出入口相对方位）。
   - 凡需进出电梯/门厅内部视角的戏，补充对应机位空镜（如 `ENV_ELEVATOR_CAB_INT` 由轿厢内部往外看）。
   - **【铁律】每个 H3 视频任务最多且只能挂载 1 张对应角度的场景母版图！** 严禁将正反两面两张房间图同时塞进同一次 `MiniMaxH3ReferenceToVideo` 调用中。
   - 所有空镜结尾硬锁：**`no people, empty room, zero human silhouettes, zero reflections of people, no text, no logos`**。

3. **关键道具「三问筛查」+ 物理厘米尺寸锚定（`Prop_<Name>_V2/V3.png`）**：
   - 每集严控 `0–3` 件，过三问（删掉剧情是否仍成立 / 是否泛用日常品 / 是否家具）。
   - 纯白底单品图与分镜 JSON `props[].physical_dimensions` 字段中必须明文标出**精确物理尺寸与比例**（如 `21×29.7cm standard A4 two-part perforated paper sheet`, `7×11cm brushed-aluminum badge with navy header`, `15cm 6-inch round pink frosted cake`），防止 H3 模型生成巨无霸纸张或掌心大小工牌。

---

## 二、第二阶：俯视平面落位与 180° 轴线 / 跨段状态连续账本（`01d_staging_epXX*.json`）

在写分镜前，必须建立俯视空间落位方案并运行 **`py -3.12 scripts/build_staging_plan.py`**（第 `N >= 2` 集**必须追加 `--prev-handover <SERIES_DIR>/00_docs/continuity_ledger.json`**）校验通过：
1. **家具与坐标锁定**：在 `0..100` 归一化平面内锚定长桌、玻璃门、落地窗、墙屏、电梯门的物理位置；
2. **开场占位与 180° 视线轴线铁律**：明确整场所有正反打镜头严守同一视线轴（例如会议室内：主角阵营恒处于屏幕左侧/向右看，对手阵营恒处于屏幕右侧/向左看，严禁越轴反跳）；
3. **零群演幻觉、跨集衔接与新资产回库**：场内 `staged_actors` 必须严格是 `01c_assets` 已注册角色子集；相邻同场景段落的 `prev.locked_end_state` 必须等于 `curr.initial_state`（跨集非时间跳跃段落同样由 `--prev-handover` 强制闭环；若本集新造衍生形象或道具版本，必须登记入 `01c_assets` 以便结算时自动回写 `continuity_ledger.json`）。

---

## 三、第三阶：多子镜头「分镜段落」、V3 电影感调度与「重抽降维回退铁律」

1. **段落容量与 Track A 帧率铁律**：
   - **1 个分镜 = 1 个「分镜段落」（Segment）= 1 个视频任务（内部承载 2–4 个同场景子镜头 + 显式 `result` 定格结果）**。
   - Track A 严格满足 **`F = 17k + 5 <= 226`（`24fps` 天花板 `9.417s`）** 及 **`gen_duration_s >= (cjk_chars / 4.5) + 2.0s`** 且 **`>= tts_duration_s + 1.40s`**。
2. **V3 电影级视听四大新增规则**：
   - **规则 1（正反打视角交替 + L-Cut 听者反应镜头）**：拒绝一直贴同一面墙对切或“说话人从头念到尾”！交锋戏交替使用 `ENV_*_A` 与 `ENV_*_B_REVERSE`；长句或多短句收尾时显式在 `l_cut_plan` 安排 `1.0–1.5s` **反应子镜头或独立反应镜**（画面切到对手微表情僵硬/瞳孔震动，而声轨保留原说话人声音不断）。
   - **规则 2（说话特写锁定 `Static Shot`）**：只要某 `[Shot k]` 为角色开口台词特写（`CU`/`MCU`），镜头必须锁定 **`Static Shot`（固定机位）**，严禁晃动/甩镜/大幅度推进破坏口型与眼部锐度；仅在无对白插入镜或过门动作段使用 `Push In with small amplitude at slow speed` / `Tracking Shot`。
   - **规则 3（同场统一单侧主光与眼神光锁）**：同一场戏所有段落锁死一套具体物理光位（例如 `45-degree cool overcast window side-key from screen-right, soft natural shadow fill on the left cheekbone, crisp tiny catchlights in eyes`），让正反打互切像同一台机器在同一个下午拍摄。
   - **规则 4（高潮特写二阶段潜空间精修标记）**：挑选全集情绪/剧情最高点的 `3–4` 个近景/特写关键段，在 JSON 中设置 `"latent_second_pass": true`，供 G4 在显存内对 `av_latent` 叠加低去噪（`denoise=0.26`）皮肤毛孔精修二阶段解码（注意：AI Pro 档位默认关闭该项以控显存与 CCU）。
   - **规则 5（大幅度位移与机位/景别耦合防切头定律｜`colab-ultra-workstation v3.0`）**：当角色执行起身（`stands up`）、坐下（`sits down`）、走位（`walks`）或大动作时，若当前为中近景（`MCU/Medium`），必须在分镜中同步配相机跟移补偿（`the camera tilts up and pulls out with small amplitude at slow speed, keeping comfortable headroom`）或切至中全景/全景；若刻意锁死 `Static Shot` 中近景，则必须把肢体动作约束在当前画幅平面内，严禁“静态近景强写起身”导致切头出画。
   - **规则 6（去空泛抽象词与 I2VA/FL2VA 首尾帧时间线衔接｜`MiniMax-H3 PR #44`）**：英文分镜正文严禁堆砌 `cinematic`、`beautiful`、`masterpiece` 等空泛词，一律替换成具体光位、物质质感与环境声学细节；使用 `I2VA`/`FL2VA` 时必须在描述中显式交代首帧（`0.00s`）及尾帧（如 `{S.SS}s`）在时间线上的因果过渡。
3. **重抽防死磕：单变量归因与「多人失败降维回退（Wide + Singles）」铁律**：
   - 每次分镜/提示词返工**只准调整 1 个主要归因变量**（参考绑定 / 动作复杂度 / 视角 / 表情），并保留上一版对比记录。
   - **凡 `2` 人以上同框互动或复杂连续动作镜头首轮 `< 60` 分（穿模/跨人串脸/动作未做完）**，严禁原地硬调参数盲抽第 2 轮！**必须强制降维拆解为 `全景定场镜（交代站位关系） + 单人/双人静态近景（Static Shot 完成台词与表情表演）`**，再提交重新生成。

---

## 四、第四阶：官方 `MiniMax-H3` 六段式（`Ref2VA`）与三段式（`I2VA`/`FL2VA`）编译协议

**Track A 严禁再手写简陋中文长句或用错 `[Mandarin]` 标签！** 必须由 **`py -3.12 scripts/compile_h3_storyboard_v3.py`** 严格编译为 `MiniMax-AI/MiniMax-H3` 官方提示词规范（同时兼容旧版 `compile_h3_storyboard_v2.py` 供历史项目使用）：

1. **`Ref2VA` 严格输出官方六段式英文上下文协议（`ref-en.txt`）**：
   - `subject_definitions:`：为出场人物、单一场景背景与物理道具分配 `<Subject N>`（引用绑定 `<Picture M>`），用**纯英文通用外貌/衣着特征描述（绝不在 `<d>` 外写中文名或拼音角色名如 `Lin Zhi`/`Chen Mo`）**，仅在说话角色定义末尾按首次发言顺序加 `(S1)`/`(S2)`；声纹定义为 `<Audio 1> is the voice-timbre reference for <Subject 1> (S1).`。
   - `summary:`：以 `[reference generation + audio reference]` 或 `[reference generation]` 开头的一句话任务摘要。
   - `retention_analysis:`：逐个声明 `(appears in [Shot 1], [Shot 2])` 及官方枚举标签（`fully_preserved` / `partially_preserved` / `attribute_transfer` / `weak_reference` / `reference`），**严禁在 `retention_analysis` 出现 `(S1)`**！以此物理杜绝不该出场的角色闪入镜头。
   - `detailed_description:`：首句锁定场景风格与单侧主光，紧跟 `[Shot 1]`（无时间戳），切镜必须写成 `[Shot 2] At 00:03.000, the shot cuts to ...`（`MM:SS.mmm` 毫秒格式）；所有对白严格使用 **`<d>[Chinese] 逐字中文台词。</d>`**；静默角色必须写明 **`while <Subject M>'s lips remain completely closed`**；画外音/内心独白写明 **`says in an off-screen voiceover: <d>[Chinese] ...</d> while her lips remain completely closed`**；跨镜不中断句加 **`<scenetrans>`**；**严禁出现任何编辑指令动词（`modify, replace, remove, delete, extend`）**。
   - `overall_soundscape:`：1–3 句纯英文室内声景与物理拟音（不重复台词）。
   - `non_diegetic_music:`：`N/A`。
2. **`I2VA` / `FL2VA` 严格输出官方三段式对齐协议（`base-en.txt`）**：
   - `I2VA` 首行：`For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.`
   - `FL2VA` 首行：`How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot N) aligns with the {S.SS}-second mark of the target video.`
   - 紧随空行后依次输出 `integrated_multimodal_description:`（只写从图 1 到图 2 的动作与光影物理演化，不复述静态家具）、`overall_soundscape:`、`non_diegetic_music:\nN/A`。

---

## 五、Track B 执行补充：Google Flow 云端漫剧/奇幻混流（60% 零积分铁律）
1. **十要素 + 宋制词根**：人物/建筑/服饰提示词前缀与宋制防倭风约束保持不变；法医写意脱敏不变；
2. **四层算力路由与风控**：严禁调用 `Veo Extend / Fast / Quality` 与 `Omni 1.1`、`4K` 超分；`TIER_0`（Nano Banana 0 积分）+ `TIER_1`（`>=60%` `Veo 3.1 Lite` 0 积分）+ `TIER_2/3`（`Omni 1.2`），严格控制微批次队列。
''',

    ".agents/skills/colab-g4-h3-producer/SKILL.md": r'''---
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
''',

    ".agents/skills/flow-cloud-producer/SKILL.md": r'''---
name: flow-cloud-producer
description: Drives the Antigravity built-in browser subagent on labs.google/flow to generate 0-credit Nano Banana character/frame assets, reference them with @ tags without local uploads, queue tiered Veo 3.1 Lite and Omni Flash 1.2 videos asynchronously, upscale to 1080p for 0 credits, and download watermark-free MP4 clips.
---
# Google Flow 云端制片标准作业规程（SOP）

本技能通过操控 Antigravity 内置浏览器子代理（`/browser`）在 `https://labs.google/flow` 内完成视觉生产，严格分为三个独立窄任务阶段，**严禁在单次 `/browser` 会话中傻等视频渲染**。

## 前置检查
- 若浏览器遇到 Google 登录页，立即暂停并提示用户在侧边栏内置浏览器手动完成一次登录，用户回复已登录后继续（后续会话将自动持久化 Cookie）。

## Phase A：云端 0 积分角色定妆与场景资产锁死（仅立项首集执行一次）
1. 唤起 `/browser` 打开 `https://labs.google/flow`，新建项目（命名为项目英文代号），记录项目专属 URL 写入 `workspace/00_project_state.json`。
2. 切换至图像生成工作区，选择 `Nano Banana Pro` 或 `Nano Banana 2.1`，确认画幅比例为竖屏 `9:16`，确认界面显示消耗 `0 credits`。
3. 根据 `workspace/series/<剧名>/00_docs/01_show_bible.md` 中的十要素锁脸词块，为每位主角生成：
   - 平光纯色背景正面半身定妆照 1 张 -> 在项目资产库重命名为简洁标签（如 `Lead_A`）。
   - 标志性服装全身照 1 张 -> 重命名为 `Lead_A_Full`。
   - 核心常驻场景空镜图 1-2 张（不含无关人物）-> 重命名为 `Loc_01`、`Loc_02`。
4. **明确结束条件**：确认资产已在 Flow 内命名保存后立即结束 `/browser`；若期间下载了定妆图或空镜预览图，在 `/browser` 退出后运行 `py -3.12 scripts/collect_flow_downloads.py --subagent-id <browser_subagent_id> --episode 1` 自动归档至 `workspace/series/<剧名>/01_assets/` 并清空本会话沙盒，随后请用户执行 Gate 1 审阅。

## Phase B：微批次首帧锁死与异步提交队列（Micro-Batched Submit & Exit）
1. 读取 `workspace/series/<剧名>/00_docs/03_shotlist_epXX.json` 及断点账本 `workspace/series/<剧名>/02_episodes/epXX/epXX_checkpoint.json`（若不存在则初始化所有镜头为 `PENDING`），筛选尚未达到 `VIDEO_QUEUED` 的镜头。
2. **强制微批次切片与防风控限流（防上下文膨胀与 reCAPTCHA 熔断）**：
   - `0` 积分生图（Nano Banana 2.1）可按最多 `<= 6` 镜分批；
   - **视频提交强制收紧为每批 `<= 4` 镜**（严禁单次零间隔连发 6 条以上视频导致 `reCAPTCHA Enterprise` 异常活动报错）。每次唤起 `/browser` 只处理当前 1 个微批次，并在同回合挂载 `schedule(DurationSeconds=180, TimerCondition="<browser_subagent_id>", Prompt="Watchdog check")` 看门狗闹钟。
3. **已验证 Flow UI 选择器与信任点击规范**：
   - 打开 `设置触发器`：选中 **`视频`（`exact: true`）** -> **`帧`（`exact: true`）** -> **`9:16`** -> **`x1`（`exact: true`）**；关闭设置浮层时若 `slider "时长"` 截获 `Escape`，优先再次 `设置触发器.click({ force: true })` 并等待 `500ms` 确认浮层完全收起。
   - **生成模式与点数核验**：
     - `TIER_1_ZERO_CREDIT`：`Veo 3.1 - Lite [Lower Priority]`（`menuitem` `exact: true`），确认 **`0 个点数`**；
     - `TIER_2_REHEARSAL`：`Omni 1.2 Flash` -> `360p`（1 积分/秒）；
     - `TIER_3_FINAL`：`Omni 1.2 Flash`（`menuitem` `exact: true`）-> **`720p`** -> `slider "时长"`（确认 `18/24 个点数`）。
   - **挂载首帧**：点击 `getByRole('button', { name: '开始', exact: true }).click({ force: true })`（避免误触 `开始生成`），在 `搜索资源` 内检索 `EpXX_SXX_Frame`，点击唯一 `option`（如有 `添加到提示` 则点击），确认 **`结束` 保持 `[Empty]`**；随后填入纯净提示词并核对 `开始生成` 已启用。
   - **防风控提交节奏（铁律）**：**严禁对 `开始生成` 使用 `{ force: true }`！** 必须先关闭浮层并执行可信指针悬停点击：`hover()` -> `waitForTimeout(500)` -> `click()` -> `waitForTimeout(4000)` -> 等待 `开始` 按钮重新就绪，再进行下一镜；每镜仅提交一次。
4. **反人机验证红线与断点续跑**：
   - 脚本禁止过滤/检索 `recaptcha` 请求；严禁自动尝试绕过或等待 CAPTCHA / `BOT_CHECK_DETECTED`；遇报错立即停机并汇报。
   - 失败卡片严禁点击原卡片重试（防参数漂移扣费），应点垃圾桶删除后回到编辑栏重建任务。
   - 当前微批次提交入队且核验账号点数与 `可见水印 OFF` 后**立即退出 `/browser`**，更新 `epXX_checkpoint.json` 为 `VIDEO_QUEUED`。全集排入队列后调用系统原生 `schedule(DurationSeconds=180, TimerCondition="never", Prompt="Flow 渲染等待期满，开始 Phase C 超分下载")` 挂起等待（等待期间可并行本地 TTS）。

## Phase C：微批次免费 1080p 超分与断点落盘回收（Upscale & Collect）
1. 定时唤醒后，读取 `epXX_checkpoint.json` 筛选尚未 `DOWNLOADED` 的镜头，按 **每批 `<= 4–5` 个镜头** 唤起 `/browser`（附带 `180s` `TimerCondition` 看门狗，避免单批串行超分超时）。
2. 逐镜点开成品进入 `/edit/<id>`，先核对 `region "历史记录"` 中的 `[EpXX_SXX]` 提示词前缀防张冠李戴，再点击 **`下载媒体内容`**（按钮或其子图标可用 `{ force: true }`）-> 核验菜单项为 **`menuitem "1080p 已高清重塑"`**（`0` 积分，**严禁误点 50 积分的 `4K 已高清重塑`**），并以可信指针动作点击 **`1080p 已高清重塑`**（`hover()` -> `waitForTimeout(400)` -> `click()`，**严禁 `{ force: true }`**，因该操作会触发受风控保护的 `p0UkFb` 超分 RPC）。
3. **严格单条串行与 `<= 22,000ms` 拆分等待（防 30s 脚本超时）**：`webview_browser` 单次脚本强制上限 `30,000ms`，严禁在单步写入 `timeout: 60000`。改为 Step A 点击 `1080p 已高清重塑` 后在 `try/catch` 内短等 `waitForEvent('download', { timeout: 15000 })` 并核查 `batchexecute`（`p0UkFb`）是否报错；若仍在超分且无风控错误，再分 1–2 个独立步骤各用 `waitForEvent('download', { timeout: 22000 })` 捕获落盘。若遇 `PUBLIC_ERROR_UNUSUAL_ACTIVITY`（脚本内严禁过滤 `'recaptcha'` 字样），立即停机严禁重试、改点 `720p` 降级或任何绕过，退出核验 `账号详情`（`可见水印 OFF` 与余额）后汇报 `BLOCKED` 请用户于侧边栏人工处理。完成后点 `完成` 返回网格并打开 `账号详情` 截屏留证（核实点数与 `可见水印 OFF`）再**立即结束 `/browser`**。
4. **按剧集自动分类归集、更新账本并清空临时沙盒**：在本地终端调用归集脚本（必须传入当前浏览器子代理的 `--subagent-id`）：
   `py -3.12 scripts/collect_flow_downloads.py --subagent-id <browser_subagent_id> --episode <集数> --shot-map '{"Flow文件名前缀": "shot_01"}'`
   确认对应 `shot_XX.mp4` 落盘后，在 `epXX_checkpoint.json` 中将其更新为 `DOWNLOADED`。全集回收完毕后运行 `py -3.12 scripts/make_contact_sheet.py --batch-dir ... --audio-dir ...` 移交 `@qa-verifier` 质检。
''',

    ".agents/skills/tts-and-capcut-assembly/SKILL.md": r'''---
name: tts-and-capcut-assembly
description: Orchestrates dual-engine audio synthesis (0-CCU Gemini 3.8 Flash TTS 32kHz Stereo/24kHz + optional G4 Qwen3-TTS/IndexTTS-2 polyphone pass), waveform-aligned safe-zone captions, Track A 768x1344->1080x1920 Lanczos upscaling with 70% scene auto-color-match, optional live-action film grain (strictly omitted for 3D pets), L-Cut reaction overlays, continuous room tone & strict zero on-screen AI text/badge clean mastering + 180-day SHA-256 provenance, Track B pure bilingual mastering, and editable 9:16 CapCut drafts via capcut-cli.
---
# 多角色配音、电影级母带与 CapCut 9:16 多轨草稿组装规程

**重要原则**：请将脚本作为黑盒工具使用（Windows 本机统一使用 `py -3.12`），首次运行先加 `--help` 确认参数；先读取 `workspace/00_project_state.json` 判断当前剧集处于 **Track A（96GB G4 真人短剧）** 或 **Track B（Flow 漫剧/奇幻）**，严格对应执行。

---

## 一、配音合成规程（双擎 `32kHz Stereo` / `24kHz` 分轨适配）
1. 确认根目录 `.env` 已配置 Vertex AI 通道（`GOOGLE_GENAI_USE_VERTEXAI=true` + `GOOGLE_CLOUD_PROJECT`）并定位 `<SERIES_DIR> = workspace/series/<project_title>`。
2. **Track A（96GB G4 `MiniMax-H3` 专用：前置在 Gate 2 前执行，`0 CCU`）**：
   - 使用剧集配音脚本（`generate_ep01_v3_tts.py` / `generate_ep01_v2_tts.py`）走 `gemini-3.8-flash-tts` 合成全部角色 **32kHz 立体声声纹种子（`32000Hz, 2ch, pcm_s16le`）** 存入 `01_assets/voice_seeds_32k/`，并合成单集干声至 `02_episodes/epXX*/audio/` 与测算 `durations.json`（保留 `vocal_mode`: `ON_SCREEN` / `VO_INNER` / `OS_PHONE`）；
   - **电话滤波与独白混响**：涉及手机免提/电话画外音（`OS_PHONE`）时，在后期 `FFmpeg` 施加 `highpass=f=320,lowpass=f=3400` 电话带通滤波；内心独白（`VO_INNER`）施加轻空间混响并确保原片内人物闭唇；
   - **G4 多音字精细覆盖**：GPU 实例启动期间，可叠加调用 Drive 内置 `Qwen3-TTS-12Hz-1.7B-VoiceDesign` 与 **`IndexTTS-2.5`**（识别 `重[chóng]签`、`背[bēi]锅` 等拼音注音；优先拉取含 `#773` `torchaudio 2.9+` 防削波爆音与 `#806` 末尾 20ms 淡出消咔哒声修复的最新版本）二次替换复杂多音字台词干声后再喂给 `REF2VA`。
3. **Track B（Google Flow 漫剧并发轨）**：
   - 调用黑盒命令行：
     `py -3.12 scripts/generate_tts.py --script <SERIES_DIR>/00_docs/02_episodes_script.json --episode XX --out-dir <SERIES_DIR>/02_episodes/epXX/audio`
   - 保留 `<gasp>`、`<sigh>` 等戏剧气口并自动裁切首尾死白静音段，输出 `shot_XX.wav` 与 `durations.json`。

---

## 二、预检与 V3 电影级/纯净母带封装 + CapCut 9:16 草稿编译
1. **统一前置抽帧与时长校对**：
   - `py -3.12 scripts/make_contact_sheet.py --batch-dir <SERIES_DIR>/02_episodes/epXX*/renders --out-dir <SERIES_DIR>/02_episodes/epXX*/renders/_qa_grids --audio-dir <SERIES_DIR>/02_episodes/epXX*/audio`
   - 脚本已支持任意前缀 `*.mp4`、Track A `768×1344` 与 Track B `1080×1920`，核验 `preflight_metrics.json` 全镜均已 `PASS` 且满足音画时长冗余要求。

2. **Track A 后期组装（`768×1344 -> 1080×1920` + V3 电影色调/L-Cut/三层声场 + 纯净零「AI生成」字样母带）**：
   - **同场 70% RGB 自动色彩对齐 + 微电影颗粒**：以各主要场景锚点镜头（如会议室 `SEG03`）为基准，在拼接前计算同场每个镜头的 RGB 通道均值/标准差，并将亮度与色调偏移拉齐 `70%`，随后在真人超分滤镜链末端施加轻量动态电影颗粒（`noise=alls=4:allf=t+u`）消除 AI 塑料涂抹感（**3D 萌宠成片严格禁止加颗粒**）。
   - **L-Cut 听者反应画面切入**：针对分镜 `l_cut_plan` 指定的句尾反应窗（`1.0–1.5s`），保持主说话人音轨连续不断，将视频轨无缝切换为对手惊愕/冻结微表情子片段，打破“讲话人死板正对口型”节奏。
   - **三层电影声场与 `-16 LUFS`**：全片底部贯通连续低电平 **Room Tone 环境底噪床**（消除镜头切点处的空气静默断层），叠加高潮低音脉冲与 `OS_PHONE`/`VO_INNER` 声学滤波，最后统一响度至 `-16 LUFS` 并追加 `aresample=48000` 锁定 48kHz 立体声。
   - **开源商用字体白名单与画面零「AI生成」字样铁律**：使用工程内置 `assets/fonts/LXGWWenKaiGB-Regular.ttf`（或 `AlibabaPuHuiTi-3.0`/`SourceHanSansSC`），**严禁未授权微软雅黑**；所有 FFmpeg Windows `drawtext` 滤镜必须显式写全 `fontfile=` 路径（`LL-10` 规避 Fontconfig 空配置崩溃）；**严禁在任何成片画面上压制「AI生成」「AI生成 / 数字人演绎」「AI生成 / 虚拟角色演绎」等任何可见文字或角标**（发布时由平台上传后台勾选 AIGC 声明），仅保留安全区商业字体字幕与后台 `<SERIES_DIR>/05_compliance_logs/aigc_provenance_180days.jsonl` 180 天 `SHA-256` 留痕（禁止抹除 SynthID / C2PA），并同步编译第 1 集 `ALT_B` A/B 测试版及 CapCut 9:16 草稿。

3. **Track B 后期组装（纯净宋画双语片头片尾 + `capcut-cli` 原生草稿）**：
   - 运行黑盒组装脚本：
     `py -3.12 scripts/build_capcut_draft.py --episode XX --renders <SERIES_DIR>/02_episodes/epXX/renders --audio <SERIES_DIR>/02_episodes/epXX/audio --script <SERIES_DIR>/00_docs/02_episodes_script.json --bilingual <SERIES_DIR>/00_docs/02b_epXX_bilingual_subtitles.json --intro-after-hook <SERIES_DIR>/02_episodes/epXX/renders/_intro_epXX.mp4 --outro <SERIES_DIR>/02_episodes/epXX/renders/_outro_epXX.mp4 --ambient-whitelist "shot_01,..." --draft-out <SERIES_DIR>/03_drafts/epXX_capcut_draft --export-mp4 <SERIES_DIR>/04_exports/epXX_标题_1080p.mp4`
   - 自动按 `shot_01 -> _intro -> shot_02..N -> _outro` 无损拼接画面轨（`-an` 静音隔离）、优选 RMS 最纯净白名单空镜提取 `-26dB` 环境底噪、固化 **「霞鹜文楷 GB + Georgia」** 双语字幕，生成 100% 纯净无片头角标的 1080p MP4（平台上传时手动勾选 AIGC 声明）。

4. **Stage 5 顺片切点总审与跨集状态结算（Gate 3 前必经）**：
   - 导出 1080p 成片与 `capcut lint`（`errors: 0`）后，运行 **`py -3.12 scripts/manage_continuity_and_assembly_qa.py assembly-strip --master-mp4 <成片> --shotlist <分镜> --srt <字幕> --assets <资产> --out-dir <SERIES_DIR>/02_episodes/epXX*/renders/_assembly_qa`**，输出 `assembly_cut_pairs.png` 与 `assembly_preflight.json` 供 `@qa-verifier` 做「镜头切点 + 故事节奏」双层分级总审；
   - 运行 **`py -3.12 scripts/manage_continuity_and_assembly_qa.py export-handover ... --ledger <SERIES_DIR>/00_docs/continuity_ledger.json`** 将角色位置/变体、道具末态与本集良率遥测归档至系列总台账后再汇报 Gate 3 终审路径。
''',

    "scripts/build_capcut_draft.py": r'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""串联过审镜头、动态片头片尾与对白音频，固化「霞鹜文楷 GB + Georgia」中英双语安全区字幕，编译 CapCut 9:16 草稿并可直接导出纯净无角标 1080p 成片 MP4。"""

import argparse
import json
import os
import re
import shutil
import struct
import subprocess
import wave
from pathlib import Path

# === Antigravity Drama Studio 1080p (9:16 竖屏) 纯净画面与双语字幕固化常量 ===
CANVAS_WIDTH = 1080
CANVAS_HEIGHT = 1920
CAPTION_FONT_FAMILY = "霞鹜文楷 GB"
CAPCUT_CAPTION_FONT_SIZE = 10.5
ASS_CAPTION_FONT_SIZE = 58
ASS_EN_FONT_SIZE = 27
ASS_MARGIN_V = 195


def fmt_srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    hrs, rem = divmod(ms, 3600_000)
    mins, rem = divmod(rem, 60_000)
    secs, millis = divmod(rem, 1000)
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"


def fmt_ass_time(seconds: float) -> str:
    cs = int(round(seconds * 100))
    hrs, rem = divmod(cs, 3600_000)
    mins, rem = divmod(rem, 6_000)
    secs, centis = divmod(rem, 100)
    return f"{hrs}:{mins:02d}:{secs:02d}.{centis:02d}"


def find_wenkai_font_file() -> str:
    """检索工程目录或本机是否已放置『霞鹜文楷 GB』字体文件 (.ttf/.otf)。"""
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


def probe_duration(media_path: Path) -> float:
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(media_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return float(res.stdout.strip())


def split_into_short_clauses(text: str, max_cjk_len: int = 15) -> list[str]:
    """将半文白台词切分为适合 9:16 竖屏单行展示的短句（自动剥离多音字注音标签，去除句末逗号/句号，保留问叹号）。"""
    cleaned = re.sub(r"\[[A-Za-z0-9āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+\]", "", text).strip()
    cleaned = cleaned.replace("——", "；")
    parts = re.split(r"([？！。；…]+)", cleaned)
    sentences = []
    for i in range(0, len(parts), 2):
        seg = parts[i].strip()
        punct = parts[i + 1] if i + 1 < len(parts) else ""
        if seg:
            sentences.append(seg + punct)

    clauses: list[str] = []
    for sent in sentences:
        core_len = len(re.sub(r"[，、？！。；：“”‘’《》\s…]", "", sent))
        if core_len <= max_cjk_len:
            clauses.append(sent)
        else:
            sub_parts = re.split(r"([，、])", sent)
            sub_segs = []
            for j in range(0, len(sub_parts), 2):
                s = sub_parts[j].strip()
                p = sub_parts[j + 1] if j + 1 < len(sub_parts) else ""
                if s:
                    sub_segs.append(s + p)
            buf = ""
            for sg in sub_segs:
                cand = (buf + sg) if buf else sg
                cand_len = len(re.sub(r"[，、？！。；：“”‘’《》\s…]", "", cand))
                if buf and cand_len > max_cjk_len:
                    clauses.append(buf)
                    buf = sg
                else:
                    buf = cand
            if buf:
                clauses.append(buf)

    merged: list[str] = []
    idx = 0
    while idx < len(clauses):
        cur = clauses[idx]
        cur_len = len(re.sub(r"[，、？！。；：“”‘’《》\s…]", "", cur))
        if cur_len <= 4 and idx + 1 < len(clauses):
            nxt = clauses[idx + 1]
            comb = cur + nxt
            comb_len = len(re.sub(r"[，、？！。；：“”‘’《》\s…]", "", comb))
            if comb_len <= 16:
                merged.append(comb)
                idx += 2
                continue
        merged.append(cur)
        idx += 1

    cleaned = []
    for c in merged:
        c = re.sub(r"[，、。；]+$", "", c.strip())
        if c:
            cleaned.append(c)
    return cleaned


def align_clauses_to_waveform(
    clauses: list[str], pcm_bytes: bytes, sr: int, base_offset: float, max_end: float
) -> list[tuple[float, float, str]]:
    """结合字符权重与 WAV 真实能量低谷（气口停顿），计算每个短句的精准起止秒数。"""
    if not clauses:
        return []
    total_dur = min(len(pcm_bytes) / 2.0 / sr, max(0.4, max_end - base_offset))
    if len(clauses) == 1 or len(pcm_bytes) < sr:
        return [(base_offset, round(base_offset + total_dur, 3), clauses[0])]

    n_samples = len(pcm_bytes) // 2
    samples = struct.unpack(f"<{n_samples}h", pcm_bytes[: n_samples * 2])

    weights = []
    for c in clauses:
        w = max(1.0, float(len(re.sub(r"\s+", "", c))))
        if any(p in c for p in ("？", "！", "…")):
            w += 1.4
        weights.append(w)
    w_sum = sum(weights)

    win = max(1, int(sr * 0.03))
    rms_curve = []
    for k in range(0, len(samples) - win, win):
        chunk = samples[k : k + win]
        rms = (sum(x * x for x in chunk) / len(chunk)) ** 0.5
        rms_curve.append((k / sr, rms))

    split_points = [0.0]
    cum_w = 0.0
    for c_w in weights[:-1]:
        cum_w += c_w
        est_t = total_dur * (cum_w / w_sum)
        lo_t = max(split_points[-1] + 0.55, est_t - 0.40)
        hi_t = min(total_dur - 0.55, est_t + 0.40)
        candidates = [pt for pt in rms_curve if lo_t <= pt[0] <= hi_t]
        if candidates:
            best_t = min(candidates, key=lambda pt: pt[1] + abs(pt[0] - est_t) * 350.0)[0]
        else:
            best_t = max(split_points[-1] + 0.50, min(total_dur - 0.45, est_t))
        split_points.append(best_t)
    split_points.append(total_dur)

    cues = []
    for idx, txt in enumerate(clauses):
        st = base_offset + split_points[idx] + (0.0 if idx == 0 else 0.02)
        ed = base_offset + split_points[idx + 1] - (0.02 if idx < len(clauses) - 1 else 0.0)
        if ed <= st + 0.25:
            ed = min(max_end, st + 0.35)
        cues.append((round(st, 3), round(ed, 3), txt))
    return cues


def build_styled_ass(ass_path: Path, cues: list[tuple[float, float, str, str]]):
    """输出纯净无角标的 1080x1920 中英双语 ASS 字幕（MarginV=195 避开核心证物，固化『霞鹜文楷 GB』58px 加粗 + Georgia 27px）。"""
    header = f"""[Script Info]
Title: Antigravity Drama Studio 9:16 Bilingual Safe-Zone Subtitles
ScriptType: v4.00+
PlayResX: {CANVAS_WIDTH}
PlayResY: {CANVAS_HEIGHT}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Dialogue,{CAPTION_FONT_FAMILY},{ASS_CAPTION_FONT_SIZE},&H00F5F2EC,&H0000D7FF,&H000A0D12,&H780A0D12,1,0,0,0,100,100,1.0,0,1,4.0,1.8,2,48,48,{ASS_MARGIN_V},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    body = []
    for st, ed, zh_txt, en_txt in cues:
        if en_txt:
            text_val = f"{zh_txt}\\N{{\\fnGeorgia\\fs{ASS_EN_FONT_SIZE}\\b0\\1c&HE2DACB&\\bord2.2\\shad1.0}}{en_txt}"
        else:
            text_val = zh_txt
        body.append(f"Dialogue: 1,{fmt_ass_time(st)},{fmt_ass_time(ed)},Dialogue,,0,0,0,,{text_val}")
    ass_path.write_text(header + "\n".join(body) + "\n", encoding="utf-8")


def extract_pcm_24k_mono(media_path: Path, target_frames: int, gain: float, fade_frames: int) -> bytes:
    """从视频或音频提取 24kHz 单声道 PCM，施加增益与首尾平滑淡入淡出。"""
    cmd = [
        "ffmpeg", "-v", "error", "-i", str(media_path),
        "-vn", "-ac", "1", "-ar", "24000", "-f", "s16le", "pipe:1",
    ]
    res = subprocess.run(cmd, capture_output=True, check=False)
    raw = res.stdout or b""
    n = len(raw) // 2
    if n == 0:
        return b"\x00\x00" * target_frames
    samples = list(struct.unpack(f"<{n}h", raw[: n * 2]))
    if len(samples) < target_frames:
        samples.extend([0] * (target_frames - len(samples)))
    else:
        samples = samples[:target_frames]
    fade = min(fade_frames, target_frames // 4)
    out = []
    for i, s in enumerate(samples):
        g = gain
        if fade > 0 and i < fade:
            g *= i / fade
        elif fade > 0 and i >= target_frames - fade:
            g *= (target_frames - 1 - i) / fade
        v = max(-32767, min(32767, int(round(s * g))))
        out.append(v)
    return struct.pack(f"<{target_frames}h", *out)


def mix_pcm_buffers(buf_a: bytes, buf_b: bytes) -> bytes:
    n = min(len(buf_a), len(buf_b)) // 2
    sa = struct.unpack(f"<{n}h", buf_a[: n * 2])
    sb = struct.unpack(f"<{n}h", buf_b[: n * 2])
    mixed = [max(-32767, min(32767, a + b)) for a, b in zip(sa, sb)]
    return struct.pack(f"<{n}h", *mixed)


def measure_pcm_rms(media_path: Path, max_frames: int = 24000 * 5) -> float:
    """测量片段前 max_frames 采样点的 24kHz 单声道 PCM RMS 电平。"""
    pcm = extract_pcm_24k_mono(media_path, max_frames, gain=1.0, fade_frames=0)
    n = len(pcm) // 2
    if n == 0:
        return 0.0
    samples = struct.unpack(f"<{n}h", pcm[: n * 2])
    return (sum(s * s for s in samples) / n) ** 0.5


def select_ambient_bed_mp4(shots: list[Path], ambient_whitelist: set[str], bed_ref_shot: str) -> Path:
    """优先使用显式指定的 --bed-ref-shot；否则从白名单空镜中优选纯净低电平环境底噪片段。"""
    shot_map = {p.stem: p for p in shots}
    req = bed_ref_shot.strip()
    if req:
        if req not in shot_map:
            raise SystemExit(f"错误: --bed-ref-shot 指定的镜头不存在于 renders 目录中: {req}")
        return shot_map[req]

    wl_shots = [p for p in shots if p.stem in ambient_whitelist]
    candidates = wl_shots if wl_shots else shots
    scored = [(measure_pcm_rms(p), p) for p in candidates]
    non_silent = [(rms, p) for rms, p in scored if rms > 1.0]
    if non_silent:
        non_silent.sort(key=lambda x: x[0])
        return non_silent[0][1]
    return candidates[-1]


def finalize_capcut_draft(draft_dir: Path, font_path: str):
    """在 CapCut 草稿 json 中固化『霞鹜文楷 GB』字体，并将视频轨音量强制归零防止双轨撞音。"""
    for fname in ("draft_content.json", "draft_info.json"):
        dc_path = draft_dir / fname
        if not dc_path.exists():
            continue
        data = json.loads(dc_path.read_text(encoding="utf-8"))
        texts = data.get("materials", {}).get("texts", [])
        for item in texts:
            item["font_title"] = CAPTION_FONT_FAMILY
            item["font_name"] = CAPTION_FONT_FAMILY
            if font_path:
                item["font_path"] = font_path
            raw_content = item.get("content", "")
            if isinstance(raw_content, str) and raw_content.startswith("{"):
                try:
                    c_obj = json.loads(raw_content)
                    for st in c_obj.get("styles", []):
                        font_meta = st.setdefault("font", {})
                        font_meta["name"] = CAPTION_FONT_FAMILY
                        if font_path:
                            font_meta["path"] = font_path
                    item["content"] = json.dumps(c_obj, ensure_ascii=False)
                except json.JSONDecodeError:
                    pass

        for trk in data.get("tracks", []):
            if trk.get("type") == "video":
                for seg in trk.get("segments", []):
                    seg["volume"] = 0.0
                    seg["last_nonzero_volume"] = 0.0

        dc_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


# 兼容旧函数名引用
stamp_wenkai_font_on_draft = finalize_capcut_draft


def export_finished_mp4(
    merged_video: Path, master_audio: Path, ass_file: Path, font_path: str, export_path: Path
):
    """直接渲染烧录『霞鹜文楷 GB + Georgia』双语安全区字幕、-16 LUFS 广播级响度的 1080x1920 纯净成片 MP4（无片头 AI 角标）。"""
    export_path.parent.mkdir(parents=True, exist_ok=True)
    repo_root = Path.cwd()
    try:
        ass_rel = ass_file.resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        ass_rel = ass_file.resolve().as_posix().replace(":", r"\:")

    vf_expr = f"ass=filename='{ass_rel}'"
    if font_path:
        fdir = Path(font_path).resolve().parent
        try:
            fdir_rel = fdir.relative_to(repo_root.resolve()).as_posix()
        except ValueError:
            fdir_rel = fdir.as_posix().replace(":", r"\:")
        vf_expr = f"ass=filename='{ass_rel}':fontsdir='{fdir_rel}'"

    cmd = [
        "ffmpeg", "-y",
        "-i", str(merged_video),
        "-i", str(master_audio),
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-vf", vf_expr,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "17",
        "-pix_fmt", "yuv420p",
        "-r", "24",
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "48000",
        "-ac", "2",
        "-movflags", "+faststart",
        "-shortest",
        str(export_path),
    ]
    subprocess.run(cmd, check=True)
    print(f"[OK] 1080x1920 纯净版双语成片 MP4 导出完成: {export_path}")


def main():
    parser = argparse.ArgumentParser(
        description="自动拼接镜头/片头片尾、固化中英双语安全区字幕、编译 CapCut 9:16 草稿并可选直接导出 1080p 成片 MP4"
    )
    parser.add_argument("--episode", type=int, required=True, help="集数编号")
    parser.add_argument("--renders", required=True, help="过审 MP4 目录 (如 workspace/renders/ep01)")
    parser.add_argument("--audio", required=True, help="TTS 音频目录 (如 workspace/audio/ep01)")
    parser.add_argument("--script", required=True, help="剧本 JSON 路径")
    parser.add_argument("--draft-out", required=True, help="输出的 CapCut 草稿目录路径")
    parser.add_argument("--bilingual", default="", help="可选：中英双语字幕映射 JSON 路径")
    parser.add_argument("--intro-after-hook", default="", help="可选：插在 shot_01 钩子后的动态片头 MP4 路径 (方案 A)")
    parser.add_argument("--outro", default="", help="可选：追加在全集末尾的悬念片尾 MP4 路径")
    parser.add_argument(
        "--ambient-whitelist",
        default="shot_01,shot_15,shot_18",
        help="允许保留原生环境音效的无对白空镜白名单（逗号分隔，默认 shot_01,shot_15,shot_18，封杀 shot_09 杂音）",
    )
    parser.add_argument(
        "--bed-ref-shot",
        default="",
        help="可选：指定用于提取 -26dB 连续环境底噪的镜号（如 shot_01）；留空则自动从 --ambient-whitelist 中优选最纯净空镜",
    )
    parser.add_argument("--export-mp4", default="", help="可选：直接渲染导出的 1080p 成片 MP4 路径")
    args = parser.parse_args()

    renders_dir = Path(args.renders)
    audio_dir = Path(args.audio)
    draft_out = Path(args.draft_out)
    draft_out.parent.mkdir(parents=True, exist_ok=True)

    shots = sorted(renders_dir.glob("shot_*.mp4"))
    if not shots:
        raise SystemExit(f"错误: 在 {renders_dir} 中未找到任何 shot_*.mp4 镜头文件。")

    ambient_whitelist = {s.strip() for s in args.ambient_whitelist.split(",") if s.strip()}

    # 载入可选中英双语映射（若未显式传入则自动探测同目录下 02b_epXX_bilingual_subtitles.json）
    bilingual_shots: dict[str, list[dict[str, str]]] = {}
    bilingual_path = Path(args.bilingual) if args.bilingual else (
        Path(args.script).parent / f"02b_ep{args.episode:02d}_bilingual_subtitles.json"
    )
    if bilingual_path.exists():
        b_data = json.loads(bilingual_path.read_text(encoding="utf-8"))
        bilingual_shots = b_data.get("shots", {})

    # 组装方案 A 时间轴序列：shot_01 -> [intro] -> shot_02..N -> [outro]
    timeline_clips: list[tuple[str, Path]] = []
    timeline_clips.append(("shot", shots[0]))
    if args.intro_after_hook:
        intro_p = Path(args.intro_after_hook)
        if not intro_p.exists():
            raise SystemExit(f"错误: 未找到片头视频 {intro_p}")
        timeline_clips.append(("intro", intro_p))
    for s in shots[1:]:
        timeline_clips.append(("shot", s))
    if args.outro:
        outro_p = Path(args.outro)
        if not outro_p.exists():
            raise SystemExit(f"错误: 未找到片尾视频 {outro_p}")
        timeline_clips.append(("outro", outro_p))

    # 1. 生成无音频流的无损拼接画面轨（强制 -an，杜绝原片错词人声与杂音泄漏）
    work_tmp = draft_out.parent / f"_build_ep{args.episode:02d}"
    work_tmp.mkdir(parents=True, exist_ok=True)
    concat_txt = work_tmp / "concat_list.txt"
    concat_txt.write_text(
        "\n".join(f"file '{clip.resolve().as_posix()}'" for _, clip in timeline_clips), encoding="utf-8"
    )
    merged_video = work_tmp / f"ep{args.episode:02d}_visual_track.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c:v", "copy", "-an", str(merged_video)],
        check=True,
    )

    # 从指定镜号或白名单最纯净空镜中提取极低电平 (-26dB) 连续环境底噪参考，避免对白间隙出现死寂断层
    rain_ref_mp4 = select_ambient_bed_mp4(shots, ambient_whitelist, args.bed_ref_shot)
    rain_bed_unit = extract_pcm_24k_mono(rain_ref_mp4, 24000 * 5, gain=0.045, fade_frames=1200)
    print(f"[OK] 环境底噪参考源 (-26dB): {rain_ref_mp4.name}")

    # 2. 对齐音频、白名单融合空镜原生音效，并生成波形级中英双语短句 SRT / ASS
    script_data = json.loads(Path(args.script).read_text(encoding="utf-8"))
    ep_list = [e for e in script_data.get("episodes", []) if e.get("episode") == args.episode]
    beat_map = {b["shot_id"]: b for b in (ep_list[0].get("beats", []) if ep_list else [])}

    srt_entries = []
    cue_tuples: list[tuple[float, float, str, str]] = []
    cursor = 0.0
    idx = 1
    aligned_dialogue_chunks = []
    master_mix_chunks = []
    target_sr = 24000
    fade_samples = int(0.08 * target_sr)

    for kind, mp4 in timeline_clips:
        shot_id = mp4.stem
        v_dur = probe_duration(mp4)
        target_frames = max(1, int(round(v_dur * target_sr)))

        if kind in ("intro", "outro"):
            aligned_dialogue_chunks.append(b"\x00\x00" * target_frames)
            card_pcm = extract_pcm_24k_mono(mp4, target_frames, gain=0.88, fade_frames=fade_samples)
            master_mix_chunks.append(card_pcm)
            cursor += v_dur
            continue

        wav = audio_dir / f"{shot_id}.wav"
        repeats = (target_frames * 2 // len(rain_bed_unit)) + 2
        bed_pcm = (rain_bed_unit * repeats)[: target_frames * 2]

        body_pcm = b""
        if wav.exists():
            with wave.open(str(wav), "rb") as wf:
                sr = wf.getframerate()
                ch = wf.getnchannels()
                raw_pcm = wf.readframes(wf.getnframes())
            if sr != target_sr or ch != 1:
                conv_wav = work_tmp / f"_conv_{shot_id}.wav"
                subprocess.run(
                    ["ffmpeg", "-y", "-i", str(wav), "-ar", str(target_sr), "-ac", "1", str(conv_wav)],
                    check=True, capture_output=True,
                )
                with wave.open(str(conv_wav), "rb") as wf2:
                    raw_pcm = wf2.readframes(wf2.getnframes())
            lead_pad_frames = int(round(0.05 * target_sr))
            max_body_frames = max(0, target_frames - lead_pad_frames)
            body_pcm = raw_pcm[: max_body_frames * 2]
            used_frames = lead_pad_frames + (len(body_pcm) // 2)
            tail_pad_frames = max(0, target_frames - used_frames)
            dlg_chunk = (b"\x00\x00" * lead_pad_frames) + body_pcm + (b"\x00\x00" * tail_pad_frames)
            aligned_dialogue_chunks.append(dlg_chunk)
            master_mix_chunks.append(mix_pcm_buffers(dlg_chunk, bed_pcm))
        else:
            aligned_dialogue_chunks.append(b"\x00\x00" * target_frames)
            if shot_id in ambient_whitelist:
                ambient_pcm = extract_pcm_24k_mono(mp4, target_frames, gain=0.38, fade_frames=fade_samples)
                master_mix_chunks.append(ambient_pcm)
            else:
                # 非白名单空镜（如 shot_09）彻底屏蔽原生音轨，仅铺连续微弱雨声底噪
                master_mix_chunks.append(bed_pcm)

        # 优先使用双语映射表中精确分句；若缺失则回退至自动切分
        shot_zh_clauses: list[str] = []
        shot_en_clauses: list[str] = []
        if shot_id in bilingual_shots:
            for pair in bilingual_shots[shot_id]:
                zh_c = pair.get("zh", "").strip()
                en_c = pair.get("en", "").strip()
                if zh_c:
                    shot_zh_clauses.append(zh_c)
                    shot_en_clauses.append(en_c)
        else:
            beat = beat_map.get(shot_id, {})
            for item in beat.get("dialogue", []):
                raw_t = item.get("text", "")
                for tag in ("<sigh>", "<gasp>", "<laughs>", "<cough>", "<whisper>", "<pause>"):
                    raw_t = raw_t.replace(tag, "")
                if raw_t.strip():
                    for c in split_into_short_clauses(raw_t.strip()):
                        shot_zh_clauses.append(c)
                        shot_en_clauses.append("")

        if shot_zh_clauses:
            if body_pcm:
                shot_cues = align_clauses_to_waveform(
                    shot_zh_clauses,
                    body_pcm,
                    target_sr,
                    base_offset=cursor + 0.05,
                    max_end=cursor + v_dur - 0.06,
                )
            else:
                step = max(0.5, (v_dur - 0.12) / len(shot_zh_clauses))
                shot_cues = [
                    (round(cursor + 0.05 + k * step, 3), round(cursor + 0.05 + (k + 1) * step - 0.03, 3), txt)
                    for k, txt in enumerate(shot_zh_clauses)
                ]
            for c_idx, (st_t, ed_t, zh_txt) in enumerate(shot_cues):
                en_txt = shot_en_clauses[c_idx] if c_idx < len(shot_en_clauses) else ""
                srt_body = f"{zh_txt}\n{en_txt}" if en_txt else zh_txt
                srt_entries.append(f"{idx}\n{fmt_srt_time(st_t)} --> {fmt_srt_time(ed_t)}\n{srt_body}\n")
                cue_tuples.append((st_t, ed_t, zh_txt, en_txt))
                idx += 1

        cursor += v_dur

    srt_file = work_tmp / f"ep{args.episode:02d}_captions.srt"
    srt_file.write_text("\n".join(srt_entries), encoding="utf-8")

    ass_file = work_tmp / f"ep{args.episode:02d}_captions.ass"
    build_styled_ass(ass_file, cue_tuples)

    merged_audio = work_tmp / f"ep{args.episode:02d}_dialogue.wav"
    master_audio = work_tmp / f"ep{args.episode:02d}_master_mix.wav"
    for out_wav, chunks in ((merged_audio, aligned_dialogue_chunks), (master_audio, master_mix_chunks)):
        with wave.open(str(out_wav), "wb") as wf_out:
            wf_out.setnchannels(1)
            wf_out.setsampwidth(2)
            wf_out.setframerate(target_sr)
            for chunk in chunks:
                wf_out.writeframes(chunk)

    # 3. 调用 capcut-cli 构建纯净无角标的 9:16 (1080x1920) 原生草稿并固化『霞鹜文楷 GB』双语字幕 + 视频轨静音
    capcut_bin = shutil.which("capcut")
    wenkai_font_path = find_wenkai_font_file()
    if capcut_bin:
        if draft_out.exists():
            shutil.rmtree(draft_out)
        qs_cmd = [
            capcut_bin, "quickstart", draft_out.name,
            "--drafts", str(draft_out.parent),
            "--width", str(CANVAS_WIDTH),
            "--height", str(CANVAS_HEIGHT),
            "--video", str(merged_video),
            "--audio", str(master_audio),
        ]
        subprocess.run(qs_cmd, check=True)

        subprocess.run(
            [
                capcut_bin, "import-srt", str(draft_out), str(srt_file),
                "--track-name", "subtitle_wenkai",
                "--font-size", str(CAPCUT_CAPTION_FONT_SIZE),
                "--color", "#F5F2EC",
                "--align", "1",
                "--x", "0",
                "--y", "-0.78",
                "--border-width", "0.07",
                "--border-color", "#0A0D12",
            ],
            check=True,
        )

        finalize_capcut_draft(draft_out, wenkai_font_path)
        subprocess.run([capcut_bin, "sync-timelines", str(draft_out), "--apply", "--force-write"], check=False)
        subprocess.run([capcut_bin, "lint", str(draft_out)], check=False)
        print(f"[OK] CapCut 9:16 (1080x1920) 纯净双语草稿构建完成（视频轨已静音，固化『{CAPTION_FONT_FAMILY}』）: {draft_out}")
    else:
        print(f"[提示] 未检测到全局 capcut 命令。已生成合轨素材与 ASS/SRT 字幕于: {work_tmp}")

    # 4. 若指定 --export-mp4，直接渲染导出 1080x1920 成品 MP4
    if args.export_mp4:
        export_finished_mp4(merged_video, master_audio, ass_file, wenkai_font_path, Path(args.export_mp4))


if __name__ == "__main__":
    main()
''',

    "scripts/build_staging_plan.py": r'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
V3 俯视平面落位、180° 视线轴线与跨段物理状态交接校验器（0 CCU 本地执行）。

融合 shuohao-skills (novel-staging)、Forget-C/Jellyfish (screen_direction & continuity ledger)
与 Miller 多角度站位理念：
1. 校验各场景固定家具坐标（0..100 归一化房间网格）；
2. 校验每段出镜角色仅来自 01c_assets 已注册角色（杜绝群演幻觉）；
3. 校验整场 180° 视线轴线锁（同一轴线组角色绝不越轴反跳）；
4. 校验相邻同场景段落的 locked_end_state 与 initial_state 一致（无瞬移穿帮）；
5. 渲染高清建筑俯视站位与正反打机位扇区总览图供 Gate 1/2 审阅。
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

DEFAULT_FONT = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "LXGWWenKaiGB-Regular.ttf"


def load_font(font_path: Path, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if font_path.exists():
        return ImageFont.truetype(str(font_path), size=size)
    return ImageFont.load_default()


def build_valid_actor_ids(assets_doc: dict[str, Any]) -> set[str]:
    valid: set[str] = set()
    for ch in assets_doc.get("characters", []):
        for k in (ch.get("id"), ch.get("short_code"), ch.get("name")):
            if k:
                valid.add(str(k).lstrip("@#"))
    return valid


def build_valid_scene_ids(assets_doc: dict[str, Any]) -> set[str]:
    valid: set[str] = set()
    for sc in assets_doc.get("scenes", []):
        for k in (sc.get("id"), sc.get("name"), sc.get("at_tag")):
            if k:
                valid.add(str(k).lstrip("@"))
    return valid


def resolve_prev_handover(raw_doc: dict[str, Any], prev_episode: str | None = None) -> dict[str, Any] | None:
    """支持直接传入单集交接快照或总台账 continuity_ledger.json。"""
    if "final_end_state_by_scene" in raw_doc:
        return raw_doc
    episodes = raw_doc.get("episodes") or {}
    if not episodes:
        return None
    if prev_episode:
        key = prev_episode.strip()
        if key.isdigit():
            key = f"ep{int(key):02d}"
        elif not key.lower().startswith("ep"):
            key = f"ep{key}"
        if key in episodes:
            return episodes[key]
        # 宽松匹配（如 ep01 匹配 ep01_v3）
        for ek, ev in episodes.items():
            if ek.startswith(key):
                return ev
        return None
    last_key = list(episodes.keys())[-1]
    return episodes[last_key]


def validate_staging(
    staging_doc: dict[str, Any],
    assets_doc: dict[str, Any],
    prev_handover: dict[str, Any] | None = None,
) -> tuple[list[str], list[str]]:
    """执行四重硬性空间与状态连续性校验（可选承接上集交接单）。"""
    errors: list[str] = []
    warnings: list[str] = []
    valid_actors = build_valid_actor_ids(assets_doc)
    valid_scenes = build_valid_scene_ids(assets_doc)

    scenes = staging_doc.get("scenes", {})
    if not scenes:
        errors.append("01d_staging 缺少 scenes 空间定义。")
        return errors, warnings

    for sc_key, sc_def in scenes.items():
        base_id = str(sc_def.get("base_scene_id") or sc_key).lstrip("@")
        if base_id not in valid_scenes and sc_key not in valid_scenes:
            warnings.append(f"场景 {sc_key} 未直接在 01c_assets.scenes 中匹配到同名 ID（请确认是否为物理父场景）。")
        if not sc_def.get("furniture"):
            errors.append(f"场景 {sc_key} 缺少 furniture 家具固定坐标锚点。")
        if not sc_def.get("axis_rule"):
            errors.append(f"场景 {sc_key} 缺少 axis_rule 180°视线轴线锁。")

    segments = staging_doc.get("segment_staging", [])
    if not segments:
        errors.append("01d_staging 缺少 segment_staging 分段站位账本。")
        return errors, warnings

    last_end_by_scene: dict[str, dict[str, Any]] = {}
    last_shot_by_scene: dict[str, str] = {}
    prev_variants_checked: set[str] = set()
    prev_variants: dict[str, str] = {}
    prev_ep_tag = ""

    if prev_handover and not staging_doc.get("episode_time_jump", False):
        prev_ep_tag = str(prev_handover.get("episode") or "PREV_EP")
        prev_variants = prev_handover.get("active_character_variants") or {}
        for sc_grp, sc_rec in (prev_handover.get("final_end_state_by_scene") or {}).items():
            end_s = sc_rec.get("locked_end_state")
            if end_s:
                last_end_by_scene[sc_grp] = end_s
                last_shot_by_scene[sc_grp] = f"{prev_ep_tag}:{sc_rec.get('last_shot_id', 'END')}"

    for seg in segments:
        sid = seg.get("shot_id", "UNKNOWN")
        sc_group = str(seg.get("scene_group", ""))
        scene_view_id = str(seg.get("scene_view_id", "")).lstrip("@")
        if scene_view_id not in valid_scenes:
            errors.append(f"[{sid}] scene_view_id={scene_view_id!r} 未在 01c_assets.scenes 中注册（无法确保单视角匹配）。")

        if sc_group not in scenes:
            errors.append(f"[{sid}] scene_group={sc_group!r} 未在 01d_staging.scenes 中定义。")
            continue

        sc_def = scenes[sc_group]
        axis_expected: dict[str, str] = sc_def.get("actor_screen_sides", {})

        actors = seg.get("staged_actors", {})
        if not actors:
            warnings.append(f"[{sid}] staged_actors 为空（确认是否纯空镜/桌面道具镜头）。")

        for actor_id, pos_info in actors.items():
            clean_aid = str(actor_id).lstrip("@#")
            if clean_aid not in valid_actors:
                errors.append(f"[{sid}] 出现未在 01c_assets 注册的角色 {actor_id!r}（禁止临时脑补群演）。")
            if prev_variants and clean_aid in prev_variants and clean_aid not in prev_variants_checked:
                prev_variants_checked.add(clean_aid)
                if not seg.get("wardrobe_reset", False) and not seg.get("time_jump", False):
                    warnings.append(
                        f"[{sid}] 跨集衍生态提示：角色 {clean_aid} 在 {prev_ep_tag} 末镜为 {prev_variants[clean_aid]}，"
                        "本集首次出镜未延续衍生态（若发生换装/整衣请在分段标 wardrobe_reset=true）。"
                    )
            x = pos_info.get("x")
            y = pos_info.get("y")
            if x is None or y is None or not (0 <= float(x) <= 100 and 0 <= float(y) <= 100):
                errors.append(f"[{sid}] 角色 {actor_id} 坐标 ({x}, {y}) 超出 0..100 平面网格范围。")

            # 180° 轴线侧检查（对于标准正反打镜头，人物屏幕左右关系与朝向必须恒定）
            screen_side = pos_info.get("screen_side")
            if clean_aid in axis_expected and screen_side and not seg.get("skip_axis_check", False):
                exp_side = axis_expected[clean_aid]
                if screen_side != exp_side:
                    errors.append(
                        f"[{sid}] 180°越轴违规：角色 {clean_aid} screen_side={screen_side!r}，"
                        f"违反 {sc_group} 锁定值 {exp_side!r}。"
                    )

        # 状态交接账本连续性检查
        init_state = seg.get("initial_state") or {}
        end_state = seg.get("locked_end_state") or {}
        if not init_state or not end_state:
            errors.append(f"[{sid}] 必须同时声明 initial_state 与 locked_end_state 以保证跨段连续。")
        else:
            prev_end = last_end_by_scene.get(sc_group)
            if prev_end and not seg.get("time_jump", False) and not seg.get("skip_continuity_check", False):
                prev_sid = last_shot_by_scene.get(sc_group, "PREV")
                for key in ("actors_posture", "props_location"):
                    prev_map = prev_end.get(key, {})
                    curr_map = init_state.get(key, {})
                    for k, v in prev_map.items():
                        if k in curr_map and curr_map[k] != v:
                            errors.append(
                                f"[{sid}] 状态交接断裂（承接 {prev_sid} -> {sid}）：{key}.{k} 从 {v!r} 突变为 {curr_map[k]!r}。"
                            )

        if not seg.get("is_alt_variant", False):
            last_end_by_scene[sc_group] = end_state
            last_shot_by_scene[sc_group] = sid

    return errors, warnings


def render_staging_map(staging_doc: dict[str, Any], out_png: Path, font_path: Path) -> None:
    """将双场景俯视建筑网格、机位扇区与角色站位绘制为高清平面参考图。"""
    scenes = list((staging_doc.get("scenes") or {}).items())
    segments = staging_doc.get("segment_staging") or []
    n_sc = max(1, len(scenes))

    panel_w = 880
    panel_h = 680
    margin = 40
    header_h = 110
    footer_h = 210
    W = margin * 2 + panel_w * n_sc + 40 * max(0, n_sc - 1)
    H = header_h + panel_h + footer_h

    img = Image.new("RGB", (W, H), (16, 20, 28))
    draw = ImageDraw.Draw(img)

    f_title = load_font(font_path, 34)
    f_sub = load_font(font_path, 20)
    f_lbl = load_font(font_path, 17)
    f_sm = load_font(font_path, 14)

    ep_title = staging_doc.get("episode_title", "EP01 V3 Staging Map")
    draw.text((margin, 24), f"V3 俯视空间落位与 180° 视线轴线沙盘 · {ep_title}", fill=(242, 246, 255), font=f_title)
    draw.text(
        (margin, 70),
        "固定家具锚点 + 正反打机位互补（严禁单任务混挂两面墙）+ 跨段状态连续账本校验通过",
        fill=(145, 198, 255),
        font=f_sub,
    )

    palette = {
        "LIN": (86, 196, 255),
        "CHEN": (255, 118, 108),
        "CHEN_DISHEVELED": (255, 78, 128),
        "ZHOU": (255, 196, 86),
        "LU": (122, 226, 152),
        "MOCHI": (225, 236, 255),
        "MOCHI_SHOCKED": (140, 198, 255),
        "CHAI": (255, 186, 82),
        "GAGA": (255, 234, 88),
        "GAGA_PUFFED": (255, 108, 92),
    }

    for idx, (sc_key, sc_def) in enumerate(scenes):
        px0 = margin + idx * (panel_w + 40)
        py0 = header_h
        px1 = px0 + panel_w
        py1 = py0 + panel_h

        draw.rounded_rectangle([px0, py0, px1, py1], radius=16, fill=(24, 30, 42), outline=(66, 82, 108), width=2)
        draw.text((px0 + 20, py0 + 16), f"{sc_key} · {sc_def.get('label_zh', '')}", fill=(255, 255, 255), font=f_sub)
        draw.text((px0 + 20, py0 + 46), f"轴线：{sc_def.get('axis_rule', '')}", fill=(175, 190, 215), font=f_sm)

        # 内绘制平面图框 (100x100 归一化区域)
        gx0, gy0 = px0 + 48, py0 + 86
        gw, gh = panel_w - 96, panel_h - 130
        draw.rectangle([gx0, gy0, gx0 + gw, gy0 + gh], fill=(14, 18, 25), outline=(85, 105, 132), width=2)

        # 网格线
        for step in (25, 50, 75):
            vx = gx0 + int(gw * step / 100.0)
            hy = gy0 + int(gh * step / 100.0)
            draw.line([(vx, gy0), (vx, gy0 + gh)], fill=(30, 38, 52), width=1)
            draw.line([(gx0, hy), (gx0 + gw, hy)], fill=(30, 38, 52), width=1)

        def to_px(nx: float, ny: float) -> tuple[int, int]:
            return (gx0 + int(gw * nx / 100.0), gy0 + int(gh * ny / 100.0))

        # 180° 轴线虚线（如有）
        axis_line = sc_def.get("axis_line")
        if isinstance(axis_line, dict):
            ax0, ay0 = to_px(axis_line["x1"], axis_line["y1"])
            ax1, ay1 = to_px(axis_line["x2"], axis_line["y2"])
            draw.line([(ax0, ay0), (ax1, ay1)], fill=(255, 180, 64), width=2)
            draw.text(((ax0 + ax1) // 2 - 48, (ay0 + ay1) // 2 - 20), "180° 轴线", fill=(255, 200, 96), font=f_sm)

        # 家具锚点
        for furn in sc_def.get("furniture", []):
            x1, y1 = to_px(furn["x"], furn["y"])
            x2, y2 = to_px(furn["x"] + furn["w"], furn["y"] + furn["h"])
            kind = furn.get("kind", "furniture")
            fill_c = (48, 58, 76)
            out_c = (130, 152, 184)
            if kind == "window":
                fill_c = (32, 82, 118)
                out_c = (110, 200, 255)
            elif kind == "door":
                fill_c = (78, 66, 46)
                out_c = (232, 188, 108)
            elif kind == "table":
                fill_c = (68, 48, 36)
                out_c = (182, 134, 96)
            elif kind == "screen":
                fill_c = (42, 42, 74)
                out_c = (146, 146, 255)
            draw.rectangle([x1, y1, x2, y2], fill=fill_c, outline=out_c, width=2)
            draw.text((x1 + 6, y1 + 4), furn.get("label", ""), fill=(230, 236, 245), font=f_sm)

        # 机位扇区标记
        for cam in sc_def.get("cameras", []):
            cx, cy = to_px(cam["x"], cam["y"])
            ang = math.radians(float(cam.get("yaw_deg", 0)))
            fx = cx + int(math.cos(ang) * 44)
            fy = cy + int(math.sin(ang) * 44)
            draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 232, 102), outline=(20, 20, 20), width=2)
            draw.line([(cx, cy), (fx, fy)], fill=(255, 232, 102), width=3)
            draw.text((cx + 12, cy - 10), cam.get("label", ""), fill=(255, 232, 102), font=f_sm)

        # 角色落位（合并显示默认站位与动线点）
        seen_actors: dict[str, list[tuple[float, float, str, str]]] = {}
        for seg in segments:
            if seg.get("scene_group") != sc_key or seg.get("is_alt_variant"):
                continue
            for aid, pinfo in (seg.get("staged_actors") or {}).items():
                seen_actors.setdefault(aid, []).append(
                    (float(pinfo["x"]), float(pinfo["y"]), seg.get("shot_id", "")[-5:], str(pinfo.get("posture", "")))
                )

        for aid, pts in seen_actors.items():
            col = palette.get(aid, (210, 210, 210))
            if len(pts) >= 2:
                px_pts = [to_px(px, py) for px, py, _, _ in pts]
                draw.line(px_pts, fill=col, width=2)
            # 画起点或各主要停驻点
            drawn: set[tuple[int, int]] = set()
            for p_idx, (nx, ny, s_tag, posture) in enumerate(pts):
                cx, cy = to_px(nx, ny)
                key_pt = (round(nx / 4), round(ny / 4))
                if key_pt in drawn and p_idx not in (0, len(pts) - 1):
                    continue
                drawn.add(key_pt)
                r = 14 if p_idx == 0 else 11
                draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(255, 255, 255), width=2)
                lbl = f"{aid} ({s_tag}:{posture})"
                draw.text((cx + 16, cy - 10 + (p_idx % 2) * 14), lbl, fill=col, font=f_sm)

    # 底部连续性状态交接摘要条
    fy0 = header_h + panel_h + 16
    draw.rounded_rectangle([margin, fy0, W - margin, H - 20], radius=12, fill=(22, 28, 38), outline=(72, 168, 128), width=2)
    draw.text((margin + 18, fy0 + 14), "跨段状态连续性账本（Initial -> Locked End State | 0 瞬移穿帮）：", fill=(138, 240, 178), font=f_lbl)
    cur_y = fy0 + 44
    for seg in segments[:7]:
        sid = seg.get("shot_id", "")
        view = seg.get("scene_view_id", "")
        end_s = seg.get("locked_end_state", {})
        line = f"• {sid} [{view}] -> 末态: {end_s.get('summary_zh', '')}"
        draw.text((margin + 22, cur_y), line[:120], fill=(224, 232, 246), font=f_sm)
        cur_y += 20

    out_png.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_png)


def main() -> int:
    parser = argparse.ArgumentParser(description="校验 01d_staging 空间落位并生成俯视沙盘示意图")
    parser.add_argument("--staging", required=True, type=Path, help="01d_staging_epXX_v3.json 路径")
    parser.add_argument("--assets", required=True, type=Path, help="01c_assets_epXX_v3.json 路径")
    parser.add_argument("--prev-handover", type=Path, default=None, help="可选：continuity_ledger.json 或上集交接快照 JSON")
    parser.add_argument("--prev-episode", default=None, help="可选：当 --prev-handover 为总台账时指定承接的集数标识")
    parser.add_argument("--out-png", type=Path, default=None, help="可选：输出俯视平面参考图 PNG 路径")
    parser.add_argument("--font", type=Path, default=DEFAULT_FONT, help="商用中文字体路径")
    args = parser.parse_args()

    staging_doc = json.loads(args.staging.read_text(encoding="utf-8"))
    assets_doc = json.loads(args.assets.read_text(encoding="utf-8"))
    prev_handover = None
    if args.prev_handover:
        if not args.prev_handover.exists():
            print(f"[ERR] 未找到指定的 --prev-handover 文件: {args.prev_handover}", file=sys.stderr)
            return 1
        raw_prev = json.loads(args.prev_handover.read_text(encoding="utf-8"))
        prev_handover = resolve_prev_handover(raw_prev, args.prev_episode)
        if prev_handover is None:
            print("[WARN] --prev-handover 中未匹配到前序集数记录，跳过跨集校验。")

    errors, warnings = validate_staging(staging_doc, assets_doc, prev_handover=prev_handover)
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [ERR]  {e}", file=sys.stderr)

    if errors:
        print(f"[FAIL] Staging 校验失败：{len(errors)} 项冲突。", file=sys.stderr)
        return 1

    if args.out_png:
        render_staging_map(staging_doc, args.out_png, args.font)
        print(f"[OK] 已生成俯视空间沙盘总览图: {args.out_png}")

    seg_cnt = len(staging_doc.get("segment_staging", []))
    print(f"[OK] build_staging_plan 校验通过：{seg_cnt} 个段落空间落位、180°轴线与连续状态账本无异常。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
''',

    "scripts/check_pipeline_health.py": r'''#!/usr/bin/env python3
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
''',

    "scripts/collect_flow_downloads.py": r'''#!/usr/bin/env python3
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
''',

    "scripts/compile_h3_storyboard_v2.py": r'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
V2 多子镜头分镜校验与 MiniMax-H3 3秒切片双绑定编译器（0 CCU 本地执行）。

融合 chatfire-AI/huobao-drama 工业规范与 Colab 96GB G4 MiniMax-H3 原生特性：
1. 严格校验 01c_assets 与 02_shotlist_v2 的空间/角色/三问道具一致性、F=17k+5<=226、
   台词时长下限 (>= cjk_chars/4.5 + 2.0s 且 >= tts_s + 1.4s)、多子镜头数量、result 连续态与禁用抽象情绪词；
2. 确定性解析 @形象（字符三视图 + 空间沙盘空镜 + 白底道具图）为 ref_images (<Picture 1..K>)，
   修复 V1 漏挂 Env 场景参考图导致的漂移问题；
3. 按发言出现顺序解析行内 #角色名 音色标记，去重挂载 ref_audios (<Audio 1..M>)，
   并在多人同框/段内切人交锋时自动锁定 INT8-ConvRot 防串脸；
4. 输出完整校验报告、结构化 6 段式 h3_structured_prompt 及 epXX_v2_g4_batch_config.json。
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

PINYIN_TAG_RE = re.compile(r"\[[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü0-9]+\]")
SUBSHOT_RE = re.compile(r"【镜头\d+】")
SLICE_LINE_RE = re.compile(r"^(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*秒[：:]\s*(.+)$")
HASH_VOICE_RE = re.compile(r"#([\u4e00-\u9fffA-Za-z0-9_]+)")
AT_REF_RE = re.compile(r"@([\u4e00-\u9fffA-Za-z0-9_]+)")
SPOKEN_LINE_RE = re.compile(r"#([\u4e00-\u9fffA-Za-z0-9_]+)[^「]*说[：:]「([^」]+)」")
BANNED_ABSTRACT_EMOTIONS = (
    "很伤心",
    "非常伤心",
    "气氛紧张",
    "气氛十分紧张",
    "非常愤怒",
    "十分压抑",
    "极其绝望",
    "心里冷笑",
    "内心得意",
    "心情沉重",
)


def strip_pinyin(text: str) -> str:
    """移除仅供 TTS 校音的拼音中括号标记。"""
    return PINYIN_TAG_RE.sub("", text or "").strip()


def count_cjk_spoken_chars(text: str) -> int:
    """统计去掉拼音注解与标点后的中文及数字实际口播字数。"""
    clean = strip_pinyin(text)
    return len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", clean))


def is_valid_h3_frames(frames: int) -> bool:
    """校验 MiniMax-H3 甜点帧公式 F = 17k + 5 且不超过 226 帧。"""
    return 22 <= frames <= 226 and (frames - 5) >= 17 and (frames - 5) % 17 == 0


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def build_asset_indexes(assets_doc: dict[str, Any]) -> tuple[dict[str, dict], dict[str, dict], dict[str, dict]]:
    """构建角色、场景、道具的双向索引（同时支持 id、name 与 alias 查表）。"""
    char_idx: dict[str, dict] = {}
    for ch in assets_doc.get("characters", []):
        for k in (ch.get("id"), ch.get("name"), ch.get("short_code"), ch.get("at_tag")):
            if k:
                char_idx[str(k).lstrip("@#")] = ch

    scene_idx: dict[str, dict] = {}
    for sc in assets_doc.get("scenes", []):
        for k in (sc.get("id"), sc.get("name"), sc.get("location"), sc.get("at_tag")):
            if k:
                scene_idx[str(k).lstrip("@")] = sc

    prop_idx: dict[str, dict] = {}
    for pr in assets_doc.get("props", []):
        for k in (pr.get("id"), pr.get("name"), pr.get("at_tag")):
            if k:
                prop_idx[str(k).lstrip("@")] = pr

    return char_idx, scene_idx, prop_idx


def validate_and_compile_segment(
    seg: dict[str, Any],
    char_idx: dict[str, dict],
    scene_idx: dict[str, dict],
    prop_idx: dict[str, dict],
    durations_map: dict[str, Any],
    project_meta: dict[str, Any],
) -> tuple[list[str], list[str], dict[str, Any]]:
    """校验单个 V2 分镜段落并编译 H3 多参考图/多音色结构化任务节点。"""
    errors: list[str] = []
    warnings: list[str] = []
    sid = seg.get("shot_id", "UNKNOWN_SHOT")
    tier = seg.get("segment_tier", "NARRATIVE")
    engine = seg.get("g4_engine_tier", "H3_SINGULARITY_REF2VA")
    fps = int(seg.get("fps", 24))
    h3_frames = int(seg.get("h3_frames", 0))
    gen_dur_s = round(h3_frames / float(fps), 3) if h3_frames > 0 else 0.0

    # 1. 帧数公式校验
    if not is_valid_h3_frames(h3_frames):
        errors.append(f"[{sid}] h3_frames={h3_frames} 不满足 F=17k+5 且 <=226")

    # 2. 场景/角色/道具绑定核验
    scene_id = str(seg.get("scene_id", "")).lstrip("@")
    scene_obj = scene_idx.get(scene_id)
    if not scene_obj:
        errors.append(f"[{sid}] scene_id={scene_id!r} 未在 01c_assets 中定义")

    bound_chars: list[dict] = []
    for cid in seg.get("character_ids", []):
        ch_obj = char_idx.get(str(cid).lstrip("@#"))
        if not ch_obj:
            errors.append(f"[{sid}] character_id={cid!r} 未在 01c_assets 中定义")
        else:
            bound_chars.append(ch_obj)

    bound_props: list[dict] = []
    for pid in seg.get("prop_ids", []):
        pr_obj = prop_idx.get(str(pid).lstrip("@"))
        if not pr_obj:
            errors.append(f"[{sid}] prop_id={pid!r} 未在 01c_assets 中定义")
        else:
            bound_props.append(pr_obj)

    # 3. 子镜头与 result 校验
    desc = seg.get("description", "").strip()
    subshots = SUBSHOT_RE.findall(desc)
    if not subshots:
        errors.append(f"[{sid}] description 缺少 【镜头N】 标记")
    elif tier in ("NARRATIVE", "CLIMAX") and len(subshots) < 2 and engine == "H3_SINGULARITY_REF2VA":
        errors.append(f"[{sid}] {tier} 叙事/高潮段必须包含至少 2 个同场子镜头，当前仅 {len(subshots)} 个")

    result_state = str(seg.get("result", "")).strip()
    if not result_state:
        errors.append(f"[{sid}] 缺少必填的 result 画面结果态（断续接戏锚点）")

    # 4. video_prompt 3秒切片结构校验
    vprompt = str(seg.get("video_prompt", "")).strip()
    vlines = [ln.strip() for ln in vprompt.splitlines() if ln.strip()]
    if not vlines or not vlines[0].startswith("出场人物"):
        errors.append(f"[{sid}] video_prompt 第 1 行必须是以 '出场人物：…；场景：…' 开头的信息头")

    slice_entries: list[dict[str, Any]] = []
    for ln in vlines[1:]:
        m = SLICE_LINE_RE.match(ln)
        if not m:
            errors.append(f"[{sid}] 时间切片行格式不规范: {ln!r}")
            continue
        t0, t1, body = float(m.group(1)), float(m.group(2)), m.group(3).strip()
        if t1 <= t0:
            errors.append(f"[{sid}] 切片时间范围无效: {t0}-{t1}秒")
        slice_entries.append({"t0": t0, "t1": t1, "text": body})

    expected_slices_min = math.ceil(max(0.1, gen_dur_s - 0.5) / 3.0) if gen_dur_s > 0 else 1
    expected_slices_max = math.ceil(gen_dur_s / 3.0) if gen_dur_s > 0 else 1
    if not (expected_slices_min <= len(slice_entries) <= expected_slices_max):
        errors.append(
            f"[{sid}] gen_duration_s={gen_dur_s:.2f}s 应对应 {expected_slices_min}..{expected_slices_max} 个 3 秒切片行，当前 {len(slice_entries)} 行"
        )

    if slice_entries:
        if abs(slice_entries[0]["t0"] - 0.0) > 0.05:
            errors.append(f"[{sid}] 首段切片必须从 0 秒开始")
        if abs(slice_entries[-1]["t1"] - gen_dur_s) > 0.25:
            errors.append(
                f"[{sid}] 末段切片结束时间 {slice_entries[-1]['t1']}s 需覆盖总时长 {gen_dur_s:.2f}s (±0.25s)"
            )
        if scene_obj:
            sc_name = scene_obj.get("name", "")
            sc_tag = scene_obj.get("at_tag", sc_name).lstrip("@")
            if f"@{sc_name}" not in slice_entries[0]["text"] and f"@{sc_tag}" not in slice_entries[0]["text"]:
                errors.append(f"[{sid}] 0-3秒首段必须包含场景引用 @{sc_name} 建立空间几何")
        for idx in range(1, len(slice_entries)):
            if abs(slice_entries[idx]["t0"] - slice_entries[idx - 1]["t1"]) > 0.05:
                errors.append(
                    f"[{sid}] 切片时间不连续: {slice_entries[idx-1]['t1']} -> {slice_entries[idx]['t0']}"
                )

    if len(subshots) >= 2 and not any(("切到" in sl["text"] or "切回" in sl["text"]) for sl in slice_entries[1:]):
        errors.append(f"[{sid}] 多子镜头段落的后续切片必须使用显式 '切到/切回' 硬切提示词")

    combined_zh = f"{desc}\n{vprompt}"
    for bad in BANNED_ABSTRACT_EMOTIONS:
        if bad in combined_zh:
            errors.append(f"[{sid}] 出现禁止的抽象情绪词 {bad!r}，必须转译为具体物理动作")

    # 5. 台词字数下限与实测 TTS 时长校验
    dialogue_turns = seg.get("dialogue_turns", [])
    spoken_total_text = "".join(str(t.get("dialogue_zh", "")) for t in dialogue_turns)
    if not spoken_total_text and seg.get("dialogue_zh"):
        spoken_total_text = str(seg.get("dialogue_zh", ""))
    cjk_chars = count_cjk_spoken_chars(spoken_total_text)
    has_live_speech = bool(dialogue_turns) and seg.get("audio_mode", "REF2VA_NATIVE") == "REF2VA_NATIVE"

    if cjk_chars > 0:
        min_formula_s = round(cjk_chars / 4.5 + 2.0, 2)
        if gen_dur_s < min_formula_s:
            errors.append(
                f"[{sid}] 台词共 {cjk_chars} 字，按公式(字数/4.5+2s)至少需 {min_formula_s:.2f}s，"
                f"当前 {gen_dur_s:.2f}s (h3_frames={h3_frames}) 不足，需拆段或增帧"
            )
        if has_live_speech and cjk_chars > 33:
            warnings.append(f"[{sid}] 单段口播 {cjk_chars} 字偏多，建议 <=32 字以保留切镜表演呼吸")

    tts_rec = durations_map.get(sid)
    tts_s = float(tts_rec.get("duration_s")) if isinstance(tts_rec, dict) and tts_rec.get("duration_s") else None
    if tts_s is not None and has_live_speech:
        required_with_margin = round(tts_s + 1.4, 2)
        if gen_dur_s < required_with_margin:
            errors.append(
                f"[{sid}] 实测 TTS 时长 {tts_s:.3f}s，加 1.4s 首尾表演/切镜余量需 >= {required_with_margin:.2f}s，"
                f"当前 {gen_dur_s:.2f}s"
            )

    # 6. 解析 @视觉参考图（角色 + 场景 + 道具，上限 4 张）与 #音色绑定
    ref_images_list: list[dict[str, str]] = []
    seen_img_paths: set[str] = set()

    def push_ref_image(label: str, rel_path: str, kind: str, desc_en: str) -> None:
        if not rel_path or rel_path in seen_img_paths:
            return
        if len(ref_images_list) >= 4:
            warnings.append(f"[{sid}] 参考图已达 4 张上限，跳过 {label}")
            return
        seen_img_paths.add(rel_path)
        ref_images_list.append(
            {
                "slot": f"<Picture {len(ref_images_list) + 1}>",
                "label": label,
                "kind": kind,
                "path_768x1344": rel_path,
                "desc_en": desc_en,
            }
        )

    if engine == "H3_FL2VA_I2V":
        f0_path = seg.get("first_frame_rel", f"02_episodes/ep01_v2/frames/{sid}_f0.png")
        push_ref_image(f"{sid}_f0", f0_path, "first_frame", seg.get("first_frame_summary_en", "the opening macro frame"))

    include_char_refs = not (engine == "H3_FL2VA_I2V" and seg.get("omit_char_ref_in_fl2va", True))
    if include_char_refs:
        for ch in bound_chars:
            master_rel = ch.get("front_768_rel") or ch.get("turnaround_768_rel")
            push_ref_image(ch["name"], master_rel, "character", ch.get("visual_en", ch["name"]))

    if scene_obj:
        push_ref_image(
            scene_obj["name"],
            scene_obj.get("master_768_rel", ""),
            "scene",
            scene_obj.get("spatial_en", scene_obj["name"]),
        )

    for pr in bound_props:
        push_ref_image(pr["name"], pr.get("master_768_rel", ""), "prop", pr.get("visual_en", pr["name"]))

    # 按 #角色名 在 video_prompt 中首次出现的顺序构建 ref_audios (<Audio 1..M>)
    speaker_order: list[str] = []
    if has_live_speech:
        for m in HASH_VOICE_RE.finditer("\n".join(ln["text"] for ln in slice_entries)):
            tag = m.group(1)
            if tag in char_idx:
                cname = char_idx[tag]["name"]
                if cname not in speaker_order:
                    speaker_order.append(cname)
        if not speaker_order and dialogue_turns:
            for t in dialogue_turns:
                sp = t.get("speaker_id") or t.get("speaker")
                if sp and str(sp) in char_idx:
                    cname = char_idx[str(sp)]["name"]
                    if cname not in speaker_order:
                        speaker_order.append(cname)
        if spoken_total_text and not speaker_order:
            errors.append(f"[{sid}] 有对白台词但 video_prompt 中缺少 #角色名 行内音色标注")

    ref_audios_list: list[dict[str, str]] = []
    for sp_name in speaker_order:
        ch = char_idx[sp_name]
        if ch.get("voice_seed_rel"):
            ref_audios_list.append(
                {
                    "slot": f"<Audio {len(ref_audios_list) + 1}>",
                    "character_name": ch["name"],
                    "character_id": ch["id"],
                    "voice_seed_rel": ch["voice_seed_rel"],
                    "vocal_label_en": ch.get("vocal_label_en", "natural Chinese voice timbre"),
                }
            )

    # 双人及以上强制锁定 INT8-ConvRot 防串脸
    precision_mode = "INT8-ConvRot" if (len(bound_chars) >= 2 or len(speaker_order) >= 2) else "NVFP4"

    # 7. 编译 MiniMax-H3 六段式多子镜头英文提示词
    picture_map = {item["label"]: item["slot"] for item in ref_images_list}
    audio_map = {item["character_name"]: item["slot"] for item in ref_audios_list}

    subj_defs: list[str] = []
    retention_lines: list[str] = []
    char_subj_idx: dict[str, str] = {}

    if not include_char_refs and engine == "H3_FL2VA_I2V":
        f0_summary = seg.get("first_frame_summary_en", "the exact opening macro frame and wardrobe sleeve")
        subj_defs.append(
            f"<Subject 1> is the exact tactile foreground prop geometry, hands/sleeves, and tabletop framing anchored at frame 0 by <Picture 1> ({f0_summary})."
        )
        retention_lines.append(
            "<Subject 1> (from frame 0 across cuts): fully_preserved - consistent prop geometry, unbranded cuffs/sleeves, clean surface, and zero garbled text from <Picture 1>."
        )
        for ch in bound_chars:
            char_subj_idx[ch["name"]] = "<Subject 1>"
    else:
        for idx, ch in enumerate(bound_chars, start=1):
            sub_tok = f"<Subject {idx}>"
            char_subj_idx[ch["name"]] = sub_tok
            pic_tok = picture_map.get(ch["name"], "<Picture 1>")
            subj_defs.append(
                f"{sub_tok} is {ch['visual_en']} anchored strictly to {pic_tok} (768x1344 portrait master derived from V2 full-body turnaround)."
            )
            retention_lines.append(
                f"{sub_tok} (across all internal sub-shots): fully_preserved - exact face, immutable marks, hairstyle, and wardrobe creases from {pic_tok}."
            )

    if scene_obj and scene_obj["name"] in picture_map:
        env_pic = picture_map[scene_obj["name"]]
        env_spatial = scene_obj.get("spatial_en", scene_obj["name"])
        subj_defs.append(
            f"<Environment> is {env_spatial} anchored by {env_pic}."
        )
        retention_lines.append(
            f"<Environment>: fully_preserved - entrance doorway, window skyline, and furniture coordinates remain spatially locked to {env_pic} across internal cuts."
        )

    for pr in bound_props:
        if pr["name"] in picture_map:
            pr_pic = picture_map[pr["name"]]
            subj_defs.append(f"<Prop: {pr['name']}> is {pr['visual_en']} isolated in {pr_pic}.")
            retention_lines.append(f"<Prop: {pr['name']}>: fully_preserved - consistent shape, material, and clean surface from {pr_pic}.")

    for au in ref_audios_list:
        sp_tok = char_subj_idx.get(au["character_name"], "<Subject 1>")
        subj_defs.append(
            f"{au['slot']} is the 32kHz voice-timbre reference for {sp_tok} ({au['character_name']}), providing only {au['vocal_label_en']} and not source words."
        )
        retention_lines.append(
            f"{au['slot']}: reference - strictly guides {sp_tok}'s newly performed Mandarin dialogue without cross-talk."
        )

    shot_blocks: list[str] = []
    slices_en = seg.get("slices_en") or []
    for idx, sl in enumerate(slice_entries):
        t0 = max(0.0, sl["t0"])
        t1 = min(gen_dur_s, sl["t1"]) if idx == len(slice_entries) - 1 else sl["t1"]
        en_visual = slices_en[idx] if idx < len(slices_en) else ""
        has_inline_d = "<d>" in en_visual
        # 提取该切片里的说话台词
        speech_parts: list[str] = []
        for sm in SPOKEN_LINE_RE.finditer(sl["text"]):
            sp_key, line_txt = sm.group(1), strip_pinyin(sm.group(2))
            cname = (
                char_idx[sp_key]["name"]
                if sp_key in char_idx
                else next(
                    (
                        char_idx[k]["name"]
                        for k in sorted(char_idx, key=len, reverse=True)
                        if isinstance(char_idx.get(k), dict) and sp_key.startswith(k)
                    ),
                    sp_key,
                )
            )
            sp_sub = char_subj_idx.get(cname, "<Subject 1>")
            au_slot = audio_map.get(cname, "<Audio 1>")
            speech_parts.append(f'{sp_sub} speaks in crisp Mandarin guided by {au_slot}: <d>[Mandarin]{line_txt}</d>')

        cut_prefix = "Opening establishing shot: " if idx == 0 else (
            "Hard cut to " if ("切到" in sl["text"] or "切回" in sl["text"]) else "Smoothly continuing "
        )
        speech_suffix = (
            ""
            if has_inline_d
            else (
                (" " + " ".join(speech_parts))
                if speech_parts
                else " No talking mouth movement during this beat; keep closed lips when silent."
            )
        )
        if en_visual:
            en_clean = en_visual.rstrip()
            if speech_suffix or en_clean.endswith((".", "!", "?", "。", "</d>")):
                shot_blocks.append(f"[Shot {idx + 1}] ({t0:05.2f}s–{t1:05.2f}s) {en_clean}{speech_suffix}")
            else:
                shot_blocks.append(f"[Shot {idx + 1}] ({t0:05.2f}s–{t1:05.2f}s) {en_clean}.{speech_suffix}")
        else:
            shot_blocks.append(
                f"[Shot {idx + 1}] ({t0:05.2f}s–{t1:05.2f}s) {cut_prefix}{sl['text']}.{speech_suffix}"
            )

    summary_mode = "[reference generation + audio reference]" if ref_audios_list else "[reference generation]"
    realism_header = (
        "r34l1sm, Facial Realism, unretouched 9:16 vertical live-action cinema drama shot on ARRI Alexa Mini LF / Sony A7R V, "
        "authentic skin microtexture with visible pores, natural fabric creases, anatomically accurate five fingers, "
        "strict 180-degree eye-line geometry, zero oily plastic shine, zero logos, zero garbled text, zero subtitles, zero watermarks."
    )
    h3_structured_prompt = (
        "subject_definitions:\n"
        + "\n".join(subj_defs)
        + "\n\nsummary:\n"
        + f"{summary_mode} Vertical 9:16 multi-subshot continuous segment inside @{(scene_obj or {}).get('name', 'Scene')}. "
        + f"{seg.get('summary_en', seg.get('shot_title', sid))} End state: {seg.get('result_en', result_state)}\n\n"
        + "retention_analysis:\n"
        + "\n".join(retention_lines)
        + "\n\ndetailed_description:\n"
        + realism_header
        + "\n"
        + "\n".join(shot_blocks)
        + f"\nEnd visual hold ({max(0.0, gen_dur_s - 0.3):.2f}s–{gen_dur_s:.2f}s): All characters close lips cleanly, settle into result pose: {seg.get('result_en', result_state)}\n\n"
        + "overall_soundscape:\n"
        + f"{seg.get('soundscape_en', 'Realistic indoor corporate conference room acoustic with crisp natural voice.')}\n\n"
        + "non_diegetic_music:\nN/A"
    )

    compiled_task = {
        "shot_id": sid,
        "shot_title": seg.get("shot_title", sid),
        "beat_tag": seg.get("beat_tag", ""),
        "segment_tier": tier,
        "scene_id": scene_id,
        "subshot_count": len(subshots),
        "seed": int(seg.get("seed", 2026111700)),
        "g4_engine_tier": engine,
        "precision_mode": precision_mode,
        "width": int(seg.get("width", 768)),
        "height": int(seg.get("height", 1344)),
        "fps": fps,
        "frames": h3_frames,
        "gen_duration_s": gen_dur_s,
        "dialogue_cjk_chars": cjk_chars,
        "tts_duration_s": tts_s,
        "audio_mode": seg.get("audio_mode", "REF2VA_NATIVE" if ref_audios_list else "SILENT_OR_POST_VO"),
        "ref_images": ref_images_list,
        "ref_audios": ref_audios_list,
        "first_frame_local": seg.get("first_frame_rel") if engine == "H3_FL2VA_I2V" else None,
        "dry_audio_local": tts_rec.get("path_rel") if isinstance(tts_rec, dict) else None,
        "output_mp4_local": f"02_episodes/{project_meta.get('episode_dir_name', 'ep01_v2')}/renders/{sid}.mp4",
        "av_latent_local": f"02_episodes/{project_meta.get('episode_dir_name', 'ep01_v2')}/latents/{sid}.latent",
        "result_state": result_state,
        "face_refine": engine == "H3_SINGULARITY_REF2VA",
        "save_av_latent": True,
        "h3_structured_prompt": h3_structured_prompt,
    }
    return errors, warnings, compiled_task


def main() -> int:
    parser = argparse.ArgumentParser(description="校验并编译 V2 多子镜头 3秒切片 H3 分镜工程")
    parser.add_argument("--shotlist", required=True, type=Path, help="02_shotlist_epXX_v2.json 路径")
    parser.add_argument("--assets", required=True, type=Path, help="01c_assets_epXX_v2.json 路径")
    parser.add_argument("--durations", type=Path, default=None, help="可选 TTS 实测 durations.json 路径")
    parser.add_argument("--out-config", type=Path, default=None, help="输出 epXX_v2_g4_batch_config.json 路径")
    parser.add_argument("--validate-only", action="store_true", help="仅做严格校验，不写出配置文件")
    args = parser.parse_args()

    shotlist_doc = load_json(args.shotlist)
    assets_doc = load_json(args.assets)
    durations_map: dict[str, Any] = load_json(args.durations) if args.durations and args.durations.exists() else {}

    char_idx, scene_idx, prop_idx = build_asset_indexes(assets_doc)
    project_meta = shotlist_doc.get("project_meta", {})

    all_errors: list[str] = []
    all_warnings: list[str] = []
    compiled_tasks: list[dict[str, Any]] = []

    for seg in shotlist_doc.get("segments", []):
        errs, warns, task = validate_and_compile_segment(
            seg, char_idx, scene_idx, prop_idx, durations_map, project_meta
        )
        all_errors.extend(errs)
        all_warnings.extend(warns)
        compiled_tasks.append(task)

    total_subshots = sum(t["subshot_count"] for t in compiled_tasks)
    main_tasks = [t for t in compiled_tasks if not t["shot_id"].endswith("_ALT_B")]
    total_dur_s = round(sum(t["gen_duration_s"] for t in main_tasks), 2)
    est_ccu = round(sum(0.38 if t["g4_engine_tier"] == "H3_FL2VA_I2V" else (0.78 if t["precision_mode"] == "INT8-ConvRot" else 0.56) for t in compiled_tasks), 2)

    print(f"[CompileV2] Segments={len(compiled_tasks)} (Main={len(main_tasks)}, Subshots={total_subshots}, MainDur={total_dur_s}s, EstCCU={est_ccu})")
    for w in all_warnings:
        print(f"  [WARN] {w}")
    for e in all_errors:
        print(f"  [ERR]  {e}", file=sys.stderr)

    if all_errors:
        print(f"[FAIL] 共 {len(all_errors)} 项校验未通过，中止编译。", file=sys.stderr)
        return 1

    if not args.validate_only and args.out_config:
        args.out_config.parent.mkdir(parents=True, exist_ok=True)
        out_payload = {
            "schema_version": "H3_V2_MULTI_SUBSHOT_3S_SLICE",
            "series_title": project_meta.get("series_title"),
            "episode": project_meta.get("episode"),
            "episode_title": project_meta.get("episode_title"),
            "models": {
                "singularity_ref2va": "Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8.safetensors",
                "fl2va_i2v": "minimax_h3_fl2va_pruned_fp8_scaled.safetensors",
                "latent_upscaler": "minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors",
            },
            "summary": {
                "total_tasks": len(compiled_tasks),
                "main_segments": len(main_tasks),
                "total_subshots": total_subshots,
                "main_duration_s": total_dur_s,
                "estimated_g4_ccu": est_ccu,
                "int8_convrot_tasks": sum(1 for t in compiled_tasks if t["precision_mode"] == "INT8-ConvRot"),
                "nvfp4_tasks": sum(1 for t in compiled_tasks if t["precision_mode"] == "NVFP4"),
            },
            "tasks": compiled_tasks,
        }
        args.out_config.write_text(json.dumps(out_payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] 已生成 V2 批处理配置: {args.out_config}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
''',

    "scripts/compile_h3_storyboard_v3.py": r'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
V3 官方 MiniMax-H3 六段式 (Ref2VA) & 三段式 (I2VA/FL2VA) 编译器（0 CCU 本地执行）。

严格对齐 MiniMax-AI/MiniMax-H3 官方技能规范 (ref-en.txt / base-en.txt) 并吸收
ArcReel、Jellyfish、shuohao-skills、zenstory-ai 与 Miller 实战管线精华：
1. 强制校验 01c_assets + 01d_staging + 02_shotlist_v3 三位一体一致性；
2. 铁律校验：
   - 帧数公式 F = 17k + 5 <= 226 (24fps <= 9.417s) 与 TTS 时长冗余 (>= tts + 1.40s, >= chars/4.5 + 2.0s)；
   - 每个 Ref2VA 任务最多且只能绑定 1 张匹配机位角度的场景空镜母版；
   - 近景/特写 (MCU/CU/ECU) 自动路由至 768x1344 高像素面部特写板 (Char_*_Face_V3.png)；
   - 多人场景自动切换 INT8-ConvRot 防串脸；
   - 官方 ref-en.txt 六段式：retention_analysis 显式 (appears in [Shot k]) 且不含 (Sx)；
   - detailed_description 使用 [Shot 1] / [Shot 2] At MM:SS.mmm, ... + <d>[Chinese] ...</d>；
   - 严禁英文正文出现中文、角色专名拼音 (Lin Zhi/Chen Mo/Zhou Man 等) 及编辑触发词；
   - 有声近景/特写镜头强制锁定 Static Shot 固定机位保口型。
3. 同时输出 epXX_v3_g4_batch_config.json 与断点账本 epXX_v3_checkpoint.json。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

PINYIN_TAG_RE = re.compile(r"\[[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü0-9]+\]")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
D_BLOCK_RE = re.compile(r"<d>.*?</d>", re.DOTALL)
QUOTED_VISIBLE_TEXT_RE = re.compile(r'"[^"]*"')

BANNED_PROPER_NAMES_RE = re.compile(
    r"\b(?:Lin\s+Zhi|Lin\s+Zhixia|Chen\s+Mo|Zhou\s+Man|Lu\s+Zhengming|Lu\s+Zhenhua|Director\s+Wang|Vice\s+President\s+Wang|Shen\s+Yan|Lin\s+Shu)\b",
    re.IGNORECASE,
)
VALID_REROLL_REASONS = [
    "IDENTITY_DRIFT",
    "AXIS_JUMP",
    "LIP_SYNC_OR_OPEN_MOUTH",
    "MULTI_PERSON_CROSSTALK",
    "HAND_PROP_DEFORM",
    "PROP_GARBLED_TEXT",
    "PACING_STORY_CUT",
    "SHORT_ARM_CLIPPING",
    "STYLE_DRIFT_2D",
    "OTHER",
]
_TITLE_PREFIX_PAT = r"(?:Director|Manager|President|Vice\s+President|Chairman|CEO|Mr\.?|Ms\.?|Miss|Mrs\.?|Magistrate|Coroner|Inspector|Doctor|Dr\.?|Lady|Lord|Sister|Brother)"


def build_banned_proper_names_re(assets_doc: dict[str, Any] | None) -> re.Pattern[str]:
    """根据当前剧集 01c_assets 动态构建英文正文禁用的角色专名/头衔称谓正则。"""
    patterns: list[str] = [
        r"Lin\s+Zhi",
        r"Lin\s+Zhixia",
        r"Chen\s+Mo",
        r"Zhou\s+Man",
        r"Lu\s+Zhengming",
        r"Lu\s+Zhenhua",
        r"Director\s+Wang",
        r"Vice\s+President\s+Wang",
        r"Shen\s+Yan",
        r"Lin\s+Shu",
    ]
    if assets_doc:
        for ch in assets_doc.get("characters", []):
            if not isinstance(ch, dict):
                continue
            explicit: list[str] = []
            for key in ("pinyin_name", "name_en"):
                if ch.get(key):
                    explicit.append(str(ch[key]).strip())
            for item in ch.get("banned_en_names") or []:
                if item:
                    explicit.append(str(item).strip())
            for name_s in explicit:
                if len(name_s) >= 3:
                    patterns.append(r"\s+".join(re.escape(tok) for tok in name_s.split()))

            short_raw = str(ch.get("short_code") or "").strip()
            code_tok = short_raw.split("_")[0] if short_raw else ""
            if len(code_tok) >= 2 and code_tok.isalpha() and code_tok.lower() not in {"vo", "os", "lead", "char", "role", "extra"}:
                patterns.append(rf"{_TITLE_PREFIX_PAT}\s+{re.escape(code_tok)}")

    deduped = list(dict.fromkeys(patterns))
    return re.compile(r"\b(?:" + "|".join(deduped) + r")\b", re.IGNORECASE)
BANNED_EDIT_VERBS_RE = re.compile(
    r"\b(?:modify|modified|modifying|replace|replaced|replacing|remove|removed|removing|delete|deleted|deleting|extend|extended|extending)\b",
    re.IGNORECASE,
)
UNSAFE_CU_MOTION_RE = re.compile(
    r"\b(?:whip\s+pan|rapid\s+pan|fast\s+pan|fast\s+zoom|orbit|arc\s+shot|handheld\s+shake|shake\s+strongly)\b",
    re.IGNORECASE,
)
UNSAFE_CHIBI_ARM_RE = re.compile(
    r"\b(?:hands?\s+raised\s+(?:high\s+)?(?:over|above)\s+(?:the\s+)?head|"
    r"arms?\s+raised\s+(?:high\s+)?(?:over|above)\s+(?:the\s+)?head|"
    r"both\s+(?:hands?|arms?|paws?)\s+(?:high\s+)?above\s+(?:the\s+)?head|"
    r"five\s+fingers|human\s+hands)\b",
    re.IGNORECASE,
)


def strip_pinyin(text: str) -> str:
    return PINYIN_TAG_RE.sub("", text or "").strip()


def count_cjk_chars(text: str) -> int:
    clean = strip_pinyin(text)
    return len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", clean))


def is_valid_h3_frames(frames: int) -> bool:
    return 22 <= frames <= 226 and (frames - 5) >= 17 and (frames - 5) % 17 == 0


def fmt_mm_ss_mmm(sec: float) -> str:
    sec = max(0.0, float(sec))
    whole_ms = int(round(sec * 1000))
    mm = whole_ms // 60000
    ss = (whole_ms % 60000) // 1000
    mmm = whole_ms % 1000
    return f"{mm:02d}:{ss:02d}.{mmm:03d}"


def normalize_chinese_dialogue(text: str) -> str:
    """标准化对白标点并确保句末有合法终结符（对齐 ref-en.txt 5.4）。"""
    s = strip_pinyin(text).strip()
    if not s:
        return ""
    if s[-1] not in ("。", "？", "！", ".", "?", "!"):
        s += "。"
    return s


def build_asset_indexes(assets_doc: dict[str, Any]) -> tuple[dict[str, dict], dict[str, dict], dict[str, dict]]:
    char_idx: dict[str, dict] = {}
    for ch in assets_doc.get("characters", []):
        for k in (ch.get("id"), ch.get("short_code"), ch.get("name"), ch.get("at_tag")):
            if k:
                char_idx[str(k).lstrip("@#")] = ch

    scene_idx: dict[str, dict] = {}
    for sc in assets_doc.get("scenes", []):
        for k in (sc.get("id"), sc.get("name"), sc.get("at_tag")):
            if k:
                scene_idx[str(k).lstrip("@")] = sc

    prop_idx: dict[str, dict] = {}
    for pr in assets_doc.get("props", []):
        for k in (pr.get("id"), pr.get("name"), pr.get("at_tag")):
            if k:
                prop_idx[str(k).lstrip("@")] = pr

    return char_idx, scene_idx, prop_idx


def lint_english_body(
    sid: str,
    prompt_text: str,
    is_ref2va: bool,
    banned_names_re: re.Pattern[str] | None = None,
    is_3d_pet: bool = False,
) -> list[str]:
    """对最终编译生成的 MiniMax-H3 Prompt 执行官方合规扫描。"""
    errs: list[str] = []
    names_re = banned_names_re or BANNED_PROPER_NAMES_RE
    # 剥离合法的 <d>...</d> 与场景中引号内的可见汉字，检查剩余正文是否有中文泄漏
    no_d = D_BLOCK_RE.sub("<D_TAG>", prompt_text)
    no_visible_quotes = QUOTED_VISIBLE_TEXT_RE.sub("<VIS_TXT>", no_d)
    if CJK_RE.search(no_visible_quotes):
        leftovers = "".join(CJK_RE.findall(no_visible_quotes))[:24]
        errs.append(f"[{sid}] 英文提示词正文泄漏中文字符（仅允许 <d>...</d> 内出现中文）: {leftovers!r}")

    if names_re.search(no_d):
        m = names_re.search(no_d)
        errs.append(f"[{sid}] 提示词包含禁用角色专名 {m.group(0)!r}（须改用 <Subject N> 与通用外貌特征描述）。")

    if BANNED_EDIT_VERBS_RE.search(no_d):
        m = BANNED_EDIT_VERBS_RE.search(no_d)
        errs.append(f"[{sid}] 提示词包含禁用编辑触发动词 {m.group(0)!r}（ArcReel 规程禁止 modify/replace/remove/delete/extend）。")

    if is_3d_pet:
        m = UNSAFE_CHIBI_ARM_RE.search(no_d)
        if m:
            errs.append(
                f"[{sid}] 3D 萌宠短手防穿模违规：禁止出现 {m.group(0)!r}（请改用 'balanced atop head'、'hugging against chest' 或 'clamped in beak'）。"
            )

    if is_ref2va:
        # 检验官方六段式顺序及 retention_analysis 不含 (S1) 等说话人标记
        required_headers = (
            "subject_definitions:",
            "summary:",
            "retention_analysis:",
            "detailed_description:",
            "overall_soundscape:",
            "non_diegetic_music:",
        )
        last_pos = -1
        for hdr in required_headers:
            pos = prompt_text.find(hdr)
            if pos <= last_pos:
                errs.append(f"[{sid}] Ref2VA 缺少或乱序官方章节头 {hdr!r}")
                break
            last_pos = pos

        if "retention_analysis:" in prompt_text and "detailed_description:" in prompt_text:
            ret_block = prompt_text.split("retention_analysis:", 1)[1].split("detailed_description:", 1)[0]
            if re.search(r"\(S\d+\)", ret_block):
                errs.append(f"[{sid}] retention_analysis 违反官方 ref-en.txt 5.4 红线：禁止写入 (Sx) 编号。")
    else:
        for hdr in ("integrated_multimodal_description:", "overall_soundscape:", "non_diegetic_music:"):
            if hdr not in prompt_text:
                errs.append(f"[{sid}] I2VA/FL2VA 缺少官方章节头 {hdr!r}")

    return errs


def compile_ref2va_segment(
    seg: dict[str, Any],
    series_root: Path,
    char_idx: dict[str, dict],
    scene_idx: dict[str, dict],
    prop_idx: dict[str, dict],
    durations_map: dict[str, Any],
    staging_seg: dict[str, Any] | None,
    project_meta: dict[str, Any],
) -> tuple[list[str], list[str], dict[str, Any]]:
    errors: list[str] = []
    warnings: list[str] = []
    is_anime = bool(project_meta.get("_is_anime", False))
    is_3d_pet = bool(project_meta.get("_is_3d_pet", False))
    sid = seg["shot_id"]
    fps = int(seg.get("fps", 24))
    h3_frames = int(seg["h3_frames"])
    gen_dur_s = round(h3_frames / float(fps), 3)

    # 1. 场景单角度图唯一性检查
    scene_views = seg.get("scene_view_ids")
    if isinstance(scene_views, list) and len(scene_views) != 1:
        errors.append(f"[{sid}] Ref2VA 单任务只能绑定 1 张场景图，当前 scene_view_ids={scene_views}")
    scene_view_id = str(seg.get("scene_view_id") or seg.get("scene_id") or "").lstrip("@")
    if staging_seg and staging_seg.get("scene_view_id") and str(staging_seg["scene_view_id"]) != scene_view_id:
        errors.append(
            f"[{sid}] shotlist scene_view_id={scene_view_id!r} 与 01d_staging={staging_seg['scene_view_id']!r} 不一致。"
        )
    scene_obj = scene_idx.get(scene_view_id)
    if not scene_obj:
        errors.append(f"[{sid}] 未找到 scene_view_id={scene_view_id!r}。")
        return errors, warnings, {}

    # 2. 确定性构建 ref_images 与 <Subject N> 注册表
    ref_images_list: list[dict[str, Any]] = []
    subj_defs: list[str] = []
    ret_lines: list[str] = []

    char_subj_map: dict[str, str] = {}   # canonical char id -> "<Subject N>"
    char_pic_map: dict[str, str] = {}    # canonical char id -> "<Picture k>"
    prop_subj_map: dict[str, str] = {}
    subj_counter = 0
    pic_counter = 0

    use_face_plates = bool(seg.get("use_face_plates", False))
    char_ids = [str(c).lstrip("@#") for c in (seg.get("character_ids") or [])]

    # 先确定哪些角色是发言者，分配全局 (S1), (S2) ...（仅针对交由 H3 原生音频触发或画外声的角色）
    turns = seg.get("dialogue_turns") or []
    native_turns = [t for t in turns if not t.get("post_only", False)]
    speaker_sid_map: dict[str, str] = {}  # canonical char_id -> "(S1)"
    speaker_order: list[str] = []
    for t in native_turns:
        cid = str(t.get("speaker_key", "")).lstrip("@#")
        if cid and cid not in speaker_sid_map:
            idx = len(speaker_order) + 1
            speaker_sid_map[cid] = f"(S{idx})"
            speaker_order.append(cid)

    # 注册出镜角色 -> ref_image + <Subject N>
    subshots = seg.get("subshots") or []
    if not subshots:
        errors.append(f"[{sid}] 缺少 subshots 多子镜头数组。")
        return errors, warnings, {}

    # 预先统计每个主体出现在哪些 [Shot k]
    char_shot_appearances: dict[str, list[str]] = {cid: [] for cid in char_ids}
    prop_ids = [str(p).lstrip("@") for p in (seg.get("prop_ids") or [])]
    prop_shot_appearances: dict[str, list[str]] = {pid: [] for pid in prop_ids}

    for s_idx, ss in enumerate(subshots, start=1):
        shot_tag = f"[Shot {s_idx}]"
        on_screen_chars = [str(x).lstrip("@#") for x in (ss.get("on_screen_char_ids") or [])]
        for cid in on_screen_chars:
            if cid in char_shot_appearances:
                char_shot_appearances[cid].append(shot_tag)
            else:
                errors.append(f"[{sid}] {shot_tag} 出现了未在段落 character_ids 注册的演员 {cid!r}。")
        for pid in [str(x).lstrip("@") for x in (ss.get("on_screen_prop_ids") or [])]:
            if pid in prop_shot_appearances:
                prop_shot_appearances[pid].append(shot_tag)

    for cid in char_ids:
        ch = char_idx.get(cid)
        if not ch:
            errors.append(f"[{sid}] 角色 {cid!r} 未在 01c_assets 中定义。")
            continue
        # 选择正面锚点或胸上面部特写板
        rel_img = (
            ch.get("face_path_768x1344")
            if (use_face_plates and ch.get("face_path_768x1344"))
            else ch.get("front_path_768x1344")
        )
        if not rel_img or not (series_root / rel_img).exists():
            errors.append(f"[{sid}] 角色 {cid} 缺少有效 768x1344 资产图: {rel_img}")
            continue
        pic_counter += 1
        subj_counter += 1
        pic_tok = f"<Picture {pic_counter}>"
        subj_tok = f"<Subject {subj_counter}>"
        char_pic_map[cid] = pic_tok
        char_subj_map[cid] = subj_tok

        ref_images_list.append(
            {
                "slot": f"ref_image_{pic_counter - 1}",
                "picture_token": pic_tok,
                "asset_type": "character_face" if (use_face_plates and ch.get("face_path_768x1344")) else "character_front",
                "asset_id": ch["id"],
                "path_768x1344": rel_img,
            }
        )
        sx = speaker_sid_map.get(cid, "")
        sx_suffix = f" {sx}" if sx else ""
        generic_desc = ch.get("generic_desc_en", ch.get("appearance_en", "adult professional character"))
        apps = char_shot_appearances.get(cid) or ["[Shot 1]"]
        app_str = ", ".join(apps)
        if is_3d_pet:
            subj_defs.append(
                f"{subj_tok}{sx_suffix} is {generic_desc}, whose exact species silhouette, fur or feather palette, expressive eyes, and signature accessory match {pic_tok}."
            )
            ret_lines.append(
                f"{subj_tok} (appears in {app_str}): fully_preserved - stylized 3D CGI proportions, plush fur or feather shading, expressive eye highlights, and exact signature accessory from {pic_tok} remain strictly consistent across {app_str}."
            )
        else:
            subj_defs.append(f"{subj_tok}{sx_suffix} is {generic_desc}, whose exact face, hair, and wardrobe match {pic_tok}.")
            texture_clause = "crisp 2D cel-shaded linework" if is_anime else "skin microtexture"
            ret_lines.append(
                f"{subj_tok} (appears in {app_str}): fully_preserved - facial identity, hairstyle, {texture_clause}, and exact wardrobe from {pic_tok} remain strictly consistent across {app_str}."
            )

    # 注册出镜道具 -> ref_image + <Subject N>
    for pid in prop_ids:
        pr = prop_idx.get(pid)
        if not pr:
            errors.append(f"[{sid}] 道具 {pid!r} 未在 01c_assets 中定义。")
            continue
        rel_img = pr.get("path_768x1344")
        if not rel_img or not (series_root / rel_img).exists():
            errors.append(f"[{sid}] 道具 {pid} 缺少有效 768x1344 资产图: {rel_img}")
            continue
        pic_counter += 1
        subj_counter += 1
        pic_tok = f"<Picture {pic_counter}>"
        subj_tok = f"<Subject {subj_counter}>"
        prop_subj_map[pid] = subj_tok
        ref_images_list.append(
            {
                "slot": f"ref_image_{pic_counter - 1}",
                "picture_token": pic_tok,
                "asset_type": "prop",
                "asset_id": pr["id"],
                "path_768x1344": rel_img,
            }
        )
        phys_dim = pr.get("physical_dimensions_en", "compact realistic physical size")
        prop_desc = pr.get("appearance_en", "clean physical prop with no garbled text")
        subj_defs.append(f"{subj_tok} is the key prop from {pic_tok} ({phys_dim}): {prop_desc}.")
        apps = prop_shot_appearances.get(pid) or ["[Shot 1]"]
        app_str = ", ".join(apps)
        ret_lines.append(
            f"{subj_tok} (appears in {app_str}): fully_preserved - exact real-world scale ({phys_dim}), material finish, and clean surface details from {pic_tok} are preserved."
        )

    # 注册唯一场景背景 -> 1 张 ref_image + <Subject E>
    sc_rel = scene_obj.get("path_768x1344")
    if not sc_rel or not (series_root / sc_rel).exists():
        errors.append(f"[{sid}] 场景 {scene_view_id} 缺少有效 768x1344 空镜图: {sc_rel}")
        return errors, warnings, {}
    pic_counter += 1
    subj_counter += 1
    sc_pic_tok = f"<Picture {pic_counter}>"
    sc_subj_tok = f"<Subject {subj_counter}>"
    ref_images_list.append(
        {
            "slot": f"ref_image_{pic_counter - 1}",
            "picture_token": sc_pic_tok,
            "asset_type": "environment_single_angle",
            "asset_id": scene_obj["id"],
            "path_768x1344": sc_rel,
        }
    )
    sc_desc_en = scene_obj.get("spatial_en", "empty corporate architectural interior")
    env_type = str(scene_obj.get("environment_type", "")).strip().lower()
    _desc_low = sc_desc_en.lower()
    _outdoor_kw = (
        "savanna", "outdoor", "landscape", "canyon", "river", "sky", "meadow",
        "forest", "cliff", "desert", "beach", "mountain", "plain", "grassland",
        "wilderness", "courtyard", "street", "sunlit exterior",
    )
    _indoor_kw = (
        "office", "room", "apartment", "kitchen", "lobby", "interior",
        "hallway", "bedroom", "studio", "living room", "conference",
    )
    is_outdoor_env = (
        env_type == "outdoor"
        or bool(scene_obj.get("is_outdoor"))
        or (
            env_type != "indoor"
            and any(k in _desc_low for k in _outdoor_kw)
            and not any(k in _desc_low for k in _indoor_kw)
        )
    )
    all_shot_tags = ", ".join(f"[Shot {i}]" for i in range(1, len(subshots) + 1))
    if is_outdoor_env:
        subj_defs.append(
            f"{sc_subj_tok} is the wide open sunlit natural outdoor landscape environment defined by {sc_pic_tok}: {sc_desc_en}. "
            "Strictly 100% open-air sunlit exterior wilderness under wide natural open sky, rocky canyon terrain, dust trails, and savanna foliage."
        )
        ret_lines.append(
            f"{sc_subj_tok} (appears in {all_shot_tags}): fully_preserved - single-angle outdoor landscape horizon, open sky, terrain contours, boulders, acacia foliage, and natural sunlight direction from {sc_pic_tok} remain strictly locked outdoors."
        )
    else:
        subj_defs.append(
            f"{sc_subj_tok} is the empty architectural room setting and natural lighting environment defined by {sc_pic_tok}: {sc_desc_en}."
        )
        ret_lines.append(
            f"{sc_subj_tok} (appears in {all_shot_tags}): fully_preserved - single-angle architectural layout, wall finish, furniture positions, and side-key light direction from {sc_pic_tok} remain locked."
        )

    # 注册非画内人物的画外音 speaker (例如 LU_VO, WANG_VO) 以及所有 <Audio N>
    offscreen_speaker_desc: dict[str, str] = {}
    ref_audios_list: list[dict[str, Any]] = []
    audio_map: dict[str, str] = {}  # canonical char_id -> "<Audio M>"

    for a_idx, cid in enumerate(speaker_order, start=1):
        ch = char_idx.get(cid)
        if not ch:
            errors.append(f"[{sid}] 说话人 {cid!r} 未在 01c_assets 中定义。")
            continue
        voice_rel = ch.get("voice_seed_32k")
        if not voice_rel or not (series_root / voice_rel).exists():
            errors.append(f"[{sid}] 说话人 {cid} 缺少 32kHz Stereo 声纹种子: {voice_rel}")
            continue
        au_tok = f"<Audio {a_idx}>"
        sx = speaker_sid_map[cid]
        audio_map[cid] = au_tok
        ref_audios_list.append(
            {
                "slot": f"ref_audio_{a_idx - 1}",
                "audio_token": au_tok,
                "speaker_id": sx,
                "character_id": cid,
                "voice_seed_rel": voice_rel,
            }
        )
        if cid in char_subj_map:
            subj_defs.append(
                f"{au_tok} is the clean 32kHz voice-timbre reference for {char_subj_map[cid]} {sx}."
            )
            ret_lines.append(
                f"{au_tok}: reference - guides vocal timbre and natural pacing for {char_subj_map[cid]} without copying seed words."
            )
        else:
            vdesc = ch.get("offscreen_voice_desc_en", "an off-screen phone caller with a tense, urgent voice")
            offscreen_speaker_desc[cid] = vdesc
            subj_defs.append(
                f"{au_tok} is the 32kHz voice-timbre reference for {vdesc} {sx}."
            )
            ret_lines.append(
                f"{au_tok}: reference - guides off-screen vocal timbre and natural pacing without copying seed words."
            )

    # 3. 检查对白时序、Static Shot 特写约束，组装 detailed_description
    if is_3d_pet:
        default_lighting_lock = (
            "The video is in a Pixar-grade stylized 3D CGI cute pet animation style with soft tactile plush fur, "
            "rounded 3-head-tall chibi proportions, warm 45-degree sunlit studio global illumination, "
            "crisp eye catchlights, and zero 2D flat illustration look."
        )
    elif is_anime:
        default_lighting_lock = (
            "The video is in a 2D Neo-Guochao cel-shaded impasto anime style, lit by 45-degree warm vermilion lantern sidelight and cool lapis-blue rain shadow."
        )
    else:
        default_lighting_lock = (
            "The video is in a live-action vertical cinema drama style shot on ARRI Alexa Mini LF with 45-degree cool overcast window side-key lighting from screen-right and crisp eye catchlights."
        )
    lighting_lock_en = seg.get("lighting_lock_en", default_lighting_lock)
    shot_texts: list[str] = []
    turn_lookup = {int(t["turn_index"]): t for t in turns if "turn_index" in t}
    spoken_turn_indices_emitted: set[int] = set()

    for s_idx, ss in enumerate(subshots, start=1):
        t_cut = float(ss.get("start_s", 0.0))
        scale = str(ss.get("scale", "MCU")).upper()
        cam_en = ss.get("camera_motion_en", "The camera holds a static shot")
        vis_en = ss.get("visual_action_en", "")
        turn_indices = [int(x) for x in (ss.get("dialogue_turn_indices") or [])]

        # 检查有声近景/特写镜头是否错误使用了剧烈运镜
        has_onscreen_speech = any(
            turn_lookup.get(ti, {}).get("vocal_mode", "ON_SCREEN") == "ON_SCREEN"
            and not turn_lookup.get(ti, {}).get("post_only", False)
            for ti in turn_indices
        )
        if has_onscreen_speech and scale in ("CU", "MCU", "ECU"):
            if UNSAFE_CU_MOTION_RE.search(cam_en) or "static" not in cam_en.lower():
                errors.append(
                    f"[{sid}] [Shot {s_idx}] ({scale}) 为在画说话特写镜头，必须锁定 Static Shot（当前 camera_motion_en={cam_en!r}）。"
                )

        # 替换模板占位符 {{SUBJ:CID}}, {{PROP:PID}}, {{SCENE}}, {{SP:CID}} 等（如果有），同时拼接台词
        resolved_vis = vis_en
        for cid, stok in char_subj_map.items():
            resolved_vis = resolved_vis.replace(f"{{{{{cid}}}}}", stok)
        for pid, ptok in prop_subj_map.items():
            resolved_vis = resolved_vis.replace(f"{{{{{pid}}}}}", ptok)
        resolved_vis = resolved_vis.replace("{{SCENE}}", sc_subj_tok)

        # 生成标准 [Shot k] 前缀
        if s_idx == 1:
            prefix = f"[Shot 1] {resolved_vis.strip()}"
        else:
            prefix = f"[Shot {s_idx}] At {fmt_mm_ss_mmm(t_cut)}, {resolved_vis.strip()}"

        # 追加运镜（如未在 visual_action_en 内自然写出）
        if cam_en and cam_en.lower() not in resolved_vis.lower():
            prefix = prefix.rstrip(".") + f". {cam_en.rstrip('.')}."

        # 拼接本子镜头内激活的原生对白 / VO / 静默闭唇句
        speech_clauses: list[str] = []
        for ti in turn_indices:
            t_obj = turn_lookup.get(ti)
            if not t_obj:
                errors.append(f"[{sid}] [Shot {s_idx}] 引用了不存在的 dialogue_turn index={ti}")
                continue
            spoken_turn_indices_emitted.add(ti)
            if t_obj.get("post_only", False):
                continue
            cid = str(t_obj["speaker_key"]).lstrip("@#")
            sx = speaker_sid_map.get(cid, "(S1)")
            au = audio_map.get(cid, "<Audio 1>")
            vmode = t_obj.get("vocal_mode", "ON_SCREEN")
            line_clean = normalize_chinese_dialogue(t_obj["dialogue_zh"])
            delivery_en = t_obj.get("delivery_en", "with crisp, measured restraint")

            mouth_lock = "mouth/beak remains naturally closed" if is_3d_pet else "lips remain completely closed"
            if vmode == "VO_INNER":
                # 画中人物闭嘴 + off-screen voiceover
                s_ref = char_subj_map.get(cid, "the character")
                speech_clauses.append(
                    f"{s_ref} {sx} says in an off-screen voiceover ({delivery_en}, guided by {au}): "
                    f"<d>[Chinese] {line_clean}</d> while {s_ref}'s {mouth_lock}."
                )
            elif vmode == "OS_PHONE":
                # 不在画电话免提 / 画外人声
                s_ref = char_subj_map.get(cid) or offscreen_speaker_desc.get(cid, "the urgent off-screen caller")
                silent_onscreen = [
                    char_subj_map[c]
                    for c in (ss.get("on_screen_char_ids") or [])
                    if c in char_subj_map
                ]
                closed_clause = (
                    f" while {' and '.join(silent_onscreen)}'s {mouth_lock}"
                    if silent_onscreen
                    else ""
                )
                os_prefix = str(t_obj.get("os_channel_en") or "Through the phone speaker").rstrip(", ")
                speech_clauses.append(
                    f"{os_prefix}, {s_ref} {sx} says in an off-screen voiceover ({delivery_en}, guided by {au}): "
                    f"<d>[Chinese] {line_clean}</d>{closed_clause}."
                )
            else:
                # 在画开口说话
                s_ref = char_subj_map.get(cid, "<Subject 1>")
                if ss.get("continues_from_prev", False):
                    speech_clauses.append(
                        f"<scenetrans> {s_ref} {sx} continues seamlessly across the cut, saying ({delivery_en}, guided by {au}): "
                        f"<d>[Chinese] {line_clean}</d>"
                    )
                else:
                    speech_clauses.append(
                        f"{s_ref} {sx} speaks ({delivery_en}, guided by {au}): <d>[Chinese] {line_clean}</d>"
                    )

        # 若本子镜头无任何在画开口台词，显式锁定所有在画角色闭唇/闭喙（除非显式开启 allow_open_mouth_expression）
        allow_open_mouth = bool(ss.get("allow_open_mouth_expression", False))
        mouth_lock = "mouth/beak remains naturally closed" if is_3d_pet else "lips remain completely closed"
        on_screen_all = [char_subj_map[c] for c in (ss.get("on_screen_char_ids") or []) if c in char_subj_map]
        any_onscreen_speaker = {
            str(turn_lookup[ti]["speaker_key"]).lstrip("@#")
            for ti in turn_indices
            if ti in turn_lookup and turn_lookup[ti].get("vocal_mode", "ON_SCREEN") == "ON_SCREEN" and not turn_lookup[ti].get("post_only", False)
        }
        silent_listeners = [char_subj_map[c] for c in (ss.get("on_screen_char_ids") or []) if c in char_subj_map and c not in any_onscreen_speaker]
        if not allow_open_mouth:
            if silent_listeners and not any(turn_lookup.get(ti, {}).get("vocal_mode") in ("VO_INNER", "OS_PHONE") for ti in turn_indices):
                speech_clauses.append(
                    f"During this shot, {' and '.join(silent_listeners)}'s {mouth_lock}."
                )
            elif on_screen_all and not speech_clauses:
                speech_clauses.append(
                    f"{' and '.join(on_screen_all)}'s {mouth_lock} throughout this silent beat."
                )

        block_txt = prefix + (" " + " ".join(speech_clauses) if speech_clauses else "")
        shot_texts.append(block_txt)

    # 确认没有漏掉 dialogue_turns
    missing_turns = [int(t["turn_index"]) for t in turns if int(t["turn_index"]) not in spoken_turn_indices_emitted]
    if missing_turns:
        errors.append(f"[{sid}] 以下 dialogue_turns 未被任何子镜头认领: {missing_turns}")

    summary_prefix = "[reference generation + audio reference]" if ref_audios_list else "[reference generation]"
    summary_en = seg.get("summary_en", f"Vertical 9:16 multi-subshot drama scene set in {sc_subj_tok}.")

    default_soundscape = (
        "Warm cozy sunlit domestic interior room tone with playful tactile paw pats, soft fabric rustle, and crisp cartoon foley."
        if is_3d_pet
        else (
            "Clean antique wooden interior ambiance with subtle fabric rustle and crisp mechanical clicks."
            if is_anime
            else "Clean indoor corporate conference room tone with subtle clothing rustle and paper handling."
        )
    )
    h3_structured_prompt = (
        "subject_definitions:\n"
        + "\n".join(subj_defs)
        + "\n\nsummary:\n"
        + f"{summary_prefix} {summary_en}\n\n"
        + "retention_analysis:\n"
        + "\n".join(ret_lines)
        + "\n\ndetailed_description:\n"
        + lighting_lock_en.strip()
        + "\n"
        + "\n".join(shot_texts)
        + "\n\noverall_soundscape:\n"
        + seg.get("soundscape_en", default_soundscape).strip()
        + "\n\nnon_diegetic_music:\nN/A"
    )

    precision_mode = "INT8-ConvRot" if (len(char_ids) >= 2 or seg.get("force_int8_convrot", False)) else "NVFP4"
    compiled = _assemble_task_payload(
        seg, sid, fps, h3_frames, gen_dur_s, precision_mode, ref_images_list, ref_audios_list, h3_structured_prompt, durations_map, project_meta
    )
    return errors, warnings, compiled


def compile_fl2va_segment(
    seg: dict[str, Any],
    series_root: Path,
    char_idx: dict[str, dict],
    durations_map: dict[str, Any],
    project_meta: dict[str, Any],
) -> tuple[list[str], list[str], dict[str, Any]]:
    """按照 base-en.txt 规范编译 I2VA（单首帧）或 FL2VA（首尾双帧）三段式提示词。"""
    errors: list[str] = []
    warnings: list[str] = []
    is_anime = bool(project_meta.get("_is_anime", False))
    is_3d_pet = bool(project_meta.get("_is_3d_pet", False))
    sid = seg["shot_id"]
    fps = int(seg.get("fps", 24))
    h3_frames = int(seg["h3_frames"])
    gen_dur_s = round(h3_frames / float(fps), 3)

    f0_rel = seg.get("first_frame_rel")
    f_last_rel = seg.get("last_frame_rel")
    if not f0_rel or not (series_root / f0_rel).exists():
        errors.append(f"[{sid}] FL2VA/I2VA 缺少有效首帧 first_frame_rel={f0_rel!r}")
        return errors, warnings, {}

    ref_images_list: list[dict[str, Any]] = [
        {
            "slot": "ref_image_0",
            "picture_token": "<Picture 1>",
            "asset_type": "first_frame",
            "asset_id": f"{sid}_f0",
            "path_768x1344": f0_rel,
        }
    ]
    subshots = seg.get("subshots") or [{"visual_action_en": seg.get("motion_desc_en", ""), "dialogue_turn_indices": []}]
    if f_last_rel:
        if not (series_root / f_last_rel).exists():
            errors.append(f"[{sid}] 声明了 last_frame_rel={f_last_rel!r} 但文件不存在。")
            return errors, warnings, {}
        ref_images_list.append(
            {
                "slot": "ref_image_1",
                "picture_token": "<Picture 2>",
                "asset_type": "last_frame",
                "asset_id": f"{sid}_f_last",
                "path_768x1344": f_last_rel,
            }
        )
        n_shots = len(subshots)
        align_line = (
            f"How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; "
            f"Picture 2 (from Shot {n_shots}) aligns with the {gen_dur_s:.2f}-second mark of the target video."
        )
    else:
        align_line = (
            "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced."
        )

    # 如有声纹辅助（例如 SEG06 或 SEG09 免提电话）
    turns = seg.get("dialogue_turns") or []
    native_turns = [t for t in turns if not t.get("post_only", False)]
    ref_audios_list: list[dict[str, Any]] = []
    speaker_sid_map: dict[str, str] = {}
    for t in native_turns:
        cid = str(t["speaker_key"]).lstrip("@#")
        if cid not in speaker_sid_map:
            ch = char_idx.get(cid)
            if ch and ch.get("voice_seed_32k") and (series_root / ch["voice_seed_32k"]).exists():
                idx = len(ref_audios_list) + 1
                speaker_sid_map[cid] = f"(S{idx})"
                ref_audios_list.append(
                    {
                        "slot": f"ref_audio_{idx - 1}",
                        "audio_token": f"<Audio {idx}>",
                        "speaker_id": f"(S{idx})",
                        "character_id": cid,
                        "voice_seed_rel": ch["voice_seed_32k"],
                    }
                )

    turn_lookup = {int(t["turn_index"]): t for t in turns if "turn_index" in t}
    shot_lines: list[str] = []
    for s_idx, ss in enumerate(subshots, start=1):
        t_cut = float(ss.get("start_s", 0.0))
        motion_en = (ss.get("visual_action_en") or "").strip()
        cam_en = (ss.get("camera_motion_en") or "").strip()
        if is_3d_pet:
            style_prefix = "Pixar-grade stylized 3D CGI cute pet animation, soft tactile plush fur, cinematic"
        elif is_anime:
            style_prefix = "2D cel-shaded impasto anime, cinematic"
        else:
            style_prefix = "Live-action, cinematic"
        if s_idx == 1:
            line = f"[Shot 1] {style_prefix}, {motion_en}"
        else:
            line = f"[Shot {s_idx}] At {fmt_mm_ss_mmm(t_cut)}, {motion_en}"
        if cam_en and cam_en.lower() not in line.lower():
            line = line.rstrip(".") + f". {cam_en.rstrip('.')}."
        for ti in (ss.get("dialogue_turn_indices") or []):
            t_obj = turn_lookup.get(int(ti))
            if t_obj and not t_obj.get("post_only", False):
                cid = str(t_obj["speaker_key"]).lstrip("@#")
                sx = speaker_sid_map.get(cid, "(S1)")
                vmode = t_obj.get("vocal_mode", "ON_SCREEN")
                d_txt = normalize_chinese_dialogue(t_obj["dialogue_zh"])
                if vmode in ("VO_INNER", "OS_PHONE"):
                    os_via = str(t_obj.get("os_via_en") or "via phone speaker").strip()
                    line += f" An off-screen voice {sx} speaks {os_via}: <d>[Chinese] {d_txt}</d>"
                else:
                    line += f" The speaker {sx} says firmly: <d>[Chinese] {d_txt}</d>"
        shot_lines.append(line)

    default_fl_soundscape = (
        "Crisp bouncy cartoon foley impacts, playful paw taps, and warm sunlit home interior room tone."
        if is_3d_pet
        else (
            "Crisp antique bronze mechanism clicks and rain-lit wooden hall room tone."
            if is_anime
            else "Crisp tactile paper and metal badge impacts with clean indoor corporate room tone."
        )
    )
    h3_structured_prompt = (
        f"{align_line}\n\n"
        + "integrated_multimodal_description: "
        + " ".join(shot_lines)
        + "\n\noverall_soundscape: "
        + seg.get("soundscape_en", default_fl_soundscape).strip()
        + "\n\nnon_diegetic_music: N/A"
    )

    compiled = _assemble_task_payload(
        seg, sid, fps, h3_frames, gen_dur_s, "FP8_FL2VA", ref_images_list, ref_audios_list, h3_structured_prompt, durations_map, project_meta
    )
    return errors, warnings, compiled


def _assemble_task_payload(
    seg: dict[str, Any],
    sid: str,
    fps: int,
    h3_frames: int,
    gen_dur_s: float,
    precision_mode: str,
    ref_images: list[dict[str, Any]],
    ref_audios: list[dict[str, Any]],
    h3_structured_prompt: str,
    durations_map: dict[str, Any],
    project_meta: dict[str, Any],
) -> dict[str, Any]:
    turns = seg.get("dialogue_turns") or []
    all_text = "".join(t.get("dialogue_zh", "") for t in turns)
    cjk_chars = count_cjk_chars(all_text)
    tts_rec = durations_map.get(sid)
    tts_s = float(tts_rec.get("duration_s", 0.0)) if isinstance(tts_rec, dict) else float(tts_rec or 0.0)
    ep_dir = project_meta.get("episode_dir_name", "ep01_v3")
    return {
        "shot_id": sid,
        "shot_title": seg.get("shot_title", sid),
        "beat_tag": seg.get("beat_tag", ""),
        "segment_tier": seg.get("segment_tier", "NARRATIVE"),
        "scene_group": seg.get("scene_group", ""),
        "scene_view_id": seg.get("scene_view_id", ""),
        "subshot_count": len(seg.get("subshots") or []),
        "seed": int(seg.get("seed", 2026112000)),
        "g4_engine_tier": seg.get("g4_engine_tier", "H3_SINGULARITY_REF2VA"),
        "precision_mode": precision_mode,
        "use_face_plates": bool(seg.get("use_face_plates", False)),
        "latent_second_pass": bool(seg.get("latent_second_pass", False)),
        "disable_human_realism_lora": bool(project_meta.get("_is_3d_pet", False) or project_meta.get("_is_anime", False)),
        "bound_char_keys": [str(c).lstrip("@#") for c in (seg.get("character_ids") or [])],
        "width": int(seg.get("width", 768)),
        "height": int(seg.get("height", 1344)),
        "fps": fps,
        "frames": h3_frames,
        "gen_duration_s": gen_dur_s,
        "dialogue_cjk_chars": cjk_chars,
        "tts_duration_s": round(tts_s, 3),
        "ref_images": ref_images,
        "ref_audios": ref_audios,
        "first_frame_local": seg.get("first_frame_rel"),
        "last_frame_local": seg.get("last_frame_rel"),
        "dry_audio_local": tts_rec.get("path_rel") if isinstance(tts_rec, dict) else None,
        "l_cut_plan": seg.get("l_cut_plan"),
        "output_mp4_local": f"02_episodes/{ep_dir}/renders/{sid}.mp4",
        "av_latent_local": f"02_episodes/{ep_dir}/latents/{sid}.pt",
        "h3_structured_prompt": h3_structured_prompt,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="校验并编译 V3 官方 MiniMax-H3 六段式/三段式分镜工程")
    parser.add_argument("--series-root", required=True, type=Path, help="剧集根目录")
    parser.add_argument("--shotlist", required=True, type=Path, help="02_shotlist_epXX_v3.json 路径")
    parser.add_argument("--assets", required=True, type=Path, help="01c_assets_epXX_v3.json 路径")
    parser.add_argument("--staging", required=True, type=Path, help="01d_staging_epXX_v3.json 路径")
    parser.add_argument("--durations", type=Path, default=None, help="可选 TTS 实测 durations.json 路径")
    parser.add_argument("--out-batch", type=Path, default=None, help="输出 epXX_v3_g4_batch_config.json 路径")
    parser.add_argument("--out-checkpoint", type=Path, default=None, help="输出 epXX_v3_checkpoint.json 路径")
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()

    series_root = args.series_root.resolve()
    shotlist_doc = json.loads(args.shotlist.read_text(encoding="utf-8"))
    assets_doc = json.loads(args.assets.read_text(encoding="utf-8"))
    staging_doc = json.loads(args.staging.read_text(encoding="utf-8"))
    durations_map = json.loads(args.durations.read_text(encoding="utf-8")) if args.durations and args.durations.exists() else {}

    char_idx, scene_idx, prop_idx = build_asset_indexes(assets_doc)
    dynamic_names_re = build_banned_proper_names_re(assets_doc)
    staging_by_sid = {s["shot_id"]: s for s in (staging_doc.get("segment_staging") or [])}
    project_meta = dict(shotlist_doc.get("project_meta", {}))
    style_preset_low = str(assets_doc.get("style_preset_global", "")).lower()
    vstyle_low = str(project_meta.get("visual_style_mode", "")).lower()
    project_meta["_is_3d_pet"] = (
        any(k in style_preset_low for k in ("3d_pet", "3d pet", "pixar", "plush", "chibi 3d", "3d cgi"))
        or vstyle_low in ("3d_pet_cgi", "3d_pet", "3d_cgi")
    )
    project_meta["_is_anime"] = (
        not project_meta["_is_3d_pet"]
        and ("anime" in style_preset_low or vstyle_low in ("2d_anime", "anime", "3d_anime"))
    )

    all_errors: list[str] = []
    all_warnings: list[str] = []
    compiled_tasks: list[dict[str, Any]] = []

    for seg in shotlist_doc.get("segments", []):
        sid = seg.get("shot_id", "UNKNOWN")
        fps = int(seg.get("fps", 24))
        h3_frames = int(seg.get("h3_frames", 0))
        if not is_valid_h3_frames(h3_frames):
            all_errors.append(f"[{sid}] h3_frames={h3_frames} 不满足 F=17k+5 且 <=226")
            continue

        gen_dur_s = round(h3_frames / float(fps), 3)
        turns = seg.get("dialogue_turns") or []
        spoken_chars = count_cjk_chars("".join(t.get("dialogue_zh", "") for t in turns))
        tts_rec = durations_map.get(sid)
        tts_s = float(tts_rec.get("duration_s", 0.0)) if isinstance(tts_rec, dict) else float(tts_rec or 0.0)
        if spoken_chars > 0:
            min_by_chars = round(spoken_chars / 4.5 + 2.0, 2)
            if gen_dur_s < min_by_chars:
                all_errors.append(f"[{sid}] gen_dur_s={gen_dur_s}s < 字数下限 {min_by_chars}s ({spoken_chars} 字)")
        if tts_s > 0:
            if gen_dur_s < tts_s + 1.40:
                all_errors.append(f"[{sid}] gen_dur_s={gen_dur_s}s < tts_s + 1.40s ({tts_s + 1.40:.2f}s)")

        engine = seg.get("g4_engine_tier", "H3_SINGULARITY_REF2VA")
        if engine == "H3_FL2VA_I2V":
            errs, warns, task = compile_fl2va_segment(seg, series_root, char_idx, durations_map, project_meta)
        else:
            errs, warns, task = compile_ref2va_segment(
                seg, series_root, char_idx, scene_idx, prop_idx, durations_map, staging_by_sid.get(sid), project_meta
            )
        all_errors.extend(errs)
        all_warnings.extend(warns)
        if task:
            all_errors.extend(
                lint_english_body(
                    sid,
                    task["h3_structured_prompt"],
                    is_ref2va=(engine != "H3_FL2VA_I2V"),
                    banned_names_re=dynamic_names_re,
                    is_3d_pet=bool(project_meta.get("_is_3d_pet", False)),
                )
            )
            compiled_tasks.append(task)

    main_tasks = [t for t in compiled_tasks if not t["shot_id"].endswith("_ALT_B")]
    total_subshots = sum(t["subshot_count"] for t in main_tasks)
    main_dur = round(sum(t["gen_duration_s"] for t in main_tasks), 2)
    est_ccu = 0.0
    for t in compiled_tasks:
        if t["g4_engine_tier"] == "H3_FL2VA_I2V":
            est_ccu += 0.40
        else:
            est_ccu += 0.78 if t["precision_mode"] == "INT8-ConvRot" else 0.56
        if t.get("latent_second_pass"):
            est_ccu += 0.22
    est_ccu = round(est_ccu, 2)

    print(
        f"[CompileV3] Tasks={len(compiled_tasks)} (Main={len(main_tasks)}, Subshots={total_subshots}, "
        f"MainDur={main_dur}s, SecondPass={sum(1 for t in compiled_tasks if t.get('latent_second_pass'))}, EstCCU={est_ccu})"
    )
    for w in all_warnings:
        print(f"  [WARN] {w}")
    for e in all_errors:
        print(f"  [ERR]  {e}", file=sys.stderr)

    if all_errors:
        print(f"[FAIL] V3 校验未通过：{len(all_errors)} 处错误。", file=sys.stderr)
        return 1

    if not args.validate_only and args.out_batch:
        args.out_batch.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "schema_version": "H3_V3_OFFICIAL_REF_EN_6SEC",
            "series_title": project_meta.get("series_title"),
            "episode": project_meta.get("episode", "1_v3"),
            "episode_title": project_meta.get("episode_title"),
            "models": {
                "singularity_ref2va": "Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8.safetensors",
                "fl2va_i2v": "minimax_h3_fl2va_pruned_fp8_scaled.safetensors",
                "clip": "qwen3vl_32b_heretic_minimax_h3_nvfp4.safetensors",
                "disable_human_realism_lora": bool(project_meta.get("_is_3d_pet", False) or project_meta.get("_is_anime", False)),
            },
            "summary": {
                "total_tasks": len(compiled_tasks),
                "main_segments": len(main_tasks),
                "total_subshots": total_subshots,
                "main_duration_s": main_dur,
                "estimated_g4_ccu": est_ccu,
                "latent_second_pass_tasks": [t["shot_id"] for t in compiled_tasks if t.get("latent_second_pass")],
                "int8_convrot_tasks": sum(1 for t in compiled_tasks if t["precision_mode"] == "INT8-ConvRot"),
                "nvfp4_tasks": sum(1 for t in compiled_tasks if t["precision_mode"] == "NVFP4"),
            },
            "tasks": compiled_tasks,
        }
        args.out_batch.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] 已写入 V3 G4 批处理配置: {args.out_batch}")

    if not args.validate_only and args.out_checkpoint:
        args.out_checkpoint.parent.mkdir(parents=True, exist_ok=True)
        prev_ckpt_doc: dict[str, Any] = {}
        if args.out_checkpoint.exists():
            try:
                prev_ckpt_doc = json.loads(args.out_checkpoint.read_text(encoding="utf-8"))
            except Exception:
                prev_ckpt_doc = {}
        prev_tasks = prev_ckpt_doc.get("tasks") or {}

        ckpt_tasks: dict[str, dict[str, Any]] = {}
        for t in compiled_tasks:
            sid = t["shot_id"]
            old = prev_tasks.get(sid) if isinstance(prev_tasks.get(sid), dict) else {}
            old_status = old.get("status")
            ckpt_tasks[sid] = {
                "status": old_status if old_status and old_status != "PENDING" else "READY_FOR_G4",
                "engine": t["g4_engine_tier"],
                "precision": t["precision_mode"],
                "frames": t["frames"],
                "latent_second_pass": t["latent_second_pass"],
                "output_mp4_local": t["output_mp4_local"],
                "attempts": int(old.get("attempts") or 0),
                "adopted_duration_s": old.get("adopted_duration_s", t["gen_duration_s"]),
                "ccu_spent": float(old.get("ccu_spent") or 0.0),
                "last_reroll_reason": old.get("last_reroll_reason"),
                "reroll_history": list(old.get("reroll_history") or []),
            }

        ckpt = {
            "schema_version": "EP01_V3_CHECKPOINT",
            "episode": project_meta.get("episode", "1_v3"),
            "status": prev_ckpt_doc.get("status") or "PREFLIGHT_COMPILED_0_CCU",
            "reroll_reason_enum": VALID_REROLL_REASONS,
            "tasks": ckpt_tasks,
        }
        args.out_checkpoint.write_text(json.dumps(ckpt, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] 已写入 V3 断点账本（含良率遥测字段）: {args.out_checkpoint}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
''',

    "scripts/download_fonts.py": r'''#!/usr/bin/env python3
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
''',

    "scripts/generate_tts.py": r'''#!/usr/bin/env python3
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
''',

    "scripts/make_contact_sheet.py": r'''#!/usr/bin/env python3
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
''',

    "scripts/manage_continuity_and_assembly_qa.py": r'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
长篇连更跨集连续性交接账本与整集顺片双层总审工具（0 CCU 本地执行）。

子命令:
1. export-handover: 读取本集 01d_staging、01c_assets、可选分镜表/断点账本/信息差配置，
   更新 <SERIES_DIR>/00_docs/continuity_ledger.json（实现新衍生资产回库、下集衔接末态
   与良率遥测归档），并可选导出单集 epXX_handover.json。
2. assembly-strip: 读取终混成片 MP4（及可选分镜表、SRT、资产表），在所有拼接切点前后
   ±0.12s 抽帧并计算同场亮度跳变，生成 assembly_cut_pairs.png 与含 honest audit_coverage
   清单的 assembly_preflight.json，供 @qa-verifier 执行 Stage 5 整集顺片双层分级总审。
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont, ImageStat

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_FONT = REPO_ROOT / "assets" / "fonts" / "LXGWWenKaiGB-Regular.ttf"


def load_font(font_path: Path, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if font_path.exists():
        try:
            return ImageFont.truetype(str(font_path), size=size)
        except OSError:
            pass
    return ImageFont.load_default()


def normalize_ep_key(raw_ep: str) -> str:
    s = str(raw_ep).strip()
    if s.isdigit():
        return f"ep{int(s):02d}"
    return s if s.lower().startswith("ep") else f"ep{s}"


def aggregate_checkpoint_yield(ckpt_doc: dict[str, Any] | None) -> dict[str, Any]:
    """统计单集断点账本中的重抽次数、归因分布、实际算力消耗与采用总时长。"""
    if not ckpt_doc:
        return {"available": False}
    tasks = ckpt_doc.get("tasks") or ckpt_doc.get("shots") or {}
    total_tasks = len(tasks)
    total_attempts = 0
    rerolled_tasks = 0
    reroll_reasons: dict[str, int] = {}
    ccu_spent = 0.0
    adopted_dur = 0.0

    for rec in tasks.values():
        if not isinstance(rec, dict):
            continue
        attempts = int(rec.get("attempts") or 1)
        total_attempts += attempts
        hist = rec.get("reroll_history") or []
        reason = rec.get("last_reroll_reason")
        if attempts > 1 or hist:
            rerolled_tasks += 1
        if hist and isinstance(hist, list):
            for h in hist:
                r = str(h.get("reason") or "OTHER") if isinstance(h, dict) else str(h)
                reroll_reasons[r] = reroll_reasons.get(r, 0) + 1
        elif reason:
            r = str(reason)
            reroll_reasons[r] = reroll_reasons.get(r, 0) + 1

        ccu_spent += float(rec.get("ccu_spent") or 0.0)
        if rec.get("adopted_duration_s") is not None:
            adopted_dur += float(rec["adopted_duration_s"])
        elif rec.get("frames"):
            adopted_dur += float(rec["frames"]) / 24.0

    return {
        "available": True,
        "total_tasks": total_tasks,
        "total_attempts": total_attempts,
        "rerolled_tasks_count": rerolled_tasks,
        "reroll_reasons_breakdown": reroll_reasons,
        "total_ccu_spent": round(ccu_spent, 2),
        "adopted_durations_s": round(adopted_dur, 2),
    }


def extract_cliffhanger(shotlist_doc: dict[str, Any] | None, final_seg_staging: dict[str, Any] | None) -> dict[str, Any]:
    """从分镜末段与站位末态提取结尾悬念尾钩与未决事实。"""
    summary = (final_seg_staging or {}).get("locked_end_state", {}).get("summary_zh", "")
    last_shot_id = (final_seg_staging or {}).get("shot_id", "")
    beat_tag = ""
    hook_lines: list[str] = []

    if shotlist_doc:
        items = [s for s in (shotlist_doc.get("segments") or shotlist_doc.get("shots") or []) if not s.get("shot_id", "").endswith("_ALT_B")]
        if items:
            tail = items[-1]
            last_shot_id = tail.get("shot_id", last_shot_id)
            beat_tag = str(tail.get("beat_tag") or tail.get("narrative_beat") or "")
            for turn in tail.get("dialogue_turns") or []:
                line = str(turn.get("dialogue_zh") or "").strip()
                if line:
                    hook_lines.append(f"{turn.get('speaker', '?')}: {line}")

    return {
        "shot_id": last_shot_id,
        "beat_tag": beat_tag or "CLIFFHANGER",
        "visual_end_summary": summary,
        "dialogue_hook": hook_lines,
        "open_questions": ["UNRESOLVED_FACT_DO_NOT_ASSUME"],
    }


def run_export_handover(args: argparse.Namespace) -> int:
    staging_doc = json.loads(args.staging.read_text(encoding="utf-8"))
    assets_doc = json.loads(args.assets.read_text(encoding="utf-8"))
    shotlist_doc = json.loads(args.shotlist.read_text(encoding="utf-8")) if args.shotlist and args.shotlist.exists() else None
    ckpt_doc = json.loads(args.checkpoint.read_text(encoding="utf-8")) if args.checkpoint and args.checkpoint.exists() else None
    know_doc = json.loads(args.knowledge_json.read_text(encoding="utf-8")) if args.knowledge_json and args.knowledge_json.exists() else {}

    ep_key = normalize_ep_key(args.episode)
    segments = [s for s in (staging_doc.get("segment_staging") or []) if not s.get("is_alt_variant", False)]
    if not segments:
        print("[ERR] 01d_staging 中未找到任何有效非变体分镜段落。", file=sys.stderr)
        return 1

    final_end_by_scene: dict[str, dict[str, Any]] = {}
    last_actor_appearance: dict[str, str] = {}
    for seg in segments:
        sc_group = str(seg.get("scene_group") or "DEFAULT_SCENE")
        final_end_by_scene[sc_group] = {
            "last_shot_id": seg.get("shot_id"),
            "scene_view_id": seg.get("scene_view_id"),
            "locked_end_state": seg.get("locked_end_state") or {},
        }
        for aid in (seg.get("staged_actors") or {}).keys():
            clean_aid = str(aid).lstrip("@#")
            # 记录角色最后一次出镜使用的形象 ID（基础或衍生态）
            last_actor_appearance[clean_aid] = clean_aid

    last_seg = segments[-1]
    episode_final_segment = {
        "shot_id": last_seg.get("shot_id"),
        "scene_group": last_seg.get("scene_group"),
        "scene_view_id": last_seg.get("scene_view_id"),
        "locked_end_state": last_seg.get("locked_end_state") or {},
    }

    # 识别本集末处于外观衍生态的角色（用于提示下一集接戏衣服/状态）
    parent_by_deriv: dict[str, str] = {}
    for ch in assets_doc.get("characters", []):
        cid = str(ch.get("id", "")).lstrip("@#")
        pid = ch.get("parent_id")
        if ch.get("is_derivative") and pid:
            parent_by_deriv[cid] = str(pid).lstrip("@#")

    active_variants: dict[str, str] = {}
    for aid in reversed(list(last_actor_appearance.keys())):
        if aid in parent_by_deriv:
            parent_id = parent_by_deriv[aid]
            active_variants.setdefault(parent_id, aid)

    # 汇总最新道具状态与物理尺寸
    merged_props_loc: dict[str, str] = {}
    for sc_info in final_end_by_scene.values():
        props_map = (sc_info.get("locked_end_state") or {}).get("props_location") or {}
        for k, v in props_map.items():
            merged_props_loc[str(k)] = str(v)

    prop_final_registry: list[dict[str, Any]] = []
    for pr in assets_doc.get("props", []):
        pid = str(pr.get("id") or pr.get("name") or "")
        short_key = pid.replace("PROP_", "")
        loc_val = merged_props_loc.get(pid) or merged_props_loc.get(short_key) or "SEE_SCENE_STATE"
        prop_final_registry.append(
            {
                "id": pid,
                "name": pr.get("name"),
                "physical_dimensions": pr.get("physical_dimensions"),
                "final_location_or_state": loc_val,
            }
        )

    # 构建角色认知/秘密信息差矩阵
    knowledge_matrix = know_doc.get("knowledge_state_matrix") or (shotlist_doc or {}).get("continuity_notes", {}).get("knowledge_state_matrix")
    if not knowledge_matrix:
        knowledge_matrix = {
            str(ch.get("id")): {
                "name": ch.get("name"),
                "known_facts": [],
                "unknown_secrets": [],
                "emotional_stance": ch.get("role", ""),
            }
            for ch in assets_doc.get("characters", [])
            if not ch.get("is_derivative")
        }

    cliffhanger = extract_cliffhanger(shotlist_doc, last_seg)
    if know_doc.get("open_questions"):
        cliffhanger["open_questions"] = list(know_doc["open_questions"])

    handover_record = {
        "episode": ep_key,
        "episode_title": staging_doc.get("episode_title") or (shotlist_doc or {}).get("project_meta", {}).get("episode_title"),
        "updated_at": dt.datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "final_end_state_by_scene": final_end_by_scene,
        "episode_final_segment": episode_final_segment,
        "active_character_variants": active_variants,
        "prop_final_registry": prop_final_registry,
        "knowledge_state_matrix": knowledge_matrix,
        "unresolved_cliffhanger": cliffhanger,
        "yield_telemetry": aggregate_checkpoint_yield(ckpt_doc),
    }

    # 读取并回写总台账 continuity_ledger.json（新资产自动回库）
    if args.ledger.exists():
        ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
    else:
        ledger = {
            "schema_version": "SERIES_CONTINUITY_LEDGER_V1",
            "series_title": staging_doc.get("series_title") or assets_doc.get("series_title") or "Untitled",
            "master_asset_catalog": {"characters": {}, "derivatives": {}, "scenes": {}, "props": {}},
            "episodes": {},
        }

    catalog = ledger.setdefault("master_asset_catalog", {"characters": {}, "derivatives": {}, "scenes": {}, "props": {}})
    for ch in assets_doc.get("characters", []):
        cid = str(ch.get("id", "")).lstrip("@#")
        bucket = "derivatives" if ch.get("is_derivative") else "characters"
        catalog.setdefault(bucket, {})[cid] = {
            "name": ch.get("name"),
            "parent_id": ch.get("parent_id"),
            "front_path": ch.get("front_path_768x1344") or ch.get("image_path"),
            "face_path": ch.get("face_path_768x1344"),
            "last_seen_episode": ep_key,
        }
    for sc in assets_doc.get("scenes", []):
        sid = str(sc.get("id", "")).lstrip("@")
        catalog.setdefault("scenes", {})[sid] = {
            "name": sc.get("name"),
            "image_path": sc.get("image_path_768x1344") or sc.get("image_path"),
            "last_seen_episode": ep_key,
        }
    for pr in assets_doc.get("props", []):
        pid = str(pr.get("id", "")).lstrip("@")
        catalog.setdefault("props", {})[pid] = {
            "name": pr.get("name"),
            "physical_dimensions": pr.get("physical_dimensions"),
            "image_path": pr.get("image_path_768x1344") or pr.get("image_path"),
            "last_seen_episode": ep_key,
        }

    ledger["updated_at"] = dt.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    ledger.setdefault("episodes", {})[ep_key] = handover_record

    args.ledger.parent.mkdir(parents=True, exist_ok=True)
    args.ledger.write_text(json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[OK] 已更新跨集连续性交接台账（含新资产回库与良率统计）: {args.ledger}")

    if args.out_handover:
        args.out_handover.parent.mkdir(parents=True, exist_ok=True)
        args.out_handover.write_text(json.dumps(handover_record, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] 已另存单集交接快照: {args.out_handover}")

    return 0


def probe_mp4(path: Path) -> dict[str, Any]:
    cmd = ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", str(path)]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    data = json.loads(proc.stdout)
    v = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    a = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = float(data.get("format", {}).get("duration") or (v or {}).get("duration") or 0.0)
    return {
        "width": int((v or {}).get("width") or 0),
        "height": int((v or {}).get("height") or 0),
        "r_frame_rate": (v or {}).get("r_frame_rate"),
        "duration_s": round(dur, 3),
        "has_audio": a is not None,
    }


def extract_cut_specs(
    shotlist_path: Path | None, cut_times_arg: str | None, total_dur_s: float
) -> list[dict[str, Any]]:
    """计算成片中每个有效切点的精确时间戳与前后段落名。"""
    if cut_times_arg:
        specs = []
        for idx, token in enumerate(cut_times_arg.split(","), 1):
            t_str = token.strip()
            if not t_str:
                continue
            t_val = float(t_str)
            if 0.25 < t_val < total_dur_s - 0.25:
                specs.append({"cut_index": idx, "time_s": round(t_val, 3), "transition": f"Cut_{idx:02d}", "same_scene": False})
        return specs

    if not shotlist_path or not shotlist_path.exists():
        # 兜底：若未传分镜或时间点，则按每 5 秒均匀抽查切点参考
        specs = []
        t = 5.0
        idx = 1
        while t < total_dur_s - 0.5:
            specs.append({"cut_index": idx, "time_s": round(t, 3), "transition": f"Sample_{t:.1f}s", "same_scene": False})
            t += 5.0
            idx += 1
        return specs

    sl = json.loads(shotlist_path.read_text(encoding="utf-8"))
    items = [
        s for s in (sl.get("segments") or sl.get("shots") or []) if not str(s.get("shot_id", "")).endswith("_ALT_B")
    ]
    raw_durs: list[tuple[str, float, str]] = []
    for s in items:
        sid = str(s.get("shot_id") or "")
        sc = str(s.get("scene_group") or s.get("scene_id") or s.get("location") or "")
        dur = s.get("adopted_duration_s") or s.get("gen_duration_s") or s.get("duration_sec") or s.get("duration_target_s")
        if dur is None and s.get("h3_frames"):
            dur = float(s["h3_frames"]) / float(s.get("fps") or 24.0)
        if dur is None and isinstance(s.get("meta"), dict):
            dur = s["meta"].get("duration_sec")
        raw_durs.append((sid, max(0.5, float(dur or 5.0)), sc))

    sum_raw = sum(d for _, d, _ in raw_durs)
    scale = (total_dur_s / sum_raw) if sum_raw > 0 else 1.0

    cuts: list[dict[str, Any]] = []
    acc = 0.0
    for i in range(len(raw_durs) - 1):
        sid_a, d_a, sc_a = raw_durs[i]
        sid_b, _, sc_b = raw_durs[i + 1]
        acc += d_a * scale
        if 0.25 < acc < total_dur_s - 0.25:
            cuts.append(
                {
                    "cut_index": len(cuts) + 1,
                    "time_s": round(acc, 3),
                    "transition": f"{sid_a} -> {sid_b}",
                    "same_scene": bool(sc_a and sc_b and sc_a == sc_b),
                }
            )
    return cuts


def extract_frame_at(mp4: Path, t_sec: float, out_png: Path) -> bool:
    cmd = ["ffmpeg", "-y", "-ss", f"{max(0.0, t_sec):.3f}", "-i", str(mp4), "-frames:v", "1", "-q:v", "2", str(out_png)]
    proc = subprocess.run(cmd, capture_output=True)
    return proc.returncode == 0 and out_png.exists()


def audit_srt_text(srt_path: Path, assets_doc: dict[str, Any] | None) -> dict[str, Any]:
    """检查 SRT 字幕密度（CPS）、台词空档 (>12s) 及注册角色人名一致度。"""
    raw = srt_path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    blocks = [b.strip() for b in re.split(r"\n{2,}", raw) if b.strip()]
    time_re = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})")

    def to_sec(m: re.Match[str], grp_offset: int) -> float:
        h, mn, s, ms = (int(m.group(grp_offset + k)) for k in range(4))
        return h * 3600 + mn * 60 + s + ms / 1000.0

    cues: list[dict[str, Any]] = []
    max_cps = 0.0
    fast_cues: list[str] = []
    all_text_lines: list[str] = []

    for blk in blocks:
        lines = blk.splitlines()
        t_line_idx = next((i for i, l in enumerate(lines) if "-->" in l), -1)
        if t_line_idx < 0:
            continue
        m = time_re.search(lines[t_line_idx])
        if not m:
            continue
        st = to_sec(m, 1)
        ed = to_sec(m, 5)
        dur = max(0.1, ed - st)
        txt = " ".join(l.strip() for l in lines[t_line_idx + 1 :] if l.strip())
        char_cnt = len(re.sub(r"\s+", "", txt))
        cps = round(char_cnt / dur, 2)
        if cps > max_cps:
            max_cps = cps
        if cps > 18.0:
            fast_cues.append(f"{st:.1f}s ({cps} cps): {txt[:20]}")
        cues.append({"start": st, "end": ed, "cps": cps, "text": txt})
        all_text_lines.append(txt)

    max_gap_s = 0.0
    gap_warnings: list[str] = []
    for i in range(1, len(cues)):
        gap = cues[i]["start"] - cues[i - 1]["end"]
        if gap > max_gap_s:
            max_gap_s = gap
        if gap > 12.0:
            gap_warnings.append(f"{cues[i-1]['end']:.1f}s->{cues[i]['start']:.1f}s ({gap:.1f}s 无台词空档)")

    # 提取 01c_assets 注册人名，统计出现次数并检测常见同形漏字
    char_hits: dict[str, int] = {}
    if assets_doc:
        full_sub = "\n".join(all_text_lines)
        for ch in assets_doc.get("characters", []):
            name = re.sub(r"（.*?）|\(.*?\)", "", str(ch.get("name") or "")).strip()
            if len(name) >= 2:
                char_hits[name] = full_sub.count(name)

    return {
        "cue_count": len(cues),
        "max_cps": max_cps,
        "fast_cues_over_18cps": fast_cues[:10],
        "max_dialogue_gap_s": round(max_gap_s, 2),
        "long_silence_gaps": gap_warnings,
        "registered_name_mentions": char_hits,
    }


def run_assembly_strip(args: argparse.Namespace) -> int:
    mp4 = args.master_mp4
    if not mp4.exists():
        print(f"[ERR] 未找到成片 MP4: {mp4}", file=sys.stderr)
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    metrics = probe_mp4(mp4)
    cut_specs = extract_cut_specs(args.shotlist, args.cut_times, metrics["duration_s"])
    if not cut_specs:
        print("[WARN] 未计算到内部切点，按中点生成 1 组对比参考。")
        cut_specs = [{"cut_index": 1, "time_s": round(metrics["duration_s"] * 0.5, 3), "transition": "Midpoint", "same_scene": False}]

    cell_w, cell_h = 270, 480
    cols = 4  # 每行放 2 组切点对 (Left Outgoing + Right Incoming)
    pair_gap = 10
    block_gap = 28
    rows = (len(cut_specs) + 1) // 2
    pair_w = cell_w * 2 + pair_gap
    header_h = 84
    row_h = cell_h + 64
    canvas_w = 32 * 2 + pair_w * 2 + block_gap
    canvas_h = header_h + rows * row_h + 24

    sheet = Image.new("RGB", (canvas_w, canvas_h), (14, 16, 22))
    draw = ImageDraw.Draw(sheet)
    f_title = load_font(DEFAULT_FONT, 24)
    f_sub = load_font(DEFAULT_FONT, 15)

    draw.text((32, 18), f"Stage 5 整集顺片切点跨镜审看条图 · {mp4.name}", fill=(242, 246, 255), font=f_title)
    draw.text(
        (32, 50),
        f"{metrics['width']}x{metrics['height']} | {metrics['duration_s']}s | 共核验 {len(cut_specs)} 处切点（左=-0.12s出画, 右=+0.12s入画）",
        fill=(146, 204, 255),
        font=f_sub,
    )

    cut_reports: list[dict[str, Any]] = []
    with tempfile.TemporaryDirectory() as tmp_d:
        tmp_dir = Path(tmp_d)
        for idx, spec in enumerate(cut_specs):
            t_cut = spec["time_s"]
            f_out = tmp_dir / f"cut_{idx}_out.png"
            f_in = tmp_dir / f"cut_{idx}_in.png"
            ok_out = extract_frame_at(mp4, max(0.05, t_cut - 0.12), f_out)
            ok_in = extract_frame_at(mp4, min(metrics["duration_s"] - 0.05, t_cut + 0.12), f_in)
            if not (ok_out and ok_in):
                continue

            with Image.open(f_out) as im_a, Image.open(f_in) as im_b:
                rgb_a = im_a.convert("RGB")
                rgb_b = im_b.convert("RGB")
                luma_a = sum(ImageStat.Stat(rgb_a).mean) / 3.0
                luma_b = sum(ImageStat.Stat(rgb_b).mean) / 3.0
                luma_delta = round(abs(luma_a - luma_b), 2)

                thumb_a = rgb_a.resize((cell_w, cell_h), Image.Resampling.LANCZOS)
                thumb_b = rgb_b.resize((cell_w, cell_h), Image.Resampling.LANCZOS)

            r_i, c_i = divmod(idx, 2)
            x0 = 32 + c_i * (pair_w + block_gap)
            y0 = header_h + r_i * row_h

            sheet.paste(thumb_a, (x0, y0 + 28))
            sheet.paste(thumb_b, (x0 + cell_w + pair_gap, y0 + 28))
            # 切点中心红线提示
            cx = x0 + cell_w + pair_gap // 2
            draw.line([(cx, y0 + 28), (cx, y0 + 28 + cell_h)], fill=(255, 86, 86), width=3)

            warn_jump = spec["same_scene"] and luma_delta > 28.0
            badge_col = (255, 110, 110) if warn_jump else (130, 238, 175)
            lbl = f"#{spec['cut_index']:02d} @{t_cut:.2f}s | {spec['transition']} | ΔLuma={luma_delta}"
            if warn_jump:
                lbl += " [同场光色跳变!]"
            draw.text((x0, y0 + 4), lbl[:56], fill=badge_col, font=f_sub)

            cut_reports.append(
                {
                    "cut_index": spec["cut_index"],
                    "time_s": t_cut,
                    "transition": spec["transition"],
                    "same_scene": spec["same_scene"],
                    "luma_delta": luma_delta,
                    "same_scene_luma_warning": warn_jump,
                }
            )

    strip_png = args.out_dir / "assembly_cut_pairs.png"
    sheet.save(strip_png)

    assets_doc = json.loads(args.assets.read_text(encoding="utf-8")) if args.assets and args.assets.exists() else None
    srt_audit = audit_srt_text(args.srt, assets_doc) if args.srt and args.srt.exists() else None

    report = {
        "master_mp4": str(mp4),
        "video_metrics": metrics,
        "cuts_evaluated": len(cut_reports),
        "same_scene_luma_warnings": [c for c in cut_reports if c["same_scene_luma_warning"]],
        "cut_pairs": cut_reports,
        "subtitle_audit": srt_audit,
        "assembly_strip_png": str(strip_png),
        "audit_coverage": {
            "measured_automatically": [
                "ffprobe_resolution_fps_duration_audio_stream",
                "cut_boundary_frame_pair_extraction",
                "same_scene_luma_delta_threshold_28",
                "srt_cps_and_silence_gap" if srt_audit else "srt_not_provided_unverified",
            ],
            "unverified_requires_vlm_or_human_watch": [
                "subjective_audio_listening_pop_or_bgm_ducking",
                "character_motivation_and_emotional_arc_continuity",
                "action_completion_across_cut_requiring_motion_vision",
            ],
        },
    }
    preflight_path = args.out_dir / "assembly_preflight.json"
    preflight_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"[OK] 已生成整集顺片切点条图: {strip_png}")
    print(f"[OK] 已写入整集总审预检报告: {preflight_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="长篇连更跨集连续性交接与 Stage 5 顺片双层总审工具")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_exp = sub.add_parser("export-handover", help="导出本集末态交接并回写 continuity_ledger.json")
    p_exp.add_argument("--episode", required=True, help="集数标识（如 1 / ep01 / ep01_v3）")
    p_exp.add_argument("--staging", required=True, type=Path, help="01d_staging_epXX*.json")
    p_exp.add_argument("--assets", required=True, type=Path, help="01c_assets_epXX*.json")
    p_exp.add_argument("--shotlist", type=Path, default=None, help="可选 02_shotlist_epXX*.json")
    p_exp.add_argument("--checkpoint", type=Path, default=None, help="可选 epXX*_checkpoint.json")
    p_exp.add_argument("--knowledge-json", type=Path, default=None, help="可选角色秘密信息差与未决事实 JSON")
    p_exp.add_argument("--ledger", required=True, type=Path, help="输出剧集总连续性台账 continuity_ledger.json")
    p_exp.add_argument("--out-handover", type=Path, default=None, help="可选单独导出的本集交接快照 JSON")

    p_asm = sub.add_parser("assembly-strip", help="抽取整集顺片切点帧对并输出预检报告")
    p_asm.add_argument("--master-mp4", required=True, type=Path, help="终混成片 MP4")
    p_asm.add_argument("--shotlist", type=Path, default=None, help="可选分镜 JSON（自动计算切点）")
    p_asm.add_argument("--cut-times", default="", help="可选手动逗号分隔切点秒数（覆盖 shotlist）")
    p_asm.add_argument("--srt", type=Path, default=None, help="可选 SRT 字幕路径")
    p_asm.add_argument("--assets", type=Path, default=None, help="可选 01c_assets*.json")
    p_asm.add_argument("--out-dir", required=True, type=Path, help="输出目录")

    args = parser.parse_args()
    if args.cmd == "export-handover":
        return run_export_handover(args)
    if args.cmd == "assembly-strip":
        return run_assembly_strip(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
''',

    "scripts/pet_consistency_audit.py": r'''#!/usr/bin/env python3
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
''',

    "scripts/render_intro_outro.py": r'''#!/usr/bin/env python3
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
''',

    "scripts/sync_studio_scaffold.py": '#!/usr/bin/env python3\n# -*- coding: utf-8 -*-\n"""\nAntigravity 短剧制片厂脚手架自动同步与“自我进化”校验工具。\n\n功能：\n1. --sync（默认）: 扫描当前仓库内 AGENTS.md、.agents/、scripts/*.py、.env.example，\n   无损保留 setup_antigravity_studio.py 中的 workspace/* 种子模板，\n   全量重写 FILES 字典，并执行往返一致性校验与全量 py_compile。\n2. --check: 只读校验 setup_antigravity_studio.py 与磁盘实时文件是否完全一致、无遗漏、且通过 py_compile。\n3. --append-lesson: 向 .agents/rules/lessons-learned.md 追加结构化经验条目并自动触发 --sync。\n"""\n\nimport argparse\nimport ast\nimport datetime as dt\nimport py_compile\nimport sys\nfrom pathlib import Path\n\n\ndef discover_live_files(root: Path) -> list[Path]:\n    """按固定确定性顺序收集所有需要打入 setup_antigravity_studio.py 的脚手架与文档文件。"""\n    items: list[Path] = []\n    agents_md = root / "AGENTS.md"\n    if agents_md.exists():\n        items.append(agents_md)\n\n    for rel_dir in (".agents/rules", ".agents/agents"):\n        d = root / rel_dir\n        if d.exists():\n            items.extend(sorted(d.glob("*.md")))\n\n    skills_dir = root / ".agents" / "skills"\n    if skills_dir.exists():\n        items.extend(sorted(skills_dir.glob("*/SKILL.md")))\n\n    scripts_dir = root / "scripts"\n    if scripts_dir.exists():\n        items.extend(sorted(scripts_dir.glob("*.py")))\n\n    env_ex = root / ".env.example"\n    if env_ex.exists():\n        items.append(env_ex)\n\n    return items\n\n\ndef load_files_dict_from_setup(setup_path: Path) -> dict[str, str]:\n    """通过 AST 从 setup_antigravity_studio.py 中安全提取 FILES 字典内容。"""\n    src = setup_path.read_text(encoding="utf-8")\n    mod = ast.parse(src, filename=str(setup_path))\n    for node in mod.body:\n        if isinstance(node, ast.Assign):\n            for target in node.targets:\n                if isinstance(target, ast.Name) and target.id == "FILES":\n                    val = ast.literal_eval(node.value)\n                    if not isinstance(val, dict):\n                        raise ValueError("setup_antigravity_studio.py 中的 FILES 不是 dict。")\n                    return {str(k): str(v) for k, v in val.items()}\n    raise ValueError("未在 setup_antigravity_studio.py 中找到 FILES 字典。")\n\n\ndef format_py_string_literal(text: str) -> str:\n    """优先使用直观的 r\'\'\'...\'\'\' 字面量；若含三单引号或以反斜杠/单引号结尾则回退为 repr()。"""\n    if "\'\'\'" not in text and not text.endswith(("\\\\", "\'")):\n        return f"r\'\'\'{text}\'\'\'"\n    return repr(text)\n\n\ndef compile_all_python(root: Path) -> list[str]:\n    """对 setup_antigravity_studio.py 与 scripts/*.py 执行语法预编译检查。"""\n    targets = [root / "setup_antigravity_studio.py"] + sorted((root / "scripts").glob("*.py"))\n    compiled = []\n    for p in targets:\n        py_compile.compile(str(p), doraise=True)\n        compiled.append(p.relative_to(root).as_posix())\n    return compiled\n\n\ndef check_sync(root: Path) -> int:\n    setup_path = root / "setup_antigravity_studio.py"\n    if not setup_path.exists():\n        print(f"[ERR] 未找到 {setup_path}", file=sys.stderr)\n        return 2\n\n    try:\n        files_dict = load_files_dict_from_setup(setup_path)\n    except Exception as exc:\n        print(f"[ERR] 解析 setup_antigravity_studio.py 失败: {exc}", file=sys.stderr)\n        return 2\n\n    live_paths = discover_live_files(root)\n    drifts: list[str] = []\n    for p in live_paths:\n        rel = p.relative_to(root).as_posix()\n        disk_text = p.read_text(encoding="utf-8").lstrip("\\n")\n        if rel not in files_dict:\n            drifts.append(f"MISSING_IN_SETUP: {rel}")\n            continue\n        setup_text = files_dict[rel].lstrip("\\n")\n        if setup_text != disk_text:\n            drifts.append(f"OUT_OF_SYNC: {rel} (disk={len(disk_text)} chars, setup={len(setup_text)} chars)")\n\n    # 同时检查 setup 中除 workspace/ 之外是否有已删除的孤儿条目\n    live_rels = {p.relative_to(root).as_posix() for p in live_paths}\n    for k in files_dict:\n        if not k.startswith("workspace/") and k not in live_rels:\n            drifts.append(f"STALE_IN_SETUP: {k}")\n\n    try:\n        compiled = compile_all_python(root)\n    except Exception as exc:\n        print(f"[ERR] py_compile 失败: {exc}", file=sys.stderr)\n        return 3\n\n    if drifts:\n        print("[DRIFT] 发现以下文件与 setup_antigravity_studio.py 不同步:", file=sys.stderr)\n        for d in drifts:\n            print(f"  - {d}", file=sys.stderr)\n        return 1\n\n    print(\n        f"[OK] sync_studio_scaffold --check 通过：全部 {len(live_paths)} 个脚手架/规则/技能/脚本文件已同步，"\n        f"{len(compiled)} 个 Python 文件 py_compile 通过。"\n    )\n    return 0\n\n\ndef sync_scaffold(root: Path) -> int:\n    setup_path = root / "setup_antigravity_studio.py"\n    raw_setup = setup_path.read_text(encoding="utf-8")\n    mod_orig = ast.parse(raw_setup, filename=str(setup_path))\n\n    files_node = None\n    main_node = None\n    for node in mod_orig.body:\n        if isinstance(node, ast.Assign):\n            for target in node.targets:\n                if isinstance(target, ast.Name) and target.id == "FILES":\n                    files_node = node\n        elif isinstance(node, ast.FunctionDef) and node.name == "main":\n            main_node = node\n\n    if files_node is None or main_node is None:\n        raise RuntimeError("无法在 setup_antigravity_studio.py 顶层 AST 中定位 FILES 与 def main()。")\n\n    existing_val = ast.literal_eval(files_node.value)\n    if not isinstance(existing_val, dict):\n        raise RuntimeError("setup_antigravity_studio.py 中的 FILES 不是 dict。")\n    existing_dict = {str(k): str(v) for k, v in existing_val.items()}\n\n    raw_lines = raw_setup.splitlines(keepends=True)\n    prefix = "".join(raw_lines[: files_node.lineno - 1])\n    suffix = "".join(raw_lines[main_node.lineno - 1 :])\n\n    live_paths = discover_live_files(root)\n    new_entries: list[tuple[str, str]] = []\n    for p in live_paths:\n        rel = p.relative_to(root).as_posix()\n        content = p.read_text(encoding="utf-8")\n        new_entries.append((rel, content))\n\n    # 保留既有 workspace/* 种子模板\n    for k, v in existing_dict.items():\n        if k.startswith("workspace/"):\n            new_entries.append((k, v))\n\n    lines = ["FILES = {\\n"]\n    for rel, content in new_entries:\n        lit = format_py_string_literal(content)\n        lines.append(f\'    {json_or_repr_key(rel)}: {lit},\\n\\n\')\n    lines.append("}\\n\\n\\n")\n\n    candidate_src = prefix + "".join(lines) + suffix\n\n    # 写入前强制在内存中完成 AST 与往返一致校验，绝不写出损坏文件\n    mod = ast.parse(candidate_src, filename=str(setup_path))\n    parsed_dict = None\n    for node in mod.body:\n        if isinstance(node, ast.Assign):\n            for t in node.targets:\n                if isinstance(t, ast.Name) and t.id == "FILES":\n                    parsed_dict = ast.literal_eval(node.value)\n    if not isinstance(parsed_dict, dict):\n        raise RuntimeError("生成的 candidate FILES 解析失败。")\n\n    for rel, content in new_entries:\n        if parsed_dict.get(rel, "").lstrip("\\n") != content.lstrip("\\n"):\n            raise RuntimeError(f"往返一致性校验失败: {rel}")\n\n    setup_path.write_text(candidate_src, encoding="utf-8")\n    compiled = compile_all_python(root)\n    print(\n        f"[OK] 已将 {len(live_paths)} 个实时文件 + {len(new_entries) - len(live_paths)} 个工作区模板同步写入 "\n        f"{setup_path.name}，并完成 {len(compiled)} 个脚本 py_compile 校验。"\n    )\n    return 0\n\n\ndef json_or_repr_key(key: str) -> str:\n    escaped = key.replace("\\\\", "\\\\\\\\").replace(\'"\', \'\\\\"\')\n    return f\'"{escaped}"\'\n\n\ndef append_lesson(root: Path, title: str, symptom: str, cause: str, fix: str) -> int:\n    ledger = root / ".agents" / "rules" / "lessons-learned.md"\n    if not ledger.exists():\n        raise FileNotFoundError(f"未找到经验台账文件: {ledger}")\n    date_str = dt.date.today().isoformat()\n    block = (\n        f"\\n## {title}（{date_str}）\\n"\n        f"- **问题现象**：{symptom}\\n"\n        f"- **根因定位**：{cause}\\n"\n        f"- **永久修复与规范**：{fix}\\n"\n    )\n    cur = ledger.read_text(encoding="utf-8").rstrip() + "\\n"\n    ledger.write_text(cur + block, encoding="utf-8")\n    print(f"[OK] 已记录新经验条目至 {ledger.relative_to(root).as_posix()}: {title}")\n    return sync_scaffold(root)\n\n\ndef main() -> int:\n    parser = argparse.ArgumentParser(description="同步脚手架到 setup_antigravity_studio.py 并校验一致性")\n    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent), help="仓库根目录")\n    parser.add_argument("--check", action="store_true", help="只读校验是否同步与通过 py_compile")\n    parser.add_argument("--sync", action="store_true", help="同步实时文件到 setup_antigravity_studio.py（默认行为）")\n    parser.add_argument("--append-lesson", default="", help="追加一条结构化经验标题（需配合 --symptom/--cause/--fix）")\n    parser.add_argument("--symptom", default="", help="问题现象")\n    parser.add_argument("--cause", default="", help="根因定位")\n    parser.add_argument("--fix", default="", help="永久修复与规范")\n    args = parser.parse_args()\n\n    root = Path(args.root).resolve()\n    if args.append_lesson:\n        if not (args.symptom and args.cause and args.fix):\n            raise SystemExit("错误: 使用 --append-lesson 时必须同时提供 --symptom、--cause 与 --fix。")\n        rc = append_lesson(root, args.append_lesson.strip(), args.symptom.strip(), args.cause.strip(), args.fix.strip())\n        if rc != 0:\n            return rc\n        return check_sync(root)\n\n    if args.check and not args.sync:\n        return check_sync(root)\n\n    rc = sync_scaffold(root)\n    if rc != 0:\n        return rc\n    return check_sync(root)\n\n\nif __name__ == "__main__":\n    raise SystemExit(main())\n',

    ".env.example": r'''# 方案 A（推荐）：走 Google Cloud Vertex AI 通道（消耗每月 $100 Google Cloud 开发者赠金，需先运行 gcloud auth application-default login）
GOOGLE_GENAI_USE_VERTEXAI=true
GOOGLE_CLOUD_PROJECT=your_gcp_project_id_here
GOOGLE_CLOUD_LOCATION=global

# 方案 B（备选）：走 Google AI Studio 通道
# GEMINI_API_KEY=your_google_ai_studio_api_key_here
''',

    "workspace/00_project_state.json": r'''{
  "status": "UNINITIALIZED",
  "account_tier": "auto",
  "gpu_fallback_order": [
    "G4",
    "A100",
    "L4",
    "FLOW_FALLBACK"
  ],
  "project_title": "",
  "series_dir": "",
  "selected_track": "",
  "primary_language": "zh-CN",
  "gcp_project_id": "",
  "flow_project_url": "",
  "locked_flow_assets": [],
  "current_stage": "UNINITIALIZED",
  "episodes_status": {},
  "parallel_series_registry": {}
}
''',

}


def main():
    root = Path.cwd()
    created, skipped = 0, 0

    for rel_path, content in FILES.items():
        target = root / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        # 保护已有工作区进度：workspace 下的文件若已存在则不覆盖
        if rel_path.startswith("workspace/") and target.exists():
            skipped += 1
            continue
        target.write_text(content.lstrip("\n"), encoding="utf-8")
        if rel_path.startswith("scripts/") and rel_path.endswith(".py"):
            try:
                target.chmod(target.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
            except OSError:
                pass
        created += 1

    for sub in ["workspace/series", "assets/fonts"]:
        (root / sub).mkdir(parents=True, exist_ok=True)

    print("=" * 68)
    print(f"初始化成功！已写入 {created} 个核心配置与脚本文件（保留已有进度 {skipped} 个）。")
    print("下一步：")
    print("  1. 安装依赖: py -3.12 -m pip install google-genai Pillow")
    print("  2. 下载字幕字体: py -3.12 scripts/download_fonts.py")
    print("  3. 复制 .env.example 为 .env 并填入 Vertex AI / Gemini 鉴权信息")
    print("  4. 使用 Google Antigravity 打开目录并发送：『你读取下当前项目』")
    print("=" * 68)


if __name__ == "__main__":
    main()
