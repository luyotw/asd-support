const iconPaths = {
  brand: `<path fill="currentColor" stroke="none" d="M14.98 3.5
    c.14-.49.83-.49.97 0 .94 3.39 1.45 3.91 4.84 4.85
    .49.13.49.83 0 .96-3.39.94-3.9 1.46-4.84 4.85
    -.14.49-.83.49-.97 0-.94-3.39-1.45-3.91-4.84-4.85
    -.49-.13-.49-.83 0-.96 3.39-.94 3.9-1.46 4.84-4.85Z"/>
    <path d="M1.65 16.05C5.9 15.72 9.48 18.9 14.6 19.02c3.16.07 5.75-1.18 7.8-2.08"/>`,
  leaf: '<path d="M20.7 3.3C11.6 3 5 6.2 5 13a6 6 0 0 0 6 6c6.8 0 10-6.6 9.7-15.7Z"/><path d="M3.5 20.5 14 10"/>',
  home: '<path d="m3 10 9-7 9 7v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 21v-7h6v7"/>',
  book: '<path d="M12 6a6 6 0 0 0-5-2H3v15h4a6 6 0 0 1 5 2 6 6 0 0 1 5-2h4V4h-4a6 6 0 0 0-5 2v15"/>',
  folder: '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z"/>',
  megaphone: '<path d="m3 11 17-5v12L3 14v-3Zm4 4 2 6h3l-2-5M20 9l2-1m-2 8 2 1"/>',
  bookmark: '<path d="M6 5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v16l-6-4-6 4z"/>',
  user: '<circle cx="12" cy="8" r="3.5"/><path d="M5 21v-2a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v2"/>',
  settings: '<path d="M9.7 3h4.6l.5 2.4 1.6.9 2.3-.8 2.3 4-1.8 1.6v1.8l1.8 1.6-2.3 4-2.3-.8-1.6.9-.5 2.4H9.7l-.5-2.4-1.6-.9-2.3.8-2.3-4 1.8-1.6v-1.8L3 9.5l2.3-4 2.3.8 1.6-.9Z"/><circle cx="12" cy="12" r="3"/>',
  arrow: '<path d="M4 12h15m-6-6 6 6-6 6"/>',
  up: '<path d="M12 20V5m-6 6 6-6 6 6"/>',
  back: '<path d="M20 12H5m6-6-6 6 6 6"/>',
  chevron: '<path d="m9 6 6 6-6 6"/>',
  external: '<path d="M13 5h6v6m0-6-8 8m7 0v6H5V6h6"/>',
  eye: '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
  eyeOff: '<path d="m3 3 18 18M10.6 5.1A11.8 11.8 0 0 1 12 5c6.4 0 10 7 10 7a16.4 16.4 0 0 1-3.1 3.8M6.2 6.2A16.6 16.6 0 0 0 2 12s3.6 7 10 7a10 10 0 0 0 4-.8M9.9 9.9a3 3 0 0 0 4.2 4.2"/>',
  share: '<path d="M12 15V3m-4 4 4-4 4 4M8 10H6a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7a2 2 0 0 0-2-2h-2"/>',
  lock: '<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3m-4 5v2"/>',
  repeat: '<path d="M4 8h15m-4-4 4 4-4 4M20 16H5m4-4-4 4 4 4"/>',
  message: '<path d="M21 11.5a8.5 8.5 0 0 1-8.5 8.5H4l1.4-3.5A8.5 8.5 0 1 1 21 11.5Z"/><path d="M8 11h8m-8 4h5"/>',
  sparkles: '<path d="M12 2c0 6-2 8-8 8 6 0 8 2 8 8 0-6 2-8 8-8-6 0-8-2-8-8Zm7 13v6m-3-3h6M4 3v4M2 5h4"/>',
  heart: '<path d="M20.8 8a4.8 4.8 0 0 0-8.8-2.5A4.8 4.8 0 0 0 3.2 8c0 5 8.8 10.5 8.8 10.5S20.8 13 20.8 8Z"/>',
  moon: '<path d="M20.8 13.5A9 9 0 0 1 10.5 3.2 9 9 0 1 0 20.8 13.5Z"/>',
  meal: '<path d="M4 3v6a3 3 0 0 0 6 0V3M7 3v18m12-18c-3 2-4 6-4 10h4m0-10v18"/>',
  hands: '<path d="M4 10v6l4 4h7l5-5a2 2 0 0 0-3-2l-3 2h-4m-6-5a2 2 0 0 1 4 0v2l2 2h4a2 2 0 0 1 0 4"/>',
  check: '<path d="m5 12 4 4 10-10"/>',
  search: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 4.5 4.5"/>',
  sliders: '<path d="M4 7h4m4 0h8M4 17h8m4 0h4"/><circle cx="10" cy="7" r="2"/><circle cx="14" cy="17" r="2"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>',
};

function icon(name, className = "") {
  return `<svg class="icon ${className}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${iconPaths[name]}</svg>`;
}

const app = globalThis.document?.querySelector("#app");
const notice = globalThis.document?.querySelector("#notice");
const resetDialog = globalThis.document?.querySelector("#reset-dialog");
const siteBase = app ? new URL(document.body.dataset.root, location.href) : null;
const onPublicSite = app && location.origin === new URL(document.body.dataset.publicUrl).origin;
const analyticsId = onPublicSite ? document.body.dataset.analyticsId : null;
let sitePath = siteBase?.protocol === "file:" ? siteBase.href : siteBase?.pathname || "./";
const key = "asd-guide-mockup-v1";
const notesPrefix = `${key}-notes/`;
const noteDate = new Intl.DateTimeFormat("zh-TW", { dateStyle: "medium", timeStyle: "short" });
const noteTemplates = {
  observations: {
    label: "情境觀察",
    prompts: ["什麼時候、在哪裡：", "前後發生了什麼：", "孩子怎麼表達或反應：", "後來什麼有幫助："],
  },
  try: {
    label: "試了什麼",
    prompts: ["這次想調整什麼：", "我試了哪個做法：", "孩子的反應是什麼：", "下次想保留或調整什麼："],
  },
  discussion: {
    label: "跟老師或治療師討論",
    prompts: ["想討論的情境是什麼：", "我觀察到什麼：", "我最想問哪一個問題：", "約好回去試什麼、何時再回看："],
  },
};
const noteTemplateDrafts = new WeakMap();
const articleDate = new Intl.DateTimeFormat("zh-TW", { dateStyle: "long", timeZone: "UTC" });
const storageVersion = 3;
const underTwoAge = "未滿 2 歲";
const ages = [underTwoAge, "2–5 歲", "6–8 歲", "9–12 歲", "13–17 歲"];
const handbookTitle = "家庭支持手冊";
const brandSubtitle = `ASD ${handbookTitle}`;
const guideTitle = "成長指南";
const governmentNoticesPage = "resources/announcements";
const governmentNoticesTitle = "政府公告彙整";
const governmentNoticesDescription = "追蹤特教鑑定、補助和愛心卡的公告與重要日期。";
const governmentNoticeRegions = {
  北部: { keelung: "基隆市", taipei: "臺北市", "new-taipei": "新北市", taoyuan: "桃園市",
    "hsinchu-city": "新竹市", "hsinchu-county": "新竹縣" },
  中部: { miaoli: "苗栗縣", taichung: "臺中市", changhua: "彰化縣", nantou: "南投縣", yunlin: "雲林縣" },
  南部: { "chiayi-city": "嘉義市", "chiayi-county": "嘉義縣", tainan: "臺南市", kaohsiung: "高雄市", pingtung: "屏東縣" },
  東部: { yilan: "宜蘭縣", hualien: "花蓮縣", taitung: "臺東縣" },
  離島: { penghu: "澎湖縣", kinmen: "金門縣", lienchiang: "連江縣" },
};
const governmentNoticeCounties = Object.assign({ national: "全國" }, ...Object.values(governmentNoticeRegions));
const governmentNoticeTopics = { "special-education": "特教鑑定", subsidy: "補助", "transit-card": "愛心卡" };
const governmentNoticeViews = { all: "全部動態", starts: "即將開始", deadlines: "即將截止", notices: "只看公告" };
const governmentNoticeDateViews = {
  starts: { label: "開始日期", matches: milestone => /開始|開放申請|開放報名|生效/.test(milestone.label) },
  deadlines: { label: "截止日期", matches: governmentNoticeDeadline },
};
const governmentNoticeAnchor = /^#(notice-[a-f0-9]{20})(?:-[a-f0-9]{20})?$/;
const taipeiCalendarDate = new Intl.DateTimeFormat("sv-SE", { dateStyle: "short", timeZone: "Asia/Taipei" });
const navItems = [
  ["home", "home", "首頁"], ["library", "book", guideTitle, "指南"],
  ["resources", "folder", "資源專區", "資源"], ["saved", "bookmark", "收藏"],
  ["settings", "settings", "我的設定", "設定"],
];
const categoryById = Object.fromEntries(categories.map(category => [category.id, category]));
const resourceGroupById = Object.fromEntries(resourceGroups.map(group => [group.id, group]));
const situationById = Object.fromEntries(situations.map(situation => [situation.id, situation]));
const articleById = Object.fromEntries(articles.map(article => [article.id, article]));
const withdrawnById = Object.fromEntries(withdrawnArticles.map(article => [article.id, article]));
const guideArticles = articles.filter(article => !article.resource);
const resourceArticles = articles.filter(article => article.resource);
const visibleCategories = categories.filter(category => guideArticles.some(article => article.category === category.id));
const browseTopicOrder = new Map([...visibleCategories, ...resourceGroups.map(group => ({ id: `resources/${group.id}` }))]
  .map(({ id }, index) => [id, index]));
const browseTagSettings = typeof tagSettings === "undefined" ? { groups: {}, aliases: {} } : tagSettings;
const tagGroups = Object.keys(browseTagSettings.groups);
const tagNames = new Set([...articles.flatMap(article => article.tags || []), ...tagGroups]);
const compareTagLabels = new Intl.Collator("zh-Hant").compare;
const browseScopes = {
  library: {
    title: guideTitle, all: "全部指南", items: guideArticles,
    intro: "從生活情境找指南，也可以依主題和標籤一起篩選。",
  },
  resources: { title: "資源專區", all: "全部資源", items: resourceArticles, intro: "查評估、申請、補助和辦理窗口。" },
  search: { title: "全站搜尋", all: "全部文章", items: articles, intro: `一起搜尋${guideTitle}與資源專區。` },
};
const siteTagCounts = countBrowseTags(browseScopes.search.items);
const browsePageSize = 10;
const searchIndex = new Map();
const compactBrowse = globalThis.matchMedia?.("(max-width: 880px)");
const newBrowseState = (sort = "topic") => ({ topic: "", tag: "", query: "", sort, page: 1 });
const browseStates = Object.fromEntries(Object.keys(browseScopes).map(scope => [scope, newBrowseState()]));
const resourceTopic = { id: "resources", label: "資源與申請", icon: "folder", color: "blue" };
const topics = [...visibleCategories, resourceTopic];
const topicById = Object.fromEntries(topics.map(topic => [topic.id, topic]));
const emptyProfile = () => ({ age: "", topics: [] });
const emptyState = () => ({ version: storageVersion, profile: null, saved: [], dismissed: [] });

let state = app ? loadState() : emptyState();
let draft = emptyProfile();
let renderedUrl;
let lastCountedPath;
let recommendationRound = null;
let noticeTimer;
let storageAvailable = true;
if (app) {
  try {
    localStorage.setItem(`${key}-test`, "true");
    localStorage.removeItem(`${key}-test`);
  } catch {
    storageAvailable = false;
  }
}

function loadProfileTopics(profile, version) {
  if (Array.isArray(profile.topics)) {
    return [...new Set(profile.topics.filter(id => Object.hasOwn(topicById, id)))];
  }

  const legacyIds = Array.isArray(profile.situations) ? [...profile.situations] : [];
  // The original school preference also included finding nearby services.
  if (!version && legacyIds.includes("school")) legacyIds.push("local-support");

  const topicIds = legacyIds.filter(id => Object.hasOwn(situationById, id)).map(id => {
    if (id === "local-support" || situationById[id].resourceInterest) return resourceTopic.id;
    if (["transitions", "changes", "meals"].includes(id)) return "routines";
    return id;
  });
  return [...new Set(topicIds.filter(id => Object.hasOwn(topicById, id)))];
}

function loadState() {
  try {
    const savedState = JSON.parse(localStorage.getItem(key));
    if (!savedState) return emptyState();
    const savedAge = savedState.profile?.age;
    const age = savedAge === "0–1 歲" ? underTwoAge : savedAge;
    return {
      version: storageVersion,
      profile: savedState.profile ? {
        age: ages.includes(age) ? age : "",
        topics: loadProfileTopics(savedState.profile, savedState.version),
      } : null,
      saved: Array.isArray(savedState.saved) ? savedState.saved.filter(id => Object.hasOwn(articleById, id) || Object.hasOwn(withdrawnById, id)) : [],
      dismissed: Array.isArray(savedState.dismissed) ? savedState.dismissed.filter(id => Object.hasOwn(articleById, id) || Object.hasOwn(withdrawnById, id)) : [],
    };
  } catch {
    return emptyState();
  }
}

