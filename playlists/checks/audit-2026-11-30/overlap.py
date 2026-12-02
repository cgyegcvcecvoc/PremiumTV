import re
from pathlib import Path

def urls_of(path):
    urls = []
    for line in Path(path).read_text(errors="replace").splitlines():
        line = line.strip()
        if line.startswith("#") or not line:
            continue
        if line.startswith("http"):
            urls.append(line)
    return urls

corpus = set(urls_of("playlists/PremiumTV_all.m3u"))
usa = set(urls_of("playlists/live/USA.m3u"))
print(f"corpus(PremiumTV_all) {len(corpus)} urls; USA(live) {len(usa)} urls\n")

src_dir = Path("playlists/checks/audit-2026-11-30/sources")
for f in sorted(src_dir.iterdir()):
    urls = urls_of(f)
    unique = set(urls)
    in_corpus = len(unique & corpus)
    in_usa = len(unique & usa)
    new = len(unique - corpus)
    print(f"{f.name:28} entries={len(urls):5} unique={len(unique):5} in_corpus={in_corpus:5} in_usa={in_usa:5} new={new:5}")
