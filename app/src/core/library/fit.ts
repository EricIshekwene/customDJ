/**
 * Fits a library record into its real body: every part goes as close as it can to where the research says it sits
 * (position hints, normalised centres), inside the real width and depth, with the spacing that real gear uses.
 * Used by tools/library/finalize.ts, which stores the result in data.json (x.ps, x.sp), so the app only reads positions.
 *
 * Method: big anchors first (channel strips as one block, jogs, screens), then the mixer parts, then the small deck
 * parts. Each part takes the free place nearest to its hint inside its zone (a deck's parts stay in that deck's
 * region). The second deck is placed together with the first, mirrored or the same way round, so decks always match.
 * Sanity rules beat hints: screens at the back, crossfader front centre, pitch fader on the outside of a mirrored deck.
 */
import { SIZE_LIMITS } from '../defaults';
import { getModuleDef } from '../registry';
import { resolveBuild } from '../resolve';
import type { Build, PlacedModule } from '../types';
import { assembleRecord, layoutIsClean } from './index';
import type { LibraryRecord } from './index';

export type FitSpacing = 'standard' | 'compact' | 'tight';

export interface FitResult {
  build: Build;
  spacing: FitSpacing;
  /** mm the body had to grow past the real size (0, 0 = real size kept) */
  grewW: number;
  grewD: number;
  /** the largest distance a part ended from its hint, mm */
  moved: number;
  /** the average distance of the hinted parts from their hints, mm */
  avgMoved: number;
  /** parts that had a research hint, of all parts */
  hinted: number;
  ok: boolean;
  /** the decks did not fit beside the mixer: their parts are stacked wherever there is room (pocket and portrait units) */
  stacked?: boolean;
}

interface Rect { x: number; y: number; w: number; h: number }
interface Item { m: PlacedModule; w: number; h: number; cx: number; cy: number; hinted: boolean; turn?: boolean }

/** where a part usually sits when the research gives no position: [x, y] of its centre, normalised */
const DEFAULTS: Record<string, Record<string, [number, number]>> = {
  controller: {
    jog: [0.2, 0.45], platter: [0.2, 0.45], tonearm: [0.36, 0.4], tempo: [0.35, 0.45], transport: [0.05, 0.85], pads: [0.2, 0.86], loop: [0.2, 0.1], stems: [0.2, 0.7],
    hotcues: [0.2, 0.68], search: [0.2, 0.06], 'deck-display': [0.2, 0.12], 'deck-select': [0.06, 0.1],
    crossfader: [0.5, 0.94], master: [0.63, 0.25], mic: [0.37, 0.2], 'fx-unit': [0.64, 0.6], browse: [0.5, 0.07], 'main-display': [0.5, 0.12], 'master-meter': [0.5, 0.3],
  },
  player: {
    'deck-display': [0.5, 0.16], jog: [0.5, 0.64], tempo: [0.92, 0.62], transport: [0.08, 0.86], hotcues: [0.5, 0.34], loop: [0.25, 0.4], search: [0.5, 0.38], pads: [0.5, 0.92],
    browse: [0.9, 0.2], 'main-display': [0.5, 0.16], stems: [0.5, 0.42], 'deck-select': [0.1, 0.36], platter: [0.5, 0.64], tonearm: [0.9, 0.5],
  },
  turntable: { platter: [0.4, 0.5], tonearm: [0.86, 0.45], tempo: [0.94, 0.72], transport: [0.07, 0.9], jog: [0.4, 0.5] },
  mixer: {
    crossfader: [0.5, 0.93], master: [0.88, 0.3], mic: [0.1, 0.2], 'fx-unit': [0.88, 0.68], browse: [0.5, 0.06], 'main-display': [0.5, 0.1], 'master-meter': [0.5, 0.25],
    pads: [0.18, 0.84], jog: [0.2, 0.5], tempo: [0.05, 0.5], transport: [0.1, 0.9],
  },
  addon: {},
};

const half = (v: number): number => Math.round(v * 2) / 2;
const overlap = (a: Rect, b: Rect, gap: number): boolean => a.x < b.x + b.w + gap - 0.01 && a.x + a.w + gap > b.x + 0.01 && a.y < b.y + b.h + gap - 0.01 && a.y + a.h + gap > b.y + 0.01;

