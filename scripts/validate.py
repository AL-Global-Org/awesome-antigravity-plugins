#!/usr/bin/env python3
"""Zero-dependency structural, style, disambiguation, and EN/ZH parity validator."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import concurrent.futures
from pathlib import Path
import re
import sys
import urllib.parse
import urllib.request

if __package__:
    from .catalog import BULLET_RE, HEADING_RE, TABLE_ROW_RE, github_slug
else:
    from catalog import BULLET_RE, HEADING_RE, TABLE_ROW_RE, github_slug

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "README_CN.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "LICENSE",
    ".gitignore",
    "assets/banner.svg",
    "scripts/build_site.py",
    "site/index.html",
    "site/directory.css",
    "site/directory.js",
    "site/favicon.svg",
    "site/icons.svg",
    ".github/ISSUE_TEMPLATE/submit-plugin.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/validate.yml",
]

MAX_DESC_LEN = {
    "README.md": 300,
    "README_CN.md": 180,
}

# Repositories staged locally by the maintainer prior to public GitHub push.
PENDING_PUBLIC_URLS: set[str] = set()

CONFLICT_MARKER_RE = re.compile(r"^(?:<{7}|={7}|\|{7}|>{7})(?:\s|$)", re.MULTILINE)
BULLET_CANDIDATE_RE = re.compile(r"^-\s+(?:(?:🛡️|🟢|🔵|🟡|🔴)\s+)?\*\*\[")
TRAILING_SINGLE_TAG_RE = re.compile(r"(?:^|[\s。！？）)])`[^`]+`$")
MULTI_TRAILING_TAG_RE = re.compile(r"`[^`]+`\s*`[^`]+`\s*$")
DISAMBIG_SUFFIX_RE = re.compile(r"\s*\(`[^`]+`\)\s*$")
CN_PAREN_SUFFIX_RE = re.compile(r"（[^）]+）")

TABLE_CANDIDATE_RE = re.compile(r"^\|\s*(?:🛡️\s+)?\*\*")
ANCHOR_LINK_RE = re.compile(r"\]\(#([^)]+)\)")

BADGE_EN_RE = re.compile(r"badge/curated-(\d+)%2B%20plugins")
BADGE_CN_RE = re.compile(r"badge/已收录-(\d+)%2B%20精选插件")

SUPERLATIVE_EN_RE = re.compile(
    r"\b(?:the\s+best|ultimate|revolutionary|world'?s\s+first|game-changing|unrivaled)\b",
    re.IGNORECASE,
)
SUPERLATIVE_CN_RE = re.compile(r"(?:高人气|高星维护|高星开源|最强|终极|颠覆性|宇宙第一)")


def normalize_base_name(display_name: str) -> str:
    """Normalize plugin title without (`handle`) or Chinese parenthetical alias."""
    cleaned = DISAMBIG_SUFFIX_RE.sub("", display_name)
    cleaned = CN_PAREN_SUFFIX_RE.sub("", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip().lower()


def parse_readme(path: Path, errors: list[str]) -> dict:
    raw = path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    name = path.name
    max_desc_len = MAX_DESC_LEN[name]
    is_cn = name == "README_CN.md"

    if CONFLICT_MARKER_RE.search(raw):
        errors.append(f"[{name}] Contains unresolved Git merge conflict markers.")

    headings: list[dict] = []
    slug_counts: Counter[str] = Counter()
    slugs: set[str] = set()
    toc_anchors: list[str] = []
    in_toc = False

    bullets: list[tuple[int, str, str, str]] = []
    table_rows: list[tuple[int, str, str]] = []
    all_http_urls: set[str] = set()
    name_records: list[tuple[int, str, str, bool]] = []

    current_section: dict | None = None

    for lineno, line in enumerate(lines, start=1):
        hm = HEADING_RE.match(line)
        if hm:
            level, title = hm.group(1), hm.group(2)
            base_slug = github_slug(title)
            idx = slug_counts[base_slug]
            slug_counts[base_slug] += 1
            final_slug = base_slug if idx == 0 else f"{base_slug}-{idx}"
            current_section = {
                "lineno": lineno,
                "level": level,
                "title": title,
                "slug": final_slug,
                "bullets": [],
                "cids": [],
            }
            headings.append(current_section)
            slugs.add(final_slug)
            in_toc = level == "##" and title in {"Contents", "目录导航"}
            continue

        if in_toc:
            toc_anchors.extend(urllib.parse.unquote(anchor) for anchor in ANCHOR_LINK_RE.findall(line))

        for u in re.findall(r"https?://[^\s)>\]\"']+", line):
            if "<" not in u and ">" not in u and "..." not in u:
                all_http_urls.add(u)

        if BULLET_CANDIDATE_RE.match(line):
            bm = BULLET_RE.match(line)
            if not bm:
                errors.append(
                    f"[{name}:{lineno}] Malformed plugin bullet (expected `- 🟢 **[Name](https://...)** — Description. \\`Tags\\``): {line[:90]}"
                )
            else:
                sec_icon, title, primary_url, repo_override, desc = (
                    bm.group(1),
                    bm.group(2),
                    bm.group(3).rstrip("/"),
                    (bm.group(4) or "").rstrip("/"),
                    bm.group(5),
                )
                canonical = (repo_override or primary_url).lower()
                bullets.append((lineno, title, canonical, sec_icon))
                if current_section is not None:
                    current_section["bullets"].append((canonical, sec_icon))

                if len(desc) > max_desc_len:
                    errors.append(
                        f"[{name}:{lineno}] Description after ` — ` exceeds {max_desc_len} chars ({len(desc)} chars): {title}"
                    )

                if "**" in desc:
                    errors.append(
                        f"[{name}:{lineno}] Inline `**bold**` is not allowed inside bullet descriptions: {title}"
                    )
                if MULTI_TRAILING_TAG_RE.search(desc) or not TRAILING_SINGLE_TAG_RE.search(desc):
                    errors.append(
                        f"[{name}:{lineno}] Bullet must end with a single backtick metadata tag chip (e.g. `Sidecar + Skill`): {title}"
                    )
                sup_re = SUPERLATIVE_CN_RE if is_cn else SUPERLATIVE_EN_RE
                sm = sup_re.search(desc)
                if sm:
                    errors.append(
                        f"[{name}:{lineno}] Subjective marketing phrase `{sm.group(0)}` in description: {title}"
                    )

                has_disambig = bool(DISAMBIG_SUFFIX_RE.search(title))
                name_records.append((lineno, title, normalize_base_name(title), has_disambig))

        elif TABLE_CANDIDATE_RE.match(line) and not line.startswith("| Plugin") and not line.startswith("| 插件"):
            tm = TABLE_ROW_RE.match(line)
            if not tm:
                errors.append(
                    f"[{name}:{lineno}] Malformed Marketplace table row (expected `| 🛡️ **Name** | ...`): {line[:90]}"
                )
            else:
                cid = tm.group(2)
                table_rows.append((lineno, tm.group(1), cid))
                if current_section is not None:
                    current_section["cids"].append(cid)

        if line.strip() == "---" and lineno >= 3:
            if lines[lineno - 2].strip() != "":
                errors.append(f"[{name}:{lineno}] Missing blank line before `---` divider.")
            if lineno >= 4 and lines[lineno - 3].strip() == "":
                errors.append(f"[{name}:{lineno}] Consecutive blank lines before `---` divider.")

    # Internal anchor link validation
    for anchor in ANCHOR_LINK_RE.findall(raw):
        decoded = urllib.parse.unquote(anchor)
        if decoded not in slugs and anchor not in slugs:
            errors.append(f"[{name}] Broken internal TOC/anchor link: #{anchor}")

    guide_slugs: list[str] = []
    category_slugs: list[str] = []
    in_footer = False
    for sec in headings:
        if sec["title"] in {"Contents", "目录导航"}:
            continue
        if sec["title"] in {"Quick Install & Plugin Anatomy", "快速安装指南与标准插件结构"}:
            in_footer = True
        if sec["title"] in {"License", "开源协议"}:
            break
        if sec["title"] in {"Security & Trust Tiers", "安全机制与权限分级"} or (in_footer and sec["level"] == "##"):
            guide_slugs.append(sec["slug"])
        elif not in_footer:
            category_slugs.append(sec["slug"])

    expected_toc_slugs = guide_slugs + category_slugs
    if toc_anchors != expected_toc_slugs:
        missing = [s for s in expected_toc_slugs if s not in toc_anchors]
        extra = [s for s in toc_anchors if s not in expected_toc_slugs]
        errors.append(
            f"[{name}] TOC out of sync with headings (missing={missing}, extra_or_reordered={extra or 'order mismatch'})."
        )

    # Duplicate URLs & Catalog IDs
    bullet_counts = Counter(url for _, _, url, _ in bullets)
    for url, count in bullet_counts.items():
        if count > 1:
            errors.append(f"[{name}] Duplicate community plugin repository URL ({count}x): {url}")

    catalog_counts = Counter(cid for _, _, cid in table_rows)
    for cid, count in catalog_counts.items():
        if count > 1:
            errors.append(f"[{name}] Duplicate Marketplace Catalog ID ({count}x): {cid}")

    # Author disambiguation check on duplicate base names
    grouped_names: dict[str, list[tuple[int, str, bool]]] = defaultdict(list)
    for lineno, title, base, has_disambig in name_records:
        grouped_names[base].append((lineno, title, has_disambig))
    for base, items in grouped_names.items():
        if len(items) > 1:
            for lineno, title, has_disambig in items:
                if not has_disambig:
                    errors.append(
                        f"[{name}:{lineno}] Duplicate plugin name `{title}` must append author/id in parentheses (e.g. `{title} (\\`owner\\`)`)."
                    )

    return {
        "raw": raw,
        "headings": headings,
        "bullets": bullets,
        "table_rows": table_rows,
        "all_http_urls": all_http_urls,
    }


def check_url(url: str) -> tuple[str, int | str]:
    req = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": "awesome-antigravity-plugins-validator/2.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return url, resp.status
    except Exception:
        req_get = urllib.request.Request(
            url,
            headers={"User-Agent": "awesome-antigravity-plugins-validator/2.0"},
        )
        try:
            with urllib.request.urlopen(req_get, timeout=10) as resp:
                return url, resp.status
        except Exception as exc:
            return url, str(exc)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Awesome Antigravity Plugins")
    parser.add_argument(
        "--check-links",
        action="store_true",
        help="Also verify live HTTP reachability of external URLs",
    )
    args = parser.parse_args()

    errors: list[str] = []

    for rel in REQUIRED_FILES:
        fpath = ROOT / rel
        if not fpath.is_file():
            errors.append(f"Missing required repository file: {rel}")
        elif rel not in {"README.md", "README_CN.md"} and CONFLICT_MARKER_RE.search(
            fpath.read_text(encoding="utf-8", errors="replace")
        ):
            errors.append(f"[{rel}] Contains unresolved Git merge conflict markers.")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    en = parse_readme(ROOT / "README.md", errors)
    cn = parse_readme(ROOT / "README_CN.md", errors)

    # Heading & section-by-section parity between README.md and README_CN.md
    en_levels = [s["level"] for s in en["headings"]]
    cn_levels = [s["level"] for s in cn["headings"]]
    if en_levels != cn_levels:
        errors.append(
            f"[Parity] Heading hierarchy mismatch: README.md has {len(en_levels)} headings vs README_CN.md {len(cn_levels)}."
        )
    else:
        for sec_en, sec_cn in zip(en["headings"], cn["headings"]):
            if sec_en["bullets"] != sec_cn["bullets"]:
                errors.append(
                    f"[Parity] Community entry mismatch between EN `{sec_en['title']}` ({len(sec_en['bullets'])}) "
                    f"and ZH `{sec_cn['title']}` ({len(sec_cn['bullets'])})."
                )
            if sec_en["cids"] != sec_cn["cids"]:
                errors.append(
                    f"[Parity] Marketplace Catalog ID mismatch between EN `{sec_en['title']}` ({len(sec_en['cids'])}) "
                    f"and ZH `{sec_cn['title']}` ({len(sec_cn['cids'])})."
                )

    total_entries = len(en["bullets"]) + len(en["table_rows"])
    m_en = BADGE_EN_RE.search(en["raw"])
    m_cn = BADGE_CN_RE.search(cn["raw"])
    if not m_en or not m_cn:
        errors.append("[Badge] Curated count badge missing in README.md or README_CN.md.")
    else:
        b_en, b_cn = int(m_en.group(1)), int(m_cn.group(1))
        if b_en != b_cn:
            errors.append(f"[Badge] Badge floor mismatch: EN={b_en}+ vs CN={b_cn}+.")
        if total_entries < b_en:
            errors.append(
                f"[Badge] Badge claims {b_en}+ plugins, but only {total_entries} entries exist."
            )
        elif total_entries - b_en >= 20:
            errors.append(
                f"[Badge] Badge floor ({b_en}+) lags behind actual curated count ({total_entries}); bump to {(total_entries // 10) * 10}+."
            )

    if args.check_links:
        urls_to_check = sorted(
            u
            for u in (en["all_http_urls"] | cn["all_http_urls"])
            if u.rstrip("/").lower() not in PENDING_PUBLIC_URLS
            and not u.startswith("https://img.shields.io/")
            and not u.endswith("/actions/workflows/validate.yml/badge.svg")
        )
        print(f"Checking {len(urls_to_check)} live URLs...")
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
            for url, status in pool.map(check_url, urls_to_check):
                if not (isinstance(status, int) and 200 <= status < 400):
                    errors.append(f"[Link] Unreachable URL ({status}): {url}")

    if errors:
        print(f"Validation FAILED with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    tier_counts = Counter(icon for _, _, _, icon in en["bullets"])
    tier_summary = " · ".join(
        f"{ic}{tier_counts[ic]}" for ic in ("🛡️", "🟢", "🔵", "🟡", "🔴") if tier_counts[ic]
    )
    print(
        f"OK: {len(en['bullets'])} community plugins ({tier_summary}) + {len(en['table_rows'])} Marketplace plugins = "
        f"{total_entries} total curated entries (100% section-by-section EN/ZH & security-tier parity across {len(en_levels)} headings)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
