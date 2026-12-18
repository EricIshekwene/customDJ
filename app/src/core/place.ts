/**
 * Where a new part goes (round 5, N8 / N10 / N11).
 *
 * The rule: a new part goes where a tidy layout would put it. We lay the build out with the part in it (the
 * arranger), read where the part sits next to its neighbours there, and put it at that same place next to the same
 * neighbours in the layout the user has now. Nothing else moves. Only when that leaves a clearly worse board than a
 * full auto-arrange (see `layoutScore`) is the whole layout tidied, and the caller says so.
 */
import { EDGE_MARGIN, GRID, MODULE_GAP, NEAR_SLACK, findFreeSpot, fitChassisRaw, overLimits, snap, tryArrange } from './arrange';
import { priceBuild } from './pricing/engine';
import { addedPrice } from './pricing/partPrice';
import { getModuleDef } from './registry';
import { rectsOverlap, resolveBuild } from './resolve';
import { onTopSurface } from './defaults';
import type { Build, PlacedModule, PriceBreakdown, Rect, ResolvedBuild, ResolvedModule } from './types';

/** a placement may use at most this much more faceplate than a full auto-arrange before the layout is tidied instead */
export const AREA_SLACK = 1.1;
/** a new part may sit at most this much further (mm) from the middle of its own deck or section than a tidy layout puts it */
export const SPREAD_SLACK = 70;

/** the new part's offset from a neighbour may differ this much (mm) from the tidy layout's */
const SHAPE_SLACK = 70;
/** a free spot this close (mm) to the tidy place still counts as that place */
const NEAR_REACH = 80;

const centre = (r: Rect): { x: number; y: number } => ({ x: r.x + r.w / 2, y: r.y + r.h / 2 });
const rectGap = (a: Rect, b: Rect): number => {
  const dx = Math.max(0, a.x - (b.x + b.w), b.x - (a.x + a.w));
  const dy = Math.max(0, a.y - (b.y + b.h), b.y - (a.y + a.h));
  return Math.hypot(dx, dy);
};

/** the parts a part belongs with: its own deck's parts, or (mixer and shared parts) everything that is not a deck part */
export function ownGroup(r: ResolvedBuild, id: string): ResolvedModule[] {
  const me = r.modules.find((m) => m.placed.id === id);
  if (!me) return [];
  if (me.def.scope === 'deck') return r.modules.filter((m) => m.placed.id !== id && m.def.scope === 'deck' && (m.placed.deck ?? 1) === (me.placed.deck ?? 1));
  return r.modules.filter((m) => m.placed.id !== id && m.def.scope !== 'deck');
}

/** distance (mm) from a part's centre to the middle of the parts it belongs with; 0 when it is the only one */
export function spreadOf(r: ResolvedBuild, id: string): number {
  const me = r.modules.find((m) => m.placed.id === id);
  const kin = ownGroup(r, id);
  if (!me || kin.length === 0) return 0;
  const cx = kin.reduce((s, m) => s + m.bounds.x + m.bounds.w / 2, 0) / kin.length;
  const cy = kin.reduce((s, m) => s + m.bounds.y + m.bounds.h / 2, 0) / kin.length;
  const c = centre(me.bounds);
  return Math.hypot(c.x - cx, c.y - cy);
}

export interface LayoutScore {
  /** faceplate area, mm² */
  area: number;
  /** the new part overlaps nothing and sits on the faceplate */
  clean: boolean;
  /** see spreadOf */
  spread: number;
}

/** The simple score a placement is judged by: body area, no overlap, how far the new part is from its own deck's parts. */
export function layoutScore(b: Build, id: string, resolved?: ResolvedBuild): LayoutScore {
  const r = resolved ?? resolveBuild(b);
  const me = r.modules.find((m) => m.placed.id === id);
  const { width, depth } = b.chassis;
  const clean = !!me && !overLimits(b.chassis)
    && me.bounds.x >= -0.01 && me.bounds.y >= -0.01 && me.bounds.x + me.bounds.w <= width + 0.01 && me.bounds.y + me.bounds.h <= depth + 0.01
    && !r.modules.some((o) => o !== me && rectsOverlap(me.bounds, o.bounds));
  return { area: width * depth, clean, spread: spreadOf(r, id) };
}

