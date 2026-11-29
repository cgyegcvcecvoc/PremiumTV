"use strict";

/**
 * The real app must not forget how many in-place retries a feed has spent when
 * that feed emits another `started` event. That event is also emitted by a
 * successful reconnect, so clearing the budget there lets a feed that freezes
 * every few minutes retry forever.
 *
 * This loads the actual app.js over a small fake DOM and a fake player, opens a
 * channel, and drives the player callbacks the same way player.js does.
 */

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const WEB = path.join(__dirname, "..");
const SHARED = path.join(WEB, "..", "macos/app/src/renderer");

function makeNode(id) {
  const node = {};
  Object.assign(node, {
    id,
    hidden: false,
    textContent: "",
    innerHTML: "",
    value: "",
    disabled: false,
    open: false,
    href: "",
    tabIndex: 0,
    dataset: {},
    style: {},
    children: [],
    firstElementChild: null,
    classList: {
      add() {},
      remove() {},
      toggle() {},
      contains() {
        return false;
      },
    },
    addEventListener() {},
    removeEventListener() {},
    setAttribute() {},
    getAttribute() {
      return "";
    },
    hasAttribute() {
      return false;
    },
    appendChild() {},
    remove() {},
    focus() {},
    blur() {},
    click() {},
    closest() {
      return node;
    },
    querySelector() {
      return makeNode("query");
    },
    querySelectorAll() {
      return [];
    },
    scrollIntoView() {},
    requestFullscreen() {
      return Promise.resolve();
    },
    showModal() {},
    close() {},
  });
  node.firstElementChild = { style: {}, outerHTML: "" };
  return node;
}

function makeDocument() {
  const elements = new Map();
  const listeners = {};
  const get = (id) => {
    if (!elements.has(id)) elements.set(id, makeNode(id));
    return elements.get(id);
  };
  const document = {
    hidden: false,
    activeElement: null,
    fullscreenElement: null,
    pictureInPictureEnabled: false,
    body: get("body"),
    head: get("head"),
    documentElement: get("documentElement"),
    getElementById: get,
    querySelector(selector) {
      return get("selector:" + selector);
    },
    querySelectorAll() {
      return [];
    },
    createElement(tag) {
      return makeNode("created:" + tag);
    },
    addEventListener(type, listener) {
      (listeners[type] ||= []).push(listener);
    },
    removeEventListener() {},
    exitFullscreen() {
      return Promise.resolve();
    },
  };
  document._listeners = listeners;
  return document;
}

