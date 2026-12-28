"""Offline tests for scripts/fold_published_singletons.py."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import fold_published_singletons as fold  # noqa: E402
import scraper  # noqa: E402

COUNTRY_PLAYLIST = """#EXTM3U x-tvg-url="https://example.test/Fixture.xml"
# Fixture working channels (5) - updated 2026-12-20 21:28 UTC (test)
#EXTINF:-1 tvg-id="a" group-title="Animals" tvg-country="US",Pet Collective
https://stream.example/pet.m3u8
#EXTINF:-1 tvg-id="b" group-title="Movies" tvg-country="US",Solo Movie
https://stream.example/movie.m3u8
#EXTINF:-1 tvg-id="c" group-title="Unknown Rail" tvg-country="US",Mystery Box
https://stream.example/mystery.m3u8
#EXTINF:-1 tvg-id="d" group-title="Documentary" tvg-country="US",Nature One
https://stream.example/nature1.m3u8
#EXTINF:-1 tvg-id="e" group-title="Documentary" tvg-country="US",Nature Two
https://stream.example/nature2.m3u8
"""

AE_PLAYLIST = """#EXTM3U
# A&E and A+E Networks working channels (4) - updated 2026-12-20 21:28 UTC (test)
#EXTINF:-1 tvg-id="ae1" group-title="A&E Networks",A&E One
https://stream.example/ae1.m3u8
#EXTINF:-1 tvg-id="ae2" group-title="A&E Networks",A&E Two
https://stream.example/ae2.m3u8
#EXTINF:-1 tvg-id="sp1" group-title="Sports",Sport One
https://stream.example/sport1.m3u8
#EXTINF:-1 tvg-id="sp2" group-title="Sports",Sport Two
https://stream.example/sport2.m3u8
#EXTINF:-1 tvg-id="bowl" group-title="Bowling",Bowling TV
https://stream.example/bowl.m3u8
"""


class FoldPublishedSingletonsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.country = self.root / "Fixture.m3u"
        self.country.write_text(COUNTRY_PLAYLIST, encoding="utf-8")
        self.ae = self.root / "AE_Channels.m3u"
        self.ae.write_text(AE_PLAYLIST, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def channels(self, path):
        channels, _ = scraper.parse_m3u(path.read_text(encoding="utf-8"), path.stem)
        return channels

    def test_country_file_folds_with_the_shared_rule_and_keeps_header_title(self):
        report = fold.fold_file(self.country)
        self.assertTrue(report["changed"])
        self.assertCountEqual(report["moves"], [("Animals", "Documentary"),
                                                ("Unknown Rail", "Other")])
        text = self.country.read_text(encoding="utf-8")
        lines = text.splitlines()
        self.assertEqual(lines[0], '#EXTM3U x-tvg-url="https://example.test/Fixture.xml"')
        self.assertEqual(lines[1],
                         "# Fixture working channels (5) - updated 2026-12-20 21:28 UTC (test)")
        channels = self.channels(self.country)
        self.assertEqual(len(channels), 5)
        groups = {channel.name: channel.attrs["group-title"] for channel in channels}
        self.assertEqual(groups["Pet Collective"], "Documentary")
        self.assertEqual(groups["Mystery Box"], "Other")
        # A curated shelf with one channel stays deliberate.
        self.assertEqual(groups["Solo Movie"], "Movies")
        # The file is in canonical order after the fold.
        self.assertEqual([c.attrs["group-title"] for c in channels],
                         ["Documentary", "Documentary", "Documentary", "Movies", "Other"])

    def test_ae_file_folds_mapped_singletons_to_an_existing_parent(self):
        report = fold.fold_file(self.ae)
        self.assertTrue(report["changed"])
        self.assertEqual(report["moves"], [("Bowling", "Sports")])
        lines = self.ae.read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], "#EXTM3U")
        self.assertEqual(lines[1],
                         "# A&E and A+E Networks working channels (4) - updated 2026-12-20 21:28 UTC (test)")
        channels = self.channels(self.ae)
        self.assertEqual(len(channels), 5)
        self.assertEqual(sum(1 for c in channels if c.attrs["group-title"] == "Sports"), 3)

    def test_check_mode_reports_stale_then_clean_without_writing(self):
        before = self.country.read_text(encoding="utf-8")
        code = fold.main(["--check", str(self.country)])
        self.assertEqual(code, 1)
        self.assertEqual(self.country.read_text(encoding="utf-8"), before)
        code = fold.main([str(self.country)])
        self.assertEqual(code, 0)
        after = self.country.read_text(encoding="utf-8")
        self.assertNotEqual(before, after)
        self.assertEqual(fold.main(["--check", str(self.country)]), 0)
        self.assertEqual(self.country.read_text(encoding="utf-8"), after)

    def test_a_folded_file_is_unchanged_on_a_second_run(self):
        fold.fold_file(self.country)
        before = self.country.read_text(encoding="utf-8")
        report = fold.fold_file(self.country)
        self.assertFalse(report["changed"])
        self.assertEqual(report["moves"], [])
        self.assertEqual(self.country.read_text(encoding="utf-8"), before)

    def test_default_targets_are_ae_priority_and_countries_not_the_live_usa_mirror(self):
        (self.root / "countries").mkdir()
        (self.root / "live").mkdir()
        (self.root / "AE_Channels.m3u").write_text(AE_PLAYLIST, encoding="utf-8")
        (self.root / "Priority_Channels.m3u").write_text(AE_PLAYLIST, encoding="utf-8")
        (self.root / "countries" / "Ajax.m3u").write_text(COUNTRY_PLAYLIST, encoding="utf-8")
        (self.root / "live" / "USA.m3u").write_text(COUNTRY_PLAYLIST, encoding="utf-8")
        targets = fold.default_playlists(self.root)
        self.assertEqual([path.name for path in targets],
                         ["AE_Channels.m3u", "Priority_Channels.m3u", "Ajax.m3u"])

    def test_the_priority_playlist_folds_with_the_shared_structural_rule(self):
        priority = self.root / "Priority_Channels.m3u"
        priority.write_text(AE_PLAYLIST, encoding="utf-8")
        report = fold.fold_file(priority)
        self.assertTrue(report["changed"])
        self.assertEqual(report["moves"], [("Bowling", "Sports")])
        channels = self.channels(priority)
        self.assertEqual(len(channels), 5)
        self.assertEqual(sum(1 for c in channels if c.attrs["group-title"] == "Sports"), 3)

    def test_the_repository_derived_playlists_need_only_the_lone_other_backups_fold(self):
        # Checked-in playlists can lag behind a new structural fold until the
        # next scrape. Only the lone Other Backups move may wait for that
        # refresh; every other stale playlist still needs the offline tool.
        for path in fold.default_playlists():
            text = path.read_text(encoding="utf-8", errors="replace")
            folded, moves = fold.fold_text(text, path)
            if not moves:
                continue
            self.assertTrue(
                all(src == "Other Backups" and dst.endswith(" Backups")
                    and dst != "Other Backups" for src, dst in moves),
                f"{fold.relative(path)}: {moves}")
            _, remaining = fold.fold_text(folded, path)
            self.assertEqual([], remaining,
                             f"{fold.relative(path)} still needs folds")


if __name__ == "__main__":
    unittest.main()
