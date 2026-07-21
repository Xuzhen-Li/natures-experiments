/**
 * PoE-style talent tree — full 883-node cladogram + thumbs.
 * Export: EvoPoe.init(opts) for unified app shell.
 */
(function (global) {
  "use strict";

  function create(opts) {
    opts = opts || {};
    var ids = {
      svg: opts.svgId || "poe-svg",
      gPan: opts.gPanId || "g-pan",
      gEdges: opts.gEdgesId || "g-edges",
      gNodes: opts.gNodesId || "g-nodes",
      inspector: opts.inspectorId || "inspector",
      hudMeta: opts.hudMetaId || "hud-meta",
      ptsTaxa: ("ptsTaxaId" in opts) ? opts.ptsTaxaId : "pts-taxa",
      ptsStory: ("ptsStoryId" in opts) ? opts.ptsStoryId : "pts-story",
      q: opts.qId || "q",
      btnSearch: opts.btnSearchId || "btn-search",
      btnReset: opts.btnResetId || "btn-reset"
    };

    var pack = null, idx = null, layout = null, selected = null;
    var transform = { x: 0, y: 0, k: 0.08 };
    var dragging = false, lx = 0, ly = 0, inited = false, moved = false;
    var raf = null;

    function $(id) { return document.getElementById(id); }

    function ancestorsOf(id) {
      var out = [], seen = {}, cur = id;
      while (cur && !seen[cur]) { out.push(cur); seen[cur] = 1; cur = idx.parent[cur]; }
      return out; // [self, parent, ..., root]
    }

    /** Hover guidance: light up the lineage to the root, dim everything else.
     *  Pure DOM class toggling — no re-render, so it stays smooth. */
    function setHighlight(id) {
      var svg = $(ids.svg);
      if (!svg) return;
      svg.querySelectorAll(".lit").forEach(function (n) { n.classList.remove("lit"); });
      if (!id || !idx.byId[id]) { svg.classList.remove("lineage"); return; }
      svg.classList.add("lineage");
      var path = ancestorsOf(id);
      for (var i = 0; i < path.length; i++) {
        var nEl = $(ids.gNodes).querySelector('[data-id="' + path[i] + '"]');
        if (nEl) nEl.classList.add("lit");
        var eEl = $(ids.gEdges).querySelector('[data-edge="' + path[i] + '"]');
        if (eEl) eEl.classList.add("lit");
      }
    }

    function easeInOut(u) { return u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; }

    /** Smoothly tween the pan/zoom to a target transform (OneZoom-like glide). */
    function animateTo(target, dur) {
      if (raf) cancelAnimationFrame(raf);
      var s = { x: transform.x, y: transform.y, k: transform.k };
      var t0 = performance.now();
      dur = dur || 620;
      function frame(now) {
        var u = Math.min(1, (now - t0) / dur);
        var e = easeInOut(u);
        transform.x = s.x + (target.x - s.x) * e;
        transform.y = s.y + (target.y - s.y) * e;
        transform.k = s.k + (target.k - s.k) * e;
        applyPan();
        if (u < 1) { raf = requestAnimationFrame(frame); }
        else { raf = null; redraw(); }
      }
      raf = requestAnimationFrame(frame);
    }

    /** Center a node and glide to at least scale k. */
    function zoomToNode(id, k) {
      var p = layout.pos[id];
      if (!p) return;
      var svg = $(ids.svg);
      var W = svg.clientWidth || 900, H = svg.clientHeight || 700;
      k = Math.max(k || 0, transform.k);
      k = Math.min(Math.max(k, 0.05), 6);
      animateTo({ k: k, x: W / 2 - p.x * k, y: H / 2 - p.y * k });
    }

    function applyPan() {
      $(ids.gPan).setAttribute(
        "transform",
        "translate(" + transform.x + "," + transform.y + ") scale(" + transform.k + ")"
      );
    }

    function bounds() {
      var xs = [], ys = [];
      Object.keys(layout.pos).forEach(function (id) {
        xs.push(layout.pos[id].x);
        ys.push(layout.pos[id].y);
      });
      return {
        minX: Math.min.apply(null, xs),
        maxX: Math.max.apply(null, xs),
        minY: Math.min.apply(null, ys),
        maxY: Math.max.apply(null, ys)
      };
    }

    function fitAll() {
      var svg = $(ids.svg);
      var W = svg.clientWidth || 900;
      var H = svg.clientHeight || 700;
      var b = bounds();
      var pad = 48;
      var rw = b.maxX - b.minX || 1;
      var rh = b.maxY - b.minY || 1;
      transform.k = Math.min((W - pad * 2) / rw, (H - pad * 2) / rh);
      transform.k = Math.min(transform.k, 2.5);
      transform.k = Math.max(transform.k, 0.05);
      transform.x = W / 2 - (b.minX + b.maxX) / 2 * transform.k;
      transform.y = H / 2 - (b.minY + b.maxY) / 2 * transform.k;
      applyPan();
    }

    function redraw() {
      PoeRender.draw({
        svg: $(ids.svg),
        gEdges: $(ids.gEdges),
        gNodes: $(ids.gNodes),
        idx: idx,
        pos: layout.pos,
        transform: transform,
        selected: selected,
        onClick: function (id, n) {
          selected = id;
          show(n);
          redraw();
        },
        onDblClick: function (id) {
          selected = id;
          show(idx.byId[id]);
          zoomToNode(id, Math.max(0.6, transform.k * 1.9));
        },
        onHover: setHighlight
      });
      var meta = $(ids.hudMeta);
      if (meta) {
        var crumb = selected ? ancestorsOf(selected).reverse()
          .map(function (id) { return (idx.byId[id].label_zh || id); }).join(" › ") : "";
        meta.textContent = (crumb ? crumb + "  ·  " : "") + "k=" + transform.k.toFixed(2);
      }
    }

    function show(n) {
      var box = $(ids.inspector);
      if (!box) return;
      if (!n) {
        box.innerHTML =
          "<p class=\"empty\">拖拽平移 · 滚轮缩放 · 点节点看详情</p>" +
          "<p class=\"muted\">全量 " + Object.keys(idx.byId).length +
          " 节点 · 肘形连线减少重叠 · 有图节点=教材代表种</p>";
        return;
      }
      var tier = PoeTree.nodeTier(n);
      var html = "";
      if (n.thumb) {
        html += "<img src=\"" + n.thumb + "\" alt=\"\" style=\"width:100%;max-height:120px;object-fit:cover;border-radius:4px;border:1px solid rgba(212,176,106,0.35);margin-bottom:0.5rem\" loading=\"lazy\" />";
      }
      html += "<div class=\"id\">" + n.id + " · " + tier + "</div>";
      html += "<div class=\"title\">" + (n.label_zh || n.id) + "</div>";
      html += "<p class=\"muted\">" + (n.label_en || "") + " · " + (n.rank || "") + "</p>";
      if (n.example_zh) html += "<p><strong>例：</strong>" + n.example_zh + "</p>";
      if (n.card_zh) html += "<p>" + n.card_zh + "</p>";
      else if (n.detail_zh) html += "<p>" + n.detail_zh + "</p>";
      if (n.detail_en && n.detail_en !== n.card_en) {
        html += "<p class=\"muted\">" + n.detail_en + "</p>";
      } else if (n.card_en) {
        html += "<p class=\"muted\">" + n.card_en + "</p>";
      }
      if (n.appear_ga != null) html += "<p class=\"muted\">出现 ≈ " + n.appear_ga + " Ga · " + (n.band || "") + "</p>";
      if (n.chapter_path) {
        html += "<p><a href=\"" + n.chapter_path + "\" style=\"color:#d4b06a\">小说章节 →</a></p>";
      }
      box.innerHTML = html;
    }

    function flyTo(id) {
      if (!layout.pos[id]) return;
      selected = id;
      show(idx.byId[id]);
      zoomToNode(id, Math.max(0.7, transform.k));
    }

    function doSearch() {
      var qEl = $(ids.q);
      if (!qEl) return;
      var q = (qEl.value || "").trim().toLowerCase();
      if (!q) return;
      var hit = (pack.tree_nodes || []).find(function (n) {
        return (n.id && n.id.toLowerCase() === q) ||
          (n.label_zh && n.label_zh.indexOf(q) >= 0) ||
          (n.label_en && n.label_en.toLowerCase().indexOf(q) >= 0);
      });
      if (hit) flyTo(hit.id);
    }

    function boot(p) {
      pack = p;
      idx = PoeTree.buildIndex(p);
      layout = PoeTree.layoutFromPack(idx);
      var allocated = (pack.tree_nodes || []).filter(function (n) {
        return n.chapter_path || n.graph_path;
      }).length;
      var withThumb = (pack.tree_nodes || []).filter(function (n) { return n.thumb; }).length;
      var pt = $(ids.ptsTaxa);
      var ps = $(ids.ptsStory);
      if (pt) pt.textContent = "节点 " + Object.keys(idx.byId).length + " · 配图 " + withThumb;
      if (ps) ps.textContent = "故事钉 " + allocated;
      fitAll();
      show(null);
      redraw();
      inited = true;
    }

    function bind() {
      var svg = $(ids.svg);
      if (!svg || svg._evoBound) return;
      svg._evoBound = true;

      svg.addEventListener("mousedown", function (e) {
        if (e.button !== 0) return;
        if (raf) { cancelAnimationFrame(raf); raf = null; }
        dragging = true; moved = false; lx = e.clientX; ly = e.clientY;
      });
      window.addEventListener("mousemove", function (e) {
        if (!dragging) return;
        var dx = e.clientX - lx, dy = e.clientY - ly;
        if (Math.abs(dx) + Math.abs(dy) > 2) moved = true;
        transform.x += dx;
        transform.y += dy;
        lx = e.clientX; ly = e.clientY;
        applyPan();
      });
      window.addEventListener("mouseup", function () {
        if (dragging) { dragging = false; redraw(); }
      });
      svg.addEventListener("wheel", function (e) {
        e.preventDefault();
        if (raf) { cancelAnimationFrame(raf); raf = null; }
        // trackpad pinch / fine wheel → gentler steps, mouse wheel → larger
        var step = Math.min(0.28, Math.abs(e.deltaY) / 350 + 0.06);
        var f = e.deltaY < 0 ? 1 + step : 1 / (1 + step);
        var k2 = Math.max(0.04, Math.min(6, transform.k * f));
        var rect = svg.getBoundingClientRect();
        var mx = e.clientX - rect.left, my = e.clientY - rect.top;
        var wx = (mx - transform.x) / transform.k;
        var wy = (my - transform.y) / transform.k;
        transform.k = k2;
        transform.x = mx - wx * k2;
        transform.y = my - wy * k2;
        applyPan();
        clearTimeout(svg._zt);
        svg._zt = setTimeout(redraw, 90);
      }, { passive: false });
      // double-click empty space → glide-zoom out, centered on cursor
      svg.addEventListener("dblclick", function (e) {
        var rect = svg.getBoundingClientRect();
        var mx = e.clientX - rect.left, my = e.clientY - rect.top;
        var k2 = Math.max(0.05, transform.k / 1.9);
        var wx = (mx - transform.x) / transform.k;
        var wy = (my - transform.y) / transform.k;
        animateTo({ k: k2, x: mx - wx * k2, y: my - wy * k2 }, 420);
      });

      var bs = $(ids.btnSearch);
      var br = $(ids.btnReset);
      var qEl = $(ids.q);
      if (bs) bs.addEventListener("click", doSearch);
      if (qEl) qEl.addEventListener("keydown", function (e) {
        if (e.key === "Enter") doSearch();
      });
      if (br) br.addEventListener("click", function () {
        selected = null;
        fitAll();
        show(null);
        redraw();
      });
    }

    return {
      init: function (p) {
        bind();
        if (p) boot(p);
        else if (global.__NETWORK_PACK__) boot(global.__NETWORK_PACK__);
        else {
          fetch("data/network-pack.json")
            .then(function (r) { return r.json(); })
            .then(boot)
            .catch(function () {
              var box = $(ids.inspector);
              if (box) box.textContent = "加载失败";
            });
        }
      },
      resize: function () {
        if (!inited) return;
        fitAll();
        redraw();
      },
      flyTo: flyTo,
      isInited: function () { return inited; }
    };
  }

  global.EvoPoe = { create: create };

  // Standalone boot only when not inside evo-app shell
  if (typeof document !== "undefined" &&
      document.getElementById("poe-svg") &&
      !document.documentElement.classList.contains("evo-app")) {
    create().init();
  }
})(typeof window !== "undefined" ? window : (typeof globalThis !== "undefined" ? globalThis : this));
