/**
 * Nature's Experiments explorer shell.
 * Full-bleed tree stage; dossiers live in an on-demand reading drawer.
 */
(function (root) {
  "use strict";

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  var LAYER_KIND = {
    first_appearance: "首现",
    event: "事件",
    environment: "环境",
    life: "生物"
  };

  var CITE_RE = /\[S\d+(?:\s*[,，]\s*S?\d+)*\]/g;

  function layerSourceHtml(item) {
    if (!item || !item.source) return "";
    var url = item.url;
    if (url && /^https?:\/\//i.test(String(url))) {
      return '<span class="src"><a href="' + esc(url) + '" target="_blank" rel="noopener">' +
        esc(item.source) + "</a></span>";
    }
    return '<span class="src">' + esc(item.source) + "</span>";
  }

  function layerCluesHtml(items) {
    var list = [];
    (items || []).forEach(function (item) {
      if (!item || !String(item.text || "").trim()) return;
      list.push(item);
    });
    if (!list.length) return "";
    var lis = list.map(function (item) {
      var kind = LAYER_KIND[item.kind];
      var kindHtml = kind ? '<span class="layer-kind">' + kind + "</span>" : "";
      return "<li>" + kindHtml + esc(item.text) + layerSourceHtml(item) + "</li>";
    }).join("");
    return '<section class="layer-clues"><h4>这一纪的线索</h4><ul class="layer-list">' +
      lis + "</ul></section>";
  }

  function storyDetailHtml(ch) {
    var bits = [];
    if (ch.science) {
      bits.push('<p><span class="story-k">科学点</span>' + esc(ch.science) + "</p>");
    }
    if (ch.hook) {
      bits.push('<p><span class="story-k">故事钩子</span>' + esc(ch.hook) + "</p>");
    }
    var badges = [];
    if (ch.pending) badges.push('<span class="badge warn">待确认</span>');
    (ch.tag_names || []).forEach(function (name) {
      badges.push('<span class="badge">' + esc(name) + "</span>");
    });
    if (badges.length) bits.push('<div class="badges">' + badges.join("") + "</div>");
    return bits.join("");
  }

  function storyListHtml(chapters, listId) {
    var idAttr = listId ? ' id="' + esc(listId) + '"' : "";
    return '<ul class="story-list"' + idAttr + ">" + (chapters || []).map(function (ch) {
      return '<li><details class="story-chap"><summary>' + esc(ch.id) + " " + esc(ch.title) +
        "</summary><div class=\"story-detail\">" + storyDetailHtml(ch) + "</div></details></li>";
    }).join("") + "</ul>";
  }

  /** Fetch payload → chapter rows. A missing file, a bad body, or a non-array yields []. */
  function chaptersFromOutline(data) {
    if (!data || !Array.isArray(data.chapters)) return [];
    return data.chapters;
  }

  /** First paint has no rendered id, so it still draws. The same id does not redraw. */
  function shouldRenderPeriodSheet(renderedId, periodId) {
    return renderedId !== periodId;
  }

  /** Compact primary lists, then one collapsed line per side lane. Empty → "". */
  function periodStoriesHtml(grouped) {
    if (!grouped) return "";
    var primary = grouped.primary || [];
    var sides = grouped.sides || [];
    if (!primary.length && !sides.length) return "";
    var html = '<details class="period-stories" open><summary><h4>这一纪的故事</h4></summary>';
    primary.forEach(function (group) {
      html += '<div class="story-primary"><h5>主线 · ' + esc(group.lane_name_zh || group.lane) +
        "</h5>" + storyListHtml(group.chapters) + "</div>";
    });
    sides.forEach(function (group, index) {
      var n = (group.chapters || []).length;
      var listId = "story-side-" + String(group.lane || index);
      html += '<div class="story-side"><button type="button" class="story-side-toggle" aria-expanded="false" aria-controls="' +
        esc(listId) + '">' + esc(group.lane_name_zh || group.lane) + " · " + n + " 章</button>" +
        storyListHtml(group.chapters, listId) + "</div>";
    });
    return html + "</details>";
  }

  function extinctionCitations(source) {
    return String(source || "").split("；").map(function (s) { return s.trim(); }).filter(Boolean);
  }

  /** Sheet line: first citation, ~60 chars, plus a pointer at the 来源 tab. */
  function compactExtinctionSource(source) {
    var cites = extinctionCitations(source);
    if (!cites.length) return "";
    var first = cites[0];
    var truncated = first.length > 60;
    var shown = truncated ? first.slice(0, 60) + "…" : first;
    var hint = (truncated || cites.length > 1) ? "（更多见来源）" : "";
    return esc(shown) + hint;
  }

  function extinctionSourceFullHtml(source) {
    return extinctionCitations(source).map(function (c) { return esc(c); }).join("<br>");
  }

  function openExtinctionToast(periodId) {
    return periodId ? { periodId: periodId, open: true } : { periodId: null, open: false };
  }

  /** Close when the clock leaves the period that opened the toast. */
  function nextExtinctionToast(toast, periodId) {
    if (toast && toast.open && toast.periodId && toast.periodId !== periodId) {
      return { periodId: null, open: false };
    }
    if (toast && toast.open && toast.periodId) {
      return { periodId: toast.periodId, open: true };
    }
    return { periodId: null, open: false };
  }

  function extinctionLineHtml(p) {
    var x = p && p.extinction;
    if (!x || !String(x.name_zh || "").trim()) return "";
    var line = esc(x.name_zh) + "：属损失 " + esc(x.genus_loss_pct) + "，种损失 " + esc(x.species_loss_pct);
    var src = x.source ? ' <span class="src">' + compactExtinctionSource(x.source) + "</span>" : "";
    return '<p class="ext-line">' + line + src + "</p>";
  }

  function formatLinkedSources(sources, sourcesLink, formatSourceHtml) {
    var linkMap = sourcesLink || {};
    return (sources || []).filter(Boolean).map(function (src) {
      var raw = String(src);
      var meta = linkMap[raw];
      var url = meta && meta.url;
      if (url && /^https?:\/\//i.test(String(url))) {
        var label = meta.label != null && String(meta.label) !== "" ? String(meta.label) : raw;
        return '<a href="' + esc(url) + '" target="_blank" rel="noopener">' + esc(label) + "</a>";
      }
      if (typeof formatSourceHtml === "function") return formatSourceHtml([raw]);
      if (/^https?:\/\//i.test(raw)) {
        return '<a href="' + esc(raw) + '" target="_blank" rel="noopener noreferrer">' + esc(raw) + "</a>";
      }
      return esc(raw);
    }).join("<br>");
  }

  function periodBadgesHtml(p, labels) {
    var L = labels || {};
    var climate = (L.climate && L.climate[p.climate]) || p.climate || "—";
    var ice = (L.ice && L.ice[p.ice]) || p.ice || "—";
    var sea = (L.sea && L.sea[p.sea_level]) || p.sea_level || "—";
    var badges = [
      '<span class="badge">' + esc(climate) + "</span>",
      '<span class="badge">冰 · ' + esc(ice) + "</span>",
      '<span class="badge">海 · ' + esc(sea) + "</span>"
    ];
    if (p.o2_badge === true && p.o2_pct != null) {
      badges.push('<span class="badge">O₂ ≈ ' + esc(p.o2_pct) + "%</span>");
    }
    if (p.co2_ppm != null) badges.push('<span class="badge">CO₂ ≈ ' + esc(p.co2_ppm) + " ppm</span>");
    return '<div class="badges">' + badges.join("") + "</div>";
  }

  /** Drop the opening block only when that exact text already sits inside detail_zh. */
  function dropDuplicateLead(blocks, detailZh, essayText) {
    var out = (blocks || []).slice();
    if (out.length < 2) return out;
    var detail = String(detailZh || "");
    var lead = String(out[0] || "").trim();
    var essay = String(essayText == null ? "" : essayText).trim();
    if (!lead || !detail) return out;
    if (essay && lead === essay) return out;
    if (detail.indexOf(lead) >= 0) out.shift();
    return out;
  }

  function periodProseHtml(p, ctx, catalog, resolve) {
    var eco = (p && p.ecology) || {};
    var detail = eco.detail_zh || "";
    var essay = String(resolve.stripEssayMeta(detail || eco.summary_zh || (p && p.blurb_zh) || "")).trim();
    var blocks = dropDuplicateLead(resolve.assemblePeriodBlocks(p, ctx), detail, essay);
    var idx = essay ? blocks.indexOf(essay) : -1;
    var head = idx >= 0 ? blocks.slice(0, idx + 1) : blocks;
    var tail = idx >= 0 ? blocks.slice(idx + 1) : [];
    var stories = "";
    if (resolve && resolve.groupPeriodStories && ctx && ctx.outlineChapters) {
      stories = periodStoriesHtml(resolve.groupPeriodStories(
        ctx.outlineChapters, p && p.id, ctx.tagNames || {}
      ));
    }
    return resolve.blocksToHtml(head, catalog) +
      layerCluesHtml(p && p.layer_zh) +
      stories +
      extinctionLineHtml(p) +
      resolve.blocksToHtml(tail, catalog);
  }

  function markPendingHtml(text) {
    return esc(text)
      .replace(/\[待确认\]/g, '<span class="badge warn">[待确认]</span>')
      .replace(/\[推测\]/g, '<span class="badge spec">[推测]</span>');
  }

  function decoratePending(escaped) {
    return String(escaped || "")
      .replace(/\[待确认\]/g, '<span class="badge warn">[待确认]</span>')
      .replace(/\[推测\]/g, '<span class="badge spec">[推测]</span>');
  }

  function nzhCount(s) {
    return (String(s || "").match(/[\u4e00-\u9fff]/g) || []).length;
  }

  function citeIdsFromMarker(marker) {
    var ids = [];
    String(marker || "").replace(/S?(\d+)/g, function (_, n) {
      ids.push("S" + n);
      return _;
    });
    return ids;
  }

  function citeButtonsHtml(marker) {
    return citeIdsFromMarker(marker).map(function (id) {
      return '<button type="button" class="cite-ref" data-source-id="' + esc(id) + '">' +
        esc(id) + "</button>";
    }).join("");
  }

  function splitStorySentences(text) {
    var raw = String(text || "");
    var out = [];
    var re = /[^。]*。(?:\s*\[S\d+(?:\s*[,，]\s*S?\d+)*\])*|[^。]+$/g;
    var m;
    while ((m = re.exec(raw))) {
      var s = String(m[0] || "").trim();
      if (s) out.push(s);
    }
    return out.length ? out : (raw.trim() ? [raw.trim()] : []);
  }

  function splitLongStory(text) {
    var raw = String(text || "").trim();
    if (!raw) return [];
    if (raw.indexOf("\n") >= 0) {
      return raw.split(/\n+/).map(function (p) { return p.trim(); }).filter(Boolean);
    }
    var cjk = nzhCount(raw);
    if (cjk <= 180) return [raw];
    var sentences = splitStorySentences(raw);
    if (sentences.length <= 1) return [raw];
    var target = cjk > 280 ? 3 : 2;
    if (sentences.length < target) target = sentences.length;
    var buckets = [];
    var i;
    for (i = 0; i < target; i++) buckets.push([]);
    var total = 0;
    sentences.forEach(function (s) { total += Math.max(1, nzhCount(s)); });
    var goal = total / target;
    var bi = 0;
    var acc = 0;
    sentences.forEach(function (s, idx) {
      buckets[bi].push(s);
      acc += Math.max(1, nzhCount(s));
      var remainSent = sentences.length - idx - 1;
      var remainBuck = target - bi - 1;
      if (bi < target - 1 && acc >= goal && remainSent >= remainBuck) {
        bi += 1;
        acc = 0;
      }
    });
    return buckets.map(function (rows) { return rows.join(""); }).filter(Boolean);
  }

  function formatInlineProse(text, showCitations) {
    var escaped = esc(text);
    if (!showCitations) {
      escaped = escaped.replace(CITE_RE, "");
      escaped = escaped.replace(/[ \t]{2,}/g, " ").replace(/ +\n/g, "\n");
      escaped = escaped.replace(/([。！？；，、])\s+/g, "$1").trim();
    } else {
      escaped = escaped.replace(CITE_RE, function (marker) {
        return citeButtonsHtml(marker);
      });
    }
    return decoratePending(escaped);
  }

  /**
   * Magazine prose: hide [S#] by default, keep [待确认], split long blocks.
   * showCitations turns markers into safe data-source-id chips.
   */
  function formatProse(text, opts) {
    opts = opts || {};
    var show = !!opts.showCitations;
    var paras = splitLongStory(text);
    if (!paras.length) return "";
    return paras.map(function (p) {
      return "<p>" + formatInlineProse(p, show) + "</p>";
    }).join("");
  }

  function linkOrText(url, label) {
    var raw = String(url || "");
    var shown = label != null && String(label) !== "" ? String(label) : raw;
    if (/^https?:\/\//i.test(raw)) {
      return '<a href="' + esc(raw) + '" target="_blank" rel="noopener noreferrer">' + esc(shown) + "</a>";
    }
    return esc(shown);
  }

  function flyBtn(ott, name, label, extraClass) {
    if (ott == null || ott === "") return "";
    return '<button type="button" class="dest' + (extraClass ? " " + extraClass : "") +
      '" data-fly-ott="' + esc(ott) + '" data-fly-pp="@=' + esc(ott) +
      '" data-fly-name="' + esc(name || "") + '">' + esc(label) + "</button>";
  }

  function intakeBadgeHtml(kind, resolve) {
    var lab = resolve && resolve.intakeLabelZh ? resolve.intakeLabelZh(kind) : kind;
    var cls = kind === "understudied_experiment" ? "badge warn" : "badge";
    return '<span class="' + cls + '">' + esc(lab) + "</span>";
  }

  function metricHtml(label, rec) {
    if (rec == null || rec === "") return "";
    if (typeof rec === "string" || typeof rec === "number") {
      return '<div class="cell"><h4>' + esc(label) + "</h4><p>" + markPendingHtml(rec) + "</p></div>";
    }
    var bits = [];
    if (rec.value != null && rec.value !== "") {
      bits.push(esc(rec.value) + (rec.unit ? " " + esc(rec.unit) : ""));
    }
    if (rec.status) bits.push(esc(rec.status));
    if (rec.note) bits.push(markPendingHtml(rec.note));
    if (!bits.length) return "";
    return '<div class="cell"><h4>' + esc(label) + "</h4><p>" + bits.join(" · ") + "</p></div>";
  }

  function genomeText(sp) {
    var gp = (sp && sp.genome_profile) || {};
    if (gp.has_reference_genome) {
      return "参考基因组 " + (gp.assembly_accession || gp.assembly_level || "已收录");
    }
    return "尚无参考基因组";
  }

  function controlCardHtml(ctrl, role, resolve) {
    if (!ctrl) return "";
    var name = ctrl.common_zh || ctrl.sci_name || ("OTT " + ctrl.oz_ott);
    var why = role === "close"
      ? (ctrl.why_close_zh || ctrl.difference_zh || ctrl.relationship_zh || "")
      : (ctrl.shared_trait_zh || ctrl.independence_zh || "");
    var genome = ctrl.has_full_dossier
      ? "对照已有完整档案"
      : "未单独收录基因组信息";
    var focalHit = resolve && resolve.speciesByOtt ? resolve.speciesByOtt(ctrl.oz_ott) : null;
    if (focalHit && focalHit.genome_profile) {
      genome = focalHit.genome_profile.has_reference_genome
        ? ("参考基因组 " + (focalHit.genome_profile.assembly_accession || "已收录"))
        : "尚无参考基因组";
    }
    return '<article class="control-card">' +
      "<b>" + esc(name) + "</b>" +
      (ctrl.sci_name ? " · <i>" + esc(ctrl.sci_name) + "</i>" : "") +
      '<p class="src">OTT ' + esc(ctrl.oz_ott || "—") + " · " + esc(genome) + "</p>" +
      (why ? "<p>" + markPendingHtml(why) + "</p>" : "") +
      flyBtn(ctrl.oz_ott, ctrl.sci_name, "飞去生命树") +
      "</article>";
  }

  function compareCardHtml(title, rec, extra) {
    rec = rec || {};
    extra = extra || {};
    var name = rec.common_zh || rec.sci_name || extra.name || "—";
    var sci = rec.sci_name || extra.sci || "";
    var ott = rec.oz_ott != null ? rec.oz_ott : extra.ott;
    var rel = extra.relationship || rec.relationship_zh || rec.why_close_zh || rec.shared_trait_zh || "";
    var genome = extra.genome || "";
    return '<article class="compare-card' + (extra.focal ? " focal" : "") + '">' +
      "<h5>" + esc(title) + "</h5>" +
      "<p><b>" + esc(name) + "</b>" + (sci ? " · <i>" + esc(sci) + "</i>" : "") + "</p>" +
      '<p class="src">OTT ' + esc(ott != null && ott !== "" ? ott : "—") +
      (genome ? " · " + esc(genome) : "") + "</p>" +
      (rel ? "<p>" + markPendingHtml(rel) + "</p>" : "") +
      flyBtn(ott, sci, extra.focal ? "定位生命树" : "飞去生命树") +
      "</article>";
  }

  function mechanismHtml(row) {
    if (!row) return "";
    var genes = (row.genes_or_pathways || []).filter(Boolean);
    return '<article class="mech-card">' +
      "<p>" + markPendingHtml(row.claim_zh || "") + "</p>" +
      (row.verbatim_quote
        ? '<blockquote class="verbatim">' + esc(row.verbatim_quote) + "</blockquote>"
        : "") +
      '<p class="src">' +
      (row.doi_or_url ? linkOrText(row.doi_or_url, row.doi_or_url) : "") +
      (row.evidence_level ? " · " + esc(row.evidence_level) : "") +
      (genes.length ? " · " + esc(genes.join(", ")) : "") +
      "</p></article>";
  }

  function puzzleHtml(row, index) {
    if (!row) return "";
    var jumps = [];
    if (row.negative_ott != null) jumps.push(flyBtn(row.negative_ott, "", "阴性对照 @" + row.negative_ott));
    if (row.convergent_ott != null) jumps.push(flyBtn(row.convergent_ott, "", "趋同对照 @" + row.convergent_ott));
    var n = index != null ? (index + 1) + ". " : "";
    return '<article class="puzzle-card">' +
      '<span class="badge spec">[推测]</span>' +
      "<p>" + n + markPendingHtml(row.question_zh || "") + "</p>" +
      (row.recommended_strategy_zh ? "<p>" + markPendingHtml(row.recommended_strategy_zh) + "</p>" : "") +
      (row.bottleneck_zh ? '<p class="src">' + markPendingHtml(row.bottleneck_zh) + "</p>" : "") +
      (jumps.length ? '<div class="dests">' + jumps.join("") + "</div>" : "") +
      "</article>";
  }

  function sourceItemHtml(src) {
    if (!src) return "";
    var cite = src.citation || src.source_id || "";
    var link = src.doi_or_url ? linkOrText(src.doi_or_url, src.doi_or_url) : "";
    var sid = src.source_id || "";
    return '<li id="source-' + esc(sid) + '" data-source-id="' + esc(sid) + '"><b>' +
      esc(sid) + "</b> " + markPendingHtml(cite) +
      (link ? '<div class="src">' + link + "</div>" : "") + "</li>";
  }

  function speciesSwitcherHtml(list, activeId, resolve) {
    return '<div class="species-switch" role="tablist" aria-label="已入库物种">' +
      (list || []).map(function (sp) {
        var on = sp.species_id === activeId ? " on" : "";
        return '<button type="button" class="switch-chip' + on + '" data-open-species="' +
          esc(sp.species_id) + '">' + esc(sp.common_zh || sp.sci_name) +
          intakeBadgeHtml(sp.intake_type, resolve) + "</button>";
      }).join("") + "</div>";
  }

  function flightBarHtml(sp, activeOtt) {
    if (!sp) return "";
    var focalOtt = sp.oz_ott;
    var html = '<div class="flight-bar" aria-label="焦点种与对照种快捷飞树">' +
      '<span class="flight-kicker">焦点种 ↔ 对照种</span>' +
      '<button type="button" class="flight-pill' + (String(activeOtt) === String(focalOtt) ? " on" : "") +
      '" data-fly-ott="' + esc(focalOtt) + '" data-fly-pp="@=' + esc(focalOtt) +
      '" data-fly-name="' + esc(sp.sci_name || "") + '">焦点: ' +
      esc(sp.common_zh || sp.sci_name) + "</button>";
    (sp.close_negative_controls || []).forEach(function (c) {
      if (!c || c.oz_ott == null) return;
      html += '<span class="flight-sep">↔</span>' +
        '<button type="button" class="flight-pill' + (String(activeOtt) === String(c.oz_ott) ? " on" : "") +
        '" data-fly-ott="' + esc(c.oz_ott) + '" data-fly-pp="@=' + esc(c.oz_ott) +
        '" data-fly-name="' + esc(c.sci_name || "") + '">近缘 · ' +
        esc(c.common_zh || c.sci_name || ("OTT " + c.oz_ott)) + "</button>";
    });
    (sp.distant_convergent_peers || []).forEach(function (c) {
      if (!c || c.oz_ott == null) return;
      html += '<span class="flight-sep">↔</span>' +
        '<button type="button" class="flight-pill' + (String(activeOtt) === String(c.oz_ott) ? " on" : "") +
        '" data-fly-ott="' + esc(c.oz_ott) + '" data-fly-pp="@=' + esc(c.oz_ott) +
        '" data-fly-name="' + esc(c.sci_name || "") + '">远缘 · ' +
        esc(c.common_zh || c.sci_name || ("OTT " + c.oz_ott)) + "</button>";
    });
    return html + "</div>";
  }

  var SAFE_SPECIES_SLUG = /^[A-Za-z0-9][A-Za-z0-9._-]*$/;
  var GITHUB_BLOB = "https://github.com/Xuzhen-Li/natures-experiments/blob/main/";
  var SAFE_SOURCE_FILE = /^species\/[A-Za-z0-9_./-]+\.md$/;

  function isSafeSpeciesSlug(raw) {
    var s = String(raw == null ? "" : raw);
    if (!s || s.length > 80) return false;
    if (/[<>"'`\\/\s]/.test(s)) return false;
    if (/javascript:/i.test(s) || /script/i.test(s)) return false;
    return SAFE_SPECIES_SLUG.test(s);
  }

  function parseSpeciesQuery(hash, search) {
    var fromHash = null;
    var h = String(hash || "");
    var m = h.match(/(?:^#|[&#?])species=([^&#]*)/);
    if (m) {
      try { fromHash = decodeURIComponent(m[1]); } catch (eHash) { fromHash = m[1]; }
    }
    var fromSearch = null;
    try {
      fromSearch = new URLSearchParams(search || "").get("species");
    } catch (eSearch) { fromSearch = null; }
    var raw = fromHash || fromSearch;
    if (raw == null || raw === "") return null;
    if (!isSafeSpeciesSlug(raw)) return null;
    return raw;
  }

  function periodOverrideId(hash, search) {
    var period = null;
    try {
      period = new URLSearchParams(search || "").get("period");
    } catch (ePeriod) { period = null; }
    var h = String(hash || "").replace(/^#/, "");
    if (!period && h.indexOf("period=") === 0) {
      try { period = decodeURIComponent(h.slice(7).split("&")[0]); } catch (eHashPeriod) {
        period = h.slice(7).split("&")[0];
      }
    }
    if (!period) {
      var hm = String(hash || "").match(/(?:^#|[&#])period=([^&#]*)/);
      if (hm) {
        try { period = decodeURIComponent(hm[1]); } catch (eAmp) { period = hm[1]; }
      }
    }
    return period || null;
  }

  function lookupSpeciesSlug(slug, atlas) {
    if (!isSafeSpeciesSlug(slug) || !atlas) return null;
    var bySlug = atlas.by_slug || {};
    var species = atlas.species || [];
    var byId = {};
    species.forEach(function (sp) {
      if (sp && sp.species_id) byId[sp.species_id] = sp;
    });
    function hit(id) {
      if (!id) return null;
      var mapped = bySlug[id] || id;
      return byId[mapped] || byId[id] || null;
    }
    var found = hit(slug);
    if (found) return found;
    var lower = String(slug).toLowerCase();
    var keys = Object.keys(bySlug);
    var i;
    for (i = 0; i < keys.length; i++) {
      if (String(keys[i]).toLowerCase() === lower) return hit(keys[i]);
    }
    for (i = 0; i < species.length; i++) {
      if (String(species[i].species_id || "").toLowerCase() === lower) return species[i];
    }
    var norm = lower.replace(/_/g, "-");
    found = hit(norm);
    if (found) return found;
    for (i = 0; i < keys.length; i++) {
      if (String(keys[i]).toLowerCase().replace(/_/g, "-") === norm) return hit(keys[i]);
    }
    if (/^\d+$/.test(String(slug))) {
      var sid = (atlas.by_ott || {})[String(slug)];
      if (sid) return hit(sid);
    }
    return null;
  }

  function githubDocHref(sourceFile) {
    var src = String(sourceFile || "").replace(/\\/g, "/");
    if (!src || src.indexOf("..") >= 0) return "";
    if (!SAFE_SOURCE_FILE.test(src)) return "";
    return GITHUB_BLOB + src;
  }

  function githubDocLinkHtml(sp) {
    var href = githubDocHref(sp && sp.source_file);
    if (!href) return "";
    return '<p class="src github-doc"><a href="' + esc(href) +
      '" target="_blank" rel="noopener noreferrer">在 GitHub 查看图文版 ↗</a></p>';
  }

  function speciesDossierHtml(sp, ctx) {
    ctx = ctx || {};
    var resolve = ctx.resolve || {};
    if (!sp) return "<p>尚未选中已入库物种。点上方物种，或点生命树上的节点。</p>";
    var showCitations = !!ctx.showCitations;
    var deepTab = ctx.deepTab || "ledger";
    var periods = ctx.periods || [];
    var periodBtns = (sp.earth_periods || []).map(function (pid) {
      var hit = null;
      periods.forEach(function (p) { if (p.id === pid) hit = p; });
      var lab = hit ? (hit.name_zh || pid) : pid;
      return '<button type="button" class="dest" data-period="' + esc(pid) + '">' + esc(lab) + "</button>";
    }).join("");
    var tags = (sp.problem_tags || []).map(function (id) {
      var prob = resolve.problemById ? resolve.problemById(id) : null;
      var lab = prob ? (prob.label_zh || id) : id;
      return '<button type="button" class="chip problem-chip" data-problem="' + esc(id) + '">' +
        esc(lab) + "</button>";
    }).join("");
    var lineage = [sp.kingdom_or_clade, sp.oz_rank, sp.display_species || sp.sci_name]
      .filter(Boolean).join(" · ");
    var lh = sp.life_history || {};
    var gp = sp.genome_profile || {};
    var et = sp.experimental_tractability || {};
    var ap = sp.anatomy_physiology || {};
    var traits = (sp.extreme_traits || []).map(function (t) {
      return '<div class="cell"><h4>' + esc(t.name_zh || t.trait_id) + "</h4><p>" +
        markPendingHtml(t.description_zh || "") +
        (t.value != null && t.value !== "" ? '<span class="src"> ' + esc(t.value) +
          (t.unit ? " " + esc(t.unit) : "") + "</span>" : "") +
        "</p></div>";
    }).join("");
    var closeHtml = (sp.close_negative_controls || []).map(function (c) {
      return controlCardHtml(c, "close", resolve);
    }).join("");
    var farHtml = (sp.distant_convergent_peers || []).map(function (c) {
      return controlCardHtml(c, "distant", resolve);
    }).join("");
    var compareHtml = '<div class="compare-grid">' +
      compareCardHtml("焦点种", sp, {
        focal: true,
        relationship: "当前档案焦点种",
        genome: genomeText(sp)
      });
    (sp.close_negative_controls || []).forEach(function (c) {
      compareHtml += compareCardHtml("近缘阴性对照", c, {
        relationship: c.relationship_zh || c.why_close_zh || "",
        genome: c.has_full_dossier ? "对照已有完整档案" : "未单独收录基因组信息"
      });
    });
    (sp.distant_convergent_peers || []).forEach(function (c) {
      compareHtml += compareCardHtml("远缘趋同对照", c, {
        relationship: c.shared_trait_zh || c.independence_zh || "",
        genome: c.has_full_dossier ? "对照已有完整档案" : "未单独收录基因组信息"
      });
    });
    compareHtml += "</div>";
    var mechs = sp.solved_mechanisms || [];
    var mechHtml = mechs.length
      ? mechs.map(mechanismHtml).join("")
      : '<div class="callout empty-mech"><p>目前尚无已阐明的分子遗传机制，属于待解天然实验</p>' +
        '<button type="button" class="dest" data-deep-tab="puzzles">打开开放设想 [推测]</button></div>';
    var puzzles = (sp.open_genetic_puzzles || []).map(function (row, i) {
      return puzzleHtml(row, i);
    }).join("");
    var sources = (sp.sources || []).map(sourceItemHtml).join("");
    var pending = (sp.pending_notes || []).map(function (n) {
      return "<li>" + markPendingHtml(n) + "</li>";
    }).join("");
    function pane(id, body) {
      return '<div class="deep-pane' + (deepTab === id ? "" : " hidden") +
        '" data-deep-pane="' + id + '">' + body + "</div>";
    }
    function tabBtn(id, label) {
      return '<button type="button" class="' + (deepTab === id ? "on" : "") +
        '" data-deep-tab="' + id + '">' + label + "</button>";
    }
    var ledgerHtml =
      (traits ? '<div class="grid4">' + traits + "</div>" : "") +
      '<div class="grid4">' +
      metricHtml("寿命", lh.lifespan) +
      metricHtml("世代时间", lh.generation_time) +
      metricHtml("繁殖", lh.reproduction) +
      metricHtml("迁徙或休眠", lh.migration_or_dormancy) +
      metricHtml("食性", lh.diet_or_nutrition) +
      metricHtml("解剖", ap.anatomy_zh) +
      metricHtml("生理", ap.physiology_zh) +
      metricHtml("代价", ap.cost_zh) +
      metricHtml("参考基因组", gp.has_reference_genome ? "有" : "无") +
      metricHtml("组装", gp.assembly_accession || gp.assembly_level || "[待确认]") +
      metricHtml("组装层级", gp.assembly_level) +
      metricHtml("基因组大小", gp.genome_size) +
      metricHtml("染色体", gp.chromosome_number != null ? gp.chromosome_number : "[待确认]") +
      metricHtml("倍性", gp.ploidy || "[待确认]") +
      metricHtml("测序说明", gp.sequencing_note) +
      metricHtml("实验场景", et.lab_or_field) +
      metricHtml("采样难度", et.sampling_difficulty) +
      metricHtml("遗传工具", et.genetic_tools) +
      metricHtml("伦理与许可", et.ethics_or_permit) +
      metricHtml("世代时间说明", et.generation_time_note) +
      metricHtml("就绪评分", et.overall_score) +
      "</div>" +
      (gp.ncbi_datasets_url ? '<p class="src">' + linkOrText(gp.ncbi_datasets_url, "NCBI Datasets") + "</p>" : "") +
      (pending ? '<ul class="pending-list">' + pending + "</ul>" : "");
    return '<article class="dossier" data-species-id="' + esc(sp.species_id) + '">' +
      flightBarHtml(sp, ctx.activeOtt != null ? ctx.activeOtt : sp.oz_ott) +
      "<h3>" + esc(sp.common_zh || "") + " <i>" + esc(sp.sci_name || "") + "</i></h3>" +
      '<p class="src">OTT ' + esc(sp.oz_ott || "—") +
      (lineage ? " · " + esc(lineage) : "") + "</p>" +
      githubDocLinkHtml(sp) +
      '<div class="badges">' + intakeBadgeHtml(sp.intake_type, resolve) +
      (sp.iucn_status ? '<span class="badge">IUCN ' + esc(sp.iucn_status) + "</span>" : "") +
      "</div>" +
      (tags ? '<div class="chips">' + tags + "</div>" : "") +
      '<div class="dests">' + flyBtn(sp.oz_ott, sp.sci_name, "在生命树中定位") + "</div>" +
      '<section class="layer-doc">' +
      '<div class="doc-head"><h4>自然志导读</h4>' +
      '<button type="button" class="cite-toggle' + (showCitations ? " on" : "") +
      '" data-cite-toggle="1" aria-pressed="' + (showCitations ? "true" : "false") +
      '">显示出处 [S]</button></div>' +
      (sp.hook_title ? '<p class="hook-title">' + markPendingHtml(sp.hook_title) + "</p>" : "") +
      formatProse(sp.documentary_story || "", { showCitations: showCitations }) +
      '<div class="earth-card"><h4>地球史坐标</h4>' +
      formatProse(sp.earth_context || "", { showCitations: showCitations }) +
      (periodBtns ? '<div class="dests">' + periodBtns + "</div>" : "") + "</div>" +
      "</section>" +
      '<section class="layer-deep">' +
      '<div class="deep-tabs" role="tablist" aria-label="专业层">' +
      tabBtn("ledger", "基础与基因组") +
      tabBtn("compare", "对照对比") +
      tabBtn("mech", "已解机制") +
      tabBtn("puzzles", "开放设想 [推测]") +
      tabBtn("sources", "一手来源") +
      "</div>" +
      pane("ledger", "<h4>物种基础档案与基因组概况</h4>" + ledgerHtml) +
      pane("compare", "<h4>生命树对照组（选材核心）</h4>" + compareHtml +
        "<h5>近缘阴性对照</h5>" + (closeHtml || "<p>暂未收录近缘阴性对照。</p>") +
        "<h5>远缘趋同对照</h5>" + (farHtml || "<p>暂未收录远缘趋同对照。</p>") +
        (sp.convergent_search_note ? "<p>" + markPendingHtml(sp.convergent_search_note) + "</p>" : "")) +
      pane("mech", "<h4>已解分子与比较基因组机制</h4>" + mechHtml) +
      pane("puzzles", "<h4>未来可解遗传学问题</h4>" + (puzzles || "<p>暂未收录开放设想。</p>")) +
      pane("sources", "<h4>一手来源清单</h4>" +
        (sources ? '<ol class="source-list">' + sources + "</ol>" : "<p>暂未收录来源。</p>")) +
      "</section></article>";
  }

  function controlHitsHtml(hits, payload) {
    var list = hits || [];
    if (!list.length) return "";
    var cards = list.map(function (hit) {
      var role = hit.role === "close" ? "近缘阴性对照" : "远缘趋同对照";
      var c = hit.control || {};
      var cname = c.common_zh || c.sci_name || (payload && payload.sci) || "";
      return '<div class="callout control-hit">' +
        "<p>这是【" + esc(hit.focal_zh || hit.focal_sci) + "】的" + role +
        (cname ? "（" + esc(cname) + "）" : "") + "。</p>" +
        (c.why_close_zh || c.shared_trait_zh
          ? "<p>" + markPendingHtml(c.why_close_zh || c.shared_trait_zh) + "</p>"
          : "") +
        '<button type="button" class="dest" data-open-species="' + esc(hit.focal_id) +
        '">打开' + esc(hit.focal_zh || "焦点物种") + "档案</button>" +
        flyBtn(hit.focal_ott, hit.focal_sci, "飞去焦点种") +
        "</div>";
    }).join("");
    return cards;
  }

  function signpostHtml(payload, intro, resolve, catalog) {
    var sci = payload && payload.sci;
    var ma = payload && payload.ma > 0
      ? ((payload.ma >= 10 ? Math.round(payload.ma) : payload.ma.toFixed(1)) + " Ma")
      : "—";
    var zh = intro ? intro.zh : ((sci || "未命名支系") +
      " 是生命之树上的" + (payload && payload.isLeaf ? "叶节点" : "支系") + "。尚无深度档案。");
    var en = intro ? intro.en : "";
    var linkify = resolve && resolve.linkifyNav ? resolve.linkifyNav : function (t) { return esc(t); };
    return "<h3><i>" + esc(sci || "(未命名)") + "</i></h3>" +
      "<p>" + linkify(zh, catalog) + "</p>" +
      (en ? '<p class="en">' + linkify(en, catalog) + "</p>" : "") +
      '<p class="src">OTT ' + esc((payload && payload.ott) || "—") + " · " + esc(ma) +
      (payload && payload.isLeaf ? " · 叶节点" : " · 支系") + "</p>";
  }

  function researcherLinkHtml(sci, resolve) {
    var R = resolve || {};
    var ncbi = R.ncbiGenomeUrl ? R.ncbiGenomeUrl(sci) : "";
    var wiki = R.wikipediaUrl ? R.wikipediaUrl(sci) : "";
    var html = "";
    if (ncbi && /^https?:\/\//i.test(ncbi)) {
      html += '<a class="dest" href="' + esc(ncbi) +
        '" target="_blank" rel="noopener noreferrer">查 NCBI 基因组</a>';
    }
    if (wiki && /^https?:\/\//i.test(wiki)) {
      html += '<a class="dest" href="' + esc(wiki) +
        '" target="_blank" rel="noopener noreferrer">Wikipedia</a>';
    }
    return html;
  }

  function nodeToastHtml(payload, ctx) {
    ctx = ctx || {};
    payload = payload || {};
    var resolve = ctx.resolve || {};
    var intro = ctx.intro || null;
    var sci = payload.sci || "";
    var zh = "";
    if (intro && intro.label_zh) zh = intro.label_zh;
    else if (resolve.introLabel) zh = resolve.introLabel(intro, "");
    if (!zh && resolve.speciesByOtt) {
      var focal = resolve.speciesByOtt(payload.ott);
      if (focal) zh = focal.common_zh || "";
    }
    if (!zh && resolve.controlsForOtt) {
      var hits0 = resolve.controlsForOtt(payload.ott) || [];
      if (hits0[0] && hits0[0].control) {
        zh = hits0[0].control.common_zh || "";
      }
    }
    if (!zh && ctx.spineLabel) zh = ctx.spineLabel;
    var ma = payload.ma > 0
      ? ((payload.ma >= 10 ? Math.round(payload.ma) : Number(payload.ma).toFixed(1)) + " Ma")
      : "";
    var iucn = payload.iucn || payload.iucn_status || "";
    if (!iucn && resolve.speciesByOtt) {
      var spHit = resolve.speciesByOtt(payload.ott);
      if (spHit && spHit.iucn_status) iucn = spHit.iucn_status;
    }
    var hits = resolve.controlsForOtt ? resolve.controlsForOtt(payload.ott) : [];
    var rel = "";
    var openBtn = "";
    if (hits && hits.length) {
      var hit = hits[0];
      var role = hit.role === "close" ? "近缘阴性对照" : "远缘趋同对照";
      rel = '<div class="rel-pill">' + esc(hit.focal_zh || hit.focal_sci) + "的" + role + "</div>";
      openBtn = '<button type="button" class="dest" data-open-species="' + esc(hit.focal_id) +
        '">打开所属档案</button>';
    }
    var introLine = "";
    if (intro && intro.zh) {
      var ready = resolve.introReady ? resolve.introReady(intro) : String(intro.zh).length > 20;
      if (ready || intro.label_zh) {
        var snippet = String(intro.zh).replace(/\s+/g, " ").trim();
        if (snippet.length > 72) snippet = snippet.slice(0, 72) + "…";
        introLine = '<p class="toast-intro">' + esc(snippet) + "</p>";
      }
    }
    return '<button type="button" class="toast-close" data-toast-close="1" title="关闭">×</button>' +
      "<h3>" + (zh ? esc(zh) + " " : "") + "<i>" + esc(sci || "(未命名)") + "</i></h3>" +
      '<p class="src">OTT ' + esc(payload.ott != null ? payload.ott : "—") +
      (ma ? " · " + esc(ma) : "") +
      (payload.isLeaf ? " · 叶节点" : " · 支系") + "</p>" +
      (iucn ? '<div class="badges"><span class="badge">IUCN ' + esc(iucn) + "</span></div>" : "") +
      rel + introLine +
      '<div class="dests">' + openBtn + researcherLinkHtml(sci, resolve) + "</div>";
  }

  function periodSpeciesHtml(periodId, resolve, periods) {
    var list = resolve && resolve.speciesForPeriod ? resolve.speciesForPeriod(periodId) : [];
    if (list.length) {
      return '<section class="period-species"><h4>本纪已入库物种</h4>' +
        list.map(function (sp) {
          return '<div class="species-item"><b>' + esc(sp.common_zh) + "</b> · <i>" +
            esc(sp.sci_name) + "</i> " + intakeBadgeHtml(sp.intake_type, resolve) +
            '<div class="dests">' +
            flyBtn(sp.oz_ott, sp.sci_name, "飞到树上") +
            '<button type="button" class="dest" data-open-species="' + esc(sp.species_id) +
            '">读档案</button></div></div>';
        }).join("") + "</section>";
    }
    var all = resolve && resolve.atlasSpeciesList ? resolve.atlasSpeciesList() : [];
    var jumps = all.map(function (sp) {
      var pid = (sp.earth_periods || [])[0];
      var hit = null;
      (periods || []).forEach(function (p) { if (p.id === pid) hit = p; });
      return '<button type="button" class="dest" data-period="' + esc(pid || "") +
        '" data-open-species="' + esc(sp.species_id) + '">' +
        esc(sp.common_zh) + " · " + esc(hit ? hit.name_zh : pid) + "</button>";
    }).join("");
    return '<section class="period-species empty"><h4>本纪暂未收录物种档案</h4>' +
      "<p>可以先查看目前已收录的 " + all.length + " 个物种所对应的地质时代。</p>" +
      '<div class="dests">' + jumps + "</div></section>";
  }

  function problemTabHtml(resolve, filter) {
    filter = filter || {};
    var intake = filter.intake || "all";
    var tag = filter.tag || "";
    var counts = { all: 0, classic_solved: 0, emerging_model: 0, understudied_experiment: 0 };
    var species = resolve && resolve.atlasSpeciesList ? resolve.atlasSpeciesList() : [];
    counts.all = species.length;
    species.forEach(function (sp) {
      if (counts[sp.intake_type] != null) counts[sp.intake_type] += 1;
    });
    var pills = [
      ["all", "全部 (" + counts.all + ")"],
      ["classic_solved", "已解经典"],
      ["emerging_model", "新兴模型"],
      ["understudied_experiment", "待解天然实验"]
    ].map(function (row) {
      return '<button type="button" class="pill' + (intake === row[0] ? " on" : "") +
        '" data-intake-filter="' + esc(row[0]) + '">' + esc(row[1]) + "</button>";
    }).join("");
    var problems = resolve && resolve.problemList ? resolve.problemList() : [];
    var active = [];
    var empty = [];
    problems.forEach(function (p) {
      if ((p.count || 0) > 0) active.push(p);
      else empty.push(p);
    });
    function tagBtn(p, muted) {
      var on = tag === p.id ? " on" : "";
      return '<button type="button" class="problem-tag' + (muted ? " muted" : "") + on +
        '" data-problem-filter="' + esc(p.id) + '"><b>' + esc(p.label_zh) + "</b>" +
        ' <span class="en">' + esc(p.id) + "</span>" +
        ' <span class="count">' + esc(p.count || 0) + "</span>" +
        "<small>" + esc(p.description_zh || "") + "</small></button>";
    }
    var matched = resolve && resolve.speciesMatchingFilter
      ? resolve.speciesMatchingFilter(intake, tag || null)
      : [];
    var cards = matched.map(function (sp) {
      var trait = ((sp.extreme_traits || [])[0] && (sp.extreme_traits[0].name_zh || sp.extreme_traits[0].description_zh)) ||
        sp.hook_title || "";
      var close = (sp.close_negative_controls || [])[0];
      var far = (sp.distant_convergent_peers || [])[0];
      return '<article class="species-item problem-card">' +
        "<b>" + esc(sp.common_zh) + "</b> · <i>" + esc(sp.sci_name) + "</i> " +
        intakeBadgeHtml(sp.intake_type, resolve) +
        (trait ? "<p>" + markPendingHtml(trait) + "</p>" : "") +
        '<p class="src">对照 ' +
        esc(close ? ((close.common_zh || close.sci_name) + " @" + close.oz_ott) : "—") +
        " / " +
        esc(far ? ((far.common_zh || far.sci_name) + " @" + far.oz_ott) : "—") +
        "</p>" +
        '<button type="button" class="dest" data-open-species="' + esc(sp.species_id) +
        '">打开档案并飞到树上</button></article>';
    }).join("");
    return '<div class="problem-engine">' +
      '<div class="pills">' + pills + "</div>" +
      '<div class="problem-tags">' + active.map(function (p) { return tagBtn(p, false); }).join("") + "</div>" +
      (empty.length
        ? '<details class="empty-problems"><summary>待填补空位 · ' + empty.length +
          "</summary><div class=\"problem-tags\">" +
          empty.map(function (p) { return tagBtn(p, true); }).join("") + "</div></details>"
        : "") +
      '<div class="problem-cards">' + (cards || "<p>当前筛选下没有已入库物种。</p>") + "</div></div>";
  }

  /**
   * Dual-mode chrome: local API or hybrid Pages → calm badge.
   * Error banner only when neither local API nor hybrid/local tree mode is active.
   */
  function apiChromeState(localOk, treeMode) {
    if (treeMode === "hybrid") {
      return { error: false, badge: "线上探索模式", mode: "hybrid" };
    }
    if (localOk || treeMode === "local") {
      return { error: false, badge: "本机离线模式", mode: "local" };
    }
    return { error: true, badge: "", mode: "none" };
  }

  /** No period override → last stop (Present / 第四纪). Explicit period id still wins. */
  function defaultStartIndex(periods, periodId) {
    var list = periods || [];
    if (!list.length) return 0;
    if (periodId) {
      for (var i = 0; i < list.length; i++) {
        if (list[i] && list[i].id === periodId) return i;
      }
    }
    return list.length - 1;
  }

  /** Living curated tips are drawn at Present (cursor Ma 0). */
  function needsPresentJump(index, periodCount) {
    if (!(periodCount > 0)) return false;
    return index !== periodCount - 1;
  }

  /** Nested postMessage payload, or a flat tap object. */
  function treeTapPayloadFromMessage(data) {
    if (!data || typeof data !== "object") return null;
    var nested = data.payload;
    if (nested && typeof nested === "object" && (nested.sci != null || nested.ott != null || nested.ma != null || nested.isLeaf != null)) {
      return nested;
    }
    if (data.sci != null || data.ott != null || data.ma != null || data.isLeaf != null) return data;
    return nested || data;
  }

  var shellApi = {
    esc: esc,
    layerCluesHtml: layerCluesHtml,
    periodStoriesHtml: periodStoriesHtml,
    chaptersFromOutline: chaptersFromOutline,
    shouldRenderPeriodSheet: shouldRenderPeriodSheet,
    extinctionLineHtml: extinctionLineHtml,
    extinctionSourceFullHtml: extinctionSourceFullHtml,
    openExtinctionToast: openExtinctionToast,
    nextExtinctionToast: nextExtinctionToast,
    formatLinkedSources: formatLinkedSources,
    periodBadgesHtml: periodBadgesHtml,
    dropDuplicateLead: dropDuplicateLead,
    periodProseHtml: periodProseHtml,
    markPendingHtml: markPendingHtml,
    formatProse: formatProse,
    speciesSwitcherHtml: speciesSwitcherHtml,
    flightBarHtml: flightBarHtml,
    speciesDossierHtml: speciesDossierHtml,
    controlHitsHtml: controlHitsHtml,
    signpostHtml: signpostHtml,
    nodeToastHtml: nodeToastHtml,
    periodSpeciesHtml: periodSpeciesHtml,
    problemTabHtml: problemTabHtml,
    apiChromeState: apiChromeState,
    defaultStartIndex: defaultStartIndex,
    needsPresentJump: needsPresentJump,
    treeTapPayloadFromMessage: treeTapPayloadFromMessage,
    isSafeSpeciesSlug: isSafeSpeciesSlug,
    parseSpeciesQuery: parseSpeciesQuery,
    periodOverrideId: periodOverrideId,
    lookupSpeciesSlug: lookupSpeciesSlug,
    githubDocHref: githubDocHref,
    githubDocLinkHtml: githubDocLinkHtml
  };
  if (typeof module !== "undefined" && module.exports) module.exports = shellApi;
  if (root) root.EvoExploreShell = shellApi;
  if (typeof document === "undefined") return;

  var T = root.EvoExploreTime;
  var R = root.EvoExploreResolve;
  if (!T || !R) {
    console.error("explore-time / explore-resolve missing");
    return;
  }

  var treeFrame = document.getElementById("paneTree");
  var earthFrame = document.getElementById("paneEarth");
  var scrub = document.getElementById("scrub");
  var label = document.getElementById("label");
  var hook = document.getElementById("hook");
  var hookTimer = null;
  var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  var renderedPeriodId = null;
  var intros = { by_name: {} };
  var navCatalog = [];
  var lastTap = null;
  var lastSpeciesId = null;
  var lastFlyOtt = null;
  var sheetTab = "species";
  var deepTab = "ledger";
  var showCitations = false;
  var extToast = { periodId: null, open: false };
  var entry = R.resolveExploreEntry(location.hash, location.search);
  var viewMode = "spiral";
  var timePoints = [];
  var problemFilter = { intake: "all", tag: "" };
  var localApiOk = false;
  var treeMode = null;
  var apiWaitTimer = null;
  var apiWaitDone = false;
  var atlasData = { species: [], by_ott: {}, by_slug: {}, by_period: {} };
  var pendingSpeciesFly = null;
  var atlasReady = false;

  function frameApi(frame, name) {
    try { return frame && frame.contentWindow && frame.contentWindow[name]; }
    catch (e) { return null; }
  }

  var clock = T.createClock({
    getTree: function () { return frameApi(treeFrame, "EvoTree"); },
    getEarth: function () { return frameApi(earthFrame, "EvoEarth") || frameApi(earthFrame, "EarthGlobe"); },
    onApply: onPeriodApply,
    onExtinction: showExtinction,
    onPlayChange: function () { syncPlayBtn(); }
  });

  function applyApiChrome() {
    var state = apiChromeState(localApiOk, treeMode);
    if (!apiWaitDone && !localApiOk && !treeMode) {
      state = { error: false, badge: "", mode: "pending" };
    }
    var banner = document.getElementById("apiBanner");
    var badge = document.getElementById("modeBadge");
    if (banner) banner.classList.toggle("show", !!state.error);
    if (badge) {
      badge.textContent = state.badge || "";
      badge.hidden = !state.badge;
      badge.setAttribute("data-mode", state.mode);
    }
  }

  function checkApi() {
    fetch("../../../API/node_details.json?leaf_ids=1").then(function (r) {
      localApiOk = !!r.ok;
      applyApiChrome();
    }).catch(function () {
      localApiOk = false;
      applyApiChrome();
    });
    clearTimeout(apiWaitTimer);
    apiWaitTimer = setTimeout(function () {
      apiWaitDone = true;
      var api = frameApi(treeFrame, "EvoTree");
      if (api && api.apiMode) treeMode = api.apiMode;
      applyApiChrome();
    }, 2500);
  }

  function climateSummary(p) {
    if (!p) return "";
    var L = T.LABELS || {};
    var climate = (L.climate && L.climate[p.climate]) || p.climate || "";
    var bits = [];
    if (climate) bits.push(climate);
    if (p.blurb_zh) bits.push(p.blurb_zh);
    else if (p.ecology && p.ecology.summary_zh) bits.push(p.ecology.summary_zh);
    return bits.join(" · ");
  }

  function syncEarthDock(p) {
    if (!p) return;
    var chip = document.getElementById("earthChip");
    var name = document.getElementById("earthPeriodName");
    var summary = document.getElementById("earthSummary");
    if (chip) chip.textContent = p.name_zh || p.id || "";
    if (name) {
      name.textContent = (p.name_zh || "") +
        (p.from_ma != null ? " · " + p.from_ma + "–" + p.to_ma + " Ma" : "");
    }
    if (summary) summary.textContent = climateSummary(p);
  }

  function onPeriodApply(p, idx, prev) {
    if (!p) return;
    var nextToast = nextExtinctionToast(extToast, p.id);
    if (extToast.open && !nextToast.open) {
      var extBox = document.getElementById("extCallout");
      if (extBox) extBox.classList.remove("show");
    }
    extToast = nextToast;
    scrub.value = idx;
    label.innerHTML =
      '<span class="sw" style="background:' + esc(p.band_color || "#888") + '"></span>' +
      "<b>" + esc(p.name_zh) + "</b> <span class=\"en\">" + esc(p.name_en) + "</span>" +
      '<span class="ma">' + esc(p.from_ma) + "–" + esc(p.to_ma) + " Ma</span>";
    syncEarthDock(p);
    if (prev !== idx) {
      flashHook(p);
      flashEarth(p);
    }
    if (shouldRenderPeriodSheet(renderedPeriodId, p.id)) {
      renderPeriodSheet(p);
      renderedPeriodId = p.id;
    }
    renderTimeView();
  }

  function setView(mode) {
    viewMode = mode === "time" ? "time" : "spiral";
    document.body.classList.toggle("view-time", viewMode === "time");
    var btn = document.getElementById("btnView");
    if (btn) {
      btn.textContent = viewMode === "time" ? "树" : "时";
      btn.setAttribute("aria-label", viewMode === "time" ? "切回生命树" : "切换时间轴视图");
    }
    renderTimeView();
  }

  function renderTimeView() {
    var box = document.getElementById("timeDots");
    if (!box || viewMode !== "time") return;
    var periods = clock.getPeriods();
    var maxMa = 0;
    periods.forEach(function (p) { if (p.from_ma > maxMa) maxMa = p.from_ma; });
    var vis = R.timeViewVisible(timePoints, clock.cursorMa());
    box.innerHTML = vis.map(function (p, i) {
      var x = maxMa > 0 ? (1 - p.originMa / maxMa) * 84 + 8 : 50;
      var y = 38 + (i % 5) * 8;
      return '<button type="button" class="tv-dot dest" style="left:' + x + "%;top:" + y +
        '%" data-fly-name="' + esc(p.name) + '" data-fly-ott="' + esc(p.ott || "") +
        '" data-fly-pp="' + (p.ott ? "@=" + esc(p.ott) : "") +
        '">' + esc(p.label) + "</button>";
    }).join("");
  }

  function destButtons(list) {
    return (list || []).map(function (d) {
      return '<button type="button" class="dest" data-fly-ott="' + esc(d.ott || "") +
        '" data-fly-pp="' + esc(d.pinpoint || "") +
        '" data-fly-name="' + esc(d.name || "") + '">' + esc(d.label) + "</button>";
    }).join("");
  }

  function ensurePresentForLivingFly(ott) {
    var resolved = R.resolveTreeOtt(ott);
    if (resolved.kind !== "focal" && resolved.kind !== "control") return;
    var periods = clock.getPeriods();
    if (!needsPresentJump(clock.getIndex(), periods.length)) return;
    clock.stopPlay();
    syncPlayBtn();
    clock.applyIndex(periods.length - 1);
  }

  function flySpeciesWhenReady(sp) {
    if (!sp || sp.oz_ott == null) return false;
    if (flyNode(sp.oz_ott, "@=" + sp.oz_ott, sp.sci_name)) {
      pendingSpeciesFly = null;
      return true;
    }
    pendingSpeciesFly = sp;
    return false;
  }

  function openSpecies(id, fly) {
    var sp = lookupSpeciesSlug(id, atlasData) || R.speciesById(id);
    if (!sp) return;
    lastSpeciesId = sp.species_id;
    lastFlyOtt = sp.oz_ott;
    hideNodeToast();
    if (fly !== false) {
      if (viewMode === "time") setView("spiral");
      ensurePresentForLivingFly(sp.oz_ott);
      flySpeciesWhenReady(sp);
    }
    renderSpeciesPane();
    openSheet("species");
  }

  function openSpeciesDeepLink(slug, periodOverride) {
    var sp = lookupSpeciesSlug(slug, atlasData);
    if (!sp) return false;
    lastSpeciesId = sp.species_id;
    lastFlyOtt = sp.oz_ott;
    hideNodeToast();
    if (viewMode === "time") setView("spiral");
    if (!periodOverride) {
      var periods = clock.getPeriods();
      if (needsPresentJump(clock.getIndex(), periods.length)) {
        clock.stopPlay();
        syncPlayBtn();
        clock.applyIndex(periods.length - 1);
      }
    }
    flySpeciesWhenReady(sp);
    renderSpeciesPane();
    openSheet("species");
    if (!document.body.classList.contains("sheet-wide")) toggleSheetWide();
    return true;
  }

  function applySpeciesDeepLinkFromLocation() {
    if (!atlasReady) return false;
    var slug = parseSpeciesQuery(location.hash, location.search);
    if (!slug) return false;
    var periodOverride = periodOverrideId(location.hash, location.search) ||
      entry.periodId || T.periodQueryId(location.search, location.hash);
    return openSpeciesDeepLink(slug, periodOverride);
  }

  function goDest(t) {
    if (!t) return;
    var ott = t.getAttribute("data-fly-ott");
    var name = t.getAttribute("data-fly-name");
    if (viewMode === "time") setView("spiral");
    ensurePresentForLivingFly(ott);
    if (!flyNode(ott, t.getAttribute("data-fly-pp"), name)) return;
    lastFlyOtt = ott;
    if (document.body.classList.contains("sheet-open") && lastSpeciesId) {
      renderSpeciesPane();
    }
    handleTreePayload({
      sci: name ? String(name).replace(/_/g, " ") : "",
      ott: ott,
      ma: 0,
      isLeaf: true
    });
  }

  function flashHook(p) {
    if (!hook || !p) return;
    document.getElementById("hookName").textContent = p.name_zh || p.id;
    document.getElementById("hookMa").textContent = (p.from_ma || "") + "–" + (p.to_ma || "") + " Ma";
    document.getElementById("hookBlurb").textContent = p.blurb_zh || "";
    var destEl = document.getElementById("hookDest");
    var dests = R.atlasDestinationsForPeriod(p.id, 3);
    if (!dests.length) dests = R.destinationsForPeriod(p.id, intros, [], 3);
    if (destEl) {
      destEl.innerHTML = destButtons(dests);
      destEl.hidden = !dests.length;
    }
    hook.classList.add("show");
    clearTimeout(hookTimer);
    hookTimer = setTimeout(function () { hook.classList.remove("show"); }, dests.length ? 10000 : 4000);
  }

  function flashEarth(p) {
    var el = document.getElementById("earthFlash");
    if (!el || !p || reduceMotion) return;
    var rgba = "rgba(201,160,74,0.55)";
    var a = p.atmosphere_rgb;
    if (Array.isArray(a) && a.length >= 3) {
      rgba = "rgba(" + a[0] + "," + a[1] + "," + a[2] + ",0.62)";
    }
    el.style.background = "radial-gradient(circle at 50% 45%, " + rgba + " 0%, transparent 62%)";
    if (window.gsap && !reduceMotion) {
      gsap.killTweensOf(el);
      gsap.fromTo(el, { autoAlpha: 0 }, {
        autoAlpha: 1, duration: 0.16, ease: "power2.out",
        onComplete: function () { gsap.to(el, { autoAlpha: 0, duration: 0.36 }); }
      });
    } else {
      el.style.opacity = "1";
      setTimeout(function () { el.style.opacity = "0"; }, 400);
    }
  }

  function showExtinction(evt) {
    var body = document.getElementById("extCalloutBody");
    var box = document.getElementById("extCallout");
    var flash = document.getElementById("extFlash");
    if (!body || !box) return;
    body.innerHTML =
      "<h3>大灭绝 · " + esc(evt.name_zh) + "　<span class=\"ma\">" + esc(evt.ma) + " Ma</span></h3>" +
      '<div class="en">' + esc(evt.name_en) + "</div>" +
      "<p>" + esc(evt.cause_zh) + "</p>";
    var cur = clock.getPeriod();
    extToast = openExtinctionToast(cur && cur.id);
    box.classList.add("show");
    if (flash) { flash.classList.remove("go"); void flash.offsetWidth; flash.classList.add("go"); }
  }

  function openSheet(tab) {
    if (tab) setTab(tab);
    document.body.classList.add("sheet-open");
    var btn = document.getElementById("btnSheet");
    if (btn) btn.classList.add("active");
  }

  function closeSheet() {
    document.body.classList.remove("sheet-open");
    var btn = document.getElementById("btnSheet");
    if (btn) btn.classList.remove("active");
  }

  function toggleSheetWide() {
    var wide = document.body.classList.toggle("sheet-wide");
    var btn = document.getElementById("sheetWide");
    if (btn) {
      btn.setAttribute("aria-pressed", wide ? "true" : "false");
      btn.textContent = wide ? "标准" : "加宽";
    }
  }

  function setTab(name) {
    if (name === "taxon" || name === "guide" || name === "aside" || name === "src") name = "species";
    if (name === "period") name = "earth";
    sheetTab = name;
    ["species", "earth", "problem"].forEach(function (t) {
      var pane = document.getElementById("tab-" + t);
      var btn = document.querySelector('#sheetHead [data-tab="' + t + '"]');
      if (pane) pane.classList.toggle("hidden", t !== name);
      if (btn) btn.classList.toggle("on", t === name);
    });
  }

  function setEarthExpanded(on) {
    document.body.classList.toggle("earth-expanded", !!on);
    var btn = document.getElementById("btnEarth");
    if (btn) btn.classList.toggle("active", !!on);
    if (on) clock.applyHosts();
  }

  function toggleEarth() {
    setEarthExpanded(!document.body.classList.contains("earth-expanded"));
  }

  function hideNodeToast() {
    var box = document.getElementById("nodeToast");
    if (!box) return;
    box.hidden = true;
    box.innerHTML = "";
  }

  function showNodeToast(payload) {
    var box = document.getElementById("nodeToast");
    if (!box) return;
    var intro = lookupIntro(payload && payload.sci);
    var spine = R.spineLabelByOtt ? R.spineLabelByOtt(payload && payload.ott) : "";
    box.innerHTML = nodeToastHtml(payload, {
      resolve: R,
      intro: intro,
      spineLabel: spine
    });
    box.hidden = false;
  }

  function guideCtx() {
    return {
      thick: {},
      intros: intros,
      nodes: [],
      periods: clock.getPeriods(),
      catalog: navCatalog
    };
  }

  function lookupIntro(sci) {
    if (!sci) return null;
    var key = String(sci).toLowerCase();
    var rec = intros.by_name[key] || null;
    if (!rec) return null;
    if (!rec.key) rec.key = key;
    return rec;
  }

  function renderSpeciesPane(extraHtml) {
    var el = document.getElementById("tab-species");
    if (!el) return;
    var list = R.atlasSpeciesList();
    var html = speciesSwitcherHtml(list, lastSpeciesId, R);
    if (extraHtml) html += extraHtml;
    var sp = lastSpeciesId ? R.speciesById(lastSpeciesId) : null;
    if (sp) {
      html += speciesDossierHtml(sp, {
        resolve: R,
        periods: clock.getPeriods(),
        showCitations: showCitations,
        deepTab: deepTab,
        activeOtt: lastFlyOtt
      });
    } else if (!extraHtml) html += "<p>点树上的节点，或用下方四个物种进入双层档案。</p>";
    el.innerHTML = html;
  }

  var lastTapOtt = null;
  var lastTapAt = 0;

  function isDuplicateTreeTap(payload) {
    var ott = payload && payload.ott;
    var key = ott == null || ott === "" ? "" : String(ott);
    var now = Date.now();
    if (key && key === lastTapOtt && (now - lastTapAt) < 120) return true;
    lastTapOtt = key;
    lastTapAt = now;
    return false;
  }

  function handleTreePayload(payload) {
    if (isDuplicateTreeTap(payload)) return;
    lastTap = payload;
    lastFlyOtt = payload && payload.ott;
    var resolved = R.resolveTreeOtt(payload && payload.ott);
    if (resolved.kind === "focal") {
      lastSpeciesId = resolved.species.species_id;
      hideNodeToast();
      renderSpeciesPane();
      openSheet("species");
      return;
    }
    var byName = R.speciesByName(payload && payload.sci);
    if (byName) {
      lastSpeciesId = byName.species_id;
      hideNodeToast();
      renderSpeciesPane();
      openSheet("species");
      return;
    }
    showNodeToast(payload);
  }

  function renderPeriodSheet(p) {
    var el = document.getElementById("tab-earth");
    if (!el || !p) return;
    var eco = p.ecology || {};
    var detailEn = R.stripEssayMeta(eco.detail_en || "");
    var srcHtml = "";
    if (p.sources && p.sources.length) {
      srcHtml = "<h4>本纪来源</h4><p class=\"src\">" +
        formatLinkedSources(p.sources, p.sources_link, R.formatSourceHtml) + "</p>";
    }
    var extFull = p.extinction && extinctionSourceFullHtml(p.extinction.source);
    if (extFull) srcHtml += "<h4>大灭绝来源</h4><p class=\"src\">" + extFull + "</p>";
    el.innerHTML =
      "<h3>" + esc(p.name_zh) + " <span class=\"en\">" + esc(p.name_en) + "</span></h3>" +
      '<p class="src">' + esc(p.from_ma) + "–" + esc(p.to_ma) + " Ma</p>" +
      periodBadgesHtml(p, T.LABELS) +
      periodProseHtml(p, guideCtx(), navCatalog, R) +
      (detailEn ? '<p class="en">' + R.linkifyNav(detailEn, navCatalog) + "</p>" : "") +
      periodSpeciesHtml(p.id, R, clock.getPeriods()) +
      srcHtml +
      '<p class="src">' + esc(R.SITE_CAVEAT) + "</p>";
  }

  function renderProblemSheet() {
    var el = document.getElementById("tab-problem");
    if (!el) return;
    el.innerHTML = problemTabHtml(R, problemFilter);
  }

  function showFutureHook(msg) {
    if (!hook) return;
    document.getElementById("hookName").textContent = "尚未出现";
    document.getElementById("hookMa").textContent = "";
    document.getElementById("hookBlurb").textContent = msg;
    var destEl = document.getElementById("hookDest");
    if (destEl) {
      destEl.innerHTML = "";
      destEl.hidden = true;
    }
    hook.classList.add("show");
    clearTimeout(hookTimer);
    hookTimer = setTimeout(function () { hook.classList.remove("show"); }, 5000);
  }

  function flyNode(ott, pinpoint, name) {
    var intro = lookupIntro(name);
    var block = R.futureCladeMessage(intro, clock.cursorMa(), clock.getPeriods());
    if (block) {
      showFutureHook(block);
      return false;
    }
    var tree = frameApi(treeFrame, "EvoTree");
    if (!tree || !tree.flyTo) return false;
    tree.flyTo({
      ott: ott ? parseInt(ott, 10) : undefined,
      pinpoint: pinpoint || (ott ? "@=" + ott : undefined),
      name: name ? String(name).replace(/\s+/g, "_") : undefined
    });
    return true;
  }

  function jumpToSource(sourceId) {
    deepTab = "sources";
    renderSpeciesPane();
    openSheet("species");
    setTimeout(function () {
      var el = document.getElementById("source-" + sourceId);
      if (!el) return;
      el.classList.add("hl");
      if (el.scrollIntoView) el.scrollIntoView({ block: "center" });
      setTimeout(function () { el.classList.remove("hl"); }, 1600);
    }, 30);
  }

  function wireTree() {
    var api = frameApi(treeFrame, "EvoTree");
    if (!api) return;
    if (api.apiMode) {
      treeMode = api.apiMode;
      applyApiChrome();
    }
    if (api.setOzPanel) api.setOzPanel(false);
    if (api.onNodeTap) {
      api.onNodeTap(function (payload) {
        handleTreePayload(payload);
      });
    }
    clock.applyHosts();
    if (pendingSpeciesFly) flySpeciesWhenReady(pendingSpeciesFly);
  }

  function wireEarth() {
    var api = frameApi(earthFrame, "EvoEarth") || frameApi(earthFrame, "EarthGlobe");
    if (!api) return;
    if (api.setChrome) api.setChrome({ timebar: false, panel: false });
    try {
      var doc = earthFrame.contentDocument;
      var credit = doc && doc.querySelector(".credit");
      if (credit) credit.style.display = "none";
    } catch (eCredit) { /* iframe not ready */ }
    if (api.onReady) api.onReady(function () { clock.applyHosts(); });
    else clock.applyHosts();
  }

  function buildIcsStrip() {
    var strip = document.getElementById("icsStrip");
    if (!strip) return;
    strip.innerHTML = "";
    clock.getPeriods().forEach(function (p) {
      var el = document.createElement("span");
      el.style.background = p.band_color || T.icsColor(p.id);
      el.title = (p.name_zh || p.id) + (p.name_en ? " · " + p.name_en : "");
      strip.appendChild(el);
    });
  }

  function buildTicks() {
    var ticks = document.getElementById("ticks");
    ticks.innerHTML = "";
    clock.getTicks().forEach(function (t) {
      var el = document.createElement("div");
      el.className = "tick";
      el.title = t.evt.name_zh + " (" + t.evt.ma + " Ma)";
      el.onclick = function (e) {
        e.stopPropagation();
        clock.stopPlay();
        syncPlayBtn();
        clock.applyIndex(t.afterIdx);
      };
      el.style.left = t.pct + "%";
      ticks.appendChild(el);
    });
  }

  function syncPlayBtn() {
    var btn = document.getElementById("play");
    if (!btn) return;
    var playing = clock.isPlaying();
    btn.textContent = playing ? "⏸" : "▶";
    btn.setAttribute("aria-label", playing ? "暂停" : "播放");
    btn.title = playing ? "暂停" : "播放";
    btn.classList.toggle("active", playing);
  }

  document.getElementById("prev").onclick = function () { clock.stopPlay(); syncPlayBtn(); clock.applyIndex(clock.getIndex() - 1); };
  document.getElementById("next").onclick = function () { clock.stopPlay(); syncPlayBtn(); clock.applyIndex(clock.getIndex() + 1); };
  document.getElementById("now").onclick = function () { clock.stopPlay(); syncPlayBtn(); clock.applyIndex(clock.getPeriods().length - 1); };
  document.getElementById("play").onclick = function () {
    if (clock.isPlaying()) clock.stopPlay();
    else clock.startPlay(1400);
    syncPlayBtn();
  };
  scrub.oninput = function () { clock.stopPlay(); syncPlayBtn(); clock.applyIndex(parseInt(this.value, 10)); };
  label.onclick = function () { openSheet("earth"); };
  label.onkeydown = function (e) {
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openSheet("earth"); }
  };
  var hookLead = document.getElementById("hookLead");
  if (hookLead) {
    hookLead.onclick = function () { openSheet("earth"); };
    hookLead.onkeydown = function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openSheet("earth"); }
    };
  }
  document.getElementById("hookDest").addEventListener("click", function (e) {
    onNavClick(e.target);
  });

  function jumpPeriod(pid) {
    var i = T.indexOfPeriod(clock.getPeriods(), pid);
    if (i >= 0) { clock.stopPlay(); syncPlayBtn(); clock.applyIndex(i); }
  }

  function onNavClick(t) {
    var b = t && t.closest ? t.closest("[data-open-species], [data-open-tab], [data-problem], [data-problem-filter], [data-intake-filter], [data-period], [data-fly-ott], [data-fly-name], [data-deep-tab], [data-cite-toggle], [data-source-id], [data-toast-close], .navlink, .dest") : null;
    if (!b) return false;
    if (b.getAttribute("data-toast-close")) {
      hideNodeToast();
      return true;
    }
    if (b.getAttribute("data-cite-toggle")) {
      showCitations = !showCitations;
      renderSpeciesPane();
      return true;
    }
    var deep = b.getAttribute("data-deep-tab");
    if (deep) {
      deepTab = deep;
      renderSpeciesPane();
      return true;
    }
    var sourceId = b.getAttribute("data-source-id");
    if (sourceId && b.classList && b.classList.contains("cite-ref")) {
      jumpToSource(sourceId);
      return true;
    }
    var openTab = b.getAttribute("data-open-tab");
    if (openTab) {
      openSheet(openTab);
      return true;
    }
    var openId = b.getAttribute("data-open-species");
    var pid = b.getAttribute("data-period");
    if (pid) jumpPeriod(pid);
    if (openId) {
      openSpecies(openId, true);
      return true;
    }
    var problemJump = b.getAttribute("data-problem");
    if (problemJump) {
      problemFilter.tag = problemJump;
      renderProblemSheet();
      openSheet("problem");
      return true;
    }
    var problemFilterId = b.getAttribute("data-problem-filter");
    if (problemFilterId) {
      problemFilter.tag = problemFilter.tag === problemFilterId ? "" : problemFilterId;
      renderProblemSheet();
      return true;
    }
    var intake = b.getAttribute("data-intake-filter");
    if (intake) {
      problemFilter.intake = intake;
      renderProblemSheet();
      return true;
    }
    if (pid && !b.getAttribute("data-fly-ott") && !b.getAttribute("data-fly-name")) {
      openSheet("earth");
      return true;
    }
    if (b.getAttribute("data-fly-ott") || b.getAttribute("data-fly-name")) {
      goDest(b);
      return true;
    }
    return !!pid;
  }

  document.getElementById("btnView").onclick = function () {
    setView(viewMode === "time" ? "spiral" : "time");
  };
  document.getElementById("timeDots").addEventListener("click", function (e) {
    onNavClick(e.target);
  });
  document.getElementById("btnSheet").onclick = function () {
    if (document.body.classList.contains("sheet-open")) closeSheet();
    else openSheet(sheetTab || "species");
  };
  document.getElementById("btnEarth").onclick = toggleEarth;
  document.getElementById("earthTrigger").onclick = function () { setEarthExpanded(true); };
  document.getElementById("earthClose").onclick = function (e) {
    e.stopPropagation();
    setEarthExpanded(false);
  };
  document.getElementById("sheetClose").onclick = closeSheet;
  document.getElementById("sheetWide").onclick = toggleSheetWide;
  document.querySelectorAll("#sheetHead [data-tab]").forEach(function (btn) {
    btn.onclick = function () { setTab(btn.getAttribute("data-tab")); };
  });
  document.querySelector("#extCallout .close").onclick = function () {
    var box = document.getElementById("extCallout");
    if (box) box.classList.remove("show");
    extToast = { periodId: null, open: false };
  };
  document.getElementById("sheetBody").addEventListener("click", function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    onNavClick(t);
  });
  document.getElementById("quickDock").addEventListener("click", function (e) {
    onNavClick(e.target);
  });
  document.getElementById("nodeToast").addEventListener("click", function (e) {
    onNavClick(e.target);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var toast = document.getElementById("nodeToast");
    if (toast && !toast.hidden) {
      hideNodeToast();
      return;
    }
    if (document.body.classList.contains("earth-expanded")) {
      setEarthExpanded(false);
      return;
    }
    if (document.body.classList.contains("sheet-open")) closeSheet();
  });
  window.addEventListener("message", function (ev) {
    if (!ev.data) return;
    if (ev.data.type === "evo-tree-mode" && (ev.data.mode === "local" || ev.data.mode === "hybrid")) {
      treeMode = ev.data.mode;
      applyApiChrome();
    }
    if (ev.data.type === "evo-tree-tap") {
      handleTreePayload(treeTapPayloadFromMessage(ev.data) || ev.data.payload || ev.data);
    }
  });

  treeFrame.addEventListener("load", wireTree);
  earthFrame.addEventListener("load", wireEarth);
  checkApi();

  Promise.all([
    fetch("data/earth_state.json").then(function (r) { return r.json(); }),
    fetch("data/species_atlas.json").then(function (r) { return r.json(); }),
    fetch("data/problem_index.json").then(function (r) { return r.json(); }),
    fetch("data/clade_spine.json").then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }),
    fetch("../../../vendor/OZtree/taxon_intros.json").then(function (r) { return r.json(); }).catch(function () { return { by_name: {} }; })
  ]).then(function (pack) {
    var data = pack[0];
    atlasData = pack[1] || { species: [], by_ott: {}, by_slug: {}, by_period: {} };
    R.loadSpeciesAtlas(atlasData);
    atlasReady = true;
    R.loadProblemIndex(pack[2] || { problems: [] });
    if (pack[3]) R.loadCladeSpine(pack[3]);
    intros = pack[4] || { by_name: {} };
    clock.load(data);
    timePoints = R.atlasTimePoints(clock.getPeriods());
    if (!timePoints.length) timePoints = R.timeViewPoints(intros, clock.getPeriods(), []);
    navCatalog = R.buildNavCatalog(clock.getPeriods(), intros, []);
    renderSpeciesPane();
    renderProblemSheet();
    scrub.max = Math.max(0, clock.getPeriods().length - 1);
    buildIcsStrip();
    buildTicks();
    var want = entry.periodId || T.periodQueryId(location.search, location.hash);
    clock.applyIndex(defaultStartIndex(clock.getPeriods(), want));
    try {
      var q = new URLSearchParams(location.search || "");
      if (q.get("view") === "time") setView("time");
      if (q.get("problem")) {
        problemFilter.tag = q.get("problem");
        renderProblemSheet();
        openSheet("problem");
      }
    } catch (eView) { /* ignore */ }
    applySpeciesDeepLinkFromLocation();
    if (entry.openAside) openSheet("species");
  }).catch(function () {
    label.innerHTML = '<b style="color:#e08">无法加载地球史或物种档案</b>';
  });
  window.addEventListener("hashchange", function () {
    applySpeciesDeepLinkFromLocation();
  });
})(typeof window !== "undefined" ? window : global);
