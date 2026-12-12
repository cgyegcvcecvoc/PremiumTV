#!/usr/bin/env python3
"""Pluto TV's US lineup as a playlist, built at fetch time.

The ``pluto-us`` source used to read a third-party M3U
(``OwnerPlugins/pluto-tv-m3u``). That file embeds a signed Pluto stitcher URL
per channel, the signature lives 24 hours, and the publisher regenerates the
file weekly: for six days out of seven every one of its 458 links answered

    HTTP 401 {"status_code":401,"message":"JWT verification fails"}

which is why the source verified 0 of 458 for eight runs and was disabled on
2026-12-12. It is not a header or geography problem. The same channels play
from Pluto's own lineup API, which publishes a JWT-free stitcher URL per
channel. That URL still needs the device query Pluto's web player sends, or the
stitcher answers ``400 empty plutotv-device-model header or deviceModel query
param``.

This module is the importer: fetch ``https://api.pluto.tv/v2/channels``, keep
the public stitched channels, rewrite each stitcher URL with the device query,
and hand the scraper a plain channel list. No file is stored between runs: the
list is built again on every fetch, so there is no token that can expire. The
scraper caches the built list like any other source, and the first fetch here
replaced the old 458-entry cache whose links all carried a token.

    python scripts/pluto.py --lineup      # counts and skip reasons for the API
    python scripts/pluto.py --probe 8     # live check: master, variant, segment

Every function is pure except ``fetch_url`` and ``probe``, so
``tests/test_pluto_source.py`` covers the import and the URL shape offline.
"""
from __future__ import annotations

import argparse
import collections
import json
import urllib.error
import urllib.parse
import urllib.request

PLUTO_CHANNELS_URL = "https://api.pluto.tv/v2/channels"
PLUTO_REFERER = "https://pluto.tv/"
PLUTO_UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
# The stitcher refuses a request from an unidentified device. These are the
# values Pluto's own web player sends; the API's stitched URL leaves most of
# them empty (``deviceModel=``), which is why the raw URL answers 400.
PLUTO_DEVICE = {
    "deviceModel": "web",
    "deviceMake": "chrome",
    "deviceVersion": "126.0.0",
    "deviceType": "web",
    "appName": "web",
    "appVersion": "8.0.0",
}


def pluto_stream_url(stitcher_url: str, device: dict | None = None) -> str:
    """A Pluto stitcher URL with the device parameters the service requires.

    The lineup API returns the URL without them; the stitcher answers
    ``400 empty plutotv-device-model header or deviceModel query param`` until
    they are present. Any stale player parameters are replaced, and a ``jwt``
    parameter is dropped: the API URL does not need one.
    """
    params = dict(PLUTO_DEVICE if device is None else device)
    parts = urllib.parse.urlsplit(stitcher_url)
    query = [
        (key, value) for key, value in urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
        if key not in params and key != "jwt"
    ]
    query.extend(sorted(params.items()))
    return urllib.parse.urlunsplit(
        (parts.scheme, parts.netloc, parts.path, urllib.parse.urlencode(query), parts.fragment)
    )


def parse_lineup(text: str) -> dict:
    """Read a ``/v2/channels`` response into importable channels.

    Returns ``{"channels": [...], "total": n, "skipped": {reason: count}}``.
    A channel is importable when it is public (``visibility`` "everyone"), not
    office-only, carries a name and an id, and has an HLS entry in
    ``stitched.urls``. The order of the API response is kept; the scraper sorts
    what it publishes.
    """
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Pluto lineup is not JSON: {exc}") from exc
    if not isinstance(data, list):
        raise ValueError("Pluto lineup must be a JSON array of channels")

    skipped: collections.Counter = collections.Counter()
    channels: list[dict] = []
    seen: set[str] = set()
    for entry in data:
        if not isinstance(entry, dict):
            skipped["malformed entry"] += 1
            continue
        if entry.get("plutoOfficeOnly"):
            skipped["office only"] += 1
            continue
        visibility = str(entry.get("visibility") or "everyone")
        if visibility != "everyone":
            skipped[f"visibility {visibility}"] += 1
            continue
        name = str(entry.get("name") or "").strip()
        channel_id = str(entry.get("_id") or "").strip()
        hls = [
            item for item in (entry.get("stitched") or {}).get("urls") or []
            if isinstance(item, dict) and item.get("type") == "hls" and item.get("url")
        ]
        if not name or not channel_id or not hls:
            skipped["no public HLS URL"] += 1
            continue
        url = pluto_stream_url(str(hls[0]["url"]))
        if url in seen:
            skipped["duplicate URL"] += 1
            continue
        seen.add(url)
        attrs = {"tvg-id": channel_id, "tvg-name": name}
        logo = str(((entry.get("logo") or {}).get("path")) or "").strip()
        if logo:
            attrs["tvg-logo"] = logo
        category = str(entry.get("category") or "").strip()
        if category:
            attrs["group-title"] = category
        channels.append({"name": name, "url": url, "attrs": attrs})
    return {"channels": channels, "total": len(data), "skipped": dict(skipped)}


