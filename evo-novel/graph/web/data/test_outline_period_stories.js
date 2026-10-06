#!/usr/bin/env node
/** Group outline chapters for one period, then render 这一纪的故事. */
var assert = require("assert");
var fs = require("fs");
var path = require("path");

var HERE = __dirname;
var RESOLVE = path.join(HERE, "..", "js", "explore-resolve.js");
var SHELL = path.join(HERE, "..", "js", "explore-shell.js");
var R = require(RESOLVE);
var Shell = require(SHELL);

var resolveSrc = fs.readFileSync(RESOLVE, "utf8");
assert.strictEqual(
  resolveSrc.split("function groupPeriodStories").length - 1,
  1,
  "groupPeriodStories defined once"
);
var shellSrc = fs.readFileSync(SHELL, "utf8");
assert.ok(shellSrc.indexOf('fetch("data/outline_v2.json")') >= 0, "shell fetches outline_v2.json");
assert.ok(shellSrc.indexOf('fetch("data/story_network.json")') >= 0, "shell fetches story_network.json");
assert.ok(
  shellSrc.indexOf('catch(function () { return { chapters: [] }; })') >= 0,
  "outline fetch failure returns an empty chapter pack"
);
assert.ok(shellSrc.indexOf("chaptersFromOutline(pack[5])") >= 0, "shell assigns chapters through the guard");
assert.deepStrictEqual(Shell.chaptersFromOutline(undefined), [], "missing pack is []");
assert.deepStrictEqual(Shell.chaptersFromOutline(null), [], "null pack is []");
assert.deepStrictEqual(Shell.chaptersFromOutline({}), [], "pack without chapters is []");
assert.deepStrictEqual(Shell.chaptersFromOutline({ chapters: [] }), [], "catch payload is []");
assert.deepStrictEqual(Shell.chaptersFromOutline({ chapters: "nope" }), [], "non-array chapters is []");
assert.deepStrictEqual(Shell.chaptersFromOutline({ chapters: { id: "ch001" } }), [], "object chapters is []");
assert.deepStrictEqual(
  Shell.chaptersFromOutline({ chapters: [{ id: "ch001" }] }),
  [{ id: "ch001" }],
  "array chapters pass through"
);
assert.strictEqual(Shell.shouldRenderPeriodSheet(null, "hadean"), true, "first paint still renders");
assert.strictEqual(Shell.shouldRenderPeriodSheet("hadean", "hadean"), false, "same period does not redraw");
assert.strictEqual(Shell.shouldRenderPeriodSheet("hadean", "siderian"), true, "a new period renders");
assert.deepStrictEqual(R.crossingNames(null), {}, "null network yields no names");
assert.deepStrictEqual(R.crossingNames({}), {}, "empty network yields no names");
assert.deepStrictEqual(R.crossingNames({ crossings: "goe", laterals: null }), {}, "non-array crossings are ignored");

var names = R.crossingNames({
  crossings: [{ id: "goe", name_zh: "大氧化" }],
  laterals: [{ id: "lat-mitochondria", type: "endosymbiosis" }]
});
assert.strictEqual(names.goe, "大氧化");
assert.strictEqual(names["lat-mitochondria"], undefined, "lateral without name_zh stays unnamed");

