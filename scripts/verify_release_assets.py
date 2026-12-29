#!/usr/bin/env python3
"""Verify that a release carries the full installer set its builds promise.

The download site only promotes a release once its APK and four Mac installers
exist (``latest_complete_stable_release`` in ``scripts/build_site_data.py``),
and the in-app updaters only offer a release whose installer for their platform
is attached. Two releases were published *bare* - a tag, a title and notes, but
no APK and no disk images - and nothing failed: the tag looked published, the
site kept advertising the previous version, and only someone looking at the
release page noticed. This script is the one definition of "complete":

    PremiumTV-<version>-debug.apk
    PremiumTV-<mac>-mac-arm64.dmg      PremiumTV-<mac>-mac-arm64.pkg
    PremiumTV-<mac>-mac-x64.dmg        PremiumTV-<mac>-mac-x64.pkg
    PremiumTV-<version>-ios.ipa
    SHA256SUMS-android.txt             SHA256SUMS-macos.txt
    SHA256SUMS-ios.txt
    BUILD-SOURCE-android.txt           BUILD-SOURCE-macos.txt
    BUILD-SOURCE-ios.txt

``<mac>`` is the three-part version the Mac build can carry
(``release_version.macos_version``), so a historical four-part release is
checked against the compatibility-alias release that holds its Mac files.

That list is not written twice. ``PLATFORM_ASSETS`` is the one table: each
entry is a build's share of the release (its workflow and its file names), and
``required_assets()``, the build workflows and the publish gate all derive from
it. A new platform is one entry here and it joins every check at once; the
build workflows ask for their own share with ``--required --group <key>`` and
refuse to report success when a file they uploaded is not on the release.

Linux is deliberately optional: the publish workflow starts
``linux-build.yml`` but does not wait for it, because a Linux failure must not
hold the APK and the disk images hostage. ``optional_linux_assets()`` reports
the Linux files it has not seen as a note, never as a failure.

Usage::

    python3 scripts/verify_release_assets.py --version 1.1.29
    python3 scripts/verify_release_assets.py --tag v1.1.29 --releases releases.json
    python3 scripts/verify_release_assets.py --latest --json
    python3 scripts/verify_release_assets.py --tag v1.1.29 --wait 3900 --interval 60

Exit code 0 when the set is complete, 1 when it is not (including a ``--wait``
that reaches its deadline). ``--json`` prints the report instead of prose.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import release_version  # noqa: E402

OWNER = "cgyegcvcecvoc"
REPO = "PremiumTV"
RELEASES_URL = f"https://api.github.com/repos/{OWNER}/{REPO}/releases?per_page=100"
USER_AGENT = "PremiumTV-release-asset-verifier/1.0"


def tag_of(release: dict) -> str:
    return str(
        release.get("tag")
        or release.get("tag_name")
        or release.get("tagName")
        or ""
    )


def is_published(release: dict) -> bool:
    """A draft or a pre-release is invisible to the site and to both updaters."""
    draft = release.get("draft", release.get("isDraft"))
    prerelease = release.get("prerelease", release.get("isPrerelease"))
    return not draft and not prerelease


def assets_of(release: dict) -> dict[str, dict]:
    return {
        str(asset.get("name") or ""): asset
        for asset in release.get("assets") or []
        if isinstance(asset, dict)
    }


@dataclass(frozen=True)
class PlatformGroup:
    """One build's share of a release: the workflow and the files it attaches."""

    key: str
    build_workflow: str
    files: tuple[str, ...]
    # The first release that had to carry this platform's files. Releases cut
    # before it never had them (1.1.45 and earlier had no iOS IPA), so checking
    # a historical release must not invent a file that never existed.
    min_version: str = ""


# THE ONE LIST. required_assets() derives the required set from this table, the
# build workflows read their own share back with `--required --group <key>`,
# and tests/test_verify_release_assets.py appends a group to prove that a new
# platform joins the release gate without any second hard-coded list.
PLATFORM_ASSETS: tuple[PlatformGroup, ...] = (
    PlatformGroup(
        key="android",
        build_workflow="Build PremiumTV Android APK",
        files=(
            "PremiumTV-{version}-debug.apk",
            "SHA256SUMS-android.txt",
            "BUILD-SOURCE-android.txt",
        ),
    ),
    PlatformGroup(
        key="macos",
        build_workflow="Build PremiumTV macOS DMG + PKG",
        files=(
            "PremiumTV-{mac}-mac-arm64.dmg",
            "PremiumTV-{mac}-mac-arm64.pkg",
            "PremiumTV-{mac}-mac-x64.dmg",
            "PremiumTV-{mac}-mac-x64.pkg",
            "SHA256SUMS-macos.txt",
            "BUILD-SOURCE-macos.txt",
        ),
    ),
    PlatformGroup(
        key="ios",
        build_workflow="Build PremiumTV iOS IPA",
        files=(
            "PremiumTV-{version}-ios.ipa",
            "SHA256SUMS-ios.txt",
            "BUILD-SOURCE-ios.txt",
        ),
        min_version="1.1.46",
    ),
)


