#!/usr/bin/env python3
"""Offline acceptance gate for the static web export."""
import gzip
import json
import re
import sys
from pathlib import Path

WEB = Path(__file__).resolve().parents[1]
DIST = WEB / "dist"
ROOT = WEB.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as web_build  # noqa: E402


def core_entries(sw_source: str) -> list[str]:
    match = re.search(r"\bconst CORE = (\[.*?\]);", sw_source, re.S)
    assert match, "sw.js must declare a literal CORE precache list"
    without_comments = re.sub(r"//[^\n]*", "", match.group(1))
    entries = json.loads(re.sub(r",(\s*\])", r"\1", without_comments))
    assert isinstance(entries, list) and all(isinstance(item, str) for item in entries)
    return entries


def verify(dist=DIST):
    dist = Path(dist)
    meta = json.loads((dist / "data/meta.json").read_text())
    channels = json.loads((dist / "data/channels.json").read_text())
    groups = json.loads((dist / "data/groups.json").read_text())
    build_id = meta["build_id"]
    assert meta["platform"] == "web" and meta["library_scope"] == "usa"
    assert re.fullmatch(r"[0-9a-f]{16}", build_id), build_id
    assert len(channels) == meta["channel_count"] == sum(g["count"] for g in groups)
    assert len(groups) == meta["group_count"]
    assert len(json.loads((dist / "data/epg.json").read_text())) == meta["programme_count"]
    assert not list(dist.rglob("*.apk")) + list(dist.rglob("*.dmg")) + list(dist.rglob("*.pkg"))

    # Recompute the cache/version ID from the finished export: if any copied
    # shared module, vendor player, media file or lockfile is left out of the
    # digest (or edited after build), this fails before Pages publishes it.
    assert web_build.build_digest(dist)[:16] == build_id, "build_id does not cover exported bytes"
    report = json.loads((dist / "build-report.json").read_text())
    assert report["build_id"] == build_id

    # All shared policies, not a subset, must be byte-identical to desktop's.
    for name in web_build.SHARED:
        assert (dist / "shared" / name).read_bytes() == (ROOT / "macos/app/src/renderer" / name).read_bytes(), name

    package = json.loads((WEB / "package.json").read_text())
    lock = json.loads((WEB / "package-lock.json").read_text())
    assert lock["version"] == meta["web_version"] == package["version"]
    for source, target in web_build.VENDORS.items():
        pkg_name = source.split("/")[0]
        copied = dist / "vendor" / target
        assert copied.stat().st_size > 10000, f"{target} is missing or truncated"
        installed = WEB / "node_modules" / source
        if installed.is_file():
            assert copied.read_bytes() == installed.read_bytes(), target
            locked = lock["packages"]["node_modules/" + pkg_name]
            assert locked["version"] == package["dependencies"][pkg_name], pkg_name

    media_source = ROOT / "playlists/vod/media"
    for source in media_source.iterdir():
        if source.is_file():
            assert (dist / "media" / source.name).read_bytes() == source.read_bytes(), source.name
    assert (dist / "media/premiumtv-test-card.mp4").stat().st_size > 100000
    assert (dist / "media/premiumtv-test-card.jpg").stat().st_size > 1000

    playlist_rel = web_build.build_bundle.SCOPE_INPUTS[meta["library_scope"]][0]
    assert (dist / "data/PremiumTV.m3u").read_bytes() == (ROOT / playlist_rel).read_bytes()
    for path in (dist / "data").glob("*.json.gz"):
        assert gzip.decompress(path.read_bytes()) == path.with_suffix("").read_bytes()

    sw = (dist / "sw.js").read_text()
    assert "BUILD_ID_PLACEHOLDER" not in sw
    assert f'const BUILD = "{build_id}";' in sw
    core = core_entries(sw)
    assert len(core) == len(set(core)), "duplicate CORE precache entries"
    for entry in core:
        if entry != "./":
            assert (dist / entry).is_file(), f"CORE precaches missing file {entry}"
    required_core = (
        {"./", "index.html", "directory.html", "relay.json", "manifest.webmanifest",
         "icon-192.png", "icon-512.png", "media/premiumtv-test-card.jpg"}
        | {f"shared/{name}" for name in web_build.SHARED}
        | {f"vendor/{name}" for name in web_build.VENDORS.values()}
        | {f"data/{name}.json" for name in
           ("meta", "channels", "groups", "epg", "vod", "events", "local-channels")}
    )
    missing = required_core - set(core)
    assert not missing, f"offline precache omits {sorted(missing)}"

    html = (dist / "index.html").read_text()
    assert 'src="/' not in html and 'href="/' not in html
    for ref in re.findall(r'(?:src|href)="([^"#]+)"', html):
        if not ref.endswith((".js", ".css")) or ref.startswith(("http:", "https:", "../")):
            continue
        path, sep, query = ref.partition("?")
        assert (dist / path).is_file(), f"index.html references missing {path}"
        assert sep and query == f"v={build_id}", f"{ref} is not versioned with {build_id}"
        assert path in core, f"{path} is loaded by index.html but not precached"
    assert (dist / "directory.html").is_file()
    return meta


if __name__ == "__main__":
    result = verify()
    print(f"Web export verified: {result['channel_count']} feeds, build {result['build_id']}; no native release assets.")
