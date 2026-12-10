'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const fs = require('node:fs');
const fsp = require('node:fs/promises');
const os = require('node:os');
const path = require('node:path');

const { AppUpdater } = require('../src/main/updater');

const VERSION = '1.0.5';
const INSTALLER = 'PremiumTV-1.0.5-mac-arm64.dmg';
const INSTALLER_BYTES = Buffer.from('a verified PremiumTV installer');

function releaseJson(version = VERSION) {
  return [{
    tag_name: `v${version}`,
    draft: false,
    prerelease: false,
    html_url: `https://github.com/cgyegcvcecvoc/PremiumTV/releases/tag/v${version}`,
    assets: [
      {
        name: `PremiumTV-${version}-mac-arm64.dmg`,
        size: INSTALLER_BYTES.length,
        browser_download_url: `https://github.com/releases/v${version}/PremiumTV-${version}-mac-arm64.dmg`,
      },
      {
        name: 'SHA256SUMS-macos.txt',
        size: 100,
        browser_download_url: `https://github.com/releases/v${version}/SHA256SUMS-macos.txt`,
      },
    ],
  }];
}

function harness(t, options = {}) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'premiumtv-updater-'));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  const calls = [];
  const checksum = crypto.createHash('sha256').update(INSTALLER_BYTES).digest('hex');
  const fetchImpl = async (url) => {
    calls.push(url);
    if (url.includes('/releases?')) {
      return new Response(JSON.stringify(releaseJson()), {
        status: 200,
        headers: { 'content-type': 'application/json', etag: 'W/"release-list-1"' },
      });
    }
    if (url.endsWith('SHA256SUMS-macos.txt')) {
      const line = options.badChecksum
        ? `${'0'.repeat(64)}  ${INSTALLER}\n`
        : `${checksum}  ${INSTALLER}\n`;
      return new Response(line, { status: 200 });
    }
    if (url.endsWith(INSTALLER)) {
      return new Response(INSTALLER_BYTES, {
        status: 200,
        headers: { 'content-length': String(INSTALLER_BYTES.length) },
      });
    }
    return new Response('not found', { status: 404 });
  };
  const updater = new AppUpdater({
    currentVersion: options.currentVersion || '1.0.4',
    stateFile: path.join(dir, 'update-state.json'),
    downloadDir: path.join(dir, 'updates'),
    arch: 'arm64',
    // Pinned, not inherited: `node --test` runs on Linux in CI (ci.yml) and
    // on macOS at a developer's desk, and since 1.1.18 the platform decides
    // which installer a release must carry. These fixtures are Mac releases.
    platform: 'darwin',
    fetchImpl,
    shell: { openPath: async () => '', openExternal: async () => {} },
    now: () => Date.now(),
  });
  return { updater, calls, dir, checksum };
}

test('a check offers the new stable release without downloading anything', async (t) => {
  const { updater, calls } = harness(t);
  const state = await updater.check(true);
  assert.equal(state.availableVersion, VERSION);
  assert.equal(state.downloadedVersion, null);
  // Only the release list and the tiny notice document were requested; no
  // installer was downloaded.
  assert.equal(calls.length, 2);
  assert.match(calls[0], /\/releases\?per_page=30$/);
  assert.match(calls[1], /\/main\/app-update-notice\.json$/);
  assert.match(state.message, /1\.0\.5 is available/);
});

test('the daily throttle prevents repeated GitHub checks', async (t) => {
  const { updater, calls } = harness(t);
  await updater.check(true);
  const callsAfterCheck = calls.length;
  await updater.check(false);
  await updater.check(false);
  assert.equal(calls.length, callsAfterCheck,
    'an automatic check inside the window must not hit GitHub');
});

test('a forced re-check keeps the downloaded installer and does not download it again', async (t) => {
  const { updater, calls } = harness(t);
  await updater.check(true);
  const downloaded = await updater.download();
  assert.equal(downloaded.downloadedVersion, VERSION);
  assert.ok(fs.existsSync(downloaded.installerPath));
  await updater.check(true);
  const callsAfterCheck = calls.length;
  const state = await updater.download();
  assert.equal(state.downloadedVersion, VERSION);
  assert.equal(calls.length, callsAfterCheck, 'a second download must reuse the verified file');
  assert.match(state.message, /already downloaded and verified/);
});

test('the installer is SHA-256 verified before it is kept', async (t) => {
  const { updater } = harness(t, { badChecksum: true });
  await updater.check(true);
  const state = await updater.download();
  assert.equal(state.downloadedVersion, null);
  assert.match(state.error, /failed its SHA-256 check/);
  assert.equal(fs.existsSync(path.join(path.dirname(updater.stateFile), 'updates', INSTALLER)), false);
});

test('a preview build is ahead of the newest stable release and gets no offer', async (t) => {
  const { updater } = harness(t, { currentVersion: '1.1.1' });
  const state = await updater.check(true);
  assert.equal(state.availableVersion, null);
  assert.match(state.message, /preview above the newest stable release/);
});

