/** FIT — does everything physically fit on the faceplate, and is the unit a sensible size to carry? */
import { findFreeSpot, fitChassis } from '../arrange';
import * as bodyDefaults from '../defaults';
import { SIZE_LIMITS, wallSize } from '../defaults';
import * as bodySystem from '../system';
import { deriveConnectors } from '../system';
import { primExtent } from '../primitives';
import { estimateWeightKg } from '../pricing/engine';
import { rectsOverlap } from '../resolve';
import type { Build, Issue, Rect, ResolvedBuild, ResolvedModule, Rule } from '../types';
import {
  ALL_BASES, HEAVY_KG, MAX_CHASSIS_SLACK, MAX_DEPTH, MAX_WIDTH, contrast, darkenedLuminance, engravingRect, issue, luminanceOf, rule, withFixes,
} from './util';
import type { LabelledFix } from './util';
import { severityFor } from './policy';

/** tolerance for floating point / grid snapping, mm */
const EPS = 0.01;

/**
 * "Jog wheel (deck 1)" / "Channel strip (channel 2)" / "Crossfader": the part with its place, so two rows about
 * different parts never read the same. Each row stays its own issue: these are separate physical problems.
 */
function tagged(m: ResolvedModule): string {
  if (m.def.scope === 'deck') return `${m.def.name} (deck ${m.placed.deck ?? 1})`;
  if (m.def.scope === 'channel') return `${m.def.name} (channel ${m.placed.channel ?? 1})`;
  return m.def.name;
}

/** the face a part sits on: 'top' unless the build says front or rear (R7 body features) */
const faceOfModule = (m: ResolvedModule): 'top' | 'front' | 'rear' => {
  const f = (m as { face?: unknown }).face ?? (m.placed as { face?: unknown }).face;
  return f === 'front' || f === 'rear' ? f : 'top';
};
const onTop = (r: ResolvedBuild): ResolvedModule[] => r.modules.filter((m) => faceOfModule(m) === 'top');
const WALL_WORD = { front: 'front wall', rear: 'rear wall' } as const;

const outOfBounds: Rule = rule('fit.out-of-bounds', ALL_BASES, (r) => {
  const { width, depth } = r.build.chassis;
  // parts on the front or rear wall are checked against that wall (fit.wall-bounds), never against the faceplate
  const off = onTop(r).filter((m) => m.bounds.x < -EPS || m.bounds.y < -EPS || m.bounds.x + m.bounds.w > width + EPS || m.bounds.y + m.bounds.h > depth + EPS);
  const fix: LabelledFix = { kind: 'fitChassis', label: 'Resize the chassis to fit' };
  // one row, one button: every part that hangs off is cured by the same fix, so they are never listed one by one
  if (off.length > 1) {
    return [issue('fit.out-of-bounds', {
      severity: 'error', category: 'fit', moduleIds: off.map((m) => m.placed.id),
      title: `${off.length} parts hang off the faceplate`,
      detail: `${off.length} parts sit partly outside the edge of the unit, so it cannot be built: ${listParts(off.map(tagged))}. Move them back in or let the chassis grow to fit them all.`,
      fix,
    })];
  }
  return off.map((m) => issue('fit.out-of-bounds', {
    subject: m.placed.id, severity: 'error', category: 'fit', moduleIds: [m.placed.id],
    title: `${tagged(m)} hangs off the faceplate`,
    detail: 'Part of this section sits outside the edge of the unit, so it cannot be built. Move it back in or let the chassis grow to fit.',
    fix,
  }));
});

/** "Jog wheel (deck 1), Crossfader and 3 more" */
function listParts(names: string[], max = 3): string {
  if (names.length <= max) return names.join(', ');
  return `${names.slice(0, max).join(', ')} and ${names.length - max} more`;
}

/** Clear strip kept between the controls of two different parts, mm */
export const CONTROL_CLEARANCE = 1;

