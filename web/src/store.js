/* Browser storage is optional: private mode and blocked storage must not
 * prevent watching TV. Pure policies are exported for the offline tests. */
(function (root) {
  "use strict";
  const memory = new Map();
  // Keys whose latest write/remove could not reach localStorage (for example
  // QuotaExceededError on setItem while getItem still succeeds). Reading those
  // keys back from localStorage would resurrect stale state, so once storage
  // fails - globally or for one key - the in-memory copy wins.
  const memoryOnly = new Set();
  let persistent = true;
  function fromMemory(key) {
    return memory.has(key) ? memory.get(key) : null;
  }
  const storage = {
    getItem(key) {
      if (!persistent || memoryOnly.has(key)) return fromMemory(key);
      try {
        return root.localStorage.getItem(key);
      } catch (_) {
        persistent = false;
        memoryOnly.add(key);
        return fromMemory(key);
      }
    },
    setItem(key, value) {
      const text = String(value);
      memory.set(key, text);
      try {
        root.localStorage.setItem(key, text);
        memoryOnly.delete(key);
      } catch (_) {
        persistent = false;
        memoryOnly.add(key);
      }
    },
    removeItem(key) {
      memory.delete(key);
      try {
        root.localStorage.removeItem(key);
        memoryOnly.delete(key);
      } catch (_) {
        persistent = false;
        memoryOnly.add(key);
      }
    },
  };
  try {
    root.localStorage.setItem("premiumtv.web.probe", "1");
    root.localStorage.removeItem("premiumtv.web.probe");
  } catch (_) {
    persistent = false;
  }
  const KEYS = {
    favorites: "premiumtv.favorites.v1",
    recent: "premiumtv.recents.v1",
    positions: "premiumtv.vod.positions.v1",
    sleep: "premiumtv.web.sleep.v1",
    prefs: "premiumtv.web.prefs.v1",
    audio: "premiumtv.audio.v1",
  };
  function read(key, fallback) {
    try {
      const value = JSON.parse(storage.getItem(key));
      return value == null ? fallback : value;
    } catch (_) {
      return fallback;
    }
  }
  function write(key, value) {
    storage.setItem(key, JSON.stringify(value));
  }
  function normalize(query) {
    return String(query || "")
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase()
      .trim();
  }
  function searchableText(channel) {
    return normalize(
      [
        channel.name,
        channel.group,
        channel.country,
        channel.chno,
        channel.id,
      ].join(" "),
    );
  }
  function matches(channel, query) {
    const text = searchableText(channel);
    return normalize(query)
      .split(/\s+/)
      .filter(Boolean)
      .every((word) => text.includes(word));
  }
  /**
   * 1.1.35: the same answer as matches(), without folding every channel again
   * on every keystroke. The old filter normalized all five fields of each
   * channel per keystroke - about 20,000 string operations per letter on the
   * published USA line-up, on the thread that also repaints the grid. The text
   * is now folded once per library load; a keystroke only normalizes the query
   * once and tests each channel's folded text.
   */
  function searchIndex(channels) {
    const list = Array.isArray(channels) ? channels : [];
    const text = new Map();
    for (const channel of list) {
      if (channel && !text.has(channel)) text.set(channel, searchableText(channel));
    }
    const wordsOf = (query) =>
      normalize(query)
        .split(/\s+/)
        .filter(Boolean);
    return {
      /** True when [channel] matches every word of [query]. */
      matches(channel, query) {
        const words = wordsOf(query);
        if (!words.length) return false;
        const hay = text.get(channel);
        return hay !== undefined && words.every((word) => hay.includes(word));
      },
      /** The channels of the indexed list that match [query], in its order. */
      find(query) {
        const words = wordsOf(query);
        if (!words.length) return [];
        return list.filter((channel) => {
          const hay = text.get(channel);
          return hay !== undefined && words.every((word) => hay.includes(word));
        });
      },
    };
  }
  function sortChannels(channels, order) {
    const result = channels.slice();
    const name = (a, b) =>
      String(a.name).localeCompare(String(b.name), undefined, {
        numeric: true,
        sensitivity: "base",
      });
    if (order === "az") result.sort(name);
    if (order === "za") result.sort((a, b) => name(b, a));
    if (order === "number")
      result.sort(
        (a, b) =>
          (parseInt(a.chno, 10) || Number.MAX_SAFE_INTEGER) -
            (parseInt(b.chno, 10) || Number.MAX_SAFE_INTEGER) || name(a, b),
      );
    return result;
  }
  function sortGroups(groups, order) {
    const result = groups.slice();
    const name = (a, b) =>
      a.name.localeCompare(b.name, undefined, { sensitivity: "base" });
    if (order === "az") result.sort(name);
    if (order === "za") result.sort((a, b) => name(b, a));
    if (order === "big" || order === "number")
      result.sort((a, b) => b.count - a.count || name(a, b));
    return result;
  }
  function positions() {
    const value = read(KEYS.positions, {});
    return value && typeof value === "object" && !Array.isArray(value)
      ? value
      : {};
  }
  function resumeAt(store, duration) {
    const at = Number(store);
    return Number.isFinite(at) &&
      at >= 5 &&
      (!Number.isFinite(duration) || at < duration - 12)
      ? at
      : 0;
  }
  function savePosition(id, seconds, duration) {
    if (!id || !Number.isFinite(seconds)) return;
    const value = positions();
    if (Number.isFinite(duration) && duration > 20 && seconds >= duration - 12)
      delete value[id];
    else if (seconds >= 5) value[id] = Math.floor(seconds);
    else return;
    write(KEYS.positions, value);
  }
  function sleepRemaining(end, now) {
    return Math.max(0, (Number(end) || 0) - now);
  }
  function sleepLabel(ms) {
    if (ms <= 0) return "Off";
    const min = Math.ceil(ms / 60000);
    return min < 60
      ? `${min} min`
      : `${Math.floor(min / 60)} hr${min % 60 ? ` ${min % 60} min` : ""}`;
  }
  function validateLibrary(meta, channels, groups) {
    if (
      !meta ||
      meta.platform !== "web" ||
      !/^[a-f0-9]{16}$/.test(meta.build_id)
    )
      throw new Error("This is not a valid PremiumTV web library.");
    if (
      !Array.isArray(channels) ||
      !channels.length ||
      !Array.isArray(groups) ||
      !groups.length
    )
      throw new Error("The library is empty or incomplete.");
    if (
      channels.some(
        (c) =>
          !c ||
          typeof c.name !== "string" ||
          !c.name ||
          typeof c.url !== "string" ||
          !/^https?:\/\//i.test(c.url) ||
          typeof c.group !== "string",
      )
    )
      throw new Error("The channel list contains an invalid entry.");
    if (
      groups.some(
        (g) => !g || typeof g.name !== "string" || !Number.isFinite(g.count),
      )
    )
      throw new Error("The category list is invalid.");
    return true;
  }
  /**
   * The channel key in a shareable address (`?channel=...`), or "".
   * The web library uses no router, so one query parameter is the whole
   * mechanism: it survives reloads, is copyable, and never disturbs the hash
   * tabs ("#channels", "#guide").
   */
  function channelParam(search) {
    try {
      const value = new URLSearchParams(search || "").get("channel");
      return value ? value.trim() : "";
    } catch (_) {
      return "";
    }
  }

  /** A copyable address for one channel, built from the current page address. */
  function channelLink(base, key) {
    const wanted = String(key == null ? "" : key).trim();
    if (!wanted) return "";
    try {
      const url = new URL(base);
      url.searchParams.set("channel", wanted);
      return url.href;
    } catch (_) {
      return "";
    }
  }
  /**
   * 1.1.37: the surprise pick. One channel from the list the viewer is looking
   * at, never a spare feed ("X (Backup 1)") and never the channel already
   * playing. A shelf with nothing else left returns null, so the caller can say
   * so instead of opening the same stream again.
   */
  const BACKUP_FEED = /\(Backup \d+\)\s*$/i;
  function surpriseChannel(channels, currentKey, random) {
    const pick = typeof random === "function" ? random : Math.random;
    const pool = (Array.isArray(channels) ? channels : []).filter(
      (channel) =>
        channel &&
        typeof channel.url === "string" &&
        channel.url &&
        !BACKUP_FEED.test(String(channel.name || "")) &&
        (!currentKey || channel.url !== currentKey),
    );
    if (!pool.length) return null;
    const index = Math.floor(pick() * pool.length);
    return pool[Math.min(Math.max(index, 0), pool.length - 1)];
  }
  const api = {
    KEYS,
    storage,
    read,
    write,
    normalize,
    matches,
    searchIndex,
    sortChannels,
    sortGroups,
    positions,
    resumeAt,
    savePosition,
    sleepRemaining,
    sleepLabel,
    validateLibrary,
    channelParam,
    channelLink,
    surpriseChannel,
    get persistent() {
      return persistent;
    },
  };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.PremiumStore = api;
})(typeof window !== "undefined" ? window : globalThis);
