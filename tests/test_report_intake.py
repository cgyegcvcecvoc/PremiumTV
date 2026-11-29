"""The channel-report intake reads the service's block and closes only real fixes."""

import json
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import report_intake  # noqa: E402
import scraper  # noqa: E402


def body(channel="Big Ten Network", url="http://23.237.104.106:8080/USA_BTN/index.m3u8", error="", **context):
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
    report.update(context)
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

    def test_reads_structured_playback_context(self):
        report = report_intake.parse_report_body(
            body(
                faultKind="STALL",
                playedSeconds=640.9,
                stallCount=2,
                recoveryPath="direct+retry",
            )
        )
        self.assertEqual(report["faultKind"], "stall")
        self.assertEqual(report["playedSeconds"], 640)
        self.assertEqual(report["stallCount"], 2)
        self.assertEqual(report["recoveryPath"], "direct+retry")

    def test_structured_playback_context_is_sanitized(self):
        report = report_intake.parse_report_body(
            body(faultKind=" ", playedSeconds=-5, stallCount="many", recoveryPath="relay")
        )
        self.assertEqual(report["faultKind"], "")
        self.assertEqual(report["playedSeconds"], 0)
        self.assertEqual(report["stallCount"], 0)
        self.assertEqual(report["recoveryPath"], "relay")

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


class ListingTests(unittest.TestCase):
    def test_newest_reports_win_the_work_budget(self):
        paths = []

        def fake_api(method, path, data=None, repo=None):
            paths.append(path)
            if "/search/issues" in path:
                return True, {"items": [{"number": 7}]}
            return True, [
                {"number": 1},
                {"number": 2},
                {"number": 3},
                {"number": 4},
            ]

        with mock.patch.object(report_intake, "api", side_effect=fake_api):
            issues = report_intake.list_open_reports("acme/app", 3)

        self.assertEqual([issue["number"] for issue in issues], [7, 4, 3])
        self.assertIn("direction=desc", paths[0])
        self.assertIn("order=desc", paths[1])


class ProbeBudgetTests(unittest.TestCase):
    def test_a_report_with_more_feeds_than_the_cap_is_deferred(self):
        feeds = [
            scraper.Channel(name="Big Ten Network", url=f"https://cdn.test/{index}.m3u8", source="pub")
            for index in range(3)
        ]
        probed = []

        def probe(channel):
            probed.append(channel.url)
            return {"status": "offline", "reason": "HTTP 404"}

        with self.assertRaises(report_intake.ReportProbeLimit):
            report_intake.evaluate(
                {"channel": "Big Ten Network", "url": ""},
                feeds,
                probe,
                max_feeds=2,
            )
        self.assertEqual(len(probed), 2)

    def test_a_report_within_the_cap_can_be_labeled_normally(self):
        feeds = [
            scraper.Channel(name="Big Ten Network", url=f"https://cdn.test/{index}.m3u8", source="pub")
            for index in range(2)
        ]
        outcome = report_intake.evaluate(
            {"channel": "Big Ten Network", "url": ""},
            feeds,
            lambda channel: {"status": "offline", "reason": "HTTP 404"},
            max_feeds=2,
        )
        self.assertFalse(outcome["resolved"])
        self.assertEqual(len(outcome["evidence"]), 2)

    def test_the_global_probe_budget_stops_before_another_probe(self):
        budget = report_intake.ProbeBudget(2)
        self.assertEqual(budget.run(lambda: "first"), "first")
        self.assertEqual(budget.run(lambda: "second"), "second")
        with self.assertRaises(report_intake.RunProbeLimit):
            budget.run(lambda: "third")
        self.assertEqual(budget.used, 2)

    def test_the_probe_deadline_stops_before_another_probe(self):
        budget = report_intake.ProbeBudget(0, time.monotonic() - 1)
        with self.assertRaises(report_intake.RunProbeLimit):
            budget.run(lambda: "too late")
        self.assertEqual(budget.used, 0)


