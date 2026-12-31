"""The current release version has exactly one hand-edited source."""

from __future__ import annotations

import contextlib
import io
import sys
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import release_version  # noqa: E402
import version_sync  # noqa: E402
import new_version  # noqa: E402


class SingleSourceTests(unittest.TestCase):
    def test_the_version_file_is_valid_and_readable(self):
        version = release_version.current_version()
        self.assertRegex(version, r"^\d+\.\d+\.\d+(?:\.\d+)?$")
        self.assertEqual(
            release_version.android_version_code(version),
            release_version.current_version_code(),
        )

    def test_every_surface_agrees_with_the_version_file(self):
        self.assertEqual([], version_sync.check())

    def test_stale_current_stable_claims_in_readme_are_reported(self):
        problems = version_sync.stable_release_claim_problems(
            "1.1.13 is the stable release; 1.1.13 is the current stable release.",
            "1.1.19",
        )
        self.assertEqual(len(problems), 1)
        self.assertIn("1.1.13", problems[0])
        self.assertEqual(
            version_sync.stable_release_claim_problems(
                "1.1.19 is the current stable release.", "1.1.19"
            ),
            [],
        )

    def test_publication_rejects_an_unannounced_app_target(self):
        if release_version.current_version() == version_sync.PUBLISHED_VERSION:
            self.skipTest("target is already the published version")
        result = subprocess.run([sys.executable, str(ROOT / "scripts/version_sync.py"), "--check", "--for-publish"], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("cannot publish", result.stderr)

    def test_ci_runs_the_drift_check(self):
        workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        self.assertIn("scripts/version_sync.py", workflow)
        paths = workflow.split("paths:", 1)[1].split("permissions:", 1)[0]
        for required in ("VERSION", "README.md", "app-update-notice.json"):
            self.assertIn(required, paths, f"{required} must trigger the check")

    def test_drift_is_detected_when_the_version_file_moves_alone(self):
        original = release_version.VERSION_FILE
        with tempfile.NamedTemporaryFile("w", suffix="-VERSION", delete=False) as handle:
            handle.write("9.9.9\n")
            temporary = Path(handle.name)
        release_version.VERSION_FILE = temporary
        try:
            problems = version_sync.check()
        finally:
            release_version.VERSION_FILE = original
            temporary.unlink(missing_ok=True)
        self.assertTrue(problems, "a version bump without the other surfaces must fail")
        joined = "\n".join(problems)
        # Gradle itself cannot drift: it reads the generated properties. The
        # hand-written surfaces are what the check has to catch.
        for expected in ("version.properties", "package.json", "README.md",
                         "release-notes-9.9.9.md"):
            self.assertIn(expected, joined)


class PublishedReleaseWorkflowTests(unittest.TestCase):
    def test_check_published_cli_reports_the_drift(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        with mock.patch.object(new_version.release_version, "current_version",
                               return_value="1.1.47"):
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                status = new_version.main(["--check-published"], tags=["v1.1.48"])
        self.assertEqual(status, 1)
        self.assertIn("main VERSION (1.1.47) is behind newest published release v1.1.48",
                      stderr.getvalue())

    def test_release_verify_checks_main_with_tags_and_annotates_drift(self):
        workflow = (ROOT / ".github" / "workflows" / "release-verify.yml").read_text(
            encoding="utf-8")
        self.assertIn("ref: main", workflow)
        self.assertIn("fetch-depth: 0", workflow)
        self.assertIn("git fetch --tags origin", workflow)
        self.assertIn("scripts/new_version.py --check-published", workflow)
        self.assertIn("::error::", workflow)


if __name__ == "__main__":
    unittest.main()