function loadApp() {
  const document = makeDocument();
  const storage = new Map();
  const localStorage = {
    getItem(key) {
      return storage.has(key) ? storage.get(key) : null;
    },
    setItem(key, value) {
      storage.set(key, String(value));
    },
    removeItem(key) {
      storage.delete(key);
    },
  };
  let timerId = 0;
  const setTimeout = () => ++timerId;
  const clearTimeout = () => {};
  const setInterval = () => ++timerId;
  const clearInterval = () => {};

  const channel = {
    id: "test.channel",
    name: "Test Channel",
    group: "News",
    url: "https://example.test/live.m3u8",
  };
  const payloads = {
    "data/meta.json": {
      platform: "web",
      build_id: "0123456789abcdef",
      web_version: "test",
    },
    "data/channels.json": [channel],
    "data/groups.json": [{ name: "News", count: 1 }],
    "data/events.json": { team_logos: {}, live_schedule: {} },
    "data/epg.json": [],
  };
  const fetch = (input) => {
    const name = String(input).split("?")[0];
    if (Object.prototype.hasOwnProperty.call(payloads, name)) {
      return Promise.resolve({
        ok: true,
        json: async () => payloads[name],
      });
    }
    return Promise.reject(new Error("not found"));
  };

  const reportCalls = [];
  const report = {
    submit: async (info) => {
      reportCalls.push(info);
      return { status: "created" };
    },
    statusMessage: () => "Report sent — thank you.",
    failureMessage: () => "Could not send the report.",
  };

  const player = {
    element: makeNode("video"),
    calls: [],
    retries: 0,
    fails: 0,
    handlers: null,
    audioTracks() {
      return [];
    },
    play(source, _original, _item, handlers) {
      this.calls.push(source);
      this.handlers = handlers;
    },
    retry() {
      this.retries += 1;
    },
    fail() {
      this.fails += 1;
    },
    stop() {},
  };
  player.element.paused = false;
  player.element.muted = false;
  player.element.volume = 1;
  player.element.currentTime = 0;
  player.element.duration = Number.NaN;

  const context = vm.createContext({
    console,
    document,
    localStorage,
    fetch,
    setTimeout,
    clearTimeout,
    setInterval,
    clearInterval,
    navigator: {
      onLine: true,
      userAgent: "PremiumTV test",
      platform: "Linux",
      maxTouchPoints: 0,
    },
    location: { hash: "", reload() {} },
    history: { pushState() {} },
    scrollTo() {},
    confirm() {
      return false;
    },
    isSecureContext: false,
    PremiumPlayer: player,
    PremiumReport: report,
    PremiumLiveClock: {
      loadChoice() {
        return "";
      },
      mount() {
        return { refresh() {} };
      },
    },
  });
  context.window = context;
  context.addEventListener = () => {};
  context.removeEventListener = () => {};

  const shared = [
    "store.js",
    "personal.js",
    "health.js",
    "live-events.js",
    "category-icons.js",
    "playback-recovery.js",
  ];
  for (const name of shared) {
    const file = name === "store.js"
      ? path.join(WEB, "src", name)
      : path.join(SHARED, name);
    vm.runInContext(fs.readFileSync(file, "utf8"), context, { filename: name });
  }
  vm.runInContext(
    fs.readFileSync(path.join(WEB, "src", "app.js"), "utf8"),
    context,
    { filename: "app.js" },
  );

  return { document, player, channel, reportCalls };
}

async function settle() {
  for (let i = 0; i < 8; i += 1) {
    await new Promise((resolve) => setImmediate(resolve));
  }
}

test("a web report carries the current feed's playback context", async () => {
  const { document, player, channel, reportCalls } = loadApp();
  await settle();
  const button = {
    dataset: { channel: channel.url },
    hasAttribute() {
      return false;
    },
  };
  for (const listener of document._listeners.click || []) {
    listener({ target: { closest: () => button } });
  }
  assert.ok(player.handlers, "the app attached player callbacks");

  player.element.currentTime = 42;
  player.handlers.onProgress(42, 0);
  player.handlers.onState({ stall: true, stallCount: 2 });
  player.handlers.onFatal("stall");

  await document.getElementById("player-report").onclick();
  assert.equal(reportCalls.length, 1, "the report button sent one report");
  assert.equal(reportCalls[0].faultKind, "stall");
  assert.equal(reportCalls[0].playedSeconds, 42);
  assert.equal(reportCalls[0].stallCount, 2);
  assert.equal(reportCalls[0].recoveryPath, "direct+retry");
});

test("a reconnect cannot reset the per-feed retry budget", async () => {
  const { document, player, channel } = loadApp();
  await settle();

  // The app renders the fake library after loadLibrary() resolves.
  assert.match(
    document.getElementById("channel-grid").innerHTML,
    /News/,
    "the app loaded the test library",
  );

  // Open the channel the same way a click on its card does.
  const button = {
    dataset: { channel: channel.url },
    hasAttribute() {
      return false;
    },
  };
  for (const listener of document._listeners.click || []) {
    listener({ target: { closest: () => button } });
  }
  assert.equal(player.calls.length, 1, "opening the channel starts its feed");
  assert.ok(player.handlers, "the app attached player callbacks");

  // A dropped segment is retried in place; a successful reconnect emits
  // `started` too, and must not refill the budget. The shared policy allows
  // two transient retries, so the third fatal must leave this feed.
  for (let attempt = 0; attempt < 2; attempt += 1) {
    player.handlers.onFatal("transient");
    player.handlers.onState({ started: true });
  }
  player.handlers.onFatal("transient");

  assert.equal(player.retries, 2, "only the configured two retries were spent");
  assert.equal(player.fails, 1, "the third fatal failed the only feed");
  assert.equal(player.calls.length, 1, "the same feed was not restarted after the budget ran out");
});
