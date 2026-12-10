"""1.1.37 — Surprise me, and no category that holds a single channel.

The release adds one button to every client (a random channel from the shelf on
screen) and finishes the category tidy-up: an inherited label that only ever fit
one stream is folded onto the shelf the channel belongs on, so no published
playlist has a one-channel category a player would spend a rail row on.
"""

from __future__ import annotations

import collections
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GROUP = re.compile(r'group-title="([^"]*)"')
NOTICE_GROUP = "PremiumTV Notice"


def text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def group_counts(rel: str) -> collections.Counter:
    playlist = (ROOT / rel).read_text(encoding="utf-8", errors="replace")
    return collections.Counter(GROUP.findall(playlist))


class Release1137Tests(unittest.TestCase):
    def test_the_release_is_synced_across_every_surface(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        self.assertEqual(release_version.android_version_code("1.1.37"), 101_370_000)
        self.assertEqual(version_sync.PUBLISHED_VERSION, release_version.current_version())
        self.assertEqual(version_sync.SITE_VERSION, release_version.current_version())
        self.assertEqual(version_sync.check(), [])

        notes = text("release-notes-1.1.37.md")
        self.assertTrue(notes.startswith("# PremiumTV 1.1.37 — Surprise me"))
        self.assertIn("versionCode `101370000`", notes)
        self.assertIn("## 2026-12-06 — Version 1.1.37: Surprise me", text("CHANGELOG.md"))

    def test_the_notes_follow_the_short_notes_rule(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "new_version.py"),
             "--check-notes", "1.1.37"],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_no_published_playlist_has_a_one_channel_category(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import categorize  # noqa: E402
        import scraper  # noqa: E402

        # Curated shelves (and their Backups split, e.g. a lone Sports spare in
        # Priority_Channels.m3u), Other and the app notice are exempt by design;
        # every other one-channel group must fold on every published playlist.
        exempt = (
            set(categorize.CURATED_CATEGORIES)
            | {categorize.backup_group(c) for c in categorize.CURATED_CATEGORIES}
            | {categorize.OTHER, NOTICE_GROUP}
        )
        for name in ("playlists/PremiumTV.m3u", "playlists/Priority_Channels.m3u",
                     "playlists/live/USA.m3u", "playlists/countries/USA.m3u"):
            with self.subTest(playlist=name):
                singles = sorted(
                    group for group, count in group_counts(name).items()
                    if count == 1 and group not in exempt
                )
                self.assertEqual([], singles)
                channels, _ = scraper.parse_m3u((ROOT / name).read_text(encoding="utf-8"), name)
                self.assertEqual([], categorize.fold_singleton_groups(channels),
                                 f"{name} still has a foldable singleton")

    def test_the_notice_entry_survives_a_rebuild_unclassified(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import categorize  # noqa: E402
        import scraper  # noqa: E402

        notice = scraper.Channel(
            name="Update PremiumTV",
            url="https://example.test/notice",
            source="test",
            attrs={"group-title": NOTICE_GROUP, "tvg-notice": "app-update"},
        )
        ordered = categorize.build_main_order([notice])
        self.assertEqual(NOTICE_GROUP, ordered[0].attrs["group-title"])
        self.assertTrue(categorize.is_app_notice(ordered[0]))

    def test_every_client_ships_the_surprise_control(self):
        self.assertIn("surpriseChannel", text("web/src/store.js"))
        self.assertIn("surpriseMe", text("web/src/app.js"))
        self.assertIn('id="surprise-button"', text("web/src/index.html"))
        self.assertIn("PremiumSurprise", text("macos/app/src/renderer/surprise.js"))
        self.assertIn('id="surprise"', text("macos/app/src/renderer/index.html"))
        self.assertIn("surpriseChannel", text(
            "android/app/src/main/kotlin/com/premiumtv/app/ui/SurpriseChannel.kt"))
        self.assertIn("Surprise me", text(
            "android/app/src/main/kotlin/com/premiumtv/app/ui/HomeScreen.kt"))

    def test_the_update_notice_moves_one_release_behind(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402

        rules = {rule["id"]: rule for rule in json.loads(text("app-update-notice.json"))["rules"]}
        sunset = rules["update-below-newest"]
        current_text = release_version.current_version()
        current = release_version.parse_version(current_text)
        behind = release_version.parse_version(sunset["max_version"])
        self.assertEqual(current[:2], behind[:2])
        self.assertEqual(current[2] - behind[2], 1)
        self.assertIn(current_text, sunset["surprise"])


if __name__ == "__main__":
    unittest.main()