/**
 * true when the new part sits on the same side of its nearest neighbours as in the tidy layout: a play and cue block
 * the arranger puts in front of the jog is not accepted behind it, a crossfader not behind the channel faders.
 * Only the three nearest parts of its own deck or section are compared, so a layout the user arranged by hand
 * (which may not follow the arranger anywhere else) is not judged as a whole.
 */
export function orderAgrees(rCand: ResolvedBuild, rTidy: ResolvedBuild, id: string): boolean {
  const meT = rTidy.modules.find((m) => m.placed.id === id);
  const meC = rCand.modules.find((m) => m.placed.id === id);
  if (!meT || !meC) return true;
  const cand = new Map(rCand.modules.map((m) => [m.placed.id, m.bounds]));
  const near = ownGroup(rTidy, id).map((m) => ({ m, d: rectGap(m.bounds, meT.bounds) })).sort((a, b) => a.d - b.d).slice(0, 3);
  // the same place next to at least one of them (a tempo fader the arranger puts beside the jog is not accepted a row away)
  const off = (me: Rect, k: Rect): { x: number; y: number } => ({ x: me.x - k.x, y: me.y - k.y });
  const shapeOk = near.length === 0 || near.some(({ m }) => {
    const kc = cand.get(m.placed.id);
    if (!kc) return false;
    const t = off(meT.bounds, m.bounds); const c = off(meC.bounds, kc);
    return Math.hypot(t.x - c.x, t.y - c.y) <= SHAPE_SLACK;
  });
  if (!shapeOk) return false;
  for (const { m } of near) {
    const kc = cand.get(m.placed.id);
    if (!kc) continue;
    const a = meT.bounds; const k = m.bounds;
    const stacked = a.y + a.h <= k.y + 0.01 || k.y + k.h <= a.y + 0.01;
    const beside = a.x + a.w <= k.x + 0.01 || k.x + k.w <= a.x + 0.01;
    const sign = (v: number): number => (v > 0.01 ? 1 : v < -0.01 ? -1 : 0);
    if (stacked) {
      if (sign(centre(a).y - centre(k).y) !== sign(centre(meC.bounds).y - centre(kc).y)) return false;
    } else if (beside) {
      if (sign(centre(a).x - centre(k).x) !== sign(centre(meC.bounds).x - centre(kc).x)) return false;
    }
  }
  return true;
}

/** true when `cand` is not clearly worse than the tidy layout (or, with no tidy layout to compare, simply clean) */
function goodEnough(cand: LayoutScore, tidy: LayoutScore | null, areaBefore: number): boolean {
  if (!cand.clean) return false;
  if (!tidy) return true;
  if (cand.area > areaBefore + 1 && cand.area > tidy.area * AREA_SLACK) return false;
  return cand.spread <= tidy.spread + SPREAD_SLACK;
}

/**
 * The spots a tidy layout suggests for `draft` in the layout as it is now: for each neighbour (own deck or section
 * first, nearest first) the place that has the same offset from that neighbour as in the tidy layout.
 */
function anchoredSpots(rNow: ResolvedBuild, rTidy: ResolvedBuild, draftId: string): Array<{ x: number; y: number }> {
  const meT = rTidy.modules.find((m) => m.placed.id === draftId);
  if (!meT) return [];
  const kin = new Set(ownGroup(rTidy, draftId).map((m) => m.placed.id));
  const now = new Map(rNow.modules.map((m) => [m.placed.id, m]));
  const anchors = rTidy.modules
    .filter((m) => m.placed.id !== draftId && now.has(m.placed.id))
    .map((m) => ({ m, kin: kin.has(m.placed.id), d: rectGap(m.bounds, meT.bounds) }))
    .sort((a, b) => (a.kin === b.kin ? a.d - b.d : a.kin ? -1 : 1))
    .slice(0, 10);
  const out: Array<{ x: number; y: number }> = [];
  for (const a of anchors) {
    const n = now.get(a.m.placed.id)!;
    // same rotation and settings in both layouts, so the offset between the two footprints carries over
    const spot = { x: snap(n.bounds.x + meT.bounds.x - a.m.bounds.x), y: snap(n.bounds.y + meT.bounds.y - a.m.bounds.y) };
    if (!out.some((o) => o.x === spot.x && o.y === spot.y)) out.push(spot);
  }
  return out;
}

