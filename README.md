# Antigravity Drama Studio

**面向 Google Antigravity + Gemini 4 四级模型矩阵的双轨自动化竖屏短剧制片厂（9:16）**

通过 **「编剧解耦 -> `0 CCU` 资产与俯视轴线锁定 -> 音画同生/云端漫剧双轨生成 -> 16 宫格+一致性审计 -> 纯净无角标母带与 CapCut 原生草稿编译」** 五阶段工业流水线，配合 **Google AI Pro / Ultra 5x / Ultra 20x** 三档算力自适应路由与断点防卡死保护，将短剧从文字剧本到可商用成片的全流程自动化至 90%–95%。

---

## 核心特性

- **Gemini 4 四级金字塔分工矩阵**：按岗位吞吐特性精确绑模（`Orchestrator (Neon + Hydrogen)` 总导演 -> `Carbon High / Neon XHigh` 编剧 -> `Neon High` 分镜/质检 -> `Hydrogen` 调度/后制/巡检），结合按阶段懒加载与磁盘落盘零拷贝，兼顾质量与滚动配额利用率。
- **双轨制片引擎（自动适配 `Pro / Ultra 5x / Ultra 20x`）**：
  - **Track A（主力默认 · Colab GPU `MiniMax-H3` 原生音画同生）**：覆盖**现代真人短剧**与 **3D 萌宠无声物理喜剧（`3d_pet_cgi`）**；锁定 `768×1344` 原生甜点分辨率、`F = 17k + 5` 帧率公式、`Ref2VA` 官方英文六段式 + `I2VA/FL2VA` 三段式编译、`32kHz Stereo` 声纹与可选高潮二阶段潜空间精修；单集 90s 约 `9–12 CCU`、0 Flow 视频积分。
  - **Track B（Google Flow 60% 零积分混流）**：`Nano Banana` 0 积分定妆 + `>=60%` 0 积分 `Veo 3.1 Lite` 低优镜头 + `Omni Flash 1.2` + 免费 `1080p` 超分，低门槛适合 AI Pro 与国风/3D 奇幻漫剧。
- **长篇连更防吃书与全流程质检闭环**：
  - 剧本顶置 6 行「分集剧本卡」，强制执行 Miller `△` 物理动作、`[说]/[VO]/[OS]` 三态闭唇保护与人物/场景收敛锁；
  - [build_staging_plan.py](scripts/build_staging_plan.py) + [manage_continuity_and_assembly_qa.py](scripts/manage_continuity_and_assembly_qa.py) 打通单集俯视 180° 轴线、`continuity_ledger.json` 跨集状态/秘密信息差交接、Stage 5 顺片切点条图与 `BLOCKER/MAJOR/MINOR` 双层总审；
  - 针对 **3D 萌宠 CGI** 提供无人类毛孔污染切换与 [pet_consistency_audit.py](scripts/pet_consistency_audit.py) 同角/跨物种配色隔离审计。
- **纯净交付与防卡死/防空转护栏**：
  - 全轨道导出 **100% 纯净无「AI生成」可见字样/角标** 的 1080p MP4 与 CapCut 9:16 草稿，后台留存 180 天 `SHA-256` 溯源台账；
  - 挂载 `CronExpression` + `TimerCondition` 双层看门狗、分镜级 `epXX_checkpoint.json` 断点账本及 `check_pipeline_health.py` GPU 空转防泄漏探针；
  - 集成经过实战沉淀的 **20+ 条避坑经验**（[.agents/rules/lessons-learned.md](.agents/rules/lessons-learned.md)）与 **自我进化脚手架同步器**。

---

## 架构总览

```mermaid
flowchart LR
    S1["阶段1: 舞台剧本 + 0 CCU 母版/俯视轴线 (Gate 1)"] --> S2["阶段2: 配音测长 + H3六段式编译/预算 (Gate 2)"]
    S2 -->|Track A: Colab GPU| G4["阶段3A: MiniMax-H3 批跑 + 即时释放GPU"]
    S2 -->|Track B: Google Flow| FLOW["阶段3B: Flow微批次 + 本地Vertex AI TTS"]
    G4 --> QA["阶段4: 16宫格 + ArcFace/萌宠审计 + 降维热修"]
    FLOW --> QA
    QA --> S5["阶段5: 自动校色/L-Cut/字幕/CapCut草稿 + 顺片总审"]
    S5 --> H["跨集交接台账 continuity_ledger.json (Gate 3)"]
    H -.->|下集开写先核对| S1
```

