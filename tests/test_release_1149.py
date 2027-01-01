"""1.1.49 — Christmas out, Android themes + XP unlocks in, smoother Android TV.

The release removes the seasonal look from every surface, adds a real Android
theme system (System/Dark/Light modes plus four XP-unlockable theme families),
earns XP for watching live TV, and makes Android TV focus lighter. These tests
pin the acceptance criteria: no Christmas leftovers, no raw hex colours outside
Theme.kt, the catalog and XP policy present and tested, tickers gated on
RESUMED, Coil decoding small RGB_565 logos, and every release surface in sync.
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


SURFACES = [
    "android/app/src/main/kotlin/com/premiumtv/app/ui/Theme.kt",
    "android/app/src/main/kotlin/com/premiumtv/app/ui/Components.kt",
    "web/src/app.js",
    "web/src/style.css",
    "macos/app/src/renderer/app.js",
    "macos/app/src/renderer/app.css",
    "docs/index.html",
    "docs/assets/style.css",
    "hub/static/index.html",
    "hub/static/assets/style.css",
]


class Release1149Tests(unittest.TestCase):
    def test_no_christmas_code_or_copy_remains(self):
        for rel in SURFACES:
            body = text(rel).lower()
            self.assertNotIn("christmas", body, rel)
            self.assertNotIn("holiday-ribbon", body, rel)
            self.assertNotIn("holiday", body, rel)
            self.assertNotIn("season’s greetings", body, rel)
            self.assertNotIn("season's greetings", body, rel)

    def test_theme_store_and_xp_policy_exist(self):
        store = text("android/app/src/main/kotlin/com/premiumtv/app/ui/ThemeStore.kt")
        xp = text("android/app/src/main/kotlin/com/premiumtv/app/data/WatchXp.kt")
        self.assertIn("premiumtv_theme", store)
        self.assertIn('"mode"', store)
        self.assertIn('"theme_id"', store)
        self.assertIn("fun resolveTheme(", store)
        self.assertIn("val THEME_CATALOG", store)
        for theme_id in ("classic", "daylight", "midnight_blue", "emerald", "sunset", "mono"):
            self.assertIn(f'"{theme_id}"', store)
        self.assertIn('"premiumtv_xp"', xp)
        self.assertIn("object XpPolicy", xp)
        self.assertIn("XP_DAILY_CAP", xp)
        self.assertIn("fun unlock(", xp)

    def test_no_raw_hex_colours_outside_theme_kt(self):
        offenders = []
        for path in sorted((ROOT / "android/app/src/main/kotlin").rglob("*.kt")):
            if path.name == "Theme.kt":
                continue
            if "Color(0x" in path.read_text(encoding="utf-8"):
                offenders.append(str(path.relative_to(ROOT)))
        self.assertEqual(offenders, [])

    def test_light_palette_and_theme_local_exist(self):
        theme = text("android/app/src/main/kotlin/com/premiumtv/app/ui/Theme.kt")
        self.assertIn("data class TvPalette(", theme)
        self.assertIn("val DarkPalette =", theme)
        self.assertIn("val LightPalette =", theme)
        self.assertIn("val LocalTvPalette =", theme)
        self.assertIn("fun PremiumTvTheme(", theme)
        for name in (
            "background",
            "surface",
            "surfaceVariant",
            "cardBackground",
            "cardBackgroundFocused",
            "mutedText",
            "panelStroke",
            "gold",
            "goldDim",
            "liveRed",
            "focusRing",
            "onBackground",
            "onSurface",
            "outline",
            "error",
        ):
            self.assertIn(f"val {name}:", theme)

    def test_xp_unit_tests_cover_the_policy(self):
        test = text("android/app/src/test/kotlin/com/premiumtv/app/data/WatchXpTest.kt")
        self.assertIn("class WatchXpTest", test)
        for needle in ("15", "14", "remainder", "daily cap", "deducts", "refuses"):
            self.assertIn(needle.lower(), test.lower())

    def test_player_ticks_xp_and_theme_screen_exists(self):
        player = text("android/app/src/main/kotlin/com/premiumtv/app/ui/PlayerScreen.kt")
        self.assertIn("onWatchSecond", player)
        self.assertIn("delay(1_000L)", player)
        self.assertIn("＋", player)
        screen = text("android/app/src/main/kotlin/com/premiumtv/app/ui/ThemeScreen.kt")
        self.assertIn("fun ThemeScreen(", screen)
        self.assertIn("🔒", screen)
        self.assertIn("Need ", screen)
        home = text("android/app/src/main/kotlin/com/premiumtv/app/ui/HomeScreen.kt")
        self.assertIn('"Themes"', home)
        self.assertIn("ThemeScreen(", home)

    def test_tickers_are_gated_on_resumed_and_coil_is_light(self):
        lifecycle = text("android/app/src/main/kotlin/com/premiumtv/app/ui/Lifecycle.kt")
        self.assertIn("Lifecycle.State.RESUMED", lifecycle)
        app = text("android/app/src/main/kotlin/com/premiumtv/app/ui/AppRoot.kt")
        self.assertIn("rememberLifecycleResumed()", app)
        home = text("android/app/src/main/kotlin/com/premiumtv/app/ui/HomeScreen.kt")
        self.assertIn("if (!resumed) return@LaunchedEffect", home)
        coil = text("android/app/src/main/kotlin/com/premiumtv/app/PremiumTvApplication.kt")
        self.assertIn("RGB_565", coil)
        self.assertIn("maxSizePercent(0.25", coil)
        logo = text("android/app/src/main/kotlin/com/premiumtv/app/ui/ChannelLogo.kt")
        self.assertIn("crossfade(false)", logo)
        self.assertIn("size(LOGO_DECODE_PX)", logo)

    def test_release_surfaces_are_synced(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        # Keep this release's historical notes pinned. The app target may be
        # prepared one patch ahead while the published copy remains 1.1.49.
        release = "1.1.49"
        current = release_version.current_version()
        self.assertGreaterEqual(release_version.compare_versions(current, release), 0)
        self.assertEqual(release_version.android_version_code(release), 101_490_000)
        self.assertGreaterEqual(
            release_version.compare_versions(current, version_sync.PUBLISHED_VERSION), 0
        )
        self.assertGreaterEqual(
            release_version.compare_versions(current, version_sync.SITE_VERSION), 0
        )
        self.assertEqual(version_sync.check(), [])
        notes = text(f"release-notes-{release}.md")
        self.assertTrue(notes.startswith(f"# PremiumTV {release} — Themes and XP unlocks"))
        self.assertIn("`101490000`", notes)
        self.assertIn("## 2026-12-31 — Version 1.1.49", text("CHANGELOG.md"))
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "new_version.py"),
             "--check-notes", release],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        notice = {
            rule["id"]: rule
            for rule in json.loads(text("app-update-notice.json"))["rules"]
        }["update-below-newest"]
        published = version_sync.PUBLISHED_VERSION
        parts = release_version.parse_version(published)
        expected = f"{parts[0]}.{parts[1]}.{parts[2] - 1}"
        self.assertEqual(notice["max_version"], expected)
        self.assertIn(published, notice["surprise"])


if __name__ == "__main__":
    unittest.main()
