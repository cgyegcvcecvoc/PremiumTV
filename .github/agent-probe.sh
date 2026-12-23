#!/usr/bin/env bash
# Probe 2 - Order A steps 4-6 on a real network:
#   A) raw HTML of the NFLREDZONE embed page (find the inner player URL)
#   B) deep re-probe of the two published NFL Network feeds (link_check)
#   C) channel_hunt for NFLREDZONE + skysportsaction (report-only)
#   D) measurement + sample checks of four candidate M3U repos (step 5)
#   E) full deep link check with confirmed-dead patching (step 6)
set -uo pipefail

echo "===== A) raw embed page: NFLREDZONE ====="
curl -sS -m 30 "https://livelive24.com/live24tv.html?id=NFLREDZONE" -o /tmp/nflrz.html
echo "--- full raw HTML (3.5 KB) ---"
cat /tmp/nflrz.html
echo
echo "--- script srcs ---"
grep -oiE '<script[^>]*src="[^"]+"' /tmp/nflrz.html || echo "(no external scripts)"
for src in $(grep -oiE 'src="[^"]+\.js[^"]*"' /tmp/nflrz.html | sed -E 's/src="([^"]+)"/\1/' | head -3); do
  case "$src" in
    /*) url="https://livelive24.com${src}" ;;
    http*) url="$src" ;;
    *) url="https://livelive24.com/${src}" ;;
  esac
  echo "--- script body: $url ---"
  curl -sS -m 20 "$url" | head -c 4000 || true
  echo
done

echo
echo "===== B) NFL Network published feeds (link_check.verify_link, deep) ====="
python3 - <<'PY'
import json, sys
sys.path.insert(0, 'scripts')
import link_check, scraper
feeds = [
    ("http://23.237.104.27:8080/USA_NFL_NETWORK/index.m3u8", "NFL Network"),
    ("http://saveukraine.only4.tv/7927/video.m3u8?token=saveUkrain&checkedby:alliptvlinks.com", "NFL Network HD alliptvlinks.com"),
]
for url, name in feeds:
    ch = scraper.Channel(name=name, url=url, source='priority-channels.m3u')
    r = link_check.verify_link(ch, timeout=12, retries=1, deep=True)
    print(json.dumps(r))
PY

echo
echo "===== C) channel_hunt NFLREDZONE + skysportsaction (report-only) ====="
python3 scripts/channel_hunt.py \
  --channel NFLREDZONE --channel skysportsaction \
  --report-only --github-search --workers 24 --timeout 12 \
  --label "agent order NFL hunt 2026-12-23" || true
echo "--- hunt report ---"
cat playlists/checks/CHANNEL-HUNT.md 2>/dev/null || echo "(no CHANNEL-HUNT.md)"

echo
echo "===== D) candidate M3U repos: measure + sample-check ====="
python3 - <<'PY'
import json, re, sys, urllib.request, concurrent.futures as cf
sys.path.insert(0, 'scripts')
import link_check, scraper

CANDIDATES = [
    ("jnk22/kodinerds-iptv", "master", "iptv/clean/clean.m3u"),
    ("IamJony/IPTVListaLibre", "main", "es_unificado.m3u"),
    ("xN1ckuz/OpenIPTVItaly", "main", "OpenIPTVItaly.m3u"),
    ("iptv-com/iptv", "main", "lists/world.m3u"),
]

def fetch(url, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": scraper.DEFAULT_UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")

def corpus_urls():
    urls = set()
    for path in ("playlists/PremiumTV_all.m3u", "playlists/PremiumTV.m3u"):
        try:
            text = open(path, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        channels, _ = scraper.parse_m3u(text, path)
        urls.update(c.url for c in channels if c.url)
    return urls

corpus = corpus_urls()
print(f"corpus urls: {len(corpus)}")

def check(ch):
    return link_check.verify_link(ch, timeout=10, retries=1, deep=True)

for repo, ref, path in CANDIDATES:
    raw = f"https://raw.githubusercontent.com/{repo}/{ref}/{path}"
    print(f"--- {repo} ({path}) ---")
    try:
        text = fetch(raw)
    except Exception as exc:
        print(f"FETCH FAILED: {exc}")
        continue
    channels, _ = scraper.parse_m3u(text, repo)
    urls = [c.url for c in channels if c.url and c.url.startswith(("http://", "https://"))]
    unique = list(dict.fromkeys(urls))
    new = [u for u in unique if u not in corpus]
    # last upstream commit touching this file
    try:
        api = f"https://api.github.com/repos/{repo}/commits?path={urllib.parse.quote(path)}&per_page=1"
        commits = json.loads(fetch(api, timeout=20))
        last = commits[0]["commit"]["committer"]["date"] if commits else "unknown"
    except Exception:
        last = "unknown"
    print(f"entries: {len(channels)} | http(s) urls: {len(urls)} | unique: {len(unique)} | new-to-corpus: {len(new)} | last file commit: {last}")
    sample = new[:12] if len(new) >= 12 else unique[:12]
    sample_ch = [scraper.Channel(name=c.name or repo, url=c.url, source=repo)
                 for c in channels if c.url in set(sample)]
    seen = set()
    sample_ch = [c for c in sample_ch if not (c.url in seen or seen.add(c.url))]
    with cf.ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(check, sample_ch[:12]))
    tally = {}
    for r in results:
        tally[r.get("status", "?")] = tally.get(r.get("status", "?"), 0) + 1
    print(f"sample check ({len(results)}): {tally}")
    for r in results[:12]:
        print(f"  {r.get('status'):>11} | {scraper.safe_url(r.get('url',''))[:100]} | {r.get('reason','')[:60]}")

print()
print("===== E) deep link check (patch confirmed-dead only) =====")
PY

python3 scripts/link_check.py --all --deep --patch \
  --workers 96 --per-host-workers 8 --timeout 10 --retries 1 \
  --min-working-ratio 0.25 --max-remove-ratio 0.35 \
  --label "deep link check (2026-12-23 agent order)"
rc=$?
echo "link_check exit=$rc"

echo
echo "===== verify after patch ====="
python3 scripts/verify_playlists.py --strict || true
echo "done"
exit $rc
