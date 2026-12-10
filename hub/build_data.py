#!/usr/bin/env python3
"""Build hub/dist/data.json + download bundles for the PremiumTV Download Hub.

Scans the repository (playlists, EPG, build-out, categories) and produces a
single JSON the front-end renders. Also zips up handy bundles. Run from
anywhere; paths resolve relative to this file.
"""
import hashlib
import json
import os
import re
import sys
import zipfile
from datetime import datetime, timezone

HUB = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HUB)
DIST = os.path.join(HUB, "dist")
BUNDLES = os.path.join(DIST, "bundles")

RAW = "https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main"
REL = "https://github.com/cgyegcvcecvoc/PremiumTV/releases/download"

# Share the download page's complete-release gate: a stray local APK or draft
# must never change the recommended Netlify download.
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from build_site_data import (
    load_releases, latest_complete_stable_release, release_tag, usable_asset_map,
)
from release_version import macos_version


def release_channels(releases):
    stable = latest_complete_stable_release(releases)
    return release_tag(stable)[1:] if stable else None


def count_channels(path):
    n = 0
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                if line.startswith("#EXTINF"):
                    n += 1
    except OSError:
        pass
    return n


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def m3u_entry(relpath, label=None, desc=None, with_raw=True):
    path = os.path.join(ROOT, relpath)
    name = os.path.basename(relpath)
    e = {
        "name": name,
        "label": label or name.replace("_", " ").rsplit(".", 1)[0],
        "path": relpath,
        "size": os.path.getsize(path),
        "channels": count_channels(path),
        "dl": "/get/" + relpath,
    }
    if with_raw:
        e["raw"] = f"{RAW}/{relpath}"
    if desc:
        e["desc"] = desc
    return e


def listing(dirrel, suffix=".m3u"):
    d = os.path.join(ROOT, dirrel)
    out = []
    for name in sorted(os.listdir(d)):
        if name.endswith(suffix) and os.path.isfile(os.path.join(d, name)):
            out.append(m3u_entry(f"{dirrel}/{name}"))
    return out


