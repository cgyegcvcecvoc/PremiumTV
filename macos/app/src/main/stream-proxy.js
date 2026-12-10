'use strict';

/**
 * The loopback server the app is served from, and the stream proxy behind it.
 *
 * Two jobs:
 *
 * 1. Serve the renderer. Loading the window from http://127.0.0.1 keeps the UI
 *    and the video element on one origin, so no request is mixed content and no
 *    request needs CORS.
 *
 * 2. Proxy playback. Public IPTV feeds routinely refuse a connection that is
 *    missing the referrer, origin or user-agent their playlist publishes, and
 *    a browser cannot set those headers from a <video> element. The main
 *    process fetches the stream with them instead - the same thing the Android
 *    app's ExoPlayer data source does - and HLS playlists are rewritten so
 *    every segment and key comes back through here with the same headers.
 *
 * It binds to 127.0.0.1 only, and it will only fetch a URL that is either the
 * channel's own stream URL or one that appeared inside a playlist it was
 * already serving. The renderer cannot use it as a general-purpose proxy.
 */

const crypto = require('node:crypto');
const http = require('node:http');
const fs = require('node:fs');
const fsp = require('node:fs/promises');
const path = require('node:path');
const { Readable } = require('node:stream');
const { pipeline } = require('node:stream/promises');

const { USER_AGENT } = require('./repository');

const LISTEN_HOST = '127.0.0.1';
const MAX_PLAYLIST_BYTES = 4 * 1024 * 1024;
const MAX_LOGO_BYTES = 2 * 1024 * 1024;
const PLAYLIST_TIMEOUT_MS = 20000;
const CONNECT_TIMEOUT_MS = 15000;
// A renderer reload cannot reliably await its release-stream IPC during unload.
// Bound and expire those orphaned whitelists so repeated reloads never grow the
// main process for the lifetime of the app. Active HLS sessions touch this on
// every playlist/segment request and therefore remain alive.
const MAX_STREAM_SESSIONS = 32;
const STREAM_SESSION_TTL_MS = 24 * 60 * 60 * 1000;

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.map': 'application/json; charset=utf-8',
  '.png': 'image/png',
  '.svg': 'image/svg+xml',
  '.ico': 'image/x-icon',
  '.woff2': 'font/woff2',
};

class StreamProxy {
  /**
   * @param {object} options
   * @param {string} options.rendererDir directory holding index.html and friends
   * @param {string} options.logoCacheDir writable logo cache
   * @param {Function} [options.fetchImpl] injectable for tests
   * @param {number} [options.maxSessions] maximum retained playback whitelists
   * @param {number} [options.sessionTtlMs] idle playback-session lifetime
   * @param {Function} [options.now] clock injectable for tests
   */
  constructor(options) {
    this.rendererDir = options.rendererDir;
    this.logoCacheDir = options.logoCacheDir;
    this.fetchImpl = options.fetchImpl || ((url, init) => fetch(url, init));
    this.maxSessions = options.maxSessions || MAX_STREAM_SESSIONS;
    this.sessionTtlMs = options.sessionTtlMs || STREAM_SESSION_TTL_MS;
    this.now = options.now || (() => Date.now());
    this.sessions = new Map();
    this.server = null;
    this.port = 0;
  }

  async start() {
    this.server = http.createServer((request, response) => {
      this.handle(request, response).catch((error) => {
        if (!response.headersSent) response.writeHead(502, { 'content-type': 'text/plain' });
        try {
          response.end(`PremiumTV proxy error: ${error.message}`);
        } catch (error2) {
          /* the socket is gone */
        }
      });
    });
    this.server.on('error', () => {});

    await new Promise((resolve, reject) => {
      this.server.once('error', reject);
      this.server.listen(0, LISTEN_HOST, () => {
        this.server.removeListener('error', reject);
        resolve();
      });
    });
    this.port = this.server.address().port;
    return this.origin;
  }

  get origin() {
    return `http://${LISTEN_HOST}:${this.port}`;
  }

  async stop() {
    this.sessions.clear();
    if (this.server) await new Promise((resolve) => this.server.close(resolve));
    this.server = null;
  }

  // -------------------------------------------------------------- sessions

