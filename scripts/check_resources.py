"""Check public sources for changes that may warrant an update to Starharbor."""
import argparse
import hashlib
import json
import os
import re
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

    @property
    def key(self):
        return f"{self.article} {self.url}"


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
        source = Source(notice["resourceId"], notice["area"], url, daily=True)
        sources.setdefault(source.key, source)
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


def inspect_page(source, body, media_type, url):
    if not body:
        raise ValueError("來源回應沒有內容")
    if media_type not in {"text/html", "application/xhtml+xml"}:
        if source.index:
            raise ValueError("公告入口未回傳 HTML 清單")
        if not (body.startswith((b"%PDF-", b"PK\x03\x04", b"7z\xbc\xaf\x27\x1c", b"Rar!\x1a\x07", b"\xd0\xcf\x11\xe0"))
                or media_type.startswith("image/")):
            raise ValueError(f"來源檔案格式無法確認（{media_type}）")
        return {"hash": digest(body), "kind": "document"}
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
    lines = sorted({
        line for part in root.get_text(" ").splitlines()
        if (line := normalize(part)) and not NOISE.search(line)
        and not EXCLUDED_NOTICE.search(line) and (POLICY_TEXT.search(line) or POLICY_FACT.search(line))
        and len(line) <= 2000
    })
    if not lines:
        raise ValueError("來源頁面未找到可辨識的申請、期限或額度資訊")
    attachments = set()
    page_url = urlsplit(url)
    taitung_notice = page_url.scheme == "https" and page_url.netloc.lower() == "serc.boe.ttct.edu.tw"
    for node in root.select("a[href]"):
        href = node["href"]
        if taitung_notice and href.strip().lower() == "javascript:void(0)":
            # The county uses a literal, same-site /files/ PDF path in this viewer.
            if modal := TAITUNG_PDF_MODAL.fullmatch(node.get("onclick", "")):
                href = modal["path"]
        target = canonical_url(urljoin(url, href))
        if (target and DOCUMENT.search(urlsplit(target).path)
                and not EXCLUDED_NOTICE.search(normalize(node.get_text()))):
            attachments.add(target)
    # Numbers are review hints, so the editor still compares them against the original page.
    facts = sorted({normalize(match) for line in lines for match in POLICY_FACT.findall(line)})
    return {
        "kind": "page",
        "hash": digest(json.dumps([title, lines, sorted(attachments)], ensure_ascii=False)),
        "facts": facts[:80],
        "attachments": sorted(attachments),
    }


def fetch(source):
    request = Request(source.url, headers={"User-Agent": "Starharbor resource monitor (+https://starharbor.fyi)"})
    try:
        return inspect_page(source, *read_response(request)), None
    except HTTPError as exc:
        return None, f"HTTP {exc.code}"
    except URLError as exc:
        return None, str(exc.reason)[:120]
    except (TimeoutError, OSError, ValueError) as exc:
        return None, str(exc)[:120]


def public_link(url):
    return "<" + quote(url, safe=":/?&=%#@+,;-._~") + ">"


def safe_title(title):
    return re.sub(r"[@<>\[\]`!#*_|]", "", normalize(title))[:180]


def changed_index_entries(old, new):
    return {url: title for url, title in new["entries"].items()
            if old["entries"].get(url) != title}


def change_for(source, old, new, *, indexed_urls=frozenset()):
    if old["kind"] == new["kind"] == "index":
        changes = [
            f"{'更新公告標題' if url in old['entries'] else '清單首次發現（原發布日待核）'}："
            f"{safe_title(title)} {public_link(url)}"
            for url, title in sorted(changed_index_entries(old, new).items())
            if url not in indexed_urls
        ]
        changes.extend(f"清單首次發現（原發布日待核）：{safe_title(title)}"
                       for title in sorted(set(new.get("titles", [])) - set(old.get("titles", []))))
        return changes
    if old.get("hash") == new.get("hash") and old["kind"] == new["kind"]:
        return []
    if "document" in {old["kind"], new["kind"]}:
        return ["來源檔案內容或格式變動，請核對原檔"]
    lines = ["來源頁面內容有變動"]
    before = sorted(set(old.get("facts", [])) - set(new.get("facts", [])))
    after = sorted(set(new.get("facts", [])) - set(old.get("facts", [])))
    if before or after:
        lines.append(f"頁面摘出的日期／額度線索：原有 {'、'.join(before[:12]) or '—'} → 新見 {'、'.join(after[:12]) or '—'}")
    if old.get("attachments") != new.get("attachments"):
        lines.append("頁面的附件連結有變動")
    return lines


