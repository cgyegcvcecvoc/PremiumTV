"""1.1.35 — the channel search that folds each channel once, and the README.

The search field filtered the whole library on every keystroke and, inside that
filter, lower-cased three fields of every channel: on the published USA line-up
that is roughly twelve thousand short strings per letter on the thread that also
repaints the grid. Android, macOS and the web player now build the searchable
text once per library load and reuse it, and none of them changed an answer.

The release also fixes a documentation defect the version check could not see:
`android/README.md` still called the shipped bundle a "1.1.6 build target" at
1.1.34, seven minor versions behind the rest of the tree. Both prose surfaces
are pinned below, and `scripts/new_version.py` and `scripts/version_sync.py`
now rewrite and check them.
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def notice_rules():
    return {rule["id"]: rule for rule in json.loads(text("app-update-notice.json"))["rules"]}


class Release1135Tests(unittest.TestCase):
    def test_the_release_is_synced_across_every_surface(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        self.assertEqual(release_version.android_version_code("1.1.35"), 101_350_000)
        # The app target can be prepared one patch before publication.
        current = release_version.current_version()
        self.assertGreaterEqual(
            release_version.compare_versions(current, version_sync.PUBLISHED_VERSION), 0
        )
        self.assertGreaterEqual(
            release_version.compare_versions(current, version_sync.SITE_VERSION), 0
        )
        self.assertEqual(version_sync.check(), [])

        notes = text("release-notes-1.1.35.md")
        self.assertTrue(notes.startswith("# PremiumTV 1.1.35 — Faster library search"))
        self.assertIn("versionCode `101350000`", notes)
        self.assertIn("## 2026-12-03 — Version 1.1.35", text("CHANGELOG.md"))

    def test_the_notes_follow_the_short_notes_rule(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "new_version.py"),
             "--check-notes", "1.1.35"],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_the_update_notice_moves_one_release_behind(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        sunset = notice_rules()["update-below-newest"]
        parts = release_version.parse_version(sunset["max_version"])
        current_text = version_sync.PUBLISHED_VERSION
        current = release_version.parse_version(current_text)
        # must cover every build below the current release and sit exactly one
        # patch behind it (a minor/major bump has no single predecessor)
        self.assertEqual(current[:2], parts[:2])
        self.assertEqual(current[2] - parts[2], 1)
        self.assertIn(current_text, sunset["surprise"])

    def test_the_public_surfaces_name_the_new_release(self):
        # Public download surfaces follow the published release, which can be
        # one patch behind the prepared app build target.
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        current = version_sync.PUBLISHED_VERSION
        code = release_version.android_version_code(current)
        self.assertIn(f"**{current}** (Android `versionCode {code}`)", text("README.md"))
        self.assertIn(f"## Current stable: {current}", text("docs/README.md"))
        self.assertIn(f"Stable {current}", text("hub/static/index.html"))
        self.assertIn(f"releases/download/v{current}/PremiumTV-{current}-debug.apk",
                      text("docs/blocked/index.html"))
        self.assertIn(f"current stable release is **{current}**", text("docs/UPDATES.md"))
        self.assertIn(f"The current stable download is `v{current}`.", text("macos/README.md"))

    def test_the_android_readme_names_the_build_it_ships(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402

        current = release_version.current_version()
        page = text("android/README.md")
        self.assertIn(f"**{current} build target (default)**", page)
        self.assertIn(f"The {current} build opens on categories", page)
        # The defect this release documents: the page claimed the shipped
        # bundle was 1.1.6 while every machine-read surface said 1.1.34.
        self.assertNotIn("1.1.6 build target", page)
        self.assertNotIn("The 1.1.6 build opens on categories", page)

        new_version = text("scripts/new_version.py")
        version_sync = text("scripts/version_sync.py")
        self.assertIn('f"**{old} build target (default)**"', new_version)
        self.assertIn('f"The {old} build opens on categories"', new_version)
        self.assertIn('f"**{version} build target (default)**"', version_sync)
        self.assertIn('f"The {version} build opens on categories"', version_sync)

    def test_android_folds_each_channels_text_once_per_library(self):
        search = text("android/app/src/main/kotlin/com/premiumtv/app/ui/LibrarySearch.kt")
        home = text("android/app/src/main/kotlin/com/premiumtv/app/ui/HomeScreen.kt")
        self.assertIn("internal class LibrarySearchIndex(channels: List<Channel>)", search)
        # Joined with a newline: a query can never be stitched together out of
        # the end of one field and the start of the next.
        self.assertIn('joinToString("\\n").lowercase()', search)
        self.assertIn("remember(library.channels) { LibrarySearchIndex(library.channels) }", home)
        # The per-keystroke lower-casing is gone from the browser screen.
        self.assertNotIn("channel.name.lowercase().contains(needle)", home)
        self.assertNotIn("channel.group.lowercase().contains(needle)", home)

        test = text("android/app/src/test/kotlin/com/premiumtv/app/ui/LibrarySearchTest.kt")
        self.assertIn("class LibrarySearchTest", test)
        self.assertIn("a query can never span two fields", test)

    def test_the_web_player_indexes_its_search(self):
        store = text("web/src/store.js")
        app = text("web/src/app.js")
        self.assertIn("function searchableText(channel)", store)
        self.assertIn("function searchIndex(channels)", store)
        self.assertIn("searchIndex,", store)
        self.assertIn("channelSearch = S.searchIndex([]);", app)
        self.assertIn("channelSearch = S.searchIndex(channels);", app)
        self.assertIn("S.searchIndex", app)
        # The renderer no longer re-folds every channel on each keystroke, and
        # the indexed answer is checked against the old one in the unit tests.
        self.assertNotIn("channels.filter((c) => S.matches(c, state.query))", app)
        self.assertIn("channelSearch.matches(c, state.query)", app)
        test = text("web/test/store.test.cjs")
        self.assertIn("the search index answers exactly what matches() answers", test)

    def test_the_mac_renderer_folds_each_channel_once(self):
        js = text("macos/app/src/renderer/app.js")
        self.assertIn("const searchableTexts = new WeakMap();", js)
        self.assertIn("function channelMatchesQuery(channel, needle)", js)
        self.assertIn("const needle = foldedQuery();", js)
        self.assertIn("return channelMatchesQuery(channel, needle);", js)
        self.assertNotIn("(channel.country || '').toLowerCase().includes(query)", js)
        test = text("macos/app/test/renderer.test.js")
        self.assertIn("the channel search folds each channel once", test)

    def test_the_card_heights_are_kept_and_the_christmas_look_is_gone(self):
        # 1.1.35 changes search only: the card heights from 1.1.33/1.1.34 stay
        # exactly where they were; 1.1.49 removes the seasonal look from every
        # surface (tests/test_release_1132.py checks the full list).
        css = text("web/src/style.css")
        self.assertNotIn("html.christmas", css)
        self.assertIn("contain-intrinsic-size: auto 69px;", css)
        self.assertIn("contain-intrinsic-size: auto 108px;",
                      text("macos/app/src/renderer/app.css"))
        self.assertNotIn("christmas", text("web/src/app.js").lower())
        self.assertNotIn("christmasSeason",
                         text("android/app/src/main/kotlin/com/premiumtv/app/ui/Theme.kt"))
        self.assertNotIn("month === 11 || (month === 0 && now.getDate() <= 6)",
                         text("web/src/app.js"))


if __name__ == "__main__":
    unittest.main()
