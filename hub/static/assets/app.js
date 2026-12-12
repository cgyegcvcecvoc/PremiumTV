/* PremiumTV Download Hub front-end */
(function () {
  "use strict";

  var $ = function (s, el) { return (el || document).querySelector(s); };

  function fmtSize(b) {
    if (b == null) return "";
    if (b >= 1 << 30) return (b / (1 << 30)).toFixed(2) + " GB";
    if (b >= 1 << 20) return (b / (1 << 20)).toFixed(1) + " MB";
    if (b >= 1 << 10) return Math.round(b / 1024) + " KB";
    return b + " B";
  }
  function fmtNum(n) { return n == null ? "—" : n.toLocaleString("en-US"); }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  /* ---- copy to clipboard with toast ---- */
  var toastTimer;
  function toast(msg) {
    var t = $("#toast");
    t.textContent = msg;
    t.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.classList.remove("show"); }, 1800);
  }
  function copy(text) {
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy"); toast("Copied!"); }
      catch (e) { toast("Copy failed — long-press the link instead"); }
      document.body.removeChild(ta);
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { toast("Copied!"); }, fallback);
    } else fallback();
  }
  document.addEventListener("click", function (e) {
    var el = e.target.closest("[data-copy]");
    if (el) { e.preventDefault(); copy(el.getAttribute("data-copy")); }
  });

  /* ---- mobile nav ---- */
  $("#nav-toggle").addEventListener("click", function () { $("#nav").classList.toggle("open"); });
  $("#nav").addEventListener("click", function () { $("#nav").classList.remove("open"); });

  /* ---- render helpers ---- */
  function copyBtn(url, label) {
    return '<button class="chip-btn" data-copy="' + esc(url) + '">' + (label || "Copy URL") + "</button>";
  }
  function dlBtn(href, label, primary) {
    return '<a class="chip-btn' + (primary ? " primary" : "") + '" href="' + esc(href) + '" download>' + (label || "⬇ Download") + "</a>";
  }

  function plCard(p) {
    var meta = [];
    if (p.channels) meta.push(fmtNum(p.channels) + " channels");
    meta.push(fmtSize(p.size));
    return (
      '<div class="pl-card">' +
      "<h4>" + esc(p.label) + "</h4>" +
      '<div class="pl-meta">' + meta.join(" · ") + " · <code>" + esc(p.name) + "</code></div>" +
      '<p class="pl-desc">' + esc(p.desc || "") + "</p>" +
      '<div class="pl-actions">' + dlBtn(p.dl + "?dl=1", "⬇ Download", true) +
      (p.raw ? copyBtn(p.raw) : "") + "</div></div>"
    );
  }

  fetch("data.json").then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); }).then(function (D) {
    /* Filter previews by channel, not by version: 1.1.x has stable releases. */
    function retired(entry) {
      return entry && entry.channel === "Preview";
    }
    D.android = (D.android || []).filter(function (a) { return !retired(a); });
    D.macos = (D.macos || []).filter(function (m) { return !retired(m); });

    /* ---- hero stats ---- */
    if (D.server) {
      var ha = $("#hero-actions");
      var zipBtn = document.createElement("a");
      zipBtn.className = "btn btn-ghost";
      zipBtn.href = "/get/bundles/premiumtv-hub-static-site.zip";
      zipBtn.setAttribute("download", "");
      zipBtn.style.borderColor = "rgba(245,192,68,.6)";
      zipBtn.style.color = "#f5c044";
      zipBtn.textContent = "🚀 Download this site (deploy zip)";
      ha.appendChild(zipBtn);
    }
    $("#stat-channels").textContent = fmtNum(D.stats.working);
    $("#stat-countries").textContent = fmtNum(D.stats.countries);
    $("#stat-links").textContent = fmtNum(D.stats.unique);
    $("#hero-meta").textContent =
      "Library last re-checked " + D.stats.updated_local + " (" + D.stats.run_label + "). Hub data built " + D.generated_utc + ".";
    $("#footer-updated").textContent = " Library updated " + D.stats.updated + ".";
    $("#about-stats").innerHTML =
      "Right now: <strong>" + fmtNum(D.stats.working) + " working channels</strong> out of " +
      fmtNum(D.stats.unique) + " unique links checked, split across <strong>" + fmtNum(D.stats.countries) +
      " countries</strong> and " + fmtNum(D.stats.categories) + "+ category playlists, with XMLTV guide data for most of the lineup.";

    /* ---- apps: featured cards ---- */
    var stableApk = null;
    D.android.forEach(function (a) {
      if (!stableApk && a.channel === "Stable") stableApk = a;
    });

    var macStable = D.macos.find(function (m) { return m.channel === "Stable"; });
    var appCards = "";

    function absUrl(dl) { return /^https?:/.test(dl) ? dl : location.origin + dl; }

    if (stableApk) {
      appCards +=
        '<div class="app-card featured"><span class="badge stable">Stable</span>' +
        "<h3>Android TV · Fire TV</h3>" +
        '<p class="app-kind">APK · v' + esc(stableApk.version) + (stableApk.size ? " · " + fmtSize(stableApk.size) : "") + "</p>" +
        '<p class="app-desc">' + esc(stableApk.desc) + "</p>" +
        '<div class="app-actions"><div class="dl-row"><span class="fname">' + esc(stableApk.name) + "</span>" +
        '<a class="dl" href="' + esc(stableApk.dl) + '" download>⬇ APK</a></div>' +
        '<div class="dl-row"><span class="fname">Direct link for the Downloader app</span>' +
        '<a class="dl alt2" href="#" data-copy="' + esc(absUrl(stableApk.dl)) + '">Copy link</a></div></div></div>';
    }
    if (macStable) {
      var dmg = macStable.assets[0], dmgIntel = macStable.assets[2];
      appCards +=
        '<div class="app-card"><span class="badge stable">Stable</span>' +
        "<h3>macOS</h3>" +
        '<p class="app-kind">DMG / PKG · v' + esc(macStable.version) + " · ~135 MB</p>" +
        '<p class="app-desc">' + esc(macStable.desc) + "</p>" +
        '<div class="app-actions">' +
        '<div class="dl-row"><span class="fname">Apple Silicon (M-series)</span><a class="dl" href="' + esc(dmg.url) + '">⬇ DMG</a></div>' +
        '<div class="dl-row"><span class="fname">Intel Macs</span><a class="dl" href="' + esc(dmgIntel.url) + '">⬇ DMG</a></div>' +
        "</div></div>";
    }
    $("#app-grid").innerHTML = appCards;

    /* ---- apps: full APK table ---- */
    $("#apk-table tbody").innerHTML = D.android.map(function (a) {
      return "<tr><td><strong>v" + esc(a.version) + "</strong></td><td>" + esc(a.channel) + "</td><td>" +
        (a.size ? fmtSize(a.size) : "—") + '</td><td>' + (a.sha256 ? '<span class="hash">' + esc(a.sha256) + '</span>' : '<a href="' + esc(a.checksums) + '">Release checksums</a>') + "</td><td>" +
        '<a class="chip-btn primary" href="' + esc(a.dl) + '" download>⬇ APK</a></td></tr>';
    }).join("");

    /* ---- apps: all mac installers ---- */
    $("#mac-list").innerHTML = D.macos.map(function (m) {
      var compat = m.compat_of ? " <span class='meta'>(same build as PremiumTV " + esc(m.compat_of) + ")</span>" : "";
      return "<h4 style='margin:10px 0 8px'>PremiumTV " + esc(m.version) + " — " + esc(m.channel) + "</h4>" + compat +
        m.assets.map(function (a) {
          return '<div class="dl-row" style="margin-bottom:8px"><span class="fname">' + esc(a.label) +
            ' <span class="meta">(' + esc(a.name) + ')</span></span><a class="dl" href="' + esc(a.url) + '">⬇ Download</a></div>';
        }).join("");
    }).join("");

    /* ---- apps: all linux installers (1.1.18) ---- */
    $("#linux-list").innerHTML = (D.linux || []).map(function (m) {
      return "<h4 style='margin:10px 0 8px'>PremiumTV " + esc(m.version) + " — " + esc(m.channel) + "</h4>" +
        (m.desc ? "<p class='meta'>" + esc(m.desc) + "</p>" : "") +
        m.assets.map(function (a) {
          return '<div class="dl-row" style="margin-bottom:8px"><span class="fname">' + esc(a.label) +
            ' <span class="meta">(' + esc(a.name) + ')</span></span><a class="dl" href="' + esc(a.url) + '">⬇ Download</a></div>';
        }).join("");
    }).join("");

    /* ---- featured playlists & bundles ---- */
    $("#featured-grid").innerHTML = D.featured.map(plCard).join("");
    var bundleCards = D.bundles.map(function (b) {
      return '<div class="pl-card"><h4>' + esc(b.label) + "</h4>" +
        '<div class="pl-meta">' + b.files + " files · " + fmtSize(b.size) + " zipped</div>" +
        '<p class="pl-desc">' + esc(b.desc) + "</p>" +
        '<div class="pl-actions">' + dlBtn(b.dl, "⬇ Download zip", true) + "</div></div>";
    }).join("");
    if (D.server) {
      bundleCards +=
        '<div class="pl-card" style="border-color:rgba(245,192,68,.5)"><h4>🚀 This website, ready to deploy</h4>' +
        '<div class="pl-meta">static copy · ~38 MB zipped</div>' +
        '<p class="pl-desc">The whole hub as a plain folder of files. Unzip it, drag the folder into app.netlify.com/drop (free), and you get a permanent URL — no server, no card, no GitHub Pages.</p>' +
        '<div class="pl-actions"><a class="chip-btn primary" href="/get/bundles/premiumtv-hub-static-site.zip" download>⬇ Download site zip</a></div></div>';
    }
    $("#bundle-grid").innerHTML = bundleCards;

    /* ---- categories: a list, channel count small on the right ---- */
    function renderCats(which) {
      var list = D.categories[which] || [];
      $("#cat-list").innerHTML = '<ul class="cat-list">' + list.map(function (c) {
        return '<li class="cat-row"><span class="cat-row-name">' + esc(c.label) + "</span>" +
          '<span class="cat-row-actions"><a href="' + esc(c.dl + "?dl=1") + '" download>⬇</a>' +
          (c.raw ? ' <a href="#" data-copy="' + esc(c.raw) + '" title="Copy playlist URL">🔗</a>' : "") +
          '</span><span class="n lineup-count">' + fmtNum(c.channels) + "</span></li>";
      }).join("") + "</ul>";
    }
    renderCats("published");
    document.querySelectorAll("#cat-tabs .tab").forEach(function (t) {
      t.addEventListener("click", function () {
        document.querySelectorAll("#cat-tabs .tab").forEach(function (x) { x.classList.remove("active"); });
        t.classList.add("active");
        renderCats(t.getAttribute("data-cat"));
      });
    });

    /* ---- countries ---- */
    var grid = $("#country-grid");
    function countryCard(c) {
      return '<div class="country-card" data-name="' + esc(c.label.toLowerCase()) + '">' +
        '<div class="cname">' + esc(c.label) + "</div>" +
        '<div class="cmeta">' + fmtNum(c.channels) + " channels · " + fmtSize(c.size) + "</div>" +
        '<div class="pl-actions">' +
        dlBtn(c.dl + "?dl=1", "⬇ M3U", true) +
        (c.raw ? copyBtn(c.raw, "Copy URL") : "") +
        (c.epg ? '<a class="chip-btn" href="' + esc(c.epg + "?dl=1") + '" download title="XMLTV guide (' + fmtSize(c.epg_size) + ')">Guide</a>' : "") +
        "</div></div>";
    }
    function renderCountries(q) {
      var qq = (q || "").trim().toLowerCase();
      var aliases = { uk: "united kingdom", us: "usa", uae: "united arab emirates" };
      if (aliases[qq]) qq = aliases[qq];
      var list = D.countries.filter(function (c) {
        return !qq || c.label.toLowerCase().indexOf(qq) !== -1;
      });
      // Put the big ones first when not searching
      if (!qq) {
        var pin = ["USA", "United Kingdom", "Canada", "India", "China", "Germany", "France", "Spain", "Mexico", "Brazil", "Australia", "Italy"];
        list = list.slice().sort(function (a, b) {
          var ia = pin.indexOf(a.label), ib = pin.indexOf(b.label);
          ia = ia === -1 ? 99 : ia; ib = ib === -1 ? 99 : ib;
          return ia - ib || a.label.localeCompare(b.label);
        });
      }
      grid.innerHTML = list.length
        ? list.map(countryCard).join("")
        : '<div class="country-empty">No playlist for that search — try the "Everything" playlist above, or the International playlist.</div>';
    }
    renderCountries("");
    $("#country-search").addEventListener("input", function (e) { renderCountries(e.target.value); });

    /* ---- EPG ---- */
    $("#epg-grid").innerHTML = D.epg.map(function (g) {
      return '<div class="pl-card"><h4>' + esc(g.label) + "</h4>" +
        '<div class="pl-meta">' + fmtSize(g.size) + " · <code>" + esc(g.name) + "</code></div>" +
        '<p class="pl-desc">XMLTV format — paste into any player that asks for an EPG URL, or download the file.</p>' +
        '<div class="pl-actions">' + dlBtn(g.dl + "?dl=1", "⬇ Download", true) + copyBtn(g.raw) + "</div></div>";
    }).join("");
  }).catch(function (err) {
    $("#hero-meta").textContent = "Could not load library data (" + err + "). Try refreshing.";
  });

  /* ---- scraper health: its own request, its own failure path ----
     playlists/status.json is rewritten by every scrape run, so it is fetched
     directly instead of waiting for a data.json rebuild. This chain never
     touches the library render above: a missing snapshot (static exports
     have no /get route) or a failed request just leaves the strip hidden,
     and downloads keep working. */
  /* Per-source verification. status.json publishes the five lowest rates in
     `sources.lowest`; older snapshots only carry the full `verification` map,
     so recompute from it rather than showing nothing. A source with fewer
     than 10 probed links is not judged - the same floor the demotion rule
     uses - so a 0-of-3 sample never appears as "the worst source". */
  function pct(rate) { return Math.round((rate || 0) * 100) + "%"; }

  function lowestSources(src) {
    var rows = src.lowest;
    if (!Array.isArray(rows)) {
      rows = [];
      var detail = src.verification || {};
      Object.keys(detail).forEach(function (name) {
        var item = detail[name] || {};
        if (item.rate == null || (item.probed || 0) < 10) return;
        rows.push({ name: name, working: item.working, probed: item.probed, rate: item.rate });
      });
      rows.sort(function (a, b) { return a.rate - b.rate || (a.name < b.name ? -1 : 1); });
      rows = rows.slice(0, 5);
    }
    return rows.filter(function (row) { return row && row.rate != null; });
  }

  function renderVerification(rows) {
    var list = $("#source-verification");
    if (!list) return;
    list.textContent = "";
    if (!rows.length) { list.hidden = true; return; }
    rows.forEach(function (row) {
      var li = document.createElement("li");
      li.className = row.rate <= 0 ? "sv-critical" : (row.rate < 0.1 ? "sv-low" : "");
      var name = document.createElement("span");
      name.className = "sv-name";
      name.textContent = row.name;
      var rate = document.createElement("span");
      rate.className = "sv-rate";
      rate.textContent = " " + fmtNum(row.working) + "/" + fmtNum(row.probed) + " working (" + pct(row.rate) + ")";
      li.appendChild(name);
      li.appendChild(rate);
      list.appendChild(li);
    });
    list.hidden = false;
  }

  fetch("/get/playlists/status.json")
    .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
    .then(function (S) {
      var el = $("#scraper-status");
      if (!el || !S || !S.run || !S.run.status) return;
      var tone = { success: "ok", warning: "warn", failed: "fail" }[S.run.status] || "idle";
      var bits = [];
      var ch = S.channels || {};
      if (ch.published != null) bits.push(fmtNum(ch.published) + " published");
      if (ch.working != null) bits.push(fmtNum(ch.working) + " working");
      if (S.verify && S.verify.pass_rate != null) {
        bits.push("verify " + Math.round(S.verify.pass_rate * 100) + "%");
      }
      var src = S.sources || {};
      if (src.total) bits.push(((src.counts || {}).ok || 0) + "/" + src.total + " sources ok");
      var lowest = lowestSources(src);
      if (lowest.length) bits.push("lowest source " + pct(lowest[0].rate));
      el.textContent = "Scraper run " + S.run.status +
        (S.run.label ? " — " + S.run.label : "") +
        (bits.length ? " · " + bits.join(" · ") : "");
      el.className = "scraper-status tone-" + tone;
      el.hidden = false;
      renderVerification(lowest);
    })
    .catch(function () { /* optional data: the strip stays hidden, no error UI */ });
})();