  /** Remove expired sessions and, when necessary, the least recently used. */
  pruneSessions(now = this.now(), reserve = 0) {
    for (const [id, session] of this.sessions) {
      if (now - session.lastAccessAt >= this.sessionTtlMs) this.sessions.delete(id);
    }
    const keep = Math.max(0, this.maxSessions - reserve);
    if (this.sessions.size <= keep) return;
    const oldest = [...this.sessions.values()]
      .sort((a, b) => a.lastAccessAt - b.lastAccessAt)
      .slice(0, this.sessions.size - keep);
    for (const session of oldest) this.sessions.delete(session.id);
  }

  /**
   * Registers a channel for playback and returns the loopback URL to give a
   * <video> element. Every fetch for that session carries the channel's
   * published referrer / origin / user-agent.
   */
  registerChannel(channel) {
    const now = this.now();
    this.pruneSessions(now, 1);
    const id = crypto.randomBytes(12).toString('hex');
    this.sessions.set(id, {
      id,
      channelId: channel.id,
      baseUrl: channel.url,
      headers: headersFor(channel),
      allowed: new Set([channel.url]),
      lastAccessAt: now,
    });
    return `${this.origin}/p/${id}`;
  }

  releaseSession(sessionId) {
    // Accept either the opaque id or the loopback URL returned by older builds.
    // The Mac renderer used to pass the full URL as the id, leaking one session
    // (and its whitelist) on every playback.
    let key = String(sessionId || '');
    if (key.includes('/p/')) {
      try {
        key = new URL(key).pathname.split('/').filter(Boolean).at(-1) || '';
      } catch (error) {
        return false;
      }
    }
    return this.sessions.delete(key);
  }

  // -------------------------------------------------------------- handling

  async handle(request, response) {
    // A DNS-rebinding page can reach 127.0.0.1 under its own hostname, but its
    // requests still carry that hostname in Host. Only the exact loopback
    // authority the renderer was given is served.
    if (request.headers.host !== `${LISTEN_HOST}:${this.port}`) {
      response.writeHead(421, { 'content-type': 'text/plain' });
      return response.end('misdirected request');
    }
    const url = new URL(request.url, this.origin);
    const pathname = decodeURIComponent(url.pathname);

    if (pathname.startsWith('/p/')) return this.handleProxy(request, response, url);
    if (pathname.startsWith('/logo/')) return this.handleLogo(request, response, url);
    if (pathname === '/healthz') {
      response.writeHead(200, { 'content-type': 'application/json' });
      return response.end(JSON.stringify({ ok: true, sessions: this.sessions.size }));
    }
    return this.handleStatic(request, response, pathname);
  }

  async handleStatic(request, response, pathname) {
    const relative = pathname === '/' ? 'index.html' : pathname.replace(/^\/+/, '');
    const target = path.resolve(this.rendererDir, relative);
    // Never serve anything outside the renderer directory.
    if (target !== this.rendererDir && !target.startsWith(this.rendererDir + path.sep)) {
      response.writeHead(403, { 'content-type': 'text/plain' });
      return response.end('forbidden');
    }
    let body;
    try {
      body = await fsp.readFile(target);
    } catch (error) {
      response.writeHead(404, { 'content-type': 'text/plain' });
      return response.end('not found');
    }
    response.writeHead(200, {
      'content-type': MIME_TYPES[path.extname(target)] || 'application/octet-stream',
      'cache-control': 'no-cache',
    });
    return response.end(body);
  }

