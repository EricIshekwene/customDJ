/** FIT — does everything physically fit on the faceplate, and is the unit a sensible size to carry? */
import { findFreeSpot, fitChassis } from '../arrange';
import { SIZE_LIMITS, engravingLimits, onTopSurface, packSocketRows, rearSupport, surfaceInfo, surfaceOf, tiltRise, wallSize } from '../defaults';
import { clearSpotOn, engravingBox, engravingCovers } from '../spots';
import { SOCKET_GAP, SOCKET_SIZE, deriveConnectors, socketsFit } from '../system';
import type { SocketsFit } from '../system';
import { primExtent } from '../primitives';
import { estimateWeightKg } from '../pricing/engine';
import { rectsOverlap } from '../resolve';
import type { Build, Issue, Rect, ResolvedBuild, ResolvedModule, Rule, SystemSpec } from '../types';
import {
  ALL_BASES, HEAVY_KG, MAX_CHASSIS_SLACK, MAX_DEPTH, MAX_WIDTH, contrast, darkenedLuminance, issue, luminanceOf, rule, withFixes,
} from './util';
import type { LabelledFix } from './util';
import { severityFor } from './policy';
import { bandCuts, nearestBandStop } from '../links/band';
import { partCornerClip } from '../links/corner';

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
  const out = off.map((m) => issue('fit.out-of-bounds', {
    subject: m.placed.id, severity: 'error', category: 'fit', moduleIds: [m.placed.id],
    title: `${tagged(m)} hangs off the faceplate`,
    detail: 'Part of this section sits outside the edge of the unit, so it cannot be built. Move it back in or let the chassis grow to fit.',
    fix,
  }));
  // LINKS14: a round corner never clips a part (its real controls against the corner radius; link `on-body`). On a
  // build that follows a real unit the corner is our estimate, so it is only a note there.
  if (off.length === 0 && (r.build.chassis.corner ?? 0) > 0) {
    const severity = severityFor(r, 'error', 'info');
    for (const m of onTop(r)) {
      if (partCornerClip(r.build.chassis, m) <= EPS) continue;
      out.push(issue('fit.out-of-bounds', {
        subject: `${m.placed.id}:corner`, severity, category: 'fit', moduleIds: [m.placed.id],
        title: `The round corner clips ${tagged(m)}`,
        detail: `The body's ${Math.round(r.build.chassis.corner)} mm round corner cuts into this part. Move it in from the corner, make the corner smaller, or let the chassis grow.`,
        fix: { kind: 'setChassis', patch: { corner: cornerThatClears(r, m) }, label: 'Make the corner smaller' },
      }));
    }
  }
  return out;
});

/** the largest corner radius (whole mm) that clears this part */
function cornerThatClears(r: ResolvedBuild, m: ResolvedModule): number {
  for (let c = Math.floor(r.build.chassis.corner); c > 0; c--) if (partCornerClip({ ...r.build.chassis, corner: c }, m) <= EPS) return c;
  return 0;
}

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

/**
 * Part rectangles that overlap while no control collides: allowed, said once, never an issue.
 * Round 15 (UC10): a real unit as it loaded (`inspiredBy`, nothing moved by hand) is laid out like the real one, so
 * its own shared space is not raised at all. Otherwise the note names the parts (the first pairs, then how many more),
 * and `moduleIds` lists every one so the build check can show them on the model.
 */
const sharedSpace: Rule = rule('fit.shared-space', ALL_BASES, (r) => {
  if (r.build.inspiredBy && !r.build.handArranged) return [];
  const pairs = overlappingPairs(onTop(r)).filter(([a, b]) => !controlsCollide(a, b));
  if (pairs.length === 0) return [];
  const ids = [...new Set(pairs.flatMap(([a, b]) => [a.placed.id, b.placed.id]))];
  const [a, b] = pairs[0];
  const named = pairs.slice(0, 3).map(([x, y]) => `${tagged(x)} and ${tagged(y)}${fullyInside(x.bounds, y.bounds) ? ' (one sits right on the other)' : ''}`);
  const more = pairs.length - named.length;
  const which = pairs.length === 1 ? '' : ` They are ${named.join('; ')}${more > 0 ? `; and ${more} more ${more === 1 ? 'pair' : 'pairs'}` : ''}.`;
  return [issue('fit.shared-space', {
    severity: 'info', category: 'fit', moduleIds: ids,
    title: pairs.length === 1 ? `${tagged(a)} and ${tagged(b)} share space` : `${ids.length} parts share space`,
    detail: `These parts share space.${which} Fine if it is what you want. No control touches another one, but printed labels of one part may sit under the other.`,
  })];
});
/** true when one rectangle lies wholly inside the other (parts on top of each other, not just close) */
export function fullyInside(a: { x: number; y: number; w: number; h: number }, b: { x: number; y: number; w: number; h: number }): boolean {
  const inside = (p: typeof a, q: typeof a): boolean => p.x >= q.x - 0.01 && p.y >= q.y - 0.01 && p.x + p.w <= q.x + q.w + 0.01 && p.y + p.h <= q.y + q.h + 0.01;
  return inside(a, b) || inside(b, a);
}

