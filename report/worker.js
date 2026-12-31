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
const MAX_BODY_BYTES = 8192;
const MAX_CHANNEL = 120;
const MAX_GROUP = 80;
const MAX_URL = 1200;
const MAX_ERROR = 1000;
const MAX_VERSION = 100;
const MAX_PLATFORM = 250;
const MAX_TITLE = 140;
const RATE_WINDOW_MS = 60 * 60 * 1000;
const RATE_MAX_PER_IP = 6;
const COMMENT_AFTER_MS = 24 * 60 * 60 * 1000;
const QUEUE_KEEP_MS = 90 * 24 * 60 * 60 * 1000;
const QUEUE_PAGE = 200;
const QUEUE_MAX_PAGE = 500;

const CONTROL = /[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g;

/** Trim, strip control characters, bound the length and join with an ellipsis. */
function text(value, limit) {
  const cleaned = String(value == null ? '' : value)
    .replace(/\r\n?/g, '\n')
    .replace(CONTROL, '')
    .trim();
  return cleaned.length > limit ? cleaned.slice(0, Math.max(0, limit - 1)) + '…' : cleaned;
}

/** "2 of 3" for a valid position; "unknown" when the caller has no walk. */
function serverPosition(index, count) {
  const number = Number(index);
  const total = Number(count);
  if (!Number.isFinite(number) || !Number.isFinite(total) || total < 1) return 'unknown';
  const current = Math.min(Math.max(0, Math.floor(number)), total - 1) + 1;
  return `${current} of ${total}`;
}

function normalizePayload(raw) {
  const info = raw && typeof raw === 'object' ? raw : {};
  const channel = text(info.channel || info.name, MAX_CHANNEL);
  if (!channel) return null;
  return {
    schema: SCHEMA,
    channel,
    group: text(info.group, MAX_GROUP),
    url: text(info.url || info.stream, MAX_URL),
    error: text(info.error, MAX_ERROR),
    appVersion: text(info.appVersion, MAX_VERSION),
    platform: text(info.platform, MAX_PLATFORM),
    server: serverPosition(info.serverIndex, info.serverCount),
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
    return value.split('?')[0].slice(0, MAX_URL);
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
  if (report.url) lines.push(`**Stream:** ${report.url}`);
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
    JSON.stringify({
      schema: report.schema,
      fingerprint,
      channel: report.channel,
      group: report.group,
      url: report.url,
      // The intake uses this to tell "will not play" from "stops after ten
      // minutes": a one-second probe must not close a session-length fault.
      error: report.error,
      server: report.server,
      app: report.appVersion,
      platform: report.platform,
      reported: report.reportedAt,
    }),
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
      'access-control-allow-methods': 'GET, POST, OPTIONS',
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
      'user-agent': 'PremiumTV-Report/1.0 (+https://github.com/cgyegcvcecvoc/PremiumTV)',
      'x-github-api-version': '2022-11-28',
      'content-type': 'application/json',
    },
    body: body == null ? undefined : JSON.stringify(body),
  });
  const payload = await response.json().catch(() => null);
  return { ok: response.ok, status: response.status, payload };
}

/** Issues (not pull requests) carrying this report, newest first. */
async function listReports(env, repo) {
  const { ok, payload } = await github(
    env,
    'GET',
    `/repos/${repo}/issues?labels=${encodeURIComponent(ISSUE_LABEL)}&state=all&per_page=100&sort=created&direction=desc`,
  );
  if (!ok || !Array.isArray(payload)) return [];
  return payload.filter((issue) => issue && !issue.pull_request);
}

function findExisting(issues, fingerprint) {
  const marker = markerFor(fingerprint);
  return issues.find((issue) => typeof issue.body === 'string' && (issue.body.includes(marker) || issue.body.includes(`"fingerprint":"${fingerprint}"`)));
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
  // Add it explicitly so the intake and the dedupe query can find the issue.
  const applied = result.ok && result.payload && Array.isArray(result.payload.labels)
    ? result.payload.labels
    : null;
  if (applied && applied.length === 0) {
    await ensureLabel(env, repo);
    await github(env, 'POST', `/repos/${repo}/issues/${result.payload.number}/labels`, { labels: [ISSUE_LABEL] });
    result.payload.labels = [{ name: ISSUE_LABEL }];
  }
  return result;
}

/**
 * The queue fallback lets a report service with no repository secret still
 * accept reports. Rows wait in D1 until the GitHub Actions filing job,
 * which has the workflow's built-in token, turns each one into an issue.
 */
function queueConfigured(env) {
  return Boolean(env && env.DB && typeof env.DB.prepare === 'function');
}

const queueReady = new WeakSet();
const QUEUE_SCHEMA = `CREATE TABLE IF NOT EXISTS report_queue (
    fingerprint TEXT PRIMARY KEY,
    payload TEXT NOT NULL,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    sightings INTEGER NOT NULL DEFAULT 1,
    first_seen TEXT NOT NULL,
    last_seen TEXT NOT NULL
  )`;

async function ensureQueue(env) {
  if (queueReady.has(env.DB)) return;
  await env.DB.prepare(QUEUE_SCHEMA).run();
  queueReady.add(env.DB);
}