function saveState() {
  try {
    localStorage.setItem(key, JSON.stringify(state));
  } catch {
    storageAvailable = false;
  }
}

function notify(message) {
  clearTimeout(noticeTimer);
  notice.textContent = message;
  notice.classList.add("is-visible");
  noticeTimer = setTimeout(() => notice.classList.remove("is-visible"), 2800);
}

function readNotes(articleId) {
  try {
    const notes = JSON.parse(localStorage.getItem(notesPrefix + articleId));
    return Array.isArray(notes) ? notes.filter(note => note && typeof note.text === "string" &&
      typeof note.id === "string" && /^[a-z0-9-]+$/.test(note.id) && Number.isFinite(Date.parse(note.createdAt))) : [];
  } catch {
    return [];
  }
}

function writeNotes(articleId, notes) {
  try {
    if (notes.length) localStorage.setItem(notesPrefix + articleId, JSON.stringify(notes));
    else localStorage.removeItem(notesPrefix + articleId);
    return true;
  } catch {
    notify("筆記未儲存，請檢查瀏覽器的儲存空間或權限");
    return false;
  }
}

function exportNotes() {
  let noteKeys;
  try {
    noteKeys = Object.keys(localStorage).filter(storageKey => storageKey.startsWith(notesPrefix));
  } catch {
    notify("目前無法讀取這個瀏覽器的筆記");
    return;
  }

  const groups = [];
  for (const storageKey of noteKeys) {
    const articleId = storageKey.slice(notesPrefix.length);
    const notes = readNotes(articleId);
    if (!notes.length) continue;
    notes.sort((first, second) => Date.parse(first.createdAt) - Date.parse(second.createdAt));
    const title = articleById[articleId]?.title ?? withdrawnById[articleId]?.title ?? `已下架文章（${articleId}）`;
    groups.push({ title, notes });
  }
  if (!groups.length) {
    notify("這個瀏覽器還沒有可匯出的筆記");
    return;
  }

  groups.sort((first, second) => first.title.localeCompare(second.title, "zh-TW"));
  const text = groups.map(({ title, notes }) =>
    [`【${title}】`, ...notes.map(note => `${noteDate.format(new Date(note.createdAt))}\n${note.text}`)].join("\n\n")
  ).join("\n\n\n");
  const file = new Blob(["\uFEFF", text, "\n"], { type: "text/plain;charset=utf-8" });
  const url = URL.createObjectURL(file);
  const link = document.createElement("a");
  link.href = url;
  link.download = "星泊筆記.txt";
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 30000);
}

function notesSection(articleId) {
  const notes = readNotes(articleId);
  return `<section class="article-section notes-section" aria-labelledby="notes-title">
    <h2 id="notes-title" tabindex="-1">我的筆記</h2>
    <p>筆記只存在這個瀏覽器。</p>
    <form class="note-form" data-article="${articleId}">
      <fieldset class="note-template-picker">
        <legend>帶入模板</legend>
        <div class="note-template-options">${Object.entries(noteTemplates).map(([id, template]) =>
          `<button type="button" class="button secondary" data-action="apply-note-template" data-note-template="${id}" aria-pressed="false">${template.label}</button>`
        ).join("")}</div>
      </fieldset>
      <label for="note-text">筆記內容</label>
      <textarea id="note-text" name="note" rows="8" maxlength="2000" required placeholder="記下當時的情境、試過的做法和孩子的反應"></textarea>
      <div class="note-actions"><button type="submit" class="button primary">儲存筆記</button><button type="button" class="button secondary" data-action="cancel-note" hidden>取消編輯</button></div>
    </form>
    ${notes.length ? `<h3 class="note-list-title">這篇的筆記</h3><ol class="note-list">${notes.map(note => `<li data-note-id="${note.id}">
      <time datetime="${new Date(note.createdAt).toISOString()}">${noteDate.format(new Date(note.createdAt))}</time>
      <p>${note.text.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;")}</p>
      <div class="note-actions"><button class="text-button" data-action="edit-note">編輯</button><button class="text-button" data-action="delete-note">刪除</button></div>
    </li>`).join("")}</ol>` : "<p class=\"notes-empty\">這篇還沒有筆記。</p>"}
  </section>`;
}

function clearNoteTemplate(form) {
  noteTemplateDrafts.delete(form);
  form.querySelector('[data-note-template][aria-pressed="true"]')?.setAttribute("aria-pressed", "false");
}

function applyNoteTemplate(button) {
  const form = button.form;
  const field = form.elements.note;
  const { label, prompts } = noteTemplates[button.dataset.noteTemplate];
  const lastApplied = noteTemplateDrafts.get(form);
  const previous = field.value === lastApplied?.value ? lastApplied.previous : field.value;
  const prefix = previous.trim() ? previous + (previous.endsWith("\n") ? "\n" : "\n\n") : "";
  const value = `${prefix}${prompts.join("\n\n")}\n\n`;
  if (value.length > field.maxLength) {
    notify("筆記空間不足，請縮短內容後再帶入模板");
    return;
  }
  clearNoteTemplate(form);
  noteTemplateDrafts.set(form, { previous, value });
  field.value = value;
  button.setAttribute("aria-pressed", "true");
  field.focus();
  const firstAnswer = prefix.length + prompts[0].length;
  field.setSelectionRange(firstAnswer, firstAnswer);
  notify(prefix ? "已加在原有文字後方" : `已帶入「${label}」`);
}

function refreshNotes(articleId) {
  app.querySelector(".notes-section").outerHTML = notesSection(articleId);
  app.querySelector("#notes-title").focus({ preventScroll: true });
}

function publicPath(page) {
  if (page === "welcome") return "";
  if (["about", "library", "resources", governmentNoticesPage].includes(page)) return `${page}/`;
  if (page.startsWith("resources/") && Object.hasOwn(resourceGroupById, page.slice(10))) return `${page}/`;
  if (page.startsWith("article/") && Object.hasOwn(articleById, page.slice(8))) return `${page}/`;
  return null;
}

function countPublicPage(page) {
  if (!analyticsId) return;
  const path = publicPath(page === "home" ? "welcome" : page);
  if (path === lastCountedPath) return;
  lastCountedPath = path;
  if (path === null) return;
  window.gtag("event", "page_view", {
    page_location: new URL(path, document.body.dataset.publicUrl).href,
    page_title: document.title,
  });
}

function pageHref(page) {
  const path = siteBase?.protocol === "file:" || (app && page === "welcome") ? null : publicPath(page);
  if (path !== null) return sitePath + path;
  return sitePath + (siteBase?.protocol === "file:" ? "index.html" : "") + `#${page}`;
}

function browseHref(page, { topic = "", tag = "" } = {}) {
  const params = new URLSearchParams();
  if (topic && !page.startsWith("resources")) params.set("topic", topic);
  if (tag) params.set("tag", tag);
  const query = params.toString();
  return pageHref(page) + (query ? `?${query}` : "");
}

function browseParams(url) {
  const hashQuery = url.hash.indexOf("?");
  return hashQuery === -1 ? url.searchParams : new URLSearchParams(url.hash.slice(hashQuery + 1));
}

function pageFromUrl(url) {
  if (url.origin !== siteBase.origin || !url.pathname.startsWith(siteBase.pathname)) return null;
  const hash = url.hash.slice(1).split("?", 1)[0];
  if (publicPath(hash) !== null || ["home", "search", "saved", "settings", "edit", "sources", "privacy", "setup/1", "setup/2", "setup/3"].includes(hash)) return hash;
  if (hash.startsWith("article/") && Object.hasOwn(withdrawnById, hash.slice(8))) return hash;
  const path = url.pathname.slice(siteBase.pathname.length).replace(/index\.html$/, "").replace(/\/$/, "");
  if (path && publicPath(path) !== null) return path;
  if (!path && !hash) return state.profile ? "home" : "welcome";
  return null;
}

function route() {
  return pageFromUrl(new URL(location.href)) || (state.profile ? "home" : "welcome");
}

function go(page, entry = null, href = pageHref(page)) {
  const url = new URL(href, location.href);
  if (url.href === location.href) history.replaceState(entry, "", url);
  else history.pushState(entry, "", url);
  render(true);
}

function brand() {
  return `<a class="brand" href="${pageHref("welcome")}" aria-label="星泊歡迎頁">
    <span class="brand-mark">${icon("brand")}</span>
    <span><strong>星泊</strong><small>${brandSubtitle}</small></span>
  </a>`;
}

function photo(className = "") {
  return `<img class="${className}" src="${sitePath}assets/together.webp" alt="家長與孩子一起坐在地毯上看圖卡" width="960" height="640">`;
}

function navLink([id, symbol, title, compactTitle = title], active, compact = false) {
  return `<a class="nav-link ${id === active ? "active" : ""}" href="${pageHref(id)}" aria-label="${title}" ${Object.hasOwn(browseScopes, id) ? "data-browse-reset" : ""} ${id === active ? 'aria-current="page"' : ""}>${icon(symbol)}<span>${compact ? compactTitle : title}</span></a>`;
}

function shell(active, content) {
  return `<div class="shell">
    <aside class="sidebar">
      ${brand()}
      <nav class="desktop-nav" aria-label="主要導覽">${navItems.map(item => navLink(item, active)).join("")}</nav>
    </aside>
    <div class="body">
      <header class="topbar">
        <div class="mobile-brand">${brand()}</div>
        <span class="breadcrumb">${active === "search" ? browseScopes.search.title : active === "home" ? `我的${handbookTitle}` : navItems.find(item => item[0] === active)?.[2] || `我的${handbookTitle}`}</span>
        <div class="top-actions">
          <a class="text-button top-search" href="${pageHref("search")}" data-action="start-search" data-browse-reset>${icon("search")} 全站搜尋</a>
          <a class="avatar" href="${pageHref("settings")}" aria-label="我的設定">${icon("user")}</a>
        </div>
      </header>
      <main id="main" tabindex="-1" class="container">${content}</main>
    </div>
    <nav class="mobile-nav" aria-label="主要導覽">${navItems.map(item => navLink(item, active, true)).join("")}</nav>
  </div>`;
}

function welcome() {
  const recommendation = state.profile
    ? `<a class="welcome-recommendation" href="${pageHref("home")}"><strong>看我的推薦</strong> ${icon("arrow")}</a>`
    : `<button type="button" class="welcome-recommendation" data-action="start">
        <span><strong>幫我找適合的內容</strong>
          <span class="welcome-recommendation-description">選填年齡和主題，看看推薦的指南與資源。</span>
        </span>
        ${icon("arrow")}
      </button>`;
  return `<div class="onboarding">
    <header class="onboarding-top">${brand()}</header>
    <main id="main" tabindex="-1" class="welcome">
      <div class="welcome-copy">
        <p class="kicker"><span></span> 每一個擔心，都值得被好好接住。</p>
        <h1>星泊<br>自閉症家庭支持手冊</h1>
        <p class="intro">查找自閉症孩子的日常照顧指南，以及臺灣的早療、特教與補助資源。</p>
        <div class="welcome-actions">
          <a class="button primary" href="${pageHref("library")}" data-action="open-library">找指南 ${icon("arrow")}</a>
          <a class="button secondary" href="${pageHref("resources")}">查資源</a>
        </div>
        ${app ? recommendation : ""}
        <p class="privacy-line">${icon("lock")} <span>${storageAvailable ? "免登入，資料儲存在這個瀏覽器。" : "免登入，目前瀏覽器只會暫時保留資料。"} <a href="${pageHref("privacy")}" data-origin="welcome">隱私權說明</a> · <a href="${pageHref("about")}">關於星泊</a></span></p>
      </div>
      <div class="welcome-visual">${photo("welcome-photo")}</div>
    </main>
  </div>`;
}

function selectOptions(options, selected) {
  return `<option value="">暫不提供</option>` + options.map(option =>
    `<option ${option === selected ? "selected" : ""}>${option}</option>`
  ).join("");
}

function basics() {
  return `<div class="form-fields">
    <label>年齡區間 <span>選填</span>
      <select data-profile="age">${selectOptions(ages, draft.age)}</select>
    </label>
  </div>`;
}

function topicOptions() {
  return `<fieldset class="topic-grid"><legend class="sr-only">可複選的主題</legend>
    ${topics.map(topic => `<label class="topic">
      <input type="checkbox" data-topic value="${topic.id}" ${draft.topics.includes(topic.id) ? "checked" : ""}>
      ${categoryIcon(topic)}
      <strong>${topic.label}</strong>
      <i aria-hidden="true">${icon("check")}</i>
    </label>`).join("")}
  </fieldset>`;
}

