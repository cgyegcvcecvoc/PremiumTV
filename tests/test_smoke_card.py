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
DEAD_TITLE = "This stream is not playing"
DEAD_LINE = "All 3 servers for this channel were tried."
DEAD_STREAM = PLAYING + [node(DEAD_TITLE), node(DEAD_LINE)]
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
        if label == "the paused stream":
            return None  # no error card: the normal case for this check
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
        # initial card, just before the OK, right after it, and the margin frame
        with self.device(PLAYING, WITH_CARD, WITH_CARD, WITH_CARD):
            self.gate.exercise_channel_card("channel 'ACC'")

        self.assertEqual(self.presses, self.WALK_TO_INFO,
                         "the card must be recalled with the remote's OK on ⓘ Info")
        self.assertIn(self.gate.CARD_HIDE_SECONDS - 2, self.sleeps,
                      "the OK must come near the old deadline to prove the restart")
        self.assertIn(self.gate.CARD_RESTART_MARGIN_SECONDS, self.sleeps)
        self.assertEqual(self.polled,
                         ["the card auto-hiding", "the transport row", "the paused stream",
                          "play resuming", "the recalled card hiding again"])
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

    def test_a_frame_that_already_saw_the_card_late_is_the_proof(self):
        # A single uiautomator dump can take most of the card's ten seconds on
        # this emulator, so the frame after the OK can be the proof that the
        # clock restarted: no second frame and no extra wait are needed.
        clock = iter([100.0, 108.0])  # the OK, then the card eight seconds later
        with mock.patch.object(self.gate.time, "monotonic", side_effect=clock):
            with self.device(PLAYING, WITH_CARD, WITH_CARD):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertEqual(self.diagnosed, [])
        self.assertNotIn(self.gate.CARD_RESTART_MARGIN_SECONDS, self.sleeps)
        self.assertTrue(any(line.startswith("CARD PASS") for line in self.progress))

    def test_a_quick_frame_then_a_gone_card_inside_the_window_fails_the_gate(self):
        # The frame after the OK came back too fast to prove the restart, and
        # the next frame found no card while the window was still open: the
        # recall did not restart the clock.
        clock = iter([100.0, 101.0, 106.0])
        with mock.patch.object(self.gate.time, "monotonic", side_effect=clock):
            with self.device(PLAYING, WITH_CARD, WITH_CARD, PLAYING):
                with self.assertRaises(RuntimeError):
                    self.gate.exercise_channel_card("channel 'ACC'")
        self.assertTrue(any("did not restart" in line for line in self.diagnosed),
                        self.diagnosed)

    def test_a_frame_that_only_finished_after_the_window_cannot_convict(self):
        # uiautomator can spend the whole ten seconds serialising one frame, and
        # a late frame that finds no card cannot tell the restarted clock from
        # the old one - so it is not evidence and the run is not made red.
        clock = iter([100.0, 101.0, 118.0])
        with mock.patch.object(self.gate.time, "monotonic", side_effect=clock):
            with self.device(PLAYING, WITH_CARD, WITH_CARD, PLAYING):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertEqual(self.diagnosed, [])
        self.assertTrue(any(line.startswith("CARD PASS") for line in self.progress))

    def test_up_is_tried_before_down_when_the_row_does_not_take_the_focus(self):
        gate_polls = iter([["hidden"], None, ["seen"], None, ["seen"], ["seen"]])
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

    def test_a_feed_that_dies_before_the_card_hides_skips_instead_of_failing(self):
        # The error card pins the channel card on purpose, so a stream that dies
        # on its own during the first ten seconds is not a card that lost its
        # clock; the walk must say so rather than go red.
        with mock.patch.object(self.gate, "poll_ui", return_value="dead"):
            with self.device(PLAYING):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertEqual(self.presses, [])
        self.assertTrue(any("failed before the card hid" in line for line in self.progress),
                        self.progress)

    def test_a_feed_that_dies_mid_check_skips_instead_of_failing(self):
        # The error card pins the channel card on purpose, so a dead feed is not
        # a lost ten seconds: the walk has to say so rather than go red.
        died = WITH_CARD + [node(DEAD_TITLE), node(DEAD_LINE)]
        with self.device(PLAYING, WITH_CARD, died):
            self.gate.exercise_channel_card("channel 'ACC'")
        self.assertEqual(self.diagnosed, [])
        self.assertTrue(any("stream failed" in line for line in self.progress),
                        self.progress)

    def test_a_feed_that_dies_while_paused_skips_the_card_instead_of_failing(self):
        # The probe's pause outlived the feed: the error card is up and its
        # "Back to channels" would take the resume OK, so the walk stops there.
        with mock.patch.object(self.gate, "reach_transport_row", return_value="dead"):
            with self.device(WITH_CARD):
                self.gate.exercise_channel_card("channel 'ACC'")
        self.assertEqual(self.presses, [])
        self.assertEqual(self.diagnosed, [])
        self.assertTrue(any("stream died while the remote paused it" in line
                            for line in self.progress), self.progress)

    def test_a_feed_that_dies_before_the_ok_never_presses_it(self):
        died = PLAYING + [node(DEAD_TITLE), node(DEAD_LINE)]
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

        def poll(check, seconds, label=""):
            polls.append(label)
            return None if label == "the paused stream" else ["ok"]

        with mock.patch.object(gate, "key", side_effect=press), \
                mock.patch.object(gate, "progress"), \
                mock.patch.object(gate, "poll_ui", side_effect=poll):
            self.assertTrue(gate.reach_transport_row())
        self.assertEqual(presses[:6], ["KEYCODE_DPAD_UP"] +
                         ["KEYCODE_DPAD_LEFT"] * 4 + ["KEYCODE_DPAD_CENTER"])
        self.assertEqual(polls, ["the transport row", "the paused stream", "play resuming"])

    def test_the_walk_stops_when_the_feed_dies_behind_the_pause(self):
        gate = load_gate()
        presses: list[str] = []

        def poll(check, seconds, label=""):
            texts = ["▶ Play", DEAD_TITLE, DEAD_LINE]
            return check(texts, [node(text) for text in texts])

        with mock.patch.object(gate, "key",
                               side_effect=lambda code, times=1: presses.extend([code] * times)), \
                mock.patch.object(gate, "progress"), \
                mock.patch.object(gate, "poll_ui", side_effect=poll):
            self.assertEqual(gate.reach_transport_row(), "dead")
        # The pause proved the focus; the resume OK never went out, because it
        # would have pressed the error card's own button instead.
        self.assertEqual(presses, ["KEYCODE_DPAD_UP"] +
                         ["KEYCODE_DPAD_LEFT"] * 4 + ["KEYCODE_DPAD_CENTER"])

    def test_a_card_that_appears_after_the_pause_stops_the_resume_ok(self):
        # The sequence the 2026-12-12 run shows: the pause poll proved the
        # focus, the feed died, and the next OK would have pressed the error
        # card's "Back to channels" instead of resuming the stream.
        gate = load_gate()
        presses: list[str] = []

        def poll(check, seconds, label=""):
            texts = (["▶ Play"] if label == "the transport row"
                     else ["▶ Play", DEAD_TITLE, DEAD_LINE] if label == "the paused stream"
                     else ["❚❚ Pause"])
            return check(texts, [node(text) for text in texts])

        with mock.patch.object(gate, "key",
                               side_effect=lambda code, times=1: presses.extend([code] * times)), \
                mock.patch.object(gate, "progress"), \
                mock.patch.object(gate, "poll_ui", side_effect=poll):
            self.assertEqual(gate.reach_transport_row(), "dead")
        self.assertEqual(presses.count("KEYCODE_DPAD_CENTER"), 1,
                         "the pause is the only OK; the resume OK must not go out")

    def test_the_walk_reports_a_feed_that_dies_on_the_resume(self):
        gate = load_gate()
        presses: list[str] = []

        def poll(check, seconds, label=""):
            texts = (["▶ Play"] if label in ("the transport row", "the paused stream")
                     else [DEAD_TITLE, DEAD_LINE])
            return check(texts, [node(text) for text in texts])

        with mock.patch.object(gate, "key",
                               side_effect=lambda code, times=1: presses.extend([code] * times)), \
                mock.patch.object(gate, "progress"), \
                mock.patch.object(gate, "poll_ui", side_effect=poll):
            self.assertEqual(gate.reach_transport_row(), "dead")
        self.assertEqual(presses.count("KEYCODE_DPAD_CENTER"), 2,
                         "the resume OK went out before the feed died")

    def test_the_walk_fails_when_the_resume_does_nothing(self):
        # A pause/resume defect: the pause works, the resume OK changes
        # nothing, and the player shows no error card. That is red - never a
        # dead-feed skip.
        gate = load_gate()
        presses: list[str] = []

        def poll(check, seconds, label=""):
            texts = ["▶ Play"] if label in ("the transport row", "play resuming") else []
            return check(texts, [node(text) for text in texts])

        with mock.patch.object(gate, "key",
                               side_effect=lambda code, times=1: presses.extend([code] * times)), \
                mock.patch.object(gate, "progress"), \
                mock.patch.object(gate, "diagnose") as diagnose, \
                mock.patch.object(gate, "poll_ui", side_effect=poll):
            with self.assertRaises(RuntimeError):
                gate.reach_transport_row()
        diagnose.assert_called_once()
        self.assertEqual(presses.count("KEYCODE_DPAD_CENTER"), 2,
                         "the pause and the resume OK, and no more")

    def test_the_error_title_alone_does_not_stop_the_resume_ok(self):
        # The card is two lines. A frame with the title but without the
        # player's exhausted-walk line is not the card, so it must not excuse
        # the stream: the walk presses resume and judges the result.
        gate = load_gate()
        presses: list[str] = []

        def poll(check, seconds, label=""):
            texts = (["▶ Play", DEAD_TITLE] if label in ("the transport row", "the paused stream")
                     else ["❚❚ Pause"])
            return check(texts, [node(text) for text in texts])

        with mock.patch.object(gate, "key",
                               side_effect=lambda code, times=1: presses.extend([code] * times)), \
                mock.patch.object(gate, "progress"), \
                mock.patch.object(gate, "poll_ui", side_effect=poll):
            self.assertTrue(gate.reach_transport_row())
        self.assertEqual(presses.count("KEYCODE_DPAD_CENTER"), 2)

    def test_the_walk_fails_when_neither_direction_reaches_the_row(self):
        gate = load_gate()
        with mock.patch.object(gate, "key"), \
                mock.patch.object(gate, "progress"), \
                mock.patch.object(gate, "poll_ui", return_value=None):
            self.assertFalse(gate.reach_transport_row())


