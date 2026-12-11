"""The light theme is a complete token override, not a component rewrite.

B7b. design/DESIGN.md's Theme section promises the light set as a full
`:root[data-theme="light"]` block in design/tokens.css — every name the dark
set defines, redefined with light values — so enabling the theme is one
attribute on <html>. This pins that contract: the block exists, is complete,
flips color-scheme, actually differs where it must, and no component sheet
grows a prefers-color-scheme rule of its own.
"""

import re
import unittest
from pathlib import Path

TOKENS = Path("design/tokens.css").read_text()
DESIGN = Path("design/DESIGN.md").read_text()
WEB = Path("web/src/style.css").read_text()
RENDERER = Path("macos/app/src/renderer/app.css").read_text()


def custom_properties(block: str) -> dict:
    return dict(re.findall(r"(--pt-[a-z0-9-]+)\s*:\s*([^;]+);", block))


# Comments may mention the selectors; strip them before locating blocks.
SOURCE = re.sub(r"/\*.*?\*/", "", TOKENS, flags=re.S)


def block_after(marker: str) -> str:
    """Return the brace-balanced block whose selector contains marker."""
    start = SOURCE.index(marker)
    open_brace = SOURCE.index("{", start)
    depth = 0
    for i in range(open_brace, len(SOURCE)):
        if SOURCE[i] == "{":
            depth += 1
        elif SOURCE[i] == "}":
            depth -= 1
            if depth == 0:
                return SOURCE[open_brace:i + 1]
    raise AssertionError(f"unterminated block after {marker!r}")


class LightThemeTests(unittest.TestCase):
    def test_the_light_block_exists_and_is_complete(self):
        dark = custom_properties(block_after(":root {"))
        light = custom_properties(block_after(':root[data-theme="light"]'))
        self.assertTrue(light, "the light block does not exist")
        missing = sorted(set(dark) - set(light))
        self.assertEqual([], missing, f"light block is missing: {missing}")

    def test_light_declares_its_own_color_scheme(self):
        light = block_after(':root[data-theme="light"]')
        self.assertIn("color-scheme: light", light)

    def test_the_colors_actually_flip(self):
        dark = custom_properties(block_after(":root {"))
        light = custom_properties(block_after(':root[data-theme="light"]'))
        for token in ("--pt-bg", "--pt-surface", "--pt-text", "--pt-gold",
                      "--pt-border", "--pt-live", "--pt-ok"):
            with self.subTest(token=token):
                self.assertNotEqual(
                    dark[token].strip(), light[token].strip(),
                    f"{token} did not change between themes",
                )
        # Brand gold on light is the palette's own deep gold — no new hue.
        self.assertEqual(light["--pt-gold"].strip(), dark["--pt-gold-deep"].strip())

    def test_geometry_is_theme_independent(self):
        dark = custom_properties(block_after(":root {"))
        light = custom_properties(block_after(':root[data-theme="light"]'))
        for token in ("--pt-radius-md", "--pt-space-4", "--pt-motion-fast",
                      "--pt-ease", "--pt-font", "--pt-text-md"):
            with self.subTest(token=token):
                self.assertEqual(
                    dark[token].strip(), light[token].strip(),
                    f"{token} must be identical in both themes",
                )

    def test_component_sheets_stay_theme_agnostic(self):
        # DESIGN.md: colors belong to the token file or nowhere — component
        # sheets may not grow their own prefers-color-scheme rules.
        for name, sheet in {"web": WEB, "renderer": RENDERER}.items():
            with self.subTest(sheet=name):
                self.assertNotIn("prefers-color-scheme", sheet)

    def test_design_md_documents_the_block(self):
        self.assertIn(':root[data-theme="light"]', DESIGN)


if __name__ == "__main__":
    unittest.main()
