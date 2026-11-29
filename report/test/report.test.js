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
    if (target.pathname.endsWith('/issues') && method === 'GET') {
      if (options.failList) return reply(500, { message: 'list failed' });
      const perPage = Number(target.searchParams.get('per_page') || 30);
      const page = Math.max(1, Number(target.searchParams.get('page') || 1));
      return reply(200, state.slice((page - 1) * perPage, page * perPage));
    }
    if (target.pathname.endsWith('/issues') && method === 'POST') {
      if (options.failCreate) return reply(500, { message: 'create failed' });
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
        labels: (body.labels || []).map((name) => ({ name })),
      };
      if (options.dropLabels) created.labels = [{ name: 'triage' }];
      state.push(created);
      return reply(201, created);
    }
    if (target.pathname.endsWith('/comments')) return reply(201, { id: 1 });
    const issueLabel = target.pathname.match(/\/issues\/(\d+)\/labels$/);
    if (issueLabel && method === 'POST') {
      const issue = state.find((item) => item.number === Number(issueLabel[1]));
      if (issue) {
        issue.labels = [...(issue.labels || []), ...(body.labels || []).map((name) => ({ name }))];
      }
      return reply(200, issue ? issue.labels : []);
    }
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
  // The token must never reach the issue, and neither must a signed feed's
  // query string: issues are public and the token is a credential.
  assert.doesNotMatch(github.state[0].body, /test-token/);
  assert.doesNotMatch(github.state[0].body, /token=rotating/);
  assert.match(github.state[0].body, /http:\/\/23\.237\.104\.106:8080\/USA_BTN\/index\.m3u8/);
});

test('the first report creates the missing label and keeps it on the issue', async () => {
  const worker = await load();
  const github = fakeGithub([], { labelExists: false });
  const response = await worker.default.fetch(request(report), { GITHUB_TOKEN: 't', GITHUB_REPO: 'acme/app' });
  assert.equal((await response.json()).status, 'created');
  assert.equal(github.state.length, 1);
  assert.deepEqual(github.state[0].labels, [{ name: 'channel-report' }]);
  assert.ok(github.calls.some((call) => call.path.endsWith('/labels') && call.method === 'POST'));
});

