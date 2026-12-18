/**
 * Round 11 (CORE11, user test: "it lets text sit on top of the sockets"): what an engraving must keep clear of on
 * every surface, and the nearest clear spot for one.
 *
 * Every rectangle here is in the frame of the engraving surface itself (BODY.md section 9): origin at the surface's
 * top-left corner as seen facing it from outside, +x to the viewer's right, +y down (toward the DJ on the top and
 * on part faces).
 *
 * - top panel: every part on the faceplate (its whole footprint);
 * - front wall: the front sockets (headphones, media slots) and every part on the front wall;
 * - back wall: the rear sockets (power, USB, outputs, inputs) with the lock slot, and every part on the back wall;
 * - left and right sides: nothing (cheeks and end caps carry no controls);
 * - a part face (a jog or platter top, a plate): every control on it or reaching over it, and a jog's centre
 *   display or record label.
 *
 * The socket strip is where the 3D scene draws it (three/Stage.tsx `Sockets`: the rear strip centred on the back
 * wall, the front strip at the right-hand end of the front wall, `socketsNaturalWidth` wide); core/round11.test.ts
 * checks the two widths agree.
 */
import { jogDisplay } from './catalog/deck/jog';
import { ENGRAVING_MARGIN } from './arrange';
import { faceOf, surfaceInfo, surfaceOf, wallSize } from './defaults';
import { primExtent } from './primitives';
import { getModuleDef } from './registry';
import { resolveBuild, resolveModule } from './resolve';
import { engravingRect } from './rules/util';
import { deriveConnectors, socketsFit } from './system';
import type { PanelConnector } from './system';
import type { Build, EngravingSurface, JogPrim, Rect, ResolvedPrimitive } from './types';

/** something an engraving must not sit on */
export interface Obstacle extends Rect {
  kind: 'socket' | 'part' | 'control' | 'display' | 'engraving';
  /** plain name for a sentence: "the sockets", "Microphone", "the centre display" */
  label: string;
  moduleId?: string;
  engravingId?: string;
}

/** Clear strip kept between an engraving and anything it must not sit on, mm (as `fit.engraving-hidden` on the top). */
export const CLEAR_GAP = 3;
/** Clear strip kept from the edges of a wall, a side or a part face, mm */
export const EDGE_GAP = 1.5;

/* ------------------------------------------------------------------ */
/* the socket strips, as the 3D scene draws them                        */
/* ------------------------------------------------------------------ */

/** width one socket takes on the panel strip (three/textures `socketWidth`: the connector or its label, whichever is wider) */
const STRIP_W: Record<string, number> = {
  'xlr-pair': 52, 'mic-combo': 27, 'rca-pair': 27, 'rca-in-pair': 27, 'trs-pair': 31, 'phones-6.35': 17, 'phones-3.5': 14, 'usb-c': 16, 'usb-b': 16,
  'usb-a': 19, sd: 30, ethernet: 21, iec: 34, 'dc-in': 14, 'ground-post': 13, 'midi-din': 19,
};
const socketW = (s: PanelConnector): number => Math.max(STRIP_W[s.connector] ?? 20, s.label.length * 2.75 + 5);

/** the widest row when the sockets are shared out in two rows the way three/textures `socketRows` does */
function twoRowWidth(list: PanelConnector[]): number {
  const total = list.reduce((a, s) => a + socketW(s), 0);
  const first: PanelConnector[] = [];
  let acc = 0;
  for (const s of list) { if (acc + socketW(s) / 2 > total / 2) break; first.push(s); acc += socketW(s); }
  const rows = [first, list.slice(first.length)];
  return Math.max(...rows.map((r) => r.reduce((a, s) => a + socketW(s), 0)));
}

/**
 * Where the sockets of one wall are drawn, in that wall's ENGRAVING frame (the back wall seen from behind), or null
 * when the wall has none. Covers the whole height of the wall (the strip fills the flat band of it).
 */
export function socketStrip(build: Pick<Build, 'chassis' | 'system' | 'base'>, face: 'front' | 'rear'): Rect | null {
  let list: PanelConnector[];
  try { list = deriveConnectors(build.system, build.base).filter((c) => c.face === face); } catch { return null; }
  if (list.length === 0) return null;
  const ch = build.chassis;
  const wall = wallSize(ch, face);
  const W = wall.fullWidth; const corner = Math.max(0, Number(ch.corner) || 0);
  const maxW = Math.max(60, W - corner * 2 - 10);
  let rows: number | undefined;
  try { rows = socketsFit(build)[face].rows === 2 && list.length > 1 ? 2 : 1; } catch { rows = undefined; }
  const total = rows === 2 ? twoRowWidth(list) : list.reduce((a, s) => a + socketW(s), 0);
  const cap = face === 'rear' && maxW > 260 ? maxW - 40 : maxW;
  const w = Math.round(Math.min(cap, Math.max(80, total * 1.25)));
  if (face === 'front') {
    // the right-hand end of the front wall, as the DJ sees it
    const right = W - corner - 14;
    return { x: right - w, y: 0, w, h: wall.fullHeight };
  }
  // centred on the back wall; the lock slot sits beside it (to the right as seen from behind) when there is room
  const lock = maxW - w >= 40 ? 20 : 0;
  return { x: W / 2 - w / 2, y: 0, w: w + lock, h: wall.fullHeight };
}

