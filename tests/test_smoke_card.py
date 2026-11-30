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

        def press(code, times=1):
            self.presses.extend([code] * times)

        patches = [
            mock.patch.object(self.gate, "key", side_effect=press),
            mock.patch.object(self.gate.time, "sleep", side_effect=self.sleeps.append),
            mock.patch.object(self.gate, "screenshot", side_effect=self.screenshots.append),
            mock.patch.object(self.gate, "progress", side_effect=self.progress.append),
            mock.patch.object(self.gate, "diagnose", side_effect=self.diagnosed.append),
            mock.patch.object(self.gate, "poll_ui", side_effect=self._poll),
        ]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)

    def _poll(self, check, seconds, label=""):
        self.polled.append(label)
        return [label or "seen"]

    WALK_TO_INFO = [
        "KEYCODE_DPAD_UP",
        "KEYCODE_DPAD_LEFT", "KEYCODE_DPAD_LEFT", "KEYCODE_DPAD_LEFT", "KEYCODE_DPAD_LEFT",
        "KEYCODE_DPAD_CENTER",   # pauses: proof the focus reached Play/Pause
        "KEYCODE_DPAD_CENTER",   # resumes
        "KEYCODE_DPAD_RIGHT",    # ⓘ Info is the next control
        "KEYCODE_DPAD_CENTER",   # the remote's OK on the Info button
    ]

    def device(self, *dumps):
        return mock.patch.object(self.gate, "require_ui",
                                 side_effect=[("", nodes) for nodes in dumps])

    def test_ok_on_the_info_button_shows_the_card_and_it_hides_again(self):
        with self.device(PLAYING, WITH_CARD, WITH_CARD, WITH_CARD):
            self.gate.exercise_channel_card("channel 'ACC'")

        self.assertEqual(self.presses, self.WALK_TO_INFO,
                         "the card must be recalled with the remote's OK on ⓘ Info")
        self.assertIn(self.gate.CARD_HIDE_SECONDS - 2, self.sleeps,
                      "the OK must come near the old deadline to prove the restart")
        self.assertIn(self.gate.CARD_RESTART_MARGIN_SECONDS, self.sleeps)
        self.assertEqual(self.polled,
                         ["the card auto-hiding", "the transport row", "play resuming",
                          "the recalled card hiding again"])
        self.assertIn("android-player-info.png", self.screenshots)
        self.assertEqual(self.diagnosed, [])
        self.assertTrue(any(line.startswith("CARD PASS") for line in self.progress))

    def test_a_button_that_hides_the_card_fails_the_gate(self):
        with self.device(PLAYING, WITH_CARD, PLAYING):  # OK left no card on screen
            with self.assertRaises(RuntimeError):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertTrue(any("toggled it off" in line for line in self.diagnosed),
                        self.diagnosed)

    def test_an_ok_that_lands_on_another_control_fails_the_gate(self):
        # Paused instead of recalled: the walk was one control off, and the card
        # would be up from the key press rather than from the button.
        paused = WITH_CARD[:] + [node("▶ Play", focusable="true")]
        with self.device(PLAYING, WITH_CARD, paused):
            with self.assertRaises(RuntimeError):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertTrue(any("another transport control" in line for line in self.diagnosed),
                        self.diagnosed)

    def test_a_card_that_loses_its_ten_seconds_fails_the_gate(self):
        with self.device(PLAYING, WITH_CARD, WITH_CARD, PLAYING):  # recalled, then gone early
            with self.assertRaises(RuntimeError):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertTrue(any("did not restart" in line for line in self.diagnosed),
                        self.diagnosed)

    def test_a_slow_frame_after_the_ok_is_not_read_as_an_expired_clock(self):
        # uiautomator can spend most of the card's ten seconds serialising one
        # frame, so a frame that finishes after the window cannot judge it: the
        # frame that already saw the card eight seconds after the OK is the
        # evidence, and the run must not go red over the emulator's latency.
        clock = iter([100.0, 108.0, 120.0])  # OK, card seen, late frame
        with mock.patch.object(self.gate.time, "monotonic", side_effect=clock):
            with self.device(PLAYING, WITH_CARD, WITH_CARD, PLAYING):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertEqual(self.diagnosed, [])
        self.assertTrue(any("past the card's window" in line for line in self.progress),
                        self.progress)
        self.assertTrue(any(line.startswith("CARD PASS") for line in self.progress))

    def test_up_is_tried_before_down_when_the_row_does_not_take_the_focus(self):
        gate_polls = iter([["hidden"], None, ["seen"], ["seen"], ["seen"]])
        with mock.patch.object(self.gate, "poll_ui", side_effect=lambda *a, **k: next(gate_polls)):
            with self.device(PLAYING, WITH_CARD, WITH_CARD, WITH_CARD):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertEqual(self.presses, [
            "KEYCODE_DPAD_UP",
            "KEYCODE_DPAD_LEFT", "KEYCODE_DPAD_LEFT", "KEYCODE_DPAD_LEFT", "KEYCODE_DPAD_LEFT",
            "KEYCODE_DPAD_CENTER",
            "KEYCODE_DPAD_DOWN",
            "KEYCODE_DPAD_LEFT", "KEYCODE_DPAD_LEFT", "KEYCODE_DPAD_LEFT", "KEYCODE_DPAD_LEFT",
            "KEYCODE_DPAD_CENTER",
            "KEYCODE_DPAD_CENTER",
            "KEYCODE_DPAD_RIGHT",
            "KEYCODE_DPAD_CENTER",
        ])

    def test_a_dead_channel_skips_the_clock_instead_of_failing(self):
        with self.device(DEAD_STREAM):
            self.gate.exercise_channel_card("channel 'ACC'")
        self.assertEqual(self.presses, [])
        self.assertEqual(self.polled, [])
        self.assertTrue(any("skipped" in line for line in self.progress))

    def test_a_feed_that_dies_mid_check_skips_instead_of_failing(self):
        # The error card pins the channel card on purpose, so a dead feed is not
        # a lost ten seconds: the walk has to say so rather than go red.
        died = WITH_CARD + [node("This stream is not playing")]
        with self.device(PLAYING, WITH_CARD, died):
            self.gate.exercise_channel_card("channel 'ACC'")
        self.assertEqual(self.diagnosed, [])
        self.assertTrue(any("stream failed" in line for line in self.progress),
                        self.progress)

    def test_a_feed_that_dies_before_the_ok_never_presses_it(self):
        died = PLAYING + [node("This stream is not playing")]
        with self.device(PLAYING, died):
            self.gate.exercise_channel_card("channel 'ACC'")
        # The walk stopped with the focus on ⓘ Info: the two OKs are the pause
        # probe and its resume, and the third one - the card's recall - never came.
        self.assertEqual(self.presses.count("KEYCODE_DPAD_CENTER"), 2, self.presses)
        self.assertEqual(self.presses[-1], "KEYCODE_DPAD_RIGHT")
        self.assertEqual(self.diagnosed, [])
        self.assertTrue(any("failed before the OK press" in line for line in self.progress),
                        self.progress)


