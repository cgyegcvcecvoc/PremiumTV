"""B3: every status indicator reads from the shared status vocabulary.

design/DESIGN.md lists the five status states and their tokens (live →
--pt-live, upcoming → --pt-blue, checking → --pt-gold, idle → muted/surface,
halo → --pt-gold-glow). These tests pin both sheets to that list so neither
app can drift back to bespoke reds, navies or greys.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def rule(css: str, selector: str) -> str:
    match = re.search(re.escape(selector) + r"\s*\{(.*?)\}", css, re.S)
    assert match, f"selector missing: {selector}"
    return match.group(1)


class StatusVocabularyTests(unittest.TestCase):
    def test_live_clock_dots_share_idle_and_halo_tokens(self):
        web = read("web/src/style.css")
        renderer = read("macos/app/src/renderer/app.css")
        for sheet, idle_var in ((web, "var(--muted)"), (renderer, "var(--pt-text-muted)")):
            with self.subTest(sheet=idle_var):
                self.assertIn(idle_var, rule(sheet, ".live-clock-dot"))
                live = rule(sheet, ".live-clock-dot.live")
                self.assertIn("var(--gold)", live)
                self.assertIn("var(--pt-gold-glow)", live)
        # The old one-off dot colors are gone from both sheets.
        self.assertNotIn("#58677a", renderer)
        self.assertNotIn("#edc66d29", web)
        self.assertNotIn("rgba(240, 192, 64, 0.16)", renderer)

    def test_on_air_labels_read_live_red(self):
        web = read("web/src/style.css")
        renderer = read("macos/app/src/renderer/app.css")
        self.assertIn("var(--pt-live)", rule(web, ".live-pill"))
        self.assertIn("var(--pt-live)", rule(renderer, ".now-pill"))
        self.assertIn("var(--pt-live)", rule(renderer, ".card-now.live"))
        # The player pill derives its tint, border and text from --pt-live.
        pill = rule(renderer, ".player-live-pill")
        self.assertEqual(pill.count("var(--pt-live)"), 3)
        # No literal live-red left anywhere in either sheet.
        self.assertNotIn("226, 72, 60", renderer)
        self.assertNotIn("#ff8076", renderer)

    def test_upcoming_is_blue_in_both_sheets(self):
        web = read("web/src/style.css")
        renderer = read("macos/app/src/renderer/app.css")
        self.assertIn("var(--pt-blue)", rule(web, ".event-status.upcoming"))
        self.assertIn("var(--pt-blue)", rule(web, ".event-status.upcoming:before"))
        self.assertIn("var(--pt-blue)", rule(renderer, ".now-pill.upcoming"))

    def test_checking_and_silent_derive_from_tokens(self):
        renderer = read("macos/app/src/renderer/app.css")
        checking = rule(renderer, ".now-pill.checking")
        silent = rule(renderer, ".now-pill.silent")
        self.assertIn("var(--pt-gold)", checking)
        self.assertIn("var(--pt-text-muted)", silent)
        for state in (checking, silent):
            self.assertNotIn("rgba(", state)

    def test_live_clock_widget_has_no_invented_colors(self):
        renderer = read("macos/app/src/renderer/app.css")
        for hex_value in ("#2b3746", "#10161f", "#161d28", "#aeb9c8", "#93a0b1", "#f4f7fb", "#dfe6ef"):
            with self.subTest(color=hex_value):
                self.assertNotIn(hex_value, renderer)


if __name__ == "__main__":
    unittest.main()
