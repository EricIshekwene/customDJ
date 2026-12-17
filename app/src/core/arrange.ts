import { SIZE_LIMITS } from './defaults';
import { getModuleDef } from './registry';
import { resolveBuild } from './resolve';
import type { Build, PlacedModule, ResolvedBuild } from './types';

/** Gap kept between modules and to the chassis edge, mm. */
export const MODULE_GAP = 6;
export const EDGE_MARGIN = 10;
export const GRID = 2;

export const snap = (v: number, grid = GRID): number => Math.round(v / grid) * grid;

/** Margin kept between an engraving centre and the faceplate edge, mm. */
export const ENGRAVING_MARGIN = 6;

/**
 * A free top-left position for a w×h footprint inside the current chassis, on the 2 mm grid.
 * With `near` (a point on the faceplate) the free spot whose centre is closest to it wins, otherwise the first
 * one scanning rows from the back-left. The usual gap to neighbours is tried first, then tighter fits, so a
 * module dropped back into the exact hole it came from always lands there.
 * Only when nothing fits inside the chassis: below everything (the caller grows the chassis).
 */
export function findFreeSpot(
  r: ResolvedBuild, w: number, h: number, ignoreId?: string, near?: { x: number; y: number },
): { x: number; y: number } {
  const { width, depth } = r.build.chassis;
  const others = r.modules.filter((m) => m.placed.id !== ignoreId).map((m) => m.bounds);
  const x0 = Math.ceil(EDGE_MARGIN / GRID) * GRID;
  for (const gap of [MODULE_GAP, MODULE_GAP / 2, 0]) {
    let best: { x: number; y: number } | null = null;
    let bestDist = Infinity;
    for (let y = x0; y + h <= depth - EDGE_MARGIN; y += GRID) {
      // neighbours that can touch this row at all
      const rowHits = others.filter((o) => y < o.y + o.h + gap && y + h + gap > o.y);
      for (let x = x0; x + w <= width - EDGE_MARGIN; x += GRID) {
        const hit = rowHits.find((o) => x < o.x + o.w + gap && x + w + gap > o.x);
        if (hit) {
          // jump past the blocking neighbour, staying on the grid
          const skip = Math.ceil((hit.x + hit.w + gap - x) / GRID) * GRID;
          if (skip > GRID) x += skip - GRID;
          continue;
        }
        if (!near) return { x, y };
        const dist = (x + w / 2 - near.x) ** 2 + (y + h / 2 - near.y) ** 2;
        if (dist < bestDist) { bestDist = dist; best = { x, y }; }
      }
    }
    if (best) return best;
  }
  const bottom = others.reduce((m, o) => Math.max(m, o.y + o.h), EDGE_MARGIN - MODULE_GAP);
  return { x: x0, y: snap(bottom + MODULE_GAP) };
}

const clamp = (v: number, lo: number, hi: number): number => Math.min(Math.max(v, lo), Math.max(lo, hi));

/** A unit wider or deeper than this is awkward to carry: the arranger wraps decks into a second row before passing it. */
export const TRANSPORT_WIDTH = 800;
export const TRANSPORT_DEPTH = 500;
/** Empty band (no part anywhere across the plate) that "fit" leaves between groups, mm. */
const BAND_KEEP = MODULE_GAP * 2;

/** What a layout action did, so the UI can say "Body widened to 640 mm". */
export interface LayoutReport {
  changed: boolean;
  width: number;
  depth: number;
  /** the body got wider or deeper */
  grew: boolean;
  /** the body got narrower or shallower (and did not grow) */
  shrank: boolean;
  widthDelta: number;
  depthDelta: number;
  /** ready-to-show sentence, '' when nothing changed */
  message: string;
  /** true when the action was refused (a fix that would not help, no room in the largest body): `message` says why */
  refused?: boolean;
}

