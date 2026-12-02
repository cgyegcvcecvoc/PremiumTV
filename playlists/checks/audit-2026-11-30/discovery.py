import base64, json, subprocess

GH = [
    ("VIP-m3u-playlist", "Mrbotrx/VIP-m3u-playlist", "main", "Vip playlists/vip_kbpro.m3u8"),
    ("israel-tv-plus", "dor2500/israel-tv-plus", "master", "playlist-tv.m3u"),
    ("m3u(pluto)", "iprtl/m3u", "live", "Pluto.m3u"),
    ("openstream", "SajadTroy/openstream", "main", "index.m3u"),
]
for name, repo, ref, path in GH:
    q = f"repos/{repo}/contents/{path}?ref={ref}"
    out = subprocess.run(["gh", "api", q], capture_output=True, text=True, timeout=60)
    if out.returncode != 0:
        print(f"{name}: FAIL {out.stderr.strip()[:200]}"); continue
    d = json.loads(out.stdout)
    print(f"{name}: size={d.get('size')} sha={d.get('sha','')[:10]}")
