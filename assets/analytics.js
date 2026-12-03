(() => {
  const loader = document.currentScript;
  const id = loader.dataset.measurementId;
  const site = new URL(document.body.dataset.publicUrl);
  if (location.origin !== site.origin) return;

  const key = "starharbor-analytics-consent";
  const disabled = `ga-disable-${id}`;
  const sections = {
    welcome: ["", "星泊首頁"],
    home: ["", "星泊首頁"],
    library: ["library/", "成長指南"],
    resources: ["resources/", "資源專區"],
    article: ["article/", "文章"],
    search: ["search/", "全站搜尋"],
    about: ["about/", "關於星泊"],
  };
  const consent = {
    analytics_storage: "denied",
    ad_storage: "denied",
    ad_user_data: "denied",
    ad_personalization: "denied",
  };
  const readPreference = () => {
    try {
      const saved = localStorage.getItem(key);
      return saved === "granted" || saved === "denied" ? saved : null;
    } catch {
      return null;
    }
  };
  let preference = readPreference();
  let currentPage;
  let viewedPage;
  let lastLocation;
  let tagLoaded = false;

  const notice = document.createElement("aside");
  notice.className = "analytics-notice";
  notice.setAttribute("aria-label", "網站流量統計");
  notice.hidden = true;
  notice.innerHTML = `<p><strong>網站流量統計</strong></p>
    <p>你可以允許星泊使用 Google Analytics 統計頁面瀏覽與流量來源。
      <a href="/#privacy">隱私權說明</a></p>
    <div class="analytics-actions">
      <button class="button secondary" type="button" data-analytics-choice="denied">不允許</button>
      <button class="button primary" type="button" data-analytics-choice="granted">允許統計</button>
    </div>`;
  document.body.append(notice);

  function referrerOrigin() {
    if (!document.referrer) return "";
    const referrer = new URL(document.referrer);
    return ["https:", "http:"].includes(referrer.protocol) && referrer.origin !== site.origin
      ? `${referrer.origin}/` : "";
  }

  function startTag(context) {
    window.dataLayer ??= [];
    window.gtag = function() { window.dataLayer.push(arguments); };
    window.gtag("consent", "default", consent);
    window.gtag("consent", "update", { analytics_storage: "granted" });
    window.gtag("set", { ...context, send_page_view: false });
    window.gtag("js", new Date());
    window.gtag("config", id, {
      ...context,
      send_page_view: false,
      allow_google_signals: false,
      allow_ad_personalization_signals: false,
    });
    const script = document.createElement("script");
    script.async = true;
    script.referrerPolicy = "no-referrer";
    const url = new URL("https://www.googletagmanager.com/gtag/js");
    url.searchParams.set("id", id);
    const revision = new URL(loader.src).searchParams.get("v");
    if (revision) url.searchParams.set("v", revision);
    script.src = url.href;
    document.head.append(script);
    tagLoaded = true;
  }

  function trackPage(section) {
    if (preference !== "granted" || currentPage === viewedPage) return;
    viewedPage = currentPage;
    if (!section) return;
    const [path, title] = section;
    const context = {
      page_title: title,
      page_location: new URL(path, site).href,
      page_referrer: lastLocation || referrerOrigin(),
    };
    if (tagLoaded) window.gtag("set", context);
    else startTag(context);
    window.gtag("event", "page_view", { ...context, send_to: id });
    lastLocation = context.page_location;
  }

  function render(page) {
    currentPage = page;
    const group = page.split("/")[0];
    const section = Object.hasOwn(sections, group) ? sections[group] : null;
    notice.hidden = preference !== null || !section;
    const setting = document.querySelector("#analytics-setting");
    if (setting) {
      setting.hidden = false;
      const enabled = preference === "granted";
      setting.querySelector("[data-analytics-status]").textContent = enabled ? "目前已允許" : "目前未允許";
      const toggle = setting.querySelector("[data-analytics-choice]");
      toggle.dataset.analyticsChoice = enabled ? "denied" : "granted";
      toggle.textContent = enabled ? "關閉流量統計" : "允許統計";
    }
    trackPage(section);
  }

  function updatePreference(next) {
    if (next === preference) return;
    preference = next;
    viewedPage = null;
    window[disabled] = next !== "granted";
    if (tagLoaded) window.gtag("consent", "update", { analytics_storage: next === "granted" ? "granted" : "denied" });
    if (next !== "granted") {
      lastLocation = null;
      for (const name of ["_ga", `_ga_${id.slice(2)}`]) {
        document.cookie = `${name}=; Max-Age=0; Path=/; Secure`;
        document.cookie = `${name}=; Max-Age=0; Path=/; Domain=${site.hostname}; Secure`;
      }
    }
    if (currentPage) render(currentPage);
  }

  window[disabled] = preference !== "granted";
  document.addEventListener("click", event => {
    const choice = event.target.closest("[data-analytics-choice]")?.dataset.analyticsChoice;
    if (!choice) return;
    try {
      localStorage.setItem(key, choice);
    } catch {
      // The choice lasts for this tab when browser storage is unavailable.
    }
    updatePreference(choice);
  });
  window.addEventListener("storage", event => {
    if (event.key === key || event.key === null) updatePreference(readPreference());
  });

  window.starharborAnalytics = { render };
})();
