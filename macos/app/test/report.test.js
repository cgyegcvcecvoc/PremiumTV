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

test('a report payload names the channel, the feed and the player message', () => {
  const report = loadReport();
  const body = report.payload({
    channel: 'BBC America',
    group: 'Entertainment',
    url: 'http://example.test/live/index.m3u8?token=abc',
    serverIndex: 1,
    serverCount: 3,
    error: 'HTTP 403 from the media segment',
    appVersion: 'Android 1.1.24',
    platform: 'Android 14',
  });
  assert.equal(body.channel, 'BBC America');
  assert.equal(body.group, 'Entertainment');
  assert.equal(body.url, 'http://example.test/live/index.m3u8?token=abc');
  assert.equal(body.serverIndex, 1);
  assert.equal(body.serverCount, 3);
  assert.equal(body.error, 'HTTP 403 from the media segment');
  assert.equal(body.appVersion, 'Android 1.1.24');
  assert.equal(body.platform, 'Android 14');
  assert.equal(body.faultKind, 'unknown');
  assert.equal(body.playedSeconds, 0);
  assert.equal(body.stallCount, 0);
});

test('a report carries structured playback context', () => {
  const report = loadReport();
  const body = report.payload({
    channel: 'Big Ten Network',
    faultKind: 'STALL',
    playedSeconds: 901.9,
    stallCount: 4,
    recoveryPath: 'direct+retry',
  });
  assert.equal(body.faultKind, 'stall');
  assert.equal(body.playedSeconds, 901);
  assert.equal(body.stallCount, 4);
  assert.equal(body.recoveryPath, 'direct+retry');
});

test('structured playback context is bounded before it leaves the app', () => {
  const report = loadReport();
  const body = report.payload({
    channel: 'C',
    faultKind: 'x'.repeat(40),
    playedSeconds: -12,
    stallCount: 10000,
    recoveryPath: 'r'.repeat(400),
  });
  assert.ok(body.faultKind.length <= 24);
  assert.equal(body.playedSeconds, 0);
  assert.equal(body.stallCount, 9999);
  assert.ok(body.recoveryPath.length <= 160);
});

test('a report payload bounds fields and strips control characters', () => {
  const report = loadReport();
  const body = report.payload({
    channel: 'News\u0007 Channel',
    group: 'x'.repeat(200),
    url: 'https://example.test/' + 'a'.repeat(5000),
    error: 'bad\u0000news',
  });
  assert.ok(body.channel.length <= 120);
  assert.ok(body.group.length <= 80);
  assert.ok(body.url.length <= 1200);
  assert.ok(body.error.length <= 1000);
  assert.doesNotMatch(JSON.stringify(body), /[\u0000\u0007]/);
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
  assert.equal(report.statusMessage(result), 'Report sent — thank you.');
  assert.equal(report.statusMessage({ status: 'duplicate' }), 'Already reported; your sighting was added.');
  assert.equal(report.statusMessage({ status: 'resolved' }), 'This one is already fixed.');
});

test('a report without a channel is rejected before a request is made', async () => {
  const report = loadReport();
  let called = false;
  await assert.rejects(
    report.submit(
      { channel: '   ' },
      { fetch: async () => { called = true; return new Response('{}'); } },
    ),
    /channel name is required/,
  );
  assert.equal(called, false);
});

test('a failed report says so instead of pretending it sent', async () => {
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
