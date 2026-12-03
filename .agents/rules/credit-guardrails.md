# 双轨算力保护、视觉考据防撞脸与合规硬性红线（违反任一条立即中止操作）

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