function profileSummary(profile) {
  return `<dl class="profile-summary">
    <div><dt>年齡區間</dt><dd>${profile.age || "暫不提供"}</dd></div>
    <div><dt>想優先看的主題</dt><dd>${profile.topics.length ? profile.topics.map(id => topicById[id].label).join("、") : "先看入門主題"}</dd></div>
  </dl>`;
}

function onboarding(step) {
  const titles = ["先認識你照顧的孩子", "你想先了解哪些主題", "看看你的設定"];
  const descriptions = [
    "年齡區間能幫你找到較接近孩子生活階段的主題，也可以略過。",
    "可選多個主題，之後隨時可以調整。",
    "首頁會依你選的主題推薦內容。",
  ];
  const steps = ["孩子資料", "選擇主題", "確認設定"];
  return `<div class="onboarding">
    <header class="onboarding-top">${brand()}<a class="button plain" href="${pageHref("library")}" data-action="open-library">${guideTitle} ${icon("arrow")}</a></header>
    <main id="main" tabindex="-1" class="setup">
      <ol class="progress" aria-label="設定進度">${steps.map((label, index) =>
        `<li ${step === index + 1 ? 'aria-current="step"' : ""} class="${step >= index + 1 ? "reached" : ""}"><span>${step > index + 1 ? icon("check") : index + 1}</span>${label}</li>`
      ).join("")}</ol>
      <section class="setup-card">
        <h1>${titles[step - 1]}</h1>
        <p class="muted">${descriptions[step - 1]}</p>
        ${[basics, topicOptions, () => profileSummary(draft)][step - 1]()}
        <div class="setup-actions">
          <a class="button secondary" href="${pageHref(step > 1 ? `setup/${step - 1}` : "welcome")}">${icon("back")} 上一步</a>
          ${step === 3 ? `<button class="button primary" data-action="finish">看看我的首頁 ${icon("arrow")}</button>` : `<a class="button primary" href="${pageHref(`setup/${step + 1}`)}">下一步 ${icon("arrow")}</a>`}
        </div>
      </section>
      <p class="privacy-line">${icon("lock")} <span>${storageAvailable ? "偏好只儲存在這個瀏覽器。" : "目前瀏覽器無法儲存偏好，關閉頁面後會清空。"} <a href="${pageHref("privacy")}" data-origin="setup/${step}">隱私權說明</a></span></p>
    </main>
  </div>`;
}

function bookmarkButton(article, expanded = false) {
  const saved = state.saved.includes(article.id);
  return `<button class="${expanded ? "button secondary" : "icon-button"} save-button ${saved ? "is-saved" : ""}" data-save="${article.id}" ${expanded ? "data-expanded" : ""} aria-pressed="${saved}" aria-label="${saved ? "取消收藏" : "收藏"}〈${article.title}〉">
    ${icon("bookmark")}${expanded ? (saved ? " 已收藏" : " 收藏這篇") : ""}
  </button>`;
}

function categoryIcon(category) {
  return `<span class="category-icon ${category.color}">${icon(category.icon)}</span>`;
}

function articleAge(article) {
  const bands = article.ages;
  const start = ages.indexOf(bands[0]);
  const contiguous = bands.length > 1 && bands.every((band, offset) => band === ages[start + offset]);
  const firstAge = bands[0] === underTwoAge ? "0" : bands[0].split("–")[0];
  const range = contiguous ? `${firstAge}–${bands.at(-1).split("–")[1]}` : bands.join("、");
  return `<span class="article-age">參考年齡 ${article.ageLabel || range}</span>`;
}

function articleTags(article) {
  const tags = article.genderTags || [];
  if (!tags.length) return "";
  return `<span class="article-tags" role="group" aria-label="性別標籤">${tags.map(label => `<span class="article-tag">${label}</span>`).join("")}</span>`;
}

function escapeMarkup(value) {
  return value.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;").replaceAll('"', "&quot;");
}

function articleTopic(article) {
  return article.resource ? resourceGroupById[article.resource.group] : categoryById[article.category];
}

function articleTopicId(article) {
  return article.resource ? `resources/${article.resource.group}` : article.category;
}

function articleTopicHref(article) {
  return article.resource ? pageHref(articleTopicId(article)) : browseHref("library", { topic: article.category });
}

function tagMembers(tag) {
  return Object.hasOwn(browseTagSettings.groups, tag) ? browseTagSettings.groups[tag] : [tag];
}

function tagLinks(labels, name = "文章標籤", counts) {
  return `<div class="article-tags" role="group" aria-label="${name}">${labels.map(label => {
    const count = counts?.get(label);
    return `<a class="article-topic-tag" href="${browseHref("search", { tag: label })}" data-browse-reset>${escapeMarkup(label)}${count === undefined ? "" : ` <span class="facet-count">${count}<span class="sr-only"> 篇文章</span></span>`}</a>`;
  }).join("")}</div>`;
}

function cardTags(article, selectedTag) {
  if (!article.tags?.length) return "";
  const promoted = tagMembers(selectedTag).filter(tag => article.tags.includes(tag));
  const tags = [...new Set([...promoted, ...article.tags])];
  const rest = tags.slice(3);
  return `<div class="card-tags">${tagLinks(tags.slice(0, 3))}
    ${rest.length ? `<details><summary>另外 ${rest.length} 個標籤</summary>${tagLinks(rest, "其餘文章標籤")}</details>` : ""}
  </div>`;
}

function articleCard(article, origin, selectedTag = "") {
  const category = articleTopic(article);
  const section = article.resource ? "資源專區" : guideTitle;
  return `<article class="resource-card">
    <div class="card-top">${categoryIcon(category)}<a href="${articleTopicHref(article)}" data-browse-reset>${origin === "search" ? `${section} · ` : ""}${category.label}</a>${origin === "saved" ? bookmarkButton(article) : ""}</div>
    <h3><a href="${pageHref(`article/${article.id}`)}" data-origin="${origin}">${article.title}</a></h3>
    <p>${article.summary}</p>
    ${cardTags(article, selectedTag)}
    <div class="card-meta"><div class="card-details">${articleAge(article)}${articleTags(article)}</div><a href="${pageHref(`article/${article.id}`)}" data-origin="${origin}" aria-label="閱讀〈${article.title}〉">${icon("arrow")}</a></div>
  </article>`;
}

function matchingTopic(article, profile) {
  if (article.resource?.interests.includes("early-intervention") && profile.topics.includes("early-intervention")) {
    return topicById["early-intervention"];
  }
  const id = article.resource ? resourceTopic.id : article.category;
  return profile.topics.includes(id) ? topicById[id] : null;
}

function shuffled(items) {
  const order = [...items];
  for (let end = order.length - 1; end > 0; end -= 1) {
    const index = Math.floor(Math.random() * (end + 1));
    [order[end], order[index]] = [order[index], order[end]];
  }
  return order;
}

function recommendationOrder(profile) {
  const { dismissed } = state;
  const guides = shuffled(guideArticles.filter(article => !dismissed.includes(article.id)));
  const priority = article => (matchingTopic(article, profile) ? 2 : 0) + (article.ages.includes(profile.age) ? 1 : 0);
  guides.sort((left, right) => priority(right) - priority(left));
  const resources = shuffled(resourceArticles.filter(article =>
    !dismissed.includes(article.id) && (!profile.age || article.ages.includes(profile.age)) && matchingTopic(article, profile)
  ));
  const resourcePriority = article => Number(matchingTopic(article, profile).id === "early-intervention");
  resources.sort((left, right) => resourcePriority(right) - resourcePriority(left));

  // Lead with resources when they are the only selected topic.
  const wantsGuides = profile.topics.some(id => id !== resourceTopic.id);
  const [first, second] = wantsGuides && Math.random() < 0.5 ? [guides, resources] : [resources, guides];
  const order = [];
  for (let index = 0; index < Math.max(first.length, second.length); index += 1) {
    if (first[index]) order.push(first[index]);
    if (second[index]) order.push(second[index]);
  }
  return order;
}

function recommendationReason(article, profile) {
  const topic = matchingTopic(article, profile);
  if (topic) return `因為你選了「${topic.label}」`;
  if (article.ages.includes(profile.age)) return `依據你選的年齡區間「${profile.age}」`;
  return "從日常的小步驟開始";
}

function recommendationCard(article, hasMore) {
  const group = article.resource ? resourceGroupById[article.resource.group] : categoryById[article.category];
  return `<article class="feature-card">
    <div class="feature-copy">
      <div class="feature-label"><span class="pill ${group.color}">${icon(group.icon)} ${article.resource ? "資源專區 · " : ""}${group.label}</span>${articleAge(article)}${articleTags(article)}</div>
      <h3 id="featured-article-title">${article.title}</h3>
      <p>${article.summary}</p>
      <div class="feature-actions">
        <a class="button primary" href="${pageHref(`article/${article.id}`)}" data-origin="home">${article.resource ? "查看資源" : "看看做法"} ${icon("arrow")}</a>
        ${hasMore ? '<button class="button secondary" data-action="next-recommendation" aria-describedby="featured-article-title">下一則</button>' : ""}
      </div>
    </div>
    <div class="feature-scene ${group.color}">${icon(group.icon)}</div>
  </article>`;
}

function home() {
  const profile = state.profile;
  if (!profile) return shell("home", `<div class="page-heading"><h1>我的首頁</h1><p>選幾個你想先了解的主題，首頁就會推薦相關文章。</p></div>
    <div class="empty">${icon("leaf")}<h2>從你想了解的主題開始</h2><button class="button primary" data-action="start">開始設定 ${icon("arrow")}</button><a class="button plain" href="${pageHref("library")}">瀏覽${guideTitle}</a></div>`);

  recommendationRound ??= { order: recommendationOrder(profile), index: 0 };
  const { order, index } = recommendationRound;
  const featured = order[index];
  const more = order.filter(article => !article.resource && article !== featured);
  const resources = order.filter(article => article.resource && article !== featured).slice(0, 2);
  return shell("home", `<section class="home-heading">
    <div><p class="kicker">${icon("sun")} 我的${handbookTitle}</p>
      <h1>今天，從一件小事開始。</h1>
      <p>挑一個你和孩子常遇到的情境，找到可以一起試的做法。</p></div>
    <a class="button secondary" href="${pageHref("edit")}" data-action="edit">${icon("sliders")} 調整偏好</a>
  </section>
  <section class="feature-section" aria-labelledby="feature-title">
    <div class="section-heading">
      <h2 id="feature-title">為你推薦</h2>
      ${featured ? `<span>${recommendationReason(featured, profile)}</span>` : ""}
    </div>
    ${featured ? recommendationCard(featured, order.length > 1) : `<div class="empty">${icon("book")}<p>目前沒有可推薦的文章。</p><a class="button primary" href="${pageHref("library")}" data-action="open-library">瀏覽${guideTitle} ${icon("arrow")}</a></div>`}
  </section>
  ${resources.length ? `<section class="more-section" aria-labelledby="related-resources-title">
    <div class="section-heading"><h2 id="related-resources-title">相關資源</h2><a class="text-button" href="${pageHref("resources")}">查看資源專區 ${icon("arrow")}</a></div>
    <div class="card-grid resource-picks">${resources.map(article => articleCard(article, "home")).join("")}</div>
  </section>` : ""}
  ${more.length ? `<section class="more-section" aria-labelledby="more-title">
    <div class="section-heading"><h2 id="more-title">也可以看看</h2><a class="text-button" href="${pageHref("library")}" data-action="open-library">瀏覽${guideTitle} ${icon("arrow")}</a></div>
    <div class="card-grid">${more.slice(0, 3).map(article => articleCard(article, "home")).join("")}</div>
  </section>` : ""}
  <section class="browse-section" aria-labelledby="browse-title">
    <div class="section-heading"><h2 id="browse-title">依主題找${guideTitle}</h2></div>
    <div class="category-grid">${visibleCategories.map(category => `<a href="${browseHref("library", { topic: category.id })}" data-browse-reset>${categoryIcon(category)}<span><strong>${category.label}</strong><small>${category.description}</small></span>${icon("chevron")}</a>`).join("")}</div>
  </section>`);
}

function minimumGuideAge(article) {
  return Math.min(...article.ages.map(age => age === underTwoAge ? 0 : Number.parseInt(age, 10)).filter(Number.isFinite));
}

function sortBrowseArticles(items, sort = "topic") {
  const sortKey = sort === "age" ? minimumGuideAge : article => browseTopicOrder.get(articleTopicId(article));
  return [...items].sort((first, second) => sortKey(first) - sortKey(second));
}

function browseTopicLabel(id) {
  return id.startsWith("resources/") ? resourceGroupById[id.slice(10)]?.label : categoryById[id]?.label;
}

