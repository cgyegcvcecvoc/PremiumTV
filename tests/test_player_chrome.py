"""One control layer over the full-screen picture, and no permanent Back text.

Two problems of the same kind, fixed together:

* Media3's built-in controller and the Compose chrome were both enabled on the
  big screen, so a pressed key could raise Media3's play/pause and scrubber on
  top of the Compose row - two sets of controls over one stream.
* The Back instruction was painted along the bottom of the picture for the whole
  session, covering the stream it was describing.

The Compose row is now the only controller (and it carries the play/pause and
VOD skips Media3 used to offer), and Back is described by the on-demand channel
card instead of by permanent text.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAYER = ROOT / "android/app/src/main/kotlin/com/premiumtv/app/ui/PlayerScreen.kt"
GATE = ROOT / "android/tools/smoke_apk.py"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class SingleControlLayerTests(unittest.TestCase):
    def setUp(self):
        self.player = text(PLAYER)

    def chrome_body(self) -> str:
        chrome = self.player.split("private fun BoxScope.BigScreenChrome(", 1)[1]
        return chrome.split("\n}\n", 1)[0]

    def test_media3_has_no_controller_and_the_view_takes_no_focus(self):
        self.assertIn("view.useController = false", self.player)
        self.assertNotIn("view.useController = expanded", self.player)
        # A timeout only matters to a controller that can appear.
        self.assertNotIn("controllerShowTimeoutMs", self.player)
        # With the controller disabled the view has nothing to focus; leaving it
        # focusable would swallow the DPAD presses the Compose row needs.
        self.assertIn("view.isFocusable = false", self.player)

    def test_the_compose_row_is_the_surviving_transport(self):
        body = self.chrome_body()
        for marker in (
            'FocusButton(if (isPlaying) "❚❚ Pause" else "▶ Play")',
            'FocusButton("↺ 10s")',
            'FocusButton("10s ↻")',
            'FocusButton("ⓘ Info")',
            'FocusButton(if (isMuted) "🔇 Unmute" else "🔊 Mute")',
        ):
            self.assertIn(marker, body)
        # Play/pause is not optional now that Media3's is gone; the dock uses
        # the same words for the same actions.
        self.assertIn("onTogglePlayPause = togglePlayPause", self.player)
        self.assertIn("onSkipByMs = skipByMs", self.player)
        dock = self.player.split("private fun SideTransportBar(", 1)[1]
        self.assertIn('if (isPlaying) "❚❚ Pause" else "▶ Play"', dock)

    def test_no_permanent_text_sits_on_the_picture(self):
        body = self.chrome_body()
        self.assertNotIn("Press Back", self.player)
        self.assertNotIn("Alignment.BottomStart", body)
        # What remains in the chrome is the card, the notices and the controls;
        # the only always-on text is on the buttons themselves.
        self.assertIn("if (infoVisible) {", body)
        self.assertIn("if (errorMessage != null) {", body)

    def test_back_is_handled_on_the_key_path_before_focus_can_spend_it(self):
        # On Android TV the focused control takes the Back key first and Compose
        # clears that focus with it, so a lone BackHandler made the viewer press
        # Back twice - once to drop the focus off ⓘ Info, once to tuck the
        # picture. The player now takes Back in its own preview handler and
        # consumes both halves, so the ladder runs once, from the key path.
        handler = self.player.split(".onPreviewKeyEvent { event ->", 1)[1]
        handler = handler.split("if (event.type == KeyEventType.KeyDown) recallInfo()", 1)[0]
        self.assertIn("native.keyCode == NativeKey.KEYCODE_BACK", handler)
        self.assertLess(handler.index("NativeKey.KEYCODE_BACK"),
                        handler.index("if (!expanded) return@onPreviewKeyEvent false"))
        self.assertIn("if (event.type == KeyEventType.KeyUp) handleBack()", handler)
        self.assertIn("return@onPreviewKeyEvent true", handler)
        # The dispatcher keeps the ladder for a Back that is not a key event.
        self.assertIn("BackHandler(enabled = true) { handleBack() }", self.player)
        # One ladder, not two copies of it.
        self.assertEqual(self.player.count("fun handleBack() {"), 1)
        self.assertEqual(self.player.count("else if (expanded) onMinimize() else onClose()"), 1)

    def test_back_stays_discoverable_in_the_card(self):
        card = self.player.split("private fun ChannelInfoCard(", 1)[1]
        self.assertIn(
            'text = "Back tucks this into the side player · it keeps playing"', card)
        # The card is recallable, so the instruction can be read again at will.
        self.assertIn("onRecallInfo = { recallInfo() }", self.player)
        self.assertIn("event.type == KeyEventType.KeyDown) recallInfo()", self.player)


class SmokeGateMarkerTests(unittest.TestCase):
    def test_full_screen_is_marked_by_a_control_that_is_always_there(self):
        gate = text(GATE)
        marker = gate.split("def big_screen_marker(", 1)[1].split("\ndef ", 1)[0]
        self.assertIn('text == "ⓘ Info"', marker)
        self.assertNotIn("Press Back", marker)
        # The dock deliberately has no ⓘ Info, so the marker still separates the
        # two layouts.
        self.assertNotIn('"ⓘ Info"', gate.split("def side_card_marker(", 1)[1].split("\ndef ", 1)[0])


if __name__ == "__main__":
    unittest.main()