export interface PlaceResult {
  build: Build;
  /** the whole layout was arranged again to make the part fit well (say so: "Tidied the layout to fit deck 3") */
  tidied: boolean;
}

/**
 * Place `draft` (a planned part, position not yet set) in `b`.
 * `local` is the older rule's result (own deck column, beside the strips), used when the tidy layout has no
 * better suggestion. Order: the tidy spot inside the body, the local spot when the body does not grow, any free
 * spot near the tidy one, then spots that grow the body; when all of them are clearly worse than a full
 * auto-arrange, the auto-arrange wins (`tidied`). null = it does not fit in the largest body.
 * `keep` (R5-1, a real unit or a hand-arranged layout): steps 5 and 6 are skipped and null is returned instead, so
 * the whole layout is never re-laid; `local` must then be a result that moved no existing part.
 */
export function placeTidy(b: Build, draft: PlacedModule, local: Build | null, keep = false): PlaceResult | null {
  if (b.modules.length === 0) return local ? { build: local, tidied: false } : null;
  const rNow = resolveBuild(b);
  const withDraft = (x: number, y: number, base: Build = b): Build => ({ ...base, modules: [...base.modules, { ...draft, x, y }] });
  const tidy = tryArrange(withDraft(0, 0));
  const rTidy = tidy ? resolveBuild(tidy) : null;
  const tidyScore = tidy && rTidy ? layoutScore(tidy, draft.id, rTidy) : null;
  const areaBefore = b.chassis.width * b.chassis.depth;
  const { width, depth } = b.chassis;
  const probe = resolveBuild(withDraft(0, 0)).modules.find((m) => m.placed.id === draft.id);
  if (!probe) return local ? { build: local, tidied: false } : null;
  const { w, h } = probe.bounds;
  const others = rNow.modules.map((m) => m.bounds);
  const freeAt = (x: number, y: number, gap: number): boolean => !others.some((o) => rectsOverlap({ x, y, w, h }, o, gap - 0.01));
  const inBody = (x: number, y: number): boolean => x >= EDGE_MARGIN - 0.01 && y >= EDGE_MARGIN - 0.01 && x + w <= width - EDGE_MARGIN + 0.01 && y + h <= depth - EDGE_MARGIN + 0.01;
  const ok = (cand: Build | null): cand is Build => {
    if (!cand) return false;
    const rc = resolveBuild(cand);
    return goodEnough(layoutScore(cand, draft.id, rc), tidyScore, areaBefore) && (!rTidy || orderAgrees(rc, rTidy, draft.id));
  };
  const grows = (cand: Build): boolean => cand.chassis.width > width + 0.01 || cand.chassis.depth > depth + 0.01;

  const spots = rTidy ? anchoredSpots(rNow, rTidy, draft.id) : [];
  // 1. where the tidy layout puts it, when that place is free on the body as it is
  for (const gap of [MODULE_GAP, MODULE_GAP / 2]) {
    for (const s of spots) {
      if (!inBody(s.x, s.y) || !freeAt(s.x, s.y, gap)) continue;
      const cand = withDraft(s.x, s.y);
      if (ok(cand)) return { build: cand, tidied: false };
    }
  }
  // 2. the local rule, when it needs no bigger body
  if (local && !grows(local) && ok(local)) return { build: local, tidied: false };
  // 3. a free spot on the body as near to the tidy place as there is
  if (spots.length > 0) {
    const near = { x: spots[0].x + w / 2, y: spots[0].y + h / 2 };
    const s = findFreeSpot(rNow, w, h, undefined, near);
    // only a small step away: a hole on the far side of the board is not "where a tidy layout would put it"
    if (inBody(s.x, s.y) && freeAt(s.x, s.y, 0) && Math.hypot(s.x - spots[0].x, s.y - spots[0].y) <= NEAR_REACH) {
      const cand = withDraft(s.x, s.y);
      if (ok(cand)) return { build: cand, tidied: false };
    }
  }
  // 4. the body has to grow: the tidy place first, then the local rule (a kept layout grows at one edge only: the caller does it)
  for (const s of keep ? [] : spots.slice(0, 4)) {
    if (!freeAt(s.x, s.y, MODULE_GAP)) continue;
    const cand = fitChassisRaw(withDraft(s.x, s.y), false);
    if (ok(cand)) return { build: cand, tidied: false };
  }
  if (local && (!keep || !grows(local)) && ok(local)) return { build: local, tidied: false };
  // R5-1: a layout somebody arranged (a real unit, a hand-laid board) is never re-laid: the caller grows the body at one edge or refuses
  if (keep) return null;
  // 5. everything above is clearly worse than a tidy board: arrange the whole layout
  if (tidy && tidyScore?.clean) return { build: tidy, tidied: true };
  if (local && layoutScore(local, draft.id).clean) return { build: local, tidied: false };
  // 6. no arrangement fits: beside everything on the part's own side (odd decks left, the rest right), the body
  // growing on that edge like a drop there would, up to the size limit
  const left = getModuleDef(draft.type)?.scope === 'deck' && (draft.deck ?? 1) % 2 === 1;
  const land = dropLanding(b, rNow, w, h, left ? -w : width, depth / 2 - h / 2);
  return land ? { build: { ...land.build, modules: [...land.build.modules, { ...draft, x: land.x, y: land.y }] }, tidied: false } : null;
}