/**
 * The free place for a w x h box nearest to (dx, dy) inside `zone`. The nearest free place always has each coordinate
 * either at the wish, at a zone edge, or snug against an obstacle, so only those are tried.
 * `twin` maps a place to the place its partner (the other deck's part) takes; both must be free.
 */
function nearestFree(
  w: number, h: number, dx: number, dy: number, zone: Rect, obstacles: Rect[], gap: number,
  twin?: { map: (x: number) => number; zone: Rect }, snug = false,
): { x: number; y: number } | null {
  if (w > zone.w + 0.01 || h > zone.h + 0.01) return null;
  const x0 = zone.x; const x1 = zone.x + zone.w - w; const y0 = zone.y; const y1 = zone.y + zone.h - h;
  // snug: only places against an edge or another part, so no slivers of faceplate are wasted (used when the loose try fails)
  const xs = new Set<number>([Math.ceil(x0 * 2) / 2, Math.floor(x1 * 2) / 2]);
  const ys = new Set<number>([Math.ceil(y0 * 2) / 2, Math.floor(y1 * 2) / 2]);
  if (!snug) { xs.add(half(Math.min(Math.max(dx, x0), x1))); ys.add(half(Math.min(Math.max(dy, y0), y1))); }
  for (const o of obstacles) {
    xs.add(Math.floor((o.x - w - gap) * 2) / 2); xs.add(Math.ceil((o.x + o.w + gap) * 2) / 2);
    ys.add(Math.floor((o.y - h - gap) * 2) / 2); ys.add(Math.ceil((o.y + o.h + gap) * 2) / 2);
    if (twin) {
      // the partner's obstacles, seen from this side
      const a = twin.map(o.x + o.w + gap); const b = twin.map(o.x - w - gap);
      xs.add(Math.floor(Math.min(a, b) * 2) / 2); xs.add(Math.ceil(Math.max(a, b) * 2) / 2);
      xs.add(Math.ceil(Math.min(a, b) * 2) / 2); xs.add(Math.floor(Math.max(a, b) * 2) / 2);
    }
  }
  let best: { x: number; y: number } | null = null; let bestD = Infinity;
  for (const x of xs) {
    if (x < x0 - 0.01 || x > x1 + 0.01) continue;
    for (const y of ys) {
      if (y < y0 - 0.01 || y > y1 + 0.01) continue;
      const d = (x - dx) * (x - dx) + (y - dy) * (y - dy);
      if (d >= bestD) continue;
      const r = { x, y, w, h };
      if (obstacles.some((o) => overlap(r, o, gap))) continue;
      if (twin) {
        const t = { x: twin.map(x), y, w, h };
        if (t.x < twin.zone.x - 0.01 || t.x + w > twin.zone.x + twin.zone.w + 0.01) continue;
        if (overlap(r, t, gap) || obstacles.some((o) => overlap(t, o, gap))) continue;
      }
      best = { x, y }; bestD = d;
    }
  }
  return best;
}

const ORDER = ['main-display', 'deck-display', 'jog', 'platter', 'tonearm', 'crossfader', 'transport', 'tempo', 'pads', 'browse', 'master', 'mic', 'fx-unit', 'master-meter', 'hotcues', 'stems', 'loop', 'search', 'deck-select'];
/** why the last attempt failed (for the coverage report and debugging) */
export const fitDebug = { why: '' };
const rank = (t: string): number => { const i = ORDER.indexOf(t); return i < 0 ? ORDER.length : i; };

