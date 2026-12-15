"""Offline tests for scripts/staleness_gate.py.

The gate is the second safety net for the scrape schedule: when the guard's
catch-up path is broken for a day and a half, the *next* scheduled run must
refuse to publish a stale corpus and file an issue, instead of committing a
playlist nobody verified. These tests pin the decision, the exit codes, the
issue de-duplication and the workflow wiring.
"""

import datetime as dt
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import staleness_gate as gate  # noqa: E402

UTC = dt.timezone.utc
NOW = "2026-12-12T15:00:00Z"


def at(text: str) -> dt.datetime:
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def run(run_id: str, started: str, status: str = "warning", checked: bool = True,
        exit_code: int = 0, **extra) -> dict:
    entry = {"run_id": run_id, "started_utc": started, "status": status,
             "exit_code": exit_code, "checked": checked}
    entry.update(extra)
    return entry


class GateCase(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.history = self.dir / "run-history.jsonl"
        self.report = self.dir / "report.json"
        self.report.write_text(json.dumps({"run_id": "current-run"}), encoding="utf-8")
        self.summary = self.dir / "summary.md"

    def writes(self, *entries: dict) -> None:
        self.history.write_text(
            "".join(json.dumps(entry) + "\n" for entry in entries), encoding="utf-8")

    def check(self, *extra: str) -> int:
        argv = ["--history", str(self.history), "--report", str(self.report),
                "--now", NOW, "--summary-file", str(self.summary), *extra, "check"]
        with redirect_stdout(io.StringIO()):
            return gate.main(argv)

    def notify(self, *extra: str) -> int:
        argv = ["--history", str(self.history), "--report", str(self.report),
                "--now", NOW, "--repo", "owner/repo", "--token", "t0ken", *extra, "notify"]
        with redirect_stdout(io.StringIO()):
            return gate.main(argv)


class DecisionTest(GateCase):
    def test_a_recent_successful_run_allows_publishing(self):
        self.writes(run("r-30h", "2026-12-11T09:00:00Z"))
        self.assertEqual(self.check(), 0)
        self.assertIn("**Allowed:**", self.summary.read_text(encoding="utf-8"))

    def test_a_run_older_than_the_limit_blocks_publishing(self):
        self.writes(run("r-40h", "2026-12-10T23:00:00Z"))
        self.assertEqual(self.check(), gate.REFUSED)
        text = self.summary.read_text(encoding="utf-8")
        self.assertIn("Publish blocked", text)
        self.assertIn("36h", text)

    def test_the_limit_is_exclusive(self):
        # 35h 59m is inside the limit; exactly 36h is not.
        self.writes(run("r-35h59", "2026-12-11T03:01:00Z"))
        self.assertEqual(self.check(), 0)
        self.writes(run("r-36h", "2026-12-11T03:00:00Z"))
        self.assertEqual(self.check(), gate.REFUSED)

    def test_failed_and_unchecked_runs_do_not_count_as_success(self):
        self.writes(
            run("r-failed", "2026-12-12T14:00:00Z", status="failed", exit_code=1),
            run("r-unchecked", "2026-12-12T13:00:00Z", status="unchecked", checked=False),
            run("r-old", "2026-12-10T20:00:00Z"),
        )
        self.assertEqual(self.check(), gate.REFUSED)

    def test_a_fresh_successful_current_run_counts_as_its_own_evidence(self):
        # The scraper appends this run before the gate reads the history. Once
        # that entry is a covering, checked, exit-0 run, the pipeline has just
        # proved it works and the gate opens even when the previous good run is
        # five days old (the 2026-12-10 deadlock).
        self.writes(
            run("current-run", "2026-12-12T14:00:00Z"),
            run("r-old", "2026-12-10T20:00:00Z"),
        )
        self.assertEqual(self.check(), 0)
        result = gate.assess(self.history, self.report, now=at(NOW))
        self.assertTrue(result["ok"])
        self.assertEqual(result["run"]["run_id"], "current-run")
        self.assertIn("this run current-run", result["detail"])
        self.assertIn("**Allowed:**", self.summary.read_text(encoding="utf-8"))

    def test_a_fresh_successful_current_run_alone_opens_the_gate(self):
        self.writes(run("current-run", "2026-12-12T14:00:00Z"))
        self.assertEqual(self.check(), 0)

    def test_a_failed_current_run_does_not_count_as_evidence(self):
        self.writes(
            run("current-run", NOW, status="failed", exit_code=1),
            run("r-old", "2026-12-10T20:00:00Z"),
        )
        self.assertEqual(self.check(), gate.REFUSED)
        result = gate.assess(self.history, self.report, now=at(NOW))
        self.assertFalse(result["ok"])
        self.assertEqual(result["run"]["run_id"], "r-old")

    def test_an_unchecked_current_run_does_not_count_as_evidence(self):
        self.writes(
            run("current-run", NOW, checked=False),
            run("r-old", "2026-12-10T20:00:00Z"),
        )
        self.assertEqual(self.check(), gate.REFUSED)
        result = gate.assess(self.history, self.report, now=at(NOW))
        self.assertFalse(result["ok"])
        self.assertEqual(result["run"]["run_id"], "r-old")

    def test_a_failed_current_run_does_not_hide_a_fresh_earlier_run(self):
        self.writes(
            run("current-run", NOW, status="failed", exit_code=1),
            run("r-2h", "2026-12-12T13:00:00Z"),
            run("r-old", "2026-12-10T20:00:00Z"),
        )
        self.assertEqual(self.check(), 0)
        result = gate.assess(self.history, self.report, now=at(NOW))
        self.assertEqual(result["run"]["run_id"], "r-2h")

    def test_a_stale_successful_current_run_is_still_refused(self):
        # Counting the current run is not a wider window: it must still be
        # inside the same 36-hour limit.
        self.writes(run("current-run", "2026-12-10T20:00:00Z"))
        self.assertEqual(self.check(), gate.REFUSED)

    def test_a_missing_history_allows_publishing(self):
        # A fresh clone or a first run has nothing to compare against.
        self.assertEqual(self.check(), 0)
        self.assertIn("no successful checked run", self.summary.read_text(encoding="utf-8"))

    def test_no_history_file_allows_publishing(self):
        self.history.unlink(missing_ok=True)
        self.assertEqual(self.check(), 0)

    def test_the_limit_is_configurable(self):
        self.writes(run("r-40h", "2026-12-10T23:00:00Z"))
        self.assertEqual(self.check("--max-age-hours", "48"), 0)
        self.assertEqual(self.check("--max-age-hours", "12"), gate.REFUSED)

    def test_refused_is_not_a_generic_failure(self):
        # 78 (EX_CONFIG) says "this run must not publish"; 1 says "the gate
        # itself broke". The workflow distinguishes them.
        self.assertNotIn(gate.REFUSED, (0, 1))

    def test_the_decision_names_the_run_and_the_age(self):
        self.writes(run("r-40h", "2026-12-10T23:00:00Z"))
        result = gate.assess(self.history, self.report, now=at(NOW))
        self.assertFalse(result["ok"])
        self.assertEqual(result["run"]["run_id"], "r-40h")
        self.assertAlmostEqual(result["age_hours"], 40.0, places=1)
        self.assertIn("r-40h", result["detail"])


class NotifyTest(GateCase):
    def setUp(self):
        super().setUp()
        self.calls = []

        def fake_api(path, token="", method="GET", payload=None, **kwargs):
            self.calls.append({"path": path, "method": method, "payload": payload,
                               "token": token})
            if path.endswith("/issues?state=open&per_page=100"):
                return self.open_issues
            if path.endswith("/issues") and method == "POST":
                return {"number": 7}
            return {}

        self.open_issues = []
        self.patcher = patch.object(gate, "gh_api", side_effect=fake_api)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)

    def test_a_stale_corpus_files_one_issue(self):
        self.writes(run("r-40h", "2026-12-10T23:00:00Z"))
        self.assertEqual(self.notify(), 0)
        created = [call for call in self.calls if call["method"] == "POST"]
        self.assertEqual(len(created), 1)
        payload = created[0]["payload"]
        self.assertEqual(payload["title"], "Scrape publish blocked: no successful run in 36 hours")
        self.assertIn("r-40h", payload["body"])
        self.assertIn("Nothing was published", payload["body"])

    def test_an_open_issue_gets_a_comment_instead_of_a_duplicate(self):
        self.open_issues = [
            {"number": 12, "title": "Something else"},
            {"number": 21, "title": "Scrape publish blocked: no successful run in 36 hours"},
        ]
        self.writes(run("r-40h", "2026-12-10T23:00:00Z"))
        self.assertEqual(self.notify(), 0)
        posts = [call for call in self.calls if call["method"] == "POST"]
        self.assertEqual([call["path"] for call in posts],
                         ["/repos/owner/repo/issues/21/comments"])
        self.assertIn("r-40h", posts[0]["payload"]["body"])

    def test_nothing_is_filed_while_the_gate_is_open(self):
        self.writes(run("r-2h", "2026-12-12T13:00:00Z"))
        self.assertEqual(self.notify(), 0)
        self.assertEqual([call for call in self.calls if call["method"] == "POST"], [])

    def test_the_token_is_sent_but_never_printed(self):
        self.writes(run("r-40h", "2026-12-10T23:00:00Z"))
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            gate.main(["--history", str(self.history), "--report", str(self.report),
                       "--now", NOW, "--repo", "owner/repo", "--token", "s3cret", "notify"])
        self.assertNotIn("s3cret", buffer.getvalue())
        self.assertTrue(all(call["token"] == "s3cret" for call in self.calls))

    def test_missing_credentials_fail_loudly(self):
        self.writes(run("r-40h", "2026-12-10T23:00:00Z"))
        with patch.dict("os.environ", {"GITHUB_REPOSITORY": "", "GITHUB_TOKEN": "",
                                       "GH_TOKEN": ""}, clear=False):
            with redirect_stdout(io.StringIO()):
                code = gate.main(["--history", str(self.history), "--report", str(self.report),
                                  "--now", NOW, "notify"])
        self.assertEqual(code, 1)
        self.assertEqual(self.calls, [])

    def test_an_api_error_is_not_silent(self):
        self.writes(run("r-40h", "2026-12-10T23:00:00Z"))
        with patch.object(gate, "gh_api", side_effect=OSError("network down")):
            with redirect_stdout(io.StringIO()):
                code = gate.main(["--history", str(self.history), "--report", str(self.report),
                                  "--now", NOW, "--repo", "owner/repo", "--token", "t", "notify"])
        self.assertEqual(code, 1)


