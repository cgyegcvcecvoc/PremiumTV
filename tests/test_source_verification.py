"""Offline tests for scripts/source_verification.py.

The rule under test is the one the work order states: a source whose
verification rate stays under 10% for three consecutive runs is demoted in
``playlists/discovery/approved-sources.json``, with the reason recorded. The
tests also pin the safety rails - no history, no demotion; a 10% run resets the
streak; an already-disabled entry is never rewritten.
"""
from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import source_verification as sv  # noqa: E402


def run(run_id: str, sources: dict, checked: bool = True, started: str = "") -> dict:
    return {
        "run_id": run_id,
        "started_utc": started or f"2026-12-0{run_id[-1]}T00:00:00Z",
        "checked": checked,
        "sources": sources,
    }


def stats(alive: int, dead: int = 0, unverified: int = 0, status: str = "ok") -> dict:
    return {
        "status": status,
        "found": alive + dead + unverified,
        "unique": alive + dead + unverified,
        "alive": alive,
        "dead": dead,
        "unverified": unverified,
    }


def approved(*entries) -> dict:
    return {"sources": list(entries), "updated_utc": "2026-12-01T00:00:00Z", "schema_version": 1}


def entry(name: str, enabled: bool = True) -> dict:
    return {"name": name, "type": "m3u", "enabled": enabled,
            "url": f"https://example.test/{name}.m3u", "score": 80.0}


class RateTest(unittest.TestCase):
    def test_rate_is_working_over_probed(self):
        self.assertEqual(sv.verification_rate(stats(0, 0, 458)), 0.0)
        self.assertEqual(sv.verification_rate(stats(1, 1, 2)), 0.25)

    def test_a_source_with_no_links_has_no_rate(self):
        self.assertIsNone(sv.verification_rate({"status": "ok", "alive": 0, "dead": 0,
                                                "unverified": 0}))

    def test_snapshot_carries_the_run_id_and_counts(self):
        block = sv.source_snapshot(stats(10, 5, 240), "20261210T152550Z-3730")
        self.assertEqual(block["run_id"], "20261210T152550Z-3730")
        self.assertEqual(block["entries"], 255)
        self.assertEqual(block["working"], 10)
        self.assertEqual(block["probed"], 255)
        self.assertEqual(block["rate"], 0.039)


