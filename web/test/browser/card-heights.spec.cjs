"use strict";
const { test, expect } = require("@playwright/test");

/*
 * These are the checks the string tests could not make. Two releases in a row
 * shipped a `contain-intrinsic-size` estimate that was wrong by tens of pixels
 * (one described three cards with a single value; the next forgot that the
 * property reserves an inner size, so padding and border are added on top).
 * The fixture below uses the real card markup and the built stylesheet, then
 * compares the height the browser reserves while the card is off-screen with
 * the height it takes once its contents are rendered.
 */

const WIDTHS = [360, 700, 1000, 1400];

test.beforeEach(async ({ page }) => {
  // Same rule as the app suite: only same-origin assets, no real providers.
  await page.route("**/*", (route) => {
    const url = new URL(route.request().url());
    return url.hostname === "127.0.0.1" ? route.continue() : route.abort();
  });
});

const fixture = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="/style.css">
<style>body { margin: 0; } .below-fold { height: 2400px; }</style>
</head>
<body>
<main>
  <div class="below-fold"></div>
  <div class="channel-grid">
    <article class="channel-card" id="channel-card">
      <button class="channel-open" type="button">
        <div class="channel-logo"></div>
        <div class="channel-card-text"><h3>Example Channel International Backup Feed</h3><p>News · 1080p</p></div>
      </button>
      <button class="favorite-button" type="button" aria-pressed="false">☆</button>
    </article>
  </div>
  <div class="channel-grid">
    <button class="category-card" id="category-card" type="button">
      <span class="category-art"></span>
      <span class="category-text"><h3>NBC Sports Channels Backups</h3><p>12 channels</p></span>
      <span class="category-arrow" aria-hidden="true">›</span>
    </button>
  </div>
  <div id="guide-grid" class="guide-list">
    <article class="guide-channel" id="guide-card">
      <div class="guide-logo"></div>
      <div class="guide-content">
        <h3>[Cyprus League] Apollon vs Omonia Aradippou (FAWA)</h3>
        <p>Argentina v Bulgaria | Group A | 1986 FIFA World Cup Mexico™ | Full Match Replay</p>
        <p class="guide-next">Next · 10:00 · 2015 ACC Football Championship: North Carolina vs. Clemson</p>
      </div>
      <span class="guide-time">09:00 – 10:00</span>
      <button class="button quiet small" type="button">▶ Watch</button>
    </article>
    <article class="guide-channel has-now" id="guide-now-card">
      <div class="guide-logo"></div>
      <div class="guide-content">
        <h3>[Cyprus League] Apollon vs Omonia Aradippou (FAWA)</h3>
        <p>Argentina v Bulgaria | Group A | 1986 FIFA World Cup Mexico™ | Full Match Replay</p>
        <div class="guide-progress"><span style="width:50%"></span></div>
        <p class="guide-next">Next · 10:00 · 2015 ACC Football Championship: North Carolina vs. Clemson</p>
      </div>
      <span class="guide-time">09:00 – 10:00</span>
      <button class="button quiet small" type="button">▶ Watch</button>
    </article>
  </div>
