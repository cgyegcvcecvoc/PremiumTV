"""1.1.31: the on-demand channel card can actually be recalled on a remote.

1.1.29 made the full-screen information card on demand: it hides itself after
ten seconds, and "any remote key or the ⓘ Info button" brings it back. Two
defects survived that release, both on the same screen:

* the ⓘ Info button could not show the card. A remote's OK press reaches the
  preview key handler *before* it activates the focused button, so the key had
  already recalled the card and the button's own `infoVisible = !infoVisible`
  then flipped it straight back down: the one control labelled "Info" hid the
  information.
* the ten-second clock did not restart on a recall. The auto-hide effect keyed
  on `infoVisible`, and `infoVisible = true` is not a state change when the card
  is already up, so the effect never re-ran and kept its original deadline - a
  card recalled at second nine vanished a second later.

These tests pin the fix: one `recallInfo()` path that shows the card and bumps a
recall counter the timer keys on. Compose is not exercised here (no Android SDK
in this tree, see AGENTS.md); the assertions are on the wiring the defects lived
in, and both fail against the 1.1.29/1.1.30 code.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAYER = ROOT / "android/app/src/main/kotlin/com/premiumtv/app/ui/PlayerScreen.kt"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class InfoButtonDefectTests(unittest.TestCase):
    """Defect 1: the ⓘ Info button hid the card a remote had just recalled."""

    def setUp(self):
        self.player = text(PLAYER)

    def test_the_button_recalls_instead_of_toggling(self):
        self.assertNotIn(
            "infoVisible = !infoVisible", self.player,
            "a toggle hides the card the key press just recalled: use recallInfo()",
        )
        self.assertIn('FocusButton("ⓘ Info") { onRecallInfo() }', self.player)
        self.assertIn("onRecallInfo = { recallInfo() }", self.player)
        self.assertEqual(self.player.count('FocusButton("ⓘ Info")'), 1)

    def test_the_key_press_and_the_button_cannot_cancel_each_other(self):
        # OK on the button is a KeyDown first, which recalls; the button's own
        # action must therefore only show, never hide.
        self.assertIn("if (event.type == KeyEventType.KeyDown) recallInfo()", self.player)
        self.assertNotIn("infoVisible = !", self.player)

    def test_there_is_exactly_one_way_to_show_the_card(self):
        # Every assignment that makes the card visible lives in recallInfo();
        # the timer's own hide is the only other write.
        shows = re.findall(r"^\s*infoVisible = (true|false)\s*$", self.player, re.MULTILINE)
        self.assertEqual(shows, ["true", "false"], shows)
        self.assertIn(
            "fun recallInfo() {\n        infoVisible = true\n        infoRecalls++\n    }",
            self.player,
        )


class RecallTimerDefectTests(unittest.TestCase):
    """Defect 2: recalling a visible card did not restart its ten seconds."""

    def setUp(self):
        self.player = text(PLAYER)

    def test_a_recall_bumps_a_counter_the_timer_reads(self):
        self.assertIn(
            "var infoRecalls by remember(channel.url) { mutableStateOf(0) }", self.player)
        self.assertIn("infoRecalls++", self.player)
        self.assertIn(
            "LaunchedEffect(infoVisible, infoRecalls, channel.url, errorMessage)",
            self.player,
            "the auto-hide effect must key on the recall counter, not just visibility",
        )

    def test_the_nine_second_recall_gets_its_full_ten_seconds(self):
        # The effect body still waits the full window and then hides; the only
        # way a recall can shorten it is a missing key, which the test above
        # rules out. Assert the ordering so a rewrite cannot reorder them.
        effect = self.player.split(
            "LaunchedEffect(infoVisible, infoRecalls, channel.url, errorMessage) {", 1)[1]
        body = effect.split("\n    }", 1)[0]
        self.assertLess(body.index("INFO_OVERLAY_VISIBLE_MS"), body.index("infoVisible = false"))
        self.assertIn("if (!infoVisible || errorMessage != null) return@LaunchedEffect", body)

    def test_every_recall_path_uses_the_one_helper(self):
        uses = self.player.count("recallInfo()")
        # definition, the notices, the tune, the key handler, the button action
        self.assertGreaterEqual(uses, 5, uses)
        self.assertEqual(self.player.count("fun recallInfo()"), 1)


class Release1131Tests(unittest.TestCase):
    def test_the_release_is_synced_across_every_surface(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        self.assertEqual(release_version.android_version_code("1.1.31"), 101_310_000)
        self.assertEqual(version_sync.check(), [])
        self.assertEqual(version_sync.PUBLISHED_VERSION, "1.1.31")
        self.assertEqual(version_sync.SITE_VERSION, "1.1.31")

        notes = text(ROOT / "release-notes-1.1.31.md")
        self.assertTrue(notes.startswith("# PremiumTV 1.1.31 — Player info on demand"))
        self.assertIn("versionCode `101310000`", notes)
        self.assertIn("## 2026-11-29 — Version 1.1.31", text(ROOT / "CHANGELOG.md"))

    def test_the_notes_follow_the_short_notes_rule(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "new_version.py"),
             "--check-notes", "1.1.31"],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_the_update_notice_moves_one_release_behind(self):
        notice = json.loads(text(ROOT / "app-update-notice.json"))
        rules = {rule["id"]: rule for rule in notice["rules"]}
        sunset = rules["update-below-newest"]
        self.assertEqual(sunset["max_version"], "1.1.30")
        self.assertIn("1.1.31", sunset["surprise"])

    def test_the_public_surfaces_name_the_new_release(self):
        self.assertIn("**1.1.31** (Android `versionCode 101310000`)", text(ROOT / "README.md"))
        self.assertIn("## Current stable: 1.1.31", text(ROOT / "docs/README.md"))
        self.assertIn("Stable 1.1.31 · Player info on demand", text(ROOT / "hub/static/index.html"))
        self.assertNotIn("v1.1.30/PremiumTV", text(ROOT / "docs/blocked/index.html"))


if __name__ == "__main__":
    unittest.main()
