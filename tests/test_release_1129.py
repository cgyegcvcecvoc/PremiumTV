"""1.1.29: the full-screen channel card is on demand and can be recalled."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAYER = ROOT / "android/app/src/main/kotlin/com/premiumtv/app/ui/PlayerScreen.kt"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class PlayerInfoOverlay1129Tests(unittest.TestCase):
    """The overlay used to be permanent on the big screen, and once it was gone
    nothing in the playing screen could bring it back. These tests pin the three
    parts that make it on demand: the self-hiding timer, the two recall paths
    (any remote key, and the ⓘ Info button), and the split that keeps the card
    away from the error card, the notices and the controls.
    """

    def setUp(self):
        self.player = text(PLAYER)

    def test_the_card_hides_on_its_own_and_a_key_restarts_it(self):
        self.assertIn("private const val INFO_OVERLAY_VISIBLE_MS = 10_000L", self.player)
        self.assertIn(
            "var infoVisible by remember(channel.url) { mutableStateOf(true) }",
            self.player,
        )
        self.assertRegex(
            self.player, r"delay\(INFO_OVERLAY_VISIBLE_MS\)\s*\n\s*infoVisible = false"
        )
        # 1.1.31: a key press recalls through the one helper, which restarts
        # the hide timer instead of leaving its old deadline in place.
        self.assertIn("event.type == KeyEventType.KeyDown) recallInfo()", self.player)
        self.assertIn("import androidx.compose.ui.input.key.onPreviewKeyEvent", self.player)

    def test_the_info_button_recalls_the_card_without_leaving_the_player(self):
        self.assertIn('FocusButton("ⓘ Info") { onRecallInfo() }', self.player)
        # 1.1.31: recall, never toggle. The key press that activates the button
        # has already recalled the card, so a toggle hid what was asked for.
        self.assertIn("onRecallInfo = { recallInfo() }", self.player)
        # One button, one call site: a second one would mean two overlays or a
        # control that toggles nothing the viewer can see.
        self.assertEqual(self.player.count('FocusButton("ⓘ Info")'), 1)
        self.assertEqual(self.player.count("fun BoxScope.BigScreenChrome("), 1)

    def test_the_card_is_its_own_composable_so_notices_and_controls_stay(self):
        chrome = self.player.split("private fun BoxScope.BigScreenChrome(", 1)[1]
        body = chrome.split("\n}\n", 1)[0]
        self.assertIn("if (infoVisible) {\n        ChannelInfoCard(", body)
        # Failure messages, feed-switch notices, buffering and every focusable
        # control must stay outside the card: hiding the card may never hide
        # them, which is the "blocks aspects" half of the bug.
        card = self.player.split("private fun ChannelInfoCard(", 1)[1]
        card_body = card.split("\n}\n", 1)[0]
        for must_stay_out in ("errorMessage", "switchNotice", "buffering", "FocusButton"):
            self.assertNotIn(must_stay_out, card_body)
        # The Back instruction no longer sits on the picture for the whole
        # session; it is the last line of the card, which hides itself.
        self.assertNotIn("Press Back", body)
        self.assertIn(
            'text = "Back tucks this into the side player · it keeps playing"', card_body)
        self.assertIn("if (errorMessage != null) {", body)

    def test_the_card_shows_the_channel_number_and_what_follows(self):
        card = self.player.split("private fun ChannelInfoCard(", 1)[1]
        self.assertIn('"CH $it"', card)
        self.assertIn("upcoming = nextUp(programmes, now)", self.player)
        self.assertIn(
            'text = "Next · ${upcoming.title} · ${formatClock(upcoming.start)}"', card
        )


class Version1129Tests(unittest.TestCase):
    def test_the_release_is_synced_and_its_notes_follow_the_short_rule(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import new_version  # noqa: E402
        import version_sync  # noqa: E402

        self.assertEqual(version_sync.check(), [])
        notes = ROOT / "release-notes-1.1.29.md"
        self.assertEqual(new_version.check_notes(notes), [])
        self.assertIn("# PremiumTV 1.1.29 — Player info on demand", text(notes))
        self.assertIn("## 2026-11-29 — Version 1.1.29", text(ROOT / "CHANGELOG.md"))


if __name__ == "__main__":
    unittest.main()
