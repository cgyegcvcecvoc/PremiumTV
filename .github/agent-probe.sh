#!/usr/bin/env bash
# Probe 3 - Order A step 6 follow-through: patch the two verify problems the
# deep check left standing (Denmark ratio-guard skip, live feed deaths) so
# verify_playlists.py --strict is clean again.
set -uo pipefail

echo "===== Denmark: remove the four confirmed-dead links ====="
# 4 of 11 entries are confirmed dead (404/html), which trips the default
# --max-remove-ratio 0.35 guard. Every removal below was individually deep-
# verified dead in the main run, so the guard is raised for this one file.
python3 scripts/link_check.py --playlist playlists/countries/Denmark.m3u \
  --patch --report-suffix "-denmark" \
  --max-remove-ratio 0.60 --workers 8 --timeout 10 --retries 1 \
  --label "denmark confirmed-dead patch (2026-12-23 agent order)"
dk=$?
echo "denmark exit=$dk"

echo
echo "===== playlists/live/USA.m3u: repair the eleven dead links ====="
python3 scripts/update_m3u.py playlists/live/USA.m3u \
  --pool playlists/PremiumTV_all.m3u "playlists/sources/*.m3u" \
  --deep --workers 48 --per-host-workers 6 --timeout 10 --retries 1 \
  --min-working-ratio 0.50 --max-remove-ratio 0.10 \
  --report playlists/checks/live-usa-repair.json
um=$?
echo "update_m3u exit=$um"
echo "--- repair report (head) ---"
head -c 3000 playlists/checks/live-usa-repair.json || true
echo

echo
echo "===== done ===== (denmark=$dk update_m3u=$um) ====="
exit $((dk > um ? dk : um))
