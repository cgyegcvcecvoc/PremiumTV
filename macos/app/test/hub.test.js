'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { JSDOM } = require('jsdom');
const hub = path.resolve(__dirname, '../../../hub/static');

test('Netlify cards recommend stable independently of input order and ignore the retired preview', async (t) => {
  const dom = new JSDOM(fs.readFileSync(path.join(hub, 'index.html'), 'utf8'), {
    runScripts: 'outside-only', url: 'https://premiumtv.example/',
  });
  t.after(() => dom.window.close());
  const android = (version, channel) => ({ version, channel, name: `PremiumTV-${version}-debug.apk`,
    size: 100, desc: channel, dl: `https://github.com/example/releases/v${version}/app.apk`,
    checksums: `https://github.com/example/releases/v${version}/SHA256SUMS-android.txt` });
  const mac = (version, channel) => ({ version, channel, desc: channel, assets: Array.from({ length: 5 }, (_, i) => ({
    url: `https://github.com/example/releases/v${version}/mac-${i}.dmg`, name: `mac-${i}`,
  })) });
  dom.window.fetch = async () => ({ ok: true, json: async () => ({
    stats: {}, android: [android('1.1.1', 'Preview'), android('1.1.11', 'Stable'), android('1.0.2', 'Archive')],
    macos: [mac('1.1.1', 'Preview'), mac('1.1.11', 'Stable')], featured: [], bundles: [],
    categories: {}, countries: [], epg: [],
  }) });
  dom.window.eval(fs.readFileSync(path.join(hub, 'assets/app.js'), 'utf8'));
  await new Promise((resolve) => setImmediate(resolve));
  const doc = dom.window.document;
  const cards = [...doc.querySelectorAll('#app-grid .app-card')];
  assert.equal(cards.length, 2, 'one stable Android card and one stable macOS card');
  assert.match(cards[0].textContent, /1\.1\.11/);
  assert.match(cards[0].querySelector('a.dl').href, /v1\.1\.11/);
  assert.match(cards[1].textContent, /1\.1\.11/);
  assert.doesNotMatch(doc.body.textContent, /Encore Preview/);
  // The retired preview was exactly 1.1.1; 1.1.1x stable releases (1.1.11,
  // 1.1.12, …) are ordinary published builds and may appear in the page copy.
  assert.doesNotMatch(doc.body.textContent, /1\.1\.1(?!\d)/);
  assert.equal(doc.querySelectorAll('#apk-table a[href$="SHA256SUMS-android.txt"]').length, 2,
    'the retired preview row is filtered from the table too');
  assert.equal(doc.querySelectorAll('#apk-table tbody tr').length, 2);
  assert.doesNotMatch(doc.getElementById('hero-meta').textContent, /Could not load/);
});

// B6: the hub reads playlists/status.json for scraper health. The status
// request is independent of the library render — it may answer late, 404
// (static exports have no /get route) or fail outright, and the page must
// still render with downloads intact ("never blocks playback").
const bootHub = async (fetchImpl) => {
  const dom = new JSDOM(fs.readFileSync(path.join(hub, 'index.html'), 'utf8'), {
    runScripts: 'outside-only', url: 'https://premiumtv.example/',
  });
  const android = (version, channel) => ({ version, channel, name: `PremiumTV-${version}-debug.apk`,
    size: 100, desc: channel, dl: `https://github.com/example/releases/v${version}/app.apk`,
    checksums: `https://github.com/example/releases/v${version}/SHA256SUMS-android.txt` });
  const mac = (version, channel) => ({ version, channel, desc: channel, assets: Array.from({ length: 5 }, (_, i) => ({
    url: `https://github.com/example/releases/v${version}/mac-${i}.dmg`, name: `mac-${i}`,
  })) });
  const library = {
    stats: { working: 19320, countries: 175, unique: 28629, categories: 65,
      updated_local: 'Dec 10, 8:17 PM', run_label: '8:17 PM recheck' },
    generated_utc: '2026-12-10T20:51:11+00:00',
    android: [android('1.1.11', 'Stable')], macos: [mac('1.1.11', 'Stable')],
    featured: [], bundles: [], categories: {}, countries: [], epg: [],
  };
  dom.window.fetch = fetchImpl(library);
  dom.window.eval(fs.readFileSync(path.join(hub, 'assets/app.js'), 'utf8'));
  // Two flushes: data.json's chain and the independent status chain.
  await new Promise((resolve) => setImmediate(resolve));
  await new Promise((resolve) => setImmediate(resolve));
  return { dom, doc: dom.window.document, library };
};

const STATUS_FIXTURE = {
  schema_version: 1,
  generated_utc: '2026-12-10T20:51:11+00:00',
  run: { id: '20261210T152550Z-3730', label: '8:17 PM recheck',
    status: 'warning', finished_utc: '2026-12-10T15:35:40Z' },
  channels: { published: 20221, working: 19320, unique: 28629, backups: 4160 },
  sources: { total: 33, counts: { from_cache: 1, not_configured: 3, ok: 29 }, detail: {} },
  verify: { checked_utc: '2026-02-19T19:46:13Z', playlists: 3102, with_issues: 32, pass_rate: 0.99 },
};

test('scraper status from playlists/status.json renders its run health', async (t) => {
  const { dom, doc } = await bootHub((library) => async (url) => {
    if (String(url).includes('status.json')) {
      return { ok: true, json: async () => STATUS_FIXTURE };
    }
    return { ok: true, json: async () => library };
  });
  t.after(() => dom.window.close());
  const el = doc.getElementById('scraper-status');
  assert.equal(el.hidden, false, 'the strip appears once the snapshot answers');
  assert.match(el.className, /tone-warn/);
  assert.match(el.textContent, /Scraper run warning — 8:17 PM recheck/);
  assert.match(el.textContent, /20,221 published/);
  assert.match(el.textContent, /19,320 working/);
  assert.match(el.textContent, /verify 99%/);
  assert.match(el.textContent, /29\/33 sources ok/);
  // The library render was never coupled to the status request.
  assert.equal(doc.querySelectorAll('#app-grid .app-card').length, 2);
  assert.match(doc.getElementById('hero-meta').textContent, /Library last re-checked/);
});

test('a missing or failing status.json never blocks the hub page', async (t) => {
  const scenarios = [
    ['404 (static export has no /get route)', async () => ({ ok: false, status: 404 })],
    ['network failure', async () => { throw new Error('connection refused'); }],
  ];
  for (const [label, statusReply] of scenarios) {
    const { dom, doc } = await bootHub((library) => async (url) => {
      if (String(url).includes('status.json')) return statusReply();
      return { ok: true, json: async () => library };
    });
    t.after(() => dom.window.close());
    assert.equal(doc.getElementById('scraper-status').hidden, true, label);
    assert.equal(doc.querySelectorAll('#app-grid .app-card').length, 2, label);
    assert.match(doc.getElementById('hero-meta').textContent, /Library last re-checked/, label);
    assert.doesNotMatch(doc.body.textContent, /Could not load/, label);
    // Downloads are on the page regardless of scraper health.
    assert.ok(doc.querySelector('#app-grid a.dl'), label);
  }
});