def group_applies(group: PlatformGroup, version: str) -> bool:
    """Whether ``group`` was part of a complete release at ``version``."""
    if not group.min_version:
        return True
    comparison = release_version.compare_versions(version, group.min_version)
    return comparison is None or comparison >= 0


def required_groups(version: str) -> list[dict]:
    """Each build's share of a complete release, with the names filled in."""
    mac = release_version.macos_version(version) or version
    return [
        {
            "key": group.key,
            "build_workflow": group.build_workflow,
            "files": [name.format(version=version, mac=mac) for name in group.files],
        }
        for group in PLATFORM_ASSETS
        if group_applies(group, version)
    ]


def required_assets(version: str) -> list[str]:
    """Every file a complete release must carry, in publishing order."""
    return [name for group in required_groups(version) for name in group["files"]]


def optional_linux_assets(version: str) -> list[str]:
    """The Linux set, attached by a build the publish workflow does not wait for."""
    names = [
        f"PremiumTV-{version}-linux-{arch}.{ext}"
        for arch in ("x64", "arm64")
        for ext in ("AppImage", "deb")
    ]
    names.append(f"PremiumTV-{version}-linux-x64.tar.xz")
    names += ["SHA256SUMS-linux.txt", "BUILD-SOURCE-linux.txt"]
    return names


def newest_stable_version(releases: list[dict]) -> str | None:
    best: str | None = None
    for release in releases:
        if not is_published(release):
            continue
        version = release_version.normalize_version(tag_of(release))
        if version is None:
            continue
        if best is None or release_version.compare_versions(version, best) == 1:
            best = version
    return best


def verify(releases: list[dict], version: str, *, require_linux: bool = False) -> dict:
    """Report whether ``version`` carries every required file.

    The return value is JSON-serialisable on purpose: the workflows print it
    with ``--json`` and read the same keys the tests assert on.
    """
    tag = f"v{version}"
    release = next((r for r in releases if tag_of(r) == tag), None)
    report: dict = {
        "tag": tag,
        "version": version,
        "url": "",
        "complete": False,
        "present": [],
        "missing": [],
        "empty": [],
        "linux_missing": [],
        "problems": [],
    }

    if release is None:
        report["problems"].append(f"{tag} is not a published release")
        report["missing"] = required_assets(version)
        report["linux_missing"] = optional_linux_assets(version)
        return report

    report["url"] = str(
        release.get("html_url")
        or f"https://github.com/{OWNER}/{REPO}/releases/tag/{tag}"
    )
    if not is_published(release):
        report["problems"].append(
            f"{tag} is a draft or pre-release; the download page and both updaters ignore it"
        )

    available = assets_of(release)
    # A four-part release keeps its Mac installers on the compatibility alias,
    # so a complete canonical release may borrow that release's files.
    mac = release_version.macos_version(version)
    if mac and mac != version:
        alias = next((r for r in releases if tag_of(r) == f"v{mac}"), None)
        for name, asset in assets_of(alias or {}).items():
            available.setdefault(name, asset)

    for name in required_assets(version):
        asset = available.get(name)
        if asset is None:
            report["missing"].append(name)
            continue
        if int(asset.get("size") or 0) <= 0:
            report["empty"].append(name)
            continue
        state = str(asset.get("state") or "uploaded")
        if state != "uploaded":
            report["problems"].append(f"{name} is {state}, not fully uploaded")
            continue
        report["present"].append(name)

    if report["missing"]:
        report["problems"].append(
            f"{len(report['missing'])} required file(s) are not attached: "
            + ", ".join(report["missing"])
        )
    if report["empty"]:
        report["problems"].append(
            "attached but empty: " + ", ".join(report["empty"])
        )

    report["linux_missing"] = [
        name for name in optional_linux_assets(version) if name not in available
    ]
    if require_linux and report["linux_missing"]:
        report["problems"].append(
            f"{len(report['linux_missing'])} Linux file(s) are not attached: "
            + ", ".join(report["linux_missing"])
        )

    report["complete"] = not report["problems"]
    return report


