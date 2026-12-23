#!/usr/bin/env bash
# Probe 1 - livelive24 trial (Order A, step 2). Count the tv.json entries and
# inspect the three required embed pages plus four US-relevant extras, recording
# HTTP status, iframe/player presence, inner player URLs and frame headers.
set -euo pipefail

echo "===== tv.json ====="
curl -sS -m 60 https://livelive24.com/tv.json -o /tmp/tv.json
ls -la /tmp/tv.json
python3 - <<'PY'
import json, re, collections
data = json.load(open('/tmp/tv.json'))
print('entries:', len(data))
print('keys used:', sorted({k for e in data for k in e}))
print('countries:', dict(collections.Counter(e.get('country', '') for e in data)))
print('categories:', dict(collections.Counter(e.get('category', '') for e in data)))

def vid(e):
    m = re.search(r'[?&]id=([^&"\']+)', e.get('url', ''))
    return m.group(1) if m else ''

ids = [vid(e) for e in data]
print('entries with id= url:', sum(1 for i in ids if i))
print('unique ids:', len(set(i for i in ids if i)))
print('non-livelive24 urls:', [e.get('url') for e in data
                               if not e.get('url', '').startswith('https://livelive24.com/')])
print('--- entries of interest (NFL / Sky NFL / CBS) ---')
for e in data:
    u = e.get('url', '')
    if any(t in u for t in ('NFLREDZONE', 'NFLNETWORK', 'CBSSPORTSNETWORK', 'skysportsaction')):
        print(f"{e.get('channel_name')!r} -> {u} | {e.get('country')} | {e.get('category')}")
PY

echo
echo "===== embed pages ====="
for id in NFLREDZONE NFLNETWORK CBSSPORTSNETWORK skysportsaction beINSPORTSUS USANETEAST ESPNDEPORTES; do
  url="https://livelive24.com/live24tv.html?id=${id}"
  echo "----- ${id} ----- ${url}"
  code=$(curl -sS -m 30 -o "/tmp/page-${id}.html" -w '%{http_code}' "$url" || echo 000)
  echo "http_status: ${code}"
  echo "bytes: $(wc -c < "/tmp/page-${id}.html" 2>/dev/null || echo 0)"
  hdrs=$(curl -sS -m 30 -D - -o /dev/null "$url" 2>/dev/null | tr -d '\r' || true)
  echo "x_frame_options: $(printf '%s\n' "$hdrs" | grep -i '^x-frame-options:' | head -1 || echo '(none)')"
  csp=$(printf '%s\n' "$hdrs" | grep -i '^content-security-policy:' | head -1 || true)
  echo "csp_header: ${csp:-(none)}"
  echo "frame_ancestors: $(printf '%s' "$csp" | grep -io 'frame-ancestors[^;]*' || echo '(none in CSP header)')"
  python3 - "$id" <<'PY'
import re, sys, pathlib
page_id = sys.argv[1]
text = pathlib.Path(f'/tmp/page-{page_id}.html').read_text(errors='replace')
iframes = re.findall(r'<iframe[^>]*>', text, re.I)
print(f'iframes: {len(iframes)}')
for tag in iframes[:6]:
    print('  iframe:', tag[:300])
srcs = re.findall(r'<iframe[^>]*\ssrc=["\']([^"\']+)', text, re.I)
print('iframe_srcs:', srcs[:6])
m3u8 = sorted(set(re.findall(r'https?://[^"\'\s\\]+?\.m3u8[^"\'\s\\]*', text)))
print('m3u8_urls:', m3u8[:8])
mp4 = sorted(set(re.findall(r'https?://[^"\'\s\\]+?\.mp4[^"\'\s\\]*', text)))
print('mp4_urls:', mp4[:4])
players = sorted(set(re.findall(r'(?:src|href)=["\']([^"\']*(?:player|embed|stream|video)[^"\']*)["\']', text, re.I)))
print('player_refs:', players[:8])
meta_csp = re.findall(r'<meta[^>]+http-equiv=["\']Content-Security-Policy["\'][^>]*>', text, re.I)
print('csp_meta:', meta_csp[:2])
low = text.lower()
print('has_jwplayer:', 'jwplayer' in low, '| has_videojs:', 'videojs' in low, '| has_plyr:', 'plyr' in low)
PY
done
