import { SIZE_LIMITS, WALL_MARGIN, faceOf, onTopSurface, sectionsOf, wallSize } from './defaults';
import { getModuleDef } from './registry';
import { resolveBuild } from './resolve';
import { socketsFit } from './system';
import { asSpacing, denser, type Spacing } from './catalog/spacing';
import type { Build, Chassis, ChassisSection, ModuleFace, PlacedModule, ResolvedBuild } from './types';

/** Gap kept between modules and to the chassis edge, mm. */
export const MODULE_GAP = 6;
export const EDGE_MARGIN = 10;
export const GRID = 2;

export const snap = (v: number, grid = GRID): number => Math.round(v / grid) * grid;

/** the gap and edge margin the arranger is working with right now (set per call from ArrangeOpts, restored after) */
let G = MODULE_GAP;
let E = EDGE_MARGIN;

/** Options for a dense arrange or an arrange to a real body size. Every field is optional. */
export interface ArrangeOpts {
  /** set this spacing on every part before arranging (see catalog/SPACING.md) */
  spacing?: Spacing;
  /** gap kept between parts, mm. Default MODULE_GAP (6). Real gear: 2 */
  gap?: number;
  /** margin kept to the body edge, mm. Default EDGE_MARGIN (10). Real gear: 4 to 6 */
  edge?: number;
  /** try to end at exactly this body size (spacing, gap and deck wrap are chosen for it). See arrangeToTarget for the report. */
  target?: { width: number; depth: number };
  /** with target: never change the parts' own spacing to reach it (only the gaps and the deck wrap); round 10 */
  asIs?: boolean;
}

/** the same build with one spacing on every part */
export function withSpacingAll(build: Build, spacing: Spacing): Build {
  return { ...build, modules: build.modules.map((m) => (asSpacing(m.params.spacing) === spacing ? m : { ...m, params: { ...m.params, spacing } })) };
}

/** Margin kept between an engraving centre and the faceplate edge, mm. */
export const ENGRAVING_MARGIN = 6;

/**
 * A free top-left position for a w×h footprint inside the current chassis, on the 2 mm grid.
 * With `near` (a point on the faceplate) the free spot whose centre is closest to it wins, otherwise the first
 * one scanning rows from the back-left. The usual gap to neighbours is tried first, then tighter fits, so a
 * module dropped back into the exact hole it came from always lands there.
 * Only when nothing fits inside the chassis: below everything (the caller grows the chassis).
 */
/** UC3: mm a drop spot must be nearer to win over one with more room around it (per step: full gap, half gap, touching) */
export const NEAR_SLACK = 40;
export function findFreeSpot(
  r: ResolvedBuild, w: number, h: number, ignoreId?: string, near?: { x: number; y: number }, slack?: number,
): { x: number; y: number } {
  const { width, depth } = r.build.chassis;
  // the faceplate only: parts on the front or rear wall are on another surface
  const others = r.modules.filter((m) => m.placed.id !== ignoreId && faceOf(m.placed) === 'top').map((m) => m.bounds);
  const x0 = Math.ceil(EDGE_MARGIN / GRID) * GRID;
  // round 15 (UC3): with a point to land near and a `slack` (a drop: NEAR_SLACK), a spot with less room around it wins
  // over one with the full gap when it is clearly nearer (by more than `slack` mm per step down), so a part lands where
  // it was dropped, not in the far corner that happens to have the full gap all round. Without `slack`: as before.
  let kept: { at: { x: number; y: number }; score: number } | null = null;
  const gaps = [MODULE_GAP, MODULE_GAP / 2, 0];
  for (let gi = 0; gi < gaps.length; gi++) {
    const gap = gaps[gi];
    if (kept && kept.score <= gi * (slack ?? 0)) break;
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
    if (best && near && slack !== undefined) {
      const score = Math.sqrt(bestDist) + gi * slack;
      if (!kept || score < kept.score) kept = { at: best, score };
      continue;
    }
    if (best) return best;
  }
  if (kept) return kept.at;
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
  /** the body changed size and the faceplate panels (chassis.sections) were scaled with it; `message` says so */
  sectionsScaled?: boolean;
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
  const sectionsScaled = (widthDelta !== 0 || depthDelta !== 0) && sectionsOf(after.chassis).length > 0
    && JSON.stringify(before.chassis.sections ?? []) !== JSON.stringify(after.chassis.sections ?? []);
  if (sectionsScaled) message = `${message ? `${message}. ` : ''}${SECTIONS_SCALED}`;
  return { changed, width: after.chassis.width, depth: after.chassis.depth, grew, shrank, widthDelta, depthDelta, message, ...(sectionsScaled ? { sectionsScaled } : {}) };
}

