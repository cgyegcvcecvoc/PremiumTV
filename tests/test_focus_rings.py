"""Keyboard focus is one gold ring, drawn from tokens, in both apps.

B3's PR body deferred focus rings to a follow-up; this is that follow-up.
The web player already had a token ring (2px var(--gold)); the desktop
renderer mixed an amber literal (#ffb020), a blue accent outline, white
cable-programme outlines and per-rule glow literals. Both sheets now share
one rule — outline 2px var(--gold), offset 2px, glow var(--pt-gold-glow) —
and no :focus rule in either sheet may carry a literal color.
"""

import re
import unittest
from pathlib import Path

WEB = Path("web/src/style.css").read_text()
RENDERER = Path("macos/app/src/renderer/app.css").read_text()
SHEETS = {"web": WEB, "renderer": RENDERER}

UNIFIED = (
    "outline: 2px solid var(--gold);\n"
    "  outline-offset: 2px;\n"
    "  box-shadow: 0 0 0 4px var(--pt-gold-glow);"
)


def focus_rule_bodies(sheet: str):
    """Yield (selector, body) for every rule whose selector mentions :focus."""
    for match in re.finditer(r"([^{}]+)\{([^{}]*)\}", sheet):
        selector = match.group(1)
        if ":focus" in selector:
            yield selector.strip(), match.group(2)


class FocusRingTests(unittest.TestCase):
    def test_both_sheets_share_the_unified_ring_rule(self):
        for name, sheet in SHEETS.items():
            with self.subTest(sheet=name):
                self.assertIn(UNIFIED, sheet, f"{name} lacks the shared focus ring")

    def test_no_literal_colors_in_focus_rules(self):
        literal = re.compile(r"#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)")
        for name, sheet in SHEETS.items():
            offenders = [
                (sel, lit)
                for sel, body in focus_rule_bodies(sheet)
                for lit in literal.findall(body)
            ]
            with self.subTest(sheet=name):
                self.assertEqual(
                    [], offenders,
                    f"{name} focus rules still carry literal colors: {offenders}",
                )

    def test_focus_rings_never_use_the_blue_accent(self):
        # The renderer used to outline cards with var(--accent) (= --pt-blue)
        # and tint the search field blue. Ring properties — outline, glow,
        # text and border colors — are gold-only; row backgrounds may still
        # share their hover tint (the cable guide's hover is a blue mix).
        ring_props = re.compile(
            r"(?:outline|box-shadow|color|border-color):\s*([^;]+);"
        )
        for name, sheet in SHEETS.items():
            for selector, body in focus_rule_bodies(sheet):
                for decl in ring_props.findall(body):
                    with self.subTest(sheet=name, rule=selector.splitlines()[-1][:60]):
                        self.assertNotIn("--accent", decl)
                        self.assertNotIn("--pt-blue", decl)
                        self.assertNotIn("79, 140, 255", decl)

    def test_focus_outlines_are_the_shared_ring_or_explicit_none(self):
        # Every :focus rule's outline is the shared 2px gold ring — or
        # `none` where a parent element draws the ring instead (the web
        # search field rings as a whole via :focus-within).
        for name, sheet in SHEETS.items():
            for selector, body in focus_rule_bodies(sheet):
                for decl in re.findall(r"outline:\s*([^;]+);", body):
                    with self.subTest(sheet=name, rule=selector.splitlines()[-1][:60]):
                        self.assertIn(
                            decl.strip(),
                            ("none", "2px solid var(--gold)"),
                            f"focus outline must be the shared gold ring, got: {decl}",
                        )


if __name__ == "__main__":
    unittest.main()
