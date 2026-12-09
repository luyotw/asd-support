"""Regression checks for change filtering and safe retries."""
import json
import os
import unittest
from datetime import date
from urllib.error import URLError
from unittest.mock import patch

import check_resources as monitor
import resource_monitor_github as github


class ResourceMonitorTest(unittest.TestCase):
    def test_daily_attachment_replacement_and_index_baseline(self):
        parent = monitor.Source(monitor.ASSESSMENT, "學前公告", "https://county.gov.tw/plan", daily=True)
        link = "https://school.edu.tw/date.pdf"
        notice = {"resourceId": parent.article, "url": parent.url, "area": "範例", "title": "鑑定公告"}
        page = {"kind": "page", "attachments": [link], "hash": "same"}
        calls = []

        def fetch(source, previous=None):
            calls.append(source.url)
            if source == parent:
                return page, None
            return {"kind": "document", "hash": "old" if previous is None else "new"}, None

        catalog = {"governmentNotices": [notice]}
        with (patch.object(monitor, "sources_from_catalog", return_value=[parent]),
              patch.object(monitor, "fetch", side_effect=fetch),
              patch.dict(os.environ, {"OPENFUN_API_TOKEN": ""})):
            state, first = monitor.scan(catalog, {}, date(2026, 12, 7))
            state, second = monitor.scan(catalog, state, date(2026, 12, 8))
            _, third = monitor.scan(catalog, state, date(2026, 12, 9))
        self.assertEqual(calls, [parent.url, link] * 3)
        self.assertEqual(first["findings"], [])
        self.assertEqual(len(second["findings"]), 1)
        self.assertEqual(third["findings"], [])

    def test_notice_table_attachment_and_footer_diffs(self):
        source = monitor.Source(monitor.ASSESSMENT, "公告", "https://county.gov.tw/news", notice=True)
        def page(school, parent, file, footer):
            html = (f"<title>特教公告</title><main><p>申請辦法與受理期限如下</p><table>"
                    f"<tr><th>申請人</th><th>截止日</th></tr><tr><td>園方</td><td>{school}</td></tr>"
                    f"<tr><td>家長</td><td>{parent}</td></tr></table><a href='/{file}' download>申請表</a>"
                    f"<footer>更新日期 {footer}</footer></main>")
            return monitor.inspect_page(source, html.encode(), "text/html", source.url)
        old = page("12/10", "12/15", "old", "昨日")
        self.assertEqual(monitor.change_for(source, old, page("12/10", "12/15", "old", "今天")), [])
        change = "\n".join(monitor.change_for(source, old, page("12/15", "12/10", "new", "今天")))
        self.assertEqual(set(change.splitlines()),
                         {"page-updated", "page-link-updated", "attachment-added", "attachment-removed"})
        self.assertEqual(monitor.change_for(source, {"kind": "page", "hash": old["hash"]}, old), [])

    def test_same_url_pdf_text_forms_metadata_and_unreadable_replacement(self):
        from io import BytesIO
        from pypdf import PdfWriter
        from pypdf.generic import ArrayObject, DictionaryObject, DecodedStreamObject, NameObject, TextStringObject

        def pdf(day, metadata, field):
            writer = PdfWriter()
            page = writer.add_blank_page(width=200, height=200)
            font = DictionaryObject({NameObject("/Type"): NameObject("/Font"),
                                     NameObject("/Subtype"): NameObject("/Type1"),
                                     NameObject("/BaseFont"): NameObject("/Helvetica")})
            page[NameObject("/Resources")] = DictionaryObject({
                NameObject("/Font"): DictionaryObject({NameObject("/F1"): font})})
            stream = DecodedStreamObject()
            stream.set_data(f"BT /F1 12 Tf 10 100 Td (School deadline {day}) Tj ET".encode())
            page[NameObject("/Contents")] = writer._add_object(stream)
            widget = DictionaryObject({NameObject("/FT"): NameObject("/Tx"), NameObject("/T"): TextStringObject(field)})
            writer.root_object[NameObject("/AcroForm")] = DictionaryObject({
                NameObject("/Fields"): ArrayObject([writer._add_object(widget)])})
            writer.add_metadata({"/Producer": metadata})
            output = BytesIO()
            writer.write(output)
            return output.getvalue()

        source = monitor.Source(monitor.SUBSIDY, "同網址附件", "https://county.gov.tw/form.pdf")
        def snapshot(body):
            return monitor.inspect_page(source, body, "application/pdf", source.url)
        old = snapshot(pdf("12/10", "one", "name"))
        self.assertTrue(old["pdf"]["structure"])
        self.assertEqual(monitor.change_for(source, old, snapshot(pdf("12/10", "two", "name"))), [])
        changed = snapshot(pdf("12/15", "two", "signature"))
        report = "\n".join(monitor.change_for(source, old, changed))
        self.assertEqual(report, "document-updated")
        self.assertEqual(monitor.change_for(source, changed, snapshot(b"%PDF-broken")), ["document-updated"])

    def test_catalog_daily_coverage(self):
        catalog = json.loads((monitor.ROOT / "catalog.json").read_text())
        sources = monitor.sources_from_catalog(catalog)
        daily = {s.key for s in sources if s.daily}
        counties = {s.name[:3] for s in sources if s.article == monitor.ASSESSMENT and s.index}
        self.assertEqual(counties, set("基隆市 臺北市 新北市 桃園市 新竹市 新竹縣 宜蘭縣 苗栗縣 臺中市 彰化縣 南投縣 "
                                       "雲林縣 嘉義市 嘉義縣 臺南市 高雄市 屏東縣 花蓮縣 臺東縣 澎湖縣 金門縣 連江縣".split()))
        for notice in catalog["governmentNotices"]:
            self.assertIn(monitor.digest(f"{notice['resourceId']} {monitor.canonical_url(notice['url'])}"), daily)

    def test_text_only_listing_and_existing_state_migration(self):
        source = monitor.Source(monitor.ASSESSMENT, "新竹市", "https://special.hc.edu.tw/Outer/Index", True, True)
        html = "<main>學前特教公告欄與歷年計畫<a onclick='ShowNews(123)'>115學年度優先入園鑑定安置簡章</a></main>"
        snapshot = monitor.inspect_page(source, html.encode(), "text/html", source.url)
        self.assertEqual(snapshot["titles"], ["115學年度優先入園鑑定安置簡章"])
        with (patch.object(monitor, "sources_from_catalog", return_value=[source]),
              patch.object(monitor, "fetch", return_value=(snapshot, None)),
              patch.dict(os.environ, {"OPENFUN_API_TOKEN": ""})):
            prior = {"sources": {source.key: {"snapshot": {"kind": "page", "hash": "old"}}}}
            state, first = monitor.scan({}, prior, date(2026, 12, 5))
            _, second = monitor.scan({}, state, date(2026, 12, 6))
        self.assertEqual(first["findings"], [])
        self.assertEqual(second["findings"], [])
        self.assertIn("1 筆", second["indexes"]["新竹市"])

    def test_official_notice_attachment_scope(self):
        item = {"resourceId": monitor.ASSESSMENT, "url": "https://agency.gov.tw/news", "area": "範例", "title": "簡章"}
        file = "https://school.edu.tw/form.pdf"
        state = {monitor.digest(f"{monitor.ASSESSMENT} {item['url']}"): {"snapshot": {"attachments": [
            file, file, "https://invalid.example/form.pdf", "https://agency.gov.tw/archive/"
        ]}}}
        files = list(monitor.notice_attachments({"governmentNotices": [item]}, state, []))
        self.assertEqual([s.url for s in files], [file])
        self.assertEqual(list(monitor.notice_attachments({"governmentNotices": [item]}, state, files)), [])

    def test_taitung_notice_pdf_viewer_tracks_only_literal_local_files(self):
        url = "https://serc.boe.ttct.edu.tw/identification/detail/1178"
        source = monitor.Source(monitor.ASSESSMENT, "臺東縣", url)
        html = """<main><p>臺東縣學前特殊教育鑑定安置實施計畫，園方依附件公告的期限提出申請。</p>
        <a href="javascript:void(0)" onclick="openPdfModal('/files/plan115.pdf', '實施計畫(含跨教育階段鑑定).pdf')">鑑定安置計畫</a>
        <a href="javascript:void(0)" onclick="openPdfModal('https://other.example/form.pdf', '表件')">其他表件</a>
        <a href="javascript:void(0)" onclick="openPdfModal(filePath, '附件')">其他附件</a>
        <a href="javascript:void(0)" onclick="openPdfModal('/files/list.pdf', '名冊')">學生名冊</a></main>"""
        snapshot = monitor.inspect_page(source, html.encode(), "text/html", url)
        file = "https://serc.boe.ttct.edu.tw/files/plan115.pdf"
        self.assertEqual(snapshot["attachments"], [file])
        item = {"resourceId": monitor.ASSESSMENT, "url": url, "area": "臺東縣", "title": "學前鑑定計畫"}
        state = {source.key: {"snapshot": snapshot}}
        files = monitor.notice_attachments({"governmentNotices": [item]}, state, [])
        self.assertEqual([entry.url for entry in files], [file])
        elsewhere = monitor.inspect_page(source, html.encode(), "text/html", "https://other.example/page")
        self.assertEqual(elsewhere["attachments"], [])

    def test_relevant_policy_change_and_unrelated_news(self):
        source = monitor.Source(monitor.CARD, "範例", "https://example.org/card")

        def page(points, news):
            html = (f"<title>愛心卡</title><main><p>設籍本縣的身心障礙者可申請愛心卡，每月補助 <b>{points}</b> 點。</p>"
                    f"<p>{news}</p><footer>瀏覽人次 123</footer></main>")
            return monitor.inspect_page(source, html.encode(), "text/html", source.url)

        old = page(300, "開放全新藝文展覽")
        self.assertEqual(monitor.change_for(source, old, page(300, "本週舉辦海邊音樂節")), [])
        self.assertEqual(monitor.change_for(source, old, page(500, "新聞")), ["page-updated"])

    def test_index_ignores_rosters_and_keeps_known_entries_through_rotation(self):
        source = monitor.Source(monitor.ASSESSMENT, "範例", "https://example.org/news", daily=True, index=True)
        html = "<main>" + "".join(f'<a href="/{i}">網站導覽選單 {i}</a>' for i in range(5))
        html += '<a href="/apply">特教鑑定安置實施計畫</a><a href="/list">特教鑑定安置名冊</a></main>'
        first = monitor.inspect_page(source, html.encode(), "text/html", source.url)
        self.assertEqual(first["entries"], {"https://example.org/apply": "特教鑑定安置實施計畫"})
        with self.assertRaisesRegex(ValueError, "回應缺少"):
            monitor.inspect_page(source, b"<main>Unexpected server response without the listings.</main>",
                                 "text/html", source.url)

        with self.assertRaisesRegex(ValueError, "未回傳 HTML"):
            monitor.inspect_page(source, b"%PDF-1.5", "application/pdf", source.url)

        next_index = {"kind": "index", "entries": {"https://example.org/apply2": "第二梯次鑑定安置計畫"}}
        with (patch.object(monitor, "sources_from_catalog", return_value=[source]),
              patch.object(monitor, "fetch", side_effect=[(first, None), (next_index, None), (first, None)]),
              patch.dict(os.environ, {"OPENFUN_API_TOKEN": ""})):
            state, initial = monitor.scan({}, {}, date(2026, 12, 1))
            state, changed = monitor.scan({}, state, date(2026, 12, 2))
            _, repeated = monitor.scan({}, state, date(2026, 12, 3))
        self.assertEqual(initial["findings"], [])
        self.assertEqual(len(changed["findings"]), 1)
        self.assertEqual(repeated["findings"], [])

    def test_assessment_tracks_gifted_application_notices(self):
        titles = [
            "國小一般智能資優學生鑑定簡章",
            "學術性向資賦優異學生鑑定",
            "學前優先入園申請時程",
            "國小一般智能資優學生鑑定結果名冊",
            "資賦優異學生鑑定研習活動",
        ]
        source = monitor.Source(monitor.ASSESSMENT, "範例", "https://example.org/news", index=True)
        links = "".join(f'<a href="/{index}">{title}</a>' for index, title in enumerate(titles))
        official = monitor.inspect_page(source, f"<main>{links}</main>".encode(), "text/html", source.url)
        expected = {f"https://example.org/{index}": title for index, title in enumerate(titles[:3])}
        self.assertEqual(official["entries"], expected)

        def query(request):
            clauses = json.loads(request.data)["query"]["bool"]["must"][0]["bool"]["should"]
            terms = [clause["match_phrase"]["title"] for clause in clauses]
            matches = [
                {"_source": {"id": str(index), "source_url": f"https://example.org/{index}", "title": title}}
                for index, title in enumerate(titles)
                if any(term in title for term in terms)
            ]
            return json.dumps({"hits": {"hits": matches}}).encode(), "application/json", request.full_url

        with patch.object(monitor, "read_response", side_effect=query):
            records = monitor.openfun_records("test", date(2026, 12, 4))
        self.assertTrue(all(record["article"] == monitor.ASSESSMENT for record in records.values()))
        self.assertEqual({record["url"]: record["title"] for record in records.values()}, expected)

    def test_weekly_failure_preserves_the_good_snapshot(self):
        source = monitor.Source(monitor.SUBSIDY, "範例", "https://example.org/grant")
        old = {"kind": "document", "hash": "original"}
        with (patch.object(monitor, "sources_from_catalog", return_value=[source]),
              patch.object(monitor, "fetch", side_effect=[(old, None), (None, "HTTP 503"),
                           ({"kind": "document", "hash": "updated"}, None)]) as fetch,
              patch.dict(os.environ, {"OPENFUN_API_TOKEN": ""})):
            state, _ = monitor.scan({}, {}, date(2026, 11, 30))
            state, daily = monitor.scan({}, state, date(2026, 12, 1))
            state, outage = monitor.scan({}, state, date(2026, 12, 7))
            self.assertEqual(state["sources"][source.key]["snapshot"], old)
            _, resumed = monitor.scan({}, state, date(2026, 12, 14))
        self.assertEqual(daily["checked"], 0)
        self.assertEqual(outage["success"], 0)
        self.assertEqual(fetch.call_count, 3)
        self.assertEqual(len(resumed["findings"]), 1)

    def test_openfun_first_with_official_and_attachment_monitoring(self):
        index = monitor.Source(monitor.CARD, "公告清單", "https://county.gov.tw/news", index=True)
        document = monitor.Source(monitor.CARD, "公告附件", "https://county.gov.tw/terms.pdf")
        indexed_url = "https://county.gov.tw/news/1"
        direct_url = "https://county.gov.tw/news/2"
        matching_record = {"article": monitor.CARD, "url": indexed_url, "title": "愛心卡點數調整",
                           "revision": None, "seen_on": "2026-12-07"}
        state = {"openfun": {}, "sources": {
            index.key: {"snapshot": {"kind": "index", "entries": {}}},
            document.key: {"snapshot": {"kind": "document", "hash": "old"}},
        }}
        for unavailable in (False, True):
            with self.subTest(unavailable=unavailable):
                order = []

                def query(*_):
                    order.append("openfun")
                    if unavailable:
                        raise URLError("offline")
                    return {"record": matching_record}

                def fetch(source, previous=None):
                    order.append("direct")
                    if source.index:
                        return {"kind": "index", "entries": {indexed_url: "愛心卡點數調整",
                                                             direct_url: "愛心卡適用路線異動"}}, None
                    return {"kind": "document", "hash": "updated"}, None

                with (patch.object(monitor, "sources_from_catalog", return_value=[index, document]),
                      patch.object(monitor, "openfun_records", side_effect=query),
                      patch.object(monitor, "fetch", side_effect=fetch),
                      patch.dict(os.environ, {"OPENFUN_API_TOKEN": "dummy"})):
                    updated, report = monitor.scan({}, state, date(2026, 12, 7))
                self.assertEqual(order, ["openfun", "direct", "direct"])
                findings = report["findings"]
                self.assertIn({"source": index.url, "changes": ["new-index-entry"]}, findings)
                self.assertIn({"source": "https://county.gov.tw/", "changes": ["document-updated"]}, findings)
                self.assertEqual({"source": indexed_url, "changes": ["new-provider-entry"]} in findings,
                                 not unavailable)
                self.assertEqual(report["official_changes"], 3)
                self.assertEqual(report["openfun_changes"], 0 if unavailable else 1)
                self.assertEqual(report["shared_changes"], 0 if unavailable else 1)
                self.assertEqual(updated["sources"][document.key]["snapshot"]["hash"], "updated")

    def test_openfun_matches_count_without_skipping_official_checks(self):
        article = monitor.ASSESSMENT
        covered = monitor.Source(article, "已有本文", "https://example.org/news/1", daily=True)
        incomplete = monitor.Source(article, "日期見附件", "https://example.org/news/2", daily=True)
        different_url = monitor.Source(article, "其他來源", "https://example.org/news/3", daily=True)
        file = monitor.Source(article, "附件", "https://example.org/dates.pdf", daily=True)
        index = monitor.Source(article, "公告入口", "https://example.org/news", daily=True, index=True)
        records = {
            name: {"article": article, "url": source.url, "title": "鑑定安置公告",
                   "revision": None, "seen_on": "2026-12-07", "details_available": source != incomplete}
            for name, source in (("covered", covered), ("incomplete", incomplete), ("file", file), ("index", index))
        }
        sources = [covered, incomplete, different_url, file, index]
        with (patch.object(monitor, "sources_from_catalog", return_value=sources),
              patch.object(monitor, "openfun_records", side_effect=[records, URLError("offline")]),
              patch.object(monitor, "fetch", return_value=({"kind": "document", "hash": "test"}, None)) as fetch,
              patch.dict(os.environ, {"OPENFUN_API_TOKEN": "dummy"})):
            first, report = monitor.scan({}, {"openfun": {}}, date(2026, 12, 7))
            self.assertCountEqual([call.args[0] for call in fetch.call_args_list], sources)
            self.assertEqual(report["openfun_with_details"], 1)
            fetch.reset_mock()
            _, fallback = monitor.scan({}, first, date(2026, 12, 8))
            self.assertCountEqual([call.args[0] for call in fetch.call_args_list], sources)
            self.assertEqual(fallback["openfun_with_details"], 0)

    def test_official_page_updates_remain_visible_when_openfun_is_unchanged(self):
        source = monitor.Source(monitor.CARD, "公告", "https://example.org/card", daily=True)
        record = {"article": source.article, "url": source.url, "title": "愛心卡公告",
                  "revision": None, "seen_on": "2026-12-07", "details_available": True, "content_hash": "complete"}
        old_snapshot = {"kind": "document", "hash": "old"}
        previous = {"sources": {source.key: {"snapshot": old_snapshot}}}
        for provider_history in (None, {"notice": {**record, "content_hash": None}}, {"notice": record}):
            with (
                self.subTest(provider_history=provider_history),
                patch.object(monitor, "sources_from_catalog", return_value=[source]),
                patch.object(monitor, "openfun_records", return_value={"notice": record}),
                patch.object(monitor, "fetch", return_value=({"kind": "document", "hash": "new"}, None)),
                patch.dict(os.environ, {"OPENFUN_API_TOKEN": "dummy"}),
            ):
                state, report = monitor.scan({}, {**previous, "openfun": provider_history}, date(2026, 12, 7))
                self.assertEqual(report["openfun_with_details"], 1)
                self.assertEqual(report["official_changes"], 1)
                self.assertEqual(report["shared_changes"], 0)
                self.assertEqual(len(report["findings"]), 1)
                self.assertEqual(state["sources"][source.key]["snapshot"]["hash"], "new")

    def test_openfun_content_detects_changes_and_attachment_only_notices(self):
        original = {"published_time": "2026-12-07T10:00:00+08:00", "attachments": [],
                    "content_text": "設籍本市的特教需求幼兒自 2026 年 12 月 8 日起可到戶籍地學校申請。"}
        before, usable = monitor.openfun_notice_content(original)
        self.assertTrue(usable)
        reordered_time = {**original, "modified_time": "2026-12-08T08:00:00"}
        self.assertEqual(before, monitor.openfun_notice_content(reordered_time)[0])
        after, usable = monitor.openfun_notice_content({**original, "content_text": original["content_text"].replace("8 日", "9 日")})
        self.assertTrue(usable)
        self.assertNotEqual(before, after)
        attachment_only = {**original, "content_text": original["content_text"] + "報名期限詳如附件。"}
        self.assertFalse(monitor.openfun_notice_content(attachment_only)[1])
        no_dates = {**original, "content_text": "設籍本市的特教需求幼兒可申請 116 學年度的鑑定與安置。"}
        self.assertFalse(monitor.openfun_notice_content(no_dates)[1])
        self.assertFalse(monitor.openfun_notice_content({**original, "published_time": None})[1])
        self.assertFalse(monitor.openfun_notice_content({**original, "attachments": None})[1])


    def test_public_issue_and_baseline_only_use_metadata(self):
        source = monitor.Source(monitor.ASSESSMENT, "公告", "https://county.gov.tw/notice?id=12",
                                daily=True, notice=True)
        old_link = "https://county.gov.tw/video/a"
        new_link = "https://county.gov.tw/video/b"
        def inspect(token, link):
            html = (f'<title>鑑定 {token}</title><main><p>公告與申請說明</p>'
                    f'<table><tr><td>鑑定</td><td>{token}</td><td>12月31日</td></tr></table>'
                    f'<a href="{link}">說明影片</a><a href="/{token}.pdf" download>{token}.pdf</a></main>')
            return monitor.inspect_page(source, html.encode(), "text/html", source.url)
        old, new, link_only = inspect("OldSyntheticRow", old_link), inspect("NewSyntheticRow", old_link), inspect("NewSyntheticRow", new_link)
        feed = {"providerRecordSynthetic": {"article": source.article, "url": source.url,
                 "title": "UnpublishedSyntheticTitle", "published": "2026-12-31", "seen_on": "2026-12-04"}}
        with (patch.object(monitor, "sources_from_catalog", return_value=[source]),
              patch.object(monitor, "openfun_records", return_value=feed),
              patch.object(monitor, "fetch", side_effect=[(old, None), (new, None), (link_only, None), (link_only, None)]),
              patch.dict(os.environ, {"OPENFUN_API_TOKEN": "test"})):
            state, _ = monitor.scan({}, {"openfun": {}}, date(2026, 12, 4))
            state, change = monitor.scan({}, state, date(2026, 12, 5))
            state, link_change = monitor.scan({}, state, date(2026, 12, 6))
            state, repeat = monitor.scan({}, state, date(2026, 12, 7))
        issue = list(github.issue_bodies(change["findings"] + link_change["findings"], "revision",
                                       "https://github.com/luyotw/asd-support/actions/runs/9"))[0][3]
        self.assertIn(source.url, issue)
        for category in ("來源頁面內容有變動", "來源頁面連結有變動", "新增附件", "撤下附件"):
            self.assertIn(category, issue)
        for token in ("OldSyntheticRow", "NewSyntheticRow", "UnpublishedSyntheticTitle",
                      "providerRecordSynthetic", "12月31日", "2026-12-31", ".pdf"):
            self.assertNotIn(token, issue + github.serialize(state) + json.dumps(change, ensure_ascii=False))
        self.assertEqual(repeat["findings"], [])

    def test_legacy_baseline_migrates_without_retaining_scraped_data(self):
        page_url = "https://county.gov.tw/notice"
        file = "https://county.gov.tw/SyntheticPrivateFilename.pdf"
        legacy = {"version": 1, "sources": {
            f"{monitor.ASSESSMENT} {page_url}": {"snapshot": {
                "kind": "page", "hash": "same", "excerpt": ["SyntheticRow"],
                "facts": ["12月31日"], "attachments": [file], "attachment_names": {file: "SyntheticName"},
            }},
            f"{monitor.ASSESSMENT} {file}": {"snapshot": {
                "kind": "document", "hash": "pdf", "pdf": {"structure": "structure", "excerpt": ["SyntheticPDFRow"]},
            }},
        }}
        existing = monitor.compact_state(legacy)
        encoded = github.serialize(existing)
        self.assertNotIn("Synthetic", encoded)
        self.assertNotIn("12月31日", encoded)
        source = monitor.Source(monitor.ASSESSMENT, "公告", page_url)
        old = existing["sources"][source.key]["snapshot"]
        self.assertEqual(monitor.change_for(source, old, {"kind": "page", "hash": "same"}), [])
        self.assertEqual(existing, monitor.compact_state(existing))
        self.assertEqual(monitor.safe_index_source_url("https://county.gov.tw/news/CasePersonSlug"),
                         "https://county.gov.tw/")
        self.assertEqual(monitor.safe_source_url("https://county.gov.tw/notice?id=42&name=CasePerson"),
                         "https://county.gov.tw/notice?id=42")
        self.assertIsNone(monitor.safe_source_url("https://unrelated.example/case"))

    def test_legacy_issue_marker_is_preserved_without_republishing_the_excerpt(self):
        import hashlib
        legacy = [["原始來源 <https://county.gov.tw/case.pdf>", "- SyntheticPrivateRow 12月31日"]]
        marker = hashlib.sha256(("pending-sha\n" + "\n".join(legacy[0] + [""])).encode()).hexdigest()
        batches = list(github.issue_bodies(legacy, "pending-sha",
                                          "https://github.com/luyotw/asd-support/actions/runs/10"))
        self.assertIn(marker, batches[0][2])
        self.assertNotIn("SyntheticPrivateRow", batches[0][3])
        self.assertNotIn("case.pdf", batches[0][3])
        old_state = {"version": 1, "sources": {}, "pending": {
            "date": "2026-12-03", "run_url": "https://github.com/luyotw/asd-support/actions/runs/10",
            "findings": legacy,
        }}
        def api(path, payload=None, method=None, **_kwargs):
            if "/labels?" in path:
                return [[{"name": github.LABEL}]]
            if "/issues?" in path:
                return [[{"body": batches[0][2]}]]
            self.fail(f"Already delivered legacy batch was delivered again: {path}")
        with (patch.object(github, "api", side_effect=api),
              patch.object(github, "save_state", return_value="final") as save):
            self.assertEqual(github.deliver_pending("repos/luyotw/asd-support", old_state, "pending-sha"), "final")
        self.assertNotIn("pending", save.call_args.args[1])

    def test_issue_creation_can_resume_after_the_final_state_save_fails(self):
        saved = {"version": 1, "sources": {}, "pending": {
            "date": "2026-12-03", "run_url": "https://github.com/starharbor/example/actions/runs/1",
            "findings": [{"source": "https://county.gov.tw/notice?id=10", "changes": ["page-updated"]}],
        }}
        posted = []
        persisted = json.dumps(saved)

        def api(path, payload=None, method=None, **_kwargs):
            if "/labels?" in path:
                return [[{"name": github.LABEL}]]
            if "/issues?" in path:
                return [posted]
            if path.endswith("/issues"):
                posted.append(payload)
                return {"html_url": "https://github.com/starharbor/example/issues/1"}
            if method == "PUT" and len(posted) == 1:
                return {"content": {"sha": "final"}}
            self.fail(f"Unexpected request: {path}")

        with patch.object(github, "api", side_effect=api):
            with patch.object(github, "save_state", side_effect=RuntimeError("state unavailable")):
                with self.assertRaisesRegex(RuntimeError, "state unavailable"):
                    github.deliver_pending("repos/starharbor/example", saved, "pending-sha")
            self.assertEqual(github.deliver_pending("repos/starharbor/example", json.loads(persisted),
                                                    "pending-sha"), "final")
        self.assertEqual(len(posted), 1)


if __name__ == "__main__":
    unittest.main()
