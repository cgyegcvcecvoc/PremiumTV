import base64, json, re, subprocess, sys, time
from pathlib import Path

GH = [
    ("aria", "aria-tv/aria", "main", "aria.m3u"),
    ("aria-plus", "aria-tv/aria", "main", "aria+.m3u"),
    ("doms9", "doms9/iptv", "default", "M3U8/TV.m3u8"),
    ("doms9-events", "doms9/iptv", "default", "M3U8/events.m3u8"),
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

outdir = Path("/tmp/audit/sources"); outdir.mkdir(parents=True, exist_ok=True)
for name, repo, ref, path in GH:
    q = f"repos/{repo}/contents/{path}?ref={ref}"
    out = subprocess.run(["gh", "api", q], capture_output=True, text=True, timeout=120)
    if out.returncode != 0:
        print(f"{name}: CONTENTS-FAIL {out.stderr.strip()[:120]}"); continue
    meta = json.loads(out.stdout)
    sha = meta["sha"]
    if meta.get("content") and meta.get("encoding") == "base64":
        raw = base64.b64decode(meta["content"])
    else:
        out2 = subprocess.run(["gh", "api", f"repos/{repo}/git/blobs/{sha}"], capture_output=True, text=True, timeout=300)
        if out2.returncode != 0:
            print(f"{name}: BLOB-FAIL {out2.stderr.strip()[:120]}"); continue
        raw = base64.b64decode(json.loads(out2.stdout)["content"])
    dest = outdir / (name + Path(path).suffix)
    dest.write_bytes(raw)
    text = raw.decode("utf-8", errors="replace")
    extinf = text.count("#EXTINF")
    urls = re.findall(r"https?://[^\s\"'<>]+", text)
    print(f"{name}\tbytes={len(raw)}\textinf={extinf}\turls={len(urls)}\t{dest}")
