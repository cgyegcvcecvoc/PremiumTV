"""The iPhone app: generated on purpose, signed by nobody, limited by policy.

These are the rules a reviewer would otherwise have to check by eye:

  * the Xcode project compiles every Swift file that exists (it is generated
    from the tree, so a new screen cannot be silently left out);
  * the App Transport Security exception names the hosts the *published
    playlists* reach over plain HTTP and nothing else — no
    `NSAllowsArbitraryLoads` anywhere;
  * the channel report posts the same JSON body, in the same order, with the
    same limits as `ChannelReport.kt`;
  * the CI workflow builds for the simulator on `macos-15` with no signing and
    no secret;
  * the signed TestFlight workflow is manual, keeps its signing material in
    GitHub Actions secrets and never submits for App Store review;
  * the version comes from `VERSION`, not from a literal in a Swift file;
  * no third-party package manager, no token and no relay host ships with the
    app.
"""

from __future__ import annotations

import json
import plistlib
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IOS = ROOT / "ios"
SOURCES = IOS / "PremiumTV"
PBXPROJ = IOS / "PremiumTV.xcodeproj" / "project.pbxproj"
SCHEME = IOS / "PremiumTV.xcodeproj" / "xcshareddata" / "xcschemes" / "PremiumTV.xcscheme"
INFO_PLIST = SOURCES / "Resources" / "Info.plist"
WORKFLOW = ROOT / ".github" / "workflows" / "ios-build.yml"
RELEASE_WORKFLOW = ROOT / ".github" / "workflows" / "ios-release.yml"
TESTFLIGHT_WORKFLOW = ROOT / ".github" / "workflows" / "ios-testflight.yml"
README = IOS / "README.md"
GENERATOR = IOS / "tools" / "build_project.py"

SWIFT = sorted(SOURCES.rglob("*.swift"))

