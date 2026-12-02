import re
from pathlib import Path
corpus = set()
for line in Path("playlists/PremiumTV_all.m3u").read_text(errors="replace").splitlines():
    line = line.strip()
    if line.startswith("http"):
        corpus.add(line.split("?",1)[0].rstrip("/"))
name = None
missing = []
for line in Path("/tmp/audit/sources/vbskycn-iptv.m3u").read_text(errors="replace").splitlines():
    if line.startswith("#EXTINF"):
        name = line.split(",",1)[-1].strip() if "," in line else line
    elif line.startswith("http"):
        u = line.strip().split("?",1)[0].rstrip("/")
        if u not in corpus: missing.append((name, line.strip()))
        name = None
print("missing", len(missing))
for n,u in missing[:20]: print("-", n, "|", u)
schemes = {}
for n,u in missing:
    s = u.split("://")[0]
    schemes[s] = schemes.get(s,0)+1
print(schemes)
