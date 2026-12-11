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
            self.assertEqual(status["sources"], {"total": 0, "counts": {}, "detail": {}})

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


if __name__ == "__main__":
    unittest.main()