test('update memory resets when the app itself is updated', async (t) => {
  const { updater, dir } = harness(t);
  await updater.check(true);
  const downloaded = await updater.download();
  assert.ok(fs.existsSync(downloaded.installerPath));

  // Simulate launching the downloaded 1.0.5 app after installing it.
  const upgraded = new AppUpdater({
    currentVersion: VERSION,
    stateFile: path.join(dir, 'update-state.json'),
    downloadDir: path.join(dir, 'updates'),
    arch: 'arm64',
    // Pinned, not inherited: `node --test` runs on Linux in CI (ci.yml) and
    // on macOS at a developer's desk, and since 1.1.18 the platform decides
    // which installer a release must carry. These fixtures are Mac releases.
    platform: 'darwin',
    fetchImpl: async () => new Response('[]', { status: 200 }),
  });
  assert.equal(upgraded.status().availableVersion, null);
  assert.equal(upgraded.status().downloadedVersion, null);
  assert.equal(fs.existsSync(path.join(dir, 'updates', INSTALLER)), false,
    'the obsolete installer is pruned after the update is installed');
});

test('open installer refuses a missing download instead of pretending', async (t) => {
  const { updater } = harness(t);
  const result = await updater.openInstaller();
  assert.equal(result.ok, false);
  assert.match(result.message, /installer is missing/);
});

test('the verified SHA-256 is recorded so reuse and open re-verify offline', async (t) => {
  const opened = [];
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'premiumtv-updater-offline-'));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  const checksum = crypto.createHash('sha256').update(INSTALLER_BYTES).digest('hex');
  let online = true;
  let installerFetches = 0;
  const updater = new AppUpdater({
    currentVersion: '1.0.4',
    stateFile: path.join(dir, 'update-state.json'),
    downloadDir: path.join(dir, 'updates'),
    arch: 'arm64',
    platform: 'darwin',
    fetchImpl: async (url) => {
      if (!online) throw new Error('offline');
      if (url.includes('/releases?')) {
        return new Response(JSON.stringify(releaseJson()), { status: 200 });
      }
      if (url.endsWith('SHA256SUMS-macos.txt')) {
        return new Response(`${checksum}  ${INSTALLER}\n`, { status: 200 });
      }
      if (url.endsWith(INSTALLER)) {
        installerFetches += 1;
        return new Response(INSTALLER_BYTES, { status: 200 });
      }
      return new Response('{}', { status: 200 });
    },
    shell: { openPath: async (file) => { opened.push(file); return ''; } },
  });

  await updater.check(true);
  const downloaded = await updater.download();
  assert.equal(downloaded.installerSha256, checksum);
  online = false;

  const reused = await updater.download();
  assert.equal(reused.downloadedVersion, VERSION);
  assert.equal(installerFetches, 1, 're-verifying a reused download needs no network');
  const result = await updater.openInstaller();
  assert.equal(result.ok, true);
  assert.deepEqual(opened, [downloaded.installerPath]);
});

test('an installer modified on disk after verification is never opened or reused', async (t) => {
  const opened = [];
  const { updater, checksum } = harness(t);
  await updater.check(true);
  const downloaded = await updater.download();
  assert.equal(downloaded.installerSha256, checksum);

  // Same length, different bytes: catches tampering even when the size matches.
  const tampered = Buffer.from(INSTALLER_BYTES);
  tampered[tampered.length - 1] ^= 0xff;
  fs.writeFileSync(downloaded.installerPath, tampered);

  const refused = await updater.openInstaller();
  assert.equal(refused.ok, false);
  assert.match(refused.message, /no longer matches its verified SHA-256/);
  assert.equal(refused.state.downloadedVersion, null);
  assert.equal(refused.state.installerSha256, null);
  assert.equal(fs.existsSync(downloaded.installerPath), false);

  // A subsequent download fetches and verifies a clean copy rather than trusting cache.
  const repaired = await updater.download();
  assert.equal(repaired.downloadedVersion, VERSION);
  assert.equal(repaired.error, null);
  assert.deepEqual(fs.readFileSync(repaired.installerPath), INSTALLER_BYTES);
  assert.deepEqual(opened, []);
});

test('openInstaller checks bytes before calling shell.openPath', async (t) => {
  const opened = [];
  const { updater } = harness(t);
  updater.shell.openPath = async (file) => { opened.push(file); return ''; };
  await updater.check(true);
  const downloaded = await updater.download();
  const result = await updater.openInstaller();
  assert.equal(result.ok, true);
  assert.deepEqual(opened, [downloaded.installerPath]);
});

test('a missing checksum URL fails before the installer is downloaded', async (t) => {
  const { updater, calls } = harness(t);
  await updater.check(true);
  updater.patch({ checksumUrl: null });
  const before = calls.length;
  const state = await updater.download();
  assert.equal(state.downloadedVersion, null);
  assert.match(state.error, /no SHA-256 checksum file/);
  assert.equal(calls.length, before, 'no installer or checksum request is made');
  assert.equal(calls.some((url) => url.endsWith(INSTALLER)), false);
});

test('an oversized checksum stream without Content-Length is capped while reading', async (t) => {
  const { updater } = harness(t);
  await updater.check(true);
  updater.state.checksumUrl = 'https://github.com/releases/v1.0.5/SHA256SUMS-macos.txt';
  const originalFetch = updater.fetchImpl;
  updater.fetchImpl = async (url, init) => {
    if (String(url).endsWith('SHA256SUMS-macos.txt')) {
      return new Response('a'.repeat(256 * 1024 + 1), { status: 200 });
    }
    return originalFetch(url, init);
  };
  const state = await updater.download();
  assert.equal(state.downloadedVersion, null);
  assert.match(state.error, /checksum file was larger than expected/);
});