export function layoutReport(before: Build, after: Build): LayoutReport {
  const widthDelta = after.chassis.width - before.chassis.width;
  const depthDelta = after.chassis.depth - before.chassis.depth;
  const changed = !sameLayout(before, after);
  const grew = widthDelta > 0 || depthDelta > 0;
  const shrank = !grew && (widthDelta < 0 || depthDelta < 0);
  const w = Math.round(after.chassis.width); const d = Math.round(after.chassis.depth);
  let message = '';
  if (changed) {
    if (widthDelta > 0 && depthDelta > 0) message = `Body grew to ${w} × ${d} mm`;
    else if (widthDelta * depthDelta < 0) message = `Body is now ${w} × ${d} mm`;
    else if (widthDelta > 0) message = `Body widened to ${w} mm`;
    else if (depthDelta > 0) message = `Body deepened to ${d} mm`;
    else if (shrank) message = `Body trimmed to ${w} × ${d} mm`;
    else message = 'Layout tidied, body size unchanged';
  }
  return { changed, width: after.chassis.width, depth: after.chassis.depth, grew, shrank, widthDelta, depthDelta, message };
}

/** Shift function that closes every completely empty band wider than BAND_KEEP along one axis. */
function closeBands(spans: Array<[number, number]>): (v: number) => number {
  const sorted = [...spans].sort((a, b) => a[0] - b[0]);
  const cuts: Array<{ at: number; by: number }> = [];
  let end = sorted.length ? sorted[0][1] : 0;
  for (const [s, e] of sorted) {
    const by = Math.floor((s - end - BAND_KEEP) / GRID) * GRID;
    if (by >= GRID) cuts.push({ at: s, by });
    end = Math.max(end, e);
  }
  if (cuts.length === 0) return (v) => v;
  return (v) => v - cuts.reduce((sum, c) => (v >= c.at - 0.001 ? sum + c.by : sum), 0);
}

/**
 * Fit the body around the parts with an even edge margin.
 * shrink = false: only grow (and pull parts back in from negative coordinates).
 * shrink = true: really trim. Completely empty bands across the faceplate (wider than 12 mm) are closed first, then
 * the body is cut to the content. Engravings move with the parts and are kept on the faceplate.
 */
export function fitChassis(build: Build, shrink = true): Build {
  const next = fitChassisRaw(build, shrink);
  // the body never passes SIZE_LIMITS: when the parts do not fit in the largest body, nothing changes
  return overLimits(next.chassis) ? build : next;
}

/** true when a body is wider or deeper than the largest size the builder allows */
export const overLimits = (c: { width: number; depth: number }): boolean =>
  c.width > SIZE_LIMITS.width[1] + 0.01 || c.depth > SIZE_LIMITS.depth[1] + 0.01;

/** fitChassis without the upper size limit: callers must check `overLimits` and refuse the result when it is true */
export function fitChassisRaw(build: Build, shrink = true): Build {
  const r = resolveBuild(build);
  if (r.modules.length === 0) return build;
  const sx = shrink ? closeBands(r.modules.map((m) => [m.bounds.x, m.bounds.x + m.bounds.w])) : (v: number) => v;
  const sy = shrink ? closeBands(r.modules.map((m) => [m.bounds.y, m.bounds.y + m.bounds.h])) : (v: number) => v;
  const rects = r.modules.map((m) => ({ x: sx(m.bounds.x), y: sy(m.bounds.y), w: m.bounds.w, h: m.bounds.h }));
  const minX = Math.min(...rects.map((b) => b.x));
  const minY = Math.min(...rects.map((b) => b.y));
  let dx = minX < EDGE_MARGIN || shrink ? EDGE_MARGIN - minX : 0;
  let dy = minY < EDGE_MARGIN || shrink ? EDGE_MARGIN - minY : 0;
  const maxX = Math.max(...rects.map((b) => b.x + b.w)) + dx;
  const maxY = Math.max(...rects.map((b) => b.y + b.h)) + dy;
  let width = snap(shrink ? maxX + EDGE_MARGIN : Math.max(build.chassis.width, maxX + EDGE_MARGIN), 2);
  let depth = snap(shrink ? maxY + EDGE_MARGIN : Math.max(build.chassis.depth, maxY + EDGE_MARGIN), 2);
  // never below the smallest body the size controls allow: the content is centred in what is left
  if (width < SIZE_LIMITS.width[0]) { if (shrink) dx += snap((SIZE_LIMITS.width[0] - width) / 2); width = SIZE_LIMITS.width[0]; }
  if (depth < SIZE_LIMITS.depth[0]) { if (shrink) dy += snap((SIZE_LIMITS.depth[0] - depth) / 2); depth = SIZE_LIMITS.depth[0]; }
  return {
    ...build,
    chassis: { ...build.chassis, width, depth },
    modules: build.modules.map((m) => {
      const x = snap(sx(m.x) + dx); const y = snap(sy(m.y) + dy);
      return x === m.x && y === m.y ? m : { ...m, x, y };
    }),
    engravings: (build.engravings ?? []).map((e) => {
      const x = clamp(sx(e.x) + dx, ENGRAVING_MARGIN, width - ENGRAVING_MARGIN);
      const y = clamp(sy(e.y) + dy, ENGRAVING_MARGIN, depth - ENGRAVING_MARGIN);
      return x === e.x && y === e.y ? e : { ...e, x, y };
    }),
  };
}