/** One attempt: every part of the record in a body of exactly width x depth. null when something has no place. */
export function fitAttempt(rec: LibraryRecord, spacing: FitSpacing, width: number, depth: number, gap: number, edge: number, mode = 0): { build: Build; moved: number; avgMoved: number; hinted: number; stacked?: boolean } | null {
  // mode bits: 1 = snug (only places against an edge or another part), 2 = no mixer side columns, 4 = pads before play and cue
  const snug = (mode & 1) !== 0; const noCols = (mode & 2) !== 0; const padsFirst = (mode & 4) !== 0;
  // last resorts before a body grows: 8 = the decks the other way round (mirrored or not), 16 = channel strips at the back edge
  const flip = (mode & 8) !== 0; const stripsBack = (mode & 16) !== 0;
  // 32 = stacked: the body is too narrow for a deck on each side of the mixer, so deck parts take any free place
  // (deck 2 mirrors deck 1's wish). Pocket and portrait units.
  const stacked = (mode & 32) !== 0;
  const { build: raw } = assembleRecord(rec, spacing);
  const res = resolveBuild(raw);
  if (res.modules.length !== raw.modules.length) return null;
  const x = rec.x;
  const base = raw.base;
  const defaults = DEFAULTS[base] ?? {};
  const body: Rect = { x: edge, y: edge, w: width - edge * 2, h: depth - edge * 2 };
  if (body.w <= 0 || body.h <= 0) return null;
  const nDk = x.dk.length; const pd = x.pd;
  const nSt = x.st ? x.st[0] : 0;
  const mirrored = flip ? x.mr === 0 : x.mr !== 0;
  const items: Item[] = res.modules.map((rm, i) => {
    let hint: [number, number] | 0 | undefined;
    if (i < nDk * pd) hint = x.dh?.[i % nDk];
    else if (i >= nDk * pd + nSt) hint = x.gh?.[i - nDk * pd - nSt];
    const d = defaults[rm.placed.type] ?? [0.5, 0.5];
    const h = hint || d;
    // a bank wider than the body stands on end
    const turn = !rm.placed.deck && !rm.placed.channel && rm.bounds.w > body.w && rm.bounds.h <= body.w && rm.bounds.w <= body.h && /bank|grid|single-strip|single-fader/.test(rm.placed.type);
    return { m: rm.placed, w: turn ? rm.bounds.h : rm.bounds.w, h: turn ? rm.bounds.w : rm.bounds.h, cx: h[0] * width, cy: h[1] * depth, hinted: Boolean(hint), turn };
  });
  const placed: Rect[] = [];
  const at = new Map<string, { x: number; y: number; mirrored?: boolean; turn?: boolean }>();
  let moved = 0; let movedSum = 0; let movedN = 0;
  const note = (d: number): void => { moved = Math.max(moved, d); movedSum += d; movedN += 1; };
  const put = (it: Item, p: { x: number; y: number }, mir = false): void => {
    placed.push({ x: p.x, y: p.y, w: it.w, h: it.h });
    at.set(it.m.id, { x: p.x, y: p.y, ...(mir ? { mirrored: true } : {}), ...(it.turn ? { turn: true } : {}) });
  };

  /* the main screen of a two-deck unit or a mixer: back centre, before the mixer block takes that room */
  let disp: Rect | null = null;
  const mainDisp = !noCols && (base === 'mixer' || (base === 'controller' && pd >= 2)) ? items.find((it) => it.m.type === 'main-display') : undefined;
  if (mainDisp && mainDisp.w <= body.w && mainDisp.h <= body.h) {
    const wish = base === 'controller' ? (width - mainDisp.w) / 2 : mainDisp.cx - mainDisp.w / 2;
    disp = { x: half(Math.min(Math.max(wish, body.x), body.x + body.w - mainDisp.w)), y: half(body.y), w: mainDisp.w, h: mainDisp.h };
    put(mainDisp, disp);
  }
  const underDisp = (x0: number, w: number): number => (disp && x0 < disp.x + disp.w + gap && x0 + w + gap > disp.x ? disp.y + disp.h + gap : body.y);

  /* channel strips: one block, side by side */
  let mixL = width / 2; let mixR = width / 2;
  const strips = items.slice(nDk * pd, nDk * pd + nSt);
  if (strips.length) {
    const sw = strips[0].w; const shh = strips[0].h;
    const sg = spacing === 'standard' ? 2 : 1;
    const total = sw * strips.length + sg * (strips.length - 1);
    if (total > body.w || shh > body.h) { fitDebug.why = `strips ${Math.round(total)}x${Math.round(shh)} in ${Math.round(body.w)}x${Math.round(body.h)}`; return null; }
    const hx = (x.sh ? x.sh[0] : 0.5) * width;
    // between two decks the mixer is in the middle
    const cx = pd >= 2 && base === 'controller' ? width / 2 : hx;
    // the fader end of the strip sits where the research has the channel faders; default: the strip ends above the crossfader
    const faderY = x.sh ? x.sh[1] * depth : depth * 0.62;
    // the crossfader keeps its room in front of the strips
    const xf = base !== 'addon' ? items.find((it) => it.m.type === 'crossfader') : undefined;
    const maxTop = body.y + body.h - shh - (xf ? Math.min(xf.h + gap, Math.max(0, body.h - shh)) : 0);
    let top = x.sh ? faderY + shh * 0.18 - shh : maxTop;
    top = Math.min(Math.max(top, body.y), maxTop);
    if (stripsBack) top = body.y;
    // tall mixer parts (master, mic, effects column, meter) stand beside the strips as columns of one mixer block
    const cols = !noCols && ((twoSidedOf(pd) && base === 'controller') || base === 'mixer')
      ? items.slice(nDk * pd + nSt).filter((it) => ['master', 'mic', 'fx-unit', 'master-meter'].includes(it.m.type) && it.h >= it.w * 1.4)
      : [];
    const sideCols = (side: Item[]): Item[][] => {
      const out: Item[][] = [];
      for (const it of [...side].sort((a, b) => a.cy - b.cy)) {
        const col = out.find((c) => c.reduce((t, o) => t + o.h + gap, 0) + it.h <= body.h);
        if (col) col.push(it); else out.push([it]);
      }
      return out;
    };
    const leftCols = sideCols(cols.filter((it) => it.cx < width / 2));
    const rightCols = sideCols(cols.filter((it) => it.cx >= width / 2));
    const colW = (c: Item[]): number => Math.max(...c.map((o) => o.w));
    const lw = leftCols.reduce((t, c) => t + colW(c) + sg, 0); const rw = rightCols.reduce((t, c) => t + colW(c) + sg, 0);
    if (total + lw + rw > body.w) { fitDebug.why = 'mixer block wider than the body'; return null; }
    const blockLeft = half(Math.min(Math.max(cx - (total + lw + rw) / 2, body.x), body.x + body.w - (total + lw + rw)));
    const left = blockLeft + lw;
    // under the screen when they share the centre
    const minTop = underDisp(left, total);
    if (minTop > maxTop + 0.01) { fitDebug.why = 'screen and strips are deeper than the body together'; return null; }
    top = Math.max(top, minTop);
    strips.forEach((it, i) => put(it, { x: half(left + i * (sw + sg)), y: half(top) }));
    mixL = blockLeft; mixR = blockLeft + lw + total + rw;
    let colFail = false;
    const stand = (colsOf: Item[][], startX: number, dir: 1 | -1): void => {
      let xx = startX;
      for (const c of colsOf) {
        const w = colW(c);
        const colX = dir === 1 ? xx : xx - w;
        const stack = c.reduce((t, o) => t + o.h, 0) + gap * (c.length - 1);
        const minY = underDisp(colX, w);
        if (stack > body.y + body.h - minY + 0.01) { colFail = true; return; }
        let yy = Math.min(Math.max(c[0].cy - c[0].h / 2, minY), body.y + body.h - stack);
        for (const o of c) {
          const want = o.cy - o.h / 2;
          yy = Math.max(yy, Math.min(want, body.y + body.h - c.slice(c.indexOf(o)).reduce((t, q) => t + q.h + gap, -gap)));
          put(o, { x: half(colX + (w - o.w) / 2), y: half(yy) });
          if (o.hinted) note(Math.abs(yy - want));
          yy += o.h + gap;
        }
        xx += dir * (w + sg);
      }
    };
    stand(rightCols, left + total + sg, 1);
    stand(leftCols, left - sg, -1);
    if (colFail) { fitDebug.why = 'a mixer column does not fit under the screen'; return null; }
  }

  /* zones */
  const twoSided = pd >= 2 && !stacked;
  const zoneL: Rect = twoSided ? { x: body.x, y: body.y, w: (strips.length && base === 'controller' ? mixL - gap : width / 2 - gap / 2) - body.x, h: body.h } : body;
  const zoneR: Rect = twoSided ? { x: width - zoneL.x - zoneL.w, y: body.y, w: zoneL.w, h: body.h } : body;
  const sameWay = (xx: number): number => xx + (zoneR.x - zoneL.x);

  /* sanity rules on the wishes */
  const jogOf = items.find((it) => (it.m.type === 'jog' || it.m.type === 'platter') && (it.m.deck ?? 1) === 1);
  for (const it of items) {
    const t = it.m.type;
    if (t === 'deck-display' || t === 'main-display') it.cy = Math.min(it.cy, depth * 0.3, body.y + it.h / 2 + depth * 0.12);
    if (t === 'crossfader' && base !== 'addon') { it.cx = strips.length ? (mixL + mixR) / 2 : width / 2; it.cy = depth - edge - it.h / 2; }
    if (t === 'tempo' && jogOf && twoSided && (it.m.deck ?? 1) % 2 === 1) {
      // mirrored decks carry the pitch fader on the outside edge; same-way decks on the right of the jog
      if (mirrored && it.cx > jogOf.cx - jogOf.w / 2) it.cx = Math.max(body.x + it.w / 2, jogOf.cx - jogOf.w / 2 - it.w / 2 - gap);
      if (!mirrored && it.cx < jogOf.cx + jogOf.w / 2) it.cx = jogOf.cx + jogOf.w / 2 + it.w / 2 + gap;
    }
    if (twoSided && it.m.deck && base === 'controller') it.cx = Math.min(Math.max(it.cx, zoneL.x + it.w / 2), zoneL.x + zoneL.w - it.w / 2);
  }

  /* everything else, anchors first */
  const rest = items.filter((it) => !at.has(it.m.id));
  const deckKey = (it: Item): number => (it.m.deck ? Math.ceil(it.m.deck / 2) : 0);
  // a part more than half the body wide needs a clear row: it goes right after the screens
  const rk = (it: Item): number => (!it.m.deck && it.w > width * 0.5 && rank(it.m.type) > 1 ? 1.5 : padsFirst && it.m.type === 'pads' ? rank('crossfader') + 0.5 : rank(it.m.type));
  rest.sort((a, b) => rk(a) - rk(b) || deckKey(a) - deckKey(b) || b.w * b.h - a.w * a.h);
  const byDeckType = new Map<string, Item>();
  for (const it of rest) if (it.m.deck) byDeckType.set(`${it.m.type}:${it.m.deck}:${rest.filter((o) => o.m.type === it.m.type && o.m.deck === it.m.deck).indexOf(it)}`, it);
  for (const it of rest) {
    if (at.has(it.m.id)) continue;
    const dx = it.cx - it.w / 2; const dy = it.cy - it.h / 2;
    const deck = it.m.deck;
    if (deck && twoSided) {
      if (deck % 2 === 0) {
        // a right-hand part whose partner was not found (odd decks): place it alone, mirrored wish
        const lone = nearestFree(it.w, it.h, mirrored ? width - dx - it.w : sameWay(dx), dy, zoneR, placed, gap, undefined, snug);
        if (!lone) { fitDebug.why = `${it.m.type} d${deck} ${it.w}x${it.h}`; return null; }
        put(it, lone, mirrored);
        continue;
      }
      const idx = rest.filter((o) => o.m.type === it.m.type && o.m.deck === deck).indexOf(it);
      const partner = deck + 1 <= pd ? byDeckType.get(`${it.m.type}:${deck + 1}:${idx}`) : undefined;
      const map = mirrored ? (xx: number): number => width - xx - it.w : sameWay;
      const p = nearestFree(it.w, it.h, dx, dy, zoneL, placed, gap, partner ? { map, zone: zoneR } : undefined, snug);
      if (!p) { fitDebug.why = `${it.m.type} d${deck} ${it.w}x${it.h} zone ${Math.round(zoneL.w)}x${Math.round(zoneL.h)}`; return null; }
      put(it, p);
      if (it.hinted) note(Math.hypot(p.x - dx, p.y - dy));
      if (partner) put(partner, { x: half(map(p.x)), y: p.y }, mirrored);
      continue;
    }
    const wishX = stacked && deck && deck % 2 === 0 ? width - dx - it.w : dx;
    const p = nearestFree(it.w, it.h, wishX, dy, body, placed, gap, undefined, snug);
    if (!p) { fitDebug.why = `${it.m.type} ${it.w}x${it.h}`; return null; }
    put(it, p);
    if (it.hinted) note(Math.hypot(p.x - dx, p.y - dy));
  }
  const build: Build = {
    ...raw,
    chassis: { ...raw.chassis, width, depth },
    modules: raw.modules.map((m) => { const p = at.get(m.id); return p ? { ...m, x: p.x, y: p.y, ...(p.turn ? { rot: 90 as const } : {}), ...(p.mirrored ? { mirrored: true } : {}) } : m; }),
  };
  if (!layoutIsClean(build)) return null;
  return { build, moved, avgMoved: movedN ? movedSum / movedN : 0, hinted: items.filter((it) => it.hinted).length, ...(stacked && pd >= 2 ? { stacked: true } : {}) };
}

