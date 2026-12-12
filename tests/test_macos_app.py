"""Integration checks for the macOS app.

The sandbox cannot run a Mac, but these checks guard the contracts most likely
to drift, in the same spirit as tests/test_android_refresh.py:

  * the in-app refresh slots must mirror the repository publishers;
  * the schedule must use the repository time zone and the publish grace;
  * refresh must be conditional (ETag/Last-Modified) yet manually bypassable,
    serialized and atomically published;
  * the app must declare macOS 12 and an Electron that still runs on it;
  * a macOS runner must produce the .dmg and .pkg.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAC = ROOT / "macos" / "app"
SCHEDULE = MAC / "src" / "main" / "refresh-schedule.js"
REPOSITORY = MAC / "src" / "main" / "repository.js"
BUILDER = MAC / "electron-builder.yml"
PACKAGE = MAC / "package.json"
WORKFLOW = ROOT / ".github" / "workflows" / "macos-build.yml"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def daily_slots(path: Path) -> set[tuple[int, int]]:
    return {
        (int(hour), int(minute))
        for minute, hour in re.findall(r'cron:\s*"(\d+)\s+(\d+)\s+\*\s+\*\s+\*"', text(path))
    }


class MacRefreshScheduleTests(unittest.TestCase):
    def test_app_slots_match_all_daily_data_publishers(self):
        expected: set[tuple[int, int]] = set()
        for name in ("scrape.yml", "quick-update.yml", "epg-build.yml"):
            expected |= daily_slots(ROOT / ".github" / "workflows" / name)

        source = text(SCHEDULE)
        actual = {
            (int(hour), int(minute))
            for hour, minute in re.findall(r"\{\s*hour:\s*(\d+),\s*minute:\s*(\d+)\s*\}", source)
        }
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), 13)

    def test_schedule_uses_repository_timezone_and_publish_grace(self):
        source = text(SCHEDULE)
        self.assertIn("'America/New_York'", source)
        self.assertRegex(source, r"PUBLISHING_GRACE_MINUTES\s*=\s*45")

    def test_refresh_is_conditional_serialized_and_atomic(self):
        repository = text(REPOSITORY)
        self.assertIn("const conditional = !isManual &&", repository)
        self.assertIn("serialize", repository)
        self.assertIn("If-None-Match", repository)
        self.assertIn("If-Modified-Since", repository)
        self.assertIn("stagingDir", repository)
        self.assertIn("backupDir", repository)
        self.assertIn("await fsp.rename(this.stagingDir, this.cacheDir)", repository)

    def test_settings_force_refresh_and_reset_exist(self):
        renderer = text(MAC / "src" / "renderer" / "app.js")
        self.assertIn("Force refresh", renderer)
        self.assertIn("Reset to bundled copy", renderer)
        self.assertIn("Check for bugs", renderer)
        self.assertIn("runRefresh(true, 'force-refresh')", renderer)
        self.assertIn("runRefresh(false, 'check-now')", renderer)


class MacPackagingTests(unittest.TestCase):
    def test_minimum_system_version_is_macos_12(self):
        self.assertIn('minimumSystemVersion: "12.0"', text(BUILDER))

    def test_electron_is_pinned_to_a_monterey_capable_major(self):
        # Electron 44 dropped macOS 12, so the app must stay on 43 while the
        # supported floor is Monterey. The pin is the version that shipped
        # before Dependabot's 43.8.7 -> 45.6.1 bump (issue #180).
        electron = json.loads(text(PACKAGE))["devDependencies"]["electron"]
        major = int(re.search(r"(\d+)", electron).group(1))
        self.assertLess(major, 44, "Electron >= 44 cannot run on macOS 12")
        # 43.x minor/patch bumps stay allowed (Dependabot's ignore rule covers
        # majors only); the lockfile test below proves they land together.
        self.assertRegex(electron, r"^43\.\d+\.\d+$")

    def test_the_lockfile_agrees_with_the_declared_electron_pin(self):
        # issue #180: package.json and the lockfile disagreed with the test and
        # with builder.config.yml. A pin nobody installs is not a pin.
        electron = json.loads(text(PACKAGE))["devDependencies"]["electron"]
        lock = json.loads(text(MAC / "package-lock.json"))
        self.assertEqual(lock["packages"][""]["devDependencies"]["electron"], electron)
        self.assertEqual(lock["packages"]["node_modules/electron"]["version"], electron)

    def test_dependabot_may_not_bump_electron_past_the_floor(self):
        # The rule that stops issue #180 recurring lives in .github/dependabot.yml.
        dependabot = text(ROOT / ".github" / "dependabot.yml")
        macos_block = dependabot.split('directory: "/macos/app"', 1)[1]
        macos_block = macos_block.split("package-ecosystem", 1)[0]
        self.assertIn("dependency-name: \"electron\"", macos_block)
        self.assertIn("version-update:semver-major", macos_block)

    def test_builder_declares_dmg_and_pkg_targets(self):
        builder = text(BUILDER)
        self.assertIn("dmg", builder)
        self.assertIn("pkg:", builder)

    def test_workflow_builds_dmg_and_pkg_on_macos(self):
        workflow = text(WORKFLOW)
        self.assertIn("runs-on: macos", workflow)
        self.assertIn("dmg", workflow)
        self.assertIn("pkg", workflow)

    def test_every_mac_package_is_built_with_publish_never(self):
        # electron-builder's default "onTagOrDraft" publish tries to upload to
        # the GitHub release itself, needs GH_TOKEN, and exits 1 after the DMGs
        # are built - which kept the "Attach the installers" step from running,
        # so v1.1.18 and v1.1.19 shipped with no Mac installers. The workflow
        # builds here and uploads in a later step, so nothing may publish.
        workflow = text(WORKFLOW)
        invocations = [line for line in workflow.splitlines()
                       if "electron-builder --mac" in line]
        self.assertEqual(len(invocations), 3, invocations)
        for line in invocations:
            self.assertIn("--publish never", line)
        self.assertNotIn("--publish always", workflow)

    def test_android_only_bridge_release_skips_the_mac_build(self):
        # The v1.0.8.2 bridge is a four-part release with no three-part Mac
        # alias. macOS cannot package it, so the release run must skip the Mac
        # steps green instead of failing the whole release. Manual dispatch
        # still fails, since asking for a Mac build of an invalid version is a
        # real mistake worth surfacing.
        workflow = text(WORKFLOW)
        self.assertIn('echo "skip=true" >> "$GITHUB_OUTPUT"', workflow)
        self.assertIn('if [ "$GITHUB_EVENT_NAME" = "release" ]', workflow)
        # The manual-dispatch path keeps the hard failure.
        self.assertIn("no three-part alias exists", workflow)

        # Every step after version resolution has to honour the flag, so a new
        # packaging step cannot silently run against an empty MACOS_VERSION.
        lines = workflow.splitlines()
        resolve_index = next(
            i for i, line in enumerate(lines) if "id: release-config" in line
        )
        step_starts = [
            i for i, line in enumerate(lines)
            if i > resolve_index and line.lstrip().startswith("- name:")
        ]
        self.assertTrue(step_starts, "the workflow must define build steps")
        for index, start in enumerate(step_starts):
            end = step_starts[index + 1] if index + 1 < len(step_starts) else len(lines)
            condition = [line.strip() for line in lines[start + 1:end]
                         if line.strip().startswith("if:")]
            self.assertTrue(condition, f"step {lines[start].strip()} has no if: guard")
            self.assertTrue(
                "steps.release_config.outputs.skip" in condition[0]
                or condition[0] == "if: always()",
                f"step {lines[start].strip()} is not covered by the skip flag",
            )


if __name__ == "__main__":
    unittest.main()
