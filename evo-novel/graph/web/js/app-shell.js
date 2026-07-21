/**
 * Unified EVO app shell — single page navigation.
 */
(function () {
  "use strict";
  var VIEWS = ["overview", "tree", "earth"];
  var poeOv = null, poeFull = null, earthOv = null, earthFull = null;

  function setView(name) {
    if (VIEWS.indexOf(name) < 0) name = "overview";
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
    if (name === "overview") {
      if (!poeOv) {
        poeOv = EvoPoe.create({
          svgId: "poe-svg-ov", gPanId: "g-pan-ov", gEdgesId: "g-edges-ov", gNodesId: "g-nodes-ov",
          inspectorId: "inspector-ov", hudMetaId: "hud-meta-ov", qId: "q-ov",
          btnSearchId: "btn-search-ov", btnResetId: "btn-reset-ov",
          ptsTaxaId: null, ptsStoryId: null
        });
      }
      if (!earthOv) {
        earthOv = EvoEarth.create({ prefix: "ov-", rootId: "earth-ov-root", zoomScope: "ov" });
      }
      if (!poeOv.isInited()) poeOv.init();
      if (!earthOv.isInited()) earthOv.init();
      setTimeout(function () { poeOv.resize(); earthOv.resize(); }, 100);
    }
    if (name === "tree") {
      if (!poeFull) poeFull = EvoPoe.create({});
      if (!poeFull.isInited()) poeFull.init();
      setTimeout(function () { poeFull.resize(); }, 100);
    }
    if (name === "earth") {
      if (!earthFull) earthFull = EvoEarth.create({ prefix: "fe-", rootId: "earth-full-root", zoomScope: "fe" });
      if (!earthFull.isInited()) earthFull.init();
      setTimeout(function () { earthFull.resize(); }, 100);
    }
  }

  function boot() {
    document.querySelectorAll("[data-view]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        setView(btn.getAttribute("data-view"));
      });
    });
    var hash = (location.hash || "#overview").replace("#", "");
    setView(hash);
    window.addEventListener("hashchange", function () {
      setView((location.hash || "#overview").replace("#", ""));
    });
    window.addEventListener("resize", function () {
      if (poeOv && poeOv.isInited()) poeOv.resize();
      if (poeFull && poeFull.isInited()) poeFull.resize();
      if (earthOv && earthOv.isInited()) earthOv.resize();
      if (earthFull && earthFull.isInited()) earthFull.resize();
    });
  }

  if (document.documentElement.classList.contains("evo-app")) {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
