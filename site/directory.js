const find = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const zh = document.documentElement.lang === "zh-CN";
const cards = all(".cards .card");
const categories = all("#categories button");
const search = find("#search");
const typeFilter = find("#type");
const tierFilter = find("#tier");
const directory = find("#finder-window");
const dialog = find("dialog");
const language = new URL(find("#language").href);
const pageSize = 24;
const savedKey = "antigravity.saved";
const url = new URL(location.href);
const params = url.searchParams;
let category = params.get("category") || "";
let page = Number(params.get("page")) || 1;
let view = params.get("view") === "list" ? "list" : "grid";
let saved = new Set();
let timer;

function notify(message) {
  const toast = find("#toast");
  (dialog.open ? dialog : document.body).append(toast);
  toast.textContent = message;
  toast.hidden = false;
  clearTimeout(timer);
  timer = setTimeout(() => { toast.hidden = true; }, 2200);
}

function syncUrl(hash = "") {
  const state = {
    q: search.value.trim(), category, type: typeFilter.value, tier: tierFilter.value,
    page: page > 1 ? page : "", view: view === "list" ? view : "",
  };
  for (const [key, value] of Object.entries(state)) {
    if (value) params.set(key, value);
    else params.delete(key);
  }
  url.hash = hash;
  language.search = url.search;
  language.hash = hash;
  find("#language").href = language.href;
  if (url.href !== location.href) history.replaceState(null, "", url);
}

function paginate(total) {
  const pages = find(".pages");
  pages.replaceChildren();
  if (total < 2) return;
  for (let number = 0; number <= total + 1; number++) {
    if (number > 1 && number < total && Math.abs(number - page) > 1) {
      if (number === 2 || number === total - 1) pages.append("…");
      continue;
    }
    const button = document.createElement("button");
    const previous = number === 0;
    const next = number === total + 1;
    button.textContent = previous ? "←" : next ? "→" : number;
    if (previous) button.ariaLabel = zh ? "上一页" : "Previous page";
    if (next) button.ariaLabel = zh ? "下一页" : "Next page";
    button.disabled = (previous && page === 1) || (next && page === total);
    if (number === page) button.setAttribute("aria-current", "page");
    button.onclick = () => {
      page = previous ? page - 1 : next ? page + 1 : number;
      render();
      directory.scrollIntoView();
      find("[aria-current=page]").focus({preventScroll: true});
    };
    pages.append(button);
  }
}

function render() {
  const terms = search.value.trim().toLowerCase().split(/\s+/);
  const matches = [];
  const counts = {"": 0, saved: 0, featured: 0};
  for (const card of cards) {
    const data = card.dataset;
    const isSaved = saved.has(data.key);
    card.querySelector(".save").setAttribute("aria-pressed", isSaved);
    if (tierFilter.value && data.tier !== tierFilter.value) continue;
    if (typeFilter.value && !data.types.split(" ").includes(typeFilter.value)) continue;
    if (!terms.every(term => data.search.includes(term))) continue;
    counts[""]++;
    counts[data.category] = (counts[data.category] || 0) + 1;
    if (isSaved) counts.saved++;
    if (card.hasAttribute("data-featured")) counts.featured++;
    if (!category || category === data.category || (category === "saved" && isSaved)
        || (category === "featured" && card.hasAttribute("data-featured"))) matches.push(card);
  }
  const total = Math.ceil(matches.length / pageSize);
  page = Math.max(1, Math.min(Math.trunc(page), total));
  const visible = new Set(matches.slice((page - 1) * pageSize, page * pageSize));
  for (const card of cards) card.hidden = !visible.has(card);
  for (const button of categories) {
    const key = button.dataset.category;
    button.setAttribute("aria-pressed", key === category);
    button.querySelector("small").textContent = counts[key] || 0;
    if (key === category) {
      const label = button.querySelector("span").textContent;
      find("#heading").textContent = label;
      find(".mobile-categories span").textContent = label;
    }
  }
  find("#count").textContent = matches.length;
  find(".mobile-categories small").textContent = matches.length;
  find(".toolbar .reset").hidden = !(search.value || typeFilter.value || tierFilter.value);
  find("#empty").hidden = matches.length > 0;
  const emptySaved = category === "saved" && !saved.size;
  find("#empty h3").textContent = emptySaved ? (zh ? "收藏夹还是空的" : "No saved plugins yet")
    : (zh ? "没有匹配的插件" : "No matching plugins");
  find("#empty p").textContent = emptySaved ? (zh ? "点击卡片右上角的书签即可收藏。" : "Use the bookmark on a card to save it here.")
    : (zh ? "换个关键词或清空筛选后再试。" : "Try another keyword or clear the filters.");
  find(".cards").dataset.view = view;
  for (const button of all("button[data-view]")) button.setAttribute("aria-pressed", button.dataset.view === view);
  paginate(total);
  syncUrl();
}