/** words that stay in capitals in a sentence */
const KEEP_UPPER = new Set(['XY', 'FX', 'EQ', 'USB', 'MIDI', 'LED', 'RGB', 'LCD', 'DJ', 'BPM', 'XLR', 'RCA', 'SD', 'DVS']);

/**
 * A part name as it reads inside a sentence: "Play & Cue" becomes "play and cue", "XY touch pad" stays
 * "XY touch pad" (abbreviations keep their capitals). `capital` = start with a capital letter ("Play and cue").
 */
export function partName(name: string, capital = false): string {
  const words = name.replace(/\s*&\s*/g, ' and ').trim().split(/\s+/)
    .map((w) => (KEEP_UPPER.has(w.replace(/[^A-Za-z]/g, '').toUpperCase()) && w === w.toUpperCase() ? w : w.toLowerCase()));
  const text = words.join(' ');
  return capital && text && text.charAt(0) === text.charAt(0).toLowerCase() ? text.charAt(0).toUpperCase() + text.slice(1) : text;
}

/** "Tidied the layout to fit deck 3" */
export function tidiedMessage(m: PlacedModule): string {
  const def = getModuleDef(m.type);
  if (def?.scope === 'deck') return `Tidied the layout to fit deck ${m.deck ?? 1}`;
  if (def?.scope === 'channel') return `Tidied the layout to fit channel ${m.channel ?? 1}`;
  return `Tidied the layout to fit the ${partName(def?.name ?? 'new part')}`;
}

/* ------------------------------------------------------------------ */
/* Drops (N10)                                                          */
/* ------------------------------------------------------------------ */

export type Edge = 'left' | 'right' | 'back' | 'front';

export interface DropLanding {
  /** top-left of the part in `build` */
  x: number;
  y: number;
  /** the part did not land exactly under the pointer */
  snapped: boolean;
  /** the body grows on this edge by this many mm (null = it fits on the body as it is) */
  grow: { edge: Edge; by: number; width: number; depth: number } | null;
  /** how far the parts that were already there moved (a body that grows to the left or the back shifts them) */
  shift: { x: number; y: number };
  /** the build the part lands in: the same object as the input unless the body grows */
  build: Build;
}

/**
 * Where a new w x h part dropped with its top-left at (x, y) lands.
 * Free space under the pointer: there. Taken: the nearest spot on the body where it fits. No such spot: the body
 * grows on the edge nearest to the pointer (then the next nearest), exactly as far as the part needs, never past
 * SIZE_LIMITS. null = the body is at its largest size and nothing fits.
 * The drag preview and addModule both call this, so the outline is where the part lands.
 * `growOnly`: skip the body as it is and go straight to growing it (an add to a hand-arranged layout, R5-1).
 */