</main>
</body>
</html>`;

async function openFixture(page) {
  // Keep a same-origin document so "/style.css" resolves to the built app CSS.
  await page.goto("/healthz");
  await page.setContent(fixture, { waitUntil: "load" });
  // Let the rendering pipeline perform its first off-screen skip.
  await page.evaluate(
    () => new Promise((resolve) => requestAnimationFrame(() =>
      requestAnimationFrame(() => setTimeout(resolve, 50)))),
  );
}

async function heights(page, selector) {
  return page.evaluate((sel) => {
    const card = document.querySelector(sel);
    if (!card) throw new Error(`fixture is missing ${sel}`);
    const style = getComputedStyle(card);
    const placeholder = card.getBoundingClientRect().height;
    // Override only for the measurement: this renders the skipped contents.
    card.style.contentVisibility = "visible";
    const real = card.getBoundingClientRect().height;
    card.style.contentVisibility = "";
    return {
      placeholder,
      real,
      contentVisibility: style.contentVisibility,
      containIntrinsicSize: style.containIntrinsicSize,
    };
  }, selector);
}

for (const width of WIDTHS) {
  test(`card placeholders match their rendered height at ${width}px`, async ({
    page,
    isMobile,
  }) => {
    test.skip(isMobile, "the width sweep is a CSS contract, not a device matrix");
    await page.setViewportSize({ width, height: 900 });
    await openFixture(page);

    // Report every mismatched card in one run instead of stopping at the first,
    // so a height correction does not cost one CI round trip per selector.
    const mismatches = [];
    for (const [name, selector] of [
      ["channel", "#channel-card"],
      ["category", "#category-card"],
      ["guide (no current listing)", "#guide-card"],
      ["guide (live progress bar)", "#guide-now-card"],
    ]) {
      const { placeholder, real, contentVisibility, containIntrinsicSize } =
        await heights(page, selector);
      // Without containment the placeholder is the rendered height and the
      // comparison below would pass without testing anything.
      expect(contentVisibility, `${name} at ${width}px is skipped`).toBe("auto");
      expect(containIntrinsicSize, `${name} at ${width}px has an estimate`).not.toBe("none");
      expect(placeholder, `${name} placeholder at ${width}px`).toBeGreaterThan(0);
      expect(real, `${name} rendered height at ${width}px`).toBeGreaterThan(0);
      // Line-height math is fractional; 3px covers subpixel rounding only.
      if (Math.abs(placeholder - real) > 3) {
        mismatches.push(
          `${name} at ${width}px reserves ${placeholder}px but renders ${real}px`,
        );
      }
    }
    expect(mismatches, mismatches.join("\n")).toEqual([]);
  });
}

test("the loading bar stays visible through 100%", async ({ page }) => {
  await page.goto("/");
  await expect(page.locator(".category-card").first()).toBeVisible();
  // The initial load finished, so a refresh starts from a clean state.
  await expect(page.locator("#library-progress")).toBeHidden();

  await page.getByRole("tab", { name: "Live events", exact: true }).click();
  await page.evaluate(() => {
    const bar = document.getElementById("library-progress");
    window.__progressLog = [];
    window.__paintedHundred = false;
    const record = () =>
      window.__progressLog.push({
        value: bar.getAttribute("aria-valuenow"),
        hidden: bar.hidden,
        width: bar.firstElementChild.style.width,
      });
    new MutationObserver(record).observe(bar, {
      attributes: true,
      attributeFilter: ["aria-valuenow", "hidden"],
    });
    record();
    // Watch frame boundaries for the whole refresh: if 100% is hidden in the
    // same task that wrote it, no frame ever sees it and this stays false.
    const watch = () => {
      if (!bar.hidden && bar.getAttribute("aria-valuenow") === "100") {
        window.__paintedHundred =
          bar.firstElementChild.style.width === "100%" &&
          bar.getBoundingClientRect().height > 0;
      }
      requestAnimationFrame(watch);
    };
    requestAnimationFrame(watch);
  });

  await page.locator("#refresh-events").click();
  await expect(page.locator("#library-progress")).toBeHidden({ timeout: 10000 });

  const { log, paintedHundred } = await page.evaluate(() => ({
    log: window.__progressLog,
    paintedHundred: window.__paintedHundred,
  }));
  expect(paintedHundred, "a painted frame showed the bar at 100%").toBe(true);

  const stages = new Set(
    log.filter((entry) => !entry.hidden).map((entry) => entry.value),
  );
  for (const stage of ["15", "40", "75", "100"]) {
    expect(stages.has(stage), `stage ${stage}% was visible`).toBe(true);
  }
  expect(
    log.some((entry) => entry.value === "100" && entry.width === "100%"),
    "the 100% frame filled the bar",
  ).toBe(true);
});