function filter() {
  page = 1;
  render();
  if (directory.getBoundingClientRect().top < 0) directory.scrollIntoView();
}

function openDialog(source) {
  const content = source.cloneNode(true);
  content.hidden = false;
  content.removeAttribute("id");
  content.querySelector("h2, h3").id = "dialog-title";
  if (content.matches(".card")) {
    content.querySelector(".details").replaceWith(content.querySelector(".details").textContent);
    content.querySelector(".save").remove();
  }
  dialog.querySelector(".body").replaceChildren(content);
  if (!dialog.open) dialog.showModal();
  dialog.scrollTop = 0;
  syncUrl(source.id);
}

function toggleBookmark(card) {
  const key = card.dataset.key;
  if (saved.has(key)) saved.delete(key);
  else saved.add(key);
  try {
    localStorage.setItem(savedKey, JSON.stringify([...saved]));
    notify(saved.has(key) ? (zh ? "已收藏到本浏览器" : "Saved in this browser") : (zh ? "已取消收藏" : "Bookmark removed"));
  } catch {
    notify(zh ? "浏览器未允许存储，仅本次有效" : "Storage unavailable. Saved for this session only.");
  }
  render();
}

async function copy(text) {
  try {
    await navigator.clipboard.writeText(text);
    notify(zh ? "已复制" : "Copied to clipboard");
  } catch {
    window.prompt(zh ? "请手动复制" : "Copy this text", text);
  }
}

for (const button of all("button[aria-controls]")) {
  button.onclick = () => button.setAttribute("aria-expanded", button.getAttribute("aria-expanded") !== "true");
}

function collapseMenus() {
  for (const button of all("[aria-expanded=true]")) button.setAttribute("aria-expanded", "false");
}

document.addEventListener("click", event => {
  if (!event.target.closest("[aria-controls]")) collapseMenus();
  if (event.target === dialog || event.target.closest(".close")) dialog.close();
  const button = event.target.closest("button");
  if (button?.matches(".copy")) return copy(button.dataset.copy);
  if (button?.matches(".save")) return toggleBookmark(button.closest(".card"));
  if (button?.matches(".reset")) {
    search.value = typeFilter.value = tierFilter.value = category = "";
    return filter();
  }
  if (button?.matches("[data-category]")) {
    category = button.dataset.category;
    return filter();
  }
  if (button?.matches("[data-view]")) {
    view = button.dataset.view;
    return render();
  }
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  const link = event.target.closest("a");
  const guide = link && document.getElementById(link.hash.slice(1));
  if (guide?.matches(".guide")) {
    event.preventDefault();
    return openDialog(guide);
  }
  const card = event.target.closest(".cards .card");
  if (card && (!link || link.matches(".details")) && !window.getSelection().toString()) {
    event.preventDefault();
    openDialog(card);
  }
});

dialog.onclose = () => syncUrl();
search.oninput = typeFilter.onchange = tierFilter.onchange = filter;
document.addEventListener("keydown", event => {
  if (dialog.open) return;
  if (((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k")
      || (event.key === "/" && event.target !== search)) {
    event.preventDefault();
    search.focus();
    search.select();
  }
  if (event.key === "Escape") collapseMenus();
});

try {
  saved = new Set(JSON.parse(localStorage.getItem(savedKey) || "[]"));
} catch {
  saved = new Set();
}
search.value = params.get("q") || "";
if (!zh && window.innerWidth <= 355) search.placeholder = "Search plugins or tags…";
typeFilter.value = params.get("type") || "";
tierFilter.value = params.get("tier") || "";
if (typeFilter.selectedIndex < 0) typeFilter.selectedIndex = 0;
if (tierFilter.selectedIndex < 0) tierFilter.selectedIndex = 0;
if (!categories.some(button => button.dataset.category === category)) category = "";
let hash = location.hash.slice(1);
try {
  hash = decodeURIComponent(hash);
} catch {
  hash = "";
}
const anchor = document.getElementById(hash);
const legacy = hash && cards.find(card => card.dataset.slugs.split(" ").includes(hash));
if (legacy) category = legacy.dataset.category;
if (hash === "spotlight-window") category = "featured";
document.documentElement.classList.add("ready");
render();
if (anchor?.matches(".guide, .card")) openDialog(anchor);
else if (legacy || hash === "finder-window" || hash === "spotlight-window") directory.scrollIntoView();
