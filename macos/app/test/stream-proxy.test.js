'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');

const { rewritePlaylist, headersFor, originHeader, absoluteUrl, LISTEN_HOST } = require('../src/main/stream-proxy');

test('the proxy binds to loopback only', () => {
  assert.equal(LISTEN_HOST, '127.0.0.1');
});

test('headersFor carries the published referrer, origin and user-agent', () => {
  const headers = headersFor({
    ua: 'MyAgent/2',
    referrer: 'https://ref.example/',
    origin: 'https://origin.example',
  });
  assert.equal(headers['User-Agent'], 'MyAgent/2');
  assert.equal(headers.Referer, 'https://ref.example/');
  assert.equal(headers.Origin, 'https://origin.example');

  const bare = headersFor({});
  assert.ok(bare['User-Agent'], 'a default UA is always sent');
  assert.equal(bare.Referer, undefined);
});

test('rewritePlaylist routes every URI back through the proxy and whitelists it', () => {
  const session = { allowed: new Set(['https://host/master.m3u8']) };
  const playlist = [
    '#EXTM3U',
    '#EXT-X-KEY:METHOD=AES-128,URI="key.bin",IV=0x00',
    '#EXTINF:6,',
    'seg0.ts',
    'https://cdn.other/seg1.ts',
  ].join('\n');

  const out = rewritePlaylist(playlist, 'https://host/master.m3u8', session, 'http://127.0.0.1:9/p/abc');

  // Relative and absolute media URIs now point at the proxy.
  assert.match(out, /http:\/\/127\.0\.0\.1:9\/p\/abc\?u=/);
  assert.ok(!/^\s*seg0\.ts$/m.test(out), 'the bare relative segment must be rewritten');

  // The key URI attribute is rewritten too.
  assert.match(out, /URI="http:\/\/127\.0\.0\.1:9\/p\/abc\?u=/);

  // Everything named became allowed for the session.
  assert.ok(session.allowed.has(absoluteUrl('seg0.ts', 'https://host/master.m3u8')));
  assert.ok(session.allowed.has('https://cdn.other/seg1.ts'));
  assert.ok(session.allowed.has(absoluteUrl('key.bin', 'https://host/master.m3u8')));

  // Comment lines are preserved untouched.
  assert.match(out, /#EXTM3U/);
});

test('absoluteUrl resolves relative and absolute URIs', () => {
  assert.equal(absoluteUrl('a/b.ts', 'https://h/x/master.m3u8'), 'https://h/x/a/b.ts');
  assert.equal(absoluteUrl('https://o/z.ts', 'https://h/x/master.m3u8'), 'https://o/z.ts');
});

test('HTTP proxy resolves HLS segments and keys against the final redirected URL', async (t) => {
  const { StreamProxy } = require('../src/main/stream-proxy');
  const path = require('node:path');
  const requests = [];
  const proxy = new StreamProxy({
    rendererDir: path.join(__dirname, '..', 'src', 'renderer'),
    logoCacheDir: '/unused',
    fetchImpl: async (url, init) => {
      requests.push({ url, headers: init.headers });
      const response = new Response('#EXTM3U\n#EXT-X-KEY:METHOD=AES-128,URI="key.bin"\n#EXTINF:6,\nseg.ts\n', {
        headers: { 'content-type': 'application/vnd.apple.mpegurl' },
      });
      Object.defineProperty(response, 'url', { value: 'https://cdn.example/new/live.m3u8' });
      return response;
    },
  });
  await proxy.start();
  t.after(() => proxy.stop());
  const url = proxy.registerChannel({ url: 'https://origin.example/live.m3u8', ua: 'TestUA', referrer: 'https://ref.example' });
  const result = await fetch(url);
  assert.equal(result.status, 200);
  const playlist = await result.text();
  assert.ok(playlist.includes(encodeURIComponent('https://cdn.example/new/seg.ts')));
  assert.ok(playlist.includes(encodeURIComponent('https://cdn.example/new/key.bin')));
  assert.equal(requests[0].headers.Referer, 'https://ref.example');
  assert.equal(requests[0].headers['User-Agent'], 'TestUA');
  assert.equal((await fetch(`${url}?u=${encodeURIComponent('https://not-allowed.example/seg.ts')}`)).status, 403);
  assert.equal((await fetch(`${proxy.origin}/app.js`)).status, 200);

  const sessionId = new URL(url).pathname.split('/').filter(Boolean).at(-1);
  assert.equal(proxy.sessions.size, 1);
  assert.equal(proxy.releaseSession(sessionId), true);
  assert.equal(proxy.sessions.size, 0, 'closing playback releases its whitelist and session');
  assert.equal((await fetch(url)).status, 410);

  const legacyUrl = proxy.registerChannel({ url: 'https://origin.example/legacy.m3u8' });
  assert.equal(proxy.releaseSession(legacyUrl), true, 'older renderers may pass the full URL');
  assert.equal(proxy.sessions.size, 0);
});

test('orphaned playback sessions expire and the whitelist cache stays bounded', () => {
  const { StreamProxy } = require('../src/main/stream-proxy');
  const path = require('node:path');
  let now = 1000;
  const proxy = new StreamProxy({
    rendererDir: path.join(__dirname, '..', 'src', 'renderer'),
    logoCacheDir: '/unused',
    maxSessions: 2,
    sessionTtlMs: 100,
    now: () => now,
  });

  const first = proxy.registerChannel({ id: 'one', url: 'https://example.test/one.m3u8' });
  now += 10;
  const second = proxy.registerChannel({ id: 'two', url: 'https://example.test/two.m3u8' });
  now += 10;
  const third = proxy.registerChannel({ id: 'three', url: 'https://example.test/three.m3u8' });
  assert.equal(proxy.sessions.size, 2, 'a renderer that forgets to release cannot grow the map');
  assert.equal(proxy.sessions.has(new URL(first).pathname.split('/').at(-1)), false,
    'the least recently used orphan is evicted first');
  assert.equal(proxy.sessions.has(new URL(second).pathname.split('/').at(-1)), true);
  assert.equal(proxy.sessions.has(new URL(third).pathname.split('/').at(-1)), true);

  now += 101;
  proxy.pruneSessions();
  assert.equal(proxy.sessions.size, 0, 'idle sessions expire even below the size limit');
});

test('1.1.3: extensionless audio renditions and AAC segments are rewritten and typed', async (t) => {
  const { StreamProxy, inferMediaContentType } = require('../src/main/stream-proxy');
  const path = require('node:path');

  assert.equal(inferMediaContentType('https://cdn.example/audio/chunk0.aac?token=1'), 'audio/aac');
  assert.equal(inferMediaContentType('https://cdn.example/audio/init.m4a'), 'audio/mp4');
  assert.equal(inferMediaContentType('https://cdn.example/audio/seg1.m4s'), 'video/iso.segment');
  assert.equal(inferMediaContentType('https://cdn.example/vod/film.mp4'), 'video/mp4');
  assert.equal(inferMediaContentType('https://cdn.example/live/seg0.ts'), 'video/mp2t');

  const proxy = new StreamProxy({
    rendererDir: path.join(__dirname, '..', 'src', 'renderer'),
    logoCacheDir: '/unused',
    fetchImpl: async (url) => {
      if (url === 'https://jmp2.example/plu-channel') {
        const master = [
          '#EXTM3U',
          '#EXT-X-MEDIA:TYPE=AUDIO,GROUP-ID="aud",NAME="English",DEFAULT=YES,URI="audio/eng/rendition"',
          '#EXT-X-STREAM-INF:BANDWIDTH=2000000,AUDIO="aud"',
          'video/main.m3u8',
        ].join('\n');
        const response = new Response(master, { headers: { 'content-type': 'text/plain' } });
        Object.defineProperty(response, 'url', { value: 'https://cdn.example/live/master' });
        return response;
      }
      if (url === 'https://cdn.example/live/audio/eng/rendition') {
        const audioPlaylist = '#EXTM3U\n#EXTINF:4,\nseg0.aac\n';
        return new Response(audioPlaylist, { headers: { 'content-type': 'application/octet-stream' } });
      }
      if (url === 'https://cdn.example/live/audio/eng/seg0.aac') {
        return new Response(Uint8Array.from([0xff, 0xf1, 0x50, 0x80]), { headers: {} });
      }
      return new Response('not found', { status: 404 });
    },
  });
  await proxy.start();
  t.after(() => proxy.stop());

  const sessionUrl = proxy.registerChannel({ url: 'https://jmp2.example/plu-channel' });
  const masterRes = await fetch(sessionUrl);
  assert.equal(masterRes.status, 200);
  assert.match(masterRes.headers.get('content-type'), /mpegurl/);
  const masterBody = await masterRes.text();
  const audioUriMatch = masterBody.match(/URI="([^"]+)"/);
  assert.ok(audioUriMatch, 'the #EXT-X-MEDIA audio URI is rewritten through the proxy');

  const audioRes = await fetch(audioUriMatch[1]);
  assert.equal(audioRes.status, 200);
  assert.match(audioRes.headers.get('content-type'), /mpegurl/);
  const audioBody = await audioRes.text();
  const segLine = audioBody.split('\n').find((line) => line.startsWith('http://127.0.0.1'));
  assert.ok(segLine, 'the AAC audio segment is whitelisted and rewritten through the proxy');

  const segRes = await fetch(segLine);
  assert.equal(segRes.status, 200);
  assert.equal(segRes.headers.get('content-type'), 'audio/aac');
});

test('an Origin header is reduced to the scheme, host and port a CDN expects', () => {
  // Playlists publish the embed page, not the tuple. Forwarding the page URL
  // makes some CDNs answer 403 for a request a browser makes successfully.
  assert.equal(originHeader('https://embed.example/watch/123?ad=1'), 'https://embed.example');
  assert.equal(originHeader('http://embed.example:8080/a/b'), 'http://embed.example:8080');
  assert.equal(originHeader('  https://embed.example  '), 'https://embed.example');
  assert.equal(originHeader(''), '');
  assert.equal(originHeader(undefined), '');
  assert.equal(originHeader('file:///etc/passwd'), '', 'only http(s) orig pages become an Origin header');
  assert.equal(originHeader('not a url'), '');

  const headers = headersFor({ origin: 'https://embed.example/watch/9' });
  assert.equal(headers.Origin, 'https://embed.example');
});

test('an upstream media failure does not crash the proxy', async (t) => {
  const { StreamProxy } = require('../src/main/stream-proxy');
  let source;
  const proxy = new StreamProxy({
    rendererDir: require('node:path').join(__dirname, '..', 'src', 'renderer'),
    logoCacheDir: '/unused',
    fetchImpl: async () => new Response(new ReadableStream({ start(controller) {
      source = controller;
      controller.enqueue(new Uint8Array([1]));
    } }), { headers: { 'content-type': 'video/mp2t' } }),
  });
  await proxy.start();
  t.after(() => proxy.stop());
  const url = proxy.registerChannel({ url: 'https://cdn.example/live.ts' });
  const response = await fetch(url);
  const reader = response.body.getReader();
  await reader.read();
  source.error(new Error('upstream interrupted'));
  await assert.rejects(reader.read());
  assert.equal((await fetch(`${proxy.origin}/app.js`)).status, 200);
});

test('a request under a foreign Host name is refused (DNS rebinding)', async (t) => {
  const { StreamProxy } = require('../src/main/stream-proxy');
  const proxy = new StreamProxy({
    rendererDir: require('node:path').join(__dirname, '..', 'src', 'renderer'),
    logoCacheDir: '/unused',
  });
  await proxy.start();
  t.after(() => proxy.stop());
  const http = require('node:http');
  const status = (host) => new Promise((resolve, reject) => {
    const req = http.get({ host: '127.0.0.1', port: proxy.port, path: '/healthz', headers: { Host: host } }, (res) => {
      res.resume();
      resolve(res.statusCode);
    });
    req.on('error', reject);
  });
  assert.equal(await status(`127.0.0.1:${proxy.port}`), 200);
  assert.equal(await status(`evil.example:${proxy.port}`), 421);
  assert.equal(await status(`localhost:${proxy.port}`), 421);
});

// ---------------------------------------------------------------------------
// Channel logo proxy: binary fidelity, cached MIME and bounded error handling
// ---------------------------------------------------------------------------

function logoHarness(t, fetchImpl) {
  const fs = require('node:fs');
  const os = require('node:os');
  const path = require('node:path');
  const crypto = require('node:crypto');
  const { StreamProxy } = require('../src/main/stream-proxy');
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'premiumtv-logos-'));
  const proxy = new StreamProxy({
    rendererDir: path.join(__dirname, '..', 'src', 'renderer'),
    logoCacheDir: path.join(dir, 'cache'),
    fetchImpl,
  });
  t.after(async () => {
    await proxy.stop();
    fs.rmSync(dir, { recursive: true, force: true });
  });
  return {
    proxy,
    cacheDir: path.join(dir, 'cache'),
    async start() { await proxy.start(); },
    url(target) { return `${proxy.origin}/logo/?u=${encodeURIComponent(target)}`; },
    cacheKey(target) { return crypto.createHash('sha1').update(target).digest('hex'); },
  };
}

