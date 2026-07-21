/**
 * PoE-inspired renderer: gold edges, glowing node tiers, viewport cull, thumbs.
 */
(function (global) {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";

  function el(name, attrs) {
    var n = document.createElementNS(NS, name);
    if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    return n;
  }

  function ensureDefs(svg) {
    if (svg.querySelector("#poe-defs")) return;
    var defs = el("defs", { id: "poe-defs" });
    defs.innerHTML =
      '<filter id="glow-sm" x="-80%" y="-80%" width="260%" height="260%">' +
      '<feGaussianBlur stdDeviation="1.6" result="b"/>' +
      '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>' +
      '<filter id="glow-lg" x="-100%" y="-100%" width="300%" height="300%">' +
      '<feGaussianBlur stdDeviation="3.2" result="b"/>' +
      '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>' +
      '<radialGradient id="node-fill" cx="35%" cy="30%" r="70%">' +
      '<stop offset="0%" stop-color="#f0e6d0"/>' +
      '<stop offset="55%" stop-color="#8a7040"/>' +
      '<stop offset="100%" stop-color="#2a1e10"/></radialGradient>' +
      '<radialGradient id="key-fill" cx="40%" cy="30%" r="75%">' +
      '<stop offset="0%" stop-color="#ffe9a8"/>' +
      '<stop offset="40%" stop-color="#c9a04a"/>' +
      '<stop offset="100%" stop-color="#3a2810"/></radialGradient>' +
      '<clipPath id="thumb-clip"><circle cx="0" cy="0" r="16"/></clipPath>' +
      '<clipPath id="thumb-clip-lg"><circle cx="0" cy="0" r="24"/></clipPath>';
    svg.insertBefore(defs, svg.firstChild);
  }

  function radiusFor(tier) {
    if (tier === "keystone") return 22;
    if (tier === "notable") return 14;
    if (tier === "medium") return 8;
    return 4;
  }

  /**
   * Smooth horizontal S-curve (cubic Bézier) from parent to child — the organic
   * OneZoom/branch feel. Control points sit on the parent's and child's own
   * heights so branches ease out horizontally and settle into each child.
   */
  function edgePath(A, B) {
    var dx = B.x - A.x;
    var c = Math.max(18, Math.abs(dx) * 0.5);
    return "M" + A.x + "," + A.y +
      " C" + (A.x + c) + "," + A.y +
      " " + (B.x - c) + "," + B.y +
      " " + B.x + "," + B.y;
  }

  function draw(opts) {
    var svg = opts.svg;
    var gEdges = opts.gEdges;
    var gNodes = opts.gNodes;
    var idx = opts.idx;
    var pos = opts.pos;
    var transform = opts.transform;
    var selected = opts.selected;
    var onClick = opts.onClick;

    ensureDefs(svg);
    while (gEdges.firstChild) gEdges.removeChild(gEdges.firstChild);
    while (gNodes.firstChild) gNodes.removeChild(gNodes.firstChild);

    var W = svg.clientWidth || 900;
    var H = svg.clientHeight || 700;
    var pad = 120 / transform.k;
    var x0 = (-transform.x) / transform.k - pad;
    var y0 = (-transform.y) / transform.k - pad;
    var x1 = (W - transform.x) / transform.k + pad;
    var y1 = (H - transform.y) / transform.k + pad;

    function visible(p) {
      return p && p.x >= x0 && p.x <= x1 && p.y >= y0 && p.y <= y1;
    }

    // edges — full tree, viewport cull only
    Object.keys(idx.children).forEach(function (pid) {
      var A = pos[pid];
      if (!A) return;
      (idx.children[pid] || []).forEach(function (cid) {
        var B = pos[cid];
        if (!B) return;
        if (!visible(A) && !visible(B)) return;
        var n = idx.byId[cid];
        var col = (n && n.color) || "#c9a86a";
        var rw = (n && n.rank_w) != null ? n.rank_w : 9;
        gEdges.appendChild(el("path", {
          class: "poe-edge",
          "data-edge": cid,
          d: edgePath(A, B),
          fill: "none",
          stroke: col,
          "stroke-width": rw <= 3 ? 2 : rw <= 6 ? 1.4 : 0.9,
          "stroke-opacity": rw <= 4 ? 0.75 : 0.4
        }));
      });
    });

    Object.keys(pos).forEach(function (id) {
      var p = pos[id];
      if (!visible(p)) return;
      var n = idx.byId[id];
      if (!n) return;
      var tier = global.PoeTree.nodeTier(n);
      if (transform.k < 0.12 && tier === "small") return;
      if (transform.k < 0.08 && tier === "medium") return;

      var r = radiusFor(tier);
      // PoE level-of-detail: backbone (keystone/notable) always wears its
      // emblem; medium reveals on mild zoom; the many small tips stay glowing
      // dots until zoomed in — keeps the overview a clean constellation.
      var thumbZoom = tier === "small" ? 0.28 : tier === "medium" ? 0.11 : 0;
      var hasThumb = !!(n.thumb && transform.k >= thumbZoom);
      var g = el("g", {
        class: "poe-node " + tier + (selected === id ? " sel" : "") + (hasThumb ? " has-thumb" : ""),
        transform: "translate(" + p.x + "," + p.y + ")",
        "data-id": id
      });

      if (tier === "keystone" || tier === "notable") {
        g.appendChild(el("circle", {
          r: String(r + 6),
          fill: "none",
          stroke: "#d4b06a",
          "stroke-width": tier === "keystone" ? "2.4" : "1.6",
          opacity: "0.9",
          filter: "url(#glow-lg)"
        }));
      }

      if (hasThumb) {
        var clip = tier === "keystone" ? "url(#thumb-clip-lg)" : "url(#thumb-clip)";
        var imgR = tier === "keystone" ? 24 : (tier === "notable" || tier === "medium" ? 16 : 12);
        g.appendChild(el("circle", {
          r: String(imgR + 2),
          fill: "#1a1208",
          stroke: "#d4b06a",
          "stroke-width": tier === "small" ? "1" : "1.5"
        }));
        g.appendChild(el("image", {
          href: n.thumb,
          x: String(-imgR), y: String(-imgR),
          width: String(imgR * 2), height: String(imgR * 2),
          "clip-path": clip,
          preserveAspectRatio: "xMidYMid slice",
          style: "image-rendering: pixelated"
        }));
      } else {
        g.appendChild(el("circle", {
          r: String(r),
          fill: tier === "keystone" || tier === "notable" ? "url(#key-fill)" : (n.color || "#7a90a8"),
          stroke: tier === "small" ? "#c9a86a" : "#f0d090",
          "stroke-width": tier === "small" ? "0.8" : "1.4",
          filter: tier === "small" ? "url(#glow-sm)" : "url(#glow-lg)"
        }));
        if (tier === "keystone") {
          g.appendChild(el("circle", {
            r: "6", fill: n.color || "#4caf80", stroke: "#fff3c8", "stroke-width": "1"
          }));
        }
      }

      if (tier !== "small" || transform.k > 0.5) {
        var label = el("text", {
          x: "0",
          y: String(hasThumb ? (r + 18) : -(r + 8)),
          "text-anchor": "middle",
          class: "poe-label"
        });
        var zh = n.label_zh || n.label_en || id;
        label.textContent = zh.length > 14 ? zh.slice(0, 13) + "…" : zh;
        g.appendChild(label);
      }

      g.addEventListener("click", function (ev) {
        ev.stopPropagation();
        if (onClick) onClick(id, n);
      });
      if (opts.onDblClick) {
        g.addEventListener("dblclick", function (ev) {
          ev.stopPropagation();
          opts.onDblClick(id, n);
        });
      }
      if (opts.onHover) {
        g.addEventListener("mouseenter", function () { opts.onHover(id); });
        g.addEventListener("mouseleave", function () { opts.onHover(null); });
      }
      gNodes.appendChild(g);
    });
  }

  global.PoeRender = { draw: draw, radiusFor: radiusFor, edgePath: edgePath };
})(typeof window !== "undefined" ? window : global);
