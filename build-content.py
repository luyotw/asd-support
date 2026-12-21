"""Validate the catalog and generate the browser bundle and public pages."""

from argparse import ArgumentParser
from datetime import date
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
from urllib.parse import urlsplit


def distinct_labels(values):
    return (isinstance(values, list) and bool(values)
            and all(isinstance(value, str) and value and value == value.strip() for value in values)
            and len(set(values)) == len(values))


def is_iso_date(value):
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def validate_government_notices(parser, catalog):
    resource_ids = {article["id"] for article in catalog["articles"] if article.get("resource")}
    urls = set()
    for item in catalog["governmentNotices"]:
        url = urlsplit(item["url"])
        if (url.scheme != "https" or not url.hostname or url.username or url.password
                or item["url"] in urls or item.get("resourceId") not in resource_ids):
            parser.error("Government notices need a unique HTTPS source and a published resource.")
        urls.add(item["url"])
        if (not is_iso_date(item.get("date"))
                or not all(isinstance(item.get(field), str) and item[field].strip()
                           for field in ("label", "area", "publisher", "topic", "title", "summary"))):
            parser.error(f"Government notice {item['url']} needs a verified date and complete description.")
        for milestone in item["dates"]:
            if (not is_iso_date(milestone.get("date"))
                    or not all(isinstance(milestone.get(field), str) and milestone[field].strip()
                               for field in ("label", "title", "detail"))):
                parser.error(f"Government notice {item['url']} has an incomplete milestone.")