// Minimal real-format headers with bytes that are invalid standalone UTF-8.
const PNG_BYTES = Buffer.from([
  0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
  0x00, 0x00, 0x00, 0x0d, 0x49, 0x48, 0x44, 0x52,
  0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00, 0x01, 0x08, 0x06, 0x00, 0x00, 0x00,
  0xff, 0xfe, 0x80, 0x81, 0xc3, 0x27, 0x00, 0x00,
]);
const JPEG_BYTES = Buffer.from([
  0xff, 0xd8, 0xff, 0xe0, 0x00, 0x10, 0x4a, 0x46, 0x49, 0x46, 0x00, 0x01,
  0x01, 0x00, 0x00, 0x01, 0x00, 0x01, 0x00, 0x00, 0x80, 0xbf, 0xff, 0xd9,
]);

test('logo proxy preserves PNG and JPEG bytes exactly on both fetch and cache hit', async (t) => {
  let calls = 0;
  const h = logoHarness(t, async (url) => {
    calls += 1;
    if (url.endsWith('.jpg')) {
      return new Response(JPEG_BYTES, {
        status: 200,
        // Many logo CDNs send image/png or octet-stream regardless of format.
        headers: { 'content-type': 'image/png', 'content-length': String(JPEG_BYTES.length) },
      });
    }
    return new Response(PNG_BYTES, {
      status: 200,
      headers: { 'content-type': 'application/octet-stream' },
    });
  });
  await h.start();

  for (const [target, expectedBytes, expectedMime] of [
    ['https://logos.test/channel.png', PNG_BYTES, 'image/png'],
    ['https://logos.test/channel.jpg', JPEG_BYTES, 'image/jpeg'],
  ]) {
    const fresh = await fetch(h.url(target));
    assert.equal(fresh.status, 200);
    assert.equal(fresh.headers.get('content-type'), expectedMime);
    assert.equal(fresh.headers.get('x-content-type-options'), 'nosniff');
    assert.deepEqual(Buffer.from(await fresh.arrayBuffer()), expectedBytes,
      'binary image bytes must not pass through a UTF-8 string');

    const cached = await fetch(h.url(target));
    assert.equal(cached.status, 200);
    assert.equal(cached.headers.get('content-type'), expectedMime,
      'extensionless cache files must remember their real image type');
    assert.deepEqual(Buffer.from(await cached.arrayBuffer()), expectedBytes);
  }
  assert.equal(calls, 2, 'the second read for each logo must come from disk');
});

