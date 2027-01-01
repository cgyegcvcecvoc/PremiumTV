"""The queue filer turns queued viewer reports into one issue per feed."""

import json
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import report_queue  # noqa: E402

NOW = datetime(2026, 12, 31, 17, 0, tzinfo=timezone.utc)


def queued(channel="Big Ten Network", fingerprint="abc123"):
    return {
        "fingerprint": fingerprint,
        "title": f"[Channel report] {channel} — server 1 of 2 will not play",
        "body": (
            "### Channel report\n\n"
            f"**Channel:** {channel}\n\n"
            f"<!-- premiumtv-fingerprint:{fingerprint} -->\n"
            "<!-- premiumtv-report\n"
            + json.dumps({"schema": 1, "fingerprint": fingerprint, "channel": channel, "error": "HTTP 404"})
            + "\n-->"
        ),
        "channel": channel,
        "url": "http://example.test/live.m3u8",
        "sightings": 1,
        "lastSeen": "2026-12-31T16:55:00Z",
    }


def issue(number=17, state="open", fingerprint="abc123", closed_at=None):
    return {
        "number": number,
        "state": state,
        "closed_at": closed_at,
        "labels": [{"name": "channel-report"}],
        "body": f"report\n<!-- premiumtv-fingerprint:{fingerprint} -->",
    }


class ClassifyTests(unittest.TestCase):
    def test_a_new_feed_needs_an_issue(self):
        action, existing, _ = report_queue.classify(queued(), [], NOW)
        self.assertEqual(action, "create")
        self.assertIsNone(existing)

    def test_an_open_issue_already_covers_the_feed(self):
        action, existing, reason = report_queue.classify(queued(), [issue(state="open")], NOW)
        self.assertEqual(action, "duplicate")
        self.assertEqual(existing["number"], 17)
        self.assertIn("#17", reason)

    def test_a_fresh_fix_is_not_filed_again(self):
        action, existing, reason = report_queue.classify(
            queued(), [issue(state="closed", closed_at=(NOW - timedelta(days=5)).isoformat())], NOW
        )
        self.assertEqual(action, "resolved")
        self.assertEqual(existing["number"], 17)
        self.assertIn("30 days", reason)

    def test_an_old_closed_issue_is_filed_again(self):
        action, _, reason = report_queue.classify(
            queued(), [issue(state="closed", closed_at=(NOW - timedelta(days=31)).isoformat())], NOW
        )
        self.assertEqual(action, "create")
        self.assertIn("older than 30 days", reason)

    def test_an_old_queued_row_never_refiles_after_a_later_fix(self):
        # The report was filed on 31 December and its issue closed on 5 January.
        # A delayed workflow run in March must still treat that report as fixed.
        fixed_at = datetime(2027, 1, 5, 12, 0, tzinfo=timezone.utc)
        action, _, reason = report_queue.classify(
            queued(),
            [issue(state="closed", closed_at=fixed_at.isoformat())],
            datetime(2027, 3, 10, 12, 0, tzinfo=timezone.utc),
        )
        self.assertEqual(action, "resolved")
        self.assertIn("30 days", reason)

    def test_a_closed_issue_without_a_date_is_filed_again(self):
        action, _, _ = report_queue.classify(queued(), [issue(state="closed", closed_at=None)], NOW)
        self.assertEqual(action, "create")

    def test_matching_uses_the_hidden_fingerprint_not_the_title(self):
        other = issue(number=18, state="closed", fingerprint="other", closed_at=(NOW - timedelta(days=1)).isoformat())
        action, existing, _ = report_queue.classify(queued(), [other], NOW)
        self.assertEqual(action, "create")
        self.assertIsNone(existing)


class FilingTests(unittest.TestCase):
    def test_dry_run_writes_nothing(self):
        with mock.patch.object(report_queue.report_intake, "api") as api:
            summary = report_queue.file_reports([queued()], "acme/app", apply=False, issues=[], now=NOW)
        self.assertEqual(summary["created"], 1)
        self.assertEqual(summary["errors"], 0)
        api.assert_not_called()

    def test_apply_files_one_labelled_issue_with_the_workers_body(self):
        created = {"number": 42, "html_url": "https://github.com/acme/app/issues/42", "labels": [{"name": "channel-report"}]}
        with mock.patch.object(report_queue.report_intake, "api", return_value=(True, created)) as api:
            summary = report_queue.file_reports([queued()], "acme/app", apply=True, issues=[], now=NOW)
        self.assertEqual(summary["created"], 1)
        self.assertEqual(summary["errors"], 0)
        self.assertEqual(summary["items"][0]["issue"], 42)
        self.assertEqual(summary["items"][0]["url"], "https://github.com/acme/app/issues/42")
        method, path, body = api.call_args.args
        self.assertEqual((method, path), ("POST", "/repos/acme/app/issues"))
        self.assertEqual(body["labels"], ["channel-report"])
        self.assertIn("premiumtv-fingerprint:abc123", body["body"])
        self.assertIn("[Channel report] Big Ten Network", body["title"])

    def test_an_open_issue_is_not_filed_twice(self):
        with mock.patch.object(report_queue.report_intake, "api") as api:
            summary = report_queue.file_reports([queued()], "acme/app", apply=True, issues=[issue()], now=NOW)
        self.assertEqual(summary["created"], 0)
        self.assertEqual(summary["duplicates"], 1)
        api.assert_not_called()

    def test_a_missing_label_is_created_and_the_issue_retried(self):
        replies = [
            (False, {"message": "Validation Failed: label does not exist"}),
            (True, {"number": 7, "html_url": "https://github.com/acme/app/issues/7", "labels": [{"name": "channel-report"}]}),
        ]
        with mock.patch.object(report_queue.report_intake, "api", side_effect=replies) as api, \
                mock.patch.object(report_queue.report_intake, "ensure_label") as ensure_label, \
                mock.patch.object(report_queue.report_intake, "add_label") as add_label:
            ok, result = report_queue.create_issue("acme/app", queued())
        self.assertTrue(ok)
        self.assertEqual(result["number"], 7)
        self.assertEqual(api.call_count, 2)
        ensure_label.assert_called_once_with("acme/app", "channel-report")
        add_label.assert_not_called()

    def test_a_silently_dropped_label_is_added_explicitly(self):
        created = {"number": 8, "html_url": "https://github.com/acme/app/issues/8", "labels": []}
        with mock.patch.object(report_queue.report_intake, "api", return_value=(True, created)), \
                mock.patch.object(report_queue.report_intake, "ensure_label") as ensure_label, \
                mock.patch.object(report_queue.report_intake, "add_label") as add_label:
            ok, _ = report_queue.create_issue("acme/app", queued())
        self.assertTrue(ok)
        ensure_label.assert_called_once_with("acme/app", "channel-report")
        add_label.assert_called_once_with("acme/app", 8, "channel-report")

    def test_a_github_error_is_counted_and_makes_the_run_fail(self):
        with mock.patch.object(report_queue.report_intake, "api", return_value=(False, {"message": "Forbidden"})):
            summary = report_queue.file_reports([queued()], "acme/app", apply=True, issues=[], now=NOW)
        self.assertEqual(summary["created"], 0)
        self.assertEqual(summary["errors"], 1)
        self.assertEqual(summary["items"][0]["error"], {"message": "Forbidden"})


