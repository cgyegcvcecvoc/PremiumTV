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

/** A small in-memory stand-in for the D1 queue binding (env.DB). */
function fakeD1() {
  const rows = new Map();
  const db = {
    prepare(sql) {
      const statement = {
        sql,
        args: [],
        bind(...args) {
          this.args = args;
          return this;
        },
        async first() {
          if (!sql.startsWith('SELECT COUNT(*) AS count FROM report_queue')) {
            throw new Error(`unexpected first: ${sql}`);
          }
          const cutoff = statement.args[0];
          return { count: [...rows.values()].filter((row) => row.last_seen >= cutoff).length };
        },
        async run() {
          if (sql.startsWith('CREATE TABLE')) return { success: true, meta: { changes: 0 } };
          if (sql.startsWith('INSERT OR IGNORE INTO report_queue')) {
            const [fingerprint, payload, title, body, firstSeen, lastSeen] = statement.args;
            if (rows.has(fingerprint)) return { success: true, meta: { changes: 0 } };
            rows.set(fingerprint, { fingerprint, payload, title, body, sightings: 1, first_seen: firstSeen, last_seen: lastSeen });
            return { success: true, meta: { changes: 1 } };
          }
          if (sql.startsWith('UPDATE report_queue')) {
            const [payload, title, body, lastSeen, fingerprint] = statement.args;
            const row = rows.get(fingerprint);
            if (!row) return { success: true, meta: { changes: 0 } };
            row.payload = payload;
            row.title = title;
            row.body = body;
            row.sightings += 1;
            row.last_seen = lastSeen;
            return { success: true, meta: { changes: 1 } };
          }
          if (sql.startsWith('DELETE FROM report_queue')) {
            const cutoff = statement.args[0];
            let changes = 0;
            for (const [key, row] of rows) {
              if (row.last_seen < cutoff) {
                rows.delete(key);
                changes += 1;
              }
            }
            return { success: true, meta: { changes } };
          }
          throw new Error(`unexpected run: ${sql}`);
        },
        async all() {
          if (!sql.startsWith('SELECT fingerprint, title, body, payload')) {
            throw new Error(`unexpected all: ${sql}`);
          }
          const [cutoff, limit, offset] = statement.args;
          const results = [...rows.values()]
            .filter((row) => row.last_seen >= cutoff)
            .sort((a, b) => b.last_seen.localeCompare(a.last_seen))
            .slice(offset, offset + limit);
          return { results };
        },
      };
      return statement;
    },
  };
  return { DB: db, rows };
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

test('without a token reports queue in D1 and keep the issue block', async () => {
  const worker = await load();
  const queue = fakeD1();
  const env = { DB: queue.DB, GITHUB_REPO: 'acme/app' };
  const first = await worker.default.fetch(request(report), env);
  const firstBody = await first.json();
  assert.equal(first.status, 200);
  assert.equal(firstBody.status, 'created');
  assert.equal(firstBody.queued, true);
  assert.equal(queue.rows.size, 1);

  const again = await worker.default.fetch(
    request({ ...report, url: 'http://23.237.104.106:8080/USA_BTN/index.m3u8?token=other' }),
    env,
  );
  const againBody = await again.json();
  assert.equal(againBody.status, 'duplicate');
  assert.equal(queue.rows.size, 1);
  assert.equal([...queue.rows.values()][0].sightings, 2);

  const health = await worker.default.fetch(new Request('https://reports.test/healthz'), env);
  const healthBody = await health.json();
  assert.equal(healthBody.configured, true);
  assert.equal(healthBody.mode, 'queue');

  const pending = await worker.default.fetch(new Request('https://reports.test/queue'), env);
  const pendingBody = await pending.json();
  assert.equal(pendingBody.ok, true);
  assert.equal(pendingBody.count, 1);
  assert.equal(pendingBody.reports[0].channel, 'Big Ten Network');
  assert.match(pendingBody.reports[0].title, /Big Ten Network/);
  assert.match(pendingBody.reports[0].body, /premiumtv-fingerprint:/);
  assert.match(pendingBody.reports[0].body, /"error":"The stream stopped after ten minutes"/);
  assert.equal(pendingBody.reports[0].sightings, 2);
  assert.equal(pendingBody.hasMore, false);
});

test('a queue write failure is an error, never a false duplicate', async () => {
  const worker = await load();
  const broken = {
    prepare() {
      return {
        bind() { return this; },
        async run() { throw new Error('D1 is unavailable'); },
        async first() { return null; },
        async all() { return { results: [] }; },
      };
    },
  };
  const response = await worker.default.fetch(request(report), { DB: broken, GITHUB_REPO: 'acme/app' });
  const body = await response.json();
  assert.equal(response.status, 502);
  assert.equal(body.ok, false);
  assert.notEqual(body.status, 'duplicate');
});

test('the queue can be paged so no report is starved', async () => {
  const worker = await load();
  const queue = fakeD1();
  const env = { DB: queue.DB, GITHUB_REPO: 'acme/app' };
  await worker.default.fetch(request(report), env);
  await worker.default.fetch(request({ ...report, channel: 'WGAL', url: 'https://example.test/wgal.m3u8' }), env);
  const page1 = await (await worker.default.fetch(new Request('https://reports.test/queue?limit=1&offset=0'), env)).json();
  const page2 = await (await worker.default.fetch(new Request('https://reports.test/queue?limit=1&offset=1'), env)).json();
  assert.equal(page1.total, 2);
  assert.equal(page1.count, 1);
  assert.equal(page1.hasMore, true);
  assert.equal(page2.count, 1);
  assert.equal(page2.hasMore, false);
  assert.notEqual(page1.reports[0].fingerprint, page2.reports[0].fingerprint);
});
