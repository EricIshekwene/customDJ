/** FIT — does everything physically fit on the faceplate, and is the unit a sensible size to carry? */
import { fitChassis } from '../arrange';
import { estimateWeightKg } from '../pricing/engine';
import { rectsOverlap } from '../resolve';
import type { Build, Issue, ResolvedBuild, Rule } from '../types';
import { ALL_BASES, HEAVY_KG, MAX_CHASSIS_SLACK, MAX_DEPTH, MAX_WIDTH, issue, rule } from './util';
import type { LabelledFix } from './util';

/** tolerance for floating point / grid snapping, mm */
const EPS = 0.01;

const outOfBounds: Rule = rule('fit.out-of-bounds', ALL_BASES, (r) => {
  const { width, depth } = r.build.chassis;
  return r.modules
    .filter((m) => m.bounds.x < -EPS || m.bounds.y < -EPS || m.bounds.x + m.bounds.w > width + EPS || m.bounds.y + m.bounds.h > depth + EPS)
    .map((m) => issue('fit.out-of-bounds', {
      subject: m.placed.id, severity: 'error', category: 'fit', moduleIds: [m.placed.id],
      title: `${m.def.name} hangs off the faceplate`,
      detail: 'Part of this section sits outside the edge of the unit, so it cannot be built. Move it back in or let the chassis grow to fit.',
      fix: { kind: 'fitChassis', label: 'Resize the chassis to fit' },
    }));
});

const overlap: Rule = rule('fit.overlap', ALL_BASES, (r) => {
  const out: Issue[] = [];
  for (let i = 0; i < r.modules.length; i++) for (let j = i + 1; j < r.modules.length; j++) {
    const a = r.modules[i]; const b = r.modules[j];
    if (!rectsOverlap(a.bounds, b.bounds, -EPS)) continue;
    const [first, second] = a.placed.id < b.placed.id ? [a, b] : [b, a];
    const same = first.def.name === second.def.name;
    out.push(issue('fit.overlap', {
      subject: `${first.placed.id}+${second.placed.id}`, severity: 'error', category: 'fit', moduleIds: [first.placed.id, second.placed.id],
      title: same ? `Two ${first.def.name} sections overlap` : `${first.def.name} overlaps ${second.def.name}`,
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
  return [issue('fit.too-big', {
    severity: 'warning', category: 'fit',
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

const engravingOffPlate: Rule = rule('fit.engraving-off-plate', ALL_BASES, (r) => {
  const { width, depth } = r.build.chassis;
  return (r.build.engravings ?? [])
    .filter((e) => e.x < -EPS || e.y < -EPS || e.x > width + EPS || e.y > depth + EPS)
    .map((e) => {
      const text = e.text.trim();
      const shown = text.length > 18 ? `${text.slice(0, 17).trimEnd()}…` : text;
      return issue('fit.engraving-off-plate', {
        subject: e.id, severity: 'warning', category: 'fit',
        title: shown ? `Engraving "${shown}" is off the faceplate` : 'An engraving is off the faceplate',
        detail: 'The centre of this engraving sits outside the edge of the unit, so it would not be made. Move it back onto the faceplate in the Engrave step, or delete it there.',
      });
    });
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

export const fitRules: Rule[] = [outOfBounds, overlap, tooBig, engravingOffPlate, unusedSpace, heavy];