/**
 * Round 15 (S5): the words for two parts left nearer than the usual gap, true to how near they are: on top of each
 * other (one inside the other), overlapping, or only closer than usual. For the "Set your way" list and Review.
 */
export function spacingWords(a: { x: number; y: number; w: number; h: number }, b: { x: number; y: number; w: number; h: number }): { title: string; kept: string } {
  if (fullyInside(a, b)) return { title: 'Parts on top of each other', kept: 'Left on top of each other' };
  if (rectsOverlap(a, b, -EPS)) return { title: 'Parts overlap', kept: 'Left overlapping' };
  return { title: 'Parts closer than usual', kept: 'Left closer together than the usual gap' };
}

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
          ? `This part needs ${Math.ceil(h)} mm of wall and the ${WALL_WORD[wall]} has ${Math.floor(size.height)} mm. Make the body taller in Build, Body, or put the part on the top.`
          : tooWide ? `This part is ${Math.ceil(w)} mm wide and the ${WALL_WORD[wall]} has ${Math.floor(size.width)} mm. Make the body wider or put the part on the top.`
            : `Part of it sits past the edge of the ${WALL_WORD[wall]}, so it cannot be built. Slide it back onto the wall.`,
        fix,
      }));
    }
  }
  return out;
});

/**
 * Review R4-15: the sockets must fit the wall they sit on. `socketsFit(build)` (core/system) decides: the tallest
 * socket on each wall against that wall's usable height (margins, an inset tray and a raised rear counted).
 * The fix sets the shell to `minHeight`, the height at which everything fits.
 */
const socketsOnWall: Rule = rule('fit.sockets', ALL_BASES, (r) => {
  if (r.build.modules.length === 0) return [];
  let fit: SocketsFit;
  try { fit = socketsFit(r.build); } catch { return []; }
  if (fit.fits) return [];
  const tooLow = !fit.rear.heightFits || !fit.front.heightFits;
  // round 13: a row is as tall as its own tallest socket (tall ones in one row, short ones stacked in the other), as on
  // real back panels (the Xone:92 style's two rows). The width check is that packing's, not one row of the tallest.
  const packed = tooLow ? null : packedWidths(r.build);
  if (packed && packed.front.fits && packed.rear.fits) return [];
  const wall = tooLow ? (!fit.rear.heightFits ? 'rear' : 'front') : (!fit.rear.widthFits ? 'rear' : 'front');
  const side = fit[wall];
  const where = wall === 'rear' ? 'back' : 'front';
  // on a build that follows a real unit the body is our estimate of one that exists, so it is only a note
  const severity = severityFor(r, 'error', 'info');
  if (tooLow) {
    const height = r.build.chassis.height;
    const need = Math.min(SIZE_LIMITS.height[1], Math.max(Math.ceil(fit.minHeight), Math.round(height) + 1));
    let label = 'tallest';
    try { label = deriveConnectors(r.build.system, r.build.base).find((c) => c.connector === side.tallest && c.face === wall)?.label ?? label; } catch { /* keep the plain word */ }
    return [issue('fit.sockets', {
      severity, category: 'fit',
      title: `The sockets do not fit a ${Math.round(height)} mm tall body`,
      detail: `The ${label} socket needs ${Math.round(side.needed)} mm on the ${where} wall and only ${Math.max(0, Math.round(side.available))} mm is usable. Make the body taller, or pick smaller sockets in the Connect step.`,
      fix: { kind: 'setChassis', patch: { height: need }, label: `Make the body ${need} mm tall` },
    })];
  }
  // R5-7: too many sockets side by side for the wall
  const width = r.build.chassis.width;
  const packedSide = packed?.[wall];
  const minWidth = packed ? Math.max(packed.front.width ? packed.front.width + packed.front.margin : 0, packed.rear.width ? packed.rear.width + packed.rear.margin : 0) : fit.minWidth;
  const need = Math.ceil(minWidth / 2) * 2;
  const fixes: LabelledFix[] = [];
  if (need <= SIZE_LIMITS.width[1]) fixes.push({ kind: 'setChassis', patch: { width: need }, label: `Make the body ${need - Math.round(width)} mm wider` });
  const fewer = fewerSockets(r.build.system);
  if (fewer) fixes.push({ kind: 'setSystem', patch: fewer.patch, label: fewer.label });
  return [withFixes(issue('fit.sockets', {
    severity, category: 'fit',
    title: `The sockets do not fit along the ${where} of a ${Math.round(width)} mm wide body`,
    detail: `The sockets on the ${where} wall need ${Math.round(packedSide?.width ?? side.neededWidth)} mm side by side${(packedSide?.rows ?? side.rows) > 1 ? ' in two rows' : ''} and only ${Math.max(0, Math.round(side.availableWidth))} mm is usable. Make the body wider, or use fewer sockets in the Connect step.`,
  }), fixes)];
});

