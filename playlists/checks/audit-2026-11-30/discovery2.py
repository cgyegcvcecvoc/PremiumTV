import base64, json, subprocess
from pathlib import Path

GH = [
    ("vip.m3u8", "Mrbotrx/VIP-m3u-playlist", "main", "Vip playlists/vip_kbpro.m3u8"),
    ("israel.m3u", "dor2500/israel-tv-plus", "master", "playlist-tv.m3u"),
    ("pluto.m3u", "iprtl/m3u", "live", "Pluto.m3u"),
    ("openstream.m3u", "SajadTroy/openstream", "main", "index.m3u"),
]
outdir = Path("/tmp/audit/discovery"); outdir.mkdir(exist_ok=True)
for name, repo, ref, path in GH:
    out = subprocess.run(["gh", "api", f"repos/{repo}/contents/{path}?ref={ref}"],
                         capture_output=True, text=True, timeout=120)
    d = json.loads(out.stdout)
    if d.get("content"):
        raw = base64.b64decode(d["content"])
    else:
        out2 = subprocess.run(["gh", "api", f"repos/{repo}/git/blobs/{d['sha']}"],
                              capture_output=True, text=True, timeout=300)
        raw = base64.b64decode(json.loads(out2.stdout)["content"])
    dest = outdir / name
    dest.write_bytes(raw)
    text = raw.decode("utf-8", errors="replace")
    hosts = {}
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("http"):
            u = line.split("/")
            h = u[2] if len(u) > 2 else line
            host_only = h
            host_key = h.split(":")[0].split(".")[-2] + "." + h.split(":")[0].split(".")[-1] if "." in h else h
            host_key = h
            hosts[host_key] = hosts.get(host_key, 0) + 1
    print(f"{name}: bytes={len(raw)} extinf={text.count('#EXTINF')} header={text.splitlines()[0][:60]!r}")
    top = sorted(hosts.items(), key=lambda kv: -kv[1])[:8]
    for h, c in top: print(f"      {c:5} {h}")
