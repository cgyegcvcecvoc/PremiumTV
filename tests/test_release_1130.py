"""1.1.30: channel surfing in the full-screen player.

Before this release the picture was a dead end: a remote's CH+ / CH- keys did
nothing, and its number keys were ignored, so changing channel meant leaving
the stream, finding a card and pressing OK. Now CH+ / CH- walk the list the
viewer was browsing, digits tune through the browser's own tuner, and the
information card confirms every change.

These tests pin the wiring the Kotlin unit tests cannot see: which key codes
the player claims, that it reuses the one tuner instead of growing a second,
that the browsed list actually reaches it, and that the release is complete.
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UI = ROOT / "android/app/src/main/kotlin/com/premiumtv/app/ui"
PLAYER = UI / "PlayerScreen.kt"
HOME = UI / "HomeScreen.kt"
APPROOT = UI / "AppRoot.kt"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Version1130Tests(unittest.TestCase):
    def test_the_release_is_synced_across_every_surface(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        self.assertEqual(release_version.android_version_code("1.1.30"), 101_300_000)
        self.assertEqual(release_version.compare_versions("1.1.30", "1.1.29"), 1)
        self.assertEqual(version_sync.check(), [])
        # The published surfaces move on with each release; this one keeps its
        # notes and its changelog entry in the record.

        notes = text(ROOT / "release-notes-1.1.30.md")
        self.assertTrue(notes.startswith("# PremiumTV 1.1.30 — Channel surfing"))
        self.assertIn("versionCode `101300000`", notes)
        self.assertIn("CH+ and CH−", notes)
        self.assertIn("## 2026-11-29 — Version 1.1.30", text(ROOT / "CHANGELOG.md"))

    def test_the_notes_follow_the_short_notes_rule(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "new_version.py"),
             "--check-notes", "1.1.30"],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_the_update_notice_follows_the_published_version(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        notice = json.loads(text(ROOT / "app-update-notice.json"))
        rules = {rule["id"]: rule for rule in notice["rules"]}
        sunset = rules["update-below-newest"]
        # Exactly one release behind gets the popup; Settings updates without it.
        self.assertEqual(release_version.compare_versions(
            sunset["max_version"], version_sync.PUBLISHED_VERSION), -1)
        self.assertIn(version_sync.PUBLISHED_VERSION, sunset["surprise"])


class PlayerKeyTests(unittest.TestCase):
    def setUp(self):
        self.player = text(PLAYER)

    def test_channel_keys_walk_the_browsed_list(self):
        self.assertIn("NativeKey.KEYCODE_CHANNEL_UP -> if (surf(1))", self.player)
        self.assertIn("NativeKey.KEYCODE_CHANNEL_DOWN -> if (surf(-1))", self.player)
        self.assertIn("channelSurfTarget(surfChannels, channel.url, delta)", self.player)
        # The keys are consumed, so they cannot also click a focused button.
        self.assertIn("return@onPreviewKeyEvent true", self.player)
        self.assertIn("import android.view.KeyEvent as NativeKey", self.player)

    def test_digits_use_the_one_tuner_and_the_shared_overlay(self):
        self.assertIn("channelNumberCharacterForKey(native.keyCode)", self.player)
        self.assertIn("findChannelByNumber(surfChannels, entered)", self.player)
        self.assertIn("CHANNEL_NUMBER_ENTRY_DELAY_MS", self.player)
        self.assertIn("CHANNEL_NUMBER_MAX_DIGITS", self.player)
        self.assertIn("ChannelNumberOverlay(", self.player)
        # One implementation, shared with the browser: no second lookup, no
        # second overlay.
        definitions = [
            path for path in (ROOT / "android/app/src/main/kotlin").rglob("*.kt")
            if "fun findChannelByNumber(" in text(path)
        ]
        self.assertEqual([path.name for path in definitions], ["ChannelNumberTuner.kt"])
        overlays = [
            path for path in (ROOT / "android/app/src/main/kotlin").rglob("*.kt")
            if "fun ChannelNumberOverlay(" in text(path)
        ]
        self.assertEqual([path.name for path in overlays], ["ChannelNumberOverlay.kt"])
        self.assertIn("ChannelNumberOverlay(", text(HOME))
        self.assertIn("ChannelNumberOverlay(", self.player)

    def test_ok_tunes_now_and_navigation_cancels_the_entry(self):
        self.assertIn("NativeKey.KEYCODE_NUMPAD_ENTER", self.player)
        self.assertIn("tuneToChannelNumber(numberEntry)", self.player)
        self.assertIn("if (navigationKey) numberEntry = \"\"", self.player)
        # Back cancels half-typed digits before it closes anything, on both
        # paths that can deliver it.
        back = self.player.split("fun handleBack() {", 1)[1].split("\n    }", 1)[0]
        self.assertLess(back.index("numberEntry.isNotBlank()"), back.index("onMinimize()"))
        self.assertIn("BackHandler(enabled = true) { handleBack() }", self.player)

    def test_the_card_confirms_a_change_and_failures_do_not_claim_one(self):
        self.assertIn('"No channel ${entered.trim()}"', self.player)
        self.assertIn('"Already on ${entered.trim()}"', self.player)
        self.assertIn('"Tuning to ${entered.trim()} · ${target.name}"', self.player)
        # The card has always been keyed to the channel, so a new channel shows
        # it again; surfing must not disable that.
        self.assertIn("var infoVisible by remember(channel.url) { mutableStateOf(true) }",
                      self.player)

    def test_the_full_screen_player_owns_the_remote_focus(self):
        self.assertIn("val playerFocus = remember { FocusRequester() }", self.player)
        self.assertIn(".focusRequester(playerFocus)", self.player)
        # requestFocus() throws when the node is not attached yet (1.1.17).
        self.assertIn("playerFocus.requestFocusSafely()", self.player)
        # Requested only when the picture is full screen: the dock must leave
        # the browser's focus alone.
        effect = self.player.split("LaunchedEffect(expanded, channel.url) {", 1)[1]
        self.assertIn("if (expanded)", effect.split("}", 1)[0])
        # And only the full-screen root is a focus target at all: a focusable
        # root in the dock is a control-less D-pad stop (no ring, OK does
        # nothing) between the browser and the dock's own controls.
        self.assertIn(".then(if (expanded) Modifier.focusable() else Modifier)", self.player)


class SurfListPlumbingTests(unittest.TestCase):
    def test_the_browsed_list_reaches_the_player(self):
        home = text(HOME)
        self.assertIn("onBrowsingChannels: (List<Channel>) -> Unit = {},", home)
        self.assertIn("LaunchedEffect(visible) { onBrowsingChannels(visible) }", home)
        self.assertIn("LaunchedEffect(found) { onBrowsingChannels(found) }", home)

        app = text(APPROOT)
        self.assertIn("var browsingChannels by remember", app)
        self.assertIn("onBrowsingChannels = { browsingChannels = it }", app)
        self.assertIn(
            "surfChannels = browsingChannels.ifEmpty { current.library.channels }", app)
        self.assertIn("onSurf = { next ->", app)

    def test_surfing_replaces_the_channel_without_changing_the_layout(self):
        app = text(APPROOT)
        surf = app.split("onSurf = { next ->", 1)[1].split("},", 1)[0]
        self.assertIn("playing = next to nextServers", surf)
        self.assertIn("shelves.recordRecent(next.url)", surf)
        # full screen stays full screen, the dock stays docked
        self.assertNotIn("sidePlayer", surf)

    def test_the_player_declares_the_surfing_parameters_with_defaults(self):
        player = text(PLAYER)
        self.assertIn("surfChannels: List<Channel> = emptyList(),", player)
        self.assertIn("onSurf: (Channel) -> Unit = {},", player)

    def test_the_surf_rule_has_jvm_tests(self):
        test = text(ROOT / "android/app/src/test/kotlin/com/premiumtv/app/ui/ChannelSurfingTest.kt")
        self.assertIn("channelSurfTarget(", test)
        self.assertIn("the walk wraps at both ends", test)
        self.assertIn("a channel published twice is skipped", test)
        rule = text(UI / "ChannelSurfing.kt")
        self.assertIn("internal fun channelSurfTarget(", rule)
        self.assertIn("Math.floorMod", rule)


class ReleaseCopyTests(unittest.TestCase):
    def test_the_1_1_30_release_stays_in_the_record(self):
        self.assertTrue((ROOT / "release-notes-1.1.30.md").is_file())
        self.assertIn("## 2026-11-29 — Version 1.1.30: Channel surfing",
                      text(ROOT / "CHANGELOG.md"))
        self.assertIn("**1.1.30** (`101300000`)", text(ROOT / "README.md"))


if __name__ == "__main__":
    unittest.main()
