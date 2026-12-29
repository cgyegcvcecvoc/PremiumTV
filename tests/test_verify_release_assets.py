"""Tests for scripts/verify_release_assets.py and the checks that use it.

A release that is missing its installers is invisible: the tag and notes exist,
the site keeps the previous version live and both updaters skip it. These tests
pin the expected set, the "bare release" verdict and the workflow wiring that
makes such a release fail a run instead of waiting to be noticed.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import verify_release_assets as verify  # noqa: E402


def release(version: str, names: list[str] | None = None, **overrides) -> dict:
    if names is None:
        names = verify.required_assets(version)
    data = {
        "tag_name": f"v{version}",
        "draft": False,
        "prerelease": False,
        "html_url": f"https://github.com/x/releases/tag/v{version}",
        "assets": [{"name": name, "size": 1024, "state": "uploaded"} for name in names],
    }
    data.update(overrides)
    return data


def text(path: str | Path) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


class ExpectedSetTests(unittest.TestCase):
    def test_the_required_set_is_every_platform_installer_and_its_provenance(self):
        names = set(verify.required_assets("1.1.29"))
        self.assertEqual(names, {
            "PremiumTV-1.1.29-debug.apk",
            "PremiumTV-1.1.29-mac-arm64.dmg",
            "PremiumTV-1.1.29-mac-arm64.pkg",
            "PremiumTV-1.1.29-mac-x64.dmg",
            "PremiumTV-1.1.29-mac-x64.pkg",
            "SHA256SUMS-android.txt",
            "SHA256SUMS-macos.txt",
            "BUILD-SOURCE-android.txt",
            "BUILD-SOURCE-macos.txt",
        })

    def test_the_ios_ipa_is_required_from_1_1_46(self):
        before = set(verify.required_assets("1.1.45"))
        self.assertNotIn("PremiumTV-1.1.45-ios.ipa", before)
        self.assertNotIn("SHA256SUMS-ios.txt", before)
        names = set(verify.required_assets("1.1.46"))
        self.assertIn("PremiumTV-1.1.46-ios.ipa", names)
        self.assertIn("SHA256SUMS-ios.txt", names)
        self.assertIn("BUILD-SOURCE-ios.txt", names)
        self.assertEqual([group["key"] for group in verify.required_groups("1.1.46")],
                         ["android", "macos", "ios"])

    def test_a_four_part_release_is_checked_against_its_mac_alias(self):
        # macOS packaging accepted three-part versions only; 1.0.6.1's Mac
        # installers live on v1.0.7 and must still satisfy the canonical tag.
        names = verify.required_assets("1.0.6.1")
        self.assertIn("PremiumTV-1.0.6.1-debug.apk", names)
        self.assertIn("PremiumTV-1.0.7-mac-arm64.dmg", names)

    def test_linux_is_optional_and_reported_separately(self):
        required = verify.required_assets("1.1.29")
        optional = verify.optional_linux_assets("1.1.29")
        self.assertFalse({name for name in optional} & set(required))
        self.assertIn("PremiumTV-1.1.29-linux-x64.AppImage", optional)
        self.assertIn("SHA256SUMS-linux.txt", optional)


EXTRA_PLATFORM = verify.PlatformGroup(
    key="windows",
    build_workflow="Build PremiumTV Windows",
    files=("PremiumTV-{version}-windows-x64.exe", "SHA256SUMS-windows.txt"),
)


class SingleSourceTests(unittest.TestCase):
    """The required set is derived from one table, so a platform cannot skip it."""

    def test_a_new_platform_joins_the_required_set_and_the_publish_gate(self):
        with mock.patch.object(verify, "PLATFORM_ASSETS",
                               verify.PLATFORM_ASSETS + (EXTRA_PLATFORM,)):
            names = verify.required_assets("1.1.29")
            self.assertIn("PremiumTV-1.1.29-windows-x64.exe", names)
            self.assertIn("SHA256SUMS-windows.txt", names)
            # One entry here is the whole registration: the gate that fails a
            # release now demands the new files with no YAML or test edit.
            present = [name for name in names if name != "SHA256SUMS-windows.txt"]
            report = verify.verify([release("1.1.29", names=present)], "1.1.29")
            self.assertFalse(report["complete"])
            self.assertEqual(report["missing"], ["SHA256SUMS-windows.txt"])
            self.assertEqual(
                [group["key"] for group in verify.required_groups("1.1.29")],
                ["android", "macos", "windows"],
            )

    def test_every_required_file_has_exactly_one_owning_build(self):
        owners: dict[str, list[str]] = {}
        for group in verify.required_groups("1.1.29"):
            self.assertTrue(group["build_workflow"], "a group must name its workflow")
            for name in group["files"]:
                owners.setdefault(name, []).append(group["key"])
        self.assertEqual(sorted(owners), sorted(verify.required_assets("1.1.29")))
        self.assertEqual({}, {name: keys for name, keys in owners.items() if len(keys) > 1})


class VerifyTests(unittest.TestCase):
    def test_a_complete_release_is_complete(self):
        report = verify.verify([release("1.1.29")], "1.1.29")
        self.assertTrue(report["complete"], report["problems"])
        self.assertEqual(report["missing"], [])
        self.assertEqual(len(report["present"]), len(verify.required_assets("1.1.29")))

    def test_a_bare_release_names_every_missing_file(self):
        report = verify.verify([release("1.1.29", names=[])], "1.1.29")
        self.assertFalse(report["complete"])
        self.assertEqual(set(report["missing"]), set(verify.required_assets("1.1.29")))
        self.assertTrue(any("not attached" in problem for problem in report["problems"]))
        self.assertEqual(report["tag"], "v1.1.29")
        self.assertIn("/releases/tag/v1.1.29", report["url"])

    def test_a_release_missing_only_its_ios_ipa_is_not_complete(self):
        present = [name for name in verify.required_assets("1.1.46")
                   if name != "PremiumTV-1.1.46-ios.ipa"]
        report = verify.verify([release("1.1.46", names=present)], "1.1.46")
        self.assertFalse(report["complete"])
        self.assertEqual(report["missing"], ["PremiumTV-1.1.46-ios.ipa"])

    def test_an_unpublished_version_is_not_complete(self):
        report = verify.verify([release("1.1.28")], "1.1.29")
        self.assertFalse(report["complete"])
        self.assertEqual(report["missing"], verify.required_assets("1.1.29"))

    def test_a_draft_release_is_not_an_installable_release(self):
        report = verify.verify([release("1.1.29", draft=True)], "1.1.29")
        self.assertFalse(report["complete"])
        self.assertTrue(any("draft or pre-release" in problem for problem in report["problems"]))

    def test_an_empty_upload_is_not_an_installer(self):
        data = release("1.1.29")
        data["assets"][0]["size"] = 0
        report = verify.verify([data], "1.1.29")
        self.assertFalse(report["complete"])
        self.assertEqual(report["empty"], [data["assets"][0]["name"]])

    def test_missing_linux_does_not_fail_the_release_but_is_reported(self):
        report = verify.verify([release("1.1.29")], "1.1.29")
        self.assertTrue(report["complete"], report["problems"])
        self.assertTrue(report["linux_missing"])
        strict = verify.verify([release("1.1.29")], "1.1.29", require_linux=True)
        self.assertFalse(strict["complete"])

    def test_a_four_part_release_borrows_the_alias_mac_installers(self):
        canonical = release("1.0.6.1", [
            "PremiumTV-1.0.6.1-debug.apk", "SHA256SUMS-android.txt",
            "BUILD-SOURCE-android.txt",
        ])
        alias = release("1.0.7", [
            "PremiumTV-1.0.7-debug.apk", "SHA256SUMS-android.txt",
            "BUILD-SOURCE-android.txt",
            "PremiumTV-1.0.7-mac-arm64.dmg", "PremiumTV-1.0.7-mac-arm64.pkg",
            "PremiumTV-1.0.7-mac-x64.dmg", "PremiumTV-1.0.7-mac-x64.pkg",
            "SHA256SUMS-macos.txt", "BUILD-SOURCE-macos.txt",
        ])
        report = verify.verify([canonical, alias], "1.0.6.1")
        self.assertTrue(report["complete"], report["problems"])

    def test_latest_is_the_numerically_newest_published_stable_release(self):
        releases = [
            release("1.1.9"),
            release("1.1.10"),
            release("1.1.11", prerelease=True),
            release("1.1.12", draft=True),
        ]
        self.assertEqual(verify.newest_stable_version(releases), "1.1.10")

    def test_waiting_stops_as_soon_as_the_set_is_complete(self):
        calls = {"count": 0}

        def loader():
            calls["count"] += 1
            # The APK and the Mac files arrive on the second poll.
            return [release("1.1.29")] if calls["count"] > 1 else [release("1.1.29", names=[])]

        report = verify.wait_for_complete(loader, "1.1.29", seconds=5, interval=0,
                                          log=lambda _: None)
        self.assertTrue(report["complete"])
        self.assertEqual(calls["count"], 2)


class CommandLineTests(unittest.TestCase):
    def run_cli(self, *args: str, env: dict | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "verify_release_assets.py"), *args],
            cwd=ROOT, capture_output=True, text=True, timeout=120, env=env,
        )

    def test_a_bare_release_exits_one_and_says_what_is_missing(self):
        # The prefix depends on where it runs: a plain "FAIL:" outside Actions,
        # an "::error::" annotation inside it (see the next test). Pin the plain
        # one here instead of inheriting the runner's variable.
        env = {key: value for key, value in os.environ.items() if key != "GITHUB_ACTIONS"}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "releases.json"
            path.write_text(json.dumps([release("1.1.29", names=["PremiumTV-1.1.29-debug.apk"])]),
                            encoding="utf-8")
            result = self.run_cli("--version", "1.1.29", "--releases", str(path), env=env)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("FAIL:", result.stderr)
        self.assertIn("PremiumTV-1.1.29-mac-arm64.dmg", result.stderr)

    def test_actions_turns_the_failure_into_an_annotation(self):
        env = {**os.environ, "GITHUB_ACTIONS": "true"}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "releases.json"
            path.write_text(json.dumps([release("1.1.29", names=[])]), encoding="utf-8")
            result = self.run_cli("--version", "1.1.29", "--releases", str(path), env=env)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("::error::", result.stderr)
        self.assertNotIn("FAIL:", result.stderr)

    def test_json_output_stays_parseable_while_it_waits(self):
        """--wait progress goes to stderr, never into the JSON on stdout.

        1.1.30's publish job redirected `--json` into release-assets.json; the
        APK and Mac installers took eight minutes, the "waiting for ..." lines
        went into the same file, and the summary step died on json.load() after
        the release was already published.
        """
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "releases.json"
            path.write_text(json.dumps([release("1.1.29", names=[])]), encoding="utf-8")
            result = self.run_cli("--tag", "v1.1.29", "--releases", str(path),
                                  "--json", "--wait", "1", "--interval", "1")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        report = json.loads(result.stdout)  # would raise on a stray log line
        self.assertFalse(report["complete"])
        self.assertIn("waiting for v1.1.29", result.stderr)

    def test_a_complete_release_exits_zero_and_json_matches_its_verdict(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "releases.json"
            path.write_text(json.dumps([release("1.1.29")]), encoding="utf-8")
            plain = self.run_cli("--tag", "v1.1.29", "--releases", str(path))
            as_json = self.run_cli("--tag", "v1.1.29", "--releases", str(path), "--json")
        self.assertEqual(plain.returncode, 0, plain.stdout + plain.stderr)
        self.assertIn("OK: v1.1.29", plain.stdout)
        self.assertIn("Linux installers still pending", plain.stdout)
        self.assertEqual(as_json.returncode, 0)
        report = json.loads(as_json.stdout)
        self.assertTrue(report["complete"])
        self.assertEqual(report["tag"], "v1.1.29")


class RequiredCliTests(unittest.TestCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "verify_release_assets.py"), *args],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )

    def test_one_build_can_ask_for_its_own_files_offline(self):
        result = self.run_cli("--version", "1.1.29", "--required", "--group", "macos")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout.split(), verify.required_groups("1.1.29")[1]["files"])

    def test_the_whole_required_set_is_available_as_json(self):
        result = self.run_cli("--version", "1.1.29", "--required", "--json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["required"], verify.required_assets("1.1.29"))
        self.assertEqual([group["key"] for group in payload["groups"]], ["android", "macos"])
        self.assertEqual([group["build_workflow"] for group in payload["groups"]],
                         ["Build PremiumTV Android APK", "Build PremiumTV macOS DMG + PKG"])

    def test_the_ios_build_asks_for_its_own_files_offline(self):
        result = self.run_cli("--version", "1.1.46", "--required", "--group", "ios")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout.split(), [
            "PremiumTV-1.1.46-ios.ipa",
            "SHA256SUMS-ios.txt",
            "BUILD-SOURCE-ios.txt",
        ])

    def test_an_unknown_group_is_refused(self):
        result = self.run_cli("--version", "1.1.29", "--required", "--group", "beos")
        self.assertEqual(result.returncode, 2)
        self.assertIn("unknown build group", result.stderr)


class WorkflowWiringTests(unittest.TestCase):
    def test_the_publish_workflow_waits_with_the_verifier_then_confirms_the_site(self):
        workflow = text(".github/workflows/publish-release.yml")
        wait = workflow.index('scripts/verify_release_assets.py --tag "$TAG" --wait')
        dispatch = workflow.index("gh workflow run pages.yml --ref main")
        confirm = workflow.index("if promotes_version; then")
        self.assertLess(wait, dispatch)
        self.assertLess(dispatch, confirm)
        # "Requested a redeploy" is not success: the live page must name the
        # release, and there is a second attempt before the job fails.
        self.assertIn("data/site.json", workflow)
        self.assertIn("for attempt in 1 2", workflow)
        self.assertIn("::error::$TAG is complete, but the download site", workflow)

    def test_the_scheduled_check_runs_the_verifier_and_reports_a_bare_release(self):
        workflow = text(".github/workflows/release-verify.yml")
        self.assertIn("cron:", workflow)
        self.assertIn("workflow_dispatch:", workflow)
        for name in ("Build PremiumTV Android APK", "Build PremiumTV macOS DMG + PKG",
                     "Build PremiumTV Linux AppImage + DEB", "Build PremiumTV iOS IPA"):
            self.assertIn(name, workflow)
        for marker in ("verify_release_assets.py", "--latest", "issues: write",
                       "gh issue create", "steps.verify.outputs.tag"):
            self.assertIn(marker, workflow)

    def test_the_pages_redeploy_uses_the_same_definition(self):
        workflow = text(".github/workflows/pages.yml")
        self.assertIn('scripts/verify_release_assets.py --tag "$TAG" --wait', workflow)
        self.assertNotIn('required="PremiumTV-$version-debug.apk"', workflow)

    def test_publish_starts_the_ios_build_at_the_release_tag(self):
        workflow = text(".github/workflows/publish-release.yml")
        self.assertIn('gh workflow run ios-release.yml --ref "$TAG"', workflow)
        self.assertIn("ios-release.yml", workflow)

    def test_the_publish_gate_cannot_end_green_on_an_incomplete_report(self):
        workflow = text(".github/workflows/publish-release.yml")
        # The verifier exits non-zero on an incomplete set; the step that reads
        # its JSON locks the same door a second time.
        self.assertIn('sys.exit(1)', workflow)
        self.assertIn('if not report["complete"]:', workflow)
        self.assertIn('--wait 3900', workflow)

    def test_each_build_checks_its_own_upload_and_fails_a_tag_build_loudly(self):
        for path, group in ((".github/workflows/android-build.yml", "android"),
                            (".github/workflows/macos-build.yml", "macos"),
                            (".github/workflows/ios-release.yml", "ios")):
            with self.subTest(workflow=path):
                workflow = text(path)
                attach = workflow[workflow.index("Attach the"):]
                # The expected names come from the shared table, not a copy.
                self.assertIn(f'--required --group {group}', attach)
                # A tag build that attaches nothing is an error, not a quiet exit.
                self.assertIn("tag_build=true", attach)
                self.assertIn("::error::", attach)
                # Uploading is followed by reading the release back.
                self.assertIn("after the upload", attach)

    def test_the_scheduled_check_waits_for_the_tags_other_builds(self):
        workflow = text(".github/workflows/release-verify.yml")
        wait = workflow.index("Let the other installer builds finish")
        verify_step = workflow.index("Verify the installer set")
        self.assertLess(wait, verify_step)
        for marker in ("workflow_run.head_branch", '"in_progress"', "sleep 30"):
            self.assertIn(marker, workflow)

    def test_no_workflow_keeps_a_second_copy_of_the_asset_list(self):
        # A count or a version-pinned name in YAML is how a new platform used
        # to skip the gate: the list lives in the verifier only.
        for path in (".github/workflows/publish-release.yml",
                     ".github/workflows/android-build.yml",
                     ".github/workflows/macos-build.yml",
                     ".github/workflows/ios-release.yml",
                     ".github/workflows/release-verify.yml"):
            with self.subTest(workflow=path):
                workflow = text(path)
                # No count and no find-pattern list standing in for the table.
                self.assertNotIn('-lt 5', workflow)
                self.assertNotIn('PremiumTV-${version}-mac-*', workflow)
                self.assertNotIn('mapfile -t files < <(find installers', workflow)


if __name__ == "__main__":
    unittest.main()
