"""Offline tests for scripts/retry_unverified.py."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import retry_unverified as retry  # noqa: E402

PLAYLIST = """#EXTM3U
#EXTINF:-1 tvg-id="Keep.us" group-title="News" tvg-country="US",Keep News
https://jmp2.uk/plu-keep.m3u8
#EXTINF:-1 group-title="News" tvg-country="US",Plex Keep
https://epg.provider.plex.tv/library/parts/keep/?X-Plex-Token=secret
"""

REPORT = {
    "run_id": "run-1",
    "label": "test run",
    "started_utc_iso": "2027-01-01T12:00:00Z",
    "unverified": [
        {"name": "Jmp Stvp", "url": "https://jmp2.uk/stvp-one", "source": "plex-live"},
        {"name": "Other Host", "url": "https://other.example/a.m3u8", "source": "iptv-org"},
        {"name": "Jmp Roku", "url": "https://jmp2.uk/rok-two", "source": "plex-live"},
        {"name": "Plex One", "url": "https://epg.provider.plex.tv/library/parts/one/?X-Plex-Token=secret",
         "source": "plex-live"},
        {"name": "Jmp Pluto", "url": "https://jmp2.uk/plu-three", "source": "plex-live"},
        {"name": "Quarantined", "url": "https://jmp2.uk/plu-dead", "source": "plex-live"},
        {"name": "Jmp Pluto", "url": "https://jmp2.uk/plu-three", "source": "plex-live"},
    ],
}


def fake_probe(statuses, calls=None):
    def run(channel, timeout, retries, limiter):
        url = channel.url
        if calls is not None:
            calls.append(url)
        value = statuses.get(url, "working")
        if isinstance(value, dict):
            return value
        return {"status": value, "reason": f"{value} reason"}
    return run


class RetryUnverifiedTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.report = self.dir / "report.json"
        self.report.write_text(json.dumps(REPORT), encoding="utf-8")
        self.quarantine = self.dir / "quarantine.json"
        self.quarantine.write_text(json.dumps({
            "entries": {
                "https://jmp2.uk/plu-dead": {
                    "name": "Quarantined", "reason": "HTTP 404", "status": "offline",
                    "first_seen_utc": "2027-01-01T00:00:00Z",
                    "last_seen_utc": "2027-01-01T00:00:00Z", "hits": 1, "rules": 2,
                }
            }
        }), encoding="utf-8")
        self.playlist = self.dir / "PremiumTV.m3u"
        self.playlist.write_text(PLAYLIST, encoding="utf-8")
        self.out = self.dir / "link-retry.json"
        self.md = self.dir / "link-retry.md"

    def tearDown(self):
        self.tmp.cleanup()

    def run_main(self, *extra, fake=None):
        argv = ["--report", str(self.report),
                "--quarantine", str(self.quarantine),
                "--playlist", str(self.playlist),
                "--out", str(self.out), "--md", str(self.md),
                "--workers", "2", "--priority-workers", "2",
                "--timeout", "2", "--retries", "0", *extra]
        with mock.patch.object(retry, "default_probe", fake or fake_probe({})):
            return retry.main(argv)

    def test_scope_excludes_quarantine_and_dedupes(self):
        entries = json.loads(self.quarantine.read_text())["entries"]
        scope, rows = retry.load_scope(REPORT, entries)
        urls = [url for url, _entry in scope]
        self.assertEqual(rows, 6)
        self.assertNotIn("https://jmp2.uk/plu-dead", urls)
        self.assertEqual(len(urls), len(set(urls)))
        self.assertEqual(urls.count("https://jmp2.uk/plu-three"), 1)

    def test_priority_and_prefix_order(self):
        entries = json.loads(self.quarantine.read_text())["entries"]
        scope, _rows = retry.load_scope(REPORT, entries)
        groups = retry.group_rows(scope, retry.DEFAULT_PRIORITY_HOSTS)
        self.assertEqual([host for host, _rows in groups],
                         ["jmp2.uk", "epg.provider.plex.tv", "other.example"])
        jmp2 = dict(groups)["jmp2.uk"]
        self.assertEqual([url for url, _entry in jmp2],
                         ["https://jmp2.uk/plu-three",
                          "https://jmp2.uk/rok-two",
                          "https://jmp2.uk/stvp-one"])

    def test_plan_applies_cap_and_leaves_rest_unprobed(self):
        entries = json.loads(self.quarantine.read_text())["entries"]
        scope, _rows = retry.load_scope(REPORT, entries)
        groups = retry.group_rows(scope, retry.DEFAULT_PRIORITY_HOSTS)
        planned, unprobed = retry.plan_probes(groups, {"jmp2.uk": 2})
        planned_urls = [url for _host, rows in planned for url, _entry in rows]
        self.assertEqual(len(planned_urls), 4)
        self.assertEqual(unprobed, {"jmp2.uk": 1})
        self.assertNotIn("https://jmp2.uk/stvp-one", planned_urls)

    def test_main_writes_evidence_without_publishing_unverified(self):
        before = self.playlist.read_text()
        calls = []
        fake = fake_probe({
            "https://jmp2.uk/plu-three": {"status": "working", "reason": "hls, segment ok"},
            "https://jmp2.uk/rok-two": {"status": "offline", "reason": "HTTP 404"},
            "https://epg.provider.plex.tv/library/parts/one/?X-Plex-Token=secret":
                {"status": "working", "reason": "hls, segment ok"},
            "https://other.example/a.m3u8": {"status": "unreachable", "reason": "HTTP 429"},
        }, calls)
        code = self.run_main("--max-probes", "jmp2.uk=2", "--run-id", "run-1", fake=fake)
        self.assertEqual(code, 0)
        self.assertEqual(self.playlist.read_text(), before)
        data = json.loads(self.out.read_text())
        summary = data["summary"]
        self.assertEqual(summary["run_id"], "run-1")
        self.assertEqual(summary["unverified_rows_in_report"], 6)
        self.assertEqual(summary["unique_urls_in_scope"], 5)
        self.assertEqual(summary["unique_urls_probed"], 4)
        self.assertEqual(summary["unique_urls_not_probed"], 1)
        self.assertEqual(summary["unprobed_hosts"], {"jmp2.uk": 1})
        self.assertEqual(summary["statuses"]["working"], 2)
        self.assertEqual(summary["statuses"]["offline"], 1)
        self.assertEqual(summary["statuses"]["unreachable"], 1)
        self.assertEqual(summary["working_not_published"], 2)
        self.assertFalse(summary["complete"])
        self.assertEqual(summary["slice_probed"], 4)
        self.assertEqual(summary["remaining_plan"]["unprobed_jmp2"], 1)
        self.assertEqual(summary["remaining_plan"]["jmp2_slices_remaining"], 1)
        self.assertEqual(summary["jmp2_paced_reprobe"]["probed"], 2)
        self.assertEqual(summary["jmp2_paced_reprobe"]["target_urls"], 3)
        self.assertEqual(summary["jmp2_paced_reprobe"]["unprobed_remaining"], 1)
        self.assertEqual(len(summary["published_offline"]), 0)
        self.assertIn("no unverified link was published", summary["playlist_action"])
        self.assertEqual(len(calls), 4)
        md = self.md.read_text()
        self.assertIn("# Paced retry of unverified links", md)
        self.assertIn("Not probed in this pass", md)
        self.assertNotIn("secret", md)

    def test_resume_skips_finished_urls_and_finishes_scope(self):
        calls = []
        fake = fake_probe({}, calls)
        code = self.run_main("--max-probes", "jmp2.uk=1", fake=fake)
        self.assertEqual(code, 0)
        first = json.loads(self.out.read_text())["summary"]
        self.assertEqual(first["unique_urls_probed"], 3)
        self.assertEqual(first["unprobed_hosts"], {"jmp2.uk": 2})
        calls.clear()
        code = self.run_main("--resume", "--max-probes", "jmp2.uk=1", fake=fake)
        self.assertEqual(code, 0)
        second = json.loads(self.out.read_text())["summary"]
        self.assertEqual(second["unique_urls_probed"], 4)
        self.assertEqual(second["unprobed_hosts"], {"jmp2.uk": 1})
        self.assertEqual(len(calls), 1)
        calls.clear()
        code = self.run_main("--resume", "--max-probes", "jmp2.uk=1", fake=fake)
        self.assertEqual(code, 0)
        third = json.loads(self.out.read_text())["summary"]
        self.assertEqual(third["unique_urls_probed"], 5)
        self.assertEqual(third["unprobed_hosts"], {})
        self.assertTrue(third["complete"])
        self.assertEqual(third["statuses"]["working"], 5)

    def test_partial_only_resume_skips_finished_urls(self):
        partial = self.dir / "link-retry.partial.json"
        partial.write_text(json.dumps({
            "run_id": "run-1", "partial": True,
            "results": {"https://jmp2.uk/plu-three": {"status": "working"}},
        }), encoding="utf-8")
        calls = []
        code = self.run_main("--resume", "--max-probes", "jmp2.uk=1",
                             fake=fake_probe({}, calls))
        self.assertEqual(code, 0)
        self.assertNotIn("https://jmp2.uk/plu-three", calls)
        self.assertEqual(len(calls), 3)
        summary = json.loads(self.out.read_text())["summary"]
        self.assertEqual(summary["slice_probed"], 3)
        self.assertEqual(summary["unique_urls_probed"], 4)
        self.assertEqual(summary["unprobed_hosts"], {"jmp2.uk": 1})
        self.assertFalse(partial.exists())

    def test_resume_ignores_stale_run_and_out_of_scope_results(self):
        self.out.write_text(json.dumps({
            "summary": {"run_id": "other-run"},
            "results": {"https://jmp2.uk/plu-three": {"status": "working"}},
        }), encoding="utf-8")
        calls = []
        code = self.run_main("--resume", fake=fake_probe({}, calls))
        self.assertEqual(code, 0)
        self.assertEqual(len(calls), 5)
        summary = json.loads(self.out.read_text())["summary"]
        self.assertEqual(summary["unique_urls_probed"], 5)
        self.assertTrue(summary["complete"])

        self.out.write_text(json.dumps({
            "summary": {"run_id": "run-1"},
            "results": {
                "https://jmp2.uk/plu-three": {"status": "working"},
                "https://extra.example/not-in-scope": {"status": "working"},
            },
        }), encoding="utf-8")
        calls = []
        code = self.run_main("--resume", fake=fake_probe({}, calls))
        self.assertEqual(code, 0)
        self.assertEqual(len(calls), 4)
        summary = json.loads(self.out.read_text())["summary"]
        self.assertEqual(summary["unique_urls_probed"], 5)
        self.assertNotIn("https://extra.example/not-in-scope",
                         json.loads(self.out.read_text())["results"])

    def test_paced_limiter_uses_custom_rates(self):
        limiter = retry.PacedHostLimiter(4, rate_limits={"jmp2.uk": (5, 10.6)})
        self.assertEqual(
            limiter._rate_limit_for_key(limiter._host_key("https://jmp2.uk/plu-1")),
            (5, 10.6))
        self.assertIsNone(
            limiter._rate_limit_for_key(limiter._host_key("https://example.com/a")))

    def test_paced_limiter_waits_for_the_slot(self):
        now = [0.0]
        sleeps = []

        def sleeper(seconds):
            sleeps.append(seconds)
            now[0] += seconds

        limiter = retry.PacedHostLimiter(
            1, rate_limits={"jmp2.uk": (5, 10.6)},
            clock=lambda: now[0], sleeper=sleeper)
        self.assertTrue(limiter.wait_for_slot("https://jmp2.uk/plu-1"))
        self.assertTrue(limiter.wait_for_slot("https://jmp2.uk/plu-2"))
        self.assertEqual(len(sleeps), 1)
        self.assertAlmostEqual(sleeps[0], 2.12, places=6)
        self.assertAlmostEqual(now[0], 2.12, places=6)

    def test_partial_checkpoint_keeps_finished_results(self):
        writes = []
        real_write = retry._write_json

        def capture(path, payload):
            if payload.get("partial"):
                writes.append(len(payload.get("results") or {}))
            real_write(path, payload)

        with mock.patch.object(retry, "CHECKPOINT_EVERY", 1), \
                mock.patch.object(retry, "_write_json", side_effect=capture):
            code = self.run_main("--max-probes", "jmp2.uk=1")
        self.assertEqual(code, 0)
        self.assertTrue(writes)
        self.assertTrue(all(count > 0 for count in writes))

    def test_bad_cap_is_rejected(self):
        code = self.run_main("--max-probes", "broken")
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
