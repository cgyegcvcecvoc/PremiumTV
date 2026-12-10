"""The channel-report intake reads the service's block and closes only real fixes."""

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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


class IntakeApiAndCliTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="premiumtv-intake-")
        self.dir = Path(self.tmp.name)
        self.playlist = self.dir / "PremiumTV.m3u"
        self.playlist.write_text(PLAYLIST, encoding="utf-8")
        self.out = self.dir / "summary.json"

    def tearDown(self):
        self.tmp.cleanup()

    @staticmethod
    def issue(number, channel="WGAL", title="[Channel report] WGAL — server 1 of 1 will not play"):
        return {
            "number": number,
            "title": title,
            "state": "open",
            "labels": [{"name": "channel-report"}],
            "body": body(channel=channel, url="https://example.test/" + channel.lower() + ".m3u8"),
        }

    def test_search_403_falls_back_to_open_issue_titles(self):
        def fake_api(method, path, payload=None, repo="acme/app"):
            if "labels=" in path:
                return True, []
            if path.startswith("/search/issues"):
                return False, {"message": "Resource not accessible by integration"}
            if "state=open" in path:
                return True, [self.issue(7), {"number": 8, "title": "Unrelated", "body": ""}]
            raise AssertionError(path)

        with mock.patch.object(report_intake, "api", side_effect=fake_api):
            issues = report_intake.list_open_reports("acme/app", 50)
        self.assertEqual([7], [item["number"] for item in issues])

    def test_total_listing_failure_exits_2_instead_of_false_green_zero(self):
        with mock.patch.object(report_intake, "token", return_value="t"), \
                mock.patch.object(report_intake, "api", return_value=(False, {"message": "down"})), \
                contextlib.redirect_stdout(io.StringIO()):
            rc = report_intake.main([
                "--repo", "acme/app", "--playlist", str(self.playlist), "--json-out", str(self.out),
            ])
        self.assertEqual(2, rc)
        data = json.loads(self.out.read_text(encoding="utf-8"))
        self.assertIn("could not list open issues", data["error"])

    def test_multi_issue_run_parses_playlist_once_and_apply_write_failure_exits_1(self):
        issues = [self.issue(7, "WGAL"), self.issue(8, "Big Ten Network")]

        def fake_api(method, path, payload=None, repo="acme/app"):
            if method == "GET" and "labels=" in path:
                return True, issues
            if method == "GET" and path.startswith("/search/issues"):
                return True, {"items": []}
            if method == "PATCH":
                return False, {"message": "cannot close"}
            return True, {"ok": True}

        real_parse = scraper.parse_m3u
        with mock.patch.object(report_intake, "token", return_value="t"), \
                mock.patch.object(report_intake, "api", side_effect=fake_api), \
                mock.patch.object(report_intake.scraper, "parse_m3u", wraps=real_parse) as parse_spy, \
                mock.patch.object(
                    report_intake.link_check, "verify_link",
                    return_value={"status": "working", "reason": "hls"},
                ), contextlib.redirect_stdout(io.StringIO()):
            rc = report_intake.main([
                "--repo", "acme/app", "--playlist", str(self.playlist),
                "--apply", "--json-out", str(self.out),
            ])
        self.assertEqual(1, rc)
        self.assertEqual(1, parse_spy.call_count, "the M3U is parsed once per run, not once per issue")
        data = json.loads(self.out.read_text(encoding="utf-8"))
        self.assertEqual(2, data["checked"])
        self.assertEqual(2, data["resolved"])
        self.assertEqual([{"issue": 7, "action": "close"}, {"issue": 8, "action": "close"}], data["errors"])

    def test_worker_comment_safe_json_round_trips_through_parse_report_body(self):
        script = """
        import { pathToFileURL } from 'node:url';
        const { normalizePayload, buildIssueBody } = await import(pathToFileURL(process.argv[1]).href);
        const parsed = normalizePayload({
          channel: 'News } --> [x](https://evil.test) @maintainer',
          group: 'Sports & News',
          url: 'https://example.test/a.m3u8?x=1-->2',
          error: 'stops after ten minutes -->' + String.fromCharCode(10) + '<iframe></iframe>',
          appVersion: '1.1.30',
          platform: 'web -->',
        });
        process.stdout.write(JSON.stringify({ parsed, body: buildIssueBody(parsed, 'fp1') }));
        """
        result = subprocess.run(
            ["node", "--input-type=module", "-e", script, str(ROOT / "report" / "worker.js")],
            cwd=ROOT, capture_output=True, text=True, timeout=30, check=True,
        )
        produced = json.loads(result.stdout)
        decoded = report_intake.parse_report_body(produced["body"])
        self.assertIsNotNone(decoded)
        self.assertEqual(produced["parsed"]["channel"], decoded["channel"])
        self.assertEqual(produced["parsed"]["error"], decoded["error"])
        self.assertEqual(produced["parsed"]["url"], decoded["url"])
        self.assertEqual(produced["parsed"]["platform"], decoded["platform"])
        self.assertEqual("fp1", decoded["fingerprint"])


if __name__ == "__main__":
    unittest.main()
