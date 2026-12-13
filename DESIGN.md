# Awesome Antigravity Plugins directory

The directory opens with a search box, the number of community and Marketplace entries, and the first page of results. The README and the web directory use the same pixel-art landscape. On the web, the image fragment `banner.svg#landscape` hides the caption so the heading and controls can adapt to the available space.

## Local preview

Run these commands from the repository root with Python 3.12. The build uses the standard library.

```sh
python3 scripts/validate.py
python3 scripts/build_site.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [English](http://127.0.0.1:8000/) or [简体中文](http://127.0.0.1:8000/zh/). Rebuild after editing the sources. GitHub Pages publishes `dist/` on pushes to `main`.

## Project map

| To change | Edit |
| --- | --- |
| Plugin entries, order, trust labels, descriptions | `README.md` and `README_CN.md` in matching positions |
| Supported Markdown formats and plugin types | `scripts/catalog.py` |
| Entry checks, table of contents and language parity | `scripts/validate.py` |
| Category labels, cards, featured entries, metadata and output paths | `scripts/build_site.py` |
| Page layout, bilingual text and guides | `site/index.html` |
| Spacing, colors, responsive layouts | `site/directory.css` |
| Search, filters, paging, bookmarks and dialogs | `site/directory.js` |
| Illustrations and icons | `assets/banner.svg`, `site/favicon.svg`, `site/icons.svg` |

For a new category, add both section headings and their table links, map the English heading in `CATEGORIES`, and update the submission form in `.github/ISSUE_TEMPLATE/submit-plugin.yml`. Keep the category key stable so saved search URLs keep working.

## Interaction and layout

- The static HTML contains every entry. JavaScript adds 24-item pages, a grid or list view, and full descriptions in a dialog. On smaller screens the category sidebar becomes a menu.
- The template uses `{{English|简体中文}}` for paired labels and `$name` for values from the builder. Plugin data is escaped before insertion.
- Search matches all space-separated words across both languages. Both pages classify plugin types from the English entry. The `q`, `category`, `type`, `tier`, `page` and `view` parameters travel with the language link.
- Bookmarks use the repository URL or Marketplace ID and stay in the current browser. A link to the saved view opens the recipient's own bookmarks.
- `⌘K`, `Ctrl+K` and `/` focus search. `Esc` closes the active dialog. Each trust label opens the same permissions guide. Flagged entries carry a warning and omit the copy action.
- The palette uses warm paper `#f8f8f2`, dark ink `#232624` and orange `#ff773e`. Trust labels pair color with text. Pixel icons identify common plugin functions and share one inline SVG sprite.

## Before publishing

Check the initial view, a multi-word search, combined type and trust filters, a language switch, the empty state, a bookmarked item, and a Marketplace ID on narrow and wide screens. The pull request workflow validates both Markdown catalogs and builds both pages. `SITE_URL` and `GOOGLE_SITE_VERIFICATION` configure the public URLs and verification metadata.