def openfun_notice_content(record):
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
    fingerprint = digest(json.dumps([text, dates, attachment_links], ensure_ascii=False))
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
                        "content_hash": content_hash, "details_available": details_available,
                    }
            if len(hits) < query["size"]:
                break
            query["search_after"] = hits[-1]["sort"]
        else:
            raise ValueError("歐噴結果超過每主題 2,000 筆，未採用部分結果")
    return result


def section_for(source, lines):
    label = TOPICS[source.article][0] if source.article in TOPICS else source.article
    return [f"**{label} · {source.name}**", f"原始來源 {public_link(source.url)}",
            f"星泊文章 {public_link(f'{BASE}/article/{source.article}/')}",
            *(f"- {line}" for line in lines)]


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
            old = past.get(key)
            content_changed = (old and old.get("content_hash") and item.get("content_hash")
                               and old["content_hash"] != item["content_hash"])
            if old and not content_changed and all(old.get(field) == item[field] for field in ("title", "url", "revision")):
                continue
            urls = indexed_urls.setdefault(item["article"], set())
            if item["url"] in urls:
                continue
            urls.add(item["url"])
            source = Source(item["article"], "歐噴公告索引", item["url"])
            kind = "公告索引資料有變動" if old else "索引首次發現（原發布日待核）"
            lines = [f"{kind}：{safe_title(item['title'])}"]
            published = item.get("published")
            if isinstance(published, str) and re.match(r"^\d{4}-\d{2}-\d{2}", published):
                lines.append(f"索引所列原發布日 {published[:10]}，請與機關原文核對")
            findings.append(section_for(source, lines))
    cutoff = (today - timedelta(days=60)).isoformat()
    baseline = {**{key: item for key, item in (past or {}).items() if item["seen_on"] >= cutoff}, **records}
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
        snapshot = previous.get(f"{article} {parent}", {}).get("snapshot", {})
        for url in snapshot.get("attachments", []):
            parts = urlsplit(url)
            if (parts.scheme != "https" or not parts.hostname
                    or not parts.netloc.endswith((".gov.tw", ".edu.tw"))
                    or not canonical_url(url) or not DOCUMENT.search(parts.path)):
                continue
            source = Source(article, f"{notice['area']} · {notice['title']}附件", url)
            if source.key not in known:
                known.add(source.key)
                yield source


# These checks produce editorial leads only. A date in prose may describe a
# service period, school task or holiday rule, rather than a family deadline.
ARTICLE_DATE = re.compile(
    r"(?<![\d/])(?:(?P<year>20\d\d|1\d\d)\s*[/年]\s*)?"
    r"(?P<month>\d{1,2})\s*(?:/|月)\s*(?P<day>\d{1,2})(?:\s*日)?(?![\d/])"
)
FIELD_WORDS = {
    "申請": ("申請", "請款", "送件", "收件", "核銷"),
    "入園": ("入園", "入公幼", "學前及國小新生"),
    "小一": ("小一", "入國小", "國小新生", "幼小轉銜", "大班跨階段", "暫緩入學"),
    "升學": ("小六", "升國中", "升高中", "高中職", "適性安置", "國三"),
    "在校": ("在校", "國教", "重新鑑定", "重鑑", "派案"),
}