---

## Google 账号档位适配（Pro / Ultra 5x / Ultra 20x）

> 详细建机与降级规则见 [docs/ACCOUNT_TIERS_AND_GPU_GUIDE.md](docs/ACCOUNT_TIERS_AND_GPU_GUIDE.md)

| 账号档位 | 典型资源 | 推荐管线与显卡探测顺序 | 关键注意事项 |
| :--- | :--- | :--- | :--- |
| **Google AI Pro** | ~100 CCU/月 + 2TB Drive | `A100 (80GB)` -> `L4 (22.5GB)` -> `Track B (Flow)` | 可能无 G4 配额；用 `A100` 时关闭 `latent_second_pass`，Drive 仅存精简核心权重 (~40GB) |
| **Google AI Ultra 5x** | ~1,000 CCU/月 + 20TB Drive | `G4 (96GB)` -> `A100 (80GB)` -> `L4` | 稳跑 `96GB G4 MiniMax-H3`，月产约 40–60 集；高潮二阶段精修控 `<= 2–3` 镜/集 |
| **Google AI Ultra 20x** | ~2,000+ CCU/月 + 30TB Drive | `G4 (96GB)` 满配 + `Track B (25,000点)` 并行 | 全量权重常驻 + 多剧并发量产（80–120+ 集/月） |

---

## 快速开始

### 前置依赖
- **Python 3.12+**（Windows 建议使用 `py -3.12`）
- **FFmpeg / FFprobe**（加入系统 `PATH`）
- **Node.js + `capcut-cli`**（可选，用于编译与校验 CapCut/剪映草稿：`npm install -g capcut-cli`）
- **Colab CLI**（仅 Track A 云端算力需要：最新 `google-colab-cli` [支持 `colab start` 别名与 502/503/504 报错增强] + `colab-ext v0.3.0+` [原 `colab-dfs-ext`，支持零浏览器挂载、多账号 `-a`、`colab account set-drive` 跨号共享云盘与 `colab sessions --all` 全局防空转]）

```bash
# 按需安装 Colab CLI 与 colab-ext（仅 Track A 需要）
uv tool install --with socksio google-colab-cli
curl -fsSL https://raw.githubusercontent.com/deluxebear/colab-ext/main/install.sh | sh
colab ext doctor
```

### 方式一：克隆本仓库

```bash
git clone https://github.com/Yunsuding/antigravity-drama-studio.git
cd antigravity-drama-studio

# 1. 安装核心 Python 依赖
py -3.12 -m pip install -r requirements.txt

# 2. 按需下载开源商用字体「霞鹜文楷 GB」(约 18MB, SIL OFL 1.1)
py -3.12 scripts/download_fonts.py

# 3. 初始化环境配置与空白项目状态
cp .env.example .env
cp workspace/00_project_state.example.json workspace/00_project_state.json
```

### 方式二：单文件脚手架一键展开

将 [setup_antigravity_studio.py](setup_antigravity_studio.py) 放入任意空目录运行：

```bash
py -3.12 setup_antigravity_studio.py
py -3.12 scripts/download_fonts.py
```

### 启动制片
1. 编辑 `.env`：推荐使用 **Vertex AI ADC**（需运行一次 `gcloud auth application-default login` 并填入 `GOOGLE_CLOUD_PROJECT`），或填入 `GEMINI_API_KEY`。
2. 用 **Google Antigravity** 打开项目根目录，直接在对话框发送：
   > **`你读取下当前项目`**
3. 随后回复 **`账号档位（Pro / 5x / 20x）+ 方向编号（如 1A / 1C / 3A）+ 语种`** 即可启动自动化生产。

---

## 核心脚本速查（`scripts/`）

