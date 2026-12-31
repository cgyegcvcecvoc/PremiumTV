"""1.1.34 — the Mac guide placeholders and the mid-width web category card.

The 1.1.33 fix corrected the web renderer only. The macOS renderer still owned
one `contain-intrinsic-size: auto 140px` for three different layouts, and a
guide row reserved about 166px for roughly 98px of card. The web category
card also needed its own value between 681 and 1200 pixels, where the padding
grows but the minimum height does not.
"""

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


class Release1134Tests(unittest.TestCase):
    def test_the_release_is_synced_across_every_surface(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        self.assertEqual(release_version.android_version_code("1.1.34"), 101_340_000)
        # The current-version surfaces moved to 1.1.35 and are pinned by
        # test_release_1135.py. The prepared app target may be ahead of the
        # published release; version_sync.check validates the published copy.
        current = release_version.current_version()
        self.assertGreaterEqual(
            release_version.compare_versions(current, version_sync.PUBLISHED_VERSION), 0
        )
        self.assertGreaterEqual(
            release_version.compare_versions(current, version_sync.SITE_VERSION), 0
        )
        self.assertEqual(version_sync.check(), [])

        notes = text("release-notes-1.1.34.md")
        self.assertTrue(notes.startswith("# PremiumTV 1.1.34 — Holiday polish"))
        self.assertIn("versionCode `101340000`", notes)
        self.assertIn("## 2026-12-02 — Version 1.1.34", text("CHANGELOG.md"))

    def test_the_notes_follow_the_short_notes_rule(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "new_version.py"),
             "--check-notes", "1.1.34"],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    # The "one release behind" notice and the current-release surface checks
    # moved to tests/test_release_1135.py with the 1.1.35 cut.

    def test_the_mac_renderer_reserves_each_cards_inner_height(self):
        css = text("macos/app/src/renderer/app.css")
        # contain-intrinsic-size is an inner size: padding/border add on top.
        self.assertIn(".card { content-visibility: auto; contain-intrinsic-size: auto 108px; }", css)
        self.assertIn(".guide-row { content-visibility: auto; contain-intrinsic-size: auto 61px; }", css)
        self.assertIn(".guide-row.has-now { contain-intrinsic-size: auto 72px; }", css)
        self.assertNotIn("contain-intrinsic-size: auto 140px", css)
        self.assertNotIn(".card, .guide-row, .event-card", css)
        self.assertIn("row.current ? 'guide-row has-now' : 'guide-row'",
                      text("macos/app/src/renderer/app.js"))

    def test_web_category_cards_keep_the_mid_width_height(self):
        css = text("web/src/style.css")
        self.assertIn("@media (max-width: 1200px) and (min-width: 681px) {", css)
        self.assertIn(
            "  .category-card {\n"
            "    contain-intrinsic-size: auto 69px;\n"
            "  }",
            css,
        )