def fetch_url(url: str, timeout: float = 20.0) -> tuple[int, bytes]:
    """GET ``url`` with the headers Pluto expects; a refusal is evidence."""
    request = urllib.request.Request(url, headers={
        "User-Agent": PLUTO_UA, "Referer": PLUTO_REFERER, "Accept": "*/*",
    })
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:  # a refusal is evidence, not a crash
        return exc.code, exc.read()[:400]
    except (urllib.error.URLError, OSError) as exc:
        return 0, str(exc).encode("utf-8", "replace")[:400]


def first_uri(playlist: bytes, base: str) -> str:
    """The first playable URI in a playlist, resolved against the playlist URL.

    Pluto's master playlists list their variants as relative paths
    (``1042180/playlist.m3u8?...``), so a probe that fetches them verbatim
    fails even when the channel is healthy.
    """
    for line in playlist.decode("utf-8", "replace").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return urllib.parse.urljoin(base, line)
    return ""


def probe(sample: int = 5, timeout: float = 20.0) -> int:
    """Check a sample of channels end to end and print what answered.

    A channel passes only when the master answers 200 ``#EXTM3U``, its first
    variant answers 200, and one segment of that variant downloads with real
    bytes. A master that answers is not proof that a player can play it.
    """
    status, body = fetch_url(PLUTO_CHANNELS_URL, timeout)
    if status != 200:
        print(f"[pluto] {PLUTO_CHANNELS_URL} -> HTTP {status}: {body[:160]!r}")
        return 1
    try:
        lineup = parse_lineup(body.decode("utf-8", "replace"))
    except ValueError as exc:
        print(f"[pluto] {exc}")
        return 1
    print(f"[pluto] lineup: {lineup['total']} channels listed, "
          f"{len(lineup['channels'])} importable")
    if lineup["skipped"]:
        print(f"[pluto] skipped: {lineup['skipped']}")
    # Stride the list instead of taking the first N: the API groups channels by
    # category, so a prefix sample would test one part of the lineup.
    step = max(1, len(lineup["channels"]) // max(1, sample))
    chosen = lineup["channels"][::step][:max(1, sample)]
    failures = 0
    for channel in chosen:
        master = channel["url"]
        status, master_body = fetch_url(master, timeout)
        detail = f"master {status}"
        ok = status == 200 and master_body.startswith(b"#EXTM3U")
        if ok:
            variant = first_uri(master_body, master)
            v_status, v_body = fetch_url(variant, timeout) if variant else (0, b"")
            detail += f", variant {v_status}"
            ok = v_status == 200 and v_body.startswith(b"#EXTM3U")
            if ok:
                segment = first_uri(v_body, variant)
                s_status, s_body = fetch_url(segment, timeout) if segment else (0, b"")
                detail += f", segment {s_status} ({len(s_body)} bytes)"
                ok = s_status == 200 and len(s_body) > 1024
        print(f"[pluto] {'OK  ' if ok else 'FAIL'} {channel['name']}: "
              f"{master.split('?')[0]} — {detail}")
        failures += 0 if ok else 1
    print(f"[pluto] {len(chosen) - failures} of {len(chosen)} sampled channels play end to end")
    return 0 if failures == 0 else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lineup", action="store_true",
                    help="print the import summary for the live lineup; needs the network")
    ap.add_argument("--probe", type=int, default=0, metavar="N",
                    help="check N channels end to end (master, variant, segment)")
    ap.add_argument("--timeout", type=float, default=20.0)
    args = ap.parse_args(argv)
    if args.probe:
        return probe(args.probe, args.timeout)
    if args.lineup:
        status, body = fetch_url(PLUTO_CHANNELS_URL, args.timeout)
        if status != 200:
            print(f"[pluto] {PLUTO_CHANNELS_URL} -> HTTP {status}: {body[:160]!r}")
            return 1
        try:
            lineup = parse_lineup(body.decode("utf-8", "replace"))
        except ValueError as exc:
            print(f"[pluto] {exc}")
            return 1
        print(json.dumps({key: value for key, value in lineup.items() if key != "channels"},
                         indent=2, ensure_ascii=False))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
