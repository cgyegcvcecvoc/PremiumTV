#!/usr/bin/env python3
"""Generate the iOS project files that must agree with the repository.

Two things in `ios/` are machine-written and must never be hand-edited:

    ios/PremiumTV.xcodeproj/project.pbxproj        the Xcode project
    ios/PremiumTV/Resources/Info.plist             its ATS exception block

The project file is a list of the Swift files that exist. A hand-maintained
list rots the first time somebody adds a screen, and the symptom is a build that
succeeds while quietly leaving the new file out. Here the list *is* the
directory: add `ios/PremiumTV/UI/Whatever.swift`, run this script, and it is in
the target. `--check-project` (what `tests/test_ios_app.py` runs) fails
when the committed project disagrees with the tree.

The App Transport Security block is generated from the published playlists
instead of being typed by hand, because that is the only honest way to say
"plain HTTP is allowed, but only to the hosts this repository actually
publishes":

    categories/USA.m3u               the playlist the app loads
    playlists/live/USA.m3u           the feed the local-channel document points at
    playlists/local-channels.json    station and backup URLs

Every `http://` host in those files becomes one `NSExceptionDomains` entry with
`NSExceptionAllowsInsecureHTTPLoads`. HTTPS hosts need no exception, and
nothing else is widened: this script refuses to write the plist if
`NSAllowsArbitraryLoads` appears anywhere in it.

    python3 ios/tools/build_project.py --write          # regenerate both
    python3 ios/tools/build_project.py --check          # verify both (iOS CI)
    python3 ios/tools/build_project.py --check-project  # the project only (tests)

The split matters because the two files answer to different things. The project
depends on the Swift tree alone, so a test can demand it always be current. The
ATS block depends on the *scrape output*, which the scheduled workflows rewrite
several times a day; the iOS workflow regenerates or fails on it, where a stale
list would otherwise ship an app that cannot play a published feed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IOS = ROOT / "ios"
SOURCES = IOS / "PremiumTV"
PROJECT = IOS / "PremiumTV.xcodeproj"
INFO_PLIST = SOURCES / "Resources" / "Info.plist"

# The version is never typed here: it is read from the repository's VERSION.
sys.path.insert(0, str(ROOT / "scripts"))
import release_version  # noqa: E402

BUNDLE_ID = "com.premiumtv.app"
TARGET_NAME = "PremiumTV"
UITEST_TARGET = "PremiumTVUITests"
UITEST_SOURCES = IOS / UITEST_TARGET
DEPLOYMENT_TARGET = "17.0"

ATS_BEGIN = "\t\t<!-- BEGIN GENERATED ATS EXCEPTIONS (ios/tools/build_project.py) -->\n"
ATS_END = "\t\t<!-- END GENERATED ATS EXCEPTIONS -->\n"

PLAYLIST_SOURCES = (
    ROOT / "categories" / "USA.m3u",
    ROOT / "playlists" / "live" / "USA.m3u",
    ROOT / "playlists" / "local-channels.json",
)

HTTP_URL = re.compile(r"^http://([^/?#]+)", re.IGNORECASE)


def oid(seed: str) -> str:
    """A stable 24-character object id, so regenerating produces no diff noise."""
    return hashlib.sha256(seed.encode("utf-8")).hexdigest()[:24].upper()


def quote(value: str) -> str:
    if re.fullmatch(r"[A-Za-z0-9_./$()]+", value):
        return value
    return '"' + value.replace('"', '\\"') + '"'


def comment(value: str) -> str:
    return "/* " + value + " */"


# --------------------------------------------------------------------------- #
# App Transport Security exceptions
# --------------------------------------------------------------------------- #


def published_http_hosts() -> list[str]:
    """Every host the published files reach over plain HTTP, sorted."""
    hosts: set[str] = set()

    for path in PLAYLIST_SOURCES:
        if not path.is_file():
            raise SystemExit(f"[ios] missing published file: {path.relative_to(ROOT)}")
        if path.suffix == ".json":
            document = json.loads(path.read_text(encoding="utf-8"))
            for market in document.get("markets") or []:
                for station in market.get("stations") or []:
                    urls = [station.get("url") or ""]
                    urls.extend(station.get("backup_urls") or [])
                    for url in urls:
                        add_host(hosts, url)
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            add_host(hosts, line)

    # ATS does not police loopback; nothing published goes there, and an
    # exception for it would be a hole rather than a fix.
    for name in ("localhost", "127.0.0.1"):
        hosts.discard(name)
    return sorted(hosts)


def add_host(hosts: set[str], url: str) -> None:
    match = HTTP_URL.match(url.strip())
    if not match:
        return
    authority = match.group(1)
    host = authority.rsplit("@", 1)[-1].split(":")[0].strip().lower().rstrip(".")
    if host:
        hosts.add(host)


def render_ats_block(hosts: list[str]) -> str:
    lines = [ATS_BEGIN]
    if hosts:
        lines.append("\t\t<key>NSExceptionDomains</key>\n")
        lines.append("\t\t<dict>\n")
        for host in hosts:
            lines.append(f"\t\t\t<key>{host}</key>\n")
            lines.append("\t\t\t<dict>\n")
            lines.append("\t\t\t\t<key>NSExceptionAllowsInsecureHTTPLoads</key>\n")
            lines.append("\t\t\t\t<true/>\n")
            lines.append("\t\t\t</dict>\n")
        lines.append("\t\t</dict>\n")
    lines.append(ATS_END)
    return "".join(lines)


def render_info_plist() -> str:
    text = INFO_PLIST.read_text(encoding="utf-8")
    if ATS_BEGIN not in text or ATS_END not in text:
        raise SystemExit(
            "[ios] Info.plist has lost its generated ATS markers; restore "
            f"{ATS_BEGIN.strip()} and {ATS_END.strip()}"
        )
    start = text.index(ATS_BEGIN)
    end = text.index(ATS_END) + len(ATS_END)
    rendered = text[:start] + render_ats_block(published_http_hosts()) + text[end:]
    widened = [
        key
        for key in ("NSAllowsArbitraryLoads", "NSAllowsArbitraryLoadsForMedia",
                    "NSAllowsArbitraryLoadsInWebContent")
        if f"<key>{key}</key>" in rendered
    ]
    if widened:
        raise SystemExit(
            "[ios] refusing to write Info.plist: "
            + ", ".join(widened)
            + " would remove the limit this exception list exists for"
        )
    return rendered


# --------------------------------------------------------------------------- #
# Xcode project
# --------------------------------------------------------------------------- #

TARGET_SETTINGS = {
    "ASSETCATALOG_COMPILER_APPICON_NAME": "AppIcon",
    "ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME": "AccentColor",
    "CODE_SIGNING_ALLOWED": "NO",
    "CODE_SIGNING_REQUIRED": "NO",
    "CODE_SIGN_IDENTITY": '""',
    "DEVELOPMENT_TEAM": '""',
    "ENABLE_PREVIEWS": "YES",
    "GENERATE_INFOPLIST_FILE": "NO",
    "INFOPLIST_FILE": "PremiumTV/Resources/Info.plist",
    "LD_RUNPATH_SEARCH_PATHS": '(\n\t\t\t\t\t"$(inherited)",\n\t\t\t\t\t"@executable_path/Frameworks",\n\t\t\t\t)',
    "PRODUCT_BUNDLE_IDENTIFIER": BUNDLE_ID,
    "PRODUCT_NAME": '"$(TARGET_NAME)"',
    "SUPPORTED_PLATFORMS": '"iphoneos iphonesimulator"',
    "SWIFT_EMIT_LOC_STRINGS": "YES",
    "SWIFT_VERSION": "5.0",
    "TARGETED_DEVICE_FAMILY": '"1,2"',
}

UITEST_SETTINGS = {
    "CODE_SIGNING_ALLOWED": "NO",
    "CODE_SIGNING_REQUIRED": "NO",
    "CODE_SIGN_IDENTITY": '""',
    "DEVELOPMENT_TEAM": '""',
    "GENERATE_INFOPLIST_FILE": "YES",
    "PRODUCT_BUNDLE_IDENTIFIER": BUNDLE_ID + ".uitests",
    "PRODUCT_NAME": '"$(TARGET_NAME)"',
    "SUPPORTED_PLATFORMS": '"iphoneos iphonesimulator"',
    "SWIFT_VERSION": "5.0",
    "TARGETED_DEVICE_FAMILY": '"1,2"',
    "TEST_TARGET_NAME": TARGET_NAME,
}

PROJECT_SETTINGS = {
    "ALWAYS_SEARCH_USER_PATHS": "NO",
    "CLANG_ENABLE_MODULES": "YES",
    "CLANG_ENABLE_OBJC_ARC": "YES",
    "CLANG_WARN_DOCUMENTATION_COMMENTS": "YES",
    "CLANG_WARN_UNSAFE_BUFFER_USAGE": "YES",
    "ENABLE_STRICT_OBJC_MSGSEND": "YES",
    "GCC_C_LANGUAGE_STANDARD": "gnu17",
    "GCC_NO_COMMON_BLOCKS": "YES",
    "IPHONEOS_DEPLOYMENT_TARGET": DEPLOYMENT_TARGET,
    "SDKROOT": "iphoneos",
    "SWIFT_EMIT_LOC_STRINGS": "YES",
    # Swift 5 language mode with minimal concurrency checking: the app's state
    # is main-actor isolated on purpose, and the parsers are plain structs.
    "SWIFT_STRICT_CONCURRENCY": "minimal",
}

DEBUG_SETTINGS = {
    "COPY_PHASE_STRIP": "NO",
    "DEBUG_INFORMATION_FORMAT": "dwarf",
    "ENABLE_TESTABILITY": "YES",
    "GCC_DYNAMIC_NO_PIC": "NO",
    "GCC_OPTIMIZATION_LEVEL": "0",
    "GCC_PREPROCESSOR_DEFINITIONS": '(\n\t\t\t\t\t"DEBUG=1",\n\t\t\t\t\t"$(inherited)",\n\t\t\t\t)',
    "MTL_ENABLE_DEBUG_INFO": "INCLUDE_SOURCE",
    "ONLY_ACTIVE_ARCH": "YES",
    "SWIFT_ACTIVE_COMPILATION_CONDITIONS": "DEBUG",
    "SWIFT_OPTIMIZATION_LEVEL": '"-Onone"',
}

RELEASE_SETTINGS = {
    "COPY_PHASE_STRIP": "NO",
    "DEBUG_INFORMATION_FORMAT": '"dwarf-with-dsym"',
    "ENABLE_NS_ASSERTIONS": "NO",
    "MTL_ENABLE_DEBUG_INFO": "NO",
    "SWIFT_COMPILATION_MODE": "wholemodule",
    "SWIFT_OPTIMIZATION_LEVEL": '"-O"',
    "VALIDATE_PRODUCT": "YES",
}


def source_files() -> list[Path]:
    files = [path for path in SOURCES.rglob("*.swift") if path.is_file()]
    files += [path for path in SOURCES.rglob("*.xcassets") if path.is_dir()]
    files += [path for path in SOURCES.rglob("Info.plist") if path.is_file()]
    return sorted(files, key=lambda path: path.relative_to(SOURCES).as_posix())


def uitest_files() -> list[Path]:
    if not UITEST_SOURCES.is_dir():
        return []
    files = [path for path in UITEST_SOURCES.rglob("*.swift") if path.is_file()]
    return sorted(files, key=lambda path: path.relative_to(UITEST_SOURCES).as_posix())


def file_type(path: Path) -> str:
    if path.suffix == ".swift":
        return "sourcecode.swift"
    if path.suffix == ".xcassets":
        return "folder.assetcatalog"
    if path.suffix == ".plist":
        return "text.plist.xml"
    return "text"


def build_tree(paths: list[Path]) -> dict:
    tree: dict = {}
    for path in paths:
        parts = path.relative_to(SOURCES).parts
        node = tree
        for part in parts[:-1]:
            node = node.setdefault(part, {})
        node[parts[-1]] = path
    return tree


def render_pbxproj() -> str:
    version = release_version.current_version()
    build_number = release_version.android_version_code(version)
    files = source_files()
    tree = build_tree(files)
    tests = uitest_files()

    swift_files = [path for path in files if path.suffix == ".swift"]
    resource_files = [path for path in files if path.suffix == ".xcassets"]

    target_id = oid("target:" + TARGET_NAME)
    project_id = oid("project:" + TARGET_NAME)
    product_id = oid("product:PremiumTV.app")
    main_group = oid("group:<root>")
    products_group = oid("group:Products")
    sources_phase = oid("phase:Sources")
    frameworks_phase = oid("phase:Frameworks")
    resources_phase = oid("phase:Resources")
    project_config_list = oid("configlist:project")
    target_config_list = oid("configlist:target")
    project_debug = oid("config:project:Debug")
    project_release = oid("config:project:Release")
    target_debug = oid("config:target:Debug")
    target_release = oid("config:target:Release")
    uitest_target_id = oid("target:" + UITEST_TARGET)
    uitest_product_id = oid("product:PremiumTVUITests.xctest")
    uitest_group_id = oid("group:<uitests>")
    uitest_sources_phase = oid("phase:UITestSources")
    uitest_frameworks_phase = oid("phase:UITestFrameworks")
    uitest_resources_phase = oid("phase:UITestResources")
    uitest_config_list = oid("configlist:uitest")
    uitest_debug = oid("config:uitest:Debug")
    uitest_release = oid("config:uitest:Release")
    uitest_proxy_id = oid("proxy:uitest")
    uitest_dependency_id = oid("dependency:uitest")

    out: list[str] = []
    out.append("// !$*UTF8*$!\n")
    out.append("{\n")
    out.append("\tarchiveVersion = 1;\n")
    out.append("\tclasses = {\n\t};\n")
    out.append("\tobjectVersion = 56;\n")
    out.append("\tobjects = {\n")

    # --- PBXBuildFile
    out.append("\n/* Begin PBXBuildFile section */\n")
    for path in swift_files:
        rel = path.relative_to(SOURCES).as_posix()
        out.append(
            f"\t\t{oid('build:' + rel)} {comment(path.name + ' in Sources')} = "
            f"{{isa = PBXBuildFile; fileRef = {oid('file:' + rel)} {comment(path.name)}; }};\n"
        )
    for path in resource_files:
        rel = path.relative_to(SOURCES).as_posix()
        out.append(
            f"\t\t{oid('build:' + rel)} {comment(path.name + ' in Resources')} = "
            f"{{isa = PBXBuildFile; fileRef = {oid('file:' + rel)} {comment(path.name)}; }};\n"
        )
    for path in tests:
        rel = path.relative_to(UITEST_SOURCES).as_posix()
        out.append(
            f"\t\t{oid('uitest-build:' + rel)} {comment(path.name + ' in Sources')} = "
            f"{{isa = PBXBuildFile; fileRef = {oid('uitest-file:' + rel)} {comment(path.name)}; }};\n"
        )
    out.append("/* End PBXBuildFile section */\n")

    # --- PBXContainerItemProxy
    out.append("\n/* Begin PBXContainerItemProxy section */\n")
    out.append(
        f"\t\t{uitest_proxy_id} {comment('PBXContainerItemProxy')} = {{\n"
        "\t\t\tisa = PBXContainerItemProxy;\n"
        f"\t\t\tcontainerPortal = {project_id} {comment('Project object')};\n"
        "\t\t\tproxyType = 1;\n"
        f"\t\t\tremoteGlobalIDString = {target_id};\n"
        f"\t\t\tremoteInfo = {TARGET_NAME};\n"
        "\t\t};\n"
    )
    out.append("/* End PBXContainerItemProxy section */\n")

    # --- PBXFileReference
    out.append("\n/* Begin PBXFileReference section */\n")
    for path in files:
        rel = path.relative_to(SOURCES).as_posix()
        out.append(
            f"\t\t{oid('file:' + rel)} {comment(path.name)} = {{isa = PBXFileReference; "
            f"lastKnownFileType = {file_type(path)}; path = {quote(path.name)}; "
            'sourceTree = "<group>"; };\n'
        )
    for path in tests:
        rel = path.relative_to(UITEST_SOURCES).as_posix()
        out.append(
            f"\t\t{oid('uitest-file:' + rel)} {comment(path.name)} = {{isa = PBXFileReference; "
            f"lastKnownFileType = sourcecode.swift; path = {quote(path.name)}; "
            'sourceTree = "<group>"; };\n'
        )
    out.append(
        f"\t\t{product_id} {comment('PremiumTV.app')} = {{isa = PBXFileReference; "
        'explicitFileType = wrapper.application; includeInIndex = 0; path = PremiumTV.app; '
        "sourceTree = BUILT_PRODUCTS_DIR; };\n"
    )
    out.append(
        f"\t\t{uitest_product_id} {comment('PremiumTVUITests.xctest')} = {{isa = PBXFileReference; "
        'explicitFileType = wrapper.cfbundle; includeInIndex = 0; path = PremiumTVUITests.xctest; '
        "sourceTree = BUILT_PRODUCTS_DIR; };\n"
    )
    out.append("/* End PBXFileReference section */\n")

    # --- PBXFrameworksBuildPhase
    out.append("\n/* Begin PBXFrameworksBuildPhase section */\n")
    out.append(
        f"\t\t{frameworks_phase} {comment('Frameworks')} = {{\n"
        "\t\t\tisa = PBXFrameworksBuildPhase;\n"
        "\t\t\tbuildActionMask = 2147483647;\n"
        "\t\t\tfiles = (\n\t\t\t);\n"
        "\t\t\trunOnlyForDeploymentPostprocessing = 0;\n"
        "\t\t};\n"
    )
    out.append(
        f"\t\t{uitest_frameworks_phase} {comment('Frameworks')} = {{\n"
        "\t\t\tisa = PBXFrameworksBuildPhase;\n"
        "\t\t\tbuildActionMask = 2147483647;\n"
        "\t\t\tfiles = (\n\t\t\t);\n"
        "\t\t\trunOnlyForDeploymentPostprocessing = 0;\n"
        "\t\t};\n"
    )
    out.append("/* End PBXFrameworksBuildPhase section */\n")

    # --- PBXGroup
    out.append("\n/* Begin PBXGroup section */\n")

    def group_block(rel: str, name: str, children: dict, is_source_root: bool) -> str:
        group_id = oid("group:<sources>") if is_source_root else oid("group:" + rel)
        lines: list[str] = []
        for key in sorted(children):
            value = children[key]
            child_rel = f"{rel}/{key}" if rel else key
            if isinstance(value, dict):
                lines.append(f"\t\t\t\t{oid('group:' + child_rel)} {comment(key)},\n")
            else:
                rel_path = value.relative_to(SOURCES).as_posix()
                lines.append(f"\t\t\t\t{oid('file:' + rel_path)} {comment(key)},\n")
        header = f"\t\t{group_id} {comment(name)} = {{\n" if name else f"\t\t{group_id} = {{\n"
        body = "\t\t\tisa = PBXGroup;\n\t\t\tchildren = (\n" + "".join(lines) + "\t\t\t);\n"
        if is_source_root:
            body += "\t\t\tpath = PremiumTV;\n"
        elif rel:
            body += f"\t\t\tpath = {quote(name)};\n"
        body += '\t\t\tsourceTree = "<group>";\n\t\t};\n'
        return header + body

    def render_tree(rel: str, name: str, children: dict, is_source_root: bool) -> str:
        text = group_block(rel, name, children, is_source_root)
        for key in sorted(children):
            value = children[key]
            if isinstance(value, dict):
                child_rel = f"{rel}/{key}" if rel else key
                text += render_tree(child_rel, key, value, False)
        return text

    out.append(
        f"\t\t{main_group} = {{\n"
        "\t\t\tisa = PBXGroup;\n"
        "\t\t\tchildren = (\n"
        f"\t\t\t\t{oid('group:<sources>')} {comment(TARGET_NAME)},\n"
        f"\t\t\t\t{uitest_group_id} {comment(UITEST_TARGET)},\n"
        f"\t\t\t\t{products_group} {comment('Products')},\n"
        "\t\t\t);\n"
        '\t\t\tsourceTree = "<group>";\n'
        "\t\t};\n"
    )
    out.append(render_tree("", "", tree, True))
    out.append(
        f"\t\t{uitest_group_id} {comment(UITEST_TARGET)} = {{\n"
        "\t\t\tisa = PBXGroup;\n"
        "\t\t\tchildren = (\n"
        + "".join(
            f"\t\t\t\t{oid('uitest-file:' + path.relative_to(UITEST_SOURCES).as_posix())} "
            f"{comment(path.name)},\n"
            for path in tests
        )
        + "\t\t\t);\n"
        f"\t\t\tpath = {quote(UITEST_TARGET)};\n"
        '\t\t\tsourceTree = "<group>";\n'
        "\t\t};\n"
    )
    out.append(
        f"\t\t{products_group} {comment('Products')} = {{\n"
        "\t\t\tisa = PBXGroup;\n"
        "\t\t\tchildren = (\n"
        f"\t\t\t\t{product_id} {comment('PremiumTV.app')},\n"
        f"\t\t\t\t{uitest_product_id} {comment('PremiumTVUITests.xctest')},\n"
        "\t\t\t);\n"
        "\t\t\tname = Products;\n"
        '\t\t\tsourceTree = "<group>";\n'
        "\t\t};\n"
    )
    out.append("/* End PBXGroup section */\n")

    # --- PBXNativeTarget
    target_config_comment = comment('Build configuration list for PBXNativeTarget "' + TARGET_NAME + '"')
    project_config_comment = comment('Build configuration list for PBXProject "' + TARGET_NAME + '"')

    out.append("\n/* Begin PBXNativeTarget section */\n")
    out.append(
        f"\t\t{target_id} {comment(TARGET_NAME)} = {{\n"
        "\t\t\tisa = PBXNativeTarget;\n"
        f"\t\t\tbuildConfigurationList = {target_config_list} "
        f"{target_config_comment};\n"
        "\t\t\tbuildPhases = (\n"
        f"\t\t\t\t{sources_phase} {comment('Sources')},\n"
        f"\t\t\t\t{frameworks_phase} {comment('Frameworks')},\n"
        f"\t\t\t\t{resources_phase} {comment('Resources')},\n"
        "\t\t\t);\n"
        "\t\t\tbuildRules = (\n\t\t\t);\n"
        "\t\t\tdependencies = (\n\t\t\t);\n"
        f"\t\t\tname = {TARGET_NAME};\n"
        f"\t\t\tproductName = {TARGET_NAME};\n"
        f"\t\t\tproductReference = {product_id} {comment('PremiumTV.app')};\n"
        '\t\t\tproductType = "com.apple.product-type.application";\n'
        "\t\t};\n"
    )
    uitest_config_comment = comment('Build configuration list for PBXNativeTarget "' + UITEST_TARGET + '"')
    out.append(
        f"\t\t{uitest_target_id} {comment(UITEST_TARGET)} = {{\n"
        "\t\t\tisa = PBXNativeTarget;\n"
        f"\t\t\tbuildConfigurationList = {uitest_config_list} {uitest_config_comment};\n"
        "\t\t\tbuildPhases = (\n"
        f"\t\t\t\t{uitest_sources_phase} {comment('Sources')},\n"
        f"\t\t\t\t{uitest_frameworks_phase} {comment('Frameworks')},\n"
        f"\t\t\t\t{uitest_resources_phase} {comment('Resources')},\n"
        "\t\t\t);\n"
        "\t\t\tbuildRules = (\n\t\t\t);\n"
        "\t\t\tdependencies = (\n"
        f"\t\t\t\t{uitest_dependency_id} {comment('PBXTargetDependency')},\n"
        "\t\t\t);\n"
        f"\t\t\tname = {UITEST_TARGET};\n"
        f"\t\t\tproductName = {UITEST_TARGET};\n"
        f"\t\t\tproductReference = {uitest_product_id} {comment('PremiumTVUITests.xctest')};\n"
        '\t\t\tproductType = "com.apple.product-type.bundle.ui-testing";\n'
        "\t\t};\n"
    )
    out.append("/* End PBXNativeTarget section */\n")

    # --- PBXProject
    out.append("\n/* Begin PBXProject section */\n")
    out.append(
        f"\t\t{project_id} {comment('Project object')} = {{\n"
        "\t\t\tisa = PBXProject;\n"
        "\t\t\tattributes = {\n"
        "\t\t\t\tBuildIndependentTargetsInParallel = 1;\n"
        "\t\t\t\tLastSwiftUpdateCheck = 1600;\n"
        "\t\t\t\tLastUpgradeCheck = 1600;\n"
        "\t\t\t\tTargetAttributes = {\n"
        f"\t\t\t\t\t{target_id} = {{\n"
        "\t\t\t\t\t\tCreatedOnToolsVersion = 16.0;\n"
        "\t\t\t\t\t};\n"
        f"\t\t\t\t\t{uitest_target_id} = {{\n"
        "\t\t\t\t\t\tCreatedOnToolsVersion = 16.0;\n"
        f"\t\t\t\t\t\tTestTargetID = {target_id};\n"
        "\t\t\t\t\t};\n"
        "\t\t\t\t};\n"
        "\t\t\t};\n"
        f"\t\t\tbuildConfigurationList = {project_config_list} "
        f"{project_config_comment};\n"
        '\t\t\tcompatibilityVersion = "Xcode 14.0";\n'
        "\t\t\tdevelopmentRegion = en;\n"
        "\t\t\thasScannedForEncodings = 0;\n"
        "\t\t\tknownRegions = (\n\t\t\t\ten,\n\t\t\t\tBase,\n\t\t\t);\n"
        f"\t\t\tmainGroup = {main_group};\n"
        f"\t\t\tproductRefGroup = {products_group} {comment('Products')};\n"
        '\t\t\tprojectDirPath = "";\n'
        '\t\t\tprojectRoot = "";\n'
        "\t\t\ttargets = (\n"
        f"\t\t\t\t{target_id} {comment(TARGET_NAME)},\n"
        f"\t\t\t\t{uitest_target_id} {comment(UITEST_TARGET)},\n"
        "\t\t\t);\n"
        "\t\t};\n"
    )
    out.append("/* End PBXProject section */\n")

    # --- PBXResourcesBuildPhase
    out.append("\n/* Begin PBXResourcesBuildPhase section */\n")
    out.append(
        f"\t\t{resources_phase} {comment('Resources')} = {{\n"
        "\t\t\tisa = PBXResourcesBuildPhase;\n"
        "\t\t\tbuildActionMask = 2147483647;\n"
        "\t\t\tfiles = (\n"
        + "".join(
            f"\t\t\t\t{oid('build:' + path.relative_to(SOURCES).as_posix())} {comment(path.name + ' in Resources')},\n"
            for path in resource_files
        )
        + "\t\t\t);\n"
        "\t\t\trunOnlyForDeploymentPostprocessing = 0;\n"
        "\t\t};\n"
    )
    out.append(
        f"\t\t{uitest_resources_phase} {comment('Resources')} = {{\n"
        "\t\t\tisa = PBXResourcesBuildPhase;\n"
        "\t\t\tbuildActionMask = 2147483647;\n"
        "\t\t\tfiles = (\n\t\t\t);\n"
        "\t\t\trunOnlyForDeploymentPostprocessing = 0;\n"
        "\t\t};\n"
    )
    out.append("/* End PBXResourcesBuildPhase section */\n")

    # --- PBXSourcesBuildPhase
    out.append("\n/* Begin PBXSourcesBuildPhase section */\n")
    out.append(
        f"\t\t{sources_phase} {comment('Sources')} = {{\n"
        "\t\t\tisa = PBXSourcesBuildPhase;\n"
        "\t\t\tbuildActionMask = 2147483647;\n"
        "\t\t\tfiles = (\n"
        + "".join(
            f"\t\t\t\t{oid('build:' + path.relative_to(SOURCES).as_posix())} {comment(path.name + ' in Sources')},\n"
            for path in swift_files
        )
        + "\t\t\t);\n"
        "\t\t\trunOnlyForDeploymentPostprocessing = 0;\n"
        "\t\t};\n"
    )
    out.append(
        f"\t\t{uitest_sources_phase} {comment('Sources')} = {{\n"
        "\t\t\tisa = PBXSourcesBuildPhase;\n"
        "\t\t\tbuildActionMask = 2147483647;\n"
        "\t\t\tfiles = (\n"
        + "".join(
            f"\t\t\t\t{oid('uitest-build:' + path.relative_to(UITEST_SOURCES).as_posix())} "
            f"{comment(path.name + ' in Sources')},\n"
            for path in tests
        )
        + "\t\t\t);\n"
        "\t\t\trunOnlyForDeploymentPostprocessing = 0;\n"
        "\t\t};\n"
    )
    out.append("/* End PBXSourcesBuildPhase section */\n")

    # --- PBXTargetDependency
    out.append("\n/* Begin PBXTargetDependency section */\n")
    out.append(
        f"\t\t{uitest_dependency_id} {comment('PBXTargetDependency')} = {{\n"
        "\t\t\tisa = PBXTargetDependency;\n"
        f"\t\t\ttarget = {target_id} {comment(TARGET_NAME)};\n"
        f"\t\t\ttargetProxy = {uitest_proxy_id} {comment('PBXContainerItemProxy')};\n"
        "\t\t};\n"
    )
    out.append("/* End PBXTargetDependency section */\n")

    # --- XCBuildConfiguration
    def settings_block(settings: dict[str, str]) -> str:
        return "".join(f"\t\t\t\t{key} = {value};\n" for key, value in settings.items())

    project_settings = dict(PROJECT_SETTINGS)
    project_settings["MARKETING_VERSION"] = version
    project_settings["CURRENT_PROJECT_VERSION"] = str(build_number)

    target_settings = dict(TARGET_SETTINGS)
    target_settings["MARKETING_VERSION"] = version
    target_settings["CURRENT_PROJECT_VERSION"] = str(build_number)
    uitest_settings = dict(UITEST_SETTINGS)

    out.append("\n/* Begin XCBuildConfiguration section */\n")
    for config_id, name, settings in (
        (project_debug, "Debug", {**project_settings, **DEBUG_SETTINGS}),
        (project_release, "Release", {**project_settings, **RELEASE_SETTINGS}),
        (target_debug, "Debug", target_settings),
        (target_release, "Release", target_settings),
        (uitest_debug, "Debug", uitest_settings),
        (uitest_release, "Release", uitest_settings),
    ):
        out.append(
            f"\t\t{config_id} {comment(name)} = {{\n"
            "\t\t\tisa = XCBuildConfiguration;\n"
            "\t\t\tbuildSettings = {\n"
            + settings_block(dict(sorted(settings.items())))
            + "\t\t\t};\n"
            f"\t\t\tname = {name};\n"
            "\t\t};\n"
        )
    out.append("/* End XCBuildConfiguration section */\n")

    # --- XCConfigurationList
    out.append("\n/* Begin XCConfigurationList section */\n")
    for list_id, owner, debug_id, release_id in (
        (project_config_list, f'Build configuration list for PBXProject "{TARGET_NAME}"', project_debug, project_release),
        (target_config_list, f'Build configuration list for PBXNativeTarget "{TARGET_NAME}"', target_debug, target_release),
        (uitest_config_list, f'Build configuration list for PBXNativeTarget "{UITEST_TARGET}"', uitest_debug, uitest_release),
    ):
        out.append(
            f"\t\t{list_id} {comment(owner)} = {{\n"
            "\t\t\tisa = XCConfigurationList;\n"
            "\t\t\tbuildConfigurations = (\n"
            f"\t\t\t\t{debug_id} {comment('Debug')},\n"
            f"\t\t\t\t{release_id} {comment('Release')},\n"
            "\t\t\t);\n"
            "\t\t\tdefaultConfigurationIsVisible = 0;\n"
            "\t\t\tdefaultConfigurationName = Release;\n"
            "\t\t};\n"
        )
    out.append("/* End XCConfigurationList section */\n")

    out.append("\t};\n")
    out.append(f"\trootObject = {project_id} {comment('Project object')};\n")
    out.append("}\n")
    return "".join(out)


def render_scheme() -> str:
    target_id = oid("target:" + TARGET_NAME)
    uitest_target_id = oid("target:" + UITEST_TARGET)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<Scheme
   LastUpgradeVersion = "1600"
   version = "1.7">
   <BuildAction
      parallelizeBuildables = "YES"
      buildImplicitDependencies = "YES">
      <BuildActionEntries>
         <BuildActionEntry
            buildForTesting = "YES"
            buildForRunning = "YES"
            buildForProfiling = "YES"
            buildForArchiving = "YES"
            buildForAnalyzing = "YES">
            <BuildableReference
               BuildableIdentifier = "primary"
               BlueprintIdentifier = "{target_id}"
               BuildableName = "PremiumTV.app"
               BlueprintName = "{TARGET_NAME}"
               ReferencedContainer = "container:PremiumTV.xcodeproj">
            </BuildableReference>
         </BuildActionEntry>
      </BuildActionEntries>
   </BuildAction>
   <TestAction
      buildConfiguration = "Debug"
      selectedDebuggerIdentifier = "Xcode.DebuggerFoundation.Debugger.LLDB"
      selectedLauncherIdentifier = "Xcode.DebuggerFoundation.Launcher.LLDB"
      shouldUseLaunchSchemeArgsEnv = "YES">
      <Testables>
         <TestableReference
            skipped = "NO">
            <BuildableReference
               BuildableIdentifier = "primary"
               BlueprintIdentifier = "{uitest_target_id}"
               BuildableName = "PremiumTVUITests.xctest"
               BlueprintName = "{UITEST_TARGET}"
               ReferencedContainer = "container:PremiumTV.xcodeproj">
            </BuildableReference>
         </TestableReference>
      </Testables>
   </TestAction>
   <LaunchAction
      buildConfiguration = "Debug"
      selectedDebuggerIdentifier = "Xcode.DebuggerFoundation.Debugger.LLDB"
      selectedLauncherIdentifier = "Xcode.DebuggerFoundation.Launcher.LLDB"
      launchStyle = "0"
      useCustomWorkingDirectory = "NO"
      ignoresPersistentStateOnLaunch = "NO"
      debugDocumentVersioning = "YES"
      debugServiceExtension = "internal"
      allowLocationSimulation = "YES">
      <BuildableProductRunnable
         runnableDebuggingMode = "0">
         <BuildableReference
            BuildableIdentifier = "primary"
            BlueprintIdentifier = "{target_id}"
            BuildableName = "PremiumTV.app"
            BlueprintName = "{TARGET_NAME}"
            ReferencedContainer = "container:PremiumTV.xcodeproj">
         </BuildableReference>
      </BuildableProductRunnable>
   </LaunchAction>
   <ProfileAction
      buildConfiguration = "Release"
      shouldUseLaunchSchemeArgsEnv = "YES"
      savedToolIdentifier = ""
      useCustomWorkingDirectory = "NO"
      debugDocumentVersioning = "YES">
      <BuildableProductRunnable
         runnableDebuggingMode = "0">
         <BuildableReference
            BuildableIdentifier = "primary"
            BlueprintIdentifier = "{target_id}"
            BuildableName = "PremiumTV.app"
            BlueprintName = "{TARGET_NAME}"
            ReferencedContainer = "container:PremiumTV.xcodeproj">
         </BuildableReference>
      </BuildableProductRunnable>
   </ProfileAction>
   <AnalyzeAction
      buildConfiguration = "Debug">
   </AnalyzeAction>
   <ArchiveAction
      buildConfiguration = "Release"
      revealArchiveInOrganizer = "YES">
   </ArchiveAction>
</Scheme>
"""