/** the real footprint of one control: a circle for round controls, a rectangle for the rest */
type Shape = { round: true; cx: number; cy: number; rad: number } | { round: false; rect: Rect };
function shapeOf(p: ResolvedBuild['primitives'][number]): Shape | null {
  const prim = p.prim;
  if (prim.kind === 'label') return null;
  const pf = (prim as { face?: unknown }).face;
  if (pf === 'front' || pf === 'rear') return null; // drawn on a wall, takes no room on the faceplate
  const ext = primExtent(prim);
  if (!(ext.w > 0) || !(ext.h > 0)) return null;
  const round = prim.kind === 'jog' || prim.kind === 'knob' || prim.kind === 'encoder' || prim.kind === 'tonearm'
    || (prim.kind === 'button' && prim.shape === 'round' && Math.abs(ext.w - ext.h) < 0.01);
  if (round) return { round: true, cx: p.fx, cy: p.fy, rad: Math.max(ext.w, ext.h) / 2 };
  const turned = Math.abs(Math.round(p.frot / 90)) % 2 === 1;
  const w = turned ? ext.h : ext.w; const h = turned ? ext.w : ext.h;
  return { round: false, rect: { x: p.fx - w / 2, y: p.fy - h / 2, w, h } };
}

/** true when two controls are closer than `gap` mm (touching counts as clear at gap 0) */
function shapesCollide(a: Shape, b: Shape, gap: number): boolean {
  if (a.round && b.round) return Math.hypot(a.cx - b.cx, a.cy - b.cy) < a.rad + b.rad + gap - EPS;
  if (!a.round && !b.round) return rectsOverlap(a.rect, b.rect, gap - EPS);
  const c = (a.round ? a : b) as Extract<Shape, { round: true }>;
  const q = ((a.round ? b : a) as Extract<Shape, { round: false }>).rect;
  const nx = Math.min(Math.max(c.cx, q.x), q.x + q.w); const ny = Math.min(Math.max(c.cy, q.y), q.y + q.h);
  return Math.hypot(c.cx - nx, c.cy - ny) < c.rad + gap - EPS;
}

/**
 * Do the CONTROLS of two parts collide? Real gear tucks keys into the corners around a round platter, so the test is
 * on the real control footprints (with CONTROL_CLEARANCE between them), not on the rectangles of the two parts.
 * A part with nothing on it but print collides by its rectangle.
 */
export function controlsCollide(a: ResolvedModule, b: ResolvedModule, gap = CONTROL_CLEARANCE): boolean {
  const sa = a.primitives.map(shapeOf).filter((x): x is Shape => x !== null);
  const sb = b.primitives.map(shapeOf).filter((x): x is Shape => x !== null);
  if (sa.length === 0 || sb.length === 0) return true;
  return sa.some((x) => sb.some((y) => shapesCollide(x, y, gap)));
}

/** pairs of parts on one face whose rectangles overlap, lowest id first */
function overlappingPairs(list: ResolvedModule[]): Array<[ResolvedModule, ResolvedModule]> {
  const out: Array<[ResolvedModule, ResolvedModule]> = [];
  for (let i = 0; i < list.length; i++) for (let j = i + 1; j < list.length; j++) {
    const a = list[i]; const b = list[j];
    if (!rectsOverlap(a.bounds, b.bounds, -EPS)) continue;
    out.push(a.placed.id < b.placed.id ? [a, b] : [b, a]);
  }
  return out;
}

const overlap: Rule = rule('fit.overlap', ALL_BASES, (r) => {
  const out: Issue[] = [];
  const row = (first: ResolvedModule, second: ResolvedModule, wall?: 'front' | 'rear'): Issue => {
    const same = first.def.name === second.def.name;
    const sameSpot = same && tagged(first) === tagged(second);
    const spot = first.def.scope === 'deck' ? `Deck ${first.placed.deck ?? 1}: two` : first.def.scope === 'channel' ? `Channel ${first.placed.channel ?? 1}: two` : 'Two';
    return issue('fit.overlap', {
      subject: `${first.placed.id}+${second.placed.id}`, severity: 'error', category: 'fit', moduleIds: [first.placed.id, second.placed.id],
      title: sameSpot ? `${spot} ${first.def.name} sections overlap` : `${tagged(first)} overlaps ${tagged(second)}`,
      detail: wall
        ? `Two parts on the ${WALL_WORD[wall]} sit on top of each other. Slide one sideways until both are clear.`
        : 'Two sections are sitting on top of each other, so their controls would collide. Drag one away or tidy the whole layout.',
      fix: wall ? undefined : { kind: 'autoArrange', label: 'Tidy the layout' },
    });
  };
  // the faceplate: only a real collision of controls is an error (the shared-space note covers the rest)
  for (const [a, b] of overlappingPairs(onTop(r))) if (controlsCollide(a, b)) out.push(row(a, b));
  // a wall: parts are checked against the parts on the same wall only, by their rectangles
  for (const wall of ['front', 'rear'] as const) {
    for (const [a, b] of overlappingPairs(r.modules.filter((m) => faceOfModule(m) === wall))) out.push(row(a, b, wall));
  }
  return out;
});

