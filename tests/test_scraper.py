"""Offline end-to-end checks for the existing scraper; no public streams required."""
import hashlib
import json
import sys
import tempfile
import threading
import unittest
import urllib.error
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import StringIO
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import epg_check  # noqa: E402
import scraper  # noqa: E402


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        base = f"http://127.0.0.1:{self.server.server_port}"
        if self.path == "/source.m3u":
            body = ("#EXTM3U\n#EXTINF:-1 group-title=\"News\",Test Live\n"
                    f"{base}/live.m3u8\n#EXTINF:-1 group-title=\"News\",Bad HTML\n"
                    f"{base}/bad\n").encode()
            ctype = "audio/x-mpegurl"
        elif self.path == "/root.json":
            body = json.dumps({"name": "Root", "groups": [{"name": "Digital TV", "url": f"{base}/group.json"}]}).encode()
            ctype = "application/json"
        elif self.path == "/group.json":
            body = json.dumps({"name": "Digital TV", "stations": [
                {"name": "Duplicate", "url": f"{base}/live.m3u8"},
                {"name": "Other Live", "url": f"{base}/other.m3u8", "referer": "https://example.org/"},
                {"name": "Web page", "url": f"{base}/bad", "embed": "true"},
            ]}).encode()
            ctype = "application/json"
        elif self.path in ("/live.m3u8", "/other.m3u8"):
            body, ctype = b"#EXTM3U\n#EXTINF:5,Segment\nsegment.ts\n", "application/vnd.apple.mpegurl"
        else:
            body, ctype = b"<html>Not a stream</html>", "text/html"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class WriteM3uTest(unittest.TestCase):
    """The header every playlist is published with."""

    def test_merged_guide_is_advertised_first(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "p.m3u"
            scraper.write_m3u(path, [], ["https://upstream/guide.xml.gz"], "title")
            self.assertEqual(
                path.read_text(encoding="utf-8").splitlines()[0],
                f'#EXTM3U x-tvg-url="{scraper.SELF_EPG_URL},https://upstream/guide.xml.gz"')
            # The source caches mirror an upstream file, so they leave it out.
            scraper.write_m3u(path, [], ["https://upstream/guide.xml.gz"], "title",
                              advertise_self=False)
            self.assertEqual(path.read_text(encoding="utf-8").splitlines()[0],
                             '#EXTM3U x-tvg-url="https://upstream/guide.xml.gz"')

    def test_published_playlist_assigns_stable_ids_only_when_requested(self):
        channel = scraper.Channel(
            name="Tést Channel", url="https://example.org/live.m3u8", source="fixture",
            attrs={"tvg-country": "us", "group-title": "News"},
        )
        with tempfile.TemporaryDirectory() as tmp:
            published = Path(tmp) / "published.m3u"
            scraper.write_m3u(published, [channel], [], "published",
                              advertise_self=False, synthesize_missing_ids=True)
            self.assertEqual(channel.attrs["tvg-id"],
                             "premiumtv.usa.test_channel")
            self.assertIn('tvg-id="premiumtv.usa.test_channel"',
                          published.read_text(encoding="utf-8"))

            source_copy = scraper.Channel(
                name="No ID", url="https://example.org/no-id.m3u8", source="fixture",
            )
            cache = Path(tmp) / "cache.m3u"
            scraper.write_m3u(cache, [source_copy], [], "source cache",
                              advertise_self=False)
            self.assertNotIn("tvg-id", source_copy.attrs)
            self.assertIn("#EXTINF:-1,No ID", cache.read_text(encoding="utf-8"))


class SourceFetchRetryTest(unittest.TestCase):
    class Response:
        def __init__(self, body=b"#EXTM3U\n"):
            self.body = body

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def read(self):
            return self.body

    def test_transient_source_error_honours_retry_after_then_recovers(self):
        error = urllib.error.HTTPError(
            "https://example.test/list.m3u", 503, "unavailable", {"Retry-After": "0"}, None,
        )
        with patch.object(scraper.urllib.request, "urlopen",
                          side_effect=[error, self.Response()]) as request, \
             patch.object(scraper.time, "sleep") as sleep:
            text = scraper.http_get("https://example.test/list.m3u", retries=2)
        self.assertEqual(text, "#EXTM3U\n")
        self.assertEqual(request.call_count, 2)
        sleep.assert_called_once_with(0.0)

    def test_permanent_source_error_is_not_retried(self):
        error = urllib.error.HTTPError(
            "https://example.test/missing.m3u", 404, "missing", {}, None,
        )
        with patch.object(scraper.urllib.request, "urlopen", side_effect=error) as request, \
             patch.object(scraper.time, "sleep") as sleep:
            with self.assertRaisesRegex(RuntimeError, "HTTP (?:Error )?404"):
                scraper.http_get("https://example.test/missing.m3u", retries=3)
        self.assertEqual(request.call_count, 1)
        sleep.assert_not_called()

    def test_transient_source_error_backs_off_with_jitter_and_logs_the_source(self):
        # No Retry-After header: the delay comes from the exponential fallback,
        # which is jittered so scheduled runs do not retry in lockstep.
        error = urllib.error.HTTPError(
            "https://example.test/list.m3u", 503, "unavailable", {}, None,
        )
        with patch.object(scraper.urllib.request, "urlopen",
                          side_effect=[error, error, self.Response()]) as request, \
             patch.object(scraper.time, "sleep") as sleep, \
             redirect_stdout(StringIO()) as out:
            text = scraper.http_get("https://example.test/list.m3u", retries=2,
                                    label="fixture source")
        self.assertEqual(text, "#EXTM3U\n")
        self.assertEqual(request.call_count, 3)
        delays = [call.args[0] for call in sleep.call_args_list]
        self.assertEqual(len(delays), 2)
        # Equal jitter: every delay is between half and all of 2**attempt.
        self.assertGreaterEqual(delays[0], 0.5)
        self.assertLessEqual(delays[0], 1.0)
        self.assertGreaterEqual(delays[1], 1.0)
        self.assertLessEqual(delays[1], 2.0)
        log_lines = out.getvalue()
        self.assertIn(
            "[retry] fixture source (https://example.test/list.m3u): "
            "attempt 1/3 failed (HTTP Error 503: unavailable); retrying in ",
            log_lines,
        )
        self.assertIn("attempt 2/3 failed", log_lines)

    def test_network_errors_back_off_with_jitter_too(self):
        with patch.object(scraper.urllib.request, "urlopen",
                          side_effect=[urllib.error.URLError("dns down"),
                                       self.Response()]) as request, \
             patch.object(scraper.time, "sleep") as sleep, \
             redirect_stdout(StringIO()):
            text = scraper.http_get("https://example.test/list.m3u", retries=2)
        self.assertEqual(text, "#EXTM3U\n")
        self.assertEqual(request.call_count, 2)
        delay = sleep.call_args_list[0][0][0]
        self.assertGreaterEqual(delay, 0.5)
        self.assertLessEqual(delay, 1.0)

    def test_a_source_that_fails_every_retry_gives_up_and_raises(self):
        error = urllib.error.HTTPError(
            "https://example.test/list.m3u", 503, "unavailable", {"Retry-After": "0"}, None,
        )
        with patch.object(scraper.urllib.request, "urlopen", side_effect=error) as request, \
             patch.object(scraper.time, "sleep") as sleep, \
             redirect_stdout(StringIO()) as out:
            with self.assertRaisesRegex(RuntimeError, "HTTP (?:Error )?503"):
                scraper.http_get("https://example.test/list.m3u", retries=2, label="doomed")
        # Three attempts (initial + two retries), each retry logged, then a
        # RuntimeError the caller (mirror/cache fallback) can act on.
        self.assertEqual(request.call_count, 3)
        self.assertEqual(sleep.call_count, 2)
        log_lines = out.getvalue()
        self.assertIn("[retry] doomed (https://example.test/list.m3u): attempt 1/3 failed",
                      log_lines)
        self.assertIn("attempt 2/3 failed", log_lines)


class HostRateLimitTest(unittest.TestCase):
    """jmp2.uk answers HTTP 429 with Retry-After: 10 after about five requests."""

    class Response:
        headers = {"Content-Type": "application/vnd.apple.mpegurl"}

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def read(self, limit=-1):
            return b"#EXTM3U\n#EXTINF:4,\nseg.ts\n"[:limit]

    def make_limiter(self, run_budgets=None):
        clock = [0.0]
        slept = []

        def sleeper(delay):
            slept.append(delay)
            clock[0] += delay

        limiter = scraper.HostLimiter(8, clock=lambda: clock[0], sleeper=sleeper,
                                      run_budgets=run_budgets)
        return limiter, clock, slept

    def test_jmp2_probes_are_paced_to_five_requests_per_ten_seconds(self):
        limiter, _clock, slept = self.make_limiter()
        limiter.wait_for_slot("https://jmp2.uk/plu-0.m3u8")
        for index in range(1, 5):
            limiter.wait_for_slot(f"https://jmp2.uk/plu-{index}.m3u8")
        self.assertEqual(slept, [2.0, 2.0, 2.0, 2.0])
        # The sixth probe waits for its own slot; jmp2.uk is no longer handed
        # the 32-connection high-capacity burst.
        limiter.wait_for_slot("https://jmp2.uk/plu-5.m3u8")
        self.assertEqual(slept, [2.0, 2.0, 2.0, 2.0, 2.0])
        self.assertEqual(limiter._limit_for_key(limiter._host_key("https://jmp2.uk/plu-0.m3u8")), 1)
        self.assertEqual(limiter._limit_for_key(limiter._host_key("https://pluto.tv/x")), 32)

    def test_jmp2_429_honours_retry_after_and_retries(self):
        limiter, clock, slept = self.make_limiter()
        error = urllib.error.HTTPError(
            "https://jmp2.uk/plu-1.m3u8", 429, "Too Many Requests",
            {"Retry-After": "10"}, None,
        )
        retry_sleeps = []

        def fake_sleep(delay):
            retry_sleeps.append(delay)
            clock[0] += delay

        channel = scraper.Channel("JMP2", "https://jmp2.uk/plu-1.m3u8", "unit")
        with patch.object(scraper.urllib.request, "urlopen",
                          side_effect=[error, self.Response()]) as request, \
             patch.object(scraper.time, "sleep", side_effect=fake_sleep):
            result = scraper.check_channel(channel, timeout=2, retries=1,
                                           host_limiter=limiter)
        self.assertEqual(result.status, "alive", result.reason)
        self.assertEqual(request.call_count, 2)
        self.assertEqual(retry_sleeps, [10.0])
        # The Retry-After cooldown also holds back other jmp2.uk probes.
        limiter.record_rate_limit("https://jmp2.uk/plu-2.m3u8", 10.0)
        limiter.wait_for_slot("https://jmp2.uk/plu-2.m3u8")
        self.assertEqual(slept, [10.0])

    def test_jmp2_probe_budget_defers_remaining_links_without_waiting(self):
        limiter, clock, slept = self.make_limiter(run_budgets={"jmp2.uk": (2, 1200.0)})
        self.assertTrue(limiter.wait_for_slot("https://jmp2.uk/plu-0.m3u8"))
        self.assertTrue(limiter.wait_for_slot("https://jmp2.uk/plu-1.m3u8"))
        self.assertEqual(slept, [2.0])
        before = list(slept)
        self.assertFalse(limiter.wait_for_slot("https://jmp2.uk/plu-2.m3u8"))
        self.assertEqual(slept, before)
        reason = limiter.deferred_reason("https://jmp2.uk/plu-2.m3u8")
        self.assertIn("HTTP 429", reason)
        self.assertIn("jmp2.uk", reason)
        self.assertIn("budget", reason)
        self.assertEqual(limiter.deferred_summary(), [("jmp2.uk", 1)])
        # Only the budgeted host defers; other hosts keep their normal slots.
        self.assertTrue(limiter.wait_for_slot("https://pluto.tv/x"))

    def test_jmp2_time_budget_defers_after_its_deadline(self):
        limiter, clock, _slept = self.make_limiter(run_budgets={"jmp2.uk": (None, 5.0)})
        self.assertTrue(limiter.wait_for_slot("https://jmp2.uk/plu-0.m3u8"))
        clock[0] = 5.0
        self.assertFalse(limiter.wait_for_slot("https://jmp2.uk/plu-1.m3u8"))
        self.assertEqual(limiter.deferred_summary(), [("jmp2.uk", 1)])

    def test_check_channel_defers_a_jmp2_probe_as_unverified(self):
        limiter, _clock, _slept = self.make_limiter(
            run_budgets={"jmp2.uk": (1, 1200.0)})
        first = scraper.Channel("JMP2 One", "https://jmp2.uk/plu-1.m3u8", "unit")
        second = scraper.Channel("JMP2 Two", "https://jmp2.uk/plu-2.m3u8", "unit")
        with patch.object(scraper.urllib.request, "urlopen",
                          return_value=self.Response()) as request:
            one = scraper.check_channel(first, timeout=2, retries=0,
                                        host_limiter=limiter)
            two = scraper.check_channel(second, timeout=2, retries=0,
                                        host_limiter=limiter)
        self.assertEqual(one.status, "alive", one.reason)
        self.assertEqual(request.call_count, 1)
        self.assertEqual(two.status, "unverified")
        self.assertIn("HTTP 429", two.reason)
        self.assertIn("budget", two.reason)

    def test_budgeted_channels_rotate_past_the_cursor_and_keep_other_slots(self):
        channels = [
            scraper.Channel("Pluto", "https://pluto.tv/a", "unit"),
            scraper.Channel("Jmp2 B", "https://jmp2.uk/plu-b.m3u8", "unit"),
            scraper.Channel("Jmp2 C", "https://jmp2.uk/plu-c.m3u8", "unit"),
            scraper.Channel("Jmp2 A", "https://jmp2.uk/plu-a.m3u8", "unit"),
        ]
        rotated = scraper.rotate_budgeted_channels(
            channels, {"jmp2.uk": "https://jmp2.uk/plu-b.m3u8"})
        self.assertEqual(rotated[0].url, "https://pluto.tv/a")
        self.assertEqual([ch.url for ch in rotated[1:]], [
            "https://jmp2.uk/plu-c.m3u8",
            "https://jmp2.uk/plu-a.m3u8",
            "https://jmp2.uk/plu-b.m3u8",
        ])

    def test_budget_cursor_advances_to_the_last_jmp2_url_given_a_slot(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / scraper.BUDGET_CURSOR_FILENAME
            channels = [
                scraper.Channel("One", "https://jmp2.uk/plu-1.m3u8", "unit"),
                scraper.Channel("Two", "https://jmp2.uk/plu-2.m3u8", "unit"),
                scraper.Channel("Three", "https://jmp2.uk/plu-3.m3u8", "unit"),
                scraper.Channel("Pluto", "https://pluto.tv/a", "unit"),
            ]
            limiter, _clock, _slept = self.make_limiter(
                run_budgets={"jmp2.uk": (2, 1200.0)})
            self.assertTrue(limiter.wait_for_slot(channels[0].url))
            self.assertTrue(limiter.wait_for_slot(channels[1].url))
            self.assertFalse(limiter.wait_for_slot(channels[2].url))
            scraper.update_budget_cursors(path, channels, {}, limiter)
            self.assertEqual(scraper.load_budget_cursors(path),
                             {"jmp2.uk": "https://jmp2.uk/plu-2.m3u8"})


class ScraperIntegrationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def test_checked_playlist_and_failed_refresh_preserves_it(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = f"http://127.0.0.1:{self.server.server_port}"
            cfg = root / "sources.json"
            cfg.write_text(json.dumps({"sources": [
                {"name": "m3u", "type": "m3u", "url": base + "/source.m3u"},
                {"name": "w3u", "type": "w3u", "url": base + "/root.json",
                 "include_groups": ["Digital TV"], "max_depth": 2},
            ]}), encoding="utf-8")
            out = root / "playlists"
            args = ["scraper.py", "--sources", str(cfg), "--out", str(out),
                    "--workers", "2", "--timeout", "2"]
            with patch.object(sys, "argv", args), redirect_stdout(StringIO()):
                self.assertEqual(scraper.main(), 0)
            verified = (out / "PremiumTV.m3u").read_text(encoding="utf-8")
            all_links = (out / "PremiumTV_all.m3u").read_text(encoding="utf-8")
            report = json.loads((out / "report.json").read_text(encoding="utf-8"))
            # No upstream guide in these fixtures, so the header advertises only
            # this repository's own merged guide - every playlist always does.
            self.assertEqual(verified.splitlines()[0],
                             f'#EXTM3U x-tvg-url="{scraper.SELF_EPG_URL}"')
            self.assertEqual((out / "sources" / "m3u.m3u").read_text(
                encoding="utf-8").splitlines()[0], "#EXTM3U")
            self.assertEqual(verified.count("#EXTINF"), 2)
            self.assertEqual(all_links.count("#EXTINF"), 3)
            self.assertIn("#EXTVLCOPT:http-referrer=https://example.org/", verified)
            self.assertEqual(report["total_unique"], 3)
            self.assertEqual(report["working"], 2)
            self.assertTrue((out / "sources" / "m3u.m3u").exists())
            self.assertTrue((out / "sources" / "w3u.m3u").exists())

            # An upstream outage uses the local caches. A check that can only
            # mark the old links unverified (the mock's signature mismatch
            # makes every probe a checker error) retains them within grace
            # instead of wiping their channels from the player playlist.
            def dead(ch, *args):
                ch.status, ch.reason = "dead", "simulated outage"
                return ch

            with patch.object(sys, "argv", args), \
                 patch.object(scraper, "fetch_source_text", side_effect=RuntimeError("offline")), \
                 patch.object(scraper, "check_channel", side_effect=RuntimeError("probe failed")), \
                 redirect_stdout(StringIO()):
                self.assertEqual(scraper.main(), 0)
            retained = (out / "PremiumTV.m3u").read_text(encoding="utf-8")
            self.assertEqual(retained.count("#EXTINF"), 2)
            report = json.loads((out / "report.json").read_text(encoding="utf-8"))
            self.assertEqual(report["retained"], 2)

            # A check that confirms every link dead still aborts the publish:
            # the last good player playlist is left byte-for-byte untouched.
            with patch.object(sys, "argv", args), \
                 patch.object(scraper, "fetch_source_text", side_effect=RuntimeError("offline")), \
                 patch.object(scraper, "check_channel", side_effect=dead), \
                 redirect_stdout(StringIO()):
                self.assertEqual(scraper.main(), 1)
            self.assertEqual((out / "PremiumTV.m3u").read_text(encoding="utf-8"), retained)

    def test_scrape_publishes_when_the_jmp2_budget_defers_remaining_links(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = f"http://127.0.0.1:{self.server.server_port}"
            source = root / "source.m3u"
            source.write_text(
                "#EXTM3U\n"
                "#EXTINF:-1 group-title=\"News\",Jmp2 Deferred\n"
                "https://jmp2.uk/plu-budget-test.m3u8\n"
                "#EXTINF:-1 group-title=\"News\",Local Live\n"
                f"{base}/live.m3u8\n",
                encoding="utf-8",
            )
            cfg = root / "sources.json"
            cfg.write_text(json.dumps({"sources": [
                {"name": "m3u", "type": "m3u", "local_path": str(source),
                 "url": "https://example.test/source.m3u"},
            ]}), encoding="utf-8")
            out = root / "playlists"
            args = ["scraper.py", "--sources", str(cfg), "--out", str(out),
                    "--workers", "2", "--timeout", "2"]
            with patch.object(sys, "argv", args), \
                 patch.object(scraper, "HOST_RUN_BUDGETS", {"jmp2.uk": (0, 0.0)}), \
                 redirect_stdout(StringIO()) as captured:
                self.assertEqual(scraper.main(), 0)
            published = (out / "PremiumTV.m3u").read_text(encoding="utf-8")
            report = json.loads((out / "report.json").read_text(encoding="utf-8"))
            self.assertIn("Local Live", published)
            self.assertNotIn("jmp2.uk", published)
            self.assertTrue(report["final_playlist_written"])
            self.assertEqual(report["working"], 1)
            self.assertIn("deferred by the per-run budget", captured.getvalue())
            deferred = [row for row in report["unverified"] if "jmp2.uk" in row["url"]]
            self.assertEqual(len(deferred), 1)
            self.assertIn("per-run probe budget reached", deferred[0]["reason"])

    def test_a_degraded_source_is_named_in_a_warning_and_the_run_publishes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            good = root / "good.m3u"
            good.write_text(
                "#EXTM3U\n#EXTINF:-1 group-title=\"News\",Good Live\n"
                "https://example.test/live.m3u8\n", encoding="utf-8")
            cfg = root / "sources.json"
            cfg.write_text(json.dumps({"sources": [
                {"name": "good", "type": "m3u", "local_path": str(good),
                 "url": "https://example.test/good.m3u"},
                {"name": "broken-feed", "type": "m3u",
                 "url": "https://example.test/broken.m3u"},
            ]}), encoding="utf-8")
            out = root / "playlists"
            real_fetch = scraper.fetch_source_text

            def fake_fetch(src):
                if src.get("name") == "broken-feed":
                    raise RuntimeError("simulated upstream outage")
                return real_fetch(src)

            def alive(channel, *args):
                channel.status = "alive"
                return channel

            args = ["scraper.py", "--sources", str(cfg), "--out", str(out),
                    "--workers", "1", "--timeout", "2"]
            with patch.object(sys, "argv", args), \
                 patch.object(scraper, "fetch_source_text", side_effect=fake_fetch), \
                 patch.object(scraper, "check_channel", side_effect=alive), \
                 redirect_stdout(StringIO()) as captured:
                self.assertEqual(scraper.main(), 0)
            # The failing feed is named in an Actions annotation while the run
            # keeps going: one source down degrades the output, it does not
            # kill the job.
            self.assertIn(
                "::warning title=Source degraded::broken-feed: "
                "simulated upstream outage - contributed no channels this run",
                captured.getvalue(),
            )
            self.assertIn("Good Live",
                          (out / "PremiumTV.m3u").read_text(encoding="utf-8"))
            report = json.loads((out / "report.json").read_text(encoding="utf-8"))
            self.assertEqual(report["sources"]["broken-feed"]["status"], "failed")
            self.assertEqual(report["sources"]["good"]["status"], "ok")

    def test_every_source_failing_exits_nonzero_and_leaves_playlists_untouched(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            cfg = root / "sources.json"
            cfg.write_text(json.dumps({"sources": [
                {"name": "one", "type": "m3u", "url": "https://example.test/one.m3u"},
                {"name": "two", "type": "m3u", "url": "https://example.test/two.m3u"},
            ]}), encoding="utf-8")
            out = root / "playlists"
            args = ["scraper.py", "--sources", str(cfg), "--out", str(out), "--workers", "1"]
            with patch.object(sys, "argv", args), \
                 patch.object(scraper, "fetch_source_text",
                              side_effect=RuntimeError("simulated total outage")), \
                 redirect_stdout(StringIO()) as captured:
                self.assertEqual(scraper.main(), 1)
            # Reliability work must not turn real breakage into silent success:
            # no playlist is written, the report says failed, and the log says why.
            self.assertFalse((out / "PremiumTV.m3u").exists())
            report = json.loads((out / "report.json").read_text(encoding="utf-8"))
            self.assertEqual(report["status"], "failed")
            self.assertEqual(report["sources"]["one"]["status"], "failed")
            self.assertEqual(report["sources"]["two"]["status"], "failed")
            self.assertIn("No channels found from any configured playlist source",
                          captured.getvalue())

    def test_a_source_returning_no_channels_also_fails_the_run_loudly(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            cfg = root / "sources.json"
            cfg.write_text(json.dumps({"sources": [
                {"name": "empty", "type": "m3u", "url": "https://example.test/empty.m3u"},
            ]}), encoding="utf-8")
            out = root / "playlists"
            args = ["scraper.py", "--sources", str(cfg), "--out", str(out), "--workers", "1"]
            with patch.object(sys, "argv", args), \
                 patch.object(scraper, "fetch_source_text", return_value="#EXTM3U\n"), \
                 redirect_stdout(StringIO()) as captured:
                self.assertEqual(scraper.main(), 1)
            self.assertFalse((out / "PremiumTV.m3u").exists())
            report = json.loads((out / "report.json").read_text(encoding="utf-8"))
            self.assertEqual(report["status"], "failed")
            self.assertEqual(report["sources"]["empty"]["status"], "failed")
            self.assertIn("No channels found from any configured playlist source",
                          captured.getvalue())

    def test_scrape_writes_only_reachable_event_hashes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            urls = ["https://one.example/live?token=secret", "https://two.example/live",
                    "https://three.example/live"]
            source = root / "events.m3u"
            source.write_text("#EXTM3U\n" + "".join(
                f'#EXTINF:-1 tvg-id="Soccer.Dummy.us",[Soccer] Alpha vs Beta\n{url}\n'
                for url in urls), encoding="utf-8")
            cfg = root / "sources.json"
            cfg.write_text(json.dumps({"sources": [{"name": "events", "type": "m3u",
                                                    "local_path": str(source), "url": "https://example.test/events.m3u"}]}), encoding="utf-8")
            out = root / "playlists"
            def check(channel, *args):
                channel.status = ("alive" if channel.url == urls[0] else
                                  "unverified" if channel.url == urls[1] else "dead")
                return channel
            args = ["scraper.py", "--sources", str(cfg), "--out", str(out), "--workers", "1"]
            def gate(channels, **kwargs):
                # This test exercises the event-hash evidence, not the gate's
                # network probe; leave its already-checked channels untouched.
                return channels, {"entries": 0}
            with patch.object(sys, "argv", args), patch.object(scraper, "check_channel", side_effect=check), \
                 patch.object(scraper.live_event_gate, "gate_channels", side_effect=gate), \
                 redirect_stdout(StringIO()):
                self.assertEqual(scraper.main(), 0)
            report = json.loads((out / "report.json").read_text(encoding="utf-8"))
            self.assertEqual(report["reachable_event_url_sha256"], [hashlib.sha256(urls[0].encode()).hexdigest()])
            self.assertNotIn("secret", json.dumps(report))

    def test_country_separation_ae_playlist_and_txt_logs(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = f"http://127.0.0.1:{self.server.server_port}"
            local_m3u = root / "test_channels.m3u"
            local_m3u.write_text(
                "#EXTM3U\n"
                "#EXTINF:-1 tvg-id=\"AE.us@East\" tvg-country=\"US\" group-title=\"A&E Networks\",A&E HD (East)\n"
                f"{base}/live.m3u8\n"
                "#EXTINF:-1 tvg-id=\"CCTV1.cn\" tvg-country=\"CN\" group-title=\"China\",CCTV-1 HD\n"
                f"{base}/other.m3u8\n"
                "#EXTINF:-1 tvg-id=\"NashuaETV.us\" tvg-country=\"US\" group-title=\"Public\",Nashua ETV\n"
                f"{base}/bad\n",
                encoding="utf-8",
            )
            cfg = root / "sources.json"
            cfg.write_text(json.dumps({"sources": [
                {"name": "ae-and-intl", "type": "m3u", "url": base + "/source.m3u",
                 "local_path": str(local_m3u)},
            ]}), encoding="utf-8")
            out = root / "playlists"
            epg_dir = root / "EPG"
            epg_dir.mkdir()
            for country in ("USA", "China"):
                (epg_dir / f"{country}.xml").write_text(
                    '<?xml version="1.0" encoding="UTF-8"?><tv/>', encoding="utf-8")
            args = ["scraper.py", "--sources", str(cfg), "--out", str(out),
                    "--workers", "2", "--timeout", "2", "--label", "manual rescrape check"]
            with patch.object(sys, "argv", args), patch.object(scraper, "EPG_DIR", epg_dir), \
                    redirect_stdout(StringIO()):
                self.assertEqual(scraper.main(), 0)

            self.assertTrue((out / "countries" / "USA.m3u").exists())
            self.assertTrue((out / "countries" / "China.m3u").exists())
            self.assertTrue((out / "countries" / "README.md").exists())
            self.assertIn("A&E HD (East)", (out / "countries" / "USA.m3u").read_text(encoding="utf-8"))
            self.assertIn("CCTV-1 HD", (out / "countries" / "China.m3u").read_text(encoding="utf-8"))
            self.assertEqual(
                epg_check.extract_guides(out / "countries" / "USA.m3u"),
                [scraper.country_epg_url("USA")],
            )
            self.assertEqual(
                epg_check.extract_guides(out / "countries" / "China.m3u"),
                [scraper.country_epg_url("China")],
            )
            index = (out / "countries" / "README.md").read_text(encoding="utf-8")
            self.assertIn("USA.xml", index)
            self.assertIn("Raw EPG URL", index)

            self.assertTrue((out / "AE_Channels.m3u").exists())
            ae_text = (out / "AE_Channels.m3u").read_text(encoding="utf-8")
            self.assertIn("A&E HD (East)", ae_text)
            self.assertNotIn("Nashua ETV", ae_text)

            for log_name in ("scrape-log.txt", "log-edits.txt", "errors.txt", "run-history.txt"):
                log_path = out / "logs" / log_name
                self.assertTrue(log_path.exists(), f"Missing {log_name}")
                self.assertTrue(log_path.read_text(encoding="utf-8").strip())

            self.assertIn("LOG EDITS:", (out / "logs" / "log-edits.txt").read_text(encoding="utf-8"))
            self.assertIn("Nashua ETV", (out / "logs" / "errors.txt").read_text(encoding="utf-8"))

    def test_attribute_values_are_stripped_and_plus_urls_repaired(self):
        # A padded tvg-id is a literal id a player cannot match against the guide
        # (the Tastemade Travel entry arrives as "USBD700017WC "), so parsing and
        # publishing both trim it.
        channels, _ = scraper.parse_m3u(
            '#EXTM3U\n#EXTINF:-1 tvg-id="USBD700017WC " tvg-name=" Tastemade Travel " '
            'group-title="Lifestyle",Tastemade Travel\n'
            'https://example.com/tastemade.m3u8\n', "m3u")
        self.assertEqual(channels[0].attrs["tvg-id"], "USBD700017WC")
        self.assertEqual(channels[0].attrs["tvg-name"], "Tastemade Travel")
        self.assertIn('tvg-id="USBD700017WC"', channels[0].to_m3u())
        self.assertNotIn('USBD700017WC "', channels[0].to_m3u())
        # A leading '+' is not a scheme: the repaired URL has to play.
        self.assertEqual(scraper.fix_url("+https://host.example/live.m3u8"),
                         "https://host.example/live.m3u8")
        self.assertEqual(scraper.fix_url("++https://host.example/live.m3u8"),
                         "https://host.example/live.m3u8")
        self.assertEqual(scraper.fix_url(" https://host.example/live.m3u8 "),
                         "https://host.example/live.m3u8")

    def test_iri_percent_encoding_and_w3u_trailing_comma(self):
        encoded = scraper.fix_url("https://stream.example.com/live/มายาHD/index.m3u8")
        self.assertTrue(encoded.isascii())
        self.assertIn("%E0%B8%A1", encoded)
        bad_ch = scraper.Channel(name="Space URL", url="https://a.example/1.m3u8 https://b.example/2.m3u8", source="xtemus")
        scraper.check_channel(bad_ch, timeout=1.0, retries=0)
        self.assertEqual(bad_ch.status, "dead")
        self.assertEqual(bad_ch.reason, "invalid URL")
        data = scraper._loads_w3u_json('{"name": "Youtube Music", "stations": [{"name": "A", "url": "https://x.test/a.m3u8"},]}')
        self.assertEqual(data["name"], "Youtube Music")

    def test_group_filter_keeps_only_the_declared_half_of_a_mixed_source(self):
        # M3UPT ships television, radio, beach cameras and podcast episodes in
        # one file. Without a filter the whole thing would land in a TV playlist,
        # so a source can declare which upstream groups it contributes.
        channels, _ = scraper.parse_m3u(
            '#EXTM3U\n'
            '#EXTINF:-1 group-title="TV" tvg-id="RTP1.pt",RTP 1\nhttps://live.example/rtp1.m3u8\n'
            '#EXTINF:-1 group-title="TV" tvg-id="SIC.pt",SIC\nhttps://live.example/sic.m3u8\n'
            '#EXTINF:-1 radio="true" group-title="Rádios" tvg-id="Antena1.pt",Antena 1\nhttps://radio.example/a1.mp3\n'
            '#EXTINF:-1 group-title="Beachcam",Afife\nhttps://cam.example/afife.m3u8\n'
            '#EXTINF:-1 group-title="DRM test",DRM test 1\nhttps://drm.example/test.mpd\n'
            '#EXTINF:-1,No group at all\nhttps://plain.example/one.m3u8\n', "m3upt")
        kept, removed, dropped = scraper.filter_source_groups(
            channels, {"name": "m3upt", "include_groups": ["TV"]})
        self.assertEqual([ch.name for ch in kept], ["RTP 1", "SIC"])
        self.assertEqual(removed, 4)
        self.assertIn("Rádios (1)", dropped)
        self.assertIn("DRM test (1)", dropped)
        self.assertIn("(no group) (1)", dropped)
        # Exclude is a substring match, like the W3U block: "Rádios" also drops
        # a group called "Rádios e Podcasts" without listing both.
        undecided, _ = scraper.parse_m3u(
            '#EXTM3U\n'
            '#EXTINF:-1 group-title="Rádios e Podcasts",Station\nhttps://radio.example/x.mp3\n'
            '#EXTINF:-1 group-title="TV",RTP 1\nhttps://live.example/rtp1.m3u8\n', "x")
        kept, removed, _ = scraper.filter_source_groups(
            undecided, {"name": "x", "exclude_groups": ["Rádios"]})
        self.assertEqual([ch.name for ch in kept], ["RTP 1"])
        self.assertEqual(removed, 1)
        # A source with no filter configured keeps every entry untouched.
        kept, removed, dropped = scraper.filter_source_groups(channels, {"name": "y"})
        self.assertEqual((len(kept), removed, dropped), (len(channels), 0, []))

    def test_group_filter_is_reported_where_the_source_table_is_read(self):
        # "found 159" next to a 944-entry file must not look like a source that
        # shrank on its own, so the status report names the filter and the groups.
        report = {
            "status": "ok", "label": "test run", "published": 1, "total_unique": 1,
            "total_input_entries": 1103, "working": 1, "dead_count": 0,
            "unverified_count": 0, "retained": 0, "countries": {}, "ae_channels": {},
            "checked": True, "changes": {"baseline": "previous", "added_count": 0, "removed_count": 0},
            "updated_local": "2026-11-25 10:00 EST", "updated_utc": "2026-11-25T15:00:00Z",
            "run_type": "manual", "run_id": "test-run",
            "final_playlist_written": True, "all_playlist_written": True, "duration_seconds": 1,
            "reference_checks": {}, "issues": [], "diagnostics": [], "countries_count": 0,
            "sources": {
                "m3upt": {"status": "ok", "found": 159, "unique": 159, "overlap": 0,
                          "alive": 100, "dead": 10, "unverified": 49,
                          "group_filter_removed": 944,
                          "group_filter_groups": ["Beachcam (194)", "Rádios (85)"]},
                "iptv-org": {"status": "ok", "found": 10, "unique": 10, "overlap": 0,
                             "alive": 9, "dead": 1, "unverified": 0},
            },
        }
        text = scraper.make_status_markdown(report)
        self.assertIn("**Group filters**", text)
        self.assertIn("`m3upt` kept 159 of 1103 entries", text)
        self.assertIn("Beachcam (194)", text)
        # A run with no filtered source says nothing about filters at all.
        report["sources"]["m3upt"].pop("group_filter_removed")
        self.assertNotIn("**Group filters**", scraper.make_status_markdown(report))

    def test_unbuilt_country_guide_header_stays_under_the_published_maximum(self):
        # Every source's own header contributes guides (free-tv alone advertises
        # 101). A country whose XMLTV has not been built yet falls back to the
        # merged guide plus source fallbacks, and that fallback used to carry
        # all of them - Mauritania advertised 109 guides, Macau 112, and the
        # strict verification failed the whole scrape for it.
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as empty_epg:
            out = Path(tmp)
            channel = scraper.Channel("Alpha", "https://stream.example/alpha.m3u8", "test",
                                      attrs={"tvg-country": "Nowhere"})
            epg = [f"https://guide.example/{index}.xml" for index in range(120)]
            # An empty EPG directory stands in for a country whose guide has not
            # been built yet, which is the branch that advertises fallbacks.
            with patch.object(scraper, "EPG_DIR", Path(empty_epg)):
                scraper.write_country_playlists(out, [channel], epg, "now", "now", "test")
            header = (out / "countries" / "International.m3u").read_text(
                encoding="utf-8").splitlines()[0]
        guides = header.split('x-tvg-url="', 1)[1].rstrip('"').split(",")
        self.assertLessEqual(len(guides), 1 + scraper.MAX_HEADER_GUIDES)
        self.assertEqual(guides[0], scraper.SELF_EPG_URL)
        self.assertEqual(guides[1:], epg[:scraper.MAX_HEADER_GUIDES])

    def test_mixed_sources_declare_their_filter_and_mirrors(self):
        config = json.loads((Path(__file__).resolve().parents[1] / "sources.json").read_text())
        by_name = {source["name"]: source for source in config["sources"]}
        # M3UPT keeps its official groups; the dated replay-panel groups and
        # the DRM test cards are excluded (measured 2026-11-30).
        self.assertEqual(by_name["m3upt"]["exclude_groups"],
                         ["PCNELID", "Eixo do Mal", "IEGCQT", "DRM test"])
        self.assertNotIn("include_groups", by_name["m3upt"])
        for name in ("m3upt", "tdtchannels", "nexonic-iptv"):
            with self.subTest(name=name):
                source = by_name[name]
                self.assertTrue(source["enabled"])
                self.assertTrue(source["url"].startswith("https://"))
                self.assertTrue(source["note"].strip())
                # A single-address source is a single point of failure for the
                # channels it carries, so each one names a second address.
                self.assertTrue(source.get("mirrors"), name)


if __name__ == "__main__":
    unittest.main()


class RetentionTest(unittest.TestCase):
    """Unverified-but-previously-published links must not vanish in one run."""

    NOW = scraper.dt.datetime(2026, 10, 19, tzinfo=scraper.dt.timezone.utc)

    def channel(self, name, url, status, reason="TimeoutError"):
        ch = scraper.Channel(name, url, "test", attrs={"group-title": "Kids"})
        ch.status, ch.reason = status, reason
        return ch

    def test_unverified_published_link_is_retained_and_state_starts(self):
        nick = self.channel("Nicktoons", "http://x/nick.m3u8", "unverified")
        retained, state = scraper.plan_retention(
            [nick], {"http://x/nick.m3u8"}, {}, 7.0, now=self.NOW)
        self.assertEqual(retained, [nick])
        entry = state["links"]["http://x/nick.m3u8"]
        self.assertEqual(entry["hits"], 1)
        self.assertEqual(entry["name"], "Nicktoons")

    def test_unpublished_unverified_link_is_not_retained(self):
        new = self.channel("New", "http://x/new.m3u8", "unverified")
        retained, state = scraper.plan_retention([new], set(), {}, 7.0, now=self.NOW)
        self.assertEqual(retained, [])
        self.assertEqual(state["links"], {})

    def test_dead_link_is_never_retained(self):
        dead = self.channel("Gone", "http://x/gone.m3u8", "dead", "HTTP 404")
        retained, _ = scraper.plan_retention(
            [dead], {"http://x/gone.m3u8"}, {}, 7.0, now=self.NOW)
        self.assertEqual(retained, [])

    def test_grace_expiry_drops_the_link(self):
        old = (self.NOW - scraper.dt.timedelta(days=8)).isoformat()
        state = {"http://x/nick.m3u8": {"first_unverified_utc": old, "hits": 9}}
        nick = self.channel("Nicktoons", "http://x/nick.m3u8", "unverified")
        retained, new_state = scraper.plan_retention(
            [nick], {"http://x/nick.m3u8"}, state, 7.0, now=self.NOW)
        self.assertEqual(retained, [])
        self.assertNotIn("http://x/nick.m3u8", new_state["links"])

    def test_hits_accumulate_inside_the_grace_window(self):
        first = (self.NOW - scraper.dt.timedelta(days=2)).isoformat()
        state = {"http://x/nick.m3u8": {"first_unverified_utc": first, "hits": 3}}
        nick = self.channel("Nicktoons", "http://x/nick.m3u8", "unverified")
        retained, new_state = scraper.plan_retention(
            [nick], {"http://x/nick.m3u8"}, state, 7.0, now=self.NOW)
        self.assertEqual(retained, [nick])
        self.assertEqual(new_state["links"]["http://x/nick.m3u8"]["hits"], 4)
        self.assertEqual(
            new_state["links"]["http://x/nick.m3u8"]["first_unverified_utc"], first)

    def test_retention_disabled_by_zero_days(self):
        nick = self.channel("Nicktoons", "http://x/nick.m3u8", "unverified")
        retained, _ = scraper.plan_retention(
            [nick], {"http://x/nick.m3u8"}, {}, 0, now=self.NOW)
        self.assertEqual(retained, [])

    def test_retention_state_round_trips_and_prunes_alive_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "checks" / scraper.RETENTION_FILENAME
            nick = self.channel("Nicktoons", "http://x/nick.m3u8", "unverified")
            _, state = scraper.plan_retention(
                [nick], {"http://x/nick.m3u8"}, {}, 7.0, now=self.NOW)
            scraper.save_retention(path, state)
            self.assertEqual(scraper.load_retention(path), state["links"])
            nick.status = "alive"
            _, state2 = scraper.plan_retention(
                [nick], {"http://x/nick.m3u8"}, state["links"], 7.0, now=self.NOW)
            self.assertEqual(state2["links"], {})

    def test_previous_published_urls_reads_only_the_player_playlist(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "PremiumTV.m3u").write_text(
                "#EXTM3U\n#EXTINF:-1 group-title=\"Kids\",Nicktoons\n"
                "http://x/nick.m3u8\n", encoding="utf-8")
            (out / "PremiumTV_all.m3u").write_text(
                "#EXTM3U\n#EXTINF:-1 group-title=\"Kids\",Never Published\n"
                "http://x/never.m3u8\n", encoding="utf-8")
            self.assertEqual(scraper.previous_published_urls(out),
                             {"http://x/nick.m3u8"})

    def test_non_http_link_is_not_retained(self):
        rtmp = self.channel("Legacy", "rtmp://x/live", "unverified",
                            "not probed: unsupported scheme rtmp")
        retained, _ = scraper.plan_retention(
            [rtmp], {"rtmp://x/live"}, {}, 7.0, now=self.NOW)
        self.assertEqual(retained, [])


class SourceShrinkProtectionTest(unittest.TestCase):
    @staticmethod
    def playlist(count):
        return '#EXTM3U\n' + ''.join(
            f'#EXTINF:-1,Channel {i}\nhttps://example.test/{i}.m3u8\n'
            for i in range(count))

    def test_truncation_fallback_override_and_recovery(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            cfg = root / 'config.json'
            cfg.write_text(json.dumps({'sources': [
                {'name': 'fixture', 'url': 'https://example.test/source.m3u'}]}))
            out = root / 'out'
            args = ['scraper.py', '--sources', str(cfg), '--out', str(out), '--workers', '2']

            def alive(channel, *args):
                channel.status = 'alive'
                return channel

            def run(count, extra=(), checked=True):
                argv = args + list(extra) + ([] if checked else ['--no-check'])
                with patch.object(sys, 'argv', argv), \
                     patch.object(scraper, 'fetch_source_text', return_value=self.playlist(count)), \
                     patch.object(scraper, 'check_channel', side_effect=alive), \
                     patch.object(scraper, 'audit_reference_sources', return_value={}), \
                     redirect_stdout(StringIO()):
                    self.assertEqual(scraper.main(), 0)
                return json.loads((out / 'report.json').read_text())

            run(100)  # no baseline: accept
            cache = out / 'sources' / 'fixture.m3u'
            baseline = cache.read_text()
            report = run(10)
            stat = report['sources']['fixture']
            self.assertEqual(stat['status'], 'from_cache')
            self.assertEqual((stat['shrink_previous_entries'], stat['shrink_fetched_entries']), (100, 10))
            self.assertIn('suspicious source shrink', stat['error'])
            self.assertEqual(cache.read_text(), baseline)
            self.assertEqual(report['working'], 100)  # cached links were checked
            self.assertIn('suspicious source shrink', (out / 'STATUS.md').read_text())
            checked_playlist = (out / 'PremiumTV.m3u').read_text()
            report = run(10, checked=False)
            self.assertEqual(report['sources']['fixture']['status'], 'from_cache')
            self.assertEqual((out / 'PremiumTV.m3u').read_text(), checked_playlist)
            self.assertEqual(cache.read_text(), baseline)
            report = run(90)  # a normal change and recovery update the baseline
            self.assertEqual(report['sources']['fixture']['status'], 'ok')
            self.assertEqual(cache.read_text().count('#EXTINF'), 90)
            run(120)
            report = run(10, ['--accept-source-shrink', 'fixture'])
            self.assertEqual(report['sources']['fixture']['status'], 'ok')
            self.assertEqual(cache.read_text().count('#EXTINF'), 10)
            run(120)
            cfg.write_text(json.dumps({'sources': [{'name': 'fixture',
                'url': 'https://example.test/source.m3u', 'allow_large_shrink': True}]}))
            self.assertEqual(run(10)['sources']['fixture']['status'], 'ok')
            self.assertEqual(cache.read_text().count('#EXTINF'), 10)

    def test_threshold_boundaries_and_unrelated_override(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            cfg = root / 'config.json'
            cfg.write_text(json.dumps({'sources': [{'name': 'fixture', 'url': 'https://example.test/a'}]}))
            out = root / 'out'
            def run(count, extra=()):
                argv = ['scraper.py', '--sources', str(cfg), '--out', str(out), '--no-check', *extra]
                with patch.object(sys, 'argv', argv), \
                     patch.object(scraper, 'fetch_source_text', return_value=self.playlist(count)), \
                     patch.object(scraper, 'audit_reference_sources', return_value={}), redirect_stdout(StringIO()):
                    self.assertEqual(scraper.main(), 0)
                return json.loads((out / 'report.json').read_text())['sources']['fixture']
            run(99)
            self.assertEqual(run(1)['status'], 'ok')  # small sources are not guarded
            run(100)
            self.assertEqual(run(49, ['--accept-source-shrink', 'other'])['status'], 'from_cache')
            self.assertEqual(run(50)['status'], 'ok')  # exactly 50% is accepted
            run(100)
            self.assertEqual(run(1, ['--source-shrink-ratio', '0'])['status'], 'ok')
