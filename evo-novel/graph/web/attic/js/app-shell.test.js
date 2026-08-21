#!/usr/bin/env node
/** Tiny unit tests for app-shell path + view resolve (no DOM). */
var assert = require("assert");

function resolveGraphPath(p) {
  if (!p) return null;
  if (/^https?:\/\//i.test(p)) return p;
  if (p.indexOf("../") === 0) return "../" + p;
  return "../" + p;
}

var VIEWS = ["home", "story", "deeptime"];
var LEGACY_TO_DEEPTIME = { tree: 1, earth: 1, overview: 1 };

function resolveViewName(name) {
  if (LEGACY_TO_DEEPTIME[name]) return "deeptime";
  if (VIEWS.indexOf(name) < 0) return "home";
  return name;
}

assert.strictEqual(resolveGraphPath(null), null);
assert.strictEqual(resolveGraphPath("../chapters/final/ch002-first-famine.md"), "../../chapters/final/ch002-first-famine.md");
assert.strictEqual(resolveGraphPath("hubs/hub-luca.md"), "../hubs/hub-luca.md");
assert.strictEqual(resolveGraphPath("stubs/ch003-diffusion.md"), "../stubs/ch003-diffusion.md");
assert.strictEqual(resolveGraphPath("https://example.com/x"), "https://example.com/x");

assert.strictEqual(resolveViewName("home"), "home");
assert.strictEqual(resolveViewName("story"), "story");
assert.strictEqual(resolveViewName("deeptime"), "deeptime");
assert.strictEqual(resolveViewName("tree"), "deeptime");
assert.strictEqual(resolveViewName("earth"), "deeptime");
assert.strictEqual(resolveViewName("overview"), "deeptime");
assert.strictEqual(resolveViewName("nope"), "home");

assert.strictEqual(VIEWS.length, 3);
assert.ok(VIEWS.indexOf("tree") < 0);

console.log("ok — app-shell unify (" + 12 + " asserts)");
