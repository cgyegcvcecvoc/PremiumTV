"use strict";
/**
 * Side player (docked player) click contract — 1.1.39.
 *
 * The docked picture was the one click that did nothing: the connection
 * overlay covered the stage without `pointer-events: none`, so every tap
 * aimed at the picture died on the overlay, and no handler grew the player
 * behind it (Android and macOS both expand on a picture click). These tests
 * pin the whole contract in one pass, on both input modes the config runs
 * (mouse in chromium, tap in iphone): the picture click grows the docked
 * player, a channel card still changes the channel while the dock holds it,
 * Enter on a card still switches, and the switch survives a resize.
 */
const { test, expect } = require("@playwright/test");

test.beforeEach(async ({ page }) => {
  await page.route(/^https?:\/\/(?!127\.0\.0\.1)/, (route) => route.abort());
  await page.goto("/");
  // The real play() waits for playback events no feed will send in tests;
  // stub just that method (same pattern as app.spec.cjs) so the connection
  // overlay stays up — the exact state the picture click used to die in.
  await page.evaluate(() => {
    window.PremiumPlayer.play = () => {};
  });
});

/**
 * Finds a channel card the dock does not cover, scrolling it into the free
 * band (on a phone the dock floats over the grid's middle, so a card must
 * be scrolled above it). Verifies with elementFromPoint that the card would
 * really take the click, then clicks at those exact coordinates so nothing
 * re-scrolls the layout underneath. Returns the card index or null.
 */
async function pickAndClickCard(page, currentName) {
  const cards = page.locator(".channel-open");
  const count = await cards.count();
  // The whole docked box (top line + picture + info bar), not just the
  // stage: on a phone the top line floats above the picture too.
  const stageTop = await page
    .locator("#player")
    .evaluate((el) => el.getBoundingClientRect().top);
  for (let i = 0; i < count; i++) {
    const label = (await cards.nth(i).textContent()) || "";
    if (label.includes(currentName)) continue;
    await cards.nth(i).evaluate((el, top) => {
      const b = el.getBoundingClientRect();
      const want = b.top + window.scrollY + b.height / 2 - (top - 12);
      // instant: the stylesheet sets scroll-behavior: smooth, and a smooth
      // scroll is still in flight when the hit test below would run.
      window.scrollTo({ top: Math.max(0, want), behavior: "instant" });
    }, stageTop);
    const box = await cards.nth(i).boundingBox();
    if (!box) continue;
    const x = box.x + box.width / 2;
    const y = box.y + box.height / 2;
    const takes = await page.evaluate(
      ([px, py]) => {
        const el = document.elementFromPoint(px, py);
        return !!el && !!el.closest(".channel-open");
      },
      [x, y],
    );
    if (takes) {
      await page.mouse.click(x, y);
      return i;
    }
  }
  return null;
}

test("side player: picture click grows the docked player", async ({ page }) => {
  await page.locator('[data-category="News"]').click();
  await page.locator(".channel-open").first().click();

  // A channel opens docked, and the connection overlay sits over the
  // picture — the exact state where the click used to die.
  await expect(page.locator("#player")).toHaveClass(/mini/);
  await expect(page.locator("#player-loading")).toBeVisible();

  // The overlay must let the click through: devtools' "what receives this"
  // answer is the picture, not the informational spinner.
  await expect
    .poll(() =>
      page
        .locator("#player-loading")
        .evaluate((el) => getComputedStyle(el).pointerEvents),
    )
    .toBe("none");

  // One click on the picture grows the player (Android/macOS parity).
  await page.locator("#player-stage").click();
  await expect(page.locator("#player")).toHaveClass(/expanded/);
  await expect(page.locator("#player")).not.toHaveClass(/mini/);

  // And the dock comes back, so browsing can resume.
  await page.locator("#player-minimize").click();
  await expect(page.locator("#player")).toHaveClass(/mini/);
});

test("side player: a channel card still changes the channel while docked", async ({ page }) => {
  await page.locator('[data-category="News"]').click();
  await page.locator(".channel-open").first().click();
  await expect(page.locator("#player")).toHaveClass(/mini/);
  const first = (await page.locator("#player-name").textContent()).trim();

  const target = await pickAndClickCard(page, first);
  expect(target, "a card outside the dock's footprint").not.toBeNull();
  await expect
    .poll(() => page.locator("#player-name").textContent())
    .not.toContain(first);
  await expect(page.locator("#player")).toHaveClass(/mini/);
});

test("side player: Enter on a card and a click after resize still switch", async ({ page }) => {
  await page.locator('[data-category="News"]').click();
  await page.locator(".channel-open").first().click();
  await expect(page.locator("#player")).toHaveClass(/mini/);
  const first = (await page.locator("#player-name").textContent()).trim();

  // Keyboard: focus reaches a card and Enter switches, dock still up.
  // Focus does not need a hit target, so no scroll dance is required here.
  const cards = page.locator(".channel-open");
  const count = await cards.count();
  let keyboardTarget = null;
  for (let i = 0; i < count; i++) {
    const label = (await cards.nth(i).textContent()) || "";
    if (!label.includes(first)) {
      keyboardTarget = i;
      break;
    }
  }
  expect(keyboardTarget, "another card to focus").not.toBeNull();
  await cards.nth(keyboardTarget).focus();
  await page.keyboard.press("Enter");
  await expect
    .poll(() => page.locator("#player-name").textContent())
    .not.toContain(first);

  // Resize: the layout reflows, the dock keeps its shape, clicks still land.
  const before = (await page.locator("#player-name").textContent()).trim();
  await page.setViewportSize({ width: 700, height: 800 });
  await page.waitForTimeout(300);
  const target = await pickAndClickCard(page, before);
  expect(target, "a card outside the dock after resize").not.toBeNull();
  await expect
    .poll(() => page.locator("#player-name").textContent())
    .not.toContain(before);
});