class DemotionRuleTest(unittest.TestCase):
    def judge(self, runs, doc=None):
        return sv.judge(runs, doc or approved(entry("pluto-us")), 0.10, 3, 10)

    def test_three_consecutive_runs_under_ten_percent_demote(self):
        runs = [run("run-1", {"pluto-us": stats(0, 0, 458)}),
                run("run-2", {"pluto-us": stats(0, 0, 458)}),
                run("run-3", {"pluto-us": stats(0, 0, 458)})]
        [verdict] = self.judge(runs)
        self.assertEqual(verdict["state"], "pending")
        self.assertEqual([e["run_id"] for e in verdict["evidence"]], ["run-3", "run-2", "run-1"])
        self.assertIn("under 10% for 3 consecutive runs", verdict["reason"])

    def test_two_bad_runs_are_not_enough(self):
        runs = [run("run-1", {"pluto-us": stats(0, 0, 458)}),
                run("run-2", {"pluto-us": stats(0, 0, 458)})]
        [verdict] = self.judge(runs)
        self.assertEqual(verdict["state"], "insufficient-history")

    def test_a_ten_percent_run_resets_the_streak(self):
        # Newest first: two bad, then a passing run, then two more bad ones.
        runs = [run("run-1", {"pluto-us": stats(0, 0, 458)}),
                run("run-2", {"pluto-us": stats(0, 0, 458)}),
                run("run-3", {"pluto-us": stats(4, 0, 36)}),      # exactly 10%
                run("run-4", {"pluto-us": stats(0, 0, 458)}),
                run("run-5", {"pluto-us": stats(0, 0, 458)})]
        [verdict] = self.judge(runs)
        self.assertEqual(verdict["state"], "keeping")
        self.assertIn("at or above 10%", verdict["stop"])

    def test_exactly_ten_percent_is_not_under_ten_percent(self):
        runs = [run(f"run-{i}", {"src": stats(4, 36)}) for i in (1, 2, 3)]
        [verdict] = sv.judge(runs, approved(entry("src")), 0.10, 3, 10)
        self.assertEqual(verdict["state"], "keeping")
        self.assertEqual(verdict["evidence"][0]["rate"], 0.1)

    def test_already_disabled_is_left_alone(self):
        runs = [run(f"run-{i}", {"pluto-us": stats(0, 0, 458)}) for i in (1, 2, 3)]
        [verdict] = sv.judge(runs, approved(entry("pluto-us", enabled=False)))
        self.assertEqual(verdict["state"], "disabled")
        self.assertIn("Already disabled", verdict["reason"])

    def test_not_configured_ends_the_streak(self):
        runs = [run("run-1", {"src": stats(0, 0, 458)}),
                run("run-2", {"src": stats(0, 0, 458)}),
                run("run-3", {"src": stats(0, 0, 458, status="not_configured")}),
                run("run-4", {"src": stats(0, 0, 458)}),
                run("run-5", {"src": stats(0, 0, 458)})]
        [verdict] = sv.judge(runs, approved(entry("src")), 0.10, 3, 10)
        self.assertEqual(verdict["state"], "insufficient-history")
        self.assertIn("not_configured", verdict["stop"])

    def test_a_source_missing_from_an_earlier_run_is_not_judged(self):
        runs = [run("run-1", {"src": stats(0, 0, 458)}),
                run("run-2", {"src": stats(0, 0, 458)}),
                run("run-3", {"other": stats(100, 0, 0)}),
                run("run-4", {"src": stats(0, 0, 458)})]
        [verdict] = sv.judge(runs, approved(entry("src")), 0.10, 3, 10)
        self.assertEqual(verdict["state"], "insufficient-history")
        self.assertIn("absent", verdict["stop"])

    def test_a_source_with_no_history_at_all_is_not_judged(self):
        [verdict] = sv.judge([], approved(entry("new-source")), 0.10, 3, 10)
        self.assertEqual(verdict["state"], "insufficient-history")
        self.assertEqual(verdict["evidence"], [])

    def test_too_few_probed_links_is_not_a_rate(self):
        runs = [run(f"run-{i}", {"src": stats(0, 0, 3)}) for i in (1, 2, 3)]
        [verdict] = sv.judge(runs, approved(entry("src")), 0.10, 3, 10)
        self.assertEqual(verdict["state"], "insufficient-history")
        self.assertIn("minimum 10", verdict["stop"])

    def test_unchecked_runs_are_ignored_by_history_loading(self):
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            history.write_text("\n".join(json.dumps(r) for r in [
                run("run-1", {"src": stats(0, 0, 458)}),
                run("run-2", {"src": stats(0, 0, 458)}, checked=False),
                run("run-3", {"src": stats(0, 0, 458)}),
            ]) + "\n", encoding="utf-8")
            self.assertEqual([r["run_id"] for r in sv.load_history(history)], ["run-1", "run-3"])


class ApplyTest(unittest.TestCase):
    def pending(self):
        runs = [run(f"run-{i}", {"pluto-us": stats(0, 0, 458)}) for i in (1, 2, 3)]
        return sv.judge(runs, approved(entry("pluto-us")), 0.10, 3, 10)

    def test_pending_source_is_disabled_with_its_evidence(self):
        document, changed = sv.apply_demotions(
            approved(entry("pluto-us")), self.pending(), "2026-12-12T15:00:00Z", 0.10, 3)
        self.assertEqual(changed, ["pluto-us"])
        [record] = document["sources"]
        self.assertIs(record["enabled"], False)
        self.assertEqual(record["disabled_by"], "source-verification")
        self.assertEqual(record["disabled_utc"], "2026-12-12T15:00:00Z")
        self.assertIn("run-3", record["disabled_reason"])
        self.assertEqual([e["run_id"] for e in record["verification"]["evidence"]],
                         ["run-3", "run-2", "run-1"])
        self.assertEqual(document["updated_utc"], "2026-12-12T15:00:00Z")

    def test_apply_is_idempotent(self):
        first, changed = sv.apply_demotions(approved(entry("pluto-us")), self.pending(),
                                            "2026-12-12T15:00:00Z")
        self.assertEqual(len(changed), 1)
        snapshot = json.dumps(first, sort_keys=True)
        second, again = sv.apply_demotions(
            json.loads(snapshot), self.pending(), "2026-12-13T15:00:00Z")
        self.assertEqual(again, [])
        self.assertEqual(json.dumps(second, sort_keys=True), snapshot)

    def test_apply_leaves_unjudged_and_healthy_sources_untouched(self):
        doc = approved(entry("keep"), entry("pluto-us"), entry("other"))
        before = json.dumps(doc["sources"][0], sort_keys=True)
        after, changed = sv.apply_demotions(doc, self.pending(), "2026-12-12T15:00:00Z")
        self.assertEqual(changed, ["pluto-us"])
        self.assertEqual(json.dumps(after["sources"][0], sort_keys=True), before)
        self.assertNotIn("disabled_reason", after["sources"][2])

    def test_apply_cli_writes_the_document_and_a_second_run_changes_nothing(self):
        runs = [run(f"run-{i}", {"pluto-us": stats(0, 0, 458)}) for i in (1, 2, 3)]
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            history.write_text("\n".join(json.dumps(r) for r in runs) + "\n", encoding="utf-8")
            path = Path(temp) / "approved-sources.json"
            path.write_text(json.dumps(approved(entry("pluto-us"))), encoding="utf-8")
            argv = ["--history", str(history), "--approved", str(path),
                    "--now", "2026-12-12T15:00:00Z", "apply"]
            with redirect_stdout(io.StringIO()):
                self.assertEqual(sv.main(argv), 0)
            written = path.read_text(encoding="utf-8")
            self.assertFalse(json.loads(written)["sources"][0]["enabled"])
            with redirect_stdout(io.StringIO()):
                self.assertEqual(sv.main(argv), 0)
            self.assertEqual(path.read_text(encoding="utf-8"), written)