# Some article fields span two education stages. Use a specific procedure in
# the dated sentence when possible, and compare it with the milestone itself.
# Other actions mentioned in a milestone's detail are not separate time slots.
ARTICLE_PROCEDURES = (
    re.compile(r"在家教育"), re.compile(r"暫緩入學"), re.compile(r"複審"),
    re.compile(r"國小(?:和|及|與)國中第二梯|國中小第二梯"),
    re.compile(r"回條"), re.compile(r"安置(?:通知|結果)"), re.compile(r"初判結果"),
    re.compile(r"補件"), re.compile(r"申復"), re.compile(r"在園幼兒"), re.compile(r"學前鑑定"),
    re.compile(r"通報網.{0,12}確認|資格確認"), re.compile(r"試探|模擬選填"),
    re.compile(r"資優|資賦優異|一般智能"), re.compile(r"說明會"),
)
ARTICLE_ACTORS = {
    "家長": "家長", "法定代理人": "家長", "園方": "園方", "幼兒園": "園方",
    "校方": "校方", "學校": "校方", "國中端": "校方", "國小端": "校方",
}
ACTOR_NAME = "|".join(ARTICLE_ACTORS)
SUBJECT_ACTOR = re.compile(rf"由({ACTOR_NAME})|({ACTOR_NAME})(?=於|將[^。，；]{{0,25}}[送交寄]|(?:須)?(?:送件|交件|提報))")
ARTICLE_STAGES = (
    re.compile(r"學前|幼兒|入園|公幼"), re.compile(r"小一|入國小|國小新生|幼小轉銜|大班跨階段"),
    re.compile(r"國三|高中職|適性(?:輔導)?安置"), re.compile(r"國教|在校|在讀國小|國中小|國小(?:及|與|和)國中"),
)
SERVICE_END = re.compile(
    r"\s*(?:[~～—–至-]\s*[\d/年月日 ]+)?\s*(?:的|期間的?)療育(?:費用|費|服務)?"
    r"\s*(?:於|，?請於|，?須於)"
)


def article_milestone_matches(label, context, milestone):
    heading = milestone["title"] + " " + milestone["label"]
    actor = SUBJECT_ACTOR.search(context)
    if actor:
        actor_kind = ARTICLE_ACTORS[actor[1] or actor[2]]
        # An explicit actor on the heading takes precedence over people only
        # mentioned in instructions (e.g. a school's deadline after parents submit).
        senders = {kind for name, kind in ARTICLE_ACTORS.items() if name in heading}
        if not senders:
            # The detail may name the sender explicitly while also mentioning
            # other people who supply documents or receive the result.
            senders = {ARTICLE_ACTORS[m[1] or m[2]] for m in SUBJECT_ACTOR.finditer(milestone["detail"])}
        if actor_kind not in senders:
            return False
    procedures = [pattern for pattern in ARTICLE_PROCEDURES if pattern.search(context)]
    if procedures:
        stages = {pattern for pattern in ARTICLE_STAGES if pattern.search(context)}
        listed = {pattern for pattern in ARTICLE_STAGES if pattern.search(heading)}
        if stages and listed and stages.isdisjoint(listed):
            return False
        return all(pattern.search(heading) for pattern in procedures)
    words = FIELD_WORDS.get(label, ())
    return not words or any(word in heading for word in words)


def article_date_contexts(prose, article_id):
    # Keep the date's subject and agent, splitting a comma only when it
    # introduces a second dated action in the same sentence.
    for sentence in re.split(r"[。；;！？]", prose):
        contexts = [""]
        for clause in re.split(r"(?<=[，,])", sentence):
            # A list of session times may continue after a comma with just a
            # date and time, inheriting the preceding meeting's subject.
            continuation = ARTICLE_DATE.match(clause.lstrip()) and not (
                SUBJECT_ACTOR.search(clause) or any(p.search(clause) for p in ARTICLE_PROCEDURES))
            if ARTICLE_DATE.search(contexts[-1]) and ARTICLE_DATE.search(clause) and not continuation:
                contexts.append("")
            contexts[-1] += clause
        for context in contexts:
            for match in ARTICLE_DATE.finditer(context):
                if article_id == SUBSIDY:
                    service = SERVICE_END.match(context, match.end())
                    if service and ARTICLE_DATE.search(context, service.end()):
                        continue
                yield context, match


def nearby_dates(match, prose, today, end):
    month, first = int(match["month"]), int(match["day"])
    days = [first]
    # Short ranges such as 12/30–31 and 12 月 1–10 日 omit the month at the end.
    tail = re.match(r"\s*[–—~～至-]\s*(\d{1,2})(?![\d/月])", prose[match.end():])
    if tail:
        days.append(int(tail[1]))
    year = match["year"]
    years = [int(year) + (1911 if len(year) == 3 else 0)] if year else range(today.year, end.year + 1)
    for y in years:
        for actual_day in days:
            try:
                day = date(y, month, actual_day)
            except ValueError:
                continue
            if today <= day <= end:
                yield day