var chapters = [
  { id: "ch010", lane: "L01", lane_name_zh: "细菌", period: "orosirian", primary: true,
    title: "甲", science: "科甲", hook: "钩甲", tags: [], pending: false },
  { id: "ch011", lane: "L01", lane_name_zh: "细菌", period: "orosirian", primary: true,
    title: "乙<script>", science: "科乙", hook: "钩乙", tags: ["goe"], pending: false },
  { id: "ch012", lane: "L03", lane_name_zh: "原生真核", period: "orosirian", primary: true,
    title: "丙", science: "线粒体[待确认]", hook: "钩丙", tags: ["lat-mitochondria", "goe"], pending: true },
  { id: "nd-L00-001", lane: "L00", lane_name_zh: "起源", period: "orosirian", primary: false,
    title: "旁甲", science: "科旁", hook: "钩旁", tags: [], pending: false },
  { id: "nd-L02-001", lane: "L02", lane_name_zh: "古菌", period: "orosirian", primary: false,
    title: "旁乙", science: "科古", hook: "钩古", tags: [], pending: false },
  { id: "nd-L00-002", lane: "L00", lane_name_zh: "起源", period: "orosirian", primary: false,
    title: "旁甲二", science: "科旁二", hook: "钩旁二", tags: [], pending: false },
  { id: "nd-L02-002", lane: "L02", lane_name_zh: "古菌", period: "orosirian", primary: false,
    title: "旁丙", science: "", hook: "钩古2", tags: [], pending: false },
  { id: "ch001", lane: "L00", lane_name_zh: "起源", period: "eoarchean", primary: true,
    title: "别纪", science: "x", hook: "y", tags: ["goe"], pending: true }
];

var grouped = R.groupPeriodStories(chapters, "orosirian", names);
assert.ok(grouped, "lane-switch period groups");
assert.strictEqual(grouped.primary.length, 2, "primary lane switch is two headings");
assert.strictEqual(grouped.primary[0].lane, "L01");
assert.strictEqual(grouped.primary[0].lane_name_zh, "细菌");
assert.deepStrictEqual(grouped.primary[0].chapters.map(function (c) { return c.id; }), ["ch010", "ch011"]);
assert.strictEqual(grouped.primary[1].lane, "L03");
assert.strictEqual(grouped.primary[1].lane_name_zh, "原生真核");
assert.deepStrictEqual(grouped.primary[1].chapters.map(function (c) { return c.id; }), ["ch012"]);
assert.strictEqual(grouped.primary[1].chapters[0].pending, true);
assert.deepStrictEqual(grouped.primary[1].chapters[0].tag_names, ["大氧化"], "unnamed lateral omitted; crossing name kept");
assert.deepStrictEqual(grouped.primary[0].chapters[1].tag_names, ["大氧化"]);
assert.strictEqual(grouped.sides.length, 2, "side lanes");
assert.strictEqual(grouped.sides[0].lane_name_zh, "起源");
assert.deepStrictEqual(grouped.sides[0].chapters.map(function (c) { return c.id; }), ["nd-L00-001", "nd-L00-002"]);
assert.strictEqual(grouped.sides[1].lane_name_zh, "古菌");
assert.strictEqual(grouped.sides[1].chapters.length, 2);
assert.ok(grouped.primary.every(function (g) {
  return g.chapters.every(function (c) { return c.title !== "别纪"; });
}), "other period stays out");

assert.strictEqual(R.groupPeriodStories(chapters, "hadean", names), null, "empty period");
assert.strictEqual(R.groupPeriodStories([], "orosirian", names), null, "no chapters");
assert.strictEqual(R.groupPeriodStories(null, "orosirian", names), null, "null chapters");

var sideOnly = R.groupPeriodStories([{
  id: "nd-L02-009", lane: "L02", lane_name_zh: "古菌", period: "mesoarchean", primary: false,
  title: "缩进黑水", science: "局部氧化", hook: "暗缩进", tags: [], pending: false
}], "mesoarchean", {});
assert.strictEqual(sideOnly.primary.length, 0);
assert.strictEqual(sideOnly.sides.length, 1);
assert.strictEqual(sideOnly.sides[0].chapters.length, 1);

