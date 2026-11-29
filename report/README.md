# PremiumTV reports

The **Report problem** button in the player files a GitHub issue itself. There
is no browser tab, no GitHub sign-in and no Submit press: the app POSTs the
channel, feed, player message, app version and platform to this small worker,
and the worker creates the issue with the repository's own token.

- **Code:** [`worker.js`](worker.js) (Cloudflare Worker, no dependencies).
- **Tests:** `node --test report/test/report.test.js`.
- **Production endpoint:** `https://premiumtv-reports-ceecjc.freebuff.site/report`
  (health: `/healthz`), deployed from [`deploy.json`](deploy.json) as the
  Freebuff Sites project **PremiumTV reports**.
- **Reader:** [`scripts/report_intake.py`](../scripts/report_intake.py), run by
  [`.github/workflows/channel-reports.yml`](../.github/workflows/channel-reports.yml).

## What one report does

1. The app sends one JSON body: channel, category, stream URL, server position
   (`2 of 3`), the player's own message, app version, platform, and structured
   playback context (`faultKind`, `playedSeconds`, `stallCount`,
   `recoveryPath`). Older clients omit the context; the intake then falls back
   to the message text.
2. The worker fingerprints the report by **channel + feed host and path**.
   Rotating query strings (tokens, ad ids) do not create a new problem, and
   they are dropped from the public issue: only the scheme, host and path are
   published.
3. If an open issue with that fingerprint exists, the worker records the extra
   sighting as a comment (at most once a day) instead of filing a second issue.
   It reads every page of labelled issues, so an older open report is not
   missed; if GitHub cannot be listed, the worker returns an error instead of
   filing a duplicate.
4. If the matching issue was **closed by the fix**, the worker answers
   `resolved` and files nothing for `REPORT_REOPEN_DAYS` (30 by default). The
   viewer never has to report a channel that was already fixed.
5. Otherwise it creates an issue labelled `channel-report` with a readable body
   and a hidden machine-readable block.

The intake job reads that block, looks the channel up in the **published**
playlist, deep-probes its feeds (HLS variant plus a real media segment) and:

- closes the issue with `verified-working` when a published feed plays, and
  removes a stale `needs-source` or `viewer-verification`;
- keeps a browser, geo, codec or DRM report open even when a feed plays in
  the GitHub runner: the runner is not the viewer's browser, region,
  codec set or DRM environment. It labels that state `viewer-verification`,
  removes a stale `needs-source`, and explains that the runner played the feed
  rather than claiming a source is missing;
- labels it `needs-source` (removing a stale `verified-working` or
  `viewer-verification`) and leaves it open when no feed plays and the report
  is not viewer-specific, so the next scrape or channel hunt can fill the gap.

Each run examines the newest open reports first, up to `--limit` (50 by
default). A report is deferred without changing its labels when it has more
feeds than `--max-feeds` (8) or when the run reaches `--max-probes` (120) or
`--time-budget` (600 seconds) of deep probes. Deferring is deliberate: an
unchecked feed could still be the working one, so it must not be marked
`needs-source`. The workflow reports the deferred count in its summary.

A report that says the feed **stops mid-session** ("after ten minutes", a
freeze, a timeout, or a structured `stall`/non-zero `stallCount`) is only
closed by a *different* published feed that plays. Browser reports (`PremiumTV
Web` or a browser user-agent) and geo, codec or DRM faults are never closed by
a runner probe, even when that probe plays a replacement feed; they carry
`viewer-verification` instead of `needs-source`.
The same URL answering a five-second probe does not prove anything about a
long session; a session-only issue stays open with `needs-source` until a
replacement arrives, which is exactly the Big Ten Network case.

That is the whole loop: report → one issue → scraper fixes the playlist →
intake verifies and closes → the report button will not ask again.

## Configure it

The worker needs one secret and nothing else:

| Name | Required | Purpose |
|---|---|---|
| `GITHUB_TOKEN` | yes | A **fine-grained** token limited to this repository with **Issues: Read and write**. No code, workflow or release permission. |
| `GITHUB_REPO` | no | `owner/repo`; defaults to `cgyegcvcecvoc/PremiumTV`. |
| `REPORT_REOPEN_DAYS` | no | How long a closed report suppresses a new issue (default `30`). |

Set the token in **Sites → PremiumTV reports → Secrets → Production**
(`GITHUB_TOKEN`). It is read by the worker at run time and never sent to a
client, written to an issue, logged, or committed. Until it is set:

- `GET /healthz` answers `503` with
  `{"ok":false,"ready":false,"configured":false,"github":"not-configured","version":"1.0.1"}`;
- `POST /report` answers `503` with `reporting is not configured`;
- the apps show **“Reporting is not set up yet.”** and send nothing.

Rotate the token in Sites → Secrets; no app release is needed, because clients
only know the endpoint, never a credential.

The `channel-report` label is created by the worker on the first issue (and by
`scripts/report_intake.py` for its own labels). If a fresh repository rejects
the label, the worker files the issue without it and creates the label for the
next report.

## Deploy

```bash
# from the repository root; the manifest carries the worker and its date
npx wrangler deploy --config report/deploy.json   # optional, if you use Wrangler
```

The checked-in Sites deployment is:

1. create/choose the **PremiumTV reports** site;
2. deploy `report/deploy.json` to production;
3. add `GITHUB_TOKEN` under Sites → Secrets;
4. open `/healthz` and confirm `"github":"ready"` and the deployed `"version"`.

The health check is authenticated: it calls `GET /repos/{owner}/{repo}` with
the configured token. A missing, expired or revoked token, or one that cannot
see the repository, answers `503` with `"configured":false` and a `github`
reason (`not-configured`, `unauthorized`, `not-found`, `unavailable` or
`unreachable`) instead of looking healthy because a secret exists.

Redeploy the worker after changing `worker.js`; the issue history and the
labels survive, and the endpoint URL does not change.

## Local checks

```bash
node --test report/test/report.test.js       # fake GitHub API, no account
node --check report/worker.js
python3 -m unittest tests.test_report_intake # block parsing and closure rules
```

## Safety notes

- The token is server-side only. The app's request contains exactly what the
  player already displayed to the viewer.
- A reported stream URL, and any URL quoted in a player error, is published
  without its query string, so signed tokens and per-viewer parameters never
  become part of an issue. The intake comments likewise publish the host and
  path, not the playlist's query.
- Requests are capped at 8 KB; every field is trimmed, stripped of control
  characters and length-bounded, and the issue is escaped as Markdown.
- Per-IP rate limiting (6/hour) is best effort inside one isolate. Add a
  Cloudflare rate-limit rule on `/report` if the endpoint is ever abused; the
  fine-grained token cannot affect anything except issues in this repository.
- CORS is `*` because the macOS app, the web player and Android all send the
  same body and no credentials are involved. Secrets are never in the request.
- Pull requests are ignored when matching issues; only real issues count.