test('SVG logos keep image/svg+xml on cache hit while HTML error pages are rejected', async (t) => {
  const h = logoHarness(t, async (url) => {
    if (url.includes('hotlink-block')) {
      return new Response('<!DOCTYPE html><html><body>Sign in to view</body></html>', {
        status: 200,
        headers: { 'content-type': 'image/png' },
      });
    }
    return new Response('<?xml version="1.0"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8"><rect width="8" height="8"/></svg>', {
      status: 200,
      headers: { 'content-type': 'image/svg+xml; charset=utf-8' },
    });
  });
  await h.start();

  const svgUrl = h.url('https://logos.test/mark');
  const first = await fetch(svgUrl);
  assert.equal(first.status, 200);
  assert.equal(first.headers.get('content-type'), 'image/svg+xml');
  const second = await fetch(svgUrl);
  assert.equal(second.status, 200);
  assert.equal(second.headers.get('content-type'), 'image/svg+xml');
  assert.match(await second.text(), /<svg /);

  const html = await fetch(h.url('https://logos.test/hotlink-block'));
  assert.equal(html.status, 502);
  assert.equal(await html.text(), 'logo was not an image');
});

test('a legacy UTF-8-corrupted cache entry is refetched and healed', async (t) => {
  const fs = require('node:fs');
  const path = require('node:path');
  let calls = 0;
  const h = logoHarness(t, async () => {
    calls += 1;
    return new Response(PNG_BYTES, { status: 200, headers: { 'content-type': 'image/png' } });
  });
  await h.start();
  const target = 'https://logos.test/legacy.png';
  const key = h.cacheKey(target);
  fs.mkdirSync(h.cacheDir, { recursive: true });
  // Reproduce the old Buffer.from(readLimited(...)) corruption on disk.
  fs.writeFileSync(path.join(h.cacheDir, key), Buffer.from(PNG_BYTES.toString('utf8')));

  const healed = await fetch(h.url(target));
  assert.equal(healed.status, 200);
  assert.equal(healed.headers.get('content-type'), 'image/png');
  assert.deepEqual(Buffer.from(await healed.arrayBuffer()), PNG_BYTES);
  assert.equal(calls, 1);
  const again = await fetch(h.url(target));
  assert.deepEqual(Buffer.from(await again.arrayBuffer()), PNG_BYTES);
  assert.equal(calls, 1);
});

