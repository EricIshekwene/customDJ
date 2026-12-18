/**
 * Round 12 (R6-3): the rules and the drawing agree about the round 11 likeness details on the walls. What core keeps
 * text off (core/spots `likenessObstacles`: end caps, the lit strip, framed plates) is what three/Likeness draws, and
 * front text that is allowed (on a rib panel) is drawn on the face of the ribs, not behind them.
 */
import { describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { wallSize } from '../core/defaults';
import { flagshipToBuild } from '../core/library/flagship';
import { resolveBuild } from '../core/resolve';
import { engravingBox, engravingCovers, likenessObstacles } from '../core/spots';
import type { Build, Engraving } from '../core/types';
import { likenessPlan } from './Likeness';
import { decalLift } from './Surfaces';
import performer from '../../../tools/library/flagships/controllers/rane-performer.json';
import four from '../../../tools/library/flagships/controllers/rane-four.json';

loadCatalog();
type F = Parameters<typeof flagshipToBuild>[0];
const units: Array<[string, () => Build]> = [
  ['Performer', () => flagshipToBuild(performer as unknown as F)],
  ['Rane Four', () => flagshipToBuild(four as unknown as F)],
];
const near = (a: number, b: number): boolean => Math.abs(a - b) < 0.05;

describe('R6-3: engraving rules and the likeness drawing agree', () => {
  for (const [name, make] of units) {
    it(`${name}: every plate, front end cap and the lit strip that is drawn is an obstacle at the same place`, () => {
      const b = make();
      const W = b.chassis.width, H = b.chassis.height;
      const plan = likenessPlan(resolveBuild(b));
      const obs = likenessObstacles(b, 'front');
      // plates: plan in device mm (x from the centre, y up from the underside), obstacles in the wall's own frame
      const plates = obs.filter((o) => o.label === 'the front plate');
      expect(plates).toHaveLength(plan.plates.length);
      for (const q of plan.plates) {
        expect(plates.some((o) => near(o.x, q.x0 + W / 2) && near(o.x + o.w, q.x1 + W / 2) && near(o.y, H - q.y1) && near(o.y + o.h, H - q.y0)), `plate ${JSON.stringify(q)}`).toBe(true);
      }
      // end caps: each front bracket covers the end strip the obstacle names
      const caps = obs.filter((o) => o.label === 'the end cap');
      const front = plan.brackets.filter((q) => q.z > 0);
      expect(caps).toHaveLength(front.length);
      for (const q of front) {
        const x0 = Math.max(0, q.x - q.w / 2 + W / 2), x1 = Math.min(W, q.x + q.w / 2 + W / 2);
        expect(caps.some((o) => near(o.x, x0) && near(o.x + o.w, x1) && o.h >= wallSize(b.chassis, 'front').fullHeight - 0.01)).toBe(true);
      }
      const strip = obs.find((o) => o.label === 'the light strip');
      if (plan.strip) {
        expect(strip).toBeTruthy();
        expect(near(strip!.x, plan.strip.x0 + W / 2) && near(strip!.x + strip!.w, plan.strip.x1 + W / 2)).toBe(true);
        expect(strip!.y + strip!.h).toBeGreaterThanOrEqual(H - (plan.strip.y - 1.1) - 0.01);
      } else expect(strip).toBeUndefined();
    });
  }

  it('Performer: text on a rib panel draws on the rib faces and draws no warning; text on a plate is lifted onto it and flagged', () => {
    const b = flagshipToBuild(performer as unknown as F);
    const plan = likenessPlan(resolveBuild(b));
    const W = b.chassis.width, H = b.chassis.height;
    const rib = plan.ribs[0];
    const e: Engraving = { id: 'k', text: 'KAI', surface: 'front', x: (rib.x0 + rib.x1) / 2 + W / 2, y: H / 2, size: 8, rot: 0, font: 'sans', style: 'inlay', color: '#f2f2f5', letterSpacing: 0.12 };
    expect(engravingCovers(b, e)).toEqual([]);
    expect(decalLift(b, plan, 'front', engravingBox(e))).toBeGreaterThanOrEqual(2.8);
    const q = plan.plates[0];
    const onPlate = { ...e, x: (q.x0 + q.x1) / 2 + W / 2, y: H - (q.y0 + q.y1) / 2, size: 4 };
    expect(engravingCovers(b, onPlate).length).toBeGreaterThan(0);
    expect(decalLift(b, plan, 'front', engravingBox(onPlate))).toBeGreaterThanOrEqual(q.z + 1.6);
    // nothing in front of the back wall: no lift there
    expect(decalLift(b, plan, 'rear', engravingBox(e))).toBe(0);
  });
});