/** true when two builds have the same chassis size, module positions and rotations, and engraving positions */
export function sameLayout(a: Build, b: Build): boolean {
  if (a === b) return true;
  if (a.chassis.width !== b.chassis.width || a.chassis.depth !== b.chassis.depth) return false;
  if (a.modules.length !== b.modules.length || a.engravings.length !== b.engravings.length) return false;
  for (let i = 0; i < a.modules.length; i++) {
    const m = a.modules[i]; const n = b.modules[i];
    if (m.id !== n.id || m.x !== n.x || m.y !== n.y || m.rot !== n.rot) return false;
  }
  for (let i = 0; i < a.engravings.length; i++) {
    const e = a.engravings[i]; const f = b.engravings[i];
    if (e.id !== f.id || e.x !== f.x || e.y !== f.y) return false;
  }
  return true;
}

interface Item { m: PlacedModule; w: number; h: number }
interface RowSpec { items: Item[]; wrap: boolean; valign: 'top' | 'bottom' | 'center' }
interface Packed { w: number; h: number; at: Map<string, { x: number; y: number }> }
/** a zone measured but not yet placed: every row (also the empty ones) broken into lines that fit the zone width */
interface Laid { w: number; rows: Array<{ h: number; valign: RowSpec['valign']; lines: Array<{ items: Item[]; h: number }> }> }

/** widest a deck / the mixer section gets before a row of parts wraps onto a second line */
const DECK_ZONE_MAX = 440;
const CENTER_ZONE_MAX = 640;

function measure(build: Build, m: PlacedModule): Item {
  const def = getModuleDef(m.type);
  if (!def) return { m, w: 40, h: 40 };
  const params: Record<string, string | number | boolean> = {};
  for (const p of def.params) params[p.key] = m.params[p.key] ?? p.default;
  const l = def.layout(params, { base: build.base, deck: m.deck, channel: m.channel, mirrored: m.mirrored });
  return m.rot === 90 || m.rot === 270 ? { m, w: l.d, h: l.w } : { m, w: l.w, h: l.d };
}

const rowWidth = (items: Item[]): number => items.reduce((s, i) => s + i.w, 0) + MODULE_GAP * Math.max(0, items.length - 1);

function breakLines(items: Item[], W: number): Item[][] {
  const lines: Item[][] = [];
  let line: Item[] = [];
  for (const it of items) {
    if (line.length && rowWidth([...line, it]) > W + 0.5) { lines.push(line); line = []; }
    line.push(it);
  }
  if (line.length) lines.push(line);
  return lines;
}

/** Measure a zone. Rows marked wrap = false set the zone width (up to maxW); every row then breaks into lines that fit it. */
function layZone(rows: RowSpec[], maxW: number): Laid {
  const all = rows.flatMap((r) => r.items);
  if (all.length === 0) return { w: 0, rows: rows.map((r) => ({ h: 0, valign: r.valign, lines: [] })) };
  const widest = Math.max(...all.map((i) => i.w));
  const cap = Math.max(maxW, widest);
  const fixed = rows.filter((r) => !r.wrap && r.items.length > 0)
    .map((r) => Math.max(...breakLines(r.items, cap).map(rowWidth)));
  const W = Math.max(widest, ...fixed);
  return {
    w: W,
    rows: rows.map((r) => {
      const lines = breakLines(r.items, W).map((items) => ({ items, h: Math.max(...items.map((i) => i.h)) }));
      const h = lines.reduce((s, l) => s + l.h, 0) + MODULE_GAP * Math.max(0, lines.length - 1);
      return { h, valign: r.valign, lines };
    }),
  };
}

