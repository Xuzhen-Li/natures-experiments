/**
 * EVO science explorer — single-layer shell.
 * Tree is the stage; Earth is an orb; essays live in an on-demand sheet.
 */
(function (root) {
  "use strict";

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  var LAYER_KIND = {
    first_appearance: "首现",
    event: "事件",
    environment: "环境",
    life: "生物"
  };

  function layerSourceHtml(item) {
    if (!item || !item.source) return "";
    var url = item.url;
    if (url && /^https?:\/\//i.test(String(url))) {
      return '<span class="src"><a href="' + esc(url) + '" target="_blank" rel="noopener">' +
        esc(item.source) + "</a></span>";
    }
    return '<span class="src">' + esc(item.source) + "</span>";
  }

  function layerCluesHtml(items) {
    var list = [];
    (items || []).forEach(function (item) {
      if (!item || !String(item.text || "").trim()) return;
      list.push(item);
    });
    if (!list.length) return "";
    var lis = list.map(function (item) {
      var kind = LAYER_KIND[item.kind];
      var kindHtml = kind ? '<span class="layer-kind">' + kind + "</span>" : "";
      return "<li>" + kindHtml + esc(item.text) + layerSourceHtml(item) + "</li>";
    }).join("");
    return '<section class="layer-clues"><h4>这一纪的线索</h4><ul class="layer-list">' +
      lis + "</ul></section>";
  }

  function storyDetailHtml(ch) {
    var bits = [];
    if (ch.science) {
      bits.push('<p><span class="story-k">科学点</span>' + esc(ch.science) + "</p>");
    }
    if (ch.hook) {
      bits.push('<p><span class="story-k">故事钩子</span>' + esc(ch.hook) + "</p>");
    }
    var badges = [];
    if (ch.pending) badges.push('<span class="badge warn">待确认</span>');
    (ch.tag_names || []).forEach(function (name) {
      badges.push('<span class="badge">' + esc(name) + "</span>");
    });
    if (badges.length) bits.push('<div class="badges">' + badges.join("") + "</div>");
    return bits.join("");
  }

  function storyListHtml(chapters, listId) {
    var idAttr = listId ? ' id="' + esc(listId) + '"' : "";
    return '<ul class="story-list"' + idAttr + ">" + (chapters || []).map(function (ch) {
      return '<li><details class="story-chap"><summary>' + esc(ch.id) + " " + esc(ch.title) +
        "</summary><div class=\"story-detail\">" + storyDetailHtml(ch) + "</div></details></li>";
    }).join("") + "</ul>";
  }

  /** Fetch payload → chapter rows. A missing file, a bad body, or a non-array yields []. */
  function chaptersFromOutline(data) {
    if (!data || !Array.isArray(data.chapters)) return [];
    return data.chapters;
  }

  /** First paint has no rendered id, so it still draws. The same id does not redraw. */
  function shouldRenderPeriodSheet(renderedId, periodId) {
    return renderedId !== periodId;
  }

  /** Compact primary lists, then one collapsed line per side lane. Empty → "". */
  function periodStoriesHtml(grouped) {
    if (!grouped) return "";
    var primary = grouped.primary || [];
    var sides = grouped.sides || [];
    if (!primary.length && !sides.length) return "";
    var html = '<details class="period-stories" open><summary><h4>这一纪的故事</h4></summary>';
    primary.forEach(function (group) {
      html += '<div class="story-primary"><h5>主线 · ' + esc(group.lane_name_zh || group.lane) +
        "</h5>" + storyListHtml(group.chapters) + "</div>";
    });
    sides.forEach(function (group, index) {
      var n = (group.chapters || []).length;
      var listId = "story-side-" + String(group.lane || index);
      html += '<div class="story-side"><button type="button" class="story-side-toggle" aria-expanded="false" aria-controls="' +
        esc(listId) + '">' + esc(group.lane_name_zh || group.lane) + " · " + n + " 章</button>" +
        storyListHtml(group.chapters, listId) + "</div>";
    });
    return html + "</details>";
  }

  function extinctionCitations(source) {
    return String(source || "").split("；").map(function (s) { return s.trim(); }).filter(Boolean);
  }

  /** Sheet line: first citation, ~60 chars, plus a pointer at the 来源 tab. */
  function compactExtinctionSource(source) {
    var cites = extinctionCitations(source);
    if (!cites.length) return "";
    var first = cites[0];
    var truncated = first.length > 60;
    var shown = truncated ? first.slice(0, 60) + "…" : first;
    var hint = (truncated || cites.length > 1) ? "（更多见来源）" : "";
    return esc(shown) + hint;
  }

  function extinctionSourceFullHtml(source) {
    return extinctionCitations(source).map(function (c) { return esc(c); }).join("<br>");
  }

  function openExtinctionToast(periodId) {
    return periodId ? { periodId: periodId, open: true } : { periodId: null, open: false };
  }

  /** Close when the clock leaves the period that opened the toast. */
  function nextExtinctionToast(toast, periodId) {
    if (toast && toast.open && toast.periodId && toast.periodId !== periodId) {
      return { periodId: null, open: false };
    }
    if (toast && toast.open && toast.periodId) {
      return { periodId: toast.periodId, open: true };
    }
    return { periodId: null, open: false };
  }

  function extinctionLineHtml(p) {
    var x = p && p.extinction;
    if (!x || !String(x.name_zh || "").trim()) return "";
    var line = esc(x.name_zh) + "：属损失 " + esc(x.genus_loss_pct) + "，种损失 " + esc(x.species_loss_pct);
    var src = x.source ? ' <span class="src">' + compactExtinctionSource(x.source) + "</span>" : "";
    return '<p class="ext-line">' + line + src + "</p>";
  }

  function formatLinkedSources(sources, sourcesLink, formatSourceHtml) {
    var linkMap = sourcesLink || {};
    return (sources || []).filter(Boolean).map(function (src) {
      var raw = String(src);
      var meta = linkMap[raw];
      var url = meta && meta.url;
      if (url && /^https?:\/\//i.test(String(url))) {
        var label = meta.label != null && String(meta.label) !== "" ? String(meta.label) : raw;
        return '<a href="' + esc(url) + '" target="_blank" rel="noopener">' + esc(label) + "</a>";
      }
      if (typeof formatSourceHtml === "function") return formatSourceHtml([raw]);
      if (/^https?:\/\//i.test(raw)) {
        return '<a href="' + esc(raw) + '" target="_blank" rel="noopener noreferrer">' + esc(raw) + "</a>";
      }
      return esc(raw);
    }).join("<br>");
  }

  function periodBadgesHtml(p, labels) {
    var L = labels || {};
    var climate = (L.climate && L.climate[p.climate]) || p.climate || "—";
    var ice = (L.ice && L.ice[p.ice]) || p.ice || "—";
    var sea = (L.sea && L.sea[p.sea_level]) || p.sea_level || "—";
    var badges = [
      '<span class="badge">' + esc(climate) + "</span>",
      '<span class="badge">冰 · ' + esc(ice) + "</span>",
      '<span class="badge">海 · ' + esc(sea) + "</span>"
    ];
    if (p.o2_badge === true && p.o2_pct != null) {
      badges.push('<span class="badge">O₂ ≈ ' + esc(p.o2_pct) + "%</span>");
    }
    if (p.co2_ppm != null) badges.push('<span class="badge">CO₂ ≈ ' + esc(p.co2_ppm) + " ppm</span>");
    return '<div class="badges">' + badges.join("") + "</div>";
  }

  /** Drop the opening block only when that exact text already sits inside detail_zh. */
  function dropDuplicateLead(blocks, detailZh, essayText) {
    var out = (blocks || []).slice();
    if (out.length < 2) return out;
    var detail = String(detailZh || "");
    var lead = String(out[0] || "").trim();
    var essay = String(essayText == null ? "" : essayText).trim();
    if (!lead || !detail) return out;
    if (essay && lead === essay) return out;
    if (detail.indexOf(lead) >= 0) out.shift();
    return out;
  }

  function periodProseHtml(p, ctx, catalog, resolve) {
    var eco = (p && p.ecology) || {};
    var detail = eco.detail_zh || "";
    var essay = String(resolve.stripEssayMeta(detail || eco.summary_zh || (p && p.blurb_zh) || "")).trim();
    var blocks = dropDuplicateLead(resolve.assemblePeriodBlocks(p, ctx), detail, essay);
    var idx = essay ? blocks.indexOf(essay) : -1;
    var head = idx >= 0 ? blocks.slice(0, idx + 1) : blocks;
    var tail = idx >= 0 ? blocks.slice(idx + 1) : [];
    var stories = "";
    if (resolve && resolve.groupPeriodStories && ctx && ctx.outlineChapters) {
      stories = periodStoriesHtml(resolve.groupPeriodStories(
        ctx.outlineChapters, p && p.id, ctx.tagNames || {}
      ));
    }
    return resolve.blocksToHtml(head, catalog) +
      layerCluesHtml(p && p.layer_zh) +
      stories +
      extinctionLineHtml(p) +
      resolve.blocksToHtml(tail, catalog);
  }

  var shellApi = {
    esc: esc,
    layerCluesHtml: layerCluesHtml,
    periodStoriesHtml: periodStoriesHtml,
    chaptersFromOutline: chaptersFromOutline,
    shouldRenderPeriodSheet: shouldRenderPeriodSheet,
    extinctionLineHtml: extinctionLineHtml,
    extinctionSourceFullHtml: extinctionSourceFullHtml,
    openExtinctionToast: openExtinctionToast,
    nextExtinctionToast: nextExtinctionToast,
    formatLinkedSources: formatLinkedSources,
    periodBadgesHtml: periodBadgesHtml,
    dropDuplicateLead: dropDuplicateLead,
    periodProseHtml: periodProseHtml
  };
  if (typeof module !== "undefined" && module.exports) module.exports = shellApi;
  if (root) root.EvoExploreShell = shellApi;
  if (typeof document === "undefined") return;

  var T = root.EvoExploreTime;
  var R = root.EvoExploreResolve;
  if (!T || !R) {
    console.error("explore-time / explore-resolve missing");
    return;
  }

  var treeFrame = document.getElementById("paneTree");
  var earthFrame = document.getElementById("paneEarth");
  var scrub = document.getElementById("scrub");
  var label = document.getElementById("label");
  var hook = document.getElementById("hook");
  var hookTimer = null;
  var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  var storyNodes = [];
  var outlineChapters = [];
  var tagNames = {};
  var renderedPeriodId = null;
  var intros = { by_name: {} };
  var thickBlurbs = {};
  var navCatalog = [];
  var lastTap = null;
  var sheetTab = "guide";
  var extToast = { periodId: null, open: false };
  var entry = R.resolveExploreEntry(location.hash, location.search);
  var viewMode = "spiral";
  var timePoints = [];

  function frameApi(frame, name) {
    try { return frame && frame.contentWindow && frame.contentWindow[name]; }
    catch (e) { return null; }
  }

  var clock = T.createClock({
    getTree: function () { return frameApi(treeFrame, "EvoTree"); },
    getEarth: function () { return frameApi(earthFrame, "EvoEarth") || frameApi(earthFrame, "EarthGlobe"); },
    onApply: onPeriodApply,
    onExtinction: showExtinction,
    onPlayChange: function () { syncPlayBtn(); }
  });

  function checkApi() {
    fetch("/API/node_details.json?leaf_ids=1").then(function (r) {
      if (!r.ok) showApiBanner();
    }).catch(showApiBanner);
  }

  function showApiBanner() {
    var el = document.getElementById("apiBanner");
    if (el) el.classList.add("show");
  }

  function onPeriodApply(p, idx, prev) {
    if (!p) return;
    var nextToast = nextExtinctionToast(extToast, p.id);
    if (extToast.open && !nextToast.open) {
      var extBox = document.getElementById("extCallout");
      if (extBox) extBox.classList.remove("show");
    }
    extToast = nextToast;
    scrub.value = idx;
    label.innerHTML =
      '<span class="sw" style="background:' + esc(p.band_color || "#888") + '"></span>' +
      "<b>" + esc(p.name_zh) + "</b> <span class=\"en\">" + esc(p.name_en) + "</span>" +
      '<span class="ma">' + esc(p.from_ma) + "–" + esc(p.to_ma) + " Ma</span>";
    if (prev !== idx) {
      flashHook(p);
      flashEarth(p);
    }
    if (shouldRenderPeriodSheet(renderedPeriodId, p.id)) {
      renderPeriodSheet(p);
      renderedPeriodId = p.id;
    }
    renderAsideSheet(p);
    renderSrcSheet(p, lastTap);
    syncAsideTab(p);
    markGuideEra(p.id);
    renderTimeView();
  }

  function setView(mode) {
    viewMode = mode === "time" ? "time" : "spiral";
    document.body.classList.toggle("view-time", viewMode === "time");
    var btn = document.getElementById("btnView");
    if (btn) {
      btn.textContent = viewMode === "time" ? "树" : "时";
      btn.setAttribute("aria-label", viewMode === "time" ? "切回生命树" : "切换时间轴视图");
    }
    renderTimeView();
  }

  function renderTimeView() {
    var box = document.getElementById("timeDots");
    if (!box || viewMode !== "time") return;
    var periods = clock.getPeriods();
    var maxMa = 0;
    periods.forEach(function (p) { if (p.from_ma > maxMa) maxMa = p.from_ma; });
    var vis = R.timeViewVisible(timePoints, clock.cursorMa());
    box.innerHTML = vis.map(function (p, i) {
      var x = maxMa > 0 ? (1 - p.originMa / maxMa) * 84 + 8 : 50;
      var y = 38 + (i % 5) * 8;
      return '<button type="button" class="tv-dot dest" style="left:' + x + "%;top:" + y +
        '%" data-fly-name="' + esc(p.name) + '" data-fly-ott="' + esc(p.ott || "") +
        '">' + esc(p.label) + "</button>";
    }).join("");
  }

  function destButtons(list) {
    return (list || []).map(function (d) {
      return '<button type="button" class="dest" data-fly-ott="' + esc(d.ott || "") +
        '" data-fly-pp="' + esc(d.pinpoint || "") +
        '" data-fly-name="' + esc(d.name || "") + '">' + esc(d.label) + "</button>";
    }).join("");
  }

  function goDest(t) {
    if (!t) return;
    var ott = t.getAttribute("data-fly-ott");
    var name = t.getAttribute("data-fly-name");
    if (!flyNode(ott, t.getAttribute("data-fly-pp"), name)) return;
    if (name) {
      renderTaxonSheet({
        sci: String(name).replace(/_/g, " "),
        ott: ott,
        ma: 0,
        isLeaf: false
      });
      openSheet("taxon");
    }
  }

  function flashHook(p) {
    if (!hook || !p) return;
    document.getElementById("hookName").textContent = p.name_zh || p.id;
    document.getElementById("hookMa").textContent = (p.from_ma || "") + "–" + (p.to_ma || "") + " Ma";
    var thick = thickBlurbs[p.id];
    document.getElementById("hookBlurb").textContent = (thick && thick.zh) || p.blurb_zh || "";
    var destEl = document.getElementById("hookDest");
    var dests = R.destinationsForPeriod(p.id, intros, storyNodes, 3);
    if (destEl) {
      destEl.innerHTML = destButtons(dests);
      destEl.hidden = !dests.length;
    }
    hook.classList.add("show");
    clearTimeout(hookTimer);
    hookTimer = setTimeout(function () { hook.classList.remove("show"); }, dests.length ? 10000 : 4000);
  }

  function flashEarth(p) {
    var el = document.getElementById("earthFlash");
    if (!el || !p || reduceMotion) return;
    var rgba = "rgba(201,160,74,0.55)";
    var a = p.atmosphere_rgb;
    if (Array.isArray(a) && a.length >= 3) {
      rgba = "rgba(" + a[0] + "," + a[1] + "," + a[2] + ",0.62)";
    }
    el.style.background = "radial-gradient(circle at 50% 45%, " + rgba + " 0%, transparent 62%)";
    if (window.gsap && !reduceMotion) {
      gsap.killTweensOf(el);
      gsap.fromTo(el, { autoAlpha: 0 }, {
        autoAlpha: 1, duration: 0.16, ease: "power2.out",
        onComplete: function () { gsap.to(el, { autoAlpha: 0, duration: 0.36 }); }
      });
    } else {
      el.style.opacity = "1";
      setTimeout(function () { el.style.opacity = "0"; }, 400);
    }
  }

  function showExtinction(evt) {
    var body = document.getElementById("extCalloutBody");
    var box = document.getElementById("extCallout");
    var flash = document.getElementById("extFlash");
    if (!body || !box) return;
    body.innerHTML =
      "<h3>大灭绝 · " + esc(evt.name_zh) + "　<span class=\"ma\">" + esc(evt.ma) + " Ma</span></h3>" +
      '<div class="en">' + esc(evt.name_en) + "</div>" +
      "<p>" + esc(evt.cause_zh) + "</p>";
    var cur = clock.getPeriod();
    extToast = openExtinctionToast(cur && cur.id);
    box.classList.add("show");
    if (flash) { flash.classList.remove("go"); void flash.offsetWidth; flash.classList.add("go"); }
  }

  function openSheet(tab) {
    if (tab) setTab(tab);
    document.body.classList.add("sheet-open");
  }

  function closeSheet() {
    document.body.classList.remove("sheet-open");
  }

  function setTab(name) {
    sheetTab = name;
    ["guide", "period", "taxon", "aside", "src"].forEach(function (t) {
      var pane = document.getElementById("tab-" + t);
      var btn = document.querySelector('#sheetHead [data-tab="' + t + '"]');
      if (pane) pane.classList.toggle("hidden", t !== name);
      if (btn) btn.classList.toggle("on", t === name);
    });
  }

  function guideCtx() {
    return {
      thick: thickBlurbs,
      intros: intros,
      nodes: storyNodes,
      periods: clock.getPeriods(),
      catalog: navCatalog,
      outlineChapters: outlineChapters,
      tagNames: tagNames
    };
  }

  function markGuideEra(id) {
    document.querySelectorAll("#tab-guide .guide-era").forEach(function (el) {
      var on = el.getAttribute("data-period-id") === id;
      el.classList.toggle("now", on);
    });
    var now = document.querySelector("#tab-guide .guide-era.now");
    if (now && sheetTab === "guide" && !clock.isPlaying()) {
      try { now.scrollIntoView({ block: "nearest" }); } catch (e) { /* ignore */ }
    }
  }

  function renderGuideAtlas() {
    var el = document.getElementById("tab-guide");
    if (!el) return;
    el.innerHTML =
      "<p>从冥古宙读到现在。正文里的纪名会拨时间，类群名会飞到树上。不要检索，顺着字走。</p>" +
      R.assembleAtlasHtml(guideCtx());
  }

  function fillPeriodAsides(p, el) {
    nodesForPeriod(p.id).forEach(function (n) {
      if (!n.path) return;
      var url = R.resolveGraphPath(n.path);
      fetch(url).then(function (r) { return r.ok ? r.text() : Promise.reject(r.status); })
        .then(function (txt) {
          if (!el.isConnected) return;
          var box = document.createElement("div");
          box.className = "aside-inline";
          box.innerHTML = "<h4>" + esc(n.title || n.id) + "</h4>" + R.renderSimpleMd(txt);
          el.appendChild(box);
        }).catch(function () { /* keep assembled cards */ });
    });
  }

  function renderPeriodSheet(p) {
    var el = document.getElementById("tab-period");
    if (!el || !p) return;
    var eco = p.ecology || {};
    var detailEn = R.stripEssayMeta(eco.detail_en || "");
    el.innerHTML =
      "<h3>" + esc(p.name_zh) + " <span class=\"en\">" + esc(p.name_en) + "</span></h3>" +
      periodBadgesHtml(p, T.LABELS) +
      periodProseHtml(p, guideCtx(), navCatalog, R) +
      (detailEn ? '<p class="en">' + R.linkifyNav(detailEn, navCatalog) + "</p>" : "");
    fillPeriodAsides(p, el);
  }

  function lookupIntro(sci) {
    if (!sci) return null;
    var key = String(sci).toLowerCase();
    var rec = intros.by_name[key] || null;
    if (!rec) return null;
    if (!rec.key) rec.key = key;
    return rec;
  }

  function renderTaxonSheet(payload) {
    lastTap = payload;
    var el = document.getElementById("tab-taxon");
    if (!el) return;
    if (!payload) {
      el.innerHTML = "<p>点树上的节点，或读导读里的名字飞过去。</p>";
      return;
    }
    var intro = lookupIntro(payload.sci);
    var ma = payload.ma > 0
      ? ((payload.ma >= 10 ? Math.round(payload.ma) : payload.ma.toFixed(1)) + " Ma")
      : "—";
    var zh = intro ? intro.zh : ((payload.sci || "未命名支系") +
      " 是生命之树上的" + (payload.isLeaf ? "叶节点" : "支系") + "。");
    var en = intro ? intro.en : "";
    el.innerHTML =
      "<h3><i>" + esc(payload.sci || "(未命名)") + "</i></h3>" +
      "<p>" + R.linkifyNav(zh, navCatalog) + "</p>" +
      (en ? '<p class="en">' + R.linkifyNav(en, navCatalog) + "</p>" : "") +
      '<p class="src">OTT ' + esc(payload.ott || "—") + " · " + esc(ma) +
      (payload.isLeaf ? " · 叶节点" : " · 支系") + "</p>";
    renderSrcSheet(clock.getPeriod(), payload);
  }

  function nodesForPeriod(pid) {
    return storyNodes.filter(function (n) { return n.period_id === pid; });
  }

  function syncAsideTab(p) {
    var tab = document.getElementById("tabAside");
    var nodes = p ? nodesForPeriod(p.id) : [];
    if (tab) tab.style.display = nodes.length ? "" : "none";
    if (!nodes.length && sheetTab === "aside") setTab("period");
  }

  function renderAsideSheet(p) {
    var el = document.getElementById("tab-aside");
    if (!el || !p) return;
    var nodes = nodesForPeriod(p.id);
    if (!nodes.length) {
      el.innerHTML = "";
      return;
    }
    el.innerHTML = nodes.map(function (n) {
      var fly = (n.ott && !n.unresolved && n.status !== "planned")
        ? '<button type="button" data-fly-ott="' + esc(n.ott) + '" data-fly-pp="' +
          esc(n.oz_pinpoint || "") + '" data-fly-name="' + esc(n.scientific_name || "") +
          '">飞到树上</button>'
        : "";
      var open = n.path
        ? '<button type="button" data-open-md="' + esc(n.id) + '">读旁白</button>'
        : "";
      return '<div class="aside-item" id="aside-' + esc(n.id) + '">' +
        "<b>" + esc(n.title || n.id) + "</b>" +
        (n.scientific_name ? ' · <i>' + esc(n.scientific_name) + "</i>" : "") +
        (n.card_zh ? "<p>" + esc(n.card_zh) + "</p>" : "") +
        fly + open +
        '<div class="md" hidden></div></div>';
    }).join("");
  }

  function renderSrcSheet(p, tap) {
    var el = document.getElementById("tab-src");
    if (!el) return;
    var bits = ['<p class="src">' + esc(R.SITE_CAVEAT) + "</p>"];
    if (p && p.sources && p.sources.length) {
      bits.push("<h3>本纪</h3><p class=\"src\">" + formatLinkedSources(p.sources, p.sources_link, R.formatSourceHtml) + "</p>");
    }
    var extFull = p && p.extinction && extinctionSourceFullHtml(p.extinction.source);
    if (extFull) {
      bits.push("<h3>大灭绝</h3><p class=\"src\">" + extFull + "</p>");
    }
    var ecoU = R.uniqueUncertainty((p && p.ecology && p.ecology.uncertainty) || []);
    if (ecoU.length) {
      bits.push("<p class=\"src\">本纪不确定：" + esc(ecoU.join(" · ")) + "</p>");
    }
    var intro = tap ? lookupIntro(tap.sci) : null;
    if (intro && intro.sources && intro.sources.length) {
      bits.push("<h3>此类群</h3><p class=\"src\">" + R.formatSourceHtml(intro.sources) + "</p>");
    }
    var u = intro ? R.uniqueUncertainty(intro.uncertainty) : [];
    if (u.length) {
      bits.push("<p class=\"src\">此类群不确定：" + esc(u.join(" · ")) + "</p>");
    }
    el.innerHTML = bits.join("");
  }

  function openMd(id) {
    var n = storyNodes.filter(function (x) { return x.id === id; })[0];
    if (!n || !n.path) return;
    var box = document.querySelector("#aside-" + id + " .md");
    if (!box) return;
    if (box.getAttribute("data-loaded") === "1") {
      box.hidden = !box.hidden;
      return;
    }
    var url = R.resolveGraphPath(n.path);
    fetch(url).then(function (r) { return r.ok ? r.text() : Promise.reject(r.status); })
      .then(function (txt) {
        box.innerHTML = R.renderSimpleMd(txt);
        box.hidden = false;
        box.setAttribute("data-loaded", "1");
      })
      .catch(function () {
        box.innerHTML = "<p>" + esc(n.card_zh || "无法加载正文") + "</p>";
        box.hidden = false;
      });
  }

  function showFutureHook(msg) {
    if (!hook) return;
    document.getElementById("hookName").textContent = "尚未出现";
    document.getElementById("hookMa").textContent = "";
    document.getElementById("hookBlurb").textContent = msg;
    var destEl = document.getElementById("hookDest");
    if (destEl) {
      destEl.innerHTML = "";
      destEl.hidden = true;
    }
    hook.classList.add("show");
    clearTimeout(hookTimer);
    hookTimer = setTimeout(function () { hook.classList.remove("show"); }, 5000);
  }

  function flyNode(ott, pinpoint, name) {
    var intro = lookupIntro(name);
    var block = R.futureCladeMessage(intro, clock.cursorMa(), clock.getPeriods());
    if (block) {
      showFutureHook(block);
      return false;
    }
    var tree = frameApi(treeFrame, "EvoTree");
    if (!tree || !tree.flyTo) return false;
    tree.flyTo({
      ott: ott ? parseInt(ott, 10) : undefined,
      pinpoint: pinpoint || undefined,
      name: name ? String(name).replace(/\s+/g, "_") : undefined
    });
    return true;
  }

  function bindEarthOrb() {
    var orb = document.getElementById("earthOrb");
    if (!orb) return;
    orb.addEventListener("click", function (e) {
      if (e.target && e.target.closest && e.target.closest("iframe") &&
          document.body.classList.contains("earth-expanded")) return;
      document.body.classList.toggle("earth-expanded");
    });
  }

  function wireTree() {
    var api = frameApi(treeFrame, "EvoTree");
    if (!api) return;
    if (api.setOzPanel) api.setOzPanel(false);
    if (api.onNodeTap) {
      api.onNodeTap(function (payload) {
        renderTaxonSheet(payload);
        openSheet("taxon");
      });
    }
    clock.applyHosts();
  }

  function wireEarth() {
    var api = frameApi(earthFrame, "EvoEarth") || frameApi(earthFrame, "EarthGlobe");
    if (!api) return;
    if (api.setChrome) api.setChrome({ timebar: false, panel: false });
    if (api.onReady) api.onReady(function () { clock.applyHosts(); });
    else clock.applyHosts();
  }

  function buildIcsStrip() {
    var strip = document.getElementById("icsStrip");
    if (!strip) return;
    strip.innerHTML = "";
    clock.getPeriods().forEach(function (p) {
      var el = document.createElement("span");
      el.style.background = p.band_color || T.icsColor(p.id);
      el.title = (p.name_zh || p.id) + (p.name_en ? " · " + p.name_en : "");
      strip.appendChild(el);
    });
  }

  function buildTicks() {
    var ticks = document.getElementById("ticks");
    ticks.innerHTML = "";
    clock.getTicks().forEach(function (t) {
      var el = document.createElement("div");
      el.className = "tick";
      el.title = t.evt.name_zh + " (" + t.evt.ma + " Ma)";
      el.onclick = function (e) {
        e.stopPropagation();
        clock.stopPlay();
        syncPlayBtn();
        clock.applyIndex(t.afterIdx);
      };
      el.style.left = t.pct + "%";
      ticks.appendChild(el);
    });
  }

  function syncPlayBtn() {
    var btn = document.getElementById("play");
    if (!btn) return;
    var playing = clock.isPlaying();
    btn.textContent = playing ? "⏸" : "▶";
    btn.setAttribute("aria-label", playing ? "暂停" : "播放");
    btn.title = playing ? "暂停" : "播放";
    btn.classList.toggle("active", playing);
  }

  document.getElementById("prev").onclick = function () { clock.stopPlay(); syncPlayBtn(); clock.applyIndex(clock.getIndex() - 1); };
  document.getElementById("next").onclick = function () { clock.stopPlay(); syncPlayBtn(); clock.applyIndex(clock.getIndex() + 1); };
  document.getElementById("now").onclick = function () { clock.stopPlay(); syncPlayBtn(); clock.applyIndex(clock.getPeriods().length - 1); };
  document.getElementById("play").onclick = function () {
    if (clock.isPlaying()) clock.stopPlay();
    else clock.startPlay(1400);
    syncPlayBtn();
  };
  scrub.oninput = function () { clock.stopPlay(); syncPlayBtn(); clock.applyIndex(parseInt(this.value, 10)); };
  label.onclick = function () { openSheet("period"); };
  label.onkeydown = function (e) {
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openSheet("period"); }
  };
  var hookLead = document.getElementById("hookLead");
  if (hookLead) {
    hookLead.onclick = function () { openSheet("period"); };
    hookLead.onkeydown = function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openSheet("period"); }
    };
  }
  document.getElementById("hookDest").addEventListener("click", function (e) {
    onNavClick(e.target);
  });
  function onNavClick(t) {
    var b = t && t.closest ? t.closest(".navlink, .dest") : null;
    if (!b) return false;
    var pid = b.getAttribute("data-period");
    if (pid) {
      var i = T.indexOfPeriod(clock.getPeriods(), pid);
      if (i >= 0) { clock.stopPlay(); syncPlayBtn(); clock.applyIndex(i); }
      return true;
    }
    if (b.getAttribute("data-fly-ott") || b.getAttribute("data-fly-name")) {
      goDest(b);
      return true;
    }
    return false;
  }

  document.getElementById("btnView").onclick = function () {
    setView(viewMode === "time" ? "spiral" : "time");
  };
  document.getElementById("timeDots").addEventListener("click", function (e) {
    onNavClick(e.target);
  });
  document.getElementById("btnSheet").onclick = function () { openSheet("guide"); };
  document.getElementById("sheetClose").onclick = closeSheet;
  document.querySelectorAll("#sheetHead [data-tab]").forEach(function (btn) {
    btn.onclick = function () { setTab(btn.getAttribute("data-tab")); };
  });
  document.querySelector("#extCallout .close").onclick = function () {
    var box = document.getElementById("extCallout");
    if (box) box.classList.remove("show");
    extToast = { periodId: null, open: false };
  };
  document.getElementById("sheetBody").addEventListener("click", function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    var sideBtn = t.closest(".story-side-toggle");
    if (sideBtn) {
      var box = sideBtn.closest(".story-side");
      if (!box) return;
      var open = box.classList.toggle("is-open");
      sideBtn.setAttribute("aria-expanded", open ? "true" : "false");
      return;
    }
    if (t.tagName !== "BUTTON") return;
    if (onNavClick(t)) return;
    if (t.getAttribute("data-open-md")) openMd(t.getAttribute("data-open-md"));
  });
  window.addEventListener("message", function (ev) {
    if (ev.data && ev.data.type === "evo-tree-tap") {
      renderTaxonSheet(ev.data.payload);
      openSheet("taxon");
    }
  });

  treeFrame.addEventListener("load", wireTree);
  earthFrame.addEventListener("load", wireEarth);
  bindEarthOrb();
  checkApi();

  Promise.all([
    fetch("data/earth_state.json").then(function (r) { return r.json(); }),
    fetch("../index.json").then(function (r) { return r.json(); }).catch(function () { return { nodes: [] }; }),
    fetch("../../../vendor/OZtree/taxon_intros.json").then(function (r) { return r.json(); }).catch(function () { return { by_name: {} }; }),
    fetch("data/period_blurbs_thick.json").then(function (r) { return r.json(); }).catch(function () { return {}; }),
    fetch("data/clade_spine.json").then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }),
    fetch("data/outline_v2.json").then(function (r) { return r.ok ? r.json() : { chapters: [] }; }).catch(function () { return { chapters: [] }; }),
    fetch("data/story_network.json").then(function (r) { return r.ok ? r.json() : {}; }).catch(function () { return {}; })
  ]).then(function (pack) {
    var data = pack[0];
    storyNodes = (pack[1] && pack[1].nodes) || [];
    intros = pack[2] || { by_name: {} };
    thickBlurbs = pack[3] || {};
    if (pack[4]) R.loadCladeSpine(pack[4]);
    outlineChapters = chaptersFromOutline(pack[5]);
    tagNames = R.crossingNames(pack[6] || {});
    clock.load(data);
    timePoints = R.timeViewPoints(intros, clock.getPeriods(), storyNodes);
    navCatalog = R.buildNavCatalog(clock.getPeriods(), intros, storyNodes);
    renderGuideAtlas();
    scrub.max = Math.max(0, clock.getPeriods().length - 1);
    buildIcsStrip();
    buildTicks();
    var start = 0;
    var want = entry.periodId || T.periodQueryId(location.search, location.hash);
    var wi = T.indexOfPeriod(clock.getPeriods(), want);
    if (wi >= 0) start = wi;
    clock.applyIndex(start);
    try {
      if (new URLSearchParams(location.search || "").get("view") === "time") setView("time");
    } catch (eView) { /* ignore */ }
    if (entry.openAside) {
      syncAsideTab(clock.getPeriod());
      if (document.getElementById("tabAside").style.display !== "none") openSheet("aside");
      else openSheet("guide");
    } else {
      openSheet("guide");
    }
  }).catch(function () {
    label.innerHTML = '<b style="color:#e08">无法加载 earth_state.json</b>';
  });
})(typeof window !== "undefined" ? window : global);
