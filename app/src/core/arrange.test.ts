import { describe, expect, it } from 'vitest';
import { ENGRAVING_MARGIN, autoArrange, findFreeSpot, fitChassis } from './arrange';
import { rectsOverlap, resolveBuild } from './resolve';
import { buildFromTemplate } from './templates';
import type { Build, Engraving } from './types';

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
