import { describe, expect, it } from 'vitest';
import { ENGRAVING_MARGIN, arrangeToTarget, autoArrange, findFreeSpot, fitChassis, layoutFromHints, tryArrange } from './arrange';
import { loadCatalog } from './catalog';
import { emptyBuild, uid } from './defaults';
import { allModuleDefs } from './registry';
import { validate } from './rules';
import { TEMPLATES } from './templates';
import { rectsOverlap, resolveBuild } from './resolve';
import { buildFromTemplate } from './templates';
import type { BaseKind, Build, Engraving, Params, PlacedModule } from './types';

const engraving = (id: string, x: number, y: number): Engraving => ({
  id, text: 'DJ TEST', x, y, size: 7, rot: 0, font: 'sans', style: 'engraved', color: '#ffffff', letterSpacing: 0.1,
});

const overlaps = (b: Build): number => {
  const rects = resolveBuild(b).modules.map((m) => m.bounds);
  let n = 0;
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) if (rectsOverlap(rects[i], rects[j])) n += 1;
  return n;
};

describe('findFreeSpot', () => {
  it('finds the exact-size hole left by a deleted module', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const full = resolveBuild(b);
    const jog = full.modules.find((m) => m.placed.type === 'jog' && m.placed.deck === 2)!;
    const without: Build = { ...b, modules: b.modules.filter((m) => m.id !== jog.placed.id) };
    const r = resolveBuild(without);
    const kin = r.modules.filter((m) => m.def.scope === 'deck' && m.placed.deck === 2);
    const near = {
      x: kin.reduce((s, m) => s + m.bounds.x + m.bounds.w / 2, 0) / kin.length,
      y: kin.reduce((s, m) => s + m.bounds.y + m.bounds.h / 2, 0) / kin.length,
    };
    const spot = findFreeSpot(r, jog.bounds.w, jog.bounds.h, undefined, near);
    expect(spot).toEqual({ x: jog.bounds.x, y: jog.bounds.y });
  });

  it('without a hint still returns a spot inside the chassis when one exists', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const jog = resolveBuild(b).modules.find((m) => m.placed.type === 'jog' && m.placed.deck === 2)!;
    const r = resolveBuild({ ...b, modules: b.modules.filter((m) => m.id !== jog.placed.id) });
    const spot = findFreeSpot(r, jog.bounds.w, jog.bounds.h);
    expect(spot.x % 2).toBe(0);
    expect(spot.y % 2).toBe(0);
    expect(spot.x + jog.bounds.w).toBeLessThanOrEqual(b.chassis.width);
    expect(spot.y + jog.bounds.h).toBeLessThanOrEqual(b.chassis.depth);
    const rect = { x: spot.x, y: spot.y, w: jog.bounds.w, h: jog.bounds.h };
    expect(r.modules.some((m) => rectsOverlap(rect, m.bounds))).toBe(false);
  });

  it('falls back to below the content when nothing fits', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const r = resolveBuild(b);
    const spot = findFreeSpot(r, b.chassis.width - 20, 200);
    const bottom = Math.max(...r.modules.map((m) => m.bounds.y + m.bounds.h));
    expect(spot.y).toBeGreaterThanOrEqual(bottom);
  });
});

describe('autoArrange', () => {
  it('keeps the rotation of every module and measures it as rotated', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const tempo = b.modules.find((m) => m.type === 'tempo' && m.deck === 1)!;
    const rotated: Build = { ...b, modules: b.modules.map((m) => (m.id === tempo.id ? { ...m, rot: 90 as const } : m)) };
    const tidy = autoArrange(rotated);
    expect(tidy.modules.find((m) => m.id === tempo.id)!.rot).toBe(90);
    for (const m of tidy.modules) if (m.id !== tempo.id) expect(m.rot).toBe(0);
    expect(overlaps(tidy)).toBe(0);
    const r = resolveBuild(tidy);
    for (const m of r.modules) {
      expect(m.bounds.x).toBeGreaterThanOrEqual(0);
      expect(m.bounds.x + m.bounds.w).toBeLessThanOrEqual(tidy.chassis.width);
      expect(m.bounds.y + m.bounds.h).toBeLessThanOrEqual(tidy.chassis.depth);
    }
  });

  it('is stable: tidying a tidy template changes nothing', () => {
    const b = buildFromTemplate('controller', 'ctl-performance');
    const again = autoArrange(b);
    expect(again.chassis).toEqual(b.chassis);
    expect(again.modules.map((m) => [m.id, m.x, m.y, m.rot])).toEqual(b.modules.map((m) => [m.id, m.x, m.y, m.rot]));
  });

  it('keeps engravings on the faceplate', () => {
    const b = buildFromTemplate('mixer', 'mix-club');
    const wide: Build = { ...b, chassis: { ...b.chassis, width: 900 }, engravings: [engraving('e1', 880, 20)] };
    const tidy = autoArrange(wide);
    expect(tidy.chassis.width).toBeLessThan(900);
    expect(tidy.engravings[0].x).toBeLessThanOrEqual(tidy.chassis.width - ENGRAVING_MARGIN);
  });
});

