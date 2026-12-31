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
        # The current-version surfaces moved to 1.1.34 and are pinned by
        # test_release_1134.py. The prepared app target may be ahead of the
        # published release; version_sync.check validates the published copy.
        current = release_version.current_version()
        self.assertGreaterEqual(
            release_version.compare_versions(current, version_sync.PUBLISHED_VERSION), 0
        )
        self.assertGreaterEqual(
            release_version.compare_versions(current, version_sync.SITE_VERSION), 0
        )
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

    # The "one release behind" notice and the current-release surface checks
    # moved to tests/test_release_1134.py with the 1.1.34 cut.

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
        # These are the heights card-heights.spec.cjs measures against the
        # built stylesheet; the older text-block arithmetic was too generous
        # once the card line heights settled.
        self.assertIn(".channel-card {\n  content-visibility: auto;\n  contain-intrinsic-size: auto 176px;", css)
        self.assertIn(".category-card {\n  content-visibility: auto;\n  contain-intrinsic-size: auto 63px;", css)
        self.assertIn(".guide-channel {\n  content-visibility: auto;\n  contain-intrinsic-size: auto 53px;", css)
        # Rows with a live progress bar draw 12px more than the rest.
        self.assertIn(".guide-channel.has-now {\n  contain-intrinsic-size: auto 65px;\n}", css)
        self.assertIn('guide-channel${now ? " has-now" : ""}', text("web/src/app.js"))
        # The ≤680px layout shrinks the same cards, so the estimate follows it.
        mobile = css.split("@media (max-width: 680px)")[-1]
        self.assertIn("contain-intrinsic-size: auto 157px;", mobile)
        self.assertIn("contain-intrinsic-size: auto 68px;", mobile)
        self.assertIn("contain-intrinsic-size: auto 48px;", mobile)
        self.assertIn("contain-intrinsic-size: auto 60px;", mobile)
        self.assertNotIn("contain-intrinsic-size: auto 130px;", css)
        # The retired Movies tab's rules went with the tab.
        for selector in (".movie-card {", ".movie-grid {", ".movie-poster {", ".movie-kind {"):
            self.assertNotIn(selector, css)

    def test_the_seasonal_loading_screen_code_is_gone(self):
        # 1.1.49 removes the temporary look; the calm dark loading screen
        # (gradient, tagline, gold progress bar) stays.
        components = text("android/app/src/main/kotlin/com/premiumtv/app/ui/Components.kt")
        self.assertNotIn("christmas", components.lower())
        self.assertNotIn("Season’s greetings", components)
        self.assertNotIn("Season's greetings", components)
        theme = text("android/app/src/main/kotlin/com/premiumtv/app/ui/Theme.kt")
        self.assertNotIn("christmasSeason", theme)
        self.assertIn('text = "Good TV, quietly ready."', components)
        self.assertIn("fillMaxWidth(fraction)", components)


if __name__ == "__main__":
    unittest.main()