# Match the action on the timeline heading. A second action mentioned only in its
# detail must not count as covered (e.g. vacancies and qualification on 12/31).
NOTICE_ACTIONS = {
    "資格確認": re.compile(r"通報網.{0,20}確認|確認個案|資格確認"),
    "志願試探": re.compile(r"志願試探|模擬選填"),
    "網路報名": re.compile(r"網路報名|網報|線上報名"),
    "送件": re.compile(r"送件|收件|送達|函送|郵寄|寄件|交件|繳交紙本|請款"),
}
NOTICE_PHASES = {"截止": re.compile(r"截止|期限|最遲"), "開始": re.compile(r"開始|開放|生效")}
SAME_DAY = re.compile(r"本日|同日|當日|這天")
PLAN_TITLE = re.compile(r"簡章|手冊|(?:工作|作業)(?:計畫|時程)|實施計畫")
# Qualifiers matter when different groups share a date or a delivery channel.
NOTICE_GROUPS = {
    "園方": re.compile(r"幼兒園承辦|園方"),
    "家長": re.compile(r"家長(?:親|送件|交件|開始送件)"),
    "跨區": re.compile(r"跨區|外縣市"),
    "本地國中": re.compile(r"(?:本[縣市]|[縣市]內)(?:各)?國中"),
    "大班新案": re.compile(r"大班新案|轉銜重新評估"),
}


def notice_dates(clause, anchor):
    # Bare month/day in a dated notice belongs to that cycle. Do not turn an
    # archived notice into an annually recurring deadline.
    for matched in ARTICLE_DATE.finditer(clause):
        if matched["year"]:
            year = int(matched["year"]) + (1911 if len(matched["year"]) == 3 else 0)
        else:
            year = anchor.year
            if int(matched["month"]) - anchor.month > 6:
                year -= 1
            elif anchor.month - int(matched["month"]) > 6:
                year += 1
        start, end = date(year, 1, 1), date(year, 12, 31)
        for day in nearby_dates(matched, clause, start, end):
            yield day
            anchor = day


def notice_action_dates(text, anchor, is_detail):
    clauses = []
    for sentence in re.split(r"[。；;!?！？]", text):
        parts = re.split(r"[，,]", sentence)
        # Keep dates next to their verbs ("12/8，由園方送件"), but separate
        # independently dated procedures in the same sentence.
        dated_actions = sum(bool(ARTICLE_DATE.search(part) and any(
            pattern.search(part) for pattern in NOTICE_ACTIONS.values())) for part in parts)
        clauses.extend(parts if dated_actions > 1 else [sentence])
    for clause in clauses:
        # "已完成送件，12 月 11 日寄發結果" describes the later notification.
        clause = re.sub(r"^[^，,。]*已(?:經)?(?:完成|結束)[^，,。]{0,12}[，,]", "", clause)
        actions = [action for action, pattern in NOTICE_ACTIONS.items() if pattern.search(clause)]
        if len(actions) != 1:
            # A date near multiple distinct actions needs the original timetable.
            continue
        action = actions[0]
        dated_text = clause
        if action == "送件" and re.search(r"的療育|的費用|療育期間|費用期間", clause):
            filing = re.search(r"(?:的療育|的費用)[^；。]*?(?:於|須在)(.+)", clause)
            if not filing:
                continue
            dated_text = filing[1]
        days = list(notice_dates(dated_text, anchor))
        if not days and is_detail and SAME_DAY.search(clause):
            days = [anchor]
        if not days:
            continue
        groups = [name for name, pattern in NOTICE_GROUPS.items() if pattern.search(clause)]
        is_range = len(days) == 2 and any(
            re.match(r"\s*[–—~～至-]\s*\d", dated_text[m.end():]) for m in ARTICLE_DATE.finditer(dated_text))
        if is_range:
            yield action, groups, "開始", days[0], clause.strip()
            yield action, groups, "截止", days[1], clause.strip()
        else:
            phase = ""
            if re.search(r"截止|期限|最遲|結束|\d\s*日?\s*前|(?:至|到)\s*\d{1,2}[/月]", clause):
                phase = "截止"
            elif re.search(r"開始|開放", clause):
                phase = "開始"
            for day in days:
                yield action, groups, phase, day, clause.strip()



