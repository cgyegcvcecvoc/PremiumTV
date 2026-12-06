'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

function load() {
  const file = path.join(__dirname, '..', 'src', 'renderer', 'surprise.js');
  const window = {};
  vm.runInNewContext(fs.readFileSync(file, 'utf8'), { window });
  return window.PremiumSurprise;
}

const channels = [
  { name: 'NFL Network', url: 'https://a.test/1' },
  { name: 'ESPN', url: 'https://a.test/2' },
  { name: 'ESPN (Backup 1)', url: 'https://a.test/3' },
];

test('a surprise is a channel from the list, picked by the supplied roll', () => {
  const surprise = load();
  assert.equal(surprise.pick(channels, '', () => 0).name, 'NFL Network');
  assert.equal(surprise.pick(channels, '', () => 0.99).name, 'ESPN');
});

test('the channel already playing and every spare feed are skipped', () => {
  const surprise = load();
  assert.equal(surprise.pick(channels, 'https://a.test/1', () => 0).name, 'ESPN');
  assert.equal(
    surprise.pick(
      [
        { name: 'ESPN', url: 'https://a.test/2' },
        { name: 'ESPN (Backup 1)', url: 'https://a.test/3' },
      ],
      'https://a.test/2',
      () => 0,
    ),
    null,
  );
});

test('an empty shelf has nothing to surprise with', () => {
  const surprise = load();
  assert.equal(surprise.pick([], '', () => 0), null);
  assert.equal(surprise.pick(null, '', () => 0), null);
});

test('the renderer ships the button and loads the helper', () => {
  const html = fs.readFileSync(
    path.join(__dirname, '..', 'src', 'renderer', 'index.html'),
    'utf8',
  );
  assert.match(html, /<button id="surprise"[^>]*>⤮ Surprise me<\/button>/);
  assert.match(html, /<script src="surprise\.js"><\/script>/);
});
