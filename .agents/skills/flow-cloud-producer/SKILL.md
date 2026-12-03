---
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