/** Part rectangles that overlap while no control collides: allowed, said once, never an issue. */
const sharedSpace: Rule = rule('fit.shared-space', ALL_BASES, (r) => {
  const pairs = overlappingPairs(onTop(r)).filter(([a, b]) => !controlsCollide(a, b));
  if (pairs.length === 0) return [];
  const ids = [...new Set(pairs.flatMap(([a, b]) => [a.placed.id, b.placed.id]))];
  const [a, b] = pairs[0];
  return [issue('fit.shared-space', {
    severity: 'info', category: 'fit', moduleIds: ids,
    title: pairs.length === 1 ? `${tagged(a)} and ${tagged(b)} share space` : `${ids.length} parts share space`,
    detail: 'These parts share space. Fine if it is what you want. No control touches another one, but printed labels of one part may sit under the other.',
  })];
});

/**
 * Parts on the front or rear wall must sit inside that wall: x from the body's left edge, y down from the top edge of
 * the wall. The usable band comes from `wallSize` (defaults.ts).
 */
const wallBounds: Rule = rule('fit.wall-bounds', ALL_BASES, (r) => {
  const out: Issue[] = [];
  for (const wall of ['front', 'rear'] as const) {
    const parts = r.modules.filter((m) => faceOfModule(m) === wall);
    if (parts.length === 0) continue;
    let size: { width: number; height: number; x0: number; y0: number };
    try { size = wallSize(r.build.chassis, wall); } catch { continue; }
    for (const m of parts) {
      const { x, y, w, h } = m.bounds;
      const inside = x >= size.x0 - EPS && y >= size.y0 - EPS && x + w <= size.x0 + size.width + EPS && y + h <= size.y0 + size.height + EPS;
      if (inside) continue;
      const tooTall = h > size.height + EPS; const tooWide = w > size.width + EPS;
      const grow = Math.ceil(r.build.chassis.height + (h - size.height));
      const fix: LabelledFix | undefined = tooWide ? undefined
        : tooTall ? (grow <= SIZE_LIMITS.height[1] ? { kind: 'setChassis', patch: { height: grow }, label: `Make the body ${grow} mm tall` } : undefined)
          : { kind: 'moveModule', moduleId: m.placed.id, x: clampTo(x, size.x0, size.x0 + size.width - w), y: clampTo(y, size.y0, size.y0 + size.height - h), label: `Move it back onto the ${WALL_WORD[wall]}` };
      out.push(issue('fit.wall-bounds', {
        subject: m.placed.id, severity: 'error', category: 'fit', moduleIds: [m.placed.id],
        title: tooTall ? `${tagged(m)} is taller than the ${WALL_WORD[wall]}` : tooWide ? `${tagged(m)} is wider than the ${WALL_WORD[wall]}` : `${tagged(m)} runs off the ${WALL_WORD[wall]}`,
        detail: tooTall
          ? `This part needs ${Math.ceil(h)} mm of wall and the ${WALL_WORD[wall]} has ${Math.floor(size.height)} mm. Make the body taller in the Look step, or put the part on the top.`
          : tooWide ? `This part is ${Math.ceil(w)} mm wide and the ${WALL_WORD[wall]} has ${Math.floor(size.width)} mm. Make the body wider or put the part on the top.`
            : `Part of it sits past the edge of the ${WALL_WORD[wall]}, so it cannot be built. Slide it back onto the wall.`,
        fix,
      }));
    }
  }
  return out;
});

