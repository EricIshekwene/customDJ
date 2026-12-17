/** FIT — does everything physically fit on the faceplate, and is the unit a sensible size to carry? */
import { estimateWeightKg } from '../pricing/engine';
import { rectsOverlap } from '../resolve';
import type { Issue, Rule } from '../types';
import { ALL_BASES, HEAVY_KG, MAX_DEPTH, MAX_UNUSED_SHARE, MAX_WIDTH, MIN_MODULE_GAP, issue, rule } from './util';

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

const tight: Rule = rule('fit.tight', ALL_BASES, (r) => {
  const ids = new Set<string>();
  let pairs = 0;
  for (let i = 0; i < r.modules.length; i++) for (let j = i + 1; j < r.modules.length; j++) {
    const a = r.modules[i]; const b = r.modules[j];
    if (rectsOverlap(a.bounds, b.bounds, -EPS)) continue; // already reported as an overlap
    if (!rectsOverlap(a.bounds, b.bounds, MIN_MODULE_GAP - EPS)) continue;
    pairs += 1; ids.add(a.placed.id); ids.add(b.placed.id);
  }
  if (pairs === 0) return [];
  return [issue('fit.tight', {
    severity: 'warning', category: 'fit', moduleIds: [...ids],
    title: pairs === 1 ? 'Two sections are almost touching' : `${pairs} pairs of sections are almost touching`,
    detail: `Sections closer than ${MIN_MODULE_GAP} mm leave no room for your fingers or for the panel between them. Give them a little more space.`,
    fix: { kind: 'autoArrange', label: 'Tidy the layout' },
  })];
});

const tooBig: Rule = rule('fit.too-big', ALL_BASES, (r) => {
  const { width, depth } = r.build.chassis;
  const wide = width > MAX_WIDTH; const deep = depth > MAX_DEPTH;
  if (!wide && !deep) return [];
  const what = wide && deep ? `${Math.round(width)} × ${Math.round(depth)} mm` : wide ? `${Math.round(width)} mm wide` : `${Math.round(depth)} mm deep`;
  return [issue('fit.too-big', {
    severity: 'warning', category: 'fit',
    title: `At ${what}, this is hard to transport`,
    detail: `Anything over ${MAX_WIDTH} mm wide or ${MAX_DEPTH} mm deep will not fit standard flight cases or most DJ booths. Tighten the layout if you plan to gig with it.`,
    fix: r.modules.length > 0 ? { kind: 'fitChassis', label: 'Shrink the chassis to fit' } : undefined,
  })];
});

const unusedSpace: Rule = rule('fit.unused-space', ALL_BASES, (r) => {
  if (r.modules.length < 3) return [];
  const { width, depth } = r.build.chassis;
  const face = width * depth;
  if (!(face > 0)) return [];
  const used = r.modules.reduce((s, m) => s + m.bounds.w * m.bounds.h, 0);
  const unused = 1 - used / face;
  if (unused <= MAX_UNUSED_SHARE) return [];
  return [issue('fit.unused-space', {
    severity: 'info', category: 'fit',
    title: `About ${Math.round(unused * 100)}% of the faceplate is empty`,
    detail: 'Open space is a valid look, but a tighter chassis is lighter, cheaper and easier to carry.',
    fix: { kind: 'fitChassis', label: 'Shrink the chassis to fit' },
  })];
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

export const fitRules: Rule[] = [outOfBounds, overlap, tight, tooBig, unusedSpace, heavy];