var html = Shell.periodStoriesHtml(grouped);
assert.ok(html.indexOf('<details class="period-stories" open><summary><h4>这一纪的故事</h4></summary>') >= 0, "story section starts open");
assert.ok(html.indexOf("主线 · 细菌") < html.indexOf("主线 · 原生真核"), "primary headings in order");
assert.ok(html.indexOf("主线 · 原生真核") < html.indexOf("起源 · 2 章"), "sides after primary");
assert.ok(html.indexOf("起源 · 2 章") < html.indexOf("古菌 · 2 章"), "side lanes in first-seen order");
assert.ok(html.indexOf("<summary>ch010 甲</summary>") >= 0, "compact primary line");
assert.ok(html.indexOf("<summary>ch012 丙</summary>") >= 0, "second primary line");
assert.ok(html.indexOf("<script>") < 0, "title escaped");
assert.ok(html.indexOf("&lt;script&gt;") >= 0, "escaped title kept");
assert.ok(html.indexOf("科学点") >= 0 && html.indexOf("科甲") >= 0, "science in detail");
assert.ok(html.indexOf("故事钩子") >= 0 && html.indexOf("钩甲") >= 0, "hook in detail");
assert.strictEqual((html.match(/class="badge warn">待确认</g) || []).length, 1, "pending tag once");
assert.ok(html.indexOf('class="badge warn">待确认<') >= 0, "pending uses warn badge");
assert.ok(html.indexOf('class="badge">大氧化<') >= 0, "crossing name");
assert.ok(html.indexOf("lat-mitochondria") < 0, "raw lateral id not shown");
assert.ok(html.indexOf("别纪") < 0, "other period not rendered");
assert.ok(html.indexOf('class="story-side-toggle" aria-expanded="false" aria-controls="story-side-L00"') >= 0, "side button names its list");
assert.ok(html.indexOf('<ul class="story-list" id="story-side-L00">') >= 0, "side list id matches aria-controls");
assert.ok(html.indexOf('aria-controls="story-side-L02"') >= 0 && html.indexOf('id="story-side-L02"') >= 0, "each side lane has its own list id");
assert.ok(html.indexOf("story-side is-open") < 0, "side lane has no open class");
assert.ok(html.indexOf('class="story-chap" open') < 0, "chapter detail starts closed");
assert.ok(html.indexOf("<summary>nd-L00-001 旁甲</summary>") >= 0, "side list line");
assert.ok(
  html.indexOf("<summary>nd-L00-001 旁甲</summary>") < html.indexOf("<summary>nd-L00-002 旁甲二</summary>"),
  "merged side lane keeps outline order"
);

var sideHtml = Shell.periodStoriesHtml(sideOnly);
assert.ok(sideHtml.indexOf("这一纪的故事") >= 0, "side-only period still has the section");
assert.ok(sideHtml.indexOf("主线") < 0, "no primary heading when there is no primary");
assert.ok(sideHtml.indexOf("古菌 · 1 章") >= 0, "one side chapter");

assert.strictEqual(Shell.periodStoriesHtml(null), "", "null group renders nothing");
assert.strictEqual(Shell.periodStoriesHtml({ primary: [], sides: [] }), "", "empty group renders nothing");

var period = {
  id: "orosirian",
  ecology: { detail_zh: "造山纪正文。", atmosphere_zh: "大气一句。" },
  layer_zh: [{ text: "线索一", kind: "event", source: "canon" }]
};
var ctx = {
  thick: {},
  intros: { by_name: {} },
  nodes: [],
  periods: [period],
  outlineChapters: chapters,
  tagNames: names
};
var prose = Shell.periodProseHtml(period, ctx, [], R);
var iClue = prose.indexOf("这一纪的线索");
var iStory = prose.indexOf("这一纪的故事");
var iAir = prose.indexOf("大气一句");
assert.ok(iClue >= 0 && iStory > iClue && iAir > iStory, "stories sit under the clue layer, before ecology lines");
var bare = Shell.periodProseHtml(period, {
  thick: {}, intros: { by_name: {} }, nodes: [], periods: [period]
}, [], R);
assert.ok(bare.indexOf("这一纪的故事") < 0, "no outline means no story section");
var emptyPeriod = {
  id: "hadean",
  ecology: { detail_zh: "冥古宙正文。" },
  layer_zh: [{ text: "线索一", kind: "event" }]
};
var emptyProse = Shell.periodProseHtml(emptyPeriod, ctx, [], R);
assert.ok(emptyProse.indexOf("这一纪的线索") >= 0, "empty period keeps clues");
assert.ok(emptyProse.indexOf("这一纪的故事") < 0, "empty period omits the story section");

console.log("ok — outline period stories");