function readBrowseUrl(page) {
  const scope = page.split("/")[0];
  const filters = browseStates[scope];
  const params = browseParams(new URL(location.href));
  const requested = params.get("topic") || "";
  const validTopic = browseTopicOrder.has(requested) && (scope === "search" || !requested.startsWith("resources/"));
  const topic = scope === "resources" ? (page === scope ? "" : page) : validTopic ? requested : "";
  const tag = tagNames.has(params.get("tag")) ? params.get("tag") : "";
  if (filters.topic !== topic || filters.tag !== tag) Object.assign(filters, { topic, tag, page: 1 });
}

function browseTopicOptions(scope, filters, matching) {
  const option = (id, label) => {
    const current = id === filters.topic;
    const count = matching.filter(article => !id || articleTopicId(article) === id).length;
    const content = `<span>${label}</span><span class="facet-count">${count}</span>`;
    if (scope === "resources") {
      return `<a class="topic-option" href="${browseHref(id || scope, filters)}" ${current ? 'aria-current="page"' : ""}>${content}</a>`;
    }
    return `<button type="button" class="topic-option" data-browse-topic="${id}" aria-pressed="${current}">${content}</button>`;
  };
  const guide = () => visibleCategories.map(({ id, label }) => option(id, label)).join("");
  const resources = () => resourceGroups.map(({ id, label }) => option(`resources/${id}`, label)).join("");
  return option("", browseScopes[scope].all) + (
    scope === "search" ? `<p class="facet-area">${guideTitle}</p>${guide()}<p class="facet-area">資源專區</p>${resources()}`
      : scope === "library" ? guide() : resources()
  );
}

function governmentNoticeEntry() {
  return `<a class="government-notice-entry" href="${pageHref(governmentNoticesPage)}">
    <span class="government-notice-entry-icon">${icon("megaphone")}</span>
    <span><strong>${governmentNoticesTitle}</strong><small>查看官方申請時程與資源異動</small></span>
    ${icon("chevron")}
  </a>`;
}

function browsePage(page) {
  const scope = page.split("/")[0];
  const { all, title, intro } = browseScopes[scope];
  const filters = browseStates[scope];
  const heading = `<div class="page-heading browse-hero"><div><h1>${title}</h1><p>${intro}</p></div>${photo("browse-photo")}</div>`;
  if (!app) {
    if (scope === "resources") {
      const active = page === scope ? "" : page.slice(10);
      const links = [{ id: "", label: all }, ...resourceGroups].map(({ id, label }) => {
        const destination = id ? `resources/${id}` : scope;
        return `<a class="filter-chip" href="${pageHref(destination)}" ${id === active ? 'aria-current="page"' : ""}>${label}</a>`;
      }).join("");
      const groups = active ? [resourceGroupById[active]] : resourceGroups;
      return shell(scope, `${heading}<nav class="filter-chips static-topics" aria-label="資源主題">${links}</nav>
        ${groups.map((group, index) => `<section class="resource-group" aria-labelledby="resource-group-${group.id}">
          <div class="section-heading"><h2 id="resource-group-${group.id}">${group.label}</h2></div>
          <div class="card-grid">${!active && index === 0 ? governmentNoticeEntry() : ""}${resourceArticles.filter(article => article.resource.group === group.id).map(article => articleCard(article, page)).join("")}</div>
        </section>`).join("")}`);
    }
    return shell(scope, `${heading}<div class="card-grid">${sortBrowseArticles(guideArticles).map(article => articleCard(article, page)).join("")}</div>`);
  }
  return shell(scope, `${heading}
    <div class="browse-layout" data-browse-scope="${scope}">
      <details class="browse-topics" ${compactBrowse.matches ? "" : "open"}>
        <summary><strong>主題</strong><span class="current-browse-topic" id="current-browse-topic"></span></summary>
        <nav id="browse-topic-options" aria-label="依主題篩選"></nav>
      </details>
      <div class="browse-content">
        <section class="filter-area" aria-label="搜尋與標籤篩選">
          <label class="search-box">${icon("search")}<span class="sr-only">搜尋文章或標籤</span><input type="search" id="search-box" placeholder="搜尋文章或標籤" autocomplete="off"></label>
          <div class="filter-chips" id="browse-top-tags" role="group" aria-label="篇數最多的標籤"></div>
          <details id="browse-more"><summary>更多標籤</summary><div class="filter-chips" id="browse-other-tags" role="group" aria-label="其他標籤"></div></details>
        </section>
        <section aria-labelledby="browse-result-title">
          <div class="library-results-heading">
            <div class="browse-result-title"><h2 id="browse-result-title"></h2><p id="result-count" class="result-count" aria-live="polite"></p></div>
            <label class="library-sort">排序
              <select id="library-sort">
                <option value="topic">按主題</option>
                <option value="age" ${filters.sort === "age" ? "selected" : ""}>按適用年齡</option>
              </select>
            </label>
          </div>
          <div class="browse-applied" id="browse-applied" hidden></div>
          <div id="results"></div>
          <nav class="browse-pages" id="browse-pages" aria-label="文章分頁" hidden></nav>
        </section>
      </div>
    </div>`);
}

function governmentNoticeTopic(topic) {
  return topic.endsWith("補助") ? "補助" : topic;
}

function governmentNoticeDeadline(milestone) {
  return milestone.label.includes("截止") || milestone.title.includes("截止");
}

function shareButton(label, { title, text = "", anchor = "", style = "text-button", hidden = false }) {
  return `<button type="button" class="${style}" data-action="share" data-share-title="${escapeMarkup(title)}"${text ? ` data-share-text="${escapeMarkup(text)}"` : ""}${anchor ? ` data-share-anchor="${anchor}" aria-label="${escapeMarkup(`${label}，${title}`)}"` : ""}${hidden ? " hidden" : ""}>${icon("share")} ${label}</button>`;
}

function governmentNoticeRow({ date, announcement, milestone }) {
  const dateText = `<time datetime="${date}">${date.slice(5).replace("-", "/")}</time>`;
  if (!announcement) {
    return `<li class="government-notice-row government-notice-today" aria-current="date">
      <span class="government-notice-date">${dateText}</span><p>今天</p>
    </li>`;
  }
  const officialUrl = escapeMarkup(announcement.url);
  const officialLink = `<a class="text-button official-notice-link" href="${officialUrl}" target="_blank" rel="noopener noreferrer">官方公告 ${icon("external")}</a>`;
  const topic = governmentNoticeTopic(announcement.topic);
  if (milestone) {
    return `<li id="${milestone.anchorId}" class="government-notice-row government-notice-milestone${governmentNoticeDeadline(milestone) ? " government-notice-deadline" : ""}">
      <span class="government-notice-date">${dateText}<small>${escapeMarkup(milestone.label)}</small></span>
      <article class="government-notice-record government-notice-key-date">
        <p class="government-notice-meta">${escapeMarkup([announcement.area, topic].join(" · "))}</p>
        <h3>${escapeMarkup(milestone.title)}</h3>
        <p>${escapeMarkup(milestone.detail)}</p>
        <div class="government-notice-links">
          ${officialLink}
          ${app ? shareButton("分享日期", { title: milestone.title, text: `${milestone.title} · ${date} ${milestone.label}`, anchor: milestone.anchorId }) : ""}
        </div>
      </article>
    </li>`;
  }
  const { area, publisher, title, summary, label, resourceId } = announcement;
  const resourcePage = `article/${resourceId}`;
  const county = articleById[resourceId].resource.countyJump && area !== "全國" ? `county-${area}` : "";
  const resourceUrl = county && siteBase?.protocol === "file:"
    ? `${sitePath}index.html?${new URLSearchParams({ county })}#${resourcePage}`
    : pageHref(resourcePage) + (county ? `#${encodeURIComponent(county)}` : "");
  return `<li id="${announcement.anchorId}" class="government-notice-row">
    <span class="government-notice-date">${dateText}<small>${escapeMarkup(label)}</small></span>
    <article class="government-notice-record">
      <p class="government-notice-meta">${[area, publisher, topic].map(escapeMarkup).join(" · ")}</p>
      <h3>${escapeMarkup(title)}</h3>
      <p>${escapeMarkup(summary)}</p>
      <div class="government-notice-links">
        ${officialLink}
        ${app ? shareButton("分享公告", { title, text: [area, topic].join(" · "), anchor: announcement.anchorId }) : ""}
      </div>
      <a class="text-button secondary-notice-link" href="${escapeMarkup(resourceUrl)}">看星泊資源整理</a>
    </article>
  </li>`;
}

function governmentNoticeEntries({ county, topic, view }, today) {
  const area = governmentNoticeCounties[county];
  const topicLabel = governmentNoticeTopics[topic];
  const matches = governmentNotices.filter(announcement =>
    announcement.showOnTimeline !== false &&
    (!area || announcement.area === area || announcement.area === "全國") &&
    (!topicLabel || governmentNoticeTopic(announcement.topic) === topicLabel));
  const dateView = governmentNoticeDateViews[view];
  if (dateView) {
    const end = new Date(`${today}T00:00:00Z`);
    end.setUTCDate(end.getUTCDate() + 29);
    const cutoff = end.toISOString().slice(0, 10);
    return matches.flatMap(announcement => announcement.dates
      .filter(milestone => milestone.date >= today && milestone.date <= cutoff && dateView.matches(milestone))
      .map(milestone => ({ date: milestone.date, announcement, milestone })))
      .sort((first, second) => first.date.localeCompare(second.date));
  }
  const entries = matches.map(announcement => ({ date: announcement.date, announcement }));
  if (view === "all") {
    entries.push(...matches.flatMap(announcement => announcement.dates
      .map(milestone => ({ date: milestone.date, announcement, milestone }))));
  }
  return entries.sort((first, second) => second.date.localeCompare(first.date));
}

function governmentNoticeSections(entries, today = "", idPrefix = "government-notice-year") {
  if (today && entries[0]?.date >= today && entries.at(-1).date < today) {
    const divide = entries.findIndex(entry => entry.date < today);
    entries = [...entries.slice(0, divide), { date: today }, ...entries.slice(divide)];
  }
  const years = new Map();
  for (const entry of entries) {
    const year = entry.date.slice(0, 4);
    if (!years.has(year)) years.set(year, []);
    years.get(year).push(entry);
  }
  return [...years].map(([year, rows]) => `<section aria-labelledby="${idPrefix}-${year}">
    <h2 id="${idPrefix}-${year}">${year} 年</h2>
    <ol class="government-notice-timeline" role="list">${rows.map(governmentNoticeRow).join("")}</ol>
  </section>`).join("");
}

function readGovernmentNoticeFilters(url) {
  const params = browseParams(url);
  const read = (name, values, fallback = "") => {
    const value = params.get(name);
    return Object.hasOwn(values, value) ? value : fallback;
  };
  return {
    county: read("county", governmentNoticeCounties),
    topic: read("topic", governmentNoticeTopics),
    view: read("view", governmentNoticeViews, "all"),
  };
}

function governmentNoticeFilterForm({ county, topic, view }) {
  const options = (values, selected) => Object.entries(values).map(([id, label]) =>
    `<option value="${id}"${id === selected ? " selected" : ""}>${label}</option>`).join("");
  return `<form class="government-notice-filters" aria-label="篩選政府公告">
    <div class="government-notice-pickers">
      <label>縣市
        <select name="county">
          ${options({ "": "全部地區", national: "只看全國" }, county)}
          ${Object.entries(governmentNoticeRegions).map(([region, values]) =>
            `<optgroup label="${region}">${options(values, county)}</optgroup>`).join("")}
        </select>
      </label>
      <label>主題
        <select name="topic">${options({ "": "全部主題", ...governmentNoticeTopics }, topic)}</select>
      </label>
    </div>
    <fieldset class="government-notice-views">
      <legend class="sr-only">時間線顯示方式</legend>
      <div class="government-notice-view-options">
        ${Object.entries(governmentNoticeViews).map(([id, label]) =>
          `<label><input class="sr-only" type="radio" name="view" value="${id}"${id === view ? " checked" : ""}><span>${label}</span></label>`).join("")}
      </div>
    </fieldset>
  </form>`;
}

function governmentNoticeTimeline(filters) {
  return shell("resources", `<div class="government-notice-page">
    <a class="text-button back-link" href="${pageHref("resources")}">${icon("back")} 回資源專區</a>
    <header class="page-heading government-notice-heading">
      <h1>${governmentNoticesTitle}</h1>
      <p>${governmentNoticesDescription}</p>
      <p class="government-notice-credit">本頁部分公告資料由<a href="https://gov-radar.data.openfun.app/" target="_blank" rel="noopener noreferrer">歐噴資料庫「全政府公告」資料集</a>彙整提供。</p>
    </header>
    ${filters ? `${governmentNoticeFilterForm(filters)}
      <div class="government-notice-filter-actions">
        ${shareButton("分享篩選結果", { title: governmentNoticesTitle, style: "text-button government-notice-share-results", hidden: true })}
        <button type="button" class="text-button government-notice-clear" hidden>清除篩選</button>
      </div>` : ""}
    ${filters ? `<details class="government-notice-future" hidden>
      <summary class="text-button"><span class="future-expand">顯示半年後的公告與日期</span><span class="future-collapse">收合半年後的公告與日期</span> ${icon("chevron")}</summary>
      <div class="government-notice-future-results"></div>
    </details>` : ""}
    <div class="government-notice-results">${filters ? "" : governmentNoticeSections(governmentNoticeEntries({ view: "all" }))}</div>
    ${filters ? `<button type="button" class="button secondary government-notice-more" hidden>顯示更多</button>
      <div class="government-notice-empty" hidden>
        <h2></h2>
        <button type="button" class="button secondary"></button>
      </div>` : ""}
  </div>`);
}