class ApplyTests(unittest.TestCase):
    def test_a_viewer_specific_report_is_not_closed_by_a_runner_probe(self):
        with tempfile.TemporaryDirectory() as tmp:
            playlist = Path(tmp) / "playlist.m3u"
            playlist.write_text(PLAYLIST, encoding="utf-8")
            out = Path(tmp) / "summary.json"
            issue = {
                "number": 7,
                "body": body(
                    url="http://23.237.104.106:8080/USA_BTN/index.m3u8",
                    app="PremiumTV Web 0.1.0",
                    platform="Mozilla/5.0 Chrome/120.0 Safari/537.36",
                    faultKind="permanent",
                    error="The provider refuses this browser",
                ),
                "labels": [{"name": report_intake.REPORT_LABEL}],
            }
            calls = []

            def fake_api(method, path, data=None, repo=None):
                calls.append((method, path, data))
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
            self.assertEqual(summary["resolved"], 0)
            self.assertEqual(summary["closed"], 0)
            self.assertEqual(summary["open"], 1)
            self.assertFalse(
                any(method == "PATCH" for method, path, _ in calls),
                "a runner probe must not close a viewer-specific report",
            )

    def test_a_viewer_specific_report_is_not_labeled_as_needing_a_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            playlist = Path(tmp) / "playlist.m3u"
            playlist.write_text(PLAYLIST, encoding="utf-8")
            out = Path(tmp) / "summary.json"
            issue = {
                "number": 7,
                "body": body(
                    url="http://23.237.104.106:8080/USA_BTN/index.m3u8",
                    app="PremiumTV Web 0.1.0",
                    platform="Mozilla/5.0 Chrome/120.0 Safari/537.36",
                    faultKind="permanent",
                    error="The provider refuses this browser",
                ),
                "labels": [
                    {"name": report_intake.REPORT_LABEL},
                    {"name": report_intake.NEEDS_LABEL},
                ],
            }
            calls = []

            def fake_api(method, path, data=None, repo=None):
                calls.append((method, path, data))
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
            self.assertEqual(summary["closed"], 0)
            self.assertEqual(summary["open"], 1)
            self.assertTrue(summary["issues"][0]["viewerSpecific"])
            self.assertTrue(
                any(
                    method == "DELETE" and path.endswith("/labels/needs-source")
                    for method, path, _ in calls
                ),
                "the stale needs-source label must be removed",
            )
            self.assertTrue(
                any(
                    method == "POST"
                    and path.endswith("/issues/7/labels")
                    and report_intake.VIEWER_LABEL in (data or {}).get("labels", [])
                    for method, path, data in calls
                ),
                "the issue must carry the viewer-verification state",
            )
            self.assertFalse(
                any(
                    method == "POST"
                    and path.endswith("/issues/7/labels")
                    and report_intake.NEEDS_LABEL in (data or {}).get("labels", [])
                    for method, path, data in calls
                ),
                "a viewer-specific report must not be relabeled needs-source",
            )
            comments = [
                (data or {}).get("body", "")
                for method, path, data in calls
                if method == "POST" and path.endswith("/comments")
            ]
            self.assertTrue(comments)
            self.assertIn("Needs viewer verification", comments[0])
            self.assertIn("not waiting for a replacement source", comments[0])
            self.assertNotIn("Waiting for a working source", comments[0])
            self.assertFalse(any(method == "PATCH" for method, _, _ in calls))

    def test_probe_budget_defers_the_remaining_reports_without_labeling_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            playlist = Path(tmp) / "playlist.m3u"
            playlist.write_text(PLAYLIST, encoding="utf-8")
            out = Path(tmp) / "summary.json"
            issues = [
                {
                    "number": number,
                    "body": body(url="http://23.237.104.106:8080/USA_BTN/index.m3u8"),
                    "labels": [{"name": report_intake.REPORT_LABEL}],
                }
                for number in (7, 8)
            ]
            calls = []

            def fake_api(method, path, data=None, repo=None):
                calls.append((method, path, data))
                return True, {}

            with mock.patch.object(report_intake, "token", return_value="t"), mock.patch.object(
                report_intake, "list_open_reports", return_value=issues
            ), mock.patch.object(
                report_intake.link_check,
                "verify_link",
                return_value={"status": "offline", "reason": "HTTP 404"},
            ), mock.patch.object(report_intake, "api", side_effect=fake_api):
                self.assertEqual(
                    report_intake.main(
                        [
                            "--apply",
                            "--max-probes",
                            "1",
                            "--playlist",
                            str(playlist),
                            "--json-out",
                            str(out),
                        ]
                    ),
                    0,
                )

            summary = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(summary["checked"], 1)
            self.assertEqual(summary["open"], 1)
            self.assertEqual(summary["deferred"], 1)
            self.assertFalse(any(path.endswith("/issues/8/labels") for _, path, _ in calls))
            self.assertFalse(any(path.endswith("/issues/8/comments") for _, path, _ in calls))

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