/** Shift function that closes every completely empty band wider than BAND_KEEP along one axis. */
function closeBands(spans: Array<[number, number]>, keep = BAND_KEEP): (v: number) => number {
  const sorted = [...spans].sort((a, b) => a[0] - b[0]);
  const cuts: Array<{ at: number; by: number }> = [];
  let end = sorted.length ? sorted[0][1] : 0;
  for (const [s, e] of sorted) {
    const by = Math.floor((s - end - keep) / GRID) * GRID;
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
export function fitChassisRaw(build: Build, shrink = true, edge = EDGE_MARGIN, bandKeep = BAND_KEEP): Build {
  return faced(build, (top) => fitTopRaw(top, shrink, edge, bandKeep)) ?? build;
}
function fitTopRaw(build: Build, shrink: boolean, edge: number, bandKeep: number): Build {
  const r = resolveBuild(build);
  if (r.modules.length === 0) return build;
  const sx = shrink ? closeBands(r.modules.map((m) => [m.bounds.x, m.bounds.x + m.bounds.w]), bandKeep) : (v: number) => v;
  const sy = shrink ? closeBands(r.modules.map((m) => [m.bounds.y, m.bounds.y + m.bounds.h]), bandKeep) : (v: number) => v;
  const rects = r.modules.map((m) => ({ x: sx(m.bounds.x), y: sy(m.bounds.y), w: m.bounds.w, h: m.bounds.h }));
  const minX = Math.min(...rects.map((b) => b.x));
  const minY = Math.min(...rects.map((b) => b.y));
  let dx = minX < edge || shrink ? edge - minX : 0;
  let dy = minY < edge || shrink ? edge - minY : 0;
  const maxX = Math.max(...rects.map((b) => b.x + b.w)) + dx;
  const maxY = Math.max(...rects.map((b) => b.y + b.h)) + dy;
  let width = snap(shrink ? maxX + edge : Math.max(build.chassis.width, maxX + edge), 2);
  let depth = snap(shrink ? maxY + edge : Math.max(build.chassis.depth, maxY + edge), 2);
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
      if (!onTopSurface(e)) return e;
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

const rowWidth = (items: Item[]): number => items.reduce((s, i) => s + i.w, 0) + G * Math.max(0, items.length - 1);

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
function layZone(rows: RowSpec[], maxW: number, minW = 0): Laid {
  const all = rows.flatMap((r) => r.items);
  if (all.length === 0) return { w: 0, rows: rows.map((r) => ({ h: 0, valign: r.valign, lines: [] })) };
  const widest = Math.max(...all.map((i) => i.w));
  const cap = Math.max(maxW, widest);
  const fixed = rows.filter((r) => !r.wrap && r.items.length > 0)
    .map((r) => Math.max(...breakLines(r.items, cap).map(rowWidth)));
  const W = Math.max(widest, minW, ...fixed);
  return {
    w: W,
    rows: rows.map((r) => {
      const lines = breakLines(r.items, W).map((items) => ({ items, h: Math.max(...items.map((i) => i.h)) }));
      const h = lines.reduce((s, l) => s + l.h, 0) + G * Math.max(0, lines.length - 1);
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
        x += it.w + G;
      }
      ly += line.h + G;
    }
    y += slot + G + extra;
  });
  const h = live === 0 ? 0 : slots.reduce((s, v) => s + v, 0) + G * (live - 1) + (live > 1 ? spread : 0);
  return { w: z.w, h, at };
}

const row = (wrap: boolean, valign: RowSpec['valign'] = 'center'): RowSpec => ({ items: [], wrap, valign });

/** where an add-on part goes, back to front: screens, endless knobs, knobs, effects, grids, then faders at the front */
const ADDON_RANK: Record<string, number> = {
  'main-display': 0, 'single-screen': 0, 'deck-display': 0, browse: 1, 'encoder-bank': 1, 'single-encoder': 1,
  'knob-bank': 2, 'single-knob': 2, 'fx-unit': 3, 'xy-pad': 3, 'button-grid': 4, pads: 4, hotcues: 4, 'single-pad': 4, 'single-button': 4,
  'fader-bank': 5, 'channel-strip': 5, 'single-fader': 5, crossfader: 6,
};
/** generic control banks: on a controller, player or mixer they go in rows across the whole unit */
const BANK_TYPES = new Set(['knob-bank', 'fader-bank', 'button-grid', 'encoder-bank', 'xy-pad']);
/** widest an add-on row gets before it wraps */
const ADDON_ROW_MAX = 620;

/**
 * Layouts for the two simple bases.
 *  - turntable: platter on the left (its buttons are at its front left), tonearm to its right, pitch fader on the far
 *    right, all on one front line; screens behind, anything else in a row in front, from the left;
 *  - add-on: plain rows and columns, back to front by kind (see ADDON_RANK), each row centred.
 */
function arrangeSimple(build: Build, target?: Size): Build | null {
  if (build.modules.length === 0) return build;
  const items = build.modules.map((m) => measure(build, m));
  type Cell = { w: number; h: number; parts: Array<{ it: Item; dx: number; dy: number }> };
  const cell = (it: Item): Cell => ({ w: it.w, h: it.h, parts: [{ it, dx: 0, dy: 0 }] });
  type SRow = { cells: Cell[]; valign: 'top' | 'bottom' | 'center'; left: boolean };
  const cellsWidth = (cells: Cell[]): number => cells.reduce((sum, c) => sum + c.w, 0) + G * Math.max(0, cells.length - 1);
  const breakCells = (cells: Cell[], W: number): Cell[][] => {
    const lines: Cell[][] = []; let line: Cell[] = [];
    for (const c of cells) {
      if (line.length && cellsWidth([...line, c]) > W + 0.5) { lines.push(line); line = []; }
      line.push(c);
    }
    if (line.length) lines.push(line);
    return lines;
  };
  const variants: SRow[][] = [];
  if (build.base === 'turntable') {
    const by = (t: string): Item[] => items.filter((i) => i.m.type === t);
    const pitch = by('tempo').filter((i) => i.w <= i.h);
    const main = [...by('platter'), ...by('jog'), ...by('tonearm'), ...pitch];
    const back = items.filter((i) => i.m.type.includes('display') || i.m.type === 'single-screen');
    const used = new Set([...main, ...back]);
    const rest = items.filter((i) => !used.has(i));
    const mainW = Math.max(rowWidth(main), ...items.map((i) => i.w));
    const rows: SRow[] = [{ cells: back.map(cell), valign: 'bottom', left: false }, { cells: main.map(cell), valign: 'bottom', left: true }];
    // everything else in rows in front, wrapped at the width of the deck itself
    for (const line of breakCells(rest.map(cell), mainW)) rows.push({ cells: line, valign: 'center', left: true });
    variants.push(rows);
  } else {
    const rank = (i: Item): number => ADDON_RANK[i.m.type] ?? 3;
    const widest = Math.max(...items.map((i) => i.w));
    const ranks = [...new Set(items.map(rank))].sort((a, b) => a - b);
    // inside one kind: a short strip as wide as a taller block sits on top of it (the top row of a clip launcher)
    const grouped = new Map<number, { cells: Cell[]; stacked: boolean }>();
    for (const k of ranks) {
      const group = items.filter((i) => rank(i) === k);
      const tallest = Math.max(...group.map((i) => i.h));
      const cells: Cell[] = []; const hosts = new Map<Item, Cell>(); const riders: Item[] = [];
      for (const it of group) {
        const host = group.find((o) => o !== it && o.h >= it.h * 2 && it.h <= tallest * 0.5 && Math.abs(o.w - it.w) <= o.w * 0.15 && !riders.includes(o));
        if (host) riders.push(it);
      }
      for (const it of group) {
        if (riders.includes(it)) continue;
        const c = cell(it); hosts.set(it, c); cells.push(c);
      }
      for (const it of riders) {
        const hostItem = group.find((o) => hosts.has(o) && o.h >= it.h * 2 && Math.abs(o.w - it.w) <= o.w * 0.15)!;
        const c = hosts.get(hostItem)!;
        const w = Math.max(c.w, it.w);
        for (const part of c.parts) { part.dy += it.h + G; part.dx += (w - c.w) / 2; }
        c.parts.push({ it, dx: (w - it.w) / 2, dy: 0 });
        c.w = w; c.h += it.h + G;
      }
      grouped.set(k, { cells, stacked: riders.length > 0 });
    }
    const total = Math.max(...ranks.map((k) => cellsWidth(grouped.get(k)!.cells)));
    const widths = [...new Set([Math.max(ADDON_ROW_MAX, widest), Math.max(widest, Math.min(total, 480)), Math.max(widest, Math.min(total, 320)), widest, Math.max(widest, total), ...(target ? [Math.max(widest, target.width - E * 2)] : [])])];
    for (const W of widths) {
      const rows: SRow[] = [];
      for (const k of ranks) {
        const g = grouped.get(k)!;
        for (const line of breakCells(g.cells, W)) rows.push({ cells: line, valign: g.stacked ? 'bottom' : 'center', left: false });
      }
      variants.push(rows);
    }
  }
  const fitted: Build[] = [];
  for (const rows of variants) {
    const live = rows.filter((r) => r.cells.length > 0);
    if (live.length === 0) continue;
    const W = Math.max(...live.map((r) => cellsWidth(r.cells)));
    const pos = new Map<string, { x: number; y: number }>();
    let y = 0;
    for (const r of live) {
      const h = Math.max(...r.cells.map((c) => c.h));
      let x = r.left ? 0 : (W - cellsWidth(r.cells)) / 2;
      for (const c of r.cells) {
        const cy = y + (r.valign === 'top' ? 0 : r.valign === 'bottom' ? h - c.h : (h - c.h) / 2);
        for (const part of c.parts) pos.set(part.it.m.id, { x: snap(x + part.dx), y: snap(cy + part.dy) });
        x += c.w + G;
      }
      y += h + G;
    }
    fitted.push(fitChassisRaw({ ...build, modules: build.modules.map((m) => ({ ...m, ...(pos.get(m.id) ?? {}) })) }, true, E, G * 2));
  }
  return pickFitted(fitted, target, build.base === 'addon');
}

interface Size { width: number; depth: number }
const growthOf = (b: Build, t: Size): number => Math.max(b.chassis.width / t.width, b.chassis.depth / t.depth);
const overflowOf = (b: Build, t: Size): number => Math.max(0, b.chassis.width - t.width) + Math.max(0, b.chassis.depth - t.depth);
/** true when two parts of a build overlap (snapping at a dense gap can close a gap completely) */
function hasOverlap(b: Build): boolean {
  const rects = resolveBuild(b).modules.map((m) => m.bounds);
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) {
    const a = rects[i]; const c = rects[j];
    if (a.x < c.x + c.w - 0.01 && a.x + a.w > c.x + 0.01 && a.y < c.y + c.h - 0.01 && a.y + a.h > c.y + 0.01) return true;
  }
  return false;
}
/**
 * The arrangement to use out of several fitted candidates (in order of preference).
 * With a target: the first that fits inside it, else the one that passes it least. Without: the first inside
 * SIZE_LIMITS, or (byArea) the one with the smallest body, long thin bodies counted as larger.
 */
function pickFitted(cands: Build[], target: Size | undefined, byArea = false): Build | null {
  const ok = cands.filter((b) => !overLimits(b.chassis) && !hasOverlap(b));
  if (ok.length === 0) return null;
  if (target) {
    const fits = ok.find((b) => overflowOf(b, target) < 0.01);
    if (fits) return fits;
    // nothing fits: the one that grows the body least in proportion (so a wide unit stays wide)
    const growth = (b: Build): number => Math.max(b.chassis.width / target.width, b.chassis.depth / target.depth);
    let best = ok[0];
    for (const b of ok) if (growth(b) < growth(best) - 0.001) best = b;
    return best;
  }
  if (!byArea) return ok[0];
  const cost = (b: Build): number => {
    const { width, depth } = b.chassis;
    const aspect = Math.max(width / depth, depth / width);
    // add-on units are landscape or square on the desk: a body deeper than wide counts as a third larger
    return width * depth * (1 + Math.max(0, aspect - 2.4) * 0.5) * (width > TRANSPORT_WIDTH ? 1.5 : 1) * (depth > width * 1.1 ? 1.35 : 1);
  };
  let best = ok[0];
  for (const b of ok) if (cost(b) < cost(best) * 0.97) best = b;
  return best;
}

/** Last resort for any mix of parts on any base: plain shelves, tallest parts first, at the narrowest width that fits. */
function arrangeShelf(build: Build, target?: Size): Build | null {
  if (build.modules.length === 0) return build;
  const items = build.modules.map((m, i) => ({ it: measure(build, m), i })).sort((a, b) => b.it.h - a.it.h || a.i - b.i).map((x) => x.it);
  const widest = Math.max(...items.map((i) => i.w));
  const fitted: Build[] = [];
  for (const W of [640, 800, 1000, 1200, 1400, SIZE_LIMITS.width[1] - E * 2]) {
    const pos = new Map<string, { x: number; y: number }>();
    let y = 0;
    for (const line of breakLines(items, Math.max(W, widest))) {
      const h = Math.max(...line.map((i) => i.h));
      let x = 0;
      for (const it of line) { pos.set(it.m.id, { x: snap(x), y: snap(y + h - it.h) }); x += it.w + G; }
      y += h + G;
    }
    fitted.push(fitChassisRaw({ ...build, modules: build.modules.map((m) => ({ ...m, ...(pos.get(m.id) ?? {}) })) }, true, E, G * 2));
  }
  return pickFitted(fitted, target);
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
export function autoArrange(build: Build, opts: ArrangeOpts = {}): Build {
  return tryArrange(build, opts) ?? build;
}

/**
 * autoArrange, or null when nothing fits inside SIZE_LIMITS. Every part type is arrangeable on every base: when the
 * conventional layout does not fit, plain shelves are used.
 * opts: spacing (set on every part first), gap and edge (a dense arrange), target (see arrangeToTarget; the build it
 * returns is used whether or not the target was hit).
 */
export function tryArrange(build: Build, opts: ArrangeOpts = {}): Build | null {
  // the faceplate is arranged on its own; front and rear parts are then laid along their wall (see joinFaces)
  return faced(build, (top) => arrangeTop(top, opts), true);
}
/** a body with no sockets: what a block of the faceplate is arranged with (the sockets belong to the whole body) */
const NO_SOCKETS: Build['system'] = {
  mode: 'controller', audio: 'none', power: 'usb-bus', masterOut: [], boothOut: false, headphones: [], micInputs: 0, lineInputs: 0,
  phonoInputs: 0, mediaSlots: 0, link: false, usbPorts: 0, midiPorts: 0, software: [],
};

/**
 * R5-3: auto arrange for a body with panels side by side (deck | mixer | deck, each the full depth): each panel's
 * parts are arranged on their own, as a block the width of what they need, and the blocks are set side by side in
 * the same order, so every part stays on its own panel and the panels follow their parts. A panel inside another one
 * (a recessed fader panel) is rebuilt around its parts. null when the panels are not side by side columns, when a
 * column cannot be arranged, or when a part would end up on another panel: the caller then arranges the usual way.
 */
export function arrangeInSections(build: Build, opts: { keep?: boolean } = {}): Build | null {
  const keep = !!opts.keep;
  const secs = sectionsOf(build.chassis);
  if (secs.length < 2) return null;
  const { width: W, depth: D } = build.chassis;
  const cols = secs.filter((c) => c.y <= 0.5 && c.y + c.h >= D - 0.5).sort((a, c) => a.x - c.x);
  if (cols.length < 2 || cols[0].x > 0.5 || cols[cols.length - 1].x + cols[cols.length - 1].w < W - 0.5) return null;
  for (let i = 1; i < cols.length; i++) if (Math.abs(cols[i].x - (cols[i - 1].x + cols[i - 1].w)) > 0.5) return null;
  const sectionOf = (b: Build, x: number, y: number): ChassisSection | null => {
    const list = sectionsOf(b.chassis);
    for (let i = list.length - 1; i >= 0; i--) { const c = list[i]; if (x >= c.x && x < c.x + c.w && y >= c.y && y < c.y + c.h) return c; }
    return null;
  };
  return faced(build, (top) => {
    const r = resolveBuild(top);
    const colOf = (cx: number): number => cols.findIndex((c) => cx >= c.x && cx < c.x + c.w);
    // per column: blocks of parts, one for the column's own parts and one per panel inside it, front to back as they were
    const blocks: Array<Map<ChassisSection | null, { parts: PlacedModule[]; cy: number }>> = cols.map(() => new Map());
    for (const m of r.modules) {
      const cx = m.bounds.x + m.bounds.w / 2; const cy = m.bounds.y + m.bounds.h / 2;
      const k = colOf(cx);
      if (k < 0) return null;
      const own = sectionOf(top, cx, cy);
      const key = own && !cols.includes(own) ? own : null;
      const blk = blocks[k].get(key) ?? { parts: [], cy: 0 };
      blk.parts.push(m.placed); blk.cy += cy;
      blocks[k].set(key, blk);
    }
    let x = 0; let depth = 0;
    const placed: PlacedModule[] = [];
    const colBoxes: Array<{ x: number; w: number }> = [];
    const nestedBox = new Map<ChassisSection, { y: number; h: number; k: number }>();
    for (let k = 0; k < cols.length; k++) {
      const c = cols[k];
      const list = [...blocks[k].entries()].map(([sec, v]) => ({ sec, parts: v.parts, cy: v.cy / v.parts.length })).sort((a, z) => a.cy - z.cy);
      if (list.length === 0) { colBoxes.push({ x, w: c.w }); x += c.w; continue; }
      let y = 0; let w = 2 * EDGE_MARGIN;
      const laidBlocks: Array<{ sec: ChassisSection | null; laid: Build; y: number }> = [];
      // each block aims at the size its panel had: a panel inside the column its own height, the rest what is left
      const inner = list.reduce((sum, blk) => sum + (blk.sec ? blk.sec.h : 0), 0);
      // keep: the blocks must fill the column exactly (they share the edge margin between them, so the column's own
      // block gets those margins back), on whole grid steps so a fitted block never ends wider than its panel
      const down = (v: number): number => Math.floor(v / GRID + 0.001) * GRID;
      for (const blk of list) {
        const want = blk.sec ? blk.sec.h : D - inner + (keep ? EDGE_MARGIN * (list.length - 1) : 0);
        const target = keep
          ? { width: down(c.w), depth: Math.max(2 * EDGE_MARGIN + GRID, down(want)) }
          : { width: c.w, depth: Math.max(2 * EDGE_MARGIN + GRID, want) };
        // a block of the faceplate: the sockets belong to the whole body, not to the block
        const sub: Build = { ...top, system: NO_SOCKETS, chassis: { ...top.chassis, ...target, sections: undefined }, modules: blk.parts.map((m) => ({ ...m, x: m.x - c.x, y: m.y })) };
        let laid: Build | null;
        if (keep) {
          // the parts keep their own spacing and the block must land inside its panel, or this is not the way
          const res = arrangeToTarget(sub, target, { asIs: true });
          if (!res.hit) return null;
          laid = res.build;
        } else laid = arrangeTop(sub, { target }) ?? arrangeTop(sub, {});
        if (!laid) return null;
        laidBlocks.push({ sec: blk.sec, laid, y });
        w = Math.max(w, laid.chassis.width);
        // blocks share the edge margin between them
        y += laid.chassis.depth - (blk === list[list.length - 1] ? 0 : EDGE_MARGIN);
      }
      // keep: every column stays where it was, its blocks centred across it on the grid
      const x0 = keep ? c.x + snap((c.w - w) / 2) : x;
      if (keep && (x0 < c.x - 0.01 || x0 + w > c.x + c.w + 0.01 || y > D + 0.01)) return null;
      for (const lb of laidBlocks) {
        for (const m of lb.laid.modules) placed.push({ ...m, x: m.x + x0, y: m.y + lb.y });
        if (lb.sec) nestedBox.set(lb.sec, { y: lb.y, h: lb.laid.chassis.depth, k });
      }
      colBoxes.push(keep ? { x: c.x, w: c.w } : { x, w });
      depth = Math.max(depth, y);
      x += keep ? c.w : w;
    }
    const width = keep ? W : Math.ceil(x / GRID - 0.001) * GRID;
    depth = keep ? D : Math.ceil(Math.max(depth, 2 * EDGE_MARGIN) / GRID - 0.001) * GRID;
    if (width > SIZE_LIMITS.width[1] || depth > SIZE_LIMITS.depth[1]) return null;
    const last = colBoxes.length - 1;
    const colSecs = new Map(cols.map((c, k) => [c, keep ? c : { ...c, x: cents(colBoxes[k].x), y: 0, w: cents(k === last ? width - colBoxes[k].x : colBoxes[k].w), h: depth }]));
    const sections = secs.map((c) => {
      const col = colSecs.get(c);
      if (col) return col;
      const nb = nestedBox.get(c);
      if (!nb) return c;
      const home = colSecs.get(cols[nb.k])!;
      // a panel that reached the front edge still does
      const h = c.y + c.h >= D - 0.5 ? depth - nb.y : nb.h;
      // keep: a panel inside a column keeps its own width and place across it
      if (keep) return { ...c, y: cents(nb.y), h: cents(h) };
      return { ...c, x: home.x, y: cents(nb.y), w: home.w, h: cents(h) };
    });
    const next: Build = { ...top, chassis: { ...top.chassis, width, depth, sections }, modules: placed };
    // every part on its own panel, or this is not the right arrangement
    const at = new Map(resolveBuild(next).modules.map((m) => [m.placed.id, m.bounds]));
    for (const m of r.modules) {
      const was = sectionOf(top, m.bounds.x + m.bounds.w / 2, m.bounds.y + m.bounds.h / 2);
      const b = at.get(m.placed.id);
      if (!b) return null;
      if ((was?.id ?? null) !== (sectionOf(next, b.x + b.w / 2, b.y + b.h / 2)?.id ?? null)) return null;
    }
    return next;
  }, true);
}

/**
 * Round 10: true when every faceplate part is on the body and no two parts' controls collide (keys tucked into the
 * corners beside a round platter are fine, as on real gear), and every wall part is inside its wall. Such a layout
 * fits its body: auto-arrange then keeps the body (`arrangeKeepingBody`).
 */
export function layoutFits(build: Build, collide: (a: ResolvedBuild['modules'][number], b: ResolvedBuild['modules'][number]) => boolean): boolean {
  const r = resolveBuild(build);
  const { width, depth } = build.chassis;
  const eps = 0.5;
  for (let i = 0; i < r.modules.length; i++) {
    const m = r.modules[i]; const a = m.bounds;
    if (m.face === 'top') {
      if (a.x < -eps || a.y < -eps || a.x + a.w > width + eps || a.y + a.h > depth + eps) return false;
    } else {
      const wall = wallSize(build.chassis, m.face);
      if (a.x < wall.x0 - eps || a.y < wall.y0 - eps || a.x + a.w > wall.x0 + wall.width + eps || a.y + a.h > wall.y0 + wall.height + eps) return false;
    }
    for (let j = i + 1; j < r.modules.length; j++) {
      const o = r.modules[j];
      if (o.face !== m.face) continue;
      const c = o.bounds;
      const w = Math.min(a.x + a.w, c.x + c.w) - Math.max(a.x, c.x);
      const h = Math.min(a.y + a.h, c.y + c.h) - Math.max(a.y, c.y);
      if (!(w > 0.01 && h > 0.01)) continue;
      if (m.face !== 'top' || collide(m, o)) return false;
    }
  }
  return true;
}

/**
 * Round 10: auto arrange INSIDE the body it has (a real unit's published size, or a size the person chose), with the
 * parts' own spacing. First each side-by-side panel on its own at its own size (the panels stay exactly where they
 * are), then the whole faceplate at the body's size (the panels then follow their parts, see withScaledSections).
 * null when neither fits: the caller keeps a layout that already fits, or grows the body and says so.
 */
export function arrangeKeepingBody(build: Build): Build | null {
  const size = { width: build.chassis.width, depth: build.chassis.depth };
  const inSections = arrangeInSections(build, { keep: true });
  if (inSections && inSections.chassis.width === size.width && inSections.chassis.depth === size.depth) return inSections;
  const whole = arrangeToTarget(build, size, { asIs: true });
  if (!whole.hit) return null;
  let b = whole.build;
  // the target is met on whole grid steps: put the exact body back (the layout was centred inside it)
  if (b.chassis.width !== size.width || b.chassis.depth !== size.depth) b = { ...b, chassis: { ...b.chassis, width: size.width, depth: size.depth } };
  if (sectionsOf(build.chassis).length === 0) return b;
  // panels must follow their parts (R5-3): when one part would land on another panel, this is not the way
  const next = withScaledSections(build, b);
  const panelOf = (x: Build, m: { bounds: { x: number; y: number; w: number; h: number } }): string | null => {
    const list = sectionsOf(x.chassis); const cx = m.bounds.x + m.bounds.w / 2; const cy = m.bounds.y + m.bounds.h / 2;
    for (let i = list.length - 1; i >= 0; i--) { const c = list[i]; if (cx >= c.x && cx < c.x + c.w && cy >= c.y && cy < c.y + c.h) return c.id; }
    return null;
  };
  const was = new Map(resolveBuild(build).modules.filter((m) => m.face === 'top').map((m) => [m.placed.id, panelOf(build, m)]));
  for (const m of resolveBuild(next).modules) if (m.face === 'top' && was.get(m.placed.id) !== panelOf(next, m)) return null;
  return next;
}

function arrangeTop(build: Build, opts: ArrangeOpts): Build | null {
  if (opts.target) return arrangeToTarget(build, opts.target, opts).build;
  const b = opts.spacing ? withSpacingAll(build, opts.spacing) : build;
  const first = arrangeWith(b, opts.gap ?? MODULE_GAP, opts.edge ?? EDGE_MARGIN);
  if (opts.gap !== undefined || opts.edge !== undefined || !isDense(b) || !first) return first;
  // a real-gear layout (started from a real unit, or with compact or tight parts) is tidied at real-gear gaps when
  // the usual gaps would make its body grow: the densest arrangement that keeps the body, else the smallest growth
  const body: Size = { width: Math.ceil(b.chassis.width / GRID - 0.001) * GRID, depth: Math.ceil(b.chassis.depth / GRID - 0.001) * GRID };
  let best = first;
  for (const [gap, edge] of [[4, 8], [2, 6], [2, 4]]) {
    if (overflowOf(best, body) < 0.01) break;
    const next = arrangeWith(b, gap, edge, body);
    if (next && growthOf(next, body) < growthOf(best, body) - 0.001) best = next;
  }
  return best;
}

/** true for a build laid out at real-gear density: it started from a real unit, or has compact or tight parts */
const isDense = (b: Build): boolean => b.inspiredBy !== undefined || b.modules.some((m) => m.params.spacing === 'compact' || m.params.spacing === 'tight');

function arrangeWith(build: Build, gap: number, edge: number, target?: Size): Build | null {
  const g0 = G; const e0 = E;
  G = Math.max(0, gap); E = Math.max(0, edge);
  try {
    const main = arrangeCore(build, target);
    if (main && (!target || overflowOf(main, target) < 0.01)) return main;
    const shelf = arrangeShelf(build, target);
    if (!main) return shelf;
    return shelf && target && growthOf(shelf, target) < growthOf(main, target) - 0.001 ? shelf : main;
  } finally { G = g0; E = e0; }
}

/** What arrangeToTarget did. */
export interface TargetResult {
  build: Build;
  /** true when every part fits inside the requested body: the body is then exactly the requested size */
  hit: boolean;
  /** the spacing set on the parts ('asis' = the parts kept the spacing they had) */
  spacing: Spacing | 'asis';
  gap: number;
  edge: number;
  width: number;
  depth: number;
}

/** the tries of arrangeToTarget, least dense first: [spacing, gap, edge] */
const TARGET_STEPS: Array<[Spacing | 'asis', number, number]> = [
  ['asis', 6, 10], ['asis', 4, 8], ['asis', 2, 6], ['compact', 4, 8], ['compact', 2, 6], ['compact', 2, 4], ['compact', 2, 2], ['tight', 2, 6], ['tight', 2, 4], ['tight', 2, 2],
];

/**
 * Arrange into a body of a given size (a real unit's published width and depth).
 * Tries, least dense first: the parts as they are with gaps 6, 4, 2, then every part compact, then tight; for each,
 * every deck wrap and the plain shelf layout. The first that fits wins: the body becomes exactly the target and the
 * layout is centred in it. When nothing fits, `hit` is false and the smallest arrangement found is returned in a body
 * that is the target grown just enough. opts.spacing = start at that spacing; opts.gap / opts.edge = try only those.
 */
export function arrangeToTarget(build: Build, target: { width: number; depth: number }, opts: ArrangeOpts = {}): TargetResult {
  const res = arrangeToTargetTop(topOnly(build), target, opts);
  const joined = faced(build, () => res.build, true) ?? build;
  return joined === res.build ? res : { ...res, build: joined, width: joined.chassis.width, depth: joined.chassis.depth };
}
function arrangeToTargetTop(build: Build, target: { width: number; depth: number }, opts: ArrangeOpts = {}): TargetResult {
  const want: Size = { width: clamp(target.width, SIZE_LIMITS.width[0], SIZE_LIMITS.width[1]), depth: clamp(target.depth, SIZE_LIMITS.depth[0], SIZE_LIMITS.depth[1]) };
  // fitted bodies end on even millimetres: a 361.4 mm target is met by a 362 mm fit (the edge margin gives the 0.6 mm)
  const size: Size = { width: Math.ceil(want.width / GRID - 0.001) * GRID, depth: Math.ceil(want.depth / GRID - 0.001) * GRID };
  const order: Spacing[] = ['roomy', 'standard', 'compact', 'tight'];
  let steps = TARGET_STEPS;
  if (opts.spacing) {
    const from = order.indexOf(opts.spacing);
    steps = [[opts.spacing, 6, 10], [opts.spacing, 4, 8], [opts.spacing, 2, 6], [opts.spacing, 2, 4], ...TARGET_STEPS.filter(([s]) => s !== 'asis' && order.indexOf(s as Spacing) > from)];
  }
  if (opts.asIs) steps = steps.filter(([sp]) => sp === 'asis');
  if (opts.gap !== undefined || opts.edge !== undefined) {
    const seen = new Set<string>();
    steps = steps.map(([s, g, e]): [Spacing | 'asis', number, number] => [s, opts.gap ?? g, opts.edge ?? e]).filter(([s, g, e]) => { const k = `${s}|${g}|${e}`; if (seen.has(k)) return false; seen.add(k); return true; });
  }
  let best: TargetResult | null = null;
  for (const [spacing, gap, edge] of steps) {
    const b = arrangeWith(spacing === 'asis' ? build : withSpacingAll(build, spacing), gap, edge, size);
    if (!b) continue;
    const over = overflowOf(b, size);
    const res: TargetResult = { build: b, hit: over < 0.01, spacing, gap, edge, width: b.chassis.width, depth: b.chassis.depth };
    if (res.hit) { best = res; break; }
    if (!best || growthOf(b, size) < growthOf(best.build, size) - 0.001) best = res;
  }
  if (!best) return { build, hit: false, spacing: 'asis', gap: MODULE_GAP, edge: EDGE_MARGIN, width: build.chassis.width, depth: build.chassis.depth };
  // centre the layout in the requested body (grown where it did not fit), on the grid
  const b = best.build;
  const width = best.hit ? want.width : Math.max(want.width, b.chassis.width); const depth = best.hit ? want.depth : Math.max(want.depth, b.chassis.depth);
  const rects = resolveBuild(b).modules.map((m) => m.bounds);
  const shift = (lo: number, hi: number, room: number): number => {
    if (rects.length === 0) return 0;
    const d = Math.round(((room - (hi - lo)) / 2 - lo) / GRID) * GRID;
    // never past the far edge (an odd target leaves under a millimetre less than the fit had)
    return hi + d > room ? d - GRID : d;
  };
  const dx = shift(Math.min(...rects.map((r) => r.x)), Math.max(...rects.map((r) => r.x + r.w)), width);
  const dy = shift(Math.min(...rects.map((r) => r.y)), Math.max(...rects.map((r) => r.y + r.h)), depth);
  const centred: Build = {
    ...b,
    chassis: { ...b.chassis, width, depth },
    modules: dx || dy ? b.modules.map((m) => ({ ...m, x: m.x + dx, y: m.y + dy })) : b.modules,
    engravings: dx || dy ? (b.engravings ?? []).map((e) => (onTopSurface(e) ? { ...e, x: e.x + dx, y: e.y + dy } : e)) : b.engravings,
  };
  return { ...best, build: centred, width, depth };
}

function arrangeCore(build: Build, target?: Size): Build | null {
  if (build.base === 'turntable' || build.base === 'addon') return arrangeSimple(build, target);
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
  // generic banks get their own rows across the whole unit (behind everything), not a column inside the mixer
  const bankItems = center.filter((i) => BANK_TYPES.has(i.m.type)).sort((a, b) => (ADDON_RANK[a.m.type] ?? 3) - (ADDON_RANK[b.m.type] ?? 3));
  if (bankItems.length > 0 && bankItems.length < center.length + deckItems.size) center = center.filter((i) => !BANK_TYPES.has(i.m.type));
  else bankItems.length = 0;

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

  const layCenter = (items: Item[], inline: Item[] = [], minW = 0): Laid => {
    const rows = [row(true, 'bottom'), row(true, 'center'), row(false, 'bottom'), row(false, 'center'), row(true, 'center'), row(false, 'bottom')];
    rows[5].items.push(...inline);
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
    return layZone(rows, CENTER_ZONE_MAX, minW);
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
  const ZONE_GAP = G * 2;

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
      const bankH = liveRows === 0 ? 0 : slots.reduce((s, v) => s + v, 0) + G * (liveRows - 1);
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
    if (bankItems.length > 0) {
      const W = Math.max(maxX - minX, ...bankItems.map((i) => i.w));
      const mid = (minX + maxX) / 2;
      const lines = breakLines(bankItems, W);
      let top = minY;
      for (let k = lines.length - 1; k >= 0; k--) {
        const line = lines[k];
        const lh = Math.max(...line.map((i) => i.h));
        top -= lh + (top < 0 || pos.size > 0 ? ZONE_GAP : 0);
        let x = mid - rowWidth(line) / 2;
        for (const it of line) { pos.set(it.m.id, { x, y: top + (lh - it.h) / 2 }); x += it.w + G; }
        minX = Math.min(minX, mid - rowWidth(line) / 2); maxX = Math.max(maxX, mid + rowWidth(line) / 2);
      }
      minY = top;
    }
    return { pos, w: maxX - minX + E * 2, h: -minY + E * 2 };
  };

  // one row of decks unless that passes the transport width: then the outer decks go to a second (third) row behind
  const N = Math.max(1, leftAll.length, rightAll.length);
  const options: number[][] = N <= 1 ? [[1]] : N === 2 ? [[2], [1, 1]] : [[N], [N - 1, 1], [1, N - 1], [1, 1, N - 2]];
  const cands: Array<{ c: ReturnType<typeof compose>; cost: number }> = [];
  let n = 0;
  for (const laid of [wideDecks, compactDecks]) {
    for (const counts of options) {
      const c = compose(counts, laid);
      // round 12 (R10-5): decks stacked in rows make a deep board, worse than a wide one (no real four-deck
      // controller is 66 cm deep: four separate jogs sit in one row), so their depth past the limit counts three times
      const cost = Math.max(0, c.w - TRANSPORT_WIDTH) / TRANSPORT_WIDTH + (counts.length > 1 ? 3 : 1) * Math.max(0, c.h - TRANSPORT_DEPTH) / TRANSPORT_DEPTH
        + (c.w > SIZE_LIMITS.width[1] ? 10 : 0) + (c.h > SIZE_LIMITS.depth[1] ? 10 : 0) + n * 0.001;
      cands.push({ c, cost });
      n += 1;
    }
  }
  // a mixer whose decks are only pads and buttons (a battle mixer): the deck parts sit in a row inside the mixer
  // itself, between the channel strips and the crossfader. Used when the side-by-side layout is too wide.
  const bigDeckPart = new Set(['jog', 'platter', 'tonearm', 'deck-display']);
  if (build.base === 'mixer' && decks.length > 0 && bankItems.length === 0 && ![...deckItems.values()].flat().some((i) => bigDeckPart.has(i.m.type))) {
    const inline = decks.flatMap((d) => deckItems.get(d)!);
    const laid = layCenter(center, inline, target ? target.width - E * 2 : 0);
    // rows back to front: screen, browse and effects, strips, deck parts, crossfader, the rest
    const order = [0, 1, 2, 5, 3, 4];
    const z: Laid = { w: laid.w, rows: order.map((k) => laid.rows[k]) };
    const placed = placeZone(z, z.rows.map((r) => r.h), false);
    const c = { pos: placed.at, w: placed.w + E * 2, h: placed.h + E * 2 };
    const cost = Math.max(0, c.w - TRANSPORT_WIDTH) / TRANSPORT_WIDTH + Math.max(0, c.h - TRANSPORT_DEPTH) / TRANSPORT_DEPTH
      + (c.w > SIZE_LIMITS.width[1] ? 10 : 0) + (c.h > SIZE_LIMITS.depth[1] ? 10 : 0) + n * 0.001;
    cands.push({ c, cost });
  }
  // no decks (a mixer, a controller without decks) and a body size to meet: the loose controls wrap at that width
  if (target && decks.length === 0 && bankItems.length === 0 && center.length > 0) {
    const laid = layCenter(center, [], target.width - E * 2);
    const placed = placeZone(laid, laid.rows.map((r) => r.h), false);
    cands.push({ c: { pos: placed.at, w: placed.w + E * 2, h: placed.h + E * 2 }, cost: 0 });
  }
  cands.sort((a, b) => a.cost - b.cost);
  // the cheapest arrangement that fits in the largest body (with a target: the one that fits it, or passes it least);
  // none fits = null (the caller falls back to shelves)
  const fitted = cands.map(({ c }) => {
    const modules = build.modules.map((m) => {
      const p = c.pos.get(m.id);
      return p ? { ...m, x: snap(p.x), y: snap(p.y) } : m;
    });
    return fitChassisRaw({ ...build, modules }, true, E, G * 2);
  });
  return pickFitted(fitted, target);
}

/* ------------------------------------------------------------------ */
/* Layout from position hints (a real unit's arrangement)               */
/* ------------------------------------------------------------------ */

/** A normalised position on the faceplate: x 0 = left edge, 1 = right edge; y 0 = back edge, 1 = front edge. */
export interface Hint { x: number; y: number }
export interface HintOpts {
  /** gap kept between parts, mm (default 2; never solved below the 2 mm grid) */
  gap?: number;
  /** margin kept to the body edge, mm (default 4) */
  edge?: number;
  /** set this spacing on every part first */
  spacing?: Spacing;
  /** true = never change a part's spacing: report fit = false instead */
  keepSpacing?: boolean;
}
export interface HintResult {
  build: Build;
  /** the largest distance any part ended from where its hint (or, without a hint, its old place) put it, mm */
  moved: number;
  /** how many parts were stepped down to a denser spacing to make everything fit */
  spacingChanged: number;
  /** true = no overlaps and every part inside the body */
  fit: boolean;
  /**
   * how the result was reached: 'hints' = every part is at or near its hint; 'arranged' = the hints could not be
   * honoured in this body, so the parts were auto-arranged inside it; 'kept' = the layout the build came with;
   * 'failed' = nothing fits (fit is false)
   */
  how: 'hints' | 'arranged' | 'kept' | 'failed';
}

/**
 * Place parts where a real unit has them. The body size is fixed.
 * `hints` maps a module id (or its index in build.modules, also as an array) to the CENTRE of that part, normalised.
 * Parts without a hint keep their place. Every part goes to its hint, then overlaps and edge overflow are resolved
 * with small moves: two parts that collide are pushed apart along the axis that needs the smaller move, and keep the
 * left-to-right or back-to-front order their hints have (so a deck's parts stay together as the hints have them).
 * Positions end on the 2 mm grid. When it cannot fit, the parts with the largest overflow step down to 'compact',
 * then 'tight'. If hints still cannot be honoured the parts are auto-arranged inside the body (compact, then tight),
 * and only when that fails too is fit = false. Deterministic: the same input always gives the same result.
 */
export function layoutFromHints(
  build: Build, hints: Record<string, Hint | undefined> | Array<Hint | undefined | null>, opts: HintOpts = {},
): HintResult {
  const gap = Math.max(0, opts.gap ?? 2);
  const edge = Math.max(0, opts.edge ?? 4);
  const sg = Math.max(gap, GRID);
  const W = build.chassis.width; const D = build.chassis.depth;
  const start = opts.spacing ? withSpacingAll(build, opts.spacing).modules : build.modules;
  const n = start.length;
  if (n === 0) return { build, moved: 0, spacingChanged: 0, fit: true, how: 'hints' };
  const hintOf = (m: PlacedModule, i: number): Hint | undefined => {
    const h = Array.isArray(hints) ? hints[i] : (hints[m.id] ?? hints[String(i)]);
    return h && Number.isFinite(h.x) && Number.isFinite(h.y) ? h : undefined;
  };
  const sizeOf = (mods: PlacedModule[]): Item[] => mods.map((m) => measure(build, m));
  const first = sizeOf(build.modules);
  // where every part wants its centre, mm: fixed for the whole run
  const centre = build.modules.map((m, i) => {
    const h = hintOf(m, i);
    return h ? { x: clamp(h.x, 0, 1) * W, y: clamp(h.y, 0, 1) * D } : { x: m.x + first[i].w / 2, y: m.y + first[i].h / 2 };
  });
  const before = (a: number, b: number, axis: 'x' | 'y'): boolean => (centre[a][axis] !== centre[b][axis] ? centre[a][axis] < centre[b][axis] : a < b);

  const solve = (mods: PlacedModule[]): { pos: Array<{ x: number; y: number }>; bad: number[]; ok: boolean; items: Item[] } => {
    const items = sizeOf(mods);
    const w = items.map((i) => i.w); const h = items.map((i) => i.h);
    const lo = Math.ceil(edge / GRID) * GRID;
    const hiX = w.map((v) => Math.max(lo, Math.floor((W - edge - v) / GRID) * GRID));
    const hiY = h.map((v) => Math.max(lo, Math.floor((D - edge - v) / GRID) * GRID));
    const tx = w.map((v, i) => clamp(centre[i].x - v / 2, lo, hiX[i]));
    const ty = h.map((v, i) => clamp(centre[i].y - v / 2, lo, hiY[i]));
    const x = [...tx]; const y = [...ty];
    const consX: Array<[number, number]> = []; const consY: Array<[number, number]> = [];
    const axisOf = new Map<number, 'x' | 'y' | 'fx' | 'fy'>();
    const relax = (pos: number[], target: number[], cons: Array<[number, number]>, size: number[], hi: number[]): void => {
      for (let i = 0; i < pos.length; i++) pos[i] = target[i];
      for (let it = 0; it < 400; it++) {
        let worst = 0;
        for (const [a, b] of cons) {
          const need = pos[a] + size[a] + sg - pos[b];
          if (need <= 0.001) continue;
          worst = Math.max(worst, need);
          const roomA = pos[a] - lo; const roomB = hi[b] - pos[b];
          let da = need / 2; let db = need / 2;
          if (da > roomA) { da = roomA; db = need - da; }
          if (db > roomB) { db = roomB; da = Math.min(roomA, need - db); }
          pos[a] -= da; pos[b] += db;
        }
        if (worst < 0.01) break;
      }
    };
    const hit = (i: number, j: number, g: number): boolean => x[i] < x[j] + w[j] + g && x[i] + w[i] + g > x[j] && y[i] < y[j] + h[j] + g && y[i] + h[i] + g > y[j];
    for (let round = 0; round < 80; round++) {
      let added = false;
      for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
        if (!hit(i, j, sg - 0.05)) continue;
        const key = i * n + j;
        const cur = axisOf.get(key);
        if (cur === 'fx' || cur === 'fy') continue;
        let axis: 'x' | 'y';
        if (!cur) {
          const needX = (w[i] + w[j]) / 2 + sg - Math.abs(centre[i].x - centre[j].x);
          const needY = (h[i] + h[j]) / 2 + sg - Math.abs(centre[i].y - centre[j].y);
          axis = needX <= needY ? 'x' : 'y';
          axisOf.set(key, axis);
        } else {
          // constrained on one axis and still colliding: that row or column is full, so separate them the other way
          const list = cur === 'x' ? consX : consY;
          const at = list.findIndex(([a, b]) => (a === i && b === j) || (a === j && b === i));
          if (at >= 0) list.splice(at, 1);
          axis = cur === 'x' ? 'y' : 'x';
          axisOf.set(key, axis === 'x' ? 'fx' : 'fy');
        }
        (axis === 'x' ? consX : consY).push(before(i, j, axis) ? [i, j] : [j, i]);
        added = true;
      }
      if (!added) break;
      relax(x, tx, consX, w, hiX);
      relax(y, ty, consY, h, hiY);
    }
    for (let i = 0; i < n; i++) { x[i] = clamp(snap(x[i]), lo, hiX[i]); y[i] = clamp(snap(y[i]), lo, hiY[i]); }
    const bad = new Array<number>(n).fill(0);
    for (let i = 0; i < n; i++) {
      bad[i] += Math.max(0, edge - x[i], x[i] + w[i] + edge - W) + Math.max(0, edge - y[i], y[i] + h[i] + edge - D) > 0.01
        ? Math.max(0, x[i] + w[i] + edge - W) + Math.max(0, y[i] + h[i] + edge - D) + Math.max(0, edge - x[i]) + Math.max(0, edge - y[i]) : 0;
      for (let j = i + 1; j < n; j++) {
        if (!hit(i, j, -0.01)) continue;
        const pen = Math.min(Math.min(x[i] + w[i], x[j] + w[j]) - Math.max(x[i], x[j]), Math.min(y[i] + h[i], y[j] + h[j]) - Math.max(y[i], y[j]));
        bad[i] += pen; bad[j] += pen;
      }
    }
    return { pos: x.map((v, i) => ({ x: v, y: y[i] })), bad, ok: bad.every((v) => v < 0.01), items };
  };

  const finish = (mods: PlacedModule[], fit: boolean, how: HintResult['how']): HintResult => {
    const items = sizeOf(mods);
    let moved = 0;
    mods.forEach((m, i) => { moved = Math.max(moved, Math.hypot(m.x + items[i].w / 2 - centre[i].x, m.y + items[i].h / 2 - centre[i].y)); });
    const spacingChanged = mods.filter((m, i) => asSpacing(m.params.spacing) !== asSpacing(start[i].params.spacing)).length;
    return { build: { ...build, modules: mods }, moved: Math.round(moved * 10) / 10, spacingChanged, fit, how };
  };
  const place = (mods: PlacedModule[], pos: Array<{ x: number; y: number }>): PlacedModule[] =>
    mods.map((m, i) => (m.x === pos[i].x && m.y === pos[i].y ? m : { ...m, x: pos[i].x, y: pos[i].y }));

  let cur = start;
  let res = solve(cur);
  if (!res.ok && !opts.keepSpacing) {
    for (let round = 0; round < n * 2 + 2 && !res.ok; round++) {
      const can = (i: number): boolean => denser(asSpacing(cur[i].params.spacing)) !== null && denser(asSpacing(cur[i].params.spacing)) !== 'standard';
      // largest overflow first; when the parts in trouble are already tight, the largest part that still can
      let pick = cur.map((_, i) => i).filter((i) => res.bad[i] > 0.01 && can(i)).sort((a, b) => res.bad[b] - res.bad[a] || a - b);
      if (pick.length > 0) pick = pick.slice(0, Math.max(1, Math.ceil(pick.length / 4)));
      else pick = cur.map((_, i) => i).filter(can).sort((a, b) => res.items[b].w * res.items[b].h - res.items[a].w * res.items[a].h || a - b).slice(0, Math.max(1, Math.ceil(n / 6)));
      if (pick.length === 0) break;
      const set = new Set(pick);
      cur = cur.map((m, i) => (set.has(i) ? { ...m, params: { ...m.params, spacing: denser(asSpacing(m.params.spacing))! } } : m));
      res = solve(cur);
    }
  }
  if (res.ok) return finish(place(cur, res.pos), true, 'hints');
  // the hints cannot be honoured in this body: a conventional arrangement inside it is better than overlaps
  if (!opts.keepSpacing) {
    const packed = arrangeToTarget({ ...build, modules: start }, { width: W, depth: D }, { gap, edge });
    if (packed.hit && packed.build.chassis.width === W && packed.build.chassis.depth === D) return finish(packed.build.modules, true, 'arranged');
  } else {
    const packed = arrangeWith({ ...build, modules: start }, gap, edge, { width: W, depth: D });
    if (packed && packed.chassis.width <= W && packed.chassis.depth <= D) {
      const dx = Math.floor((W - packed.chassis.width) / 2 / GRID) * GRID; const dy = Math.floor((D - packed.chassis.depth) / 2 / GRID) * GRID;
      return finish(packed.modules.map((m) => ({ ...m, x: m.x + dx, y: m.y + dy })), true, 'arranged');
    }
  }
  // the layout the build came with, when that one is sound
  const orig = resolveBuild({ ...build, modules: start }).modules.map((m) => m.bounds);
  const sound = orig.every((b, i) => b.x >= -0.01 && b.y >= -0.01 && b.x + b.w <= W + 0.01 && b.y + b.h <= D + 0.01
    && orig.every((o, j) => j <= i || !(b.x < o.x + o.w - 0.01 && b.x + b.w > o.x + 0.01 && b.y < o.y + o.h - 0.01 && b.y + b.h > o.y + 0.01)));
  if (sound) return finish(start, true, 'kept');
  return finish(place(cur, res.pos), false, 'failed');
}


/* ------------------------------------------------------------------ */
/* Faces and sections (round 7, core/BODY.md)                           */
/* ------------------------------------------------------------------ */

/** the end of a layout report's message when the faceplate panels were scaled with the body */
export const SECTIONS_SCALED = 'Panels resized to match.';

const isTop = (m: PlacedModule): boolean => faceOf(m) === 'top';
const half = (v: number): number => Math.round(v * 2) / 2;
const cents = (v: number): number => Math.round(v * 100) / 100;

/** The build with its faceplate (top) parts only. The same object when it has no front or rear parts. */
export function topOnly(b: Build): Build {
  return b.modules.every(isTop) ? b : { ...b, modules: b.modules.filter(isTop) };
}

/**
 * Section rectangles scaled from one body size to another (each axis by its own factor), 0.01 mm precision.
 * The same array when there is nothing to scale.
 */
export function scaleSections(sections: ChassisSection[] | undefined, from: { width: number; depth: number }, to: { width: number; depth: number }): ChassisSection[] | undefined {
  if (!Array.isArray(sections) || sections.length === 0) return sections;
  if (!(from.width > 0) || !(from.depth > 0) || (from.width === to.width && from.depth === to.depth)) return sections;
  const kx = to.width / from.width; const ky = to.depth / from.depth;
  return sections.map((sec) => ({ ...sec, x: cents(sec.x * kx), y: cents(sec.y * ky), w: cents(sec.w * kx), h: cents(sec.h * ky) }));
}

/**
 * R5-3: `after` with its faceplate panels moved along with their parts. Each panel (section) belongs with the top parts
 * whose centre lies in it in `before` (`sectionAt`). Then:
 *  - a drag or a nudge (one part moved, same body) leaves the panels where they are;
 *  - when every part moved by the same offset (a body resize keeps the layout centred, a body grown at the left or
 *    back edge shifts the board), every panel shifts by that offset;
 *  - after a relayout (parts moved by different amounts) a panel whose parts all moved alike shifts with them, any
 *    other panel is rebuilt around its parts (their bounds plus the margins the panel had around them);
 *  - only panels at the body's edges stretch: one that touched an edge before still reaches it (and the new body's
 *    far edge), so the panels keep filling the faceplate. Panels with no parts shift by the common offset or scale.
 * `origin` (a slider scrub): the build as the scrub began, so scrubbing up and back ends where it started. A chassis
 * passed here is ignored (kept for old callers). The same object when nothing has to change.
 */
export function withScaledSections(before: Build, after: Build, origin?: Build | Chassis): Build {
  if (after === before || after.chassis.sections !== before.chassis.sections) return after;
  // a scrub: from the build as it began (its panels and parts), so the panels are a function of where the parts are now
  const base = origin && 'modules' in origin && Array.isArray(origin.chassis.sections) ? origin : before;
  const secs = base.chassis.sections;
  if (!Array.isArray(secs) || secs.length === 0) return after;
  const next = followSections(base, after);
  return next === secs ? after : { ...after, chassis: { ...after.chassis, sections: next } };
}

const same = (a: number, b: number): boolean => Math.abs(a - b) <= 0.01;

function followSections(before: Build, after: Build): ChassisSection[] {
  const secs = before.chassis.sections!;
  const W0 = before.chassis.width; const D0 = before.chassis.depth;
  const W1 = after.chassis.width; const D1 = after.chassis.depth;
  const prev = new Map(before.modules.filter(isTop).map((m) => [m.id, m]));
  const deltas: Array<{ id: string; dx: number; dy: number }> = [];
  for (const m of after.modules) {
    const p = isTop(m) ? prev.get(m.id) : undefined;
    if (p) deltas.push({ id: m.id, dx: m.x - p.x, dy: m.y - p.y });
  }
  const sized = !same(W0, W1) || !same(D0, D1);
  const moved = deltas.filter((d) => !same(d.dx, 0) || !same(d.dy, 0));
  const rotated = after.modules.some((m) => { const p = prev.get(m.id); return !!p && p.rot !== m.rot; });
  if (!sized && moved.length <= 1 && !rotated) return secs;
  const common = moved.length === 0 ? { dx: 0, dy: 0 }
    : moved.length === deltas.length && moved.every((d) => same(d.dx, moved[0].dx) && same(d.dy, moved[0].dy)) && !rotated ? moved[0] : null;
  type Box = { x: number; y: number; w: number; h: number };
  let boxes: Box[];
  /** after a relayout: the centres of each panel's parts as they are now (for the overlap pass at the end) */
  let centres: Array<Array<{ x: number; y: number }>> | null = null;
  if (common) boxes = secs.map((s) => ({ x: s.x + common.dx, y: s.y + common.dy, w: s.w, h: s.h }));
  else {
    // members of each panel, by the panel their centre lies in before the change
    const rb = resolveBuild(topOnly(before)); const ra = resolveBuild(topOnly(after));
    const at = new Map(ra.modules.map((m) => [m.placed.id, m.bounds]));
    const delta = new Map(deltas.map((d) => [d.id, d]));
    const members: Array<Array<{ was: Box; now: Box; id: string }>> = secs.map(() => []);
    for (const m of rb.modules) {
      const c = { x: m.bounds.x + m.bounds.w / 2, y: m.bounds.y + m.bounds.h / 2 };
      let idx = -1;
      for (let i = secs.length - 1; i >= 0; i--) { const s = secs[i]; if (c.x >= s.x && c.x < s.x + s.w && c.y >= s.y && c.y < s.y + s.h) { idx = i; break; } }
      const now = at.get(m.placed.id);
      if (idx >= 0 && now) members[idx].push({ was: m.bounds, now, id: m.placed.id });
    }
    centres = members.map((list) => list.map((p) => ({ x: p.now.x + p.now.w / 2, y: p.now.y + p.now.h / 2 })));
    // the offset most parts moved by, for panels with no parts
    const tally = new Map<string, number>();
    for (const d of deltas) { const k = `${Math.round(d.dx * 100)},${Math.round(d.dy * 100)}`; tally.set(k, (tally.get(k) ?? 0) + 1); }
    const top = [...tally.entries()].sort((a, b) => b[1] - a[1])[0];
    const usual = top ? { dx: Number(top[0].split(',')[0]) / 100, dy: Number(top[0].split(',')[1]) / 100 } : { dx: 0, dy: 0 };
    boxes = secs.map((s, i) => {
      const list = members[i];
      if (list.length === 0) return { x: s.x + usual.dx, y: s.y + usual.dy, w: s.w, h: s.h };
      const d0 = delta.get(list[0].id) ?? { dx: 0, dy: 0 };
      const alike = list.every((p) => { const d = delta.get(p.id); return !!d && same(d.dx, d0.dx) && same(d.dy, d0.dy) && same(p.was.w, p.now.w) && same(p.was.h, p.now.h); });
      if (alike) return { x: s.x + d0.dx, y: s.y + d0.dy, w: s.w, h: s.h };
      const bb = (k: 'was' | 'now'): Box => {
        const x0 = Math.min(...list.map((p) => p[k].x)); const y0 = Math.min(...list.map((p) => p[k].y));
        const x1 = Math.max(...list.map((p) => p[k].x + p[k].w)); const y1 = Math.max(...list.map((p) => p[k].y + p[k].h));
        return { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
      };
      const was = bb('was'); const now = bb('now');
      const l = Math.max(0, was.x - s.x); const t = Math.max(0, was.y - s.y);
      const r = Math.max(0, s.x + s.w - (was.x + was.w)); const b = Math.max(0, s.y + s.h - (was.y + was.h));
      return { x: now.x - l, y: now.y - t, w: now.w + l + r, h: now.h + t + b };
    });
  }
  const out = secs.map((s, i) => {
    let { x, y, w, h } = boxes[i];
    // only panels at the edges stretch: one that reached an edge still reaches it
    if (s.x <= 0.01) { w += x; x = 0; }
    if (s.y <= 0.01) { h += y; y = 0; }
    if (s.x + s.w >= W0 - 0.01) w = W1 - x;
    if (s.y + s.h >= D0 - 0.01) h = D1 - y;
    // and nothing hangs over the body
    if (x < 0) { w += x; x = 0; }
    if (y < 0) { h += y; y = 0; }
    w = Math.min(w, W1 - x); h = Math.min(h, D1 - y);
    return { x, y, w: Math.max(0, w), h: Math.max(0, h) };
  });
  if (centres) settleOverlaps(out, centres);
  const list = secs.map((s, i) => {
    const b = out[i];
    const n = { ...s, x: cents(b.x), y: cents(b.y), w: cents(b.w), h: cents(b.h) };
    return same(n.x, s.x) && same(n.y, s.y) && same(n.w, s.w) && same(n.h, s.h) ? s : n;
  });
  return list.every((n, i) => n === secs[i]) ? secs : list;
}

/**
 * After a relayout, panels rebuilt around their parts may overlap a part of another panel. Where panels overlap the
 * later one wins (sectionAt), so: a panel that does not hold one of its own parts is grown to hold it, and a later
 * panel that covers another panel's part is cut back on the side that loses least of it and keeps its own parts.
 */
function settleOverlaps(boxes: Array<{ x: number; y: number; w: number; h: number }>, centres: Array<Array<{ x: number; y: number }>>): void {
  const inside = (b: { x: number; y: number; w: number; h: number }, c: { x: number; y: number }): boolean => c.x >= b.x && c.x < b.x + b.w && c.y >= b.y && c.y < b.y + b.h;
  const owner = (c: { x: number; y: number }): number => { for (let i = boxes.length - 1; i >= 0; i--) if (inside(boxes[i], c)) return i; return -1; };
  for (let pass = 0; pass < 4; pass++) {
    let changed = false;
    for (let i = 0; i < boxes.length; i++) {
      for (const c of centres[i]) {
        const k = owner(c);
        if (k === i) continue;
        changed = true;
        if (k > i) {
          // cut the later panel k back so c falls outside it, keeping k's own parts
          const b = boxes[k]; const own = centres[k];
          const cuts: Array<{ x: number; y: number; w: number; h: number }> = [];
          if (own.every((o) => o.x < c.x)) cuts.push({ ...b, w: c.x - b.x });
          if (own.every((o) => o.x > c.x)) cuts.push({ ...b, x: c.x + 0.02, w: b.x + b.w - c.x - 0.02 });
          if (own.every((o) => o.y < c.y)) cuts.push({ ...b, h: c.y - b.y });
          if (own.every((o) => o.y > c.y)) cuts.push({ ...b, y: c.y + 0.02, h: b.y + b.h - c.y - 0.02 });
          const best = cuts.filter((n) => n.w > 0 && n.h > 0).sort((a, z) => z.w * z.h - a.w * a.h)[0];
          if (best) boxes[k] = best;
          else changed = false;
        } else {
          // grow panel i to hold its own part
          const b = boxes[i];
          const x0 = Math.min(b.x, c.x - 0.5); const y0 = Math.min(b.y, c.y - 0.5);
          const x1 = Math.max(b.x + b.w, c.x + 0.5); const y1 = Math.max(b.y + b.h, c.y + 0.5);
          boxes[i] = { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
        }
      }
    }
    if (!changed) break;
  }
}

interface WallPart { m: PlacedModule; w: number; h: number }
function wallParts(b: Build, face: ModuleFace): WallPart[] {
  const mine = b.modules.filter((m) => faceOf(m) === face);
  if (mine.length === 0) return [];
  const size = new Map(resolveBuild({ ...b, modules: mine }).modules.map((m) => [m.placed.id, m.bounds]));
  return mine.filter((m) => size.has(m.id)).map((m) => ({ m, w: size.get(m.id)!.w, h: size.get(m.id)!.h }));
}

/**
 * What the front and rear wall parts need of the body as they stand: `width` = the narrowest body that still holds
 * them side by side where they are (their span plus the wall's end margins), `height` = the lowest shell their
 * tallest part fits on. 0 when there are no wall parts. Fit and auto-arrange never go below `width`.
 */
export function wallNeeds(b: Build): { width: number; height: number } {
  let width = 0; let height = 0;
  for (const face of ['front', 'rear'] as const) {
    const parts = wallParts(b, face);
    if (parts.length === 0) continue;
    const wall = wallSize(b.chassis, face);
    const span = Math.max(...parts.map((p) => p.m.x + p.w)) - Math.min(...parts.map((p) => p.m.x));
    width = Math.max(width, Math.max(span, ...parts.map((p) => p.w)) + 2 * wall.x0);
    // what the wall loses to its margins, tray and raised rear section stays the same when the shell grows
    const lost = wall.fullHeight - wall.height - (wall.fullHeight - (b.chassis.height ?? 0));
    height = Math.max(height, Math.max(...parts.map((p) => p.h)) + lost);
  }
  return { width: Math.ceil(width - 0.001), height: Math.ceil(height - 0.001) };
}

const wallTidy = (parts: WallPart[], wall: { x0: number; y0: number; width: number; height: number }): boolean => {
  for (const p of parts) {
    if (p.m.x < wall.x0 - 0.01 || p.m.x + p.w > wall.x0 + wall.width + 0.01) return false;
    if (p.m.y < wall.y0 - 0.01 || (p.m.y + p.h > wall.y0 + wall.height + 0.01 && p.m.y > wall.y0 + 0.01)) return false;
  }
  for (let i = 0; i < parts.length; i++) for (let j = i + 1; j < parts.length; j++) {
    const a = parts[i]; const c = parts[j];
    if (a.m.x < c.m.x + c.w - 0.01 && a.m.x + a.w > c.m.x + 0.01 && a.m.y < c.m.y + c.h - 0.01 && a.m.y + a.h > c.m.y + 0.01) return false;
  }
  return true;
};

/**
 * Keep every front and rear part on its wall. Parts that already sit inside their wall without overlapping stay
 * exactly where they are. Otherwise: `relay` false = each part is pushed back inside the wall (the group keeps its
 * shape when it fits); `relay` true (auto-arrange) = the parts of that wall are laid in a row, in their left to
 * right order, as close to where they were as the row allows. The body is widened (never past SIZE_LIMITS) when a
 * wall is too short for its parts. Returns the same object when nothing had to move.
 */
export function settleWalls(b: Build, relay = false): Build {
  if (b.modules.every(isTop)) return b;
  let out = b;
  // a body too narrow for its wall parts grows first; the faceplate layout keeps its place in the middle
  const need = Math.min(wallNeedWidth(b, relay), SIZE_LIMITS.width[1]);
  if (need > out.chassis.width + 0.01) {
    const width = Math.ceil(need / GRID) * GRID;
    const dx = snap((width - out.chassis.width) / 2);
    out = withScaledSections(out, {
      ...out, chassis: { ...out.chassis, width },
      modules: out.modules.map((m) => (dx ? { ...m, x: m.x + dx } : m)),
      engravings: (out.engravings ?? []).map((e) => (dx && onTopSurface(e) ? { ...e, x: e.x + dx } : e)),
    });
  }
  const moved = new Map<string, { x: number; y: number }>();
  for (const face of ['front', 'rear'] as const) {
    const parts = wallParts(out, face).sort((a, c) => a.m.x - c.m.x);
    if (parts.length === 0) continue;
    const wall = wallSize(out.chassis, face);
    if (wallTidy(parts, wall)) continue;
    const lo = wall.x0; const hi = wall.x0 + wall.width;
    const xs = parts.map((p) => p.m.x);
    if (relay) {
      const total = parts.reduce((sum, p) => sum + p.w, 0);
      const gap = parts.length > 1 ? Math.max(0, Math.min(MODULE_GAP, Math.floor(((wall.width - total) / (parts.length - 1)) * 2) / 2)) : 0;
      // push right past the neighbour on the left, then back left from the far end
      for (let i = 0; i < parts.length; i++) xs[i] = Math.max(xs[i], i === 0 ? lo : xs[i - 1] + parts[i - 1].w + gap);
      for (let i = parts.length - 1; i >= 0; i--) xs[i] = Math.max(lo, Math.min(xs[i], i === parts.length - 1 ? hi - parts[i].w : xs[i + 1] - gap - parts[i].w));
    } else {
      // slide the whole group back when it fits, then each part on its own
      const min = Math.min(...xs); const max = Math.max(...parts.map((p, i) => xs[i] + p.w));
      const shift = max - min <= wall.width + 0.01 ? Math.max(lo - min, 0) + Math.min(hi - max, 0) : 0;
      for (let i = 0; i < parts.length; i++) xs[i] = Math.max(lo, Math.min(xs[i] + shift, hi - parts[i].w));
    }
    parts.forEach((p, i) => {
      const x = half(xs[i]);
      const y = half(Math.max(wall.y0, Math.min(p.m.y, wall.y0 + wall.height - p.h)));
      if (x !== p.m.x || y !== p.m.y) moved.set(p.m.id, { x, y });
    });
  }
  if (moved.size === 0) return out;
  return { ...out, modules: out.modules.map((m) => (moved.has(m.id) ? { ...m, ...moved.get(m.id)! } : m)) };
}

/** the body width the wall parts need: as they stand, or (relay) side by side in a row when they are not tidy */
function wallNeedWidth(b: Build, relay: boolean): number {
  let width = 0;
  for (const face of ['front', 'rear'] as const) {
    const parts = wallParts(b, face);
    if (parts.length === 0) continue;
    const wall = wallSize(b.chassis, face);
    if (wallTidy(parts, wall)) continue;
    const row = parts.reduce((sum, p) => sum + p.w, 0) + 2 * (parts.length - 1);
    const span = Math.max(...parts.map((p) => p.m.x + p.w)) - Math.min(...parts.map((p) => p.m.x));
    width = Math.max(width, (relay ? row : Math.max(Math.min(span, row), ...parts.map((p) => p.w))) + 2 * wall.x0);
  }
  return width;
}

/**
 * A free place for a w x h part on a wall: the free stretch nearest to `nearX` (wall mm; default the middle of the
 * wall), vertically centred in the usable band. null when the part is taller than the band or the wall is full.
 */
export function wallSpot(b: Build, face: Exclude<ModuleFace, 'top'>, w: number, h: number, nearX?: number, ignoreId?: string): { x: number; y: number } | null {
  const wall = wallSize(b.chassis, face);
  if (h > wall.height + 0.01 || w > wall.width + 0.01) return null;
  const others = wallParts(b, face).filter((p) => p.m.id !== ignoreId);
  const want = nearX ?? wall.x0 + wall.width / 2;
  for (const gap of [MODULE_GAP, 2, 0]) {
    let best: number | null = null;
    for (let x = wall.x0; x + w <= wall.x0 + wall.width + 0.01; x += 0.5) {
      if (others.some((o) => x < o.m.x + o.w + gap - 0.01 && x + w + gap > o.m.x + 0.01)) continue;
      if (best === null || Math.abs(x + w / 2 - want) < Math.abs(best + w / 2 - want)) best = x;
    }
    if (best !== null) return { x: half(best), y: half(wall.y0 + Math.max(0, (wall.height - h) / 2)) };
  }
  return null;
}

/**
 * Put the wall parts of `before` back after a faceplate operation that ran on `topOnly(before)`: the saved order of
 * the parts is kept, new parts go to the end, and the walls are settled for the new body. The body is never left
 * narrower than the wall parts need. When the operation shifted every faceplate part sideways by the same amount
 * and the body changed width (it grew or was trimmed on the left), the wall parts shift with them.
 */
export function joinFaces(before: Build, afterTop: Build, relay = false): Build {
  const had = new Set(before.modules.map((m) => m.id));
  const top = new Map(afterTop.modules.map((m) => [m.id, m]));
  let dx = 0;
  if (!relay && afterTop.chassis.width !== before.chassis.width) {
    const shifts = before.modules.filter((m) => isTop(m) && top.has(m.id)).map((m) => top.get(m.id)!.x - m.x);
    if (shifts.length > 0 && shifts.every((v) => Math.abs(v - shifts[0]) < 0.01)) dx = shifts[0];
  }
  const modules: PlacedModule[] = [];
  for (const m of before.modules) {
    if (!isTop(m)) modules.push(dx ? { ...m, x: m.x + dx } : m);
    else if (top.has(m.id)) modules.push(top.get(m.id)!);
  }
  for (const m of afterTop.modules) if (!had.has(m.id)) modules.push(m);
  let out: Build = { ...afterTop, modules };
  // never narrower than the parts on the walls need
  const need = Math.min(wallNeeds(out).width, SIZE_LIMITS.width[1]);
  if (need > out.chassis.width + 0.01) {
    const width = Math.ceil(need / GRID) * GRID;
    const pad = snap((width - out.chassis.width) / 2);
    // the panels move with the parts (R5-3)
    out = withScaledSections(out, {
      ...out, chassis: { ...out.chassis, width },
      modules: out.modules.map((m) => (pad && isTop(m) ? { ...m, x: m.x + pad } : m)),
      engravings: (out.engravings ?? []).map((e) => (pad && onTopSurface(e) ? { ...e, x: e.x + pad } : e)),
    });
  }
  return settleWalls(out, relay);
}

/**
 * Run a faceplate operation on the top parts only, put the wall parts back, and scale the faceplate panels when the
 * body changed size. A build with no wall parts and no sections goes straight through (`fn`'s own result).
 */
export function faced(build: Build, fn: (top: Build) => Build | null, relay = false): Build | null {
  const top = topOnly(build);
  const out = fn(top);
  if (!out) return null;
  if (top === build) return withScaledSections(build, roomForSockets(out));
  const joined = out === top ? settleWalls(build, relay) : joinFaces(build, out, relay);
  return withScaledSections(build, roomForSockets(joined));
}

/**
 * R5-7: fit and auto-arrange never make the body narrower than the sockets on its walls need (in two rows when the
 * wall is tall enough, see socketsFit): the body is widened and the layout keeps its place in the middle. The same
 * object when the sockets fit (or when even the widest body would not hold them: the rule fit.sockets says so).
 */
export function roomForSockets(b: Build): Build {
  let need: number;
  try { need = socketsFit(b).minWidth; } catch { return b; }
  if (need <= b.chassis.width + 0.01) return b;
  const width = Math.min(Math.ceil(need / GRID - 0.001) * GRID, SIZE_LIMITS.width[1]);
  if (width <= b.chassis.width + 0.01) return b;
  const dx = snap((width - b.chassis.width) / 2);
  // the panels move with the parts (R5-3)
  return withScaledSections(b, {
    ...b, chassis: { ...b.chassis, width },
    modules: b.modules.map((m) => (dx ? { ...m, x: m.x + dx } : m)),
    engravings: (b.engravings ?? []).map((e) => (dx && onTopSurface(e) ? { ...e, x: e.x + dx } : e)),
  });
}

/** `WALL_MARGIN`, re-exported for callers that only import the arranger */
export { WALL_MARGIN };