test('a silently dropped report label is added for dedupe', async () => {
  const worker = await load();
  const github = fakeGithub([], { dropLabels: true });
  const response = await worker.default.fetch(request(report), {
    GITHUB_TOKEN: 't',
    GITHUB_REPO: 'acme/app',
  });
  assert.equal((await response.json()).status, 'created');
  assert.ok(
    github.calls.some((call) => /\/issues\/\d+\/labels$/.test(call.path) && call.method === 'POST'),
  );
  assert.deepEqual(github.state[0].labels, [{ name: 'triage' }, { name: 'channel-report' }]);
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

test('an older report past the first page still deduplicates', async () => {
  const worker = await load();
  const marker = await worker.fingerprintFor(worker.normalizePayload(report), 'acme/app');
  const filler = Array.from({ length: 100 }, (_, index) => ({
    number: index + 1,
    state: 'open',
    body: 'an unrelated issue',
    updated_at: new Date().toISOString(),
  }));
  const github = fakeGithub([
    ...filler,
    {
      number: 101,
      state: 'open',
      html_url: 'https://github.com/acme/app/issues/101',
      body: `x\n<!-- premiumtv-fingerprint:${marker} -->`,
      updated_at: new Date().toISOString(),
    },
  ]);
  const response = await worker.default.fetch(request(report), {
    GITHUB_TOKEN: 't',
    GITHUB_REPO: 'acme/app',
  });
  assert.equal((await response.json()).status, 'duplicate');
  assert.equal(github.state.length, 101);
  assert.ok(github.calls.some((call) => call.path.endsWith('/issues') && call.search.includes('page=2')));
});

test('a failed issue list does not create a duplicate report', async () => {
  const worker = await load();
  const github = fakeGithub([], { failList: true });
  const response = await worker.default.fetch(request(report), {
    GITHUB_TOKEN: 't',
    GITHUB_REPO: 'acme/app',
  });
  assert.equal(response.status, 502);
  assert.equal(github.state.length, 0);
});

test('a failed issue creation is reported as a failure', async () => {
  const worker = await load();
  const github = fakeGithub([], { failCreate: true });
  const response = await worker.default.fetch(request(report), {
    GITHUB_TOKEN: 't',
    GITHUB_REPO: 'acme/app',
  });
  assert.equal(response.status, 502);
  assert.equal(github.state.length, 0);
});

test('an open duplicate wins over a newer closed copy', async () => {
  const worker = await load();
  const marker = await worker.fingerprintFor(worker.normalizePayload(report), 'acme/app');
  const now = new Date().toISOString();
  const github = fakeGithub([
    {
      number: 20,
      state: 'closed',
      html_url: 'https://github.com/acme/app/issues/20',
      closed_at: now,
      body: `x\n<!-- premiumtv-fingerprint:${marker} -->`,
      updated_at: now,
    },
    {
      number: 19,
      state: 'open',
      html_url: 'https://github.com/acme/app/issues/19',
      body: `x\n<!-- premiumtv-fingerprint:${marker} -->`,
      updated_at: now,
    },
  ]);
  const response = await worker.default.fetch(request(report), {
    GITHUB_TOKEN: 't',
    GITHUB_REPO: 'acme/app',
  });
  const body = await response.json();
  assert.equal(body.status, 'duplicate');
  assert.equal(body.issue, 19);
  assert.equal(github.state.length, 2);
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

  // A typo in REPORT_REOPEN_DAYS must fall back to 30 days, not disable the
  // suppression window and reopen the issue immediately.
  const invalidWindow = await worker.default.fetch(request(report), {
    GITHUB_TOKEN: 't',
    GITHUB_REPO: 'acme/app',
    REPORT_REOPEN_DAYS: 'not-a-number',
  });
  assert.equal((await invalidWindow.json()).status, 'resolved');
  assert.equal(github.state.length, 1);

  // An empty secret is unset, not "reopen immediately".
  const emptyWindow = await worker.default.fetch(request(report), {
    GITHUB_TOKEN: 't',
    GITHUB_REPO: 'acme/app',
    REPORT_REOPEN_DAYS: '',
  });
  assert.equal((await emptyWindow.json()).status, 'resolved');
  assert.equal(github.state.length, 1);

  const whitespaceWindow = await worker.default.fetch(request(report), {
    GITHUB_TOKEN: 't',
    GITHUB_REPO: 'acme/app',
    REPORT_REOPEN_DAYS: '   ',
  });
  assert.equal((await whitespaceWindow.json()).status, 'resolved');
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

test('a comment terminator in the player message cannot break the hidden block', async () => {
  const worker = await load();
  const parsed = worker.normalizePayload({ channel: 'C', error: 'stop --> now' });
  const body = worker.buildIssueBody(parsed, 'abc');
  assert.match(body, /stop --\\u003e now/);
  const hidden = body.slice(body.indexOf('<!-- premiumtv-report'));
  assert.equal(hidden.split('-->').length, 2, 'only the real closing marker remains');
});

test('a malformed URL still loses its fragment and query', async () => {
  const worker = await load();
  assert.doesNotMatch(worker.publicUrl('not a url?token=secret#frag'), /secret|#/);
  assert.doesNotMatch(worker.feedIdentity('not a url?token=secret#frag'), /secret|#/);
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

test('an OPTIONS preflight has no body', async () => {
  const worker = await load();
  const response = await worker.default.fetch(
    new Request('https://reports.test/report', { method: 'OPTIONS' }),
    {},
  );
  assert.equal(response.status, 204);
  assert.equal(await response.text(), '');
  assert.equal(response.headers.get('access-control-allow-origin'), '*');
});

test('an unconfigured service says so instead of failing silently', async () => {
  const worker = await load();
  const response = await worker.default.fetch(request(report), {});
  assert.equal(response.status, 503);
  const health = await worker.default.fetch(new Request('https://reports.test/healthz'), {});
  assert.equal((await health.json()).configured, false);
  const configured = await worker.default.fetch(new Request('https://reports.test/healthz'), { GITHUB_TOKEN: 't' });
  assert.equal((await configured.json()).configured, true);
});