/** round 13: the sockets of each wall packed in rows of their own heights (`packSocketRows`), with the wall's end margins */
function packedWidths(build: Build): Record<'front' | 'rear', { rows: number; width: number; fits: boolean; margin: number }> {
  const sockets = deriveConnectors(build.system, build.base);
  const side = (face: 'front' | 'rear') => {
    const wall = wallSize(build.chassis, face);
    const sizes = sockets.filter((c) => c.face === face).flatMap((c) => (SOCKET_SIZE[c.connector] ? [SOCKET_SIZE[c.connector]] : []));
    return { ...packSocketRows(sizes, wall, SOCKET_GAP), margin: wall.fullWidth - wall.width };
  };
  return { front: side('front'), rear: side('rear') };
}

/** the one socket choice that frees the most room on the back wall (the system as plain choices; null when nothing can go) */
function fewerSockets(s: SystemSpec): { patch: Partial<SystemSpec>; label: string } | null {
  if (s.masterOut.length > 1) return { patch: { masterOut: s.masterOut.slice(0, 1) }, label: 'Fewer outputs' };
  if (s.boothOut) return { patch: { boothOut: false }, label: 'No booth output' };
  if (s.lineInputs > 0) return { patch: { lineInputs: s.lineInputs - 1 }, label: 'One input fewer' };
  if (s.phonoInputs > 0) return { patch: { phonoInputs: s.phonoInputs - 1 }, label: 'One input fewer' };
  if (s.micInputs > 1) return { patch: { micInputs: s.micInputs - 1 }, label: 'One mic input fewer' };
  if (s.usbPorts > 1) return { patch: { usbPorts: s.usbPorts - 1 }, label: 'One USB port fewer' };
  return null;
}

/**
 * Round 8: a tilted unit needs something under its rear edge. Rear legs fit themselves by default (`rearLegs` 'auto');
 * this speaks up only when the person switched them off.
 */
const tiltSupport: Rule = rule('body.tilt-support', ALL_BASES, (r) => {
  const support = rearSupport(r.build.chassis);
  if (!support.needed || support.held) return [];
  const rise = Math.round(tiltRise(r.build.chassis));
  return [withFixes(issue('body.tilt-support', {
    severity: 'warning', category: 'fit',
    title: 'The tilted body has nothing holding the rear up',
    detail: `A ${r.build.chassis.tilt}° tilt lifts the rear edge ${rise} mm off the desk, and the rear legs are switched off. Add rear legs or a wedge, or set the tilt back to flat.`,
  }), [
    { kind: 'setChassis', patch: { rearLegs: 'legs' }, label: 'Add rear legs' },
    { kind: 'setChassis', patch: { rearLegs: 'wedge' }, label: 'Use a wedge' },
    { kind: 'setChassis', patch: { tilt: 0 }, label: 'Make it flat' },
  ])];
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
    const box = engravingBox({ ...e, size });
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
    // round 8: text on a wall, a side or a part face is kept on its surface by the store; only the top panel is checked here
    if (!onTopSurface(e)) continue;
    const box = engravingBox(e);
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
    const fitted = engravingBox({ ...e, size });
    const moveIn: Partial<Engraving> = {
      x: round1(clampTo(e.x, ENGRAVING_GAP + fitted.w / 2, width - ENGRAVING_GAP - fitted.w / 2)),
      y: round1(clampTo(e.y, ENGRAVING_GAP + fitted.h / 2, depth - ENGRAVING_GAP - fitted.h / 2)),
    };
    if (size !== e.size) moveIn.size = size;
    const free = freeSpotFor(r, { ...e, ...moveIn });
    const shown = quoted(e, 18);
    const base = issue('fit.engraving-off-plate', {
      subject: e.id, severity: 'warning', category: 'fit',
      title: e.art ? 'Your logo runs off the faceplate' : shown ? `Engraving "${shown}" runs off the faceplate` : 'An engraving is off the faceplate',
      detail: tooBig
        ? `At ${round1(e.size)} mm tall this text is about ${Math.round(Math.max(box.w, box.h))} mm long, more than the faceplate can hold, so the ends would be cut off. Make it smaller or shorten it in Build, Engraving.`
        : 'Part of this text sits outside the edge of the faceplate, so it would be cut off. Move it back in or make it smaller in Build, Engraving.',
    });
    const label = tooBig ? 'Shrink it to fit' : 'Move it back onto the faceplate';
    out.push({ ...withFixes(base, [{ kind: 'updateEngraving', engravingId: e.id, patch: free ? { ...moveIn, ...free } : moveIn, label }]), engravingId: e.id });
  }
  return out;
});