const twoSidedOf = (pd: number): boolean => pd >= 2;
const clampTo = (v: number, [lo, hi]: readonly [number, number]): number => Math.min(Math.max(v, lo), hi);

/** the loose try first, then snug, then the other orders */
const MODES = [0, 1, 4, 5, 2, 3, 6, 7, 16, 17, 20, 21, 8, 9, 12, 13, 24, 25, 28, 29];
/** stacked tries, only for records with two decks (see fitAttempt) */
const STACKED = [32, 33, 36, 37, 48, 49];

/**
 * The same record with every bank (knobs, encoders, buttons, faders) at a narrower pitch: `level` 1 = the catalog
 * default, 0 = the smallest gap or pitch the part allows. The minimum is read from the part's own param schema, so
 * when the catalog lowers a minimum the library follows without a change here. null when nothing can be narrowed.
 */
export function squeezed(rec: LibraryRecord, level: number): LibraryRecord | null {
  const v = JSON.parse(JSON.stringify(rec)) as LibraryRecord;
  let changed = false;
  for (const m of [...v.x.g, ...v.x.dk]) {
    const def = getModuleDef(m[0]);
    if (!def || !/bank|grid/.test(m[0])) continue;
    for (const key of ['gap', 'pitch']) {
      const pd = def.params.find((q) => q.key === key && q.type === 'range');
      if (!pd || typeof pd.min !== 'number') continue;
      const cur = typeof m[1][key] === 'number' ? (m[1][key] as number) : Number(pd.default);
      const val = Math.round((pd.min + (Number(pd.default) - pd.min) * level) * 2) / 2;
      if (val < cur) { m[1][key] = val; changed = true; }
    }
  }
  return changed ? v : null;
}
function tryModes(rec: LibraryRecord, sp: FitSpacing, w: number, d: number, gap: number, edge: number, modes = MODES): ReturnType<typeof fitAttempt> {
  for (const mode of modes) { const r = fitAttempt(rec, sp, w, d, gap, edge, mode); if (r) return r; }
  return null;
}