class WorkflowWiringTest(unittest.TestCase):
    WORKFLOW = (REPO / ".github" / "workflows" / "scrape.yml").read_text(encoding="utf-8")

    def test_the_job_may_file_the_issue(self):
        # An explicit permissions block sets every unlisted scope to none, so
        # without this the only reporting path for a blocked publish is a 403.
        permissions = self.WORKFLOW[self.WORKFLOW.index("permissions:"):]
        permissions = permissions[:permissions.index("concurrency:")]
        self.assertIn("issues: write", permissions)

    def test_the_gate_runs_even_when_the_scraper_never_starts(self):
        # A red offline suite stops the job before the scraper; that is the
        # failure mode that stopped publishing on 2026-12-10.
        step = self.WORKFLOW[self.WORKFLOW.index("name: Refuse to publish a stale corpus"):]
        condition = step[:step.index("run:")]
        self.assertIn("if: always()", condition)
        self.assertNotIn("steps.scraper.outcome", condition)

    def test_the_gate_runs_before_the_commit(self):
        gate_at = self.WORKFLOW.index("scripts/staleness_gate.py check")
        commit_at = self.WORKFLOW.index("name: Commit playlists and run diagnostics")
        self.assertLess(gate_at, commit_at)

    def test_the_commit_is_conditional_on_the_gate(self):
        commit = self.WORKFLOW[self.WORKFLOW.index("name: Commit playlists and run diagnostics"):]
        condition = commit[:commit.index("run: |")]
        self.assertIn("steps.staleness.outcome == 'success'", condition)

    def test_a_refused_run_files_an_issue(self):
        self.assertIn("scripts/staleness_gate.py notify", self.WORKFLOW)
        notify = self.WORKFLOW[self.WORKFLOW.index("scripts/staleness_gate.py notify"):]
        preceding = self.WORKFLOW[:self.WORKFLOW.index("scripts/staleness_gate.py notify")]
        self.assertIn("steps.staleness.outcome == 'failure'", preceding[-800:])
        self.assertTrue(notify)

    def test_the_workflow_still_fails_when_the_gate_refuses(self):
        self.assertIn("steps.staleness.outcome != 'success'", self.WORKFLOW)


if __name__ == "__main__":
    unittest.main()