class TransportWalkTests(unittest.TestCase):
    def test_the_walk_proves_the_row_by_pausing(self):
        gate = load_gate()
        presses: list[str] = []
        polls: list[str] = []

        def press(code, times=1):
            presses.extend([code] * times)

        with mock.patch.object(gate, "key", side_effect=press), \
                mock.patch.object(gate, "progress"), \
                mock.patch.object(gate, "poll_ui",
                                  side_effect=lambda check, seconds, label="": polls.append(label) or ["ok"]):
            self.assertTrue(gate.reach_transport_row())
        self.assertEqual(presses[:6], ["KEYCODE_DPAD_UP"] +
                         ["KEYCODE_DPAD_LEFT"] * 4 + ["KEYCODE_DPAD_CENTER"])
        self.assertEqual(polls, ["the transport row", "play resuming"])

    def test_the_walk_fails_when_neither_direction_reaches_the_row(self):
        gate = load_gate()
        with mock.patch.object(gate, "key"), \
                mock.patch.object(gate, "progress"), \
                mock.patch.object(gate, "poll_ui", return_value=None):
            self.assertFalse(gate.reach_transport_row())


class DockBackTests(unittest.TestCase):
    def test_the_glyph_only_dock_still_counts(self):
        # A stream that ran out of servers shrinks the dock's grow button to
        # the bare glyph; the picture is still docked and Back still climbs.
        gate = load_gate()
        self.assertTrue(gate.side_card_marker(["⤢"], []))
        self.assertTrue(gate.side_card_marker(["⤢ Big screen"], []))
        self.assertIsNone(gate.side_card_marker(["3899 channels"], []))

    def test_back_is_retried_and_may_land_straight_in_the_browser(self):
        # The card check leaves a control focused and the feed is switching
        # servers, so a single lost Back must not fail the whole walk - but the
        # gate has to say whether the app saw the key at all, because a key the
        # app never received is the emulator's input, not a player defect.
        gate = GATE_PATH.read_text(encoding="utf-8")
        body = gate.split("def exercise_player_transitions(meta, context):", 1)[1]
        body = body.split("\ndef ", 1)[0]
        self.assertIn("the frame right after Back", body)
        self.assertIn("the app saw the ", body)
        self.assertIn("key (the card was recalled)", body)
        self.assertIn("wait_alive(picture_down", body)
        self.assertIn("browser_back", body)
        self.assertIn("side_card_marker(texts_of(nodes), nodes)", body)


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
        self.assertIn("reach_transport_row()", card)
        self.assertIn("channel_card_marker", card)

    def test_the_card_marker_matches_the_card_only(self):
        gate = load_gate()
        self.assertTrue(gate.channel_card_marker([HINT], []))
        self.assertIsNone(gate.channel_card_marker(["ⓘ Info", "❚❚ Pause"], []))


if __name__ == "__main__":
    unittest.main()
