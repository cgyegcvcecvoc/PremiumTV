"""The emulator gate must press ⓘ Info with the remote, not tap it.

1.1.31 fixed two defects on the full-screen channel card, and neither is
visible to the gate's old habit of tapping a control's centre: a remote's OK
reaches PlayerScreen's preview key handler *before* the focused button, so the
key press recalled the card and the button's toggle hid it again; and a recall
never restarted the ten-second clock, so a card recalled late vanished at once.

`smoke_apk.exercise_channel_card` now walks the remote's focus onto ⓘ Info,
presses OK, and watches the card: it must be there after the press, still there
a few seconds later (the old clock would already have expired), and gone about
ten seconds after it. These tests drive that function against a fake device so
a regression fails here as well as on the emulator; the real key path is proven
by the Android build's smoke gate.
"""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
GATE_PATH = ROOT / "android/tools/smoke_apk.py"


def load_gate():
    spec = importlib.util.spec_from_file_location("smoke_apk_card_test", GATE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def node(text="", focused="false", focusable="false"):
    return {"text": text, "focused": focused, "focusable": focusable}


PLAYING = [node("❚❚ Pause", focusable="true"), node("ⓘ Info", focusable="true")]
WITH_CARD = PLAYING + [node("Back tucks this into the side player · it keeps playing")]
DEAD_STREAM = PLAYING + [node("This stream is not playing")]
HINT = "Back tucks this into the side player · it keeps playing"


class ChannelCardGateTests(unittest.TestCase):
    def setUp(self):
        self.gate = load_gate()
        self.presses: list[str] = []
        self.sleeps: list[float] = []
        self.screenshots: list[str] = []
        self.diagnosed: list[str] = []
        self.progress: list[str] = []
        self.polled: list[str] = []

        patches = [
            mock.patch.object(self.gate, "key", side_effect=self.presses.append),
            mock.patch.object(self.gate.time, "sleep", side_effect=self.sleeps.append),
            mock.patch.object(self.gate, "screenshot", side_effect=self.screenshots.append),
            mock.patch.object(self.gate, "progress", side_effect=self.progress.append),
            mock.patch.object(self.gate, "diagnose", side_effect=self.diagnosed.append),
            mock.patch.object(self.gate, "poll_ui", side_effect=self._poll),
            mock.patch.object(self.gate, "focus_with_remote", return_value=True),
        ]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)

    def _poll(self, check, seconds, label=""):
        self.polled.append(label)
        return ["the card is gone"]

    def device(self, *dumps):
        return mock.patch.object(self.gate, "require_ui",
                                 side_effect=[("", nodes) for nodes in dumps])

    def test_ok_on_the_info_button_shows_the_card_and_it_hides_again(self):
        with self.device(PLAYING, WITH_CARD, WITH_CARD):
            self.gate.exercise_channel_card("channel 'ACC'")

        self.assertEqual(self.presses, ["KEYCODE_DPAD_CENTER"],
                         "the card must be recalled with the remote's OK, not a tap")
        self.assertIn(self.gate.CARD_HIDE_SECONDS - 2, self.sleeps,
                      "the OK must come near the old deadline to prove the restart")
        self.assertIn(self.gate.CARD_RESTART_MARGIN_SECONDS, self.sleeps)
        self.assertEqual(len(self.polled), 2, "watch it hide once, then hide again")
        self.assertIn("android-player-info.png", self.screenshots)
        self.assertEqual(self.diagnosed, [])
        self.assertTrue(any(line.startswith("CARD PASS") for line in self.progress))

    def test_a_button_that_hides_the_card_fails_the_gate(self):
        with self.device(PLAYING, PLAYING):  # OK left no card on screen
            with self.assertRaises(RuntimeError):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertTrue(any("toggled it off" in line for line in self.diagnosed),
                        self.diagnosed)

    def test_a_card_that_loses_its_ten_seconds_fails_the_gate(self):
        with self.device(PLAYING, WITH_CARD, PLAYING):  # recalled, then gone early
            with self.assertRaises(RuntimeError):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertTrue(any("did not restart" in line for line in self.diagnosed),
                        self.diagnosed)

    def test_a_dead_channel_skips_the_clock_instead_of_failing(self):
        with self.device(DEAD_STREAM):
            self.gate.exercise_channel_card("channel 'ACC'")
        self.assertEqual(self.presses, [])
        self.assertEqual(self.polled, [])
        self.assertTrue(any("skipped" in line for line in self.progress))


class RemoteFocusTests(unittest.TestCase):
    def setUp(self):
        self.gate = load_gate()

    def test_the_focused_button_is_read_from_its_label_child(self):
        # Compose focuses the clickable view; its label is the child TextView.
        nodes = [node(focused="true", focusable="true"),
                 node("ⓘ Info"),
                 node(focusable="true")]
        self.assertEqual(self.gate.focused_label(nodes), "ⓘ Info")

    def test_nothing_focused_is_an_empty_label(self):
        self.assertEqual(self.gate.focused_label([node("ⓘ Info")]), "")

    def test_the_walk_enters_a_row_and_steps_right_until_the_button(self):
        dumps = [
            [node(focused="true", focusable="true"), node("❚❚ Pause"), node(focusable="true")],
            [node(focusable="true"), node(focused="true", focusable="true"),
             node("ⓘ Info"), node(focusable="true")],
        ]
        presses: list[str] = []
        with mock.patch.object(self.gate, "key", side_effect=presses.append), \
                mock.patch.object(self.gate, "progress"), \
                mock.patch.object(self.gate, "require_ui",
                                  side_effect=[("", nodes) for nodes in dumps]):
            self.assertTrue(self.gate.focus_with_remote("ⓘ Info"))
        self.assertEqual(presses, ["KEYCODE_DPAD_DOWN", "KEYCODE_DPAD_RIGHT"])


class GateWiringTests(unittest.TestCase):
    def test_the_big_screen_walk_runs_the_card_check_on_the_remote(self):
        gate = GATE_PATH.read_text(encoding="utf-8")
        walk = gate.split("def exercise_player_transitions(meta, context):", 1)[1]
        body = walk.split("\ndef ", 1)[0]
        self.assertIn("exercise_channel_card(context)", body)
        self.assertLess(body.index("exercise_channel_card(context)"),
                        body.index("tucking it back"))
        card = gate.split("def exercise_channel_card(", 1)[1].split("\ndef ", 1)[0]
        self.assertIn('key("KEYCODE_DPAD_CENTER")', card)
        self.assertIn("channel_card_marker", card)

    def test_the_card_marker_matches_the_card_only(self):
        gate = load_gate()
        self.assertTrue(gate.channel_card_marker([HINT], []))
        self.assertIsNone(gate.channel_card_marker(["ⓘ Info", "❚❚ Pause"], []))


if __name__ == "__main__":
    unittest.main()
