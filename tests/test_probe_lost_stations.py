"""Offline tests for scripts/probe_lost_stations.py."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import probe_lost_stations as probe  # noqa: E402
import triage_links as triage  # noqa: E402

SUMMARY = {
    "run_id": "run-2",
    "label": "test run",
    "lost_stations": [
        {"key": "lostone|USA", "name": "Lost One", "country": "USA",
         "source": "free-tv", "reason": "HTTP 404", "url": "https://dead/1",
         "candidates": ["https://pool/1a", "https://pool/1b"]},
        {"key": "losttwo|USA", "name": "Lost Two", "country": "USA",
         "source": "aria-plus", "reason": "HTTP 458", "url": "https://dead/2",
         "candidates": ["https://pool/2"]},
        {"key": "decided|USA", "name": "Decided", "country": "USA",
         "source": "iptv-org", "reason": "HTTP 404", "url": "https://dead/3",
         "candidates": ["https://pool/3"]},
        {"key": "nocandidate|USA", "name": "No Candidate", "country": "USA",
         "source": "iptv-org", "reason": "HTTP 404", "url": "https://dead/4",
         "candidates": []},
    ],
}

LEDGER = {
    "decisions": [
        {"key": "decided|USA", "name": "Decided", "country": "USA",
         "source": "iptv-org", "dead_reason": "HTTP 404",
         "dead_url": "https://dead/3",
         "candidates": [{"url": "https://pool/3", "status": "offline",
                         "reason": "HTTP 404"}],
         "decision": "dropped",
         "decision_reason": "Dropped: candidate failed deep probe (HTTP 404).",
         "restored_url": None},
    ],
    "total_stations": 1,
    "restored": 0,
    "dropped": 1,
}


def fake_probe(statuses, calls=None):
    def run(channel, timeout, retries, limiter):
        url = channel.url
        if calls is not None:
            calls.append(url)
        value = statuses[url] if not isinstance(statuses[url], list) else statuses[url].pop(0)
        if isinstance(value, dict):
            return value
        return {"status": value, "reason": f"{value} reason"}
    return run


class ProbeLostStationsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.triage = self.dir / "link-triage.json"
        self.triage.write_text(json.dumps(SUMMARY), encoding="utf-8")
        self.ledger = self.dir / "link-triage-decisions.json"
        self.ledger.write_text(json.dumps(LEDGER, indent=2), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_pending_skips_known_urls_and_empty_candidates(self):
        summary = json.loads(self.triage.read_text(encoding="utf-8"))
        ledger = json.loads(self.ledger.read_text(encoding="utf-8"))
        pending = probe.find_pending(summary, ledger)
        keys = [item["row"]["key"] for item in pending]
        self.assertEqual(keys, ["lostone|USA", "losttwo|USA"])
        self.assertEqual(pending[0]["urls"], ["https://pool/1a", "https://pool/1b"])

    def test_main_records_working_and_dropped_candidates(self):
        calls = []
        fake = fake_probe({"https://pool/1a": "working",
                           "https://pool/1b": "offline",
                           "https://pool/2": "offline"}, calls)
        with mock.patch.object(probe, "default_probe", fake):
            code = probe.main(["--triage", str(self.triage),
                               "--ledger", str(self.ledger),
                               "--workers", "1", "--retry-delay", "0"])
        self.assertEqual(code, 0)
        data = json.loads(self.ledger.read_text(encoding="utf-8"))
        self.assertEqual(data["total_stations"], 3)
        self.assertEqual(data["restored"], 0)
        self.assertEqual(data["working"], 1)
        self.assertEqual(data["dropped"], 2)
        by_key = {entry["key"]: entry for entry in data["decisions"]}
        self.assertEqual(by_key["lostone|USA"]["decision"], "working")
        self.assertEqual(by_key["lostone|USA"]["restored_url"], "https://pool/1a")
        self.assertEqual(by_key["losttwo|USA"]["decision"], "dropped")
        self.assertIn("https://pool/3", {c["url"] for c in by_key["decided|USA"]["candidates"]})
        self.assertEqual(sorted(calls), ["https://pool/1a", "https://pool/1b", "https://pool/2"])

    def test_transient_failure_is_retried_sequentially(self):
        calls = []
        fake = fake_probe({"https://pool/2": [
            {"status": "unreachable", "reason": "HTTP 458"},
            {"status": "working", "reason": "hls, segment ok"},
        ]}, calls)
        pending = [{"row": SUMMARY["lost_stations"][1], "urls": ["https://pool/2"]}]
        results = probe.probe_candidates(pending, probe_fn=fake, workers=1,
                                         retry_delay=0, logger=lambda *a: None)
        self.assertEqual(results["https://pool/2"]["status"], "working")
        self.assertEqual(calls, ["https://pool/2", "https://pool/2"])

    def test_no_pending_leaves_ledger_untouched(self):
        ledger = json.loads(self.ledger.read_text(encoding="utf-8"))
        ledger["decisions"].extend([
            {"key": "lostone|USA", "candidates": [{"url": "https://pool/1a"},
                                                  {"url": "https://pool/1b"}]},
            {"key": "losttwo|USA", "candidates": [{"url": "https://pool/2"}]},
        ])
        self.ledger.write_text(json.dumps(ledger, indent=2), encoding="utf-8")
        before = self.ledger.read_text(encoding="utf-8")
        with mock.patch.object(probe, "default_probe",
                               side_effect=AssertionError("must not probe")):
            code = probe.main(["--triage", str(self.triage),
                               "--ledger", str(self.ledger)])
        self.assertEqual(code, 0)
        self.assertEqual(self.ledger.read_text(encoding="utf-8"), before)

    def test_dry_run_does_not_write_ledger(self):
        before = self.ledger.read_text(encoding="utf-8")
        fake = fake_probe({"https://pool/1a": "working",
                           "https://pool/1b": "offline",
                           "https://pool/2": "offline"})
        with mock.patch.object(probe, "default_probe", fake):
            code = probe.main(["--triage", str(self.triage),
                               "--ledger", str(self.ledger), "--dry-run",
                               "--workers", "1", "--retry-delay", "0"])
        self.assertEqual(code, 0)
        self.assertEqual(self.ledger.read_text(encoding="utf-8"), before)

    def test_markdown_path_resolves_the_sibling_json(self):
        md = self.dir / "LINK-TRIAGE.md"
        md.write_text("# Link triage\n", encoding="utf-8")
        self.assertEqual(probe.resolve_triage_json(str(md)), self.triage)

    def test_triage_links_counts_working_decisions(self):
        decisions = [{"key": "lostone|USA", "name": "Lost One", "source": "free-tv",
                      "decision": "working",
                      "decision_reason": "Deep probe played HLS segments."}]
        summary = triage.summarize({"run_id": "x", "dead": [], "unverified": []},
                                   self.dir / "missing.m3u", [], decisions=decisions)
        self.assertEqual(summary["decisions_working"], 1)
        markdown = triage.render_markdown(summary)
        self.assertIn("1 working", markdown)


if __name__ == "__main__":
    unittest.main()