/* ------------------------------------------------------------------ */
/* what to keep clear of                                                */
/* ------------------------------------------------------------------ */

/** the area a control really takes on the faceplate (its body, not the padding of its section) */
function primRect(p: ResolvedPrimitive): Rect {
  const ext = primExtent(p.prim);
  const turned = Math.abs(Math.round(p.frot / 90)) % 2 === 1;
  const w = turned ? ext.h : ext.w; const h = turned ? ext.w : ext.h;
  return { x: p.fx - w / 2, y: p.fy - h / 2, w, h };
}

const overlaps = (a: Rect, b: Rect, min = 0): boolean =>
  Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x) > min && Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y) > min;

/**
 * Everything an engraving on `surface` must keep clear of, in that surface's own frame. Other engravings on the
 * same surface are included unless `opts.engravings` is false (`opts.except` leaves one out: the one being placed).
 */
export function surfaceObstacles(build: Build, surface: EngravingSurface | undefined, opts: { except?: string; engravings?: boolean } = {}): Obstacle[] {
  const s = surfaceOf({ surface });
  const info = surfaceInfo(build, s);
  if (!info) return [];
  const out: Obstacle[] = [];
  const W = info.w;
  if (s === 'top') {
    for (const m of resolveBuild(build).modules) {
      if (m.face !== 'top') continue;
      out.push({ ...m.bounds, kind: 'part', label: m.def.name, moduleId: m.placed.id });
    }
  } else if (s === 'front' || s === 'rear') {
    const strip = socketStrip(build, s);
    if (strip) out.push({ ...strip, kind: 'socket', label: 'the sockets' });
    for (const p of build.modules) {
      if (faceOf(p) !== s) continue;
      const def = getModuleDef(p.type);
      if (!def) continue;
      let b: Rect;
      try { b = resolveModule(p, def, build).bounds; } catch { continue; }
      // wall parts count x from the body's left as the DJ sees it, also on the back wall; the back wall's
      // engraving frame is seen from behind
      out.push({ x: s === 'rear' ? W - (b.x + b.w) : b.x, y: b.y, w: b.w, h: b.h, kind: 'part', label: def.name, moduleId: p.id });
    }
  } else if (typeof s === 'object') {
    const x0 = info.x0 ?? 0; const y0 = info.y0 ?? 0;
    const face: Rect = { x: x0, y: y0, w: info.w, h: info.h };
    const r = resolveBuild(build);
    for (const m of r.modules) {
      if (m.face !== 'top' || !overlaps(m.bounds, face)) continue;
      for (const p of m.primitives) {
        if (p.prim.kind === 'label') continue;
        if (p.prim.kind === 'jog' && m.placed.id === s.part) {
          // the face itself: only what sits in its middle is in the way
          const jog = p.prim as JogPrim;
          const d = jogDisplay(jog);
          const share = Math.max(d ? d.size : 0, jog.labelDisc ? 0.33 : 0);
          if (share > 0) {
            const size = jog.diameter * share;
            out.push({ x: info.w / 2 - size / 2, y: info.h / 2 - size / 2, w: size, h: size, kind: 'display', label: d ? 'the centre display' : 'the record label', moduleId: m.placed.id });
          }
          continue;
        }
        const pr = primRect(p);
        if (!overlaps(pr, face)) continue;
        out.push({ x: pr.x - x0, y: pr.y - y0, w: pr.w, h: pr.h, kind: 'control', label: m.def.name, moduleId: m.placed.id });
      }
    }
  }
  if (opts.engravings !== false) {
    const key = JSON.stringify(s);
    for (const e of build.engravings ?? []) {
      if (e.id === opts.except || JSON.stringify(surfaceOf(e)) !== key) continue;
      const box = engravingBox(e);
      out.push({ ...box, kind: 'engraving', label: 'another engraving', engravingId: e.id });
    }
  }
  return out;
}

/**
 * The rectangle an engraving covers on its own surface: its text (rules/util `engravingRect`), or for a picture
 * (`art`, round 11) a square of its height until the picture's own proportions are known to core.
 */