/** Room a socket needs on the rear wall, mm tall (the socket body plus its nut or flange) */
const SOCKET_HEIGHT: Record<string, number> = {
  iec: 20, 'xlr-pair': 24, 'mic-combo': 26, 'trs-pair': 12, 'rca-pair': 10, 'rca-in-pair': 10, ethernet: 14, 'dc-in': 10, 'usb-c': 4, 'usb-a': 6, 'ground-post': 8,
};

/** What `socketsFit(build)` (CORE-BODY) answers, in whichever of its shapes: undefined when it is not there or unreadable. */
function askSocketsFit(build: Build): { ok: boolean; need?: number } | undefined {
  const fn = (bodyDefaults as Record<string, unknown>).socketsFit ?? (bodySystem as Record<string, unknown>).socketsFit;
  if (typeof fn !== 'function') return undefined;
  try {
    const res = (fn as (b: Build) => unknown)(build);
    if (typeof res === 'boolean') return { ok: res };
    if (res && typeof res === 'object') {
      const o = res as Record<string, unknown>;
      const ok = typeof o.ok === 'boolean' ? o.ok : typeof o.fits === 'boolean' ? o.fits : typeof o.fit === 'boolean' ? o.fit : undefined;
      const need = [o.minHeight, o.needHeight, o.neededHeight, o.height, o.need].find((v): v is number => typeof v === 'number' && Number.isFinite(v) && v > 0);
      if (ok !== undefined) return { ok, need };
    }
  } catch { /* fall through to our own estimate */ }
  return undefined;
}

/**
 * Review R4-15: the sockets must fit the rear wall. `socketsFit(build)` decides when CORE-BODY provides it; until
 * then the tallest socket of the build (SOCKET_HEIGHT) plus 2 mm above and below must fit the body height.
 */
const socketsOnWall: Rule = rule('fit.sockets', ALL_BASES, (r) => {
  if (r.build.modules.length === 0) return [];
  let sockets: Array<{ connector: string; label: string }> = [];
  try { sockets = deriveConnectors(r.build.system, r.build.base); } catch { sockets = []; }
  if (sockets.length === 0) return [];
  const tallest = sockets.reduce((best, s) => ((SOCKET_HEIGHT[s.connector] ?? 12) > (SOCKET_HEIGHT[best.connector] ?? 12) ? s : best), sockets[0]);
  const own = (SOCKET_HEIGHT[tallest.connector] ?? 12) + 4;
  const asked = askSocketsFit(r.build);
  const height = r.build.chassis.height;
  const ok = asked ? asked.ok : height + EPS >= own;
  if (ok) return [];
  const need = Math.min(SIZE_LIMITS.height[1], Math.ceil(Math.max(asked?.need ?? 0, asked?.need ? 0 : own, height + 1)));
  // on a build that follows a real unit the shell height is our estimate of a body that exists, so it is only a note
  return [issue('fit.sockets', {
    severity: severityFor(r, 'error', 'info'), category: 'fit',
    title: `The sockets do not fit a ${Math.round(height)} mm tall body`,
    detail: `The ${tallest.label} socket and its neighbours need a rear wall about ${need} mm tall, and this body is ${Math.round(height)} mm. Make the body taller, or pick smaller sockets in the Connect step.`,
    fix: { kind: 'setChassis', patch: { height: need }, label: `Make the body ${need} mm tall` },
  })];
});

/** The size the chassis would get from the "fit" fix; cached per build because two rules ask for it. */
const fittedCache = new WeakMap<Build, { width: number; depth: number }>();
function fittedSize(r: ResolvedBuild): { width: number; depth: number } {
  const hit = fittedCache.get(r.build);
  if (hit) return hit;
  let size = { width: r.build.chassis.width, depth: r.build.chassis.depth };
  if (r.modules.length > 0) {
    try { const c = fitChassis(r.build, true).chassis; size = { width: c.width, depth: c.depth }; } catch { /* keep the current size */ }
  }
  fittedCache.set(r.build, size);
  return size;
}

/** The "shrink to fit" fix, only when pressing it would really change the chassis. */
function shrinkFix(r: ResolvedBuild): LabelledFix | undefined {
  const fitted = fittedSize(r);
  const { width, depth } = r.build.chassis;
  if (Math.abs(fitted.width - width) <= EPS && Math.abs(fitted.depth - depth) <= EPS) return undefined;
  if (fitted.width > width + EPS || fitted.depth > depth + EPS) return undefined; // it would grow, not shrink
  return { kind: 'fitChassis', label: 'Shrink the chassis to fit' };
}

