/**
 * Shared period clock: earth_state + extinction ticks + applyIndex.
 * Used by explore-shell; callable from Node for unit tests.
 */
(function (root) {
  "use strict";

  /* CGMW / ICS chart colours (Wikipedia Template:Period_color = official RGB). */
  var ICS_COLOR = {
    hadean: "#AE027E",
    eoarchean: "#DA037F",
    paleoarchean: "#F4449F",
    mesoarchean: "#F768A9",
    neoarchean: "#F99BC1",
    siderian: "#F74F7C",
    rhyacian: "#F75B89",
    orosirian: "#F76898",
    statherian: "#F875A7",
    calymmian: "#FDC07A",
    ectasian: "#FDCC8A",
    stenian: "#FED99A",
    tonian: "#FEBF4E",
    cryogenian: "#FECC5C",
    ediacaran: "#FED96A",
    cambrian: "#7FA056",
    ordovician: "#009270",
    silurian: "#B3E1B6",
    devonian: "#CB8C37",
    carboniferous: "#67A599",
    permian: "#F04028",
    triassic: "#812B92",
    jurassic: "#34B2C9",
    cretaceous: "#7FC64E",
    paleogene: "#FD9A52",
    neogene: "#FFE619",
    quaternary: "#F9F97F"
  };
  var ICS_FALLBACK = "#888888";

  var LABELS = {
    climate: { greenhouse: "温室", transitional: "过渡", icehouse: "冰室", snowball: "雪球" },
    ice: {
      none: "无冰盖", montane: "山岳冰川", polar: "极地冰盖",
      extensive: "大陆冰盖", global: "近全球冰封"
    },
    sea: { high: "高", mid: "中", low: "低" },
    cast: {
      cell: "菌", algae: "藻", frond: "叶状体", blob: "软躯体", sponge: "海绵", jelly: "水母",
      trilobite: "三叶虫", shell: "贝类", coral: "珊瑚", cephalopod: "头足类", fish: "鱼",
      plant_early: "早期植物", fern: "蕨", tree: "乔木", bug: "昆虫", frog: "两栖", reptile: "爬行",
      dino: "恐龙", bird: "鸟", mammal: "哺乳", flower: "花", grass: "草", human: "人类"
    },
    bio: {
      microbes: "微生物", algae: "藻类", marine_animals: "海生动物", land_plants: "陆地植物",
      forests: "森林", land_animals: "陆生动物", flowers: "开花植物", grass: "草原"
    }
  };

  function sortPeriods(raw) {
    return (raw || []).slice().sort(function (a, b) { return b.from_ma - a.from_ma; });
  }

  function icsColor(id) {
    var key = String(id || "").toLowerCase();
    return ICS_COLOR[key] || ICS_FALLBACK;
  }

  function swatchPeriods(periods) {
    periods.forEach(function (p) {
      p.band_color = icsColor(p.id);
    });
    return periods;
  }

  function cursorMaFor(periods, i) {
    if (!periods || !periods.length) return 0;
    return (i === periods.length - 1) ? 0 : periods[i].from_ma;
  }

  function periodQueryId(search, hash) {
    try {
      var q = new URLSearchParams(search || "");
      var id = q.get("period");
      if (id) return id;
      var h = String(hash || "").replace(/^#/, "");
      if (h.indexOf("period=") === 0) return decodeURIComponent(h.slice(7));
    } catch (e) { /* ignore */ }
    return null;
  }

  function indexOfPeriod(periods, id) {
    if (!id) return -1;
    for (var i = 0; i < periods.length; i++) {
      if (periods[i].id === id) return i;
    }
    return -1;
  }

  function buildExtinctionIndex(periods, events) {
    var idOf = {};
    periods.forEach(function (p, i) { idOf[p.id] = i; });
    var afterById = {};
    var ticks = [];
    (events || []).forEach(function (evt) {
      var beforeIdx = idOf[evt.period_before];
      var afterIdx = idOf[evt.period_after];
      if (beforeIdx == null || afterIdx == null) return;
      afterById[evt.period_after] = evt;
      var n = Math.max(1, periods.length - 1);
      ticks.push({
        pct: ((beforeIdx + afterIdx) / 2 / n) * 100,
        evt: evt,
        afterIdx: afterIdx
      });
    });
    return { afterById: afterById, ticks: ticks };
  }

  function createClock(opts) {
    opts = opts || {};
    var periods = [];
    var idx = 0;
    var playTimer = null;
    var ext = { afterById: {}, ticks: [] };

    function safe(fn) {
      try { fn(); } catch (e) { /* iframe not ready */ }
    }

    function applyHosts() {
      var ma = cursorMaFor(periods, idx);
      safe(function () {
        var tree = opts.getTree && opts.getTree();
        if (tree && tree.setTimeCursor) tree.setTimeCursor(ma);
      });
      safe(function () {
        var earth = opts.getEarth && opts.getEarth();
        if (earth && earth.gotoIndex) earth.gotoIndex(idx);
      });
    }

    function applyIndex(i) {
      if (!periods.length) return idx;
      var prev = idx;
      idx = Math.max(0, Math.min(periods.length - 1, i));
      var p = periods[idx];
      applyHosts();
      if (opts.onApply) opts.onApply(p, idx, prev);
      var evt = ext.afterById[p.id];
      if (evt && prev !== idx && opts.onExtinction) opts.onExtinction(evt);
      return idx;
    }

    return {
      load: function (data) {
        periods = swatchPeriods(sortPeriods(data.periods || []));
        ext = buildExtinctionIndex(periods, data.extinction_events || []);
        return { periods: periods, extinctions: ext };
      },
      applyIndex: applyIndex,
      applyHosts: applyHosts,
      getIndex: function () { return idx; },
      getPeriod: function () { return periods[idx] || null; },
      getPeriods: function () { return periods; },
      getTicks: function () { return ext.ticks; },
      cursorMa: function () { return cursorMaFor(periods, idx); },
      startPlay: function (ms) {
        if (playTimer) return;
        playTimer = setInterval(function () {
          if (idx >= periods.length - 1) {
            this.stopPlay();
            return;
          }
          applyIndex(idx + 1);
        }.bind(this), ms || 1400);
        if (opts.onPlayChange) opts.onPlayChange(true);
      },
      stopPlay: function () {
        if (playTimer) { clearInterval(playTimer); playTimer = null; }
        if (opts.onPlayChange) opts.onPlayChange(false);
      },
      isPlaying: function () { return !!playTimer; }
    };
  }

  var api = {
    LABELS: LABELS,
    ICS_COLOR: ICS_COLOR,
    ICS_FALLBACK: ICS_FALLBACK,
    icsColor: icsColor,
    sortPeriods: sortPeriods,
    swatchPeriods: swatchPeriods,
    cursorMaFor: cursorMaFor,
    periodQueryId: periodQueryId,
    indexOfPeriod: indexOfPeriod,
    buildExtinctionIndex: buildExtinctionIndex,
    createClock: createClock
  };

  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.EvoExploreTime = api;
})(typeof window !== "undefined" ? window : global);