describe('fitChassis', () => {
  it('moves engravings by the same offset as the modules', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const first = b.modules[0];
    const shifted: Build = {
      ...b,
      chassis: { ...b.chassis, width: b.chassis.width + 200, depth: b.chassis.depth + 100 },
      modules: b.modules.map((m) => ({ ...m, x: m.x + 100, y: m.y + 50 })),
      engravings: [engraving('e1', 300, 200)],
    };
    const fitted = fitChassis(shifted, true);
    expect(fitted.chassis.width).toBe(b.chassis.width);
    expect(fitted.chassis.depth).toBe(b.chassis.depth);
    expect(fitted.modules[0].x).toBe(first.x);
    expect(fitted.modules[0].y).toBe(first.y);
    expect(fitted.engravings[0].x).toBe(200);
    expect(fitted.engravings[0].y).toBe(150);
  });

  it('clamps an engraving that would end up off the plate', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const roomy: Build = {
      ...b,
      chassis: { ...b.chassis, width: 800, depth: 600 },
      engravings: [engraving('far', 760, 590), engraving('near', 1, 1)],
    };
    const fitted = fitChassis(roomy, true);
    expect(fitted.chassis.width).toBe(b.chassis.width);
    for (const e of fitted.engravings) {
      expect(e.x).toBeGreaterThanOrEqual(ENGRAVING_MARGIN);
      expect(e.x).toBeLessThanOrEqual(fitted.chassis.width - ENGRAVING_MARGIN);
      expect(e.y).toBeGreaterThanOrEqual(ENGRAVING_MARGIN);
      expect(e.y).toBeLessThanOrEqual(fitted.chassis.depth - ENGRAVING_MARGIN);
    }
  });

  it('leaves an engraving object untouched when it does not need to move', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const withText: Build = { ...b, engravings: [engraving('e1', 100, 20)] };
    expect(fitChassis(withText, true).engravings[0]).toBe(withText.engravings[0]);
  });
});

/* ---------------- round 6: dense arrange, real body sizes, layout from hints ---------------- */

loadCatalog();
const inside = (b: Build): boolean => resolveBuild(b).modules.every((m) => m.bounds.x >= -0.01 && m.bounds.y >= -0.01
  && m.bounds.x + m.bounds.w <= b.chassis.width + 0.01 && m.bounds.y + m.bounds.h <= b.chassis.depth + 0.01);
