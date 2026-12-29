'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const renderer = path.join(__dirname, '..', 'src', 'renderer');

function loadReport() {
  const window = {};
  vm.runInNewContext(fs.readFileSync(path.join(renderer, 'report.js'), 'utf8'), { window });
  return window.PremiumReport;
}

test('a report names the channel, the feed and the player message', () => {
  const report = loadReport();
  const url = new URL(
    report.issueUrl({
      channel: 'BBC America',
      group: 'Entertainment',
      url: 'http://example.test/live/index.m3u8?token=abc',
      serverIndex: 1,
      serverCount: 3,
      error: 'HTTP 403 from the media segment',
      appVersion: 'Android 1.1.24',
      platform: 'Android 14',
    }),
  );
  assert.equal(url.origin, 'https://github.com');
  assert.equal(url.pathname, '/cgyegcvcecvoc/PremiumTV/issues/new');
  assert.match(url.searchParams.get('title'), /BBC America/);
  assert.match(url.searchParams.get('title'), /server 2 of 3/);
  const body = url.searchParams.get('body');
  assert.match(body, /\*\*Channel:\*\* BBC America/);
  assert.match(body, /\*\*Category:\*\* Entertainment/);
  assert.match(body, /example\.test\/live/);
  assert.match(body, /HTTP 403 from the media segment/);
  assert.match(body, /Android 1\.1\.24/);
  assert.match(body, /### Channel report\n\n\*\*Channel:\*\*/);
  assert.match(body, /\n\n\*\*What the player reported:\*\*/);
});

test('a report without optional context stays useful and bounded', () => {
  const report = loadReport();
  const url = new URL(report.issueUrl({ name: 'A very long channel name ' + 'x'.repeat(200) }));
  assert.match(url.searchParams.get('title'), /Unknown channel|very long channel/);
  assert.ok(url.searchParams.get('body').length < 4300);
  assert.equal(report.serverPosition(undefined, undefined), 'unknown');
  assert.equal(report.serverPosition(0, 1), '1 of 1');
});

test('a report is posted to the report service, not to GitHub', async () => {
  const report = loadReport();
  const calls = [];
  const result = await report.submit(
    {
      channel: 'Big Ten Network',
      group: 'Sports',
      url: 'http://example.test/USA_BTN/index.m3u8?token=abc',
      serverIndex: 0,
      serverCount: 2,
      error: 'Stopped after ten minutes',
      appVersion: 'PremiumTV macOS 1.1.28',
      platform: 'macOS 15',
    },
    {
      fetch: async (url, init) => {
        calls.push({ url, init });
        return new Response(JSON.stringify({ ok: true, status: 'created', issue: 7 }), { status: 200 });
      },
    },
  );
  assert.equal(result.status, 'created');
  assert.equal(calls.length, 1);
  assert.equal(calls[0].url, report.REPORT_ENDPOINT);
  assert.equal(calls[0].init.method, 'POST');
  const body = JSON.parse(calls[0].init.body);
  assert.equal(body.channel, 'Big Ten Network');
  assert.equal(body.serverIndex, 0);
  assert.equal(body.serverCount, 2);
  assert.equal(
    report.statusMessage(result),
    "Reported — we'll close it when the feed plays again",
  );
  assert.equal(report.statusMessage({ status: 'duplicate' }), 'Already reported');
  assert.equal(report.statusMessage({ status: 'resolved' }), 'Already reported');
});

test('a failed report says so instead of opening a browser', async () => {
  const report = loadReport();
  await assert.rejects(
    report.submit(
      { channel: 'WGAL' },
      { fetch: async () => new Response(JSON.stringify({ ok: false, error: 'too many reports' }), { status: 429 }) },
    ),
    /too many reports/,
  );
  assert.match(report.failureMessage({ message: 'too many reports' }), /Too many/);
  assert.match(report.failureMessage(new Error('reporting is not configured')), /not set up/);
});

test('control characters and an oversized URL cannot break the form', () => {
  const report = loadReport();
  const url = new URL(
    report.issueUrl({
      channel: 'News\u0007 Channel',
      url: 'https://example.test/' + 'a'.repeat(5000),
      error: 'bad\u0000news',
    }),
  );
  assert.ok(!url.searchParams.get('body').includes('\u0007'));
  assert.ok(url.searchParams.get('body').length < 4300);
});