  async handleProxy(request, response, url) {
    const sessionId = url.pathname.split('/')[2];
    const now = this.now();
    this.pruneSessions(now);
    const session = this.sessions.get(sessionId);
    if (!session) {
      response.writeHead(410, { 'content-type': 'text/plain' });
      return response.end('this playback session has ended');
    }
    session.lastAccessAt = now;

    const requested = url.searchParams.get('u');
    let target = session.baseUrl;
    if (requested) {
      if (!session.allowed.has(requested)) {
        response.writeHead(403, { 'content-type': 'text/plain' });
        return response.end('that URL was not part of this stream');
      }
      target = requested;
    }

    const headers = { ...session.headers };
    if (request.headers.range) headers.Range = request.headers.range;

    const isPlaylistRequest = looksLikePlaylist(target);
    let upstream;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), isPlaylistRequest ? PLAYLIST_TIMEOUT_MS : CONNECT_TIMEOUT_MS);
    try {
      upstream = await this.fetchImpl(target, {
        headers,
        redirect: 'follow',
        signal: controller.signal,
      });
    } catch (error) {
      clearTimeout(timer);
      response.writeHead(502, { 'content-type': 'text/plain' });
      return response.end(`upstream unreachable: ${error.message}`);
    }

    clearTimeout(timer);
    if (!upstream.ok) {
      response.writeHead(upstream.status, { 'content-type': 'text/plain' });
      return response.end(`upstream answered ${upstream.status}`);
    }

    const contentType = upstream.headers.get('content-type') || '';
    const finalUrl = upstream.url || target;
    const isPlaylist = isPlaylistRequest || looksLikePlaylist(finalUrl)
      || /mpegurl|m3u/i.test(contentType);

    if (isPlaylist) {
      const text = await readLimited(upstream, MAX_PLAYLIST_BYTES);
      const rewritten = rewritePlaylist(text, finalUrl, session, `${this.origin}/p/${sessionId}`);
      response.writeHead(200, {
        'content-type': 'application/vnd.apple.mpegurl',
        'cache-control': 'no-cache',
        'content-length': Buffer.byteLength(rewritten),
      });
      return response.end(rewritten);
    }

    // Extensionless redirectors (e.g. jmp2.uk) and #EXT-X-MEDIA:TYPE=AUDIO
    // rendition playlists often omit .m3u8 and serve text/plain or
    // application/octet-stream. Sniff the first chunk for #EXTM3U so audio
    // renditions and their segments are rewritten into session.allowed instead
    // of failing with 403.
    const canSniffPlaylist = request.method !== 'HEAD'
      && upstream.status === 200
      && upstream.body
      && !request.headers.range
      && !/^(video|audio|image|font)\//i.test(contentType);

    if (canSniffPlaylist) {
      const reader = upstream.body.getReader();
      let firstChunk = null;
      try {
        const first = await reader.read();
        if (!first.done) firstChunk = Buffer.from(first.value);
      } catch (error) {
        response.destroy();
        return undefined;
      }

      if (firstChunk && looksLikeExtM3uHead(firstChunk)) {
        const chunks = [firstChunk];
        let total = firstChunk.length;
        try {
          for (;;) {
            const { done, value } = await reader.read();
            if (done) break;
            const buf = Buffer.from(value);
            total += buf.length;
            if (total > MAX_PLAYLIST_BYTES) {
              await reader.cancel().catch(() => {});
              response.writeHead(502, { 'content-type': 'text/plain' });
              return response.end('playlist too large');
            }
            chunks.push(buf);
          }
        } catch (error) {
          response.destroy();
          return undefined;
        }
        const text = Buffer.concat(chunks).toString('utf8');
        const rewritten = rewritePlaylist(text, finalUrl, session, `${this.origin}/p/${sessionId}`);
        response.writeHead(200, {
          'content-type': 'application/vnd.apple.mpegurl',
          'cache-control': 'no-cache',
          'content-length': Buffer.byteLength(rewritten),
        });
        return response.end(rewritten);
      }

      const responseHeaders = {};
      const passthrough = ['content-type', 'content-length', 'content-range', 'accept-ranges', 'last-modified', 'etag'];
      for (const name of passthrough) {
        const value = upstream.headers.get(name);
        if (value) responseHeaders[name] = value;
      }
      if (!responseHeaders['content-type']) {
        responseHeaders['content-type'] = inferMediaContentType(finalUrl);
      }
      responseHeaders['cache-control'] = 'no-cache';
      response.writeHead(upstream.status, responseHeaders);
      response.on('close', () => {
        reader.cancel().catch(() => {});
      });
      if (firstChunk && !response.destroyed) response.write(firstChunk);
      try {
        for (;;) {
          const { done, value } = await reader.read();
          if (done) break;
          if (!response.write(Buffer.from(value))) {
            await new Promise((resolve) => response.once('drain', resolve));
          }
        }
        response.end();
      } catch (error) {
        response.destroy();
      }
      return undefined;
    }

    const responseHeaders = {};
    const passthrough = ['content-type', 'content-length', 'content-range', 'accept-ranges', 'last-modified', 'etag'];
    for (const name of passthrough) {
      const value = upstream.headers.get(name);
      if (value) responseHeaders[name] = value;
    }
    if (!responseHeaders['content-type']) {
      responseHeaders['content-type'] = inferMediaContentType(finalUrl);
    }
    responseHeaders['cache-control'] = 'no-cache';
    response.writeHead(upstream.status, responseHeaders);

    if (request.method === 'HEAD') return response.end();
    try {
      await pipeline(Readable.fromWeb(upstream.body), response);
    } catch (error) {
      response.destroy();
    }
    return undefined;
  }

  /** Channel logos, proxied and cached on disk (they are http:// and hotlink-shy). */
  async handleLogo(request, response, url) {
    const target = url.searchParams.get('u');
    if (!target || !/^https?:\/\//i.test(target)) {
      response.writeHead(400, { 'content-type': 'text/plain' });
      return response.end('bad logo url');
    }
    const key = crypto.createHash('sha1').update(target).digest('hex');
    const cached = path.join(this.logoCacheDir, key);
    const cachedMimeFile = `${cached}.mime`;

    try {
      const body = await fsp.readFile(cached);
      if (!body.length) throw new Error('empty cache entry');
      const stored = await readCachedLogoMime(cachedMimeFile);
      const sniffed = sniffImageMime(body);
      // Entries written before MIME sidecars existed had no recorded type;
      // keep those whose bytes still identify an image, and refetch entries
      // whose magic bytes were destroyed by the old UTF-8 round-trip.
      if (!stored && !sniffed) throw new Error('unrecognised legacy cache entry');
      const contentType = sniffed || stored;
      response.writeHead(200, {
        'content-type': contentType,
        'x-content-type-options': 'nosniff',
        'cache-control': 'public, max-age=86400',
      });
      return response.end(body);
    } catch (error) {
      /* not cached yet (or an unreadable legacy entry to replace) */
    }

    let upstream;
    try {
      upstream = await this.fetchImpl(target, {
        headers: { 'User-Agent': USER_AGENT, Accept: 'image/*,*/*' },
        redirect: 'follow',
        signal: AbortSignal.timeout(PLAYLIST_TIMEOUT_MS),
      });
    } catch (error) {
      response.writeHead(502, { 'content-type': 'text/plain' });
      return response.end('logo unreachable');
    }
    if (!upstream.ok) {
      try { await upstream.body?.cancel(); } catch (error) { /* already closed */ }
      response.writeHead(upstream.status, { 'content-type': 'text/plain' });
      return response.end('logo unavailable');
    }
    const declaredLength = Number(upstream.headers.get('content-length'));
    if (Number.isFinite(declaredLength) && declaredLength > MAX_LOGO_BYTES) {
      try { await upstream.body?.cancel(); } catch (error) { /* already closed */ }
      response.writeHead(413, { 'content-type': 'text/plain' });
      return response.end('logo too large');
    }

    let body;
    try {
      // Binary-safe: PNG/JPEG/WebP bytes are not UTF-8 text, and decoding them
      // to a string replaces invalid sequences with U+FFFD before caching.
      body = await readLimitedBuffer(upstream, MAX_LOGO_BYTES);
    } catch (error) {
      const tooLarge = error && error.code === 'RESPONSE_TOO_LARGE';
      response.writeHead(tooLarge ? 413 : 502, { 'content-type': 'text/plain' });
      return response.end(tooLarge ? 'logo too large' : 'logo read failed');
    }
    if (!body.length) {
      response.writeHead(502, { 'content-type': 'text/plain' });
      return response.end('empty logo');
    }
    const contentType = resolveLogoMime(body, upstream.headers.get('content-type'));
    if (!contentType) {
      response.writeHead(502, { 'content-type': 'text/plain' });
      return response.end('logo was not an image');
    }
    try {
      await fsp.mkdir(this.logoCacheDir, { recursive: true });
      await fsp.writeFile(cached, body);
      await fsp.writeFile(cachedMimeFile, `${contentType}\n`, 'utf8');
    } catch (error) {
      /* caching is best-effort */
    }
    response.writeHead(200, {
      'content-type': contentType,
      'x-content-type-options': 'nosniff',
      'cache-control': 'public, max-age=86400',
    });
    return response.end(body);
  }
}