test('oversized, empty and unreachable logos fail cleanly without caching', async (t) => {
  const { MAX_LOGO_BYTES } = require('../src/main/stream-proxy');
  const fs = require('node:fs');
  const h = logoHarness(t, async (url) => {
    if (url.includes('declared-large')) {
      return new Response(JPEG_BYTES, {
        status: 200,
        headers: { 'content-type': 'image/jpeg', 'content-length': String(MAX_LOGO_BYTES + 1) },
      });
    }
    if (url.includes('streamed-large')) {
      const body = Buffer.concat([JPEG_BYTES, Buffer.alloc(MAX_LOGO_BYTES + 1, 0x80)]);
      return new Response(body, { status: 200, headers: { 'content-type': 'image/jpeg' } });
    }
    if (url.includes('empty')) {
      return new Response(new Uint8Array(0), { status: 200, headers: { 'content-type': 'image/png' } });
    }
    throw new Error('connection reset');
  });
  await h.start();

  for (const [name, status] of [
    ['declared-large', 413],
    ['streamed-large', 413],
    ['empty', 502],
    ['unreachable', 502],
  ]) {
    const res = await fetch(h.url(`https://logos.test/${name}`));
    assert.equal(res.status, status, name);
  }
  assert.equal(fs.existsSync(h.cacheDir) && fs.readdirSync(h.cacheDir).length > 0, false,
    'failed logo reads must never be cached');
});
