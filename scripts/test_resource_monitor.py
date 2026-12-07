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
    def test_timeline_review_finds_missing_same_day_and_cross_year_deadlines(self):
        catalog = json.loads((monitor.ROOT / "catalog.json").read_text())
        today = date(2026, 12, 7)
        before = monitor.timeline_gaps(catalog, today)
        for area, article, day, field in [
            ("新北市", monitor.ASSESSMENT, "2026-12-15", "小一"),
            ("花蓮縣", monitor.SUBSIDY, "2027-01-05", "申請"),
        ]:
            key = f"{article}:{area}:{field}:{day}"
            self.assertNotIn(key, before)
            for notice in catalog["governmentNotices"]:
                if notice["area"] == area and notice["resourceId"] == article and "入園" not in notice["title"]:
                    notice["dates"] = [m for m in notice["dates"] if m["date"] != day]
            self.assertIn(key, monitor.timeline_gaps(catalog, today))
        december = {k for k in before if ":monthly:" in k}
        self.assertEqual(len(december), 22)
        january = monitor.timeline_gaps(catalog, date(2027, 1, 1))
        self.assertTrue(december.isdisjoint(january))

    def test_catalog_daily_coverage(self):
        catalog = json.loads((monitor.ROOT / "catalog.json").read_text())
        sources = monitor.sources_from_catalog(catalog)
        daily = {s.key for s in sources if s.daily}
        counties = {s.name[:3] for s in sources if s.article == monitor.ASSESSMENT and s.index}
        self.assertEqual(counties, set("基隆市 臺北市 新北市 桃園市 新竹市 新竹縣 宜蘭縣 苗栗縣 臺中市 彰化縣 南投縣 "
                                       "雲林縣 嘉義市 嘉義縣 臺南市 高雄市 屏東縣 花蓮縣 臺東縣 澎湖縣 金門縣 連江縣".split()))
        for notice in catalog["governmentNotices"]:
            self.assertIn(f"{notice['resourceId']} {monitor.canonical_url(notice['url'])}", daily)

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
        self.assertIn("既有清單首次盤點", "\n".join(first["findings"][0]))
        self.assertEqual(second["findings"], [])
        self.assertIn("1 筆", second["indexes"]["新竹市"])

    def test_official_notice_attachment_scope(self):
        item = {"resourceId": monitor.ASSESSMENT, "url": "https://agency.gov.tw/news", "area": "範例", "title": "簡章"}
        file = "https://school.edu.tw/form.pdf"
        state = {f"{monitor.ASSESSMENT} {item['url']}": {"snapshot": {"attachments": [
            file, file, "https://invalid.example/form.pdf", "https://agency.gov.tw/archive/"
        ]}}}
        files = list(monitor.notice_attachments({"governmentNotices": [item]}, state, []))
        self.assertEqual([s.url for s in files], [file])
        self.assertEqual(list(monitor.notice_attachments({"governmentNotices": [item]}, state, files)), [])

    def test_relevant_policy_change_and_unrelated_news(self):
        source = monitor.Source(monitor.CARD, "範例", "https://example.org/card")

        def page(points, news):
            html = (f"<title>愛心卡</title><main><p>設籍本縣的身心障礙者可申請愛心卡，每月補助 <b>{points}</b> 點。</p>"
                    f"<p>{news}</p><footer>瀏覽人次 123</footer></main>")
            return monitor.inspect_page(source, html.encode(), "text/html", source.url)

        old = page(300, "開放全新藝文展覽")
        self.assertEqual(monitor.change_for(source, old, page(300, "本週舉辦海邊音樂節")), [])
        self.assertIn("300 點 → 新見 500 點", monitor.change_for(source, old, page(500, "新聞"))[1])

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
        index = monitor.Source(monitor.CARD, "公告清單", "https://example.org/news", index=True)
        document = monitor.Source(monitor.CARD, "公告附件", "https://example.org/terms.pdf")
        indexed_url = "https://example.org/news/1"
        direct_url = "https://example.org/news/2"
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

                def fetch(source):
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
                joined = "\n".join("\n".join(lines) for lines in report["findings"])
                self.assertEqual(joined.count("愛心卡點數調整"), 1)
                self.assertIn("愛心卡適用路線異動", joined)
                self.assertIn("來源檔案內容或格式變動", joined)
                self.assertEqual("歐噴公告索引" in joined, not unavailable)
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
        after, usable = monitor.openfun_notice_content({**original, "content_text": original["content_text"].replace("8 日", "9 日")})
        self.assertTrue(usable)
        self.assertNotEqual(before, after)
        attachment_only = {**original, "content_text": original["content_text"] + "報名期限詳如附件。"}
        self.assertFalse(monitor.openfun_notice_content(attachment_only)[1])
        no_dates = {**original, "content_text": "設籍本市的特教需求幼兒可申請 116 學年度的鑑定與安置。"}
        self.assertFalse(monitor.openfun_notice_content(no_dates)[1])
        self.assertFalse(monitor.openfun_notice_content({**original, "published_time": None})[1])
        self.assertFalse(monitor.openfun_notice_content({**original, "attachments": None})[1])

    def test_issue_creation_can_resume_after_the_final_state_save_fails(self):
        saved = {"version": 1, "sources": {}, "pending": {
            "date": "2026-12-03", "run_url": "https://github.com/starharbor/example/actions/runs/1",
            "findings": [["星泊文章及連結", "- 新增受理日期"]],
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
