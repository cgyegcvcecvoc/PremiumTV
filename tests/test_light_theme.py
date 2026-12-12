"""The light theme is a complete token override, not a component rewrite.

B7b. design/DESIGN.md's Theme section promises the light set as a full
`:root[data-theme="light"]` block in design/tokens.css — every name the dark
set defines, redefined with light values — so enabling the theme is one
attribute on <html>. This pins that contract: the block exists, is complete,
flips color-scheme, actually differs where it must, and no component sheet
grows a prefers-color-scheme rule of its own.

B7c. The toggle now exists in both frontends and the pre-token literals are
gone. The guard at the bottom of this file is the one that keeps them gone: a
hex value, rgb(), rgba(), hsl() or hsla() anywhere in a component sheet fails
the suite, because that colour would stay dark on a light page. Only
design/tokens.css may hold a colour.
"""

import re
import unittest
from pathlib import Path

TOKENS = Path("design/tokens.css").read_text()
DESIGN = Path("design/DESIGN.md").read_text()
WEB = Path("web/src/style.css").read_text()
RENDERER = Path("macos/app/src/renderer/app.css").read_text()
WEB_HTML = Path("web/src/index.html").read_text()
RENDERER_HTML = Path("macos/app/src/renderer/index.html").read_text()
WEB_JS = Path("web/src/app.js").read_text()
RENDERER_JS = Path("macos/app/src/renderer/app.js").read_text()

