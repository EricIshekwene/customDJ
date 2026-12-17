/** FIT — does everything physically fit on the faceplate, and is the unit a sensible size to carry? */
import { findFreeSpot, fitChassis } from '../arrange';
import { primExtent } from '../primitives';
import { estimateWeightKg } from '../pricing/engine';
import { rectsOverlap } from '../resolve';
import type { Build, Issue, Rect, ResolvedBuild, ResolvedModule, Rule } from '../types';
import {
  ALL_BASES, HEAVY_KG, MAX_CHASSIS_SLACK, MAX_DEPTH, MAX_WIDTH, contrast, darkenedLuminance, engravingRect, issue, luminanceOf, rule, withFixes,
} from './util';
import type { LabelledFix } from './util';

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

const outOfBounds: Rule = rule('fit.out-of-bounds', ALL_BASES, (r) => {
  const { width, depth } = r.build.chassis;
  const off = r.modules.filter((m) => m.bounds.x < -EPS || m.bounds.y < -EPS || m.bounds.x + m.bounds.w > width + EPS || m.bounds.y + m.bounds.h > depth + EPS);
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

const overlap: Rule = rule('fit.overlap', ALL_BASES, (r) => {
  const out: Issue[] = [];
  for (let i = 0; i < r.modules.length; i++) for (let j = i + 1; j < r.modules.length; j++) {
    const a = r.modules[i]; const b = r.modules[j];
    if (!rectsOverlap(a.bounds, b.bounds, -EPS)) continue;
    const [first, second] = a.placed.id < b.placed.id ? [a, b] : [b, a];
    const same = first.def.name === second.def.name;
    const sameSpot = same && tagged(first) === tagged(second);
    const spot = first.def.scope === 'deck' ? `Deck ${first.placed.deck ?? 1}: two` : first.def.scope === 'channel' ? `Channel ${first.placed.channel ?? 1}: two` : 'Two';
    out.push(issue('fit.overlap', {
      subject: `${first.placed.id}+${second.placed.id}`, severity: 'error', category: 'fit', moduleIds: [first.placed.id, second.placed.id],
      title: sameSpot ? `${spot} ${first.def.name} sections overlap` : `${tagged(first)} overlaps ${tagged(second)}`,
      detail: 'Two sections are sitting on top of each other, so their controls would collide. Drag one away or tidy the whole layout.',
      fix: { kind: 'autoArrange', label: 'Tidy the layout' },
    }));
  }
  return out;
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
  return r.modules.filter((m) => covers(m.bounds, box) && m.primitives.some((p) => p.prim.kind !== 'label' && covers(primRect(p), box)));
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
    if (r.modules.some((m) => covers(m.bounds, placed, EPS))) continue;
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

export const fitRules: Rule[] = [outOfBounds, overlap, tooBig, engravingOffPlate, engravingHidden, engravingContrast, unusedSpace, heavy];