def main():
    os.makedirs(BUNDLES, exist_ok=True)

    report = json.load(open(os.path.join(ROOT, "playlists", "report.json")))

    releases = [r for r in load_releases() if not r.get("draft")]
    stable_version = release_channels(releases)

    # ---------------- Android apps (served straight from build-out/) -------
    android_meta = {
        "1.0.2": ("Archive", "USA lineup with the USA guide built in."),
        "1.0.3": ("Archive", "Everyday Polish — loading indicators, refresh stages, tips and clear completion feedback. USA lineup + guide."),
        "1.0.4": ("Archive", "Settings → App updates checks, downloads once and installs every later stable release. USA lineup + guide."),
        "1.0.5": ("Archive", "Splash, search, placeholder logos, Live Events and multi-server playback. USA lineup + guide."),
        "1.0.6": ("Archive", "Click-to-search, Recently watched + Favorites, and manual server switching. USA lineup + guide."),
        "1.0.7": ("Compatibility", "Identical build to 1.0.6.1, published so 1.0.4-1.0.6 can update themselves."),
        "1.0.8": ("Archive", "Categories shown as a list with the channel count small on the right. USA lineup + guide."),
        "1.0.1": ("Archive", "Channels Back on Air release."),
        "1.0.0": ("Archive", "The original Marquee release."),
    }
    if stable_version:
        _, description = android_meta.get(stable_version, ("Stable", "Latest complete stable release."))
        android_meta[stable_version] = ("Stable", description)
    android = []
    # Release metadata is authoritative, not possibly old build-out APKs. In
    # particular, a rebuilt preview must not advertise the original APK's hash.
    for release in releases:
        if release.get("prerelease") or release.get("draft"):
            continue
        if not re.fullmatch(r"v\d+\.\d+\.\d+(?:\.\d+)?", release_tag(release)):
            continue
        ver = release_tag(release).removeprefix("v")
        name = f"PremiumTV-{ver}-debug.apk"
        usable = usable_asset_map(release)
        asset = usable.get(name)
        if not asset:
            continue
        channel, desc = android_meta.get(ver, ("Archive", ""))
        sums = usable.get("SHA256SUMS-android.txt")
        android.append({
            "version": ver, "channel": channel, "desc": desc, "name": name,
            "size": asset.get("size"), "sha256": None,
            "dl": asset.get("browser_download_url") or f"{REL}/v{ver}/{name}",
            "checksums": (
                (sums or {}).get("browser_download_url") or f"{REL}/v{ver}/SHA256SUMS-android.txt"
            ) if sums is not None else None,
        })
    def version_key(version):
        parts = tuple(int(p) for p in version.split("."))
        return parts + (0,) * (4 - len(parts))

    android.sort(key=lambda a: version_key(a["version"]), reverse=True)

    # ---------------- macOS apps (GitHub release direct-download links) ----
    mac_local = os.path.join(DIST, "mac")

    def mac_assets(tag, ver, release=None):
        base = f"{REL}/{tag}"
        attached = usable_asset_map(release)
        out = []
        for label, name in [
            ("Apple Silicon (M1/M2/M3/M4) — DMG", f"PremiumTV-{ver}-mac-arm64.dmg"),
            ("Apple Silicon — PKG installer", f"PremiumTV-{ver}-mac-arm64.pkg"),
            ("Intel Macs — DMG", f"PremiumTV-{ver}-mac-x64.dmg"),
            ("Intel Macs — PKG installer", f"PremiumTV-{ver}-mac-x64.pkg"),
            ("SHA-256 checksums", "SHA256SUMS-macos.txt"),
        ]:
            local = os.path.join(mac_local, name)
            if os.path.isfile(local) and os.path.getsize(local) > 0:
                # Mirrored at deploy time (fetch_assets.py MIRROR_MAC=1): self-host.
                out.append({"label": label, "name": name, "url": f"/get/mac/{name}",
                            "size": os.path.getsize(local)})
            elif name in attached:
                out.append({"label": label, "name": name,
                            "url": attached[name].get("browser_download_url") or f"{base}/{name}",
                            "size": attached[name].get("size")})
        return out

    # macOS packaging needs a three-part version, so a four-part stable build
    # ships its installers under the compatibility alias (1.0.6.1 -> 1.0.7).
    mac_version = (macos_version(stable_version) or stable_version) if stable_version else None
    mac_release = next(
        (r for r in releases if mac_version and release_tag(r) == f"v{mac_version}"), None,
    )
    macos = [
        *([{
            "version": mac_version,
            "channel": "Stable",
            "compat_of": stable_version if mac_version != stable_version else None,
            "desc": android_meta[stable_version][1],
            "assets": mac_assets("v" + mac_version, mac_version, mac_release),
        }] if stable_version else []),
    ]

    # ---------------- Linux apps (1.1.18, GitHub release direct downloads) --
    # The Linux edition is the same Electron app packaged by
    # .github/workflows/linux-build.yml. Nothing is mirrored here: an AppImage
    # and a .deb are served straight from the release, and the file list is
    # built from what the release actually carries so a half-finished build
    # cannot advertise a download that is not there yet.
    linux_local = os.path.join(DIST, "linux")

    def linux_assets(tag, ver, release=None):
        base = f"{REL}/{tag}"
        attached = usable_asset_map(release)
        wanted = [
            ("x86-64 — AppImage (any distro, no install)", f"PremiumTV-{ver}-linux-x64.AppImage"),
            ("arm64 — AppImage (Pi 4/5, newer ARM laptops)", f"PremiumTV-{ver}-linux-arm64.AppImage"),
            ("x86-64 — .deb (Debian, Ubuntu, Mint, Pop!_OS)", f"PremiumTV-{ver}-linux-x64.deb"),
            ("arm64 — .deb", f"PremiumTV-{ver}-linux-arm64.deb"),
            ("x86-64 — .tar.xz (Arch, Fedora, SUSE, NixOS)", f"PremiumTV-{ver}-linux-x64.tar.xz"),
            ("SHA-256 checksums", "SHA256SUMS-linux.txt"),
        ]
        out = []
        for label, name in wanted:
            local = os.path.join(linux_local, name)
            if os.path.isfile(local) and os.path.getsize(local) > 0:
                out.append({"label": label, "name": name, "url": f"/get/linux/{name}",
                            "size": os.path.getsize(local)})
            elif name in attached:
                out.append({"label": label, "name": name,
                            "url": attached[name].get("browser_download_url") or f"{base}/{name}",
                            "size": attached[name].get("size")})
        return out

    stable_release = next(
        (r for r in releases if stable_version and release_tag(r) == f"v{stable_version}"), None,
    )
    stable_linux = linux_assets("v" + stable_version, stable_version, stable_release) if stable_version else []
    linux = [
        *([{
            "version": stable_version,
            "channel": "Stable",
            "desc": "The same PremiumTV for a Linux desktop: the checked lineup, "
                    "the guide and the player, packaged as an AppImage, a .deb and a "
                    "portable tarball. Added in 1.1.18.",
            "assets": stable_linux,
        }] if stable_linux else []),
    ]

    # ---------------- Playlists --------------------------------------------
    featured = [
        m3u_entry("playlists/PremiumTV.m3u", "PremiumTV — main playlist",
                  "Every channel confirmed working in the latest checked run, grouped by category with backups."),
        m3u_entry("categories/USA.m3u", "USA — full US lineup",
                  "Every US channel, grouped by category and sorted. The playlist the stable apps ship with."),
        m3u_entry("playlists/Priority_Channels.m3u", "Priority channels",
                  "Just the verified priority channels: Nickelodeon, NickToons, MeTV, MeTV Toons, NFL Network, NFL RedZone."),
        m3u_entry("playlists/AE_Channels.m3u", "A&E networks",
                  "Confirmed working A&E / A+E Networks channels, linear and FAST."),
        m3u_entry("playlists/PremiumTV_all.m3u", "Everything (unfiltered)",
                  "All unique links ever found — including dead and unverified ones. For tinkerers."),
        m3u_entry("playlists/discovery/new-channels.m3u", "New discoveries",
                  "Working links found by the latest monthly new-channel hunt."),
    ]

    countries = listing("playlists/countries")
    epg_dir = os.path.join(ROOT, "EPG")
    epg_names = {n for n in os.listdir(epg_dir) if n.endswith(".xml")}
    for c in countries:
        xml = c["name"].replace(".m3u", ".xml")
        if xml in epg_names:
            c["epg"] = f"/get/EPG/{xml}"
            c["epg_raw"] = f"{RAW}/EPG/{xml}"
            c["epg_size"] = os.path.getsize(os.path.join(epg_dir, xml))

    cat_published = listing("playlists/categories")
    cat_all = listing("categories/All")
    cat_usa = listing("categories/USA")

    epg_main = [
        {"label": "Merged guide — every country", "name": "PremiumTV.xml",
         "path": "EPG/PremiumTV.xml", "size": os.path.getsize(os.path.join(epg_dir, "PremiumTV.xml")),
         "dl": "/get/EPG/PremiumTV.xml", "raw": f"{RAW}/EPG/PremiumTV.xml"},
        {"label": "Merged guide (gzipped)", "name": "PremiumTV.xml.gz",
         "path": "EPG/PremiumTV.xml.gz", "size": os.path.getsize(os.path.join(epg_dir, "PremiumTV.xml.gz")),
         "dl": "/get/EPG/PremiumTV.xml.gz", "raw": f"{RAW}/EPG/PremiumTV.xml.gz"},
        {"label": "USA guide", "name": "USA.xml",
         "path": "EPG/USA.xml", "size": os.path.getsize(os.path.join(epg_dir, "USA.xml")),
         "dl": "/get/EPG/USA.xml", "raw": f"{RAW}/EPG/USA.xml"},
    ]

    # ---------------- Bundles ----------------------------------------------
    def make_zip(zname, items, arc_prefix=""):
        zpath = os.path.join(BUNDLES, zname)
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
            for rel in items:
                z.write(os.path.join(ROOT, rel), arc_prefix + os.path.basename(rel))
        return {"name": zname, "size": os.path.getsize(zpath), "dl": f"/get/bundles/{zname}", "files": len(items)}

    bundles = []
    bundles.append({**make_zip("PremiumTV-country-playlists.zip",
                               [c["path"] for c in countries]),
                    "label": "Every country playlist", "desc": f"All {len(countries)} per-country M3U files in one zip."})
    bundles.append({**make_zip("PremiumTV-category-playlists.zip",
                               [c["path"] for c in cat_published]),
                    "label": "Every category playlist", "desc": "The published per-category M3Us (Sports, Cartoons, PBS, …) with their backups."})
    bundles.append({**make_zip("PremiumTV-usa-pack.zip",
                               ["categories/USA.m3u"] + [c["path"] for c in cat_usa] + ["EPG/USA.xml"]),
                    "label": "USA pack", "desc": "The full US playlist, every US category file, and the USA guide XML."})
    bundles.append({**make_zip("PremiumTV-core-playlists.zip",
                               ["playlists/PremiumTV.m3u", "playlists/PremiumTV_all.m3u",
                                "playlists/Priority_Channels.m3u", "playlists/AE_Channels.m3u",
                                "categories/USA.m3u"]),
                    "label": "Core playlists", "desc": "Main, unfiltered, priority and A&E playlists plus the USA lineup."})
    bundles.append({**make_zip("PremiumTV-epg-all-countries.zip",
                               [f"EPG/{n}" for n in sorted(epg_names)]),
                    "label": "Every EPG guide", "desc": "All per-country XMLTV guides plus the merged guide."})

    data = {
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "server": True,  # export_static.py flips this off for static hosting
        "stats": {
            "working": report.get("working"),
            "unique": report.get("total_unique"),
            "countries": report.get("countries_count"),
            "categories": len(cat_published),
            "updated": report.get("updated_utc"),
            "updated_local": report.get("updated_local"),
            "run_label": report.get("label"),
            "status": report.get("status"),
        },
        "android": android,
        "macos": macos,
        "linux": linux,
        "featured": featured,
        "countries": countries,
        "categories": {
            "published": cat_published,
            "all": cat_all,
            "usa": cat_usa,
        },
        "epg": epg_main,
        "bundles": bundles,
        "raw_base": RAW,
    }

    out = os.path.join(DIST, "data.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    print(f"wrote {out} ({os.path.getsize(out)} bytes); "
          f"{len(countries)} countries, {len(android)} APKs, {len(bundles)} bundles")


if __name__ == "__main__":
    main()