def add_government_notice_anchors(parser, notices):
    anchors = set()

    def add_anchor(item, prefix, identity):
        share_id = item.get("shareId", sha256(identity.encode()).hexdigest()[:20])
        if not isinstance(share_id, str) or not re.fullmatch(r"[a-f0-9]{20}", share_id):
            parser.error(f"Government notice shareId needs 20 lowercase hexadecimal characters: {identity}")
        anchor = prefix + share_id
        if anchor in anchors:
            parser.error(f"Government notice needs a distinct shareId: {identity}")
        anchors.add(anchor)
        item["anchorId"] = anchor
        return anchor

    for notice in notices:
        anchor = add_anchor(notice, "notice-", notice["url"])
        for milestone in notice["dates"]:
            identity = json.dumps([milestone["label"], milestone["title"]], ensure_ascii=False)
            add_anchor(milestone, anchor + "-", identity)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify that all generated files are current")
    args = parser.parse_args()

    folder = Path(__file__).resolve().parent
    catalog = json.loads((folder / "catalog.json").read_text(encoding="utf-8"))
    validate_government_notices(parser, catalog)
    audit = json.loads((folder / "source-audit.json").read_text(encoding="utf-8"))
    approved = {item["id"]: item for item in audit["sources"]}
    reuse_statuses = {
        "adapt": "adaptation-permitted",
        "noncommercial": "noncommercial-adaptation-permitted",
    }
    note_sources = set()
    for source_id, source in catalog["sources"].items():
        if source.get("scope") != "asd" or not source.get("scopeEvidence"):
            parser.error(f"{source_id} needs verified ASD-specific scope evidence.")
        reviewed = approved.get(source.get("auditId"), {})
        decision = reviewed.get("decision")
        if decision == "source-note":
            if (source.get("reuseStatus") != "attributed-summary"
                    or source.get("url") != reviewed.get("url")
                    or not (source.get("url") or "").startswith("https://")
                    or reviewed.get("scope") != "asd"
                    or not reviewed.get("readScope")
                    or not reviewed.get("reason")
                    or not source.get("attribution")
                    or not (source.get("authors") or source.get("publisher"))
                    or not source.get("rights")
                    or source.get("license")
                    or source.get("licenseName")):
                parser.error(f"{source_id} needs an audited, attributed overview of the original source.")
            note_sources.add(source_id)
        expected_reuse = reuse_statuses.get(decision)
        if decision != "source-note" and (
                expected_reuse is None
                or source.get("reuseStatus") != expected_reuse
                or not source.get("permissionEvidence")
                or source.get("url") != reviewed.get("url")):
            parser.error(f"{source_id} needs a verified adaptation licence for this exact source.")
        if reviewed.get("decision") == "noncommercial" and (
                not reviewed.get("license")
                or source.get("license") != reviewed["license"]
                or not source.get("licenseName")
                or not source.get("rights")
                or not source.get("attribution")):
            parser.error(f"{source_id} needs the audited noncommercial licence and attribution.")
        if (source.get("currencyStatus") != "usable"
                or not source.get("reviewScope")
                or not source.get("reviewChecked")):
            parser.error(f"{source_id} needs a completed review for the cited scope.")
        if not isinstance(reviewed.get("taiwanSource"), bool):
            parser.error(f"{source_id} needs its Taiwan source status recorded in the audit.")
        source["taiwanSource"] = reviewed["taiwanSource"]
    article_ids = {article["id"] for article in catalog["articles"]}
    situation_ids = {situation["id"] for situation in catalog["situations"]}
    resource_group_ids = {group["id"] for group in catalog["resourceGroups"]}
    if len(resource_group_ids) != len(catalog["resourceGroups"]):
        parser.error("Resource groups need distinct IDs.")
    used_note_sources = set()
    tag_labels = set()
    for article in catalog["articles"]:
        seo = article.get("seo")
        if "seo" in article and (
                not isinstance(seo, dict)
                or not all(isinstance(seo.get(field), str) and seo[field].strip()
                           and "<" not in seo[field] and ">" not in seo[field]
                           for field in ("title", "description"))):
            parser.error(f"{article['id']} needs a plain-text SEO title and description.")
        if not all(is_iso_date(article.get(field)) for field in ("updatedAt", "reviewChecked")):
            parser.error(f"{article['id']} needs valid content update and source check dates.")
        tags = article.get("tags")
        if not distinct_labels(tags):
            parser.error(f"{article['id']} needs distinct nonempty article tags.")
        tag_labels.update(tags)
        if not article.get("ages"):
            parser.error(f"{article['id']} must have at least one age group in catalog.json.")
        if not article.get("ageBasis") or not article.get("ageNote"):
            parser.error(f"{article['id']} needs an explicit basis for its age labels.")
        if (article.get("related") not in catalog["sources"]
                or article["related"] in note_sources or not article.get("reviewScope")):
            parser.error(f"{article['id']} needs an ASD-specific source and support focus.")
        if not article.get("sections") or any(
            not section.get("heading")
            or not (section.get("paragraphs") or section.get("list", {}).get("items") or section.get("experiences"))
            for section in article["sections"]
        ):
            parser.error(f"{article['id']} needs headed, nonempty article sections.")
        introduction = article.get("introduction")
        if introduction is not None:
            if (not isinstance(introduction, dict)
                    or not isinstance(introduction.get("heading"), str)
                    or not introduction["heading"].strip()
                    or not isinstance(introduction.get("paragraphs"), list)
                    or not introduction["paragraphs"]):
                parser.error(f"{article['id']} needs a headed introduction with at least one paragraph.")
            for paragraph in introduction["paragraphs"]:
                if (not isinstance(paragraph, dict)
                        or not isinstance(paragraph.get("text"), str)
                        or not paragraph["text"].strip()
                        or not distinct_labels(paragraph.get("sourceIds"))
                        or not set(paragraph["sourceIds"]) <= catalog["sources"].keys()):
                    parser.error(f"{article['id']} needs text and distinct audited sources for each introduction paragraph.")
                used_note_sources.update(note_sources.intersection(paragraph["sourceIds"]))
        related = article.get("relatedArticles", [])
        summary_link = article.get("summaryLink")
        if summary_link:
            if not summary_link.get("label"):
                parser.error(f"{article['id']} needs a label for its summary link.")
            related = [*related, summary_link.get("articleId")]
        if not set(related) <= article_ids - {article["id"]} or len(set(related)) != len(related):
            parser.error(f"{article['id']} needs distinct related article links.")
        cited = {article["related"]}
        for reference in article.get("additionalSources", []):
            source_id = reference.get("id")
            if (source_id not in catalog["sources"] or source_id in note_sources
                    or source_id in cited or not reference.get("section")):
                parser.error(f"{article['id']} needs a distinct approved source and citation scope for each additional reference.")
            cited.add(source_id)
        article_note_sources = set()
        for section in article["sections"]:
            for paragraph in [*section.get("taiwanEvidence", []), *section.get("evidence", [])]:
                if (not isinstance(paragraph, dict) or not isinstance(paragraph.get("text"), str)
                        or not paragraph["text"].strip()):
                    parser.error(f"{article['id']} needs text for each evidence paragraph.")
                source_ids = paragraph.get("sourceIds")
                if (not isinstance(source_ids, list) or not source_ids
                        or any(not isinstance(id, str) or id not in cited for id in source_ids)
                        or len(set(source_ids)) != len(source_ids)):
                    parser.error(f"{article['id']} needs distinct article source IDs for each evidence paragraph.")
            for note in section.get("sourceNotes", []):
                source_id = note.get("id")
                summary = note.get("text")
                if (source_id not in note_sources or source_id in article_note_sources
                        or not isinstance(summary, str) or not summary.strip()
                        or "<" in summary or ">" in summary or not note.get("section")):
                    parser.error(f"{article['id']} needs distinct audited notes with plain text and a reference scope.")
                article_note_sources.add(source_id)
            for experience in section.get("experiences", []):
                source_id = experience.get("id")
                if (not all(isinstance(experience.get(key), str) and experience[key].strip()
                            and "<" not in experience[key] and ">" not in experience[key]
                            for key in ("title", "preview", "text", "section"))
                        or (source_id not in cited and source_id not in note_sources)):
                    parser.error(f"{article['id']} needs complete experiences with approved sources.")
                page = experience.get("page")
                if page is not None and (type(page) is not int or page < 1 or "#" in catalog["sources"][source_id]["url"]):
                    parser.error(f"{article['id']} needs a positive page number and an unfragmented source URL.")
                if source_id in note_sources:
                    used_note_sources.add(source_id)
        used_note_sources.update(article_note_sources)
        resource = article.get("resource")
        if resource is not None:
            if resource.get("group") not in resource_group_ids:
                parser.error(f"{article['id']} needs a known resource group.")
            interests = resource.get("interests", [])
            if not interests or not set(interests) <= situation_ids:
                parser.error(f"{article['id']} needs known resource interests.")
            official = resource.get("officialSources", [])
            audited_official_notes = {
                source_id for source_id in article_note_sources
                if approved[catalog["sources"][source_id]["auditId"]].get("officialResourceLink") is True
            }
            if not official or not set(official) <= cited | audited_official_notes:
                parser.error(f"{article['id']} needs official links drawn from its cited sources.")
            if not all(resource.get(field) for field in ("audience", "contact")) or not article.get("reviewChecked"):
                parser.error(f"{article['id']} needs a resource audience, contact and review date.")
    if note_sources != used_note_sources:
        parser.error("Published overview sources need a note in at least one article.")
    tag_settings = catalog["tagSettings"]
    groups = tag_settings["groups"]
    if any(label in tag_labels or not label.strip() or not distinct_labels(members)
           or not set(members) <= tag_labels for label, members in groups.items()):
        parser.error("Tag groups need unique labels and existing member tags.")
    if any(tag not in tag_labels or not distinct_labels(aliases)
           for tag, aliases in tag_settings["aliases"].items()):
        parser.error("Tag aliases must reference existing tags and have distinct nonempty values.")
    add_government_notice_anchors(parser, catalog["governmentNotices"])
    path = folder / "guide.js"
    content = (
        "// Generated from catalog.json by build-content.py.\n"
        "const { categories, resourceGroups, situations, sources, articles, withdrawnArticles, tagSettings, governmentNotices } = "
        + json.dumps(catalog, ensure_ascii=False, indent=2)
        + ";\n"
    )
    if args.check:
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            parser.exit(1, "guide.js is outdated. Run python3 build-content.py.\n")
    else:
        path.write_text(content, encoding="utf-8")
    subprocess.run(
        ["node", "build-site.cjs", *(["--check"] if args.check else [])],
        cwd=folder,
        check=True,
    )


if __name__ == "__main__":
    main()