export function dropLanding(b: Build, r: ResolvedBuild, w: number, h: number, x: number, y: number, lo = EDGE_MARGIN, growOnly = false): DropLanding | null {
  const { width: W, depth: D } = b.chassis;
  // the faceplate only: parts on the front or rear wall are on another surface (they move sideways with the body, never in depth)
  const onTop = (m: { face?: string }): boolean => m.face !== 'front' && m.face !== 'rear';
  const others = r.modules.filter((m) => onTop(m.placed)).map((m) => m.bounds);
  const hits = (list: Rect[], px: number, py: number): boolean => list.some((o) => rectsOverlap({ x: px, y: py, w, h }, o));
  const c = { x: Math.min(Math.max(x + w / 2, 0), W), y: Math.min(Math.max(y + h / 2, 0), D) };
  const none = { x: 0, y: 0 };
  if (!growOnly && w <= W - 2 * lo + 0.01 && h <= D - 2 * lo + 0.01) {
    const px = Math.min(Math.max(snap(x), lo), Math.floor((W - w - lo) / GRID) * GRID);
    const py = Math.min(Math.max(snap(y), lo), Math.floor((D - h - lo) / GRID) * GRID);
    if (!hits(others, px, py)) return { x: px, y: py, snapped: px !== snap(x) || py !== snap(y), grow: null, shift: none, build: b };
    // UC3: the nearest free spot to the drop, a tighter one when the roomy one is far away
    const s = findFreeSpot(r, w, h, undefined, c, NEAR_SLACK);
    if (s.x >= 0 && s.y >= 0 && s.x + w <= W && s.y + h <= D && !hits(others, s.x, s.y)) return { x: s.x, y: s.y, snapped: true, grow: null, shift: none, build: b };
  }
  // no room on the body: grow it. A pointer outside the body grows the edge nearest to it; otherwise (round 12, R10-3)
  // every edge is tried and the one that adds the least faceplate wins, the part staying near where it was asked for
  // (a 246 mm row of hot cues under a deck adds 31 mm of depth, not a 250 mm wing beside it)
  const up = (v: number): number => Math.ceil(v / GRID) * GRID;
  const dist: Array<[Edge, number]> = [['left', c.x], ['right', W - c.x], ['back', c.y], ['front', D - c.y]];
  dist.sort((a, e) => a[1] - e[1]);
  const outside = x + w / 2 <= 0.5 || x + w / 2 >= W - 0.5 || y + h / 2 <= 0.5 || y + h / 2 >= D - 0.5;
  let best: { land: DropLanding; score: number } | null = null;
  for (const [edge] of dist) {
    const sideways = edge === 'left' || edge === 'right';
    const ext = up((sideways ? w : h) + MODULE_GAP);
    // the other direction only grows when the part is larger than the body that way
    const W2 = sideways ? W + ext : Math.max(W, up(w + 2 * EDGE_MARGIN));
    const D2 = sideways ? Math.max(D, up(h + 2 * EDGE_MARGIN)) : D + ext;
    const dx = edge === 'left' ? ext : 0; const dy = edge === 'back' ? ext : 0;
    const big: Build = {
      ...b, chassis: { ...b.chassis, width: W2, depth: D2 },
      modules: b.modules.map((m) => (dx || dy ? { ...m, x: m.x + dx, y: onTop(m) ? m.y + dy : m.y } : m)),
      engravings: b.engravings.map((e) => ((dx || dy) && onTopSurface(e) ? { ...e, x: e.x + dx, y: e.y + dy } : e)),
    };
    const rb = resolveBuild(big);
    const s = findFreeSpot(rb, w, h, undefined, { x: c.x + dx, y: c.y + dy });
    const moved = rb.modules.filter((m) => onTop(m.placed)).map((m) => m.bounds);
    if (s.x < 0 || s.y < 0 || s.x + w > W2 || s.y + h > D2 || hits(moved, s.x, s.y)) continue;
    // give back what the part does not need
    let width = W2; let depth = D2; let bx = 0; let by = 0;
    if (edge === 'right') width = Math.max(W, up(s.x + w + EDGE_MARGIN));
    if (edge === 'front') depth = Math.max(D, up(s.y + h + EDGE_MARGIN));
    if (edge === 'left') { bx = Math.min(ext, Math.max(0, Math.floor((s.x - EDGE_MARGIN) / GRID) * GRID)); width = W2 - bx; }
    if (edge === 'back') { by = Math.min(ext, Math.max(0, Math.floor((s.y - EDGE_MARGIN) / GRID) * GRID)); depth = D2 - by; }
    if (overLimits({ width, depth })) continue;
    const build: Build = {
      ...big, chassis: { ...b.chassis, width, depth },
      modules: big.modules.map((m) => (bx || by ? { ...m, x: m.x - bx, y: onTop(m) ? m.y - by : m.y } : m)),
      engravings: big.engravings.map((e) => ((bx || by) && onTopSurface(e) ? { ...e, x: e.x - bx, y: e.y - by } : e)),
    };
    const by2 = sideways ? width - W : depth - D;
    const land: DropLanding = { x: s.x - bx, y: s.y - by, snapped: true, grow: { edge, by: by2, width, depth }, shift: { x: dx - bx, y: dy - by }, build };
    if (outside) return land;
    // faceplate added, plus 100 mm2 for every mm the part lands away from where it was asked for
    const away = Math.hypot(s.x + w / 2 - (c.x + dx), s.y + h / 2 - (c.y + dy));
    const score = width * depth - W * D + 100 * away;
    if (!best || score < best.score - 0.5) best = { land, score };
  }
  return best?.land ?? null;
}