/** how the fit steps down: [spacing, gap between parts, margin to the body edge] */
const STEPS: Array<[FitSpacing, number, number]> = [
  ['compact', 2, 4], ['compact', 1, 2], ['tight', 2, 3], ['tight', 1, 2], ['tight', 0, 1], ['tight', 0, 0],
];
/** growth tried when 'tight' does not fit, as a share of the real size */
const GROW = [1.06, 1.1, 1.15, 1.2, 1.25, 1.3, 1.4, 1.5, 1.65, 1.8, 2, 2.3, 2.6, 3, 3.5, 4];

/**
 * The record fitted to its real body (x.tw by x.td). Order of preference: standard spacing when nothing has to move
 * far, then compact, then tight; only when tight does not fit does the body grow (one side first, then both).
 * Returns null when the record has no target size or nothing fits (the caller falls back to auto-arrange).
 */
export function fitRecord(rec: LibraryRecord): FitResult | null {
  const tw = rec.x.tw; const td = rec.x.td;
  if (!(tw > 0 && td > 0) || rec.x.hl) return null;
  const W = clampTo(tw, SIZE_LIMITS.width); const D = clampTo(td, SIZE_LIMITS.depth);
  const done = (r: { build: Build; moved: number; avgMoved: number; hinted: number; stacked?: boolean }, spacing: FitSpacing): FitResult => ({
    build: r.build, spacing, ...(r.stacked ? { stacked: true } : {}), grewW: Math.max(0, r.build.chassis.width - tw), grewD: Math.max(0, r.build.chassis.depth - td), moved: Math.round(r.moved), avgMoved: Math.round(r.avgMoved), hinted: r.hinted, ok: true,
  });
  // roomy bodies keep the standard footprints when the parts still land near their hints
  const std = fitAttempt(rec, 'standard', W, D, 2, 4);
  if (std && std.moved <= Math.max(18, Math.min(W, D) * 0.06)) return done(std, 'standard');
  // "at the real size" means within 3 %: the exact size first, then one side, then both sides 3 % larger
  const w3 = clampTo(Math.floor(W * 1.03), SIZE_LIMITS.width); const d3 = clampTo(Math.floor(D * 1.03), SIZE_LIMITS.depth);
  const sizes: Array<[number, number]> = [[W, D], [w3, D], [W, d3], [w3, d3]];
  for (const [w, d] of sizes) {
    for (const [sp, gap, edge] of STEPS) {
      const r = tryModes(rec, sp, w, d, gap, edge);
      if (r) return done(r, sp);
    }
    if (w === W && d === D && std) return done(std, 'standard');
  }
  // layout-only choices the research does not record (play and cue side by side, master and mic knobs in a row,
  // pitch fader lying along the back): tried before a body grows; the first that fits the real size is written into the record
  for (const [w, d] of sizes) {
    for (let mask = 1; mask < 8; mask++) {
      const v = JSON.parse(JSON.stringify(rec)) as LibraryRecord;
      let changed = false;
      if (mask & 1) for (const m of v.x.dk) if (m[0] === 'transport' && m[1].arrangement === undefined) { m[1].arrangement = 'horizontal'; changed = true; }
      if (mask & 2) for (const m of v.x.g) if ((m[0] === 'master' || m[0] === 'mic') && m[1].layout === undefined) { m[1].layout = 'row'; changed = true; }
      if (mask & 4) for (const m of v.x.dk) if (m[0] === 'tempo' && m[1].orientation === undefined) { m[1].orientation = 'horizontal'; changed = true; }
      if (!changed) continue;
      for (const [gap, edge] of [[1, 2], [0, 0]] as Array<[number, number]>) {
        const r = tryModes(v, 'tight', w, d, gap, edge);
        if (r) { rec.x.dk = v.x.dk; rec.x.g = v.x.g; return done(r, 'tight'); }
      }
    }
  }
  // pocket and portrait units: banks at a narrower pitch, the catalog's pocket options (12 mm strip knobs, 28 mm
  // strips, small pads and keys), then deck parts stacked instead of flanking the mixer
  const variants: LibraryRecord[] = [];
  for (const level of [0.5, 0]) { const q = squeezed(rec, level); if (q) variants.push(q); }
  { const q = pocketed(rec); if (q) { variants.push(q); const q2 = squeezed(q, 0); if (q2) variants.push(q2); } }
  const pocketModes = rec.x.pd >= 2 ? [...MODES, ...STACKED] : MODES;
  for (const [w, d] of sizes) {
    for (const cand of [rec, ...variants]) {
      if (cand === rec && rec.x.pd < 2) continue;
      for (const [gap, edge] of [[1, 2], [0, 0]] as Array<[number, number]>) {
        const r = tryModes(cand, 'tight', w, d, gap, edge, cand === rec ? STACKED : pocketModes);
        if (r) { rec.x.g = cand.x.g; rec.x.dk = cand.x.dk; if (cand.x.st) rec.x.st = cand.x.st; return done(r, 'tight'); }
      }
    }
  }
  const last = variants[variants.length - 1] ?? rec;
  // the body has to grow: every growth of one side or both, smallest footprint first, so the result is the least
  // oversized body that holds the parts (a shallow unit may grow wider instead of twice as deep)
  const grown: Array<[number, number]> = [];
  for (const s of GROW) {
    const w2 = clampTo(Math.floor(W * s), SIZE_LIMITS.width); const d2 = clampTo(Math.floor(D * s), SIZE_LIMITS.depth);
    grown.push([w2, D], [W, d2], [w2, d2]);
    // two unequal steps: a little of one side with more of the other
    const sq = Math.sqrt(s);
    grown.push([clampTo(Math.floor(W * sq), SIZE_LIMITS.width), clampTo(Math.floor(D * sq), SIZE_LIMITS.depth)]);
  }
  // ORIENTATION RULE: a unit that is wider than deep stays wider than deep when it grows, and the other way round
  const keepsWay = ([w, d]: [number, number]): boolean => (W > D * 1.15 ? w >= d : D > W * 1.15 ? d >= w : true);
  { const ok = grown.filter(keepsWay); if (ok.length) { grown.length = 0; grown.push(...ok); } }
  grown.sort((p, q) => p[0] * p[1] - q[0] * q[1]);
  const seen = new Set<string>();
  for (const [w, d] of grown) {
    if (seen.has(`${w}x${d}`)) continue;
    seen.add(`${w}x${d}`);
    for (const cand of last === rec ? [rec] : [last, rec]) {
      for (const [gap, edge] of [[1, 2], [0, 0]] as Array<[number, number]>) {
        // a body that has to grow keeps the faithful arrangement (no last resorts); pocket units may stack their decks
        const r = tryModes(cand, 'tight', w, d, gap, edge, rec.x.pd >= 2 ? [0, 1, 4, 5, 32, 33] : [0, 1, 4, 5]);
        if (r) { rec.x.g = cand.x.g; rec.x.dk = cand.x.dk; if (cand.x.st) rec.x.st = cand.x.st; return done(r, 'tight'); }
      }
    }
  }
  return null;
}

