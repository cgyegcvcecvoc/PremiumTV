"""The channel-report intake reads the service's block and closes only real fixes."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import report_intake  # noqa: E402
import scraper  # noqa: E402


def body(channel="Big Ten Network", url="http://23.237.104.106:8080/USA_BTN/index.m3u8"):
    return "\n".join(
        [
            "### Channel report",
            "",
            f"**Channel:** {channel}",
            "",
            "<!-- premiumtv-report",
            json.dumps(
                {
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
            ),
            "-->",
        ]
    )


PLAYLIST = """#EXTM3U
#EXTINF:-1 tvg-id="Big.Ten.Network.HD.us2" group-title="Sports",Big Ten Network
http://23.237.104.106:8080/USA_BTN/index.m3u8
#EXTINF:-1 tvg-id="NBC.us@WGAL" group-title="NBC",WGAL 8 (NBC) - Lancaster PA (720p)
https://example.test/wgal.m3u8
#EXTINF:-1 tvg-id="CBS.us@WHP" group-title="CBS",CBS 21 (WHP) - Harrisburg PA (720p)
https://example.test/whp.m3u8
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

    def test_a_published_local_station_matches_its_short_name(self):
        self.assertTrue(report_intake.same_channel("WGAL", "WGAL 8 (NBC) - Lancaster PA (720p)"))
        self.assertTrue(report_intake.same_channel("Big Ten Network", "Big Ten Network"))
        self.assertFalse(report_intake.same_channel("CBS", "CBS 21 (WHP) - Harrisburg PA (720p)"))
        self.assertFalse(report_intake.same_channel("WGAL", "WHP 21 (CBS)"))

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
                "error": "stopped after 10 minutes",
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