class StreamCardTests(unittest.TestCase):
    """The exhausted-feed line is the card; the title alone is not."""

    def setUp(self):
        self.gate = load_gate()

    def test_both_wordings_of_the_exhausted_walk_are_the_card(self):
        self.assertEqual(self.gate.stream_dead([DEAD_LINE]), DEAD_LINE)
        single = "This channel has only one feed, and it is not answering."
        self.assertEqual(self.gate.stream_dead([single]), single)
        # The big card appends the player's own error after the line.
        self.assertTrue(self.gate.stream_dead(
            [DEAD_TITLE, "All 3 servers for this channel were tried. Source error"]))

    def test_the_title_alone_is_not_the_card(self):
        # A resume defect leaves the transport row up with no exhausted-feed
        # report; the title on its own proves nothing.
        self.assertIsNone(self.gate.stream_dead([DEAD_TITLE]))
        self.assertIsNone(self.gate.stream_dead(["ⓘ Info", "❚❚ Pause"]))


class DeadCardWordingTests(unittest.TestCase):
    """The dead-feed words are the app's, so a wording change must fail here."""

    def test_every_dead_feed_line_is_still_in_the_app_source(self):
        # The skip now hangs on these words alone. If the player renames its
        # exhausted-feed line, the gate would stop seeing a dead feed and fail
        # the pause probe instead, which is the 2026-12-12 failure again.
        gate = load_gate()
        source = (ROOT / "android/app/src/main/kotlin/com/premiumtv/app/ui/ServerFallback.kt"
                  ).read_text(encoding="utf-8")
        for line in gate.STREAM_DEAD_LINES:
            self.assertIn(line, source,
                          "ServerFallback no longer says this; update STREAM_DEAD_LINES")


