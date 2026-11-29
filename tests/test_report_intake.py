"""The channel-report intake reads the service's block and closes only real fixes."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import report_intake  # noqa: E402
import scraper  # noqa: E402


def body(channel="Big Ten Network", url="http://23.237.104.106:8080/USA_BTN/index.m3u8", error=""):
    report = {
        "schema": 1,
        "fingerprint": "abc123",
        "channel": channel,
        "group": "Sports",
        "url": url,
        "server": "1 of 2",
        "app": "PremiumTV Android 1.1.28",
        "platform": "Android 14",
        "reported": "2026-11-29T14:00:00Z",
    }
    if error:
        report["error"] = error
    return "\n".join(
        [
            "### Channel report",
            "",
            f"**Channel:** {channel}",
            "",
            "<!-- premiumtv-report",
            json.dumps(report),
            "-->",
        ]
    )


PLAYLIST = """#EXTM3U
#EXTINF:-1 tvg-id="Big.Ten.Network.HD.us2" group-title="Sports",Big Ten Network
http://23.237.104.106:8080/USA_BTN/index.m3u8
#EXTINF:-1 tvg-id="NBC.us@WGAL" tvg-name="WGAL" group-title="NBC",WGAL 8 (NBC) - Lancaster PA (720p)
https://example.test/wgal.m3u8
#EXTINF:-1 tvg-id="CBS.us@WHP" group-title="CBS",CBS 21 (WHP) - Harrisburg PA (720p)
https://example.test/whp.m3u8
"""

ESPN_SIBLINGS = """#EXTM3U
#EXTINF:-1 tvg-id="ESPN2.HD.us2" tvg-name="ESPN2" group-title="Sports",ESPN2
https://example.test/espn2.m3u8
#EXTINF:-1 tvg-id="ESPN2LatinAmerica.us@Colombia" tvg-name="ESPN 2 Latin America" group-title="Sports",ESPN 2 Latin America Colombia (1080p)
https://example.test/espn2-latam.m3u8
"""

ESPN_PLAYLIST = """#EXTM3U
#EXTINF:-1 tvg-id="ESPN.HD.us2" tvg-name="ESPN" group-title="Sports",ESPN
https://example.test/espn.m3u8
#EXTINF:-1 tvg-id="ESPN.HD.us2" tvg-name="ESPN Backup" group-title="Sports Backups",ESPN (Backup 1)
https://example.test/espn-backup.m3u8
#EXTINF:-1 tvg-id="ESPN2.HD.us2" tvg-name="ESPN2" group-title="Sports",ESPN2
https://example.test/espn2.m3u8
#EXTINF:-1 tvg-id="ESPN2LatinAmerica.us@Colombia" tvg-name="ESPN 2 Latin America" group-title="Sports",ESPN 2 Latin America Colombia (1080p)
https://example.test/espn2-latam.m3u8
"""


class ReportBlockTests(unittest.TestCase):
    def test_reads_the_hidden_block(self):
        report = report_intake.parse_report_body(body())
        self.assertEqual(report["channel"], "Big Ten Network")
        self.assertEqual(report["fingerprint"], "abc123")
        self.assertEqual(report["group"], "Sports")

    def test_ignores_a_body_without_the_block(self):
        self.assertIsNone(report_intake.parse_report_body("### nothing here"))
        self.assertIsNone(report_intake.parse_report_body("<!-- premiumtv-report {bad json} -->"))

    def test_reads_a_block_with_a_brace_comment_or_marker_inside_a_string(self):
        message = "the player said <!-- premiumtv-report {not json} } then { --> done"
        report = report_intake.parse_report_body(body(error=message))
        self.assertEqual(report["error"], message)

    def test_a_reported_call_sign_finds_its_local_station(self):
        feeds = report_intake.published_feeds(PLAYLIST, "WGAL")
        self.assertEqual(len(feeds), 1)
        self.assertIn("WGAL", feeds[0].name)
        self.assertEqual(report_intake.published_feeds(PLAYLIST, "Not A Channel"), [])

    def test_a_short_name_does_not_match_its_numeric_sibling(self):
        self.assertEqual(report_intake.published_feeds(ESPN_SIBLINGS, "ESPN"), [])
        feeds = report_intake.published_feeds(ESPN_SIBLINGS, "ESPN2")
        self.assertEqual([feed.name for feed in feeds], ["ESPN2"])

    def test_an_exact_name_also_returns_its_guide_id_backups(self):
        feeds = report_intake.published_feeds(ESPN_PLAYLIST, "ESPN")
        self.assertEqual([feed.name for feed in feeds], ["ESPN", "ESPN (Backup 1)"])

    def test_feed_identity_ignores_a_rotated_token(self):
        one = "https://cdn.test/live/usa_btn.m3u8?token=old"
        two = "https://cdn.test/live/usa_btn.m3u8?token=new"
        self.assertEqual(report_intake.feed_identity(one), report_intake.feed_identity(two))
        self.assertEqual(report_intake.feed_identity(one), "cdn.test/live/usa_btn.m3u8")

    def test_public_url_drops_the_query(self):
        self.assertEqual(
            report_intake.public_url("https://cdn.test/live.m3u8?token=secret#frag"),
            "https://cdn.test/live.m3u8",
        )

    def test_labelled_and_title_searched_reports_merge_once(self):
        merged = report_intake.unique_issues(
            [
                [{"number": 12}, {"number": 13}],
                [{"number": 13}, {"number": 14, "pull_request": {}}],
                [{"number": 15}],
            ]
        )
        self.assertEqual([issue["number"] for issue in merged], [12, 13, 15])

    def test_published_feeds_are_found_by_channel_name(self):
        feeds = report_intake.published_feeds(PLAYLIST, "Big Ten Network")
        self.assertEqual(len(feeds), 1)
        self.assertIn("USA_BTN", feeds[0].url)
        self.assertEqual(report_intake.published_feeds(PLAYLIST, "WGAL")[0].name[:4], "WGAL")
        self.assertEqual(report_intake.published_feeds(PLAYLIST, "Not A Channel"), [])


class ApplyTests(unittest.TestCase):
    def test_a_failed_close_is_reported_instead_of_claiming_success(self):
        with tempfile.TemporaryDirectory() as tmp:
            playlist = Path(tmp) / "playlist.m3u"
            playlist.write_text(PLAYLIST, encoding="utf-8")
            out = Path(tmp) / "summary.json"
            issue = {
                "number": 7,
                "body": body(url="http://23.237.104.106:8080/USA_BTN/index.m3u8"),
                "labels": [{"name": report_intake.REPORT_LABEL}, {"name": report_intake.NEEDS_LABEL}],
            }
            calls = []

            def fake_api(method, path, data=None, repo=None):
                calls.append((method, path, data))
                if method == "PATCH":
                    return False, {}
                return True, {}

            with mock.patch.object(report_intake, "token", return_value="t"), mock.patch.object(
                report_intake, "list_open_reports", return_value=[issue]
            ), mock.patch.object(
                report_intake.link_check,
                "verify_link",
                return_value={"status": "working", "reason": "hls, segment ok"},
            ), mock.patch.object(report_intake, "api", side_effect=fake_api):
                self.assertEqual(
                    report_intake.main(
                        ["--apply", "--playlist", str(playlist), "--json-out", str(out)]
                    ),
                    0,
                )

            summary = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(summary["resolved"], 1)
            self.assertEqual(summary["closed"], 0)
            self.assertTrue(any(method == "PATCH" for method, _, _ in calls))
            comments = [data for method, path, data in calls if method == "POST" and path.endswith("/comments")]
            self.assertTrue(any("close request failed" in (data or {}).get("body", "") for data in comments))


class DecisionTests(unittest.TestCase):
    def test_a_working_published_feed_resolves_the_report(self):
        feeds = [scraper.Channel(name="Big Ten Network", url="http://a.test/live.m3u8", source="pub")]
        probe = lambda channel: {"status": "working", "reason": "hls, 204 000 bytes"}
        outcome = report_intake.evaluate({"channel": "Big Ten Network", "url": ""}, feeds, probe)
        self.assertTrue(outcome["resolved"])
        self.assertIn("published feed", outcome["reason"])

    def test_a_session_fault_is_not_closed_by_the_same_feed(self):
        url = "http://a.test/live.m3u8"
        feeds = [scraper.Channel(name="Big Ten Network", url=url, source="pub")]
        probe = lambda channel: {"status": "working", "reason": "hls, 2 s"}
        outcome = report_intake.evaluate(
            {
                "channel": "Big Ten Network",
                "url": url,
                "error": "The stream stopped after ten minutes of watching",
            },
            feeds,
            probe,
        )
        self.assertFalse(outcome["resolved"])
        self.assertIn("second source", outcome["reason"])

    def test_a_stream_that_freezes_mid_show_is_a_session_fault(self):
        url = "http://a.test/live.m3u8"
        feeds = [scraper.Channel(name="Big Ten Network", url=url, source="pub")]
        probe = lambda channel: {"status": "working", "reason": "hls, 2 s"}
        outcome = report_intake.evaluate(
            {
                "channel": "Big Ten Network",
                "url": url,
                "error": "The stream freezes after ten minutes of watching",
            },
            feeds,
            probe,
        )
        self.assertFalse(outcome["resolved"])
        self.assertIn("second source", outcome["reason"])

    def test_a_rotated_token_on_the_same_feed_is_still_the_same_feed(self):
        feeds = [
            scraper.Channel(
                name="Big Ten Network",
                url="http://a.test/live.m3u8?token=new",
                source="pub",
            )
        ]
        probe = lambda channel: {"status": "working", "reason": "hls, 2 s"}
        outcome = report_intake.evaluate(
            {
                "channel": "Big Ten Network",
                "url": "http://a.test/live.m3u8?token=old",
                "error": "The stream stopped after ten minutes of watching",
            },
            feeds,
            probe,
        )
        self.assertFalse(outcome["resolved"])
        self.assertIn("second source", outcome["reason"])

    def test_evidence_urls_do_not_publish_feed_tokens(self):
        feeds = [
            scraper.Channel(
                name="Big Ten Network",
                url="https://cdn.test/live.m3u8?token=secret",
                source="pub",
            )
        ]
        probe = lambda channel: {"status": "offline", "reason": "HTTP 404"}
        outcome = report_intake.evaluate({"channel": "Big Ten Network", "url": ""}, feeds, probe)
        self.assertEqual(outcome["evidence"][0]["url"], "https://cdn.test/live.m3u8")
        self.assertNotIn("secret", json.dumps(outcome))

    def test_a_word_that_contains_a_session_word_is_not_a_session_fault(self):
        feeds = [scraper.Channel(name="Big Ten Network", url="http://a.test/live.m3u8", source="pub")]
        probe = lambda channel: {"status": "working", "reason": "hls, segment ok"}
        for message in ("install failed on this box", "weekend feed failed"):
            outcome = report_intake.evaluate(
                {"channel": "Big Ten Network", "url": "http://a.test/live.m3u8", "error": message},
                feeds,
                probe,
            )
            self.assertTrue(outcome["resolved"], message)

    def test_a_session_fault_is_closed_by_a_replacement_feed(self):
        feeds = [
            scraper.Channel(name="Big Ten Network", url="http://a.test/live.m3u8", source="pub"),
            scraper.Channel(name="Big Ten Network", url="http://b.test/live.m3u8", source="pub"),
        ]
        probe = lambda channel: {"status": "working", "reason": "hls, segment ok"}
        outcome = report_intake.evaluate(
            {
                "channel": "Big Ten Network",
                "url": "http://a.test/live.m3u8",
                "error": "after 10 minutes the feed went dark",
            },
            feeds,
            probe,
        )
        self.assertTrue(outcome["resolved"])
        self.assertEqual(outcome["evidence"][-1]["url"], "http://b.test/live.m3u8")

    def test_dead_published_feeds_leave_the_report_open(self):
        feeds = [scraper.Channel(name="Big Ten Network", url="http://a.test/live.m3u8", source="pub")]
        probe = lambda channel: {"status": "offline", "reason": "HTTP 404"}
        outcome = report_intake.evaluate({"channel": "Big Ten Network", "url": ""}, feeds, probe)
        self.assertFalse(outcome["resolved"])
        self.assertEqual(outcome["evidence"][0]["status"], "offline")

    def test_without_a_published_feed_the_reported_url_is_probed(self):
        seen = []

        def probe(channel):
            seen.append(channel.url)
            return {"status": "working", "reason": "hls, 12 000 bytes"}

        outcome = report_intake.evaluate(
            {"channel": "WGAL", "url": "https://example.test/wgal.m3u8"}, [], probe
        )
        self.assertTrue(outcome["resolved"])
        self.assertEqual(seen, ["https://example.test/wgal.m3u8"])

    def test_an_empty_report_never_claims_a_fix(self):
        outcome = report_intake.evaluate({"channel": "WGAL", "url": ""}, [], lambda channel: {"status": "working"})
        self.assertFalse(outcome["resolved"])


if __name__ == "__main__":
    unittest.main()
