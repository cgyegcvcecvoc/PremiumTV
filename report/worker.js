/**
 * PremiumTV channel-report service.
 *
 * The player used to open a prefilled GitHub issue in the viewer's browser.
 * This worker takes the report directly: the app POSTs what it knows and the
 * worker files the issue with the repository's own token, so a viewer never
 * has to sign in to GitHub or press Submit.
 *
 * It is deliberately small and careful:
 *
 * - the GitHub token is a server secret (`GITHUB_TOKEN`); it is never sent to
 *   a client and never appears in the issue;
 * - reports are deduplicated by a fingerprint of the channel and the feed's
 *   stable address (host + path, not the rotating query), so one broken feed
 *   is one issue, not one issue per viewer;
 * - a report that matches an issue closed by the fix does not open a new one
 *   for `REPORT_REOPEN_DAYS` days (30 by default): once the scraper has fixed
 *   a channel the viewer should never have to report it again;
 * - the issue body carries a hidden, machine-readable block so
 *   `scripts/report_intake.py` can verify the feed and close the issue when
 *   the published playlist carries a working feed again.
 *
 * Deploy: see report/README.md. Local checks: node --test report/test/report.test.js
 */

const DEFAULT_REPO = 'cgyegcvcecvoc/PremiumTV';
const ISSUE_LABEL = 'channel-report';
const SCHEMA = 1;
const WORKER_VERSION = '1.0.1';
const MAX_BODY_BYTES = 8192;
const MAX_CHANNEL = 120;
const MAX_GROUP = 80;
const MAX_URL = 1200;
const MAX_ERROR = 1000;
const MAX_VERSION = 100;
const MAX_PLATFORM = 250;
const MAX_FAULT = 24;
const MAX_RECOVERY = 160;
const MAX_PLAYED_SECONDS = 86400;
const MAX_STALLS = 9999;
const MAX_TITLE = 140;
const RATE_WINDOW_MS = 60 * 60 * 1000;
const RATE_MAX_PER_IP = 6;
const COMMENT_AFTER_MS = 24 * 60 * 60 * 1000;

