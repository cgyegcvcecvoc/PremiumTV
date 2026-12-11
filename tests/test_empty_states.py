"""B5: both frontends render empty states from one skeleton.

The web player's empty states (icon + heading + body inside a generously
padded dashed panel) are the product's voice for "nothing here"; the
desktop renderer used to drop a bare 26px sentence in a box. These tests
pin the shared container geometry and the structured markup so neither
side can drift back.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def rule(css: str, selector: str) -> str:
    match = re.search(re.escape(selector) + r"\s*\{([^}]*)\}", css)
    assert match, f"selector missing: {selector}"
    return match.group(1)


class EmptyStateTests(unittest.TestCase):
    def test_container_geometry_is_shared(self):
        web = rule(read("web/src/style.css"), ".empty-state")
        renderer = rule(read("macos/app/src/renderer/app.css"), ".empty-state")
        for name, body in (("web", web), ("renderer", renderer)):
            with self.subTest(sheet=name):
                self.assertIn("padding: 60px 20px", body)
                self.assertIn("text-align: center", body)
                self.assertIn("color: var(--muted)", body)
                self.assertIn("dashed", body)
        # Radii come from the shared scale, not a literal — and the web sheet
        # must reference the prefixed token (it has no --radius-md alias).
        self.assertIn("var(--pt-radius-md)", web)
        self.assertIn("var(--radius)", renderer)
        self.assertNotRegex(web, r"border-radius:\s*\d")

    def test_renderer_empty_states_are_structured(self):
        js = read("macos/app/src/renderer/app.js")
        self.assertIn("function emptyState(heading, body, iconPaths)", js)
        # Headings shared with the web player, verbatim.
        for heading in (
            "No channels found",
            "No listings at this hour",
            "No matchups in this lineup",
            "Let\u2019s try that again.",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading, js)
        # Every empty div now goes through the skeleton (cable guide included
        # only where a web twin exists; the bare createElement path is gone).
        self.assertNotIn(
            "empty.className = 'empty-state';\n      empty.textContent",
            js,
        )

    def test_web_empty_states_carry_heading_body_and_icon(self):
        html = read("web/src/index.html")
        channel_empty = re.search(
            r'<div id="channel-empty".*?</div>', html, re.S
        ).group(0)
        self.assertIn('data-icon="search"', channel_empty)
        self.assertIn("<h2>", channel_empty)
        self.assertIn("<p>", channel_empty)
        for target in ("live-empty", "guide-empty"):
            with self.subTest(target=target):
                block = re.search(
                    rf'<div id="{target}".*?</div>', html, re.S
                ).group(0)
                self.assertIn("<h2>", block)
                self.assertIn("<p>", block)

    def test_error_message_stays_verbatim_in_the_body(self):
        # The failure message must survive as plain body copy (and never as
        # markup): the startup test pins it against the <p>, not the box.
        startup = read("macos/app/test/startup.test.js")
        self.assertIn(
            "querySelector('.empty-state p')?.textContent, failure.state.message",
            startup,
        )


if __name__ == "__main__":
    unittest.main()