export function engravingBox(e: Build['engravings'][number]): Rect {
  if (e.art) {
    const s = Math.max(0, Number(e.size) || 0);
    return { x: e.x - s / 2, y: e.y - s / 2, w: s, h: s };
  }
  return engravingRect(e);
}

/* ------------------------------------------------------------------ */
/* the nearest clear spot                                               */
/* ------------------------------------------------------------------ */

/**
 * The centre of the clear spot nearest to `near` (default: the middle of the surface) where a `w` x `h` mm text box
 * fits on `surface` (inside its edges, inside the circle on a disc) and clears every obstacle by `CLEAR_GAP` mm.
 * Null when there is none at that size (the caller may try a smaller text, or keep it where it is).
 * `opts.except` = the id of the engraving being placed (it does not block itself); `opts.engravings: false` ignores
 * the other engravings.
 */
export function clearSpotOn(build: Build, surface: EngravingSurface | undefined, w: number, h: number, near?: { x: number; y: number }, opts: { except?: string; engravings?: boolean } = {}): { x: number; y: number } | null {
  const info = surfaceInfo(build, surfaceOf({ surface }));
  if (!info || !(w > 0) || !(h > 0)) return null;
  const top = info.kind === 'top';
  const edge = top ? ENGRAVING_MARGIN : EDGE_GAP;
  const lo = { x: edge + w / 2, y: edge + h / 2 }; const hi = { x: info.w - edge - w / 2, y: info.h - edge - h / 2 };
  if (hi.x < lo.x - 0.001 || hi.y < lo.y - 0.001) return null;
  const want = near ?? { x: info.w / 2, y: info.h / 2 };
  const target = { x: Math.min(hi.x, Math.max(lo.x, want.x)), y: Math.min(hi.y, Math.max(lo.y, want.y)) };
  const blocks = surfaceObstacles(build, surface, opts).map((o) => ({ x: o.x - CLEAR_GAP - w / 2, y: o.y - CLEAR_GAP - h / 2, w: o.w + CLEAR_GAP * 2 + w, h: o.h + CLEAR_GAP * 2 + h }));
  const r = info.w / 2 - edge;
  const fits = (x: number, y: number): boolean => {
    if (x < lo.x - 0.001 || x > hi.x + 0.001 || y < lo.y - 0.001 || y > hi.y + 0.001) return false;
    // a disc: every corner of the box inside the circle
    if (info.round) for (const [dx, dy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) if (Math.hypot(x + (dx * w) / 2 - info.w / 2, y + (dy * h) / 2 - info.h / 2) > r + 0.001) return false;
    // strictly inside a grown obstacle = too close (its edge itself is fine)
    return !blocks.some((b) => x > b.x + 0.001 && x < b.x + b.w - 0.001 && y > b.y + 0.001 && y < b.y + b.h - 0.001);
  };
  const round2 = (v: number): number => Math.round(v * 100) / 100;
  if (fits(target.x, target.y)) return { x: round2(target.x), y: round2(target.y) };
  // the nearest free point lies on an edge of a grown obstacle or of the usable area: try those lines against the
  // target's own row and column, and their crossings, nearest first
  const xs = new Set<number>([target.x, lo.x, hi.x]); const ys = new Set<number>([target.y, lo.y, hi.y]);
  for (const b of blocks) { xs.add(b.x); xs.add(b.x + b.w); ys.add(b.y); ys.add(b.y + b.h); }
  const cand: Array<[number, number, number]> = [];
  for (const x of xs) for (const y of ys) cand.push([Math.hypot(x - target.x, y - target.y) + Math.hypot(x - want.x, y - want.y) * 1e-6, x, y]);
  if (info.round) {
    // a disc's own edge is curved: a fine grid as well
    const step = Math.max(1, info.w / 120);
    for (let x = lo.x; x <= hi.x + 0.001; x += step) for (let y = lo.y; y <= hi.y + 0.001; y += step) cand.push([Math.hypot(x - target.x, y - target.y), x, y]);
  }
  cand.sort((a, b) => a[0] - b[0]);
  for (const [, x, y] of cand) if (fits(x, y)) return { x: round2(x), y: round2(y) };
  return null;
}

/** true when an engraving's text box sits on something it must keep clear of on its own surface (the obstacles it covers) */
export function engravingCovers(build: Build, e: Build['engravings'][number]): Obstacle[] {
  const box = engravingBox(e);
  if (!(box.w > 0) || !(box.h > 0)) return [];
  return surfaceObstacles(build, surfaceOf(e), { engravings: false }).filter((o) => overlaps(o, box, 0.5));
}