# Frameworks a no-package app is allowed to import.
APPLE_MODULES = {
    "AVFoundation",
    "AVKit",
    "Combine",
    "CoreLocation",
    "Foundation",
    "SwiftUI",
    "UIKit",
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def swift_source() -> str:
    return "\n".join(read(path) for path in SWIFT)


def published_http_hosts() -> set[str]:
    """Plain-HTTP hosts in the files the app ships against (independent copy)."""
    hosts: set[str] = set()

    def add(url: str) -> None:
        match = re.match(r"^http://([^/?#]+)", url.strip(), re.IGNORECASE)
        if not match:
            return
        authority = match.group(1)
        host = authority.rsplit("@", 1)[-1].split(":")[0].strip().lower().rstrip(".")
        if host:
            hosts.add(host)

    for playlist in (ROOT / "categories" / "USA.m3u", ROOT / "playlists" / "live" / "USA.m3u"):
        for line in read(playlist).splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                add(line)

    document = json.loads(read(ROOT / "playlists" / "local-channels.json"))
    for market in document.get("markets") or []:
        for station in market.get("stations") or []:
            add(station.get("url") or "")
            for backup in station.get("backup_urls") or []:
                add(backup)

    hosts.discard("localhost")
    hosts.discard("127.0.0.1")
    return hosts


class GeneratedProjectTests(unittest.TestCase):
    def test_the_committed_project_matches_its_sources(self):
        # The project is derived from the Swift tree alone, so it can be held to
        # "always current" here. The ATS block is not: it follows the scrape
        # output, which the data workflows rewrite several times a day. Its
        # freshness is `build_project.py --check` in ios-build.yml, which also
        # regenerates it, so a playlist change cannot leave the app unable to
        # play a published feed. Keeping the two apart is what stops every
        # scrape from turning the unit suite red for a file no contributor
        # touched.
        result = subprocess.run(
            [sys.executable, str(GENERATOR), "--check-project"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual("", result.stderr)

    def test_every_swift_file_is_in_the_sources_build_phase(self):
        project = read(PBXPROJ)
        phase = re.search(r"isa = PBXSourcesBuildPhase;.*?files = \((.*?)\);", project, re.S)
        self.assertIsNotNone(phase, "the target has no sources build phase")
        compiled = set(re.findall(r"/\* (.+?) in Sources \*/", phase.group(1)))
        self.assertEqual({path.name for path in SWIFT}, compiled)
        self.assertGreaterEqual(len(SWIFT), 20)

    def test_the_project_is_reachable_by_its_scheme(self):
        self.assertTrue(SCHEME.is_file(), "a shared scheme is what `-scheme PremiumTV` needs")
        scheme = read(SCHEME)
        self.assertIn('BlueprintName = "PremiumTV"', scheme)
        self.assertIn('BuildableName = "PremiumTV.app"', scheme)
        self.assertIn('ReferencedContainer = "container:PremiumTV.xcodeproj"', scheme)


class AppIdentityTests(unittest.TestCase):
    def setUp(self):
        self.project = read(PBXPROJ)
        with INFO_PLIST.open("rb") as handle:
            self.plist = plistlib.load(handle)

    def test_the_bundle_identifier_is_the_published_one(self):
        self.assertIn("PRODUCT_BUNDLE_IDENTIFIER = com.premiumtv.app;", self.project)
        self.assertEqual("$(PRODUCT_BUNDLE_IDENTIFIER)", self.plist["CFBundleIdentifier"])

    def test_it_is_an_ios_17_app_built_without_signing(self):
        self.assertIn("IPHONEOS_DEPLOYMENT_TARGET = 17.0;", self.project)
        self.assertIn('SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";', self.project)
        self.assertIn("CODE_SIGNING_ALLOWED = NO;", self.project)
        self.assertIn("CODE_SIGNING_REQUIRED = NO;", self.project)
        self.assertIn('DEVELOPMENT_TEAM = "";', self.project)
        self.assertIn("INFOPLIST_FILE = PremiumTV/Resources/Info.plist;", self.project)

    def test_background_audio_and_local_channels_have_their_plist_entries(self):
        self.assertIn("audio", self.plist["UIBackgroundModes"])
        self.assertIn("NSLocationWhenInUseUsageDescription", self.plist)
        self.assertIn("UILaunchScreen", self.plist)

    def test_the_version_comes_from_the_version_file(self):
        version = read(ROOT / "VERSION").strip()
        self.assertIn(f"MARKETING_VERSION = {version};", self.project)
        for path in SWIFT:
            self.assertNotIn(f'"{version}"', read(path), f"{path.name} hard-codes the version")


class TransportSecurityTests(unittest.TestCase):
    def setUp(self):
        with INFO_PLIST.open("rb") as handle:
            self.plist = plistlib.load(handle)

    def test_no_broad_exception_is_declared(self):
        ats = self.plist["NSAppTransportSecurity"]
        for forbidden in (
            "NSAllowsArbitraryLoads",
            "NSAllowsArbitraryLoadsForMedia",
            "NSAllowsArbitraryLoadsInWebContent",
            "NSAllowsLocalNetworking",
        ):
            self.assertNotIn(forbidden, ats, f"{forbidden} would widen the exception")
        self.assertEqual({"NSExceptionDomains"}, set(ats))

    def test_the_exception_never_widens_past_the_published_playlists(self):
        domains = self.plist["NSAppTransportSecurity"]["NSExceptionDomains"]
        self.assertTrue(domains, "the app has to reach the published HTTP feeds somehow")
        self.assertGreaterEqual(len(domains), 20, "the published HTTP feeds span dozens of hosts")
        published = published_http_hosts()
        strangers = sorted(host for host in domains if host not in published)
        self.assertEqual(
            [],
            strangers,
            "every excepted host must be one the playlists publish a feed to; "
            "regenerate with `python3 ios/tools/build_project.py --write`",
        )
        for host, policy in domains.items():
            self.assertEqual(
                {"NSExceptionAllowsInsecureHTTPLoads"},
                set(policy),
                f"{host} carries more than the one insecure-load flag",
            )
            self.assertIs(True, policy["NSExceptionAllowsInsecureHTTPLoads"], host)

    def test_the_generator_derives_the_set_from_the_playlists(self):
        # Independent recomputation in `published_http_hosts`, above. If the two
        # ever disagree the plist is either too wide (a leak) or the generator
        # has drifted; both must fail loudly, and the repair is one command.
        from importlib import util

        spec = util.spec_from_file_location("ios_build_project", GENERATOR)
        module = util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(module)
        self.assertEqual(published_http_hosts(), set(module.published_http_hosts()))

    def test_the_app_asks_for_the_playlist_and_guide_the_work_order_names(self):
        source = read(SOURCES / "Data" / "LibraryLoader.swift")
        self.assertIn('"https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main"', source)
        self.assertIn('"/categories/USA.m3u"', source)
        self.assertIn('"/EPG/PremiumTV.xml"', source)
        self.assertIn('"/playlists/local-channels.json"', source)


class ReportParityTests(unittest.TestCase):
    """The iOS body has to be the Android body: the worker reads named fields."""

    def setUp(self):
        self.swift = read(SOURCES / "Data" / "ChannelReport.swift")
        self.kotlin = read(
            ROOT / "android/app/src/main/kotlin/com/premiumtv/app/data/ChannelReport.kt"
        )

    def test_both_clients_post_to_the_same_endpoint(self):
        endpoint = "https://premiumtv-reports-ceecjc.freebuff.site/report"
        self.assertIn(endpoint, self.swift)
        self.assertIn(endpoint, self.kotlin)

    def test_the_fields_and_their_order_match(self):
        swift_fields = re.search(
            r"let fields: \[\(String, String\)\] = \[(.*?)\]", self.swift, re.S
        )
        self.assertIsNotNone(swift_fields)
        swift_keys = re.findall(r'\("(\w+)", text\(', swift_fields.group(1))

        kotlin_fields = re.search(r"val fields = listOf\((.*?)\)\n", self.kotlin, re.S)
        self.assertIsNotNone(kotlin_fields)
        kotlin_keys = re.findall(r'"(\w+)" to text\(', kotlin_fields.group(1))

        self.assertEqual(["channel", "group", "url", "error", "appVersion", "platform"], swift_keys)
        self.assertEqual(kotlin_keys, swift_keys)

    def test_the_limits_and_the_integer_fields_match(self):
        for limit in ("120", "80", "1000", "100", "250"):
            self.assertIn(f"limit: {limit})", self.swift)
            self.assertRegex(self.kotlin, rf"text\(\w+, {limit}\)")
        self.assertIn("limit: maxURL)", self.swift)
        self.assertIn("maxURL = 1200", self.swift)
        self.assertIn("MAX_URL = 1200", self.kotlin)
        # serverIndex and serverCount are numbers, not strings, in both.
        self.assertIn('\\"serverIndex\\":', self.swift)
        self.assertIn('\\"serverCount\\":', self.swift)
        self.assertIn('\\"serverIndex\\":', self.kotlin)
        self.assertIn('\\"serverCount\\":', self.kotlin)

    def test_the_platform_line_says_ios(self):
        self.assertIn("PremiumTV iOS", read(SOURCES / "App" / "AppInfo.swift"))


class PackagingTests(unittest.TestCase):
    def test_no_third_party_package_manager_is_used(self):
        for name in (
            "Package.swift",
            "Package.resolved",
            "Podfile",
            "Podfile.lock",
            "Cartfile",
            "Cartfile.resolved",
        ):
            self.assertEqual([], list(IOS.rglob(name)), f"{name} would add a dependency")
        project = read(PBXPROJ)
        self.assertNotIn("XCRemoteSwiftPackageReference", project)
        self.assertNotIn("XCSwiftPackageProductDependency", project)

    def test_only_apple_frameworks_are_imported(self):
        imports = set()
        for path in SWIFT:
            imports.update(re.findall(r"^import (\w+)$", read(path), re.M))
        self.assertEqual(set(), imports - APPLE_MODULES)

    def test_no_token_or_relay_ships_with_the_app(self):
        source = swift_source()
        # A credential would appear as a literal or as an auth header. The
        # CoreLocation permission calls legitimately carry "Authorization" in
        # their API names, so look for the header spelling instead.
        for forbidden in ("GITHUB_TOKEN", "ghp_", "github_pat_", '"Authorization"',
                          "private_token", "Bearer "):
            self.assertNotIn(forbidden, source, f"{forbidden} must stay on the server")
        self.assertNotIn("premiumtv-relay", source)
        # The one endpoint the app may talk to besides the playlist hosts and
        # the report service is GitHub's raw content host.
        urls = set(re.findall(r"https://[a-z0-9.\-]+", source))
        self.assertEqual(
            {"https://raw.githubusercontent.com", "https://premiumtv-reports-ceecjc.freebuff.site",
             "https://github.com"},
            {url.lower() for url in urls},
        )

    def test_the_swift_is_the_only_source_language(self):
        self.assertEqual([], list(IOS.rglob("*.kt")))
        modules = {path.parent.name for path in SWIFT}
        self.assertTrue({"App", "Data", "Playback", "UI"} <= modules)


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.workflow = read(WORKFLOW)

    def test_it_builds_on_the_requested_runner_with_the_requested_command(self):
        self.assertIn("runs-on: macos-15", self.workflow)
        self.assertIn(
            "xcodebuild -scheme PremiumTV -destination 'generic/platform=iOS Simulator' build",
            self.workflow,
        )
        self.assertIn("working-directory: ios", self.workflow)
        self.assertIn("python3 ios/tools/build_project.py --check", self.workflow)

    def test_the_data_workflows_keep_the_ats_block_current(self):
        # The full `--check` is in ios-build.yml, which a scrape does not run.
        # Without this, a scrape that publishes a new plain-HTTP host would
        # commit a playlist the app cannot fully play until somebody noticed.
        for name in ("scrape.yml", "quick-update.yml"):
            text = read(ROOT / ".github" / "workflows" / name)
            with self.subTest(workflow=name):
                self.assertIn("python3 ios/tools/build_project.py --write", text)
                self.assertIn("python3 ios/tools/build_project.py --check", text)
                self.assertIn("ios/", re.search(r"git add (.+)", text).group(1),
                              "the regenerated project has to be committed with the playlist")

    def test_it_holds_no_signing_material(self):
        # Prose may *mention* provisioning profiles; the workflow must not use
        # one. These are the things a signing job cannot do without.
        for forbidden in ("secrets.", "security import", "codesign", ".p12",
                          "P12_", "provisioningProfiles", "allowProvisioningUpdates"):
            self.assertNotIn(forbidden, self.workflow, f"{forbidden} has no place in a simulator build")


class ReleaseWorkflowTests(unittest.TestCase):
    """The release workflow must produce a real, attachable, unsigned IPA."""

    def setUp(self):
        self.workflow = read(RELEASE_WORKFLOW)

    def test_it_builds_a_release_device_app_without_signing(self):
        self.assertIn("Build PremiumTV iOS IPA", self.workflow)
        self.assertIn("runs-on: macos-15", self.workflow)
        self.assertIn("workflow_dispatch:", self.workflow)
        self.assertIn("types: [published]", self.workflow)
        self.assertIn("-configuration Release", self.workflow)
        self.assertIn("-destination 'generic/platform=iOS'", self.workflow)
        self.assertIn("CODE_SIGNING_ALLOWED=NO", self.workflow)
        self.assertIn("CODE_SIGNING_REQUIRED=NO", self.workflow)
        self.assertIn("CODE_SIGN_IDENTITY=\"\"", self.workflow)
        self.assertIn("DEVELOPMENT_TEAM=\"\"", self.workflow)
        self.assertIn("python3 ios/tools/build_project.py --check", self.workflow)

    def test_it_packages_the_ipa_and_attaches_it_with_the_shared_table(self):
        self.assertIn("Payload", self.workflow)
        self.assertIn("PremiumTV-${version}-ios.ipa", self.workflow)
        self.assertIn("SHA256SUMS-ios.txt", self.workflow)
        self.assertIn("BUILD-SOURCE-ios.txt", self.workflow)
        self.assertIn("--required --group ios", self.workflow)
        self.assertIn("gh release upload \"$tag\"", self.workflow)
        self.assertIn("tag_build=true", self.workflow)
        self.assertIn("after the upload", self.workflow)
        self.assertIn("PremiumTV-ios-ipa", self.workflow)

    def test_it_holds_no_signing_material_or_secret(self):
        for forbidden in ("secrets.", "security import", "codesign", ".p12",
                          "P12_", "provisioningProfiles", "allowProvisioningUpdates"):
            self.assertNotIn(forbidden, self.workflow, f"{forbidden} has no place in an unsigned IPA build")

    def test_publish_and_verify_include_the_ios_build(self):
        publish = read(ROOT / ".github" / "workflows" / "publish-release.yml")
        verify = read(ROOT / ".github" / "workflows" / "release-verify.yml")
        self.assertIn('gh workflow run ios-release.yml --ref "$TAG"', publish)
        self.assertIn("Build PremiumTV iOS IPA", verify)


class TestFlightWorkflowTests(unittest.TestCase):
    """The signed build is manual, secret-fed and internal testing only."""

    SECRETS = (
        "IOS_DISTRIBUTION_CERTIFICATE_P12",
        "IOS_DISTRIBUTION_CERTIFICATE_PASSWORD",
        "IOS_PROVISIONING_PROFILE",
        "IOS_TEAM_ID",
        "IOS_APP_STORE_CONNECT_KEY_ID",
        "IOS_APP_STORE_CONNECT_ISSUER_ID",
        "IOS_APP_STORE_CONNECT_PRIVATE_KEY",
    )

    def setUp(self):
        self.workflow = read(TESTFLIGHT_WORKFLOW)

    def test_it_is_manual_only_and_stays_on_macos(self):
        self.assertIn("workflow_dispatch:", self.workflow)
        self.assertIn("runs-on: macos-15", self.workflow)
        # No automatic trigger: a signed upload must never start on its own.
        self.assertIsNone(re.search(r"^  (push|pull_request|release|schedule):", self.workflow, re.M))
        # No code-signing secret may reach the unsigned release build.
        release = read(RELEASE_WORKFLOW)
        for name in self.SECRETS:
            self.assertNotIn(name, release)

    def test_it_reads_every_signing_value_from_secrets(self):
        for name in self.SECRETS:
            self.assertIn(f"secrets.{name}", self.workflow, f"{name} must come from GitHub Actions secrets")
        # The secrets reach only temporary runner paths, never the checkout.
        self.assertIn('signing="$RUNNER_TEMP/ios-signing"', self.workflow)
        self.assertIn('key_dir="$HOME/.appstoreconnect/private_keys"', self.workflow)

    def test_it_archives_signs_and_uploads_with_the_api_key(self):
        for needle in (
            "security create-keychain",
            "security import",
            "security cms -D",
            "archive",
            "-exportArchive",
            "codesign --verify --deep --strict",
            "xcrun altool --upload-app",
            "--apiKey",
            "--apiIssuer",
            "if: always()",
            "security delete-keychain",
        ):
            self.assertIn(needle, self.workflow)

    def test_it_never_submits_for_review_or_creates_external_links(self):
        lowered = self.workflow.lower()
        for forbidden in ("submit-for-review", "submit_for_review", "app-store-version",
                          "beta-app-review", "public-link", "external-testers",
                          "appstoreversion"):
            self.assertNotIn(forbidden.lower(), lowered)
        self.assertIn("internal testing only", lowered)

    def test_the_readme_names_every_secret_and_the_install_steps(self):
        readme = read(README)
        for name in self.SECRETS:
            self.assertIn(name, readme, f"ios/README.md must explain {name}")
        self.assertIn("Signed TestFlight build", readme)
        self.assertIn("TestFlight", readme)
        self.assertIn("App Store Connect", readme)


if __name__ == "__main__":
    unittest.main()
