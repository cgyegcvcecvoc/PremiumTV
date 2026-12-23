#!/usr/bin/env bash
# Probe 4 - Order A follow-through: remove Denmark's four confirmed-dead
# links (retry of probe 3, which died at argparse because the suffix needs
# the equals form) and rebuild the XMLTV guides so they match the playlists
# the deep check and the live-feed repair just changed.
set -uo pipefail

echo "===== Denmark: remove the four confirmed-dead links ====="
# 4 of 11 entries are confirmed dead (404/html), which trips the default
# --max-remove-ratio 0.35 guard. Every removal below was individually deep-
# verified dead in the main run, so the guard is raised for this one file.
python3 scripts/link_check.py --playlist playlists/countries/Denmark.m3u \
  --patch --report-suffix=-denmark \
  --max-remove-ratio 0.60 --workers 8 --timeout 10 --retries 1 \
  --label "denmark confirmed-dead patch (2026-12-23 agent order)"
dk=$?
echo "denmark exit=$dk"

echo
echo "===== Rebuild the merged and country TV guides ====="
# Same recipe as the nightly deep check: the patch and the live-feed repair
# changed channel ids, so EPG/USA.xml and the country guides must be rebuilt
# or three tests (guide vs playlist) fail.
python scripts/epg_build.py --force --patch --countries --workers 4 \
  --timeout 120 --label "agent order guide rebuild"
ep=$?
echo "epg_build exit=$ep"

echo
echo "===== done (denmark=$dk epg_build=$ep) ====="
exit $((dk > ep ? dk : ep))
