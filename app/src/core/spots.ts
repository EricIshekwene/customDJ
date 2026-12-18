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
import { bodyShape, faceOf, surfaceInfo, surfaceOf, wallSize } from './defaults';
import { primExtent } from './primitives';
import { getModuleDef } from './registry';
import { resolveBuild, resolveModule } from './resolve';
import { engravingRect } from './rules/util';
import { deriveConnectors, socketRows, socketsFit } from './system';
import type { PanelConnector, SocketRows } from './system';
import type { Build, Engraving, EngravingSurface, JogPrim, Rect, ResolvedPrimitive } from './types';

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

/**
 * The widest row when the sockets are shared out in two rows (FIX14): the split core/system `socketRows` gives, the
 * one `socketsFit` checks and the 3D strip draws, each row measured as the strip draws a socket (`socketW`). A
 * socket the split leaves out (no cut-out size) counts in the first row.
 */
export function twoRowWidth(build: Pick<Build, 'chassis' | 'system' | 'base'>, face: 'front' | 'rear', list: PanelConnector[]): number {
  let slots: SocketRows['slots'] = [];
  try { slots = socketRows(build, face).slots; } catch { slots = []; }
  const rows = [0, 0];
  const left = [...list];
  for (const s of slots) {
    const i = left.findIndex((c) => c.connector === s.connector.connector && c.label === s.connector.label);
    if (i >= 0) left.splice(i, 1);
    rows[s.row === 1 ? 1 : 0] += socketW(s.connector);
  }
  rows[0] += left.reduce((a, s) => a + socketW(s), 0);
  return Math.max(...rows);
}
/** how wide the strip draws one socket: the connector itself or its label, whichever is wider */
export const stripSocketWidth = (s: PanelConnector): number => socketW(s);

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
  const total = rows === 2 ? twoRowWidth(build, face, list) : list.reduce((a, s) => a + socketW(s), 0);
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
/* the likeness details that stand on the walls (round 11, BODY.md)     */
/* ------------------------------------------------------------------ */

/**
 * Round 12 (R6-3): the round 11 likeness details that stand in front of a wall and would hide text on it, as
 * obstacles in that surface's engraving frame. The same sizes three/Likeness `likenessPlan` draws (three/surfaces
 * test keeps them in step):
 *  - end-cap brackets (capFeet, round feet): the outer 20 mm of each end of the front and back walls, and the front
 *    and back ends of each side;
 *  - the lit strip along the front edge of the top (ledStrip): the top 3.5 mm of the front wall;
 *  - framed plates behind groups of front-wall parts (frontPlates): 12 mm round the parts, 5 mm above and below.
 * The rib panels (frontRibs) are not obstacles: wall text is drawn on the face of the ribs (three/Surfaces.tsx).
 */
