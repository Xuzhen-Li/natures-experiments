/* Geological-time colour theme.
 * Colours every branch / interior node / leaf by the geological PERIOD of its
 * date (from tree_date, exposed as node.lengthbr in Ma), using the palette in
 * factory/geo_time.js (generated from earth_timeline.json). Following a lineage
 * outward steps through the period palette, so you can see which geological
 * intervals a clade passed through. Leaves/terminal branches take their parent's
 * (older) date so the last segment still shows a period rather than "present".
 *
 * NB: OneZoom's fractal layout is positioned by descendant richness, not by date,
 * so this colour mapping — not geometric rings — is the faithful way to read
 * geological time off the tree.
 *
 * Time-cursor ("tree through time") mode: when window.OZ_TIME_CURSOR_MA is set to a
 * positive Ma value (driven by the shared timeline UI in timeline.html), only the
 * branches/leaves that are the LIVE, not-yet-further-split lineage AT that instant
 * keep their full period colour; everything else (not yet originated, or already
 * split into finer descendants by that time) fades to pale grey. Dragging the
 * cursor toward the present converges on the full persistent colouring (cursor<=0
 * disables cursor mode entirely, since "today" == every current tip, i.e. the
 * normal view). See is_live_at_cursor() for the crossing-edge formula. */

import { geo_color_for_ma } from '../factory/geo_time';

const FADE_RGB = [190, 190, 190];

function get_cursor_ma() {
  const c = (typeof window !== 'undefined') ? window.OZ_TIME_CURSOR_MA : null;
  return (typeof c === 'number' && c > 0) ? c : null;
}

/** Is the branch leading to `node` the single, undivided lineage at time `cursorMa`?
 *  True iff cursorMa falls within [node's own split date (0 if leaf/undivided),
 *  parent's split date (Infinity if root)] — i.e. the parent had already split
 *  this lineage off, but `node` itself hadn't split further (or is a leaf, so it
 *  never does). */
function is_live_at_cursor(node, cursorMa) {
  const parentMa = (node && node.upnode && node.upnode.lengthbr > 0) ? node.upnode.lengthbr : Infinity;
  const ownMa = (node && !node.is_leaf && node.lengthbr && node.lengthbr > 0) ? node.lengthbr : 0;
  return cursorMa <= parentMa && cursorMa >= ownMa;
}

function fade_rgba(alpha) {
  const a = (alpha == null) ? 1 : alpha;
  return `rgba(${FADE_RGB[0]},${FADE_RGB[1]},${FADE_RGB[2]},${0.22 * a})`;
}

let black = 'rgb(0,0,0)';
let dark_grey = 'rgb(75,75,75)';
let grey = 'rgb(150,150,150)';
let light_grey = 'rgb(135,135,135)';
let off_white = 'rgb(240,240,240)';
let white = 'rgb(255,255,255)';

let half_transparent_black = 'rgba(0,0,0,0.5)';
let transparent_black = 'rgba(0,0,0,0.2)';
let slightly_tranparent_white = 'rgba(255,255,255,0.85)';
let half_transparent_white = 'rgba(255,255,255,0.5)';

let pastel_red = 'rgb(255,130,130)';
let pastel_green = 'rgb(130,255,130)';
let pastel_blue = 'rgb(130,130,255)';
let pastel_cyan = 'rgb(100,200,200)';
let pastel_magenta = 'rgb(200,100,200)';
let pastel_yellow = 'rgb(200,200,100)';

/** Best date (Ma) to characterise the branch leading to `node`:
 *  its own divergence date, else its parent's (so terminal branches show a period). */
function branch_ma(node) {
  if (node && node.lengthbr && node.lengthbr > 0) return node.lengthbr;
  if (node && node.upnode && node.upnode.lengthbr > 0) return node.upnode.lengthbr;
  return 0;
}

function period_color(node, alpha) {
  const cursorMa = get_cursor_ma();
  if (cursorMa != null && !is_live_at_cursor(node, cursorMa)) return fade_rgba(alpha);
  return geo_color_for_ma(branch_ma(node), alpha);
}

function branch_colour(node) {
  return period_color(node);
}

// Leaves: colour by the lineage's most recent dated ancestor.
function leaf_fill(node) {
  return period_color(node);
}
function leaf_outline(node) {
  return period_color(node, 0.85);
}
function outline_highlight(node) {
  return node.richness_val > 1 ? black : period_color(node);
}
function get_leaf_text_fill(node) {
  return black;
}
function leaf_text_hover_outline(node) {
  return half_transparent_white;
}
function sponsor_color(node) {
  return node.richness_val > 1 ? light_grey : period_color(node, 0.8);
}
function sponsor_highlight(node) {
  return node.richness_val > 1 ? black : white;
}
function copyright_fill(node) {
  return period_color(node, 0.85);
}
function copyright_stroke(node) {
  return white;
}
function copyright_text_fill(node) {
  return black;
}

const theme = {
  branch: {
    stroke: branch_colour,
    marked_area_pallette: {
      '0': pastel_blue,
      '1': pastel_red,
      '2': pastel_green,
      '3': pastel_magenta,
      '4': pastel_cyan,
      '5': pastel_yellow,
    },
    highlight_search_hit: { stroke: pastel_red },
    highlight_search_hit1: { stroke: pastel_red },
    highlight_search_hit2: { stroke: pastel_blue },
    highlight_arrow_search_hit: { fill: pastel_red },
    highlight_arrow_search_hit1: { fill: pastel_red },
    highlight_arrow_search_hit2: { fill: pastel_blue },
  },

  interior: {
    pic_text_hover: { stroke: transparent_black, fill: white },
    pic_text: { fill: white },

    undeveloped: { stroke: light_grey, fill: off_white },

    text_hover: { stroke: transparent_black },
    text: { fill: white },

    sponsor_text_hover: { fill: white },
    sponsor_text: { fill: dark_grey },

    // Collapsed clades: circle fill shows the clade's (node's) period colour.
    circle_hover: { stroke: black, fill: period_color },
    circle: { stroke: half_transparent_black, fill: period_color },
    circle_searchin: { stroke: half_transparent_white },
    circle_highlight: {
      outer: { fill: period_color },
      inner: { fill: half_transparent_white },
    },

    copyright_hover: { fill: white, stroke: black },
    copyright: {
      fill: half_transparent_white,
      stroke: black,
      text: { fill: black },
      text_hover: { fill: black },
    },
  },

  signpost: {
    pic: { stroke: half_transparent_white },
    pic_hover: { stroke: half_transparent_black },
    pic_inner: { stroke: white },
    pic_text: { stroke: slightly_tranparent_white, fill: dark_grey },
    pic_text_hover: { stroke: white, fill: black },
  },

  leaf: {
    bg: { fill: white },
    outline_hover: { fill: outline_highlight },
    outline: { fill: leaf_outline, stroke: leaf_outline },
    inside: { fill: leaf_fill },
    inside_hover: { fill: leaf_fill },
    text: { fill: get_leaf_text_fill },
    text_hover: { stroke: leaf_text_hover_outline },
    sponsor: { fill: sponsor_color },
    sponsor_hover: { fill: sponsor_highlight },
    copyright_hover: { fill: copyright_fill, stroke: white },
    copyright: {
      fill: copyright_fill,
      stroke: copyright_stroke,
      text: { fill: copyright_text_fill },
      text_hover: { fill: white },
    },
  },
};

export default theme;
