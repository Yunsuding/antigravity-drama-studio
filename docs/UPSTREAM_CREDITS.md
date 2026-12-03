# 上游开源项目与方法论致谢（Upstream Credits）

本项目由独立工程脚本 [setup_antigravity_studio.py](../setup_antigravity_studio.py) 起步演化而来，在迭代至双轨 V3 电影工业级流水线的过程中，融合、适配或直接集成了以下优秀开源项目与社区方法论（感谢所有原作者的开源贡献）：

## 1. 短剧工作流方法论与多智能体规范
- **[chatfire-AI/huobao-drama](https://github.com/chatfire-AI/huobao-drama)**（`v5.0+`）：本项目 V2 升级最早吸收的短剧工业化编排方法论，借鉴其剧本与分镜解耦、三视图/多造型卡锁脸、场景资产去重提取、多子镜头切片及 Skill YAML frontmatter 规范。
- **社区分镜/舞台剧本规范**：
  - `shuohao-skills`（`novel-staging` 俯视平面空间站位理念，应用于 [build_staging_plan.py](../scripts/build_staging_plan.py)）
  - `Forget-C/Jellyfish`（`v1.1.0+` `screen_direction` 180° 轴线锁定与连续性账本）
  - `ArcReel`（英文正文禁用编辑触发词规范，应用于 [compile_h3_storyboard_v3.py](../scripts/compile_h3_storyboard_v3.py)）
  - `zenstory-ai` / `hongguo` / Miller `△` 舞台剧本规范（潜台词六问与外显物理动作博弈）

## 2. Track A 底层视频、语音与视觉一致性栈
- **[MiniMax-AI/MiniMax-H3](https://github.com/MiniMax-AI/MiniMax-H3)**：核心原生音画同生模型（`Ref2VA`、`I2VA`、`FL2VA`）与官方 `ref-en.txt` / `base-en.txt`、`h3-prompt-writing` 去空泛词及首尾帧时间线衔接规范。
- **[yuanyang749/colab-ultra-workstation](https://github.com/yuanyang749/colab-ultra-workstation)**（`v3.0+`）：Colab GPU + Drive 云端算力编排、`H3JoinMatch` 防起雾参数锁、起身防切头规范、二阶段 2K 精修成本门禁与零空转调度参考规范。
- **[comfyanonymous/ComfyUI](https://github.com/comfyanonymous/ComfyUI)**：云端节点执行底座（配合社区 `BUNNY_H3_Conditioning_Bridge`、`ComfyUI-H3-FaceRefine`、`ComfyUI-VideoHelperSuite` 等插件）。
- **[QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)** & **[index-tts/index-tts](https://github.com/index-tts/index-tts)**（`IndexTTS-2 / 2.5`，含 `torchaudio 2.9+` 防削波与尾部 20ms 淡出修复）：云端高精度声纹与汉字/拼音直控多音字 TTS 引擎。
- **[deepinsight/insightface](https://github.com/deepinsight/insightface)**：`ArcFace buffalo_l` 人脸防撞脸与跨镜一致性余弦相似度审计。

## 3. Colab 工具链、配音 SDK、剪辑与商用字体
- **[googlecolab/google-colab-cli](https://github.com/googlecolab/google-colab-cli)**（支持 `colab start` 别名、502/503/504 报错增强与 `sys.exit(0)` 修复）& **[googlecolab/colab-mcp](https://github.com/googlecolab/colab-mcp)**：Colab 实例管理 CLI 与 MCP 工具。
- **[deluxebear/colab-ext](https://github.com/deluxebear/colab-ext)**（原 `colab-dfs-ext`，`v0.3.0+` 多账户隔离、跨账号共享 Drive、全账号状态巡检与零浏览器 DriveFS 挂载）& **[deluxebear/colabllm](https://github.com/deluxebear/colabllm)**：多模态推理服务封装。
- **[googleapis/python-genai](https://github.com/googleapis/python-genai)**（`v3.7+`）：官方 `google-genai` Python SDK，驱动 [generate_tts.py](../scripts/generate_tts.py) 调用 `gemini-3.8-flash-tts`。
- **`capcut-cli`**：供 [build_capcut_draft.py](../scripts/build_capcut_draft.py) 编译 9:16 剪映/CapCut 原生多轨可编辑草稿与 `capcut lint` 校验。
- **[lxgw/LxgwWenKaiGB](https://github.com/lxgw/LxgwWenKaiGB)**：SIL OFL 1.1 免费商用字幕字体「霞鹜文楷 GB」（由 [download_fonts.py](../scripts/download_fonts.py) 按需下载）。