const IMAGE_MIME_RE = /^image\/(?:png|jpe?g|gif|webp|avif|bmp|svg\+xml|x-icon|vnd\.microsoft\.icon)$/i;

function safeImageMime(raw) {
  const value = String(raw || '').split(';', 1)[0].trim().toLowerCase();
  if (value === 'image/jpg') return 'image/jpeg';
  if (value === 'image/vnd.microsoft.icon') return 'image/x-icon';
  return IMAGE_MIME_RE.test(value) ? value : '';
}

/** Magic-byte sniffing first: hosts often label JPEGs image/png or octet-stream. */
function sniffImageMime(body) {
  if (!Buffer.isBuffer(body) || body.length < 4) return '';
  if (body.length >= 8 && body.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]))) {
    return 'image/png';
  }
  if (body[0] === 0xff && body[1] === 0xd8 && body[2] === 0xff) return 'image/jpeg';
  const head = body.subarray(0, 12).toString('latin1');
  if (head.startsWith('GIF87a') || head.startsWith('GIF89a')) return 'image/gif';
  if (head.startsWith('RIFF') && head.slice(8, 12) === 'WEBP') return 'image/webp';
  if (body.length >= 12 && head.slice(4, 8) === 'ftyp' && /^(avif|avis)/.test(head.slice(8, 12))) return 'image/avif';
  if (head.startsWith('BM') && body.length >= 14) return 'image/bmp';
  if (body[0] === 0x00 && body[1] === 0x00 && body[2] === 0x01 && body[3] === 0x00) return 'image/x-icon';
  const textHead = body.subarray(0, 1024).toString('utf8').replace(/^\uFEFF/, '').trimStart();
  if (/^(?:<\?xml[\s>]|<!--|<!doctype\s+svg\b|<svg[\s>])/i.test(textHead) && /<svg[\s>]/i.test(textHead)) {
    return 'image/svg+xml';
  }
  return '';
}

