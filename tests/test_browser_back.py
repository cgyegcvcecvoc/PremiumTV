"""Back on the browser and its search runs on the first press, from the key path.

On Android TV a focused control takes the Back key first and Compose spends that
press clearing the control's focus, so a lone BackHandler only ran on the second
press. PlayerScreen hit it after the ⓘ Info OK and took Back in its own preview
handler, consuming both halves and running the same ladder the BackHandler runs.

The browser had the same shape: the tab ladder (Guide/Settings → Channels), the
category/search/channel-number ladder and search editing all sat behind a
BackHandler while the focus could be on a tab, a channel card, a category row or
the search field - all `tvClickable` controls that take Compose focus. They now
take Back on their own key paths too, with one ladder each.
"""

from __future__ import annotations

import importlib.util
import re
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
HOME = ROOT / "android/app/src/main/kotlin/com/premiumtv/app/ui/HomeScreen.kt"
GATE = ROOT / "android/tools/smoke_apk.py"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_gate():
    spec = importlib.util.spec_from_file_location("smoke_apk_browser_back_test", GATE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BrowserBackKeyPathTests(unittest.TestCase):
    def setUp(self):
        self.home = text(HOME)

    def test_the_tab_ladder_runs_on_the_key_path(self):
        # Guide, Live Events and Settings all leave for Channels, and the
        # dispatcher's BackHandler keeps the ladder for a gesture or a Back with
        # nothing focused.
        self.assertEqual(self.home.count("fun handleTabBack() {"), 1,
                         "one tab ladder, not two copies of it")
        self.assertIn("BackHandler(enabled = tabBackEnabled) { handleTabBack() }", self.home)
        self.assertRegex(
            self.home,
            r"KEYCODE_BACK && tabBackEnabled -> \{\s*"
            r"if \(native\.action == NativeKey\.ACTION_UP\) handleTabBack\(\)\s*"
            r"true\s*\}",
            "the tab Back must be consumed on the key path, both halves",
        )

    def test_the_category_and_search_ladder_runs_on_the_key_path(self):
        self.assertEqual(self.home.count("fun handleBack() {"), 1,
                         "one browser ladder, not two copies of it")
        self.assertEqual(self.home.count("fun backToCategories() {"), 1)
        self.assertIn("else {\n            backToCategories()", self.home)
        self.assertIn("BackHandler(enabled = backEnabled) { handleBack() }", self.home)
        self.assertRegex(
            self.home,
            r"KEYCODE_BACK && backEnabled\) \{\s*"
            r"if \(native\.action == NativeKey\.ACTION_UP\) handleBack\(\)\s*"
            r"return@onPreviewKeyEvent true",
        )

    def test_an_editing_search_still_owns_back(self):
        # The browser's preview handler runs before the field's, so its Back
        # branch has to stand aside while the query is being typed: the field's
        # own key path closes editing first, exactly as its BackHandler did.
        self.assertLess(
            self.home.index("if (searchEditing) return@onPreviewKeyEvent false"),
            self.home.index("native.keyCode == NativeKey.KEYCODE_BACK && backEnabled"),
        )

    def test_search_editing_closes_from_the_key_path(self):
        self.assertEqual(self.home.count("fun closeEditing() {"), 1,
                         "one search ladder, not two copies of it")
        self.assertIn("BackHandler(enabled = editing) { closeEditing() }", self.home)
        self.assertIn("if (!editing || native.keyCode != NativeKey.KEYCODE_BACK)", self.home)
        self.assertIn("if (native.action == NativeKey.ACTION_UP) closeEditing()", self.home)

    def test_each_browser_action_is_defined_once(self):
        # The IME Search action and the pane's two "all categories" chips run the
        # same functions Back does, so the steps exist in one place: three copies
        # of "hide the keyboard, stop editing, clear focus" would drift apart.
        self.assertEqual(self.home.count("changeEditing(false)"), 1)
        self.assertEqual(self.home.count("keyboard?.hide()"), 1)
        self.assertEqual(self.home.count('MiniAction("◀ All categories") { backToCategories() }'), 2)
        self.assertIn("onSearch = { closeEditing() }", self.home)


class BrowserBackGateTests(unittest.TestCase):
    """The emulator gate proves the browser's one-press Back on the remote."""

    def setUp(self):
        self.gate = load_gate()
        self.presses: list[str] = []
        self.tabs: list[str] = []
        self.diagnosed: list[str] = []
        self.progressed: list[str] = []
        self.landing = "CATEGORIES"

        def press(code, times=1):
            self.presses.extend([code] * times)

        patches = [
            mock.patch.object(self.gate, "key", side_effect=press),
            mock.patch.object(self.gate, "tap_tab", side_effect=self.tabs.append),
            mock.patch.object(self.gate, "diagnose", side_effect=self.diagnosed.append),
            mock.patch.object(self.gate, "progress", side_effect=self.progressed.append),
            mock.patch.object(self.gate, "process_alive", return_value=True),
            mock.patch.object(self.gate, "poll_ui", side_effect=self._poll),
            mock.patch.object(self.gate, "wait_alive", return_value=("seen", [], "")),
            mock.patch.object(self.gate, "close_side_player"),
        ]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)

    def _poll(self, check, seconds, label=""):
        if label.startswith("the open category"):
            return "◀ All categories"
        if label.startswith("the card the walk focused"):
            return "⤢ Big screen"
        if label.startswith("the category clearing on one Back"):
            return self.landing
        return ["seen"]

    def test_the_category_clears_on_one_back_from_a_focused_card(self):
        self.gate.exercise_browser_back("the Channels tab")
        self.assertEqual(self.tabs, ["Channels"])
        # Four stops down to the grid, the OK that proves a card took the focus,
        # then exactly one Back - for the category, from that focused card.
        self.assertEqual(self.presses,
                         ["KEYCODE_DPAD_DOWN"] * 4 + ["KEYCODE_DPAD_CENTER", "KEYCODE_BACK"])
        self.assertEqual(self.diagnosed, [])
        self.assertTrue(any(line.startswith("BROWSER BACK PASS") for line in self.progressed),
                        self.progressed)

    def test_a_back_that_leaves_the_category_open_fails_without_a_retry(self):
        # The second press is the one that worked while the defect shipped, so a
        # retry here would have let that regression pass.
        self.landing = None
        with mock.patch.object(self.gate, "require_ui", return_value=("", [])):
            with self.assertRaises(RuntimeError):
                self.gate.exercise_browser_back("the Channels tab")
        self.assertEqual(self.presses.count("KEYCODE_BACK"), 1)
        self.assertTrue(any("does not press Back twice" in line for line in self.diagnosed),
                        self.diagnosed)

    def test_a_walk_that_never_reaches_a_card_fails_loudly(self):
        # One extra stop is allowed (a walk that began a row higher), a second
        # OK on the sort chip only cycles the sort - but no Back is sent for a
        # walk that never found a card.
        def poll(check, seconds, label=""):
            if label.startswith("the open category"):
                return "◀ All categories"
            return None

        with mock.patch.object(self.gate, "poll_ui", side_effect=poll), \
                mock.patch.object(self.gate, "require_ui", return_value=("", [])):
            with self.assertRaises(RuntimeError):
                self.gate.exercise_browser_back("the Channels tab")
        self.assertEqual(self.presses,
                         ["KEYCODE_DPAD_DOWN"] * 4
                         + ["KEYCODE_DPAD_CENTER", "KEYCODE_DPAD_DOWN", "KEYCODE_DPAD_CENTER"])
        self.assertTrue(any("never opened a channel card" in line for line in self.diagnosed),
                        self.diagnosed)

    def test_a_landing_page_is_asked_for_a_category_first(self):
        opened: list[str] = []

        def poll(check, seconds, label=""):
            if label.startswith("the open category"):
                opened.append(label)
                return "◀ All categories" if len(opened) > 1 else None
            return "seen"

        with mock.patch.object(self.gate, "poll_ui", side_effect=poll), \
                mock.patch.object(self.gate, "require_ui", return_value=("", [])), \
                mock.patch.object(self.gate, "tap_text", return_value=True) as tap:
            self.gate.exercise_browser_back("the Channels tab")
        tap.assert_called_once()
        self.assertTrue(any(line.startswith("BROWSER BACK PASS") for line in self.progressed),
                        self.progressed)

    def test_the_run_calls_the_browser_back_step(self):
        self.assertIn('exercise_browser_back("the Channels tab")', text(GATE))


if __name__ == "__main__":
    unittest.main()
