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
