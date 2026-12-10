"""B2: desktop chrome and web chrome share levels, accent and type scale.

The brief for the Linux build is "same background levels, same accent, same
type scale" — these tests pin the wiring that makes the sidebar, nav and
window frame read as the same product as the web player, so a later tweak
cannot silently diverge one side again.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


class ChromeParityTests(unittest.TestCase):
    def test_navigation_rails_share_the_nav_token(self):
        web = read("web/src/style.css")
        renderer = read("macos/app/src/renderer/app.css")
        # Both rails are painted from the one --pt-nav level...
        self.assertIn("background: var(--pt-nav)", web)
        self.assertIn("--sidebar: var(--pt-nav)", renderer)
        # ...and the old one-off rail hex is gone from the web sheet.
        self.assertNotIn("#17191c", web)
        self.assertNotIn("#858a92", web)

    def test_active_nav_states_use_the_same_accent(self):
        web = read("web/src/style.css")
        renderer = read("macos/app/src/renderer/app.css")
        for sheet, selector in ((web, '.nav-item[aria-selected="true"]'),
                                (renderer, '.tab[aria-selected="true"]'),
                                (renderer, '.cat[aria-current="true"]')):
            with self.subTest(selector=selector):
                match = re.search(re.escape(selector) + r"\s*\{(.*?)\}", sheet, re.S)
                self.assertTrue(match, f"selector missing: {selector}")
                self.assertIn("var(--gold-soft)", match.group(1))

    def test_renderer_sidebar_speaks_the_web_type_scale(self):
        renderer = read("macos/app/src/renderer/app.css")
        match = re.search(r"#sidebar\s*\{(.*?)\}", renderer, re.S)
        self.assertTrue(match)
        self.assertIn("font-size: var(--pt-text-md)", match.group(1))

    def test_window_frame_background_matches_the_palette(self):
        main = read("macos/app/src/main/main.js")
        self.assertIn("backgroundColor: '#141619'", main)
        self.assertNotIn("#141417", main)

    def test_platforms_without_traffic_lights_get_their_space_back(self):
        css = read("macos/app/src/renderer/app.css")
        js = read("macos/app/src/renderer/app.js")
        main = read("macos/app/src/main/main.js")
        # The drag room rule exists for both non-mac platform classes...
        self.assertIn(".platform-linux #sidebar-drag", css)
        self.assertIn(".platform-win32 #sidebar-drag", css)
        # ...the renderer learns the platform from app-info...
        self.assertIn("platformId: process.platform", main)
        self.assertIn("classList.add(`platform-${appInfo.platformId}`)", js)
        # ...and macOS keeps the default traffic-light indent.
        self.assertRegex(css, r"#sidebar-drag\s*\{[^}]*padding: 14px 16px 8px 82px")


if __name__ == "__main__":
    unittest.main()