/** "the body grows 124 mm wider" / "126 mm deeper", for the drag hint and the toast */
export function growText(before: { width: number; depth: number }, after: { width: number; depth: number }): string {
  const dw = Math.round(after.width - before.width); const dd = Math.round(after.depth - before.depth);
  if (dw > 0 && dd > 0) return `${dw} mm wider and ${dd} mm deeper`;
  if (dw > 0) return `${dw} mm wider`;
  if (dd > 0) return `${dd} mm deeper`;
  return '';
}

/* ------------------------------------------------------------------ */
/* What an add costs (N9)                                               */
/* ------------------------------------------------------------------ */

export interface AddCost {
  /** estimate for the part (or parts) alone, on the body as it was */
  part: number;
  /** what the change of body size adds (or takes off) */
  body: number;
  /** part + body: exactly how far the estimate moves */
  total: number;
  grows: boolean;
}

const prices = new WeakMap<Build, PriceBreakdown>();
/** the price of a build, remembered per build object (every catalog card asks for the same `before`) */
const priceOf = (b: Build): PriceBreakdown => {
  let p = prices.get(b);
  if (p === undefined) { p = priceBuild(resolveBuild(b)); prices.set(b, p); }
  return p;
};

/** Split the move of the estimate between `before` and `after` into the new parts and the change of body size. */
export function addCost(before: Build, after: Build): AddCost {
  // from the unrounded numbers (pricing `addedPrice`): totals are rounded to $10, which made a single knob read "+$0 est."
  const p0 = priceOf(before);
  const total = addedPrice(p0, priceOf(after));
  const sameBody = after.chassis.width === before.chassis.width && after.chassis.depth === before.chassis.depth;
  const part = sameBody ? total : addedPrice(p0, priceOf({ ...after, chassis: { ...after.chassis, width: before.chassis.width, depth: before.chassis.depth } }));
  const grows = after.chassis.width > before.chassis.width + 0.01 || after.chassis.depth > before.chassis.depth + 0.01;
  return { part, body: total - part, total, grows };
}

/**
 * How far the estimate the person sees moves between two builds: the change of the shown total (rounded to $10),
 * so a size tile, its toast after the tap and the header all quote one number (round 10). Rounding keeps the order:
 * of two choices the dearer one never shows the smaller move.
 */
export function estimateDelta(before: Build, after: Build): number {
  return before === after ? 0 : priceOf(after).total - priceOf(before).total;
}

const usd = (n: number): string => `$${Math.round(Math.abs(n)).toLocaleString('en-US')}`;
const signed = (n: number): string => `${n >= 0 ? '+' : '\u2212'}${usd(n)}`;

/**
 * The end of an add or drop toast: " · +$105 est." and, when the body changed size, " · body grew, +$45 est."
 * (with `size`: " · body grew 124 mm wider, +$45 est."). '' when the estimate did not move.
 */
export function addCostNote(before: Build, after: Build, opts: { size?: boolean } = {}): string {
  const c = addCost(before, after);
  const sized = after.chassis.width !== before.chassis.width || after.chassis.depth !== before.chassis.depth;
  if (!sized) return Math.round(c.total) ? ` · ${signed(c.total)} est.` : '';
  const part = Math.round(c.part) ? ` · ${signed(c.part)} est.` : '';
  const how = c.grows ? `body grew${opts.size ? ` ${growText(before.chassis, after.chassis)}` : ''}` : 'body got smaller';
  return `${part} · ${how}${Math.round(c.body) ? `, ${signed(c.body)} est.` : ''}`;
}