function governmentNoticeQuery({ county, topic, view }) {
  return { county, topic, view: view === "all" ? "" : view };
}

function updateGovernmentNoticeUrl(filters) {
  const url = new URL(location.href);
  const hashQuery = url.hash.indexOf("?");
  const useHash = url.protocol === "file:" || hashQuery !== -1;
  const params = useHash ? new URLSearchParams(browseParams(url)) : url.searchParams;
  for (const [name, value] of Object.entries(governmentNoticeQuery(filters))) {
    if (value) params.set(name, value);
    else params.delete(name);
  }
  if (useHash) {
    const hashPath = hashQuery === -1 ? `#${governmentNoticesPage}` : url.hash.slice(0, hashQuery);
    url.hash = `${hashPath}?${params}`;
  } else if (governmentNoticeAnchor.test(url.hash)) url.hash = "";
  if (url.href !== location.href) history.pushState(history.state, "", url);
  renderedUrl = location.href;
}

function mountGovernmentNoticeFilters() {
  const form = app.querySelector(".government-notice-filters");
  const results = app.querySelector(".government-notice-results");
  const clear = app.querySelector(".government-notice-clear");
  const share = app.querySelector(".government-notice-share-results");
  const future = app.querySelector(".government-notice-future");
  const futureResults = future.querySelector(".government-notice-future-results");
  const more = app.querySelector(".government-notice-more");
  const empty = app.querySelector(".government-notice-empty");
  const emptyAction = empty.querySelector("button");
  let olderYearsShown = 0;
  const formValues = () => Object.fromEntries(new FormData(form));

  function refresh({ revealOlderYear = false, targetHash = "" } = {}) {
    const filters = formValues();
    const { county, topic, view } = filters;
    const dateView = governmentNoticeDateViews[view];
    const today = taipeiCalendarDate.format(new Date());
    const entries = governmentNoticeEntries(filters, today);
    const cutoffDate = new Date(`${today}T00:00:00Z`);
    const day = cutoffDate.getUTCDate();
    cutoffDate.setUTCDate(1);
    cutoffDate.setUTCMonth(cutoffDate.getUTCMonth() + 7);
    cutoffDate.setUTCDate(0);
    cutoffDate.setUTCDate(Math.min(day, cutoffDate.getUTCDate()));
    const cutoff = cutoffDate.toISOString().slice(0, 10);
    const futureEntries = entries.filter(entry => entry.date > cutoff);
    const currentYear = today.slice(0, 4);
    const years = new Set(entries.map(({ date }) => date.slice(0, 4)));
    const olderYears = [...years].filter(year => year < currentYear);
    const targetNotice = targetHash.match(governmentNoticeAnchor);
    let targetId;
    if (targetNotice) {
      targetId = targetHash.slice(1);
      const exact = entries.find(({ announcement, milestone }) => (milestone || announcement).anchorId === targetId);
      // If a date was corrected or removed, the underlying notice can still be opened.
      const target = exact ?? entries.find(({ announcement, milestone }) => !milestone && announcement.anchorId === targetNotice[1]);
      if (target) {
        targetId = (target.milestone || target.announcement).anchorId;
        olderYearsShown = olderYears.indexOf(target.date.slice(0, 4)) + 1;
        if (target.date > cutoff) future.open = true;
      }
    }
    const earliestYear = olderYears[olderYearsShown - 1] ?? currentYear;
    const visibleEntries = entries.filter(({ date }) => date <= cutoff && date >= `${earliestYear}-01-01`);
    clear.hidden = !county && !topic && view === "all";
    share.hidden = clear.hidden || !entries.length;
    more.hidden = olderYearsShown >= olderYears.length;
    empty.hidden = entries.length > 0;
    empty.querySelector("h2").textContent = dateView
      ? `30 天內沒有符合的${dateView.label}`
      : "目前沒有符合的公告或日期";
    emptyAction.textContent = dateView ? "查看全部動態" : "清除篩選";
    future.hidden = futureEntries.length === 0;
    futureResults.innerHTML = governmentNoticeSections(futureEntries, "", "government-notice-future-year");
    results.innerHTML = governmentNoticeSections(visibleEntries, view === "all" ? today : "");
    if (revealOlderYear) {
      results.querySelector(`#government-notice-year-${earliestYear} + .government-notice-timeline a`)?.focus();
    }
    return targetId ? document.getElementById(targetId) : null;
  }

  function apply() {
    olderYearsShown = 0;
    future.open = false;
    app.querySelector(".share-manual")?.remove();
    updateGovernmentNoticeUrl(formValues());
    refresh();
  }

  function clearFilters(keepCountyAndTopic = false) {
    if (keepCountyAndTopic) form.elements.view.value = "all";
    else {
      form.elements.county.value = "";
      form.elements.topic.value = "";
      form.elements.view.value = "all";
    }
    apply();
    form.elements.county.focus();
  }

  form.addEventListener("submit", event => event.preventDefault());
  form.addEventListener("change", apply);
  clear.addEventListener("click", () => clearFilters());
  emptyAction.addEventListener("click", () => clearFilters(Boolean(governmentNoticeDateViews[form.elements.view.value])));
  more.addEventListener("click", () => {
    olderYearsShown += 1;
    refresh({ revealOlderYear: true });
  });
  return refresh({ targetHash: location.hash });
}

const normalizeSearch = value => value.normalize("NFKC").toLowerCase().replaceAll("台", "臺").trim();

function articleSearchText(article) {
  if (!searchIndex.has(article.id)) {
    const articleText = article.sections.flatMap(section => [
      section.heading, ...(section.paragraphs || []), ...(section.list?.items || []),
      ...(section.taiwanEvidence || []).map(paragraph => paragraph.text),
      ...(section.evidence || []).map(paragraph => paragraph.text),
      ...(section.sourceNotes || []).map(note => `${sources[note.id].authors || sources[note.id].publisher} ${note.text}`),
      ...(section.experiences || []).map(({ title, preview, text }) => `${title} ${preview} ${text}`),
    ]);
    const tags = article.tags || [];
    const introduction = article.introduction?.paragraphs.map(({ text }) => text) || [];
    const content = [article.title, article.summary, article.introduction?.heading, ...introduction,
      articleTopic(article).label, article.resource?.audience, article.resource?.contact,
      ...(article.keywords || []), ...(article.genderTags || []),
      ...tags, ...tags.flatMap(tag => browseTagSettings.aliases[tag] || []),
      ...article.situations.flatMap(id => [situationById[id].label, situationById[id].prompt]), ...articleText];
    searchIndex.set(article.id, normalizeSearch(content.join(" ").replace(/<[^>]*>/g, " ")));
  }
  return searchIndex.get(article.id);
}

function matchesTag(article, tag) {
  return !tag || tagMembers(tag).some(member => article.tags?.includes(member));
}

function countBrowseTags(articles) {
  const counts = new Map();
  for (const article of articles) {
    for (const tag of article.tags || []) counts.set(tag, (counts.get(tag) || 0) + 1);
    for (const group of tagGroups) {
      if (matchesTag(article, group)) counts.set(group, (counts.get(group) || 0) + 1);
    }
  }
  return counts;
}

function renderTagOptions(filters, candidates) {
  const counts = countBrowseTags(candidates);
  if (filters.tag && !counts.has(filters.tag)) counts.set(filters.tag, 0);
  const ordered = [...counts].sort(([first, a], [second, b]) => b - a || compareTagLabels(first, second));
  const chip = ([tag, count]) => `<button type="button" class="filter-chip tag-filter" data-browse-tag="${escapeMarkup(tag)}" aria-pressed="${filters.tag === tag}">${escapeMarkup(tag || "全部標籤")} <span class="facet-count">${count}</span></button>`;
  const visible = ordered.slice(0, 6);
  const other = ordered.slice(visible.length);
  app.querySelector("#browse-top-tags").innerHTML = [["", candidates.length], ...visible].map(chip).join("");
  app.querySelector("#browse-other-tags").innerHTML = other.map(chip).join("");
  const details = app.querySelector("#browse-more");
  details.hidden = !other.length;
  if (!other.length) details.open = false;
}

function renderAppliedFilters(scope, filters) {
  const token = (id, label) => `<button type="button" class="applied-token" data-browse-remove="${id}" aria-label="移除${escapeMarkup(label)}">${escapeMarkup(label)} <span aria-hidden="true">×</span></button>`;
  const parts = [];
  if (filters.topic) parts.push(token("topic", `主題 · ${browseTopicLabel(filters.topic)}`));
  if (filters.tag) parts.push(token("tag", `標籤 · ${filters.tag}`));
  if (filters.query.trim()) parts.push(token("query", `搜尋 · ${filters.query.trim()}`));
  const applied = app.querySelector("#browse-applied");
  applied.hidden = !parts.length;
  applied.innerHTML = parts.join("") +
    (parts.length > 1 ? '<button class="text-button" data-action="clear-browse">清除篩選</button>' : "") +
    (scope !== "search" && filters.tag ? `<a class="text-button browse-all-search" href="${browseHref("search", { tag: filters.tag })}" data-browse-reset>全站搜尋「${escapeMarkup(filters.tag)}」</a>` : "");
}

function refreshBrowse() {
  const page = route();
  const scope = page.split("/")[0];
  const { all, items } = browseScopes[scope];
  const filters = browseStates[scope];
  const terms = normalizeSearch(filters.query).split(/\s+/).filter(Boolean);
  const queried = items.filter(article => terms.every(term => term === "男" || term === "女"
    ? article.genderTags?.includes(term) : articleSearchText(article).includes(term)));
  const matchingTopic = queried.filter(article => !filters.topic || articleTopicId(article) === filters.topic);
  const matches = sortBrowseArticles(matchingTopic.filter(article => matchesTag(article, filters.tag)), filters.sort);
  const pages = Math.max(1, Math.ceil(matches.length / browsePageSize));
  filters.page = Math.min(filters.page, pages);
  app.querySelector("#browse-topic-options").innerHTML = browseTopicOptions(scope, filters,
    queried.filter(article => matchesTag(article, filters.tag)));
  app.querySelector("#current-browse-topic").textContent = browseTopicLabel(filters.topic) || all;
  renderTagOptions(filters, matchingTopic);
  renderAppliedFilters(scope, filters);
  app.querySelector("#browse-result-title").textContent = filters.topic || filters.tag || terms.length ? "篩選結果" : all;
  app.querySelector("#result-count").textContent = `${matches.length} 篇文章`;
  const results = matches.slice((filters.page - 1) * browsePageSize, filters.page * browsePageSize);
  const noticeEntry = page === "resources" && filters.page === 1 && !filters.tag && !terms.length
    ? governmentNoticeEntry() : "";
  app.querySelector("#results").innerHTML = results.length
    ? `<div class="card-grid">${noticeEntry}${results.map(article => articleCard(article, page, filters.tag)).join("")}</div>`
    : `<div class="empty">${icon("search")}<h3>目前找不到符合的文章</h3><button class="button secondary" data-action="clear-browse">清除篩選</button></div>`;
  const pager = app.querySelector("#browse-pages");
  pager.hidden = pages === 1;
  pager.innerHTML = pages > 1 ? `<button class="button secondary" data-browse-page="${filters.page - 1}" ${filters.page === 1 ? "disabled" : ""}>上一頁</button>
    <span aria-live="polite">第 ${filters.page}／${pages} 頁</span>
    <button class="button secondary" data-browse-page="${filters.page + 1}" ${filters.page === pages ? "disabled" : ""}>下一頁</button>` : "";
  const search = app.querySelector("#search-box");
  if (search.value !== filters.query) search.value = filters.query;
}

function articleSourceLinks(references) {
  return `<ul class="article-source-links">${references.map(({ id }) => {
    const source = sources[id];
    return `<li><a class="article-source-link" href="${source.url}" target="_blank" rel="noopener noreferrer">
      <span>${source.name} ${icon("external")}</span>
      <small class="source-authors">${source.authors || source.publisher}</small>
    </a></li>`;
  }).join("")}</ul>`;
}

