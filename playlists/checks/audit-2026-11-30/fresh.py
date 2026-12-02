import json, subprocess

GH = [
    ("aria", "aria-tv/aria", "aria.m3u"),
    ("aria-plus", "aria-tv/aria", "aria+.m3u"),
    ("doms9", "doms9/iptv", "M3U8/TV.m3u8"),
    ("doms9-events", "doms9/iptv", "M3U8/events.m3u8"),
    ("free-tv", "Free-TV/IPTV", "playlist.m3u8"),
    ("pluto-us", "OwnerPlugins/pluto-tv-m3u", "pluto-live-US.m3u"),
    ("aria-overseas", "akiralereal/iptv", "IPTV-overseas.m3u"),
    ("vbskycn-iptv", "vbskycn/iptv", "tv/iptv4.m3u"),
    ("m3upt", "LITUATUI/M3UPT", "M3U/M3UPT.m3u"),
    ("nexonic-iptv", "nexonic-technologies/nexonic-iptv", "playlists/all.m3u"),
    ("samsung-tv-plus", "BuddyChewChew/app-m3u-generator", "playlists/samsungtvplus_all.m3u"),
    ("plex-live", "BuddyChewChew/app-m3u-generator", "playlists/plex_all.m3u"),
    ("roku-channel", "BuddyChewChew/app-m3u-generator", "playlists/roku_all.m3u"),
    ("tubi-live", "BuddyChewChew/app-m3u-generator", "playlists/tubi_all.m3u"),
    ("iptv-org(repo)", "iptv-org/iptv", "README.md"),
]
for name, repo, path in GH:
    out = subprocess.run(
        ["gh", "api", f"repos/{repo}/commits?path={path}&per_page=1"],
        capture_output=True, text=True, timeout=60)
    if out.returncode != 0:
        print(f"{name}\tERROR\t{out.stderr.strip()[:120]}"); continue
    commits = json.loads(out.stdout)
    if commits:
        date = commits[0]["commit"]["committer"]["date"]
        sha = commits[0]["sha"][:10]
        print(f"{name}\t{date}\t{sha}")
    else:
        print(f"{name}\tNO-COMMITS")
