# Contributing to Awesome Antigravity Plugins

Thank you for helping curate the **Google Antigravity** plugin ecosystem! Contributions in both English and Simplified Chinese are warmly welcome.

---

## Submission Criteria

Before opening a Pull Request or Issue, please verify that the project meets the following standards:

1. **Purpose-Built for Google Antigravity**: The project must ship a valid Antigravity `plugin.json` bundle, Auxiliary Pane / Sidebar `UI Sidecar`, interactive `MCP App` (`ui://`), CLI `statusLine`, `SKILL.md` suite, Subagent (`agents/`), Lifecycle Hook, or ACP/MCP integration explicitly designed for Antigravity (`agy` CLI or Antigravity 2.0 Desktop/IDE).
2. **Clear Documentation & Install Path**: The repository must include a clear `README.md` with installation steps, supported platforms/runtimes, and an open-source license (or be an official/verified Antigravity Marketplace plugin).
3. **Author Disambiguation**: If your plugin shares a base name with any existing entry (e.g. `AGY Usage`, `AGY HUD`, `AGY MCP`, or `Codex Bridge`), **both** entries must append the GitHub handle in parentheses: `**[Codex Bridge (\`your-handle\`)](https://github.com/your-handle/codex-bridge)**`.
4. **Security & Transparency** (see [`SECURITY.md`](./SECURITY.md)):
   - Open-source repositories must have inspectable source code with clear documentation of any local files, ports, or settings they touch.
   - Unofficial client patchers (such as localization packs or environment managers) must support clean backup/restore and state their caveats clearly.
   - Open PRs are automatically scanned every hour (`S000`–`S005`) and listed repos are audited daily (`A001`–`A008`). **Zero tolerance** for malware, credential/token harvesting, bypass exploits, or hidden telemetry.

---

## Formatting & Parity Rules

1. **Bilingual Section-Level Parity**: Add your entry to **both** [`README.md`](./README.md) (English) and [`README_CN.md`](./README_CN.md) (Simplified Chinese) under the **exact same category and `###` sub-section** and at the **exact same relative position**.
2. **Single-Line Bullet Structure & Security Tier Icon**: Prefix each bullet with its matching security/scope icon (`🟢` standard sandboxed surface, `🔵` runtime CDP / OS GUI / remote gateway / multi-account switcher, `🟡` client `.asar` patcher or bundled binary, `🛡️` official vendor), use ` — ` surrounded by spaces, and end with **one** backtick metadata chip:
   ```markdown
   - 🟢 **[Plugin Name](https://github.com/owner/repo)** — Concise 1–2 sentence objective description highlighting what it solves and key capabilities. `macOS · Aux Pane Sidecar + Skill`
   ```
   *(If the primary link points to a homepage or docs sub-path and an open-source repository exists, include `([Repo](https://github.com/owner/repo))` in `README.md` and `（[源码仓库](https://github.com/owner/repo)）` in `README_CN.md` immediately before ` — `.)*
3. **Length & Style Guardrails** (enforced by CI):
   - Keep each description after ` — ` (including the trailing tag chip) concise: **≤ 300 characters** in `README.md` and **≤ 180 characters** in `README_CN.md`.
   - Do **not** add `**bold**` emphasis inside the description body—only the leading `**[Plugin Name](url)**` link is bolded.
   - Keep copy objective and free of marketing superlatives (`"the best"`, `"ultimate"`, `"revolutionary"`, `"高人气"`, `"高星"`, `"最强"`, etc.).
4. **Local Validation**: Run the zero-dependency validator before opening a Pull Request:
   ```bash
   python3 scripts/validate.py
   ```
   *(Optional: pass `--check-links` to verify live HTTP reachability of external URLs.)*

The website reads both READMEs directly. For a local preview, run `python3 scripts/build_site.py` and follow the [directory guide](./DESIGN.md#local-preview). The build writes generated pages to `dist/`.

---

## 中文投稿简明规范

1. **双语同节同序**：请在 [`README.md`](./README.md) 与 [`README_CN.md`](./README_CN.md) 对应一级分类及 `###` 子分类下的**完全相同位置**同步补充英文与简体中文条目；若与已有插件同名，请补充作者后缀 `(\`github-handle\`)`。
2. **单行精炼格式与安全图标**：行首标注权限与安全等级图标（`🟢` 标准沙箱扩展、`🔵` CDP 注入 / 系统级 GUI / 远程网关 / 多账号切换、`🟡` 客户端改包补丁或含预编译二进制、`🛡️` 官方认证；完整分级与 `S000`–`S005` / `A001`–`A008` 自动巡检规则详见 [`SECURITY.md`](./SECURITY.md#安全策略与权限分级规范简体中文)），使用 ` — `（前后各留一个半角空格）连接名称与客观简介，破折号后的简介加标签长度控制在英文 **≤ 300 字符**、中文 **≤ 180 字符**；正文内不使用 `**加粗**` 或主观宣传用语（如「高人气」「最强」「终极」），句末统一保留**单个**反引号形态标签（如 `` `macOS · Aux Pane Sidecar + Skill` ``）。
3. **本地一键校验**：提交前运行 `python3 scripts/validate.py`，确保双语章节级对齐、同名消歧、字数上限、标签规范与目录锚点 100% 通过校验。

网页直接从两份 README 生成。运行 `python3 scripts/build_site.py` 后，可按[本地预览指南](./DESIGN.md#local-preview)查看中英文页面，生成的 `dist/` 无需提交。

---

## Listed Badge / 收录徽章

If your plugin is listed in **Awesome Antigravity Plugins**, feel free to add the official badge to your repository's `README.md` (若你的插件已被收录，欢迎在仓库 `README.md` 顶部添加收录徽章)：

[![Mentioned in Awesome Antigravity Plugins](https://img.shields.io/badge/Awesome-Antigravity%20Plugins-6366f1?logo=google&logoColor=white)](https://github.com/biTQ-m/awesome-antigravity-plugins)

```markdown
[![Mentioned in Awesome Antigravity Plugins](https://img.shields.io/badge/Awesome-Antigravity%20Plugins-6366f1?logo=google&logoColor=white)](https://github.com/biTQ-m/awesome-antigravity-plugins)
```
