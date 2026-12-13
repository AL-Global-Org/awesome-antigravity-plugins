#!/usr/bin/env python3
"""Build the bilingual, pre-rendered plugin directory for GitHub Pages."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import html
import json
import os
from pathlib import Path
import re
import shutil
from string import Template

if __package__:
    from .catalog import TIERS, TYPES, Plugin, github_slug, parse_catalog
else:
    from catalog import TIERS, TYPES, Plugin, github_slug, parse_catalog

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DEFAULT_SITE_URL = "https://bitq-m.github.io/awesome-antigravity-plugins"
DEFAULT_GSC_TOKEN = "plIzP1qcdC9gByMA6XJn_3CTPv7tRUS89Ame7vbInFQ"
REPO_URL = "https://github.com/biTQ-m/awesome-antigravity-plugins"
OG_IMAGE_URL = "https://opengraph.githubassets.com/1/biTQ-m/awesome-antigravity-plugins"

CATEGORIES = {
    "Desktop UI, Auxiliary Pane & HUDs": ("desktop", "monitor", "Desktop UI", "桌面与面板"),
    "Telemetry, Context Window & Statuslines": ("telemetry", "pulse", "Usage & telemetry", "用量与监控"),
    "Performance, Memory, Workflow & Swarm Orchestration": ("workflows", "flow", "Workflows", "工作流与记忆"),
    "Browser, Computer Use & Creative Automation": ("automation", "globe", "Automation", "自动化"),
    "Cross-Agent Bridges, ACP & Remote Control": ("bridges", "link", "Agent bridges", "跨智能体桥接"),
    "Official & Partner Marketplace Catalog": ("marketplace", "store", "Marketplace", "应用市场"),
    "Skill Suites & Plugin Authoring Toolkits": ("skills", "spark", "Skills & toolkits", "技能与工具包"),
    "Environment & Multi-Account Managers": ("environment", "settings", "Environments", "环境与账号"),
    "Localization, Themes & Accessibility": ("themes", "palette", "Themes & languages", "主题与语言"),
    "Ecosystem Trackers & Community Websites": ("community", "users", "Community resources", "社区资源"),
}
FEATURED = {
    "https://github.com/bitq-m/agy-floating-hud",
    "https://github.com/bitq-m/agy-pin-projects",
    "https://github.com/bitq-m/agy-postman",
}
ART = {
    "screen": "hud|monitor|telemetry|usage|quota|status|tracker",
    "folder": "pinboard|bookmark|finder|workspace|project|file",
    "speaker": "reader|audio|speech",
    "microphone": "voice|mic|dictat",
    "cat": "agy pet|companion|mascot",
    "game": "pet|game|simulator|android",
    "alien": "atom|swarm|agent|bot",
    "bell": "chime|notif|alert",
    "window": "studio|preview|web|sidecar|browser|panel",
}


def icon(symbol: str, style: str = "icon") -> str:
    return f'<svg class="{style}" aria-hidden="true"><use href="#{symbol}"/></svg>'


def inline_markdown(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    return re.sub(r"\[([^]]+)\]\((https?://[^)<]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', escaped)


def render_card(position: int, entry: Plugin, other: Plugin, zh: bool) -> str:
    english = other if zh else entry
    category, _, _, _ = CATEGORIES[english.category]
    tier, tier_en, tier_zh = TIERS[entry.icon]
    title = html.escape(entry.name.split(" (`")[0])
    author = html.escape(entry.author)
    art = next((key for key, pattern in ART.items() if re.search(pattern, english.name, re.I)), "box")
    tags = re.split(r"\s*[·+]\s*", entry.tag) if entry.tag else ["Marketplace"]
    chips = "".join(f"<span>{html.escape(tag)}</span>" for tag in tags if tag)
    terms = " ".join([entry.key, entry.url, entry.extra_ids, other.extra_ids, entry.name, other.name,
                      entry.category, other.category, entry.group, other.group, entry.tag, other.tag,
                      entry.plain, other.plain, entry.author, tier_en, tier_zh])
    copy_value = entry.catalog_id or entry.url
    copy_label = "复制链接" if zh else "Copy link"
    if entry.catalog_id:
        copy_label = "复制市场 ID" if zh else "Copy catalog ID"
    elif re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+/?", entry.repo):
        copy_value = f"git clone {entry.repo.rstrip('/').removesuffix('.git')}.git"
        copy_label = "复制克隆命令" if zh else "Copy clone command"
    actions = ""
    if tier != "alert":
        actions = (
            f'<button class="copy enhanced" data-copy="{html.escape(copy_value)}" '
            f'title="{copy_label}" aria-label="{copy_label}">{icon("copy")}</button>'
        )
    if entry.url:
        link_label = ("仓库" if zh else "Repo") if entry.url == entry.repo else ("官网" if zh else "Website")
        actions += f'<a href="{html.escape(entry.url)}" target="_blank" rel="noopener">{link_label}{icon("arrow")}</a>'
    else:
        actions += f'<a href="#quickstart-window">{"安装指南" if zh else "Install"}{icon("arrow")}</a>'
    extra_link = ""
    if entry.repo and entry.repo != entry.url:
        extra_link = f'<a href="{html.escape(entry.repo)}" target="_blank" rel="noopener">GitHub ↗</a>'
    context = " / ".join(stripped.replace("`", "") for stripped in (entry.category, entry.group) if stripped)
    bookmark = "收藏" if zh else "Save"
    return f"""
    <article class="card" id="item-{position}" data-key="{html.escape(entry.key)}" data-category="{category}"
      data-tier="{tier}" data-types="{' '.join(english.types)}" data-search="{html.escape(terms.lower())}"
      data-slugs="{github_slug(entry.category)} {github_slug(entry.group)}" {'data-featured' if entry.key in FEATURED else ''}>
      <div class="card-head">
        {icon("art-" + art, "pixel")}
        <div><h3><a class="details" href="#item-{position}">{title}</a></h3><span class="author">{author}</span></div>
        <button class="save enhanced" aria-pressed="false" aria-label="{bookmark} {title}" title="{bookmark}">{icon("bookmark")}</button>
      </div>
      <div class="context">{html.escape(context)}</div>
      <p class="description">{inline_markdown(entry.description)}</p>
      <div class="tags">{chips}</div>
      <div class="reference"><code>{html.escape(copy_value)}</code> {html.escape(entry.extra_ids)} {extra_link}</div>
      <div class="card-bottom">
        <a class="tier" href="#security-banner">{icon('alert' if tier == 'alert' else 'shield')}{tier_zh if zh else tier_en}</a>
        {actions}
      </div>
    </article>"""


def render_page(*, lang: str, site_url: str, items: list[Plugin], translations: list[Plugin],
                gsc_token: str, iso_date: str) -> str:
    zh = lang == "zh-CN"
    page_url = site_url + ("/zh/" if zh else "/")
    total = len(items)
    market_count = sum(bool(item.catalog_id) for item in items)
    title = "Awesome Antigravity Plugins — " + ("Google Antigravity 插件目录" if zh else "Google Antigravity Plugin Directory")
    description = (
        f"搜索 {total} 款 Google Antigravity 插件，按分类、功能和权限等级浏览社区插件与应用市场扩展。"
        if zh else f"Search {total} Google Antigravity plugins by category, capability and trust level, including UI Sidecars, MCP apps, HUDs, skills and Marketplace extensions."
    )
    schema = build_json_ld(lang=lang, page_url=page_url, site_url=site_url, title=title,
                           description=description, items=items, iso_date=iso_date)
    english = translations if zh else items
    counts = Counter(entry.category for entry in english)
    navigation = []
    for heading, count in counts.items():
        key, symbol, label, chinese = CATEGORIES[heading]
        navigation.append(
            f'<button data-category="{key}">{icon(symbol)}<span>{chinese if zh else label}</span><small>{count}</small></button>'
        )
    types = "".join(f'<option value="{key}">{labels[int(zh)]}</option>' for key, labels in TYPES.items())
    tiers = "".join(f'<option value="{key}">{chinese if zh else label}</option>' for key, label, chinese in TIERS.values())
    cards = "".join(render_card(index, entry, other, zh) for index, (entry, other) in
                    enumerate(zip(items, translations, strict=True), 1))
    template = (SITE / "index.html").read_text(encoding="utf-8")
    localized = re.sub(r"\{\{([^|{}]+)\|([^{}]+)}}", lambda match: match[2 if zh else 1], template)
    return Template(localized).substitute(
        lang=lang, title=title, description=description, schema=schema, verification=html.escape(gsc_token),
        base=html.escape(site_url), canonical=html.escape(page_url), repo=REPO_URL,
        locale="zh_CN" if zh else "en_US", image=OG_IMAGE_URL, prefix="../" if zh else "./",
        icons=(SITE / "icons.svg").read_text(encoding="utf-8"),
        total=total, marketplace=market_count, community=total - market_count,
        featured=sum(entry.key in FEATURED for entry in items), categories="\n".join(navigation),
        types=types, tiers=tiers, cards=cards,
    )


def build_json_ld(
    *,
    lang: str,
    page_url: str,
    site_url: str,
    title: str,
    description: str,
    items: list[Plugin],
    iso_date: str,
) -> str:
    is_zh = lang == "zh-CN"
    faq_entities = (
        [
            {
                "@type": "Question",
                "name": "什么是 Google Antigravity 插件（plugin.json）？",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Google Antigravity 插件是基于 plugin.json 的模块化扩展包，可组合右侧辅助栏 UI Sidecar、交互式 MCP App（ui://）、Skills 技能（SKILL.md）、MCP 服务、Hooks 钩子、Rules 规则与 Subagents 子代理，支持在 Antigravity 2.0 桌面端与 agy CLI 一键启停。",
                },
            },
            {
                "@type": "Question",
                "name": "如何安装社区开源的 Antigravity 插件与 UI Sidecar？",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "官方与伙伴插件可在 Antigravity 2.0 的 Customizations -> Plugins 搜索 Catalog ID 一键安装；社区开源插件可克隆至 ~/.gemini/config/plugins/<插件目录>/ 或项目级 .agents/plugins/<插件目录>/，或执行仓库自带的 ./install.sh 并通过 agy plugin enable 启用。",
                },
            },
            {
                "@type": "Question",
                "name": "Awesome Antigravity Plugins 如何保障收录插件的安全性？",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "本目录实施五级权限边界标注（官方认证、标准沙箱、扩展桥接、客户端补丁、巡检告警），每小时对新提交 PR 执行 S000–S005 自动预审，并每天对全部入库仓库执行 A001–A008 增量代码静态安全扫描（覆盖 hooks.json、mcp_config.json、install.sh、rules 与 SKILL.md）。",
                },
            },
        ]
        if is_zh
        else [
            {
                "@type": "Question",
                "name": "What is a Google Antigravity Plugin (plugin.json)?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "In Google Antigravity (agy CLI and Antigravity 2.0 Desktop/IDE), a plugin is a namespaced bundle defined by plugin.json that combines Auxiliary Pane UI Sidecars, interactive MCP Apps (ui://), Skills (SKILL.md), MCP Servers, Lifecycle Hooks, Rules (AGENTS.md), and Subagents.",
                },
            },
            {
                "@type": "Question",
                "name": "How do I install Google Antigravity community plugins and Marketplace extensions?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Marketplace plugins install in one click via Customizations -> Plugins using their Catalog ID. Community open-source plugins can be cloned or symlinked into ~/.gemini/config/plugins/<plugin-dir>/ or .agents/plugins/<plugin-dir>/ (or installed via ./install.sh) and toggled live with agy plugin enable.",
                },
            },
            {
                "@type": "Question",
                "name": "How are plugins in Awesome Antigravity Plugins security-audited?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Every entry is labeled with a 5-tier permission scope (Official Verified, Standard Sandboxed, Extended Bridge, Client Patcher, or Audit Alert), triaged hourly on Pull Requests (S000-S005), and scanned daily (A001-A008) across hooks.json, mcp_config.json, install scripts, rules, and SKILL.md for RCE, obfuscation, credential reads, and prompt injection.",
                },
            },
        ]
    )

    list_elements = []
    for pos, it in enumerate(items, start=1):
        entry_url = it.url or f"{page_url}#item-{pos}"
        list_elements.append(
            {
                "@type": "ListItem",
                "position": pos,
                "item": {
                    "@type": "SoftwareApplication",
                    "name": it.name.replace("`", ""),
                    "applicationCategory": "DeveloperApplication",
                    "url": entry_url,
                    "description": it.plain,
                },
            }
        )

    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": f"{site_url}/#website",
                "name": "Awesome Antigravity Plugins",
                "alternateName": ["Google Antigravity Plugins Directory", "Antigravity 插件精选目录"],
                "url": f"{site_url}/",
                "inLanguage": ["en", "zh-CN"],
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": f"{page_url}?q={{search_term_string}}",
                    "query-input": "required name=search_term_string",
                },
            },
            {
                "@type": "CollectionPage",
                "@id": f"{page_url}#collection",
                "name": title,
                "description": description,
                "url": page_url,
                "inLanguage": lang,
                "dateModified": iso_date,
                "isPartOf": {"@id": f"{site_url}/#website"},
                "sameAs": [REPO_URL],
                "about": {
                    "@type": "SoftwareApplication",
                    "name": "Google Antigravity",
                    "applicationCategory": "DeveloperApplication",
                },
                "mainEntity": {
                    "@type": "ItemList",
                    "name": title,
                    "numberOfItems": len(items),
                    "itemListOrder": "https://schema.org/ItemListUnordered",
                    "itemListElement": list_elements,
                },
            },
            {
                "@type": "FAQPage",
                "@id": f"{page_url}#faq",
                "mainEntity": faq_entities,
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def build_sitemap(site_url: str, iso_date: str) -> str:
    en_url = f"{site_url}/"
    zh_url = f"{site_url}/zh/"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>{html.escape(en_url)}</loc>
    <lastmod>{iso_date}</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
    <xhtml:link rel="alternate" hreflang="en" href="{html.escape(en_url)}" />
    <xhtml:link rel="alternate" hreflang="zh-CN" href="{html.escape(zh_url)}" />
    <xhtml:link rel="alternate" hreflang="x-default" href="{html.escape(en_url)}" />
  </url>
  <url>
    <loc>{html.escape(zh_url)}</loc>
    <lastmod>{iso_date}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.9</priority>
    <xhtml:link rel="alternate" hreflang="en" href="{html.escape(en_url)}" />
    <xhtml:link rel="alternate" hreflang="zh-CN" href="{html.escape(zh_url)}" />
    <xhtml:link rel="alternate" hreflang="x-default" href="{html.escape(en_url)}" />
  </url>
</urlset>
"""


