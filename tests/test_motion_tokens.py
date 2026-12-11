"""Motion is one scale in both apps: two token durations, one easing.

B7a. The sheets used to disagree (0.1 / 0.12 / 0.15 / 0.25 / 0.28 / 0.45s
and bare `ease`), the web player barely transitioned at all, and only the
web had a global reduced-motion switch. Now every `transition` in either
sheet reads its duration and easing from design/tokens.css
(--pt-motion-fast / --pt-motion-slow / --pt-ease), and both sheets carry
the same reduced-motion kill switch.
"""

import re
import unittest
from pathlib import Path

TOKENS = Path("design/tokens.css").read_text()
DESIGN = Path("design/DESIGN.md").read_text()
WEB = Path("web/src/style.css").read_text()
RENDERER = Path("macos/app/src/renderer/app.css").read_text()
SHEETS = {"web": WEB, "renderer": RENDERER}

# Durations written as literals: 0.12s, 120ms, 1.5s …
LITERAL_DURATION = re.compile(r"\b\d+(?:\.\d+)?(?:ms|s)\b")


def transition_bodies(sheet: str):
    """Yield (selector, body) for every rule with a `transition` declaration."""
    for match in re.finditer(r"([^{}]+)\{([^{}]*)\}", sheet):
        body = match.group(2)
        if re.search(r"(?:^|;|\s)transition\s*:", body):
            yield match.group(1).strip(), body


class MotionTokenTests(unittest.TestCase):
    def test_tokens_define_the_motion_scale(self):
        for token in ("--pt-motion-fast: 120ms", "--pt-motion-slow: 280ms",
                      "--pt-ease: cubic-bezier"):
            self.assertIn(token, TOKENS)
        # Every token has its row in the DESIGN.md table.
        for token in ("--pt-motion-fast", "--pt-motion-slow", "--pt-ease"):
            self.assertIn(token, DESIGN)

    def test_no_literal_durations_in_transitions(self):
        for name, sheet in SHEETS.items():
            offenders = [
                (sel, lit)
                for sel, body in transition_bodies(sheet)
                for lit in LITERAL_DURATION.findall(body)
            ]
            with self.subTest(sheet=name):
                self.assertEqual(
                    [], offenders,
                    f"{name} transition rules still carry literal durations: {offenders}",
                )

    def test_both_sheets_use_the_motion_tokens(self):
        for name, sheet in SHEETS.items():
            with self.subTest(sheet=name):
                self.assertIn("var(--pt-motion-fast)", sheet)
                self.assertIn("var(--pt-ease)", sheet)

    def test_both_sheets_have_the_reduced_motion_switch(self):
        # The web player already had it; B7a gives the renderer the same
        # one — animations and transitions off, states land instantly.
        for name, sheet in SHEETS.items():
            with self.subTest(sheet=name):
                # Look inside the reduce block itself (its inner rules have
                # their own braces, so scan a window from the media query).
                starts = [
                    m.start()
                    for m in re.finditer(
                        r"@media \(prefers-reduced-motion: reduce\)", sheet
                    )
                ]
                windows = [sheet[s:s + 600] for s in starts]
                self.assertTrue(
                    any(
                        re.search(r"transition:\s*none\s*!important", w)
                        for w in windows
                    ),
                    f"{name} lacks the global reduced-motion switch",
                )


if __name__ == "__main__":
    unittest.main()