const tooBig: Rule = rule('fit.too-big', ALL_BASES, (r) => {
  const { width, depth } = r.build.chassis;
  const wide = width > MAX_WIDTH; const deep = depth > MAX_DEPTH;
  if (!wide && !deep) return [];
  const what = wide && deep ? `${Math.round(width)} × ${Math.round(depth)} mm` : wide ? `${Math.round(width)} mm wide` : `${Math.round(depth)} mm deep`;
  // flagship four-deck units are wider than this, so it is a note about carrying it, never an issue
  return [issue('fit.too-big', {
    severity: 'info', category: 'fit',
    title: `At ${what}, this is hard to transport`,
    detail: `Anything over ${MAX_WIDTH} mm wide or ${MAX_DEPTH} mm deep will not fit standard flight cases or most DJ booths. Tighten the layout if you plan to gig with it.`,
    fix: shrinkFix(r),
  })];
});

const unusedSpace: Rule = rule('fit.unused-space', ALL_BASES, (r) => {
  if (r.modules.length === 0) return [];
  const { width, depth } = r.build.chassis;
  const face = width * depth;
  const fitted = fittedSize(r);
  const needed = fitted.width * fitted.depth;
  if (!(face > 0) || !(needed > 0) || face <= needed * (1 + MAX_CHASSIS_SLACK)) return [];
  const fix = shrinkFix(r);
  return [issue('fit.unused-space', {
    severity: 'info', category: 'fit',
    title: `The chassis is about ${Math.round((face / needed - 1) * 100)}% bigger than it needs to be`,
    detail: `Your sections would fit on ${Math.round(fitted.width)} × ${Math.round(fitted.depth)} mm. Open space is a valid look, but a tighter chassis is lighter, cheaper and easier to carry.`,
    fix,
  })];
});

/* ------------------------------- engravings ------------------------------- */

/** Clear strip kept between an engraving and the faceplate edge or the nearest part, mm */
const ENGRAVING_GAP = 3;
/** Smallest cap height a fix will shrink an engraving to, mm */
const MIN_ENGRAVING = 3;

type Engraving = Build['engravings'][number];

/** short quoted form of the text for a headline */
function quoted(e: Engraving, max = 14): string {
  const text = e.text.trim();
  return text.length > max ? `${text.slice(0, max - 1).trimEnd()}…` : text;
}

const clampTo = (v: number, lo: number, hi: number): number => (hi < lo ? (lo + hi) / 2 : Math.min(hi, Math.max(lo, v)));
const round1 = (v: number): number => Math.round(v * 10) / 10;

/** real overlap of two rectangles by more than `min` mm in both directions */
function covers(a: Rect, b: Rect, min = 0.5): boolean {
  return Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x) > min && Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y) > min;
}

/** the area a control really takes on the faceplate (its body, not the padding of its section) */
function primRect(p: ResolvedBuild['primitives'][number]): Rect {
  const ext = primExtent(p.prim);
  const turned = Math.abs(Math.round(p.frot / 90)) % 2 === 1;
  const w = turned ? ext.h : ext.w; const h = turned ? ext.w : ext.h;
  return { x: p.fx - w / 2, y: p.fy - h / 2, w, h };
}

/** modules with a control that sits on top of this engraving */
function partsOver(r: ResolvedBuild, box: Rect): ResolvedModule[] {
  if (!(box.w > 0) || !(box.h > 0)) return [];
  return onTop(r).filter((m) => covers(m.bounds, box) && m.primitives.some((p) => p.prim.kind !== 'label' && covers(primRect(p), box)));
}

/**
 * Where this engraving could go: the free spot nearest to where it is now, clear of every section and inside
 * the faceplate, at its own size or shrunk until it fits. Undefined when there is no room at any size.
 */