class DockBackTests(unittest.TestCase):
    def test_the_guide_closes_the_dock_with_the_shared_step(self):
        # One place presses Back to close the dock, so the guide's Back and the
        # player walk's cannot drift apart on it.
        guide = GATE_PATH.read_text(encoding="utf-8").split(
            "def check_guide(meta, names):", 1)[1].split("\ndef ", 1)[0]
        self.assertIn('press_back_until_dock_closed("the guide")', guide)
        self.assertNotIn("wait_for(dock_closed", guide)

    def test_the_glyph_only_dock_still_counts(self):
        # A stream that ran out of servers shrinks the dock's grow button to
        # the bare glyph; the picture is still docked and Back still climbs.
        gate = load_gate()
        self.assertTrue(gate.side_card_marker(["⤢"], []))
        self.assertTrue(gate.side_card_marker(["⤢ Big screen"], []))
        self.assertIsNone(gate.side_card_marker(["3899 channels"], []))

class TuckBackTests(unittest.TestCase):
    """One Back press tucks the picture; a press that leaves it up fails."""

    def setUp(self):
        self.gate = load_gate()
        self.presses: list[str] = []
        self.diagnosed: list[str] = []

        def press(code, times=1):
            self.presses.extend([code] * times)

        patches = [
            mock.patch.object(self.gate, "key", side_effect=press),
            mock.patch.object(self.gate, "diagnose", side_effect=self.diagnosed.append),
            mock.patch.object(self.gate, "progress", side_effect=lambda line: None),
            mock.patch.object(self.gate, "process_alive", return_value=True),
        ]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)

    def test_one_back_press_tucks_the_picture(self):
        with mock.patch.object(self.gate, "poll_ui", return_value="⤢ Big screen"):
            self.gate.tuck_picture_back("channel 'ACC'")
        self.assertEqual(self.presses, ["KEYCODE_BACK"])
        self.assertEqual(self.diagnosed, [])

    def test_a_back_that_leaves_the_picture_up_fails_without_a_retry(self):
        # The second press is the one that worked while the defect shipped, so a
        # retry here would have let that regression pass; one press must be
        # enough and a press that is not is red.
        with mock.patch.object(self.gate, "poll_ui", return_value=None), \
                mock.patch.object(self.gate, "require_ui", return_value=("", PLAYING)):
            with self.assertRaises(RuntimeError):
                self.gate.tuck_picture_back("channel 'ACC'")
        self.assertEqual(self.presses, ["KEYCODE_BACK"])
        self.assertTrue(any("does not press Back twice" in line for line in self.diagnosed),
                        self.diagnosed)

    def test_a_crash_on_the_back_press_is_reported_as_a_crash(self):
        with mock.patch.object(self.gate, "poll_ui", return_value=None), \
                mock.patch.object(self.gate, "process_alive", return_value=False):
            with self.assertRaises(RuntimeError):
                self.gate.tuck_picture_back("channel 'ACC'")
        self.assertTrue(any("died on the Back" in line for line in self.diagnosed),
                        self.diagnosed)


class GateWiringTests(unittest.TestCase):
    def test_the_big_screen_walk_runs_the_card_check_on_the_remote(self):
        gate = GATE_PATH.read_text(encoding="utf-8")
        walk = gate.split("def exercise_player_transitions(meta, context):", 1)[1]
        body = walk.split("\ndef ", 1)[0]
        self.assertIn("exercise_channel_card(context)", body)
        self.assertIn("tuck_picture_back(context)", body)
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