/** pocket options, as [part type, param, value, values it may replace (undefined = only when unset)] */
const POCKET: Array<[string, string, string, Array<string | undefined>]> = [
  ['channel-strip', 'knobSize', 'pocket', [undefined, 'standard']], ['channel-strip', 'width', '28', [undefined, '38', '44']], ['channel-strip', 'knobGap', 'compact', [undefined, 'normal']],
  ['master', 'knobSize', 'pocket', [undefined, 'standard']], ['mic', 'knobSize', 'pocket', [undefined, 'standard']], ['fx-unit', 'knobSize', 'pocket', [undefined, 'standard']],
  ['pads', 'padSize', 'small', [undefined, 'medium']], ['transport', 'style', 'compact', [undefined, 'controller-rect']], ['hotcues', 'size', 'small', [undefined]],
];

/**
 * The same record with the catalog's pocket options switched on, for a unit that does not fit its real body at tight
 * spacing. Only options the part really offers are used (read from its param schema), so this follows the catalog.
 * null when nothing changes.
 */
export function pocketed(rec: LibraryRecord): LibraryRecord | null {
  const v = JSON.parse(JSON.stringify(rec)) as LibraryRecord;
  let changed = false;
  const specs: Array<[string, Record<string, unknown>]> = [...v.x.dk, ...v.x.g].map((m) => [m[0], m[1]]);
  if (v.x.st) specs.push(['channel-strip', v.x.st[1]]);
  for (const [type, params] of specs) {
    const def = getModuleDef(type);
    if (!def) continue;
    for (const [t, key, val, from] of POCKET) {
      if (t !== type) continue;
      const pd = def.params.find((q) => q.key === key);
      if (!pd?.options?.some((o) => o.value === val)) continue;
      const cur = params[key] as string | undefined;
      if (cur === val || !from.includes(cur)) continue;
      params[key] = val; changed = true;
    }
  }
  return changed ? v : null;
}

/** positions as stored in data.json: x, y, flags per part in assemble order */
export function positionsOf(build: Build): number[] {
  return build.modules.flatMap((m) => [m.x, m.y, (m.mirrored ? 1 : 0) + (m.rot === 90 ? 2 : 0)]);
}
