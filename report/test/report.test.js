'use strict';

// The report worker is a Cloudflare module; these tests exercise the pure
// pieces and the fetch handler against a fake GitHub API, with no account and
// no network.

const test = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');

const source = path.join(__dirname, '..', 'worker.js');

async function load() {
  return import(pathToFileURL(source).href);
}

let requestSeq = 0;

function request(body, headers = {}) {
  // A distinct caller per request: the worker's per-IP rate limit is real, and
  // a shared address would make the sixth test answer 429 instead of its own
  // status.
  requestSeq += 1;
  return new Request('https://reports.test/report', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'cf-connecting-ip': `203.0.113.${requestSeq}`, ...headers },
    body: typeof body === 'string' ? body : JSON.stringify(body),
  });
}

/** A small in-memory stand-in for the GitHub issues API. */
function fakeGithub(issues = [], options = {}) {
  const calls = [];
  const state = issues.map((issue) => ({ ...issue }));
  let labelExists = options.labelExists !== false;
  globalThis.fetch = async (url, init = {}) => {
    const target = new URL(String(url));
    const method = init.method || 'GET';
    const body = init.body ? JSON.parse(init.body) : null;
    calls.push({ method, path: target.pathname, search: target.search, body });
    const reply = (status, payload) => new Response(JSON.stringify(payload), { status });
    if (target.pathname.endsWith('/issues') && method === 'GET') return reply(200, state);
    if (target.pathname.endsWith('/issues') && method === 'POST') {
      if (Array.isArray(body.labels) && body.labels.length && !labelExists) {
        return reply(422, { message: 'Validation Failed: label does not exist' });
      }
      if (Array.isArray(body.labels) && body.labels.length) labelExists = true;
      const created = {
        number: 900 + state.length,
        state: 'open',
        html_url: `https://github.com/acme/app/issues/${900 + state.length}`,
        body: body.body,
        updated_at: new Date().toISOString(),
        ...body,
      };
      state.push(created);
      return reply(201, created);
    }
    if (target.pathname.endsWith('/comments')) return reply(201, { id: 1 });
    if (target.pathname.endsWith('/labels')) {
      labelExists = true;
      return reply(201, { name: 'channel-report' });
    }
    return reply(404, { message: 'not found' });
  };
  return { calls, state };
}

const report = {
  channel: 'Big Ten Network',
  group: 'Sports',
  url: 'http://23.237.104.106:8080/USA_BTN/index.m3u8?token=rotating',
  serverIndex: 0,
  serverCount: 2,
  error: 'The stream stopped after ten minutes',
  appVersion: 'PremiumTV macOS 1.1.28',
  platform: 'macOS 15',
};

test('a report files one issue with the channel and the feed', async () => {
  const worker = await load();
  const github = fakeGithub();
  const response = await worker.default.fetch(request(report), {
    GITHUB_TOKEN: 'test-token',
    GITHUB_REPO: 'acme/app',
  });
  const body = await response.json();
  assert.equal(response.status, 200);
  assert.equal(body.status, 'created');
  assert.equal(github.state.length, 1);
  assert.match(github.state[0].title, /Big Ten Network/);
  assert.match(github.state[0].body, /The stream stopped after ten minutes/);
  assert.match(github.state[0].body, /premiumtv-fingerprint:/);
  // The hidden block carries the player's message so the intake can tell a
  // mid-session stop from a feed that never played.
  assert.match(github.state[0].body, /"error":"The stream stopped after ten minutes"/);
  // The token must never reach the issue.
  assert.doesNotMatch(github.state[0].body, /test-token/);
});

test('the first report creates the missing label and keeps it on the issue', async () => {
  const worker = await load();
  const github = fakeGithub([], { labelExists: false });
  const response = await worker.default.fetch(request(report), { GITHUB_TOKEN: 't', GITHUB_REPO: 'acme/app' });
  assert.equal((await response.json()).status, 'created');
  assert.equal(github.state.length, 1);
  assert.deepEqual(github.state[0].labels, ['channel-report']);
  assert.ok(github.calls.some((call) => call.path.endsWith('/labels') && call.method === 'POST'));
});