def notice_timeline_reviews(notices, today, end):
    reviews = {}
    for notice in notices:
        published = date.fromisoformat(notice["date"])
        if not (today - timedelta(days=45) <= published <= today or any(
                today.isoformat() <= m["date"] <= end.isoformat() for m in notice["dates"])):
            continue
        source = Source(notice["resourceId"], notice["area"], notice["url"])
        prefix = f"{source.article}:{source.name}:{digest(source.url + notice['title'])[:16]}"
        # When a current plan first enters the review window, check all of its
        # phases together, including delivery after the 45-day discovery window.
        if source.article == ASSESSMENT and PLAN_TITLE.search(notice["title"]):
            reviews[f"{prefix}:plan:{published}"] = section_for(source, [
                f"簡章時程表待人工逐列核對：{notice['title']}。",
                "請開啟機關原文及附件，核對適用對象、資格確認、模擬選填、正式報名、紙本送件及跨區規定。",
                "逐項比對開始、截止與校內作業；無法讀取或日期不明時保留待確認。此提醒未判定有漏項。",
            ])

        texts = [(notice["summary"], published, False)]
        for milestone in notice["dates"]:
            texts.append((milestone["detail"], date.fromisoformat(milestone["date"]), True))
            # Keep these checks aligned with governmentNoticeViews in app.js.
            title, label = milestone["title"], milestone["label"]
            if milestone["date"] >= today.isoformat():
                view = None
                if "開始" in title and not re.search(r"開始|開放申請|開放報名|生效", label):
                    view = "即將開始"
                elif (re.search(r"(?:申請|報名|網報|資格確認|通報網確認|送件|補件|繳件|寄件|"
                                r"報到|選填)(?:作業)?期限|最後送件日", title) and "截止" not in label + title):
                    view = "即將截止"
                if view:
                    reviews[f"{prefix}:filter:{milestone['date']}:{title}"] = section_for(source, [
                        f"「{title}」已有 {milestone['date']} 時程，標籤「{label}」未列入「{view}」篩選。",
                    ])
        for text, anchor, is_detail in texts:
            for action, groups, phase, day, clause in notice_action_dates(text, anchor, is_detail):
                if day < today:
                    continue
                for milestone in notice["dates"]:
                    heading = milestone["label"] + milestone["title"]
                    local_heading = heading.replace(source.name + "國中端", "本市國中端")
                    if (milestone["date"] == day.isoformat() and NOTICE_ACTIONS[action].search(heading)
                            and (not phase or NOTICE_PHASES[phase].search(heading))
                            and all(NOTICE_GROUPS[group].search(local_heading) for group in groups)):
                        break
                else:
                    key = f"{prefix}:action:{action}:{','.join(groups)}:{phase}:{day}"
                    reviews[key] = section_for(source, [
                        f"公告「{notice['title']}」的{action}{phase}待核對：{day} 未見相符的獨立時程。",
                        clause, "請按對象與原文核實日期，確認是否需要列在時間軸。",
                    ])
    return reviews


def timeline_gaps(catalog, today):
    """Reconcile upcoming article dates and periodically review external-only rules."""
    notices = catalog.get("governmentNotices", [])
    end = today + timedelta(days=45)
    gaps = notice_timeline_reviews(notices, today, end)
    for article in catalog.get("articles", []):
        article_id = article["id"]
        if article_id not in (SUBSIDY, ASSESSMENT, CARD):
            continue
        for section in article["sections"]:
            for paragraph in section.get("paragraphs", []):
                if "county-entry" not in paragraph:
                    continue
                node = BeautifulSoup(paragraph, "html.parser")
                area = node.select_one(".county-name").get_text(strip=True)
                links = [a["href"] for a in node.select('.county-links a[href^="https://"]')]
                if not links:
                    continue
                milestones = [m
                              for n in notices if n["resourceId"] == article_id and n["area"] == area
                              for m in n["dates"]]
                source = Source(article_id, area, links[0])
                for field in node.select(".county-benefit"):
                    label = field.strong.get_text(strip=True)
                    prose = field.get_text(" ", strip=True)
                    for context, match in article_date_contexts(prose.removeprefix(label).lstrip(), article_id):
                        for day in nearby_dates(match, context, today, end):
                            iso = day.isoformat()
                            if any(m["date"] == iso and article_milestone_matches(label, context, m)
                                   for m in milestones):
                                continue
                            key = f"{article_id}:{area}:{label}:{iso}"
                            gaps[key] = section_for(source, [
                                f"站內時程待核對：{label}內文提到 {iso}，時間軸未找到相符項目。",
                                prose, "核對適用對象、家長／園校送件人，以及此日是費用所屬日、開始日或截止日。",
                            ])
                # Some counties publish deadlines only in attachments or as recurring
                # formulas. Review those calendars even when the source hash is stable.
                if article_id == SUBSIDY:
                    month = today.strftime("%Y-%m")
                    key = f"{article_id}:{area}:monthly:{month}"
                    gaps[key] = section_for(source, [
                        f"{month} 例行核對：請查未來 45 天的早療請款期限，含跨年、分期、遇假日順延及附件。",
                        "逐期比對費用期間、受理窗口與時間軸；原文未載固定期限時不新增日期。",
                        *(f"其他官方來源 {public_link(link)}" for link in links[1:]),
                    ])
    return gaps