function looksLikeHtml(body) {
  const head = body.subarray(0, 512).toString('utf8').replace(/^\uFEFF/, '').trimStart();
  return /^(?:<!doctype\s+html\b|<html[\s>]|<head[\s>])/i.test(head);
}

/** Known image MIME, or '' for empty/HTML/non-image bodies that must not be cached. */
function resolveLogoMime(body, upstreamType) {
  const sniffed = sniffImageMime(body);
  if (sniffed) return sniffed;
  if (!body || !body.length || looksLikeHtml(body)) return '';
  // Only trust an upstream image/* type for binary formats whose magic is not
  // one we parse above; SVG must actually contain an <svg> root.
  const declared = safeImageMime(upstreamType);
  return declared && declared !== 'image/svg+xml' ? declared : '';
}

async function readCachedLogoMime(file) {
  try {
    const raw = await fsp.readFile(file, 'utf8');
    if (raw.length > 80) return '';
    return safeImageMime(raw);
  } catch (error) {
    return '';
  }
}

function headersFor(channel) {
  const headers = {
    'User-Agent': channel.ua || USER_AGENT,
    Accept: '*/*',
    Connection: 'keep-alive',
  };
  if (channel.referrer) headers.Referer = channel.referrer;
  const origin = originHeader(channel.origin);
  if (origin) headers.Origin = origin;
  return headers;
}

/**
 * The Origin header is a scheme+host+port tuple. Playlists frequently publish
 * the *embed page* instead (https://site.example/embed/123), and an HTTP client
 * that forwards that verbatim is rejected by the CDN, which is one concrete way
 * the same feed plays in a browser and fails in a desktop app. Normalising it
 * here means the Mac app sends exactly what a browser would.
 */
function originHeader(raw) {
  const value = String(raw || '').trim();
  if (!value) return '';
  try {
    const parsed = new URL(value);
    if (!parsed.protocol.startsWith('http')) return '';
    // `new URL('https://x.example').origin` is already just scheme://host
    // (port included only when it is not the default), so a path, query or
    // fragment on the published value cannot leak into the header.
    return parsed.origin;
  } catch (error) {
    return '';
  }
}

function looksLikePlaylist(url) {
  try {
    const pathname = new URL(url).pathname.toLowerCase();
    return pathname.endsWith('.m3u8') || pathname.endsWith('.m3u');
  } catch (error) {
    return false;
  }
}