class ViewerAwareDecisionTests(unittest.TestCase):
    url = "http://a.test/live.m3u8"

    def _feeds(self, count=1):
        return [
            scraper.Channel(name="Big Ten Network", url=f"http://a.test/live-{index}.m3u8", source="pub")
            for index in range(count)
        ]

    def _probe(self, channel):
        return {"status": "working", "reason": "hls, segment ok"}

    def _report(self, **context):
        report = {"channel": "Big Ten Network", "url": self.url}
        report.update(context)
        return report

    def _assert_runner_cannot_close(self, report, reason):
        outcome = report_intake.evaluate(report, self._feeds(), self._probe)
        self.assertFalse(outcome["resolved"])
        self.assertTrue(outcome["viewerSpecific"])
        self.assertIn(reason, outcome["viewerReasons"])
        self.assertIn("GitHub runner", outcome["reason"])
        self.assertIn("viewer-specific", outcome["reason"])

    def test_a_browser_report_is_not_closed_by_a_runner_probe(self):
        self._assert_runner_cannot_close(
            self._report(
                app="PremiumTV Web 0.1.0",
                platform="Mozilla/5.0 (X11; Linux x86_64) Chrome/120.0 Safari/537.36",
                faultKind="permanent",
                error="The provider refuses this browser",
            ),
            "browser",
        )

    def test_a_geo_blocked_report_is_not_closed_by_a_runner_probe(self):
        self._assert_runner_cannot_close(
            self._report(
                app="PremiumTV Android 1.1.28",
                platform="Android 14",
                faultKind="permanent",
                error="This channel is geo-blocked in your country",
            ),
            "geo",
        )

    def test_a_codec_report_is_not_closed_by_a_runner_probe(self):
        self._assert_runner_cannot_close(
            self._report(
                app="PremiumTV Android 1.1.28",
                platform="Android 14",
                faultKind="media",
                error="The audio codec AC-3 is not supported by this device",
            ),
            "codec",
        )

    def test_a_drm_report_is_not_closed_by_a_runner_probe(self):
        self._assert_runner_cannot_close(
            self._report(
                app="PremiumTV macOS 1.1.28",
                platform="MacIntel",
                faultKind="permanent",
                error="Widevine license rejected (DRM)",
            ),
            "drm",
        )

    def test_a_replacement_feed_does_not_close_a_browser_report(self):
        outcome = report_intake.evaluate(
            self._report(
                app="PremiumTV Web 0.1.0",
                platform="Mozilla/5.0 Chrome/120.0",
                faultKind="permanent",
                error="The provider refuses this browser",
            ),
            self._feeds(2),
            self._probe,
        )
        self.assertFalse(outcome["resolved"])
        self.assertTrue(outcome["viewerSpecific"])
        self.assertIn("browser", outcome["viewerReasons"])

    def test_a_native_network_fault_can_still_close(self):
        outcome = report_intake.evaluate(
            self._report(
                app="PremiumTV Android 1.1.28",
                platform="Android 14",
                faultKind="permanent",
                error="HTTP 404 from the media segment",
            ),
            self._feeds(),
            self._probe,
        )
        self.assertTrue(outcome["resolved"])
        self.assertFalse(outcome["viewerSpecific"])

    def test_a_desktop_apps_webview_user_agent_is_not_a_browser_report(self):
        outcome = report_intake.evaluate(
            self._report(
                app="PremiumTV macOS 1.1.28",
                platform="MacIntel · Mozilla/5.0 Chrome/120.0 Safari/537.36",
                faultKind="permanent",
                error="HTTP 404 from the media segment",
            ),
            self._feeds(),
            self._probe,
        )
        self.assertTrue(outcome["resolved"])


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

    def test_structured_stall_wins_over_a_generic_error(self):
        url = "http://a.test/live.m3u8"
        feeds = [scraper.Channel(name="Big Ten Network", url=url, source="pub")]
        probe = lambda channel: {"status": "working", "reason": "hls, 2 s"}
        outcome = report_intake.evaluate(
            {
                "channel": "Big Ten Network",
                "url": url,
                "error": "network error",
                "faultKind": "stall",
                "stallCount": 2,
            },
            feeds,
            probe,
        )
        self.assertFalse(outcome["resolved"])
        self.assertIn("second source", outcome["reason"])

    def test_a_structured_non_session_fault_overrides_the_old_regex(self):
        url = "http://a.test/live.m3u8"
        feeds = [scraper.Channel(name="Big Ten Network", url=url, source="pub")]
        probe = lambda channel: {"status": "working", "reason": "hls, 2 s"}
        outcome = report_intake.evaluate(
            {
                "channel": "Big Ten Network",
                "url": url,
                "error": "The stream stopped after ten minutes of watching",
                "faultKind": "permanent",
            },
            feeds,
            probe,
        )
        self.assertTrue(outcome["resolved"])

    def test_a_stall_count_is_session_evidence_without_a_fault_kind(self):
        url = "http://a.test/live.m3u8"
        feeds = [scraper.Channel(name="Big Ten Network", url=url, source="pub")]
        probe = lambda channel: {"status": "working", "reason": "hls, 2 s"}
        outcome = report_intake.evaluate(
            {
                "channel": "Big Ten Network",
                "url": url,
                "error": "network error",
                "faultKind": "unknown",
                "stallCount": 1,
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
