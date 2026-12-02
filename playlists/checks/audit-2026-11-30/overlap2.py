from pathlib import Path

def urls_of(path):
    out = []
    for line in Path(path).read_text(errors="replace").splitlines():
        line = line.strip()
        if line.startswith("#") or not line: continue
        if line.startswith("http"): out.append(line)
    return out

def stripped(u):
    # strip query and fragment: rotating tokens differ, the feed identity does not
    return u.split("?", 1)[0].split("#", 1)[0].rstrip("/")

corpus_raw = urls_of("playlists/PremiumTV_all.m3u")
corpus = set(corpus_raw); corpus_s = set(stripped(u) for u in corpus_raw)
usa_raw = urls_of("playlists/live/USA.m3u")
usa = set(usa_raw); usa_s = set(stripped(u) for u in usa_raw)
print(f"corpus {len(corpus)} urls ({len(corpus_s)} stripped); USA {len(usa)} ({len(usa_s)} stripped)\n")

for f in sorted(Path("/tmp/audit/sources").iterdir()):
    urls = urls_of(f); unique = set(urls); us = set(stripped(u) for u in unique)
    exact_c = len(unique & corpus); strip_c = len(us & corpus_s)
    exact_u = len(unique & usa); strip_u = len(us & usa_s)
    print(f"{f.name:26} unique={len(unique):5} corpus(exact {exact_c:5} / path {strip_c:5})  USA(exact {exact_u:5} / path {strip_u:5})")