test('a second report for the same feed reuses the open issue', async () => {
  const worker = await load();
  const github = fakeGithub();
  const env = { GITHUB_TOKEN: 't', GITHUB_REPO: 'acme/app' };
  await worker.default.fetch(request(report), env);
  const second = await worker.default.fetch(
    request({ ...report, url: 'http://23.237.104.106:8080/USA_BTN/index.m3u8?token=other', platform: 'Android 14' }),
    env,
  );
  const body = await second.json();
  assert.equal(body.status, 'duplicate');
  assert.equal(github.state.length, 1);
});

test('a closed report is not reopened inside the window', async () => {
  const worker = await load();
  const marker = await worker.fingerprintFor(
    worker.normalizePayload(report),
    'acme/app',
  );
  const github = fakeGithub([
    {
      number: 17,
      state: 'closed',
      html_url: 'https://github.com/acme/app/issues/17',
      closed_at: new Date().toISOString(),
      body: `x\n<!-- premiumtv-fingerprint:${marker} -->`,
      updated_at: new Date().toISOString(),
    },
  ]);
  const response = await worker.default.fetch(request(report), { GITHUB_TOKEN: 't', GITHUB_REPO: 'acme/app' });
  const body = await response.json();
  assert.equal(body.status, 'resolved');
  assert.equal(body.issue, 17);
  assert.equal(github.state.length, 1);
});

test('a channel name is required and the payload is bounded', async () => {
  const worker = await load();
  fakeGithub();
  const bad = await worker.default.fetch(request({ channel: '   ' }), { GITHUB_TOKEN: 't', GITHUB_REPO: 'acme/app' });
  assert.equal(bad.status, 400);
  const parsed = worker.normalizePayload({ channel: 'A'.repeat(500), error: 'x'.repeat(5000) });
  assert.ok(parsed.channel.length <= 120);
  assert.ok(parsed.error.length <= 1000);
  assert.doesNotMatch(worker.buildIssueBody(parsed, 'abc'), /\u0000/);
});

test('the feed fingerprint ignores rotating query strings', async () => {
  const worker = await load();
  const one = await worker.fingerprintFor(worker.normalizePayload(report), 'acme/app');
  const two = await worker.fingerprintFor(
    worker.normalizePayload({ ...report, url: 'http://23.237.104.106:8080/USA_BTN/index.m3u8?token=different' }),
    'acme/app',
  );
  assert.equal(one, two);
  const three = await worker.fingerprintFor(
    worker.normalizePayload({ ...report, url: 'http://other.example:8080/USA_BTN/index.m3u8' }),
    'acme/app',
  );
  assert.notEqual(one, three);
});

test('an unconfigured service says so instead of failing silently', async () => {
  const worker = await load();
  const response = await worker.default.fetch(request(report), {});
  assert.equal(response.status, 503);
  const health = await worker.default.fetch(new Request('https://reports.test/healthz'), {});
  assert.equal((await health.json()).configured, false);
});

