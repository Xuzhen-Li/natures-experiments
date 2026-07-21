/**
 * EarthViewer-style deep-time explorer — factory for unified app.
 * EvoEarth.create({ prefix, rootId, zoomScope })
 */
(function (global) {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";

  var ICS_COLOR = {
    hadean: "#ae3725", archean: "#f0047f", proterozoic: "#f73563",
    paleozoic: "#99c08d", mesozoic: "#67aeb3", cenozoic: "#f9e67e",
    phanerozoic: "#99c08d", cambrian: "#7fa056", ordovician: "#009270",
    devonian: "#cb8c37", permian: "#f04028", triassic: "#812b92",
    jurassic: "#34b2c9", cretaceous: "#7fc64e", quaternary: "#feef09"
  };

  function create(opts) {
    opts = opts || {};
    var P = opts.prefix || "";
    var rootEl = opts.rootId ? document.getElementById(opts.rootId) : null;
    var zoomAttr = opts.zoomScope || P || "earth";
    var pack = null, zoom = "eon", selected = null, scrubGa = 4.567, focusParent = null;
    var inited = false, bound = false;

    function $(id) { return document.getElementById(P + id); }

    function el(name, attrs, kids) {
      var n = document.createElementNS(NS, name);
      if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
      (kids || []).forEach(function (c) {
        n.appendChild(typeof c === "string" ? document.createTextNode(c) : c);
      });
      return n;
    }
    function clear(n) { while (n.firstChild) n.removeChild(n.firstChild); }

    function isCurated(ev) {
      var id = ev.id || "";
      if (id.indexOf("stage-") === 0) return false;
      var skip = ["climate-", "tectonics-", "biota-", "reef-", "anoxia-", "radiation-", "extinction-pulse-", "innovation-"];
      for (var i = 0; i < skip.length; i++) if (id.indexOf(skip[i]) === 0) return false;
      return true;
    }

    function colorFor(p) {
      var key = (p.id || "").toLowerCase();
      if (ICS_COLOR[key]) return ICS_COLOR[key];
      var ma = p.base_ma;
      if (ma > 4000) return "#ae3725";
      if (ma > 2500) return "#f0047f";
      if (ma > 538.8) return "#f73563";
      if (ma > 251.9) return "#99c08d";
      if (ma > 66) return "#67aeb3";
      return "#f9e67e";
    }

    function unitsAt(rank, parentId) {
      return (pack.periods || [])
        .filter(function (p) {
          if (p.rank !== rank || p.base_ma == null) return false;
          if (parentId && p.parent !== parentId) return false;
          return true;
        })
        .slice()
        .sort(function (a, b) { return b.base_ma - a.base_ma; });
    }

    function withTops(list) {
      return list.map(function (p, i) {
        var younger = list[i + 1];
        return Object.assign({}, p, { top_ma: younger ? younger.base_ma : 0 });
      });
    }

    function yMap(ma, y0, y1, maxMa, minMa) {
      var t = (ma - minMa) / (maxMa - minMa || 1);
      return y0 + t * (y1 - y0);
    }

    function bandKey(ga) {
      if (ga > 4.0) return "hadean";
      if (ga > 2.5) return "archean";
      if (ga > 0.539) return "proterozoic";
      if (ga > 0.252) return "paleozoic";
      if (ga > 0.066) return "mesozoic";
      return "cenozoic";
    }

    function periodAt(ga) {
      var ma = ga * 1000;
      var list = (pack.periods || []).filter(function (p) {
        return p.rank === "period" && p.base_ma != null;
      }).slice().sort(function (a, b) { return b.base_ma - a.base_ma; });
      for (var i = 0; i < list.length; i++) {
        var top = i + 1 < list.length ? list[i + 1].base_ma : 0;
        if (ma <= list[i].base_ma + 0.01 && ma >= top - 0.01) return list[i];
      }
      return null;
    }

    function mapFile(key) {
      var maps = (pack && pack.maps) || [];
      for (var i = 0; i < maps.length; i++) {
        if (maps[i].band === key) return maps[i].file;
      }
      if (key.indexOf("period-") !== 0) {
        for (var j = 0; j < maps.length; j++) {
          if (maps[j].rank === "period" && maps[j].band === key) return maps[j].file;
        }
      }
      return "img/maps/map-" + key + ".png";
    }

    function artForGa(ga) {
      var p = periodAt(ga);
      if (p) {
        var f = mapFile(p.id);
        if (f && f.indexOf("period-") >= 0) return { key: p.id, file: f, period: p };
        // prefer explicit period path
        var guess = "img/maps/period-" + p.id + ".png";
        return { key: p.id, file: guess, period: p };
      }
      var key = bandKey(ga);
      return { key: key, file: mapFile(key), period: null };
    }

    function setAtmosphereFile(file, alt) {
      var elAtm = $("atmosphere");
      if (!elAtm) return;
      elAtm.style.backgroundImage =
        "linear-gradient(180deg, rgba(10,11,14,0.25), rgba(10,11,14,0.75)), url('" + file + "')";
      elAtm.style.backgroundSize = "cover";
      elAtm.style.backgroundPosition = "center";
      elAtm.style.backgroundRepeat = "no-repeat";
      elAtm.style.opacity = "1";
      var thumb = $("era-thumb");
      if (thumb) {
        thumb.src = file;
        thumb.alt = alt || "pixel plate (illustration)";
        thumb.style.display = "block";
      }
    }

    // Only researched (painterly) plates belong on the big backdrop; the old
    // pixel event vignettes (img/events/ev-*.png) are skipped so the whole
    // Earth-history view stays a consistent illustrated gallery.
    function isResearched(f) { return !!f && f.indexOf("/researched/") >= 0; }

    function atmosphere(ga) {
      // prefer selected event / period plate over coarse eon fallback
      if (selected && pack) {
        var evs = pack.events || [];
        for (var i = 0; i < evs.length; i++) {
          if (evs[i].id === selected) {
            if (isResearched(evs[i].art)) {
              setAtmosphereFile(evs[i].art, (evs[i].label_zh || selected) + " reconstruction");
              return;
            }
            break; // fall through to the period/eon plate for this age
          }
        }
        var pers = pack.periods || [];
        for (var j = 0; j < pers.length; j++) {
          if (pers[j].id === selected && pers[j].rank === "period") {
            var pArt = pers[j].art || mapFile(selected) || ("img/maps/period-" + selected + ".png");
            setAtmosphereFile(pArt, selected + " period plate");
            return;
          }
        }
      }
      var a = artForGa(ga);
      setAtmosphereFile(a.file, a.key + " reconstruction (illustration)");
    }

    function blurbForGa(ga) {
      var TITLES = {
        hadean: "冥古宙 Hadean", archean: "太古宙 Archean",
        proterozoic: "元古宙 Proterozoic", paleozoic: "古生代 Paleozoic",
        mesozoic: "中生代 Mesozoic", cenozoic: "新生代 Cenozoic"
      };
      var p = periodAt(ga);
      if (p) {
        return {
          title: (p.name_zh || p.id) + (p.name_en ? " " + p.name_en : ""),
          text: (p.blurb_zh || p.note || "") || ("≈ " + ga.toFixed(3) + " Ga · 复原示意")
        };
      }
      var blurbs = pack.era_blurbs || {};
      var key = bandKey(ga);
      var b = blurbs[key];
      if (!b) return { title: TITLES[key] || key, text: "" };
      if (typeof b === "string") return { title: TITLES[key] || key, text: b };
      return {
        title: b.title_zh || b.title || TITLES[key] || key,
        text: b.zh || b.text_zh || b.text || b.en || ""
      };
    }

    function show(payload) {
      var side = $("side");
      if (!side) return;
      clear(side);
      if (!payload) {
        side.innerHTML = "<p class=\"empty\">点色带 / 事件钉 / 拖动时间轴…</p>";
        return;
      }
      // Resolve the illustrated plate for this payload (researched only).
      var html = "";
      var artFile = "";
      if (payload.rank === "period") {
        var maps = (pack && pack.maps) || [];
        for (var mi = 0; mi < maps.length; mi++) {
          if (maps[mi].band === payload.id) { artFile = maps[mi].file; break; }
        }
        if (!artFile) artFile = payload.art || ("img/maps/researched/period-" + payload.id + ".png");
      } else if (isResearched(payload.art)) {
        artFile = payload.art;
      }
      if (artFile) {
        setAtmosphereFile(artFile, (payload.label_zh || payload.name_zh || payload.id) + " reconstruction");
        html += "<img src=\"" + artFile + "\" alt=\"\" style=\"width:100%;border-radius:4px;border:1px solid rgba(212,176,106,0.35);margin-bottom:0.5rem;\" loading=\"lazy\" />";
      }
      html += "<div class=\"id\">" + payload.id + "</div>";
      html += "<div class=\"title\">" + (payload.label_zh || payload.name_zh || payload.label_en || payload.name_en) + "</div>";
      if (payload.name_en || payload.label_en) {
        html += "<p class=\"muted\">" + (payload.name_en || payload.label_en) + "</p>";
      }
      if (payload.blurb_zh || payload.detail_zh) {
        html += "<p>" + (payload.blurb_zh || payload.detail_zh) + "</p>";
      }
      if (payload.blurb_en || payload.detail_en) {
        html += "<p class=\"muted\">" + (payload.blurb_en || payload.detail_en) + "</p>";
      }
      html += "<dl>";
      function row(k, v) {
        if (v || v === 0) html += "<dt>" + k + "</dt><dd>" + v + "</dd>";
      }
      row("rank", payload.rank || payload.kind || "");
      row("底界", payload.base || (payload.base_ma != null ? payload.base_ma + " Ma" : "") || payload.t_label_zh);
      row("机制", payload.mechanism_zh || payload.note || "");
      html += "</dl>";
      if (payload.chapter_path) {
        html += "<p><a href=\"" + payload.chapter_path + "\" style=\"color:#c9a04a\">小说章节 →</a></p>";
      }
      side.innerHTML = html;
    }

    function zoomButtons() {
      var scope = rootEl || document;
      var out = [];
      scope.querySelectorAll("[data-zoom]").forEach(function (btn) {
        var sc = btn.getAttribute("data-scope");
        if (sc && sc !== zoomAttr) return;
        out.push(btn);
      });
      return out;
    }

    function setZoom(z) {
      zoom = z;
      zoomButtons().forEach(function (b) {
        b.classList.toggle("active", b.getAttribute("data-zoom") === zoom);
      });
      if (z === "eon") focusParent = null;
      draw();
    }

    function drawColumns(svg, y0, y1) {
      var colW = zoom === "stage" ? 72 : 88;
      var gap = 6, x0 = 36, maxMa = 4567, minMa = 0;
      var primary = withTops(unitsAt(zoom, focusParent));
      if (!primary.length && focusParent) {
        focusParent = null;
        primary = withTops(unitsAt(zoom, null));
      }
      if (primary.length) {
        maxMa = Math.max.apply(null, primary.map(function (p) { return p.base_ma; }));
        minMa = Math.min.apply(null, primary.map(function (p) { return p.top_ma; }));
      }
      var drawnRanks = zoom === "eon" ? ["eon"] :
        zoom === "era" ? ["eon", "era"] :
        zoom === "period" ? ["era", "period"] : ["period", "stage"];

      drawnRanks.forEach(function (rank, ci) {
        var list = withTops(unitsAt(rank, rank === zoom ? focusParent : null));
        list = list.filter(function (p) {
          return p.base_ma <= maxMa + 1 && p.top_ma >= minMa - 1;
        });
        if (!list.length) return;
        var x = x0 + ci * (colW + gap);
        list.forEach(function (p) {
          var ya = yMap(p.base_ma, y0, y1, maxMa, minMa);
          var yb = yMap(p.top_ma, y0, y1, maxMa, minMa);
          var top = Math.min(ya, yb);
          var h = Math.max(1.5, Math.abs(ya - yb));
          var band = el("rect", {
            class: "band" + (selected === p.id ? " sel" : ""),
            x: x, y: top, width: colW, height: h, fill: colorFor(p)
          });
          band.addEventListener("click", function () {
            selected = p.id;
            scrubGa = p.base_ma / 1000;
            syncScrub();
            show({
              id: p.id, name_zh: p.name_zh, name_en: p.name_en, rank: p.rank,
              base: p.base, base_ma: p.base_ma, note: p.note,
              blurb_zh: p.blurb_zh, blurb_en: p.blurb_en, art: p.art
            });
            draw();
          });
          svg.appendChild(band);
        });
      });

      var py = yMap(scrubGa * 1000, y0, y1, maxMa, minMa);
      var xEnd = x0 + drawnRanks.length * (colW + gap);
      svg.appendChild(el("line", {
        x1: x0 - 8, y1: py, x2: xEnd, y2: py,
        stroke: "#e8e4d9", "stroke-width": "1.5", "stroke-dasharray": "4 3"
      }));

      var pinX = xEnd + 10;
      var evs = (pack.events || []).filter(isCurated)
        .filter(function (e) { return e.t_ga != null; })
        .filter(function (e) {
          var ma = e.t_ga * 1000;
          return ma <= maxMa && ma >= minMa;
        }).slice(0, 48);

      evs.forEach(function (ev) {
        var ma = ev.t_ga * 1000;
        var y = yMap(ma, y0, y1, maxMa, minMa);
        var g = el("g", { class: "ev-pin" });
        g.appendChild(el("circle", {
          cx: pinX, cy: y, r: selected === ev.id ? 6 : 4,
          fill: ev.pending ? "#c9a04a" : "#d94a4a"
        }));
        g.addEventListener("click", function (e) {
          e.stopPropagation();
          selected = ev.id;
          scrubGa = ev.t_ga;
          syncScrub();
          show(ev);
          draw();
        });
        svg.appendChild(g);
      });
      return { evs: evs };
    }

    function updateEraPanel() {
      var b = blurbForGa(scrubGa);
      var t = $("era-title"), tx = $("era-text"), tr = $("time-readout");
      if (t) t.textContent = b.title;
      if (tx) tx.textContent = b.text || ("≈ " + scrubGa.toFixed(3) + " Ga");
      if (tr) tr.textContent = scrubGa >= 1 ? scrubGa.toFixed(3) + " Ga" : (scrubGa * 1000).toFixed(1) + " Ma";
      atmosphere(scrubGa);
    }

    function syncScrub() {
      var sl = $("scrub");
      if (sl) sl.value = String(scrubGa);
      updateEraPanel();
    }

    function drawEventRail(evs) {
      var rail = $("event-rail");
      if (!rail) return;
      clear(rail);
      (evs || []).slice(0, 16).forEach(function (ev) {
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "rail-chip" + (selected === ev.id ? " active" : "");
        btn.textContent = (ev.label_zh || ev.id).slice(0, 18) + " · " + (ev.t_label_zh || "");
        btn.addEventListener("click", function () {
          selected = ev.id;
          scrubGa = ev.t_ga;
          syncScrub();
          show(ev);
          draw();
        });
        rail.appendChild(btn);
      });
    }

    function draw() {
      var svg = $("ics");
      if (!svg || !pack) return;
      clear(svg);
      var info = drawColumns(svg, 48, 820);
      drawEventRail(info.evs);
      updateEraPanel();
    }

    function boot(data) {
      pack = data;
      scrubGa = 4.567;
      syncScrub();
      draw();
      show(null);
      inited = true;
    }

    function bind() {
      if (bound) return;
      bound = true;
      zoomButtons().forEach(function (btn) {
        btn.addEventListener("click", function () {
          focusParent = null;
          setZoom(btn.getAttribute("data-zoom"));
          selected = null;
          show(null);
        });
      });
      var scrub = $("scrub");
      if (scrub) scrub.addEventListener("input", function () {
        scrubGa = parseFloat(scrub.value);
        updateEraPanel();
        draw();
      });
      var bn = $("btn-now");
      var bo = $("btn-origin");
      if (bn) bn.addEventListener("click", function () { scrubGa = 0; syncScrub(); draw(); });
      if (bo) bo.addEventListener("click", function () { scrubGa = 4.567; syncScrub(); draw(); });
      var vp = $("vp");
      if (vp) vp.addEventListener("wheel", function (e) {
        e.preventDefault();
        var order = ["eon", "era", "period", "stage"];
        var i = order.indexOf(zoom);
        var next = e.deltaY > 0 ? Math.min(3, i + 1) : Math.max(0, i - 1);
        if (order[next] !== zoom) {
          focusParent = null;
          setZoom(order[next]);
        }
      }, { passive: false });
    }

    function loadData() {
      var net = global.__NETWORK_PACK__;
      var can = global.__CANON_PACK__;
      if (net) {
        boot(net);
        return;
      }
      Promise.all([
        fetch("data/network-pack.json").then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }),
        fetch("data/canon-pack.json").then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; })
      ]).then(function (pair) {
        var data = pair[0] || pair[1];
        if (!data) {
          var side = $("side");
          if (side) side.textContent = "无法加载数据";
          return;
        }
        boot(data);
      });
    }

    return {
      init: function () { bind(); loadData(); },
      resize: function () { if (inited) draw(); },
      isInited: function () { return inited; }
    };
  }

  global.EvoEarth = { create: create };

  if (document.getElementById("ics") && !document.documentElement.classList.contains("evo-app")) {
    create({ prefix: "", zoomScope: "standalone" }).init();
  }
})(typeof window !== "undefined" ? window : global);
