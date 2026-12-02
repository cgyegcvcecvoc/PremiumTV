from pathlib import Path

def entries(path):
    out = []
    name = None
    for line in Path(path).read_text(errors="replace").splitlines():
        line = line.rstrip("\n")
        if line.startswith("#EXTINF"):
            name = line.split(",", 1)[-1].strip() if "," in line else line
        elif line.startswith("http"):
            out.append((name, line.strip()))
            name = None
    return out

corpus = set()
for line in Path("playlists/PremiumTV_all.m3u").read_text(errors="replace").splitlines():
    line = line.strip()
    if line.startswith("http"):
        corpus.add(line.split("?",1)[0].rstrip("/"))

missing = [(n,u) for n,u in entries("/tmp/audit/sources/m3upt.m3u")
           if u.split("?",1)[0].rstrip("/") not in corpus]
print("missing:", len(missing))
hosts = {}
for n,u in missing:
    host = u.split("/")[2] if "://" in u else u
    hosts[host] = hosts.get(host, 0) + 1
for h,c in sorted(hosts.items(), key=lambda kv:-kv[1])[:20]:
    print(f"{c:5} {h}")
print()
for n,u in missing[:15]:
    print("-", n, "|", u)