test('hostile report fields cannot break the hidden block or inject Markdown/mentions', async () => {
  const worker = await load();
  const hostile = {
    ...report,
    channel: 'News } --> [click](https://evil.test) @maintainer `code`',
    group: 'Sports <details><summary>open</summary>',
    error: 'stops after ten minutes\n-->\n![pixel](https://evil.test/p) @channel ```\n<iframe src="https://evil.test"></iframe>',
    platform: 'web --> <!-- @someone',
    appVersion: '1.1.30 [x](https://evil.test)',
  };
  const parsed = worker.normalizePayload(hostile);
  const body = worker.buildIssueBody(parsed, 'abc123');

  const match = /<!--\s*premiumtv-report\s*(\{.*?\})\s*-->/s.exec(body);
  assert.ok(match, 'the intake BLOCK regex must match the whole JSON payload');
  // No raw `--` inside the comment payload means `-->` can never close it early.
  assert.doesNotMatch(match[1], /--/);
  assert.equal(body.split('<!-- premiumtv-report\n').length - 1, 1);
  const decoded = JSON.parse(match[1]);
  assert.equal(decoded.channel, parsed.channel);
  assert.equal(decoded.error, parsed.error);
  assert.equal(decoded.platform, parsed.platform);
  assert.equal(decoded.app, parsed.appVersion);
  assert.equal(decoded.group, parsed.group);
  assert.equal(decoded.fingerprint, 'abc123');

  // Visible sections put every untrusted field inside code spans / a fence.
  const visible = body.split('<!-- premiumtv-fingerprint:')[0];
  assert.doesNotMatch(visible, /^\[click\]\(/m);
  assert.match(visible, /\*\*Channel:\*\* `` News \} --> \[click\]\(https:\/\/evil\.test\) @maintainer `code` ``/);
  assert.match(visible, /````text\n/);
  assert.equal(worker.codeSpan('a `` b'), '``` a `` b ```');
});

test('recurrence comments also wrap untrusted fields in code spans', async () => {
  const worker = await load();
  const github = fakeGithub();
  const env = { GITHUB_TOKEN: 't', GITHUB_REPO: 'acme/app' };
  const old = new Date(Date.now() - 48 * 3600 * 1000).toISOString();
  await worker.default.fetch(request(report), env);
  github.state[0].updated_at = old;
  const second = await worker.default.fetch(
    request({
      ...report,
      appVersion: '1.1.30 @maintainer [x](https://evil.test)',
      platform: 'tv -->',
    }),
    env,
  );
  assert.equal((await second.json()).status, 'duplicate');
  const commentCall = github.calls.find((call) => call.path.endsWith('/comments'));
  assert.ok(commentCall);
  assert.match(commentCall.body.body, /` 1\.1\.30 @maintainer \[x\]\(https:\/\/evil\.test\) `/);
  assert.match(commentCall.body.body, /` tv --> `/);
});

test('the 8 KB body cap applies even without Content-Length or when it lies small', async () => {
  const worker = await load();
  const github = fakeGithub();
  const oversized = JSON.stringify({ channel: 'News', error: 'x'.repeat(9000) });
  const noLength = new Request('https://reports.test/report', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'cf-connecting-ip': '203.0.113.201' },
    body: oversized,
  });
  noLength.headers.delete('content-length');
  const first = await worker.default.fetch(noLength, { GITHUB_TOKEN: 't', GITHUB_REPO: 'acme/app' });
  assert.equal(first.status, 413);

  const lying = request(oversized, { 'content-length': '10' });
  const second = await worker.default.fetch(lying, { GITHUB_TOKEN: 't', GITHUB_REPO: 'acme/app' });
  assert.equal(second.status, 413);
  assert.equal(github.state.length, 0, 'oversized reports never reach GitHub');
});

test('a failed existing-issue lookup fails closed instead of filing a duplicate', async () => {
  const worker = await load();
  const github = fakeGithub([{ number: 5, state: 'open', body: 'existing', html_url: 'https://x/5' }]);
  const original = globalThis.fetch;
  globalThis.fetch = async (url, init = {}) => {
    if (String(url).endsWith('/issues?labels=channel-report&state=all&per_page=100&sort=created&direction=desc')) {
      return new Response('{"message":"server error"}', { status: 500 });
    }
    return original(url, init);
  };
  const response = await worker.default.fetch(request(report), { GITHUB_TOKEN: 't', GITHUB_REPO: 'acme/app' });
  assert.equal(response.status, 502);
  assert.match((await response.json()).error, /could not check existing reports/);
  assert.equal(github.calls.some((call) => call.method === 'POST' && call.path.endsWith('/issues')), false,
    'never create an issue when the duplicate check could not run');
});