WORKSPACE = """<?xml version="1.0" encoding="UTF-8"?>
<Workspace
   version = "1.0">
   <FileRef
      location = "self:">
   </FileRef>
</Workspace>
"""


# --------------------------------------------------------------------------- #
# Entry points
# --------------------------------------------------------------------------- #


def generated_files() -> dict[Path, str]:
    """Every generated file, keyed by path, in write order."""
    return {
        PROJECT / "project.pbxproj": render_pbxproj(),
        PROJECT / "project.xcworkspace" / "contents.xcworkspacedata": WORKSPACE,
        PROJECT / "xcshareddata" / "xcschemes" / f"{TARGET_NAME}.xcscheme": render_scheme(),
        INFO_PLIST: render_info_plist(),
    }


def project_files() -> dict[Path, str]:
    """The Xcode project only: derived from the Swift tree, never from a scrape."""
    return {
        path: text for path, text in generated_files().items() if path != INFO_PLIST
    }


def write() -> list[Path]:
    changed: list[Path] = []
    for path, text in generated_files().items():
        existing = path.read_text(encoding="utf-8") if path.is_file() else None
        if existing == text:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        changed.append(path)
    return changed


def check(files: dict[Path, str] | None = None) -> list[str]:
    problems: list[str] = []
    for path, text in (files if files is not None else generated_files()).items():
        name = path.relative_to(ROOT)
        if not path.is_file():
            problems.append(f"{name}: missing - run `python3 ios/tools/build_project.py --write`")
            continue
        if path.read_text(encoding="utf-8") != text:
            problems.append(
                f"{name}: out of date with its sources - run "
                "`python3 ios/tools/build_project.py --write`"
            )
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write", action="store_true", help="regenerate the project and the ATS block")
    parser.add_argument("--check", action="store_true", help="verify both (default)")
    parser.add_argument(
        "--check-project",
        action="store_true",
        help="verify only the Xcode project files (they never depend on a scrape)",
    )
    args = parser.parse_args(argv)

    if args.write:
        changed = write()
        for path in changed:
            print(f"[ios] wrote {path.relative_to(ROOT)}")
        if not changed:
            print("[ios] project and ATS block already current")
        problems = check()
        for problem in problems:
            print(f"[ios] {problem}", file=sys.stderr)
        return 1 if problems else 0

    if args.check_project:
        problems = check(project_files())
        if problems:
            for problem in problems:
                print(f"[ios] {problem}", file=sys.stderr)
            return 1
        swift = [path for path in source_files() if path.suffix == ".swift"]
        print(f"[ios] project current; {len(swift)} Swift files and their resources")
        return 0

    problems = check()
    if problems:
        for problem in problems:
            print(f"[ios] {problem}", file=sys.stderr)
        return 1
    hosts = published_http_hosts()
    print(f"[ios] project current; {len(source_files())} files; {len(hosts)} plain-HTTP hosts excepted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
