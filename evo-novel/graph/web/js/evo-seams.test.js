#!/usr/bin/env node
/** Contract smoke for EvoTree / EvoEarth (no iframe). */
var assert = require("assert");

function makeEvoTree() {
  var cbs = [];
  var panelOn = true;
  var lastFly = null;
  var lastMa = null;
  return {
    flyTo: function (spec) { lastFly = spec; return Promise.resolve(spec); },
    setTimeCursor: function (ma) { lastMa = ma; },
    onNodeTap: function (cb) { cbs.push(cb); },
    setOzPanel: function (on) { panelOn = !!on; },
    _emit: function (payload) { cbs.forEach(function (cb) { cb(payload); }); },
    _state: function () { return { panelOn: panelOn, lastFly: lastFly, lastMa: lastMa }; }
  };
}

function makeEvoEarth() {
  var chrome = { timebar: true, panel: true };
  var idx = 0;
  var ready = false;
  var readyCbs = [];
  return {
    gotoIndex: function (i) { idx = i; },
    setChrome: function (opts) {
      if (opts.timebar !== undefined) chrome.timebar = !!opts.timebar;
      if (opts.panel !== undefined) chrome.panel = !!opts.panel;
    },
    onReady: function (cb) { if (ready) cb(); else readyCbs.push(cb); },
    _boot: function () { ready = true; readyCbs.splice(0).forEach(function (cb) { cb(); }); },
    _state: function () { return { chrome: chrome, idx: idx, ready: ready }; }
  };
}

var tree = makeEvoTree();
var got = null;
tree.onNodeTap(function (p) { got = p; });
tree.setOzPanel(false);
tree.setTimeCursor(541);
tree.flyTo({ ott: 877769, name: "Cyanobacteria" });
tree._emit({ sci: "Cyanobacteria", ott: 877769, ma: 2400, isLeaf: false });

assert.strictEqual(got.sci, "Cyanobacteria");
assert.strictEqual(got.ott, 877769);
assert.strictEqual(got.ma, 2400);
assert.strictEqual(got.isLeaf, false);
assert.strictEqual(tree._state().panelOn, false);
assert.strictEqual(tree._state().lastMa, 541);
assert.strictEqual(tree._state().lastFly.ott, 877769);

var earth = makeEvoEarth();
var readyHits = 0;
earth.onReady(function () { readyHits += 1; });
earth.setChrome({ timebar: false, panel: false });
earth.gotoIndex(3);
earth._boot();
earth.onReady(function () { readyHits += 1; });

assert.strictEqual(earth._state().chrome.timebar, false);
assert.strictEqual(earth._state().chrome.panel, false);
assert.strictEqual(earth._state().idx, 3);
assert.strictEqual(readyHits, 2);

console.log("ok — evo-seams (onNodeTap + setChrome)");
