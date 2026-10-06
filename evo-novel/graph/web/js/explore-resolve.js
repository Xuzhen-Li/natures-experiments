/**
 * Hash / path / markdown helpers for the science explorer (Node + browser).
 */
(function (root) {
  "use strict";

  var LEGACY_HASHES = {
    home: 1, story: 1, deeptime: 1, tree: 1, earth: 1, overview: 1
  };

  function resolveExploreEntry(hash, search) {
    var q = "";
    var period = null;
    try {
      q = new URLSearchParams(search || "");
      period = q.get("period");
    } catch (e) { period = null; }
    var h = String(hash || "").replace(/^#/, "");
    if (!period && h.indexOf("period=") === 0) {
      try { period = decodeURIComponent(h.slice(7)); } catch (e2) { period = h.slice(7); }
    }
    return {
      view: "explore",
      periodId: period || null,
      openAside: h === "story",
      knownHash: !h || !!LEGACY_HASHES[h] || h.indexOf("period=") === 0
    };
  }

  function resolveGraphPath(p) {
    if (!p) return null;
    if (/^https?:\/\//i.test(p)) return p;
    if (p.indexOf("../") === 0) return "../" + p;
    return "../" + p;
  }

  /** Drop chatbot “阅读提示 / 分项速写” tails from period essays. */
  function stripEssayMeta(src) {
    var t = String(src || "");
    var cutAt = -1;
    ["阅读提示", "Reading note", "分项速写"].forEach(function (m) {
      var i = t.indexOf(m);
      if (i >= 0 && (cutAt < 0 || i < cutAt)) cutAt = i;
    });
    if (cutAt < 0) return t;
    var head = t.slice(0, cutAt).replace(/[\s。．.；;：:]+$/, "");
    return head ? head + "。" : "";
  }

  /** Hide copy-pasted extant-tree caveats; the sheet says that once. */
  function uniqueUncertainty(list) {
    return (list || []).filter(function (u) {
      return u && !/树上仅为现存后裔/.test(String(u));
    });
  }

  var SITE_CAVEAT = "生命树只画现存后裔；地球贴图为示意；争议见各条来源。";

  /** Chapter/article URLs only — homepage roots do not pass the science gate. */
  var PAGE_SRC_RE = /openstax\.org\/books\/|evolution\.berkeley\.edu\/evolution-101|eol\.org\/pages\/|learn\.genetics\.utah\.edu\/content\/|education\.nationalgeographic\.org\/resource\/|stratigraphy\.org\/(chart|news)/i;

  function nzh(s) {
    return (String(s || "").match(/[\u4e00-\u9fff]/g) || []).length;
  }

  function introReady(rec) {
    if (!rec) return false;
    if (nzh(rec.zh) < 80) return false;
    var ew = String(rec.en || "").trim().split(/\s+/).filter(Boolean).length;
    if (ew < 40) return false;
    return (rec.sources || []).some(function (u) { return PAGE_SRC_RE.test(String(u)); });
  }

  function formatSourceHtml(urls) {
    return (urls || []).filter(Boolean).map(function (u) {
      var raw = String(u);
      var safe = escapeHtml(raw);
      if (!/^https?:\/\//i.test(raw)) return safe;
      return "<a href=\"" + safe + "\" target=\"_blank\" rel=\"noopener noreferrer\">" + safe + "</a>";
    }).join("<br>");
  }

  function normQuery(s) {
    return String(s || "").trim().toLowerCase().replace(/[_-]+/g, " ").replace(/\s+/g, " ");
  }

  function zhHead(zh) {
    var t = String(zh || "").trim();
    var m = t.match(/^([\u4e00-\u9fff]{2,8})[（(：:]/);
    if (m) return m[1];
    m = t.match(/^([\u4e00-\u9fff]{2,6})(?:是|为)/);
    if (m) return m[1];
    m = t.match(/^[\u4e00-\u9fff]{2,6}/);
    return m ? m[0] : "";
  }

  /** null until loadCladeSpine; then key → spine row. */
  var spineByKey = null;

  function loadCladeSpine(rows) {
    spineByKey = {};
    (rows || []).forEach(function (r) {
      if (r && r.key) spineByKey[normQuery(r.key)] = r;
    });
    return spineByKey;
  }

  function spineRowFor(name) {
    if (!spineByKey || !name) return null;
    return spineByKey[normQuery(name)] || null;
  }

  function introSpineKey(intro) {
    if (!intro) return "";
    if (typeof intro === "string") return normQuery(intro);
    if (intro.key) return normQuery(intro.key);
    return "";
  }

  function periodFromMa(periods, id) {
    if (!id || !periods) return null;
    for (var i = 0; i < periods.length; i++) {
      if (periods[i].id === id && typeof periods[i].from_ma === "number") {
        return periods[i].from_ma;
      }
    }
    return null;
  }

  /** Spine origin_ma when the row exists and origin_ma is set; else period_hint start. */
  function originMaForIntro(intro, periods) {
    var row = spineRowFor(introSpineKey(intro));
    if (row && row.origin_ma != null) return row.origin_ma;
    if (!intro || typeof intro === "string") return null;
    return periodFromMa(periods, intro.period_hint);
  }

  /** Cursor Ma older than the clade origin → not born yet. cursor ≤0 is present. */
  function isFutureClade(intro, cursorMa, periods) {
    if (!(cursorMa > 0)) return false;
    var origin = originMaForIntro(intro, periods);
    if (origin == null) return false;
    return cursorMa > origin;
  }

  /** Period whose from_ma >= ma > to_ma, or null. */
  function periodContainingMa(periods, ma) {
    if (ma == null || !periods) return null;
    for (var i = 0; i < periods.length; i++) {
      var p = periods[i];
      if (typeof p.from_ma !== "number" || typeof p.to_ma !== "number") continue;
      if (p.from_ma >= ma && ma > p.to_ma) return p;
    }
    return null;
  }

  function futureCladeMessage(intro, cursorMa, periods) {
    if (!isFutureClade(intro, cursorMa, periods)) return null;
    var hint = intro.period_hint;
    var row = spineRowFor(introSpineKey(intro));
    var fromSpine = !!(row && row.origin_ma != null);
    var when = hint;
    if (fromSpine) {
      var holder = periodContainingMa(periods, row.origin_ma);
      when = holder ? (holder.name_zh || holder.id) : (row.origin_ma + " Ma");
    } else {
      (periods || []).some(function (x) {
        if (x.id === hint) { when = x.name_zh || hint; return true; }
        return false;
      });
    }
    var lab = introLabel(intro, "") || "此支系";
    return "此支系尚未出现（" + lab + "），拨到" + when + "再来。";
  }

  function introLabel(rec, fallback) {
    if (rec && rec.label_zh) return rec.label_zh;
    return zhHead(rec && rec.zh) || fallback || "";
  }

  function destinationsForPeriod(periodId, intros, nodes, limit) {
    if (!periodId) return [];
    var unlimited = limit === 0;
    var cap = unlimited ? 0 : (limit == null ? 6 : limit);
    var byName = (intros && intros.by_name) || {};
    var seen = {};
    var out = [];
    function push(name, ott, pinpoint, label) {
      var key = normQuery(name || ott);
      if (!key || seen[key]) return;
      seen[key] = 1;
      out.push({
        name: name || null,
        ott: ott || null,
        pinpoint: pinpoint || null,
        label: label || name || String(ott)
      });
    }
    (nodes || []).forEach(function (n) {
      if (!n || n.period_id !== periodId) return;
      var sci = n.scientific_name || "";
      if (!sci && !n.ott) return;
      var intro = sci ? byName[normQuery(sci)] : null;
      var label = introLabel(intro, sci) || n.title;
      if (spineByKey) {
        var row = spineRowFor(sci);
        if (!row || row.ott == null) return;
        var pp = n.oz_pinpoint && String(n.oz_pinpoint).indexOf("=" + row.ott) >= 0
          ? n.oz_pinpoint : null;
        push(sci, row.ott, pp, label);
        return;
      }
      push(sci, n.unresolved ? null : n.ott, n.oz_pinpoint, label);
    });
    Object.keys(byName).forEach(function (k) {
      var intro = byName[k];
      if (!intro || intro.period_hint !== periodId || !introReady(intro)) return;
      if (spineByKey) {
        var row = spineRowFor(k);
        if (!row || row.ott == null) return;
        push(k, row.ott, null, introLabel(intro, k));
        return;
      }
      push(k, null, null, introLabel(intro, k));
    });
    return unlimited ? out : out.slice(0, cap);
  }

  function escapeHtml(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function buildNavCatalog(periods, intros, nodes) {
    var byTerm = {};
    function add(t, spec) {
      t = String(t || "").trim();
      if (t.length < 2) return;
      if (/^[a-z]{1,3}$/i.test(t)) return;
      var key = t.toLowerCase();
      var prev = byTerm[key];
      if (!prev || (!prev.ott && spec.ott)) {
        byTerm[key] = Object.assign({ t: t }, spec);
      }
    }
    (periods || []).forEach(function (p) {
      if (!p) return;
      add(p.name_zh, { period: p.id });
      add(p.name_en, { period: p.id });
    });
    var byName = (intros && intros.by_name) || {};
    Object.keys(byName).forEach(function (k) {
      if (!introReady(byName[k])) return;
      add(introLabel(byName[k], k), { name: k });
      add(k, { name: k });
    });
    (nodes || []).forEach(function (n) {
      if (!n) return;
      var spec = {
        name: n.scientific_name || null,
        ott: n.unresolved ? null : (n.ott || null),
        pinpoint: n.oz_pinpoint || null
      };
      add(n.scientific_name, spec);
      if (n.title && n.title.length >= 4) add(n.title, spec);
    });
    return Object.keys(byTerm).map(function (k) { return byTerm[k]; })
      .sort(function (a, b) { return b.t.length - a.t.length; });
  }

  /** Once the spine is loaded, a fly link needs that row's ott. Period links stay. */
  function flyLinkBlocked(term) {
    if (!term || (!term.name && term.ott == null)) return false;
    if (!spineByKey) return false;
    var row = spineRowFor(term.name);
    return !row || row.ott == null;
  }

  function linkifyNav(text, catalog) {
    var s = escapeHtml(text);
    if (!s || !catalog || !catalog.length) return s;
    var used = [];
    catalog.forEach(function (term, i) {
      var needle = escapeHtml(term.t);
      if (needle.length < 2 || s.indexOf(needle) < 0) return;
      var token = "\u0000" + i + "\u0000";
      var re = new RegExp(needle.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "g");
      s = s.replace(re, token);
      used.push({ i: i, term: term });
    });
    used.forEach(function (u) {
      var term = u.term;
      var token = "\u0000" + u.i + "\u0000";
      var plain = escapeHtml(term.t);
      if (flyLinkBlocked(term) && !term.period) {
        s = s.split(token).join(plain);
        return;
      }
      var attrs = "";
      if (term.period) attrs += " data-period=\"" + escapeHtml(term.period) + "\"";
      if (!flyLinkBlocked(term)) {
        if (term.name) attrs += " data-fly-name=\"" + escapeHtml(term.name) + "\"";
        if (term.ott) attrs += " data-fly-ott=\"" + escapeHtml(term.ott) + "\"";
        if (term.pinpoint) attrs += " data-fly-pp=\"" + escapeHtml(term.pinpoint) + "\"";
      }
      var html = "<button type=\"button\" class=\"navlink\"" + attrs + ">" + plain + "</button>";
      s = s.split(token).join(html);
    });
    return s;
  }

  function assemblePeriodBlocks(p, ctx) {
    ctx = ctx || {};
    var blocks = [];
    function add(s) {
      s = String(s || "").trim();
      if (!s || blocks.indexOf(s) >= 0) return;
      blocks.push(s);
    }
    if (!p) return blocks;
    var thick = ctx.thick && ctx.thick[p.id];
    if (thick) add(thick.zh);
    var eco = p.ecology || {};
    add(stripEssayMeta(eco.detail_zh || eco.summary_zh || p.blurb_zh || ""));
    add(eco.atmosphere_zh);
    add(eco.ocean_zh);
    add(eco.land_zh);
    add(eco.biota_zh);
    var dests = destinationsForPeriod(p.id, ctx.intros, ctx.nodes, 0);
    var byName = (ctx.intros && ctx.intros.by_name) || {};
    dests.forEach(function (d) {
      var intro = d.name ? byName[normQuery(d.name)] : null;
      if (intro && introReady(intro)) add(intro.zh);
    });
    (ctx.nodes || []).forEach(function (n) {
      if (n && n.period_id === p.id && n.card_zh) add(n.card_zh);
    });
    var periods = ctx.periods || [];
    var i = -1;
    for (var n = 0; n < periods.length; n++) {
      if (periods[n].id === p.id) { i = n; break; }
    }
    if (i > 0) {
      add("上一纪是" + periods[i - 1].name_zh + "（" + periods[i - 1].name_en + "）。时间条再往左，地球更老。");
    }
    if (i >= 0 && i < periods.length - 1) {
      add("下一纪是" + periods[i + 1].name_zh + "（" + periods[i + 1].name_en + "）。时间条往右，走向更近的现在。");
    }
    return blocks;
  }

  function blocksToHtml(blocks, catalog) {
    return (blocks || []).map(function (b) {
      return "<p>" + linkifyNav(b, catalog) + "</p>";
    }).join("");
  }

  function assembleAtlasHtml(ctx) {
    ctx = ctx || {};
    var catalog = ctx.catalog || buildNavCatalog(ctx.periods, ctx.intros, ctx.nodes);
    return (ctx.periods || []).map(function (p) {
      var body = blocksToHtml(assemblePeriodBlocks(p, ctx), catalog);
      var ma = (p.from_ma != null ? p.from_ma : "") + "–" + (p.to_ma != null ? p.to_ma : "") + " Ma";
      return "<section class=\"guide-era\" data-period-id=\"" + escapeHtml(p.id) + "\">" +
        "<h3>" + escapeHtml(p.name_zh || p.id) +
        " <span class=\"en\">" + escapeHtml(p.name_en || "") + "</span>" +
        " <span class=\"ma\">" + escapeHtml(ma) + "</span></h3>" +
        body + "</section>";
    }).join("");
  }

  function renderSimpleMd(src) {
    var t = String(src || "").replace(/\r\n/g, "\n");
    t = t.replace(/^---\n[\s\S]*?\n---\n/, "");
    t = t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    var lines = t.split("\n");
    var html = [];
    var para = [];
    function flush() {
      if (para.length) {
        html.push("<p>" + para.join("<br>") + "</p>");
        para = [];
      }
    }
    lines.forEach(function (line) {
      var m = line.match(/^(#{1,3})\s+(.*)$/);
      if (m) {
        flush();
        var n = m[1].length + 2;
        html.push("<h" + n + ">" + m[2] + "</h" + n + ">");
        return;
      }
      if (!String(line).trim()) { flush(); return; }
      para.push(line);
    });
    flush();
    return html.join("");
  }

  function timeViewPoints(intros, periods, nodes) {
    var ottByName = {};
    (nodes || []).forEach(function (n) {
      var k = String(n.scientific_name || "").toLowerCase();
      if (k && n.ott) ottByName[k] = n.ott;
    });
    var by = (intros && intros.by_name) || {};
    var out = [];
    Object.keys(by).forEach(function (k) {
      var rec = by[k];
      if (!introReady(rec)) return;
      var origin = originMaForIntro({ key: k, period_hint: rec.period_hint }, periods);
      if (origin == null) return;
      var spineOtt = spineRowFor(k);
      out.push({
        name: k,
        label: introLabel(rec, k),
        originMa: origin,
        periodHint: rec.period_hint,
        ott: (spineOtt && spineOtt.ott != null) ? spineOtt.ott : (ottByName[k] || null)
      });
    });
    out.sort(function (a, b) { return b.originMa - a.originMa; });
    return out;
  }

  function timeViewVisible(points, cursorMa) {
    return (points || []).filter(function (p) {
      return !(cursorMa > 0) || cursorMa <= p.originMa;
    });
  }

  /** id → name_zh for crossings (and laterals, when they have a Chinese name). */
  function crossingNames(network) {
    var map = {};
    ["crossings", "laterals"].forEach(function (key) {
      var rows = network && network[key];
      if (!Array.isArray(rows)) return;
      rows.forEach(function (row) {
        if (!row || !row.id || !row.name_zh) return;
        map[row.id] = String(row.name_zh);
      });
    });
    return map;
  }

  /**
   * Chapters of one period, in outline order.
   * Primary runs split when the lane changes. Side lanes collapse to one bucket each.
   * Returns null when the period has no chapters.
   */
  function groupPeriodStories(chapters, periodId, tagNames) {
    var names = tagNames || {};
    var rows = [];
    (chapters || []).forEach(function (ch) {
      if (ch && ch.period === periodId) rows.push(ch);
    });
    if (!rows.length) return null;
    var primary = [];
    var sides = [];
    var sideByLane = {};

    function present(ch) {
      var labels = [];
      (ch.tags || []).forEach(function (id) {
        if (names[id]) labels.push(names[id]);
      });
      return {
        id: ch.id,
        title: ch.title || "",
        science: ch.science || "",
        hook: ch.hook || "",
        pending: !!ch.pending,
        tags: (ch.tags || []).slice(),
        tag_names: labels,
        lane: ch.lane,
        lane_name_zh: ch.lane_name_zh || ch.lane || ""
      };
    }

    rows.forEach(function (ch) {
      var item = present(ch);
      if (ch.primary) {
        var last = primary.length ? primary[primary.length - 1] : null;
        if (!last || last.lane !== ch.lane) {
          last = { lane: ch.lane, lane_name_zh: item.lane_name_zh, chapters: [] };
          primary.push(last);
        }
        last.chapters.push(item);
        return;
      }
      var bucket = sideByLane[ch.lane];
      if (!bucket) {
        bucket = { lane: ch.lane, lane_name_zh: item.lane_name_zh, chapters: [] };
        sideByLane[ch.lane] = bucket;
        sides.push(bucket);
      }
      bucket.chapters.push(item);
    });
    if (!primary.length && !sides.length) return null;
    return { primary: primary, sides: sides };
  }

  var api = {
    LEGACY_HASHES: LEGACY_HASHES,
    SITE_CAVEAT: SITE_CAVEAT,
    resolveExploreEntry: resolveExploreEntry,
    resolveGraphPath: resolveGraphPath,
    stripEssayMeta: stripEssayMeta,
    uniqueUncertainty: uniqueUncertainty,
    zhHead: zhHead,
    introLabel: introLabel,
    loadCladeSpine: loadCladeSpine,
    originMaForIntro: originMaForIntro,
    isFutureClade: isFutureClade,
    futureCladeMessage: futureCladeMessage,
    nzh: nzh,
    introReady: introReady,
    formatSourceHtml: formatSourceHtml,
    destinationsForPeriod: destinationsForPeriod,
    escapeHtml: escapeHtml,
    buildNavCatalog: buildNavCatalog,
    linkifyNav: linkifyNav,
    assemblePeriodBlocks: assemblePeriodBlocks,
    blocksToHtml: blocksToHtml,
    assembleAtlasHtml: assembleAtlasHtml,
    renderSimpleMd: renderSimpleMd,
    timeViewPoints: timeViewPoints,
    timeViewVisible: timeViewVisible,
    crossingNames: crossingNames,
    groupPeriodStories: groupPeriodStories
  };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.EvoExploreResolve = api;
})(typeof window !== "undefined" ? window : global);
