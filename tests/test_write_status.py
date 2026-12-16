"""Offline tests for the status.json snapshot writer."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import write_status  # noqa: E402


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding="utf-8")


class WriteStatusTests(unittest.TestCase):
    def test_snapshot_combines_report_verify_and_backup_count(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            write_json(out / "report.json", {
                "run_id": "20261210T152550Z-3730",
                "label": "8:17 PM recheck",
                "status": "warning",
                "finished_utc_iso": "2026-12-10T15:35:40Z",
                "published": 4,
                "working": 3,
                "total_unique": 6,
                "sources": {
                    "good": {"status": "ok"},
                    "degraded": {"status": "from_cache"},
                    "broken": {"status": "failed"},
                    "optional-feed": {"status": "not_configured"},
                },
            })
            write_json(out / "checks" / "verify.json", {
                "generated_utc": "2026-12-10T15:37:02Z",
                "totals": {"playlists": 4, "playlists_with_issues": 1},
            })
            (out / "PremiumTV.m3u").write_text(
                "#EXTM3U\n"
                '#EXTINF:-1 group-title="News",News HD\nhttps://example.test/news.m3u8\n'
                '#EXTINF:-1 group-title="News Backups",News HD (Backup 1)\nhttps://example.test/news-b.m3u8\n'
                '#EXTINF:-1 group-title="Sports",Sports HD\nhttps://example.test/sports.m3u8\n'
                '#EXTINF:-1 group-title="Movies",Movies HD (Backup 2)\nhttps://example.test/movies.m3u8\n',
                encoding="utf-8",
            )
            self.assertEqual(write_status.main(["--out", str(out)]), 0)
            status = json.loads((out / "status.json").read_text(encoding="utf-8"))
            self.assertEqual(status["schema_version"], 1)
            self.assertEqual(status["run"], {
                "id": "20261210T152550Z-3730",
                "label": "8:17 PM recheck",
                "status": "warning",
                "finished_utc": "2026-12-10T15:35:40Z",
            })
            self.assertEqual(status["channels"], {
                "published": 4, "working": 3, "unique": 6, "backups": 2,
            })
            self.assertEqual(status["sources"]["total"], 4)
            self.assertEqual(status["sources"]["counts"], {
                "failed": 1, "from_cache": 1, "not_configured": 1, "ok": 1,
            })
            self.assertEqual(status["sources"]["detail"]["broken"], "failed")
            # No counts in this report, so there is no rate to publish.
            self.assertIsNone(status["sources"]["verification"]["good"]["rate"])
            self.assertEqual(status["sources"]["lowest"], [])
            self.assertEqual(status["verify"], {
                "checked_utc": "2026-12-10T15:37:02Z",
                "playlists": 4,
                "with_issues": 1,
                "pass_rate": 0.75,
            })
            self.assertTrue(status["generated_utc"].startswith("20"))

    def test_missing_inputs_yield_an_honest_null_snapshot(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            self.assertEqual(write_status.main(["--out", str(out)]), 0)
            status = json.loads((out / "status.json").read_text(encoding="utf-8"))
            self.assertIsNone(status["run"])
            self.assertIsNone(status["channels"])
            self.assertIsNone(status["verify"])
            self.assertEqual(status["sources"], {
                "total": 0, "counts": {}, "detail": {},
                "verification": {}, "lowest": [],
            })

    def test_a_verify_report_without_playlists_has_a_null_pass_rate(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            write_json(out / "checks" / "verify.json",
                       {"generated_utc": "2026-12-10T15:37:02Z", "totals": {}})
            self.assertEqual(write_status.main(["--out", str(out)]), 0)
            status = json.loads((out / "status.json").read_text(encoding="utf-8"))
            self.assertIsNone(status["verify"]["pass_rate"])

    def test_unreadable_report_fails_loudly(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            (out / "report.json").write_text("{not json", encoding="utf-8")
            self.assertEqual(write_status.main(["--out", str(out)]), 1)
            self.assertFalse((out / "status.json").exists())

    def test_per_source_verification_is_published_with_its_run_id(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            write_json(out / "report.json", {
                "run_id": "20261210T152550Z-3730",
                "status": "warning",
                "sources": {
                    "pluto-us": {"status": "ok", "found": 458, "unique": 458,
                                 "alive": 0, "dead": 0, "unverified": 458},
                    "good": {"status": "ok", "found": 120, "unique": 120,
                             "alive": 100, "dead": 10, "unverified": 10},
                    "tiny": {"status": "ok", "found": 4, "unique": 4,
                             "alive": 0, "dead": 0, "unverified": 4},
                    "off": {"status": "not_configured", "found": 0, "unique": 0,
                            "alive": 0, "dead": 0, "unverified": 0},
                },
            })
            self.assertEqual(write_status.main(["--out", str(out)]), 0)
            sources = json.loads((out / "status.json").read_text(encoding="utf-8"))["sources"]
            self.assertEqual(sources["verification"]["pluto-us"], {
                "run_id": "20261210T152550Z-3730", "entries": 458, "unique": 458,
                "working": 0, "dead": 0, "unverified": 458, "throttled": 0,
                "probed": 458, "rate": 0.0,
            })
            self.assertEqual(sources["verification"]["good"]["rate"], 0.833)
            # A 4-link source is too small to judge, so it is not "the worst".
            self.assertEqual([row["name"] for row in sources["lowest"]],
                             ["pluto-us", "good"])
            self.assertEqual(sources["lowest"][0]["working"], 0)

    def test_throttled_links_are_published_but_never_count_as_probed(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            write_json(out / "report.json", {
                "run_id": "run-1", "status": "warning",
                "sources": {
                    "limited": {"status": "ok", "found": 1471, "unique": 1471,
                                "alive": 470, "dead": 0, "unverified": 1,
                                "throttled": 1000},
                },
            })
            self.assertEqual(write_status.main(["--out", str(out)]), 0)
            block = json.loads((out / "status.json").read_text(
                encoding="utf-8"))["sources"]["verification"]["limited"]
            self.assertEqual(block["throttled"], 1000)
            self.assertEqual(block["probed"], 471)
            self.assertEqual(block["rate"], 0.998)


if __name__ == "__main__":
    unittest.main()
