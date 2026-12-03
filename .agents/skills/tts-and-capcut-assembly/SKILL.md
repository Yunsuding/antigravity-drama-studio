---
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