/**
 * Place a measured zone. `slots` are the row heights to use (the tallest of that row over all decks of a bank, so
 * the same row sits on the same baseline on every deck). mirror flips the zone left to right (right-hand decks).
 * `spread` is extra depth shared out between the rows, so a short zone has no blank band at the back.
 */
function placeZone(z: Laid, slots: number[], mirror: boolean, spread = 0): Packed {
  const at = new Map<string, { x: number; y: number }>();
  const live = slots.filter((h) => h > 0).length;
  const extra = live > 1 ? spread / (live - 1) : 0;
  let y = 0;
  z.rows.forEach((row, k) => {
    const slot = slots[k];
    if (!(slot > 0)) return;
    let ly = y + (row.valign === 'top' ? 0 : row.valign === 'bottom' ? slot - row.h : (slot - row.h) / 2);
    for (const line of row.lines) {
      let x = (z.w - rowWidth(line.items)) / 2;
      for (const it of line.items) {
        const dy = row.valign === 'top' ? 0 : row.valign === 'bottom' ? line.h - it.h : (line.h - it.h) / 2;
        at.set(it.m.id, { x: mirror ? z.w - x - it.w : x, y: ly + dy });
        x += it.w + MODULE_GAP;
      }
      ly += line.h + MODULE_GAP;
    }
    y += slot + MODULE_GAP + extra;
  });
  const h = live === 0 ? 0 : slots.reduce((s, v) => s + v, 0) + MODULE_GAP * (live - 1) + (live > 1 ? spread : 0);
  return { w: z.w, h, at };
}

const row = (wrap: boolean, valign: RowSpec['valign'] = 'center'): RowSpec => ({ items: [], wrap, valign });

/** where an add-on part goes, back to front: screens, endless knobs, knobs, effects, grids, then faders at the front */
const ADDON_RANK: Record<string, number> = {
  'main-display': 0, 'single-screen': 0, 'deck-display': 0, browse: 1, 'encoder-bank': 1, 'single-encoder': 1,
  'knob-bank': 2, 'single-knob': 2, 'fx-unit': 3, 'xy-pad': 3, 'button-grid': 4, pads: 4, hotcues: 4, 'single-pad': 4, 'single-button': 4,
  'fader-bank': 5, 'channel-strip': 5, 'single-fader': 5, crossfader: 6,
};
/** widest an add-on row gets before it wraps */
const ADDON_ROW_MAX = 620;

/**
 * Layouts for the two simple bases.
 *  - turntable: platter on the left (its buttons are at its front left), tonearm to its right, pitch fader on the far
 *    right, all on one front line; screens behind, anything else in a row in front, from the left;
 *  - add-on: plain rows and columns, back to front by kind (see ADDON_RANK), each row centred.
 */
function arrangeSimple(build: Build): Build | null {
  if (build.modules.length === 0) return build;
  const items = build.modules.map((m) => measure(build, m));
  const rows: Array<{ items: Item[]; valign: 'top' | 'bottom' | 'center'; left: boolean }> = [];
  if (build.base === 'turntable') {
    const by = (t: string): Item[] => items.filter((i) => i.m.type === t);
    const pitch = by('tempo').filter((i) => i.w <= i.h);
    const main = [...by('platter'), ...by('jog'), ...by('tonearm'), ...pitch];
    const back = items.filter((i) => i.m.type.includes('display') || i.m.type === 'single-screen');
    const used = new Set([...main, ...back]);
    rows.push({ items: back, valign: 'bottom', left: false }, { items: main, valign: 'bottom', left: true }, { items: items.filter((i) => !used.has(i)), valign: 'center', left: true });
  } else {
    const rank = (i: Item): number => ADDON_RANK[i.m.type] ?? 3;
    const widest = Math.max(...items.map((i) => i.w));
    for (const k of [...new Set(items.map(rank))].sort((a, b) => a - b)) {
      for (const line of breakLines(items.filter((i) => rank(i) === k), Math.max(ADDON_ROW_MAX, widest))) rows.push({ items: line, valign: 'center', left: false });
    }
  }
  const live = rows.filter((r) => r.items.length > 0);
  const W = Math.max(...live.map((r) => rowWidth(r.items)));
  const pos = new Map<string, { x: number; y: number }>();
  let y = 0;
  for (const r of live) {
    const h = Math.max(...r.items.map((i) => i.h));
    let x = r.left ? 0 : (W - rowWidth(r.items)) / 2;
    for (const it of r.items) {
      pos.set(it.m.id, { x: snap(x), y: snap(y + (r.valign === 'top' ? 0 : r.valign === 'bottom' ? h - it.h : (h - it.h) / 2)) });
      x += it.w + MODULE_GAP;
    }
    y += h + MODULE_GAP;
  }
  const fitted = fitChassisRaw({ ...build, modules: build.modules.map((m) => ({ ...m, ...(pos.get(m.id) ?? {}) })) }, true);
  return overLimits(fitted.chassis) ? null : fitted;
}

