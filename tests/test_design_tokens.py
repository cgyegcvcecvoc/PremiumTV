"""The one-palette contract: design/tokens.css is the only color source.

Both frontends must link the shared file, alias their legacy variables to it,
and carry it through their builds — so a contributor cannot invent a color in
either stylesheet without this suite noticing. See design/DESIGN.md.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TOKENS = [
    "bg", "nav", "surface", "surface-raised", "border",
    "text", "text-muted", "text-dim",
    "gold", "gold-deep", "gold-soft", "gold-glow",
    "gold", "gold-deep", "gold-soft", "paper", "blue",
    "live", "ok", "offline",
    "radius-sm", "radius-md", "radius-lg",
    "space-1", "space-2", "space-3", "space-4", "space-5", "space-6",
    "shadow-1", "shadow-2", "shadow-3",
    "font", "text-xs", "text-sm", "text-md", "text-lg", "text-xl",
]

WEB_ALIASES = {
    "--bg": "--pt-bg",
    "--surface": "--pt-surface",
    "--raised": "--pt-surface-raised",
    "--line": "--pt-border",
    "--text": "--pt-text",
    "--muted": "--pt-text-muted",
    "--gold": "--pt-gold",
    "--gold-soft": "--pt-gold-soft",
    "--green": "--pt-ok",
    "--red": "--pt-offline",
    "--font": "--pt-font",
}

RENDERER_ALIASES = {
    "--bg": "--pt-bg",
    "--bg-elevated": "--pt-surface",
    "--border": "--pt-border",
    "--text": "--pt-text",
    "--muted": "--pt-text-muted",
    "--gold": "--pt-gold",
    "--gold-deep": "--pt-gold-deep",
    "--paper": "--pt-paper",
    "--live": "--pt-live",
    "--accent": "--pt-blue",
    "--danger": "--pt-offline",
    "--ok": "--pt-ok",
    "--radius": "--pt-radius-md",
    "--font": "--pt-font",
}


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def root_block(css: str) -> str:
    match = re.search(r"(?:^|\n):root\s*\{(.*?)\}", css, re.S)
    return match.group(1) if match else ""


def documented_tokens(doc: str) -> set[str]:
    """Token names the doc mentions, expanding range notations like1…6."""
    found = set(re.findall(r"--pt-[a-z0-9-]+", doc))
    for prefix, start, end in re.findall(r"--pt-(space|shadow)-(\d)…(\d)", doc):
        found.update(f"--pt-{prefix}-{i}" for i in range(int(start), int(end) + 1))
    if "--pt-text-xs…xl" in doc:
        found.update(f"--pt-text-{size}" for size in ("xs", "sm", "md", "lg", "xl"))
    return found


class DesignTokenTests(unittest.TestCase):
    def test_token_file_defines_every_documented_token(self):
        css = read("design/tokens.css")
        doc = read("design/DESIGN.md")
        mentioned = documented_tokens(doc)
        for name in TOKENS:
            with self.subTest(token=name):
                self.assertRegex(css, rf"--pt-{re.escape(name)}:\s*\S+")
                self.assertIn(f"--pt-{name}", mentioned)

    def test_web_player_links_the_token_file_before_its_sheet(self):
        html = read("web/src/index.html")
        self.assertLess(html.index('href="tokens.css"'),
                        html.index('href="style.css"'))

    def test_desktop_renderer_links_the_token_file_before_its_sheet(self):
        html = read("macos/app/src/renderer/index.html")
        self.assertLess(html.index('href="tokens.css"'),
                        html.index('href="app.css"'))

    def test_both_builds_carry_the_token_file(self):
        # Web: build.py copies design/tokens.css into the published bundle.
        self.assertIn('"design" / "tokens.css"', read("web/tools/build.py"))
        # Web: the service worker precaches it with the rest of the core shell.
        self.assertIn('"tokens.css"', read("web/src/sw.js"))
        # Desktop: npm run assets copies it beside app.css (gitignored, derived).
        self.assertIn("'design', 'tokens.css'", read("macos/app/tools/copy_assets.js"))
        self.assertIn("macos/app/src/renderer/tokens.css", read(".gitignore"))

    def test_legacy_variables_alias_tokens_instead_of_hex(self):
        for sheet, aliases in (("web/src/style.css", WEB_ALIASES),
                               ("macos/app/src/renderer/app.css", RENDERER_ALIASES)):
            with self.subTest(sheet=sheet):
                block = root_block(read(sheet))
                self.assertTrue(block, f"no :root block found in {sheet}")
                for alias, token in aliases.items():
                    self.assertIn(f"{alias}: var({token})", block)
                # Palette literals are banned from :root; layout px and the
                # renderer's one translucent chrome surface are not colors.
                self.assertNotRegex(block, r"#[0-9a-fA-F]{3,8}\b")

    def test_status_colors_are_the_shared_three(self):
        # Live/ok/offline exist once, in the token file, with the documented
        # values — neither sheet redefines them.
        css = read("design/tokens.css")
        self.assertRegex(css, r"--pt-live:\s*#e2483c")
        self.assertRegex(css, r"--pt-ok:\s*#8bd4ad")
        self.assertRegex(css, r"--pt-offline:\s*#f49b94")


if __name__ == "__main__":
    unittest.main()
