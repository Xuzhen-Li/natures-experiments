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
  // slot positions filled center-out: rank 0 (biggest) -> middle slot,
  // then alternating right/left. Returns res where res[rank] = slotIndex.
  function centerOut(n) {
    var mid = Math.floor((n - 1) / 2), res = [mid], used = {}, step = 1;
    used[mid] = 1;
    while (res.length < n) {
      var right = mid + step, left = mid - step;
      if (right < n && !used[right]) { res.push(right); used[right] = 1; }
      if (left >= 0 && !used[left]) { res.push(left); used[left] = 1; }
      step++;
    }
    return res;
  }

  function layout(idx, opts) {
    opts = opts || {};
    var shape = opts.shape || "spiral";   // spiral | fern | balanced
    var baseLen = opts.baseLen || 220;
    var shrink = opts.shrink || 0.82;    // branch-length decay per generation
    var maxSpread = (opts.maxSpread || 150) * Math.PI / 180;
    var rootSpread = (opts.rootSpread || 300) * Math.PI / 180;
    var byId = idx.byId, children = idx.children, tips = idx.tips;

    // OneZoom-like coil: the biggest child continues near the parent heading;
    // smaller children peel off to alternating sides within a shrinking wedge.
    // Children are pre-sorted by label; re-sort by subtree size desc for layout,
    // then interleave big->center, rest->outer, so the trunk flows and twigs fan.
    var stack = [{ id: idx.root, x: 0, y: 0, ang: -Math.PI / 2, len: baseLen, spread: rootSpread }];
    while (stack.length) {
      var s = stack.pop();
      var n = byId[s.id];
      n.x = s.x; n.y = s.y; n._ang = s.ang; n._len = s.len;
      var kids = (children[s.id] || []);
      if (!kids.length) continue;
      // order by subtree size desc so the biggest keeps the "trunk"
      var ordered = kids.slice().sort(function (a, b) { return (tips[b] || 1) - (tips[a] || 1); });
      var weights = ordered.map(function (c) { return Math.sqrt(tips[c] || 1); });
      var total = weights.reduce(function (a, b) { return a + b; }, 0) || 1;
      var slices = ordered.map(function (_, w) { return s.spread * (weights[w] / total); });

      // build left->right sequence of {id, slice} per visualisation shape
      var seq;
      if (shape === "fern") {
        // one-sided frond: biggest continues, rest peel to a single side
        seq = ordered.map(function (id, w) { return { id: id, slice: slices[w] }; });
      } else if (shape === "balanced") {
        // symmetric dendrogram fan in original (label) order
        var lab = kids.slice();
        seq = lab.map(function (id) {
          var w = ordered.indexOf(id);
          return { id: id, slice: slices[w] };
        });
      } else {
        // spiral (default): biggest in the centre, others alternate outward
        var slotOrder = centerOut(ordered.length);
        seq = new Array(ordered.length);
        for (var r = 0; r < ordered.length; r++) seq[slotOrder[r]] = { id: ordered[r], slice: slices[r] };
      }

      // spiral adds a gentle constant twist per generation -> global coil
      var coil = shape === "spiral" ? 0.16 : 0;
      var baseAng = s.ang + coil;
      var startA = (shape === "fern") ? baseAng : baseAng - s.spread / 2;
      for (var i = 0; i < seq.length; i++) {
        var it = seq[i];
        var dir = startA + it.slice / 2;
        if (seq.length === 1) dir = baseAng;
        var cx = s.x + Math.cos(dir) * s.len;
        var cy = s.y + Math.sin(dir) * s.len;
        stack.push({
          id: it.id, x: cx, y: cy, ang: dir, len: s.len * shrink,
          spread: Math.min(it.slice * 0.95, maxSpread)
        });
        startA += it.slice;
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

    // OneZoom palette: white canvas, grey tapering branches, green leaf tips,
    // large translucent "signpost" circles at major clades.
    var BG = opts.bg || "#ffffff";
    var BRANCH = opts.branch || "#9a9a9a";
    var LEAF_OK = "#7cb342";     // green (least concern feel — our own, not IUCN data)
    var LEAF_ALT = "#c56b3a";    // extinct / no-data warm
    var SIGN_FILL = "rgba(140,140,140,0.30)";
    var SIGN_TEXT = "#4a4a4a";
    var TEXT_INK = opts.textInk || "#3a3a3a";
    var TEXT_HALO = opts.textHalo || "rgba(255,255,255,0.92)";
    function ringColor(n) { return n.color || "#8a8a8a"; }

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

    function nodeColor(n) { return n.color || (n.extinct ? "#a98d5e" : "#6f9e5a"); }

    // recursive draw with frustum cull + semantic LOD
    function drawSubtree(id) {
      var n = idx.byId[id];
      var srad = (idx.brad[id] || 0) * T.k;
      var cx = sx(n.x), cy = sy(n.y);
      // frustum cull: whole subtree bounding circle off screen
      if (cx + srad < -40 || cx - srad > W() + 40 ||
          cy + srad < -40 || cy - srad > H() + 40) return;

      var kids = idx.children[id] || [];

      // internal subtree too small on screen -> single cluster dot, stop descending
      if (kids.length && srad < CLUSTER_PX) {
        var lit = hoverPath[id] || selected === id;
        ctx.beginPath();
        ctx.arc(cx, cy, Math.min(4, 1.5 + srad * 0.15), 0, 6.2832);
        ctx.fillStyle = lit ? "#e0a838" : nodeColor(n);
        ctx.globalAlpha = 0.85;
        ctx.fill();
        ctx.globalAlpha = 1;
        return;
      }
      // leaves fall through: no children loops run, drawMarker renders the disc

      // draw tapered limbs to children, then recurse, then this node's marker
      var pw = branchWidth(id);
      for (var i = 0; i < kids.length; i++) {
        var c = idx.byId[kids[i]];
        drawBranch(cx, cy, sx(c.x), sy(c.y), hoverPath[kids[i]], pw, branchWidth(kids[i]));
      }
      for (var j = 0; j < kids.length; j++) drawSubtree(kids[j]);

      drawMarker(id, cx, cy, n);
    }

    // trunk width (screen px) from subtree size — thick near root, thin at twigs
    function branchWidth(id) {
      var base = Math.max(0.5, Math.min(24, Math.log((idx.tips[id] || 1) + 1) * 1.8));
      return base * Math.min(1.5, Math.max(0.4, T.k * 4));
    }

    // filled tapering quad = organic tree limb (OneZoom look)
    function drawBranch(x0, y0, x1, y1, lit, w0, w1) {
      var dx = x1 - x0, dy = y1 - y0, len = Math.hypot(dx, dy) || 1;
      var nx = -dy / len, ny = dx / len, h0 = w0 / 2, h1 = Math.max(0.4, w1 / 2);
      ctx.beginPath();
      ctx.moveTo(x0 + nx * h0, y0 + ny * h0);
      ctx.lineTo(x1 + nx * h1, y1 + ny * h1);
      ctx.lineTo(x1 - nx * h1, y1 - ny * h1);
      ctx.lineTo(x0 - nx * h0, y0 - ny * h0);
      ctx.closePath();
      ctx.fillStyle = lit ? "#e0a838" : BRANCH;
      ctx.fill();
    }

    // green leaf glyph (teardrop with midrib) angled along the branch heading
    function drawLeaf(cx, cy, ang, size, col, lit) {
      ctx.save();
      ctx.translate(cx, cy);
      ctx.rotate(ang);
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.bezierCurveTo(size * 0.6, -size * 0.5, size * 1.1, -size * 0.15, size * 1.35, 0);
      ctx.bezierCurveTo(size * 1.1, size * 0.15, size * 0.6, size * 0.5, 0, 0);
      ctx.closePath();
      ctx.fillStyle = lit ? "#a5d66a" : col;
      ctx.fill();
      ctx.strokeStyle = "rgba(60,90,30,.45)"; ctx.lineWidth = 0.8; ctx.stroke();
      // midrib
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(size * 1.25, 0);
      ctx.strokeStyle = "rgba(60,90,30,.5)"; ctx.lineWidth = 0.7; ctx.stroke();
      ctx.restore();
    }

    function drawMarker(id, cx, cy, n) {
      var localLen = (n._len || 0) * T.k;
      var lit = hoverPath[id] || selected === id;
      var isLeaf = !(idx.children[id] || []).length;
      var showThumb = n.thumb && localLen > THUMB_PX;

      if (isLeaf) {
        if (showThumb) {
          var img = getImg(n.thumb);
          var R = Math.max(10, Math.min(30, localLen * 0.42));
          ctx.beginPath(); ctx.arc(cx, cy, R + 2.5, 0, 6.2832);
          ctx.fillStyle = lit ? "#a5d66a" : ringColor(n); ctx.fill();
          ctx.save();
          ctx.beginPath(); ctx.arc(cx, cy, R, 0, 6.2832); ctx.closePath();
          ctx.fillStyle = "#fff"; ctx.fill();
          if (img) { ctx.clip(); ctx.imageSmoothingEnabled = false; ctx.drawImage(img, cx - R, cy - R, R * 2, R * 2); }
          ctx.restore();
        } else {
          // green leaf tip (OneZoom signature)
          var lz = Math.max(3, Math.min(15, localLen * 0.5));
          var col = n.extinct ? LEAF_ALT : (n.color || LEAF_OK);
          drawLeaf(cx, cy, (n._ang || 0), lz, col, lit);
        }
      } else {
        // interior node: signpost circle when it has real screen presence
        var sr = Math.min((idx.brad[id] || 0) * T.k * 0.42, localLen * 1.1);
        if (sr > 26) {
          ctx.beginPath(); ctx.arc(cx, cy, sr, 0, 6.2832);
          ctx.fillStyle = lit ? "rgba(224,168,56,0.22)" : SIGN_FILL;
          ctx.fill();
          var label = n.label_zh || n.label_en || "";
          if (label) {
            var fs = Math.max(11, Math.min(26, sr * 0.3));
            ctx.font = "600 " + fs + "px 'Source Sans 3',sans-serif";
            ctx.textAlign = "center"; ctx.textBaseline = "middle";
            ctx.lineWidth = 3.5; ctx.strokeStyle = TEXT_HALO;
            ctx.strokeText(label, cx, cy - fs * 0.3);
            ctx.fillStyle = lit ? "#7a4a12" : SIGN_TEXT;
            ctx.fillText(label, cx, cy - fs * 0.3);
            var cnt = (idx.tips[id] || 1);
            if (cnt > 1) {
              ctx.font = Math.max(9, fs * 0.6) + "px 'Source Sans 3',sans-serif";
              ctx.fillStyle = "#7a7a7a";
              ctx.fillText(cnt.toLocaleString() + " 种", cx, cy + fs * 0.7);
            }
          }
        } else if (localLen > 8) {
          var rr = Math.max(1.5, Math.min(5, localLen * 0.14));
          ctx.beginPath(); ctx.arc(cx, cy, rr, 0, 6.2832);
          ctx.fillStyle = lit ? "#e0a838" : "#8a8a8a"; ctx.fill();
        }
      }

      // small leaf-label for tips (interior handled by signpost above)
      if (isLeaf && !showThumb && localLen > LABEL_PX) {
        var lbl = n.label_zh || n.label_en || "";
        if (lbl) {
          if (lbl.length > 12) lbl = lbl.slice(0, 11) + "…";
          ctx.font = (lit ? "bold " : "") + Math.max(10, Math.min(15, localLen * 0.2)) + "px 'Source Sans 3',sans-serif";
          ctx.textAlign = "center"; ctx.textBaseline = "middle";
          ctx.lineWidth = 3.2; ctx.strokeStyle = TEXT_HALO;
          ctx.strokeText(lbl, cx, cy - 12);
          ctx.fillStyle = lit ? "#4a7a1a" : TEXT_INK;
          ctx.fillText(lbl, cx, cy - 12);
        }
      }
    }

    function draw() {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, W(), H());
      ctx.fillStyle = BG;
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