function inlineSourceLinks(sourceIds, page) {
  const multiple = sourceIds.length > 1;
  const links = sourceIds.map(id => {
    const { name, url } = sources[id];
    const label = multiple ? name : `查看原文<span class="sr-only">（${name}）</span>`;
    const href = page ? `${url}#page=${page}` : url;
    return `<a class="article-evidence-source" href="${href}" target="_blank" rel="noopener noreferrer">${label} ${icon("external")}</a>`;
  }).join(" · ");
  return multiple ? `查看原文 ${links}` : links;
}

function articleIntroduction(introduction) {
  if (!introduction) return "";
  return `<section class="article-part article-introduction" aria-labelledby="article-introduction-title">
    <h2 id="article-introduction-title">${escapeMarkup(introduction.heading)}</h2>
    ${introduction.paragraphs.map(({ text, sourceIds }) => `<p>${escapeMarkup(text)} <span class="article-introduction-sources">${inlineSourceLinks(sourceIds)}</span></p>`).join("")}
  </section>`;
}

function articleEvidence(section) {
  const notes = (section.sourceNotes || []).map(({ id, text }) => ({ id, text, sourceIds: [id] }));
  const paragraphs = [
    ...(section.taiwanEvidence || []),
    ...notes.filter(note => sources[note.id].taiwanSource),
    ...(section.evidence || []),
    ...notes.filter(note => !sources[note.id].taiwanSource),
  ];
  return paragraphs.length ? `<div class="article-evidence">
    ${paragraphs.map(({ id, text, sourceIds }) => `<p${id ? ' class="article-source-note"' : ""}>${text} <span class="article-evidence-references">${inlineSourceLinks(sourceIds)}</span></p>`).join("")}
  </div>` : "";
}

function articleExperiences(experiences) {
  if (!experiences?.length) return "";
  return `<div class="article-experiences">${experiences.map(({ title, preview, text, id, page }) => `<details class="article-experience">
    <summary>
      <span class="experience-title">${title}</span>
      <span class="experience-preview">${preview}</span>
    </summary>
    <div class="experience-detail">
      <p>${text}</p>
      ${inlineSourceLinks([id], page)}
    </div>
  </details>`).join("")}</div>`;
}

const backToTopButton = `<button class="button secondary back-to-top" type="button" data-action="back-to-top" hidden>${icon("up")} 回到頂端</button>`;

function updateBackToTop() {
  const button = app.querySelector(".back-to-top");
  if (button) button.hidden = window.scrollY < 240;
}

function resourceOverview(article) {
  const { audience, contact, officialSources, countyJump } = article.resource;
  const checked = article.reviewChecked;
  return `<dl class="resource-facts">
    <div><dt>適用對象</dt><dd>${audience}</dd></div>
    <div><dt>去哪裡問</dt><dd>${contact}</dd></div>
    <div><dt>官方資料</dt><dd class="official-links">${officialSources.map(id => `<a href="${sources[id].url}" target="_blank" rel="noopener noreferrer">${sources[id].name} ${icon("external")}</a>`).join("")}</dd></div>
    <div><dt>${article.updatedAt === checked ? "最後更新與查核日" : "最後查核日"}</dt><dd><time datetime="${checked}">${articleDate.format(new Date(checked))}</time></dd></div>
  </dl>
  ${app && countyJump ? `<form class="county-picker" aria-label="依縣市查詢">
    <label for="county-select">跳到縣市</label>
    <div><select id="county-select" required><option value="">選擇縣市</option></select><button class="button secondary">前往</button></div>
  </form>` : ""}`;
}

function articleParagraph(paragraph) {
  const withArticleLinks = paragraph.replace(/href="#(article\/[a-z0-9-]+)"/g, (_, page) => `href="${pageHref(page)}"`);
  const countyHeading = /<span class="county-entry">(<strong class="county-name">([\p{Script=Han}]+)<\/strong>(?:<span class="county-budget">[^<]*<\/span>)?)/u;
  return withArticleLinks.replace(countyHeading, (_, heading, name) => {
    const copyButton = app ? `<button type="button" class="text-button county-copy" data-action="copy-county-link" aria-label="複製${name}的連結">複製連結</button>` : "";
    return `<span class="county-entry" id="county-${name}"><span class="county-heading"><span>${heading}</span>${copyButton}</span>`;
  });
}

function jumpToCounty(entry) {
  const name = entry.querySelector(".county-name");
  name.tabIndex = -1;
  name.focus({ preventScroll: true });
  entry.scrollIntoView({ block: "start" });
}

async function copyCountyLink(entry) {
  const url = new URL(publicPath(route()), document.body.dataset.publicUrl);
  url.hash = entry.id;
  try {
    await navigator.clipboard.writeText(url.href);
    notify("已複製縣市連結");
  } catch {
    window.prompt("請複製這個縣市連結", url.href);
  }
}

async function sharePage(button) {
  const page = route();
  const from = location.href;
  const url = new URL(publicPath(page), document.body.dataset.publicUrl);
  const { shareTitle, shareText, shareAnchor } = button.dataset;
  if (shareAnchor) url.hash = shareAnchor;
  else if (page === governmentNoticesPage) {
    const filters = readGovernmentNoticeFilters(new URL(from));
    for (const [name, value] of Object.entries(governmentNoticeQuery(filters))) {
      if (value) url.searchParams.set(name, value);
    }
  }
  const shareData = { title: shareTitle, url: url.href, ...(shareText ? { text: shareText } : {}) };
  app.querySelector(".share-manual")?.remove();
  if (navigator.share && (!navigator.canShare || navigator.canShare(shareData))) {
    try {
      await navigator.share(shareData);
      return;
    } catch (error) {
      if (error.name === "AbortError" || error.name === "InvalidStateError") return;
    }
  }
  try {
    await navigator.clipboard.writeText(url.href);
    if (button.isConnected && location.href === from) notify("已複製連結");
  } catch {
    if (!button.isConnected || location.href !== from) return;
    const label = document.createElement("label");
    label.className = "share-manual";
    label.textContent = "請手動複製連結";
    const field = document.createElement("input");
    field.type = "url";
    field.readOnly = true;
    field.value = url.href;
    label.append(field);
    app.querySelector(".share-manual")?.remove();
    button.parentElement.after(label);
    field.focus();
    field.select();
  }
}

function readerTags(article) {
  const tags = article.tags || [];
  const total = tags.length + (article.genderTags?.length || 0);
  if (!total) return "";
  const visible = tags.slice(0, 5);
  const other = tags.slice(visible.length);
  return `<section class="article-section reader-tags" aria-labelledby="article-tags-title">
    <h2 id="article-tags-title">文章標籤 <span>· ${total} 個</span></h2>
    <div class="article-tags">${visible.length ? tagLinks(visible, "主題標籤", siteTagCounts) : ""}${articleTags(article)}</div>
    ${other.length ? `<details class="reader-tag-more">
      <summary class="text-button reader-tag-toggle">
        <span class="reader-tag-expand">另外 ${other.length} 個標籤</span>
        <span class="reader-tag-collapse">收合標籤</span>
        ${icon("chevron")}
      </summary>
      ${tagLinks(other, "其餘文章標籤", siteTagCounts)}
    </details>` : ""}
  </section>`;
}

function articlePage(article) {
  const category = articleTopic(article);
  const dismissed = state.dismissed.includes(article.id);
  const sourceNotes = article.sections.flatMap(section => section.sourceNotes || []);
  const listedNoteSources = new Set(sourceNotes.map(({ id }) => id));
  for (const experience of article.sections.flatMap(section => section.experiences || [])) {
    const { id } = experience;
    if (sources[id].reuseStatus === "attributed-summary" && !listedNoteSources.has(id)) {
      sourceNotes.push(experience);
      listedNoteSources.add(id);
    }
  }
  const references = [
    { id: article.related, section: article.sourceSection },
    ...(article.additionalSources || []),
    ...sourceNotes,
  ];
  const listedSources = new Set(references.map(({ id }) => id));
  for (const { sourceIds } of article.introduction?.paragraphs || []) {
    for (const id of sourceIds) {
      if (listedSources.has(id)) continue;
      references.push({ id, section: sources[id].reviewScope });
      listedSources.add(id);
    }
  }
  references.sort((first, second) => Number(sources[second.id].taiwanSource) - Number(sources[first.id].taiwanSource));
  const relatedArticles = article.relatedArticles || [];
  const origin = globalThis.history?.state?.articleOrigin || (article.resource ? "resources" : "library");
  const section = origin.split("/")[0];
  const originLabel = { home: "回首頁", library: `回${guideTitle}`, resources: "回資源專區", saved: "回收藏", search: "回全站搜尋" }[section];
  const originHref = Object.hasOwn(browseStates, section) ? browseHref(origin, browseStates[section]) : pageHref(origin);
  return shell(section, `<div class="article-page">
    <a class="text-button back-link" href="${escapeMarkup(originHref)}">${icon("back")} ${originLabel}</a>
    <header class="article-heading">
      <div class="feature-label"><a class="pill topic-link ${category.color}" href="${articleTopicHref(article)}" data-browse-reset>${icon(category.icon)} ${category.label}</a>${articleAge(article)}</div>
      <h1>${article.title}</h1>
      ${article.updatedAt && (!article.resource || article.updatedAt !== article.reviewChecked) ? `<p class="article-updated">最後更新日期 <time datetime="${article.updatedAt}">${articleDate.format(new Date(article.updatedAt))}</time></p>` : ""}
      <p>${article.summary}</p>
      ${article.resource ? resourceOverview(article) : ""}
      ${article.summaryLink ? `<a class="button secondary article-summary-link" href="${pageHref(`article/${article.summaryLink.articleId}`)}">${article.summaryLink.label}</a>` : ""}
    </header>
    <details class="source-panel">
      <summary class="source-panel-toggle">
        <span>${article.status === "demo" ? "延伸閱讀" : "資料來源"}</span>
        <span class="source-count">共 ${references.length} 筆</span>
        ${icon("chevron")}
      </summary>
      <div class="source-panel-content">
        <div class="source-editorial">
          <p><a href="${pageHref("about")}">星泊整理</a></p>
          ${!article.resource ? `<p>主要資料查核日 <time datetime="${article.reviewChecked}">${articleDate.format(new Date(article.reviewChecked))}</time></p>
          <p>查核日記錄主要引用資料的核對時間，文章更新日期列在頁首。</p>` : ""}
        </div>
        ${articleSourceLinks(references)}
        <details class="source-details">
          <summary>引用說明與署名</summary>
          ${article.status === "demo" ? "<p>文中的做法是用於測試閱讀流程的原創情境示範。</p>" : ""}
          ${references.map(({ id, section }) => {
            const source = sources[id];
            return `<div class="article-source">
              ${references.length > 1 ? `<strong>${source.name}</strong>` : ""}
              ${section ? `<p>${section}</p>` : ""}
              <small>${source.rights}</small>
              ${source.attribution ? `<small>${source.attribution}</small>` : ""}
              ${source.reuseStatus === "noncommercial-adaptation-permitted" ? `<small><a href="${source.license}" target="_blank" rel="noopener noreferrer">${source.licenseName}</a></small>` : ""}
            </div>`;
          }).join("")}
          <p class="article-age-note">${article.ageNote.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;")}</p>
        </details>
      </div>
    </details>
    ${articleIntroduction(article.introduction)}
    <div class="article-body">
      ${article.sections.map(section => {
        const listTag = section.list?.ordered ? "ol" : "ul";
        return `<section class="article-part">
          <h2>${section.heading}</h2>
          ${(section.paragraphs || []).map(paragraph => `<p>${articleParagraph(paragraph)}</p>`).join("")}
          ${section.list?.items?.length ? `<${listTag} class="article-list">
            ${section.list.items.map(item => `<li>${item}</li>`).join("")}
          </${listTag}>` : ""}
          ${articleEvidence(section)}
          ${articleExperiences(section.experiences)}
        </section>`;
      }).join("")}
    </div>
    ${app ? `<div class="article-actions" role="group" aria-label="文章操作">
      <div class="article-share">
        ${shareButton("分享這篇文章", { title: article.title, style: "button secondary" })}
        ${bookmarkButton(article, true)}
        <button type="button" class="button secondary" data-action="toggle-recommendation" data-article="${article.id}">${icon(dismissed ? "eye" : "eyeOff")} ${dismissed ? "恢復推薦" : "不再顯示於推薦"}</button>
      </div>
    </div>` : ""}
    ${readerTags(article)}
    ${relatedArticles.length ? `<section class="article-section article-related" aria-labelledby="article-related-title">
      <h2 id="article-related-title">相關文章</h2>
      <ul>${relatedArticles.map(id => `<li><a class="text-button" href="${pageHref(`article/${id}`)}">${articleById[id].title} ${icon("arrow")}</a></li>`).join("")}</ul>
    </section>` : ""}
    ${app ? `${notesSection(article.id)}${backToTopButton}` : ""}
  </div>`);
}

