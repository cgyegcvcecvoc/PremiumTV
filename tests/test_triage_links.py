"""Offline tests for scripts/triage_links.py (issue #210)."""
import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import triage_links as triage  # noqa: E402

PLAYLIST = """#EXTM3U
#EXTINF:-1 tvg-id="Keep.us" group-title="News" tvg-country="US",Keep News
https://live.example/keep.m3u8
#EXTINF:-1 tvg-id="Retained.us" group-title="News" tvg-country="US",Retained Channel
https://live.example/retained.m3u8
"""

POOL = """#EXTM3U
#EXTINF:-1 tvg-id="Lost.us" group-title="News" tvg-country="US",Lost Channel
https://pool.example/lost.m3u8
#EXTINF:-1 tvg-id="Retained.us" group-title="News" tvg-country="US",Retained Channel
https://pool.example/already-tried.m3u8
"""

REPORT = {
    "run_id": "test-run",
    "label": "manual test run",
    "started_utc_iso": "2026-12-20T17:47:55Z",
    "dead": [
        {"name": "Keep News", "country": "USA", "source": "iptv-org",
         "url": "https://dead.example/keep.m3u8", "reason": "HTTP 404"},
        {"name": "Lost Channel", "country": "USA", "source": "free-tv",
         "url": "https://dead.example/lost.m3u8", "reason": "HTTP 404"},
    ],
    "unverified": [
        {"name": "Keep News", "country": "USA", "source": "iptv-org",
         "url": "https://slow.example/keep.m3u8", "reason": "TimeoutError"},
        {"name": "Retained Channel", "country": "USA", "source": "iptv-org",
         "url": "https://live.example/retained.m3u8", "reason": "HTTP 429"},
        {"name": "Gone Channel", "country": "USA", "source": "aria-plus",
         "url": "https://slow.example/gone.m3u8", "reason": "HTTP 403"},
    ],
}


class TriageTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.playlist = self.dir / "PremiumTV.m3u"
        self.playlist.write_text(PLAYLIST, encoding="utf-8")
        self.pool = self.dir / "pool.m3u"
        self.pool.write_text(POOL, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def summarize(self):
        return triage.summarize(REPORT, self.playlist, [str(self.pool)])

    def test_dead_links_are_split_into_kept_and_lost_stations(self):
        summary = self.summarize()
        self.assertEqual(summary["dead_total"], 2)
        self.assertEqual(summary["dead_kept_by_other_link"], 1)
        self.assertEqual(summary["dead_lost_entries"], 1)
        self.assertEqual(summary["dead_lost_stations"], 1)
        self.assertEqual(summary["dead_by_source"][0]["name"], "iptv-org")

    def test_lost_station_gets_the_untried_pool_candidate(self):
        summary = self.summarize()
        self.assertEqual(summary["dead_lost_stations_with_candidates"], 1)
        self.assertEqual(summary["lost_stations"][0]["name"], "Lost Channel")
        self.assertEqual(summary["lost_stations"][0]["candidates"],
                         ["https://pool.example/lost.m3u8"])

    def test_recorded_decisions_are_attached_and_rendered(self):
        base = self.summarize()
        key = base["lost_stations"][0]["key"]
        decisions = [{
            "key": key, "name": "Lost Channel", "source": "free-tv",
            "decision": "dropped",
            "decision_reason": "Dropped: candidate failed deep probe (HTTP 404).",
        }]
        summary = triage.summarize(REPORT, self.playlist, [str(self.pool)],
                                   decisions=decisions)
        self.assertEqual(summary["decisions_total"], 1)
        self.assertEqual(summary["decisions_dropped"], 1)
        self.assertEqual(summary["lost_stations"][0]["decision"], "dropped")
        markdown = triage.render_markdown(summary)
        self.assertIn("Recorded triage decisions", markdown)
        self.assertIn("Dropped: candidate failed deep probe", markdown)

    def test_ledger_tested_candidates_are_not_listed_as_untried(self):
        base = self.summarize()
        key = base["lost_stations"][0]["key"]
        candidate = base["lost_stations"][0]["candidates"][0]
        decisions = [{
            "key": key, "name": "Lost Channel", "source": "free-tv",
            "decision": "dropped", "candidates": [
                {"url": candidate, "status": "offline", "reason": "HTTP 404"},
            ],
        }]
        summary = triage.summarize(REPORT, self.playlist, [str(self.pool)],
                                   decisions=decisions)
        self.assertEqual(summary["dead_lost_stations_with_candidates"], 0)
        self.assertEqual(summary["lost_stations_with_candidates"], 0)
        self.assertEqual(summary["lost_stations"][0]["candidates"], [])

    def test_active_quarantine_moves_unverified_rows_to_confirmed_dead(self):
        url = "https://slow.example/gone.m3u8"
        quarantine = {url: {"name": "Gone Channel", "reason": "HTTP 404",
                            "status": "offline", "last_seen_utc": "2026-12-29T17:27:25Z"}}
        summary = triage.summarize(REPORT, self.playlist, [str(self.pool)],
                                   quarantine=quarantine)
        self.assertEqual(summary["dead_report_total"], 2)
        self.assertEqual(summary["dead_from_quarantine"], 1)
        self.assertEqual(summary["dead_total"], 3)
        self.assertEqual(summary["unverified_total"], 2)
        self.assertEqual(summary["dead_lost_stations"], 2)
        reasons = {row["name"]: row["count"] for row in summary["dead_by_reason"]}
        self.assertEqual(reasons["HTTP 404"], 3)
        u_reasons = {row["name"]: row["count"] for row in summary["unverified_by_reason"]}
        self.assertNotIn("HTTP 403", u_reasons)
        self.assertIn("Gone Channel", [row["name"] for row in summary["lost_stations"]])
        markdown = triage.render_markdown(summary)
        self.assertIn("active quarantine evidence", markdown)

    def test_cli_reads_quarantine_evidence_next_to_the_report(self):
        report_path = self.dir / "report.json"
        report_path.write_text(json.dumps(REPORT), encoding="utf-8")
        checks = self.dir / "checks"
        checks.mkdir()
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        checks.joinpath("quarantine.json").write_text(json.dumps({
            "entries": {"https://slow.example/gone.m3u8": {
                "name": "Gone Channel", "reason": "HTTP 404", "status": "offline",
                "first_seen_utc": now, "last_seen_utc": now, "hits": 1, "rules": 2,
            }}
        }), encoding="utf-8")
        out_md = self.dir / "triage.md"
        out_json = self.dir / "triage.json"
        code = triage.main(["--report", str(report_path), "--playlist", str(self.playlist),
                            "--pool", str(self.pool), "--out-md", str(out_md),
                            "--out-json", str(out_json), "--decisions", ""])
        self.assertEqual(code, 0)
        data = json.loads(out_json.read_text(encoding="utf-8"))
        self.assertEqual(data["dead_from_quarantine"], 1)
        self.assertEqual(data["dead_total"], 3)
        self.assertEqual(data["unverified_total"], 2)

    def test_unverified_retention_and_station_status_are_counted(self):
        summary = self.summarize()
        self.assertEqual(summary["unverified_total"], 3)
        self.assertEqual(summary["unverified_retained_urls"], 1)
        self.assertEqual(summary["unverified_station_kept"], 2)
        self.assertEqual(summary["unverified_station_lost"], 1)
        reasons = {row["name"]: row["count"] for row in summary["unverified_by_reason"]}
        self.assertEqual(reasons, {"TimeoutError": 1, "HTTP 429": 1, "HTTP 403": 1})

    def test_markdown_names_the_triage_steps(self):
        markdown = triage.render_markdown(self.summarize())
        self.assertIn("# Link triage", markdown)
        self.assertIn("Lost Channel", markdown)
        self.assertIn("https://pool.example/lost.m3u8", markdown)
        self.assertIn("Confirmed-dead links (fix these first)", markdown)

    def test_cli_writes_both_outputs(self):
        report_path = self.dir / "report.json"
        report_path.write_text(json.dumps(REPORT), encoding="utf-8")
        out_md = self.dir / "triage.md"
        out_json = self.dir / "triage.json"
        code = triage.main(["--report", str(report_path), "--playlist", str(self.playlist),
                            "--pool", str(self.pool), "--out-md", str(out_md),
                            "--out-json", str(out_json)])
        self.assertEqual(code, 0)
        self.assertIn("Lost Channel", out_md.read_text(encoding="utf-8"))
        data = json.loads(out_json.read_text(encoding="utf-8"))
        self.assertEqual(data["dead_lost_stations"], 1)


if __name__ == "__main__":
    unittest.main()
