"""Check crawler-facing HTML and discoverability in a built Pages artifact."""

from argparse import ArgumentParser
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree


class PublicPage(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.metadata = {}
        self.canonicals = []
        self.structured_data = []
        self.links = set()
        self.source_links = set()
        self.dates = set()
        self.title = ""
        self.headings = []
        self.main_text = []
        self.in_main = False
        self.captured_tag = None
        self.captured_text = []
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "meta":
            key = attrs.get("name") or attrs.get("property")
            self.metadata[key] = attrs.get("content", "")
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs.get("href"))
        if tag == "main":
            self.in_main = True
        if (tag == "title" or (tag == "h1" and self.in_main)
                or (tag == "script" and attrs.get("type") == "application/ld+json")):
            self.captured_tag = tag
            self.captured_text = []
        if self.in_main and tag == "a" and attrs.get("href"):
            self.links.add(attrs["href"])
            if "article-source-link" in attrs.get("class", "").split():
                self.source_links.add(attrs["href"])
        if self.in_main and tag == "time" and attrs.get("datetime"):
            self.dates.add(attrs["datetime"])

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
        if tag != self.captured_tag:
            return
        content = "".join(self.captured_text).strip()
        if tag == "title":
            self.title = content
        elif tag == "h1":
            self.headings.append(content)
        else:
            self.structured_data.append(json.loads(content))
        self.captured_tag = None

    def handle_data(self, data):
        if self.captured_tag:
            self.captured_text.append(data)
        if self.in_main:
            self.main_text.append(data)


class TextFragment(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def compact_text(value):
    return "".join(value.split())


def fragment_text(html):
    fragment = TextFragment()
    fragment.feed(html)
    fragment.close()
    return compact_text("".join(fragment.parts))


def check(condition, page, message):
    if not condition:
        raise SystemExit(f"{page}: {message}")


def check_article(url, page, article, sources, sitemap_modified, about_url):
    seo = article.get("seo", {})
    check(page.title == f"{seo.get('title', article['title'])} · 星泊", url, "wrong article title")
    check(page.metadata["description"] == seo.get("description", article["summary"]), url, "wrong article description")
    check(page.headings == [article["title"]], url, "missing or changed visible article heading")
    check({article["updatedAt"], article["reviewChecked"]} <= page.dates, url, "missing update or source check date")
    sources_listed = {article["related"], *(reference["id"] for reference in article.get("additionalSources", ()))}
    check({sources[source_id]["url"] for source_id in sources_listed} <= page.source_links,
          url, "missing an article source link")
    check(about_url in {urljoin(url, href) for href in page.links}, url, "missing link to the editorial information")
    if resource := article.get("resource"):
        check({sources[source_id]["url"] for source_id in resource["officialSources"]} <= page.links,
              url, "missing an official resource link")
    schema = next((item for item in page.structured_data if item.get("@type") == "Article"), {})
    check(schema.get("mainEntityOfPage") == url and schema.get("headline") == article["title"],
          url, "missing or wrong Article structured data")
    check(sitemap_modified == schema.get("dateModified") == article["updatedAt"],
          url, "article modification dates disagree")

    main_text = compact_text("".join(page.main_text))
    introduction = article.get("introduction")
    if introduction:
        for paragraph in introduction["paragraphs"]:
            check(compact_text(paragraph["text"]) in main_text, url, "missing introduction text in the HTML")
    for section in article["sections"]:
        check(compact_text(section["heading"]) in main_text, url, f"missing section {section['heading']}")
        fragments = [*section.get("paragraphs", ()), *section.get("list", {}).get("items", ())]
        for field in ("taiwanEvidence", "evidence", "sourceNotes", "experiences"):
            fragments.extend(item["text"] for item in section.get(field, ()))
        for fragment in fragments:
            check(fragment_text(fragment) in main_text, url, f"missing content in section {section['heading']}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("site_dir", type=Path, help="directory containing the generated site and catalog")
    folder = parser.parse_args().site_dir
    catalog = json.loads((folder / "catalog.json").read_text(encoding="utf-8"))
    site = f"https://{(folder / 'CNAME').read_text(encoding='utf-8').strip()}/"
    articles = {f"article/{article['id']}/": article for article in catalog["articles"]}
    public_paths = {"", "about/", "library/", "resources/", "resources/announcements/", *articles}
    public_paths.update(f"resources/{group['id']}/" for group in catalog["resourceGroups"])

    entry_elements = ElementTree.parse(folder / "sitemap.xml").findall("{*}url")
    sitemap = {entry.findtext("{*}loc"): entry.findtext("{*}lastmod") for entry in entry_elements}
    check(len(sitemap) == len(entry_elements) and sitemap.keys() == {site + route for route in public_paths},
          "sitemap.xml", "expected unique canonical public pages without filter or private URLs")
    robots = RobotFileParser()
    robots.parse((folder / "robots.txt").read_text(encoding="utf-8").splitlines())
    check(site + "sitemap.xml" in (robots.site_maps() or []), "robots.txt", "missing canonical sitemap")

    links_by_page = {}
    for route in sorted(public_paths):
        url = site + route
        check(robots.can_fetch("Googlebot", url), url, "public page blocked by robots.txt")
        page = PublicPage((folder / route / "index.html").read_text(encoding="utf-8"))
        check(page.canonicals == [url], url, "expected one self-referencing canonical")
        check(bool(page.title and page.metadata.get("description")), url, "missing search title or description")
        for key in ("robots", "googlebot"):
            directives = page.metadata.get(key, "").lower().replace(",", " ").split()
            check(not {"noindex", "none"}.intersection(directives), url, "public page marked noindex")
        check(len(page.headings) == 1 and page.headings[0] and compact_text("".join(page.main_text)),
              url, "missing primary heading or main content in the initial HTML")
        check(page.metadata.get("og:site_name") == "星泊" and page.metadata.get("og:title") == page.title
              and page.metadata.get("og:description") == page.metadata["description"]
              and page.metadata.get("og:url") == url and page.metadata.get("og:image")
              and page.metadata.get("og:type") == ("article" if route in articles else "website"),
              url, "Open Graph metadata disagrees with the public page")
        links_by_page[url] = {urljoin(url, link) for link in page.links} & sitemap.keys()
        if route in articles:
            check_article(url, page, articles[route], catalog["sources"], sitemap[url], site + "about/")
        if route == "":
            check(any(data.get("@type") == "WebSite" and data.get("name") == "星泊" and data.get("url") == site
                      for data in page.structured_data), url, "missing homepage WebSite structured data")

    reachable = {site}
    pending = [site]
    while pending:
        destinations = links_by_page[pending.pop()] - reachable
        reachable.update(destinations)
        pending.extend(destinations)
    missing = sitemap.keys() - reachable
    check(not missing, "public links", f"unreachable pages in raw HTML: {', '.join(sorted(missing))}")
    print(f"Checked {len(sitemap)} public pages and {len(articles)} articles in the initial HTML.")


if __name__ == "__main__":
    main()
