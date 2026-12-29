"use strict";
const { test, expect } = require("@playwright/test");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
// The published channel lineup changes after each scrape. Compare the UI to
// this build's actual group data instead of pinning a stale scrape's count.
const channels = require("../../dist/data/channels.json");
const categories = require("../../dist/data/groups.json");
// The built player loads the shared category helper. The grid pins "All
// Channels" and "Recently Watched" first, then one card per category, with
// "<Category> Backups" groups folded into their parent (1.1.43).
const categorySandbox = { window: {} };
vm.runInNewContext(
  fs.readFileSync(path.join(__dirname, "../../dist/shared/category-order.js"), "utf8"),
  categorySandbox,
);
const foldedCategories =
  categorySandbox.window.PremiumCategories.sidebarGroups(categories);
const groupCount = foldedCategories.length + 2;
// The channel grid shows one page of results. src/app.js sets state.limit to
// 60, so a category shows the smaller of its feed count and that page size.
const PAGE_LIMIT = 60;
const newsCount = Math.min(
  PAGE_LIMIT,
  channels.filter((channel) => channel.group === "News").length,
);
// Sort "A–Z" the way store.sortGroups does, so the first card is a fact about
// this build's groups, not the name of one scrape's first category.
const firstGroupAz = foldedCategories
  .slice()
  .sort((a, b) => a.name.localeCompare(b.name, undefined, { sensitivity: "base" }))[0]
  .name.replace(/_/g, " ");