function freeSpotFor(r: ResolvedBuild, e: Engraving): Partial<Engraving> | undefined {
  const { width, depth } = r.build.chassis;
  for (const scale of [1, 0.8, 0.65, 0.5, 0.4, 0.3]) {
    const size = scale === 1 ? e.size : round1(e.size * scale);
    if (scale < 1 && size < MIN_ENGRAVING) break;
    const box = engravingRect({ ...e, size });
    const w = box.w + ENGRAVING_GAP * 2; const h = box.h + ENGRAVING_GAP * 2;
    if (w > width || h > depth) continue;
    let spot: { x: number; y: number };
    try { spot = findFreeSpot(r, w, h, undefined, { x: e.x, y: e.y }); } catch { continue; }
    const placed: Rect = { x: spot.x, y: spot.y, w, h };
    if (placed.x < 0 || placed.y < 0 || placed.x + w > width + EPS || placed.y + h > depth + EPS) continue;
    if (onTop(r).some((m) => covers(m.bounds, placed, EPS))) continue;
    const patch: Partial<Engraving> = { x: round1(spot.x + w / 2), y: round1(spot.y + h / 2) };
    if (scale < 1) patch.size = size;
    return patch;
  }
  return undefined;
}

/**
 * An engraving that runs off the faceplate. The whole text counts, not just its centre: 40 characters at
 * 30 mm are far wider than any faceplate even when the centre is in the middle.
 */
const engravingOffPlate: Rule = rule('fit.engraving-off-plate', ALL_BASES, (r) => {
  const { width, depth } = r.build.chassis;
  const out: Issue[] = [];
  for (const e of r.build.engravings ?? []) {
    const box = engravingRect(e);
    const centreOff = e.x < -EPS || e.y < -EPS || e.x > width + EPS || e.y > depth + EPS;
    const off = centreOff || box.x < -EPS || box.y < -EPS || box.x + box.w > width + EPS || box.y + box.h > depth + EPS;
    if (!off) continue;
    const tooBig = box.w + ENGRAVING_GAP * 2 > width || box.h + ENGRAVING_GAP * 2 > depth;
    // shrink until the text fits between the edges, then pull the centre back in
    let size = e.size;
    if (tooBig && box.w > 0 && box.h > 0) {
      const k = Math.min((width - ENGRAVING_GAP * 2) / box.w, (depth - ENGRAVING_GAP * 2) / box.h);
      size = Math.max(1, Math.floor(e.size * k * 10) / 10);
    }
    const fitted = engravingRect({ ...e, size });
    const moveIn: Partial<Engraving> = {
      x: round1(clampTo(e.x, ENGRAVING_GAP + fitted.w / 2, width - ENGRAVING_GAP - fitted.w / 2)),
      y: round1(clampTo(e.y, ENGRAVING_GAP + fitted.h / 2, depth - ENGRAVING_GAP - fitted.h / 2)),
    };
    if (size !== e.size) moveIn.size = size;
    const free = freeSpotFor(r, { ...e, ...moveIn });
    const shown = quoted(e, 18);
    const base = issue('fit.engraving-off-plate', {
      subject: e.id, severity: 'warning', category: 'fit',
      title: shown ? `Engraving "${shown}" runs off the faceplate` : 'An engraving is off the faceplate',
      detail: tooBig
        ? `At ${round1(e.size)} mm tall this text is about ${Math.round(Math.max(box.w, box.h))} mm long, more than the faceplate can hold, so the ends would be cut off. Make it smaller or shorten it in the Engrave step.`
        : 'Part of this text sits outside the edge of the faceplate, so it would be cut off. Move it back in or make it smaller in the Engrave step.',
    });
    const label = tooBig ? 'Shrink it to fit' : 'Move it back onto the faceplate';
    out.push({ ...withFixes(base, [{ kind: 'updateEngraving', engravingId: e.id, patch: free ? { ...moveIn, ...free } : moveIn, label }]), engravingId: e.id } as Issue);
  }
  return out;
});

