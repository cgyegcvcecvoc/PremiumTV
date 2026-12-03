"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { test, expect } = require("@playwright/test");

/*
 * tests/test_release_1134.py can only assert that app.css still says
 * `contain-intrinsic-size: auto 108px`; nothing there can tell whether 108px
 * still describes the card the renderer builds. This boots the real renderer -
 * its own index.html, app.css and app.js - behind a small bridge stub and
 * compares the height each off-screen card or guide row reserves with the
 * height it takes once its contents are rendered.
 *
 * 108/61/72 are inner estimates, so 12px padding and a 1px border reserve
 * 134/87/98. The app has already laid its cards out, and `auto` has remembered
 * their real height by now, so each probe clones the renderer's own node into an
 * off-screen host: a fresh clone has no remembered size and its first rect has
 * to come from the estimate, exactly like a card the viewer has not scrolled to.
 *
 * The numbers are a Chromium contract - the app ships in Electron - so the
 * phone projects, WebKit's included, skip this spec.
 */

// The padding and border `contain-intrinsic-size` does not include.
const BOX = 26;
// Rendered heights land 3-4px short of the estimates here (131/134, 83/87,
// 94/98). The exact check above owns the estimates; this one absorbs font and
// line-height drift, with 2px to spare.
const TOLERANCE = 6;

const RENDERER = path.join(__dirname, "../../../macos/app/src/renderer");
const ORIGIN = "http://premiumtv.test";
// Long enough that a card name fills its two-line clamp and a guide row wraps.
const LONG_TITLE =
  "International News and Current Affairs from the Worldwide Bureau, with reports from every region and a full round-up of the day's events";

const CARD = {
  name: "channel card",
  selector: "#channels-grid .card:has(.card-now:not(.live))",
  estimate: 108,
};
const ROW = {
  name: "guide row",
  selector: "#guide-list .guide-row:not(.has-now)",
  estimate: 61,
};
const ROW_NOW = {
  name: "guide row with a live progress bar",
  selector: "#guide-list .guide-row.has-now",
  estimate: 72,
};

/*
 * One channel with something on now and one with only a future listing: between
 * them they produce all four nodes under test - a live card, a card that says
 * nothing is listed, a `has-now` guide row and a plain one. The grid sizes its
 * columns, so two channels sit at the same width as a full library.
 */
function library() {
  const now = Math.floor(Date.now() / 1000);
  const channels = [];
  const programmes = [];
  for (let index = 0; index < 2; index += 1) {
    const live = index === 0;
    const id = `height-probe-${index}`;
    channels.push({
      id,
      name: `News ${index + 1} — ${LONG_TITLE}`,
      group: "News",
      url: `https://example.invalid/${id}.m3u8`,
      country: "USA",
    });
    if (live) {
      programmes.push({ c: id, s: now - 1800, e: now + 1800, t: "News Hour" });
    }
    programmes.push({ c: id, s: now + 1800, e: now + 5400, t: LONG_TITLE });
  }
  return {
    state: { phase: "ready", message: "Library ready" },
    info: {},
    library: {
      channels,
      groups: [{ name: "News", count: 2 }],
      programmes,
      meta: {},
    },
  };
}

test.beforeEach(async ({ page }) => {
  const data = library();
  // The renderer's own files, served from disk: this is the real app rather
  // than a stand-in for it.
  await page.route(`${ORIGIN}/**`, (route) => {
    const { pathname } = new URL(route.request().url());
    if (pathname.startsWith("/vendor/")) {
      // hls.js and mpegts.js arrive when the .app is packaged; nothing on the
      // path under test plays a stream.
      return route.fulfill({
        status: 200,
        contentType: "application/javascript",
        body: "",
      });
    }
    const file = path.join(
      RENDERER,
      pathname === "/" ? "index.html" : pathname.slice(1),
    );
    if (!fs.existsSync(file)) return route.fulfill({ status: 404, body: "" });
    const contentType = file.endsWith(".html")
      ? "text/html"
      : file.endsWith(".css")
        ? "text/css"
        : "application/javascript";
    return route.fulfill({
      status: 200,
      contentType,
      body: fs.readFileSync(file),
    });
  });

  await page.addInitScript((snapshot) => {
    // Answer the setup and location questions once, so neither overlay covers
    // the grid the probe clicks through.
    window.localStorage.setItem(
      "premiumtv.setup.v1",
      JSON.stringify({ name: "Height probe" }),
    );
    window.localStorage.setItem("premiumtv.local.asked.v1", "1");
    // Only the bridge calls on the boot and render path; the renderer guards
    // every other one with `typeof`.
    window.premiumtv = {
      getSnapshot: () => Promise.resolve(snapshot),
      getAppInfo: () => Promise.resolve({ version: "1.1.34" }),
      onState() {},
      onInfo() {},
      onProgress() {},
      onSelectTab() {},
    };
  }, data);
});

/*
 * Reads each probe's height twice: as the browser reserves it off-screen, then
 * with `content-visibility` turned off so its contents render.
 */
async function measure(page, probes) {
  return page.evaluate(async (specs) => {
    // Let the renderer finish laying out the cards it just built.
    await new Promise((resolve) =>
      requestAnimationFrame(() => requestAnimationFrame(resolve)),
    );
    return specs.map(({ selector }) => {
      const source = document.querySelector(selector);
      if (!source) throw new Error(`the renderer rendered no ${selector}`);
      const host = document.createElement("div");
      host.style.cssText = `position:absolute;left:0;top:${innerHeight + 3000}px;width:${source.getBoundingClientRect().width}px;`;
      const clone = source.cloneNode(true);
      host.append(clone);
      document.body.append(host);
      // Read the computed style now: it is live, and the clone is detached below.
      const contentVisibility = getComputedStyle(clone).contentVisibility;
      const reserved = clone.getBoundingClientRect().height;
      // Override only for the measurement: this renders the skipped contents.
      clone.style.contentVisibility = "visible";
      const rendered = clone.getBoundingClientRect().height;
      host.remove();
      return { contentVisibility, reserved, rendered };
    });
  }, probes);
}

function expectReserved(probe, { contentVisibility, reserved, rendered }) {
  expect(contentVisibility, `${probe.name} is skipped off-screen`).toBe("auto");
  expect(
    Math.round(reserved),
    `${probe.name} reserves its ${probe.estimate}px estimate plus ${BOX}px of padding and border`,
  ).toBe(probe.estimate + BOX);
  expect(
    Math.abs(reserved - rendered),
    `${probe.name} reserves ${reserved}px but renders ${rendered}px`,
  ).toBeLessThanOrEqual(TOLERANCE);
}

test("macOS renderer reserves the real card and guide-row heights", async ({
  page,
  isMobile,
}) => {
  test.skip(
    isMobile,
    "the height contract is a CSS contract, not a device matrix",
  );
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto(`${ORIGIN}/index.html`);
  await expect(page.locator("#splash")).toHaveClass(/done/, {
    timeout: 15000,
  });

  // Measure the card while the Channels tab is showing: the clone copies the
  // grid's column width, and a card cloned from the hidden grid has none, wraps
  // every word and measures 146px.
  await page.locator("#channels-grid .category-tile").first().click();
  await expect(page.locator(CARD.selector).first()).toBeVisible();
  const [card] = await measure(page, [CARD]);
  expectReserved(CARD, card);

  await page.locator('[data-tab="guide"]').click();
  await expect(page.locator(ROW_NOW.selector).first()).toBeVisible();
  const [row, rowNow] = await measure(page, [ROW, ROW_NOW]);
  expectReserved(ROW, row);
  expectReserved(ROW_NOW, rowNow);
});