class SourcesFileTest(unittest.TestCase):
    """The hand-configured sources.json gets the same rule, on request."""

    def test_apply_can_demote_in_sources_json(self):
        runs = [run(f"run-{i}", {"pluto-us": stats(0, 0, 458)}) for i in (1, 2, 3)]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            history = root / "run-history.jsonl"
            history.write_text("\n".join(json.dumps(r) for r in runs) + "\n", encoding="utf-8")
            approved_path = root / "approved-sources.json"
            approved_path.write_text(json.dumps(approved()), encoding="utf-8")
            sources_path = root / "sources.json"
            sources_path.write_text(json.dumps(approved(entry("pluto-us", enabled=True))),
                                    encoding="utf-8")
            argv = ["--history", str(history), "--approved", str(approved_path),
                    "--sources", str(sources_path), "--now", "2026-12-12T15:00:00Z", "apply"]
            with redirect_stdout(io.StringIO()):
                self.assertEqual(sv.main(argv), 0)
            [record] = json.loads(sources_path.read_text(encoding="utf-8"))["sources"]
            self.assertIs(record["enabled"], False)
            self.assertEqual(record["disabled_by"], "source-verification")
            self.assertIn("run-3", record["disabled_reason"])

    def test_sources_json_is_untouched_without_the_flag(self):
        runs = [run(f"run-{i}", {"pluto-us": stats(0, 0, 458)}) for i in (1, 2, 3)]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            history = root / "run-history.jsonl"
            history.write_text("\n".join(json.dumps(r) for r in runs) + "\n", encoding="utf-8")
            approved_path = root / "approved-sources.json"
            approved_path.write_text(json.dumps(approved()), encoding="utf-8")
            sources_path = root / "sources.json"
            before = json.dumps(approved(entry("pluto-us")), sort_keys=True)
            sources_path.write_text(before, encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                sv.main(["--history", str(history), "--approved", str(approved_path),
                         "--now", "2026-12-12T15:00:00Z", "apply"])
            self.assertEqual(sources_path.read_text(encoding="utf-8"), before)

    def test_a_missing_sources_file_is_not_an_error(self):
        with tempfile.TemporaryDirectory() as temp:
            with redirect_stdout(io.StringIO()):
                code = sv.main(["--history", str(Path(temp) / "none.jsonl"),
                                "--approved", str(Path(temp) / "none.json"),
                                "--sources", str(Path(temp) / "none.json"), "apply"])
        self.assertEqual(code, 0)

    def test_the_scrape_commit_stages_sources_json_after_demotion(self):
        workflow = (REPO / ".github" / "workflows" / "scrape.yml").read_text(encoding="utf-8")
        self.assertIn("source_verification.py --sources sources.json apply", workflow)
        commit = workflow[workflow.index("name: Commit playlists and run diagnostics"):]
        add_line = next(line for line in commit.splitlines() if line.strip().startswith("git add "))
        self.assertIn("sources.json", add_line.split())


class CommandLineTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.history = root / "run-history.jsonl"
        self.approved = root / "approved-sources.json"
        self.history.write_text("\n".join(json.dumps(r) for r in [
            run(f"run-{i}", {"pluto-us": stats(0, 0, 458)}) for i in (1, 2, 3)
        ]) + "\n", encoding="utf-8")
        self.approved.write_text(json.dumps(approved(entry("pluto-us"))), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def check(self, extra=()):
        argv = ["--history", str(self.history), "--approved", str(self.approved), *extra, "check"]
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = sv.main(argv)
        return code, buffer.getvalue()

    def test_check_reports_and_never_writes(self):
        before = self.approved.read_text(encoding="utf-8")
        code, out = self.check()
        self.assertEqual(code, 0)
        self.assertIn("pluto-us", out)
        self.assertIn("pending", out)
        self.assertIn("1 demotion(s) due", out)
        self.assertEqual(self.approved.read_text(encoding="utf-8"), before)

    def test_fail_on_pending_makes_the_step_red(self):
        code, _ = self.check(["--fail-on-pending"])
        self.assertEqual(code, 1)

    def test_check_without_pending_is_green(self):
        self.history.write_text(json.dumps(run("run-1", {"pluto-us": stats(400, 0, 58)})) + "\n",
                                encoding="utf-8")
        code, out = self.check(["--fail-on-pending"])
        self.assertEqual(code, 0)
        self.assertIn("none", out)


class HubStripTest(unittest.TestCase):
    """The hub reads the per-source block; nothing may quietly drop it again."""

    def test_the_status_strip_has_a_per_source_container(self):
        index = (REPO / "hub" / "static" / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="source-verification"', index)
        self.assertIn('id="scraper-status"', index)

    def test_the_strip_renders_the_lowest_rates_from_status_json(self):
        app = (REPO / "hub" / "static" / "assets" / "app.js").read_text(encoding="utf-8")
        self.assertIn("lowestSources(src)", app)
        self.assertIn("renderVerification(lowest)", app)
        self.assertIn("sources.lowest", app)          # documented shape
        self.assertIn("source-verification", app)     # the container it fills
        # The fallback keeps an older snapshot usable without a redeploy.
        self.assertIn("src.verification", app)


class PlutoProbeTest(unittest.TestCase):
    def test_device_parameters_are_added_and_the_jwt_is_dropped(self):
        url = sv.pluto_stream_url(
            "https://cfd.example.test/v2/stitch/hls/channel/abc/master.m3u8"
            "?jwt=expired&deviceModel=old&advertisingId=")
        query = dict(pair.split("=", 1) for pair in url.split("?")[1].split("&"))
        self.assertNotIn("jwt", query)
        self.assertEqual(query["deviceModel"], "web")
        self.assertEqual(query["deviceMake"], "chrome")
        self.assertEqual(query["deviceVersion"], "126.0.0")
        self.assertEqual(query["deviceType"], "web")
        self.assertEqual(query["appName"], "web")
        self.assertEqual(query["appVersion"], "8.0.0")
        self.assertIn("advertisingId=", url)



class ReImportResetTest(unittest.TestCase):
    """A source that changes its importer starts a new verification streak.

    pluto-us is the case: eight runs at 0/458 measured an M3U whose links all
    carried an expired JWT. The source now builds its links from Pluto's API,
    so those runs are evidence about code that no longer runs. Without the
    cutoff, one weak first run would re-disable the new importer on a verdict
    that belongs to the old one.
    """

    SINCE = "2026-12-12T15:14:36Z"
    OLD = [run(f"run-{i}", {"pluto-us": stats(0, 458)},
               started=f"2026-12-0{i}T00:00:00Z") for i in (1, 2, 3)]

    def test_old_runs_before_the_re_import_cannot_demote(self):
        verdict = sv.judge_source("pluto-us", self.OLD, since=self.SINCE)
        self.assertEqual(verdict["state"], "insufficient-history")
        self.assertIn("no verified run since 2026-12-12", verdict["reason"])

    def test_one_weak_fresh_run_does_not_demote(self):
        fresh = run("fresh-1", {"pluto-us": stats(10, 466)}, started="2026-12-13T00:00:00Z")
        verdict = sv.judge_source("pluto-us", self.OLD + [fresh], since=self.SINCE)
        self.assertEqual(verdict["state"], "insufficient-history")

    def test_three_fresh_failing_runs_still_demote(self):
        fresh = [run(f"fresh-{i}", {"pluto-us": stats(10, 466)},
                     started=f"2026-12-1{i}T00:00:00Z") for i in (3, 4, 5)]
        verdict = sv.judge_source("pluto-us", self.OLD + fresh, since=self.SINCE)
        self.assertEqual(verdict["state"], "pending")

    def test_a_healthy_fresh_run_breaks_the_streak(self):
        fresh = run("fresh-1", {"pluto-us": stats(400, 76)}, started="2026-12-13T00:00:00Z")
        verdict = sv.judge_source("pluto-us", self.OLD + [fresh], since=self.SINCE)
        self.assertEqual(verdict["state"], "keeping")

    def test_the_cutoff_is_read_from_the_source_entry(self):
        verdicts = sv.judge(self.OLD, {"sources": [
            {"name": "pluto-us", "verification_since_utc": self.SINCE}]})
        self.assertEqual(verdicts[0]["state"], "insufficient-history")

    def test_an_entry_without_a_cutoff_still_counts_old_runs(self):
        verdicts = sv.judge(self.OLD, approved(entry("pluto-us")))
        self.assertEqual(verdicts[0]["state"], "pending")


if __name__ == "__main__":
    unittest.main()