class FetchQueueTests(unittest.TestCase):
    def test_queue_is_read_and_duplicate_fingerprints_are_collapsed(self):
        payload = {"ok": True, "reports": [queued(), queued(), {"fingerprint": "only-fp"}, "junk"]}
        response = mock.MagicMock()
        response.read.return_value = json.dumps(payload).encode()
        response.__enter__.return_value = response
        with mock.patch.object(report_queue.urllib.request, "urlopen", return_value=response):
            reports = report_queue.fetch_queue("https://reports.test/queue")
        self.assertEqual(len(reports), 1)
        self.assertEqual(reports[0]["channel"], "Big Ten Network")
        self.assertIn("premiumtv-fingerprint:abc123", reports[0]["body"])

    def test_a_bad_queue_answer_is_an_error(self):
        response = mock.MagicMock()
        response.read.return_value = json.dumps({"ok": False, "error": "nope"}).encode()
        response.__enter__.return_value = response
        with mock.patch.object(report_queue.urllib.request, "urlopen", return_value=response):
            with self.assertRaises(ValueError):
                report_queue.fetch_queue("https://reports.test/queue")

    def test_a_failed_fetch_is_reported(self):
        err = report_queue.urllib.error.URLError("offline")
        with mock.patch.object(report_queue.report_intake, "token", return_value="t"), \
                mock.patch.object(report_queue, "fetch_queue", side_effect=err):
            self.assertEqual(report_queue.main(["--apply"]), 2)

    def test_empty_queue_writes_a_zero_summary_and_succeeds(self):
        target = ROOT / "tests" / "_report_queue_summary.tmp.json"
        try:
            with mock.patch.object(report_queue.report_intake, "token", return_value="t"), \
                    mock.patch.object(report_queue, "fetch_queue", return_value=[]):
                self.assertEqual(report_queue.main(["--apply", "--json-out", str(target)]), 0)
            data = json.loads(target.read_text(encoding="utf-8"))
            self.assertEqual(data["queued"], 0)
            self.assertEqual(data["errors"], 0)
        finally:
            target.unlink(missing_ok=True)


class ListIssuesTests(unittest.TestCase):
    def test_labelled_and_unlabeled_report_issues_merge_once(self):
        labelled = [issue(number=17), {"number": 18, "state": "open", "labels": []}]
        search = {
            "items": [
                issue(number=9),
                issue(number=17),
                {"number": 19, "pull_request": {}},
            ]
        }
        with mock.patch.object(report_queue.report_intake, "api", side_effect=[(True, labelled), (True, search)]) as api:
            ok, issues = report_queue.list_report_issues("acme/app")
        self.assertTrue(ok)
        self.assertEqual([item["number"] for item in issues], [18, 17, 9])
        self.assertEqual(api.call_count, 2)


class WorkflowContractTests(unittest.TestCase):
    def test_report_workflow_files_queued_reports_with_the_builtin_token(self):
        workflow = (ROOT / ".github" / "workflows" / "channel-reports.yml").read_text(encoding="utf-8")
        self.assertIn("name: Channel reports", workflow)
        self.assertIn('cron: "*/10 * * * *"', workflow)
        self.assertIn('cron: "17 1,5,9,13,17,21 * * *"', workflow)
        self.assertIn("issues: write", workflow)
        self.assertIn("scripts/report_queue.py", workflow)
        self.assertIn("scripts/report_intake.py", workflow)
        self.assertIn("GITHUB_TOKEN: ${{ github.token }}", workflow)
        self.assertIn("workflow_dispatch:", workflow)
        # The ten-minute filing schedule must not deep-probe every open feed.
        self.assertIn("github.event.schedule == '17 1,5,9,13,17,21 * * *'", workflow)

    def test_schedule_guard_wakes_on_channel_reports(self):
        guard = (ROOT / ".github" / "workflows" / "schedule-guard.yml").read_text(encoding="utf-8")
        self.assertIn("      - Channel reports", guard)


if __name__ == "__main__":
    unittest.main()
