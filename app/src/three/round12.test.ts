import { describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { bodyShape } from '../core/defaults';
import { flagshipToBuild } from '../core/library/flagship';
import { resolveBuild } from '../core/resolve';
import type { Build } from '../core/types';
import { likenessPlan } from './Likeness';
import { haloDrive, ledDrive } from './shared';
import { footSpots } from './tilt';
import prims from './Prims.tsx?raw';
import parts from './Parts.tsx?raw';
import stage from './Stage.tsx?raw';
import performer from '../../../tools/library/flagships/controllers/rane-performer.json';
import four from '../../../tools/library/flagships/controllers/rane-four.json';

loadCatalog();
type F = Parameters<typeof flagshipToBuild>[0];
const withFeet = (b: Build, feet: 'round' | 'wedge' | 'tall'): Build => ({ ...b, chassis: { ...b.chassis, feet } });

describe('round 12: dark mode is the app theme only', () => {
  it('every LED is driven the same in light and dark mode; only a glow-in-the-dark piece shines more', () => {
    for (const [level, gain, glow, play] of [[1, 1.6, 0.8, false], [0.05, 0.62, 0.8, false], [1, 2.4, 0.3, true], [1.2, 1.7, 1, true]] as Array<[number, number, number, boolean]>) {
      expect(ledDrive(level, gain, glow, play, 1)).toBe(ledDrive(level, gain, glow, play, 0));
      expect(ledDrive(level, gain, glow, play, 1, 0)).toBe(ledDrive(level, gain, glow, play, 0, 0));
    }
    // the underglow (darkBoost) is brighter in the dark, the same as everything else in light mode
    expect(ledDrive(1, 1.1, 0.8, false, 0, 0.8)).toBe(ledDrive(1, 1.1, 0.8, false, 0));
    expect(ledDrive(1, 1.1, 0.8, false, 1, 0.8)).toBeCloseTo(ledDrive(1, 1.1, 0.8, false, 0) * 1.8, 6);
    // its soft pool: faint in light mode, stronger in the dark; the glow slider still sets it
    expect(haloDrive(1.3, 0.8, 0, 1.9)).toBeGreaterThan(0.1);
    expect(haloDrive(1.3, 0.8, 1, 1.9)).toBeGreaterThan(haloDrive(1.3, 0.8, 0, 1.9) * 4);
    expect(haloDrive(1.3, 0, 1, 1.9)).toBe(0);
  });
  it('no bloom pass and no halo on keys, pads, rings, meters, screens or strips: the underglow is the one pool of light', () => {
    expect(stage).not.toMatch(/EffectComposer|UnrealBloomPass|bloom/i);
    expect(stage).not.toMatch(/clubA|environmentIntensity = 1 -/);
    const halos = prims.match(/<Halo\b[^>]*>/g) ?? [];
    expect(halos).toHaveLength(1);
    expect(halos[0]).toMatch(/glowColor/);
    expect(halos[0]).toMatch(/darkBoost/);
    expect(parts).not.toMatch(/useHalo/);
  });
});

describe('round 12: one set of feet per foot style (REVIEW-6 R6-4)', () => {
  const four12 = flagshipToBuild(four as unknown as F);
  const perf12 = flagshipToBuild(performer as unknown as F);
  it('Four: puck feet with round feet only; wedge and tall stand on their own feet', () => {
    expect(bodyShape(four12.chassis).feet).toBe('round');
    const round = likenessPlan(resolveBuild(withFeet(four12, 'round')));
    expect(round.pucks).toHaveLength(4);
    expect(footSpots(withFeet(four12, 'round').chassis).x).toBeCloseTo(Math.abs(round.pucks[0].x), 3);
    for (const feet of ['wedge', 'tall'] as const) {
      const b = withFeet(four12, feet);
      const p = likenessPlan(resolveBuild(b));
      expect(p.pucks, feet).toHaveLength(0);
      expect(footSpots(b.chassis).style).toBe(feet);
      // the rest of the likeness stays
      expect(p.plates.length, feet).toBe(round.plates.length);
      expect(p.strip?.color).toBe(round.strip?.color);
    }
  });
  it('Performer: end caps reach the desk with round feet only; with wedge or tall they stop at the underside of the shell', () => {
    const feetH = bodyShape(perf12.chassis).feetHeight;
    expect(feetH).toBeGreaterThan(0);
    const round = likenessPlan(resolveBuild(withFeet(perf12, 'round')));
    expect(round.brackets).toHaveLength(4);
    expect(round.brackets.every((q) => q.y0 === -feetH)).toBe(true);
    for (const feet of ['wedge', 'tall'] as const) {
      const b = withFeet(perf12, feet);
      const p = likenessPlan(resolveBuild(b));
      expect(p.brackets, feet).toHaveLength(4);
      expect(p.brackets.every((q) => q.y0 === 0), feet).toBe(true);
      expect(p.pucks).toHaveLength(0);
      // the stage draws its own wedge or tall feet at their usual corners, not inside the end caps
      expect(footSpots(b.chassis).style).toBe(feet);
    }
  });
});