/**
 * Round 11: an engraving on a wall, a side or a part face that sits on the sockets, a wall part, a control or a
 * jog's centre display (user test: "it lets text sit on top of the sockets"). The fix moves it to the nearest clear
 * spot of the same surface, shrinking it when it has to (core/spots `clearSpotOn`).
 */
function hiddenOnSurface(r: ResolvedBuild, e: Engraving): Issue | null {
  const over = engravingCovers(r.build, e);
  if (over.length === 0) return null;
  const surface = surfaceOf(e);
  const sockets = over.some((o) => o.kind === 'socket');
  // a real part or control is named before what stands round it (a framed plate, an end cap)
  const named = over.filter((o) => o.kind !== 'socket');
  const real = named.filter((o) => o.moduleId);
  const others = [...new Set((real.length ? real : named).map((o) => o.label))];
  const what = [sockets ? 'the sockets' : '', others.length === 1 ? others[0] : others.length > 1 ? `${others.length} controls` : ''].filter(Boolean).join(' and ');
  const shown = quoted(e);
  const where = surfaceInfo(r.build, surface)?.label.toLowerCase() ?? 'this surface';
  let patch: Partial<Engraving> | undefined;
  const lo = engravingLimits(r.build, surface)[0];
  for (const scale of [1, 0.8, 0.65, 0.5, 0.4, 0.3]) {
    const size = scale === 1 ? e.size : round1(e.size * scale);
    if (scale < 1 && size < lo) break;
    const box = engravingBox({ ...e, size });
    const spot = clearSpotOn(r.build, surface, box.w, box.h, { x: e.x, y: e.y }, { except: e.id });
    if (!spot) continue;
    patch = { x: spot.x, y: spot.y, ...(scale < 1 ? { size } : {}) };
    break;
  }
  const base = issue('fit.engraving-hidden', {
    subject: e.id, severity: 'warning', category: 'fit', moduleIds: [...new Set(over.flatMap((o) => (o.moduleId ? [o.moduleId] : [])))],
    title: `${e.art ? 'Your logo' : shown ? `"${shown}"` : 'An engraving'} sits on ${what}`,
    detail: sockets
      ? `The sockets on the ${where} would cut through this engraving. Move it to a clear spot on the ${where} or make it smaller in the Engraving chapter.`
      : `Part of this engraving sits under ${others.length === 1 ? others[0] : others.slice(0, 3).join(', ')}, so it would be covered. Move it to a clear spot or make it smaller in the Engraving chapter.`,
  });
  const fix: LabelledFix | undefined = patch
    ? { kind: 'updateEngraving', engravingId: e.id, patch, label: patch.size !== undefined ? 'Shrink it and move it to a clear spot' : 'Move it to a clear spot' }
    : undefined;
  return { ...withFixes(base, [fix]), engravingId: e.id };
}