const CONTROL = /[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g;

/** Trim, strip control characters, bound the length and join with an ellipsis. */
function text(value, limit) {
  const cleaned = String(value == null ? '' : value)
    .replace(/\r\n?/g, '\n')
    .replace(CONTROL, '')
    .trim();
  return cleaned.length > limit ? cleaned.slice(0, Math.max(0, limit - 1)) + '…' : cleaned;
}

function boundedCount(value, maximum) {
  const number = Number(value);
  return Number.isFinite(number) ? Math.min(maximum, Math.max(0, Math.floor(number))) : 0;
}

/** "2 of 3" for a valid position; "unknown" when the caller has no walk. */
function serverPosition(index, count) {
  const number = Number(index);
  const total = Number(count);
  if (!Number.isFinite(number) || !Number.isFinite(total) || total < 1) return 'unknown';
  const current = Math.min(Math.max(0, Math.floor(number)), total - 1) + 1;
  return `${current} of ${total}`;
}

/**
 * The URL safe to publish in an issue. Query strings carry signed tokens and
 * per-viewer ids, so they are dropped; the path still identifies the feed for
 * a person and for the intake, whose fingerprint ignores the query anyway.
 */
function publicUrl(rawUrl) {
  const value = text(rawUrl, MAX_URL).replace(/\s+/g, '');
  if (!value) return '';
  try {
    const url = new URL(value);
    return `${url.protocol}//${url.host}${url.pathname}`.slice(0, MAX_URL);
  } catch (_) {
    return value.split(/[?#]/)[0].slice(0, MAX_URL);
  }
}

const URL_IN_TEXT = /\bhttps?:\/\/[^\s<>"']+/gi;

/**
 * A player's free-form error can quote the signed URL it was opening. Public
 * issues must keep the useful `scheme://host/path`, never the query string
 * that carries tokens, signatures or per-viewer ids.
 */
function redactErrorUrls(value) {
  return text(value, MAX_ERROR).replace(URL_IN_TEXT, (raw) => publicUrl(raw));
}

function normalizePayload(raw) {
  const info = raw && typeof raw === 'object' ? raw : {};
  const channel = text(info.channel || info.name, MAX_CHANNEL);
  if (!channel) return null;
  return {
    schema: SCHEMA,
    channel,
    group: text(info.group, MAX_GROUP),
    url: publicUrl(info.url || info.stream),
    error: redactErrorUrls(info.error),
    appVersion: text(info.appVersion, MAX_VERSION),
    platform: text(info.platform, MAX_PLATFORM),
    server: serverPosition(info.serverIndex, info.serverCount),
    // Structured playback context from the players. Missing fields from older
    // builds stay empty/zero so the intake's SESSION_FAULT regex still works.
    faultKind: text(info.faultKind, MAX_FAULT).toLowerCase() || 'unknown',
    playedSeconds: boundedCount(info.playedSeconds, MAX_PLAYED_SECONDS),
    stallCount: boundedCount(info.stallCount, MAX_STALLS),
    recoveryPath: text(info.recoveryPath, MAX_RECOVERY) || 'unknown',
    reportedAt: new Date().toISOString(),
  };
}

/**
 * A stable identity for "this channel's feed". Query strings carry expiring
 * tokens and per-viewer advertising ids, so they are dropped: the same broken
 * server must not look like a new problem every time a token rotates.
 */
function feedIdentity(rawUrl) {
  const value = String(rawUrl || '').trim();
  if (!value) return '';
  try {
    const url = new URL(value);
    const host = url.host.toLowerCase();
    const path = url.pathname.replace(/\/+$/, '');
    return `${host}${path}`;
  } catch (_) {
    return value.split(/[?#]/)[0].slice(0, MAX_URL);
  }
}

async function sha256Hex(value) {
  const bytes = new TextEncoder().encode(value);
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(digest))
    .map((byte) => byte.toString(16).padStart(2, '0'))
    .join('');
}

async function fingerprintFor(report, repo = DEFAULT_REPO) {
  // The repository is part of the identity so a fork's issue stream never
  // collides with this one.
  return (await sha256Hex(`${repo}\n${report.channel.toLowerCase()}\n${feedIdentity(report.url)}`)).slice(0, 16);
}

function markerFor(fingerprint) {
  return `<!-- premiumtv-fingerprint:${fingerprint} -->`;
}

/** The issue body: readable by a person, parseable by the intake script. */
function buildIssueBody(report, fingerprint) {
  const lines = [
    '### Channel report',
    '',
    `**Channel:** ${report.channel}`,
  ];
  if (report.group) lines.push(`**Category:** ${report.group}`);
  lines.push(`**Server:** ${report.server}`);
  if (report.faultKind && report.faultKind !== 'unknown') {
    lines.push(`**Fault:** ${report.faultKind}`);
  }
  if (report.playedSeconds > 0) lines.push(`**Played:** ${report.playedSeconds}s`);
  if (report.stallCount > 0) lines.push(`**Stalls:** ${report.stallCount}`);
  if (report.recoveryPath && report.recoveryPath !== 'unknown') {
    lines.push(`**Recovery:** ${report.recoveryPath}`);
  }
  if (report.url) lines.push(`**Stream:** ${report.url}`);
  // A player message can contain "-->". Escape '>' inside the JSON so it
  // cannot close the HTML comment early; json.loads decodes it back.
  const hidden = JSON.stringify({
    schema: report.schema,
    fingerprint,
    channel: report.channel,
    group: report.group,
    url: report.url,
    // The intake uses this to tell "will not play" from "stops after ten
    // minutes": a one-second probe must not close a session-length fault.
    error: report.error,
    server: report.server,
    faultKind: report.faultKind,
    playedSeconds: report.playedSeconds,
    stallCount: report.stallCount,
    recoveryPath: report.recoveryPath,
    app: report.appVersion,
    platform: report.platform,
    reported: report.reportedAt,
  }).replace(/>/g, '\\u003e');
  lines.push(
    '',
    '**What the player reported:**',
    '',
    '> ' + (report.error || 'The feed did not play.').replace(/\n/g, '\n> '),
    '',
    `**App:** ${report.appVersion || 'unknown build'}`,
    `**Platform:** ${report.platform || 'unknown platform'}`,
    `**Reported:** ${report.reportedAt}`,
    '',
    '_Filed by the PremiumTV report service. The intake job re-checks the feed and closes this when a working feed is published._',
    '',
    markerFor(fingerprint),
    '<!-- premiumtv-report',
    hidden,
    '-->',
  );
  return lines.join('\n');
}

function issueTitle(report) {
  const title = `[Channel report] ${report.channel} — server ${report.server} will not play`;
  return title.length > MAX_TITLE ? title.slice(0, MAX_TITLE - 1) + '…' : title;
}

function json(body, status = 200, extraHeaders = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      'content-type': 'application/json; charset=utf-8',
      'cache-control': 'no-store',
      'access-control-allow-origin': '*',
      'access-control-allow-headers': 'content-type',
      'access-control-allow-methods': 'POST, OPTIONS',
      ...extraHeaders,
    },
  });
}

async function github(env, method, path, body) {
  const response = await fetch(`https://api.github.com${path}`, {
    method,
    headers: {
      authorization: `Bearer ${env.GITHUB_TOKEN}`,
      accept: 'application/vnd.github+json',
      'user-agent': `PremiumTV-Report/${WORKER_VERSION} (+https://github.com/cgyegcvcecvoc/PremiumTV)`,
      'x-github-api-version': '2022-11-28',
      'content-type': 'application/json',
    },
    body: body == null ? undefined : JSON.stringify(body),
  });
  const payload = await response.json().catch(() => null);
  return { ok: response.ok, status: response.status, payload };
}

/**
 * A token can be present and still be expired, revoked, or unable to see the
 * repository (for example after a secret rotation). Readiness is the result of
 * an authenticated GitHub request, not the presence of the secret. The repo
 * endpoint is the cheapest check that covers both the credential and access.
 */
async function githubReadiness(env, repo) {
  if (!env || !env.GITHUB_TOKEN) {
    return { ready: false, status: 'not-configured' };
  }
  try {
    const result = await github(env, 'GET', `/repos/${repo}`);
    if (result.ok) return { ready: true, status: 'ready' };
    if (result.status === 401 || result.status === 403) {
      return { ready: false, status: 'unauthorized' };
    }
    if (result.status === 404) return { ready: false, status: 'not-found' };
    return { ready: false, status: 'unavailable' };
  } catch (_) {
    return { ready: false, status: 'unreachable' };
  }
}

/**
 * Issues (not pull requests) carrying this report, newest first. All pages
 * (up to 1,000 reports) are read: a busy repository can have more than 100
 * reports, and stopping at the first page would miss an older open issue and
 * file a duplicate. A failed
 * list is not an empty list: the caller must not create a report it could not
 * deduplicate.
 */
async function listReports(env, repo) {
  const found = [];
  for (let page = 1; page <= 10; page += 1) {
    const { ok, payload } = await github(
      env,
      'GET',
      `/repos/${repo}/issues?labels=${encodeURIComponent(ISSUE_LABEL)}&state=all&per_page=100&sort=created&direction=desc&page=${page}`,
    );
    if (!ok || !Array.isArray(payload)) return null;
    found.push(...payload.filter((issue) => issue && !issue.pull_request));
    if (payload.length < 100) break;
  }
  return found;
}

function findExisting(issues, fingerprint) {
  const marker = markerFor(fingerprint);
  const matches = issues.filter(
    (issue) =>
      typeof issue.body === 'string' &&
      (issue.body.includes(marker) || issue.body.includes(`"fingerprint":"${fingerprint}"`)),
  );
  // If an older duplicate was left open, keep reporting against it instead of
  // treating a newer closed copy as proof that the feed was fixed.
  return matches.find((issue) => String(issue.state || '').toLowerCase() === 'open') || matches[0];
}

async function ensureLabel(env, repo) {
  await github(env, 'POST', `/repos/${repo}/labels`, {
    name: ISSUE_LABEL,
    color: '1d76db',
    description: 'A channel or feed reported from the PremiumTV player',
  });
}

async function createIssue(env, repo, report, fingerprint) {
  const body = {
    title: issueTitle(report),
    body: buildIssueBody(report, fingerprint),
    labels: [ISSUE_LABEL],
  };
  let result = await github(env, 'POST', `/repos/${repo}/issues`, body);
  if (result.status === 422) {
    // A fresh repository may not have the label yet. Create it and retry WITH
    // the label: the intake and the duplicate search both key on it, so an
    // unlabelled issue would never be read or deduplicated.
    await ensureLabel(env, repo);
    result = await github(env, 'POST', `/repos/${repo}/issues`, body);
    if (!result.ok) {
      // Last resort for a repository that refuses labels entirely; the intake
      // also searches the title, so the report is still read.
      result = await github(env, 'POST', `/repos/${repo}/issues`, { title: body.title, body: body.body });
    }
  }
  // Some repositories silently drop unknown labels instead of answering 422.
  // Add it explicitly so the intake and the dedupe query can find the issue,
  // even when the response carries some other default label.
  const applied = result.ok && result.payload && Array.isArray(result.payload.labels)
    ? result.payload.labels
    : [];
  const number = result.ok && result.payload ? Number(result.payload.number) : 0;
  const hasReportLabel = applied.some((label) => label && label.name === ISSUE_LABEL);
  if (result.ok && Number.isFinite(number) && !hasReportLabel) {
    await ensureLabel(env, repo);
    const labelled = await github(
      env,
      'POST',
      `/repos/${repo}/issues/${number}/labels`,
      { labels: [ISSUE_LABEL] },
    );
    if (labelled.ok) result.payload.labels = [...applied, { name: ISSUE_LABEL }];
  }
  return result;
}

/** Keep one open issue per broken feed, but record that it is still happening. */
async function noteRecurrence(env, repo, issue, report) {
  const updated = Date.parse(issue.updated_at || '');
  if (Number.isFinite(updated) && Date.now() - updated < COMMENT_AFTER_MS) return;
  await github(env, 'POST', `/repos/${repo}/issues/${issue.number}/comments`, {
    body: `Seen again: **${report.channel}**, ${report.appVersion || 'unknown build'} on ${report.platform || 'unknown platform'}, ${report.reportedAt}.`,
  });
}

const rate = new Map();

function rateLimited(ip) {
  const now = Date.now();
  for (const [key, entry] of rate) {
    if (now - entry.start > RATE_WINDOW_MS) rate.delete(key);
  }
  const entry = rate.get(ip);
  if (!entry) {
    rate.set(ip, { start: now, count: 1 });
    return false;
  }
  entry.count += 1;
  return entry.count > RATE_MAX_PER_IP;
}

async function handleReport(request, env) {
  if (!env || !env.GITHUB_TOKEN) {
    return json({ ok: false, error: 'reporting is not configured (GITHUB_TOKEN is missing)' }, 503);
  }
  const repo = (env.GITHUB_REPO || '').trim() || DEFAULT_REPO;
  const length = Number(request.headers.get('content-length') || 0);
  if (length > MAX_BODY_BYTES) return json({ ok: false, error: 'report is too large' }, 413);

  let raw;
  try {
    const rawText = await request.text();
    if (rawText.length > MAX_BODY_BYTES) return json({ ok: false, error: 'report is too large' }, 413);
    raw = JSON.parse(rawText);
  } catch (_) {
    return json({ ok: false, error: 'report must be JSON' }, 400);
  }
  const report = normalizePayload(raw);
  if (!report) return json({ ok: false, error: 'a channel name is required' }, 400);

  const fingerprint = await fingerprintFor(report, repo);
  const issues = await listReports(env, repo);
  if (issues === null) {
    return json({ ok: false, error: 'could not check existing reports' }, 502);
  }
  const existing = findExisting(issues, fingerprint);
  if (existing) {
    const state = String(existing.state || '').toLowerCase();
    if (state === 'open') {
      await noteRecurrence(env, repo, existing, report);
      return json({ ok: true, status: 'duplicate', issue: existing.number, url: existing.html_url });
    }
    const closedAt = Date.parse(existing.closed_at || '');
    const rawDays = env.REPORT_REOPEN_DAYS;
    const configuredDays = rawDays == null || String(rawDays).trim() === '' ? NaN : Number(rawDays);
    const windowDays = Number.isFinite(configuredDays) && configuredDays >= 0 ? configuredDays : 30;
    const recent = Number.isFinite(closedAt) && Date.now() - closedAt < windowDays * 86400000;
    if (recent) {
      return json({ ok: true, status: 'resolved', issue: existing.number, url: existing.html_url });
    }
  }

  const created = await createIssue(env, repo, report, fingerprint);
  if (!created.ok) {
    const message = created.status === 401 || created.status === 403
      ? 'the report service token cannot create issues'
      : 'GitHub refused the report';
    return json({ ok: false, error: message }, 502);
  }
  return json({ ok: true, status: 'created', issue: created.payload.number, url: created.payload.html_url });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (request.method === 'OPTIONS') {
      return new Response(null, {
        status: 204,
        headers: {
          'access-control-allow-origin': '*',
          'access-control-allow-headers': 'content-type',
          'access-control-allow-methods': 'POST, OPTIONS',
        },
      });
    }
    if (url.pathname === '/healthz') {
      const repo = ((env && env.GITHUB_REPO) || '').trim() || DEFAULT_REPO;
      const github = await githubReadiness(env, repo);
      return json(
        {
          ok: github.ready,
          ready: github.ready,
          // Kept for the previous /healthz consumers, but now means a working
          // credential and repository, not merely that a secret exists.
          configured: github.ready,
          github: github.status,
          version: WORKER_VERSION,
        },
        github.ready ? 200 : 503,
      );
    }
    if (url.pathname !== '/report') return json({ ok: false, error: 'not found' }, 404);
    if (request.method !== 'POST') return json({ ok: false, error: 'use POST' }, 405);

    const ip = request.headers.get('cf-connecting-ip') || 'unknown';
    if (rateLimited(ip)) return json({ ok: false, error: 'too many reports; try again later' }, 429);

    try {
      return await handleReport(request, env);
    } catch (error) {
      return json({ ok: false, error: 'the report service could not reach GitHub' }, 502);
    }
  },
};

export { WORKER_VERSION, normalizePayload, fingerprintFor, buildIssueBody, issueTitle, findExisting, feedIdentity, publicUrl, serverPosition };