/**
 * Conventional auto-layout, the way real gear is laid out:
 *  - decks on the outside (odd decks left, even decks right), mixer in the middle; right-hand decks are the mirror
 *    image of left-hand ones;
 *  - inside a deck: screen on top, then hot cues / search / loop, then jog with the tempo fader beside it,
 *    then stems, then play/cue with the pads beside them; the same row sits on the same baseline on every deck;
 *  - inside the mixer: screen, browse and FX on top, channel strips side by side, crossfader centred at the front;
 *  - a player keeps its browse knob and screen with the deck;
 *  - when one row of decks would pass the transport width, the outer decks move to a second row behind;
 *  - the body is then fitted around everything with an even margin.
 */
export function autoArrange(build: Build): Build {
  return tryArrange(build) ?? build;
}

/** autoArrange, or null when no arrangement (wrapped rows and compact decks included) fits inside SIZE_LIMITS */
export function tryArrange(build: Build): Build | null {
  if (build.base === 'turntable' || build.base === 'addon') return arrangeSimple(build);
  const deckItems = new Map<number, Item[]>();
  let center: Item[] = [];
  for (const m of build.modules) {
    const def = getModuleDef(m.type);
    const it = measure(build, m); // rotated modules keep their rotation and are measured as rotated
    if (def?.scope === 'deck') {
      const d = m.deck ?? 1;
      if (!deckItems.has(d)) deckItems.set(d, []);
      deckItems.get(d)!.push(it);
    } else center.push(it);
  }
  const decks = [...deckItems.keys()].sort((a, b) => a - b);

  // a player keeps browse / screen / single controls with its (first) deck
  const withDeck: Item[] = [];
  if (build.base === 'player' && decks.length > 0) {
    const stays = (t: string): boolean => t === 'browse' || t === 'main-display' || t.startsWith('single-');
    withDeck.push(...center.filter((i) => stays(i.m.type)));
    center = center.filter((i) => !stays(i.m.type));
  }

  /** compact = play/cue goes under the jog instead of beside it (a narrower deck, used when the unit would get too wide) */
  const layDeck = (items: Item[], extra: Item[], compact = false): Laid => {
    const rows = [row(true, 'bottom'), row(true, 'center'), row(false, 'bottom'), row(true, 'center'), row(false, 'bottom'), row(true, 'center')];
    const tallTransport = !compact && items.some((i) => i.m.type === 'transport' && i.h > i.w * 1.5);
    const hasPads = items.some((i) => i.m.type === 'pads');
    const by = (t: string): Item[] => items.filter((i) => i.m.type === t);
    rows[0].items.push(...by('deck-display'), ...extra.filter((i) => i.m.type === 'main-display'), ...extra.filter((i) => i.m.type === 'browse'));
    rows[1].items.push(...by('hotcues'), ...by('search'), ...by('loop'), ...by('deck-select'), ...by('tempo').filter((i) => i.w > i.h));
    // a tall (stacked) play/cue column sits to the left of the jog when there are no pads to sit beside
    if (tallTransport && !hasPads) rows[2].items.push(...by('transport'));
    // a record platter sits where the jog does, with its tonearm beside it (a deck with a real turntable on it)
    rows[2].items.push(...by('jog'), ...by('platter'), ...by('tonearm'), ...by('tempo').filter((i) => i.w <= i.h));
    rows[3].items.push(...by('stems'));
    if (!(tallTransport && !hasPads)) rows[4].items.push(...by('transport'));
    rows[4].items.push(...by('pads'));
    const known = new Set(['deck-display', 'hotcues', 'search', 'loop', 'deck-select', 'tempo', 'jog', 'platter', 'tonearm', 'stems', 'transport', 'pads']);
    rows[5].items.push(...items.filter((i) => !known.has(i.m.type)), ...extra.filter((i) => i.m.type.startsWith('single-')));
    return layZone(rows, DECK_ZONE_MAX);
  };

  const layCenter = (items: Item[]): Laid => {
    const rows = [row(true, 'bottom'), row(true, 'center'), row(false, 'bottom'), row(false, 'center'), row(true, 'center')];
    const by = (t: string): Item[] => items.filter((i) => i.m.type === t);
    const tall = (i: Item): boolean => i.h > 110;
    rows[0].items.push(...by('main-display'));
    rows[1].items.push(...by('browse'), ...by('fx-unit').filter((i) => !tall(i)), ...by('mic').filter((i) => !tall(i) && i.w > i.h));
    const strips = by('channel-strip').sort((a, b) => (a.m.channel ?? 0) - (b.m.channel ?? 0));
    const fxTall = by('fx-unit').filter(tall);
    rows[2].items.push(...by('mic').filter((i) => !(i.w > i.h)), ...strips, ...by('master'), ...by('master-meter'), ...fxTall);
    rows[3].items.push(...by('crossfader'));
    const known = new Set(['main-display', 'browse', 'fx-unit', 'mic', 'channel-strip', 'master', 'master-meter', 'crossfader']);
    rows[4].items.push(...items.filter((i) => !known.has(i.m.type)));
    return layZone(rows, CENTER_ZONE_MAX);
  };

  const layDecks = (compact: boolean): Map<number, Laid> => {
    const out = new Map<number, Laid>();
    decks.forEach((d) => out.set(d, layDeck(deckItems.get(d)!, d === decks[0] ? withDeck : [], compact)));
    return out;
  };
  const wideDecks = layDecks(false);
  const compactDecks = layDecks(true);
  const laidCenter = center.length ? layCenter(center) : null;
  const centerSlots = laidCenter ? laidCenter.rows.map((r) => r.h) : [];
  const centerNatural = laidCenter ? placeZone(laidCenter, centerSlots, false) : null;

  const leftAll = decks.filter((d) => d % 2 === 1); // 1, 3, 5: inner to outer
  const rightAll = decks.filter((d) => d % 2 === 0); // 2, 4, 6
  const ZONE_GAP = MODULE_GAP * 2;

  /** lay everything out with the decks in `banks` rows (front row first); coordinates are relative, fitChassis normalises */
  const compose = (counts: number[], laidDeck: Map<number, Laid>): { pos: Map<string, { x: number; y: number }>; w: number; h: number } => {
    const banks = counts.length;
    const starts = counts.map((_, i) => counts.slice(0, i).reduce((a, c) => a + c, 0));
    const pos = new Map<string, { x: number; y: number }>();
    const cw = centerNatural ? centerNatural.w : 0;
    let bottom = 0; // front edge of the current bank (y grows toward the DJ, banks stack toward the back)
    let centerPlaced = false;
    let minX = 0; let maxX = 0; let minY = 0;
    for (let b = 0; b < banks; b++) {
      const L = leftAll.slice(starts[b], starts[b] + counts[b]);
      const R = rightAll.slice(starts[b], starts[b] + counts[b]);
      const here = [...L, ...R];
      if (here.length === 0 && (b > 0 || !centerNatural)) continue;
      const rowCount = 6;
      const slots = Array.from({ length: rowCount }, (_, k) => Math.max(0, ...here.map((d) => laidDeck.get(d)!.rows[k].h)));
      const liveRows = slots.filter((h) => h > 0).length;
      const bankH = liveRows === 0 ? 0 : slots.reduce((s, v) => s + v, 0) + MODULE_GAP * (liveRows - 1);
      // the mixer sits in the front bank; a short mixer is spread over the depth of the decks beside it
      let c: Packed | null = null;
      if (b === 0 && centerNatural && laidCenter) {
        const slack = bankH - centerNatural.h;
        c = slack > 0 && slack <= centerNatural.h * 0.6 ? placeZone(laidCenter, centerSlots, false, slack) : centerNatural;
        centerPlaced = true;
      }
      const h = Math.max(bankH, c ? c.h : 0);
      // the middle column stays clear for as far back as the mixer reaches
      const centerTop = centerPlaced && centerNatural ? -(Math.max(centerNatural.h, c ? c.h : 0)) : 0;
      const reserve = b === 0 ? (c ? cw : -ZONE_GAP) : (centerTop < bottom - 0.5 ? cw : -ZONE_GAP);
      if (c) for (const [id, p] of c.at) pos.set(id, { x: -cw / 2 + p.x, y: bottom - c.h + p.y });
      if (c) { minX = Math.min(minX, -cw / 2); maxX = Math.max(maxX, cw / 2); }
      let xl = -(reserve / 2) - ZONE_GAP;
      for (const d of L) {
        const z = placeZone(laidDeck.get(d)!, slots, false);
        xl -= z.w;
        for (const [id, p] of z.at) pos.set(id, { x: snap(xl + p.x), y: bottom - bankH + p.y });
        minX = Math.min(minX, xl);
        xl -= ZONE_GAP;
      }
      let xr = reserve / 2 + ZONE_GAP;
      for (const d of R) {
        // laid out as a left-hand deck at the mirrored place, then flipped over the centre line: an exact mirror image
        const z = placeZone(laidDeck.get(d)!, slots, false);
        const widthOf = new Map(deckItems.get(d)!.concat(withDeck).map((i) => [i.m.id, i.w]));
        for (const [id, p] of z.at) pos.set(id, { x: -snap(-(xr + z.w) + p.x) - (widthOf.get(id) ?? 0), y: bottom - bankH + p.y });
        xr += z.w;
        maxX = Math.max(maxX, xr);
        xr += ZONE_GAP;
      }
      minY = Math.min(minY, bottom - h);
      bottom -= bankH + ZONE_GAP;
      if (b === 0 && c && c.h > bankH && bankH === 0) bottom = -(c.h + ZONE_GAP);
    }
    return { pos, w: maxX - minX + EDGE_MARGIN * 2, h: -minY + EDGE_MARGIN * 2 };
  };

  // one row of decks unless that passes the transport width: then the outer decks go to a second (third) row behind
  const N = Math.max(1, leftAll.length, rightAll.length);
  const options: number[][] = N <= 1 ? [[1]] : N === 2 ? [[2], [1, 1]] : [[N], [N - 1, 1], [1, N - 1], [1, 1, N - 2]];
  const cands: Array<{ c: ReturnType<typeof compose>; cost: number }> = [];
  let n = 0;
  for (const laid of [wideDecks, compactDecks]) {
    for (const counts of options) {
      const c = compose(counts, laid);
      const cost = Math.max(0, c.w - TRANSPORT_WIDTH) / TRANSPORT_WIDTH + Math.max(0, c.h - TRANSPORT_DEPTH) / TRANSPORT_DEPTH
        + (c.w > SIZE_LIMITS.width[1] ? 10 : 0) + (c.h > SIZE_LIMITS.depth[1] ? 10 : 0) + n * 0.001;
      cands.push({ c, cost });
      n += 1;
    }
  }
  cands.sort((a, b) => a.cost - b.cost);
  // the cheapest arrangement that fits in the largest body; none fits = null (the caller keeps the layout it had)
  for (const { c } of cands) {
    const modules = build.modules.map((m) => {
      const p = c.pos.get(m.id);
      return p ? { ...m, x: snap(p.x), y: snap(p.y) } : m;
    });
    const fitted = fitChassisRaw({ ...build, modules }, true);
    if (!overLimits(fitted.chassis)) return fitted;
  }
  return null;
}
