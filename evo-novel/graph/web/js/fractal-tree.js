/**
 * fractal-tree.js — from-scratch fractal Tree-of-Life explorer engine.
 *
 * Replicates the OneZoom *experience* (self-similar fractal layout + infinite
 * semantic zoom, "Google-Earth for the tree of life"), NOT its code. The
 * fractal-layout idea is from the public papers (Rosindell & Harmon 2012,
 * PLoS Biol; Rosindell et al. 2020, bioRxiv). All code here is original and
 * safe for commercial use. Data is expected to be CC0 (Open Tree of Life);
 * images must be CC0 / CC-BY / CC-BY-SA only (see art/image-license.md).
 *
 * Canvas 2D so it scales from 883 curated nodes to 100k+ OpenTree tips.
 *
 * Public API:
 *   FractalTree.buildIndex(nodes, edges) -> idx
 *   FractalTree.layout(idx, opts)        -> mutates idx (x,y,angle,len,brad)
 *   FractalTree.Explorer(canvas, idx, o) -> interactive controller
 */
(function (global) {
  "use strict";

  // ---- index: adjacency + subtree sizes ----------------------------------
  function buildIndex(nodes, edges) {
    var byId = {}, children = {}, parent = {};
    nodes.forEach(function (n) { byId[n.id] = n; children[n.id] = []; });
    (edges || []).forEach(function (e) {
      var a = e[0], b = e[1], style = e[2];
      if (style === "dash") return;             // skip endosymbiosis/HGT overlays
      if (!byId[a] || !byId[b] || parent[b]) return;
      parent[b] = a;
      children[a].push(b);
    });
    // stable child order by English label — keeps layout deterministic
    Object.keys(children).forEach(function (id) {
      children[id].sort(function (a, b) {
        return String(byId[a].label_en || a).localeCompare(String(byId[b].label_en || b));
      });
    });
    var root = byId.luca ? "luca" : (nodes[0] && nodes[0].id);
    Object.keys(byId).forEach(function (id) { if (!parent[id] && id !== root) parent[id] = null; });

    // tips (leaf count) + depth, iterative post/pre-order to avoid deep recursion
    var tips = {}, depth = {};
    var order = [];
    (function walk() {
      var stack = [[root, 0]];
      while (stack.length) {
        var it = stack.pop(), id = it[0];
        depth[id] = it[1];
        order.push(id);
        (children[id] || []).forEach(function (c) { stack.push([c, it[1] + 1]); });
      }
    })();
    for (var i = order.length - 1; i >= 0; i--) {
      var id = order[i], ch = children[id] || [];
      if (!ch.length) { tips[id] = 1; continue; }
      var s = 0; ch.forEach(function (c) { s += tips[c] || 1; });
      tips[id] = s;
    }
    return {
      byId: byId, children: children, parent: parent,
      tips: tips, depth: depth, root: root, order: order
    };
  }

  // ---- fractal layout ------------------------------------------------------
  // Recursive polar placement: each node fans its children within an angular
  // wedge sized by sqrt(subtree tips); branch length shrinks with depth so
  // geometry compresses along branches (the self-similar OneZoom feel).
  function layout(idx, opts) {
    opts = opts || {};
    var baseLen = opts.baseLen || 220;
    var shrink = opts.shrink || 0.82;    // branch-length decay per generation
    var maxSpread = (opts.maxSpread || 150) * Math.PI / 180;
    var rootSpread = (opts.rootSpread || 300) * Math.PI / 180;
    var byId = idx.byId, children = idx.children, tips = idx.tips;

    // iterative DFS carrying (x, y, angle, length, spread)
    var stack = [{ id: idx.root, x: 0, y: 0, ang: -Math.PI / 2, len: baseLen, spread: rootSpread }];
    while (stack.length) {
      var s = stack.pop();
      var n = byId[s.id];
      n.x = s.x; n.y = s.y; n._ang = s.ang; n._len = s.len;
      var kids = children[s.id] || [];
      if (!kids.length) continue;
      var weights = kids.map(function (c) { return Math.sqrt(tips[c] || 1); });
      var total = weights.reduce(function (a, b) { return a + b; }, 0) || 1;
      var startA = s.ang - s.spread / 2;
      for (var i = 0; i < kids.length; i++) {
        var frac = weights[i] / total;
        var wedge = s.spread * frac;
        var dir = startA + wedge / 2;
        // blend toward parent heading so single-child chains stay straight
        if (kids.length === 1) dir = s.ang;
        var cx = s.x + Math.cos(dir) * s.len;
        var cy = s.y + Math.sin(dir) * s.len;
        stack.push({
          id: kids[i], x: cx, y: cy, ang: dir, len: s.len * shrink,
          spread: Math.min(wedge * 0.92, maxSpread)
        });
        startA += wedge;
      }
    }

    // subtree bounding radius (max dist from node to any descendant) — drives LOD
    var brad = {};
    for (var j = idx.order.length - 1; j >= 0; j--) {
      var id = idx.order[j], node = byId[id], ch = children[id] || [];
      var r = 0;
      for (var k = 0; k < ch.length; k++) {
        var c = byId[ch[k]];
        var d = Math.hypot(c.x - node.x, c.y - node.y) + (brad[ch[k]] || 0);
        if (d > r) r = d;
      }
      brad[id] = r;
    }
    idx.brad = brad;

    // world bounds for fit-to-screen
    var minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    idx.order.forEach(function (id) {
      var n = byId[id];
      if (n.x < minX) minX = n.x; if (n.x > maxX) maxX = n.x;
      if (n.y < minY) minY = n.y; if (n.y > maxY) maxY = n.y;
    });
    idx.bounds = { minX: minX, minY: minY, maxX: maxX, maxY: maxY };
    return idx;
  }

  // ---- explorer (render loop + interaction) --------------------------------
  function Explorer(canvas, idx, opts) {
    opts = opts || {};
    var ctx = canvas.getContext("2d");
    var dpr = global.devicePixelRatio || 1;
    var T = { x: 0, y: 0, k: 0.15 };          // world->screen: s = w*k + off
    var selected = null, hoverPath = {};
    var anim = null;

    // LOD thresholds (screen px)
    var CLUSTER_PX = 7;      // subtree smaller than this collapses to one dot
    var LABEL_PX = 26;       // draw label when local branch length exceeds this
    var THUMB_PX = 34;       // draw emblem/photo thumb above this
    var imgCache = {};

    function resize() {
      var w = canvas.clientWidth || canvas.parentNode.clientWidth || 900;
      var h = canvas.clientHeight || canvas.parentNode.clientHeight || 600;
      canvas.width = w * dpr; canvas.height = h * dpr;
      draw();
    }
    function W() { return canvas.width / dpr; }
    function H() { return canvas.height / dpr; }
    function sx(wx) { return wx * T.k + T.x; }
    function sy(wy) { return wy * T.k + T.y; }

    function fit() {
      var b = idx.bounds, w = W(), h = H();
      var bw = (b.maxX - b.minX) || 1, bh = (b.maxY - b.minY) || 1;
      T.k = 0.85 * Math.min(w / bw, h / bh);
      T.x = w / 2 - (b.minX + bw / 2) * T.k;
      T.y = h / 2 - (b.minY + bh / 2) * T.k;
    }

    function getImg(src) {
      if (!src) return null;
      var c = imgCache[src];
      if (c) return c.ok ? c.img : null;
      var img = new Image();
      var rec = { img: img, ok: false };
      imgCache[src] = rec;
      img.onload = function () { rec.ok = true; scheduleDraw(); };
      img.onerror = function () { rec.err = true; };
      img.src = src;
      return null;
    }

    function nodeColor(n) { return n.color || "#8aa0b8"; }

    // recursive draw with frustum cull + semantic LOD
    function drawSubtree(id) {
      var n = idx.byId[id];
      var srad = (idx.brad[id] || 0) * T.k;
      var cx = sx(n.x), cy = sy(n.y);
      // frustum cull: whole subtree bounding circle off screen
      if (cx + srad < -40 || cx - srad > W() + 40 ||
          cy + srad < -40 || cy - srad > H() + 40) return;

      var kids = idx.children[id] || [];

      // subtree too small on screen -> single cluster dot, stop descending
      if (srad < CLUSTER_PX || !kids.length) {
        var lit = hoverPath[id] || selected === id;
        ctx.beginPath();
        var r = kids.length ? Math.min(4, 1.5 + srad * 0.15) : 2.4;
        ctx.arc(cx, cy, r, 0, 6.2832);
        ctx.fillStyle = lit ? "#ffe9a8" : nodeColor(n);
        ctx.globalAlpha = kids.length ? 0.8 : 0.95;
        ctx.fill();
        ctx.globalAlpha = 1;
        return;
      }

      // draw branches to children, then recurse
      for (var i = 0; i < kids.length; i++) {
        var c = idx.byId[kids[i]];
        var lit = hoverPath[kids[i]];
        drawBranch(cx, cy, sx(c.x), sy(c.y), lit, idx.tips[kids[i]] || 1);
      }
      for (var j = 0; j < kids.length; j++) drawSubtree(kids[j]);

      drawMarker(id, cx, cy, n);
    }

    function drawBranch(x0, y0, x1, y1, lit, tipCount) {
      var w = Math.max(0.6, Math.min(4, Math.log(tipCount + 1) * 0.9));
      ctx.beginPath();
      ctx.moveTo(x0, y0);
      var mx = (x0 + x1) / 2, my = (y0 + y1) / 2;
      // slight perpendicular bow for an organic branch
      ctx.quadraticCurveTo(mx, my, x1, y1);
      ctx.strokeStyle = lit ? "#ffe9a8" : "#6b5a34";
      ctx.globalAlpha = lit ? 1 : 0.55;
      ctx.lineWidth = w;
      ctx.stroke();
      ctx.globalAlpha = 1;
    }

    function drawMarker(id, cx, cy, n) {
      var localLen = (n._len || 0) * T.k;    // spacing available around this node
      var lit = hoverPath[id] || selected === id;
      var thumb = n.thumb;
      var showThumb = thumb && localLen > THUMB_PX;

      if (showThumb) {
        var img = getImg(thumb);
        var R = Math.max(10, Math.min(26, localLen * 0.4));
        ctx.save();
        ctx.beginPath(); ctx.arc(cx, cy, R, 0, 6.2832); ctx.closePath();
        ctx.fillStyle = "#161009"; ctx.fill();
        if (img) {
          ctx.clip();
          ctx.imageSmoothingEnabled = false;   // crisp pixel emblems
          ctx.drawImage(img, cx - R, cy - R, R * 2, R * 2);
        }
        ctx.restore();
        ctx.beginPath(); ctx.arc(cx, cy, R, 0, 6.2832);
        ctx.strokeStyle = lit ? "#ffe9a8" : "#c9a86a";
        ctx.lineWidth = lit ? 2.4 : 1.4; ctx.stroke();
      } else {
        var rr = 3 + Math.min(6, Math.log((idx.tips[id] || 1) + 1) * 1.1);
        ctx.beginPath(); ctx.arc(cx, cy, rr, 0, 6.2832);
        ctx.fillStyle = lit ? "#ffe9a8" : nodeColor(n);
        ctx.fill();
        ctx.strokeStyle = "#f0d090"; ctx.lineWidth = lit ? 1.8 : 0.9; ctx.stroke();
      }

      var label = n.label_zh || n.label_en || "";
      if (localLen > LABEL_PX && label) {
        if (label.length > 12) label = label.slice(0, 11) + "…";
        ctx.font = (lit ? "bold " : "") + Math.max(10, Math.min(15, localLen * 0.22)) + "px 'Source Sans 3',sans-serif";
        ctx.textAlign = "center"; ctx.textBaseline = "middle";
        var ty = cy - (showThumb ? Math.max(14, localLen * 0.5) : 12);
        ctx.lineWidth = 3; ctx.strokeStyle = "rgba(8,6,3,0.85)";
        ctx.strokeText(label, cx, ty);
        ctx.fillStyle = lit ? "#fff3c8" : "#e8dcc0";
        ctx.fillText(label, cx, ty);
      }
    }

    function draw() {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, W(), H());
      ctx.fillStyle = opts.bg || "#0b0d12";
      ctx.fillRect(0, 0, W(), H());
      ctx.lineCap = "round"; ctx.lineJoin = "round";
      drawSubtree(idx.root);
      if (opts.onFrame) opts.onFrame(T);
    }
    var drawPending = false;
    function scheduleDraw() {
      if (drawPending) return;
      drawPending = true;
      requestAnimationFrame(function () { drawPending = false; draw(); });
    }

    // ---- hit testing: nearest node whose screen marker is under pointer ----
    function pick(px, py) {
      var best = null, bestD = 400;   // px^2 tolerance
      idx.order.forEach(function (id) {
        var srad = (idx.brad[id] || 0) * T.k;
        var n = idx.byId[id];
        var cx = sx(n.x), cy = sy(n.y);
        // only pick things that would be visible-ish
        if (cx < -20 || cx > W() + 20 || cy < -20 || cy > H() + 20) return;
        var isLeafish = srad < CLUSTER_PX || !(idx.children[id] || []).length;
        var localLen = (n._len || 0) * T.k;
        if (!isLeafish && localLen < 6) return;
        var d = (cx - px) * (cx - px) + (cy - py) * (cy - py);
        if (d < bestD) { bestD = d; best = id; }
      });
      return best;
    }

    // ---- lineage highlight -------------------------------------------------
    function ancestors(id) {
      var out = [], cur = id, guard = 0;
      while (cur != null && guard++ < 500) { out.push(cur); cur = idx.parent[cur]; }
      return out;
    }
    function setHover(id) {
      hoverPath = {};
      if (id) ancestors(id).forEach(function (a) { hoverPath[a] = true; });
      scheduleDraw();
    }

    // ---- eased camera animation -------------------------------------------
    function easeInOut(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
    function animateTo(tx, ty, tk, dur) {
      if (anim) cancelAnimationFrame(anim.raf);
      var s = { x: T.x, y: T.y, k: T.k }, t0 = performance.now();
      dur = dur || 620;
      (function step(now) {
        var p = Math.min(1, (now - t0) / dur), e = easeInOut(p);
        T.x = s.x + (tx - s.x) * e;
        T.y = s.y + (ty - s.y) * e;
        T.k = s.k + (tk - s.k) * e;
        draw();
        if (p < 1) anim = { raf: requestAnimationFrame(step) }; else anim = null;
      })(t0);
    }
    function flyTo(id, targetK) {
      var n = idx.byId[id]; if (!n) return;
      var k = targetK || Math.max(T.k, 0.6);
      animateTo(W() / 2 - n.x * k, H() / 2 - n.y * k, k, 700);
      selected = id;
      if (opts.onSelect) opts.onSelect(id, n);
    }

    // ---- pointer + wheel ---------------------------------------------------
    var dragging = false, lx = 0, ly = 0, moved = false;
    canvas.addEventListener("mousedown", function (e) {
      dragging = true; moved = false; lx = e.clientX; ly = e.clientY;
    });
    global.addEventListener("mousemove", function (e) {
      if (dragging) {
        var dx = e.clientX - lx, dy = e.clientY - ly;
        if (Math.abs(dx) + Math.abs(dy) > 3) moved = true;
        T.x += dx; T.y += dy; lx = e.clientX; ly = e.clientY;
        scheduleDraw();
        return;
      }
      var rect = canvas.getBoundingClientRect();
      var id = pick(e.clientX - rect.left, e.clientY - rect.top);
      canvas.style.cursor = id ? "pointer" : "grab";
      setHover(id);
    });
    global.addEventListener("mouseup", function (e) {
      if (dragging && !moved) {
        var rect = canvas.getBoundingClientRect();
        var id = pick(e.clientX - rect.left, e.clientY - rect.top);
        if (id) { selected = id; if (opts.onSelect) opts.onSelect(id, idx.byId[id]); scheduleDraw(); }
      }
      dragging = false;
    });
    canvas.addEventListener("dblclick", function (e) {
      var rect = canvas.getBoundingClientRect();
      var mx = e.clientX - rect.left, my = e.clientY - rect.top;
      var id = pick(mx, my);
      if (id) { flyTo(id, T.k * 2.2); return; }
      // zoom into empty space, anchored on cursor
      var wx = (mx - T.x) / T.k, wy = (my - T.y) / T.k, nk = T.k * 1.9;
      animateTo(mx - wx * nk, my - wy * nk, nk, 420);
    });
    canvas.addEventListener("wheel", function (e) {
      e.preventDefault();
      var rect = canvas.getBoundingClientRect();
      var mx = e.clientX - rect.left, my = e.clientY - rect.top;
      var wx = (mx - T.x) / T.k, wy = (my - T.y) / T.k;
      var factor = Math.exp(-e.deltaY * 0.0015);
      T.k = Math.max(0.0008, Math.min(400, T.k * factor));
      T.x = mx - wx * T.k; T.y = my - wy * T.k;
      scheduleDraw();
    }, { passive: false });

    // ---- api ---------------------------------------------------------------
    resize();
    fit();
    draw();
    return {
      draw: draw, resize: resize, fit: function () { fit(); draw(); },
      flyTo: flyTo, animateTo: animateTo,
      getTransform: function () { return T; },
      setSelected: function (id) { selected = id; scheduleDraw(); },
      ancestors: ancestors
    };
  }

  global.FractalTree = { buildIndex: buildIndex, layout: layout, Explorer: Explorer };
})(typeof window !== "undefined" ? window : global);
