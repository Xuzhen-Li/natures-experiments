/**
 * EVO app shell — dual portal + story + deeptime only.
 * Legacy hashes #tree / #earth / #overview soft-redirect to #deeptime
 * (PoE/ICS product UI retired 2026-07-23; see research/fable5-deeptime-unify-design.md).
 */
(function () {
  "use strict";
  var VIEWS = ["home", "story", "deeptime"];
  var LEGACY_TO_DEEPTIME = { tree: 1, earth: 1, overview: 1 };
  var storyNodes = null;
  var storyById = {};

  /** Resolve index.json path (relative to graph/) for URLs served from graph/web/. */
  function resolveGraphPath(p) {
    if (!p) return null;
    if (/^https?:\/\//i.test(p)) return p;
    if (p.indexOf("../") === 0) return "../" + p;
    return "../" + p;
  }

  /** Map legacy science views → deeptime; unknown → home. */
  function resolveViewName(name) {
    if (LEGACY_TO_DEEPTIME[name]) return "deeptime";
    if (VIEWS.indexOf(name) < 0) return "home";
    return name;
  }

  function setView(name) {
    name = resolveViewName(name);
    VIEWS.forEach(function (v) {
      var el = document.getElementById("view-" + v);
      if (el) el.classList.toggle("active", v === name);
      document.querySelectorAll("[data-view=\"" + v + "\"]").forEach(function (btn) {
        btn.classList.toggle("active", v === name);
      });
    });
    if (location.hash.replace("#", "") !== name) {
      history.replaceState(null, "", "#" + name);
    }
    if (name === "story") ensureStoryList();
    if (name === "deeptime") ensureDeeptimeFrame();
  }

  function ensureDeeptimeFrame() {
    var frame = document.getElementById("deeptime-frame");
    if (!frame) return;
    if (!frame.getAttribute("src")) {
      frame.setAttribute("src", frame.getAttribute("data-src") || "timeline.html");
    }
  }

  function statusClass(st) {
    if (st === "final") return "ok";
    if (st === "stub" || st === "planned") return "dim";
    if (st === "event") return "evt";
    if (st === "open") return "hub";
    return "";
  }

  function cardHtml(n, cls) {
    if (!n || !n.card_zh) return "";
    var en = n.card_en
      ? '<span class="card-en">' + escapeHtml(n.card_en) + "</span>"
      : "";
    return '<p class="' + (cls || "story-card") + '">' + escapeHtml(n.card_zh) + en + "</p>";
  }

  /** Deep-link into timeline.html?period=<id> when embedded or standalone. */
  function deeptimePeriodUrl(periodId) {
    if (!periodId) return null;
    return "timeline.html?period=" + encodeURIComponent(periodId);
  }

  function earthCtaHtml(n) {
    var pid = n && n.period_id;
    if (pid) {
      return '<div class="story-quick">' +
        '<button type="button" data-deeptime-period="' + escapeHtml(pid) + '">看当时的地球（' +
        escapeHtml(pid) + '）→</button></div>';
    }
    return '<div class="story-quick"><button type="button" data-view="deeptime">看当时的地球 →</button></div>';
  }

  function goDeeptimePeriod(periodId) {
    setView("deeptime");
    var frame = document.getElementById("deeptime-frame");
    if (!frame) return;
    var url = deeptimePeriodUrl(periodId) || "timeline.html";
    // Force reload so ?period= is honored even if iframe already had timeline.html
    frame.setAttribute("src", url);
  }

  function renderStoryList(nodes) {
    var list = document.getElementById("story-list");
    if (!list) return;
    var html = "";
    nodes.forEach(function (n) {
      var t = (n.t_ga != null) ? (n.t_ga + " Ga") : "";
      var card = n.card_zh
        ? '<span class="scard">' + escapeHtml(n.card_zh) + "</span>"
        : "";
      html += '<button type="button" class="story-item ' + statusClass(n.status) + '" data-story-id="' + n.id + '">' +
        '<span class="sid">' + n.id + '</span>' +
        '<span class="stitle">' + (n.title || n.id) + '</span>' +
        '<span class="smeta">' + (n.kind || "") + " · " + (n.status || "") + (t ? " · " + t : "") + "</span>" +
        card +
        "</button>";
    });
    list.innerHTML = html || '<p class="muted">无节点</p>';
  }

  function openStory(id) {
    var n = storyById[id];
    if (!n) return;
    var empty = document.getElementById("story-reader-empty");
    var frame = document.getElementById("story-frame");
    var url = resolveGraphPath(n.path);
    document.querySelectorAll(".story-item").forEach(function (el) {
      el.classList.toggle("active", el.getAttribute("data-story-id") === id);
    });
    if (!url) {
      if (empty) {
        empty.hidden = false;
        empty.innerHTML = "<h3>" + (n.title || id) + "</h3>" + cardHtml(n) +
          "<p class=\"muted\">此节点尚无正文路径（planned）。</p>" +
          earthCtaHtml(n);
      }
      if (frame) { frame.hidden = true; frame.removeAttribute("src"); }
      return;
    }
    if (/\.md($|\?)/i.test(url)) {
      if (frame) { frame.hidden = true; frame.removeAttribute("src"); }
      if (empty) {
        empty.hidden = false;
        empty.innerHTML = "<h3>" + (n.title || id) + "</h3>" + cardHtml(n) +
          "<p class=\"muted\">加载中…</p>";
      }
      fetch(url).then(function (r) {
        if (!r.ok) throw new Error(String(r.status));
        return r.text();
      }).then(function (text) {
        if (!empty) return;
        empty.hidden = false;
        empty.innerHTML =
          '<div class="story-md-head"><h3>' + (n.title || id) + '</h3>' +
          '<a class="chip" href="' + url + '" target="_blank" rel="noopener">源文件</a>' +
          (n.period_id
            ? '<button type="button" data-deeptime-period="' + escapeHtml(n.period_id) + '">看当时的地球 →</button>'
            : '<button type="button" data-view="deeptime">看当时的地球 →</button>') +
          '</div>' +
          cardHtml(n) +
          '<pre class="story-md">' + escapeHtml(text) + "</pre>";
      }).catch(function () {
        if (empty) {
          empty.hidden = false;
          empty.innerHTML = "<h3>" + (n.title || id) + "</h3>" + cardHtml(n) +
            "<p class=\"muted\">无法加载 " + url +
            '</p><p><a href="' + url + '" target="_blank" rel="noopener">尝试直接打开</a></p>' +
            earthCtaHtml(n);
        }
      });
      return;
    }
    if (empty) empty.hidden = true;
    if (frame) {
      frame.hidden = false;
      frame.setAttribute("src", url);
    }
  }

  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  function ensureStoryList() {
    if (storyNodes) return;
    fetch("../index.json").then(function (r) { return r.json(); }).then(function (data) {
      storyNodes = data.nodes || [];
      storyById = {};
      storyNodes.forEach(function (n) { storyById[n.id] = n; });
      renderStoryList(storyNodes);
    }).catch(function () {
      var list = document.getElementById("story-list");
      if (list) list.innerHTML = '<p class="muted">无法加载 ../index.json</p>';
    });
  }

  function boot() {
    document.addEventListener("click", function (e) {
      var t = e.target;
      if (!t || !t.closest) return;
      var periodBtn = t.closest("[data-deeptime-period]");
      if (periodBtn) {
        e.preventDefault();
        goDeeptimePeriod(periodBtn.getAttribute("data-deeptime-period"));
        return;
      }
      var viewBtn = t.closest("[data-view]");
      if (viewBtn) {
        var name = viewBtn.getAttribute("data-view");
        // Accept primary + legacy data-view values (legacy remapped inside setView)
        if (name && (VIEWS.indexOf(name) >= 0 || LEGACY_TO_DEEPTIME[name])) {
          e.preventDefault();
          setView(name);
          return;
        }
      }
      var item = t.closest("[data-story-id]");
      if (item) {
        e.preventDefault();
        var id = item.getAttribute("data-story-id");
        function go() { openStory(id); }
        if (storyById[id]) go();
        else {
          fetch("../index.json").then(function (r) { return r.json(); }).then(function (data) {
            storyNodes = data.nodes || [];
            storyById = {};
            storyNodes.forEach(function (n) { storyById[n.id] = n; });
            renderStoryList(storyNodes);
            go();
          });
        }
      }
    });
    var hash = (location.hash || "#home").replace("#", "");
    setView(hash);
    window.addEventListener("hashchange", function () {
      setView((location.hash || "#home").replace("#", ""));
    });
  }

  window.EvoAppShell = {
    VIEWS: VIEWS,
    LEGACY_TO_DEEPTIME: LEGACY_TO_DEEPTIME,
    resolveGraphPath: resolveGraphPath,
    resolveViewName: resolveViewName,
    setView: setView
  };

  if (document.documentElement.classList.contains("evo-app")) {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