export function likenessObstacles(build: Build, surface: 'front' | 'rear' | 'left' | 'right'): Obstacle[] {
  const ch = build.chassis;
  const s = bodyShape(ch);
  const W = Number(ch.width) || 0, D = Number(ch.depth) || 0, H = Number(ch.height) || 0;
  const out: Obstacle[] = [];
  const wallH = (face: 'front' | 'rear'): number => wallSize(ch, face).fullHeight;
  if (s.capFeet && s.feet === 'round') {
    // brackets: 22.4 mm wide from 2.4 mm past each end inward, front ones 30.4 mm deep from 6.4 mm in front of the
    // front wall, back ones 27.6 mm deep from 3.6 mm behind the back wall; they run the whole height
    const inX = 20, front = { z0: D - 24, z1: D }, back = { z0: 0, z1: 24 };
    if (surface === 'front' || surface === 'rear') {
      const h = wallH(surface);
      out.push({ x: 0, y: 0, w: inX, h, kind: 'part', label: 'the end cap' }, { x: W - inX, y: 0, w: inX, h, kind: 'part', label: 'the end cap' });
    } else {
      // a side's own frame: the left side runs back to front, the right side front to back
      for (const r of [front, back]) {
        const x0 = surface === 'left' ? r.z0 : D - r.z1;
        out.push({ x: x0, y: 0, w: r.z1 - r.z0, h: H, kind: 'part', label: 'the end cap' });
      }
    }
  }
  if (surface !== 'front') return out;
  const edge = Math.max(3, Math.min(Number(ch.corner) || 0, 30)) + (s.endCaps === 'rails' ? 7.5 : s.endCaps === 'handles' ? 2 : 0) + (s.capFeet ? 13 : 0);
  if (s.ledStrip) out.push({ x: edge + 2, y: 0, w: Math.max(0, W - 2 * (edge + 2)), h: 3.5, kind: 'part', label: 'the light strip' });
  if (s.frontPlates) {
    const decks = s.sections.filter((q) => /deck/i.test(q.id) && q.y + q.h >= D - 1).map((q) => ({ x0: q.x, x1: q.x + q.w }));
    const onDeck = (x: number): boolean => !decks.length || decks.some((q) => x >= q.x0 && x <= q.x1);
    const parts: Rect[] = [];
    for (const p of build.modules) {
      if (faceOf(p) !== 'front') continue;
      const def = getModuleDef(p.type);
      if (!def) continue;
      try { parts.push(resolveModule(p, def, build).bounds); } catch { /* unreadable part */ }
    }
    parts.sort((a, b) => a.x - b.x);
    const fh = wallH('front');
    const push = (c: Rect): void => {
      const x0 = Math.max(edge, c.x - 12), x1 = Math.min(W - edge, c.x + c.w + 12);
      // likenessPlan works up from the underside (y0 >= 2.5, y1 <= H - 3.5); the wall frame runs down from the top
      const y0 = Math.max(3.5, c.y - 5), y1 = Math.min(fh - 2.5, c.y + c.h + 5);
      if (onDeck((x0 + x1) / 2) && x1 - x0 > 8 && y1 - y0 > 6) out.push({ x: x0, y: y0, w: x1 - x0, h: y1 - y0, kind: 'part', label: 'the front plate' });
    };
    let cur: Rect | null = null;
    for (const p of parts) {
      if (cur && p.x - (cur.x + cur.w) < 18) {
        const x1 = Math.max(cur.x + cur.w, p.x + p.w), y0 = Math.min(cur.y, p.y), y1 = Math.max(cur.y + cur.h, p.y + p.h);
        cur = { x: cur.x, y: y0, w: x1 - cur.x, h: y1 - y0 };
      } else { if (cur) push(cur); cur = { ...p }; }
    }
    if (cur) push(cur);
  }
  return out;
}

/**
 * Round 12 (R10-4): a jog's position marker at rest (12 o'clock on the wheel, turned with the part), in the part
 * face's frame: a 3 mm stripe from the label or the display out to the rim, an 8 mm sticker at 85 % of the radius,
 * or with neither the wheel's own index line. The same sizes three/Prims.tsx draws.
 */