interface Spec { type: string; deck?: number; channel?: number; params?: Params }
const made = (base: BaseKind, specs: Spec[]): Build => {
  const b = emptyBuild(base);
  b.modules = specs.map((s): PlacedModule => ({ id: uid('m'), type: s.type, x: 0, y: 0, rot: 0, deck: s.deck, channel: s.channel, params: s.params ?? {} }));
  return b;
};
const rng = (seed: number) => (): number => {
  let t = (seed += 0x6d2b79f5);
  t = Math.imul(t ^ (t >>> 15), t | 1);
  t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
const templates = (): Build[] => TEMPLATES.map((t) => buildFromTemplate(t.base, t.id));

describe('every part can be arranged on every base', () => {
  it('each template plus any one part type still arranges, with no overlaps', () => {
    for (const t of templates()) for (const def of allModuleDefs()) {
      const b: Build = { ...t, modules: [...t.modules, { id: 'extra', type: def.type, x: 0, y: 0, rot: 0, deck: def.scope === 'deck' ? 1 : undefined, channel: def.scope === 'channel' ? 1 : undefined, params: {} }] };
      const a = tryArrange(b);
      expect(a, `${t.templateId} + ${def.type}`).not.toBeNull();
      expect(overlaps(a!), `${t.templateId} + ${def.type}`).toBe(0);
      expect(inside(a!), `${t.templateId} + ${def.type}`).toBe(true);
    }
  });

  it('a club player with a tonearm and a platter arranges', () => {
    const t = buildFromTemplate('player', 'ply-club');
    const b: Build = { ...t, modules: [...t.modules, { id: 'arm', type: 'tonearm', x: 0, y: 0, rot: 0, deck: 1, params: {} }, { id: 'plat', type: 'platter', x: 0, y: 0, rot: 0, deck: 1, params: {} }] };
    const a = tryArrange(b);
    expect(a).not.toBeNull();
    expect(overlaps(a!)).toBe(0);
  });

  it('arranging a template again changes nothing (standard spacing, default gaps)', () => {
    for (const t of templates()) {
      const a = autoArrange(t);
      expect(a.chassis.width, t.templateId).toBe(t.chassis.width);
      expect(a.chassis.depth, t.templateId).toBe(t.chassis.depth);
      expect(a.modules.map((m) => [m.x, m.y]), t.templateId).toEqual(t.modules.map((m) => [m.x, m.y]));
    }
  });
});

describe('dense arrange', () => {
  it('a smaller gap and edge give a smaller body, compact spacing a smaller one still, tight the smallest', () => {
    for (const t of templates()) {
      const std = autoArrange(t);
      const dense = autoArrange(t, { gap: 2, edge: 4 });
      const compact = autoArrange(t, { gap: 2, edge: 4, spacing: 'compact' });
      const tight = autoArrange(t, { gap: 2, edge: 4, spacing: 'tight' });
      const area = (b: Build): number => b.chassis.width * b.chassis.depth;
      expect(area(dense), t.templateId).toBeLessThan(area(std));
      expect(area(compact), t.templateId).toBeLessThan(area(dense));
      expect(area(tight), t.templateId).toBeLessThanOrEqual(area(compact));
      for (const b of [dense, compact, tight]) { expect(overlaps(b), t.templateId).toBe(0); expect(inside(b)).toBe(true); }
      expect(validate(resolveBuild(compact)).errors, t.templateId).toBe(0);
    }
  });

  it('generic banks on a controller go in rows across the unit: the body does not bloat', () => {
    const t = buildFromTemplate('controller', 'ctl-essentials');
    const banks: Spec[] = [
      { type: 'knob-bank', params: { rows: 1, cols: 8 } }, { type: 'encoder-bank', params: { rows: 1, cols: 8 } },
      { type: 'button-grid', params: { rows: 2, cols: 8, size: 'medium' } }, { type: 'fader-bank', params: { count: 8, travel: '45' } },
    ];
    const b: Build = { ...t, modules: [...t.modules, ...made('controller', banks).modules] };
    const a = autoArrange(b);
    expect(overlaps(a)).toBe(0);
    // four banks side by side in at most two rows behind the decks: the width stays, the depth grows by those rows only
    expect(a.chassis.width).toBeLessThanOrEqual(t.chassis.width * 1.05);
    expect(a.chassis.depth).toBeLessThanOrEqual(t.chassis.depth + 2 * 100);
    const rows = new Set(a.modules.filter((m) => ['knob-bank', 'encoder-bank', 'button-grid', 'fader-bank'].includes(m.type)).map((m) => Math.round(m.y / 40)));
    expect(rows.size).toBeLessThanOrEqual(3);
  });

  it('an add-on: the top row of a clip launcher sits on the grid and the side column beside it', () => {
    const b = made('addon', [
      { type: 'button-grid', params: { rows: 8, cols: 8, style: 'rubber', size: 'large', led: 'rgb' } },
      { type: 'button-grid', params: { rows: 1, cols: 8, style: 'rubber', size: 'large', shape: 'round', led: 'single' } },
      { type: 'button-grid', params: { rows: 8, cols: 1, style: 'rubber', size: 'large', shape: 'round', led: 'single' } },
    ]);
    const a = autoArrange(b);
    const [grid, top, side] = resolveBuild(a).modules.map((m) => m.bounds);
    expect(overlaps(a)).toBe(0);
    expect(top.y + top.h).toBeLessThanOrEqual(grid.y);
    expect(Math.abs(top.x - grid.x)).toBeLessThanOrEqual(4);
    expect(side.x).toBeGreaterThanOrEqual(grid.x + grid.w);
    expect(Math.abs(side.y + side.h - (grid.y + grid.h))).toBeLessThanOrEqual(4);
    expect(a.chassis.width / a.chassis.depth).toBeLessThan(1.25);
  });
});

/** Five real units at their published body sizes (mm). Our parts at compact spacing must fit inside. */
const REAL: Array<{ name: string; base: BaseKind; width: number; depth: number; parts: Spec[] }> = [
  { name: 'two-channel rotary mixer', base: 'mixer', width: 320, depth: 360, parts: [
    { type: 'channel-strip', channel: 1, params: { level: 'rotary', eq: 'isolator', filter: false, knobCap: 'aluminum', width: '50' } },
    { type: 'channel-strip', channel: 2, params: { level: 'rotary', eq: 'isolator', filter: false, knobCap: 'aluminum', width: '50' } },
    { type: 'master', params: { booth: true, knobCap: 'aluminum' } },
  ] },
  { name: 'battle mixer', base: 'mixer', width: 267, depth: 422, parts: [
    { type: 'channel-strip', channel: 1, params: { travel: '45', faderTech: 'magnetic', filter: true, xfAssign: false } },
    { type: 'channel-strip', channel: 2, params: { travel: '45', faderTech: 'magnetic', filter: true, xfAssign: false } },
    { type: 'crossfader', params: { tech: 'magnetic', reverse: true, cutIn: true } },
    { type: 'mic', params: { eq: false } },
    { type: 'master' },
    { type: 'pads', deck: 1, params: { grid: '2x4', modes: '4' } },
    { type: 'pads', deck: 2, params: { grid: '2x4', modes: '4' } },
    { type: 'fx-unit', params: { variant: 'paddles', paddles: '2' } },
  ] },
  { name: '12 inch direct-drive turntable', base: 'turntable', width: 453, depth: 353, parts: [
    { type: 'platter', deck: 1, params: { size: '12in', drive: 'direct', buttons: 'start-33-45' } },
    { type: 'tonearm', deck: 1, params: { shape: 's', length: '230' } },
    { type: 'tempo', deck: 1, params: { travel: 'long', keylock: false, rangeButton: false, reset: true } },
  ] },
  { name: '8 x 8 clip launcher', base: 'addon', width: 241, depth: 241, parts: [
    { type: 'button-grid', params: { rows: 8, cols: 8, style: 'rubber', size: 'large', led: 'rgb' } },
    { type: 'button-grid', params: { rows: 1, cols: 8, style: 'rubber', size: 'large', shape: 'round', led: 'single' } },
    { type: 'button-grid', params: { rows: 8, cols: 1, style: 'rubber', size: 'large', shape: 'round', led: 'single' } },
  ] },
  { name: 'four-channel flagship controller', base: 'controller', width: 716, depth: 400, parts: [
    ...[1, 2].flatMap((deck): Spec[] => [
      { type: 'jog', deck, params: { size: 'club' } }, { type: 'transport', deck, params: { arrangement: 'horizontal' } },
      { type: 'tempo', deck, params: { travel: 'long' } }, { type: 'pads', deck, params: { grid: '2x4' } }, { type: 'loop', deck },
    ]),
    ...[1, 2, 3, 4].map((channel): Spec => ({ type: 'channel-strip', channel })),
    { type: 'crossfader' }, { type: 'master' }, { type: 'browse', params: { loads: '4' } },
  ] },
];

describe('real units fit their real published body at compact spacing', () => {
  for (const unit of REAL) {
    it(`${unit.name}: ${unit.width} x ${unit.depth} mm`, () => {
      const r = arrangeToTarget(made(unit.base, unit.parts), { width: unit.width, depth: unit.depth }, { spacing: 'compact' });
      expect(`${r.hit} ${r.spacing} ${r.width}x${r.depth}`).toBe(`true compact ${unit.width}x${unit.depth}`);
      expect(r.build.chassis.width).toBe(unit.width);
      expect(r.build.chassis.depth).toBe(unit.depth);
      expect(overlaps(r.build)).toBe(0);
      expect(inside(r.build)).toBe(true);
      const v = validate(resolveBuild(r.build));
      expect(v.issues.filter((i) => i.category === 'fit' && i.severity !== 'info').map((i) => i.id)).toEqual([]);
    });
  }

  it('reports a miss honestly: a club controller cannot be 300 x 200', () => {
    const t = buildFromTemplate('controller', 'ctl-essentials');
    const r = arrangeToTarget(t, { width: 300, depth: 200 });
    expect(r.hit).toBe(false);
    expect(r.spacing).toBe('tight');
    expect(overlaps(r.build)).toBe(0);
    expect(inside(r.build)).toBe(true);
  });

  it('tryArrange with a target picks spacing and wrap for it', () => {
    const t = buildFromTemplate('controller', 'ctl-essentials');
    const a = tryArrange(t, { target: { width: Math.round(t.chassis.width * 0.9), depth: Math.round(t.chassis.depth * 0.9) } })!;
    expect(a.chassis.width).toBe(Math.round(t.chassis.width * 0.9));
    expect(overlaps(a)).toBe(0);
  });
});

describe('layoutFromHints', () => {
  const centres = (b: Build): Record<string, { x: number; y: number }> => Object.fromEntries(resolveBuild(b).modules.map((m) =>
    [m.placed.id, { x: (m.bounds.x + m.bounds.w / 2) / b.chassis.width, y: (m.bounds.y + m.bounds.h / 2) / b.chassis.depth }]));

  it('random hint sets on the nine templates always end with no overlaps and everything inside', () => {
    for (const t of templates()) for (let seed = 1; seed <= 6; seed++) {
      const rand = rng(seed * 977 + t.modules.length);
      const hints = Object.fromEntries(t.modules.map((m) => [m.id, { x: rand(), y: rand() }]));
      const r = layoutFromHints(t, hints);
      expect(r.fit, `${t.templateId} seed ${seed}`).toBe(true);
      expect(overlaps(r.build), `${t.templateId} seed ${seed}`).toBe(0);
      expect(inside(r.build), `${t.templateId} seed ${seed}`).toBe(true);
      expect(r.build.chassis).toEqual(t.chassis);
      expect(r.build.modules.every((m) => m.x % 2 === 0 && m.y % 2 === 0)).toBe(true);
      // deterministic
      expect(JSON.stringify(layoutFromHints(t, hints))).toBe(JSON.stringify(r));
    }
  });

  it('a part already at a free hint does not move', () => {
    for (const t of templates()) {
      const r = layoutFromHints(t, centres(t));
      expect(r.moved, t.templateId).toBe(0);
      expect(r.spacingChanged).toBe(0);
      expect(r.fit).toBe(true);
      expect(r.build.modules.map((m) => [m.x, m.y])).toEqual(t.modules.map((m) => [m.x, m.y]));
    }
    // one hinted part moved to a free corner goes exactly there; the others (no hint) stay
    const t = { ...buildFromTemplate('mixer', 'mix-club') };
    const big: Build = { ...t, chassis: { ...t.chassis, width: t.chassis.width + 200 } };
    const m = resolveBuild(big).modules[0];
    const hint = { x: (big.chassis.width - 100) / big.chassis.width, y: (m.bounds.y + m.bounds.h / 2) / big.chassis.depth };
    const r = layoutFromHints(big, { [m.placed.id]: hint });
    expect(r.fit).toBe(true);
    expect(Math.abs(r.build.modules[0].x + m.bounds.w / 2 - (big.chassis.width - 100))).toBeLessThanOrEqual(1);
    expect(r.build.modules.slice(1).map((x) => [x.x, x.y])).toEqual(big.modules.slice(1).map((x) => [x.x, x.y]));
  });

  it('keeps left-to-right and back-to-front order when it pushes colliding parts apart', () => {
    const b = made('addon', [{ type: 'pads', deck: 1 }, { type: 'pads', deck: 1 }, { type: 'pads', deck: 1 }]);
    b.chassis = { ...b.chassis, width: 460, depth: 120 };
    const r = layoutFromHints(b, [{ x: 0.45, y: 0.5 }, { x: 0.5, y: 0.5 }, { x: 0.55, y: 0.5 }]);
    expect(r.fit).toBe(true);
    expect(overlaps(r.build)).toBe(0);
    const xs = r.build.modules.map((m) => m.x);
    expect(xs[0]).toBeLessThan(xs[1]);
    expect(xs[1]).toBeLessThan(xs[2]);
    expect(r.moved).toBeGreaterThan(0);
  });

  it('steps parts down to compact, then tight, when the body is too small for the hints', () => {
    const t = buildFromTemplate('controller', 'ctl-essentials');
    const small: Build = { ...t, chassis: { ...t.chassis, width: Math.round(t.chassis.width * 0.93), depth: Math.round(t.chassis.depth * 0.93) } };
    const r = layoutFromHints(small, centres(t));
    expect(r.fit).toBe(true);
    expect(r.spacingChanged).toBeGreaterThan(0);
    expect(overlaps(r.build)).toBe(0);
    expect(inside(r.build)).toBe(true);
    const kept = layoutFromHints(small, centres(t), { keepSpacing: true });
    expect(kept.spacingChanged).toBe(0);
  });

  it('accepts hints by index and says so when nothing can fit', () => {
    const b = made('addon', [{ type: 'jog', deck: 1, params: { size: 'club' } }, { type: 'jog', deck: 2, params: { size: 'club' } }]);
    b.chassis = { ...b.chassis, width: 240, depth: 240 };
    const r = layoutFromHints(b, { 0: { x: 0.3, y: 0.5 }, 1: { x: 0.7, y: 0.5 } });
    expect(r.fit).toBe(false);
  });
});

describe('round 6 details', () => {
  it('"Tidy up" on a real-gear layout keeps its body: dense gaps are used before the body grows', () => {
    const t = buildFromTemplate('controller', 'ctl-essentials');
    const real = arrangeToTarget(t, { width: 540, depth: 344 }, { spacing: 'compact' });
    expect(real.hit).toBe(true);
    const tidy = autoArrange(real.build);
    expect(tidy.chassis.width).toBeLessThanOrEqual(540);
    expect(tidy.chassis.depth).toBeLessThanOrEqual(344);
    expect(tidy.modules.every((m) => m.params.spacing === 'compact')).toBe(true);
    expect(overlaps(tidy)).toBe(0);
    // a build of standard parts is tidied with the usual gaps, as before
    const plain = autoArrange({ ...t, chassis: { ...t.chassis, width: 540, depth: 344 } });
    expect([plain.chassis.width, plain.chassis.depth]).toEqual([t.chassis.width, t.chassis.depth]);
  });

  it('an odd or fractional target size is met exactly, with every part inside', () => {
    const t = buildFromTemplate('controller', 'ctl-essentials');
    for (const [width, depth] of [[533, 341], [540.6, 343.4]]) {
      const r = arrangeToTarget(t, { width, depth }, { spacing: 'compact' });
      expect([r.hit, r.build.chassis.width, r.build.chassis.depth]).toEqual([true, width, depth]);
      expect(inside(r.build)).toBe(true);
      expect(overlaps(r.build)).toBe(0);
    }
  });

  it('hints close to a real layout are honoured as hints, with small moves, and two decks stay on their own sides', () => {
    for (const t of templates()) {
      const rand = rng(41 + t.modules.length);
      const rb = resolveBuild(t);
      const hints = Object.fromEntries(rb.modules.map((m) => [m.placed.id, {
        x: (m.bounds.x + m.bounds.w / 2) / t.chassis.width + (rand() - 0.5) * 0.06,
        y: (m.bounds.y + m.bounds.h / 2) / t.chassis.depth + (rand() - 0.5) * 0.06,
      }]));
      const r = layoutFromHints(t, hints);
      expect([r.fit, r.how], t.templateId).toEqual([true, 'hints']);
      expect(r.moved, t.templateId).toBeLessThan(45);
      expect(overlaps(r.build)).toBe(0);
      const after = resolveBuild(r.build);
      const side = (deck: number): number[] => after.modules.filter((m) => m.def.scope === 'deck' && m.placed.deck === deck).map((m) => m.bounds.x + m.bounds.w / 2);
      const d1 = side(1); const d2 = side(2);
      if (t.base === 'controller' && d1.length && d2.length) expect(Math.max(...d1)).toBeLessThan(Math.min(...d2));
    }
  });

  it('an array of hints works like a map, and spacing can be set for every part first', () => {
    const t = buildFromTemplate('mixer', 'mix-club');
    const rb = resolveBuild(t);
    const list = rb.modules.map((m) => ({ x: (m.bounds.x + m.bounds.w / 2) / t.chassis.width, y: (m.bounds.y + m.bounds.h / 2) / t.chassis.depth }));
    const r = layoutFromHints(t, list, { spacing: 'compact' });
    expect(r.fit).toBe(true);
    expect(r.build.modules.every((m) => m.params.spacing === 'compact')).toBe(true);
    expect(r.spacingChanged).toBe(0);
    expect(r.moved).toBeLessThanOrEqual(1.5);
  });
});