def build_llms_txt(site_url: str, items: list[Plugin]) -> str:
    lines = [
        "# Awesome Antigravity Plugins",
        "",
        f"> Curated, security-audited bilingual directory of {len(items)}+ open-source plugins, UI Sidecars, interactive MCP Apps, macOS/Desktop HUDs, CLI statuslines, SKILL.md suites, and official Marketplace extensions for Google Antigravity (`agy` CLI & Antigravity 2.0 Desktop/IDE).",
        "",
        f"- Canonical Repository: {REPO_URL}",
        f"- Security Policy & 5-Tier Trust Spec (S000-S005 / A001-A008): {REPO_URL}/blob/main/SECURITY.md",
        f"- Web Directory (English): {site_url}/",
        f"- Web Directory (简体中文): {site_url}/zh/",
        f"- English Markdown Source: {REPO_URL}/blob/main/README.md",
        f"- Chinese Markdown Source: {REPO_URL}/blob/main/README_CN.md",
        "",
        "## Plugin directory",
    ]
    for position, item in enumerate(items, 1):
        target = item.url or f"{site_url}/#item-{position}"
        lines.append(f"- [{item.name}]({target}) ({TIERS[item.icon][1]}) {item.catalog_id} {item.plain}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the bilingual plugin directory for GitHub Pages")
    parser.add_argument("--out", default=str(ROOT / "dist"), help="Output directory (default: dist)")
    parser.add_argument(
        "--site-url",
        default=os.environ.get("SITE_URL", DEFAULT_SITE_URL),
        help="Public base URL without trailing slash",
    )
    parser.add_argument(
        "--google-site-verification",
        default=os.environ.get("GOOGLE_SITE_VERIFICATION", DEFAULT_GSC_TOKEN).strip() or DEFAULT_GSC_TOKEN,
        help="Google Search Console verification token",
    )
    args = parser.parse_args()

    site_url = args.site_url.rstrip("/")
    out_dir = Path(args.out).resolve()
    iso_date = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    en_items = parse_catalog(ROOT / "README.md")
    zh_items = parse_catalog(ROOT / "README_CN.md")
    if not en_items or [(entry.key, entry.icon) for entry in en_items] != [(entry.key, entry.icon) for entry in zh_items]:
        parser.error("Catalogs are empty or out of sync. Run python3 scripts/validate.py for details.")

    en_html = render_page(
        lang="en",
        site_url=site_url,
        items=en_items,
        translations=zh_items,
        gsc_token=args.google_site_verification,
        iso_date=iso_date,
    )
    zh_html = render_page(
        lang="zh-CN",
        site_url=site_url,
        items=zh_items,
        translations=en_items,
        gsc_token=args.google_site_verification,
        iso_date=iso_date,
    )

    (out_dir / "zh").mkdir(parents=True, exist_ok=True)
    (out_dir / "assets").mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(en_html, encoding="utf-8")
    (out_dir / "zh" / "index.html").write_text(zh_html, encoding="utf-8")
    (out_dir / "sitemap.xml").write_text(build_sitemap(site_url, iso_date), encoding="utf-8")
    (out_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {site_url}/sitemap.xml\n",
        encoding="utf-8",
    )
    (out_dir / "llms.txt").write_text(build_llms_txt(site_url, en_items), encoding="utf-8")
    shutil.copy2(SITE / "favicon.svg", out_dir / "favicon.svg")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    shutil.copy2(ROOT / "assets" / "banner.svg", out_dir / "assets" / "banner.svg")
    for asset in ("directory.css", "directory.js"):
        shutil.copy2(SITE / asset, out_dir / "assets" / asset)
    for gfile in (ROOT / "assets").glob("google*.html"):
        shutil.copy2(gfile, out_dir / gfile.name)

    print(
        f"Built plugin directory in {out_dir}: EN={len(en_items)} entries, "
        f"ZH={len(zh_items)} entries, sitemap.xml + robots.txt + llms.txt ready ({site_url}/)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