def scan(catalog, state, today):
    openfun_state, status, findings, indexed_urls, records = scan_openfun(state.get("openfun"), today)
    monday = (today - timedelta(days=today.weekday())).isoformat()
    previous = state.get("sources", {})
    sources = sources_from_catalog(catalog)
    sources.extend(list(notice_attachments(catalog, previous, sources)))
    due = [source for source in sources if source.daily or previous.get(source.key, {}).get("week") != monday]
    updated = {source.key: previous[source.key] for source in sources if source.key in previous}
    failures = []
    checked_sources = []
    official_changes = set()
    index_status = {}
    with ThreadPoolExecutor(max_workers=8) as workers:
        for source, (snapshot, error) in zip(due, workers.map(fetch, due)):
            prior = previous.get(source.key, {})
            if source.index:
                if error:
                    index_status[source.name] = "讀取失敗"
                else:
                    count = len(snapshot.get("entries", {})) + len(snapshot.get("titles", []))
                    index_status[source.name] = f"本頁符合條件 {count} 筆"
            if error:
                failures.append(f"{source.name}　{source.url}　{error}")
                # Retry weekly checks on their regular cadence. Keep the last good snapshot.
                count = prior.get("errors", 0) + int(prior.get("error_day") != today.isoformat())
                updated[source.key] = {
                    **prior, "week": monday, "errors": count, "error_day": today.isoformat(),
                }
                if count >= 2 and not prior.get("error_reported"):
                    findings.append(section_for(source, ["連續兩次檢查無法讀取，請人工確認連結或來源狀態"]))
                    updated[source.key]["error_reported"] = True
                continue
            checked_sources.append(source)
            if snapshot["kind"] == "index" and prior.get("snapshot", {}).get("kind") != "index":
                # Surface existing items when expanding a deployed monitor. A fresh installation
                # still starts quietly. Page-to-index migrations need the same treatment.
                if previous:
                    lines = change_for(source, {"kind": "index", "entries": {}}, snapshot,
                                       indexed_urls=indexed_urls.get(source.article, ()))
                    if lines:
                        findings.append(section_for(source, ["既有清單首次盤點，請核對站內是否漏收", *lines]))
            elif "snapshot" in prior:
                old = prior["snapshot"]
                lines = change_for(source, old, snapshot, indexed_urls=indexed_urls.get(source.article, ()))
                if lines:
                    findings.append(section_for(source, lines))
                if old["kind"] == snapshot["kind"] == "index":
                    if set(snapshot.get("titles", [])) - set(old.get("titles", [])):
                        official_changes.add(source.url)
                    titles = sorted(set(snapshot.get("titles", [])) | set(old.get("titles", [])))
                    if titles:
                        snapshot["titles"] = titles
                    official_changes.update(changed_index_entries(old, snapshot))
                    snapshot["entries"] = {**old["entries"], **snapshot["entries"]}
                elif lines:
                    official_changes.add(source.url)
            updated[source.key] = {"snapshot": snapshot, "week": monday}

    openfun_changes = {url for urls in indexed_urls.values() for url in urls}
    next_state = {"version": 1, "sources": updated, "openfun": openfun_state}
    gaps = timeline_gaps(catalog, today)
    reported = set(state.get("timeline_reviews", []))
    findings.extend(lines for key, lines in gaps.items() if key not in reported)
    next_state["timeline_reviews"] = sorted(gaps)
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
