import json, subprocess, sys

GH = [
    ("aria", "aria-tv/aria", "main", "aria.m3u"),
    ("aria-plus", "aria-tv/aria", "main", "aria+.m3u"),
    ("doms9", "doms9/iptv", "default", "M3U8/TV.m3u8"),
    ("doms9-events", "doms9/iptv", "default", "M3U8/events.m3u8"),
    ("iptv-org", "iptv-org/iptv", "master", "index.m3u"),
    ("free-tv", "Free-TV/IPTV", "master", "playlist.m3u8"),
    ("pluto-us", "OwnerPlugins/pluto-tv-m3u", "main", "pluto-live-US.m3u"),
    ("aria-overseas", "akiralereal/iptv", "main", "IPTV-overseas.m3u"),
    ("vbskycn-iptv", "vbskycn/iptv", "master", "tv/iptv4.m3u"),
    ("m3upt", "LITUATUI/M3UPT", "main", "M3U/M3UPT.m3u"),
    ("nexonic-iptv", "nexonic-technologies/nexonic-iptv", "main", "playlists/all.m3u"),
    ("samsung-tv-plus", "BuddyChewChew/app-m3u-generator", "main", "playlists/samsungtvplus_all.m3u"),
    ("plex-live", "BuddyChewChew/app-m3u-generator", "main", "playlists/plex_all.m3u"),
    ("roku-channel", "BuddyChewChew/app-m3u-generator", "main", "playlists/roku_all.m3u"),
    ("tubi-live", "BuddyChewChew/app-m3u-generator", "main", "playlists/tubi_all.m3u"),
]

for name, repo, ref, path in GH:
    q = f"repos/{repo}/contents/{path}?ref={ref}"
    try:
        out = subprocess.run(["gh", "api", q], capture_output=True, text=True, timeout=60)
        if out.returncode != 0:
            print(f"{name}\t{repo}\t{ref}\t{path}\tERROR\t{out.stderr.strip()[:160]}")
            continue
        data = json.loads(out.stdout)
        print(f"{name}\t{repo}\t{ref}\t{path}\t{data.get('size')}\t{data.get('sha')}\t{data.get('type')}")
    except Exception as e:
        print(f"{name}\t{repo}\t{ref}\t{path}\tERROR\t{e}")