def load_releases_file(path: str | Path) -> list[dict]:
    """Read a release list (REST or ``gh release list``) or a single release."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = [data]
    if not isinstance(data, list):
        raise ValueError(f"{path} does not hold a release or a list of releases")
    return [release for release in data if isinstance(release, dict)]


def fetch_releases(token: str | None = None) -> list[dict]:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(RELEASES_URL, headers=headers)
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.load(response)
    if not isinstance(data, list):
        raise ValueError("the GitHub releases API did not return a list")
    return [release for release in data if isinstance(release, dict)]


def wait_for_complete(loader, version: str, seconds: int, interval: int,
                      *, require_linux: bool = False, log=print) -> dict:
    """Poll [loader] until [version] is complete or [seconds] have passed."""
    deadline = time.monotonic() + max(0, seconds)
    while True:
        report = verify(loader(), version, require_linux=require_linux)
        if report["complete"]:
            return report
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return report
        gaps = report["missing"] + report["empty"]
        log(f"waiting for {report['tag']}: {', '.join(gaps) or 'release metadata'}")
        time.sleep(min(interval, remaining))


def _problem(message: str) -> None:
    # Actions only surfaces "::error::" lines as annotations on the run, which
    # is how a bare release reaches someone who is not reading the raw log.
    prefix = "::error::" if os.environ.get("GITHUB_ACTIONS") == "true" else "FAIL: "
    print(f"{prefix}{message}", file=sys.stderr)


def resolve_version(args: argparse.Namespace) -> str | None:
    """The version to check: --version, --tag, or the VERSION file."""
    version = args.version or (args.tag or "").lstrip("v") or None
    if version is None:
        try:
            version = release_version.current_version()
        except ValueError as error:
            print(f"error: {error}", file=sys.stderr)
            return None
    normalized = release_version.normalize_version(version)
    if normalized is None:
        print(f"error: {version!r} is not a PremiumTV version", file=sys.stderr)
        return None
    return normalized


def required_payload(version: str, group: str = "") -> dict:
    """The required set, optionally for one build only, as a JSON-ready dict."""
    groups = required_groups(version)
    if group:
        groups = [entry for entry in groups if entry["key"] == group]
    files = [name for entry in groups for name in entry["files"]]
    return {"tag": f"v{version}", "version": version, "groups": groups,
            "required": files}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--version", help="version to verify (default: VERSION file)")
    parser.add_argument("--tag", help="release tag to verify, e.g. v1.1.29")
    parser.add_argument("--latest", action="store_true",
                        help="verify the newest published stable release")
    parser.add_argument("--releases", metavar="FILE",
                        help="read a release list from FILE instead of the GitHub API")
    parser.add_argument("--wait", type=int, default=0, metavar="SECONDS",
                        help="poll until the set is complete (0 checks once)")
    parser.add_argument("--interval", type=int, default=60, metavar="SECONDS",
                        help="seconds between --wait polls (default 60)")
    parser.add_argument("--require-linux", action="store_true",
                        help="treat the Linux installers as required")
    parser.add_argument("--required", action="store_true",
                        help="print the files --version must carry instead of verifying")
    parser.add_argument("--group", default="", metavar="KEY",
                        help="with --required: only this build's files (for example macos)")
    parser.add_argument("--json", action="store_true", help="print the report as JSON")
    args = parser.parse_args(argv)

    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")

    # --required answers a static question: it must work offline, so it returns
    # before anything reads the releases API.
    if args.required:
        version = resolve_version(args)
        if version is None:
            return 1
        known = {entry["key"] for entry in required_groups(version)}
        if args.group and args.group not in known:
            print(f"error: unknown build group {args.group!r}; known: {sorted(known)}",
                  file=sys.stderr)
            return 2
        payload = required_payload(version, args.group)
        if args.json:
            print(json.dumps(payload, indent=2, sort_keys=True))
        else:
            print("\n".join(payload["required"]))
        return 0

    if args.releases:
        def loader() -> list[dict]:
            return load_releases_file(args.releases)
    else:
        def loader() -> list[dict]:
            return fetch_releases(token)

    try:
        releases = loader()
    except (OSError, ValueError, urllib.error.URLError) as error:
        print(f"error: could not read the release list: {error}", file=sys.stderr)
        return 1

    if args.latest:
        version = newest_stable_version(releases)
        if version is None:
            print("error: no published stable release to verify", file=sys.stderr)
            return 1
    else:
        resolved = resolve_version(args)
        if resolved is None:
            return 1
        version = resolved

    # --json writes the report to stdout, and the publish workflow redirects
    # stdout into a file it then json.load()s. Waiting progress therefore goes
    # to stderr: when 1.1.30's pod took eight minutes to attach the APK and the
    # Mac installers, the "waiting for ..." lines landed in front of the JSON
    # and the publish job failed after the release was already complete.
    progress = print
    if args.json:
        def progress(message: str) -> None:
            print(message, file=sys.stderr)

    if args.wait > 0:
        report = wait_for_complete(loader, version, args.wait, max(1, args.interval),
                                   require_linux=args.require_linux,
                                   log=progress)
    else:
        report = verify(releases, version, require_linux=args.require_linux)

    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        count = len(report["present"])
        if report["complete"]:
            print(f"OK: {report['tag']} carries its full installer set ({count} files).")
        else:
            _problem(f"{report['tag']} does not carry its full installer set.")
            for problem in report["problems"]:
                _problem(problem)
        if report["linux_missing"]:
            print(f"NOTE: Linux installers still pending: {', '.join(report['linux_missing'])}")

    return 0 if report["complete"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
