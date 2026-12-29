/* PremiumTV Web. Platform-independent UI; the same personal, event, health and
 * category policies as the native renderer are copied unchanged at build time. */
(function () {
  "use strict";

  /* Theme: one attribute on <html>. The first visit follows the operating
   * system, read once here with matchMedia — a component sheet never carries a
   * prefers-color-scheme rule (design/DESIGN.md). After that the viewer's own
   * choice in the header toggle wins and is remembered on this device. */
  (() => {
    const KEY = "premiumtv.theme";
    const root = document.documentElement;
    let stored = null;
    try {
      stored = localStorage.getItem(KEY);
    } catch (error) {
      stored = null;
    }
    const prefersLight =
      typeof window.matchMedia === "function" &&
      window.matchMedia("(prefers-color-scheme: light)").matches;
    let current =
      stored === "light" || stored === "dark" ? stored : prefersLight ? "light" : "dark";
    const paint = () => {
      root.dataset.theme = current;
      const light = current === "light";
      const button = document.getElementById("theme-toggle");
      if (button) {
        button.setAttribute("aria-pressed", light ? "true" : "false");
        button.setAttribute("aria-label", light ? "Use the dark theme" : "Use the light theme");
        button.textContent = light ? "Dark" : "Light";
      }
      const meta = document.querySelector('meta[name="theme-color"]');
      if (meta) {
        const background = getComputedStyle(root).getPropertyValue("--pt-bg").trim();
        if (background) meta.setAttribute("content", background);
      }
    };
    const set = (next) => {
      current = next === "light" ? "light" : "dark";
      try {
        localStorage.setItem(KEY, current);
      } catch (error) {
        /* Storage can be unavailable in private mode; the theme still applies. */
      }
      paint();
    };
    paint();
    const button = document.getElementById("theme-toggle");
    if (button)
      button.addEventListener("click", () => set(current === "light" ? "dark" : "light"));
  })();

(function markChristmasSeason() {
  // 1.1.32: the temporary Christmas look. On from 1 December through
  // 6 January (viewer's local date); every other day of the year this is a
  // single class check and nothing else. Remove this block with the CSS.
  const now = new Date();
  const month = now.getMonth();
  if (month === 11 || (month === 0 && now.getDate() <= 6)) {
    // The skin itself is token-derived in style.css; the theme module owns
    // theme-color, so the seasonal look still follows the light/dark choice.
    document.documentElement.classList.add('christmas');
  }
})();
  const $ = (id) => document.getElementById(id);
  const store = window.PremiumStore,
    personal = window.PremiumPersonal,
    health = window.PremiumHealth;
  const live = window.PremiumLive,
    icons = window.PremiumIcons,
    player = window.PremiumPlayer;
  // Relay discovery (relay-client.js). Absent in an older deploy, in which case
  // the browser keeps its previous, relay-free behaviour.
  const relay = window.PremiumRelay || null;
  const recovery = window.PremiumRecovery || null;
  let relayConfig = false;
  let relayRescues = 0;
  // Every attempt already spent on the current channel, so a feed that failed
  // direct and through the relay is not tried in a loop.
  let attempted = new Set();
  // Bounded in-place reconnects spent on each feed (shared policy with macOS).
  let feedRetries = new Map();
  // The same market-aware local-channel logic the native apps use, copied in
  // unchanged at build time (shared/local-channels.js).
  const local = window.PremiumLocalChannels;
  // 1.1.43 category order and backup folding, shared with the desktop app.
  const categories = window.PremiumCategories;
  // The Live Events clock, shared with the desktop apps (shared/live-clock.js).
  const liveClock = window.PremiumLiveClock;
  const P = personal,
    S = store;
  const state = {
    tab: "channels",
    category: "",
    shelf: "",
    query: "",
    sort: "published",
    channelSort: "published",
    limit: 60,
    guideLimit: 40,
    guideLayout: "list",
    guideCategory: "",
    guideQuery: "",
    refreshing: false,
  };
  let library = {
    meta: {},
    channels: [],
    groups: [],
    programmes: [],
    guideLoading: false,
    guideError: "",
  };
  // Local stations are resolved from the bundled directory against an answer
  // this browser stored; nothing about the viewer is sent anywhere.
  let clockZone = liveClock ? liveClock.loadChoice(S.storage) : "";
  let clockWidget = null;
  let localDirectory = null,
    localSelection = local ? local.load(S.storage) : null,
    localNotice = "",
    localLocating = false;
  let events = [],
    eventIndex = new Map(),
    programmeIndex = new Map(),
    // 1.1.35: the searchable text of every channel, folded once per library
    // load instead of once per channel per keystroke (see S.searchIndex).
    channelSearch = S.searchIndex([]);
  let favorites = P.load(S.storage, P.FAVORITES_KEY),
    recents = P.load(S.storage, P.RECENTS_KEY);
  let dead = health.load(S.storage),
    queue = [],
    serverIndex = 0,
    current = null,
    playerSerial = 0,
    // True only while an iframe owns the stage (live-TV backup embeds): the
    // transport, the "Open original" target and the report url all follow the
    // surface actually on screen, not merely a channel that has an embed.
    embedActive = false;
  let expanded = false,
    lastProgressSave = 0,
    sleepDeadline = Number(S.read(S.KEYS.sleep, 0)) || 0;
  let lastRefresh = 0,
    lastRefreshMessage = "Using the published web library.",
    bugReport = null,
    installPrompt = null;
  let toastTimer,
    searchTimer,
    guidePromise = null,
    sharedOpened = false,
    renderToken = 0;
  const collator = new Intl.Collator(undefined, {
    numeric: true,
    sensitivity: "base",
  });
  const esc = (value) =>
    String(value == null ? "" : value).replace(
      /[&<>"']/g,
      (c) =>
        ({
          "&": "&amp;",
          "<": "&lt;",
          ">": "&gt;",
          '"': "&quot;",
          "'": "&#39;",
        })[c],
    );
  const clock = (seconds) =>
    new Date(seconds * 1000).toLocaleTimeString([], {
      hour: "numeric",
      minute: "2-digit",
    });
  const number = (value) => Number(value || 0).toLocaleString();
  const mediaClock = (value) => {
    if (!Number.isFinite(value) || value < 0) return "0:00";
    const s = Math.floor(value);
    return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
  };
  const icon = (name, cls) => {
    const node = document.createElement("span");
    node.innerHTML = icons.svgForGroup(name, cls || "ph-icon");
    return node.firstElementChild.outerHTML;
  };
  function initializeIcons() {
    const paths = {
      settings:
        '<path d="M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM9 3h6l.7 3 2.8 1.5 2.5 2v5l-2.5 2-2.8 1.5-.7 3H9l-.7-3-2.8-1.5-2.5-2v-5l2.5-2L8.3 6z"/>',
      search: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
      clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
      info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7v1"/>',
    };
    document.querySelectorAll("[data-icon]").forEach((el) => {
      const name = el.dataset.icon;
      el.innerHTML = paths[name]
        ? `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${paths[name]}</svg>`
        : icons.svgForGroup(name);
    });
  }
  function toast(message) {
    clearTimeout(toastTimer);
    $("toast").textContent = message;
    $("toast").hidden = false;
    toastTimer = setTimeout(() => {
      $("toast").hidden = true;
    }, 4500);
  }
  // 1.1.33: the bar belongs to every library load, not just the first one.
  // 1.1.32 hid it after the first success and never un-hid it, so Refresh
  // advanced an invisible bar; it also hid the element in the same frame as
  // the 100% update, so the completion stage never painted. It now appears on
  // every load and stays for one transition after reaching 100%.
  let progressHideTimer;
  function progress(percent, label) {
    const bar = $("library-progress");
    if (!bar) return;
    clearTimeout(progressHideTimer);
    bar.hidden = false;
    bar.setAttribute("aria-valuenow", String(percent));
    bar.firstElementChild.style.width = percent + "%";
    $("connection-status").textContent = label;
  }
  function finishProgress(label) {
    progress(100, label);
    const bar = $("library-progress");
    if (!bar) return;
    clearTimeout(progressHideTimer);
    progressHideTimer = setTimeout(() => {
      bar.hidden = true;
      bar.firstElementChild.style.width = "0%";
    }, 420);
  }
  function abandonProgress() {
    clearTimeout(progressHideTimer);
    const bar = $("library-progress");
    if (!bar) return;
    bar.hidden = true;
    bar.firstElementChild.style.width = "0%";
  }
  async function json(path, force) {
    const response = await fetch(path, {
      cache: force ? "no-store" : "default",
      credentials: "same-origin",
    });
    if (!response.ok)
      throw new Error(`Library request failed (${response.status})`);
    return response.json();
  }
  async function loadLibrary(force) {
    if (state.refreshing) return;
    state.refreshing = true;
    renderSettings();
    try {
      // Stage-based splash: the bar tracks real stages (meta, channels+groups,
      // guide) instead of sitting at ten per cent until the library lands.
      progress(15, "Reading your library…");
      const meta = await json("data/meta.json", force);
      progress(40, "Loading channels…");
      const version = "?v=" + encodeURIComponent(meta.build_id || "");
      const [channels, groups] = await Promise.all([
        json("data/channels.json" + version, force),
        json("data/groups.json" + version, force),
      ]);
      progress(75, "Opening your channels…");
      // The local-channel directory is optional: an older deploy without it
      // simply has no local shelf, it does not fail the library load.
      localDirectory = await json("data/local-channels.json" + version, force).catch(
        () => null,
      );
      S.validateLibrary(meta, channels, groups);
      // Publish the pair together only after both pass validation.
      library = {
        meta,
        channels,
        groups,
        programmes: [],
        guideLoading: false,
        guideError: "",
      };
      programmeIndex = new Map();
      channelSearch = S.searchIndex(channels);
      guidePromise = null;
      bugReport = null;
      recents = P.resolve(recents, channels).map(P.keyFor);
      rebuildEvents();
      renderCategories();
      renderGuideControls();
      $("channels-subtitle").textContent =
        `${number(channels.length)} channel feeds · ${groups.length} categories · Your favorites, guide and classics, without an install.`;
      $("footer-version").textContent = "· " + meta.web_version;
      finishProgress(navigator.onLine ? "Library ready" : "Offline library");
      lastRefresh = Date.now();
      lastRefreshMessage = `Web library loaded: ${number(channels.length)} feeds, ${groups.length} categories.`;
      if (force) toast("Library refreshed. Your favorites are kept.");
      ensureGuide().catch(() => {});
      openSharedChannel();
    } catch (error) {
      lastRefreshMessage =
        error.message + " The previous usable library is kept.";
      $("connection-status").textContent = library.channels.length
        ? "Using cached library"
        : "Library unavailable";
      abandonProgress();
      if (!library.channels.length) {
        $("channels-subtitle").textContent = "The library could not load.";
        $("channel-grid").innerHTML =
          `<div class="empty-state"><h2>Let’s try that again.</h2><p>${esc(error.message)} Check your connection, or use the basic directory below.</p><button class="button primary" data-retry-library>Retry library</button> <a class="button quiet" href="directory.html">Channel directory</a></div>`;
      }
      if (force) toast(lastRefreshMessage);
    } finally {
      state.refreshing = false;
      renderSettings();
      if (current) renderPlayerMeta();
    }
  }
  function scheduleMap(doc) {
    const map = {};
    ((doc && doc.games) || []).forEach((game) => {
      const seconds = Date.parse(game.kickoff_utc || "") / 1000;
      if (game.key && Number.isFinite(seconds)) map[game.key] = seconds;
    });
    return map;
  }
  function setEvents(scheduleDoc) {
    // 1.1.43: every scheduled fixture, including one the publish gate refused
    // (listed as "stream offline" instead of being dropped from the tab).
    events = live.buildSchedule(library.channels, scheduleDoc || {});
    eventIndex = new Map();
    events.forEach((event) =>
      event.servers.forEach((server) => eventIndex.set(server.url, event)),
    );
    const sections = live.buildSections(library.channels, scheduleMap(scheduleDoc));
    $("live-subtitle").textContent =
      `${events.length} matchups · ${sections.length} sports · ${events.reduce((n, e) => n + e.servers.length, 0)} listed feeds`;
    $("live-empty").hidden = events.length > 0;
    if (state.tab === "live") renderLive();
  }
  function rebuildEvents() {
    // Event extras are lazy; until they arrive, grouping works without them.
    setEvents(library.meta.live_schedule);
    json("data/events.json?v=" + library.meta.build_id)
      .then((doc) => {
        library.meta.live_schedule = doc.live_schedule;
        library.meta.team_logos = doc.team_logos;
        setEvents(doc.live_schedule);
      })
      .catch(() => {});
  }
  async function ensureGuide(force) {
    if (guidePromise && !force) return guidePromise;
    if (!library.meta.build_id) return;
    const build = library.meta.build_id;
    library.guideLoading = true;
    library.guideError = "";
    if (state.tab === "guide") renderGuide();
    guidePromise = json("data/epg.json?v=" + build, force)
      .then((rows) => {
        if (library.meta.build_id !== build) return;
        if (!Array.isArray(rows))
          throw new Error("The guide is not a valid programme list.");
        library.programmes = rows;
        programmeIndex = new Map();
        rows.forEach((p) => {
          if (!programmeIndex.has(p.c)) programmeIndex.set(p.c, []);
          programmeIndex.get(p.c).push(p);
        });
        library.guideLoading = false;
        if (state.tab === "guide") renderGuide();
        if (state.tab === "channels" && state.category) renderChannels();
        if (current) renderPlayerMeta();
      })
      .catch((error) => {
        if (library.meta.build_id !== build) return;
        library.guideLoading = false;
        library.guideError =
          "Listings are unavailable. Channels and playback are still usable.";
        if (state.tab === "guide") renderGuide();
        guidePromise = null;
      });
    return guidePromise;
  }
  function listings(channel) {
    return programmeIndex.get(channel.id) || [];
  }
  function onNow(channel, at) {
    const rows = listings(channel);
    return rows.find((p) => p.s <= at && p.e > at) || null;
  }
  function nextShow(channel, at) {
    return listings(channel).find((p) => p.s > at) || null;
  }
  // 1.1.38: the library filter result is kept until the library or the dead-feed
  // set is replaced. renderChannels() calls this on every keystroke, tab switch
  // and sort, and filtering ~20,000 channels each time was work that always
  // produced the same list. Both inputs are replaced, never mutated in place
  // (loadLibrary assigns a new library, health.* returns a new Set), so holding
  // the references is enough to know the answer is still current.
  let availableCache = { channels: null, dead: null, categories: null, list: [] };
  function available() {
    if (
      availableCache.channels === library.channels &&
      availableCache.dead === dead &&
      availableCache.categories === categories
    )
      return availableCache.list;
    const healthy = health.filterChannels(library.channels, dead);
    // 1.1.43: a backup feed is a server of its primary channel, not a row.
    const list = categories ? categories.primaryChannels(healthy) : healthy;
    availableCache = { channels: library.channels, dead, list };
    return list;
  }
  function setTab(tab, updateHash) {
    if (!["channels", "live", "guide", "settings"].includes(tab))
      tab = "channels";
    state.tab = tab;
    document.querySelectorAll(".view").forEach((el) => {
      el.hidden = el.id !== "view-" + tab;
    });
    document.querySelectorAll("[data-tab]").forEach((el) => {
      const selected = el.dataset.tab === tab;
      el.setAttribute("aria-selected", String(selected));
      el.tabIndex = selected ? 0 : -1;
    });
    document
      .querySelectorAll("[data-shelf]")
      .forEach((el) =>
        el.classList.toggle(
          "active",
          tab === "channels" && el.dataset.shelf === state.shelf,
        ),
      );
    if (tab === "channels") renderChannels();
    if (tab === "live") renderLive();
    if (tab === "guide") {
      ensureGuide();
      renderGuide();
    }
    if (tab === "settings") renderSettings();
    if (updateHash !== false) {
      // A tab is a real destination: Back and Forward move between them instead
      // of leaving the browser on whichever page happened to be open first.
      const hash = "#" + tab;
      if (location.hash !== hash) {
        try {
          history.pushState(null, "", hash);
        } catch (_) {}
      }
      // A new section starts at its own heading, not halfway down the last one.
      window.scrollTo(0, 0);
    }
  }
  function renderCategories() {
    renderChannels();
  }
  function channelMarkup(channel) {
    const key = P.keyFor(channel),
      favorite = P.isFavorite(favorites, key),
      now = onNow(channel, Date.now() / 1000);
    const logo = /^https:\/\//i.test(channel.logo || "") ? channel.logo : "";
    const quality = (channel.name.match(/\((\d{3,4}p)\)/) || [])[1] || "";
    return `<article class="channel-card${current && current.url === channel.url ? " playing" : ""}"><button class="channel-open" data-channel="${esc(key)}" aria-label="Watch ${esc(channel.name)}"><div class="channel-logo">${icon(channel.group)}${logo ? `<img src="${esc(logo)}" alt="" loading="lazy" referrerpolicy="no-referrer">` : ""}${quality ? `<span class="quality">${esc(quality)}</span>` : ""}</div><div class="channel-card-text"><h3>${esc(channel.name)}</h3><p>${esc(now ? now.t : channel.group || "Live channel")}</p></div></button><button class="favorite-button" data-favorite="${esc(key)}" aria-label="${favorite ? "Remove" : "Add"} ${esc(channel.name)} ${favorite ? "from" : "to"} favorites" aria-pressed="${favorite}">${favorite ? "★" : "☆"}</button></article>`;
  }
  // --------------------------------------------------------------- local ----
  function localStations() {
    if (!local || !localDirectory) return [];
    return local.channelsFor(available(), localDirectory, localSelection);
  }
  function localSummary() {
    if (!local) return "Local channels are not available in this build.";
    if (!localDirectory)
      return "This deploy does not include the local-channel directory yet.";
    if (localNotice) return localNotice;
    return local.summary(localDirectory, localSelection);
  }
  function fillSelect(select, placeholder, options, value) {
    if (!select) return;
    select.innerHTML =
      `<option value="">${esc(placeholder)}</option>` +
      options
        .map(
          (option) =>
            `<option value="${esc(option.value)}"${option.value === value ? " selected" : ""}>${esc(option.label)}</option>`,
        )
        .join("");
  }
  function renderLocal() {
    const panel = $("local-panel");
    if (!panel) return;
    panel.hidden = !localDirectory;
    if (!localDirectory) return;
    const selection = local.normalizeSelection(localSelection);
    $("local-summary").textContent = localSummary();
    $("local-clear").hidden = !local.hasSelection(selection);
    const countries = (localDirectory.countries || []).map((row) => ({
      value: row.code,
      label: row.name,
    }));
    fillSelect($("local-country"), "Country", countries, selection.country || "US");
    const states = (localDirectory.states || []).map((row) => ({
      value: row.code,
      label: row.name,
    }));
    fillSelect($("local-state"), "State", states, selection.state);
    const cities = local.cityChoices(localDirectory).map((row) => ({
      value: `${row.city}|${row.state}`,
      label: `${row.city}, ${row.state}`,
    }));
    fillSelect($("local-city"), "City", cities,
      selection.city ? `${selection.city}|${selection.state}` : "");
    $("local-zip").value = selection.zip;
    $("local-locate").textContent = localLocating ? "Locating…" : "Use my location";
    $("local-locate").disabled = localLocating;
    const stations = localStations();
    $("local-stations").innerHTML = stations
      .map(
        (channel) =>
          `<button class="local-station" data-channel="${esc(P.keyFor(channel))}">${esc(channel.name)}<span class="muted">${esc(channel.group || "")}</span></button>`,
      )
      .join("");
  }
  function saveLocal(selection, notice) {
    localSelection = local.normalizeSelection(selection);
    local.save(S.storage, localSelection);
    localNotice = notice || "";
    renderLocal();
  }
  function localFromLocation() {
    if (!navigator.geolocation) {
      toast("This browser cannot share a location. Enter a ZIP code instead.");
      return;
    }
    localLocating = true;
    renderLocal();
    navigator.geolocation.getCurrentPosition(
      (position) => {
        localLocating = false;
        // 1.1.19: the area is every market inside the radius, nearest first.
        // Empty means nothing is published near the fix, and the nearest one is
        // then offered as the far market below - the same two sentences the
        // native apps use.
        const area = local.nearbyMarketsWithDistance(
          position.coords.latitude,
          position.coords.longitude,
          localDirectory,
        );
        const hit = area[0] || local.nearestMarketWithDistance(
          position.coords.latitude,
          position.coords.longitude,
          localDirectory,
        );
        if (!hit) {
          localNotice = "No published local market is near that location. Enter a ZIP code.";
          renderLocal();
          return;
        }
        const market = hit.market;
        // 1.1.18 policy, shared with the native apps: the nearest published
        // market is only "your area" while it is actually near. Farther than
        // that, saving it would claim a viewer in Wilkes-Barre watches
        // Philadelphia stations, so the answer is offered as a note instead.
        if (!local.marketIsNear(hit.distanceKm)) {
          const miles = Math.round(hit.distanceKm * 0.621371);
          localNotice =
            `Nothing is published for your spot — the nearest market is ${market.city}, ` +
            `${market.state}, about ${miles} miles away. Enter a ZIP code or a state.`;
          renderLocal();
          return;
        }
        // A cluster such as Dallas / Fort Worth / Garland is several published
        // markets a fix can be inside at once; the city picker below switches
        // between them, so the notice names the others that are in reach.
        const also = area.length > 1
          ? ` Also nearby: ${area
            .slice(1)
            .map((option) => `${option.market.city}, ${option.market.state}`)
            .join(", ")}.`
          : "";
        saveLocal(
          { country: "US", state: market.state, city: market.city, source: "location" },
          `Nearest published market: ${market.city}, ${market.state}.${also}`,
        );
      },
      () => {
        localLocating = false;
        localNotice =
          "The browser did not share a location — allow it for this site, or enter a ZIP code or a state.";
        renderLocal();
      },
      { timeout: 20000, maximumAge: 600000, enableHighAccuracy: false },
    );
  }
  function renderChannels() {
    const token = ++renderToken;
    let channels = available(),
      groups = library.groups;
    if (state.shelf)
      channels = P.resolve(
        state.shelf === "favorites" ? favorites : recents,
        channels,
      );
    if (state.category)
      channels = channels.filter((c) => c.group === state.category);
    if (state.query)
      channels = channels.filter((c) => channelSearch.matches(c, state.query));
    const browsing = !state.category && !state.shelf && !state.query;
    $("channels-heading").textContent =
      state.shelf === "favorites"
        ? "The channels you come back to."
        : state.shelf === "recent"
          ? "Pick up where you left off."
          : state.category || "Find your next watch.";
    $("channel-section-title").textContent = browsing
      ? "Browse by category"
      : state.shelf === "recent"
        ? "Recently watched"
        : "Channels";
    $("category-context").hidden = !state.category;
    $("category-count").textContent =
      `${channels.length} feeds in this category`;
    $("channel-result-count").textContent = browsing
      ? `${groups.length} categories`
      : `${number(channels.length)} feeds`;
    $("channel-sort").value = browsing ? state.sort : state.channelSort;
    $("channel-sort").querySelector("[value=big]").disabled = !browsing;
    $("channel-sort").querySelector("[value=number]").disabled = browsing;
    $("channel-empty").hidden = browsing
      ? groups.length > 0
      : channels.length > 0;
    $("channel-more").hidden = browsing || channels.length <= state.limit;
    $("channel-grid").setAttribute("aria-busy", "false");
    if (browsing) {
      // 1.1.43 order: All Channels first, Recently Watched pinned second, then
      // every other category A-Z. A "<Category> Backups" playlist is folded
      // into its parent and is never a category of its own.
      const folded = categories
        ? categories.sidebarGroups(groups)
        : S.sortGroups(groups, state.sort);
      const ordered = state.sort === "published" ? folded : S.sortGroups(folded, state.sort);
      const card = (name, count, detail, attributes) =>
        `<button class="category-card" ${attributes}><span class="category-art">${icon(name)}</span><span class="category-text"><h3>${esc(name)}</h3><p>${detail}</p></span><span class="category-arrow" aria-hidden="true">›</span></button>`;
      $("channel-grid").innerHTML = [
        card("All Channels", channels.length, `${number(channels.length)} channels`, 'data-all-channels'),
        card("Recently Watched", recents.length, `${number(recents.length)} recently watched`, 'data-shelf="recent"'),
      ]
        .concat(
          ordered.map((group) =>
            card(
              group.name.replace(/_/g, " "),
              group.count,
              `${number(group.count)} channels`,
              `data-category="${esc(group.name)}"`,
            ),
          ),
        )
        .join("");
    } else {
      const ordered =
        state.shelf === "recent" && state.channelSort === "published"
          ? channels
          : S.sortChannels(
              channels,
              state.channelSort === "big" ? "published" : state.channelSort,
            );
      $("channel-grid").innerHTML = ordered
        .slice(0, state.limit)
        .map(channelMarkup)
        .join("");
      if (channels.length > state.limit)
        $("channel-more").textContent =
          `Load more · ${channels.length - state.limit} remaining`;
    }
    renderLocal();
    $("favorite-count").textContent = favorites.length;
    document
      .querySelectorAll("[data-shelf]")
      .forEach((el) =>
        el.classList.toggle(
          "active",
          state.tab === "channels" && el.dataset.shelf === state.shelf,
        ),
      );
  }
  function chooseCategory(name) {
    state.category = name;
    state.shelf = "";
    state.query = "";
    state.channelSort = "published";
    state.limit = 60;
    $("channel-search").value = "";
    setTab("channels");
    window.scrollTo(0, 0);
  }
  function chooseShelf(shelf) {
    state.shelf = shelf;
    state.category = "";
    state.query = "";
    state.limit = 60;
    $("channel-search").value = "";
    setTab("channels");
    window.scrollTo(0, 0);
  }
  // The saved local market's longitude, the only thing the clock's zone
  // suggestions are measured from. No network call and no IP lookup.
  function clockLongitude() {
    if (!local || !localDirectory) return null;
    const markets = local.marketsFor(localDirectory, localSelection) || [];
    const latitude = Number(markets[0] && markets[0].latitude);
    const longitude = Number(markets[0] && markets[0].longitude);
    if (!Number.isFinite(latitude) || !Number.isFinite(longitude)) return null;
    return { latitude, longitude };
  }

  function ensureLiveClock() {
    if (!liveClock || !window.PremiumLive || !$("live-clock")) return null;
    if (!clockWidget) {
      clockWidget = liveClock.mount($("live-clock"), {
        deviceZone: window.PremiumLive.deviceTimeZone(),
        storage: S.storage,
        getZone: () => clockZone,
        setZone: (zone) => {
          clockZone = zone || "";
          renderLive();
        },
        getLongitude: () => {
          const position = clockLongitude();
          return position ? position.longitude : null;
        },
        getEvents: () => events,
      });
    } else {
      clockWidget.refresh();
    }
    return clockWidget;
  }

  /** One crest: the drawn badge, with the curated logo over it when there is one. */
  function eventCrest(name) {
    const colors = live.crestColorsFor(name);
    const logoDoc = library.meta.team_logos || {};
    const logo = live.teamLogoUrl({ team_logos: logoDoc.logos || logoDoc }, name);
    return `<span class="team-crest" style="background:linear-gradient(145deg,${colors[0]},${colors[1]})">${esc(live.initialsFor(name))}${logo && /^https:\/\//.test(logo) ? `<img class="team-crest-img" src="${esc(logo)}" alt="" loading="lazy" referrerpolicy="no-referrer">` : ""}</span>`;
  }
  /**
   * One event card. A game the gate refused keeps its place on the tab: it is
   * marked "stream offline" and has no play button, because there is nothing
   * to play (1.1.43). It is never dropped.
   */
  function eventMarkup(event) {
    const offline = Boolean(event.offline) || event.servers.length === 0;
    const upcoming = event.phase === "upcoming";
    const teams = live.teamsOf(event.title) || [event.title, ""];
    const when = event.kickoffMs
      ? esc(
          upcoming
            ? "Starts " + live.kickoffDateTime(event.kickoffMs, clockZone) +
                " · in " + live.countdownText((event.kickoffMs - Date.now()) / 1000)
            : "Kickoff " + live.kickoffDateTime(event.kickoffMs, clockZone),
        )
      : "Kickoff time not listed";
    const status = offline
      ? "STREAM OFFLINE"
      : upcoming
        ? "UPCOMING"
        : "LISTED FEED · NOT PRE-CHECKED";
    const action = offline
      ? `<p class="event-offline-note">No working stream right now. This game stays listed.</p>`
      : `<button class="button" data-event="${esc(event.key)}">▶ Try this matchup</button>`;
    return `<article class="event-card${offline ? " offline" : ""}"${offline ? ' aria-disabled="true"' : ""}><div class="event-status${offline ? " offline" : upcoming ? " upcoming" : ""}">${status}</div><div class="event-teams"><div class="team">${eventCrest(teams[0])}<strong>${esc(teams[0])}</strong></div><span class="versus">VS</span><div class="team">${eventCrest(teams[1])}<strong>${esc(teams[1])}</strong></div></div><p class="event-kickoff" data-kickoff="${event.kickoffMs || ""}">${when} · ${event.servers.length} server${event.servers.length === 1 ? "" : "s"}</p>${action}</article>`;
  }
  function renderLive() {
    ensureLiveClock();
    // 1.1.43: "Live Now", then "Upcoming" with the kickoff date and time.
    // Ended games are hidden; a game with no working feed is listed offline.
    const sections = live.eventSections(events, Date.now());
    $("live-empty").hidden = sections.length > 0;
    $("live-grid").innerHTML = sections
      .map(
        (section) =>
          `<section class="event-section"><h2>${esc(section.title)} <span class="muted small">· ${section.events.length}</span></h2><div class="event-grid">${section.events.map(eventMarkup).join("")}</div></section>`,
      )
      .join("");
  }
  function renderGuideControls() {
    $("guide-category").innerHTML =
      '<option value="">All categories</option>' +
      (categories ? categories.sidebarGroups(library.groups) : library.groups)
        .map((g) => `<option value="${esc(g.name)}">${esc(g.name)}</option>`)
        .join("");
  }
  function renderGuide() {
    const at = Date.now() / 1000,
      query = S.normalize(state.guideQuery);
    const channels = available().filter(
      (c) =>
        (!state.guideCategory || c.group === state.guideCategory) &&
        (!query || S.normalize(c.name).includes(query)) &&
        listings(c).some((p) => p.e > at),
    );
    $("guide-subtitle").textContent = library.guideLoading
      ? "Loading the guide in the background…"
      : `${number(library.programmes.length)} listings · ${programmeIndex.size} channels with guide data · Times in your local timezone`;
    $("guide-notice").hidden = !library.guideError && !library.guideLoading;
    $("guide-notice").textContent =
      library.guideError ||
      "Loading real programme listings. You can keep browsing channels.";
    $("guide-empty").hidden = channels.length > 0 || library.guideLoading;
    $("guide-more").hidden = channels.length <= state.guideLimit;
    document
      .querySelectorAll("[data-guide-layout]")
      .forEach((b) =>
        b.setAttribute(
          "aria-pressed",
          String(b.dataset.guideLayout === state.guideLayout),
        ),
      );
    const visible = channels.slice(0, state.guideLimit);
    if (state.guideLayout === "list") {
      $("guide-grid").className = "guide-list";
      $("guide-grid").innerHTML = visible
        .map((channel) => {
          const now = onNow(channel, at),
            next = nextShow(channel, at);
          const pct = now
            ? Math.max(0, Math.min(100, ((at - now.s) / (now.e - now.s)) * 100))
            : 0;
          return `<article class="guide-channel${now ? " has-now" : ""}"><div class="guide-logo">${icon(channel.group)}${/^https:\/\//.test(channel.logo || "") ? `<img src="${esc(channel.logo)}" alt="" loading="lazy" referrerpolicy="no-referrer">` : ""}</div><div class="guide-content"><h3>${esc(channel.name)}</h3><p>${esc(now ? now.t : "No current listing")}</p>${now ? `<div class="guide-progress"><span style="width:${pct}%"></span></div>` : ""}<p class="guide-next">${next ? "Next · " + clock(next.s) + " · " + esc(next.t) : "Nothing next listed"}</p></div><span class="guide-time">${now ? clock(now.s) + " – " + clock(now.e) : ""}</span><div class="guide-actions"><button class="button quiet small" data-channel="${esc(P.keyFor(channel))}" aria-label="Watch ${esc(channel.name)}">▶ Watch</button><button class="button quiet small" data-report="${esc(P.keyFor(channel))}" aria-label="Report a problem with ${esc(channel.name)}">Report problem</button></div></article>`;
        })
        .join("");
    } else {
      const start = Math.floor(at / 1800) * 1800,
        end = start + 6 * 3600,
        width = 900;
      const hours = Array.from(
        { length: 12 },
        (_, i) =>
          `<span style="left:${i * 75}px">${clock(start + i * 1800)}</span>`,
      ).join("");
      $("guide-grid").className = "timeline-scroll";
      $("guide-grid").innerHTML =
        `<div class="timeline-inner"><div class="timeline-header"><div class="timeline-label">Channel / local time</div><div class="timeline-hours">${hours}</div></div>${visible
          .map(
            (channel) =>
              `<div class="timeline-row"><div class="timeline-label"><span class="timeline-channel">${esc(channel.name)}</span><button class="button quiet small" data-report="${esc(P.keyFor(channel))}" aria-label="Report a problem with ${esc(channel.name)}">Report problem</button></div><div class="timeline-track">${listings(
                channel,
              )
                .filter((p) => p.e > start && p.s < end)
                .map(
                  (p) =>
                    `<button class="timeline-program" style="left:${Math.max(0, ((p.s - start) / (end - start)) * width)}px;width:${Math.max(8, ((Math.min(p.e, end) - Math.max(p.s, start)) / (end - start)) * width - 3)}px" data-channel="${esc(P.keyFor(channel))}" title="${esc(p.t + " · " + clock(p.s))}"><strong>${esc(p.t)}</strong><span>${clock(p.s)} · ${Math.round((p.e - p.s) / 60)} min</span></button>`,
                )
                .join("")}</div></div>`,
          )
          .join(
            "",
          )}<div class="timeline-now" style="left:${180 + ((at - start) / (end - start)) * width}px;top:40px"></div></div>`;
    }
  }
  function renderSettings() {
    if (!document.getElementById("settings-body")) return;
    const meta = library.meta;
    $("settings-body").innerHTML =
      `<div class="panel"><div class="settings-version"><div><p class="eyebrow">INDEPENDENT WEB EDITION</p><h2>PremiumTV Web ${esc(meta.web_version || "0.1.0")}</h2></div><span class="outline-badge" style="display:inline">${esc((meta.library_scope || "usa").toUpperCase())} LIBRARY</span></div><div class="settings-stats"><div><strong>${number(library.channels.length)}</strong><span>channel feeds</span></div><div><strong>${library.groups.length}</strong><span>categories</span></div><div><strong>${programmeIndex.size || meta.guide_channels || "—"}</strong><span>channels with guide</span></div></div><p>Library built ${esc(meta.generated_utc || "unknown")} · Library data ${esc(meta.version || "")}<br>${esc(lastRefreshMessage)}</p><div class="button-row"><button id="force-refresh" class="button primary" ${state.refreshing ? "disabled" : ""}>${state.refreshing ? "Refreshing…" : "Refresh library"}</button><button id="check-bugs" class="button">Check for bugs</button><button id="settings-install" class="button quiet">Add to home screen</button></div><p class="small muted" style="margin-top:15px;margin-bottom:0">The web edition updates when its site is deployed. It never downloads APKs, DMGs or native-app updates.</p></div>
      ${bugReport ? `<div class="panel"><h2>${bugReport.fail ? bugReport.fail + " blocking issues" : "No blocking issues"} · ${bugReport.warn} browser warnings</h2><ul class="bug-list">${bugReport.checks.map((c) => `<li><span class="${c.status}">${c.status === "ok" ? "✓" : c.status === "warn" ? "!" : "×"}</span><strong>${esc(c.label)}</strong><span>${esc(c.detail)}</span></li>`).join("")}</ul><p class="small muted">Read-only library and browser checks. Stream availability is verified only by opening a feed.</p></div>` : ""}
      <div class="panel"><h2>Blocked-feed relay</h2><p>${relayConfig
        ? `A relay is available at <code>${esc(relayConfig.base)}</code> (${esc(relayConfig.provider)}). Feeds this browser cannot reach directly — plain HTTP, a required Referer, or a missing CORS header — are played through it instead of being written off.`
        : "This deployment has no relay. Plain-HTTP feeds and feeds that demand a Referer or User-Agent cannot play in a browser without one; the native apps handle them. A self-hosted relay is opt-in and only forwards streams listed in this repository."}</p>${relayConfig ? `<p class="small muted">${relayRescues ? `${relayRescues} feed${relayRescues === 1 ? "" : "s"} rescued in this session.` : "Nothing needed rescuing yet."} The relay never sees your favorites, history or location.</p>` : `<p class="small muted">See <code>relay/README.md</code> in the repository to run one.</p>`}</div>
      <div class="panel"><h2>Local channels</h2><p>${esc(localSummary())}</p><p class="small muted">Station names come from the published directory; a location fix only picks the nearest published market. The answer is stored in this browser and is never uploaded.</p><div class="button-row"><button id="settings-local" class="button quiet">${local && local.hasSelection(localSelection) ? "Change my area" : "Set my area"}</button></div></div>
      <div class="panel"><h2>Playback &amp; personal library</h2><div class="settings-row"><div><strong>Sleep timer</strong><p id="sleep-description">${sleepDeadline > Date.now() ? "Stops playback in " + S.sleepLabel(S.sleepRemaining(sleepDeadline, Date.now())) : "Stop playback after 30, 60 or 90 minutes."}</p></div><select id="sleep-timer" aria-label="Sleep timer"><option value="0">Off</option><option value="30">30 minutes</option><option value="60">1 hour</option><option value="90">1 hour 30 minutes</option></select></div><div class="settings-row"><div><strong>Hidden channels</strong><p>Feeds that fail on every server are hidden on this browser for seven days.</p></div><button id="restore-hidden" class="button quiet" ${dead.size ? "" : "disabled"}>Restore ${dead.size} hidden</button></div><div class="settings-row"><div><strong>Favorites &amp; history</strong><p>${favorites.length} favorites · ${recents.length} recently watched. Stored only in this browser.</p></div><button id="clear-personal" class="button quiet danger">Clear personal data</button></div></div>
      <div class="panel"><h2>Made for the browser</h2><p>No installation required. iPhone and iPad use native HLS playback; Chrome, Edge and Firefox use Media Source Extensions when available. Films use native MP4 playback.</p><div class="info-strip"><span>${icon("info")}</span><p>Some provider feeds need custom headers, block cross-origin requests, use HTTP, or carry AC-3/DTS audio your browser cannot decode. The native apps can handle more of these cases. The web player tries backups and explains failures instead of bypassing browser security.</p></div><div class="button-row"><a class="button quiet" href="data/PremiumTV.m3u" download>Download M3U</a><a class="button quiet" href="../#apps">Get the native apps ↗</a><button id="reload-app" class="button quiet">Reload web app</button></div></div>
      <details class="panel"><summary>Library sources &amp; privacy</summary><dl class="settings-meta"><dt>Playlist</dt><dd>${esc(meta.playlist || "playlists/live/USA.m3u")}</dd><dt>Guide</dt><dd>${esc(meta.guide || "EPG/USA.xml")}</dd><dt>Web build</dt><dd>${esc(meta.build_id || "loading")}</dd><dt>Last library load</dt><dd>${lastRefresh ? esc(new Date(lastRefresh).toLocaleString()) : "Not loaded"}</dd><dt>Storage</dt><dd>${S.persistent ? "Available on this browser" : "Session only — browser storage is blocked"}</dd><dt>Account / analytics</dt><dd>No account and no analytics. Pressing <strong>Report problem</strong> sends that one channel, feed, app version and platform to the PremiumTV report service, which files the GitHub issue for you.</dd><dt>Third-party requests</dt><dd>Channel logos, stream providers and Internet Archive receive normal network requests when you browse or play. No viewing data leaves the player unless you press Report problem.</dd></dl><p>The offline cache contains the public app and library, not live video. Clear personal data above to reset favorites, history and resume positions.</p></details>`;
    $("force-refresh").onclick = () => loadLibrary(true);
    const settingsLocal = $("settings-local");
    if (settingsLocal)
      settingsLocal.onclick = () => {
        setTab("channels");
        const panel = $("local-panel");
        if (panel) {
          panel.hidden = false;
          panel.scrollIntoView({ block: "center" });
        }
      };
    $("check-bugs").onclick = () => {
      bugReport = window.PremiumDiagnostics.check(
        library,
        {
          nativeHls: player.nativeHls(),
          mse: Boolean(window.MediaSource),
          storage: S.persistent,
          serviceWorker: "serviceWorker" in navigator && window.isSecureContext,
          online: navigator.onLine,
          relay: relayConfig || null,
        },
        Date.now(),
      );
      renderSettings();
    };
    $("settings-install").onclick = installApp;
    $("restore-hidden").onclick = () => {
      dead = health.clear(S.storage);
      renderChannels();
      renderSettings();
      toast("Hidden channels restored.");
    };
    $("clear-personal").onclick = () => {
      if (
        !window.confirm(
          "Clear favorites, recently watched, resume positions and hidden-channel history on this browser?",
        )
      )
        return;
      favorites = [];
      recents = [];
      dead = new Set();
      [P.FAVORITES_KEY, P.RECENTS_KEY, S.KEYS.positions, health.KEY].forEach(
        (k) => S.storage.removeItem(k),
      );
      renderChannels();
      renderSettings();
      toast("Personal data cleared.");
    };
    $("sleep-timer").onchange = (event) => {
      const minutes = Number(event.target.value);
      sleepDeadline = minutes ? Date.now() + minutes * 60000 : 0;
      S.write(S.KEYS.sleep, sleepDeadline);
      renderSettings();
      toast(
        minutes
          ? `Sleep timer set for ${minutes} minutes.`
          : "Sleep timer off.",
      );
    };
    $("reload-app").onclick = async () => {
      if (
        current &&
        !confirm("Reload the web app and stop the current stream?")
      )
        return;
      player.stop();
      if ("caches" in window) {
        try {
          const keys = await caches.keys();
          await Promise.all(
            keys
              .filter((k) => k.startsWith("premiumtv-web-"))
              .map((k) => caches.delete(k)),
          );
        } catch (_) {}
      }
      location.reload();
    };
  }
  function serversFor(channel) {
    const event = eventIndex.get(channel.url);
    if (event)
      return [channel].concat(
        event.servers.filter((c) => c.url !== channel.url),
      );
    // Build the backup index once rather than re-group all events per server hop.
    if (!serversFor.index || serversFor.source !== library.channels) {
      serversFor.source = library.channels;
      serversFor.index = new Map();
      library.channels.forEach((c) => {
        const key = c.id + "|" + live.baseDisplayName(c.name);
        if (!serversFor.index.has(key)) serversFor.index.set(key, []);
        serversFor.index.get(key).push(c);
      });
    }
    const pool = serversFor.index.get(
      channel.id + "|" + live.baseDisplayName(channel.name),
    ) || [channel];
    return [channel].concat(pool.filter((c) => c.id && c.url !== channel.url));
  }
  function openPlayer(channel, servers) {
    if (!channel) return;
    current = channel;
    const unique = (servers || serversFor(channel)).filter(
      (c, i, list) => list.findIndex((x) => x.url === c.url) === i,
    );
    // A feed the player already watched fail goes to the back of the walk,
    // exactly as Android's healthyServersFirst() does.
    queue = health.healthyServersFirst
      ? health.healthyServersFirst(unique, dead)
      : unique;
    serverIndex = 0;
    attempted = new Set();
    feedRetries = new Map();
    relayRescues = 0;
    $("player").hidden = false;
    $("player-error").hidden = true;
    document.body.classList.add("has-mini-player");
    if (!expanded) minimizePlayer();
    if (!channel.vod) {
      recents = P.recordRecent(recents, P.keyFor(channel));
      P.save(S.storage, P.RECENTS_KEY, recents);
    }
    renderPlayerMeta();
    playServer();
    renderChannels();
  }
  // ---- HTML embeds -------------------------------------------------------
  // A channel can carry an embed (an iframe player) beside its direct stream.
  // For a live-TV backup channel (playlists/vod/EMBEDS.md) the direct stream
  // always goes first and the embed takes the stage only when no stream plays
  // - or immediately, when the channel has no direct stream at all (an
  // embed-only row such as NFL RedZone, whose url is the embed page). An old
  // Movies & Shows row with only an embed keeps working the same way. The two
  // paths stay inside the same stage, the same transport and the same close
  // path; embedActive is what tells them apart.
  function embedHost() {
    return $("player-embed");
  }
  function clearEmbed() {
    const host = embedHost();
    embedActive = false;
    if (!host) return;
    // Dropping the nodes is what stops audio in a frame we are discarding;
    // hiding it alone would leave it playing behind the video.
    host.innerHTML = "";
    host.hidden = true;
  }
  function embedNode(source) {
    let rawUrl = source.embed || "";
    if (source.embed_html) {
      const template = document.createElement("template");
      // Treat pasted markup as input data, not as DOM to mount. Read only an
      // iframe's URL, then create a fresh iframe with no provider-supplied
      // event handlers, srcdoc, scripts or wrapper elements.
      template.innerHTML = String(source.embed_html);
      const candidate = template.content.querySelector("iframe");
      rawUrl = candidate ? candidate.getAttribute("src") || "" : "";
    }
    let url;
    try {
      url = new URL(rawUrl);
    } catch (_error) {
      return null;
    }
    if (url.protocol !== "https:" || url.username || url.password) return null;

    const frame = document.createElement("iframe");
    frame.src = url.href;
    frame.title = (source.provider || "On-demand") + " player";
    decorateFrame(frame);
    return frame;
  }
  function decorateFrame(node) {
    node.setAttribute(
      "allow",
      "autoplay; fullscreen; picture-in-picture; encrypted-media",
    );
    node.setAttribute("allowfullscreen", "");
    // The provider's page does not need to know which PremiumTV page linked it.
    node.setAttribute("referrerpolicy", "no-referrer");
    if (!node.getAttribute("width")) node.setAttribute("width", "100%");
    if (!node.getAttribute("height")) node.setAttribute("height", "100%");
  }
  function playEmbed(source) {
    const host = embedHost(),
      video = player.element;
    if (!host) return false;
    const node = embedNode(source);
    if (!node) return false;
    player.stop();
    clearEmbed();
    host.appendChild(node);
    host.hidden = false;
    embedActive = true;
    video.hidden = true;
    $("player-loading").hidden = true;
    $("player-gesture").hidden = true;
    $("player-error").hidden = true;
    return true;
  }
  async function playServer() {
    if (!queue.length) return;
    const source = queue[serverIndex];
    current = source;
    const serial = ++playerSerial;
    lastProgressSave = 0;
    $("player-error").hidden = true;
    // An embed owns the stage only when the channel has no direct stream to
    // try (url is the embed page itself) - a backup channel with a working
    // url plays its stream first and falls back to the embed in advanceServer
    // when every server fails.
    const embedOnly =
      Boolean(source.embed || source.embed_html) &&
      (!source.url || source.url === source.embed);
    if (embedOnly && playEmbed(source)) {
      renderPlayerMeta();
      $("player-browser-note").hidden = false;
      $("player-browser-note").textContent =
        (source.provider ? source.provider + " embed" : "Embedded player") +
        " · use the controls inside the picture.";
      syncTransport();
      return;
    }
    clearEmbed();
    player.element.hidden = false;
    $("player-loading").hidden = false;
    renderPlayerMeta();
    // A relay can carry a plain-HTTP or header-gated feed that this browser
    // cannot. When one is configured and the direct attempt is not viable (or
    // has already failed), play through it and say so honestly.
    const plan = relay
      ? relay.plan(source, relayConfig)
      : { url: source.url, via: "", needsRelay: false, reason: "", available: false };
    const directKey = source.url + "|direct";
    const relayKey = source.url + "|relay";
    const restricted = source.ua || source.referrer || source.origin;

    // Resolve where this attempt should play. The relay is consulted only when
    // this browser has a concrete reason to need it (plain HTTP on a secure
    // page, or a feed that demands forbidden headers), or as the single rescue
    // after a direct attempt already failed. Everything else plays direct.
    const wantsRelay =
      Boolean(plan.available) &&
      Boolean(relay) &&
      (plan.needsRelay || attempted.has(directKey));
    let playUrl = source.url;
    let via = "direct";
    if (wantsRelay && !attempted.has(relayKey)) {
      attempted.add(relayKey);
      const opened = await relay.open(source, relayConfig);
      // The viewer may have chosen a different channel/server (or closed the
      // player) while the relay was being opened. Never start that stale feed.
      if (serial !== playerSerial) return;
      if (opened && opened.url) {
        playUrl = opened.url;
        via = "relay";
      }
    }
    if (serial !== playerSerial) return;
    if (via === "direct") attempted.add(directKey);
    if (via === "relay") relayRescues += 1;
    // Say which of the three situations this is. The relay note must be visible
    // even for an otherwise unremarkable HTTPS feed, because the relay may have
    // been the rescue for a direct attempt that failed.
    const note =
      via === "relay"
        ? plan.needsRelay
          ? "Playing through the PremiumTV relay: this browser cannot send what this feed requires on its own."
          : "Playing through the PremiumTV relay after the direct attempt failed."
        : restricted
          ? "This feed requests custom headers that browsers cannot send. It may require the native app."
          : "HTTP feed: your browser may block it on this secure page.";
    $("player-browser-note").textContent = note;
    $("player-browser-note").hidden = via !== "relay" && !restricted && !source.url.startsWith("http:");
    $("player-expand-picture").hidden = !expanded;
    player.play(playUrl, source.url, source, {
      onFatal: (fault) => {
        if (serial !== playerSerial) return; // a callback from a replaced feed
        // A direct attempt that failed is exactly what a relay exists for.
        if (plan.available && via === "direct" && !attempted.has(relayKey)) {
          toast("Direct playback failed. Trying the PremiumTV relay…");
          playServer();
          return;
        }
        // A dropped segment or slow CDN edge is not a dead feed. Reconnect the
        // same feed a bounded number of times before spending a backup server;
        // a permanent fault (404, DRM, unsupported format) walks on at once.
        const used = feedRetries.get(source.url) || 0;
        const decision = recovery
          ? recovery.decideRecovery(recovery.classifyFault(fault), used, serverIndex > 0)
          : { retryInPlace: false, notice: "" };
        if (decision.retryInPlace) {
          feedRetries.set(source.url, used + 1);
          toast(decision.notice || "Reconnecting to this feed…");
          player.retry();
          return;
        }
        advanceServer(true);
      },
      onState: (info) => {
        if (serial !== playerSerial) return; // a callback from a replaced feed
        if (info.started) {
          // A feed that reached the screen has recovered; give it a fresh
          // budget for a later mid-show fault.
          if (current) feedRetries.delete(current.url);
          if (current && !current.vod && dead.has(current.url)) {
            dead = health.forget(S.storage, current.url);
            renderChannels();
          }
        }
        if (info.silent) {
          toast("No decodable audio detected. Trying the next server…");
          advanceServer(true);
        }
        if (info.ended && current && current.vod) {
          const value = S.positions();
          delete value[current.id];
          S.write(S.KEYS.positions, value);
        }
        syncTransport(info);
      },
      onProgress: (seconds, duration) => {
        if (serial !== playerSerial) return; // a callback from a replaced feed
        if (current && current.vod && Date.now() - lastProgressSave > 4000) {
          S.savePosition(current.id, seconds, duration);
          lastProgressSave = Date.now();
        }
        syncTransport();
      },
    });
  }
  function advanceServer(auto) {
    if (!queue.length) return;
    if (auto && serverIndex + 1 >= queue.length) {
      // A live-TV backup channel: when every direct server failed, the embed
      // takes the stage instead of giving up. The dead walk is NOT recorded
      // here - the channel is still watchable through its embed, so it must
      // not be hidden from the grid for seven days.
      if (
        current &&
        (current.embed || current.embed_html) &&
        current.url !== current.embed &&
        !embedActive &&
        playEmbed(current)
      ) {
        renderPlayerMeta();
        $("player-error").hidden = true;
        $("player-browser-note").hidden = false;
        $("player-browser-note").textContent =
          "Every direct server failed — playing the " +
          (current.provider ? current.provider + " embed" : "embedded player") +
          " instead. Use the controls inside the picture.";
        syncTransport();
        toast("Direct servers failed. Trying the embedded player…");
        return;
      }
      if (!current.vod) {
        // Remember the whole failed walk, not just the last feed, so the next
        // open does not lead with a URL the player already exhausted.
        if (health.recordMany) {
          dead = health.recordMany(S.storage, queue.map((c) => c.url));
        } else {
          queue.forEach((c) => { dead = health.record(S.storage, c.url); });
        }
        renderChannels();
      }
      player.fail(
        "Every listed server failed in this browser. The provider may be offline or block browser playback. Try again later, restore hidden channels in Settings, or use the native app.",
      );
      toast(
        current.vod
          ? "No movie server could play."
          : "All servers failed. Channel hidden for seven days; restore it in Settings.",
      );
      return;
    }
    serverIndex = P.nextServerIndex(serverIndex, queue.length, 1);
    if (auto) toast(`Trying server ${serverIndex + 1} of ${queue.length}…`);
    playServer();
  }
  function renderPlayerMeta() {
    if (!current) return;
    $("player-name").textContent = current.name;
    $("player-detail").textContent = current.vod
      ? current.vodDetail || "On demand"
      : [current.group, current.country].filter(Boolean).join(" · ");
    // 1.1.43: the small "Server 1/2" indicator, only when a backup exists.
    const serverLabel = categories ? categories.serverLabel(serverIndex, queue.length) : "";
    $("player-server").textContent =
      (serverLabel || `Server ${serverIndex + 1} / ${queue.length}`) +
      (current.provider ? ` · ${current.provider}` : "");
    $("player-prev").disabled =
      $("player-next").disabled =
      $("player-next-error").disabled =
        queue.length < 2;
    // While an iframe owns the stage the "original" is the provider's own
    // player page; with a direct stream on screen (or before either starts)
    // it is the stream itself.
    const target =
      embedActive && current.embed
        ? current.embed
        : current.url || current.embed || "";
    $("player-original").href = /^https?:\/\//i.test(target) ? target : "#";
    $("player-favorite").hidden = Boolean(current.vod);
    const fav = P.isFavorite(favorites, P.keyFor(current));
    $("player-favorite").textContent = fav ? "★" : "☆";
    $("player-favorite").setAttribute("aria-pressed", String(fav));
    $("player-favorite").setAttribute(
      "aria-label",
      fav ? "Remove from favorites" : "Add to favorites",
    );
    const now = onNow(current, Date.now() / 1000),
      next = nextShow(current, Date.now() / 1000);
    $("player-now").textContent = current.vod
      ? current.vodSummary || ""
      : now
        ? "Now · " + now.t
        : "Live channel · No current listing";
    $("player-next-programme").textContent = next
      ? "Next · " + clock(next.s) + " · " + next.t
      : "";
    $("player-mode-label").textContent = current.vod
      ? "ON DEMAND"
      : "LIVE TV · WEB PLAYER";
  }
  function syncTransport(info) {
    if (!current) return;
    const video = player.element,
      // Only an iframe that is actually on stage hides the transport: a
      // backup channel whose direct stream is playing keeps every control.
      embedded = embedActive,
      finite = Boolean(
        current.vod &&
          !embedded &&
          Number.isFinite(video.duration) &&
          video.duration > 0,
      );
    document.querySelectorAll(".transport-vod").forEach((el) => {
      el.hidden = !finite;
    });
    document.querySelectorAll(".transport-live").forEach((el) => {
      el.hidden = embedded || finite;
    });
    if (embedded) {
      // The transport drives a <video> element that is not in use: an embedded
      // player brings its own controls inside the frame, and the page cannot
      // reach into a cross-origin iframe to play, pause, seek or mute it.
      ["player-toggle", "player-mute", "player-volume", "player-pip",
        "player-airplay", "player-audio", "player-expand-picture"].forEach(
        (id) => {
          if ($(id)) $(id).hidden = true;
        },
      );
      $("player-audio").innerHTML = "";
      delete $("player-audio").dataset.signature;
      return;
    }
    $("player-toggle").textContent = video.paused ? "▶" : "❚❚";
    $("player-toggle").setAttribute(
      "aria-label",
      video.paused ? "Play" : "Pause",
    );
    $("player-mute").textContent = video.muted ? "🔇" : "🔊";
    $("player-mute").setAttribute(
      "aria-label",
      video.muted ? "Unmute" : "Mute",
    );
    if (document.activeElement !== $("player-volume"))
      $("player-volume").value = Math.round(video.volume * 100);
    if (finite) {
      if (document.activeElement !== $("player-seek"))
        $("player-seek").value =
          Math.round((video.currentTime / video.duration) * 1000) || 0;
      $("player-time").textContent =
        mediaClock(video.currentTime) + " / " + mediaClock(video.duration);
    }
    const tracks = player.audioTracks();
    $("player-audio").hidden = tracks.length < 2;
    const signature = tracks.map((t) => t.label + t.selected).join("|");
    if ($("player-audio").dataset.signature !== signature) {
      $("player-audio").innerHTML = tracks
        .map(
          (t) =>
            `<option value="${t.index}"${t.selected ? " selected" : ""}>${esc(t.label)}</option>`,
        )
        .join("");
      $("player-audio").dataset.signature = signature;
    }
    $("player-pip").hidden = !(
      document.pictureInPictureEnabled || video.webkitSupportsPresentationMode
    );
  }
  function minimizePlayer() {
    expanded = false;
    $("player").className = "player mini";
    document.body.classList.remove("player-expanded");
    $("player-minimize").textContent = "Expand player";
    $("player-expand-picture").hidden = true;
  }
  function expandPlayer() {
    expanded = true;
    $("player").className = "player expanded";
    document.body.classList.add("player-expanded");
    $("player-minimize").textContent = "Browse while watching";
    $("player-expand-picture").hidden = false;
    $("player-minimize").focus({ preventScroll: true });
  }
  function saveCurrentProgress() {
    // An embed keeps its own clock: the page cannot read a position out of a
    // cross-origin iframe, and guessing one would leave a wrong "Resume at"
    // badge on the card. Only the direct stream records a position, and never
    // while an iframe owns the stage.
    if (current && current.vod && !embedActive && !current.embed && !current.embed_html)
      S.savePosition(
        current.id,
        player.element.currentTime,
        player.element.duration,
      );
  }
  function closePlayer() {
    saveCurrentProgress();
    playerSerial++;
    clearEmbed();
    player.element.hidden = false;
    player.stop();
    $("player").hidden = true;
    current = null;
    queue = [];
    expanded = false;
    document.body.classList.remove("player-expanded", "has-mini-player");
    if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
    renderChannels();
  }
  async function fullscreen() {
    const video = player.element;
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else if ($("player").requestFullscreen)
        await $("player").requestFullscreen();
      else if (video.webkitEnterFullscreen) video.webkitEnterFullscreen();
      else {
        expandPlayer();
        toast(
          "Full-screen layout enabled. Native full screen is not available in this browser.",
        );
      }
    } catch (_) {
      expandPlayer();
      toast("Using the full-window player.");
    }
  }
  function toggleFavorite(key) {
    if (!key) return;
    favorites = P.toggleFavorite(favorites, key);
    P.save(S.storage, P.FAVORITES_KEY, favorites);
    renderChannels();
    renderPlayerMeta();
  }
  function watchKey(key) {
    const channel = library.channels.find((c) => P.keyFor(c) === key);
    if (channel) openPlayer(channel);
  }
  // 1.2: a guide row can report its own channel without opening the player.
  // The shared helper posts to the report service and the button shows the
  // service's answer, including the 503 "not set up yet" sentence.
  async function reportChannel(key, button) {
    if (!button || !window.PremiumReport) return;
    const channel = library.channels.find((c) => P.keyFor(c) === key);
    if (!channel) return;
    const label = button.textContent;
    button.disabled = true;
    button.textContent = "Sending…";
    let message;
    try {
      const result = await window.PremiumReport.submit({
        channel: channel.name,
        group: channel.group,
        url: channel.url || channel.embed || "",
        appVersion:
          "PremiumTV Web " +
          (library.meta.web_version || "0.1.0") +
          " (library " +
          (library.meta.version || "unknown") +
          ")",
        platform: navigator.userAgent,
      });
      message = window.PremiumReport.statusMessage(result);
    } catch (error) {
      message = window.PremiumReport.failureMessage(error);
    }
    button.textContent = message;
    toast(message);
    window.setTimeout(() => {
      if (button.isConnected) {
        button.textContent = label;
        button.disabled = false;
      }
    }, 6000);
  }
  /**
   * 1.1.37: Surprise me. Picks from exactly what is on screen — the category,
   * shelf or search the viewer is browsing — and skips the channel already
   * playing and every spare feed, because a surprise should be a new channel
   * that plays, not the same stream under another name.
   */
  function surpriseMe() {
    let pool = available();
    if (state.shelf)
      pool = P.resolve(state.shelf === "favorites" ? favorites : recents, pool);
    if (state.category) pool = pool.filter((c) => c.group === state.category);
    if (state.query) pool = pool.filter((c) => channelSearch.matches(c, state.query));
    const playing = current && !$("player").hidden ? P.keyFor(current) : "";
    const pick = S.surpriseChannel(pool, playing);
    if (!pick) {
      toast("Nothing else on this shelf to surprise you with — try another category.");
      return;
    }
    openPlayer(pick);
  }
  /**
   * Open the channel named by `?channel=` once the library is in memory.
   * A shared link is a normal page load with one extra query parameter; an
   * unknown key is reported instead of silently landing on the channel list.
   */
  function openSharedChannel() {
    if (sharedOpened) return;
    const wanted = S.channelParam(location.search);
    if (!wanted) return;
    sharedOpened = true;
    const channel = library.channels.find(
      (c) => c.id === wanted || P.keyFor(c) === wanted,
    );
    if (!channel) {
      toast("That shared channel is not in this library.");
      return;
    }
    setTab("channels", false);
    openPlayer(channel);
  }
  async function installApp() {
    if (installPrompt) {
      try {
        await installPrompt.prompt();
        await installPrompt.userChoice;
        installPrompt = null;
        $("install-button").hidden = true;
      } catch (_) {}
    } else if ($("install-dialog").showModal) $("install-dialog").showModal();
    else toast("Use your browser menu → Add to Home Screen.");
  }
  function connectionChanged() {
    $("offline-banner").hidden = navigator.onLine;
    $("connection-status").textContent = navigator.onLine
      ? "Library ready"
      : "Offline library";
    if (!navigator.onLine && current)
      toast("Connection lost. Cached browsing is still available.");
  }
  function checkSleep() {
    if (sleepDeadline && Date.now() >= sleepDeadline) {
      sleepDeadline = 0;
      S.write(S.KEYS.sleep, 0);
      if (current) closePlayer();
      if (state.tab === "settings") renderSettings();
      toast("Sleep timer finished. Playback stopped.");
    } else if (
      state.tab === "settings" &&
      $("sleep-description") &&
      sleepDeadline
    )
      $("sleep-description").textContent =
        "Stops playback in " +
        S.sleepLabel(S.sleepRemaining(sleepDeadline, Date.now()));
  }

  initializeIcons();
  document.addEventListener("click", (event) => {
    const button = event.target.closest("button, a");
    if (!button) return;
    if (button.dataset.tab) setTab(button.dataset.tab);
    if (button.dataset.go) setTab(button.dataset.go);
    if ("allChannels" in button.dataset) chooseCategory("");
    if (button.dataset.category) chooseCategory(button.dataset.category);
    if (button.dataset.shelf) chooseShelf(button.dataset.shelf);
    if (button.dataset.channel) watchKey(button.dataset.channel);
    if (button.dataset.report) reportChannel(button.dataset.report, button);
    if (button.dataset.favorite) toggleFavorite(button.dataset.favorite);
    if (button.dataset.event) {
      const item = events.find((e) => e.key === button.dataset.event);
      if (item) openPlayer(item.servers[0], item.servers);
    }
    if (button.dataset.guideLayout) {
      state.guideLayout = button.dataset.guideLayout;
      renderGuide();
    }
    if (button.hasAttribute("data-retry-library")) loadLibrary(true);
    if (button.hasAttribute("data-close-dialog")) $("install-dialog").close();
  });
  // Replace remote logo failures with the existing category artwork, not a
  // broken-image glyph. Capture handles image errors without inline handlers.
  document.addEventListener(
    "error",
    (event) => {
      if (event.target.tagName === "IMG") event.target.hidden = true;
    },
    true,
  );
  $("channel-search").addEventListener("input", (event) => {
    clearTimeout(searchTimer);
    const value = event.target.value;
    searchTimer = setTimeout(() => {
      state.query = value;
      state.shelf = "";
      state.category = "";
      state.limit = 60;
      renderChannels();
    }, 150);
  });
  $("surprise-button").onclick = surpriseMe;
  $("channel-sort").onchange = (event) => {
    if (!state.category && !state.shelf && !state.query)
      state.sort = event.target.value;
    else state.channelSort = event.target.value;
    renderChannels();
  };
  if ($("local-locate")) {
    // The location answer is a fallback chain, not a dead end: a browser that
    // refuses the fix still resolves from a ZIP, a state or a city.
    $("local-locate").onclick = localFromLocation;
    $("local-zip").addEventListener("change", (event) => {
      const zip = String(event.target.value || "").replace(/\D+/g, "").slice(0, 5);
      if (!zip) return;
      const market = local.marketForZip(zip, localDirectory);
      const state = local.stateForZip(zip, localDirectory);
      if (!state) {
        localNotice = "That ZIP is not in the published US ZIP table. Check it, or pick a state.";
        renderLocal();
        return;
      }
      saveLocal(
        { country: "US", state, city: market ? market.city : "", zip, source: "zip" },
        market ? `ZIP ${zip} resolves to ${market.city}, ${market.state}.` : "",
      );
    });
    $("local-state").onchange = (event) => {
      const state = event.target.value;
      saveLocal(
        { country: "US", state, city: "", zip: state ? "" : "", source: "state" },
        state ? "" : "",
      );
    };
    $("local-city").onchange = (event) => {
      const [city, state] = String(event.target.value || "").split("|");
      if (!city) {
        saveLocal({ country: localSelection.country || "US", state: "", city: "", zip: "" });
        return;
      }
      saveLocal({ country: "US", state, city, source: "city" });
    };
    $("local-country").onchange = (event) => {
      const country = event.target.value || "US";
      saveLocal({ country, state: "", city: "", zip: "", source: "country" });
    };
    $("local-clear").onclick = () => {
      localSelection = { ...local.EMPTY };
      localNotice = "";
      S.storage.removeItem(local.SELECTION_KEY);
      S.storage.removeItem(local.ASKED_KEY);
      renderLocal();
    };
  }
  $("category-back").onclick = () => chooseCategory("");
  $("clear-search").onclick = () => {
    state.query = "";
    state.shelf = "";
    state.category = "";
    $("channel-search").value = "";
    renderChannels();
  };
  $("channel-more").onclick = () => {
    state.limit += 60;
    renderChannels();
  };
  $("guide-more").onclick = () => {
    state.guideLimit += 40;
    renderGuide();
  };
  $("guide-search").oninput = (event) => {
    state.guideQuery = event.target.value;
    state.guideLimit = 40;
    renderGuide();
  };
  $("guide-category").onchange = (event) => {
    state.guideCategory = event.target.value;
    state.guideLimit = 40;
    renderGuide();
  };
  $("refresh-events").onclick = () => loadLibrary(true);
  $("player-close").onclick = closePlayer;
  $("player-toggle").onclick = () => player.toggle();
  $("gesture-play").onclick = () => player.resumeGesture();
  $("player-mute").onclick = () => player.mute();
  $("player-volume").oninput = (event) =>
    player.volume(Number(event.target.value) / 100);
  $("player-seek").oninput = (event) => {
    if (Number.isFinite(player.element.duration))
      player.seek(
        (Number(event.target.value) / 1000) * player.element.duration,
      );
  };
  $("player-back").onclick = () => player.skip(-10);
  $("player-forward").onclick = () => player.skip(10);
  $("player-live").onclick = () => player.goLive();
  $("player-prev").onclick = () => {
    saveCurrentProgress();
    serverIndex = P.nextServerIndex(serverIndex, queue.length, -1);
    playServer();
  };
  $("player-next").onclick = $("player-next-error").onclick = () =>
    advanceServer(false);
  $("player-retry").onclick = () => {
    $("player-error").hidden = true;
    playServer();
  };
  // A report goes straight to the PremiumTV report service, which files the
  // GitHub issue for the viewer. No GitHub tab, no sign-in, no Submit button.
  $("player-report").onclick = async () => {
    if (!current || !window.PremiumReport) return;
    const button = $("player-report");
    const label = button.textContent;
    button.disabled = true;
    button.textContent = "Sending…";
    try {
      const result = await window.PremiumReport.submit({
        channel: current.name,
        group: current.group,
        url:
          embedActive && current.embed
            ? current.embed
            : current.url || current.embed || "",
        serverIndex,
        serverCount: queue.length,
        error: $("player-error-text").textContent,
        appVersion:
          "PremiumTV Web " +
          (library.meta.web_version || "0.1.0") +
          " (library " +
          (library.meta.version || "unknown") +
          ")",
        platform: navigator.userAgent,
      });
      const message = window.PremiumReport.statusMessage(result);
      button.textContent = message;
      toast(message);
    } catch (error) {
      const message = window.PremiumReport.failureMessage(error);
      button.textContent = message;
      toast(message);
    } finally {
      window.setTimeout(() => {
        button.disabled = false;
        button.textContent = label;
      }, 6000);
    }
  };
  // A channel link is this edition's own affordance: the native apps install a
  // channel, the browser can hand someone the exact channel it is playing.
  $("player-share").onclick = async () => {
    if (!current) return;
    const key = current.id || P.keyFor(current);
    const link = S.channelLink(location.href, key);
    if (!link) {
      toast("This channel cannot be linked.");
      return;
    }
    try {
      await navigator.clipboard.writeText(link);
      toast(`Link copied. Opening it starts on ${current.name}.`);
    } catch (_) {
      window.prompt("Copy this channel link", link);
    }
  };
  $("player-favorite").onclick = () => toggleFavorite(P.keyFor(current));
  $("player-minimize").onclick = () =>
    expanded ? minimizePlayer() : expandPlayer();
  // 1.1.39: one click on the docked picture grows the stream — Android and
  // macOS already did this, and the web picture click died on the connection
  // overlay (now pointer-events: none) with no handler behind it. Only the
  // docked state reacts; controls, transport and the interactive overlays
  // keep their own clicks.
  $("player-stage").addEventListener("click", (event) => {
    if (expanded || !$("player").classList.contains("mini")) return;
    if (
      event.target.closest(
        "button, select, input, a, .player-overlay, .controls, .transport, .player-info, .player-bar",
      )
    )
      return;
    expandPlayer();
  });
  $("player-expand-picture").onclick = () =>
    player.element.paused ? player.toggle() : minimizePlayer();
  $("player-fullscreen").onclick = fullscreen;
  $("player-audio").onchange = (event) =>
    player.setAudio(Number(event.target.value));
  $("player-pip").onclick = async () => {
    try {
      if (document.pictureInPictureElement)
        await document.exitPictureInPicture();
      else if (player.element.requestPictureInPicture)
        await player.element.requestPictureInPicture();
      else if (player.element.webkitSetPresentationMode)
        player.element.webkitSetPresentationMode("picture-in-picture");
    } catch (_) {
      toast("Picture in picture is not available for this feed.");
    }
  };
  $("player-airplay").onclick = () => {
    try {
      player.element.webkitShowPlaybackTargetPicker();
    } catch (_) {
      toast("AirPlay is not available on this device.");
    }
  };
  player.element.addEventListener(
    "webkitplaybacktargetavailabilitychanged",
    (event) => {
      $("player-airplay").hidden = event.availability !== "available";
    },
  );
  $("install-button").onclick = installApp;
  window.addEventListener("beforeinstallprompt", (event) => {
    event.preventDefault();
    installPrompt = event;
    $("install-button").hidden = false;
  });
  window.addEventListener("appinstalled", () => {
    $("install-button").hidden = true;
    toast("PremiumTV added to your device.");
  });
  document
    .querySelector(".nav-primary")
    .addEventListener("keydown", (event) => {
      if (
        ![
          "ArrowRight",
          "ArrowLeft",
          "ArrowDown",
          "ArrowUp",
          "Home",
          "End",
        ].includes(event.key)
      )
        return;
      const tabs = Array.from(document.querySelectorAll("[data-tab]"));
      const index = tabs.indexOf(document.activeElement);
      if (index < 0) return;
      event.preventDefault();
      const next =
        event.key === "Home"
          ? 0
          : event.key === "End"
            ? tabs.length - 1
            : (index +
                (event.key === "ArrowRight" || event.key === "ArrowDown"
                  ? 1
                  : -1) +
                tabs.length) %
              tabs.length;
      setTab(tabs[next].dataset.tab);
      tabs[next].focus();
    });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && current && !$("install-dialog").open) {
      if (expanded) minimizePlayer();
      else closePlayer();
      return;
    }
    if (
      /INPUT|SELECT|TEXTAREA|BUTTON/.test(event.target.tagName) ||
      event.target.isContentEditable ||
      event.ctrlKey ||
      event.metaKey ||
      event.altKey
    )
      return;
    if (event.key === "/") {
      event.preventDefault();
      setTab("channels");
      $("channel-search").focus();
    }
    if (current && event.code === "Space") {
      event.preventDefault();
      player.toggle();
    }
    if (current && event.key.toLowerCase() === "m") player.mute();
    if (current && event.key.toLowerCase() === "f") fullscreen();
  });
  window.addEventListener("online", connectionChanged);
  window.addEventListener("offline", connectionChanged);
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden) {
      checkSleep();
      connectionChanged();
    }
  });
  window.addEventListener("pagehide", () => {
    saveCurrentProgress();
    closePlayer();
  });
  window.addEventListener("popstate", () =>
    setTab(location.hash.slice(1), false),
  );
  window.addEventListener("hashchange", () =>
    setTab(location.hash.slice(1), false),
  );
  const sleepInterval = setInterval(checkSleep, 1000);
  const eventInterval = setInterval(() => {
    if (!document.hidden && state.tab === "live") {
      document.querySelectorAll("[data-kickoff]").forEach((el) => {
        const at = Number(el.dataset.kickoff);
        if (!at) return;
        const remaining = at - Date.now();
        if (remaining <= 0) {
          renderLive();
          return;
        }
        el.textContent =
          "Starts in " +
          live.countdownText(remaining / 1000) +
          " · " +
          new Date(at).toLocaleString([], {
            month: "short",
            day: "numeric",
            ...(clockZone ? { timeZone: clockZone } : {}),
            hour: "numeric",
            minute: "2-digit",
          });
      });
    }
  }, 1000);
  const guideInterval = setInterval(() => {
    if (!document.hidden && !current && state.tab === "guide") renderGuide();
  }, 60000);
  window.addEventListener("beforeunload", () => {
    clearInterval(sleepInterval);
    clearInterval(guideInterval);
    clearInterval(eventInterval);
  });
  if ("serviceWorker" in navigator && window.isSecureContext)
    navigator.serviceWorker.register("sw.js").catch(() => {});
  setTab(location.hash.slice(1) || "channels", false);
  connectionChanged();
  checkSleep();
  renderSettings();
  // Relay discovery runs in parallel with the library load and never blocks it.
  if (relay)
    relay
      .load()
      .then((found) => {
        relayConfig = found || false;
        if (relayConfig) renderSettings();
      })
      .catch(() => {});
  loadLibrary(false);
})();
