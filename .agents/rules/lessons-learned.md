# Antigravity Drama Studio 制片厂实战经验与自我进化台账（Lessons Learned）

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
