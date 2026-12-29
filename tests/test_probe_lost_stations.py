"""Offline tests for scripts/probe_lost_stations.py."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import legacy_sunset  # noqa: E402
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
        with mock.patch.object(probe, "default_probe", fake), \
                mock.patch.object(probe, "restore_working_candidates", return_value={}):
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
        with mock.patch.object(probe, "default_probe", fake), \
                mock.patch.object(probe, "restore_working_candidates", return_value={}):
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


class RestoreWorkingTest(unittest.TestCase):
    CANDIDATE_URL = "https://stream.example/stvr24.m3u8"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        playlists = self.root / "playlists"
        (playlists / "sources").mkdir(parents=True)
        (playlists / "checks").mkdir(parents=True)
        (playlists / "categories").mkdir(parents=True)
        (playlists / "countries").mkdir(parents=True)
        (playlists / "sources" / "curated-channels.m3u").write_text(
            "#EXTM3U\n# Curated channels\n", encoding="utf-8")
        self.candidate = (
            "#EXTINF:-1 tvg-id=\"RTVS24.sk\" tvg-logo=\"https://logo/stvr24.png\" "
            "group-title=\"International\" tvg-status=\"unstable\" tvg-name=\"STVR :24\" "
            "tvg-chno=\"15\" tvg-country=\"SK\",STVR :24\n" + self.CANDIDATE_URL)
        existing_main = []
        for index in range(3):
            existing_main.append(
                f"#EXTINF:-1 tvg-id=\"Existing{index}.sk\" group-title=\"International\" "
                f"tvg-country=\"SK\",Existing {index}\nhttps://existing/{index}.m3u8")
        self.header = "#EXTM3U x-tvg-url=\"https://epg.example/PremiumTV.xml\""
        self.premium = "\n".join([
            self.header,
            "# 3 channels - categories rebuilt 2026-12-20 22:15 UTC (2026-12-20 05:15 PM EST) - old - 1 groups",
            *existing_main,
        ]) + "\n"
        (playlists / "PremiumTV.m3u").write_text(self.premium, encoding="utf-8")
        (playlists / "PremiumTV_all.m3u").write_text(
            self.premium + self.candidate + "\n#EXTINF:-1 group-title=\"International\",Old Dead\nhttps://dead/old\n",
            encoding="utf-8")
        self.triage = self.root / "link-triage.json"
        self.triage.write_text(json.dumps(SUMMARY), encoding="utf-8")
        self.ledger = self.root / "link-triage-decisions.json"
        self.ledger.write_text(json.dumps(LEDGER, indent=2), encoding="utf-8")
        (playlists / "checks" / "quarantine.json").write_text(json.dumps({
            "updated_utc": "2026-12-18T12:50:30Z",
            "expires_after_days": 7.0,
            "count": 1,
            "entries": {self.CANDIDATE_URL: {
                "name": "STVR :24", "reason": "HTTP 400", "hits": 2}},
        }), encoding="utf-8")
        (playlists / "categories" / "International.m3u").write_text("\n".join([
            self.header,
            "# International - 3 channels - rebuilt 2026-12-20 22:15 UTC (2026-12-20 05:15 PM EST)",
            *existing_main,
        ]) + "\n", encoding="utf-8")
        country_ch = ("#EXTINF:-1 tvg-id=\"Existing0.sk\" group-title=\"International\" "
                      "tvg-country=\"SK\",Existing 0\nhttps://existing/0.m3u8")
        (playlists / "countries" / "Slovakia.m3u").write_text("\n".join([
            "#EXTM3U x-tvg-url=\"https://epg.example/Slovakia.xml\"",
            "# Slovakia working channels (1) - updated 2026-12-20 22:05 UTC (2026-12-20 05:05 PM EST) - old",
            country_ch,
        ]) + "\n", encoding="utf-8")
        (playlists / "countries" / "README.md").write_text(
            "# Country Playlists\n\nTotal countries: **1**  |  Total confirmed working channels: **3**\n\n"
            "| Country | Working channels |\n|---|---:|\n"
            "| Slovakia | 1 | [`Slovakia.m3u`](Slovakia.m3u) |\n", encoding="utf-8")
        self.row = {"key": "stvr24|SLOVAKIA", "name": "STVR :24", "country": "Slovakia",
                    "source": "aria-plus", "reason": "HTTP 404",
                    "url": "https://dead/stvr", "candidates": [self.CANDIDATE_URL]}

    def tearDown(self):
        self.tmp.cleanup()

    def test_working_candidate_updates_curated_published_and_quarantine(self):
        pending = [{"row": self.row, "urls": [self.CANDIDATE_URL]}]
        results = {self.CANDIDATE_URL: {"status": "working", "reason": "hls, segment ok"}}
        restored = probe.restore_working_candidates(
            pending, results, root=self.root, run_generators=False, logger=lambda *a: None)
        self.assertEqual(restored, {"stvr24|SLOVAKIA": self.CANDIDATE_URL})
        files = self.root / "playlists"
        curated = (files / "sources" / "curated-channels.m3u").read_text(encoding="utf-8")
        self.assertIn(self.CANDIDATE_URL, curated)
        quarantine = json.loads((files / "checks" / "quarantine.json").read_text(encoding="utf-8"))
        self.assertEqual(quarantine["entries"], {})
        self.assertEqual(quarantine["count"], 0)
        premium = (files / "PremiumTV.m3u").read_text(encoding="utf-8")
        self.assertIn(self.CANDIDATE_URL, premium)
        self.assertIn("# 4 channels - categories rebuilt", premium)
        self.assertIn("lost-station probe restore", premium)
        categories = (files / "categories" / "International.m3u").read_text(encoding="utf-8")
        self.assertIn(self.CANDIDATE_URL, categories)
        self.assertIn("# International - 4 channels - rebuilt 2026-12-20 22:15 UTC", categories)
        slovakia = (files / "countries" / "Slovakia.m3u").read_text(encoding="utf-8")
        self.assertIn(self.CANDIDATE_URL, slovakia)
        self.assertIn("# Slovakia working channels (2)", slovakia)
        readme = (files / "countries" / "README.md").read_text(encoding="utf-8")
        self.assertIn("Total confirmed working channels: **4**", readme)
        self.assertIn("| Slovakia | 2 |", readme)

    def test_restore_fails_when_country_header_has_no_channel_count(self):
        path = self.root / "playlists" / "countries" / "Slovakia.m3u"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("working channels (1)", "working channels"),
                        encoding="utf-8")
        pending = [{"row": self.row, "urls": [self.CANDIDATE_URL]}]
        results = {self.CANDIDATE_URL: {"status": "working", "reason": "hls, segment ok"}}
        with self.assertRaisesRegex(RuntimeError, "Slovakia.m3u header has no channel count"):
            probe.restore_working_candidates(
                pending, results, root=self.root, run_generators=False,
                logger=lambda *a: None)

    def test_restore_updates_ae_playlist_for_ae_channel(self):
        ae_url = "https://stream.example/ae360.m3u8"
        ae_entry = ('#EXTINF:-1 tvg-id="ae.us.crime360" group-title="A&E Networks" '
                    'tvg-country="SK",Crime 360\n' + ae_url)
        all_path = self.root / "playlists" / "PremiumTV_all.m3u"
        all_path.write_text(all_path.read_text(encoding="utf-8") + ae_entry + "\n",
                            encoding="utf-8")
        ae_existing = ('#EXTINF:-1 tvg-id="ae.us.other" group-title="A&E Networks" '
                       'tvg-country="SK",Other A&E\nhttps://stream.example/other.m3u8')
        ae_path = self.root / "playlists" / "AE_Channels.m3u"
        ae_path.write_text("\n".join([
            self.header,
            "# A&E and A+E Networks working channels (1) - updated 2026-12-20 22:05 UTC",
            ae_existing,
        ]) + "\n", encoding="utf-8")
        row = {"key": "crime360|SLOVAKIA", "name": "Crime 360", "country": "Slovakia",
               "source": "ae-networks", "reason": "HTTP 404",
               "url": "https://dead/crime360", "candidates": [ae_url]}
        pending = [{"row": row, "urls": [ae_url]}]
        results = {ae_url: {"status": "working", "reason": "hls, segment ok"}}
        restored = probe.restore_working_candidates(
            pending, results, root=self.root, run_generators=False, logger=lambda *a: None)
        self.assertEqual(restored, {"crime360|SLOVAKIA": ae_url})
        ae_text = ae_path.read_text(encoding="utf-8")
        self.assertIn(ae_url, ae_text)
        self.assertIn("https://stream.example/other.m3u8", ae_text)
        self.assertIn("# A&E and A+E Networks working channels (2)", ae_text)
        premium = (self.root / "playlists" / "PremiumTV.m3u").read_text(encoding="utf-8")
        self.assertIn(ae_url, premium)

    def test_main_marks_restored_after_publishing_and_records_ledger(self):
        fake = fake_probe({"https://pool/1a": "working",
                           "https://pool/1b": "offline",
                           "https://pool/2": "offline"})
        restored = {"lostone|USA": "https://pool/1a"}
        with mock.patch.object(probe, "default_probe", fake), \
                mock.patch.object(probe, "restore_working_candidates", return_value=restored) as restore:
            code = probe.main(["--triage", str(self.triage),
                               "--ledger", str(self.ledger),
                               "--workers", "1", "--retry-delay", "0"])
        self.assertEqual(code, 0)
        restore.assert_called_once()
        data = json.loads(self.ledger.read_text(encoding="utf-8"))
        self.assertEqual(data["restored"], 1)
        self.assertEqual(data["working"], 0)
        by_key = {entry["key"]: entry for entry in data["decisions"]}
        self.assertEqual(by_key["lostone|USA"]["decision"], "restored")
        self.assertEqual(by_key["lostone|USA"]["restored_url"], "https://pool/1a")
        self.assertIn("restored to curated-channels.m3u", by_key["lostone|USA"]["decision_reason"])

    def test_dry_run_does_not_restore_or_write(self):
        before = self.ledger.read_text(encoding="utf-8")
        fake = fake_probe({"https://pool/1a": "working",
                           "https://pool/1b": "offline",
                           "https://pool/2": "offline"})
        with mock.patch.object(probe, "default_probe", fake), \
                mock.patch.object(probe, "restore_working_candidates",
                                  side_effect=AssertionError("must not restore")) as restore:
            code = probe.main(["--triage", str(self.triage),
                               "--ledger", str(self.ledger), "--dry-run",
                               "--workers", "1", "--retry-delay", "0"])
        self.assertEqual(code, 0)
        restore.assert_not_called()
        self.assertEqual(self.ledger.read_text(encoding="utf-8"), before)


class UsaLegacyRestoreTest(unittest.TestCase):
    """Restore paths for the USA feed that the legacy sunset script mirrors."""

    CANDIDATE_URL = "https://stream.example/usa-restored.m3u8"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        playlists = self.root / "playlists"
        for name in ("sources", "checks", "categories", "countries", "live"):
            (playlists / name).mkdir(parents=True)
        (playlists / "sources" / "curated-channels.m3u").write_text(
            "#EXTM3U\n# Curated channels\n", encoding="utf-8")
        self.header = "#EXTM3U x-tvg-url=\"https://epg.example/PremiumTV.xml\""
        existing = ("#EXTINF:-1 tvg-id=\"one.us\" group-title=\"News\" tvg-country=\"US\",One News\n"
                    "https://existing/one.m3u8")
        candidate_entry = (
            "#EXTINF:-1 tvg-id=\"two.us\" group-title=\"Sports\" tvg-country=\"US\",Two Sports\n"
            + self.CANDIDATE_URL)
        title = ("# 1 channels - categories rebuilt 2026-12-20 22:15 UTC "
                 "(2026-12-20 05:15 PM EST) - old - 1 groups")
        (playlists / "PremiumTV.m3u").write_text(
            "\n".join([self.header, title, existing]) + "\n", encoding="utf-8")
        (playlists / "PremiumTV_all.m3u").write_text(
            "\n".join([self.header, title, existing, candidate_entry]) + "\n",
            encoding="utf-8")
        self.legacy_channels = "\n".join([
            self.header,
            "# USA working channels (1) - updated 2026-12-20 22:05 UTC (2026-12-20 05:05 PM EST) - old",
            existing,
        ]) + "\n"
        (playlists / "countries" / "USA.m3u").write_text(self.legacy_channels, encoding="utf-8")
        (playlists / "countries" / "README.md").write_text(
            "# Country Playlists\n\nTotal countries: **1**  |  Total confirmed working channels: **1**\n\n"
            "| Country | Working channels |\n|---|---:|\n"
            "| USA | 1 | [`USA.m3u`](USA.m3u) |\n", encoding="utf-8")
        self.notice = self.root / "app-update-notice.json"
        self.row = {"key": "twosports|USA", "name": "Two Sports", "country": "USA",
                    "source": "free-tv", "reason": "HTTP 404",
                    "url": "https://dead/two", "candidates": [self.CANDIDATE_URL]}

    def tearDown(self):
        self.tmp.cleanup()

    def _write_notice(self, support_ends: str) -> None:
        self.notice.write_text(json.dumps({
            "enabled": True,
            "releases_url": "https://github.com/example/releases/latest",
            "first_warning_utc": "2026-01-01T00:00:00Z",
            "support_ends_utc": support_ends,
            "grace_days": 0,
            "rules": [],
        }), encoding="utf-8")

    def _restore(self):
        pending = [{"row": self.row, "urls": [self.CANDIDATE_URL]}]
        results = {self.CANDIDATE_URL: {"status": "working", "reason": "hls, segment ok"}}
        return probe.restore_working_candidates(
            pending, results, root=self.root, run_generators=False, logger=lambda *a: None)

    def test_live_legacy_usa_restore_updates_legacy_and_mirrors_to_live(self):
        self._write_notice("2099-12-31T23:59:59Z")
        self.assertEqual(probe._country_playlist_path(self.root, "USA"),
                         self.root / "playlists" / "countries" / "USA.m3u")
        restored = self._restore()
        self.assertEqual(restored, {"twosports|USA": self.CANDIDATE_URL})
        legacy = (self.root / "playlists" / "countries" / "USA.m3u").read_text(encoding="utf-8")
        live = (self.root / "playlists" / "live" / "USA.m3u").read_text(encoding="utf-8")
        self.assertFalse(legacy_sunset.is_frozen(self.root / "playlists" / "countries" / "USA.m3u"))
        self.assertIn(self.CANDIDATE_URL, legacy)
        self.assertIn("# USA working channels (2)", legacy)
        self.assertTrue(legacy_sunset.is_notice_entry_text(legacy))
        self.assertIn(self.CANDIDATE_URL, live)
        self.assertFalse(legacy_sunset.is_notice_entry_text(live))
        self.assertEqual(live, legacy_sunset.strip_notice_entries(legacy))
        readme = (self.root / "playlists" / "countries" / "README.md").read_text(encoding="utf-8")
        self.assertIn("| USA | 2 |", readme)

    def test_restore_excludes_the_existing_notice_from_the_usa_count_and_header(self):
        self._write_notice("2099-12-31T23:59:59Z")
        self.assertTrue(legacy_sunset.apply(root=self.root)["ok"])
        legacy_path = self.root / "playlists" / "countries" / "USA.m3u"
        self.assertEqual(legacy_sunset.count_notice_entries(
            legacy_path.read_text(encoding="utf-8")), 1)
        restored = self._restore()
        self.assertEqual(restored, {"twosports|USA": self.CANDIDATE_URL})
        legacy = legacy_path.read_text(encoding="utf-8")
        self.assertEqual(legacy_sunset.count_notice_entries(legacy), 1)
        self.assertIn("# USA working channels (2)", legacy)
        self.assertIn(self.CANDIDATE_URL, legacy)
        live = (self.root / "playlists" / "live" / "USA.m3u").read_text(encoding="utf-8")
        self.assertFalse(legacy_sunset.is_notice_entry_text(live))
        self.assertIn("# USA working channels (2)", live)
        self.assertEqual(live, legacy_sunset.strip_notice_entries(legacy))
        readme = (self.root / "playlists" / "countries" / "README.md").read_text(encoding="utf-8")
        self.assertIn("| USA | 2 |", readme)

    def test_frozen_legacy_usa_restore_updates_live_mirror_only(self):
        self._write_notice("2020-01-01T00:00:00Z")
        applied = legacy_sunset.apply(root=self.root)
        self.assertTrue(applied["ok"], applied["problems"])
        legacy_path = self.root / "playlists" / "countries" / "USA.m3u"
        pinned_path = self.root / "playlists" / "legacy" / "USA.m3u"
        live_path = self.root / "playlists" / "live" / "USA.m3u"
        self.assertTrue(legacy_sunset.is_frozen(legacy_path))
        legacy_before = legacy_path.read_text(encoding="utf-8")
        pinned_before = pinned_path.read_text(encoding="utf-8")
        self.assertEqual(probe._country_playlist_path(self.root, "USA"), live_path)
        restored = self._restore()
        self.assertEqual(restored, {"twosports|USA": self.CANDIDATE_URL})
        legacy_after = legacy_path.read_text(encoding="utf-8")
        live_after = live_path.read_text(encoding="utf-8")
        self.assertEqual(legacy_after, legacy_before)
        self.assertEqual(pinned_path.read_text(encoding="utf-8"), pinned_before)
        self.assertNotIn(self.CANDIDATE_URL, legacy_after)
        self.assertIn(self.CANDIDATE_URL, live_after)
        self.assertIn("# USA working channels (2)", live_after)
        self.assertFalse(legacy_sunset.is_notice_entry_text(live_after))
        readme = (self.root / "playlists" / "countries" / "README.md").read_text(encoding="utf-8")
        self.assertIn("| USA | 2 |", readme)


if __name__ == "__main__":
    unittest.main()