function savedPage() {
  const items = state.saved.map(id => articleById[id]).filter(Boolean);
  const personalRecords = withdrawnArticles.filter(article => state.saved.includes(article.id) || readNotes(article.id).length);
  return shell("saved", `<div class="page-heading"><h1>我的收藏</h1><p>收藏的${guideTitle}和資源都在這裡。</p></div>
    ${items.length ? `<div class="card-grid">${items.map(article => articleCard(article, "saved")).join("")}</div>`
    : `<div class="empty">${icon("bookmark")}<h2>目前沒有已收錄文章的收藏</h2><p>在文章裡點「收藏這篇」，就會出現在這裡。</p><a class="button primary" href="${pageHref("library")}">去逛${guideTitle} ${icon("arrow")}</a></div>`}
    ${personalRecords.length ? `<section class="article-section"><h2>已暫停收錄的個人紀錄</h2><p>原文內容已下架，你的收藏紀錄與筆記仍保留在這個瀏覽器。</p><ul>${personalRecords.map(article => `<li><a href="${pageHref(`article/${article.id}`)}">${article.title} · 查看筆記</a></li>`).join("")}</ul></section>` : ""}`);
}

function withdrawnArticlePage(article) {
  return shell("saved", `<div class="article-page">
    <a class="text-button back-link" href="${pageHref("saved")}">${icon("back")} 回個人紀錄</a>
    <header class="article-heading"><h1>${article.title}</h1><p>這篇內容已暫停收錄，因為目前缺少針對 ASD 的資料依據。你先前的筆記仍可在下方查看和編輯。</p></header>
    ${notesSection(article.id)}
    ${backToTopButton}
  </div>`);
}

function settings() {
  const profile = state.profile;
  return shell("settings", `<div class="page-heading"><h1>我的設定</h1><p>管理孩子的基本資料、主題偏好和本機資料。</p></div>
    <div class="settings-list">
      <section class="settings-card"><div class="section-heading"><h2>孩子資料與照顧偏好</h2>
        ${profile ? `<a class="button secondary" href="${pageHref("edit")}" data-action="edit">編輯偏好</a>` : '<button class="button primary" data-action="start">開始設定</button>'}</div>
        ${profile ? profileSummary(profile) : '<p>完成簡單設定，首頁就會依你選的主題推薦內容。</p>'}</section>
      <section class="settings-card"><h2>${icon("lock")} 這個瀏覽器的資料</h2>
        <p>${storageAvailable ? "孩子資料、偏好、收藏和筆記儲存在這個瀏覽器。" : "這個瀏覽器目前無法儲存資料。"}</p>
        <div class="settings-actions">
          <button type="button" class="button secondary" data-action="export-notes">匯出筆記（.txt）</button>
          <button class="button secondary danger-text" data-action="ask-reset">清除本機資料</button>
          <a class="button plain" href="${pageHref("privacy")}">隱私權說明 ${icon("arrow")}</a>
        </div></section>
      <section class="settings-card"><h2>${icon("book")} 關於手冊</h2>
        <div class="settings-actions">
          <a class="text-button" href="${pageHref("about")}">關於星泊 ${icon("arrow")}</a>
          <a class="text-button" href="${pageHref("sources")}">查看所有資料來源 ${icon("arrow")}</a>
        </div></section>
    </div>`);
}

function edit() {
  return shell("settings", `<div class="page-heading"><a class="text-button back-link" href="${pageHref("settings")}">${icon("back")} 我的設定</a>
    <h1>調整照顧偏好</h1><p>更新孩子的生活階段，或調整你想優先看的主題。</p></div>
    <div class="settings-list">
      <section class="settings-card"><h2>孩子基本資料</h2>${basics()}</section>
      <section class="settings-card"><h2>想優先看的主題</h2>${topicOptions()}</section>
      <div class="setup-actions"><a href="${pageHref("settings")}" class="button secondary">取消</a><button class="button primary" data-action="save-edit">儲存設定 ${icon("check")}</button></div>
    </div>`);
}

function sourcesPage() {
  return shell("settings", `<div class="page-heading"><a class="text-button back-link" href="${pageHref("settings")}">${icon("back")} 回我的設定</a>
    <h1>資料來源</h1><p>查找原文、出處與使用條件。示範情境在文章內另行標示。</p></div>
    <div class="settings-list">${Object.values(sources).map(source => `<article class="settings-card">
      <h2>${source.name}</h2>
      <small class="source-authors">${source.authors || source.publisher}</small>
      <p>${source.description}</p>
      <a class="text-button" href="${source.url}" target="_blank" rel="noopener noreferrer">閱讀原文 ${icon("external")}</a>
      <details class="source-details">
        <summary>${source.reuseStatus === "attributed-summary" ? "引用說明與署名" : "授權資訊"}</summary>
        <p>${source.rights}</p>
        ${source.attribution ? `<p>${source.attribution}</p>` : ""}
        ${source.licenseName === "CC BY 4.0" ? `<small class="source-license-url">${source.license}</small>` : source.license ? `<a class="text-button" href="${source.license}" target="_blank" rel="noopener noreferrer">${source.licenseName} ${icon("external")}</a>` : ""}
      </details>
    </article>`).join("")}</div>`);
}

function aboutPage() {
  return shell("settings", `<div class="article-page">
    <header class="article-heading about-intro">
      <h1>關於星泊</h1>
      <p>我是一位亞斯兒的爸爸。從孩子被診斷出自閉症以來，孩子的媽媽用盡所有心力為孩子爭取了許多資源。身為一位豬隊友，我在旁邊看著這一切，除了為老婆感到不捨外，也發現有些知識、經驗和資源並不是這麼容易取得。</p>
      <p>在孩子漸入佳境的同時，我也開始有了一些餘裕能夠回饋社會。我希望可以讓更多感到徬徨或無助的家長能找到一些可靠的資訊來源，所以我做了星泊，希望自閉症孩子的家長，在孩子每個成長階段都能在這裡找到當下用得上的資訊與資源。</p>
      <p>星泊免費開放閱讀，目前沒有營利計畫。</p>
    </header>
    <div class="settings-list">
      <section class="settings-card">
        <h2>編輯與查核</h2>
        <p>星泊由自閉症孩子的家長整理。日常照顧指南參考研究及衛教資料，臺灣早療、特教和補助資源以主管機關公告、申辦資訊與表件為依據。</p>
        <p>文章更新日期記錄內容調整的時間，資料查核日記錄主要引用資料或官方辦法的核對時間。各篇的「資料來源」可展開查看原文與引用範圍。</p>
      </section>
      <section class="settings-card">
        <h2>資料來源與授權</h2>
        <p>星泊整理公開資訊，標註出處與原文連結。引用或改寫時，會依各來源的授權條件處理，尊重原作者的著作權。</p>
        <p>如果你發現本站可能侵犯著作權，請來信附上相關頁面網址與說明。我會在收到信後第一時間處理。</p>
        <a class="text-button" href="${pageHref("sources")}">查看所有資料來源 ${icon("arrow")}</a>
      </section>
      <section class="settings-card">
        <h2>聯絡我</h2>
        <p><a href="mailto:luyotw@gmail.com">luyotw@gmail.com</a></p>
      </section>
    </div>
  </div>`);
}

function privacyPage() {
  const origin = history.state?.privacyOrigin;
  const fromSetup = /^setup\/[123]$/.test(origin);
  const backHref = fromSetup ? `#${origin}` : origin === "welcome" ? "#welcome" : "#settings";
  const backLabel = fromSetup ? "回到首次設定" : origin === "welcome" ? "回到歡迎頁" : "回到我的設定";
  return shell("settings", `<div class="article-page">
    <a class="text-button back-link" href="${backHref.startsWith("#") ? pageHref(backHref.slice(1)) : backHref}">${icon("back")} ${backLabel}</a>
    <header class="page-heading">
      <h1>隱私權說明</h1>
      <p>星泊免登入。你填的資料和筆記由這個瀏覽器保存，推薦和搜尋也在瀏覽器內完成。</p>
      <p class="article-updated">最後更新日期 <time datetime="2026-12-03">2026 年 12 月 3 日</time></p>
    </header>
    <div class="settings-list">
      <section class="settings-card"><h2>這個瀏覽器會保存什麼</h2>
        <p>孩子的年齡區間和想了解的主題都可以略過。首頁依年齡區間和勾選的主題安排推薦。收藏、不再推薦的文章，以及筆記內容和建立時間，也會留在這個瀏覽器。</p>
        <p>這些資料只留在本機，通常會保留到你刪除或瀏覽器清除為止。共用同一個瀏覽器設定檔的人可能看得到已存的資料。</p>
      </section>
      <section class="settings-card"><h2>怎麼修改或清除資料</h2>
        <p>到「我的設定」可修改偏好，文章內可編輯或刪除筆記。要一次清除孩子資料、偏好、收藏、不再推薦的文章和筆記，可在「我的設定」選「清除本機資料」，也可以從瀏覽器設定清除本站的資料。</p>
        <p>「匯出筆記」會在這個瀏覽器產生文字檔。下載的檔案由你自行保管與刪除。</p>
        <a class="text-button" href="${pageHref("settings")}">前往我的設定 ${icon("arrow")}</a>
      </section>
      <section class="settings-card"><h2>網站託管與外部連結</h2>
        <p>星泊使用 GitHub Pages 提供網頁。GitHub 會基於安全目的記錄並保存訪客的 IP 位址。點開文章的原文等外部連結後，瀏覽資訊由你造訪的網站依其隱私政策處理。</p>
        <a class="text-button" href="https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection" target="_blank" rel="noopener noreferrer">GitHub Pages 資料蒐集說明 ${icon("external")}</a>
      </section>
      ${analyticsId ? `<section class="settings-card">
        <h2>網站流量統計</h2>
        <p>星泊使用 Google Analytics 了解網站流量，Google Analytics 可能使用 Cookie 並收集瀏覽與裝置資訊。孩子的偏好、收藏和筆記儲存在瀏覽器。</p>
        <a class="text-button" href="https://policies.google.com/technologies/partner-sites?hl=zh-TW" target="_blank" rel="noopener noreferrer">Google 資料使用說明 ${icon("external")}</a>
      </section>` : ""}
      <section class="settings-card"><h2>有疑問時</h2>
        <p>歡迎回報網站的隱私或使用問題。GitHub 專案的回報內容會公開，請勿貼上孩子的資料或筆記。</p>
        <a class="text-button" href="https://github.com/luyotw/asd-support/issues" target="_blank" rel="noopener noreferrer">星泊的問題回報區 ${icon("external")}</a>
      </section>
    </div>
  </div>`);
}

function render(focus = false) {
  if (location.hash === "#demo") {
    history.replaceState(null, "", pageHref(state.profile ? "home" : "welcome"));
  }

  renderedUrl = location.href;
  const page = route();
  let countyTarget;
  let noticeTarget;
  if (page === "welcome") app.innerHTML = welcome();
  if (page.startsWith("setup/")) app.innerHTML = onboarding(Number(page.slice(-1)));
  if (page === "home") app.innerHTML = home();
  if (page === governmentNoticesPage) {
    app.innerHTML = governmentNoticeTimeline(readGovernmentNoticeFilters(new URL(location.href)));
    noticeTarget = mountGovernmentNoticeFilters();
  } else if (Object.hasOwn(browseScopes, page.split("/")[0])) {
    readBrowseUrl(page);
    app.innerHTML = browsePage(page);
    refreshBrowse();
  }
  if (page.startsWith("article/")) {
    const id = page.slice(8);
    app.innerHTML = articleById[id] ? articlePage(articleById[id]) : withdrawnArticlePage(withdrawnById[id]);
    const selector = app.querySelector("#county-select");
    if (selector) {
      const requestedCounty = siteBase.protocol === "file:" && new URL(location.href).searchParams.get("county");
      for (const entry of app.querySelectorAll(".county-entry[id]")) {
        selector.add(new Option(entry.querySelector(".county-name").textContent.trim(), entry.id));
        if (location.hash === `#${encodeURIComponent(entry.id)}` || requestedCounty === entry.id) {
          countyTarget = entry;
        }
      }
      if (countyTarget) selector.value = countyTarget.id;
    }
  }
  if (page === "saved") app.innerHTML = savedPage();
  if (page === "about") app.innerHTML = aboutPage();
  if (page === "settings") app.innerHTML = settings();
  if (page === "privacy") app.innerHTML = privacyPage();
  if (page === "edit") {
    draft = structuredClone(state.profile || emptyProfile());
    app.innerHTML = edit();
  }
  if (page === "sources") app.innerHTML = sourcesPage();
  const heading = app.querySelector("h1");
  const metadata = publicMetadata(page);
  const canonical = document.querySelector('link[rel="canonical"]');
  canonical.href = document.body.dataset.publicUrl + (publicPath(page) || "");
  document.title = metadata?.title || (heading ? `${heading.textContent} · 星泊` : `星泊 · ${brandSubtitle}`);
  document.querySelector('meta[name="description"]').content = metadata?.description || publicMetadata("welcome").description;
  countPublicPage(page);
  if (countyTarget) jumpToCounty(countyTarget);
  else if (noticeTarget) {
    noticeTarget.tabIndex = -1;
    noticeTarget.focus({ preventScroll: true });
    noticeTarget.scrollIntoView({ block: "start" });
  } else if (focus) {
    window.scrollTo(0, 0);
    app.querySelector("main").focus({ preventScroll: true });
  }
  updateBackToTop();
}

