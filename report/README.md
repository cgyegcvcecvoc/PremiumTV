# PremiumTV reports

The **Report problem** button in the player files a GitHub issue itself. There
is no browser tab, no GitHub sign-in and no Submit press: the app POSTs the
channel, feed, player message, app version and platform to this small worker,
and the worker files the issue. It does that directly when the optional
`GITHUB_TOKEN` secret is set, or through its D1 queue when it is not: the
[`channel-reports.yml`](../.github/workflows/channel-reports.yml) filing job
runs every ten minutes and creates the same issue with the workflow's built-in
token. **No repository secret is required for the button to work.**

- **Code:** [`worker.js`](worker.js) (Cloudflare Worker, no dependencies).
- **Tests:** `node --test report/test/report.test.js`.
- **Queue filer:** [`scripts/report_queue.py`](../scripts/report_queue.py), run
  by [`.github/workflows/channel-reports.yml`](../.github/workflows/channel-reports.yml).
- **Tests:** `python3 -m unittest tests.test_report_queue`.
- **Production endpoint:** `https://premiumtv-reports-ceecjc.freebuff.site/report`
  (health: `/healthz`, queue: `/queue`), deployed from [`deploy.json`](deploy.json)
  as the Freebuff Sites project **PremiumTV reports**.
- **Reader:** [`scripts/report_intake.py`](../scripts/report_intake.py), run by
  [`.github/workflows/channel-reports.yml`](../.github/workflows/channel-reports.yml).

## What one report does

1. The app sends one JSON body: channel, category, stream URL, server position
   (`2 of 3`), the player's own message, app version, platform.
2. The worker fingerprints the report by **channel + feed host and path**.
   Rotating query strings (tokens, ad ids) do not create a new problem.
3. **Direct mode (`GITHUB_TOKEN` set):** if an open issue with that fingerprint
   exists, the worker records the extra sighting as a comment (at most once a
   day) instead of filing a second issue. If the matching issue was **closed by
   the fix**, the worker answers `resolved` and files nothing for
   `REPORT_REOPEN_DAYS` (30 by default). Otherwise it creates an issue labelled
   `channel-report` with a readable body and a hidden machine-readable block.
4. **Queue mode (no `GITHUB_TOKEN`):** the worker stores the report in its D1
   table `report_queue`, keyed by fingerprint, and answers `created` (or
   `duplicate` for a repeat sighting). `GET /queue` lists the bounded queue.
   Every ten minutes `scripts/report_queue.py` reads it with the workflow's
   built-in `github.token` and creates the missing labelled issues; open issues
   are skipped, a fix closed within `REPORT_REOPEN_DAYS` is not filed again,
   and the intake job sees the same body and hidden block either way.
5. The queue clears rows after 90 days without a sighting; the issue itself is
   the permanent record.

The intake job reads that block, looks the channel up in the **published**
playlist, deep-probes every feed (HLS variant plus a real media segment) and:

- closes the issue with `verified-working` when a published feed plays;
- labels it `needs-source` and leaves it open when none does, so the next
  scrape or channel hunt can fill the gap.

A report that says the feed **stops mid-session** ("after ten minutes", a
freeze, a timeout) is only closed by a *different* published feed that plays.
The same URL answering a five-second probe does not prove anything about a
long session; the issue stays open with `needs-source` until a replacement
arrives, which is exactly the Big Ten Network case.

That is the whole loop: report → one issue → scraper fixes the playlist →
intake verifies and closes → the report button will not ask again.

## Configure it

One storage binding is required; the GitHub token is optional:

| Name | Required | Purpose |
|---|---|---|
| `DB` (D1 binding) | yes | Queue fallback storage. Added with **Sites → PremiumTV reports → Storage → D1** (the deploy attaches it as `env.DB`). |
| `GITHUB_TOKEN` | no | A **fine-grained** token limited to this repository with **Issues: Read and write**. When set, the worker files issues directly and immediately. No code, workflow or release permission. |
| `GITHUB_REPO` | no | `owner/repo`; defaults to `cgyegcvcecvoc/PremiumTV`. |
| `REPORT_REOPEN_DAYS` | no | How long a closed report suppresses a new issue (default `30`). |

`GET /healthz` answers `configured:true` in both modes:

- `{"ok":true,"configured":true,"mode":"queue"}` — reports queue in D1; the
  `Channel reports` workflow's filing job files them with its built-in token
  every ten minutes (the workflow must be on the default branch for GitHub to
  schedule it; a manual **Run workflow** dispatches it from any branch).
- `{"ok":true,"configured":true,"mode":"direct"}` — `GITHUB_TOKEN` is set and
  the worker files issues on the spot.
- `{"ok":true,"configured":false,"mode":"none"}` — no D1 binding or token;
  `POST /report` answers `503` and clients show “Reporting is not set up yet.”

Set `GITHUB_TOKEN` in **Sites → PremiumTV reports → Secrets → Production** if
you want instant filing. It is read by the worker at run time and never sent to
a client, written to an issue, logged, or committed. Adding or rotating it needs
no app release or workflow change, because clients only know the endpoint.

The queue is read-only over `GET /queue`; it returns the same channel, feed,
error and app fields that become the public issue, paged (200 rows by default,
at most 500) and kept for 90 days. No credential is ever in a report or in
`/queue`.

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
2. add the D1 storage `DB` (Sites → Storage → D1) for preview and production;
3. deploy `report/deploy.json` to preview, then production;
4. optionally add `GITHUB_TOKEN` under Sites → Secrets for direct filing;
5. open `/healthz` and confirm `"configured":true` (`"queue"` or `"direct"`).

Redeploy the worker after changing `worker.js`; the D1 queue, issue history and
labels survive, and the endpoint URL does not change. The `Channel reports`
workflow's filing job runs every ten minutes on the default branch and is
idempotent, so a redispatched or delayed run never creates a second issue for
the same feed.

## Local checks

```bash
node --test report/test/report.test.js         # fake GitHub API and D1, no account
node --check report/worker.js
python3 -m unittest tests.test_report_queue   # queue filer and dedupe rules
python3 -m unittest tests.test_report_intake   # block parsing and closure rules
```

## Safety notes

- The token is server-side only. The app's request contains exactly what the
  player already displayed to the viewer.
- Requests are capped at 8 KB; every field is trimmed, stripped of control
  characters and length-bounded, and the issue is escaped as Markdown. The
  queue stores only the normalised report, never a token or IP address.
- Per-IP rate limiting (6/hour) is best effort inside one isolate. Add a
  Cloudflare rate-limit rule on `/report` if the endpoint is ever abused; the
  fine-grained token cannot affect anything except issues in this repository.
- CORS is `*` because the macOS app, the web player and Android all send the
  same body and no credentials are involved. Secrets are never in the request.
- Pull requests are ignored when matching issues; only real issues count.
