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
        # The current-version surfaces moved past 1.1.32 and are pinned by
        # test_release_1133.py; 1.1.32's notes and changelog entry stay here.
        # The prepared app target may be ahead of the published release.
        current = release_version.current_version()
        self.assertGreaterEqual(
            release_version.compare_versions(current, version_sync.PUBLISHED_VERSION), 0
        )
        self.assertGreaterEqual(
            release_version.compare_versions(current, version_sync.SITE_VERSION), 0
        )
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

    # The "one release behind" notice and the current-release surface checks
    # moved to tests/test_release_1133.py with the 1.1.33 cut.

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

    def test_no_christmas_code_remains(self):
        # 1.1.49 removed the temporary seasonal look from every surface:
        # no gate, no skin, no baubles, no ribbon and no tagline remain.
        for path in (
            "web/src/app.js",
            "web/src/style.css",
            "macos/app/src/renderer/app.js",
            "macos/app/src/renderer/app.css",
            "docs/index.html",
            "docs/assets/style.css",
            "hub/static/index.html",
            "hub/static/assets/style.css",
            "android/app/src/main/kotlin/com/premiumtv/app/ui/Components.kt",
            "android/app/src/main/kotlin/com/premiumtv/app/ui/Theme.kt",
        ):
            with self.subTest(path=path):
                body = text(path)
                self.assertNotIn("christmas", body.lower())
                self.assertNotIn("holiday-ribbon", body)
                self.assertNotIn("Season’s greetings", body)
                self.assertNotIn("Season's greetings", body)


if __name__ == "__main__":
    unittest.main()