function handleChange(event) {
  const field = event.target;
  if (field.id === "library-sort") {
    applyBrowseFilters({ sort: field.value });
    return;
  }
  if (field.matches('[data-profile="age"]')) draft.age = field.value;
  if (field.matches("[data-topic]")) {
    draft.topics = [...app.querySelectorAll("[data-topic]:checked")].map(input => input.value);
  }
}

function handleInput(event) {
  const field = event.target;
  if (field.id === "note-text" && !field.value) clearNoteTemplate(field.form);
  if (field.id !== "search-box") return;
  applyBrowseFilters({ query: field.value });
}

function applyBrowseFilters(changes, { focus = "", scroll = false } = {}) {
  const page = route();
  const scope = page.split("/")[0];
  const filters = browseStates[scope];
  Object.assign(filters, { page: 1, ...changes });
  const destination = scope === "resources" ? filters.topic || scope : page;
  const href = browseHref(destination, filters);
  if (destination !== page) go(destination, null, href);
  else {
    const url = new URL(href, location.href);
    if (url.href !== location.href) {
      history.replaceState(history.state, "", url);
      renderedUrl = location.href;
    }
    refreshBrowse();
  }
  if (focus) app.querySelector(focus)?.focus({ preventScroll: !scroll });
}

function handleSubmit(event) {
  const form = event.target;
  if (form.matches(".county-picker")) {
    event.preventDefault();
    const entry = document.getElementById(form.querySelector("select").value);
    if (!entry) return;
    const url = new URL(pageHref(route()), location.href);
    if (siteBase.protocol === "file:") url.searchParams.set("county", entry.id);
    else url.hash = entry.id;
    if (url.href !== location.href) history.pushState(history.state, "", url);
    renderedUrl = location.href;
    jumpToCounty(entry);
    return;
  }
  if (!form.matches(".note-form")) return;
  event.preventDefault();
  const articleId = form.dataset.article;
  const text = form.elements.note.value.trim();
  if (!text) {
    form.elements.note.focus();
    notify("先寫一點內容再儲存");
    return;
  }
  const notes = readNotes(articleId);
  const editing = form.dataset.noteId;
  if (editing && !notes.some(note => note.id === editing)) {
    notify("這則筆記已刪除，可取消編輯後重新新增");
    return;
  }
  const updated = editing ? notes.map(note => note.id === editing ? { ...note, text } : note) :
    [{ id: crypto.randomUUID(), createdAt: new Date().toISOString(), text }, ...notes];
  if (writeNotes(articleId, updated)) {
    refreshNotes(articleId);
    notify(editing ? "筆記已更新" : "已新增筆記");
  }
}

function handleClick(event) {
  const control = event.target.closest("a,button");
  if (!control) return;

  if (control.classList.contains("skip-link")) {
    event.preventDefault();
    app.querySelector("main").focus();
    return;
  }
  const internalPage = control.matches("a[href]") && control.target !== "_blank" && !control.hasAttribute("download") &&
    !event.metaKey && !event.ctrlKey && !event.shiftKey && !event.altKey && event.button === 0
    ? pageFromUrl(new URL(control.href)) : null;
  if (control.matches("a") && !internalPage) return;

  if (control.hasAttribute("data-browse-topic")) {
    const topic = control.dataset.browseTopic;
    if (compactBrowse.matches) app.querySelector(".browse-topics").open = false;
    applyBrowseFilters({ topic }, { focus: compactBrowse.matches ? ".browse-topics summary" : `[data-browse-topic="${CSS.escape(topic)}"]` });
    return;
  }
  if (control.hasAttribute("data-browse-tag")) {
    const current = browseStates[route().split("/")[0]].tag;
    const tag = control.dataset.browseTag === current ? "" : control.dataset.browseTag;
    const more = control.closest("#browse-more");
    if (more) more.open = false;
    const focus = more && tag ? '[data-browse-remove="tag"]' : `[data-browse-tag="${CSS.escape(tag)}"]`;
    applyBrowseFilters({ tag }, { focus, scroll: Boolean(more) });
    return;
  }
  if (control.dataset.browseRemove) {
    const key = control.dataset.browseRemove;
    const focus = { topic: ".browse-topics summary", tag: '[data-browse-tag=""]', query: "#search-box" };
    applyBrowseFilters({ [key]: "" }, { focus: focus[key] });
    return;
  }
  if (control.dataset.browsePage) {
    applyBrowseFilters({ page: Number(control.dataset.browsePage) }, { focus: "#results h3 a", scroll: true });
    return;
  }

  const article = articleById[control.dataset.save];
  if (article) {
    const wasSaved = state.saved.includes(article.id);
    state.saved = wasSaved ? state.saved.filter(id => id !== article.id) : [...state.saved, article.id];
    saveState();
    if (route() === "saved" && wasSaved) {
      const buttons = [...app.querySelectorAll("[data-save]")];
      const priorIndex = buttons.indexOf(control);
      render();
      const remaining = [...app.querySelectorAll("[data-save]")];
      (remaining[Math.min(priorIndex, remaining.length - 1)] || app.querySelector(".empty a")).focus();
    } else {
      control.outerHTML = bookmarkButton(article, control.hasAttribute("data-expanded"));
      app.querySelector(`[data-save="${article.id}"]`).focus();
    }
    notify(wasSaved ? "已取消收藏" : "已加入收藏");
    return;
  }

  switch (control.dataset.action) {
    case "share":
      sharePage(control);
      break;
    case "copy-county-link":
      copyCountyLink(control.closest(".county-entry"));
      break;
    case "apply-note-template":
      applyNoteTemplate(control);
      break;
    case "edit-note": {
      const form = app.querySelector(".note-form");
      const id = control.closest("[data-note-id]").dataset.noteId;
      const note = readNotes(form.dataset.article).find(entry => entry.id === id);
      if (!note) break;
      clearNoteTemplate(form);
      form.dataset.noteId = id;
      form.elements.note.value = note.text;
      form.querySelector('[data-action="cancel-note"]').hidden = false;
      form.elements.note.focus();
      break;
    }
    case "cancel-note": {
      const form = control.closest("form");
      delete form.dataset.noteId;
      clearNoteTemplate(form);
      form.reset();
      control.hidden = true;
      form.elements.note.focus();
      break;
    }
    case "delete-note": {
      if (!window.confirm("刪除這則筆記？")) break;
      const articleId = app.querySelector(".note-form").dataset.article;
      const id = control.closest("[data-note-id]").dataset.noteId;
      if (writeNotes(articleId, readNotes(articleId).filter(note => note.id !== id))) {
        refreshNotes(articleId);
        notify("已刪除筆記");
      }
      break;
    }
    case "next-recommendation": {
      const round = recommendationRound;
      round.index += 1;
      if (round.index === round.order.length) {
        const order = recommendationOrder(state.profile);
        if (order.length > 1 && order[0] === round.order.at(-1)) {
          [order[0], order[1]] = [order[1], order[0]];
        }
        recommendationRound = { order, index: 0 };
      }
      render();
      app.querySelector('[data-action="next-recommendation"]')?.focus({ preventScroll: true });
      break;
    }
    case "back-to-top": {
      const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      app.querySelector("main").focus({ preventScroll: true });
      window.scrollTo({ top: 0, behavior: reducedMotion ? "instant" : "smooth" });
      break;
    }
    case "toggle-recommendation": {
      const id = control.dataset.article;
      const restore = state.dismissed.includes(id);
      state.dismissed = restore ? state.dismissed.filter(articleId => articleId !== id) : [...state.dismissed, id];
      saveState();
      recommendationRound = null;
      control.innerHTML = `${icon(restore ? "eyeOff" : "eye")} ${restore ? "不再顯示於推薦" : "恢復推薦"}`;
      notify(restore ? "已恢復推薦" : "已從首頁推薦移除");
      break;
    }
    case "start":
      draft = structuredClone(state.profile || emptyProfile());
      go("setup/1");
      break;
    case "finish":
    case "save-edit":
      recommendationRound = null;
      state.profile = structuredClone(draft);
      saveState();
      go("home");
      if (control.dataset.action === "save-edit") notify("偏好已更新");
      break;
    case "open-library":
      browseStates.library = newBrowseState(browseStates.library.sort);
      break;
    case "clear-browse":
      applyBrowseFilters({ topic: "", tag: "", query: "" }, { focus: "#search-box" });
      break;
    case "export-notes":
      exportNotes();
      break;
    case "ask-reset":
      resetDialog.showModal();
      break;
    case "reset":
      try {
        localStorage.removeItem(key);
        for (const storageKey of Object.keys(localStorage)) {
          if (storageKey.startsWith(notesPrefix)) localStorage.removeItem(storageKey);
        }
      } catch {
        storageAvailable = false;
      }
      state = emptyState();
      recommendationRound = null;
      draft = emptyProfile();
      for (const scope of Object.keys(browseStates)) browseStates[scope] = newBrowseState();
      resetDialog.close();
      go("welcome");
      notify("已清除本機資料");
      break;
  }
  if (internalPage) {
    event.preventDefault();
    const scope = internalPage.split("/")[0];
    if (control.hasAttribute("data-browse-reset") && Object.hasOwn(browseStates, scope)) {
      browseStates[scope] = newBrowseState(browseStates[scope].sort);
    }
    const origin = control.dataset.origin;
    const entry = origin ? (internalPage === "privacy" ? { privacyOrigin: origin } : { articleOrigin: origin }) : null;
    go(internalPage, entry, control.href);
    if (control.dataset.action === "start-search") app.querySelector("#search-box")?.focus();
  }
}

function publicMetadata(page) {
  const article = page.startsWith("article/") && articleById[page.slice(8)];
  if (article) return {
    title: `${article.seo?.title ?? article.title} · 星泊`,
    description: article.seo?.description ?? article.summary,
    article,
  };
  if (page === "welcome") return {
    title: "星泊｜自閉症（ASD）家庭支持手冊",
    description: "星泊是給自閉症（ASD）孩子照顧者的家庭支持手冊。查找日常照顧、溝通與情緒支持指南，以及臺灣早療、特教鑑定和補助資源。",
  };
  if (page === "about") return {
    title: "關於星泊 · ASD 家庭支持手冊",
    description: "了解星泊成立的初衷、文章如何整理與查核、公開資料的使用方式，以及如何聯絡本站。",
  };
  if (page === "library") return {
    title: "自閉症（ASD）成長指南 · 星泊",
    description: "按主題瀏覽給自閉症（ASD）孩子家庭的成長指南，涵蓋日常作息、溝通、感官、情緒、身體界線及學校生活。",
  };
  if (page === "resources") return {
    title: "臺灣自閉症（ASD）資源專區 · 星泊",
    description: "查找臺灣的自閉症（ASD）家庭資源，包括早療與交通補助、特教鑑定安置、身心障礙證明、愛心卡和投保資訊。",
  };
  if (page === governmentNoticesPage) return {
    title: `${governmentNoticesTitle}｜特教鑑定、補助與愛心卡 · 星泊`,
    description: governmentNoticesDescription,
  };
  const group = page.startsWith("resources/") && resourceGroupById[page.slice(10)];
  if (group) return {
    title: `${group.label}｜臺灣自閉症（ASD）資源 · 星泊`,
    description: `查找自閉症（ASD）家庭的${group.label}資訊，包括${resourceArticles.filter(article => article.resource.group === group.id).map(article => article.title.replace(/[？。]$/, "")).slice(0, 3).join("、")}。`,
  };
  return null;
}

function renderPublicPage(page, root) {
  sitePath = root;
  if (page === "welcome") return welcome();
  if (page === "about") return aboutPage();
  if (page === governmentNoticesPage) return governmentNoticeTimeline();
  if (page === "library" || page.startsWith("resources")) return browsePage(page);
  return articlePage(articleById[page.slice(8)]);
}

if (app) {
  document.addEventListener("change", handleChange);
  document.addEventListener("input", handleInput);
  document.addEventListener("submit", handleSubmit);
  document.addEventListener("click", handleClick);
  compactBrowse.addEventListener("change", () => {
    const topics = app.querySelector(".browse-topics");
    if (topics) topics.open = !compactBrowse.matches;
  });
  window.addEventListener("scroll", updateBackToTop, { passive: true });
  // A history traversal may emit both events. Render the new URL just once.
  const renderNavigation = () => {
    if (renderedUrl !== location.href) render(true);
  };
  window.addEventListener("popstate", renderNavigation);
  window.addEventListener("hashchange", renderNavigation);
  render();
}