async function enqueueReport(env, repo, report) {
  await ensureQueue(env);
  const fingerprint = await fingerprintFor(report, repo);
  const title = issueTitle(report);
  const body = buildIssueBody(report, fingerprint);
  const payload = JSON.stringify(report);
  const now = new Date().toISOString();
  // INSERT OR IGNORE plus the affected-row count is the atomic check: a real
  // database error throws instead of being mistaken for a duplicate sighting,
  // so the viewer never sees success for a report that was not stored.
  const inserted = await env.DB.prepare(
    'INSERT OR IGNORE INTO report_queue (fingerprint, payload, title, body, sightings, first_seen, last_seen) VALUES (?, ?, ?, ?, 1, ?, ?)',
  ).bind(fingerprint, payload, title, body, now, now).run();
  if (inserted && inserted.meta && Number(inserted.meta.changes) === 1) {
    const cutoff = new Date(Date.now() - QUEUE_KEEP_MS).toISOString();
    await env.DB.prepare('DELETE FROM report_queue WHERE last_seen < ?').bind(cutoff).run();
    return { ok: true, status: 'created', queued: true, fingerprint };
  }
  const updated = await env.DB.prepare(
    'UPDATE report_queue SET payload = ?, title = ?, body = ?, sightings = sightings + 1, last_seen = ? WHERE fingerprint = ?',
  ).bind(payload, title, body, now, fingerprint).run();
  if (!updated || !updated.meta || Number(updated.meta.changes) < 1) {
    throw new Error('the report could not be written to the queue');
  }
  return { ok: true, status: 'duplicate', queued: true, fingerprint };
}

async function readQueue(env, limit = QUEUE_PAGE, offset = 0) {
  await ensureQueue(env);
  const cutoff = new Date(Date.now() - QUEUE_KEEP_MS).toISOString();
  const page = Math.min(Math.max(Math.floor(Number(limit) || QUEUE_PAGE), 1), QUEUE_MAX_PAGE);
  const start = Math.max(Math.floor(Number(offset) || 0), 0);
  const result = await env.DB.prepare(
    'SELECT fingerprint, title, body, payload, sightings, first_seen, last_seen FROM report_queue WHERE last_seen >= ? ORDER BY last_seen DESC LIMIT ? OFFSET ?',
  ).bind(cutoff, page, start).all();
  const rows = result && Array.isArray(result.results) ? result.results : [];
  const totalRow = await env.DB.prepare(
    'SELECT COUNT(*) AS count FROM report_queue WHERE last_seen >= ?',
  ).bind(cutoff).first();
  const total = totalRow ? Number(totalRow.count) || rows.length : rows.length;
  const reports = rows.map((row) => {
    let payload = {};
    try {
      payload = JSON.parse(String(row.payload || '{}')) || {};
    } catch (_) {
      payload = {};
    }
    return {
      fingerprint: row.fingerprint,
      title: row.title,
      body: row.body,
      channel: payload.channel || '',
      group: payload.group || '',
      url: payload.url || '',
      error: payload.error || '',
      appVersion: payload.appVersion || '',
      platform: payload.platform || '',
      server: payload.server || '',
      reportedAt: payload.reportedAt || '',
      sightings: Number(row.sightings) || 1,
      firstSeen: row.first_seen || '',
      lastSeen: row.last_seen || '',
    };
  });
  return {
    ok: true,
    mode: 'queue',
    count: reports.length,
    total,
    offset: start,
    hasMore: start + reports.length < total,
    reports,
  };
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
  const repo = ((env && env.GITHUB_REPO) || DEFAULT_REPO).trim();
  const length = Number(request.headers.get('content-length') || 0);
  if (length > MAX_BODY_BYTES) return json({ ok: false, error: 'report is too large' }, 413);

  let raw;
  try {
    raw = await request.json();
  } catch (_) {
    return json({ ok: false, error: 'report must be JSON' }, 400);
  }
  const report = normalizePayload(raw);
  if (!report) return json({ ok: false, error: 'a channel name is required' }, 400);

  if (!env || !env.GITHUB_TOKEN) {
    if (queueConfigured(env)) return json(await enqueueReport(env, repo, report));
    return json({ ok: false, error: 'reporting is not configured (GITHUB_TOKEN is missing)' }, 503);
  }

  const fingerprint = await fingerprintFor(report, repo);
  const existing = findExisting(await listReports(env, repo), fingerprint);
  if (existing) {
    const state = String(existing.state || '').toLowerCase();
    if (state === 'open') {
      await noteRecurrence(env, repo, existing, report);
      return json({ ok: true, status: 'duplicate', issue: existing.number, url: existing.html_url });
    }
    const closedAt = Date.parse(existing.closed_at || '');
    const windowDays = Number(env.REPORT_REOPEN_DAYS || 30);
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
    if (request.method === 'OPTIONS') return json({ ok: true }, 204);
    if (url.pathname === '/healthz') {
      const direct = Boolean(env && env.GITHUB_TOKEN);
      const queue = queueConfigured(env);
      return json({ ok: true, configured: direct || queue, mode: direct ? 'direct' : queue ? 'queue' : 'none' });
    }
    if (url.pathname === '/queue') {
      if (request.method !== 'GET') return json({ ok: false, error: 'use GET' }, 405);
      if (!queueConfigured(env)) return json({ ok: true, mode: 'none', count: 0, total: 0, offset: 0, hasMore: false, reports: [] });
      try {
        return json(await readQueue(
          env,
          url.searchParams.get('limit') || QUEUE_PAGE,
          url.searchParams.get('offset') || 0,
        ));
      } catch (error) {
        return json({ ok: false, error: 'the report queue could not be read' }, 502);
      }
    }
    if (url.pathname !== '/report') return json({ ok: false, error: 'not found' }, 404);
    if (request.method !== 'POST') return json({ ok: false, error: 'use POST' }, 405);

    const ip = request.headers.get('cf-connecting-ip') || 'unknown';
    if (rateLimited(ip)) return json({ ok: false, error: 'too many reports; try again later' }, 429);

    try {
      return await handleReport(request, env);
    } catch (error) {
      return json({ ok: false, error: 'the report service is unavailable; try again later' }, 502);
    }
  },
};

export { normalizePayload, fingerprintFor, buildIssueBody, issueTitle, findExisting, feedIdentity, serverPosition };
