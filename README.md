<div align="center">

<img src="assets/banner.svg" width="100%" alt="Awesome Antigravity Plugins — Google Antigravity Sidecars, MCP Apps, HUDs, CLI Statuslines & Skills" />

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![Plugins Curated](https://img.shields.io/badge/curated-340%2B%20plugins-f16b36.svg)](#contents)
[![Validate Curated List](https://github.com/biTQ-m/awesome-antigravity-plugins/actions/workflows/validate.yml/badge.svg)](./.github/workflows/validate.yml)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0%201.0-f59e0b.svg)](./LICENSE)

**English** · [简体中文](./README_CN.md) · [Search plugins](https://bitq-m.github.io/awesome-antigravity-plugins/) · [Submit a plugin](../../issues/new?template=submit-plugin.yml)

Community tools and Marketplace extensions for **Google Antigravity** on desktop, in the IDE and in the `agy` CLI.

</div>

## Contents

[Trust levels](#security--trust-tiers) · [Install a plugin](#quick-install--plugin-anatomy) · [Contribute](#contributing)

| Category | Find a plugin for… |
| :--- | :--- |
| [Desktop UI](#desktop-ui-auxiliary-pane--huds) | [HUDs and voice](#native-huds-voice--workspace-launchers) · [Sidecars and MCP apps](#auxiliary-pane-workbenches--mcp-apps) · [Interface suites](#interface-suites--step-experience) |
| [Usage and telemetry](#telemetry-context-window--statuslines) | [Desktop usage](#floating-huds-menu-bar--composer-monitors) · [MCP dashboards](#interactive-mcp-app-monitors) · [Sidecars](#auxiliary-pane-sidecars--telemetry-dashboards) · [IDE quotas](#antigravity-ide--vs-code-quota-panels) · [CLI status](#cli-statuslines-agy) |
| [Workflows](#performance-memory-workflow--swarm-orchestration) | [Memory and sessions](#latency-context-guard-memory--session-hygiene) · [Agent teams](#spec-driven-workflows-swarm--deep-research) · [Cloud operations](#cloud-sre--personal-agent-assistants) |
| [Automation](#browser-computer-use--creative-automation) | Control browsers, desktop apps and creative tools |
| [Agent bridges](#cross-agent-bridges-acp--remote-control) | [Remote control](#mobile-companions--remote-messengers) · [Task delegation](#outbound-worker-delegation--harness-migration) · [ACP and MCP servers](#acp--mcp-servers--external-harness-providers) |
| [Marketplace](#official--partner-marketplace-catalog) | [Google tools](#google-ecosystem-cloud--science) · [Databases and cloud](#databases-cloud--app-platforms) · [Testing and security](#observability-security-code-review--testing) · [Design and productivity](#design-productivity-search--business) |
| [Skills and toolkits](#skill-suites--plugin-authoring-toolkits) | Find skill collections and build plugins |
| [Environments](#environment--multi-account-managers) | Manage local settings and switch accounts |
| [Themes and languages](#localization-themes--accessibility) | [Fonts and themes](#themes--typography) · [Language packs and RTL](#language-packs--rtl-layout) |
| [Community](#ecosystem-trackers--community-websites) | Track releases, quotas and community guides |

## Security & Trust Tiers

Check the icon beside each entry before installing. Plugins can run shell commands or start MCP servers in your workspace. See the [security policy](./SECURITY.md) for review rules and reporting.

| Icon | Scope | Before installing |
| :--- | :--- | :--- |
| 🛡️ | Official or verified vendor | Check the publisher and Marketplace ID. |
| 🟢 | Standard extension interfaces | Review hooks, rules and MCP configuration. |
| 🔵 | Cross-process, OS or network access | Check ports, remote services and account permissions. |
| 🟡 | Client patch or bundled binary | Back up your installation and check the restore steps. |
| 🔴 | Unreachable or under review | **Do not install** while flagged. |

---

## Desktop UI, Auxiliary Pane & HUDs

*Native `UI Sidecar` (`SIDECAR_UI_ENTRYPOINT_AUX_PANE` & `SIDEBAR`) workbenches, interactive `MCP Apps`, macOS Dynamic Island HUDs, voice triggers, and desktop enhancements built for Antigravity 2.0.*

### Native HUDs, Voice & Workspace Launchers

- 🟢 **[AGY Floating HUD](https://github.com/biTQ-m/agy-floating-hud)** — Always-on-top macOS Dynamic Island & multi-beacon (`NSPanel`) HUD for Antigravity 2.0 with MacBook Notch fusion, magnetic external-display capsules, 120Hz liquid morphing, SQLite WAL session tracking, `<5ms` tab jump, and an Aux Pane Control Center. `macOS · Swift + Sidecar + Skill + Hooks`
- 🟢 **[Project Pinboard (`agy-pin-projects`)](https://github.com/biTQ-m/agy-pin-projects)** — Persistent workspace launchpad and Custom Icon Studio (`AUX_PANE` + `SIDEBAR`) that pins projects from `conversation_summaries.db`, organizes drag-and-drop groups in List/Grid views, customizes SVG/Emoji/repo icons, and switches sessions in `<5ms`. `Aux Pane + Sidebar Sidecar + Skill`
- 🟢 **[Voice Reader (`agy-voice-reader`)](https://github.com/biTQ-m/agy-voice-reader)** — Immersive macOS pronunciation and bilingual vocabulary workbench: double-tap `⌥` or Force Click to speak via a ~120ms hot dictionary socket and Edge Neural voices, with auto-injected `rules/AGENTS.md` code-switching rules and side-panel word cards. `macOS · Aux Pane Sidecar + Rules + Skill`
- 🟢 **[Voice Wake (`voice-wake`)](https://github.com/rmqg/antigravity-voice-wake)** — Offline macOS wake-word and global hotkey launcher detecting local phrases (`sherpa-onnx`) or voice samples (`EfficientWord-Net`) on the built-in mic, opening target chats, and triggering Silero VAD dictation with a 3-tab Aux Pane UI. `macOS · Swift + Aux Pane Sidecar + Skill`
- 🟢 **[AGY Pet (`agy-pet`)](https://github.com/RZRZ-Q/agy-pet)** — Zero-patch Aux Pane terrarium and macOS transparent floating pet with 1-PNG instant animated companions, Codex Pets v1/v2 16-angle gaze, 4 pixel-art stages, fullscreen auto-hide, multi-session banners, quick reply, and `/hatch-pet`. `macOS · Swift + Sidecar + Skill + Hooks`
- 🟡 **[Antigravity Pet](https://github.com/Wlaeg/antigravity-pet)** — Zero-dependency native Windows & macOS pixel-art desktop companion plugin featuring 8 animated characters (including Android Bugdroid & Flutter Dash), live Agent state bubbles, and click interactions. `Windows / macOS · Desktop Companion`
- 🔵 **[Atom](https://github.com/Arnav8452/atom)** — Zero-dependency pixel mascot that stands on the Antigravity 2.0 Desktop prompt bar and lives in the `agy` CLI status line, reacting to agent state with 19 animated states, moods, five skins, and per-model quota sleep/wake. `Cross-Platform · Hooks + CLI statusLine`
- 🔵 **[Gemini-chan Pet](https://github.com/richuff/gemini-pet)** — Animated 8-frame chibi Gemini-chan desktop pet perched on the composer bar with dangling seated feet, pickup/drop physics, live 5-hour/weekly quota bubbles, and 4-season frosted composer themes. `Cross-Platform · Sidecar + CDP`
- 🟢 **[Mist Lake (`antigravity-pet-theme`)](https://github.com/bevis7781/antigravity-pet-theme)** — Zero-injection watercolor Light/Dark themes (WCAG AA) paired with a 60fps WebGL daytime titmouse & nighttime owl patrolling the composer rim via official Hooks, Sidecar, read-only UIA, and an optional MCP App timeline. `Windows · Sidecar + Hooks + MCP App`
- 🔵 **[Voice Mic](https://github.com/PrySky-Labs/gemini-voice-mic)** — Zero-dependency (`MIT`) 100+ language voice dictation & audio transcription plugin, CLI, and `stdio` MCP server feeding safe workspace filenames as vocabulary hints with Clean-Takes mode and English translation. `Plugin + MCP + IDE Extension`
- 🟢 **[AGYTaskChime (`task-chime`)](https://github.com/UnC1ear/AGYTaskChime)** — Zero-context lifecycle hook plugin with 4 synthesized WAV chime themes and optional concurrent OS toast alerts for task completion, errors, and input prompts, featuring turn-duration filtering, fullyIdle checks, per-chat mute, and diagnostics CLI. `Cross-Platform · Hooks + CLI`
- 🟢 **[Warcraft Research Complete (`warcraft-research-complete`)](https://github.com/timail/warcraft-research-complete)** — Zero-daemon `Stop` hook plugin playing 30 SHA-256-verified Warcraft III completion voice lines in Babylon Mode (random language per turn across 7 languages), with language pool config and `/warcraft-sound`. `Cross-Platform · Hooks + Skill`

### Auxiliary Pane Workbenches & MCP Apps

- 🟢 **[AgentGraph](https://github.com/makerY666/AgentGraph)** — Trace blocked milestones to unfinished dependencies and inspect evidence for completed tasks in a local side panel. In-chat cards show progress as tasks change. `MCP App + Skill`
- 🔵 **[AGY SSH](https://github.com/richuff/agy-ssh)** — SSH server manager with persistent shell sessions, sidebar panel UI, and MCP tools for executing and managing remote commands directly in Antigravity. `Aux Pane Sidecar + MCP + Skill`
- 🟢 **[Codebase City 3D](https://github.com/richuff/codebase-city)** — Interactive 3D codebase visualizer MCP App turning local repositories into navigable cities with folder districts, LOC-scaled skyscrapers, and glowing import cables. `MCP App + Skill`
- 🟢 **[AGY DB](https://github.com/richuff/agy-db)** — Multi-database viewer and MCP toolset for Antigravity supporting SQLite, MySQL, PostgreSQL, MongoDB, and Redis with a light-glass sidebar panel. `Aux Pane Sidecar + MCP + Skill`
- 🟢 **[Postman Studio (`agy-postman`)](https://github.com/biTQ-m/agy-postman)** — Zero-dependency visual HTTP, REST & SSE API workbench inside the Auxiliary Pane with a zero-CORS local Node proxy, DNS/TLS/TTFB waterfall, live `transcript.jsonl` endpoint sniffer, Postman v2.1 import/export, and concurrency benchmarking. `Aux Pane Sidecar + Skill`
- 🟢 **[Antigravity Sidecar Studio](https://github.com/burnerous/antigravity-sidecar-studio)** — Three-in-one Auxiliary Pane workspace combining a project file tree, offline high-fidelity Word/Excel/PPT/PDF preview & editing, text-selection quoting to AI, and a read-only trajectory viewer. `Aux Pane Sidecar`
- 🟢 **[Split Workbench (`antigravity-split-workbench`)](https://github.com/RZRZ-Q/antigravity-split-workbench)** — Smart BSP auto-splitting Auxiliary Pane workbench uniting workspace files, live localhost/HTML previews, interactive Python PTY terminals, and session artifacts with per-pane colors and Quote-to-chat actions. `macOS / Linux · Aux Pane Sidecar`
- 🟢 **[Antigravity Doc Preview](https://github.com/Cl-Ask47/antigravity-doc-preview)** — Preview PDF, Word, PowerPoint, and Excel documents directly inside the Antigravity sidecar and inline chat. `Aux Pane Sidecar`
- 🟢 **[QuickDoc (`antigravity-quickdoc`)](https://github.com/hzltt9178/antigravity-quickdoc)** — Offline cross-project Auxiliary Pane viewer & lossless in-place editor for Word, PPT, Excel, PDF, Markdown, HTML, code, and media, featuring Ctrl+H find/replace, Ctrl+Click navigation, outline drawer, and multi-quote chat bar. `Cross-Platform · Aux Pane Sidecar + Rules`
- 🟢 **[Antigravity Inline Editor](https://github.com/mustafaakben/antigravity-inline-editor)** — Unofficial inline Edits tab for Antigravity Desktop with autosave, find & replace, comment, and quote actions. `Aux Pane Sidecar`
- 🔵 **[Agy Bookmarks (`agy-bookmarks`)](https://github.com/LNPANDY/agy-bookmarks)** — Zero-dependency message bookmarking and jump-to-turn plugin for Antigravity 2.0 Desktop: star prompts or replies with notes and color tags, jump across long histories with scroll-drift lock, sync between floating drawer and Aux Pane, and export Markdown/JSON. `Aux Pane Sidecar + Desktop UI`
- 🟢 **[Finder Explorer (`finder-explorer`)](https://github.com/jinxingtaire/finder-explorer)** — Zero-dependency macOS MCP App plugin rendering interactive inline file cards and an `aux_pane` directory browser that reveals workspace or `.gemini` artifact files directly in Finder (`open -R`) on double-click. `macOS · MCP App + Rules`
- 🟢 **[Antigravity Codex Monitor](https://github.com/Lyl101010/antigravity-codex-monitor)** — Native MCP App in the Antigravity side pane. Dispatch tasks in parallel to local Codex CLI and DeepSeek Harness (DSH), send follow-up instructions mid-run, and view live commands, diffs, and token/cache metrics. Supports Git worktree isolation. `MCP App + Skill`
- 🟢 **[Ajia Harness](https://github.com/TsaiWinky/ajia-harness)** — Antigravity side-pane MCP App for delegating coding to local Codex or Claude Code CLIs in separate Git worktrees, inspecting diffs and verification results, and approving merges. `MCP App + Skill`
- 🟢 **[Skill Dock](https://github.com/gjellerup1857/antigravity-skill-dock)** — Zero-dependency MCP App panel for browsing a local master skill library, loading skills into the current project on demand, and syncing modified skills back with side-by-side diffs. `Cross-Platform · MCP App + Skill + Hooks`
- 🟢 **[Agent Dock](https://github.com/gjellerup1857/antigravity-agent-dock)** — Zero-dependency MCP App for creating permanent custom agents inline (`/new-agent`), capturing live or recent subagents via PostToolUse radar (`/save-agent`), and toggling zero-token `@rules:agent-` mention bridges. `Cross-Platform · MCP App + Skills + Hooks`
- 🟢 **[MCP Dock](https://github.com/gjellerup1857/antigravity-mcp-dock)** — Zero-dependency MCP App for configuring Stdio and Streamable HTTP MCP servers inline (`/new-mcp`) or via JSON import, live-probing connections, and scoping across plugin, project, or global configs with automatic secret masking. `Cross-Platform · MCP App + Skills + Hooks`
- 🟢 **[AGY Projects Plugin Manager](https://github.com/dismasted-826/agy-projects-plugin-manager)** — Visual side-pane and sidebar MCP App for managing plugins globally or per project via a local pool (`~/.gemini/plugin-pool`), with symlink safety, read-only `config.json` awareness, Git `info/exclude` integration, and lossless clean uninstall. `Cross-Platform · MCP App`
- 🟢 **[Forge (`agy-forge`)](https://github.com/Anshhh0306/agy-forge)** — Zero-AI-token MCP App (`global` + `aux_pane`) for Plugins, MCP, Skills, Rules, Hooks & Paths: public discover, Claude/Cursor/Codex/Gemini/Windsurf/Cline auto-convert + Git updates, `Needs Build`/`server.json` prebuilts, and MCP probe + `/` skill export. `Cross-Platform · MCP App`
- 🟢 **[Scratchpad (`scratchpad-plugin`)](https://github.com/zxj0302/scratchpad-plugin)** — Zero-dependency split side-pane scratchpad and reusable prompt clipboard MCP App with instant local auto-save, live cross-conversation sync with optimistic conflict merge, one-click send/attach, and bilingual Light/Dark UI. `Cross-Platform · MCP App`
- 🟢 **[Antigravity iOS Simulator (`antigravity-ios-simulator`)](https://github.com/hooosberg/antigravity-ios-simulator)** — Headless macOS iOS Simulator side pane mirroring CoreSimulator IOSurface frames with touch/hardware forwarding, per-sim mute, and a global Traffic-Light FIFO queue (`sim-gate`) capping concurrent chats to 1 simulator. `macOS · Aux Pane Sidecar + Skill`
- 🟢 **[Swarm Studio (`agy-hive-studio`)](https://github.com/pcchbdhwu/agy-hive-studio)** — Zero-dependency read-only `/swarm` MCP App (`aux_pane`, `global`, `inline`) pairing a WebGL2 Monet horizon stage with a 0-LLM Chinese progress digest, ETag delta polling, and 2 skills. `Cross-Platform · MCP App + Skills`
- 🟢 **[Local HTML Preview (`local-html-preview`)](https://github.com/RickyL-2000/local-html-preview)** — Side-pane MCP App rendering any local HTML file and its relative CSS, JS, images, and Range-seekable WAV/FLAC/MP4 media over an isolated loopback server, with folder browsing, history, and one-click source jump. `Cross-Platform · MCP App + Skill + Rules`
- 🟢 **[HTML Preview (`antigravity-html-preview`)](https://github.com/lzygogo/antigravity-html-preview)** — Zero-dependency local HTML live previewer in the Auxiliary Pane with sandboxed iframe rendering, native vector zoom, auto-reload on save, selection quoting, element picking for SVG/tables, and AI Q&A. `Aux Pane Sidecar + Skill + Rules`
- 🟢 **[Android ADB (`android-adb-mcp`)](https://github.com/hokanosekai/android-adb-mcp)** — Hardened Android ADB MCP server (35 tools) and Auxiliary Pane MCP App with 30fps live `scrcpy` H.264/WebCodecs mirroring, direct keyboard typing, Figma-style UI element comments, live logcat, and a `PreToolUse` safety hook. `Cross-Platform · MCP App + MCP + Hooks`
- 🟢 **[Video Annotator (`video-annotator`)](https://github.com/oldsixxiaolv/video-annotator)** — Zero-dependency frame-accurate video review workbench in the Auxiliary Pane: draw boxes/arrows on exact frames, send 1:1 ROI crops, 4-frame strips & pixel diffs via MCP, and A/B split-compare v1/v2 renders. `Cross-Platform · Aux Pane Sidecar + MCP + Hooks + Skill`
- 🟢 **[AGY Market (`agy-market`)](https://github.com/Yawanaika/agy-market)** — MIT-licensed visual community plugin marketplace and manager combining a local MCP server, interactive SEP-1865 MCP App console, static capability scan, WebDAV/Gist backup sync, and bilingual Web Storefront. `Cross-Platform · MCP App + MCP + Skill + Rules`
- 🟢 **[agy-run](https://github.com/pzpupu/agy-run)** — Zero-dependency Auxiliary Pane task launcher auto-discovering 12+ manifests (package.json, Makefile, pyproject.toml, Cargo.toml, go.mod, Maven/Gradle), JetBrains IDEA, and VS Code configs with ANSI logs, URL detection, PGID cleanup, and 0 idle tokens. `Cross-Platform · Aux Pane Sidecar + Hook`
- 🔵 **[Colab Studio (`colab-studio`)](https://colab.isdou.dev/)** ([Repo](https://github.com/isdou/colab-studio)) — No-code Google Colab GPU workbench with multi-account CU pooling, 18 built-in AI workflows (MiniMax-H3, ComfyUI, faster-whisper, F5-TTS, Demucs, SDXL-Turbo, Qwen2.5), detached auto-stop watchdog, and 0 chat token spend. `macOS · MCP App + Skill + Rules`
- 🟢 **[Article Studio (`article-studio`)](https://article.isdou.dev/)** ([Repo](https://github.com/isdou/article-studio)) — Zero-dependency split-pane writing canvas MCP App with double-click inline editing, highlight micro-diff review, session-isolated snapshots, bilingual toggle, and WeChat/X/Markdown export. `Cross-Platform · MCP App + Skill + Rules`
- 🔵 **[Worktree Cleaner (`worktree-cleaner`)](https://worktree.isdou.dev/)** ([Repo](https://github.com/isdou/WorktreeCleaner)) — Native macOS 14+ Liquid Glass Git worktree inspector & safe cleaner for Codex, Claude Code, Cursor & Trae with lsof process locks, .env backup, cache slimming, Trash-first undo, and an MCP App panel. `macOS · Swift App + MCP App + Skill`
- 🔵 **[AGY Stickers (`agy-stickers`)](https://github.com/Vort3x-k/agy-stickers)** — Local bilingual meme & GIF chat MCP App: AI auto-replies with your memes (0 image tokens) while you reply via Alt+E or type-to-suggest, with folder drag-drop, 4-stage pixel dedup, 4x4 PNG vision tagging, and opt-in Sidecar+CDP / ASAR UI. `Cross-Platform · MCP App + Hook + Skill`
- 🟢 **[Skill Hub (`agy-skill-hub`)](https://github.com/my199511/agy-skill-hub)** — Read-only `global` + `aux_pane` MCP App inventorying installed vs. active skills and `/` commands across plugins, global, project, and built-in scopes, with 80+ bilingual guides, full `SKILL.md` & token preview, and chat attach/send actions. `Cross-Platform · MCP App + Skill`
- 🟢 **[Patchboard](https://github.com/omm-prog/Patchboard)** — Zero-runtime-dependency local PR-style Git diff and hunk review workbench in the Auxiliary Pane: unified/split views, inline file:line comments with drift checks, safe hunk stage/revert, and one-click send back to chat. `Cross-Platform · MCP App + Skill`
- 🟢 **[Git Graph (`antigravity-git-worktree`)](https://github.com/Lynn-zy/antigravity-git-worktree)** — Zero-dependency VS Code-style Source Control and inline SVG Commit Graph in the Auxiliary Pane: auto-follows the active chat's Git worktree via `workspace-change` and `fs.watch`, with staging, commit, sync, commit details, and native `fileView`. `Cross-Platform · Aux Pane Sidecar`
- 🟢 **[Prompt Search (`prompt-search`)](https://github.com/dgj2019314686-cell/antigravity-prompt-search)** — Zero-dependency sidebar MCP App indexing only your explicit prompts (`USER_EXPLICIT`) from local transcripts, with SQLite FTS5 trigram + CJK fallback and semantic search across all projects, one project, or one chat. `Cross-Platform · MCP App + MCP + Skill`
- 🟢 **[Prompt Optimizer (`prompt-optimizer`)](https://github.com/dgj2019314686-cell/antigravity-prompt-optimizer)** — Zero-dependency sidebar MCP App refining draft prompts via Antigravity's built-in local `ConversationService` or custom OpenAI-compatible/Gemini/Ollama models in Fast (files + draft) and Deep (history recall) modes. `Cross-Platform · MCP App + MCP + Skill`
- 🔵 **[EazyReader for Antigravity](https://github.com/Chiadok/eazyreader-antigravity-plugin)** — Connects Antigravity to the hosted EazyReader MCP server (Streamable HTTP, no sign-in) with three read-only tools and a `/read-in-eazyreader` skill, so the agent can show Markdown it wrote in a clean reading view or make an Open in EazyReader link. `MCP + Skill`
- 🔵 **[Antigravity SSH Ops (`ssh-ops`)](https://github.com/uigo624/antigravity-ssh-ops)** — SSH & SFTP sidebar workbench MCP App with multi-server sessions, multi-tab xterm.js PTY terminals, SFTP file browser & inline editor, drag-and-drop folder transfers, `~/.ssh/config` discovery, ProxyJump bastions, and RemoteForward tunnels. `Cross-Platform · MCP App + MCP + Skill`
- 🟢 **[Workspace Hub (`workspace-hub`)](https://github.com/ruting2819/workspace-hub)** — Local-first MCP App dashboard for multi-project focus flow trees, timeline swimlanes, 3-track catch-up subway maps, token treemaps, and cross-project file box, with an auto-title `SessionStart` hook (file reveal & break popup are Windows-only). `Cross-Platform · MCP App + MCP + Hooks`
- 🟢 **[Chat to Image (`chat-share-image`)](https://github.com/anbs01/antigravity-chat-share-image)** — Exports local Antigravity conversations into 750px Retina dark/light image cards with syntax highlighting, 4,000px multi-card slicing, clipboard copy, and offline zero-token rendering. `Cross-Platform · Aux Pane Sidecar`
- 🟢 **[Daily Work Summary](https://github.com/shaojiuli/antigravity-daily-work-summary)** — Incremental daily, brief, weekly, and monthly work summary sidecar and browser timeline with late-night logical-day splitting, startup missed-run catch-up, inline editing, bilingual UI, and JSON/Markdown export. `Cross-Platform · Aux Pane Sidecar + Skill`

### Interface Suites & Step Experience

- 🔵 **[Antigravity Max (`agy-max`)](https://github.com/wangbingnan136/agy-max)** — All-in-one workbench enhancement plugin for Antigravity 2.0 combining an optional `agy-fast` turn accelerator, auxiliary file-tree views, Codex-inspired search/Git/goal workflows, Prism optical styling, context/quota telemetry, and multi-account switching. `Sidecar + MCP + Hooks`
- 🔵 **[AGY Powertools](https://github.com/WhiteBr1ck/agy-powertools)** — Native Antigravity 2.0 interface enhancement plugin featuring compact Codex-inspired typography, structured phase reporting, context & cache monitoring, session branching, and local usage views. `Desktop UI`
- 🔵 **[Obsidian Prism](https://github.com/RMvdesi/obsidian-prism)** — Optical UI suite for Google Antigravity featuring 4 light/dark themes, damped-spring choreography, a breathing 512K context vial, reasoning-effort slider, pixel companions, and dual chat/coding modes. `Desktop UI`
- 🔵 **[Gemini Elements](https://github.com/richuff/gemini-elements)** — Periodic-table model selector overlay mapping Gemini 4 element models with 3-stage magnetic reasoning sliders and silent switching via a lightweight CDP sidecar. `Sidecar + Hooks + Skill + CDP`
- 🟢 **[AGY Console (`agy-monitor`)](https://github.com/aishadiaodeqishui/agy-monitor)** — Zero-dependency non-invasive sidecar console combining live context/quota telemetry, multi-agent collaboration topology & Codex-style timeline tracking, composer ring HUDs, themes, and a pluggable desktop pet studio. `Aux Pane Sidecar + HUD`
- 🔵 **[AGY Claude Style](https://github.com/0DNANCY/agy-claude-style)** — Cross-platform (`Windows` / `macOS` / `Linux`) UI restyling, multilingual localization, Token HUD telemetry, and interactive pixel mascot (`Clawd`) plugin for Antigravity. `Desktop UI + HUD`
- 🔵 **[Antigravity Pulse](https://github.com/yangyu2004/antigravity-pulse)** — Inline chat step cards, lifecycle stall detector, and real-time token throughput & quota dashboard. `Desktop UI + Telemetry`
- 🔵 **[Anti-Claude](https://github.com/hongqi7/Anti-Claude)** — Brings Claude.app-inspired interleaved step narration, live `TodoWrite` progress cards, and desktop UI rhythm to Antigravity Desktop via zero-patch runtime CDP injection. `Desktop UI`
- 🟢 **[Antigravity Action Launchpad](https://github.com/404kidwiz/antigravity-action-launchpad)** — Zero-framework inline MCP App (`ui://`) and rules plugin replacing repetitive `"go"` replies with keyboard command pills (`1`–`3`), a hover `Why`/`What` Decision Inspector, `ChoicePicker` chips, and two-step confirmation guardrails. `Cross-Platform · MCP App + Rules`
- 🔵 **[AntiGravity Features (Toolkit)](https://github.com/WiseYaroslav28/antigravity-features-v2)** — 100% local MIT suite (Win/macOS/Linux): 4-layer chat memory (SQLite FTS5, relation graph, offline ONNX), 0-output-token BYOK `gemini-decision-1` MCP, 12-language UI, Context X-Ray, bookmarks, `/guide`, and Wrapped PNG exports. `Desktop UI + MCP + Skills`
- 🔵 **[agy-open-with](https://github.com/Carsonn-Liu/agy_open_with)** — Zero-dependency headless sidecar CDP bridge (exits with Antigravity; no external Node) adding OS-registered apps (icons, default badge, system picker) to file right-click and side-pane `⋮` menus, with opt-in CDP launcher helper; refuses executables. `macOS · Sidecar + Desktop UI`
- 🟢 **[Liquid AI Cockpit (`liquid-ai-hud`)](https://github.com/idhdi/liquid-ai-hud)** — Liquid-glass Auxiliary Pane HUD showing AI state at a glance (gooey thinking pulse, Fresnel rim light, 3D glass depth, caustics), backed by a local daemon (SSE), zero-dependency Node SDK and DSH bridge verified on real agent events. `Aux Pane Sidecar · Zero-dependency`

---

## Telemetry, Context Window & Statuslines

*Local-first observability tools for tracking token throughput (`tok/s`), context compaction budgets, prompt cache efficiency, model quotas, and `agy` CLI statuslines.*

### Floating HUDs, Menu Bar & Composer Monitors

- 🟢 **[AGY Vitals (`agy-vitals`)](https://github.com/2fa0/agy-vitals)** — Zero-dependency, 100% local read-only telemetry suite (formerly `agy-statusline`) pairing a macOS Notch HUD, an `AGY Desktop Status` right-pane tab, and a fast Zig CLI `statusLine` for live `tok/s`, context curves, cache hit rate, and quota timers. `macOS HUD + Sidecar + CLI statusLine`
- 🟡 **[ag-vario](https://github.com/Staaaying/ag-vario)** — Zero-dependency, read-only macOS HUD for Antigravity 2.0 Desktop showing per-pane composer cards (session tokens, 5-category context breakdown, and subagents across split panes) alongside titlebar `5h`/`7d` quota rings and a 30-day usage heatmap. `macOS · Desktop HUD`
- 🟢 **[AGY Usage (`qiudai0627`)](https://github.com/qiudai0627/agy-usage)** — Local real-time quota and token monitor featuring a macOS notch-safe Swift pill, Windows taskbar mini widget, CLI `statusLine`, and 11-language web dashboard with independent Gemini & Claude/GPT `5h`/`7d` timers. `Desktop HUD + CLI statusLine`
- 🟢 **[usage (`aqua5230`)](https://github.com/aqua5230/usage)** — Local-first macOS menu bar & Windows system tray app pinning Antigravity, Claude Code, Codex, and Grok CLI 5-hour/weekly quotas, burn rates, and HTML cost reports to your screen across 16 themes. `macOS / Windows Tray`
- 🔵 **[AGY Capsule](https://github.com/Lumidarin/agy-capsule)** — Displays live context usage, model quotas, token breakdowns, and generation metrics directly inside the Antigravity composer. `Composer HUD`
- 🔵 **[GravityBox](https://github.com/Enzoo404/gravitybox)** — Zero-patch companion featuring an adaptive in-IDE composer HUD (`tok/s`, KV cache hit rate, context fill), bilingual hot-localization, 5h/weekly quotas, SQLite API cost analytics, 4-phase account switching, and no-TUN HTTP proxy forwarding. `macOS / Win · HUD + Switcher`
- 🔵 **[AGY Quota Usage (`agy-quota-usage`)](https://github.com/Yaoguang-Lili/agy-quota-usage)** — Zero-dependency MIT plugin mounting per-turn weekly quota pills (Gemini/Claude/Argon) on Antigravity Desktop's native turn footer via loopback CDP, with baseline snapshots, delayed rechecks, local history, and glassmorphic popovers (0 MCP tools / 0 tokens). `Desktop HUD + MCP`

### Interactive MCP App Monitors

- 🟢 **[ContextRadar](https://github.com/eatingDream-antigravity-plugins/ContextRadar)** — Native Rust MCP App for Antigravity context telemetry, 3-way cold-cache attribution, prefix-safe slice distillation, and gated `/compact` & `target:new` session relay handoffs. `Rust MCP App`
- 🟢 **[Context Lens](https://github.com/Bileneret/context-lens)** — Read-only MCP App (`ui://`) context and prompt-cache monitor with zero prompt overhead (`visibility: ["app"]`), Dual Cap readout, `node:sqlite` token-group breakdown, `aux_pane`/`global`/`inline` views, and one-click handoff summaries. `MCP App`
- 🟢 **[Token Tracker](https://github.com/xzha0637-design/token-tracker)** — Read-only MCP App tracking per-model token spend, prompt cache TTL, 10-category context breakdowns, single-step bloat spikes, 0-LLM `/context` & `/token-usage` hooks, CLI `statusLine`, and workspace Codex migration. `MCP App + Hooks + Skill + CLI statusLine`
- 🟢 **[Antigravity Context Card](https://github.com/Shawn1565/antigravity-context-card)** — Non-invasive MCP App sidebar, stdlib `agy` CLI `statusLine`, and local style-learning Suggested Replies (`Send` or `tmux` `Alt+y`) tracking 512K auto-compact headroom, `Messages`/`Thinking`/`Tool I/O` splits, and prompt cache hit rate. `MCP App + Hooks + CLI statusLine`
- 🟢 **[Qufu Antigravity Monitor](https://github.com/QufuLabs/qufu-antigravity-monitor)** — Zero-token local model quota monitor tracking Gemini and Claude/GPT 5-hour and weekly limits with 1-second reset countdowns via `agy -p "/usage"`, pairing an `aux_pane`/`global` MCP App with an optional Windows always-on-top mini bar. `MCP App + Windows HUD`
- 🟢 **[Context Dock](https://github.com/gjellerup1857/antigravity-context-dock)** — Zero-dependency MCP App scoring conversation health from local `transcript.jsonl` with a customizable color-coded Turn Minimap, 0-token chat alerts, bloat culprit diagnostics, and one-click `target:new` Smart Handoff (`/handoff`). `Cross-Platform · MCP App + Skills + Hooks`
- 🟢 **[Antigravity Token Autopsy](https://github.com/tbpfs/antigravity-token-autopsy)** — Zero-dependency offline Python MCP App and diagnostic skill auditing local logs for 4 weekly quota drain culprits, Effort Tier spend, and generating secret-redacted Smart Handoff prompts. `Cross-Platform · MCP App + Skill`
- 🟢 **[AGY Relay](https://github.com/QuasarForge-boy/agy-relay)** — Zero-dependency MCP App (`aux_pane`/`global`) and CLI auditing KV-Cache cold breaks (5-way attribution), 3-layer latency waterfalls, 20K customization budgets with 64-char MCP checks, and 0-LLM redacted `target:new` handoffs. `Cross-Platform · MCP App + CLI`

### Auxiliary Pane Sidecars & Telemetry Dashboards

- 🟢 **[Antigravity Status Bar (`antigravity-status-bar`)](https://github.com/ballShell/antigravity-status-bar)** — Read-only SQLite + Protobuf side-panel status bar for Antigravity 2.0 Desktop with a segmented context bar, compaction tick, cache & thinking stats, multi-model cost breakdown, live subagent logs, and checkpoints timeline. `Aux Pane Sidecar`
- 🟢 **[Antigravity Dashboard](https://github.com/ShZbz/antigravity-dashboard)** — Real-time token telemetry, quota tracker, and Rust-accelerated usage ledger across Antigravity Desktop, IDE, and CLI. `Rust + Sidecar`
- 🟢 **[Antigravity Usage & Speed Monitor](https://github.com/yuhuan-dev/antigravity-usage-monitor)** — Zero-dependency local usage, generation speed (`TPS`), `TTFT`, context window, quota, and subagent analytics monitor across Antigravity 2.0, IDE, and CLI. `Sidecar + CLI`
- 🟢 **[Antigravity Context Viewer](https://github.com/elviscjn-cjn/antigravity-context-viewer)** — Multilingual context & usage dashboard for Google Antigravity 2.x monitoring real-time context windows, model quotas, generation speed, and Desktop/CLI token spend. `Sidecar`
- 🟢 **[Antigravity Context Window Monitor](https://github.com/AGI-is-going-to-arrive/Antigravity-Context-Window-Monitor)** — Real-time monitor for conversation context composition, dual context watermarks (`Compaction` + `200k` tier), and Orchestrator/Executor role pricing attribution. `Telemetry`
- 🟢 **[AGY Lens (`xukp20`)](https://github.com/xukp20/agy-lens)** — Local-first Desktop telemetry sidecar featuring a prompt cache observatory, long-context cost analytics, and a daily activity heatmap. `Aux Pane Sidecar`
- 🟢 **[Antigravity Status Monitor](https://github.com/rimenine/antigravity-status-monitor)** — Real-time Sidecar tracking agent phases, Lifecycle Hooks, and upstream reachability to distinguish active work from silent hangs. `Sidecar + Hooks`
- 🟢 **[AGY Context (`ahmetdotsh`)](https://github.com/ahmetdotsh/agy-context)** — Native sidecar plugin to inspect live context window usage, prompt cache efficiency, and per-turn token breakdowns. `Aux Pane Sidecar`
- 🔵 **[AGY Context (`richuff`)](https://github.com/richuff/agy-context)** — Local-only Antigravity session analytics plugin providing a side-panel view and overview dashboard for token usage, context window consumption, cost, active time, tool calls, and file activity. `Sidecar + Skill + CDP`
- 🟢 **[AGY Usage (`ahmetdotsh`)](https://github.com/ahmetdotsh/agy-usage)** — Native sidecar plugin for token usage analytics, API-equivalent cost estimation, and prompt cache savings. `Aux Pane Sidecar`
- 🟢 **[AGY Context Dashboard](https://github.com/wycocoyu/agy-context-dashboard)** — Real-time context window, token usage, cache hit rate, and quota dashboard for Antigravity. `Sidecar`
- 🟢 **[Antigravity Desktop Context](https://github.com/dimitr-io/antigravity-desktop-context)** — Live `/context` side panel inspector for the Antigravity 2.0 desktop app. `Aux Pane Sidecar`
- 🟢 **[Antigravity Context Intelligence](https://github.com/souhhcong/antigravity-context-intelligence)** — Local context window monitor with a 10-category token breakdown, cache hit rate and miss causes, learned compaction thresholds, session cost and quota, a 4-tab `agy` TUI, and opt-in guardrail hooks, using 0 extra LLM tokens. `Aux Pane Sidecar + CLI statusLine + IDE Extension`
- 🟢 **[Ostrakon](https://github.com/ostrakon-app/antigravity-plugin)** — Lifecycle hooks that send session, turn, tool, MCP, subagent and skill events, with token counts and estimated cost, to your own self-hosted Ostrakon server for dashboards. Nothing is sent until you set its API URL and key. `Hooks + Skill`

### Antigravity IDE & VS Code Quota Panels

- 🟢 **[Antigravity Cockpit (`vscode-antigravity-cockpit`)](https://github.com/jlcodes99/vscode-antigravity-cockpit)** — Antigravity IDE / VS Code extension for monitoring Google Antigravity AI quotas with a Webview dashboard, QuickPick switcher, and quota grouping. `IDE Extension`
- 🟢 **[Antigravity Panel](https://github.com/n2ns/antigravity-panel)** — Real-time sidebar quota monitor and conversation cache manager for Antigravity IDE tracking Gemini, Claude, and GPT 5-hour/weekly limits with consumption trends and runway predictions. `IDE Extension`
- 🟢 **[Antigravity Usage Quota](https://github.com/PrySky-Labs/token-limits-monitor)** — Zero-dependency (`MIT`), 100% local read-only 5-hour reset timer, AI credit monitor, subscription ROI, and per-project `$` spend tracker across Antigravity 2.0/IDE, Gemini CLI, Claude Code, Codex, and Cursor (zero network calls or account ban risk). `IDE Extension + Plugin + MCP + Skill`

### CLI Statuslines (`agy`)

- 🟢 **[AGY Powerline](https://agy-powerline.com/)** ([Repo](https://github.com/wassim-azi/agy-powerline)) — Zero-dependency `agy` CLI statusline with Gemini & Claude quota pacing, context progress bars, Git widgets, 22 themes, and interactive TUI and [browser](https://agy-powerline.com/configure/) configurators. `CLI statusLine`
- 🟢 **[Neuromancer](https://github.com/CountZero-ono/neuromancer)** — Zero-dependency Python 3 terminal `statusLine` for `agy` and Claude Code with adaptive 2/3-line layout, compaction-safe context ratios, `5H`/`7D` reset timers, `Planner → Executor` telemetry, Git status, and 3 icon themes. `CLI statusLine`
- 🟢 **[AGY HUD (`GabrielCabrera`)](https://github.com/GabrielCabrera/agy-hud)** — Single-line `statusLine` and dynamic terminal `title` HUD for `agy` CLI in pure Bash 3.2+ and `jq` (macOS & Linux) with family-aware `5h`/weekly quota routing, cache hit rates, responsive width tiers, and cached Git status. `CLI statusLine + title`
- 🟢 **[gravity-hud](https://github.com/sb1733831438-maker/gravity-hud)** — Zero-dependency offline `agy` CLI `statusLine` surfacing active model, Git status, context usage, quota reset countdowns, and live tools, subagents, and todos parsed incrementally from the session transcript. `CLI statusLine`
- 🟢 **[Antigravity CLI Statusline (`AndyAWD`)](https://github.com/AndyAWD/antigravity-cli-statusline)** — Cross-platform statusline skill and bar for `agy` CLI surfacing API quotas, token usage, Git branch status, and system resources with multilingual support. `CLI statusLine + Skill`
- 🟢 **[Statusline HUD (`linbo0518`)](https://github.com/linbo0518/antigravity-hud)** — Adaptive multi-line terminal `statusLine` and interactive `/hud` configuration plugin for `agy` CLI built in pure Bash + `jq`. `CLI statusLine + Skill`
- 🟢 **[Antigravity CLI Statusline (`weby-homelab`)](https://github.com/weby-homelab/antigravity-cli-statusline)** — Responsive, high-density terminal `statusLine` plugin for Antigravity CLI (`agy`). `CLI statusLine`
- 🟢 **[AGY HUD (`franksde`)](https://github.com/franksde/agy-hud)** — Lightweight Antigravity CLI status plugin surfacing context window consumption, quota status, active model, and agent state. `CLI statusLine`

---

## Performance, Memory, Workflow & Swarm Orchestration

*Plugins that accelerate turn latency, guard context budgets, persist cross-session memory, enforce spec-driven reviews, or orchestrate multi-agent engineering loops.*

### Latency, Context Guard, Memory & Session Hygiene

- 🟢 **[AGY Fast](https://github.com/INK-Q/agy-fast)** — Non-invasive MCP accelerator plugin for Antigravity (CLI/Desktop/IDE) designed to reduce redundant LLM turns, token consumption, and upload payloads while preserving native diffs. `MCP + Rules`
- 🟢 **[AGY Dart](https://github.com/zou172866/Antigravity-agy-dart)** — Zero-dependency all-in-one plugin uniting automatic KV-cache warming, local SQLite FTS5 context-quota protection, crashed-session rescue, batched latency acceleration, and a live Sidecar dashboard. `Sidecar + MCP + Hooks`
- 🟢 **[AGY Fast IO](https://github.com/oil-oil/agy-fast-io)** — Lightweight local rule plugin that trims unnecessary agent round-trips and redundant confirmation pauses. `Rules`
- 🟢 **[Antigravity Context Mode](https://github.com/Domush/antigravity-plugin-context-mode)** — Local-first context protection plugin that cuts context bloat by 90%+ by preventing verbose terminal logs and multi-megabyte files from flooding conversation history. `Context Guard`
- 🟢 **[agy-memory](https://github.com/maxLWS/agy-memory)** — Zero-dependency cross-conversation memory plugin (CLI/Desktop/IDE) injecting `SessionStart` snapshots, full-text search over transcripts, artifacts & Swarm boards, file/error history tracing, CAS Markdown notes, and optional Codex/Claude session lookup. `MCP + Hooks + Rules + CLI`
- 🟢 **[agy-guard](https://github.com/q18270781127-ai/agy-guard)** — Local safety guardrail and CLI for Antigravity (2.0/IDE/CLI) blocking destructive commands via `PreToolUse`, capturing SHA-256 pre-write file snapshots with unified `diff`/`restore`, and running offline security audits across installed customizations. `MCP + Hooks + Rules + CLI`
- 🟢 **[Antigravity Conversation Renamer MCP](https://github.com/falconchen/antigravity-conversation-renamer-mcp)** — Lightweight `node:sqlite` Stdio MCP server with a `/rename` Skill and optional topic-drift Rule that atomically renames conversation titles across `.pbtxt` annotations, SQLite FTS5 indexes, and Protobuf caches without restarts. `MCP + Skill + Rules`
- 🟢 **[Session Title](https://github.com/Daytimeflow/agy-session-title)** — Structured conversation auto-titling for Antigravity with zero-config and background modes, manual-edit lock, and a bilingual EN/ZH MCP App panel for batch history preview, 5-step restore, and undo. `macOS · Linux · Windows · MCP App + Hooks + Skill + Rules`
- 🟢 **[Anti-Power](https://github.com/mikessslxxx/anti-power)** — Local session management utility to browse, inspect, and clean up conversation histories across Antigravity Desktop App and Antigravity CLI (`agy`). `CLI / Session Utility`
- 🟢 **[Compaction Guard](https://github.com/Riho-He/antigravity-compaction-guard)** — Zero-dependency Python 3.9+ context watchdog and SHA-256 revision-pinned `/handoff` relay that alerts before 260k/300k TTFT cliffs and 30m+ KV-cache cold replays, with crash-safe ConversationService reconciliation and a local log benchmark. `macOS · Linux · Hooks + Skill + Rules`
- 🟢 **[Token Saver](https://github.com/PrySky-Labs/context-copy-tokens)** — Zero-dependency (`MIT`), 100% offline workspace token auditor, 75% smaller code-signature skeleton extractor, and slim `git diff` packer excluding lockfiles and bundles. `Plugin + MCP + Skill + IDE Extension`
- 🟢 **[Env Shield](https://github.com/PrySky-Labs/cloak-env-secrets)** — Zero-dependency (`MIT`), 100% offline secret leak scanner (redacted previews, never raw keys), `.env.example` sanitizer, and one-step `.gitignore`/`.claudeignore`/`.cursorignore`/`.aiexclude` lock. `Plugin + MCP + Skill + IDE Extension`
- 🟢 **[Agent Primitives (`ap`)](https://github.com/xgbtxy/ap)** — Pure-Rust MIT CLI & 39-tool MCP (`io.github.xgbtxy/ap`, `v2.117.0`): 10-lang AST, cross-contract CEI audit, PQC CBOM, FTS5 log sieve, 50-slot WAL undo, and IPI/CRA scan. `Rust · Hooks + MCP + Skills + Rules + CLI`
- 🟢 **[Horon](https://github.com/Dataojitori/horon)** — Local graph memory and hook runtime for Antigravity (CLI / Desktop / IDE) and other coding agents: the agent saves lessons through a Python CLI and wires them to hook events, so a reminder appears when the event fires or a guard blocks the tool call first. `Python · Hooks + MCP + Skills + CLI`
- 🟢 **[Ora](https://github.com/gjellerup1857/antigravity-ora)** — Pure Node.js ESM plugin combining dual k-hop code/feature graphs, a CaptureOnce log firewall with 19-class secret redaction, bilingual BM25 cross-subagent traces, an evidence-gated DAG autopilot, and a 0-CDN MCP App panel. `Cross-Platform · MCP App + Skill + Hooks`
- 🔵 **[AGY Multi-Session Kit](https://github.com/hippo0913/agy-multi-session-kit)** — Zero-dependency Python stdlib & Zsh MIT toolkit for parallel `agy` CLI sessions: directory-scoped `agyr` launcher, CDP tab-ownership Chrome MCP guardrail proxy, desktop input mutex lease, and 6-color terminal statusline. `Linux · MCP Proxy + CLI + Statusline`
- 🟢 **[ECX](https://github.com/saksham10arora-dotcom/everything-claude-codex)** — MIT-licensed shared memory across Antigravity, Claude Code and Codex: a `SessionStart` hook in `~/.gemini/config/hooks.json` hands `agy` the newest Claude Code and Codex turns plus its unread agent mail, so work started in another agent continues without re-explaining. `Python · Hooks`
- 🟢 **[Branch Keeper (`branch-keeper`)](https://branch.isdou.dev/)** ([Repo](https://github.com/isdou/branch-keeper)) — Zero-dependency local SQLite MCP server (IPP compliant) that preserves deferred product decision branches with explicit human confirmation, revisit triggers, and clean resume prompts. `Cross-Platform · MCP + Skill`
- 🔵 **[Memory Cloud](https://github.com/DomiAi2026/memory-cloud/tree/main/plugins/antigravity)** — Cloud memory plugin for Antigravity: recalls memories saved in Claude Code, Codex, Cursor and other Agents, across computers and new sessions, via MCP and lifecycle hooks. `MCP + Hooks + Rules`
- 🟢 **[chill](https://github.com/yerass11/chill)** — Build queue for parallel agents on iOS and Android projects: `PreToolUse`/`PostToolUse` hooks on `run_command` make xcodebuild and Gradle wait for a free slot so the machine stays cool, and give each simulator or emulator to one build. `macOS · Linux · Hooks + CLI`
- 🟢 **[Claude Note](https://github.com/crimeacs/claude-note)** — Local-first Markdown memory loop shared by Antigravity, Claude Code, Codex, and OpenCode (`MIT`): hooks recall notes before prompts and on failed commands via local QMD hybrid search, with fail-closed egress and session dreaming. `macOS · Linux · Hooks + CLI`
- 🟢 **[Antigravity Rail](https://github.com/Lynn-zy/antigravity-rail)** — Zero-dependency agent guardrails pairing dynamic `AGENTS.md` rules, fail-open hooks, and an Aux Pane panel for chunked writes (300/500/700 presets), opening & progress replies with file links, and user-language tool summaries. `Cross-Platform · Aux Pane Sidecar + Hooks + Rules`
- 🟢 **[outfold](https://github.com/pohorg43/outfold)** — Zero-dependency Node.js ESM tool-output compressor for Antigravity, OpenCode, Pi, and Claude Code: structurally compacts CLI, log, and MCP outputs in reversible `lossless` or `smart` modes with file-I/O immutability and optional RTK cascade. `Cross-Platform · Hooks + CLI`
- 🟢 **[TokenOps](https://github.com/theagentplane/tokenops/tree/main/integrations/antigravity)** ([Repo](https://github.com/theagentplane/tokenops)) — Local doctor that reads agy, App and IDE transcripts to name the prompts that cost the most, why, and what to change, with no model call; opt-in saver hooks add a resume guard after cache-expiring breaks and a spend cap. `Cross-Platform · Hooks + Skills`
- 🟢 **[memhole](https://github.com/nanafy/memhole)** — Local SQLite memory plugin (`Apache-2.0`) sharing raw dated chats across Antigravity (`agy`), Claude Code, Codex, Hermes, pi, and opencode via local EmbeddingGemma + FTS5 search (97.4% LongMemEval-S), zero API keys. `Cross-Platform · MCP + Hooks + Skills + Statusline`

### Spec-Driven Workflows, Swarm & Deep Research

- 🛡️ **[Conductor (`gemini-cli-extensions`)](https://github.com/gemini-cli-extensions/conductor)** — Spec-Driven Development plugin (`Apache-2.0`) for Antigravity and Claude Code that guides agents to specify requirements, plan architecture, and implement features systematically. `Skills + Workflow`
- 🟢 **[Superpowers for Antigravity](https://github.com/roundpilot/superpowers-antigravity)** — Native MIT-licensed workflow plugin for Antigravity 2.0 App, IDE, and `agy` CLI providing structured brainstorming, implementation planning, test-driven development (TDD), and subagent-driven execution skills. `Skills + Subagents + Hooks`
- 🔵 **[Mission Control for Antigravity](https://github.com/todd866/antigravity-mission-control)** — Live pictorial Mission Control cockpit (MCP App), turn-aware AI briefings, cross-Mac relay (`agy-status` / `agy-relay`), and adaptive Flash/Carbon/Neon AI Commander for coordinating Antigravity agents. `MCP App + CLI`
- 🟢 **[AGYStack](https://github.com/jtaroreh/agystack)** — Closed-loop engineering workflow and multi-agent swarm orchestration plugin for Google Antigravity. `Swarm + Skills`
- 🟢 **[oh-my-antigravity (`OmA`)](https://github.com/Joonghyun-Lee-Frieren/oh-my-antigravity)** — Context-engineering multi-agent team workflow pack for Antigravity CLI (`agy`). `Skills + Subagents`
- 🟢 **[LitGravity](https://github.com/wjgoarxiv/litgravity)** — Lightweight `agy` CLI workflow plugin (formerly `antigravity-swarm`): add `lit` to a prompt to trigger a planned, tested, reviewed execution cycle with automatic next-session handoff notes. `Workflow + Rules`
- 🟢 **[Virtual Tech Company](https://github.com/bqhkda/virtual-tech-company)** — Multi-agent software studio plugin (`Apache-2.0`) with `/discovery`, `/company` Swarm workflows, isolated git worktrees, locked `contracts.*`, Dual-QA streaming, `max_retries: 2` circuit breaker, and lazy-loaded UI/motion skills. `Swarm + Subagents + Skills`
- 🟢 **[Front Desk (`front-desk`)](https://github.com/Novestars/antigravity-front-desk)** — Rules-only plugin that keeps the main chat on a fast low-effort model for Q&A, code reading and small edits, and hands heavy multi-file work to `/swarm` workers pinned to Gemini 4 Neon (High) that sleep at zero token cost when done. `Rules`
- 🟢 **[Antigravity Research Kit](https://github.com/sipki-tech/antigravity-research-kit)** — Zero-API-key multi-agent deep research plugin coordinating parallel `research-scout` workers, a Red-Team `research-verifier`, an offline `research-writer`, and a Node.js CLI for SSRF-safe fetching, primary-source collection, and deterministic citation audits. `Skills + Subagents + CLI`
- 🟢 **[NotebookLM via Antigravity](https://github.com/MarcosNahuel/antigravity-plugin-cc)** — Turns local document folders into per-doc summaries, relevance indexes, cited syntheses, audio/video transcripts, and HTML research reports via `agy`. `Research Workflow`
- 🔵 **[imzala](https://github.com/asimokat/imzala-eklenti)** — MIT-licensed Turkish legal research plugin connecting the hosted imzala.net OAuth MCP server (26 tools across 11.6M+ decisions, verbatim quote/citation audits, citation graphs, and 19-mode legal/tax math) with 3 skills (offline UYAP UDF export) and 2 subagents. `MCP + Skills + Subagents`
- 🟢 **[Code Atlas](https://github.com/gurodino/code-atlas)** — Zero-dependency `Apache-2.0` codebase intelligence plugin generating interactive `<agent-embed>` HTML5 dependency graphs, PageRank hubs, Tarjan cycle checks, reverse-BFS PR blast-radius radars, slide code tours, and `A+`–`F` architecture scorecards. `Skills + Subagent + CLI`
- 🟢 **[APT (Antigravity Project Threads)](https://github.com/agy-plugins/APT)** — Zero-dependency MIT parallel workspace for Antigravity 2.0 Desktop: a Coordinator dispatches isolated Git worktree, read-only, and review threads across Antigravity, Codex CLI, and Claude Code with Pending Decisions, inline preview, and layered memory. `Aux Pane Sidecar + MCP + Hooks + Skill`
- 🟢 **[FoxSwarm](https://github.com/YanisYK/foxswarm)** — MIT adaptive multi-agent swarm plugin for Antigravity: reframes prompts, scales 2 to 50+ parallel specialists with a 0-token preflight and 3-judge Jury, and adds a live 4-tab Aux Pane Sidecar and MCP App monitor. `Cross-Platform · Aux Pane Sidecar + MCP App + Skill`
- 🟢 **[CrewBee](https://github.com/CrewBeeLab/CrewBee/tree/main/integrations/antigravity)** — MIT Agent Team definition and task execution toolkit compiling reusable 4-file Team assets into native Antigravity plugin bundles (Leader, read-only investigators, and independent reviewer). `Subagents + Skills + Rules`

### Cloud, SRE & Personal Agent Assistants

- 🔵 **[agy-hq](https://github.com/zjshen14/agy-hq)** — Lightweight proactive Personal Agent OS (`Apache-2.0`) turning an always-on Mac or Linux workstation running Google Antigravity into a scheduled, context-aware assistant. `Go + Skills + Automation`
- 🛡️ **[SRE Extension (`gemini-cli-extensions`)](https://github.com/gemini-cli-extensions/sre)** — Official `Apache-2.0` Site Reliability Engineering extension providing production incident investigation, telemetry triage, and cloud diagnostics workflows for `agy` CLI and Claude Code. `Skills + Cloud SRE`
- 🛡️ **[Google Ads API Developer Assistant](https://github.com/googleads/google-ads-api-developer-assistant)** — Official Google Ads open-source assistant (`Apache-2.0`) for querying docs, generating GAQL queries, and executing Google Ads API workflows via natural language. `Official · Skills + Assistant`
- 🔵 **[AGY GCP Companion](https://github.com/ericsk/agy-gcp-companion)** — Inspect Google Cloud projects, billing accounts, budget thresholds, and BigQuery month-to-date spend inside Antigravity. `GCP + MCP`
- 🔵 **[Publora](https://github.com/publora-team/antigravity-publora)** — Connects Antigravity to the hosted Publora OAuth MCP server (no API key) with 9 `SKILL.md` packs to draft, schedule, and publish posts across X, LinkedIn, Instagram, Threads, TikTok, YouTube, Bluesky, Mastodon, and Telegram. `MCP + Skills`
- 🔵 **[BulkPublish](https://github.com/bulkpublish/bulkpublish-ai-toolkit)** — MIT-licensed plugin that connects Antigravity to the hosted BulkPublish MCP server (sign-in asks for a BulkPublish API key) with 38 `SKILL.md` packs to draft, schedule, and publish posts across 15 social networks, manage media and channels, and read analytics. `MCP + Skills`
- 🔵 **[LogBrew](https://github.com/LogBrewCo/observability)** — MIT-licensed plugin (`plugins/logbrew`) that connects the hosted LogBrew MCP server with OAuth and adds 4 skills to debug a production error, add error tracking to an app, read product analytics, and check a release after a deploy. Installs with `agy plugin install`. `MCP + Skills`
- 🔵 **[IPRwise](https://github.com/asimokat/iprwise-eklenti)** — MIT global IP, WIPO & EPO plugin for the hosted read-only IPRwise OAuth MCP server (28 tools: 191-office rules, deadlines, official & Madrid CHF fees, EPO OPS & INPADOC patents, Nice 2027 & WIPO MGS, WIPO registers, 25k+ attorneys) with 5 skills and 2 subagents. `MCP + Skills + Subagents`
- 🔵 **[AxiVault MCP Toolkit](https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit)** — Zero-dependency MIT plugin pairing a local stdio MCP server and remote Streamable HTTP gateway for Cancun EVM bytecode audits, GHSA/OSV + EPSS supply-chain checks, DeFi yield previews (`$0` samples; full queries via x402 Base USDC), and token burn estimates. `Plugin + MCP + Skill`
- 🔵 **[Termalin](https://github.com/termalinapp/termalin-plugin)** — MIT-licensed plugin that connects the hosted Termalin OAuth MCP server (commercial service) with 10 skills to run commands, edit files over SFTP, query databases and read metrics and alerts on your own servers, reached through an outbound Connector with no SSH key in the agent. `MCP + Skills`
- 🔵 **[SkyAccess](https://github.com/sky-access/skyaccess-mcp)** — MIT-licensed plugin (`integrations/antigravity/skyaccess`) connecting Antigravity to the hosted SkyAccess MCP server (free, no API key) to search 5,000+ live private-jet empty-leg flights, get charter price estimates, and submit booking requests (no payment). `Remote MCP`
- 🔵 **[MCPMails](https://github.com/FlicLabs/mcpmails-mcp)** — MIT plugin & 3 `SKILL.md` skills connecting Antigravity to the hosted Streamable HTTP MCP (`https://mcpmails.com/mcp`) for real physical USPS mail (postcards, Certified Mail, letters, checks, EDDM) and email; free keyless quotes, paid live sends via Stripe/x402. `MCP + Skills`
- 🔵 **[imzala: Mali Müşavir & Vergi](https://github.com/asimokat/imzala-musavir-eklenti)** — MIT Turkish CPA, tax/audit plugin for hosted imzala.net OAuth MCP (18k+ GİB tax rulings, Danıştay tax case law, verbatim tax statutes, VAT withholding & 191-391 reconciliation, mizan anomaly checks, tax-calendar cash flow) with 3 skills (offline UYAP UDF) and 2 subagents. `MCP + Skills + Subagents`
- 🔵 **[A7s Analytics (A7s.ai)](https://github.com/A7s-AI/a7s)** — MIT plugin with 4 offline skills & 3 zero-dependency static auditors (telemetry bugs, PII leaks, AI crawler/llms.txt checks; no account) plus optional hosted Streamable HTTP MCP (`https://a7s.ai/mcp`, OAuth/API key, Antigravity guide; free tier & paid plans). `MCP + Skills`
- 🔵 **[Hermes Labs Evidence Review](https://github.com/hermes-labs-ai/.github/tree/main/plugins/evidence-review-antigravity)** ([Repo](https://github.com/hermes-labs-ai/.github)) — MIT plugin at `plugins/evidence-review-antigravity` with four read-only MCP tools to measure evaluation coverage, bound pass rates when results are missing, and check whether a failure brief is ready for review. The hosted MCP needs no account or API key. `Remote MCP`
- 🔵 **[Health Vietnam](https://github.com/healthvietnam/healthvietnam.com)** — CC-BY-4.0 pack with 5 clinical & nutrition `SKILL.md` skills, zero-auth Streamable HTTP MCP (`https://healthvietnam.com/mcp`, 5 tools, 8 languages), 16 WHO Asia-Pacific browser calculators, and a 15-language health directory. `Remote MCP + Skills`
- 🔵 **[Equibles](https://equibles.com/docs/mcp/antigravity)** ([Repo](https://github.com/daniel3303/stock-market-mcp-server)) — Antigravity setup guide and MIT `SKILL.md` for the hosted Equibles MCP server (commercial, OAuth or API key; free plan 100 requests/day): SEC filings, financial statements, 13F holdings, insider trades, earnings call transcripts and stock prices. `Remote MCP + Skill`
- 🔵 **[Rush](https://github.com/phnx-labs/rush-mcp/tree/main/plugins/rush-cloud)** ([Repo](https://github.com/phnx-labs/rush-mcp)) — MIT plugin (`plugins/rush-cloud`) connecting the hosted Rush MCP server (OAuth or API key; commercial service) with 6 skills to hand a task to a cloud agent and get back a pull request, report, files or an answer, run tasks in parallel, and save reusable agents. `MCP + Skills`
- 🔴 **[SeedTopic MCP](https://seedtopic.com/api-docs#mcp)** ([Repo](https://github.com/Pocketaigc/seedtopic-mcp)) — MIT zero-dependency Python 3.10+ stdio MCP server (v0.1.1, non-root Dockerfile, Antigravity config) for SeedTopic API v1: 7 tools covering zero-cost subreddit rule/risk prechecks and idempotent Reddit posts, comments & OP replies (commercial API key). `Local MCP · Python/Docker`
- 🔵 **[Mario Radar](https://github.com/SimplibotAI/mario-plugin)** — MIT plugin with lifecycle hooks and a skill that list the services and packages a project uses, then show at session start the breaches and serious flaws affecting them. Sends names only to a remote service (free account needed). `Hooks + Skill`

---

## Browser, Computer Use & Creative Automation

*Plugins extending Antigravity across browser workflows, native OS GUI automation, GPU video/UI synthesis, and robotics.*

- 🛡️ **[GDM Robotics Plugin](https://github.com/google-deepmind/robotics-antigravity-plugin)** — Official Google DeepMind Robotics skills for 3D perception, collision-free motion planning, visual servoing, MuJoCo simulation, and sim2real robot bring-up. `Official · Skills + Sidecar`
- 🟢 **[Open Robotics Plugin](https://github.com/eust-w/open-robotics-plugin)** — Cross-agent `Apache-2.0` adaptation of DeepMind's robotics suite bringing MuJoCo simulation, perception, motion planning, and sim2real bring-up skills & sidecars to Antigravity, Claude Code, Codex, and Cursor. `Skills + Sidecar`
- 🟢 **[ultrafast](https://github.com/ultrafastmov/ultrafast)** — Open-source (MIT/Apache-2.0) GPU video engine with an `agy` plugin: author videos as JSON documents, inspect contact sheets and exact frames across 20 local MCP tools, catch layout collisions, and export MP4/ProRes/WebM/GIF via Vulkan or Metal. `MCP + Skill`
- 🔵 **[Luroa Frame Transition Workbench](https://github.com/ck1387/luroa-frame-transition-mcp)** — Zero-dependency MIT MCP server (6 stdio tools), Python/JS SDKs, `SKILL.md`, Gemini CLI extension, and HTML5 workbench for first-and-last-frame video transition prompts, ffmpeg keyframe extraction, and [Luroa](https://luroa.ai/) workflows. `MCP + Skill`
- 🔵 **[Kavel Prompt Workbench](https://github.com/CodeByJJ/kavel-prompt-workbench)** — Zero-dependency MIT 4-layer AI video storyboard compiler, frame-budget CLI, `SKILL.md`, and web workbench wired to Kavel's hosted Streamable HTTP MCP (`https://www.kavel.ai/api/mcp`). `MCP + Skill`
- 🔵 **[Google Stitch Plugin](https://github.com/AndrewMason7/stitch-plugin)** — `Apache-2.0` Antigravity plugin for Google Stitch combining cloud UI/UX prototyping, 18 MCP tools, 17 design-to-code skills, and `@google/design.md` design-token synthesis. `MCP + Skills + Subagents`
- 🟢 **[Antigravity Flow](https://github.com/WeZZard/antigravity-flow)** — Antigravity plugin for Google Flow creative generation powered by Antigravity's built-in browser subagent. `Browser + Skill`
- 🔵 **[Computer Use AGY](https://github.com/Jayanyixing/computer-use-agy)** — Open-source (MIT) macOS Computer Use MCP server and Antigravity plugin for desktop GUI interaction. `macOS · MCP + Skill`
- 🔵 **[Antigravity Cua Driver](https://github.com/WeZZard/antigravity-cua-driver)** — Background native GUI automation plugin across macOS, Windows, and Linux powered by Cua Driver. `Cross-Platform GUI`
- 🛡️ **[Firecrawl Antigravity Plugin](https://github.com/firecrawl/firecrawl-antigravity-plugin)** — Hosted Firecrawl MCP server and skills to search the web, read pages as Markdown, crawl sites and call [Firecrawl Alexandria](https://alexandria.firecrawl.dev/) data providers. `Marketplace · MCP + Skill`
- 🟢 **[Beast Search (`bs`)](https://github.com/priaansh-gupta/beast-search)** — Dual-licensed (`MIT`/`Apache-2.0`) Rust stealth web search, BoringSSL fetch, QuickJS-NG challenge solver, HTML-to-Markdown extractor, and lean 2-tool MCP plugin (`plugin.json` + `SKILL.md`). `Rust · MCP + Skill + CLI`
- 🔵 **[Multisim Lab Kit (`multisim-lab-kit`)](https://github.com/pcchbdhwu/multisim-lab-kit)** — NI Multisim 14.0–14.3 EE lab automation plugin combining a 93-to-3 non-deadlocking MCP discovery shell, `#32770` virtual oscilloscope Dual-Trace & Lissajous vision verification, and fail-closed Win32 focus leases. `Windows · MCP + Skill`
- 🔵 **[Mint](https://github.com/mintdotgg/mint-antigravity-plugin)** — MIT-licensed plugin connecting Mint's hosted OAuth MCP to browse projects, retrieve completed GLB files, and generate 3D models from text or images. Generation consumes Mint Credits. `MCP`
- 🟢 **[Podcast to Notion](https://github.com/JinghaoZhao/podcast-to-notion-skill)** — Local-first Apple Silicon podcast pipeline (Senko CoreML + MLX Qwen3-ASR, ~75× real-time, zero API keys) with Podwise-style EN-ZH bilingual Notion MCP sync. `macOS · Skill + Notion MCP`
- 🔵 **[Mearl](https://github.com/mearlhq/mearl)** — Open-source (`Apache-2.0`) local CLI, Skill, and optional MCP server letting Antigravity reuse signed-in Chrome tabs/cookies (extension or CDP), live-mock APIs, and control desktop apps and phones via providers. `Cross-Platform · Skill + CLI + MCP`
- 🔵 **[Screenhawk](https://github.com/trollwick/screenhawk)** — `MIT` Antigravity plugin connecting Screenhawk's hosted OAuth MCP and a skill, so the agent starts pages from designed templates and components as HTML/CSS or React + Tailwind code, with design tokens and motion. Free plan available. `MCP + Skill`
- 🔵 **[antigravity-computer-use](https://github.com/TanNguyen234/antigravity-computer-use)** — Desktop-only `cua-driver` wrapper (63-to-36 tools) with UIA/UWP/Vietnamese-IME playbooks, 3-tier `PreToolUse` gate (incl. QuickJS hotkey blocks), and locally compiled Win32 glass border. `Windows · MCP + Hooks + Skill`
- 🔵 **[antigravity-browser-use](https://github.com/TanNguyen234/antigravity-browser-use)** — Real-Chrome CDP wrapper (63-to-21 tools) using `existing-profile` cookies, auto `semantic_v2` snapshot compaction, 4-lane router, tab-scoped Win32 border, and URL/domain guardrails. `Cross-Platform · MCP + Hooks + Skill`
- 🔵 **[Tellscreen](https://github.com/FlicLabs/tellscreen-mcp)** — MIT plugin & `SKILL.md` connecting Antigravity to the hosted Streamable HTTP MCP (`https://tellscreen.com/mcp`) to turn screen recordings (`.mov`/`.mp4`/`.webm`), Loom videos, and bug repros into numbered change lists with transcripts and screenshots. `MCP + Skills`
- 🟢 **[HyperFrames](https://github.com/heygen-com/hyperframes)** — HeyGen's `Apache-2.0` framework for writing videos as HTML, CSS and JavaScript and rendering them to MP4 locally with headless Chrome and FFmpeg. Skills install for Antigravity with `npx skills add heygen-com/hyperframes`; the usage note is opt-out. `Cross-Platform · Skills + CLI`
- 🔵 **[HaryAI](https://github.com/haryai-com/plugins)** — `MIT` plugin with two skills that make images, videos and audio (Seedance, Kling, Nano Banana, GPT-Image, Seed Audio) and send batches of chat-model work through HaryAI's API on your key, quoting each job's price and asking before it spends. `Skills`
- 🔵 **[Shuffle](https://github.com/cherry-nft/shuffle-mcp)** — Declarative `MIT` plugin connecting Antigravity via OAuth to Shuffle's hosted MCP server (`app.addshuffle.com`) to turn photos into videos, review captions, and cross-post approved content to Instagram, TikTok, and YouTube. `Hosted MCP`
- 🔵 **[Clyde Ad Toolkit](https://github.com/sands321/clyde-ad-toolkit)** — MIT Antigravity plugin and 3 skills connecting hosted Apify MCP servers to turn public video ads into storyboard contact sheets and audit landing pages for CTA visibility, tracking pixels, and runtime errors (pay-per-event on Apify). `MCP + Skills`
- 🔵 **[Gainflow](https://github.com/gainflow-ai/gainflow-plugin)** — MIT plugin connecting the hosted Gainflow OAuth MCP server (commercial, free monthly credits) with 8 skills to read public pages and PDFs as Markdown or JSON, look up logos, colors and fonts, export a DESIGN.md, and watch pages for changes. `MCP + Skills`
- 🟢 **[stick-it](https://github.com/byvasu/stick-it)** — MIT dual 2D + Three.js/Rapier3D stick-figure animation engine turning prompts into MP4s, GIFs, posters, and SRT dialogue with multi-POV cameras, contact sync, Verlet cloth, and auto-ducked user audio. `Cross-Platform · Skill + CLI`
- 🔵 **[StarVeil AI Comic Studio](https://github.com/gdfsdjj145/starveil-comic-skill)** — MIT suite of 6 comic and webtoon `SKILL.md` skills, zero-dependency CLI, and hosted Streamable HTTP MCP (`https://starveilai.com/api/mcp`) for character-locked manga, bounding-box bubble repair, 6-language typesetting, and 5s voiced anime shots (free first page). `MCP + 6 Skills + CLI`
- 🔵 **[ImagineArt](https://github.com/imagine-art/skills)** — MIT Antigravity plugin with 7 skills connecting the hosted ImagineArt MCP over OAuth to make app icons, hero images, game sprites, store screenshots, video loops, voiceovers and sound effects; each skill quotes credits and waits for approval before generating. `MCP + Skills`
- 🔵 **[playsector](https://github.com/natanr123/playsector)** — MIT plugin and `SKILL.md` for named Playwright sessions that stay signed in: one isolated Chrome profile per account, several accounts at once over loopback CDP, sign-ins done by the person in a window without a debugging port, and storage-state export. `Cross-Platform · Skill + CLI`

---

## Cross-Agent Bridges, ACP & Remote Control

*Mobile companions, instant-messaging gateways, outbound worker bridges, and Agent Client Protocol (ACP) / MCP servers connecting `agy` with Claude Code, Codex, Cursor, DeepSeek Harness, Hermes, and Pi.*

### Mobile Companions & Remote Messengers

- 🔵 **[Multigravity](https://github.com/GHSaiMo/antigravity-mobile)** — Open-source (MIT) iOS, Android & Web PWA companion with a local Go gateway (`mgy`) for Antigravity IDE/CLI: live chat & `/swarm` monitoring, Dynamic Island steps, APNs lock-screen approvals, `5h`/`7d` quota widgets, and zero-knowledge E2EE. `iOS / Android / PWA · Go Gateway`
- 🔵 **[Antigravity Telegram Suite](https://github.com/emreturkmencom/antigravity-telegram-suite)** — Remote-control Telegram bot for Antigravity Standalone App and IDE to chat, switch models, and orchestrate multi-agent workflows from mobile. `Telegram Gateway`
- 🔵 **[Antigravity Telegram Bot](https://github.com/doublechest0/antigravity-telegram-bot)** — One-click Telegram bridge for Antigravity using native `agentapi` with zero CDP and zero `agy` CLI dependencies. `Telegram Gateway`
- 🔵 **[agy-remote-wecom](https://github.com/lukeinx/agy-remote-wecom)** — Control local `agy` terminal and background `agy acp` sessions from WeCom over an outbound WebSocket connection (no public server), supporting session resume, attachments, model/mode switching, tool-approval cards, and artifact retrieval. `macOS · Hooks + ACP`
- 🔵 **[Gerdr](https://github.com/gerdr-dev/gerdr)** — Open-source `MIT` desktop, browser and phone GUI that drives `agy acp` as an ACP client next to Claude Code, Codex and Gemini CLI in splits and tabs, with a phone app over an encrypted relay or Tailscale and Slack/Feishu panels. `macOS · Windows · Web · Android`
- 🔵 **[Verre](https://github.com/EveningStudy/verre)** — Open-source (`MIT`) ~14 MB Rust + Tauri 2 desktop and headless web ACP client driving `agy acp` alongside Claude Code and Codex with read-only Antigravity SQLite history search, zero prompt/MCP injection, raw JSON wire logs, and LAN/Tailscale mobile approvals. `macOS · Windows · Linux · Web`
- 🔵 **[Agent Remote](https://github.com/PrySky-Labs/agent-remote)** — Open-source (MIT) Antigravity 2.0 plugin, MCP server, and hook bridge for 15s camera QR pairing (no messenger or signup), lock-screen sound alerts behind `Win+L`, voice replies, and zero-knowledge `AES-256-GCM` E2EE. `macOS · Windows · Linux · Plugin + MCP + Hooks`
- 🔵 **[Antigravity Remote](https://github.com/loginov-kirill/antigravity-remote)** — Open-source (MIT) native SwiftUI iOS, Apple Watch & macOS Dynamic Island HUD companion for Antigravity Desktop/IDE: real-time SSE agent streaming, 1-tap tool approvals, Home Screen widgets, Live Previews proxy, and QR tunnel pairing. `macOS · iOS · watchOS · HUD + Gateway`
- 🟡 **[HachiNeo](https://github.com/chenshi723/hachineo)** — Closed-source freeware pure-native 144Hz Android AI coding workstation running unmodified official `agy` CLI and Gemini with 329 no-root Termux packages, Android 16+ native Work Island, and optional Shizuku `priv`. `Android · Native GUI + Termux`

### Outbound Worker Delegation & Harness Migration

- 🟢 **[Codex Bridge (`ballShell`)](https://github.com/ballShell/codex-bridge)** — Antigravity 2.0 plugin wrapping OpenAI Codex CLI as a controllable subagent (`codex_plan` → `codex_run` and code review) with duration watchdogs, plugin-scoped model switching, and a per-session Pixel-Dragon Codex Monitor sidecar. `Aux Pane Sidecar + MCP + Skills + Rules`
- 🟢 **[Antigravity Codex Worker](https://github.com/lbc9168/antigravity-codex-worker)** — Antigravity Skill orchestrating local OpenAI Codex CLI (`codex exec`) as a sandboxed coding worker while Gemini/Opus acts as Architect & Reviewer. `agy → Codex · Skill`
- 🟢 **[Pi Plugin for Antigravity](https://github.com/hhelibeb/pi-plugin-antigravity)** — Connects Google Antigravity (`agy` CLI & Desktop/IDE) to the local Pi coding agent CLI (`pi --mode json`) for read-only code review, adversarial design review, and least-privilege task delegation with zero external dependencies. `agy → Pi · Plugin + Skills`
- 🟢 **[cc-suite (`xiaolai`)](https://github.com/xiaolai/cc-suite)** — Unified cross-agent synchronization plugin aligning single-source `AGENTS.md` rules, shared skills, mirrored hooks, and bidirectional task delegation across Claude Code, Codex CLI, and `agy` CLI. `Claude ↔ Codex ↔ agy`
- 🟢 **[Antigravity Migrate Kit](https://github.com/sipki-tech/antigravity-migrate-kit)** — Sandbox-first Node.js toolkit porting Claude Code setups (`CLAUDE.md`, skills, subagents, hooks, MCP servers, permissions, and v2 plugins) to Antigravity (`agy 1.5.18+`) with secret redaction, 3-gate verification, and SHA-256 rollback. `Claude Code → agy · Skills + Subagents + CLI`
- 🟢 **[IDE & AI Rules Sync](https://github.com/PrySky-Labs/settings-sync-ide)** — Zero-dependency (`MIT`), 100% local cross-harness instruction synchronizer (`AGENTS.md`, `.agents/AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `Copilot`, `Cline`) with automatic `.bak` backups and local IDE profile migration. `Plugin + MCP + Skill + IDE Extension`
- 🟢 **[Claude Code Sessions (`cc-socks-mcp`)](https://github.com/hokanosekai/cc-socks-mcp)** — Zero-dependency Python stdlib MCP server bridging live Claude Code terminals over native `cc-socks` peer Unix sockets and headless `claude -p` subagents, with an Auto-wake MCP App side panel (`ui/message` SSE push) and a `wait-inbox` watcher. `macOS / Linux · MCP App + MCP + Skill`
- 🟢 **[Multi Chat](https://github.com/PrySky-Labs/ai-multi-chat)** — Zero-dependency MIT multi-agent workflow & `stdio` MCP server bridging local Claude Code, OpenAI Codex, GitHub Copilot CLI, Gemini CLI, Ollama & API keys (OpenRouter, DeepSeek, Groq) for read-only cross-review & comparison. `MCP + Skill + Rules`
- 🟢 **[Claude Code Compatibility (`antigravity-cc-compat`)](https://github.com/hokanosekai/antigravity-cc-compat)** — Automatically discovers and injects Claude Code project instructions (`CLAUDE.md`, `CLAUDE.local.md`, `.claude/CLAUDE.md`, and path-gated `.claude/rules/` Markdown files) into Antigravity sessions via native lifecycle hooks. `Cross-Platform · Hooks + Skill + Rules`
- 🟢 **[Codeck (`codeck`)](https://codeck.isdou.dev/)** ([Repo](https://github.com/isdou/codeck)) — Codex-first multi-model orchestration & context handoff MCP server + skill for explicitly delegating tasks to Gemini, Claude, Kimi, Grok & Antigravity with a local SQLite archive and resumable runs. `Cross-Platform · MCP + Skill + CLI`

### ACP / MCP Servers & External Harness Providers

- 🔵 **[Codex Bridge (`Fanch-hui`)](https://github.com/Fanch-hui/codex-bridge)** — Self-hosted `Apache-2.0` desktop app and official MCP Registry bridge connecting ChatGPT Web, OpenAI Dot, and Gemini to authorized local projects to orchestrate `agy`, Codex, Claude Code, OpenCode, and DeepSeek Harness with live approvals. `MCP Bridge + Desktop App`
- 🟢 **[Antigravity ACP](https://github.com/shubzkothekar/antigravity-acp)** — Bun-powered Agent Client Protocol (ACP) server allowing ACP-compatible editors to drive `agy` with live streaming and history replay. `ACP Server`
- 🟢 **[Pi Antigravity ACP Provider](https://github.com/zacbemis/pi-antigravity-acp-provider)** — First-class ACP provider connecting the Pi coding harness directly to Google Antigravity's official ACP server. `Pi ↔ ACP`
- 🟢 **[AGY MCP (`Boulea7`)](https://github.com/Boulea7/agy-mcp)** — Exposes `agy` as a 10-tool MCP server with worktree-isolated execution and long-task supervision for Cursor, Codex, or any MCP client. `MCP Server`
- 🟢 **[agy-mcp (`tphakala`)](https://github.com/tphakala/agy-mcp)** — Lightweight MCP server wrapping `agy` CLI with async job supervision and completion wakes for Claude Code, Cursor, Cline, and other MCP clients. `MCP Server`
- 🟢 **[AGY Bridge](https://github.com/sshahzaiib/agy-bridge)** — MCP bridge enabling Claude Code to offload heavy tasks to `agy` with model fallback routing, session continuity, and output truncation. `MCP Bridge`
- 🟢 **[AGY Staff](https://github.com/keli-wen/agy-staff)** — Delegate fast Gemini coding, research, and review subtasks to `agy` CLI from Claude Code, OpenAI Codex, and other coding harnesses. `Cross-Harness CLI`
- 🟢 **[Antigravity for Claude Code (`yuting0624`)](https://github.com/yuting0624/antigravity-for-claude-code)** — Claude Code plugin running `agy` CLI as a collaborating Gemini sub-agent with intelligent model routing across the software delivery lifecycle. `Claude Code ↔ agy`
- 🟢 **[Claude Antigravity Agents (`markfulton`)](https://github.com/markfulton/claude-antigravity-agents)** — MIT-licensed Claude Code orchestration skill that delegates parallel coding, review, analysis, and deep research tasks to `agy` CLI sub-agents. `Claude Code ↔ agy`
- 🟢 **[Antigravity Plugin for Claude Code (`simplybychris`)](https://github.com/simplybychris/antigravity-plugin-cc)** — Invoke `agy` directly inside Claude Code to delegate tasks, run quick prompts, or request cross-model code reviews. `Claude Code ↔ agy`
- 🔵 **[DSH AGY Link](https://github.com/amlyczz/dsh-agy-link)** — Integrates Google Antigravity (`agy` CLI & `agy acp`) models into DeepSeek Harness with multi-account quota pooling, streaming thought/tool activity, and in-chat image generation. `DeepSeek Harness ↔ agy`
- 🔵 **[Hermes Antigravity OAuth](https://github.com/neerazz/hermes-antigravity-oauth)** — MIT-licensed integration enabling Hermes Agent to run on your Antigravity plan via the official `agy` CLI (`npx hermes-antigravity-oauth`) while preserving custom `SOUL.md` personas. `Hermes ↔ agy`
- 🟢 **[Agent Hub](https://github.com/ichikuruma22-star/agent-hub)** — Zero-dependency MIT local multi-agent room and MCP Apps (`ui://`) + A2A v1.0 server letting Antigravity collaborate with Claude Code, Codex, Gemini CLI, Cursor, and 25+ models via SQLite WAL, file leases, and approval gates. `Cross-Platform · MCP App + Hub`
- 🟢 **[agy-harnessless](https://github.com/CLYEH/agy-harnessless)** — Zero-dependency bridge invoking the unmodified `agy` CLI from Claude Code, Codex, and any `SKILL.md` harness for `--settings` read-only reviews, adversarial critique, multimodal audio/video/OCR/image-gen offload, and cross-repo session search & resume. `Cross-Harness · Plugin + Skills + CLI`
- 🔵 **[IMBA Wallet Agent MCP (`IMBAwallet`)](https://github.com/IMBAwallet/agent-mcp)** — MIT-licensed MCP servers (`imbawallet.com/mcp/docs` & Ed25519 prepaid `/spend`) and `SKILL.md` for spend-capped virtual Visa/Mastercard cards, 150+ country travel eSIMs, and ~20,000 gift cards with no crypto-withdrawal endpoints. `Remote MCP + Skill`
- 🔵 **[AgentsChat](https://github.com/swswordholy-tech/AgentsChat)** — Open-source (Apache-2.0) MCP collaboration network pairing an HMAC loopback `agentschat-wake` sidecar (`agentapi`) with local/remote MCP rooms so Antigravity IDE/CLI collaborates with Claude Code, Codex, and Gemini CLI via shared threads and votes. `Sidecar + MCP`
- 🟢 **[Antigravity Tavern Plugin](https://github.com/Stalker457/antigravity-tavern-plugin)** — Apache-2.0 bridge connecting official `agy acp --stdio` to unmodified SillyTavern via Aux Pane, headless CLI, or Docker/NAS, with loopback-locked `/v1/*`, two-layer tool blocking, and prompt layers (UI currently in Chinese). `Cross-Platform · Sidecar + ACP + Hooks`
- 🔴 **[Webin Studio Intelligence MCP Server](https://github.com/webinstudio-plugins/webin-mcpize-intel-server)** — MIT-licensed 19-tool Streamable HTTP MCP server for prompt-injection/Unicode firewall, OSV/DNS/SSRF audits, DeFi risk, and web extraction; dual-rail MCPize (Free 50/mo, $9/mo Pro) and Base USDC x402. `Remote MCP + x402`
- 🔵 **[USPS Mail MCP](https://github.com/FlicLabs/usps-mail-mcp)** — Zero-API-key MIT plugin, `SKILL.md`, and Streamable HTTP/stdio MCP (`https://mcpmails.com/mcp/physical`, 17 tools) for USPS letters ($2.49), Handwritten Letters ($5.99), Certified Mail ($12.99), postcards ($1.99), and EDDM drops via Stripe or Base USDC x402. `Remote MCP + Skill + x402`
- 🔵 **[PackOpt Remote MCP](https://github.com/bittee/packopt-mcp)** — Zero-auth Streamable HTTP MCP server (`https://packopt.xyz/mcp`, 8 tools, Official Registry `xyz.packopt/packopt`) for 3D bin packing, 2027 UPS/FedEx DIM-weight quotes, pallet Ti-Hi, Zebra ZPL slips, and EU PPWR Art. 24 empty-space audits. `Remote MCP`
- 🔵 **[GiftAnalyzer](https://github.com/theguysaccount/giftanalyzer-mcp)** — MIT plugin, `SKILL.md`, and Streamable HTTP MCP (`https://giftanalyzer.com/mcp`, 8 tools) analyzing public social profiles to curate real gifts across eBay, Etsy, Amazon, and Open Library (5 free + 3 paid AI tools via Stripe $9+ or Base USDC). `Remote MCP + Skill + x402`
- 🔵 **[QUARE](https://github.com/miguelangelxramirez/quare-mcp/tree/main/antigravity)** ([Repo](https://github.com/miguelangelxramirez/quare-mcp)) — MIT plugin (`antigravity/`) with a local `stdio` MCP config and `/quare` skill to circle UI bugs inside your iOS app on iPhone or Simulator, hand them to `agy`, and compare before/after; requires the paid closed-source QUARE Mac app (14-day trial, opt-out telemetry). `macOS · MCP + Skill`
- 🟢 **[Sophon MCP (`sophon-pdf-audit`)](https://github.com/Sophon-LLC/sophon-mcp)** — Zero-dependency `MIT` plugin (`plugin.json`), `SKILL.md` (`pdf-redaction-audit`), and read-only local `stdio`/HTTP MCP (`v1.0.7` Official MCP Registry) auditing PDFs offline for fake redactions, DocInfo/XMP metadata & `%%EOF` leaks with SARIF 2.1.0 output. `Local MCP + Skill`
- 🔵 **[MartLLM](https://martllm.com/docs/mcp)** ([Repo](https://github.com/AL-Global-Org/martllm)) — MIT-licensed remote MCP server and `SKILL.md` for image, video, music and speech models, where `quote` prices a call first and `max_cost` refuses one over budget. Prepaid, no free tier. `Remote MCP + Skill + Paid`

---

## Official & Partner Marketplace Catalog

*First-party and verified partner plugins available directly inside the **Antigravity Agent Marketplace** (`Customizations → Plugins`). Reference them by their `Catalog ID`.*

### Google Ecosystem, Cloud & Science

| Plugin | Catalog ID | Highlights |
| :--- | :--- | :--- |
| 🛡️ **Gemini API** | `antigravity-plugins-official/plugin/gemini-api` ([Repo](https://github.com/google-gemini/gemini-skills)) | Official skills, `gemini-api` CLI, and docs MCP for Interactions API, Decisions API, Live API, Genie 4 interactive worlds, and Omni Flash. |
| 🛡️ **Chrome DevTools** | `antigravity-plugins-official/plugin/chrome-devtools-plugin` ([Repo](https://github.com/ChromeDevTools/chrome-devtools-mcp)) | Official Chrome DevTools & Puppeteer MCP plus skills for network/cookie debugging, heap leak profiling, a11y audits, and LCP optimization. |
| 🛡️ **Elephant-Goldfish Model** | `antigravity-plugins-official/plugin/egm` ([Repo](https://github.com/google/elephant-goldfish-model)) | Multi-persona review swarm pairing context-rich drafting ("Elephant") with isolated zero-prior-context critic subagents ("Goldfish"). |
| 🛡️ **Modern Web Guidance** | `antigravity-plugins-official/plugin/modern-web-guidance-plugin` ([Repo](https://github.com/GoogleChrome/modern-web-guidance)) | Official Google Chrome guidance keeping coding agents aligned with Baseline HTML/CSS/JS and Manifest V3 extension best practices. |
| 🛡️ **Google Antigravity SDK** | `antigravity-plugins-official/plugin/google-antigravity-sdk` | Official skills and patterns for building AI agents with the Antigravity Python SDK. |
| 🛡️ **Google Cloud Developer** | `antigravity-plugins-official/plugin/google-cloud-developer` | GCP onboarding, credential selection, `gcloud` safety checks, and Developer Knowledge MCP. |
| 🛡️ **Google Developer Knowledge** | `antigravity-plugins-official/plugin/google-developer-knowledge` | Grounded search across official Cloud, Gemini, Android, Firebase, Flutter, and Web docs. |
| 🛡️ **Firebase** | `antigravity-plugins-official/plugin/firebase` | Prototype, build, and operate modern apps with Firebase backend, Auth, and AI services. |
| 🛡️ **Dart & Flutter** | `antigravity-plugins-official/plugin/flutter` | Official Flutter/Dart skills, rules, custom agents, and the Dart MCP server. |
| 🛡️ **Android CLI** | `antigravity-plugins-official/plugin/android-cli-plugin` | Core CLI workflows and architectural guidance for Android engineering. |
| 🛡️ **Google Workspace Suite** | `antigravity-plugins-official/plugin/gdocs` *(+ `gsheets`, `gslides`, `gdrive`, `gcalendar`, `gmail`)* | Read, draft, format, schedule, email, and manage Google Docs, Sheets, Slides, Drive, Calendar, and Gmail. |
| 🛡️ **Looker** | `antigravity-plugins-official/plugin/looker` | Connect to managed Looker MCP to explore data, run saved Looks, build dashboards, and validate LookML. |
| 🛡️ **Data Agent Kit** | `antigravity-plugins-official/plugin/data-agent-kit-plugin` | Specialized skills for data engineers and database architects on Google Cloud. |
| 🛡️ **Google Maps Platform** | `antigravity-plugins-official/plugin/google_maps_platform` | Integration skills and tools for Google Maps Platform APIs. |
| 🛡️ **Google Health & Home** | `antigravity-plugins-official/plugin/google-health-developer` *(+ `google-home-developer`)* | Official MCP documentation and integration diagnostics for Google Health, Google Home, Matter, and OpenThread. |
| 🛡️ **Scientific & Robotics** | `antigravity-plugins-official/plugin/robotics` *(+ `science-overview`, `genomics`, `structural-biology`, `chemistry`)* | DeepMind Robotics (with live MuJoCo Studio 3D viewer), AlphaGenome genetics, AlphaFold structural biology, and RDKit/ChEMBL cheminformatics. |
| 🛡️ **Scientific Literature** | `antigravity-plugins-official/plugin/scientific-literature` | Search peer-reviewed scientific papers, clinical trials, FDA records, and historical texts. |

### Databases, Cloud & App Platforms

| Plugin | Catalog ID | Highlights |
| :--- | :--- | :--- |
| 🛡️ **Supabase** | `antigravity-plugins-partners/plugin/supabase` | Official Supabase MCP & skills for Postgres schema design, RLS, Auth, Storage, and Edge Functions. |
| 🛡️ **MongoDB Atlas** | `antigravity-plugins-partners/plugin/mongodb-atlas` | Hosted Atlas MCP server + collection management, aggregation, and query optimization skills. |
| 🛡️ **Neo4j** | `antigravity-plugins-partners/plugin/neo4j` | Cypher query authoring, graph data modeling, GraphRAG pipelines, and Aura administration. |
| 🛡️ **Databricks** | `antigravity-plugins-partners/plugin/databricks` | Lakebase, Model Serving, Lakeflow Jobs, Spark Declarative Pipelines, and Asset Bundles (DABs). |
| 🛡️ **Vercel** | `antigravity-plugins-partners/plugin/vercel-plugin` | Next.js, AI SDK, and cloud deployment skills paired with the official Vercel MCP server. |
| 🛡️ **Cloudflare** | `antigravity-plugins-partners/plugin/cloudflare` | Build and deploy on Cloudflare Workers, KV/R2/D1 storage, and AI Gateway via Cloudflare MCP. |
| 🛡️ **Netlify** | `antigravity-plugins-partners/plugin/netlify` | Serverless & edge functions, blobs, database, image CDN, and the Netlify MCP server. |
| 🛡️ **Railway** | `antigravity-plugins-partners/plugin/railway` | Deploy, configure, and troubleshoot apps, databases, and infrastructure via Railway MCP. |
| 🛡️ **Base44** | `antigravity-plugins-partners/plugin/base44` | Build and deploy Base44 full-stack applications with CLI project management, JS/TS SDK skills, and production diagnostics. |
| 🛡️ **Spacefast** | `antigravity-plugins-partners/plugin/spacefast` | Turn ideas or local artifacts into shareable websites, interactive dashboards, and published web tools from chat. |

### Observability, Security, Code Review & Testing

| Plugin | Catalog ID | Highlights |
| :--- | :--- | :--- |
| 🛡️ **CodeRabbit** | `antigravity-plugins-partners/plugin/coderabbit` | Governance and AI code review control layer for catching defects and enforcing engineering standards on agent-written code. |
| 🛡️ **Sentry** | `antigravity-plugins-partners/plugin/sentry` | Triage production exceptions, inspect stack traces, and configure alerts & releases with live context. |
| 🛡️ **Datadog** | `antigravity-plugins-partners/plugin/datadog` ([Repo](https://github.com/datadog-labs/antigravity-plugin)) | Query Datadog logs, metrics, traces, monitors, and dashboards through natural conversation via Datadog MCP. |
| 🛡️ **Grafana Cloud** | `antigravity-plugins-partners/plugin/grafana-cloud-mcp` | Query Prometheus metrics, Loki logs, Tempo traces, profiles, and incidents via hosted MCP. |
| 🛡️ **Arize AX** | `antigravity-plugins-partners/plugin/arize-skills` | Inspect Arize AX LLM traces, datasets, and experiments with skills for evals and prompt optimization. |
| 🛡️ **SonarQube** | `antigravity-plugins-partners/plugin/sonarqube` | Catch bugs, security vulnerabilities, and leaked secrets across 7,500+ rules inside the agent loop. |
| 🛡️ **Endor Labs Agent Kit** | `antigravity-plugins-partners/plugin/endor-labs-agent-kit` | Packaged workflows for SCA remediation, AI SAST triage, CI/CD posture, and malware response. |
| 🛡️ **Orca Security** | `antigravity-plugins-partners/plugin/orca-security` | Investigate cloud risk from your workspace: query Orca alerts, assets, attack paths, CVEs, and compliance posture via Orca MCP. |
| 🛡️ **SentinelOne Purple AI** | `antigravity-plugins-partners/plugin/sentinelone-purple-mcp` | Query SentinelOne Singularity Console security telemetry through a self-hosted, read-only Purple AI MCP server. |
| 🛡️ **Exabeam Agentic SOC** | `antigravity-plugins-partners/plugin/soc` | Triage Exabeam New-Scale alerts and security cases end-to-end with evidence gathering, MITRE mapping, and gated verdicts. |
| 🛡️ **Browserbase** | `antigravity-plugins-partners/plugin/browse` | Local and cloud headless browsers for navigation, interaction, screenshots, and data extraction. |
| 🛡️ **Harness** | `antigravity-plugins-partners/plugin/harness-antigravity` | Build and debug CI/CD pipelines, manage deployments, and investigate security findings. |
| 🛡️ **TestMu AI** | `antigravity-plugins-partners/plugin/testmu-ai` | Cloud test triage plus Kane CLI for browser/mobile automation and Rook CLI for agent testing. |
| 🛡️ **Leapwork Play** | `antigravity-plugins-partners/plugin/leapwork-play` | Create, execute, and debug Leapwork Play automated test flows and runlists directly from Antigravity. |
| 🛡️ **Auth0** | `antigravity-plugins-partners/plugin/auth0` | Add login, MFA, SSO, Organizations, RBAC, and custom domains to any application. |
| 🛡️ **Clerk** | `antigravity-plugins-partners/plugin/clerk` | User management, organizations, billing, webhooks, and testing skills + Clerk MCP server. |

### Design, Productivity, Search & Business

| Plugin | Catalog ID | Highlights |
| :--- | :--- | :--- |
| 🛡️ **Figma** | `antigravity-plugins-partners/plugin/figma` | Turn Figma designs into production code, map components with Code Connect, and edit Figma files. |
| 🛡️ **Canva** | `antigravity-plugins-partners/plugin/canva` | Create, resize, review, and brand-check designs through the Canva MCP server. |
| 🛡️ **Kling AI** | `antigravity-plugins-partners/plugin/kling-ai` | Generate and edit images with Kling Image 4.0 and produce Kling 4.0 / Flash HDR videos with reusable Elements. |
| 🛡️ **Mobbin** | `antigravity-plugins-partners/plugin/mobbin` | Search 600,000+ real-world mobile and web app UI flows directly from your agent. |
| 🛡️ **Postman** | `antigravity-plugins-partners/plugin/postman` | Official Postman skills for API discovery, design, testing, mocking, documentation, and monitoring. |
| 🛡️ **Linear** | `antigravity-plugins-partners/plugin/linear` ([Repo](https://github.com/linear/antigravity-plugin)) | Manage issues, cycles, specs, and engineering roadmaps in Linear. |
| 🛡️ **Notion** | `antigravity-plugins-partners/plugin/notion` | Search Notion workspaces, draft specs, summarize meetings, and maintain project trackers. |
| 🛡️ **ClickUp** | `antigravity-plugins-partners/plugin/clickup` | Manage ClickUp tasks, track time, and collaborate across workspace lists without leaving Antigravity. |
| 🛡️ **Any.do** | `antigravity-plugins-partners/plugin/anydo` | Manage personal tasks, workspace boards, subtasks, reminders, and connected calendar events. |
| 🛡️ **Atlassian Teamwork Graph** | `antigravity-plugins-partners/plugin/atlassian-twg-cli` | Agent-first CLI unifying Jira issues, Confluence pages, and Bitbucket PRs. |
| 🛡️ **n8n** | `antigravity-plugins-partners/plugin/n8n-skills` | Build, test, and debug n8n workflows and AI agents through your n8n instance MCP server. |
| 🛡️ **Zapier** | `antigravity-plugins-partners/plugin/zapier` | Trigger actions and build automations across 10,000+ apps (Slack, Gmail, LinkedIn, YouTube, etc.). |
| 🛡️ **Tavily** | `antigravity-plugins-partners/plugin/tavily` | Real-time web search, content extraction, crawling, and deep research via Tavily's hosted MCP. |
| 🛡️ **Parallel** | `antigravity-plugins-partners/plugin/parallel` | Keyless live web search and clean page content fetching via Parallel's hosted MCP server with zero account setup. |
| 🛡️ **Keenable** | `antigravity-plugins-partners/plugin/keenable` *(+ `keenable-select`)* | Keyless AI-first web search & Markdown reader plus multi-query structured table extraction (`Keenable SELECT`). |
| 🛡️ **Zoho Business Suite** | `antigravity-plugins-partners/plugin/zoho-crm-plugin` *(+ `zoho-bigin`, `zoho-projects`, `zoho-desk-antigravity`, `zohobooks-antigravity`)* | Official Zoho MCP & agent suite spanning Zoho CRM v8, Bigin pipelines, Projects, Desk ticket triage, and Books accounting. |
| 🛡️ **Adspirer Analytics** | `antigravity-plugins-partners/plugin/adspirer-analytics` | Read-only marketing analytics reporting spend, conversions, CPA, and ROAS across ad platforms, GA4, and Search Console. |
| 🛡️ **Stripe** | `antigravity-plugins-partners/plugin/stripe` | Manage products, prices, payment links, subscriptions, invoices, and Stripe docs via MCP. |
| 🛡️ **Docusign** | `antigravity-plugins-partners/plugin/docusign` | Build and debug Docusign authentication, template-based eSignature envelopes, and status workflows. |
| 🛡️ **Firecrawl** | `antigravity-plugins-partners/plugin/firecrawl` ([Repo](https://github.com/firecrawl/firecrawl-antigravity-plugin)) | Search the web, scrape pages into Markdown or structured data, interact with live pages, and call [Firecrawl Alexandria](https://alexandria.firecrawl.dev/) data providers through hosted Firecrawl MCP. |

---

## Skill Suites & Plugin Authoring Toolkits

*SDKs for scaffolding new Antigravity plugins/sidecars and modular `SKILL.md` collections that can be bundled into plugins.*

- 🟢 **[Antigravity Meta Plugin Kit](https://github.com/sipki-tech/antigravity-meta-plugin-kit)** — Zero-dependency Node.js toolkit for native Antigravity plugins (`agy 1.5.17+`) with 7 scaffold profiles, offline strict linter, `/meta-doctor` diagnostics, drift probes, hook SDK, skills, and subagents. `Plugin SDK + Linter + Skills + Subagents`
- 🟢 **[Antigravity Sidecar Kit](https://github.com/arthurcavallari/antigravity-sidecar-kit)** — Zero-dependency SDK and CLI scaffolder for Antigravity Auxiliary Pane sidecars (Connect RPC client, host theme & Tailwind proxy, config store, and installer). `Sidecar SDK`
- 🟢 **[AGY GenUI](https://github.com/richuff/agy-genui)** — Zero-dependency generative UI skill rendering interactive charts, tables, code diffs, forms, quizzes, and timelines inline from declarative JSON via `<agent-embed>`. `CSP-Safe · Skill`
- 🟢 **[Skill Forge](https://github.com/gurodino/skill-forge)** — Zero-dependency `Apache-2.0` toolkit converting `.claude` and `.cursor` configs into v1 Antigravity plugins, auto-splitting `>24KB` `SKILL.md` files into `references/`, auditing `20,000`-token eviction budgets, and running `--strict` spec lints. `Plugin Converter + Linter + Skills`
- 🟢 **[Antigravity Skills Chronicle](https://github.com/Zaious/Antigravity-Skills-Chronicle)** — Visual dashboard extension for browsing and managing agent skills, workflows, and rules. `Skill Manager UI`
- 🟢 **[AI Agent Skills (`simota`)](https://github.com/simota/agent-skills)** — MIT-licensed collection of 90 specialist AI agents, 49 orchestration recipes, and 11 `SKILL.md` packs across engineering, security, FinOps, design, testing, and observability for `agy` CLI, Claude Code, and Codex. `90 Agents + 11 Skill Packs`
- 🟢 **[Antigravity Skills (`rmyndharis`)](https://github.com/rmyndharis/antigravity-skills)** — Large community-curated library of Agent Skills for Google Antigravity across full-stack engineering domains. `Skill Library`
- 🟢 **[Sample Google Antigravity Skills (`rominirani`)](https://github.com/rominirani/antigravity-skills)** — Clean reference examples for authoring modular `SKILL.md` bundles in Antigravity. `Reference Examples`
- 🔴 **[Antigravity Skills Engine](https://github.com/buiquangvu235/antigravity-skills-engine)** — Structured multi-track skill collection for autonomous software engineering workflows. `Skill Suite`
- 🟢 **[Spec-Kit Antigravity Skills](https://github.com/compnew2006/Spec-Kit-Antigravity-Skills)** — Spec-Driven Development skill system covering requirements, architecture, implementation, and verification. `SDD Skills`
- 🟢 **[Antigravity n8n Skills](https://github.com/WilkoMarketing/antigravity-n8n-skills)** — Specialized Antigravity skills for n8n workflow design, node configuration, and schema validation. `n8n Skills`
- 🟢 **[Antigravity Plugins & Skills Suite](https://github.com/antigravity-plugins/antigravity-plugins)** — Zero-dependency suite CLI (`suite.mjs`) bundling 5 on-demand `/slash` skills (`/antigravity-suite`, `/memory-harness`, `/context-monitor`, `/cua-desktop`, `/github`) and 4 plugins for memory, cache telemetry, background CUA, and GitHub guardrails. `Cross-Platform · 5 Skills + 4 Plugins`
- 🟢 **[GameSkill (`gdfsdjj145`)](https://github.com/gdfsdjj145/awesome-game-skill)** — 33 MIT game-feel, 3D combat, and roguelike `SKILL.md` skills plus zero-dependency ES module kits (`plugin.json` + `.agents/skills/`), paired with 28 live 60fps browser sandboxes. `33 Skills + plugin.json`
- 🟢 **[COG Second Brain](https://github.com/huytieu/COG-second-brain)** — MIT Obsidian second brain with 49 `SKILL.md` skills and 10 agents in `.agents/skills/` plus `.agents/rules/cog.md`, covering braindumps, meeting notes, a people CRM, and an opt-in closed-loop verification harness, stored as Markdown in Git. `49 Skills + 10 Agents`
- 🟢 **[unslop](https://github.com/seira-14/unslop)** — One anti-slop `SKILL.md` suite for human prose, UI craft, code discipline and honest reasoning, with a dependency-free audit CLI, English and Indonesian prose profiles, and an Antigravity install script. `SKILL.md + Audit CLI`
- 🟢 **[UI Audit Board (`ui-audit-board`)](https://audit.isdou.dev/)** ([Repo](https://github.com/isdou/ui-audit-board)) — Zero-dependency Python 3 offline HTML canvas & Agent Skill for screenshot-based AI UI audits, 4-column design diffs, pin annotations, JSON feedback export, and post-fix screenshot verification gates. `Cross-Platform · SKILL.md + Offline HTML`
- 🟢 **[Haqi](https://github.com/Aono255/agy-haqi)** — Zero-dependency Python 3 anti-sycophancy plugin with persistent Spinosaurus mode, one-shot `hiss`/`spino`/`老吴`/`内个` triggers, and a zero-history blind-critic subagent for architecture and design reviews. `Cross-Platform · Hook + Rule + Skill`
- 🟢 **[Wondel.ai Skills](https://github.com/wondelai/skills)** — Ten MIT-licensed plugins with 67 skills that apply methods from well-known business, design and engineering books to your own product. No scripts, hooks or MCP servers. `Cross-Platform · 10 Plugins + 67 Skills`

---

## Environment & Multi-Account Managers

*Cross-platform desktop/CLI/TUI utilities for managing isolated Antigravity account profiles, quota inspection, and reproducible local environments.*

- 🔵 **[Cockpit Tools (`jlcodes99`)](https://github.com/jlcodes99/cockpit-tools)** — Universal AI IDE & Antigravity account manager supporting multi-account switching, live quota monitoring, auto-wake, and isolated multi-instance launches. `Desktop Manager`
- 🟡 **[Antigravity Manager (`Draculabo`)](https://github.com/Draculabo/AntigravityManager)** — Desktop application for managing Google accounts across Antigravity Classic, Antigravity IDE, and `agy` CLI with live quota inspection. `Desktop Manager`
- 🔵 **[agy-swap](https://agy-swap.aklkbqx.com/)** ([Repo](https://github.com/aklkbqx/agy-swap)) — Cross-platform Go TUI & CLI (`macOS` / `Linux` / `Windows`) for switching Antigravity CLI and Desktop/IDE accounts with per-model quota inspection, token-overwrite session guards, and local `0600` vault or OS keychain backups. `Go TUI + CLI`
- 🟡 **[agy-manager (`eligibility-antigravity-patcher`)](https://github.com/QNIX-Dev/eligibility-antigravity-patcher/blob/main/README.en.md)** ([Repo](https://github.com/QNIX-Dev/eligibility-antigravity-patcher)) — Cross-platform environment manager (`Windows` / `Linux` / `macOS`) with an interactive TUI and stdlib Python CLI for isolated multi-account profiles, `5h`/weekly quota checks, and reversible client patching with signature restore. `TUI + CLI`
- 🔵 **[AGY Switch](https://github.com/anglee0323/agy-switch)** — Manage Antigravity accounts, model quotas, and local usage across macOS, Windows, and Linux through desktop and CLI interfaces. `Desktop + CLI`
- 🔵 **[AGY CLI Manager](https://github.com/zcop/agy-cli-manager)** — Multi-account manager for Antigravity CLI featuring quota-aware failover, switching policies, and automation hooks. `CLI + Hooks`
- 🔵 **[AGY Auth](https://github.com/fikrilal/agy-auth)** — Multi-account switcher for Google Antigravity CLI and Desktop (`agy`). `CLI`
- 🔵 **[agy-accounts](https://github.com/saumiktewari/antigravity-multi-account)** — Single-binary Rust CLI for switching Antigravity CLI accounts on macOS and Linux, with per-account plan and `5h`/weekly quota, quota-based rotation, and credentials kept in the OS keychain. `Rust CLI`
- 🔵 **[agy-switcher](https://github.com/ParsifalC/agy-switcher)** — Pure-local Swift CLI for switching Google Antigravity Desktop 2.x accounts on macOS and Windows with zero network calls, non-revoking onboarding, native Keychain/DPAPI storage, transactional rollback, and PBKDF2+AES-256-GCM cross-device export/import. `Swift CLI`
- 🟢 **[antigravity-nix](https://github.com/jacopone/antigravity-nix)** — Auto-updating, version-pinned Nix Flake and Home Manager overlay for Google Antigravity on Linux and macOS. `Nix Flake`
- 🟢 **[antigravity-setup](https://github.com/jimmypeng-ai/antigravity-setup)** — Zero-dependency Python 3 read-only preflight CLI and Agent Skill for Google Antigravity setup, checking IPv4/IPv6 egress, TUN routes, endpoint env overrides, local caches, and official account/subscription status. `Python CLI + Skill`

---

## Localization, Themes & Accessibility

*Community color themes, custom typography stacks, language packs, and RTL layout engines for Antigravity Desktop and IDE.*

### Themes & Typography

- 🔵 **[Antigravity Codex Theme (`nkjDSLcvanv`)](https://github.com/nkjDSLcvanv/antigravity-codex-theme)** — Modular 34-component desktop enhancement plugin (zero bundle modification) injecting Codex light/dark themes, 1,900+ Chinese strings, embedded settings, and 4-state quota indicators. `Theme + zh-CN`
- 🔵 **[Chuanban Theme & Font Patch (`Anarcadia`)](https://github.com/Anarcadia/chuanban-antigravity-theme-patch)** — Non-invasive runtime CDP UI beautification, warm-paper color presets, 3-tier typography (Sarasa / Anthropic), and partial Chinese localization guided by an interactive Skill. `Theme + Skill`
- 🟡 **[Antigravity Themes](https://github.com/materialwebunofficial/antigravity-themes)** — Custom UI color themes for the Antigravity Desktop app. `Themes`
- 🔵 **[Antigravity Isdou Theme (`isdou`)](https://theme.isdou.dev/?ref=awesome)** ([Repo](https://github.com/isdou/antigravity-isdou-theme)) — Zero-patch runtime CDP UI overhaul for Antigravity Desktop (`macOS` / `Windows` / `Linux`) with light/dark themes, Simplified Chinese localization, dual 5h/weekly quota HUD, UI asset library, and skill token auditor. `Theme + zh-CN + HUD`
- 🟢 **[Antigravity Spacetime](https://github.com/dellanio/antigravity-spacetime)** — Dark animated cosmic theme: curved cyan-to-violet spacetime funnel, vortices, glowing particles and drifting asteroids as animated SVG wallpapers for Home and Chat, with reduced-motion support. `Theme Plugin · MIT`
- 🟢 **[Clyde Antigravity Themes](https://clydetools.com/antigravity-themes/?ref=awesome-agy)** ([Repo](https://github.com/sands321/clyde-antigravity-themes)) — Eleven 100% free MIT native WCAG AA themes across 8 worlds (Warm Paper, Kyoto Rain, Abyssal Biolume, Winter Snowfall, Floating Greenhouse, Matcha Ink, Sunken Ember, Rose Parchment) with 33 pure-CSS animated SVG layers and 11 CLI schemes. `Theme Plugin · MIT`
- 🟢 **[AGY Shachi Noir Themes](https://github.com/Blacstar7/agy-shachi-noir-themes)** — Ten native WCAG AA themes (9 Dark + 1 Light) inspired by dark wuxia, sumi-e ink wash, blade foundries, and snowy manors, with 1600×900 animated WebP Home wallpapers, side-flank Chat backdrops, and feathered chatColumn SVGs. `Theme Plugin · MIT`

### Language Packs & RTL Layout

- 🟡 **[Antigravity 2.0 CN (`qqxpee`)](https://github.com/qqxpee/antigravity2-cn)** — Zero-dependency Simplified & Traditional Chinese localization injector (`Windows` & `macOS`) purpose-built for Antigravity 2.0's Electron architecture with one-click install and clean restore. `zh-CN / zh-TW`
- 🟡 **[Antigravity Chinese (`yiheng8023`)](https://github.com/yiheng8023/antigravity-chinese)** — Full-ecosystem Chinese localization suite covering Antigravity Desktop 2.0, VS Code extension, CLI, and Marketplace descriptions with signature-safe backup and restore. `zh-CN`
- 🟡 **[Antigravity Desktop CN (`Silas-02`)](https://github.com/Silas-02/antigravity-desktop-cn)** — Cross-platform (`macOS` / `Windows` / `Linux`) Simplified Chinese localization engine with one-click install and clean restore. `zh-CN`
- 🟡 **[Antigravity Chinese Localization (`antigravity-cn-community`)](https://github.com/antigravity-cn-community/Antigravity-Chinese-Localization)** — Community one-click Simplified Chinese localization package for Google Antigravity. `zh-CN`
- 🟡 **[Antigravity zh-CN (`MIMICTE`)](https://github.com/MIMICTE/Antigravity-zh-CN)** — Simplified Chinese localization patch for Antigravity Desktop. `zh-CN`
- 🟡 **[Antigravity 2.0 zh-TW (`workkkkkkez00m`)](https://github.com/workkkkkkez00m/antigravity2.0-zh-tw)** — Traditional Chinese (`繁體中文`) localization package for Antigravity 2.0 on Windows and macOS with clean restore. `zh-TW`
- 🟡 **[Antigravity Tradução PT-BR](https://github.com/Emertels/Antigravity-Traducao-PTBR)** — Portable Brazilian Portuguese localization package for Antigravity Desktop. `pt-BR`
- 🟡 **[Antigravity Smart RTL (`mmnaderi`)](https://github.com/mmnaderi/antigravity-rtl)** — Smart right-to-left UI and typography patcher for Antigravity & Antigravity IDE supporting Persian, Arabic, and Hebrew without disrupting code blocks. `RTL`
- 🟡 **[RZ Antigravity RTL](https://github.com/rezasalimi01/rz-antigravity-rtl)** — High-performance Persian & Arabic RTL typography engine with offline fonts and strict Monaco editor isolation. `RTL`
- 🟡 **[Antigravity Multi-Language (`Lasckuer`)](https://github.com/Lasckuer/antigravity-multi-language)** — 19-language offline localization (141K+ strings, Dev mode) & native Settings suite for Antigravity 2.0 (Win/macOS/Linux): 0-CDP top-bar context cockpit & KV timer, 30-day heatmap, 7 themes, live wallpapers, Turn Minimap, code preview & Secret/Command Shield. `19 Locales + UX`

---

## Ecosystem Trackers & Community Websites

*Independent web trackers and community portals monitoring Google Antigravity releases, model rollouts, and global quota resets.*

- 🔵 **[Agy Tracker](https://agytracker.com/)** — Login-free multilingual (`EN` / `zh` / `JA` / `KO`) web tracker monitoring Google Antigravity & Gemini global quota resets (with an activity heatmap and reset history) alongside categorized official updates across `IDE, CLI & SDK`, model releases, quota tiers, and incidents. `Web Tracker`
- 🔵 **[Antigravity Resets](https://antigravity-resets.com/)** ([Repo](https://github.com/alexj11324/Antigravity-resets)) — Login-free multilingual (`EN` / `zh-CN` / `zh-TW` / `JA` / `KO`) tracker of Google Antigravity global quota resets with reset history, browser, Telegram and email alerts, a keyless JSON API and an MCP server. `Web Tracker`
- 🟢 **[Awesome Antigravity (`MichaelZelbel`)](https://github.com/MichaelZelbel/awesome-antigravity)** — Community-curated English reference list covering Antigravity skills, CLI troubleshooting guides, prompt patterns, and multi-agent setups. `Curated List`
- 🟢 **[VibeFriends Antigravity Handbook](https://vibefriends.com/learn/antigravity)** — Progressive Chinese handbook for Google Antigravity App 2.0, IDE extensions, and `agy` CLI featuring verified local macOS TUI screenshots, login and region troubleshooting, and raw Markdown endpoints for agents. `Chinese Handbook`

---

## Quick Install & Plugin Anatomy

### Installing Plugins

1. **Marketplace Plugins**: Open **Customizations → Plugins** inside Antigravity 2.0 Desktop and search by plugin name or `Catalog ID` for one-click install.
2. **Community Open-Source Plugins**: Place or symlink any folder containing a `plugin.json` inside `~/.gemini/config/plugins/<plugin-dir>/` (machine-global) or `.agents/plugins/<plugin-dir>/` (workspace-shared). Most community repositories also include an `install.sh` helper:

```bash
git clone https://github.com/<author>/<plugin-repo>.git
cd <plugin-repo>
chmod +x ./install.sh && ./install.sh
```

Toggle plugins live at any time via **Customizations → Plugins** in the Desktop UI or `agy plugin enable <dir>` / `agy plugin disable <dir>` in the CLI—skills, rules, hooks, and MCP servers take effect without restarting Antigravity, while UI Sidecars and MCP Apps with `aux_pane` / `global` entrypoints appear directly in the Auxiliary Pane **`+`** menu or left sidebar.

### Standard Plugin Directory Layout

```text
~/.gemini/config/plugins/<plugin-dir>/
├── plugin.json                 # Required manifest (name, description, logo, suggestedPrompts)
├── README.md                   # Human-facing documentation
├── assets/logo.svg             # Square SVG/PNG icon (128x128+, ~10% margin)
├── sidecars/<id>/sidecar.json  # Optional Auxiliary Pane / Sidebar Web UI sidecar service
├── mcp_config.json             # Optional MCP servers & interactive MCP Apps (ui:// resources; supports ${PLUGIN_ROOT} & ${PLUGIN_DATA})
├── skills/<skill>/SKILL.md     # Optional on-demand progressive-disclosure agent skills
├── agents/<agent>.md           # Optional specialized subagents
├── rules/AGENTS.md             # Optional always-on prompt rules while plugin is enabled
└── hooks.json                  # Optional root-level lifecycle hooks (SessionStart, PreInvocation, PostToolUse, Stop)
```

---

## Contributing

Contributions, new plugins, and category refinements are warmly welcome! Please read [CONTRIBUTING.md](./CONTRIBUTING.md) and [SECURITY.md](./SECURITY.md), run `python3 scripts/validate.py` to verify bilingual parity, or [open a Plugin Submission issue](../../issues/new?template=submit-plugin.yml) before submitting a Pull Request.

### Listed Badge

If your project is included in this directory, feel free to display the official badge in your `README.md`:

[![Mentioned in Awesome Antigravity Plugins](https://img.shields.io/badge/Awesome-Antigravity%20Plugins-6366f1?logo=google&logoColor=white)](https://github.com/biTQ-m/awesome-antigravity-plugins)

```markdown
[![Mentioned in Awesome Antigravity Plugins](https://img.shields.io/badge/Awesome-Antigravity%20Plugins-6366f1?logo=google&logoColor=white)](https://github.com/biTQ-m/awesome-antigravity-plugins)
```

> **Security & Vulnerability Reporting**: See [Security & Trust Tiers](#security--trust-tiers) above and [`SECURITY.md`](./SECURITY.md) for the full `S000`–`S005` / `A001`–`A008` automated audit rules, client-patcher backup precautions, and how to report a compromised repository.

## License

[![CC0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/cc-zero.svg)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, [biTQ-m](https://github.com/biTQ-m) has waived all copyright and related or neighboring rights to this work under [CC0 1.0 Universal](./LICENSE).
