"""Read the two Markdown catalogs using the same entry grammar as validation."""

from __future__ import annotations

from dataclasses import dataclass
import re
import unicodedata
from urllib.parse import urlparse

HEADING_RE = re.compile(r"^(#{2,3})\s+(.+?)\s*$")
BULLET_RE = re.compile(
    r"^- (🛡️|🟢|🔵|🟡|🔴) \*\*\[([^\]]+)\]\((https://[^)]+)\)\*\*"
    r"(?:\s*(?:\(|（)\[(?:Repo|源码仓库|源码)\]\((https://[^)]+)\)(?:\)|）))?"
    r"\s+—\s+(.+)$"
)
TABLE_ROW_RE = re.compile(
    r"^\|\s*🛡️\s+\*\*([^*]+)\*\*\s*\|\s*`(antigravity-plugins-(?:official|partners)/plugin/[a-z0-9_-]+)`([^|]*)\|\s*(.+?)\s*\|$"
)
REPO_RE = re.compile(r"\[(?:Repo|源码|源码仓库)\]\((https://[^)]+)\)")
TIERS = {
    "🛡️": ("official", "Verified", "官方认证"),
    "🟢": ("standard", "Sandboxed", "标准沙箱"),
    "🔵": ("extended", "Extended", "扩展桥接"),
    "🟡": ("patcher", "Patcher / binary", "补丁或二进制"),
    "🔴": ("alert", "Do not install", "请勿安装"),
}
TYPES = {
    "sidecar": ("UI Sidecar", "辅助面板", r"sidecar|aux[_ ]pane|sidebar"),
    "mcp": ("MCP", "MCP", r"\bmcp\b|ui://"),
    "hud": ("HUD & status", "悬浮窗与状态栏", r"hud|status ?line|menu bar|floating overlay"),
    "skills": ("Skills & agents", "技能与子代理", r"skill|subagent|swarm"),
    "themes": ("Themes & languages", "主题与语言", r"theme|locali[sz]ation|rtl|zh-|translation pack"),
    "marketplace": ("Marketplace", "应用市场", ""),
}


def github_slug(heading: str) -> str:
    return "".join(
        "-" if char == " " else char
        for char in heading.strip().lower()
        if char in " -_" or unicodedata.category(char).startswith(("L", "N"))
    )


@dataclass
class Plugin:
    category: str
    group: str
    icon: str
    name: str
    url: str
    repo: str
    description: str
    tag: str = ""
    catalog_id: str = ""
    extra_ids: str = ""

    @property
    def key(self) -> str:
        return self.catalog_id or (self.repo or self.url).rstrip("/").lower()

    @property
    def author(self) -> str:
        parsed = urlparse(self.repo or self.url)
        if parsed.hostname == "github.com":
            return parsed.path.strip("/").split("/")[0]
        if self.catalog_id:
            return "Google" if "-official/" in self.catalog_id else "Marketplace"
        return parsed.netloc

    @property
    def plain(self) -> str:
        return re.sub(r"\[([^]]+)\]\(https?://[^)]+\)", r"\1", self.description).replace("`", "").replace("**", "")

    @property
    def types(self) -> list[str]:
        text = f"{self.name} {self.tag} {self.plain}".lower()
        matches = [key for key, (_, _, pattern) in TYPES.items() if pattern and re.search(pattern, text)]
        if self.catalog_id:
            matches.append("marketplace")
        return matches


def parse_catalog(path) -> list[Plugin]:
    category = group = ""
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if heading := HEADING_RE.match(line):
            if heading[1] == "##":
                category, group = heading[2], ""
            else:
                group = heading[2]
        elif bullet := BULLET_RE.match(line):
            icon, name, url, repo, body = bullet.groups()
            description, tag = body.rstrip("`").rsplit("`", 1)
            if not repo and urlparse(url).hostname == "github.com":
                repo = url
            entries.append(Plugin(category, group, icon, name, url, repo or "", description.strip(), tag))
        elif row := TABLE_ROW_RE.match(line):
            name, catalog_id, extra, description = row.groups()
            match = REPO_RE.search(extra)
            repo = match[1] if match else ""
            aliases = REPO_RE.sub("", extra).strip(" ()*（），,").replace("`", "")
            entries.append(Plugin(category, group, "🛡️", name, repo, repo, description,
                                  catalog_id=catalog_id, extra_ids=aliases))
    return entries
