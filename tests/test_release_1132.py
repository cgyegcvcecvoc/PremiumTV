"""1.1.32 — Holiday polish: sync, notice and the M3UPT filter."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def notice_rules():
    return {rule["id"]: rule for rule in json.loads(text("app-update-notice.json"))["rules"]}


class Release1132Tests(unittest.TestCase):
    def test_the_release_is_synced_across_every_surface(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402
        import version_sync  # noqa: E402

        self.assertEqual(release_version.android_version_code("1.1.32"), 101_320_000)
        self.assertEqual(version_sync.PUBLISHED_VERSION, "1.1.32")
        self.assertEqual(version_sync.SITE_VERSION, "1.1.32")
        self.assertEqual(version_sync.check(), [])

        notes = text("release-notes-1.1.32.md")
        self.assertTrue(notes.startswith("# PremiumTV 1.1.32 — Holiday polish"))
        self.assertIn("versionCode `101320000`", notes)
        self.assertIn("## 2026-12-01 — Version 1.1.32", text("CHANGELOG.md"))

    def test_the_notes_follow_the_short_notes_rule(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "new_version.py"),
             "--check-notes", "1.1.32"],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_the_update_notice_moves_one_release_behind(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import release_version  # noqa: E402

        sunset = notice_rules()["update-below-newest"]
        self.assertEqual(sunset["max_version"], "1.1.31")
        parts = release_version.parse_version(sunset["max_version"])
        current = release_version.parse_version("1.1.32")
        # must cover every build below the current release and sit exactly one
        # patch behind it (a minor/major bump has no single predecessor)
        self.assertEqual(current[:2], parts[:2])
        self.assertEqual(current[2] - parts[2], 1)
        self.assertIn("1.1.32", sunset["surprise"])

    def test_the_public_surfaces_name_the_new_release(self):
        self.assertIn("**1.1.32** (Android `versionCode 101320000`)", text("README.md"))
        self.assertIn("## Current stable: 1.1.32", text("docs/README.md"))
        self.assertIn("Stable 1.1.32 · Holiday polish", text("hub/static/index.html"))
        self.assertNotIn("v1.1.31/PremiumTV-1.1.32", text("docs/blocked/index.html"))
        self.assertIn("releases/download/v1.1.32/PremiumTV-1.1.32-debug.apk",
                      text("docs/blocked/index.html"))

    def test_m3upt_keeps_official_groups_and_excludes_the_replay_panels(self):
        config = json.loads(text("sources.json"))
        by_name = {source["name"]: source for source in config["sources"]}
        m3upt = by_name["m3upt"]
        self.assertNotIn("include_groups", m3upt)
        self.assertEqual(m3upt["exclude_groups"], ["PCNELID", "Eixo do Mal", "IEGCQT", "DRM test"])

    def test_the_iptv_org_fallback_reads_the_branch_that_publishes(self):
        config = json.loads(text("sources.json"))
        by_name = {source["name"]: source for source in config["sources"]}
        org = by_name["iptv-org"]
        self.assertEqual(org["github"]["ref"], "gh-pages")
        for mirror in org["mirrors"]:
            self.assertIn("gh-pages", mirror)
        self.assertNotIn("@master", " ".join(org["mirrors"]))

    def test_the_discovery_fallbacks_carry_explicit_refs(self):
        approved = json.loads(text("playlists/discovery/approved-sources.json"))
        for source in approved["sources"]:
            gh = source.get("github")
            if gh is None:
                # no github block at all -> the Contents API fallback never
                # runs, so there is no ref to leak a default through
                continue
            self.assertTrue(gh.get("ref"), f"{source['name']} has no explicit github ref")

    def test_the_christmas_look_is_present_and_gated(self):
        for path, needle in (
            ("web/src/app.js", "markChristmasSeason"),
            ("macos/app/src/renderer/app.js", "markChristmasSeason"),
        ):
            self.assertIn(needle, text(path))
        self.assertIn("html.christmas", text("web/src/style.css"))
        self.assertIn("html.christmas", text("macos/app/src/renderer/app.css"))
        components = text("android/app/src/main/kotlin/com/premiumtv/app/ui/Components.kt")
        self.assertIn("christmasSeason()", components)
        theme = text("android/app/src/main/kotlin/com/premiumtv/app/ui/Theme.kt")
        self.assertIn("fun christmasSeason()", theme)


if __name__ == "__main__":
    unittest.main()