function looksLikeExtM3uHead(chunk) {
  if (!chunk || chunk.length < 7) return false;
  const head = chunk.subarray(0, 64).toString('utf8').replace(/^\uFEFF/, '').trimStart();
  return head.startsWith('#EXTM3U');
}

function inferMediaContentType(rawUrl) {
  try {
    const pathname = new URL(rawUrl).pathname.toLowerCase();
    if (pathname.endsWith('.aac') || pathname.endsWith('.adts')) return 'audio/aac';
    if (pathname.endsWith('.mp3')) return 'audio/mpeg';
    if (pathname.endsWith('.ac3')) return 'audio/ac3';
    if (pathname.endsWith('.ec3') || pathname.endsWith('.eac3')) return 'audio/eac3';
    if (pathname.endsWith('.m4a')) return 'audio/mp4';
    if (pathname.endsWith('.mp4') || pathname.endsWith('.m4v')) return 'video/mp4';
    if (pathname.endsWith('.m4s') || pathname.endsWith('.cmfa') || pathname.endsWith('.cmfv')) {
      return 'video/iso.segment';
    }
    if (pathname.endsWith('.webm')) return 'video/webm';
    if (pathname.endsWith('.ogg') || pathname.endsWith('.oga')) return 'audio/ogg';
    if (pathname.endsWith('.flac')) return 'audio/flac';
    if (pathname.endsWith('.wav')) return 'audio/wav';
  } catch (error) {
    /* default below */
  }
  return 'video/mp2t';
}

/**
 * Rewrites every URI in an HLS playlist to route back through the proxy.
 *
 * Anything the playlist names becomes an allowed URL for the session, so
 * segments, variant playlists and encryption keys all arrive with the
 * channel's own headers.
 */
function rewritePlaylist(text, baseUrl, session, proxyBase) {
  const lines = text.split(/\r?\n/);
  const out = [];

  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith('#')) {
      // URI= attributes on #EXT-X-KEY and #EXT-X-MAP tags need rewriting too.
      if (trimmed.startsWith('#') && /URI="/i.test(trimmed)) {
        out.push(
          trimmed.replace(/URI="([^"]+)"/gi, (_match, uri) => {
            const absolute = absoluteUrl(uri, baseUrl);
            session.allowed.add(absolute);
            return `URI="${proxyBase}?u=${encodeURIComponent(absolute)}"`;
          }),
        );
        continue;
      }
      out.push(line);
      continue;
    }

    const absolute = absoluteUrl(trimmed, baseUrl);
    session.allowed.add(absolute);
    out.push(`${proxyBase}?u=${encodeURIComponent(absolute)}`);
  }

  return out.join('\n');
}

function absoluteUrl(uri, baseUrl) {
  try {
    return new URL(uri, baseUrl).toString();
  } catch (error) {
    return uri;
  }
}

async function readLimitedBuffer(response, maxBytes) {
  if (!response.body) {
    const body = Buffer.from(await response.arrayBuffer());
    if (body.length > maxBytes) {
      const error = new Error('response is larger than the app accepts');
      error.code = 'RESPONSE_TOO_LARGE';
      throw error;
    }
    return body;
  }
  const chunks = [];
  let total = 0;
  try {
    for await (const chunk of Readable.fromWeb(response.body)) {
      const bytes = Buffer.isBuffer(chunk) ? chunk : Buffer.from(chunk);
      total += bytes.length;
      if (total > maxBytes) {
        const error = new Error('response is larger than the app accepts');
        error.code = 'RESPONSE_TOO_LARGE';
        throw error;
      }
      chunks.push(bytes);
    }
  } catch (error) {
    try { await response.body.cancel().catch(() => {}); } catch (cancelError) { /* locked/closed */ }
    throw error;
  }
  return Buffer.concat(chunks, total);
}

async function readLimited(response, maxBytes) {
  return (await readLimitedBuffer(response, maxBytes)).toString('utf8');
}

module.exports = {
  StreamProxy,
  rewritePlaylist,
  headersFor,
  originHeader,
  absoluteUrl,
  inferMediaContentType,
  looksLikeExtM3uHead,
  sniffImageMime,
  resolveLogoMime,
  readLimitedBuffer,
  LISTEN_HOST,
  MAX_LOGO_BYTES,
  MAX_STREAM_SESSIONS,
  STREAM_SESSION_TTL_MS,
};