| 脚本 | 作用 |
| :--- | :--- |
| [build_staging_plan.py](scripts/build_staging_plan.py) | 校验俯视空间坐标、180° 轴线锁、单集/跨集（`--prev-handover`）状态连续性并渲染平面沙盘图 |
| [compile_h3_storyboard_v3.py](scripts/compile_h3_storyboard_v3.py) | V3 官方 `MiniMax-H3` 六段式 `Ref2VA` / 三段式 `I2VA/FL2VA` 编译器（含户外场景防家具、3D 萌宠预设、动态专名拦截与良率字段） |
| [compile_h3_storyboard_v2.py](scripts/compile_h3_storyboard_v2.py) | V2 多子镜头历史兼容编译器 |
| [generate_tts.py](scripts/generate_tts.py) | 基于 Vertex AI / Gemini API 的 `0 CCU` 多角色对白语音合成与静音裁切（`gemini-3.8-flash-tts`） |
| [pet_consistency_audit.py](scripts/pet_consistency_audit.py) | 3D 萌宠 `0 CCU` 分辨率、同角一致性、跨物种防串色与同场光影审计 |
| [make_contact_sheet.py](scripts/make_contact_sheet.py) | 批量生成 `4×4` 16 宫格抽帧审片图与 `preflight_metrics.json` 音画预检表 |
| [manage_continuity_and_assembly_qa.py](scripts/manage_continuity_and_assembly_qa.py) | 导出跨集交接单（`export-handover`）与 Stage 5 成片切点跨镜条图审计（`assembly-strip`） |
| [build_capcut_draft.py](scripts/build_capcut_draft.py) | 静音拼轨、RMS 优选底噪、双语安全区字幕、`capcut-cli` 草稿编译与纯净 1080p MP4 导出 |
| [render_intro_outro.py](scripts/render_intro_outro.py) | 国风水墨动态片头（3s）与悬念片尾（4s）合成 |
| [collect_flow_downloads.py](scripts/collect_flow_downloads.py) | 安全收割 Antigravity 浏览器沙盒下载、SHA-256 去重与版本历史归档 |
| [check_pipeline_health.py](scripts/check_pipeline_health.py) | 长链路防断连探针、GPU 空转防泄漏检查与 Pro/5x/20x 账号档位算力建议 |
| [download_fonts.py](scripts/download_fonts.py) | 下载免费商用字幕字体 `LXGWWenKaiGB-Regular.ttf` |
| [sync_studio_scaffold.py](scripts/sync_studio_scaffold.py) | 将 `AGENTS.md`、`.agents/` 与 `scripts/*.py` 无损同步进 `setup_antigravity_studio.py` 并做全量 `py_compile` 校验 |

---

## 目录结构

```text
antigravity-drama-studio/
├── AGENTS.md                        # AI 短剧总导演主控协议（模型矩阵 + 8条铁律 + 5阶段状态机）
├── setup_antigravity_studio.py      # 单文件自包含初始化脚手架（SSOT）
├── .env.example                     # Vertex AI / AI Studio 环境变量模板
├── requirements.txt                 # Python 依赖清单
├── LICENSE                          # MIT 开源许可
├── docs/
│   ├── ACCOUNT_TIERS_AND_GPU_GUIDE.md
│   └── UPSTREAM_CREDITS.md
├── .agents/
│   ├── rules/                       # credit-guardrails.md, lessons-learned.md
│   ├── agents/                      # screenwriter, storyboard-director, qa-verifier, post-assembler
│   └── skills/                      # colab-g4-h3-producer, flow-cloud-producer, tts-and-capcut-assembly
├── scripts/                         # 13 个通用黑盒 CLI 工具脚本
├── assets/fonts/                    # 开源商用字体落盘位置（脚本按需下载）
└── workspace/                       # 运行时剧集工作区（已通过 .gitignore 彻底隔离）
```

---

## 上游致谢与免责声明

- 本项目受 [chatfire-AI/huobao-drama](https://github.com/chatfire-AI/huobao-drama)、[MiniMax-AI/MiniMax-H3](https://github.com/MiniMax-AI/MiniMax-H3)、[yuanyang749/colab-ultra-workstation](https://github.com/yuanyang749/colab-ultra-workstation) 及多个开源社区工具启发并兼容联动，完整致谢清单见 [docs/UPSTREAM_CREDITS.md](docs/UPSTREAM_CREDITS.md)。
- 使用 Google Cloud Vertex AI、Google Colab 与 Google Flow 时请遵守对应服务条款及内容规范；仅对核心框架代码采用 [MIT License](LICENSE) 开源，不附带第三方平台配额或模型权重授权。