// This build's HLS channel, not a hard-coded one: the published lineup is
// refreshed by scripts/scraper.py, and a channel that drops out of the feed
// must not fail the browser suite. The 30A feeds are the published HLS
// fixture; fall back to any channel whose stream is a .m3u8.
const hlsChannel = (() => {
  const preferred = channels.find((c) => /^https:\/\/30a-tv\.com\//.test(c.url || ""));
  const fallback = channels.find((c) => /\.m3u8(\?|$)/.test(c.url || ""));
  const channel = preferred || fallback;
  if (!channel) throw new Error("No HLS channel to exercise in this library");
  // "**" (not "*") so the pattern also covers the path segments of the
  // manifest and its segments; Playwright's "*" stops at a "/".
  return { name: channel.name, host: new URL(channel.url).origin + "/**" };
})();


test.beforeEach(async ({ page }) => {
  // Keep tests deterministic and private: only same-origin assets are allowed.
  await page.route("**/*", (route) => {
    const url = new URL(route.request().url());
    return url.hostname === "127.0.0.1" ? route.continue() : route.abort();
  });
});

test("library, categories, search, sorting, favorites and history work", async ({
  page,
}) => {
  expect(groupCount).toBeGreaterThan(0);
  expect(newsCount).toBeGreaterThan(0);
  const errors = [];
  page.on("pageerror", (error) => errors.push(error.message));
  await page.goto("/");
  await expect(page.locator(".category-card")).toHaveCount(groupCount);
  await page.locator('[data-category="News"]').click();
  await expect(page.locator(".channel-card")).toHaveCount(newsCount);
  await page.locator(".favorite-button").first().click();
  await expect(page.locator(".favorite-button").first()).toHaveAttribute(
    "aria-pressed",
    "true",
  );
  // Isolate shelf persistence from upstream feed availability; real playback
  // and failure behavior have their own tests below.
  await page.evaluate(() => {
    window.PremiumPlayer.play = () => {};
  });
  await page.locator(".channel-open").first().click();
  await expect(page.locator("#player")).toBeVisible();
  await page.locator("#player-close").click();
  await page.locator('[data-shelf="favorites"]:visible').click();
  await expect(page.locator(".channel-card")).toHaveCount(1);
  await page.reload();
  await expect(page.locator("#favorite-count")).toHaveText("1");
  // Both the top-bar button and the pinned Recently Watched card own this
  // marker; the top bar comes first in the DOM.
  await page.locator('[data-shelf="recent"]:visible').first().click();
  await expect(page.locator(".channel-card")).toHaveCount(1);
  await page.locator("#channel-search").fill("no-such-channel-987654");
  await expect(page.locator("#channel-empty")).toBeVisible();
  await page.locator("#clear-search").click();
  await expect(page.locator(".category-card")).toHaveCount(groupCount);
  await page.locator("#channel-sort").selectOption("az");
  await expect(page.locator(".category-card").nth(0)).toContainText(
    "All Channels",
  );
  await expect(page.locator(".category-card").nth(1)).toContainText(
    "Recently Watched",
  );
  await expect(page.locator(".category-card").nth(2)).toContainText(
    firstGroupAz,
  );
  expect(errors).toEqual([]);
});

test("guide, timeline and honest live-event listings render", async ({
  page,
}) => {
  await page.goto("/");
  await expect(page.locator(".category-card").first()).toBeVisible();
  await page.getByRole("tab", { name: "TV guide", exact: true }).click();
  await expect(page.locator(".guide-channel").first()).toBeVisible();
  await page.getByRole("button", { name: "Timeline", exact: true }).click();
  await expect(page.locator(".timeline-row").first()).toBeVisible();
  await expect(page.locator(".timeline-program").first()).toBeVisible();
  await page.getByRole("tab", { name: "Live events", exact: true }).click();
  await expect(page.locator("#view-live")).toContainText(
    "cannot reliably pre-check",
  );
  // The published playlist can list no matchup feeds at all (the 2026-12-09
  // run dropped every one of them). Both outcomes are correct; a blank tab is
  // not. The fixture test below always proves the card path itself.
  await expect(page.locator(".event-card, #live-empty").first()).toBeVisible();
  if ((await page.locator(".event-card").count()) > 0) {
    await expect(page.locator(".event-status").first()).not.toHaveText("LIVE");
  } else {
    await expect(page.locator("#live-empty")).toContainText(
      "No matchups in this lineup",
    );
  }
});

test.describe("live listings with a fixture", () => {
  // The service worker answers data requests from its own cache, where a routed
  // response cannot reach the page. Block it for this test only: the tab under
  // test needs no cache, and the card path must not depend on today's scraped
  // lineup having a game.
  test.use({ serviceWorkers: "block" });
  test("a matchup feed renders a card that is never called live", async ({
    page,
  }) => {
    await page.route("**/data/channels.json*", async (route) => {
      const channels = await (await route.fetch()).json();
      channels.push({
        id: "test/fixture",
        name: "[Soccer] Test A vs. Test B | Main Feed",
        url: "https://example.com/fixture/main.m3u8",
        group: "Sports",
        country: "US",
        logo: "",
        chno: "",
      });
      await route.fulfill({ json: channels });
    });
    await page.goto("/");
    await expect(page.locator(".category-card").first()).toBeVisible();
    await page.getByRole("tab", { name: "Live events", exact: true }).click();
    await expect(page.locator(".event-card").first()).toBeVisible();
    // Offline games from the current lineup can sort ahead of this fixture, so
    // assert the injected game's own card, not whichever card comes first.
    // Cards show the teams as "Test A VS Test B", so match one team name.
    const fixtureCard = page.locator(".event-card", { hasText: "Test A" });
    await expect(fixtureCard).toBeVisible();
    await expect(fixtureCard.locator(".event-status")).toContainText(
      "NOT PRE-CHECKED",
    );
    await expect(page.locator("#live-empty")).toBeHidden();
  });
});

test("settings diagnostics, sleep timer, touch layout and install help", async ({
  page,
}) => {
  await page.goto("/");
  await expect(page.locator(".category-card").first()).toBeVisible();
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBe(true);
  await page.getByRole("tab", { name: "Settings", exact: true }).click();
  await page
    .getByRole("button", { name: "Check for bugs", exact: true })
    .click();
  // 11 library/browser checks plus the relay status row.
  await expect(page.locator(".bug-list li")).toHaveCount(12);
  // The relay ships disabled, so "Check for bugs" must say so plainly rather
  // than implying a workaround the deployment does not have.
  await expect(
    page.locator(".bug-list li", { hasText: "Playback relay" }),
  ).toContainText("No relay configured");
  await page.locator("#sleep-timer").selectOption("30");
  await expect(page.locator("#sleep-description")).toContainText("30 min");
  await page.locator("#settings-install").click();
  await expect(page.locator("#install-dialog")).toBeVisible();
  await page.getByRole("button", { name: "Got it", exact: true }).click();
  await expect(page.locator("#install-dialog")).toBeHidden();
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBe(true);
});

test("offline app shell and cached library reopen without a network", async ({
  page,
  context,
  browserName,
}) => {
  await page.goto("/");
  await expect(page.locator(".category-card")).toHaveCount(groupCount);
  await page.evaluate(() => navigator.serviceWorker.ready);
  await page.waitForFunction(() => navigator.serviceWorker.controller !== null);
  if (browserName === "webkit") {
    // Playwright's Linux WebKit port raises an internal navigation error for
    // setOffline + active service worker. Verify the actual persisted shell and
    // data here; Chromium below exercises a real offline relaunch. Physical
    // iOS offline behavior remains a device-test requirement, not a CI claim.
    const cached = await page.evaluate(async () => {
      const keys = await caches.keys();
      const cache = await caches.open(
        keys.find((k) => k.startsWith("premiumtv-web-")),
      );
      return Boolean(
        (await cache.match("index.html")) &&
          (await cache.match("data/channels.json")),
      );
    });
    expect(cached).toBe(true);
    test.info().annotations.push({
      type: "platform-limitation",
      description:
        "Linux WebKit offline navigation is unavailable in Playwright; persisted CacheStorage verified instead.",
    });
    return;
  }
  // The guide data (data/epg.json) is not precached with the shell: it is cached
  // by the prefetch that starts right after the library loads. On the very first
  // load that prefetch can outrun the worker install, so it never enters the
  // cache and the offline relaunch then races a request the worker cannot serve.
  // Reload once online first, so this load is under the worker from its first
  // request and the cached library is complete before the network is cut.
  await page.reload({ waitUntil: "domcontentloaded" });
  await expect(page.locator(".category-card")).toHaveCount(groupCount);
  await page.getByRole("tab", { name: "TV guide", exact: true }).click();
  // Listings depend on the published guide having a programme that runs from
  // now; a stale guide is an honest empty state, not a failure of this test.
  await expect(
    page.locator(".guide-channel, #guide-empty").first(),
  ).toBeVisible();
  // A visible notice means the guide failed to load, which must fail this test
  // instead of looking like a stale but honest empty guide.
  await expect(page.locator("#guide-notice")).toBeHidden();
  const hadGuideListings = (await page.locator(".guide-channel").count()) > 0;
  await page.getByRole("tab", { name: "Channels", exact: true }).click();
  await context.setOffline(true);
  await page.reload({ waitUntil: "domcontentloaded" });
  await expect(page.locator(".category-card")).toHaveCount(groupCount);
  await expect(page.locator("#offline-banner")).toBeVisible();
  await page.getByRole("tab", { name: "TV guide", exact: true }).click();
  if (hadGuideListings) {
    await expect(page.locator(".guide-channel").first()).toBeVisible();
  } else {
    await expect(page.locator("#guide-notice")).toBeHidden();
    await expect(page.locator("#guide-empty")).toBeVisible();
  }
  await context.setOffline(false);
});

test("provider failure shows an honest error and does not masquerade as playback", async ({
  page,
  browserName,
}) => {
  // WebKit plays HLS through a native media pipeline, so Playwright's route
  // interception never sees the playlist request and a mocked 503 cannot reach
  // the player. The same honesty is covered on Chromium (this test) and the
  // failure UI itself is unit-tested, so WebKit's job here is the rest of the
  // flow: the channel opens and no error is invented.
  test.skip(
    browserName === "webkit",
    "WebKit's native HLS pipeline bypasses request routing, so the 503 fixture cannot be injected there.",
  );
  // A fulfilled HTTP error is deterministic in every engine. abort() models a
  // socket failure, which Linux WebKit sometimes leaves pending indefinitely.
  await page.route(hlsChannel.host, (route) =>
    route.fulfill({
      status: 503,
      contentType: "text/plain",
      headers: { "access-control-allow-origin": "*" },
      body: "Provider unavailable",
    }),
  );
  await page.goto("/");
  await expect(page.locator(".category-card").first()).toBeVisible();
  await page.locator("#channel-search").fill(hlsChannel.name);
  await expect(page.locator(".channel-open").first()).toBeVisible();
  await page.locator(".channel-open").first().click();
  await expect(page.locator("#player-error")).toBeVisible({ timeout: 40000 });
  await expect(page.locator("#player-error-text")).toContainText("browser");
  await expect(page.locator("#player-original")).toHaveAttribute(
    "href",
    /^https:\/\//,
  );
  await page.locator("#player-close").click();
  await page.getByRole("tab", { name: "Settings", exact: true }).click();
  await expect(page.locator("#restore-hidden")).toBeEnabled();
  await page.locator("#restore-hidden").click();
  await expect(page.locator("#restore-hidden")).toBeDisabled();
});

test("HLS playback uses the pinned browser library and really advances", async ({
  page,
  browserName,
}) => {
  test.skip(
    browserName === "webkit",
    "Linux WebKit lacks the platform HLS decoder; native iOS strategy is unit-tested and MP4 is exercised on WebKit.",
  );
  const fs = require("node:fs");
  const path = require("node:path");
  const fixture = path.join(__dirname, "../fixtures/hls");
  await page.route(hlsChannel.host, (route) => {
    const name = new URL(route.request().url()).pathname.split("/").pop();
    route.fulfill({
      status: 200,
      contentType: name.endsWith(".m3u8")
        ? "application/vnd.apple.mpegurl"
        : "video/mp2t",
      headers: { "access-control-allow-origin": "*" },
      body: fs.readFileSync(
        path.join(fixture, name.endsWith(".m3u8") ? "index.m3u8" : name),
      ),
    });
  });
  await page.goto("/");
  await expect(page.locator(".category-card").first()).toBeVisible();
  await page.locator("#channel-search").fill(hlsChannel.name);
  await expect(page.locator(".channel-open").first()).toBeVisible();
  await page.locator(".channel-open").first().click();
  await expect
    .poll(() => page.locator("video").evaluate((v) => v.currentTime))
    .toBeGreaterThan(0.5);
  await expect(page.locator("#player-error")).toBeHidden();
  await page.locator("#player-close").click();
});

test("failed refresh keeps the last usable library and personal shelves", async ({
  browser,
}) => {
  // Service-worker-originated no-store refreshes bypass page routing in
  // Chromium. This test deliberately disables the worker to inject the outage;
  // the separate offline test exercises the real worker and caches.
  const context = await browser.newContext({ serviceWorkers: "block" });
  const page = await context.newPage();
  await page.goto("http://127.0.0.1:4173/");
  await expect(page.locator(".category-card")).toHaveCount(groupCount);
  await page.route(/\/data\/meta\.json(?:\?.*)?$/, (route) =>
    route.fulfill({ status: 503, body: "Unavailable" }),
  );
  await page.getByRole("tab", { name: "Settings", exact: true }).click();
  await page.locator("#force-refresh").click();
  await expect(page.locator("#settings-body")).toContainText("503");
  await page.getByRole("tab", { name: "Channels", exact: true }).click();
  await expect(page.locator(".category-card")).toHaveCount(groupCount);
  await context.close();
});

test("blocked browser storage does not prevent watching the library", async ({
  page,
}) => {
  await page.addInitScript(() => {
    Object.defineProperty(window, "localStorage", {
      get() {
        throw new DOMException("Blocked", "SecurityError");
      },
    });
  });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto("/");
  await expect(page.locator(".category-card")).toHaveCount(groupCount);
  await page.locator('[data-category="News"]').click();
  await expect(page.locator(".channel-card").first()).toBeVisible();
  expect(errors).toEqual([]);
});

test("no-JavaScript directory and playlist remain available", async ({
  browser,
}) => {
  const context = await browser.newContext({ javaScriptEnabled: false });
  const page = await context.newPage();
  await page.goto("http://127.0.0.1:4173/directory.html");
  await expect(
    page.getByRole("heading", { name: "PremiumTV · Channel directory" }),
  ).toBeVisible();
  expect(await page.locator("ol li").count()).toBeGreaterThan(1000);
  await expect(
    page.getByRole("link", { name: "download the M3U playlist" }),
  ).toHaveAttribute("href", "data/PremiumTV.m3u");
  await context.close();
});

test("repository-subpath deployment keeps assets and service worker scoped", async ({
  page,
}) => {
  const http = require("node:http");
  const proxy = http.createServer((req, res) => {
    const prefix = "/PremiumTV/web";
    if (!req.url.startsWith(prefix + "/")) {
      res.writeHead(404);
      res.end();
      return;
    }
    const upstream = http.request(
      {
        hostname: "127.0.0.1",
        port: 4173,
        path: req.url.slice(prefix.length),
        method: req.method,
        headers: req.headers,
      },
      (response) => {
        res.writeHead(response.statusCode, response.headers);
        response.pipe(res);
      },
    );
    upstream.on("error", () => {
      res.writeHead(502);
      res.end();
    });
    req.pipe(upstream);
  });
  await new Promise((resolve) => proxy.listen(0, "127.0.0.1", resolve));
  try {
    await page.goto(`http://127.0.0.1:${proxy.address().port}/PremiumTV/web/`);
    await expect(page.locator(".category-card")).toHaveCount(groupCount);
    await page.evaluate(() => navigator.serviceWorker.ready);
    const scope = await page.evaluate(
      () => navigator.serviceWorker.controller?.scriptURL || "",
    );
    expect(scope).toContain("/PremiumTV/web/sw.js");
  } finally {
    await new Promise((resolve) => proxy.close(resolve));
  }
});

test("official viewing options remain separate from playable feeds", async ({ page }) => {
  await page.goto("/");
  const channels = page.locator("#channel-provider-options");
  await channels.locator("summary").click();
  await expect(channels).toContainText("not in the PremiumTV player");
  await expect(channels.getByRole("link", { name: /WNEP/ })).toHaveAttribute("href", "https://www.wnep.com/watch");
  await expect(channels.getByRole("link", { name: /WNEP/ })).toHaveAttribute("rel", "noopener noreferrer");
  await page.getByRole("tab", { name: "Live events", exact: true }).click();
  const sports = page.locator("#event-provider-options");
  await sports.locator("summary").click();
  await expect(sports).toContainText("not verified feeds or backups");
  await expect(sports.getByRole("link", { name: /NBA League Pass/ })).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
});