/** An engraving with a control sitting on top of it: it would be drilled through or hidden. */
const engravingHidden: Rule = rule('fit.engraving-hidden', ALL_BASES, (r) => {
  const out: Issue[] = [];
  for (const e of r.build.engravings ?? []) {
    if (!onTopSurface(e)) { const hit = hiddenOnSurface(r, e); if (hit) out.push(hit); continue; }
    const over = partsOver(r, engravingBox(e));
    if (over.length === 0) continue;
    const names = [...new Set(over.map((m) => m.def.name))];
    const shown = quoted(e);
    const free = freeSpotFor(r, e);
    const base = issue('fit.engraving-hidden', {
      subject: e.id, severity: 'warning', category: 'fit', moduleIds: over.map((m) => m.placed.id),
      title: `${e.art ? 'Your logo' : shown ? `"${shown}"` : 'An engraving'} is hidden under ${names.length === 1 ? names[0] : `${names.length} parts`}`,
      detail: `Part of this engraving sits under ${names.length === 1 ? names[0] : names.slice(0, 3).join(', ')}, so the controls would cover it. Move it to open space or make it smaller in Build, Engraving.`,
    });
    const fix: LabelledFix | undefined = free
      ? { kind: 'updateEngraving', engravingId: e.id, patch: free, label: free.size !== undefined ? 'Shrink it and move it to free space' : 'Move it to free space' }
      : undefined;
    out.push({ ...withFixes(base, [fix]), engravingId: e.id });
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
  const faceColour = ch.skin?.pattern && ch.skin.pattern !== 'none' ? ch.skin.colorA : ch.faceColor;
  const out: Issue[] = [];
  for (const e of r.build.engravings ?? []) {
    if (!e.text.trim()) continue;
    // the colour under the text: the faceplate on top, the body on a wall or a side. A part face has its own colours
    // (a platter, a record), which this rule does not know: no verdict there
    const on = surfaceOf(e);
    if (typeof on === 'object') continue;
    const surface = on === 'top' ? faceColour : ch.color;
    const where = on === 'top' ? 'faceplate' : 'body';
    const surfaceLum = luminanceOf(surface);
    const ink = surfaceLum > 0.3 ? DARK_INK : LIGHT_INK;
    const tone = surfaceLum > 0.3 ? 'dark' : 'light';
    const shown = quoted(e);
    if (e.style === 'engraved') {
      const cut = darkenedLuminance(surface, surfaceLum > 0.45 ? 0.38 : 0.62);
      if (contrast(cut, surfaceLum) >= MIN_ENGRAVING_CONTRAST) continue;
      const base = issue('look.engraving-contrast', {
        subject: e.id, severity: 'info', category: 'ergonomics',
        title: `Engraving "${shown}" is hard to see on a dark ${where}`,
        detail: 'A plain engraving is a cut with no colour of its own, so on a dark surface it only shows when light catches it. Fill it with a light colour (an inlay) if you want it to stand out.',
      });
      out.push({ ...withFixes(base, [{ kind: 'updateEngraving', engravingId: e.id, patch: { style: 'inlay', color: LIGHT_INK }, label: 'Fill it with a light colour' }]), engravingId: e.id });
      continue;
    }
    if (contrast(luminanceOf(e.color), surfaceLum) >= MIN_ENGRAVING_CONTRAST) continue;
    const base = issue('look.engraving-contrast', {
      subject: e.id, severity: 'warning', category: 'ergonomics',
      title: `Engraving "${shown}" is almost the colour of the ${where}`,
      detail: `The text colour is so close to the surface under it that it would be very hard to read. Pick a ${tone} colour in Build, Engraving.`,
    });
    out.push({ ...withFixes(base, [{ kind: 'updateEngraving', engravingId: e.id, patch: { color: ink }, label: `Use a ${tone} colour` }]), engravingId: e.id });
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

/**
 * LINK13 (LINKED-PARTS.md 4.4): the raised band at the back carries whole parts; its edge never runs through one.
 * The band controls snap the edge to a gap, so this speaks up for loaded builds (and, from round 14, forced ones).
 */
const bandCutsRule: Rule = rule('fit.band-cuts', ALL_BASES, (r) => {
  const cut = bandCuts(r);
  if (cut.length === 0) return [];
  const stop = nearestBandStop(r.build, r);
  const big = [...cut].sort((a, b) => b.bounds.w * b.bounds.h - a.bounds.w * a.bounds.h)[0];
  const what = `${tagged(big).replace(/^./, (c) => c.toLowerCase())}${cut.length > 1 ? ` and ${cut.length - 1} more` : ''}`;
  return [withFixes(issue('fit.band-cuts', {
    severity: 'warning', category: 'fit', moduleIds: cut.map((m) => m.placed.id),
    title: `The raised band's edge cuts ${what}`,
    detail: `The front edge of the raised band at the back runs through ${cut.length === 1 ? 'this part' : 'these parts'}, so part of it sits up on the band and part of it below. Move the edge to a gap between rows of parts, or move the part.`,
  }), [stop ? { kind: 'setChassis', patch: { rearRiseDepth: stop.share }, label: `Move the band edge to ${Math.round(stop.edge)} mm` } : undefined])];
});

export const fitRules: Rule[] = [outOfBounds, overlap, wallBounds, socketsOnWall, tiltSupport, tooBig, sharedSpace, engravingOffPlate, engravingHidden, engravingContrast, unusedSpace, heavy, bandCutsRule];
