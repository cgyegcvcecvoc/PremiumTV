"""1.1.33 — the Holiday polish follow-up, and the 1.1.25 correction.

Three defects from 1.1.32 are pinned here:

* the web loading bar was hidden after the first successful load and never
  shown again, so every later refresh advanced an invisible bar; it was also
  hidden in the same frame as the 100% update, so completion never painted;
* one `contain-intrinsic-size: auto 130px` described three different cards, so
  a long grid's scroll height grew as cards rendered and the scrollbar jumped;
* Android rebuilt a `Calendar` on every composition of the loading screen,
  including each frame of the 220 ms bar animation.

It also pins the 1.1.25 correction: that GitHub release is a pre-release with
no APK and no Mac installer, so this tree keeps no release-notes file claiming
an official 1.1.25 app build. Its Movies note waits in docs/PLANNED-1.2.md for
the 1.2 line, which is deliberately unnamed until that release is cut.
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


class Release1133Tests(unittest.TestCase):
    def test_the_release_is_synced_across_every_surface(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        self.assertEqual(release_version.android_version_code("1.1.33"), 101_330_000)
        self.assertEqual(version_sync.PUBLISHED_VERSION, "1.1.33")
        self.assertEqual(version_sync.SITE_VERSION, "1.1.33")
        self.assertEqual(version_sync.check(), [])

        notes = text("release-notes-1.1.33.md")
        self.assertTrue(notes.startswith("# PremiumTV 1.1.33 — Holiday polish"))
        self.assertIn("versionCode `101330000`", notes)
        self.assertIn("## 2026-12-02 — Version 1.1.33", text("CHANGELOG.md"))

    def test_the_notes_follow_the_short_notes_rule(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "new_version.py"),
             "--check-notes", "1.1.33"],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_the_update_notice_moves_one_release_behind(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402

        sunset = notice_rules()["update-below-newest"]
        self.assertEqual(sunset["max_version"], "1.1.32")
        parts = release_version.parse_version(sunset["max_version"])
        current = release_version.parse_version("1.1.33")
        # must cover every build below the current release and sit exactly one
        # patch behind it (a minor/major bump has no single predecessor)
        self.assertEqual(current[:2], parts[:2])
        self.assertEqual(current[2] - parts[2], 1)
        self.assertIn("1.1.33", sunset["surprise"])

    def test_the_public_surfaces_name_the_new_release(self):
        self.assertIn("**1.1.33** (Android `versionCode 101330000`)", text("README.md"))
        self.assertIn("## Current stable: 1.1.33", text("docs/README.md"))
        self.assertIn("Stable 1.1.33 · Holiday polish", text("hub/static/index.html"))
        self.assertNotIn("v1.1.32/PremiumTV-1.1.33", text("docs/blocked/index.html"))
        self.assertIn("releases/download/v1.1.33/PremiumTV-1.1.33-debug.apk",
                      text("docs/blocked/index.html"))

    def test_125_is_not_an_app_version_any_more(self):
        self.assertFalse((ROOT / "release-notes-1.1.25.md").exists(),
                         "1.1.25 has no installer; it must not have release notes")
        plan = text("docs/PLANNED-1.2.md")
        self.assertIn("no official 1.1.25 app version", plan)
        self.assertIn("Movies & Shows", plan)
        # The note was moved, not renamed into a release that pretends to exist.
        self.assertNotIn("versionCode `101250000`", plan)
        self.assertNotIn("**1.1.25** (`101250000`", text("README.md"))
        for path in ("README.md", "docs/README.md"):
            with self.subTest(path=path):
                self.assertNotIn("release-notes-1.1.25.md", text(path))

    def test_the_web_loading_bar_serves_every_load_and_finishes(self):
        app = text("web/src/app.js")
        # Revealed by progress(), hidden only after the completion frame.
        self.assertIn("bar.hidden = false;", app)
        self.assertIn("function finishProgress(label)", app)
        self.assertIn("finishProgress(navigator.onLine", app)
        self.assertIn("abandonProgress();", app)
        self.assertIn("progressHideTimer = setTimeout", app)
        # The 1.1.32 one-shot hide is gone: nothing hides the bar directly in
        # the success path any more.
        self.assertNotIn('$("library-progress").hidden = true', app)

    def test_content_visibility_uses_each_cards_own_height(self):
        css = text("web/src/style.css")
        # contain-intrinsic-size is an inner size: the card's padding and
        # border are added on top, so these are content heights, not totals.
        self.assertIn(".channel-card {\n  content-visibility: auto;\n  contain-intrinsic-size: auto 184px;", css)
        self.assertIn(".category-card {\n  content-visibility: auto;\n  contain-intrinsic-size: auto 63px;", css)
        self.assertIn(".guide-channel {\n  content-visibility: auto;\n  contain-intrinsic-size: auto 66px;", css)
        # Rows with a live progress bar draw 12px more than the rest.
        self.assertIn(".guide-channel.has-now {\n  contain-intrinsic-size: auto 78px;\n}", css)
        self.assertIn('guide-channel${now ? " has-now" : ""}', text("web/src/app.js"))
        # The ≤680px layout shrinks the same cards, so the estimate follows it.
        mobile = css.split("@media (max-width: 680px)")[-1]
        self.assertIn("contain-intrinsic-size: auto 164px;", mobile)
        self.assertIn("contain-intrinsic-size: auto 76px;", mobile)
        self.assertIn("contain-intrinsic-size: auto 58px;", mobile)
        self.assertIn("contain-intrinsic-size: auto 70px;", mobile)
        self.assertNotIn("contain-intrinsic-size: auto 130px;", css)
        # The retired Movies tab's rules went with the tab.
        for selector in (".movie-card {", ".movie-grid {", ".movie-poster {", ".movie-kind {"):
            self.assertNotIn(selector, css)

    def test_android_reads_the_season_once_per_composition_scope(self):
        components = text("android/app/src/main/kotlin/com/premiumtv/app/ui/Components.kt")
        self.assertIn("val christmas = remember { christmasSeason() }", components)
        self.assertNotIn("val christmas = christmasSeason()", components)
        self.assertIn("private val ChristmasBaubleColors", components)
        self.assertIn("Season’s greetings", components)
        self.assertNotIn('Season\'s greetings', components)


if __name__ == "__main__":
    unittest.main()
