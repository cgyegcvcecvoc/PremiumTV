"""Offline tests for scripts/triage_links.py (issue #210)."""
import contextlib
import datetime as dt
import io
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

RETRY = {
    "summary": {
        "run_id": "test-run",
        "updated_utc": "2026-12-31T00:38:16Z",
        "unique_urls_probed": 6,
        "unverified_rows_in_report": 7,
        "statuses": {"working": 3, "offline": 1, "blocked": 1,
                     "unreachable": 1, "unsupported": 0},
        "top_hosts": {"jmp2.uk": {"probed": 3,
                                  "statuses": {"working": 2, "unreachable": 1}}},
    },
    "published_offline": [{"name": "Keep News",
                            "url": "https://live.example/keep.m3u8",
                            "reason": "HTTP 404", "source": "iptv-org"}],
    "ready_to_restore": [{"key": "lost|USA", "name": "Lost Channel",
                          "country": "USA", "source": "free-tv",
                          "url": "https://pool.example/lost.m3u8",
                          "reason": "hls, segment ok"}],
    "results": {
        "https://jmp2.uk/plu-1": "working",
        "https://jmp2.uk/plu-2": "working",
        "https://jmp2.uk/plu-3": "unreachable",
        "https://slow.example/keep.m3u8": "working",
        "https://slow.example/offline.m3u8": "offline",
        "https://slow.example/gone.m3u8": "blocked",
    },
}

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

    def test_drop_log_redacts_urls_and_escapes_cells(self):
        report = {
            "run_id": "test-run", "label": "manual test run",
            "started_utc_iso": "2026-12-20T17:47:55Z",
            "dead": [{"name": "Pipe | Channel", "country": "USA",
                      "source": "free-tv",
                      "url": "https://dead.example/lost.m3u8?token=secret",
                      "reason": "HTTP 404"}],
            "unverified": [],
        }
        summary = triage.summarize(report, self.playlist, [str(self.pool)])
        markdown = triage.render_markdown(summary)
        self.assertIn("Drop log — channel, dead URL, reason (run test-run)", markdown)
        self.assertIn("| Pipe \\| Channel | "
                      "https://dead.example/lost.m3u8?token=%5Bredacted%5D "
                      "| HTTP 404 | open |", markdown)
        self.assertNotIn("secret", markdown)

    def test_retry_summary_and_published_offline_are_rendered(self):
        base = self.summarize()
        key = base["lost_stations"][0]["key"]
        decisions = [{"key": key, "name": "Lost Channel", "source": "free-tv",
                      "decision": "dropped",
                      "decision_reason": "Dropped: candidate failed deep probe (HTTP 404)."}]
        summary = triage.summarize(REPORT, self.playlist, [str(self.pool)],
                                   decisions=decisions)
        meta = {
            "run_id": "test-run",
            "artifact": "playlists/checks/link-retry-test.json",
            "jmp2_budget_deferred_in_report": 3,
            "jmp2_paced_reprobe": {
                "updated_utc": "2026-12-31T00:38:16Z", "target_urls": 3,
                "probed": 2, "working": 2, "offline": 0, "blocked": 0,
                "unreachable": 0, "unsupported": 0, "unprobed_remaining": 1,
                "by_prefix": {"plu": {"working": 2}},
                "pace": {"requests": 5, "window_seconds": 10.6,
                         "slot_seconds": 2.12},
                "prefix_order": ["plu"], "full_prefixes": ["plu"],
                "stop_below_remaining": 6561,
                "total_unverified_after": 2, "published_offline_new": 0,
            },
        }
        retry = triage.build_retry_context(REPORT, summary, RETRY,
                                           "checks/link-retry-test.json",
                                           retry_meta=meta)
        markdown = triage.render_markdown(summary, retry=retry)
        self.assertIn("## Link-hygiene summary — run test-run", markdown)
        self.assertIn("**Unverified remaining after deep retry:** 2 of 6", markdown)
        self.assertIn("Non-jmp2: 1 of 3.", markdown)
        self.assertIn("Paced `jmp2.uk` re-probe: 2 of the 3 `jmp2.uk` links left "
                      "unreachable after the first deep retry resolved as working or offline",
                      markdown)
        self.assertIn("1 `jmp2.uk` link remains unverified", markdown)
        self.assertIn("A paced deep re-probe (`link_check.verify_link(deep=True)`, "
                      "5 requests per 10.6 seconds, 2.12 seconds per slot) tested 2 "
                      "of the 3 `jmp2.uk` links left unreachable after the first deep retry "
                      "— all `plu-` links.", markdown)
        self.assertIn("| working | 3 | 1 | 2 |", markdown)
        self.assertIn("| **total** | **6** | **3** | **3** |", markdown)
        self.assertIn("**Deep retry of unverified links:** 6 unique URLs probed", markdown)
        self.assertIn("Compact per-URL statuses: "
                      "`playlists/checks/link-retry-test.json`.", markdown)
        self.assertIn("**Published links confirmed offline by the retry:** 1 flagged below",
                      markdown)
        self.assertIn("**Working unpublished retry link for a lost station:** "
                      "Lost Channel (USA) — https://pool.example/lost.m3u8", markdown)
        self.assertIn("### Drop log — channel, dead URL, reason (run test-run)", markdown)
        self.assertIn("| Lost Channel | https://dead.example/lost.m3u8 | HTTP 404 | "
                      "dropped — Dropped: candidate failed deep probe (HTTP 404). |",
                      markdown)
        self.assertIn("### Published links that returned offline in the deep retry",
                      markdown)
        self.assertIn("| Keep News | https://live.example/keep.m3u8 | HTTP 404 |", markdown)

    def test_retry_summary_separates_budget_deferred_from_total_jmp2_rows(self):
        budget_reason = ("HTTP 429 (jmp2.uk per-run probe budget reached; "
                         "deferred as unverified)")
        report = json.loads(json.dumps(REPORT))
        report["unverified"].extend([
            {"name": "Budget One", "country": "USA", "source": "iptv-org",
             "url": "https://jmp2.uk/plu-budget1", "reason": budget_reason},
            {"name": "Budget Two", "country": "USA", "source": "iptv-org",
             "url": "https://jmp2.uk/stvp-budget2", "reason": budget_reason},
            {"name": "Forbidden", "country": "USA", "source": "iptv-org",
             "url": "https://jmp2.uk/stvp-forbidden", "reason": "HTTP 403"},
            {"name": "Other Host", "country": "USA", "source": "iptv-org",
             "url": "https://other.example/stream", "reason": "TimeoutError"},
        ])
        retry = json.loads(json.dumps(RETRY))
        retry["summary"]["unverified_rows_in_report"] = 7
        summary = triage.summarize(report, self.playlist, [str(self.pool)])
        retry_ctx = triage.build_retry_context(
            report, summary, retry, "checks/link-retry-test.json",
            retry_meta={"run_id": "test-run",
                        "jmp2_budget_deferred_in_report": 99})
        self.assertEqual(retry_ctx["jmp2_deferred"], 2)
        self.assertEqual(retry_ctx["jmp2_report_rows"], 3)
        self.assertEqual(retry_ctx["deferred_reason"], budget_reason)
        markdown = triage.render_markdown(summary, retry=retry_ctx)
        self.assertIn("**Checked-run unverified links:** 7, of which 2 are `jmp2.uk` "
                      "links deferred by the scraper's", markdown)
        self.assertIn("The report lists 3 `jmp2.uk` unverified links in total.", markdown)
        self.assertNotIn("of which 99", markdown)

    def test_dict_results_and_unprobed_scope_are_counted(self):
        retry = json.loads(json.dumps(RETRY))
        retry["results"] = {url: {"status": status}
                            for url, status in RETRY["results"].items()}
        retry["summary"].update({
            "unique_urls_in_scope": 8, "unique_urls_probed": 6,
            "unique_urls_not_probed": 2, "unverified_remaining": 4,
            "jmp2_paced_reprobe": {
                "target_urls": 5, "probed": 3, "working": 2, "offline": 0,
                "blocked": 0, "unreachable": 1, "unsupported": 0,
                "unprobed_remaining": 2, "by_prefix": {"plu": {"working": 2}},
                "pace": {"requests": 5, "window_seconds": 10.6,
                         "slot_seconds": 2.12},
                "prefix_order": ["plu"],
            },
        })
        summary = self.summarize()
        ctx = triage.build_retry_context(
            REPORT, summary, retry, "checks/link-retry-test.json")
        self.assertEqual(ctx["jmp2"]["probed"], 3)
        self.assertEqual(ctx["remaining"], 4)
        self.assertEqual(ctx["probed_remaining"], 2)
        self.assertEqual(ctx["unprobed"], 2)
        self.assertEqual(ctx["scope_total"], 8)
        self.assertEqual(ctx["jmp2_paced_reprobe"]["probed"], 3)
        markdown = triage.render_markdown(summary, retry=ctx)
        self.assertIn("**Unverified remaining after this retry:** 4 of 8 in scope "
                      "(2 probed but not verified + 2 not probed).", markdown)
        self.assertIn("A paced deep re-probe", markdown)
        self.assertNotIn("is the scraper's job", markdown)

    def test_cli_renders_matching_retry_ledger_and_skips_another_run(self):
        report_path = self.dir / "report.json"
        report_path.write_text(json.dumps(REPORT), encoding="utf-8")
        retry_path = self.dir / "link-retry-test.json"
        retry_path.write_text(json.dumps(RETRY), encoding="utf-8")
        out_md = self.dir / "triage.md"
        out_json = self.dir / "triage.json"
        base_args = ["--report", str(report_path), "--playlist", str(self.playlist),
                     "--pool", str(self.pool), "--out-md", str(out_md),
                     "--out-json", str(out_json), "--decisions", "",
                     "--retry-ledger", str(retry_path)]
        self.assertEqual(triage.main(base_args), 0)
        markdown = out_md.read_text(encoding="utf-8")
        self.assertIn("## Link-hygiene summary — run test-run", markdown)
        self.assertIn("### Drop log — channel, dead URL, reason (run test-run)", markdown)
        other = json.loads(json.dumps(RETRY))
        other["summary"]["run_id"] = "other-run"
        retry_path.write_text(json.dumps(other), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(triage.main(base_args), 0)
        markdown = out_md.read_text(encoding="utf-8")
        self.assertNotIn("Link-hygiene summary", markdown)
        self.assertIn("retry summary skipped", output.getvalue())
        self.assertIn("## Drop log — channel, dead URL, reason (run test-run)", markdown)

    def test_cli_discovers_retry_ledger_from_decision_ledger_artifact(self):
        report_path = self.dir / "report.json"
        report_path.write_text(json.dumps(REPORT), encoding="utf-8")
        retry_path = self.dir / "link-retry-test.json"
        retry_path.write_text(json.dumps(RETRY), encoding="utf-8")
        ledger_path = self.dir / "link-triage-decisions.json"
        ledger_path.write_text(json.dumps({
            "decisions": [],
            "unverified_retry": {"run_id": "test-run", "artifact": str(retry_path)},
        }), encoding="utf-8")
        out_md = self.dir / "triage.md"
        out_json = self.dir / "triage.json"
        code = triage.main(["--report", str(report_path), "--playlist", str(self.playlist),
                            "--pool", str(self.pool), "--out-md", str(out_md),
                            "--out-json", str(out_json), "--decisions", str(ledger_path)])
        self.assertEqual(code, 0)
        markdown = out_md.read_text(encoding="utf-8")
        self.assertIn("## Link-hygiene summary — run test-run", markdown)

    def test_count_dead_published_checks_playlist_and_country_files(self):
        self.assertEqual(triage.count_dead_published(
            {"https://live.example/keep.m3u8"}, self.playlist), 1)
        countries = self.dir / "countries"
        countries.mkdir()
        (countries / "USA.m3u").write_text(
            "#EXTM3U\n#EXTINF:-1 group-title=\"News\",Country Only\n"
            "https://dead.example/country.m3u8\n", encoding="utf-8")
        self.assertEqual(triage.count_dead_published(
            {"https://dead.example/country.m3u8"}, self.playlist), 1)

    def test_prior_retry_is_separate_from_the_current_report(self):
        report_path = self.dir / "report.json"
        report = json.loads(json.dumps(REPORT))
        report["run_id"] = "current-run"
        report["post_patch"] = {
            "published": 20, "checked_run_published": 22,
            "removed_offline": [{"name": "Gone"}], "inconclusive_retained": 4,
            "new_dropped_decisions": 2,
        }
        report_path.write_text(json.dumps(report), encoding="utf-8")
        retry_path = self.dir / "link-retry-prior.json"
        retry = json.loads(json.dumps(RETRY))
        retry["summary"]["run_id"] = "prior-run"
        retry["post_patch"] = {
            "reprobed_published_offline": 5, "offline_removed": 1,
            "inconclusive_retained": 4, "published_after_patch": 20,
            "restored": [{"name": "Lost Channel"}],
        }
        retry_path.write_text(json.dumps(retry), encoding="utf-8")
        out_md = self.dir / "triage.md"
        out_json = self.dir / "triage.json"
        code = triage.main([
            "--report", str(report_path), "--playlist", str(self.playlist),
            "--pool", str(self.pool), "--out-md", str(out_md),
            "--out-json", str(out_json), "--decisions", "",
            "--prior-retry-ledger", str(retry_path),
        ])
        self.assertEqual(code, 0)
        markdown = out_md.read_text(encoding="utf-8")
        self.assertIn("## Order B post-patch", markdown)
        self.assertIn("## Prior deep retry — run prior-run", markdown)
        self.assertIn("current triage run is `current-run`", markdown)
        self.assertIn("1 conclusive offline rows removed and 4 inconclusive rows retained", markdown)
        data = json.loads(out_json.read_text(encoding="utf-8"))
        self.assertEqual(data["prior_retry"]["run_id"], "prior-run")
        self.assertEqual(data["post_patch"]["published"], 20)


if __name__ == "__main__":
    unittest.main()
