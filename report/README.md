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
   (`2 of 3`), the player's own message, app version, platform.
2. The worker fingerprints the report by **channel + feed host and path**.
   Rotating query strings (tokens, ad ids) do not create a new problem.
3. If an open issue with that fingerprint exists, the worker records the extra
   sighting as a comment (at most once a day) instead of filing a second issue.
4. If the matching issue was **closed by the fix**, the worker answers
   `resolved` and files nothing for `REPORT_REOPEN_DAYS` (30 by default). The
   viewer never has to report a channel that was already fixed.
5. Otherwise it creates an issue labelled `channel-report` with a readable body
   and a hidden machine-readable block.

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

The worker needs one secret and nothing else:

| Name | Required | Purpose |
|---|---|---|
| `GITHUB_TOKEN` | yes | A **fine-grained** token limited to this repository with **Issues: Read and write**. No code, workflow or release permission. |
| `GITHUB_REPO` | no | `owner/repo`; defaults to `cgyegcvcecvoc/PremiumTV`. |
| `REPORT_REOPEN_DAYS` | no | How long a closed report suppresses a new issue (default `30`). |

Set the token in **Sites → PremiumTV reports → Secrets → Production**
(`GITHUB_TOKEN`). It is read by the worker at run time and never sent to a
client, written to an issue, logged, or committed. Until it is set:

- `GET /healthz` answers `{"ok":true,"configured":false}`;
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
4. open `/healthz` and confirm `"configured":true`.

Redeploy the worker after changing `worker.js`; the issue history and the
labels survive, and the endpoint URL does not change.

## Local checks

```bash
node --test report/test/report.test.js       # fake GitHub API, no account
node --check report/worker.js
python3 -m unittest tests.test_report_intake # block parsing and closure rules
```

## Intake failure behaviour

`scripts/report_intake.py` distinguishes "no open reports" from "could not
check":

- **Exit `0`:** listing and evaluation finished; `--apply` writes (if any) all
  succeeded.
- **Exit `1`:** evaluation finished, but at least one `--apply` GitHub write
  (label, comment or close) failed. Each failure is recorded in `errors` in the
  `--json-out` summary.
- **Exit `2`:** open reports could not be listed at all; `error` explains why.
  The job never reports a green `checked: 0` when the API failed.

Open issues labelled `channel-report` are merged with issues whose title starts
with `[Channel report]`. When the Actions `GITHUB_TOKEN` cannot call the Search
API (often `403 Resource not accessible by integration`), title discovery falls
back to listing open issues in the repository; exit `2` happens only if the
labelled list and that fallback both fail. The playlist is parsed once per run.

`channel-reports.yml` runs intake under `set -euo pipefail` so exit `1`/`2`
fails the workflow, and a separate `if: always()` step writes `report-intake.json`
(including `error` and `errors`) to the Actions step summary.

## Safety notes

- The token is server-side only. The app's request contains exactly what the
  player already displayed to the viewer.
- Request bodies are capped at 8 KB of **streamed bytes** (`413`), whether or
  not `Content-Length` was sent; oversized streams are cancelled.
- Every field is normalized, stripped of C0/DEL control characters and
  length-bounded. Visible untrusted values are wrapped in CommonMark code spans
  (or a fenced block for multi-line details) sized past the longest backtick run
  in the value, so report text cannot break out into links, images, raw HTML or
  `@mention` notifications. Fingerprints are 16 hex characters of SHA-256.
- In the hidden `<!-- premiumtv-report ... -->` JSON block, `&`, `<`, `>` and
  `--` are `\uXXXX`-escaped so report text cannot close the HTML comment early;
  `JSON.parse` / `report_intake.parse_report_body` recover the exact strings.
- Duplicate lookup fails closed: if open issues cannot be fetched, `/report`
  answers `502` rather than filing a possible duplicate issue.
- Per-IP rate limiting (6/hour) is best effort inside one isolate. Add a
  Cloudflare rate-limit rule on `/report` if the endpoint is ever abused; the
  fine-grained token cannot affect anything except issues in this repository.
- CORS is `*` because the macOS app, the web player and Android all send the
  same body and no credentials are involved. Secrets are never in the request.
- Pull requests are ignored when matching issues; only real issues count.
