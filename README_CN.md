<div align="center">

<img src="assets/banner.svg" width="100%" alt="Awesome Antigravity Plugins — Google Antigravity 插件、UI Sidecar、MCP App、HUD 与技能精选目录" />

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![Plugins Curated](https://img.shields.io/badge/已收录-340%2B%20精选插件-f16b36.svg)](#目录导航)
[![Validate Curated List](https://github.com/biTQ-m/awesome-antigravity-plugins/actions/workflows/validate.yml/badge.svg)](./.github/workflows/validate.yml)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0%201.0-f59e0b.svg)](./LICENSE)

[English](./README.md) · **简体中文** · [搜索插件](https://bitq-m.github.io/awesome-antigravity-plugins/zh/) · [提交插件](../../issues/new?template=submit-plugin.yml)

为 **Google Antigravity** 桌面端、IDE 和 `agy` 命令行精选社区工具与应用市场扩展。

</div>

## 目录导航

[权限分级](#安全机制与权限分级) · [安装插件](#快速安装指南与标准插件结构) · [参与贡献](#贡献与收录规范)

| 分类 | 你想做什么 |
| :--- | :--- |
| [桌面与面板](#桌面端-ui-面板辅助栏与悬浮窗-hud) | [悬浮窗与语音](#原生灵动岛-hud语音交互与项目启动台) · [辅助面板和 MCP 应用](#右侧辅助面板工作台与交互式-mcp-app) · [界面增强](#桌面界面套件与步骤交互增强) |
| [用量与监控](#遥测监控上下文窗口与-cli-状态栏) | [桌面用量](#桌面悬浮窗菜单栏与输入框监控) · [MCP 看板](#交互式-mcp-app-上下文与配额看板) · [辅助栏监控](#辅助栏遥测面板与本地用量账本) · [IDE 配额](#antigravity-ide-与-vs-code-配额面板) · [CLI 状态栏](#终端-cli-状态栏-agy) |
| [工作流与记忆](#性能加速跨会话记忆与多智能体编排) | [会话与记忆](#轮次加速上下文防护记忆与会话管理) · [多智能体协作](#规范驱动工程流swarm-编排与深度研究) · [云端运维](#云原生运维与常驻个人智能体助手) |
| [自动化](#浏览器自动化computer-use-与创意工作流) | 操作浏览器和桌面应用，自动处理创作任务 |
| [跨智能体桥接](#跨智能体桥接acp-协议与远程移动端) | [远程控制](#移动伴侣与即时通讯远程遥控) · [任务委派](#外部编码智能体派单与配置迁移) · [ACP 与 MCP 服务](#acp--mcp-服务端与外部宿主接入) |
| [应用市场](#官方与合作伙伴-marketplace-精选目录) | [Google 工具](#google-官方生态云服务与科研) · [数据库与云平台](#数据库云平台与应用部署) · [测试与安全](#可观测性安全扫描代码审查与测试) · [设计与协作](#设计创意效率协作实时搜索与商业应用) |
| [技能与工具包](#skill-技能合集与插件开发脚手架) | 查找技能合集，开发插件 |
| [环境与账号](#环境配置与多账号管理工具) | 管理本地配置，切换账号 |
| [主题与语言](#界面汉化主题美化与无障碍排版) | [主题与字体](#主题配色与字体美化) · [语言包与从右向左排版](#多语言本地化与-rtl-排版) |
| [社区资源](#生态动态追踪与社区站点) | 跟踪版本动态、配额和社区教程 |

## 安全机制与权限分级

安装前请先看条目旁的图标。插件可能在工作区执行命令或启动 MCP 服务。巡检规则与问题反馈方式见[安全策略](./SECURITY.md#安全策略与权限分级规范简体中文)。

| 图标 | 权限范围 | 安装前检查 |
| :--- | :--- | :--- |
| 🛡️ | 官方或认证厂商 | 核对发布者和应用市场 ID。 |
| 🟢 | 标准沙箱扩展 | 检查钩子、规则和 MCP 配置。 |
| 🔵 | 跨进程、系统或网络访问 | 确认端口、远程服务和账号权限。 |
| 🟡 | 客户端补丁或二进制程序 | 备份安装目录，确认还原步骤。 |
| 🔴 | 仓库失效或等待复核 | 告警期间**请勿安装**。 |

---

## 桌面端 UI 面板、辅助栏与悬浮窗 (HUD)

*专为 Antigravity 2.0 桌面端打造的原生 `UI Sidecar`（`AUX_PANE` 与 `SIDEBAR`）工作台、交互式 `MCP App`、macOS 刘海灵动岛悬浮窗、语音唤醒与桌面交互增强套件。*

### 原生灵动岛 HUD、语音交互与项目启动台

- 🟢 **[AGY Floating HUD](https://github.com/biTQ-m/agy-floating-hud)** — 面向 macOS Antigravity 2.0 的全屏置顶双灵动岛与多信标悬浮窗（`NSPanel`），自动适配 MacBook 刘海融黑与外接屏磁吸胶囊，内置 120Hz 液态变形、SQLite WAL 多会话追踪、`<5ms` 会话直达及辅助栏控制中心。`macOS · Swift + Sidecar + Skill + Hooks`
- 🟢 **[Project Pinboard (`agy-pin-projects`)](https://github.com/biTQ-m/agy-pin-projects)** — 同时支持 `AUX_PANE` 与 `SIDEBAR` 的置顶项目启动台及图标工坊，只读聚合本地会话工作区，支持分组拖拽、列表/宫格双视图、矢量/Emoji/仓库图标定制与 `<5ms` 会话切换。`Aux Pane + Sidebar Sidecar + Skill`
- 🟢 **[Voice Reader (`agy-voice-reader`)](https://github.com/biTQ-m/agy-voice-reader)** — macOS 极速发音与沉浸式双语词汇工作台：划词连按两下 `⌥` 或深按触摸板即通过 ~120ms 本地词典通道与 Edge 神经语音朗读，自动注入 `rules/AGENTS.md` 中英混排规则并在侧栏生成词汇卡片。`macOS · Aux Pane Sidecar + Rules + Skill`
- 🟢 **[Voice Wake (`voice-wake`)](https://github.com/rmqg/antigravity-voice-wake)** — macOS 离线语音唤醒与全局热键启动器：基于内置麦克风本地识别英文短语（`sherpa-onnx`）或个人声纹样本（`EfficientWord-Net`），自动切入目标工程拉起 Silero VAD 听写并附带双语侧栏面板。`macOS · Swift + Aux Pane Sidecar + Skill`
- 🟢 **[AGY Pet (`agy-pet`)](https://github.com/RZRZ-Q/agy-pet)** — 零补丁右侧像素伴宠舞台与 macOS 透明悬浮桌宠，支持 1-PNG 单图秒变动态宠、Codex Pets v1/v2（16 方向视线）、4 套像素房间、全屏应用自动隐藏、多会话横幅秒跳、原地快捷回复与 `/hatch-pet` 孵宠。`macOS · Swift + Sidecar + Skill + Hooks`
- 🟡 **[Antigravity Pet](https://github.com/Wlaeg/antigravity-pet)** — 零第三方运行时依赖的 Windows & macOS 原生像素桌面宠物插件，内置 8 款动画角色（含 Android Bugdroid 与 Flutter Dash）、实时 Agent 状态气泡与点击互动。`Windows / macOS · Desktop Companion`
- 🔵 **[Atom](https://github.com/Arnav8452/atom)** — 零第三方运行时依赖的像素吉祥物插件：驻留在 Antigravity 2.0 输入栏与 `agy` CLI 状态栏中，随 Agent 状态切换 19 种动画、情绪与五款皮肤，并支持按配额休眠唤醒。`Cross-Platform · Hooks + CLI statusLine`
- 🔵 **[Gemini-chan Pet](https://github.com/richuff/gemini-pet)** — 驻留输入框上沿的 8 帧 Q 版 Gemini娘桌宠，含坐姿垂脚、提起摆荡与重力落下物理、实时五小时/周额度气泡，以及冬雪冰封/春樱/夏草/秋叶四季边框与框内飘雪特效。`Cross-Platform · Sidecar + CDP`
- 🟢 **[Mist Lake（澄湖青岚） (`antigravity-pet-theme`)](https://github.com/bevis7781/antigravity-pet-theme)** — 零注入手绘水彩明暗双主题（WCAG AA）与 60fps WebGL 输入框桌宠：白昼山雀与暗夜猫头鹰通过官方 Hooks、Sidecar 与只读 UIA 同步进度，附可选 MCP App 时间轴，零 CDP 与改包。`Windows · Sidecar + Hooks + MCP App`
- 🔵 **[Voice Mic](https://github.com/PrySky-Labs/gemini-voice-mic)** — 零外部依赖（`MIT`）支持 100+ 语言的语音听写与音频转写插件、CLI 及 `stdio` MCP 服务，自动注入工作区安全文件名提升代码术语识别率，支持去口误精简模式与一键英文翻译。`Plugin + MCP + IDE Extension`
- 🟢 **[AGYTaskChime (`task-chime`)](https://github.com/UnC1ear/AGYTaskChime)** — 零上下文占用的原生生命周期 Hook 提示音与桌面通知插件，内置 4 套纯 Node.js 合成 WAV 主题，区分任务完成、报错超限与提问等待，支持耗时阈值、fullyIdle 防误报、单对话静音与 doctor 诊断 CLI。 `Cross-Platform · Hooks + CLI`
- 🟢 **[Warcraft Research Complete (`warcraft-research-complete`)](https://github.com/timail/warcraft-research-complete)** — 零后台进程的 `Stop` 生命周期 Hook 语音提示插件：默认开启巴别塔模式（每轮结束在 7 种语言共 30 条经 SHA-256 校验的魔兽争霸 III 完成语音中随机播放），支持自定义语言池与 `/warcraft-sound`。`Cross-Platform · Hooks + Skill`

### 右侧辅助面板工作台与交互式 MCP App

- 🟢 **[AgentGraph](https://github.com/makerY666/AgentGraph)** — 在本地侧面板沿依赖图定位挡住里程碑的前置任务，查看每项交付的验收证据。对话内进度卡随任务更新。 `MCP App + Skill`
- 🔵 **[AGY SSH](https://github.com/richuff/agy-ssh)** — 面向 Antigravity 的 SSH 服务器管理插件，支持持久化 Shell 会话、侧边栏面板 UI 与 MCP 工具，用于远程命令执行与会话管理。`Aux Pane Sidecar + MCP + Skill`
- 🟢 **[Codebase City 3D](https://github.com/richuff/codebase-city)** — 可交互 3D 代码城市 MCP App 插件：将本地仓库可视化为城市街区（文件夹）、代码行数摩天大楼（文件）与发光引用光缆。`MCP App + Skill`
- 🟢 **[AGY DB](https://github.com/richuff/agy-db)** — 面向 Antigravity 的多数据库查看器插件，支持 SQLite、MySQL、PostgreSQL、MongoDB 与 Redis，提供浅玻璃侧边栏面板与 MCP 工具。`Aux Pane Sidecar + MCP + Skill`
- 🟢 **[Postman Studio (`agy-postman`)](https://github.com/biTQ-m/agy-postman)** — 右侧辅助栏零依赖 HTTP / REST / SSE 接口调试工作台，内置零 CORS 本地 Node 代理、DNS/TLS/TTFB 耗时瀑布图、`transcript.jsonl` 接口自动嗅探、Postman v2.1 导入导出与并发压测。`Aux Pane Sidecar + Skill`
- 🟢 **[Antigravity Sidecar Studio](https://github.com/burnerous/antigravity-sidecar-studio)** — 三合一侧边栏增强插件：集成工作区文件树、Word / Excel / PPT / PDF 离线高保真预览与编辑、划词引用联动 AI 及只读对话轨迹查看器。`Aux Pane Sidecar`
- 🟢 **[Split Workbench (`antigravity-split-workbench`)](https://github.com/RZRZ-Q/antigravity-split-workbench)** — 智能 BSP 自动分屏的右侧辅助栏工作台，同屏组合文件浏览器、本地网页实时预览、交互式 Python PTY 终端与会话产物，支持分屏主题色与划词引用发回对话。`macOS / Linux · Aux Pane Sidecar`
- 🟢 **[Antigravity Doc Preview](https://github.com/Cl-Ask47/antigravity-doc-preview)** — 在 Antigravity 侧边栏与内联聊天中直接预览 PDF、Word、PowerPoint 和 Excel 文档。`Aux Pane Sidecar`
- 🟢 **[QuickDoc (`antigravity-quickdoc`)](https://github.com/hzltt9178/antigravity-quickdoc)** — 纯离线跨项目辅助栏文档查看与编辑插件，支持 Word/PPT/Excel/PDF/Markdown/代码/媒体预览与原位无损保存，含大纲抽屉、查找替换、Ctrl+Click 跳转及多段引用直发对话。`Cross-Platform · Aux Pane Sidecar + Rules`
- 🟢 **[Antigravity Inline Editor](https://github.com/mustafaakben/antigravity-inline-editor)** — 为 Antigravity 桌面端提供带自动保存、查找替换、批注与引用功能的内联编辑标签页。`Aux Pane Sidecar`
- 🔵 **[Agy Bookmarks (`agy-bookmarks`)](https://github.com/LNPANDY/agy-bookmarks)** — 零外部依赖的会话内消息书签与跨长历史跳转插件：支持为提问或回复添加备注与五色标签，内置分片加载与防漂移滚动锁，实时同步悬浮抽屉与右侧辅助栏并支持导出 Markdown/JSON。`Aux Pane Sidecar + Desktop UI`
- 🟢 **[Finder Explorer (`finder-explorer`)](https://github.com/jinxingtaire/finder-explorer)** — 零外部依赖的 macOS 原生 MCP App 插件，提供对话内联文件卡片与右侧 `aux_pane` 目录浏览器，支持双击调用访达（`open -R`）定位工作区或 `.gemini` 产物文件。`macOS · MCP App + Rules`
- 🟢 **[Antigravity Codex Monitor](https://github.com/Lyl101010/antigravity-codex-monitor)** — Antigravity 右侧栏原生 MCP App，支持用本机 Codex CLI 和 DeepSeek Harness（DSH）双执行器并行派单。可以在任务运行中插队发送补充指令，实时查看命令、Diff 和 Token／缓存指标，支持 Git worktree 隔离。`MCP App + Skill`
- 🟢 **[Ajia Harness](https://github.com/TsaiWinky/ajia-harness)** — Antigravity 侧边栏 MCP App，调用本机 Codex 或 Claude Code CLI 在独立 Git worktree 中执行编码任务，支持查看变更和验证结果，并人工批准合并。`MCP App + Skill`
- 🟢 **[Skill Dock](https://github.com/gjellerup1857/antigravity-skill-dock)** — 零依赖本地 MCP App 技能库管理面板，支持按需将本地总库技能导入当前项目、检视生效规则与技能，并在修改后通过双栏 Diff 双向回同步至总库。`Cross-Platform · MCP App + Skill + Hooks`
- 🟢 **[Agent Dock](https://github.com/gjellerup1857/antigravity-agent-dock)** — 零依赖本地自定义智能体管理 MCP App，支持对话内联新建永久 Agent（`/new-agent`）、通过 PostToolUse 雷达一键收录子代理（`/save-agent`）及开关零常驻 Token 的 `@rules:agent-` 提及桥接。`Cross-Platform · MCP App + Skills + Hooks`
- 🟢 **[MCP Dock](https://github.com/gjellerup1857/antigravity-mcp-dock)** — 零依赖本地 MCP 服务器管理面板，支持对话内联新建或批量导入 Stdio / Streamable HTTP 配置（`/new-mcp`）、实时连通探测、三层作用域落盘，以及密文自动脱敏隔离。`Cross-Platform · MCP App + Skills + Hooks`
- 🟢 **[AGY Projects Plugin Manager](https://github.com/dismasted-826/agy-projects-plugin-manager)** — 原生侧面板与全页栏 MCP App 插件管理器，通过本地插件池（`~/.gemini/plugin-pool`）实现全局与单项目独立管理，支持软链接无损还原、只读 `config.json` 感知、Git `info/exclude` 自动忽略与一键无损卸载。`Cross-Platform · MCP App`
- 🟢 **[Forge (`agy-forge`)](https://github.com/Anshhh0306/agy-forge)** — 零 Token MCP App（`global` + `aux_pane`）配置工作台，涵盖插件、MCP、技能、规则、钩子与外链路径：支持公共库检索、Claude/Cursor/Codex 等仓库转换与 Git 更新、`server.json` 预编译切换及 MCP 探测与 `/` 导出。`Cross-Platform · MCP App`
- 🟢 **[Scratchpad (`scratchpad-plugin`)](https://github.com/zxj0302/scratchpad-plugin)** — 零外部依赖的右侧栏分屏草稿纸与常用 Prompt 粘贴板 MCP App：支持本地原子自动保存、跨对话实时同步与冲突合并、一键发送或附给对话，并自适应中英文与深浅色主题。`Cross-Platform · MCP App`
- 🟢 **[Antigravity iOS Simulator (`antigravity-ios-simulator`)](https://github.com/hooosberg/antigravity-ios-simulator)** — macOS 无头 iOS 模拟器右侧辅助面板插件，直连 CoreSimulator IOSurface 镜像画面并透传触控与硬件按键，内置单机静音及全局红绿灯 FIFO 排队网关（`sim-gate`），限制多会话并发仅运行一台模拟器。`macOS · Aux Pane Sidecar + Skill`
- 🟢 **[Swarm Studio (`agy-hive-studio`)](https://github.com/pcchbdhwu/agy-hive-studio)** — 零外部依赖的只读 `/swarm` 群聊看板 MCP App（支持侧栏、全局与内嵌三端），融合 WebGL2 莫奈海天画境、零 Token 中文进度手账、ETag 增量轮询与 2 项技能。`Cross-Platform · MCP App + Skills`
- 🟢 **[Local HTML Preview (`local-html-preview`)](https://github.com/RickyL-2000/local-html-preview)** — 在右侧辅助栏直接渲染任意本地 HTML 及相对路径静态资源（含支持 HTTP 206 拖动的音视频），内置隔离回环服务、目录浏览、历史记录与一键切回源码。`Cross-Platform · MCP App + Skill + Rules`
- 🟢 **[HTML Preview (`antigravity-html-preview`)](https://github.com/lzygogo/antigravity-html-preview)** — 零依赖本地 HTML 实时预览侧边栏插件，支持沙箱安全渲染、原生矢量缩放、保存自动刷新、划词引用、SVG 图表/表格元素框选与当前对话 AI 提问联动。`Aux Pane Sidecar + Skill + Rules`
- 🟢 **[Android ADB (`android-adb-mcp`)](https://github.com/hokanosekai/android-adb-mcp)** — 加固版 Android ADB MCP 服务（35 项工具）与辅助面板 MCP App，支持 30fps `scrcpy` H.264/WebCodecs 实时投屏、键盘直输、UI 元素批注截图、实时 logcat 与 `PreToolUse` 安全钩子。`Cross-Platform · MCP App + MCP + Hooks`
- 🟢 **[Video Annotator (`video-annotator`)](https://github.com/oldsixxiaolv/video-annotator)** — 零依赖右侧辅助栏逐帧视频审片工作台：支持逐帧画框/箭头批注、通过 MCP 发送 1:1 局部裁剪、4 帧动态条与像素 Diff 证据包，并本地分屏 A/B 对比 v1/v2 渲染成片。`Cross-Platform · Aux Pane Sidecar + MCP + Hooks + Skill`
- 🟢 **[AGY Market (`agy-market`)](https://github.com/Yawanaika/agy-market)** — MIT 开源可视化社区插件市场与管理器：集成原生本地 MCP 服务、交互式 SEP-1865 MCP App 控制台、插件静态能力扫描、WebDAV/Gist 备份同步与中英双语 Web 展示站。`Cross-Platform · MCP App + MCP + Skill + Rules`
- 🟢 **[agy-run（快捷命令）](https://github.com/pzpupu/agy-run)** — 零依赖侧边栏任务启动台，零配置自动识别 12+ 语言清单、JetBrains IDEA 与 VS Code 配置，支持双列 ANSI 日志、URL 探测、PGID 清理与 Agent 自动感知，空闲零 Token 开销。`Cross-Platform · Aux Pane Sidecar + Hook`
- 🔵 **[Colab Studio (`colab-studio`)](https://colab.isdou.dev/)**（[源码仓库](https://github.com/isdou/colab-studio)） — 零代码 Google Colab 云端 GPU 创作工作台：多账号算力点聚合切换、18 个内置 AI 场景（MiniMax-H3、ComfyUI、faster-whisper、F5-TTS、Demucs、SDXL-Turbo、Qwen2.5）、独立防忘关看门狗与零对话额度消耗。`macOS · MCP App + Skill + Rules`
- 🟢 **[Article Studio (`article-studio`)](https://article.isdou.dev/)**（[源码仓库](https://github.com/isdou/article-studio)） — 零依赖左聊右活页纸写作 MCP App，支持双击原地改字、划线批注绿底微 Diff 验收、Session 级版本快照、双语切换与公众号/X/Markdown 导出。`Cross-Platform · MCP App + Skill + Rules`
- 🔵 **[Worktree Cleaner (`worktree-cleaner`)](https://worktree.isdou.dev/)**（[源码仓库](https://github.com/isdou/WorktreeCleaner)） — 原生 macOS 14+ Liquid Glass Git worktree 巡检与安全清理工具（含 MCP App），覆盖 Codex/Claude Code/Cursor/Trae，带 lsof 进程锁、.env 备份、缓存瘦身与废纸篓撤销。`macOS · Swift App + MCP App + Skill`
- 🔵 **[AGY Stickers (`agy-stickers`)](https://github.com/Vort3x-k/agy-stickers)** — 纯本地中英双向斗图与表情包 MCP App：AI 按语境 0 图片 Token 自动回复表情，支持 Alt+E 弹窗与打字语义联想发原速 GIF、拖入文件夹四级去重、16 图合一 4×4 PNG 识图，以及可选 Sidecar+CDP / 可逆 ASAR 增强。`Cross-Platform · MCP App + Hook + Skill`
- 🟢 **[Skill Hub (`agy-skill-hub`)](https://github.com/my199511/agy-skill-hub)** — 零依赖只读 `global` + `aux_pane` 双入口 MCP App 技能中心：盘点插件、全局、项目与内置已安装/可用 Skill 及 `/` 指令，内置 80+ 中文导读、完整 `SKILL.md` 与 Token 透视及一键对话投递。`Cross-Platform · MCP App + Skill`
- 🟢 **[Patchboard](https://github.com/omm-prog/Patchboard)** — 零运行时依赖的本地 PR 式 Git Diff 与 Hunk 审查工作台：支持双栏/统一视图、带偏移检测的行级批注、单块暂存/还原（需确认）及一键回传对话。`Cross-Platform · MCP App + Skill`
- 🟢 **[Git Graph (`antigravity-git-worktree`)](https://github.com/Lynn-zy/antigravity-git-worktree)** — 零依赖的右侧辅助栏 VS Code 风格源代码管理与 SVG 提交图表：监听 `workspace-change` 与 `fs.watch` 自动跟随当前对话的 Git Worktree，支持暂存、提交、同步、提交详情卡与原生 `fileView` 打开文件。`Cross-Platform · Aux Pane Sidecar`
- 🟢 **[Prompt Search (`prompt-search`)](https://github.com/dgj2019314686-cell/antigravity-prompt-search)** — 零依赖侧边栏 MCP App，仅索引本地对话记录中的用户显式提问（`USER_EXPLICIT`），支持关键词优先（SQLite FTS5 三元组 + 中文短词回退）与语义优先检索，可按全局、单项目或单会话过滤。`Cross-Platform · MCP App + MCP + Skill`
- 🟢 **[Prompt Optimizer (`prompt-optimizer`)](https://github.com/dgj2019314686-cell/antigravity-prompt-optimizer)** — 零依赖侧边栏提示词优化 MCP App：默认免配调用 Antigravity 本地内置模型（亦支持自定义 OpenAI 兼容/Gemini/Ollama 接口），提供快速模式（参考文件+草稿）与深度模式（历史语义召回）。`Cross-Platform · MCP App + MCP + Skill`
- 🔵 **[EazyReader for Antigravity](https://github.com/Chiadok/eazyreader-antigravity-plugin)** — 将 Antigravity 连接到托管的 EazyReader MCP 服务器（Streamable HTTP，无需登录），提供三个只读工具和 `/read-in-eazyreader` 技能，让智能体把写好的 Markdown 显示为清晰的阅读视图，或生成 Open in EazyReader 链接。`MCP + Skill`
- 🔵 **[Antigravity SSH Ops (`ssh-ops`)](https://github.com/uigo624/antigravity-ssh-ops)** — 侧边栏 SSH 与 SFTP 工作台 MCP App，支持多服务器会话、多标签 xterm.js 终端、SFTP 文件浏览与在线编辑、拖拽上传下载，以及 `~/.ssh/config`、ProxyJump 跳板机与 RemoteForward 端口转发。`Cross-Platform · MCP App + MCP + Skill`
- 🟢 **[Workspace Hub (`workspace-hub`)](https://github.com/ruting2819/workspace-hub)** — 纯本地运行的 MCP App 看板：支持多项目聚焦流图、时间泳道、三轨前情回溯地铁图、Token 体积树图与跨项目文件盒，含默认 `SessionStart` 自动命名钩子（文件定位与休息弹窗仅限 Windows）。`Cross-Platform · MCP App + MCP + Hooks`
- 🟢 **[Chat to Image (`chat-share-image`)](https://github.com/anbs01/antigravity-chat-share-image)** — 将本地 Antigravity 会话导出为 750px 暗黑/明亮双模高清长图卡片，支持代码语法高亮、4000px 自动分页切片、剪贴板直写与纯本地零 Token 渲染。`Cross-Platform · Aux Pane Sidecar`
- 🟢 **[Daily Work Summary（每日工作总结）](https://github.com/shaojiuli/antigravity-daily-work-summary)** — 毫秒秒开的工作总结辅助栏与网页版时间轴：支持跨凌晨作息分天、启动自动补漏、精简/详细日报与周报月报、双语切换、内联编辑及 JSON/Markdown 导出。`Cross-Platform · Aux Pane Sidecar + Skill`

### 桌面界面套件与步骤交互增强

- 🔵 **[Antigravity Max (`agy-max`)](https://github.com/wangbingnan136/agy-max)** — 面向 Antigravity 2.0 的综合工作台增强插件：集成可开关的 `agy-fast` 加速引擎、辅助栏文件树、类 Codex 搜索/Git/目标工程流、Prism 光学美化、上下文与额度看板及多账号切换。`Sidecar + MCP + Hooks`
- 🔵 **[AGY Powertools](https://github.com/WhiteBr1ck/agy-powertools)** — Antigravity 2.0 原生界面增强套件：支持类 Codex 紧凑排版与阶段汇报、上下文与缓存监控、会话分支及本地用量面板。`Desktop UI`
- 🔵 **[Obsidian Prism（黑曜棱镜）](https://github.com/RMvdesi/obsidian-prism)** — 面向 Google Antigravity 的原生光学界面套件：包含四套深浅配色、阻尼弹簧动效、会呼吸的 512K 上下文试管、推理等级滑块、像素伙伴与双对话模式。`Desktop UI`
- 🔵 **[Gemini Elements](https://github.com/richuff/gemini-elements)** — 化学元素周期表模型选择器插件，将 Gemini 4 元素模型映射至周期表网格，支持三段式磁吸推理强度滑块与静默切换。`Sidecar + Hooks + Skill + CDP`
- 🟢 **[AGY Console (`agy-monitor`)](https://github.com/aishadiaodeqishui/agy-monitor)** — 零依赖、零侵入的侧边栏控制台插件：集实时上下文与配额遥测、多 Agent 协作拓扑与类 Codex 历程追踪、输入框圆环 HUD、主题美化与可插拔桌宠工作室于一体。`Aux Pane Sidecar + HUD`
- 🔵 **[AGY Claude Style](https://github.com/0DNANCY/agy-claude-style)** — 支持 Windows / macOS / Linux 的一体化界面重塑、多语言本地化、Token HUD 遥测增强与可交互像素小螃蟹桌宠（`Clawd`）插件。`Desktop UI + HUD`
- 🔵 **[Antigravity Pulse](https://github.com/yangyu2004/antigravity-pulse)** — 提供 Claude 风格内联步骤卡片、生命周期卡死监测与实时 Token 吞吐量仪表盘。`Desktop UI + Telemetry`
- 🔵 **[Anti-Claude](https://github.com/hongqi7/Anti-Claude)** — 通过零改包运行时 CDP 注入，将 Claude.app 风格的边做边说节奏、实时 `TodoWrite` 进度卡片与界面质感引入 Antigravity 桌面端。`Desktop UI`
- 🟢 **[Antigravity Action Launchpad](https://github.com/404kidwiz/antigravity-action-launchpad)** — 零框架内联 MCP App（`ui://`）与规则插件，以单行快捷键命令条（`1`–`3`）、悬停 `Why`/`What` 决策检视器、`ChoicePicker` 选项芯片与两步确认护栏替代重复输入 `"go"`。`Cross-Platform · MCP App + Rules`
- 🔵 **[AntiGravity Features (Toolkit)](https://github.com/WiseYaroslav28/antigravity-features-v2)** — 100% 本地 MIT 跨平台套件：4 层对话记忆（SQLite FTS5、关联图、离线 ONNX）、BYOK `gemini-decision-1` 零输出 Token MCP、12 语言界面（含简繁中文）、Context X-Ray、书签、`/guide` 与 Wrapped 导出。`Desktop UI + MCP + Skills`
- 🔵 **[agy-open-with](https://github.com/Carsonn-Liu/agy_open_with)** — 零依赖无头 Sidecar CDP 桥接插件（随 Antigravity 同生同灭、无需外部 Node），为文件链接右键与右侧栏 `⋮` 菜单追加系统已注册外部应用（真实图标、默认标记、系统选择器），内置可选 CDP 启动助手且拒绝启动可执行文件。`macOS · Sidecar + Desktop UI`
- 🟢 **[Liquid AI Cockpit（`liquid-ai-hud`）](https://github.com/idhdi/liquid-ai-hud)** — 面向 Antigravity 的液态玻璃辅助栏 HUD：gooey 思考脉冲、菲涅尔边缘光、3D 玻璃景深与焦散漂移，一眼读出 AI 状态；接本地 daemon（SSE）、零依赖 Node SDK 与 DSH bridge，并经真实 agent 事件验证。`Aux Pane Sidecar · 零依赖`

---

## 遥测监控、上下文窗口与 CLI 状态栏

*100% 本地优先的观测插件、MCP App、系统托盘小组件与终端状态栏，用于实时追踪生成速度（`tok/s`）、上下文窗口预算、Prompt 缓存命中率与模型额度消耗。*

### 桌面悬浮窗、菜单栏与输入框监控

- 🟢 **[AGY Vitals (`agy-vitals`)](https://github.com/2fa0/agy-vitals)** — 零依赖纯本地只读监控套件（原 `agy-statusline`），同时集成 macOS 刘海 HUD、右侧常驻面板 `AGY Desktop Status` 与 Zig 构建的 CLI `statusLine`，实时追踪 `tok/s`、上下文曲线、缓存命中率与配额倒计时。`macOS HUD + Sidecar + CLI statusLine`
- 🟡 **[ag-vario](https://github.com/Staaaying/ag-vario)** — 面向 macOS Antigravity 2.0 的只读观测 HUD：支持多窗格分屏独立展示会话 Token、5 类上下文构成与子代理状态，顶栏提供 `5h`/`7d` 额度圆环与 30 天用量热力图。`macOS · Desktop HUD`
- 🟢 **[AGY Usage (`qiudai0627`)](https://github.com/qiudai0627/agy-usage)** — 纯本地实时额度与 Token 监控套件，集成 macOS 防刘海 Swift 悬浮胶囊、Windows 任务栏小组件、CLI `statusLine` 与 11 语言网页看板，支持 Gemini 与 Claude/GPT 双池独立倒计时。`Desktop HUD + CLI statusLine`
- 🟢 **[usage (`aqua5230`)](https://github.com/aqua5230/usage)** — 纯本地无遥测的 macOS 顶部菜单栏与 Windows 系统托盘小工具，将 Antigravity、Claude Code、Codex 与 Grok CLI 的 5 小时/周配额、消耗速率与 HTML 成本报告固定在屏幕角落。`macOS / Windows Tray`
- 🔵 **[AGY Capsule](https://github.com/Lumidarin/agy-capsule)** — 直接在 Antigravity 输入框（Composer）内嵌展示上下文占用、模型配额、Token 细分与生成速率指标。`Composer HUD`
- 🔵 **[GravityBox](https://github.com/Enzoo404/gravitybox)** — 零改包伴侣，提供自适应输入框 HUD（`tok/s`、缓存命中率与上下文水位）、双语热汉化、5 小时/周配额、只读 SQLite 费用核算、四阶段安全切号与免 TUN 代理。`macOS / Win · HUD + Switcher`
- 🔵 **[AGY Quota Usage (`agy-quota-usage`)](https://github.com/Yaoguang-Lili/agy-quota-usage)** — 零依赖 MIT 独立插件：经本机回环 CDP 在 Antigravity Desktop 原生每轮底部操作栏挂载周额度消耗胶囊（Gemini/Claude/Argon），支持起跑快照、延迟结算复核、本地历史与毛玻璃详情卡（零工具 MCP，0 上下文开销）。`Desktop HUD + MCP`

### 交互式 MCP App 上下文与配额看板

- 🟢 **[ContextRadar](https://github.com/eatingDream-antigravity-plugins/ContextRadar)** — 基于原生 Rust 构建的上下文遥测 MCP App，支持三路冷缓存归因分析、前缀安全切片蒸馏与受控 `/compact` 及 `target:new` 跨会话接力。`Rust MCP App`
- 🟢 **[Context Lens](https://github.com/Bileneret/context-lens)** — 本地只读 MCP App（`ui://`）上下文与缓存监控器：默认零提示词开销（`visibility: ["app"]`），提供压缩预算与原生窗口双上限、`node:sqlite` Token 构成拆分、三端视图及一键交接摘要。`MCP App`
- 🟢 **[Token Tracker](https://github.com/xzha0637-design/token-tracker)** — 本地只读零依赖 MCP App，覆盖分模型 Token 看板、缓存 TTL 倒计时、10 类上下文拆解、单步膨胀定位、0-LLM `/context` 快捷 Hook、终端 `statusLine` 与工作区 Codex 迁移。`MCP App + Hooks + Skill + CLI statusLine`
- 🟢 **[Antigravity Context Card](https://github.com/Shawn1565/antigravity-context-card)** — 零侵入 MCP App 侧边栏、纯标准库 CLI `statusLine` 与本地个人风格建议回复插件（支持桌面端一键 `Send` 或 `tmux` `Alt+y`），同步追踪 512K 压缩余量、三类 Token 拆分与缓存命中率。`MCP App + Hooks + CLI statusLine`
- 🟢 **[Qufu Antigravity Monitor](https://github.com/QufuLabs/qufu-antigravity-monitor)** — 零 Token 本地模型配额监控插件：通过 `agy -p "/usage"` 追踪 Gemini 与 Claude/GPT 的 5 小时及周限额秒级倒计时，结合 `aux_pane`/`global` MCP App 与可选 Windows 置顶无边框迷你栏。`MCP App + Windows HUD`
- 🟢 **[Context Dock](https://github.com/gjellerup1857/antigravity-context-dock)** — 零依赖本地对话健康监控 MCP App，直读 `transcript.jsonl` 计算五维健康分，提供自定义色盘轮次热力条、0-Token 提醒 Hook、膨胀元凶定位与一键 `target:new` 智能交接（`/handoff`）。`Cross-Platform · MCP App + Skills + Hooks`
- 🟢 **[Antigravity Token Autopsy](https://github.com/tbpfs/antigravity-token-autopsy)** — 零依赖纯离线 Python MCP App 与诊断技能，审计本地日志中四大周配额消耗元凶与 Effort Tier 占比，并生成脱敏版一键 Smart Handoff 交接提示词。`Cross-Platform · MCP App + Skill`
- 🟢 **[AGY Relay](https://github.com/QuasarForge-boy/agy-relay)** — 零依赖原生 MCP App（`aux_pane`/`global`）与 CLI，提供五类 KV-Cache 破冰归因、三层耗时瀑布图、20K 自定义预算与 64 字符 MCP 命名审计，以及 0-LLM 脱敏 `target:new` 一键交接。 `Cross-Platform · MCP App + CLI`

### 辅助栏遥测面板与本地用量账本

- 🟢 **[Antigravity Status Bar (`antigravity-status-bar`)](https://github.com/ballShell/antigravity-status-bar)** — 直读本地 SQLite + Protobuf 的只读右侧状态栏，提供分段上下文条与压缩刻度、缓存与思考占比、多模型等值费用估算、后台任务/子代理实时日志及可折叠 Checkpoints 时间线。`Aux Pane Sidecar`
- 🟢 **[Antigravity Dashboard](https://github.com/ShZbz/antigravity-dashboard)** — 支持 Desktop、IDE 与 CLI 的实时 Token 遥测与 Rust 加速本地用量账本。`Rust + Sidecar`
- 🟢 **[Antigravity Usage & Speed Monitor](https://github.com/yuhuan-dev/antigravity-usage-monitor)** — 零外部 npm 依赖的本地监控工具，覆盖 Antigravity 2.0、IDE 与 CLI 的 Token 用量、上下文窗口、配额、生成速率（`TPS`）、首字耗时（`TTFT`）及子代理统计。`Sidecar + CLI`
- 🟢 **[Antigravity Context Viewer](https://github.com/elviscjn-cjn/antigravity-context-viewer)** — 支持多语言的 Google Antigravity 2.x 上下文与用量看板，实时展示当前会话上下文占用、各模型剩余配额、生成速率以及 Desktop 与 CLI 历史 Token 消耗。`Sidecar`
- 🟢 **[Antigravity Context Window Monitor](https://github.com/AGI-is-going-to-arrive/Antigravity-Context-Window-Monitor)** — 实时监测会话上下文构成比例、双水位线预警（`Compaction` 与 `200k` 档位）以及主从角色路由计价归因。`Telemetry`
- 🟢 **[AGY Lens (`xukp20`)](https://github.com/xukp20/agy-lens)** — 本地只读桌面端遥测 Sidecar，内置 Prompt 缓存观测台、长上下文成本分析与日历热力图。`Aux Pane Sidecar`
- 🟢 **[Antigravity Status Monitor](https://github.com/rimenine/antigravity-status-monitor)** — 实时追踪 Agent 执行阶段、Lifecycle Hooks 与上游连通性的 Sidecar，快速区分正常思考与静默卡顿。`Sidecar + Hooks`
- 🟢 **[AGY Context (`ahmetdotsh`)](https://github.com/ahmetdotsh/agy-context)** — 原生 Sidecar 插件，用于查看实时上下文窗口构成、Prompt 缓存效率与单轮 Token 明细。`Aux Pane Sidecar`
- 🔵 **[AGY Context (`richuff`)](https://github.com/richuff/agy-context)** — 纯本地 Antigravity 会话统计插件，提供侧边栏面板与全局总览仪表盘，展示 Token 用量、上下文窗口消耗、成本估算、活跃时长、工具调用与文件变更活动。`Sidecar + Skill + CDP`
- 🟢 **[AGY Usage (`ahmetdotsh`)](https://github.com/ahmetdotsh/agy-usage)** — 原生 Sidecar 插件，统计历史 Token 用量、API 等价成本估算与缓存节省金额。`Aux Pane Sidecar`
- 🟢 **[AGY Context Dashboard](https://github.com/wycocoyu/agy-context-dashboard)** — 实时展示 Antigravity 上下文窗口、Token 消耗、缓存命中率与额度状态的仪表盘插件。`Sidecar`
- 🟢 **[Antigravity Desktop Context](https://github.com/dimitr-io/antigravity-desktop-context)** — 面向 Antigravity 2.0 桌面端的实时 `/context` 侧边栏透视面板。`Aux Pane Sidecar`
- 🟢 **[Antigravity Context Intelligence](https://github.com/souhhcong/antigravity-context-intelligence)** — 本地上下文窗口监控：10 类 Token 拆分、缓存命中率与未命中原因、自学习压缩阈值、会话成本与配额、4 标签页 `agy` TUI，以及可选护栏 Hooks，默认遥测零额外 LLM Token。`Aux Pane Sidecar + CLI statusLine + IDE Extension`
- 🟢 **[Ostrakon](https://github.com/ostrakon-app/antigravity-plugin)** — 通过生命周期钩子将会话、轮次、工具、MCP、子代理与技能事件（含 Token 计数与成本估算）发送到你自托管的 Ostrakon 服务器用于看板；未配置 API 地址与密钥前不发送任何数据。`Hooks + Skill`

### Antigravity IDE 与 VS Code 配额面板

- 🟢 **[Antigravity Cockpit (`vscode-antigravity-cockpit`)](https://github.com/jlcodes99/vscode-antigravity-cockpit)** — 面向 Antigravity IDE 与 VS Code 的配额监控扩展，内置可视化 Webview 仪表盘、QuickPick 快捷切换栏与模型额度分组。`IDE Extension`
- 🟢 **[Antigravity Panel](https://github.com/n2ns/antigravity-panel)** — 面向 Antigravity IDE 的侧边栏实时配额监控与会话缓存管理面板，追踪 Gemini / Claude / GPT 的 5 小时与周限额、消耗趋势与剩余续航预测。`IDE Extension`
- 🟢 **[Antigravity Usage Quota](https://github.com/PrySky-Labs/token-limits-monitor)** — 零外部依赖（`MIT`）、100% 纯本地只读的 5 小时窗口重置倒计时、AI 积分监控、订阅划算度（ROI）与单项目美元成本追踪器，兼容 Antigravity 2.0/IDE、Gemini CLI、Claude Code、Codex 与 Cursor（零联网请求与封号风险）。`IDE Extension + Plugin + MCP + Skill`

### 终端 CLI 状态栏 (`agy`)

- 🟢 **[AGY Powerline](https://agy-powerline.com/)**（[源码仓库](https://github.com/wassim-azi/agy-powerline)） — 零依赖 `agy` CLI 状态栏，支持 Gemini 与 Claude 额度节奏提示、上下文进度条、Git 状态组件、22 套主题及终端 TUI 与[浏览器](https://agy-powerline.com/configure/)可视化配置器。`CLI statusLine`
- 🟢 **[Neuromancer](https://github.com/CountZero-ono/neuromancer)** — 零依赖纯 Python 3 终端 `statusLine`（兼容 `agy` 与 Claude Code），支持自适应 2/3 行布局、压缩后上下文比例、`5H`/`7D` 重置倒计时、`Planner → Executor` 双模型遥测、Git 状态与 3 套图标主题。`CLI statusLine`
- 🟢 **[AGY HUD (`GabrielCabrera`)](https://github.com/GabrielCabrera/agy-hud)** — 基于纯 Bash 3.2+ 与 `jq` 构建的 `agy` CLI 单行 `statusLine` 及动态终端标题栏（`title`）HUD，支持按模型族路由 `5h`/周配额倒计时、缓存命中率、宽度自适应与 Git 状态缓存。`CLI statusLine + title`
- 🟢 **[gravity-hud](https://github.com/sb1733831438-maker/gravity-hud)** — 零运行时依赖、纯离线运行的 `agy` CLI 状态栏，展示当前模型、Git 分支、上下文占用、配额重置倒计时，并增量解析会话 transcript 呈现工具调用、子代理与待办进度。`CLI statusLine`
- 🟢 **[Antigravity CLI Statusline (`AndyAWD`)](https://github.com/AndyAWD/antigravity-cli-statusline)** — 跨平台多语言 `agy` CLI 状态栏与配套 Skill，集中呈现 API 配额、Token 用量、Git 分支状态与系统资源占用。`CLI statusLine + Skill`
- 🟢 **[Statusline HUD (`linbo0518`)](https://github.com/linbo0518/antigravity-hud)** — 基于纯 Bash + `jq` 构建的自适应多行终端 `statusLine` 与交互式 `/hud` 配置插件。`CLI statusLine + Skill`
- 🟢 **[Antigravity CLI Statusline (`weby-homelab`)](https://github.com/weby-homelab/antigravity-cli-statusline)** — 响应式高信息密度的 Antigravity CLI（`agy`）终端状态栏插件。`CLI statusLine`
- 🟢 **[AGY HUD (`franksde`)](https://github.com/franksde/agy-hud)** — 轻量级 Antigravity CLI 状态插件，集中展示上下文用量、配额比例、当前模型信息与 Agent 运行态。`CLI statusLine`

---

## 性能加速、跨会话记忆与多智能体编排

*减少冗余轮次、守护上下文预算、持久化跨对话记忆、执行规范驱动开发（SDD）与多 Agent 闭环协作插件。*

### 轮次加速、上下文防护、记忆与会话管理

- 🟢 **[AGY Fast](https://github.com/INK-Q/agy-fast)** — 非侵入式 MCP 加速插件（支持 CLI / Desktop / IDE），在不破坏原生 UI 与 Diff 视图的前提下减少冗余工具轮次与 Token 开销。`MCP + Rules`
- 🟢 **[AGY Dart](https://github.com/zou172866/Antigravity-agy-dart)** — 零依赖综合增强插件：融合 KV-Cache 自动保温、本地 SQLite FTS5 上下文配额保护、崩溃会话恢复、批量工具加速与实时 Sidecar 仪表盘。`Sidecar + MCP + Hooks`
- 🟢 **[AGY Fast IO](https://github.com/oil-oil/agy-fast-io)** — 让 Antigravity 少走冗余回合、减少非必要等待的轻量本地规则插件。`Rules`
- 🟢 **[Antigravity Context Mode](https://github.com/Domush/antigravity-plugin-context-mode)** — 本地优先的上下文窗口保护插件，拦截超长终端输出、构建日志与大文件刷屏，可削减 90%+ 无效上下文膨胀。`Context Guard`
- 🟢 **[agy-memory](https://github.com/maxLWS/agy-memory)** — 零依赖本地跨对话记忆插件（CLI / Desktop / IDE）：启动注入只读快照，支持对话流、产物与 Swarm 面板全文检索、文件/报错历史回溯、带修订校验的 Markdown 笔记及本机 Codex/Claude 会话联查。`MCP + Hooks + Rules + CLI`
- 🟢 **[agy-guard](https://github.com/q18270781127-ai/agy-guard)** — 纯本地运行的 Antigravity 安全护栏与审计插件（2.0 / IDE / CLI）：通过 `PreToolUse` 拦截高危命令与越界写入，自动保存 SHA-256 写前快照与 `diff`/`restore` 回滚，并提供离线插件安全审计。`MCP + Hooks + Rules + CLI`
- 🟢 **[Antigravity Conversation Renamer MCP](https://github.com/falconchen/antigravity-conversation-renamer-mcp)** — 基于 `node:sqlite` 的本地 MCP 服务（含 `/rename` Skill 与话题偏离自动更新 Rule），免重启在 `.pbtxt`、SQLite FTS5 与 Protobuf 缓存间原子同步重命名会话标题。`MCP + Skill + Rules`
- 🟢 **[Session Title](https://github.com/Daytimeflow/agy-session-title)** — Google Antigravity 会话结构化自动命名插件，支持零配置与后台异步双模式、手改标题自动上锁，以及中英双语 MCP App 面板实现历史批量预览、5 步回退与一键撤销。`macOS · Linux · Windows · MCP App + Hooks + Skill + Rules`
- 🟢 **[Anti-Power](https://github.com/mikessslxxx/anti-power)** — 本地会话浏览与清理工具，支持集中查看并按需清理 Antigravity 桌面端与 `agy` CLI 的历史对话数据。`CLI / Session Utility`
- 🟢 **[Compaction Guard](https://github.com/Riho-He/antigravity-compaction-guard)** — 纯 Python 3.9+ 标准库零依赖上下文守护与 SHA-256 固定版本 `/handoff` 接力插件：在 260k/300k 首字延迟悬崖前预警，支持崩溃安全会话对账与只读本地日志自测报告卡。`macOS · Linux · Hooks + Skill + Rules`
- 🟢 **[Token Saver](https://github.com/PrySky-Labs/context-copy-tokens)** — 零外部依赖（`MIT`）、100% 纯离线工作区重度 Token 文件审计、代码函数签名骨架提取（节省 75% 上下文）与精简 `git diff` 打包插件。`Plugin + MCP + Skill + IDE Extension`
- 🟢 **[Env Shield](https://github.com/PrySky-Labs/cloak-env-secrets)** — 零外部依赖（`MIT`）、100% 纯离线密钥泄露扫描器（脱敏输出，绝不把明文密钥带入上下文）、`.env.example` 脱敏模板生成与 `.gitignore`/`.claudeignore`/`.cursorignore`/`.aiexclude` 一键锁定。`Plugin + MCP + Skill + IDE Extension`
- 🟢 **[Agent Primitives (`ap`)](https://github.com/xgbtxy/ap)** — 纯 Rust MIT CLI 与 39 工具 MCP（`v2.117.0`，`io.github.xgbtxy/ap`）：10 语言 AST、跨合约 CEI 审计、PQC CBOM、FTS5 日志压缩、50 槽 WAL Undo 与 IPI/CRA 扫描。`Rust · Hooks + MCP + Skills + Rules + CLI`
- 🟢 **[Horon](https://github.com/Dataojitori/horon)** — 本地图谱记忆与钩子运行时（CLI / Desktop / IDE，也支持其他编码 Agent）：Agent 用 Python CLI 记下经验并挂到钩子事件上，事件发生时自动提醒，或在工具执行前拦截。`Python · Hooks + MCP + Skills + CLI`
- 🟢 **[Ora](https://github.com/gjellerup1857/antigravity-ora)** — 零原生依赖纯 Node.js ESM 插件，整合双代码/特性图谱 k-hop 切片、19 类密钥脱敏 CaptureOnce 日志防火墙、中英 BM25 跨代理追踪、证据门禁 DAG 编排与零 CDN 控制面板。`Cross-Platform · MCP App + Skill + Hooks`
- 🔵 **[AGY Multi-Session Kit](https://github.com/hippo0913/agy-multi-session-kit)** — 零依赖 Python 标准库 + Zsh（MIT）多会话并发套件：提供目录隔离启动器 `agyr`、基于 CDP `targetId` 的 Chrome MCP 标签归属护栏代理、桌面键鼠互斥锁与 6 色终端状态灯。`Linux · MCP Proxy + CLI + Statusline`
- 🟢 **[ECX](https://github.com/saksham10arora-dotcom/everything-claude-codex)** — MIT 许可的跨 Agent 共享记忆：`SessionStart` 钩子把最新的 Claude Code 与 Codex 对话及未读 Agent 邮件交给 `agy`，在其他 Agent 中开始的工作无需重新解释即可继续。`Python · Hooks`
- 🟢 **[Branch Keeper (`branch-keeper`)](https://branch.isdou.dev/)**（[源码仓库](https://github.com/isdou/branch-keeper)） — 零依赖本地 SQLite MCP 服务（遵循 IPP 协议），经人工显式确认保存暂缓产品决策分支、重访触发条件与下一步问题，支持新会话无损恢复。`Cross-Platform · MCP + Skill`
- 🔵 **[Memory Cloud](https://github.com/DomiAi2026/memory-cloud/tree/main/plugins/antigravity)** — Antigravity 云端记忆插件：通过 MCP 和生命周期 Hook，召回在 Claude Code、Codex、Cursor 等 Agent 里存下的记忆，换电脑、开新会话也能接着用。`MCP + Hooks + Rules`
- 🟢 **[chill](https://github.com/yerass11/chill)** — 面向并行智能体的 iOS / Android 构建队列：通过 `run_command` 的 `PreToolUse`/`PostToolUse` 钩子让 xcodebuild、Gradle 排队等待空闲名额，避免电脑过热，并让每个模拟器同一时间只服务一个构建。`macOS · Linux · Hooks + CLI`
- 🟢 **[Claude Note](https://github.com/crimeacs/claude-note)** — 供 Antigravity、Claude Code、Codex 与 OpenCode 共用的本地 Markdown 记忆循环（`MIT`）：通过 Hooks 在提问前召回笔记并在命令失败时检索修复方案（本地 QMD 混合检索），默认本地 fail-closed 出站策略。`macOS · Linux · Hooks + CLI`
- 🟢 **[Antigravity Rail](https://github.com/Lynn-zy/antigravity-rail)** — 零依赖 Agent 行为护栏插件：结合动态 `AGENTS.md`、三个 fail-open Hook 与侧边栏面板，提供分段写入档位、先回话与途中汇报（含可点击文件链接）及 9 种非拉丁脚本工具摘要语言匹配。`Cross-Platform · Aux Pane Sidecar + Hooks + Rules`
- 🟢 **[outfold](https://github.com/pohorg43/outfold)** — 面向 Antigravity、OpenCode、Pi 与 Claude Code 的零依赖 Node.js ESM 工具输出压缩插件：按结构压缩终端、日志与 MCP 输出，支持可逆 `lossless` / `smart` 模式、文件读写免疫与可选 RTK 级联。`Cross-Platform · Hooks + CLI`
- 🟢 **[TokenOps](https://github.com/theagentplane/tokenops/tree/main/integrations/antigravity)**（[源码仓库](https://github.com/theagentplane/tokenops)） — 本地诊断插件：读取 agy、App 与 IDE 的会话记录，按 token 消耗列出排名靠前的提示、原因与改进方法，无需调用模型；可选省流 Hooks 在缓存过期后的首条消息前提醒，并支持花费上限。`Cross-Platform · Hooks + Skills`
- 🟢 **[memhole](https://github.com/nanafy/memhole)** — 本地 SQLite 跨 Agent 记忆插件（`Apache-2.0`），以 EmbeddingGemma + FTS5 检索 Antigravity、Claude Code、Codex 等原始对话（LongMemEval-S 97.4%），零 API Key，含 `mem ✓` 状态栏。`MCP + Hooks + Skills + Statusline`

### 规范驱动工程流、Swarm 编排与深度研究

- 🛡️ **[Conductor (`gemini-cli-extensions`)](https://github.com/gemini-cli-extensions/conductor)** — 面向 Antigravity 与 Claude Code 的规范驱动开发（Spec-Driven Development，`Apache-2.0`）插件，引导智能体按「需求澄清 → 架构规划 → 分步实现」推进功能开发。`Skills + Workflow`
- 🟢 **[Superpowers for Antigravity](https://github.com/roundpilot/superpowers-antigravity)** — 原生适配 Antigravity 2.0 桌面端、IDE 与 `agy` CLI 的软件工程能力插件（MIT）：内置结构化头脑风暴、实施规划、测试驱动开发（TDD）与子代理驱动开发技能体系。`Skills + Subagents + Hooks`
- 🔵 **[Mission Control for Antigravity](https://github.com/todd866/antigravity-mission-control)** — 图形化 Antigravity 多会话控制中心（MCP App）：支持单轮 AI 摘要简报、跨 Mac 会话协同（`agy-status` / `agy-relay`）与 Flash / Carbon / Neon 自适应 AI Commander。`MCP App + CLI`
- 🟢 **[AGYStack](https://github.com/jtaroreh/agystack)** — 面向 Google Antigravity 的闭环软件工程工作流与多智能体（Swarm）编排插件。`Swarm + Skills`
- 🟢 **[oh-my-antigravity (`OmA`)](https://github.com/Joonghyun-Lee-Frieren/oh-my-antigravity)** — 面向 Antigravity CLI（`agy`）的上下文工程与多智能体团队协作工作流套件。`Skills + Subagents`
- 🟢 **[LitGravity](https://github.com/wjgoarxiv/litgravity)** — 轻量级 `agy` CLI 工程流插件（原 `antigravity-swarm`）：在提示词前加上 `lit`，即可自动串联规划、测试、代码审查与下一轮会话交接单。`Workflow + Rules`
- 🟢 **[Virtual Tech Company](https://github.com/bqhkda/virtual-tech-company)** — 基于 Google Antigravity Swarm 的开源多智能体研发流插件（`Apache-2.0`）：提供 `/discovery` 与 `/company` 闭环、Git worktree 隔离、锁定 `contracts.*` 契约、双 QA 流式并发与按需 UI/动效技能。 `Swarm + Subagents + Skills`
- 🟢 **[Front Desk (`front-desk`)](https://github.com/Novestars/antigravity-front-desk)** — 纯规则插件：主对话用低推理快模型秒回问答、读代码和小改动，重活自动派给固定 Gemini 4 Neon (High) 的 `/swarm` 后台 worker，完成后零 token 休眠。`Rules`
- 🟢 **[Antigravity Research Kit](https://github.com/sipki-tech/antigravity-research-kit)** — 零依赖、零 API Key 的多智能体深度研究插件：协同并行采集 `research-scout`、对抗式核查 `research-verifier` 与离线撰稿 `research-writer`，内置 SSRF 安全抓取、多源一手采集与确定性引用审计 CLI。`Skills + Subagents + CLI`
- 🟢 **[NotebookLM via Antigravity](https://github.com/MarcosNahuel/antigravity-plugin-cc)** — 借助 `agy` 实现本地版 NotebookLM：支持文件夹级文档摘要、相关性索引、带引用的综合问答、音视频转写与 HTML 研究报告导出。`Research Workflow`
- 🔵 **[imzala](https://github.com/asimokat/imzala-eklenti)** — MIT 开源土耳其判例与法规深度检索插件：通过 OAuth 接入托管版 imzala.net MCP（26 个工具，覆盖 1,160 万+ 裁判文书、引文逐字核验、双向引证图谱与 19 模式法务/税务精算），含 3 项技能（离线导出 UYAP UDF）与 2 个子代理。`MCP + Skills + Subagents`
- 🟢 **[Code Atlas](https://github.com/gurodino/code-atlas)** — 零依赖 `Apache-2.0` 代码架构分析插件，支持生成 `<agent-embed>` 交互式 HTML5 依赖图谱、循环依赖检测、反向 BFS 变更爆炸半径评估、导览卡片与架构健康度评分。`Skills + Subagent + CLI`
- 🟢 **[APT (Antigravity Project Threads)](https://github.com/agy-plugins/APT)** — 零依赖 MIT 并行工程套件（Antigravity 2.0 Desktop）：以总控 Coordinator 派发隔离 Git Worktree、只读与评审线程，支持 Antigravity / Codex / Claude 引擎、待决策看板、内联预览与分层记忆。`Aux Pane Sidecar + MCP + Hooks + Skill`
- 🟢 **[FoxSwarm](https://github.com/YanisYK/foxswarm)** — MIT 开源自适应多智能体编排插件：重构并锐化提示词，动态调度 2 至 50+ 并行专家，配备零 token 预检与三评委独立评审闭环，以及 4 标签实时辅助面板与 MCP App 监控。`跨平台 · Aux Pane Sidecar + MCP App + Skill`
- 🟢 **[CrewBee](https://github.com/CrewBeeLab/CrewBee/tree/main/integrations/antigravity)** — MIT 开源的 Agent Team 定义与任务执行工具，将可复用的 4 文件 Team 资产编译为原生 Antigravity 插件包（含主控 Leader、只读调查员与独立审查员）。 `Subagents + Skills + Rules`

### 云原生运维与常驻个人智能体助手

- 🔵 **[agy-hq](https://github.com/zjshen14/agy-hq)** — 轻量级主动式个人智能体操作系统（`Apache-2.0`），将常驻运行的 Mac 或 Linux Antigravity 工作站升级为支持定时巡检与上下文联动的全天候个人助手。`Go + Skills + Automation`
- 🛡️ **[SRE Extension (`gemini-cli-extensions`)](https://github.com/gemini-cli-extensions/sre)** — 官方开源（`Apache-2.0`）站点可靠性工程（SRE）扩展，为 `agy` CLI 与 Claude Code 提供云端线上故障排查、可观测性研判与应急诊断工具链。`Skills + Cloud SRE`
- 🛡️ **[Google Ads API Developer Assistant](https://github.com/googleads/google-ads-api-developer-assistant)** — Google Ads 官方开源开发助手（`Apache-2.0`），支持通过自然语言检索文档、生成 GAQL 查询并调试广告 API。`Official · Skills + Assistant`
- 🔵 **[AGY GCP Companion](https://github.com/ericsk/agy-gcp-companion)** — 在 Antigravity 内直接查看 GCP 项目、账单账户、预算水位与 BigQuery 当月支出。`GCP + MCP`
- 🔵 **[Publora](https://github.com/publora-team/antigravity-publora)** — 通过 OAuth 连接托管版 Publora 远程 MCP（免 API Key）并附带 9 个 `SKILL.md` 技能包，支持起草、定时并跨 X、LinkedIn、YouTube、TikTok、Telegram 等十余个社媒平台发布内容。`MCP + Skills`
- 🔵 **[BulkPublish](https://github.com/bulkpublish/bulkpublish-ai-toolkit)** — MIT 许可插件，连接托管版 BulkPublish 远程 MCP（登录时需填写 BulkPublish API Key），附带 38 个 `SKILL.md` 技能包，支持在 15 个社媒平台起草、定时与发布帖子，管理媒体与频道并查看数据分析。`MCP + Skills`
- 🔵 **[LogBrew](https://github.com/LogBrewCo/observability)** — MIT 许可的插件（位于 `plugins/logbrew`），通过 OAuth 接入托管的 LogBrew MCP 服务，并附带 4 个技能，用于排查线上错误、为应用接入错误监控、查看产品分析，以及在发布后检查新版本。可用 `agy plugin install` 安装。`MCP + Skills`
- 🔵 **[IPRwise](https://github.com/asimokat/iprwise-eklenti)** — MIT 全球知产、WIPO 与 EPO 插件：OAuth 接入只读 IPRwise MCP（28 个工具：191 国规则、绝限与官费、EPO OPS/INPADOC 专利、Nice 2027/MGS、马德里/海牙/PCT 及 2.5 万+ 律师），含 5 技能与 2 子代理。`MCP + Skills + Subagents`
- 🔵 **[AxiVault MCP Toolkit](https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit)** — 零依赖 MIT 插件，包含本地 stdio 与远程 Streamable HTTP MCP 及技能包，支持 EVM 字节码审计、GHSA+EPSS 供应链漏洞筛查、DeFi 免费样本预览（完整查询按次走 x402 Base USDC）与 Token 成本测算。`Plugin + MCP + Skill`
- 🔵 **[Termalin](https://github.com/termalinapp/termalin-plugin)** — MIT 许可的插件，通过 OAuth 接入托管的 Termalin MCP 服务（商业服务），附带 10 个技能：在自己的服务器上执行命令、通过 SFTP 编辑文件、查询数据库、查看指标与告警；经由出站 Connector 连接，智能体无需 SSH 密钥。`MCP + Skills`
- 🔵 **[SkyAccess](https://github.com/sky-access/skyaccess-mcp)** — MIT 许可插件（位于 `integrations/antigravity/skyaccess`），连接托管版 SkyAccess 远程 MCP 服务（免费且免 API Key），支持搜索 5,000+ 实时私人飞机空腿航班、获取包机报价估算并提交预订请求（不涉及在线支付）。`Remote MCP`
- 🔵 **[MCPMails](https://github.com/FlicLabs/mcpmails-mcp)** — MIT 插件及 3 项技能，连接远程 Streamable HTTP MCP（`https://mcpmails.com/mcp`），支持实体 USPS 邮件（明信片、挂号回执、平信、支票、EDDM）与邮件；查价免费免密钥，实际邮寄按件走 Stripe/x402。`MCP + Skills`
- 🔵 **[imzala: Mali Müşavir & Vergi](https://github.com/asimokat/imzala-musavir-eklenti)** — MIT 土耳其财税会计与审计插件：OAuth 接入 imzala.net MCP（1.8 万+ GİB 税务裁定、最高行政法院税务判例、税法原文、增值税代扣与 191-391 对账、试算表异常检测、税历现金流预测），含 3 技能（离线 UYAP UDF）与 2 子代理。`MCP + Skills + Subagents`
- 🔵 **[A7s Analytics (A7s.ai)](https://github.com/A7s-AI/a7s)** — MIT 插件含 4 项离线技能与 3 个零依赖静态审计脚本（排查埋点、PII 泄露与 AI 爬虫/llms.txt，免账号无联网），并支持通过 `mcp_config.json` 接入托管 Streamable HTTP MCP（`https://a7s.ai/mcp`，OAuth/API Key，含免费层与付费方案）。`MCP + Skills`
- 🔵 **[Hermes Labs Evidence Review](https://github.com/hermes-labs-ai/.github/tree/main/plugins/evidence-review-antigravity)**（[源码仓库](https://github.com/hermes-labs-ai/.github)） — MIT 许可插件，位于 `plugins/evidence-review-antigravity`，提供四项只读 MCP 工具，用于衡量评测覆盖率、计算缺少评测结果时通过率的上下界，并检查故障简报是否具备评审所需证据。托管 MCP 服务无需账号或 API 密钥。`Remote MCP`
- 🔵 **[Health Vietnam](https://github.com/healthvietnam/healthvietnam.com)** — CC-BY-4.0 医疗健康套件：含 5 项临床与营养 `SKILL.md` 技能、免鉴权 Streamable HTTP MCP（`https://healthvietnam.com/mcp`，5 项工具覆盖 8 种语言）、16 个 WHO 亚太临床计算器与 15 语种健康目录。`Remote MCP + Skills`
- 🔵 **[Equibles](https://equibles.com/docs/mcp/antigravity)**（[源码仓库](https://github.com/daniel3303/stock-market-mcp-server)） — 托管 Equibles MCP 的 Antigravity 接入指南与 MIT `SKILL.md`（商业服务，OAuth 或 API Key，免费版每日 100 次请求）：SEC 文件、财务报表、13F 持仓、内部人交易、财报电话会文字稿与股价。`Remote MCP + Skill`
- 🔵 **[Rush](https://github.com/phnx-labs/rush-mcp/tree/main/plugins/rush-cloud)**（[源码仓库](https://github.com/phnx-labs/rush-mcp)） — MIT 许可的插件（位于 `plugins/rush-cloud`），接入托管的 Rush MCP 服务（OAuth 或 API key；商业服务），附带 6 个技能：把任务交给云端智能体并取回 PR、报告、文件或答案，并行运行多个任务，保存可复用的智能体。`MCP + Skills`
- 🔴 **[SeedTopic MCP](https://seedtopic.com/api-docs#mcp)**（[源码仓库](https://github.com/Pocketaigc/seedtopic-mcp)） — MIT 零依赖 Python 3.10+ stdio MCP 服务（v0.1.1，含非 root Dockerfile 与 Antigravity 配置生成），封装 SeedTopic API v1 共 7 项工具：免费版规与风险预检、幂等 Reddit 发帖/评论/楼主回复（商业 API Key）。`Local MCP · Python/Docker`
- 🔵 **[Mario Radar](https://github.com/SimplibotAI/mario-plugin)** — MIT 插件，通过生命周期钩子与技能列出项目依赖的服务和软件包，并在会话启动时提示影响它们的数据泄露与严重漏洞；仅向远程服务发送名称，需免费账号。`Hooks + Skill`

---

## 浏览器自动化、Computer Use 与创意工作流

*打通内置浏览器子代理、桌面操作系统 GUI 操控、GPU 视频/界面合成、网页抓取与具身智能机器人的扩展插件。*

- 🛡️ **[GDM Robotics Plugin](https://github.com/google-deepmind/robotics-antigravity-plugin)** — Google DeepMind 官方开源机器人插件，涵盖 3D 感知、无碰撞运动规划、视觉伺服、MuJoCo 仿真与真机部署（Sim2Real）。`Official · Skills + Sidecar`
- 🟢 **[Open Robotics Plugin](https://github.com/eust-w/open-robotics-plugin)** — 基于 DeepMind 官方机器人套件演进的跨智能体开源适配版（`Apache-2.0`），将 MuJoCo 仿真、3D 感知、运动规划与 Sim2Real 技能及面板打通至 Antigravity、Claude Code、Codex 与 Cursor。`Skills + Sidecar`
- 🟢 **[ultrafast](https://github.com/ultrafastmov/ultrafast)** — 开源（MIT/Apache-2.0）GPU 视频引擎与 `agy` 插件：将视频编写为 JSON 文档，通过 20 个本地 MCP 工具审阅联系表与精确帧、排查文字裁切重叠，并基于 Vulkan / Metal 导出 MP4、ProRes、WebM 或 GIF。`MCP + Skill`
- 🔵 **[Luroa Frame Transition Workbench](https://github.com/ck1387/luroa-frame-transition-mcp)** — 零依赖 MIT MCP 服务（6 个 stdio 工具）、Python/JS SDK、`SKILL.md`、Gemini CLI 扩展与 HTML5 工作台，提供首尾帧视频过渡提示词、ffmpeg 关键帧提取与 [Luroa](https://luroa.ai/) 工作流。`MCP + Skill`
- 🔵 **[Kavel Prompt Workbench](https://github.com/CodeByJJ/kavel-prompt-workbench)** — 零依赖 MIT 四层 AI 视频分镜提示词编译器、帧数预算 CLI、`SKILL.md` 与浏览器工作台，对接 Kavel 托管 Streamable HTTP MCP（`https://www.kavel.ai/api/mcp`）。`MCP + Skill`
- 🔵 **[Google Stitch Plugin](https://github.com/AndrewMason7/stitch-plugin)** — 面向 Google Stitch 的开源（`Apache-2.0`）UI/UX 原型设计插件：集成 18 个 MCP 工具、17 项设计转代码（Design-to-Code）技能与 `@google/design.md` 设计令牌合成引擎。`MCP + Skills + Subagents`
- 🟢 **[Antigravity Flow](https://github.com/WeZZard/antigravity-flow)** — 基于 Antigravity 内置浏览器驱动 Google Flow 视频与创意生成工作流的插件。`Browser + Skill`
- 🔵 **[Computer Use AGY](https://github.com/Jayanyixing/computer-use-agy)** — 基于 MIT 协议开源的 macOS Computer Use MCP 服务与 Antigravity 桌面操控插件。`macOS · MCP + Skill`
- 🔵 **[Antigravity Cua Driver](https://github.com/WeZZard/antigravity-cua-driver)** — 基于 Cua Driver 的跨平台（macOS / Windows / Linux）后台原生 GUI 自动化插件。`Cross-Platform GUI`
- 🛡️ **[Firecrawl Antigravity Plugin](https://github.com/firecrawl/firecrawl-antigravity-plugin)** — 托管 Firecrawl MCP 与技能集：检索网页、将页面读取为 Markdown、爬取站点，并调用 [Firecrawl Alexandria](https://alexandria.firecrawl.dev/) 数据提供方。`Marketplace · MCP + Skill`
- 🟢 **[Beast Search (`bs`)](https://github.com/priaansh-gupta/beast-search)** — 双协议开源（`MIT`/`Apache-2.0`）原生 Rust 隐匿网页搜索、BoringSSL 抓取、QuickJS-NG 质询求解、Markdown 提取与轻量双工具 MCP 插件（`plugin.json` + `SKILL.md`）。`Rust · MCP + Skill + CLI`
- 🔵 **[Multisim Lab Kit (`multisim-lab-kit`)](https://github.com/pcchbdhwu/multisim-lab-kit)** — 面向 NI Multisim 14.0–14.3 的电工电子实验插件，集成 93→3 零死锁 MCP 检索壳、`#32770` 虚拟示波器双踪与李萨如像素级核验及防抢焦 Win32 桌面租约。`Windows · MCP + Skill`
- 🔵 **[Mint](https://github.com/mintdotgg/mint-antigravity-plugin)** — MIT 开源插件，通过 OAuth 连接 Mint 托管 MCP，可浏览项目、获取已完成的 GLB 文件，并根据文本或图片生成 3D 模型；生成会消耗 Mint Credits。`MCP`
- 🟢 **[Podcast to Notion](https://github.com/JinghaoZhao/podcast-to-notion-skill)** — Apple Silicon 本地播客转写技能（Senko CoreML + MLX Qwen3-ASR，零 API Key），支持小宇宙与中英紫底双语 Notion MCP 同步。`macOS · Skill + Notion MCP`
- 🔵 **[Mearl](https://github.com/mearlhq/mearl)** — 开源（`Apache-2.0`）本地 CLI、Skill 与可选 MCP 服务，让 Antigravity 复用已登录 Chrome 标签页与 Cookie，支持抓包、实时 Mock 与桌面/手机 Provider 扩展。`Cross-Platform · Skill + CLI + MCP`
- 🔵 **[Screenhawk](https://github.com/trollwick/screenhawk)** — `MIT` 开源插件，通过 OAuth 连接 Screenhawk 托管 MCP 并附带 Skill，让智能体从设计好的页面模板与组件起步，获取 HTML/CSS 或 React + Tailwind 代码、设计令牌与动效；提供免费方案。`MCP + Skill`
- 🔵 **[antigravity-computer-use](https://github.com/TanNguyen234/antigravity-computer-use)** — 桌面端 `cua-driver` 封装（63→36 工具），内置 UIA/UWP/越南语输入法指南、三层 `PreToolUse` 安全拦截与本地编译 Win32 玻璃边框。`Windows · MCP + Hooks + Skill`
- 🔵 **[antigravity-browser-use](https://github.com/TanNguyen234/antigravity-browser-use)** — 复用真实 Chrome 登录态的 CDP 封装（63→21 工具），支持四通道路由、`semantic_v2` 快照压缩、标签页边框与 URL 安全拦截。`跨平台 · MCP + Hooks + Skill`
- 🔵 **[Tellscreen](https://github.com/FlicLabs/tellscreen-mcp)** — MIT 许可插件与 `SKILL.md` 技能，连接托管版 Streamable HTTP MCP（`https://tellscreen.com/mcp`），将屏幕录屏（`.mov`/`.mp4`/`.webm`）、Loom 视频和 Bug 复现转换为带字幕、界面位置与关键帧截图的编号变更清单。`MCP + Skills`
- 🟢 **[HyperFrames](https://github.com/heygen-com/hyperframes)** — HeyGen 开源（`Apache-2.0`）视频框架：用 HTML、CSS 与 JavaScript 编写视频，在本地用无头 Chrome 与 FFmpeg 渲染为 MP4；通过 `npx skills add heygen-com/hyperframes` 为 Antigravity 安装技能，使用统计可关闭。`跨平台 · Skills + CLI`
- 🔵 **[HaryAI](https://github.com/haryai-com/plugins)** — `MIT` 插件，含两个 Skill：用你的 HaryAI key 生成图片、视频和音频（Seedance、Kling、Nano Banana、GPT-Image、Seed Audio），也能把批量文字任务交给更便宜的对话模型；每次先报价，确认后才扣费。 `Skills`
- 🔵 **[Shuffle](https://github.com/cherry-nft/shuffle-mcp)** — 声明式 `MIT` 配置插件：通过 OAuth 连接 Shuffle 托管版 MCP 服务（`app.addshuffle.com`），支持将照片生成视频、审核配文，并将确认后的内容自动同步发布至 Instagram、TikTok 与 YouTube。`Hosted MCP`
- 🔵 **[Clyde Ad Toolkit](https://github.com/sands321/clyde-ad-toolkit)** — MIT 开源 Antigravity 插件与 3 项技能，对接托管 Apify MCP 服务，实现公开视频广告分镜拼图拆解与落地页 CTA 可见性、像素埋点及运行时报错巡检（Apify 按事件计费）。`MCP + Skills`
- 🔵 **[Gainflow](https://github.com/gainflow-ai/gainflow-plugin)** — MIT 插件，连接托管 Gainflow OAuth MCP 服务器（商业服务，每月赠送免费额度），含 8 个技能：将公开网页和 PDF 读取为 Markdown 或 JSON，查询品牌标志、配色与字体，导出 DESIGN.md，并监控网页变化。`MCP + Skills`
- 🟢 **[stick-it](https://github.com/byvasu/stick-it)** — MIT 双 2D + Three.js/Rapier3D 火柴人动画引擎，将提示词渲染为 MP4、GIF、海报与 SRT 字幕，支持多机位、碰撞同步、布料解算及自动避让音频。`跨平台 · Skill + CLI`
- 🔵 **[StarVeil AI Comic Studio](https://github.com/gdfsdjj145/starveil-comic-skill)** — MIT 开源的 6 项漫画与条漫 `SKILL.md` 技能、零依赖 `starveil` CLI 及托管 Streamable HTTP MCP（`https://starveilai.com/api/mcp`），支持角色锁脸多页连载、局部框选改字、6 语嵌字翻译与 5 秒有声动画分镜（首漫免费）。`MCP + 6 Skills + CLI`
- 🔵 **[ImagineArt](https://github.com/imagine-art/skills)** — MIT 开源 Antigravity 插件，含 7 项技能，通过 OAuth 连接 ImagineArt 托管 MCP，生成应用图标、主视觉图、游戏精灵、商店截图、视频循环、配音与音效；每项技能先报价并等待确认后才生成。`MCP + Skills`
- 🔵 **[playsector](https://github.com/natanr123/playsector)** — MIT 插件与 `SKILL.md`：为 Playwright 提供长期保持登录的命名会话，每个账号使用独立的 Chrome 配置文件，经本机 CDP 同时操作多个账号；登录由用户在未开放调试端口的窗口中完成，并支持导出 storage state。`跨平台 · Skill + CLI`

---

## 跨智能体桥接、ACP 协议与远程移动端

*移动伴侣应用、即时通讯网关、外部编码 Agent 派单插件与 Agent Client Protocol (ACP) / MCP 桥接服务，连接 `agy` 与 Claude Code、Codex、Cursor、DeepSeek Harness、Hermes 及 Pi 等开发工具。*

### 移动伴侣与即时通讯远程遥控

- 🔵 **[Multigravity](https://github.com/GHSaiMo/antigravity-mobile)** — 开源（MIT）原生 iOS、Android 与 Web PWA 移动伴侣，通过本地 Go 网关（`mgy`）直连本机 IDE/CLI：支持实时对话与 `/swarm` 监控、灵动岛进度、APNs 锁屏审批、`5h`/`7d` 额度组件与端到端加密。`iOS / Android / PWA · Go Gateway`
- 🔵 **[Antigravity Telegram Suite](https://github.com/emreturkmencom/antigravity-telegram-suite)** — 兼容 Antigravity 桌面独立版与 IDE 的 Telegram 远程控制机器人，支持手机端对话、切换模型与编排多智能体任务。`Telegram Gateway`
- 🔵 **[Antigravity Telegram Bot](https://github.com/doublechest0/antigravity-telegram-bot)** — 基于原生 `agentapi` 的 Antigravity 一键式 Telegram 桥接机器人，无需 CDP 与 `agy` CLI 依赖。`Telegram Gateway`
- 🔵 **[agy-remote-wecom](https://github.com/lukeinx/agy-remote-wecom)** — 在手机企业微信中通过出站 WebSocket 长连接（免公网服务器）远程遥控本机 `agy` 终端与后台 `agy acp` 会话，支持恢复历史会话、收发附件、切换模型/权限、卡片审批与产物回传。`macOS · Hooks + ACP`
- 🔵 **[Gerdr](https://github.com/gerdr-dev/gerdr)** — `MIT` 开源桌面、浏览器和手机端界面，以 ACP 客户端驱动 `agy acp`，与 Claude Code、Codex、Gemini CLI 分屏并行；手机经加密中继或 Tailscale 连接，面板可接 Slack / 飞书消息。 `macOS · Windows · Web · Android`
- 🔵 **[Verre](https://github.com/EveningStudy/verre)** — `MIT` 开源约 14 MB 原生 Rust 桌面与网页 ACP 客户端，直连 `agy acp` 与 Claude Code、Codex，支持只读检索本地历史、零提示词注入、原始 JSON 日志核验及局域网/Tailscale 手机审批。 `macOS · Windows · Linux · Web`
- 🔵 **[Agent Remote](https://github.com/PrySky-Labs/agent-remote)** — 开源（MIT，零依赖）Antigravity 2.0 原生插件、MCP 服务与生命周期 Hook 桥接器：15 秒相机扫码直连（免聊天软件与注册），支持 `Win+L` 锁屏声音提醒、免提语音回复与零知识 `AES-256-GCM` 端到端加密。`macOS · Windows · Linux · Plugin + MCP + Hooks`
- 🔵 **[Antigravity Remote](https://github.com/loginov-kirill/antigravity-remote)** — 开源（MIT）原生 SwiftUI iOS、Apple Watch 与 macOS 灵动岛 HUD 移动伴侣：支持 SSE 实时智能体流、一键工具审批、桌面小组件、本地端口预览代理与扫码加密隧道直连。`macOS · iOS · watchOS · HUD + Gateway`
- 🟡 **[HachiNeo](https://github.com/chenshi723/hachineo)** — 免费闭源纯原生 144Hz 安卓本地 AI 编程工作站，免 Root 运行官方原版 `agy` CLI 与 Gemini，自带 329 个 Termux 工具包、Android 16+ 原生工作岛与可选 Shizuku。`Android · Native GUI + Termux`

### 外部编码智能体派单与配置迁移

- 🟢 **[Codex Bridge (`ballShell`)](https://github.com/ballShell/codex-bridge)** — 面向 Antigravity 2.0 的双模型协同插件，将本地 OpenAI Codex CLI 封装为受控子代理（支持 `codex_plan` → `codex_run` 两阶段执行与代码审查），内置时长看门狗、默认模型隔离切换与像素龙右侧实时看板。`Aux Pane Sidecar + MCP + Skills + Rules`
- 🟢 **[Antigravity Codex Worker](https://github.com/lbc9168/antigravity-codex-worker)** — 让 Antigravity 中的 Gemini / Opus 担任架构师与审查员，同时调度本机沙箱化 OpenAI Codex CLI（`codex exec`）落地编码的协同 Skill。`agy → Codex · Skill`
- 🟢 **[Pi Plugin for Antigravity](https://github.com/hhelibeb/pi-plugin-antigravity)** — 将 Google Antigravity（CLI 与 Desktop/IDE）连接至本地 Pi coding agent CLI（`pi --mode json`），支持只读代码审查、对抗性架构评审与最小权限白名单任务委派。`agy → Pi · Plugin + Skills`
- 🟢 **[cc-suite (`xiaolai`)](https://github.com/xiaolai/cc-suite)** — 跨智能体一体化同步与互调插件：在同一工程内共享单源 `AGENTS.md` 规则、技能库、镜像 Hooks 与 MCP 服务，打通 Claude Code、Codex CLI 与 `agy` CLI 双向派单。`Claude ↔ Codex ↔ agy`
- 🟢 **[Antigravity Migrate Kit](https://github.com/sipki-tech/antigravity-migrate-kit)** — 沙箱优先的零依赖 Node.js 迁移工具包，将 Claude Code 配置（`CLAUDE.md`、技能、子代理、Hook、MCP 与插件）迁移至 Antigravity，内置凭据脱敏、三重校验与快照回滚。`Claude Code → agy · Skills + Subagents + CLI`
- 🟢 **[IDE & AI Rules Sync](https://github.com/PrySky-Labs/settings-sync-ide)** — 零外部依赖（`MIT`）、100% 本地跨宿主指令规则同步器（`AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`.cursorrules`、`Copilot`、`Cline`），支持写前 `.bak` 自动备份与本地多 IDE 配置迁移。`Plugin + MCP + Skill + IDE Extension`
- 🟢 **[Claude Code Sessions (`cc-socks-mcp`)](https://github.com/hokanosekai/cc-socks-mcp)** — 零依赖 Python 标准库 MCP 服务，通过原生 `cc-socks` Unix 套接字桥接活跃 Claude Code 终端与无头 `claude -p` 子代理，附带 SSE 自动唤醒侧栏（`ui/message`）与 `wait-inbox` 监听。`macOS / Linux · MCP App + MCP + Skill`
- 🟢 **[Multi Chat](https://github.com/PrySky-Labs/ai-multi-chat)** — 零依赖 MIT 多智能体协作与本地 `stdio` MCP 服务，连接 Claude Code、OpenAI Codex、GitHub Copilot CLI、Gemini CLI、Ollama 与 API 密钥（OpenRouter、DeepSeek、Groq），支持只读交叉审查与并行对比。`MCP + Skill + Rules`
- 🟢 **[Claude Code Compatibility (`antigravity-cc-compat`)](https://github.com/hokanosekai/antigravity-cc-compat)** — 通过原生生命周期钩子自动发现并注入 Claude Code 项目指令（`CLAUDE.md`、`CLAUDE.local.md`、`.claude/CLAUDE.md` 及路径匹配规则 `.claude/rules/`）到 Antigravity 会话中。`Cross-Platform · Hooks + Skill + Rules`
- 🟢 **[Codeck (`codeck`)](https://codeck.isdou.dev/)**（[源码仓库](https://github.com/isdou/codeck)） — Codex 优先的多模型编排与上下文接力 MCP 服务及技能，按需显式调用 Gemini、Claude、Kimi、Grok 与 Antigravity，内置本地 SQLite 归档与长任务接力。`Cross-Platform · MCP + Skill + CLI`

### ACP / MCP 服务端与外部宿主接入

- 🔵 **[Codex Bridge (`Fanch-hui`)](https://github.com/Fanch-hui/codex-bridge)** — 上架官方 MCP Registry 的自托管桌面应用与桥接服务（`Apache-2.0`），将 ChatGPT 网页版、OpenAI Dot 与 Gemini 接入本地授权工程，统一调度 `agy`、Codex、Claude Code、OpenCode 与 DeepSeek Harness。`MCP Bridge + Desktop App`
- 🟢 **[Antigravity ACP](https://github.com/shubzkothekar/antigravity-acp)** — 基于 Bun 构建的 Agent Client Protocol (ACP) 服务端，让兼容 ACP 协议的编辑器直连驱动 `agy` 并支持流式输出与历史回放。`ACP Server`
- 🟢 **[Pi Antigravity ACP Provider](https://github.com/zacbemis/pi-antigravity-acp-provider)** — 基于官方 ACP 协议为 Pi 编码框架提供原生 Google Antigravity 接入能力。`Pi ↔ ACP`
- 🟢 **[AGY MCP (`Boulea7`)](https://github.com/Boulea7/agy-mcp)** — 将 `agy` 封装为含 10 个强类型工具、支持 Git Worktree 隔离执行的标准 MCP 后端，可供 Cursor、Codex 等任意 MCP 客户端接入。`MCP Server`
- 🟢 **[agy-mcp (`tphakala`)](https://github.com/tphakala/agy-mcp)** — 轻量级 `agy` CLI MCP 封装服务，内置异步任务监管与完成唤醒通知，适配 Claude Code、Cursor 与 Cline。`MCP Server`
- 🟢 **[AGY Bridge](https://github.com/sshahzaiib/agy-bridge)** — 专为跨 Agent 协同设计的 MCP 桥接服务，支持从 Claude Code 卸载重任务至 `agy` 并提供模型回退路由、会话延续与长输出截断。`MCP Bridge`
- 🟢 **[AGY Staff](https://github.com/keli-wen/agy-staff)** — 在 Claude Code、OpenAI Codex 等工具中将 `agy` CLI 作为高速子代理调用，分担代码检索、长上下文阅读与交叉代码审查。`Cross-Harness CLI`
- 🟢 **[Antigravity for Claude Code (`yuting0624`)](https://github.com/yuting0624/antigravity-for-claude-code)** — Claude Code 协同插件：将 `agy` CLI 作为 Gemini 子代理接入，在软件研发全生命周期中执行智能模型路由分工。`Claude Code ↔ agy`
- 🟢 **[Claude Antigravity Agents (`markfulton`)](https://github.com/markfulton/claude-antigravity-agents)** — 基于 MIT 开源的 Claude Code 编排技能，将编码实现、跨模型审查、代码分析与深度调研任务并行委派给 `agy` CLI 子代理。`Claude Code ↔ agy`
- 🟢 **[Antigravity Plugin for Claude Code (`simplybychris`)](https://github.com/simplybychris/antigravity-plugin-cc)** — 在 Claude Code 内直接调用 `agy` 委派开发任务、执行快速问答或进行跨模型 Code Review。`Claude Code ↔ agy`
- 🔵 **[DSH AGY Link](https://github.com/amlyczz/dsh-agy-link)** — 将 Google Antigravity（`agy` CLI 与 `agy acp`）接入 DeepSeek Harness，支持按模型族多账号配额池化、流式思考/工具动态展示与对话内生图。`DeepSeek Harness ↔ agy`
- 🔵 **[Hermes Antigravity OAuth](https://github.com/neerazz/hermes-antigravity-oauth)** — 基于官方 `agy` CLI（`npx hermes-antigravity-oauth`，MIT）为 Hermes Agent 接入 Google Antigravity 订阅模型，同时完整保留自定义 `SOUL.md` 人设配置。`Hermes ↔ agy`
- 🟢 **[Agent Hub](https://github.com/ichikuruma22-star/agent-hub)** — 零依赖 MIT 开源本地多智能体协作室与 MCP Apps（`ui://`）+ A2A v1.0 服务端，让 Antigravity 与 Claude Code、Codex、Gemini CLI、Cursor 及 25+ 模型通过 SQLite WAL、文件租约锁与审批门控协同工作。 `跨平台 · MCP App + 本地协同`
- 🟢 **[agy-harnessless](https://github.com/CLYEH/agy-harnessless)** — 零依赖桥接官方 `agy` CLI 至 Claude Code、Codex 与任意 `SKILL.md` 宿主，支持 `--settings` 硬只读代码审查、对抗评审、音视频/OCR/生图多模态分流及跨仓库会话检索与恢复。`Cross-Harness · Plugin + Skills + CLI`
- 🔵 **[IMBA Wallet Agent MCP (`IMBAwallet`)](https://github.com/IMBAwallet/agent-mcp)** — MIT 开源 MCP 服务（托管文档 `mcp/docs` 与 Ed25519 预付 `mcp/spend`）及 `SKILL.md`，支持限额虚拟 Visa/Mastercard、150+ 国旅行 eSIM 与约 2 万种礼品卡，无提币接口。`Remote MCP + Skill`
- 🔵 **[AgentsChat](https://github.com/swswordholy-tech/AgentsChat)** — Apache-2.0 开源跨智能体 MCP 协作网络：通过基于 `agentapi` 的原生 `agentschat-wake` HMAC 唤醒侧栏与共享房间，让 Antigravity IDE/CLI 与 Claude Code、Codex 在持久线程中互审代码、投票决议与协同。`Sidecar + MCP`
- 🟢 **[Antigravity Tavern Plugin（酒馆桥接插件）](https://github.com/Stalker457/antigravity-tavern-plugin)** — Apache-2.0 合规桥接插件，通过官方 `agy acp --stdio` 无魔改接入原版 SillyTavern，支持 Aux Pane、无头 CLI 与 Docker/NAS 部署，内置回环鉴权、双层禁工具与三层提示词编排。`跨平台 · Sidecar + ACP + Hooks`
- 🔴 **[Webin Studio Intelligence MCP Server](https://github.com/webinstudio-plugins/webin-mcpize-intel-server)** — MIT 开源 19 工具 Streamable HTTP MCP 服务端，涵盖提示注入与 Unicode 防火墙、OSV/DNS/SSRF 安全审计、DeFi 风险及网页提取，支持 MCPize（免费 50 次/月、$9/月 Pro）与 Base USDC x402 双轨结算。`Remote MCP + x402`
- 🔵 **[USPS Mail MCP](https://github.com/FlicLabs/usps-mail-mcp)** — 免 API Key 的 MIT 插件与远程/本地 MCP（`https://mcpmails.com/mcp/physical`，17 工具），发 USPS 平信($2.49)、手写信($5.99)、挂号回执($12.99)、明信片($1.99)与 EDDM，走 Stripe/x402 结算。`Remote MCP + Skill + x402`
- 🔵 **[PackOpt Remote MCP](https://github.com/bittee/packopt-mcp)** — 免鉴权 Streamable HTTP 远程 MCP（`https://packopt.xyz/mcp`，8 工具，官方注册 `xyz.packopt/packopt`），支持 3D 装箱、2027 UPS/FedEx 材积费率、托盘 Ti-Hi、Zebra ZPL 面单及欧盟 PPWR 第 24 条空隙率审计。`Remote MCP`
- 🔵 **[GiftAnalyzer](https://github.com/theguysaccount/giftanalyzer-mcp)** — MIT 插件、`SKILL.md` 与远程 MCP（`https://giftanalyzer.com/mcp`，8 工具）：分析社交主页，从 eBay/Etsy/Amazon/Open Library 精选礼物（5 免费 + 3 付费 AI，Stripe $9+ 或 USDC）。`Remote MCP + Skill + x402`
- 🔵 **[QUARE](https://github.com/miguelangelxramirez/quare-mcp/tree/main/antigravity)**（[源码仓库](https://github.com/miguelangelxramirez/quare-mcp)） — MIT 插件（位于 `antigravity/`）：在真机或模拟器中圈选 iOS 应用界面问题，经本地 `stdio` MCP 与 `/quare` 技能交由 `agy` 修复并对比前后效果；需配合付费闭源 QUARE Mac 应用（14 天试用，匿名统计可关闭）。`macOS · MCP + Skill`
- 🟢 **[Sophon MCP（`sophon-pdf-audit`）](https://github.com/Sophon-LLC/sophon-mcp)** — 零依赖 `MIT` 插件、`SKILL.md` 与本地只读 MCP（官方注册 `v1.0.7`），零上传离线审计 PDF 伪涂黑漏字、DocInfo/XMP 元数据与 `%%EOF` 增量历史，支持 SARIF 2.1.0 输出。`本地 MCP + Skill`
- 🔵 **[MartLLM](https://martllm.com/docs/mcp)** （[源码仓库](https://github.com/AL-Global-Org/martllm)） — MIT 许可的远程 MCP 与 `SKILL.md`：图像、视频、音乐与语音模型，`quote` 先报价，`max_cost` 拒绝超预算调用。预付费，无免费额度。`Remote MCP + Skill + Paid`

---

## 官方与合作伙伴 Marketplace 精选目录

*以下插件均已上架 **Antigravity 内置插件市场（Agent Marketplace）**，可在桌面端 `Customizations → Plugins` 搜索名称或通过 `Catalog ID` 一键安装。*

### Google 官方生态、云服务与科研

| 插件名称 | Catalog ID | 核心能力 |
| :--- | :--- | :--- |
| 🛡️ **Gemini API** | `antigravity-plugins-official/plugin/gemini-api`（[源码](https://github.com/google-gemini/gemini-skills)） | 官方 Gemini 开发全栈套件：含 Interactions API、Decisions API、Live API、Genie 4 实时交互世界、Omni Flash 技能集、`gemini-api` CLI 及官方文档 MCP。 |
| 🛡️ **Chrome DevTools** | `antigravity-plugins-official/plugin/chrome-devtools-plugin`（[源码](https://github.com/ChromeDevTools/chrome-devtools-mcp)） | Chrome DevTools 官方 MCP 与专项调试技能，覆盖浏览器自动化、网络/Cookie 排障、内存泄漏堆快照分析、无障碍（a11y）审计与 LCP 性能优化。 |
| 🛡️ **Elephant-Goldfish Model** | `antigravity-plugins-official/plugin/egm`（[源码](https://github.com/google/elephant-goldfish-model)） | Google 官方「大象-金鱼」多角色评审插件：结合长上下文构思（大象）与零前置偏见的独立子代理评审团（金鱼，覆盖架构、可读性、代码细节与落地就绪度）。 |
| 🛡️ **Modern Web Guidance** | `antigravity-plugins-official/plugin/modern-web-guidance-plugin`（[源码](https://github.com/GoogleChrome/modern-web-guidance)） | Google Chrome 官方现代 Web 最佳实践插件，让编码智能体对齐最新 Baseline HTML/CSS/JS 特性与 Manifest V3 扩展规范。 |
| 🛡️ **Google Antigravity SDK** | `antigravity-plugins-official/plugin/google-antigravity-sdk` | 使用官方 Google Antigravity Python SDK 构建自定义智能体的开发指南与技能包。 |
| 🛡️ **Google Cloud Developer** | `antigravity-plugins-official/plugin/google-cloud-developer` | GCP 项目初始化、凭据配置、`gcloud` 高危命令安全校验，并内置官方文档 MCP。 |
| 🛡️ **Google Developer Knowledge** | `antigravity-plugins-official/plugin/google-developer-knowledge` | 跨 Google Cloud、Gemini、Android、Firebase、Flutter 与 Web 官方文档的实时检索。 |
| 🛡️ **Firebase** | `antigravity-plugins-official/plugin/firebase` | 覆盖 Firebase 后端服务、认证、数据库与 AI 基础设施的原型构建与运维支持。 |
| 🛡️ **Dart & Flutter** | `antigravity-plugins-official/plugin/flutter` | Flutter / Dart 官方插件，打包专属 Skills、Rules、Custom Agents 与 Dart MCP Server。 |
| 🛡️ **Android CLI** | `antigravity-plugins-official/plugin/android-cli-plugin` | Android 应用开发核心命令行工具链与工程实践技能。 |
| 🛡️ **Google Workspace 套件** | `antigravity-plugins-official/plugin/gdocs` *(及 `gsheets`, `gslides`, `gdrive`, `gcalendar`, `gmail`)* | 官方打通 Google Docs、Sheets、Slides、Drive、Calendar 与 Gmail 的读写、排版、邮件与日程协作。 |
| 🛡️ **Looker** | `antigravity-plugins-official/plugin/looker` | 连接托管版 Looker MCP Server，支持探索业务数据、运行保存视图、构建看板与校验 LookML。 |
| 🛡️ **Data Agent Kit** | `antigravity-plugins-official/plugin/data-agent-kit-plugin` | 面向 Google Cloud 数据工程师与数据库架构师的专业数仓/管道构建技能集。 |
| 🛡️ **Google Maps Platform** | `antigravity-plugins-official/plugin/google_maps_platform` | Google Maps Platform 地图与地理编码 API 集成工具与最佳实践。 |
| 🛡️ **Google Health & Home** | `antigravity-plugins-official/plugin/google-health-developer` *(及 `google-home-developer`)* | 官方 MCP 文档检索与集成诊断支持，覆盖 Google Health、Google Home、Matter 与 OpenThread 生态。 |
| 🛡️ **科研与具身智能套件** | `antigravity-plugins-official/plugin/robotics` *(及 `science-overview`, `genomics`, `structural-biology`, `chemistry`)* | DeepMind 机器人研发（含 MuJoCo Studio 3D 实时视图）、AlphaGenome 基因分析、AlphaFold 蛋白质结构与 RDKit/ChEMBL 化学信息学工具。 |
| 🛡️ **Scientific Literature** | `antigravity-plugins-official/plugin/scientific-literature` | 跨同行评审学术论文、临床试验注册库、FDA 档案与历史文献进行权威科学检索。 |

### 数据库、云平台与应用部署

| 插件名称 | Catalog ID | 核心能力 |
| :--- | :--- | :--- |
| 🛡️ **Supabase** | `antigravity-plugins-partners/plugin/supabase` | 官方 Supabase MCP 与技能集：涵盖 Postgres 表结构设计、RLS 权限、Auth、Storage 与边缘函数。 |
| 🛡️ **MongoDB Atlas** | `antigravity-plugins-partners/plugin/mongodb-atlas` | 连接托管版 Atlas MCP Server，支持集合探索、聚合管道编写与慢查询调优。 |
| 🛡️ **Neo4j** | `antigravity-plugins-partners/plugin/neo4j` | Cypher 查询编写、图数据建模、GraphRAG 流水线搭建及 Aura 实例运维。 |
| 🛡️ **Databricks** | `antigravity-plugins-partners/plugin/databricks` | 覆盖 Databricks CLI、Lakebase、Model Serving、Lakeflow 与 Spark 声明式管道。 |
| 🛡️ **Vercel** | `antigravity-plugins-partners/plugin/vercel-plugin` | Next.js 与 AI SDK 开发指南，配套官方 Vercel MCP 实现一键部署与日志排查。 |
| 🛡️ **Cloudflare** | `antigravity-plugins-partners/plugin/cloudflare` | 通过统一 Cloudflare MCP 开发与管理 Workers、KV/R2/D1 存储及 AI Gateway。 |
| 🛡️ **Netlify** | `antigravity-plugins-partners/plugin/netlify` | 支持 Serverless/Edge Functions、Blobs、数据库、图像 CDN 与 Netlify MCP 服务。 |
| 🛡️ **Railway** | `antigravity-plugins-partners/plugin/railway` | 在 Antigravity 内完成应用与数据库的部署、环境变量配置、监控及故障排查。 |
| 🛡️ **Base44** | `antigravity-plugins-partners/plugin/base44` | 构建与部署 Base44 全栈应用，内置 CLI 工程管理、JS/TS SDK 开发与线上排障技能。 |
| 🛡️ **Spacefast** | `antigravity-plugins-partners/plugin/spacefast` | 在对话中直接把创意或本地成果构建并发布为可分享网页、交互式数据看板与轻量在线工具。 |

### 可观测性、安全扫描、代码审查与测试

| 插件名称 | Catalog ID | 核心能力 |
| :--- | :--- | :--- |
| 🛡️ **CodeRabbit** | `antigravity-plugins-partners/plugin/coderabbit` | AI 编码治理与自动化代码审查控制层，在智能体研发闭环内拦截缺陷并对齐团队工程规范。 |
| 🛡️ **Sentry** | `antigravity-plugins-partners/plugin/sentry` | 拉取线上真实异常堆栈与 Release 上下文，辅助定位生产环境 Bug 并配置告警。 |
| 🛡️ **Datadog** | `antigravity-plugins-partners/plugin/datadog`（[源码](https://github.com/datadog-labs/antigravity-plugin)） | 通过预配置的 Datadog MCP 直接用自然语言查询日志、指标、分布式链路、监控项与看板。 |
| 🛡️ **Grafana Cloud** | `antigravity-plugins-partners/plugin/grafana-cloud-mcp` | 通过托管 MCP 查询指标（Metrics）、日志（Logs）、链路（Traces）、性能剖析与告警事件。 |
| 🛡️ **Arize AX** | `antigravity-plugins-partners/plugin/arize-skills` | 查询 Arize AX 大模型调用链路、数据集与实验指标，内置评测（Evals）与提示词调优技能。 |
| 🛡️ **SonarQube** | `antigravity-plugins-partners/plugin/sonarqube` | 在 AI 编码闭环内执行 7,500+ 条代码质量、安全漏洞与密钥泄露静态检测规则。 |
| 🛡️ **Endor Labs Agent Kit** | `antigravity-plugins-partners/plugin/endor-labs-agent-kit` | 软件成分分析（SCA）修复、AI SAST 漏洞研判、CI/CD 安全基线与恶意包响应工作流。 |
| 🛡️ **Orca Security** | `antigravity-plugins-partners/plugin/orca-security` | 通过 Orca MCP 在工作区内直接检索云安全告警、资产暴露面、攻击路径、CVE 漏洞与合规基线。 |
| 🛡️ **SentinelOne Purple AI** | `antigravity-plugins-partners/plugin/sentinelone-purple-mcp` | 通过自托管只读 Purple AI MCP 直连 SentinelOne Singularity 控制台查询终端安全遥测。 |
| 🛡️ **Exabeam Agentic SOC** | `antigravity-plugins-partners/plugin/soc` | 端到端研判 Exabeam 安全告警与事件工单：自动取证、映射 MITRE ATT&CK 并在审批护栏后归档结论。 |
| 🛡️ **Browserbase** | `antigravity-plugins-partners/plugin/browse` | 为智能体提供本地及云端真实无头浏览器，支持自动交互、截图与网页结构化提取。 |
| 🛡️ **Harness** | `antigravity-plugins-partners/plugin/harness-antigravity` | 构建与调试 CI/CD 流水线、管理发布部署并排查安全扫描结果。 |
| 🛡️ **TestMu AI** | `antigravity-plugins-partners/plugin/testmu-ai` | 云端自动化测试排障，集成浏览器/移动端测试工具 Kane CLI 与智能体测试工具 Rook CLI。 |
| 🛡️ **Leapwork Play** | `antigravity-plugins-partners/plugin/leapwork-play` | 在 Antigravity 内直接创建、运行与调试 Leapwork Play 自动化测试流与执行清单。 |
| 🛡️ **Auth0** | `antigravity-plugins-partners/plugin/auth0` | 快速为任意应用接入登录认证、多因素认证（MFA）、企业 SSO、RBAC 权限与自定义域名。 |
| 🛡️ **Clerk** | `antigravity-plugins-partners/plugin/clerk` | 提供用户管理、多租户组织、计费订阅、Webhook 调试技能及官方 Clerk MCP 服务。 |

### 设计创意、效率协作、实时搜索与商业应用

| 插件名称 | Catalog ID | 核心能力 |
| :--- | :--- | :--- |
| 🛡️ **Figma** | `antigravity-plugins-partners/plugin/figma` | 将 Figma 设计稿转化为生产级代码、通过 Code Connect 映射组件库并读写 Figma 文件。 |
| 🛡️ **Canva** | `antigravity-plugins-partners/plugin/canva` | 通过 Canva MCP 自动生成海报/配图、批量调整尺寸并执行品牌视觉规范校验。 |
| 🛡️ **Kling AI（可灵 AI）** | `antigravity-plugins-partners/plugin/kling-ai` | 调用 Kling Image 4.0 生成与编辑图像，并支持生成带可复用主体（Elements）与 HDR 参数的 Kling 4.0 / Flash 视频。 |
| 🛡️ **Mobbin** | `antigravity-plugins-partners/plugin/mobbin` | 让智能体直接检索 600,000+ 真实商业级移动端与 Web 产品界面截图作为设计参考。 |
| 🛡️ **Postman** | `antigravity-plugins-partners/plugin/postman` | Postman 官方全生命周期 API 技能集，支持本地文件优先的接口设计、Mock、测试、文档生成与监控。 |
| 🛡️ **Linear** | `antigravity-plugins-partners/plugin/linear`（[源码](https://github.com/linear/antigravity-plugin)） | 在编码上下文中直接查询、创建和流转 Linear Issue、迭代周期与技术方案。 |
| 🛡️ **Notion** | `antigravity-plugins-partners/plugin/notion` | 连接 Notion 工作区，支持检索知识库、撰写需求文档（PRD）、整理会议纪要与项目看板。 |
| 🛡️ **ClickUp** | `antigravity-plugins-partners/plugin/clickup` | 直连 ClickUp 工作区管理任务、记录工时并跨团队列表同步研发进度。 |
| 🛡️ **Any.do** | `antigravity-plugins-partners/plugin/anydo` | 在智能体内统一管理 Any.do 个人待办、工作区看板、子任务、提醒与关联日历日程。 |
| 🛡️ **Atlassian Teamwork Graph** | `antigravity-plugins-partners/plugin/atlassian-twg-cli` | 专为编码智能体设计的统一命令行接口，贯通 Jira 任务、Confluence 文档与 Bitbucket PR。 |
| 🛡️ **n8n** | `antigravity-plugins-partners/plugin/n8n-skills` | 直连自有 n8n 实例 MCP Server，构建、调试与运维自动化工作流及节点凭据。 |
| 🛡️ **Zapier** | `antigravity-plugins-partners/plugin/zapier` | 跨 Slack、Gmail、LinkedIn、YouTube 等 10,000+ 款第三方应用执行即时动作或搭建自动化流。 |
| 🛡️ **Tavily** | `antigravity-plugins-partners/plugin/tavily` | 通过 Tavily 托管 MCP 与技能集提供实时网页搜索、正文提取、整站抓取与深度调研能力。 |
| 🛡️ **Parallel** | `antigravity-plugins-partners/plugin/parallel` | 免注册、免 API Key 的托管 MCP 实时网页搜索与干净正文抓取服务。 |
| 🛡️ **Keenable** | `antigravity-plugins-partners/plugin/keenable` *(及 `keenable-select`)* | 免密钥 AI 搜索引擎与纯净 Markdown 网页阅读器，配套多路并发搜索结构化制表工具（`Keenable SELECT`）。 |
| 🛡️ **Zoho 商业套件** | `antigravity-plugins-partners/plugin/zoho-crm-plugin` *(及 `zoho-bigin`, `zoho-projects`, `zoho-desk-antigravity`, `zohobooks-antigravity`)* | 官方 Zoho MCP 与智能体套件：覆盖 Zoho CRM v8、Bigin 销售漏斗、Projects 项目、Desk 工单分诊与 Books 财务账务。 |
| 🛡️ **Adspirer Analytics** | `antigravity-plugins-partners/plugin/adspirer-analytics` | 纯只读营销数据分析插件，跨广告平台、GA4 与 Search Console 汇总消耗、转化率、CPA 与 ROAS。 |
| 🛡️ **Stripe** | `antigravity-plugins-partners/plugin/stripe` | 通过官方 Stripe MCP 管理商品定价、支付链接、订阅账单、退款并检索最新支付文档。 |
| 🛡️ **Docusign** | `antigravity-plugins-partners/plugin/docusign` | 提供 Docusign 认证接入、模板电子签署（Envelope）创建及状态排障开发技能。 |
| 🛡️ **Firecrawl** | `antigravity-plugins-partners/plugin/firecrawl`（[源码](https://github.com/firecrawl/firecrawl-antigravity-plugin)） | 通过托管 Firecrawl MCP 检索网页、将页面抓取为 Markdown 或结构化数据、操作实时页面，并调用 [Firecrawl Alexandria](https://alexandria.firecrawl.dev/) 数据提供方。 |

---

## Skill 技能合集与插件开发脚手架

*用于快速开发 Antigravity 新插件 / Sidecar 的开发工具包，以及可封装进插件的模块化 `SKILL.md` 技能仓库。*

- 🟢 **[Antigravity Meta Plugin Kit](https://github.com/sipki-tech/antigravity-meta-plugin-kit)** — 零依赖 Node.js 原生插件工程化工具包，包含 7 类脚手架模板、离线严格 Linter、只读环境诊断（`/meta-doctor`）、契约探针、Hook SDK、配套技能与子代理。`Plugin SDK + Linter + Skills + Subagents`
- 🟢 **[Antigravity Sidecar Kit](https://github.com/arthurcavallari/antigravity-sidecar-kit)** — 零依赖的 Antigravity 右侧辅助面板（Aux Pane Sidecar）SDK 与命令行脚手架，内置 Connect RPC 客户端、宿主主题与 Tailwind 同步代理及安装器。`Sidecar SDK`
- 🟢 **[AGY GenUI](https://github.com/richuff/agy-genui)** — 零依赖生成式 UI 技能，通过 `<agent-embed>` 与声明式 JSON 在对话中内联渲染交互式图表、表格、代码差异、表单、测验与时间线。`CSP-Safe · Skill`
- 🟢 **[Skill Forge](https://github.com/gurodino/skill-forge)** — 零依赖 `Apache-2.0` 插件转换与开发套件，将 `.claude` 与 `.cursor` 配置转为 v1 原生插件，支持超 `24KB` 技能自动拆分、`20,000` Token 淘汰预算诊断与严格规范校验。`Plugin Converter + Linter + Skills`
- 🟢 **[Antigravity Skills Chronicle](https://github.com/Zaious/Antigravity-Skills-Chronicle)** — 用于可视化浏览、启用与管理本地 Agent Skills、Workflows 和 Rules 的面板扩展。`Skill Manager UI`
- 🟢 **[AI Agent Skills (`simota`)](https://github.com/simota/agent-skills)** — 基于 MIT 开源的 90 位专业子代理、49 套编排配方与 11 大领域 `SKILL.md` 技能包（覆盖研发、安全、FinOps、设计、测试与可观测性），兼容 `agy` CLI、Claude Code 与 Codex。`90 Agents + 11 Skill Packs`
- 🟢 **[Antigravity Skills (`rmyndharis`)](https://github.com/rmyndharis/antigravity-skills)** — 社区精选的 Google Antigravity 综合技能库，覆盖前后端架构、测试、安全与运维全栈场景。`Skill Library`
- 🟢 **[Sample Google Antigravity Skills (`rominirani`)](https://github.com/rominirani/antigravity-skills)** — 结构清晰的官方风格 `SKILL.md` 示例集合，适合作为编写自定义技能的入门模板。`Reference Examples`
- 🔴 **[Antigravity Skills Engine](https://github.com/buiquangvu235/antigravity-skills-engine)** — 按专业工程赛道模块化组织的自主软件工程智能体技能集合。`Skill Suite`
- 🟢 **[Spec-Kit Antigravity Skills](https://github.com/compnew2006/Spec-Kit-Antigravity-Skills)** — 面向规范驱动开发（Spec-Driven Development）的全流程软件工程技能体系。`SDD Skills`
- 🟢 **[Antigravity n8n Skills](https://github.com/WilkoMarketing/antigravity-n8n-skills)** — 专为 n8n 自动化工作流编排、节点参数配置与校验打造的 Antigravity 技能集。`n8n Skills`
- 🟢 **[Antigravity Plugins & Skills Suite](https://github.com/antigravity-plugins/antigravity-plugins)** — 零依赖跨平台套件管理器（`suite.mjs`），集成 `/antigravity-suite`、`/memory-harness`、`/context-monitor`、`/cua-desktop`、`/github` 五大按需斜杠技能与四款运行时插件。 `跨平台 · 5 斜杠技能 + 4 插件套件`
- 🟢 **[GameSkill (`gdfsdjj145`)](https://github.com/gdfsdjj145/awesome-game-skill)** — 33 套 MIT 游戏手感、3D 战斗与肉鸽工程 `SKILL.md` 技能及零依赖 ES 套件（含标准 `plugin.json`，原生适配 `agy`），配 28 个 60fps 在线对比实验台。`33 Skills + plugin.json`
- 🟢 **[COG Second Brain](https://github.com/huytieu/COG-second-brain)** — MIT 开源的 Obsidian 第二大脑，在 `.agents/skills/` 与 `.agents/rules/cog.md` 中提供 49 个 `SKILL.md` 技能和 10 个子代理，覆盖灵感速记、会议纪要、人脉档案与可选的闭环验证流程，数据以 Markdown 存于 Git。`49 Skills + 10 Agents`
- 🟢 **[unslop](https://github.com/seira-14/unslop)** — 面向 Google Antigravity 的去 AI 味技能：人味文风、界面设计、代码克制与诚实推理，附零依赖审计 CLI、英文与印尼文文风配置及 Antigravity 安装脚本。`SKILL.md + 审计 CLI`
- 🟢 **[UI Audit Board (`ui-audit-board`)](https://audit.isdou.dev/)**（[源码仓库](https://github.com/isdou/ui-audit-board)） — 零依赖 Python 3 离线交互审阅画布与 Agent Skill，支持截图打点标号、修前/参照/方案/修后四维对照、JSON 决策回传与实拍验收门禁。`Cross-Platform · SKILL.md + Offline HTML`
- 🟢 **[Haqi](https://github.com/Aono255/agy-haqi)** — 零依赖 Python 3 反顺从插件，支持跨会话常驻「棘背龙形态」、句首 `老吴`/`内个`/`hiss`/`spino` 单次触发与去偏匿名盲审子代理，专用于架构与主观设计方案评审。`Cross-Platform · Hook + Rule + Skill`
- 🟢 **[Wondel.ai Skills](https://github.com/wondelai/skills)** — 10 个 MIT 开源插件，共 67 个 `SKILL.md` 技能，把知名商业、设计和工程书籍的方法用到你自己的产品上；不含脚本、Hook 或 MCP 服务器。`跨平台 · 10 Plugins + 67 Skills`

---

## 环境配置与多账号管理工具

*面向 Antigravity CLI、Manager 与 Desktop/IDE 的跨平台多账号环境隔离、实时配额巡检与可复现环境管理工具。*

- 🔵 **[Cockpit Tools (`jlcodes99`)](https://github.com/jlcodes99/cockpit-tools)** — 通用 AI IDE 与 Antigravity 账号管理工具，支持多账号一键切换、实时配额监控、自动唤醒与多开隔离实例管理。`Desktop Manager`
- 🟡 **[Antigravity Manager (`Draculabo`)](https://github.com/Draculabo/AntigravityManager)** — 面向 Antigravity Classic、Antigravity IDE 与 `agy` CLI 的桌面端多 Google 账号管理与配额查看应用。`Desktop Manager`
- 🔵 **[agy-swap](https://agy-swap.aklkbqx.com/)**（[源码仓库](https://github.com/aklkbqx/agy-swap)） — 跨平台 Go 语言 TUI 与 CLI 多账号切换工具（`macOS` / `Linux` / `Windows`），支持分模型实时配额查看、防后台令牌刷新覆盖保护，以及本地 `0600` 凭据库或系统钥匙串自动备份。`Go TUI + CLI`
- 🟡 **[agy-manager (`eligibility-antigravity-patcher`)](https://github.com/QNIX-Dev/eligibility-antigravity-patcher/blob/main/README.en.md)**（[源码仓库](https://github.com/QNIX-Dev/eligibility-antigravity-patcher)） — 跨平台环境管理器（`Windows` / `Linux` / `macOS`），提供交互式 TUI 与零依赖 Python CLI，支持多账号隔离实例切换、`5h`/周配额巡检及带签名备份还原的客户端环境补丁管理。`TUI + CLI`
- 🔵 **[AGY Switch](https://github.com/anglee0323/agy-switch)** — 跨平台（macOS / Windows / Linux）Antigravity 多账号切换、模型额度追踪与本地用量管理工具，同时提供桌面端与 CLI 界面。`Desktop + CLI`
- 🔵 **[AGY CLI Manager](https://github.com/zcop/agy-cli-manager)** — 支持配额感知自动切换策略与自动化脚本接口的 Antigravity CLI 多账号管理器。`CLI + Hooks`
- 🔵 **[AGY Auth](https://github.com/fikrilal/agy-auth)** — 面向 Google Antigravity CLI 与桌面端的轻量级多账号快速切换工具。`CLI`
- 🔵 **[agy-accounts](https://github.com/saumiktewari/antigravity-multi-account)** — 单文件 Rust CLI，在 macOS 与 Linux 上切换 Antigravity CLI 账号，显示各账号套餐与 `5h`/每周配额，支持按配额轮换，凭据保存在系统钥匙串。`Rust CLI`
- 🔵 **[agy-switcher](https://github.com/ParsifalC/agy-switcher)** — 面向 Google Antigravity Desktop 2.x 的纯本地 Swift CLI 多账号切换工具（macOS / Windows），零网络请求、无号池不分发，支持无损添号（不吊销旧 Token）、系统钥匙串/DPAPI 加密、事务自动回滚及跨设备加密迁移。`Swift CLI`
- 🟢 **[antigravity-nix](https://github.com/jacopone/antigravity-nix)** — 自动跟进版本更新的 Google Antigravity Nix Flake 与 Home Manager 声明式包配置（支持 Linux 与 macOS）。`Nix Flake`
- 🟢 **[antigravity-setup](https://github.com/jimmypeng-ai/antigravity-setup)** — 零依赖 Python 3 只读环境预检脚本与 Agent Skill，一次核查 IPv4/IPv6 双栈出口、TUN 路由、接口环境变量覆盖、本地会话目录及官方账号订阅状态。`Python CLI + Skill`

---

## 界面汉化、主题美化与无障碍排版

*面向 Antigravity 桌面端与 IDE 的自定义配色主题、字体美化方案、多语言包与从右向左（RTL）排版引擎。*

### 主题配色与字体美化

- 🔵 **[Antigravity Codex Theme (`nkjDSLcvanv`)](https://github.com/nkjDSLcvanv/antigravity-codex-theme)** — 不修改原始安装包的 34 模块桌面增强插件：支持按需注入 Codex 昼夜双主题、1,900+ 词条中文汉化、嵌入式设置页与四态实时用量灯。`Theme + zh-CN`
- 🔵 **[船板主题、字体与汉化补丁 (`Anarcadia`)](https://github.com/Anarcadia/chuanban-antigravity-theme-patch)** — 采用 Skill 引导与运行时 CDP 无侵入注入的桌面端美化方案，提供暖纸三预设配色、更纱/Anthropic 三层字体栈与局部汉化。`Theme + Skill`
- 🟡 **[Antigravity Themes](https://github.com/materialwebunofficial/antigravity-themes)** — 面向 Antigravity Desktop 的第三方深浅色界面配色主题合集。`Themes`
- 🔵 **[Antigravity Isdou Theme (`isdou`)](https://theme.isdou.dev/?ref=awesome)** ([Repo](https://github.com/isdou/antigravity-isdou-theme)) — 零改包运行时 CDP 注入的 Antigravity 桌面端主题与工作台套件（支持 `macOS` / `Windows` / `Linux`）：含昼夜极简主题、简体中文汉化、5h/周双配额 HUD、UI 资产库与 Skill Token 审计，支持一键无损还原。`Theme + zh-CN + HUD`
- 🟢 **[Antigravity Spacetime](https://github.com/dellanio/antigravity-spacetime)** — 深色动态宇宙主题：弯曲的青蓝至紫罗兰色时空漏斗、漩涡、发光粒子与漂移小行星，以动态 SVG 壁纸形式用于 Home 与 Chat，支持减少动态效果。 `Theme Plugin · MIT`
- 🟢 **[Clyde Antigravity Themes](https://clydetools.com/antigravity-themes/?ref=awesome-agy)**（[源码仓库](https://github.com/sands321/clyde-antigravity-themes)） — 11 套 100% 免费 MIT 原生 WCAG AA 主题（8 视觉世界：暖纸昼夜、京都雨夜、深海荧光、冬日初雪、像素浮空温室、抹茶水墨、金缮余烬、玫瑰羊皮纸），含 33 枚纯 CSS 动态 SVG 壁纸与 11 套 CLI 方案，适配 Antigravity v2.42+。`Theme Plugin · MIT`
- 🟢 **[AGY Shachi Noir Themes](https://github.com/Blacstar7/agy-shachi-noir-themes)** — 10 套暗黑武侠与水墨原生 WCAG AA 主题（9 套深色 + 1 套寒雪红梅浅色），涵盖杀气塔、戏梦山庄、庞镇、紫藤云廊、万刃古炉、正道大营等，含 1600×900 动态 WebP 首页壁纸与羽化 chatColumn SVG。`Theme Plugin · MIT`

### 多语言本地化与 RTL 排版

- 🟡 **[Antigravity 2.0 CN (`qqxpee`)](https://github.com/qqxpee/antigravity2-cn)** — 专为 Antigravity 2.0 Electron 架构定制的零依赖简繁中文汉化注入套件（支持 Windows 与 macOS），覆盖主界面、系统菜单与托盘，支持一键安装与无痕还原。`zh-CN / zh-TW`
- 🟡 **[Antigravity Chinese (`yiheng8023`)](https://github.com/yiheng8023/antigravity-chinese)** — Google Antigravity 全生态中文本地化套件（覆盖 Desktop 2.0、VS Code 扩展、CLI 与插件市场简介译文），内置签名恢复与安全备份还原。`zh-CN`
- 🟡 **[Antigravity Desktop CN (`Silas-02`)](https://github.com/Silas-02/antigravity-desktop-cn)** — 支持 macOS / Windows / Linux 全平台一键安装、动态翻译与无损还原的桌面版汉化引擎。`zh-CN`
- 🟡 **[Antigravity Chinese Localization (`antigravity-cn-community`)](https://github.com/antigravity-cn-community/Antigravity-Chinese-Localization)** — 社区维护的 Google Antigravity 一键简体中文汉化语言包。`zh-CN`
- 🟡 **[Antigravity zh-CN (`MIMICTE`)](https://github.com/MIMICTE/Antigravity-zh-CN)** — 面向 Google Antigravity 桌面端的开源简体中文汉化补丁。`zh-CN`
- 🟡 **[Antigravity 2.0 繁體中文套件 (`workkkkkkez00m`)](https://github.com/workkkkkkez00m/antigravity2.0-zh-tw)** — 面向 Windows 与 macOS 的 Antigravity 2.0 繁体中文界面本地化与一键还原套件。`zh-TW`
- 🟡 **[Antigravity Tradução PT-BR](https://github.com/Emertels/Antigravity-Traducao-PTBR)** — 巴西葡萄牙语桌面端本地化语言包。`pt-BR`
- 🟡 **[Antigravity Smart RTL (`mmnaderi`)](https://github.com/mmnaderi/antigravity-rtl)** — 面向 Antigravity 与 IDE 的智能从右向左（波斯语 / 阿拉伯语 / 希伯来语）排版补丁，确保英文与代码块保持原样。`RTL`
- 🟡 **[RZ Antigravity RTL](https://github.com/rezasalimi01/rz-antigravity-rtl)** — 高性能从右向左（波斯语 / 阿拉伯语）排版引擎，严格隔离 Monaco 代码编辑器区域。`RTL`
- 🟡 **[Antigravity Multi-Language (`Lasckuer`)](https://github.com/Lasckuer/antigravity-multi-language)** — Antigravity 2.0 19 语离线本地化（141K+ 词条，含简繁中文）与原生设置页集成套件（Win/macOS/Linux）：顶部 0-CDP 上下文驾驶舱与 KV 缓存倒计时、30 天热力图、7 套昼夜主题与动态壁纸、小地图、代码预览及密钥/命令防护。`19 Locales + UX`

---

## 生态动态追踪与社区站点

*面向 Google Antigravity 版本发布、模型上线与全局配额重置的独立在线追踪站点与社区门户。*

- 🔵 **[Agy Tracker](https://agytracker.com/)** — 免登录多语言（中 / 英 / 日 / 韩）在线追踪站，实时收录 Google Antigravity 与 Gemini 官方工程动态（涵盖 `IDE, CLI & SDK`、模型发布、配额规则与故障修复），并提供全局额度重置日历热力图与历史记录。`Web Tracker`
- 🔵 **[Antigravity Resets](https://antigravity-resets.com/)**（[源码仓库](https://github.com/alexj11324/Antigravity-resets)） — 免登录多语言（英 / 简中 / 繁中 / 日 / 韩）Antigravity 全局配额重置追踪站，含重置历史，支持浏览器、Telegram 与邮件提醒，并提供免密钥 JSON API 与 MCP 服务。`Web Tracker`
- 🟢 **[Awesome Antigravity (`MichaelZelbel`)](https://github.com/MichaelZelbel/awesome-antigravity)** — 英文社区维护的 Antigravity 资源清单，侧重收录独立 Skills 技能、CLI 常见问题排查指南与多智能体工作流经验。`精选列表`
- 🟢 **[VibeFriends Antigravity Handbook（中文实战手册）](https://vibefriends.com/learn/antigravity)** — 按四阶闯关路径编排的 Google Antigravity 中文手册，附 macOS 本机三端与 `agy` CLI 真机截图、国内登录与地区限制排障及一键复制 Markdown。`中文手册`

---

## 快速安装指南与标准插件结构

### 安装与管理插件

1. **内置应用市场插件**：打开 Antigravity 2.0 桌面端 **Customizations → Plugins**，搜索插件名称或 `Catalog ID` 即可一键安装。
2. **开源社区插件**：将包含 `plugin.json` 的目录放入或软链接至 `~/.gemini/config/plugins/<插件目录>/`（本机全局自动发现）或项目根目录 `.agents/plugins/<插件目录>/`（随仓库共享）。绝大多数开源插件均在根目录提供了 `install.sh` 脚本：

```bash
git clone https://github.com/<作者>/<插件仓库>.git
cd <插件仓库>
chmod +x ./install.sh && ./install.sh
```

安装完成后，可在桌面端 **Customizations → Plugins** 页面或通过命令行 `agy plugin enable <目录名>` / `agy plugin disable <目录名>` 实时启停插件（Skills、Rules、Hooks 与 MCP 即开即用，无需重启；含 UI Sidecar 或声明了 `aux_pane` / `global` 入口的 MCP App 可在右上角辅助栏 **`+`** 菜单或左侧导航栏直接打开）。

### 标准插件目录解剖

```text
~/.gemini/config/plugins/<plugin-dir>/
├── plugin.json                 # 必填清单（name, description, logo, suggestedPrompts 等）
├── README.md                   # 面向用户的说明文档
├── assets/logo.svg             # 方形图标资源（建议 128x128+，四周预留约 10% 透明边距）
├── sidecars/<id>/sidecar.json  # 可选：右侧辅助栏 / 左侧栏 Web UI Sidecar 服务声明
├── mcp_config.json             # 可选：MCP 服务及交互式 MCP App（ui:// 资源；支持 ${PLUGIN_ROOT} 与 ${PLUGIN_DATA} 变量）
├── skills/<skill>/SKILL.md     # 可选：按需渐进式加载的智能体专业技能
├── agents/<agent>.md           # 可选：专属子代理（Subagent）定义
├── rules/AGENTS.md             # 可选：随插件启用自动生效的常驻提示词规则
└── hooks.json                  # 可选：根目录生命周期钩子（SessionStart, PreInvocation, PostToolUse, Stop）
```

---

## 贡献与收录规范

非常欢迎提交你开发的 Antigravity 插件、UI Sidecar、MCP App、终端状态栏或优化现有分类！提交 Pull Request 前请阅读 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [SECURITY.md](./SECURITY.md#安全策略与权限分级规范简体中文)，运行 `python3 scripts/validate.py` 完成双语一致性校验，或直接通过 [提交插件 Issue 模板](../../issues/new?template=submit-plugin.yml) 推荐项目。

### 收录徽章

若你的项目已被本目录收录，欢迎在仓库 `README.md` 顶部展示官方收录徽章：

[![Mentioned in Awesome Antigravity Plugins](https://img.shields.io/badge/Awesome-Antigravity%20Plugins-6366f1?logo=google&logoColor=white)](https://github.com/biTQ-m/awesome-antigravity-plugins)

```markdown
[![Mentioned in Awesome Antigravity Plugins](https://img.shields.io/badge/Awesome-Antigravity%20Plugins-6366f1?logo=google&logoColor=white)](https://github.com/biTQ-m/awesome-antigravity-plugins)
```

> **安全规范与异常举报**：完整的 `S000`–`S005` / `A001`–`A008` 自动巡检规则、客户端补丁备份提示及风险仓库举报流程，请参阅顶部[安全机制与权限分级](#安全机制与权限分级)章节及 [`SECURITY.md`](./SECURITY.md#安全策略与权限分级规范简体中文)。

## 开源协议

[![CC0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/cc-zero.svg)](https://creativecommons.org/publicdomain/zero/1.0/)

在法律允许的最大范围内，[biTQ-m](https://github.com/biTQ-m) 基于 [CC0 1.0 通用公共领域奉献协议](./LICENSE) 放弃本精选列表的著作权及相关邻接权，欢迎自由传播与共建。