/** An engraving with a control sitting on top of it: it would be drilled through or hidden. */
const engravingHidden: Rule = rule('fit.engraving-hidden', ALL_BASES, (r) => {
  const out: Issue[] = [];
  for (const e of r.build.engravings ?? []) {
    const over = partsOver(r, engravingRect(e));
    if (over.length === 0) continue;
    const names = [...new Set(over.map((m) => m.def.name))];
    const shown = quoted(e);
    const free = freeSpotFor(r, e);
    const base = issue('fit.engraving-hidden', {
      subject: e.id, severity: 'warning', category: 'fit', moduleIds: over.map((m) => m.placed.id),
      title: `${shown ? `"${shown}"` : 'An engraving'} is hidden under ${names.length === 1 ? names[0] : `${names.length} parts`}`,
      detail: `Part of this engraving sits under ${names.length === 1 ? names[0] : names.slice(0, 3).join(', ')}, so the controls would cover it. Move it to open space or make it smaller in the Engrave step.`,
    });
    const fix: LabelledFix | undefined = free
      ? { kind: 'updateEngraving', engravingId: e.id, patch: free, label: free.size !== undefined ? 'Shrink it and move it to free space' : 'Move it to free space' }
      : undefined;
    out.push({ ...withFixes(base, [fix]), engravingId: e.id } as Issue);
  }
  return out;
});

/** Contrast ratio under which text is hard to see on its surface (1 = same colour, 21 = black on white) */
const MIN_ENGRAVING_CONTRAST = 1.8;
const LIGHT_INK = '#f2f2f4';
const DARK_INK = '#161618';

/**
 * Text colour too close to the surface under it. The surface is the faceplate colour, or the main skin colour
 * when a skin is on. A plain "engraved" mark has no ink of its own: it is drawn as a darker cut, which almost
 * disappears on a dark faceplate.
 */
const engravingContrast: Rule = rule('look.engraving-contrast', ALL_BASES, (r) => {
  const ch = r.build.chassis;
  const surface = ch.skin?.pattern && ch.skin.pattern !== 'none' ? ch.skin.colorA : ch.faceColor;
  const surfaceLum = luminanceOf(surface);
  const ink = surfaceLum > 0.3 ? DARK_INK : LIGHT_INK;
  const tone = surfaceLum > 0.3 ? 'dark' : 'light';
  const out: Issue[] = [];
  for (const e of r.build.engravings ?? []) {
    if (!e.text.trim()) continue;
    const shown = quoted(e);
    if (e.style === 'engraved') {
      const cut = darkenedLuminance(surface, surfaceLum > 0.45 ? 0.38 : 0.62);
      if (contrast(cut, surfaceLum) >= MIN_ENGRAVING_CONTRAST) continue;
      const base = issue('look.engraving-contrast', {
        subject: e.id, severity: 'info', category: 'ergonomics',
        title: `Engraving "${shown}" is hard to see on a dark faceplate`,
        detail: 'A plain engraving is a cut with no colour of its own, so on a dark surface it only shows when light catches it. Fill it with a light colour (an inlay) if you want it to stand out.',
      });
      out.push({ ...withFixes(base, [{ kind: 'updateEngraving', engravingId: e.id, patch: { style: 'inlay', color: LIGHT_INK }, label: 'Fill it with a light colour' }]), engravingId: e.id } as Issue);
      continue;
    }
    if (contrast(luminanceOf(e.color), surfaceLum) >= MIN_ENGRAVING_CONTRAST) continue;
    const base = issue('look.engraving-contrast', {
      subject: e.id, severity: 'warning', category: 'ergonomics',
      title: `Engraving "${shown}" is almost the colour of the faceplate`,
      detail: `The text colour is so close to the surface under it that it would be very hard to read. Pick a ${tone} colour in the Engrave step.`,
    });
    out.push({ ...withFixes(base, [{ kind: 'updateEngraving', engravingId: e.id, patch: { color: ink }, label: `Use a ${tone} colour` }]), engravingId: e.id } as Issue);
  }
  return out;
});

const heavy: Rule = rule('fit.heavy', ALL_BASES, (r) => {
  const kg = estimateWeightKg(r);
  if (kg <= HEAVY_KG) return [];
  return [issue('fit.heavy', {
    severity: 'info', category: 'fit',
    title: `This build weighs about ${kg.toFixed(1)} kg`,
    detail: `Over ${HEAVY_KG} kg is a two-hand carry and needs a sturdy case. A smaller chassis or a lighter body material would bring it down.`,
  })];
});

export const fitRules: Rule[] = [outOfBounds, overlap, wallBounds, socketsOnWall, tooBig, sharedSpace, engravingOffPlate, engravingHidden, engravingContrast, unusedSpace, heavy];