# Anything that hard-codes a colour: #rgb/#rrggbb/#rrggbbaa, rgb(), rgba(),
# hsl(), hsla(). Keywords such as transparent, currentColor and inherit are
# not literals and stay allowed; color-mix() of two tokens is the sanctioned
# way to derive a shade.
COLOUR_LITERAL = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?)\s*\(", re.IGNORECASE)


def colour_literals(sheet: str) -> list[str]:
    """Lines that carry a colour literal inside a declaration block.

    Selectors are skipped by tracking brace depth: a rule's selector is at
depth 0, its declarations are inside the block. Comments are removed first so
a comment that mentions a hex value cannot trip the guard.
    """
    body = re.sub(r"/\*.*?\*/", "", sheet, flags=re.S)
    offenders: list[str] = []
    depth = 0
    for line in body.splitlines():
        opened, closed = line.count("{"), line.count("}")
        value = line.split("{", 1)[1] if "{" in line else line
        if depth > 0 or opened:
            value = re.sub(r"url\([^)]*\)", "", value)
            if COLOUR_LITERAL.search(value):
                offenders.append(line.strip())
        depth += opened - closed
    return offenders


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
        # Brand gold on light is a darker step of the same hue — no new hue, and
        # dark enough to read as text on the light page (see ContrastTest).
        self.assertNotEqual(light["--pt-gold"].strip(), dark["--pt-gold"].strip())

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

    def test_the_video_stage_stays_dark_in_both_themes(self):
        # A white letterbox is not a light theme. The one token that keeps its
        # value in both blocks is documented as deliberate.
        dark = custom_properties(block_after(":root {"))
        light = custom_properties(block_after(':root[data-theme="light"]'))
        self.assertIn("--pt-media-bg", dark)
        self.assertEqual(dark["--pt-media-bg"].strip(), light["--pt-media-bg"].strip())
        self.assertIn("--pt-media-bg", DESIGN)


class ContrastTest(unittest.TestCase):
    """WCAG AA for the pairs a reader actually looks at, in both themes.

    The light block is the one that can lose contrast quietly: cream text on a
    gold button measured 3.09:1 before --pt-on-gold existed, and the dark set's
    deep gold as link text measured 3.42:1 on the light page.
    """

    # 4.5:1 for text a reader has to read.
    TEXT_PAIRS = (
        ("--pt-text", "--pt-bg"),
        ("--pt-text", "--pt-surface"),
        ("--pt-text-muted", "--pt-surface"),
        # The sidebar and header sit on --pt-nav, not on the page background.
        # The dim label measured 4.41:1 there while it passed against --pt-bg,
        # so every quiet text colour is checked on both surfaces.
        ("--pt-text", "--pt-nav"),
        ("--pt-text-muted", "--pt-nav"),
        ("--pt-text-dim", "--pt-bg"),
        ("--pt-text-dim", "--pt-nav"),
        ("--pt-gold", "--pt-bg"),
        ("--pt-gold", "--pt-gold-soft"),
        ("--pt-on-gold", "--pt-gold"),
    )
    # 3:1 for a status dot or badge, which is UI, not body text.
    UI_PAIRS = (
        ("--pt-ok", "--pt-surface"),
        ("--pt-live", "--pt-surface"),
        ("--pt-offline", "--pt-surface"),
    )

    @staticmethod
    def channel(value: int) -> float:
        value /= 255.0
        return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4

    @classmethod
    def luminance(cls, colour: str) -> float:
        red, green, blue = (int(colour.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
        return 0.2126 * cls.channel(red) + 0.7152 * cls.channel(green) + 0.0722 * cls.channel(blue)

    @classmethod
    def contrast(cls, first: str, second: str) -> float:
        high, low = sorted((cls.luminance(first), cls.luminance(second)), reverse=True)
        return (high + 0.05) / (low + 0.05)

    def test_every_text_pair_reaches_aa_in_both_themes(self):
        for theme, marker in (("dark", ":root {"), ("light", ':root[data-theme="light"]')):
            tokens = custom_properties(block_after(marker))
            for pairs, floor in ((self.TEXT_PAIRS, 4.5), (self.UI_PAIRS, 3.0)):
                for foreground, background in pairs:
                    with self.subTest(theme=theme, pair=f"{foreground} on {background}"):
                        ratio = self.contrast(tokens[foreground].strip(), tokens[background].strip())
                        self.assertGreaterEqual(
                            round(ratio, 2), floor,
                            f"{theme}: {foreground} on {background} is {ratio:.2f}:1 (needs {floor})",
                        )

    def test_the_on_gold_token_is_documented(self):
        self.assertIn("--pt-on-gold", DESIGN)


class NoColourLiteralsTest(unittest.TestCase):
    """B7c: the guard that keeps a light theme possible.

    Every colour a component sheet needs must come from design/tokens.css,
    either directly (var(--pt-...)) or as a color-mix() of two tokens. A literal
    here is a colour the light block cannot reach.
    """

    def test_component_sheets_have_no_colour_literals(self):
        for name, sheet in {"web/src/style.css": WEB,
                            "macos/app/src/renderer/app.css": RENDERER}.items():
            with self.subTest(sheet=name):
                self.assertEqual(
                    [], colour_literals(sheet),
                    f"{name} hard-codes colours; use var(--pt-...) or a color-mix() "
                    "of two tokens (design/DESIGN.md rule 1)",
                )

    def test_every_token_a_sheet_references_exists(self):
        # color-mix() makes typos easy: a mistyped --pt- name silently falls
        # back to nothing and paints a transparent hole.
        defined = set(custom_properties(block_after(":root {")))
        for name, sheet in {"web": WEB, "renderer": RENDERER}.items():
            used = set(re.findall(r"var\((--pt-[a-z0-9-]+)", sheet))
            with self.subTest(sheet=name):
                self.assertEqual([], sorted(used - defined),
                                 f"{name} uses tokens the palette does not define")

    def test_css_comments_are_well_formed(self):
        # A mechanical colour sweep once turned "/*" into "/ *", which makes
        # the following block invalid CSS. Cheap to pin, expensive to miss.
        for name, css in {"tokens": TOKENS, "web": WEB, "renderer": RENDERER}.items():
            with self.subTest(sheet=name):
                self.assertEqual(css.count("/*"), css.count("*/"),
                                 f"{name} has an unterminated CSS comment")
                self.assertIsNone(re.search(r"^\s*/ \*", css, re.M),
                                  f"{name} has a broken CSS comment opener")

    def test_only_the_token_file_holds_the_palette(self):
        # Sanity check on the guard: the token file itself is where literals
        # belong, and both themes have to be in it.
        self.assertTrue(colour_literals(TOKENS))

    def test_the_guard_catches_a_regression(self):
        # The guard must fail for the shape it exists to catch, not just pass
        # on today's clean files.
        for snippet in (".a { color: #123456; }",
                        ".a {\n  background: rgba(1, 2, 3, 0.4);\n}",
                        ".a { border-color: hsl(20 30% 40%); }"):
            with self.subTest(snippet=snippet):
                self.assertTrue(colour_literals(snippet))
        # And it must not trip on tokens, mixes, keywords or a selector that
        # looks like a hex value.
        for snippet in (".a { color: var(--pt-text); }",
                        ".a { background: color-mix(in srgb, var(--pt-gold) 40%, transparent); }",
                        ".a { background: transparent; border-color: currentColor; }",
                        "#fade { color: var(--pt-text); }"):
            with self.subTest(snippet=snippet):
                self.assertEqual([], colour_literals(snippet))


class ThemeToggleTest(unittest.TestCase):
    """The decision DESIGN.md records: an explicit setting, OS default first."""

    def test_both_frontends_offer_a_toggle(self):
        for name, html in {"web": WEB_HTML, "renderer": RENDERER_HTML}.items():
            with self.subTest(frontend=name):
                self.assertIn('id="theme-toggle"', html)
                self.assertIn('aria-pressed="false"', html)

    def test_the_attribute_is_set_from_the_app_root_not_a_stylesheet(self):
        for name, script in {"web": WEB_JS, "renderer": RENDERER_JS}.items():
            with self.subTest(frontend=name):
                self.assertIn("document.documentElement", script)
                self.assertIn("dataset.theme", script)
                self.assertIn("premiumtv.theme", script)          # remembered choice
                self.assertIn("prefers-color-scheme", script)     # first-visit default
                self.assertIn("matchMedia", script)
        for name, sheet in {"web": WEB, "renderer": RENDERER}.items():
            with self.subTest(sheet=name):
                self.assertNotIn("data-theme", sheet)

    def test_the_choice_is_persisted_and_the_os_is_only_the_default(self):
        for name, script in {"web": WEB_JS, "renderer": RENDERER_JS}.items():
            with self.subTest(frontend=name):
                self.assertIn("localStorage.getItem", script)
                self.assertIn("localStorage.setItem", script)

    def test_design_md_records_the_decision(self):
        self.assertIn("explicit in-app setting", DESIGN)
        self.assertIn("premiumtv.theme", DESIGN)
        self.assertIn("prefers-color-scheme", DESIGN)


if __name__ == "__main__":
    unittest.main()
