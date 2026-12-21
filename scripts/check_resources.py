"""Check public sources for changes that may warrant an update to Starharbor."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, quote, urlencode, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://starharbor.fyi"
OPENFUN = "https://elastic-govnews.api.openfun.dev/gov-news_announcements/_search"
ASSESSMENT = "county-special-education-assessment"
SUBSIDY = "early-intervention-subsidy"
CARD = "county-disability-transit-cards"
CST = "early-intervention-caregiver-skills-taiwan"
TOPICS = {
    ASSESSMENT: ("特教鑑定安置", ("鑑定", "優先入園", "幼小轉銜", "暫緩入學", "跨階段轉銜", "適性輔導安置")),
    SUBSIDY: ("早療補助", ("早療補助", "早期療育費", "療育交通費", "療育費用補助", "療育及交通費")),
    CARD: ("愛心卡", ("愛心卡", "博愛卡", "愛心陪伴卡")),
    CST: ("照顧者訓練", ("WHO CST", "照顧者技巧訓練", "照顧者技能訓練")),
}
DAILY_INDEXES = (
    (ASSESSMENT, "基隆市特教資源中心", "https://kse.kl.edu.tw/447"),
    (ASSESSMENT, "桃園市教育局最新消息", "https://www.tyc.edu.tw/News.aspx?n=5143&sms=10535"),
    (ASSESSMENT, "桃園市學前特教資源中心", "https://preschool.special.tyc.edu.tw/web.php?Fid=20147&html=article2"),
    (ASSESSMENT, "宜蘭縣學前特教資源中心", "https://2blog.ilc.edu.tw/26151/"),
    (ASSESSMENT, "苗栗縣特教資源中心", "https://spc.mlc.edu.tw/"),
    (ASSESSMENT, "臺南市特教資源中心", "https://serc.tn.edu.tw/category/鑑定安置/各式鑑定相關資料/學前鑑定含優先入園/"),
    (ASSESSMENT, "高雄市特殊教育資訊網", "https://set.spec.kh.edu.tw/modules/tadnews/index.php"),
    (ASSESSMENT, "臺北市教育局", "https://www.doe.gov.taipei/News.aspx?n=D7A845296605A830&sms=69B4E6B26379EE4E"),
    (ASSESSMENT, "新北市特教資訊網", "https://sec.ntpc.edu.tw/p/412-1004-947.php"),
    (ASSESSMENT, "彰化縣特教資源中心", "https://rcse.chc.edu.tw/identification.php"),
    (ASSESSMENT, "花蓮縣教育處", "https://news.hlc.edu.tw/modules/news/index.php?cate_id=10&page=department"),
    (ASSESSMENT, "新竹市特教資源中心", "https://special.hc.edu.tw/Outer/Index"),
    (ASSESSMENT, "新竹縣特教資源中心", "https://serc.hcc.edu.tw/p/403-1145-11-1.php?Lang=zh-tw"),
    (ASSESSMENT, "臺中市入公幼鑑定安置", "https://spec.tc.edu.tw/page/76343905-9015-4f83-aa42-86f26f7e78c5"),
    (ASSESSMENT, "南投縣教育處公開文件", "https://sso.ntct.edu.tw/bulletin/respublication.aspx"),
    (ASSESSMENT, "雲林縣特教資源中心鑑定公告", "https://serc.ylc.edu.tw/News.aspx?n=125612&sms=58875"),
    (ASSESSMENT, "雲林縣優先入園專區", "https://serc.ylc.edu.tw/cl.aspx?n=130089"),
    (ASSESSMENT, "嘉義市博愛國小學前特教公告", "https://eduweb.cy.edu.tw/module/news/index.php?home=paeskid&sn=44037&sn_ids=56985"),
    (ASSESSMENT, "嘉義縣特教資訊網", "https://spcedu.cyc.edu.tw/spcedu/pub/msg_list.php"),
    (ASSESSMENT, "屏東縣教育處特殊及學前教育科", "https://portal.ptc.edu.tw/bulletin/ajax_public.php?school=0&sort=2&department=H&page=0"),
    (ASSESSMENT, "屏東縣特教資源中心", "https://www.sped.ptc.edu.tw/"),
    (ASSESSMENT, "臺東縣身障鑑定安置作業", "https://serc.boe.ttct.edu.tw/identification/disability"),
    (ASSESSMENT, "澎湖縣石泉國小校務公告", "https://scps.phc.edu.tw/p/403-1019-84-1.php?Lang=zh-tw"),
    (ASSESSMENT, "金門縣特教資源中心", "https://spe.km.edu.tw/news.php"),
    (ASSESSMENT, "連江縣特教資源中心", "https://www.spec.matsu.edu.tw/cgi-bin/clip-news/clip-m.cgi"),
    (CST, "自閉症基金會課程一覽", "https://www.fact.org.tw/booking/index"),
)
# These listings open notices in a dialog or submit a form instead of linking to a detail URL.
TEXT_LISTINGS = {
    "special.hc.edu.tw": "a[onclick^='ShowNews']",
    "www.spec.matsu.edu.tw": ".technology h2",
    "sso.ntct.edu.tw": "tr:has(td:nth-of-type(3)) > td:nth-of-type(3)",
}
MAX_BYTES = 16 * 1024 * 1024
EXCLUDED_NOTICE = re.compile(r"名[冊單]|榜單|錄取結果|研習|培訓|教師甄選|徵才")
POLICY_TEXT = re.compile(r"資格|年齡|特殊教育|受理|截止|報名|招生|提報|送件|報到|鑑定|安置|幼兒園|"
                         r"補助|療育|照顧者|申請|交通|點數|額度|搭乘|核銷|兌換|身心障礙|新臺幣|CST", re.I)
NOISE = re.compile(r"瀏覽人次|瀏覽次數|點閱率|點閱數|點閱次數|到訪人數|今日訪客|累計訪客|跳到主要內容")
POLICY_FACT = re.compile(
    r"(?:\d{2,4}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*日?|\d{2,4}[-/.]\d{1,2}[-/.]\d{1,2}"
    r"|\d{2,4}\s*學年度|(?:新臺幣\s*)?\d[\d,]*(?:\.\d+)?\s*(?:元|點)|"
    r"\d{1,2}\s*月\s*\d{1,2}\s*日|\d{1,2}\s*歲|開放報名|報名截止|額滿)"
)
DOCUMENT = re.compile(r"\.(?:pdf|docx?|od[st]|xlsx?|pptx?|zip|7z|rar)$|download\.ashx$|files\.php$", re.I)
TAITUNG_PDF_MODAL = re.compile(
    r"""\s*openPdfModal\(\s*(['"])(?P<path>/files/[\w.-]+\.pdf)\1\s*,\s*"""
    r"""(?:'[^'\\]*'|"[^"\\]*")\s*\)\s*;?\s*"""
)
NOTICE_DATE_OR_AMOUNT = re.compile(
    r"\d{1,2}\s*月\s*\d{1,2}\s*日|\d{2,4}[-/.]\d{1,2}[-/.]\d{1,2}"
    r"|\b\d{1,2}/\d{1,2}\b|\d[\d,]*\s*(?:元|點)"
)
ATTACHMENT_DETAILS = re.compile(r"(?:期限|日期|資格|額度|時程|補助方式|報名方式).{0,15}(?:詳[如見]|參閱).{0,12}(?:附件|簡章)|(?:詳[如見]|參閱)\s*[：:]?\s*(?:附件|簡章)")


@dataclass(frozen=True)
class Source:
    article: str
    name: str
    url: str
    daily: bool = False
    index: bool = False
    notice: bool = False
    landing: str | None = None

    @property
    def key(self):
        return digest(f"{self.article} {self.url}")


def normalize(value):
    return " ".join(unicodedata.normalize("NFKC", value).split())


def digest(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def canonical_url(url):
    parsed = urlsplit(url)
    if (len(url) > 2048 or parsed.scheme not in {"http", "https"}
            or not parsed.hostname or parsed.username or parsed.password):
        return None
    return urlunsplit((
        parsed.scheme, parsed.netloc.lower(), parsed.path,
        parsed.query, "",
    ))


def sources_from_catalog(catalog):
    sources = {}
    for article_id, name, url in DAILY_INDEXES:
        url = quote(url, safe=":/?&=%")
        source = Source(article_id, name, url, daily=True, index=True)
        sources[source.key] = source
    articles = {item["id"]: item for item in catalog["articles"]}
    for article_id in (ASSESSMENT, SUBSIDY, CARD):
        counties = set()
        for section in articles[article_id]["sections"]:
            for paragraph in section.get("paragraphs", []):
                if "county-entry" not in paragraph:
                    continue
                node = BeautifulSoup(paragraph, "html.parser")
                county = node.select_one(".county-name")
                if not county:
                    raise ValueError(f"{article_id} 的縣市列缺少名稱")
                county_name = county.get_text(strip=True)
                if county_name in counties:
                    raise ValueError(f"{article_id} 縣市重複：{county_name}")
                counties.add(county_name)
                for anchor in node.select("a[href]"):
                    url = canonical_url(anchor["href"])
                    if url:
                        source = Source(article_id, county_name, url, daily=True)
                        sources.setdefault(source.key, source)
        if len(counties) != 22:
            raise ValueError(f"{article_id} 應有 22 筆縣市資料，實際 {len(counties)} 筆")
    for source_id in articles[CST]["resource"]["officialSources"]:
        url = canonical_url(catalog["sources"][source_id]["url"])
        if not url:
            raise ValueError(f"CST 來源網址無效：{source_id}")
        source = Source(CST, "自閉症基金會", url, daily=True)
        sources.setdefault(source.key, source)
    for notice in catalog.get("governmentNotices", []):
        url = canonical_url(notice["url"])
        if not url:
            raise ValueError(f"公告原文網址無效：{notice['title']}")
        source = Source(notice["resourceId"], notice["area"], url, daily=True, notice=True)
        if source.key not in sources or not sources[source.key].index:
            sources[source.key] = source
    return list(sources.values())


def read_response(request):
    with urlopen(request, timeout=12) as response:
        body = response.read(MAX_BYTES + 1)
        if len(body) > MAX_BYTES:
            raise ValueError("超過檔案大小上限")
        return body, response.headers.get_content_type(), response.geturl()


def select_html(body):
    try:
        markup = body.decode("utf-8-sig")
    except UnicodeDecodeError:
        markup = body  # Let BeautifulSoup detect legacy encodings such as Big5.
    soup = BeautifulSoup(markup, "html.parser")
    for node in soup.select("script, style, template, noscript, iframe, nav, footer, "
                            ".breadcrumb, .breadcrumbs, [hidden], [aria-hidden='true']"):
        node.decompose()
    title = normalize(soup.title.get_text()) if soup.title else ""
    root = soup.select_one("#base-content, main, [role='main']") or soup.body or soup
    return title, root


def relevant_notice(article, title):
    return not EXCLUDED_NOTICE.search(title) and any(
        phrase.casefold() in title.casefold() for phrase in TOPICS[article][1]
    )


def index_entries(source, root, url):
    entries = {}
    for link in root.select("a[href]"):
        title = normalize(link.get("title") or link.get_text(" ", strip=True))
        if not relevant_notice(source.article, title):
            title = normalize(link.get_text(" ", strip=True))
        href = link["href"].strip()
        if not 4 <= len(title) <= 180 or not href or href.startswith(("#", "javascript:")):
            continue
        if not relevant_notice(source.article, title):
            continue
        target = canonical_url(urljoin(url, href))
        if target and source.article == CST:
            parts = urlsplit(target)
            if parts.hostname != "www.fact.org.tw" or parts.path != "/booking/content":
                continue
            target = parts._replace(query=urlencode([(k, v) for k, v in parse_qsl(parts.query) if k == "id"])).geturl()
        if target and target != source.url:
            entries[target] = title
    return entries


def inspect_page(source, body, media_type, url, previous=None):
    if not body:
        raise ValueError("來源回應沒有內容")
    if media_type not in {"text/html", "application/xhtml+xml"}:
        if source.index:
            raise ValueError("公告入口未回傳 HTML 清單")
        if not (body.startswith((b"%PDF-", b"PK\x03\x04", b"7z\xbc\xaf\x27\x1c", b"Rar!\x1a\x07", b"\xd0\xcf\x11\xe0"))
                or media_type.startswith("image/")):
            raise ValueError(f"來源檔案格式無法確認（{media_type}）")
        snapshot = {"hash": digest(body), "kind": "document"}
        if body.startswith(b"%PDF-"):
            if previous and previous.get("hash") == snapshot["hash"] and "pdf" in previous:
                return previous
            try:
                result = subprocess.run(
                    [sys.executable, str(ROOT / "scripts" / "pdf_revision.py")],
                    input=body, capture_output=True, timeout=15, check=True,
                )
                parsed = json.loads(result.stdout)
                snapshot["pdf"] = {"structure": parsed["structure"]} if "structure" in parsed else {}
            except (subprocess.SubprocessError, OSError, ValueError):
                snapshot["pdf"] = {}
        return snapshot
    title, root = select_html(body)
    text = normalize(root.get_text(" ", strip=True))
    if len(text) < 25 or re.search(
        r"^(?:just a moment|access denied|request rejected|attention required|找不到網頁|系統維護)", title, re.I,
    ):
        raise ValueError("來源回應是空白、錯誤或驗證頁")
    if source.index:
        hostname = urlsplit(url).hostname
        if selector := TEXT_LISTINGS.get(hostname):
            titles = [normalize(node.get_text(" ", strip=True)) for node in root.select(selector)]
            if hostname != urlsplit(source.url).hostname or not titles:
                raise ValueError("公告入口缺少可辨識的標題列")
            return {"kind": "index", "entries": {}, "titles": sorted({
                title for title in titles if relevant_notice(source.article, title)
            })}
        links = [node for node in root.select("a[href]") if len(normalize(node.get_text())) >= 6]
        if hostname != urlsplit(source.url).hostname or len(links) < 5:
            raise ValueError("公告入口已轉址或回應缺少可辨識的清單")
        return {"kind": "index", "entries": index_entries(source, root, url)}
    for node in root.select("h1, h2, h3, h4, h5, h6, p, li, tr, br, div, section, dt, dd"):
        node.append("\n")
    ordered = [
        line for part in root.get_text(" ").splitlines()
        if (line := normalize(part)) and not NOISE.search(line)
        and not EXCLUDED_NOTICE.search(line) and (POLICY_TEXT.search(line) or POLICY_FACT.search(line))
        and len(line) <= 2000
    ]
    lines = sorted(set(ordered))
    if not lines and not (source.notice and (POLICY_TEXT.search(title) or POLICY_TEXT.search(text))):
        raise ValueError("來源頁面未找到可辨識的申請、期限或額度資訊")
    attachments = {}
    page_url = urlsplit(url)
    taitung_notice = page_url.scheme == "https" and page_url.netloc.lower() == "serc.boe.ttct.edu.tw"
    for node in root.select("a[href]"):
        href = node["href"]
        if taitung_notice and href.strip().lower() == "javascript:void(0)":
            # The county uses a literal, same-site /files/ PDF path in this viewer.
            if modal := TAITUNG_PDF_MODAL.fullmatch(node.get("onclick", "")):
                href = modal["path"]
        target = canonical_url(urljoin(url, href))
        name = normalize(node.get_text(" ", strip=True) or node.get("title", ""))[:120]
        if (target and (DOCUMENT.search(urlsplit(target).path) or node.has_attr("download")
                        or DOCUMENT.search(name) or re.search(r"/api/file/[^/]+/display$", urlsplit(target).path))
                and not EXCLUDED_NOTICE.search(name)):
            attachments[target] = name
    # Keep table headers and cells together even when only a date or a place changes.
    rows = []
    for table in root.find_all("table"):
        table_text = table.get_text(" ", strip=True)
        if POLICY_TEXT.search(table_text):
            for row in table.find_all("tr"):
                if row.find_parent("table") is table:
                    cells = [normalize(c.get_text(" ", strip=True)) for c in row.find_all(["td", "th"], recursive=False)]
                    if cells and not NOISE.search(" ".join(cells)):
                        rows.append(" ｜ ".join(cells))
    if source.notice:
        ordered = [normalize(part) for part in root.get_text(" ").splitlines() if normalize(part)]
    form_fields = []
    if source.notice:
        for field in root.select("form input, form select, form textarea"):
            if field.get("type", "").lower() != "hidden":
                caption = root.find("label", attrs={"for": field["id"]}) if field.get("id") else None
                name = caption.get_text(" ", strip=True) if caption else field.get("name", "")
                options = [normalize(o.get_text(" ", strip=True)) for o in field.select("option")]
                form_fields.append(f"表單欄位 {name} {field.get('type', field.name)} "
                                   f"{'必填' if field.has_attr('required') else '選填'} {' / '.join(options)}")
    layout = [title, *(line for line in ordered if not NOISE.search(line)
                       and not re.match(r"^(?:網頁)?(?:最後)?更新日期[：:]?\s*[\d./年月日-]+$", line)), *rows, *form_fields]
    return {
        "kind": "page",
        "revision": digest(json.dumps([layout, sorted(attachments.items())], ensure_ascii=False)),
        "attachment_names": attachments,
        "link_revision": digest(json.dumps(sorted({
            target for item in root.select("a[href]")
            if (target := canonical_url(urljoin(url, item["href"])))
        }), ensure_ascii=False)) if source.notice else None,
        "hash": digest(json.dumps([title, lines, sorted(attachments)], ensure_ascii=False)),
        "attachments": sorted(attachments),
    }



def fetch(source, previous=None):
    request = Request(source.url, headers={"User-Agent": "Starharbor resource monitor (+https://starharbor.fyi)"})
    try:
        return inspect_page(source, *read_response(request), previous), None
    except HTTPError as exc:
        return None, f"HTTP {exc.code}"
    except URLError as exc:
        return None, str(exc.reason)[:120]
    except (TimeoutError, OSError, ValueError) as exc:
        return None, str(exc)[:120]


# Only these fixed labels may cross the public-report boundary.
CHANGE_LABELS = {
    "new-index-entry": "清單首次發現（原發布日待核）",
    "index-entry-updated": "公告清單項目有變動",
    "new-provider-entry": "索引首次發現（原發布日待核）",
    "provider-entry-updated": "公告索引資料有變動",
    "page-updated": "來源頁面內容有變動",
    "page-link-updated": "來源頁面連結有變動",
    "document-updated": "來源檔案內容或格式變動",
    "attachment-added": "新增附件",
    "attachment-removed": "撤下附件",
    "attachment-renamed": "附件名稱有變動",
    "source-unavailable": "連續兩次檢查無法讀取",
    "legacy-review": "舊版巡檢待人工核對",
}
OFFICIAL_SUFFIXES = (".gov.tw", ".edu.tw")
TRUSTED_HOSTS = {"www.fact.org.tw"}
# Keep common public routing parameters, never arbitrary query values or fragments.
ROUTE_KEYS = {"id", "n", "s", "sms", "mserno", "dataserno", "act", "lang", "mode",
              "fid", "html", "page", "cate_id", "department", "itemid", "bull_id",
              "main_id", "home", "sn", "sn_ids", "school", "sort", "qinfoid"}


def safe_source_url(url):
    if not isinstance(url, str):
        return None
    try:
        url = canonical_url(url)
        if not url:
            return None
        parts = urlsplit(url)
        host = parts.hostname
        if not host or not (host.endswith(OFFICIAL_SUFFIXES) or host in TRUSTED_HOSTS):
            return None
        if parts.port not in (None, 80, 443):
            return None
        path = parts.path or "/"
        # File paths and text slugs may carry a name; link to the origin instead.
        if (DOCUMENT.search(path) or "%" in path
                or not re.fullmatch(r"/[A-Za-z0-9_.,/-]*", path)
                or any(len(part) > 50 for part in path.split("/"))):
            path = "/"
        clean = [(k, v) for k, v in parse_qsl(parts.query)
                 if k.lower() in ROUTE_KEYS and re.fullmatch(r"[A-Za-z0-9_.-]{1,36}", v)]
        return urlunsplit((parts.scheme, host, path, urlencode(clean) if path != "/" else "", ""))
    except ValueError:
        return None


INDEX_DETAIL_PATH = re.compile(
    r"/(?:(?:news|notice|announcements?|bulletin|detail|item|content|p|modules|tadnews|web|board|"
    r"04bulletin|bulletin02_con|news_view|News_Content|News|index|home|cp|main)\b[./_-]?)*"
    r"(?:[0-9A-Fa-f,-]+)?(?:\.(?:php|aspx|jsp|html?))?/?$", re.I
)


def safe_index_source_url(url):
    link = safe_source_url(url)
    if not link:
        return None
    parts = urlsplit(link)
    # Discoveries are less trusted than curated landing pages. Do not echo a dynamic text slug.
    if not INDEX_DETAIL_PATH.fullmatch(parts.path):
        return urlunsplit((parts.scheme, parts.netloc, "/", "", ""))
    return link


def index_baseline(snapshot):
    if snapshot.get("keyed"):
        return snapshot
    return {**snapshot, "keyed": True,
            "entries": {digest(url): digest(title) for url, title in snapshot["entries"].items()},
            "titles": sorted({digest(title) for title in snapshot.get("titles", [])})}


def attachment_baseline(snapshot):
    if "attachment_ids" in snapshot:
        return snapshot["attachment_ids"]
    return {digest(url): digest(snapshot.get("attachment_names", {}).get(url, ""))
            for url in snapshot.get("attachments", [])}


def compact_state(state):
    """The public state branch stores fingerprints, never scraped text or filenames."""
    sources = {}
    for key, item in state.get("sources", {}).items():
        record = {k: item[k] for k in ("week", "errors", "error_day", "error_reported", "attachment")
                  if k in item}
        if snapshot := item.get("snapshot"):
            short = {k: snapshot[k] for k in ("kind", "hash", "revision", "link_revision") if k in snapshot}
            if snapshot["kind"] == "index":
                index = index_baseline(snapshot)
                short.update({k: index[k] for k in ("keyed", "entries", "titles")})
            if snapshot["kind"] == "page":
                short["attachment_ids"] = attachment_baseline(snapshot)
            if "pdf" in snapshot:
                short["pdf"] = {k: snapshot["pdf"][k] for k in ("structure",)
                                if k in snapshot["pdf"]}
            record["snapshot"] = short
        legacy_url = key.partition(" ")[2]
        if legacy_url and (DOCUMENT.search(urlsplit(legacy_url).path)):
            record["attachment"] = True
        sources[digest(key) if legacy_url else key] = record
    feed = state.get("openfun")
    if feed is not None:
        feed = {
            (key if len(key) == 64 and re.fullmatch(r"[a-f0-9]{64}", key) else digest(key)):
            {**{k: item[k] for k in ("seen_on", "content_hash", "hash_version") if k in item},
             "title_hash": item.get("title_hash") or digest(item.get("title", "")),
             "url_hash": item.get("url_hash") or digest(item.get("url", "")),
             "revision_hash": item.get("revision_hash") or digest(str(item.get("revision")))}
            for key, item in feed.items()
        }
    return {"version": 1, "sources": sources, "openfun": feed}


def changed_index_entries(old, new):
    before = index_baseline(old)["entries"]
    return {url: title for url, title in new["entries"].items()
            if before.get(digest(url)) != digest(title)}


def change_for(source, old, new, *, indexed_urls=frozenset()):
    """Return typed changes; never include scraped strings."""
    if old["kind"] == new["kind"] == "index":
        before = index_baseline(old)
        changes = [
            "index-entry-updated" if digest(url) in before["entries"] else "new-index-entry"
            for url in changed_index_entries(old, new) if url not in indexed_urls
        ]
        if {digest(title) for title in new.get("titles", [])} - set(before["titles"]):
            changes.append("new-index-entry")
        return sorted(set(changes))
    key = "revision" if "revision" in old and "revision" in new else "hash"
    links_changed = bool(old.get("link_revision") and new.get("link_revision")
                         and old["link_revision"] != new["link_revision"])
    same_snapshot = old.get(key) == new.get(key) and old["kind"] == new["kind"]
    if same_snapshot:
        return ["page-link-updated"] if links_changed else []
    if "document" in {old["kind"], new["kind"]}:
        old_pdf, new_pdf = old.get("pdf", {}), new.get("pdf", {})
        if old_pdf.get("structure") and old_pdf["structure"] == new_pdf.get("structure"):
            return []
        return ["document-updated"]
    before, after = attachment_baseline(old), attachment_baseline(new)
    changes = ["page-updated"]
    if links_changed:
        changes.append("page-link-updated")
    if after.keys() - before.keys():
        changes.append("attachment-added")
    if before.keys() - after.keys():
        changes.append("attachment-removed")
    if any(before[url] != after[url] for url in before.keys() & after.keys()):
        changes.append("attachment-renamed")
    return changes


def openfun_notice_content(record, *, legacy=False):
    text = record.get("content_text")
    attachments = record.get("attachments")
    if not isinstance(text, str) or not isinstance(attachments, list):
        return None, False
    text = normalize(text)
    if not text:
        return None, False
    dates = [record.get(field) for field in ("published_time", "modified_time")]
    attachment_links = sorted(
        (str(item.get("title") or ""), str(item.get("url") or ""))
        for item in attachments if isinstance(item, dict)
    )
    payload = [text, dates, attachment_links] if legacy else [text, attachment_links]
    fingerprint = digest(json.dumps(payload, ensure_ascii=False))
    details_available = (
        any(isinstance(value, str) and re.match(r"^\d{4}-\d{2}-\d{2}", value) for value in dates)
        and len(text) >= 25
        and bool(NOTICE_DATE_OR_AMOUNT.search(text))
        and not ATTACHMENT_DETAILS.search(text)
        and len(attachment_links) == len(attachments)
    )
    return fingerprint, details_available


def openfun_records(token, today):
    cutoff = (today - timedelta(days=45)).isoformat()
    window = (today - timedelta(days=14)).isoformat()
    result = {}
    for article, (_, phrases) in TOPICS.items():
        query = {
            "size": 100,
            "track_total_hits": True,
            "_source": ["id", "title", "source_url", "published_time", "modified_time", "index_time",
                        "content_text", "attachments"],
            "sort": [{"index_time": "asc"}, {"id.keyword": "asc"}],
            "query": {"bool": {
                "must": [{"bool": {"should": [{"match_phrase": {"title": phrase}} for phrase in phrases],
                                   "minimum_should_match": 1}}],
                "filter": [
                    {"bool": {"should": [{"range": {field: {"gte": window}}}
                                         for field in ("index_time", "published_time", "modified_time")],
                              "minimum_should_match": 1}},
                    {"bool": {"should": [{"range": {field: {"gte": cutoff}}}
                                         for field in ("published_time", "modified_time", "time")],
                              "minimum_should_match": 1}},
                ],
            }},
        }
        for _ in range(20):
            request = Request(OPENFUN, data=json.dumps(query).encode(),
                              headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
            body, _, _ = read_response(request)
            payload = json.loads(body)
            if payload.get("timed_out") or payload.get("_shards", {}).get("failed"):
                raise ValueError("歐噴回應只包含部分結果")
            hits = payload["hits"]["hits"]
            for hit in hits:
                record = hit["_source"]
                url = canonical_url(record.get("source_url") or "")
                if (url and record.get("title") and record.get("id")
                        and relevant_notice(article, normalize(record["title"]))):
                    content_hash, details_available = openfun_notice_content(record)
                    result[f"{article} {record['id']}"] = {
                        "article": article, "url": url, "title": normalize(record["title"]),
                        "published": record.get("published_time"),
                        "revision": record.get("modified_time"), "seen_on": today.isoformat(),
                        "content_hash": content_hash, "hash_version": 2,
                        "legacy_hash": openfun_notice_content(record, legacy=True)[0],
                        "details_available": details_available,
                    }
            if len(hits) < query["size"]:
                break
            query["search_after"] = hits[-1]["sort"]
        else:
            raise ValueError("歐噴結果超過每主題 2,000 筆，未採用部分結果")
    return result


def section_for(source, changes):
    url = source.url if source.landing is None else source.landing
    return {"source": safe_source_url(url), "changes": changes}


def scan_openfun(past, today):
    token = os.environ.get("OPENFUN_API_TOKEN")
    if not token:
        return past, "未設定，已檢查直接來源", [], {}, None
    try:
        records = openfun_records(token, today)
    except (URLError, OSError, ValueError, KeyError, TypeError) as exc:
        return past, f"查詢失敗（{type(exc).__name__}），已保留上次歐噴檢查結果", [], {}, None

    findings = []
    indexed_urls = {}
    if past is not None:
        for key, item in sorted(records.items()):
            old = past.get(digest(key))
            new_hash = item.get("content_hash")
            comparable = new_hash
            if old and old.get("hash_version") != item.get("hash_version"):
                comparable = item.get("legacy_hash")
            if (old and old["title_hash"] == digest(item["title"])
                    and old["url_hash"] == digest(item["url"])):
                if old.get("content_hash") and comparable:
                    unchanged = old["content_hash"] == comparable
                else:
                    unchanged = old.get("revision_hash") == digest(str(item.get("revision")))
                if unchanged:
                    continue
            urls = indexed_urls.setdefault(item["article"], set())
            if item["url"] in urls:
                continue
            urls.add(item["url"])
            source = Source(item["article"], "歐噴公告索引", item["url"],
                            landing=safe_index_source_url(item["url"]) or "")
            findings.append(section_for(source, ["provider-entry-updated" if old else "new-provider-entry"]))
    cutoff = (today - timedelta(days=60)).isoformat()
    baseline = {key: item for key, item in (past or {}).items() if item["seen_on"] >= cutoff}
    baseline.update({digest(key): item for key, item in records.items()})
    return baseline, f"已檢查，保留 {len(baseline)} 筆近期待比對公告", findings, indexed_urls, records


def covered_notice_pages(sources, records):
    complete = {(item["article"], item["url"]) for item in records.values() if item.get("details_available")}
    return {source.key for source in sources
            if not source.index and not DOCUMENT.search(urlsplit(source.url).path)
            and (source.article, source.url) in complete}


def notice_attachments(catalog, previous, sources):
    # Only follow direct file links from editorially selected government notices.
    # Never recurse into newly downloaded documents or fetch arbitrary linked hosts.
    known = {source.key for source in sources}
    for notice in catalog.get("governmentNotices", []):
        article = notice["resourceId"]
        parent = canonical_url(notice["url"])
        snapshot = previous.get(digest(f"{article} {parent}"), {}).get("snapshot", {})
        for url in snapshot.get("attachments", []):
            parts = urlsplit(url)
            if (parts.scheme != "https" or not parts.hostname
                    or not parts.hostname.endswith((".gov.tw", ".edu.tw"))
                    or not canonical_url(url) or not (DOCUMENT.search(parts.path) or url in snapshot.get("attachment_names", {}))):
                continue
            source = Source(article, "公告附件", url, daily=True, landing=parent)
            if source.key not in known:
                known.add(source.key)
                yield source


def scan(catalog, state, today):
    state = compact_state(state)
    openfun_state, status, findings, indexed_urls, records = scan_openfun(state.get("openfun"), today)
    monday = (today - timedelta(days=today.weekday())).isoformat()
    previous = state.get("sources", {})
    sources = sources_from_catalog(catalog)
    due = [source for source in sources if source.daily or previous.get(source.key, {}).get("week") != monday]
    updated = {source.key: previous[source.key] for source in sources if source.key in previous}
    # Attachment targets are rediscovered from the current parent page, not public state.
    # Retain fingerprints briefly while a parent is unavailable.
    retain_attachments_since = (today - timedelta(days=today.weekday() + 28)).isoformat()
    for key, item in previous.items():
        if item.get("attachment") and item.get("week", "") >= retain_attachments_since:
            updated.setdefault(key, item)
    failures = []
    checked_sources = []
    official_changes = set()
    index_status = {}
    def results(workers):
        # Seed new attachments in the same run as their parent notice.
        for round_number in range(2):
            batch = due if round_number == 0 else list(notice_attachments(catalog, updated, sources))
            if round_number == 1:
                due.extend(batch)
            snapshots = [previous.get(s.key, {}).get("snapshot") for s in batch]
            yield from zip(batch, workers.map(fetch, batch, snapshots))

    with ThreadPoolExecutor(max_workers=8) as workers:
        for source, (snapshot, error) in results(workers):
            attachment = source.landing is not None
            prior = previous.get(source.key, {})
            if source.index:
                if error:
                    index_status[source.name] = "讀取失敗"
                else:
                    count = len(snapshot.get("entries", {})) + len(snapshot.get("titles", []))
                    index_status[source.name] = f"本頁符合條件 {count} 筆"
            if error:
                failures.append(section_for(source, ["source-unavailable"]))
                # Retry weekly checks on their regular cadence. Keep the last good snapshot.
                count = prior.get("errors", 0) + int(prior.get("error_day") != today.isoformat())
                updated[source.key] = {
                    **prior, "week": monday, "errors": count, "error_day": today.isoformat(),
                    "attachment": attachment,
                }
                if count >= 2 and not prior.get("error_reported"):
                    findings.append(section_for(source, ["source-unavailable"]))
                    updated[source.key]["error_reported"] = True
                continue
            checked_sources.append(source)
            if "snapshot" in prior and not (snapshot["kind"] == "index" and prior["snapshot"]["kind"] != "index"):
                old = prior["snapshot"]
                lines = change_for(source, old, snapshot, indexed_urls=indexed_urls.get(source.article, ()))
                if lines:
                    findings.append(section_for(source, lines))
                if old["kind"] == snapshot["kind"] == "index":
                    before, after = index_baseline(old), index_baseline(snapshot)
                    if set(after["titles"]) - set(before["titles"]):
                        official_changes.add(source.url)
                    official_changes.update(changed_index_entries(old, snapshot))
                    snapshot = {**after, "titles": sorted(set(after["titles"]) | set(before["titles"])),
                                "entries": {**before["entries"], **after["entries"]}}
                elif lines:
                    official_changes.add(source.url)
            updated[source.key] = {"snapshot": snapshot, "week": monday, "attachment": attachment}

    openfun_changes = {url for urls in indexed_urls.values() for url in urls}
    next_state = compact_state({"sources": updated, "openfun": openfun_state})
    return next_state, {
        "checked": len(due), "success": len(checked_sources),
        "indexes": index_status, "failed": failures, "openfun": status, "openfun_ok": records is not None,
        "openfun_with_details": len(covered_notice_pages(checked_sources, records or {})),
        "official_changes": len(official_changes), "openfun_changes": len(openfun_changes),
        "shared_changes": len(official_changes & openfun_changes), "findings": findings,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--date", type=date.fromisoformat, required=True)
    args = parser.parse_args()
    state = json.loads(args.state.read_text()) if args.state.exists() else {"version": 1}
    if state.get("version") != 1:
        raise ValueError("無法讀取監測狀態的版本")
    catalog = json.loads((ROOT / "catalog.json").read_text())
    next_state, report = scan(catalog, state, args.date)
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "state.json").write_text(json.dumps(next_state, ensure_ascii=False, sort_keys=True))
    (args.output / "report.json").write_text(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
