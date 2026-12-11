"""B4: hover feedback comes from the shared palette.

One hover language in both frontends: cards and rows lift to the raised
surface with a gold edge, nav rows and chips sit on the raised level, and
the primary button brightens by mixing gold toward paper. No hover rule may
carry a literal color — the sweep that converted the old olive/navy/white
wash hovers is pinned here.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def strip_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def hover_rules(css: str):
    """Yield (selector, body) for every rule whose selector mentions :hover."""
    css = strip_comments(css)
    for match in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        selector, body = match.group(1), match.group(2)
        if ":hover" in selector:
            yield " ".join(selector.split()), " ".join(body.split())


SHEETS = {
    "web": "web/src/style.css",
    "renderer": "macos/app/src/renderer/app.css",
}


class HoverStateTests(unittest.TestCase):
    def test_no_literal_colors_in_hover_rules(self):
        for name, rel in SHEETS.items():
            for selector, body in hover_rules(read(rel)):
                with self.subTest(sheet=name, selector=selector):
                    lits = re.findall(r"#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)", body)
                    self.assertEqual(lits, [], f"literal colors in {selector}: {lits}")

    def test_cards_lift_to_raised_with_a_gold_edge(self):
        web = read(SHEETS["web"])
        renderer = read(SHEETS["renderer"])
        for sheet, selector in (
            (web, ".channel-card:hover"),
            (web, ".category-card:hover"),
            (renderer, ".card:hover"),
            (renderer, ".guide-row:hover"),
            (renderer, ".event-card:hover, .event-card:focus-visible"),
        ):
            with self.subTest(selector=selector):
                match = re.search(re.escape(selector) + r"\s*\{(.*?)\}", sheet, re.S)
                self.assertTrue(match, f"missing {selector}")
                body = match.group(1)
                self.assertIn("var(--raised)", body)
                self.assertIn("var(--gold)", body)

    def test_nav_rows_and_chips_share_the_raised_level(self):
        cases = [
            (SHEETS["web"], ".nav-item:hover"),
            (SHEETS["renderer"], ".tab:hover"),
            (SHEETS["renderer"], ".cat:hover"),
            (SHEETS["renderer"], ".cat-sort-btn:hover"),
            (SHEETS["renderer"], ".vod-genre-chip:hover"),
        ]
        for rel, selector in cases:
            with self.subTest(selector=selector):
                match = re.search(re.escape(selector) + r"\s*\{(.*?)\}", read(rel), re.S)
                self.assertTrue(match, f"missing {selector}")
                self.assertIn("var(--raised)", match.group(1))

    def test_primary_button_hover_is_one_mixed_gold(self):
        expected = "color-mix(in srgb, var(--pt-gold) 85%, var(--pt-paper))"
        for rel, selector in (
            (SHEETS["web"], ".button.primary:hover"),
            (SHEETS["renderer"], ".btn-primary:hover"),
        ):
            with self.subTest(selector=selector):
                match = re.search(re.escape(selector) + r"\s*\{(.*?)\}", read(rel), re.S)
                self.assertTrue(match, f"missing {selector}")
                self.assertIn(expected, match.group(1))


if __name__ == "__main__":
    unittest.main()