function jogMarker(jog: JogPrim, frot: number, cx: number, cy: number): Rect | null {
  const R = jog.diameter / 2;
  const a = (frot * Math.PI) / 180;
  const ux = Math.sin(a), uy = -Math.cos(a);
  const along = (d0: number, d1: number, half: number, sign = 1): Rect => {
    const xs = [cx + sign * ux * d0, cx + sign * ux * d1], ys = [cy + sign * uy * d0, cy + sign * uy * d1];
    const x0 = Math.min(...xs) - half, y0 = Math.min(...ys) - half;
    return { x: x0, y: y0, w: Math.max(...xs) + half - x0, h: Math.max(...ys) + half - y0 };
  };
  if (jog.marker !== 'stripe' && jog.marker !== 'sticker') {
    // no marker of its own: the wheel's index line (three/Prims.tsx), 26 % of the radius long round 74 % out, at
    // 12 o'clock (6 o'clock when text runs round the rim); a record with a slipmat has none
    const slip = jog.top === 'vinyl' && typeof jog.slipmat === 'string' && /^#[0-9a-f]{3,8}$/i.test(jog.slipmat);
    if (slip || (jog.top === 'vinyl' && !jog.display && jog.center === 'screen-round')) return null;
    return along(R * 0.61, R * 0.87, Math.max(2, R * 0.045) / 2 + 0.5, jog.engraving ? -1 : 1);
  }
  if (jog.marker === 'sticker') return { x: cx + ux * R * 0.85 - 4, y: cy + uy * R * 0.85 - 4, w: 8, h: 8 };
  const d = jogDisplay(jog);
  const m0 = jog.labelDisc ? jog.diameter * 0.165 : Math.max(R * 0.2, d ? d.size * R + 2 : 0), m1 = R - 1;
  const xs = [cx + ux * m0, cx + ux * m1], ys = [cy + uy * m0, cy + uy * m1];
  const x0 = Math.min(...xs) - 1.5, y0 = Math.min(...ys) - 1.5;
  return { x: x0, y: y0, w: Math.max(...xs) + 1.5 - x0, h: Math.max(...ys) + 1.5 - y0 };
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
    out.push(...likenessObstacles(build, s));
  } else if (s === 'left' || s === 'right') {
    out.push(...likenessObstacles(build, s));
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
          const mark = jogMarker(jog, p.frot, info.w / 2, info.h / 2);
          if (mark) out.push({ ...mark, kind: 'control', label: jog.marker ? 'the position marker' : 'the index line', moduleId: m.placed.id });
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

/** A logo's width / height as the build keeps it (`artAspect`, round 12), 1 when an old build has none. */
export const logoAspect = (e: Pick<Engraving, 'artAspect'>): number =>
  typeof e.artAspect === 'number' && Number.isFinite(e.artAspect) ? Math.min(10, Math.max(0.1, e.artAspect)) : 1;

/**
 * The rectangle an engraving covers on its own surface: its text (rules/util `engravingRect`), or for a picture
 * (`art`) its height (`size`) by that times the picture's proportions (`artAspect`, R6-2), turned by `rot` the way
 * `engravingRect` turns text.
 */
export function engravingBox(e: Pick<Engraving, 'x' | 'y' | 'size' | 'text' | 'letterSpacing'> & Partial<Pick<Engraving, 'font' | 'rot' | 'art' | 'artAspect'>>): Rect {
  if (e.art) {
    const h0 = Math.max(0, Number(e.size) || 0), w0 = h0 * logoAspect(e);
    const a = ((Number(e.rot) || 0) * Math.PI) / 180;
    const w = Math.abs(w0 * Math.cos(a)) + Math.abs(h0 * Math.sin(a));
    const h = Math.abs(w0 * Math.sin(a)) + Math.abs(h0 * Math.cos(a));
    return { x: e.x - w / 2, y: e.y - h / 2, w, h };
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

/* ------------------------------------------------------------------ */
/* Round 15 (SF-4): quick spots that are clear of parts                 */
/* ------------------------------------------------------------------ */

/** a quick place for an engraving: its chip label and the text centre on the top */
export interface QuickSpot { id: string; label: string; x: number; y: number }

/**
 * The quick places for an engraving on the top (Top left .. Front right, and "By the jog wheel"), each moved to the
 * nearest spot where the whole text clears every part, socket and other engraving (`clearSpotOn`), so a one-tap
 * spot never puts the name under the crossfader. A spot with no clear place at this text size keeps its plain place
 * (the build check then says so). Two spots that end up in the same place are one chip.
 */
export function engravingQuickSpots(build: Build, e: Engraving, wheel?: { x: number; y: number; w: number; h: number; name: string } | null): QuickSpot[] {
  const { width, depth } = build.chassis;
  const box = engravingBox({ ...e, x: 0, y: 0 });
  const EDGE = 6;
  const hw = Math.min(box.w / 2, width / 2 - EDGE), hh = Math.min(box.h / 2, depth / 2 - EDGE);
  const half = (n: number): number => Math.round(n * 2) / 2;
  const plain = (x: number, y: number): { x: number; y: number } => ({
    x: half(Math.min(Math.max(x, EDGE + hw), width - EDGE - hw)), y: half(Math.min(Math.max(y, EDGE + hh), depth - EDGE - hh)),
  });
  const clear = (x: number, y: number): { x: number; y: number } => {
    const want = plain(x, y);
    const s = clearSpotOn(build, 'top', box.w, box.h, want, { except: e.id });
    return s ? { x: half(s.x), y: half(s.y) } : want;
  };
  const spots: QuickSpot[] = [
    { id: 'tl', label: 'Top left', ...clear(0, 0) },
    { id: 'tc', label: 'Top centre', ...clear(width / 2, 0) },
    { id: 'tr', label: 'Top right', ...clear(width, 0) },
    { id: 'fl', label: 'Front left', ...clear(0, depth) },
    { id: 'fc', label: 'Front centre', ...clear(width / 2, depth) },
    { id: 'fr', label: 'Front right', ...clear(width, depth) },
  ];
  if (wheel) {
    const cx = wheel.x + wheel.w / 2;
    const below = wheel.y + wheel.h + 3 + box.h / 2, above = wheel.y - 3 - box.h / 2;
    const y = below + box.h / 2 + EDGE <= depth ? below : above;
    spots.push({ id: 'wheel', label: `By the ${wheel.name}`, ...clear(cx, y) });
  }
  return spots.filter((s, i) => spots.findIndex((o) => Math.abs(o.x - s.x) < 1 && Math.abs(o.y - s.y) < 1) === i);
}
