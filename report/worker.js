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

function longestBacktickRun(value) {
  let longest = 0;
  for (const match of String(value).matchAll(/`+/g)) {
    if (match[0].length > longest) longest = match[0].length;
  }
  return longest;
}

/**
 * Untrusted inline text as a CommonMark code span.
 *
 * Inside a code span GitHub renders no links, images, raw HTML or @mention
 * notifications. A fence one backtick longer than any run in the value (plus
 * the one-space padding CommonMark strips) preserves the exact text.
 */
function codeSpan(value) {
  const str = String(value == null ? '' : value).replace(/\r?\n/g, ' ');
  if (!str) return '';
  const fence = '`'.repeat(Math.max(1, longestBacktickRun(str) + 1));
  return `${fence} ${str} ${fence}`;
}

/** Untrusted multi-line text as a fenced code block that cannot break out. */
function codeFence(value) {
  const str = String(value == null ? '' : value);
  const fence = '`'.repeat(Math.max(3, longestBacktickRun(str) + 1));
  return `${fence}text\n${str}${str.endsWith('\n') ? '' : '\n'}${fence}`;
}

/**
 * JSON safe to place inside an HTML comment.
 *
 * Escaping `--`, `<`, `>` and `&` as JSON \\uXXXX sequences prevents a field
 * containing `-->` (for example `"} -->\ninjected"`) from closing the comment
 * early. JSON.parse / Python json.loads decode the escapes losslessly, so
 * scripts/report_intake.py reads the exact original strings.
 */
function commentSafeJson(payload) {
  return JSON.stringify(payload)
    .replace(/&/g, '\\u0026')
    .replace(/</g, '\\u003c')
    .replace(/>/g, '\\u003e')
    .replace(/--/g, '\\u002d\\u002d');
}

/** The issue body: readable by a person, parseable by the intake script. */
function buildIssueBody(report, fingerprint) {
  const lines = [
    '### Channel report',
    '',
    `**Channel:** ${codeSpan(report.channel)}`,
  ];
  if (report.group) lines.push(`**Category:** ${codeSpan(report.group)}`);
  lines.push(`**Server:** ${codeSpan(report.server)}`);
  if (report.url) lines.push(`**Stream:** ${codeSpan(report.url)}`);
  lines.push(
    '',
    '**What the player reported:**',
    '',
    codeFence(report.error || 'The feed did not play.'),
    '',
    `**App:** ${codeSpan(report.appVersion || 'unknown build')}`,
    `**Platform:** ${codeSpan(report.platform || 'unknown platform')}`,
    `**Reported:** ${codeSpan(report.reportedAt)}`,
    '',
    '_Filed by the PremiumTV report service. The intake job re-checks the feed and closes this when a working feed is published._',
    '',
    markerFor(fingerprint),
    '<!-- premiumtv-report',
    commentSafeJson({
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
      'user-agent': 'PremiumTV-Report/1.0 (+https://github.com/cgyegcvcecvoc/PremiumTV)',
      'x-github-api-version': '2022-11-28',
      'content-type': 'application/json',
    },
    body: body == null ? undefined : JSON.stringify(body),
  });
  const payload = await response.json().catch(() => null);
  return { ok: response.ok, status: response.status, payload };
}

/** Issues (not pull requests) carrying this report, newest first; null on API failure. */
async function listReports(env, repo) {
  const { ok, payload } = await github(
    env,
    'GET',
    `/repos/${repo}/issues?labels=${encodeURIComponent(ISSUE_LABEL)}&state=all&per_page=100&sort=created&direction=desc`,
  );
  // Returning [] on a failed lookup would file a fresh duplicate issue for a
  // feed whose open issue simply could not be read. Fail closed instead.
  if (!ok || !Array.isArray(payload)) return null;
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

/** Keep one open issue per broken feed, but record that it is still happening. */
async function noteRecurrence(env, repo, issue, report) {
  const updated = Date.parse(issue.updated_at || '');
  if (Number.isFinite(updated) && Date.now() - updated < COMMENT_AFTER_MS) return;
  await github(env, 'POST', `/repos/${repo}/issues/${issue.number}/comments`, {
    body: `Seen again: ${codeSpan(report.channel)}, ${codeSpan(report.appVersion || 'unknown build')} on ${codeSpan(report.platform || 'unknown platform')}, ${codeSpan(report.reportedAt)}.`,
  });
}

/**
 * Read a JSON request body up to maxBytes regardless of Content-Length.
 * Chunked requests (or a small declared length) cannot bypass the 8 KB cap.
 */
async function readBodyLimited(request, maxBytes) {
  if (!request.body || typeof request.body.getReader !== 'function') {
    const text = await request.text();
    return { tooLarge: new TextEncoder().encode(text).byteLength > maxBytes, text };
  }
  const reader = request.body.getReader();
  const chunks = [];
  let total = 0;
  try {
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      total += value.byteLength;
      if (total > maxBytes) {
        await reader.cancel().catch(() => {});
        return { tooLarge: true, text: '' };
      }
      chunks.push(value);
    }
  } finally {
    reader.releaseLock();
  }
  const bytes = new Uint8Array(total);
  let offset = 0;
  for (const chunk of chunks) {
    bytes.set(chunk, offset);
    offset += chunk.byteLength;
  }
  return { tooLarge: false, text: new TextDecoder().decode(bytes) };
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
  const repo = (env.GITHUB_REPO || DEFAULT_REPO).trim();
  const length = Number(request.headers.get('content-length') || 0);
  if (length > MAX_BODY_BYTES) return json({ ok: false, error: 'report is too large' }, 413);

  let raw;
  try {
    const body = await readBodyLimited(request, MAX_BODY_BYTES);
    if (body.tooLarge) return json({ ok: false, error: 'report is too large' }, 413);
    raw = JSON.parse(body.text);
  } catch (_) {
    return json({ ok: false, error: 'report must be JSON' }, 400);
  }
  const report = normalizePayload(raw);
  if (!report) return json({ ok: false, error: 'a channel name is required' }, 400);

  const fingerprint = await fingerprintFor(report, repo);
  const issues = await listReports(env, repo);
  if (!issues) {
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
      return json({ ok: true, configured: Boolean(env && env.GITHUB_TOKEN) });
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

export {
  normalizePayload, fingerprintFor, buildIssueBody, issueTitle, findExisting,
  feedIdentity, serverPosition, codeSpan, codeFence, commentSafeJson, readBodyLimited,
};
