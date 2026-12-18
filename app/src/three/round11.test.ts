import { describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { bodyShape } from '../core/defaults';
import { flagshipToBuild } from '../core/library/flagship';
import { buildFromLibrary } from '../core/library';
import { resolveBuild } from '../core/resolve';
import { sanitizeBuild } from '../core/sanitize';
import { likenessPlan } from './Likeness';
import { litScreenFor } from './jogScreen';
import { footSpots } from './tilt';
import { footWidthOf } from './shared';
import performer from '../../../tools/library/flagships/controllers/rane-performer.json';
import four from '../../../tools/library/flagships/controllers/rane-four.json';

loadCatalog();
type F = Parameters<typeof flagshipToBuild>[0];

describe('round 11 likeness', () => {
  it('a plain body gets no likeness details', () => {
    const b = flagshipToBuild({ ...(performer as unknown as F), body: { ...(performer as unknown as F).body, frontRibs: undefined, frontPlates: undefined, capFeet: undefined } as F['body'] });
    const p = likenessPlan(resolveBuild(b));
    expect(p.ribs.length + p.plates.length + p.brackets.length + p.pucks.length).toBe(0);
    expect(p.strip).toBeNull();
  });
  it('Performer: ribbed deck fronts (not the mixer nose), two framed plates, four end-cap feet to the desk', () => {
    const b = flagshipToBuild(performer as unknown as F);
    const p = likenessPlan(resolveBuild(b));
    const W = b.chassis.width;
    expect(p.plates).toHaveLength(2);
    expect(p.brackets).toHaveLength(4);
    expect(p.brackets.every((q) => q.y0 === -bodyShape(b.chassis).feetHeight)).toBe(true);
    expect(p.ribs.length).toBeGreaterThan(0);
    // the mixer panel (278.5 .. 505 mm from the left) keeps a plain front
    for (const r of p.ribs) expect(r.x1 <= 278.5 - W / 2 + 0.01 || r.x0 >= 505 - W / 2 - 0.01).toBe(true);
    // ribs never run behind a plate
    for (const r of p.ribs) for (const q of p.plates) expect(r.x1 <= q.x0 || r.x0 >= q.x1).toBe(true);
    // the stage's own feet hide inside the brackets
    const f = footSpots(b.chassis);
    expect(f.x).toBeGreaterThan(W / 2 - 20);
    expect(footWidthOf(b.chassis, 22)).toBe(0);
  });
  it('Four: 70 mm puck feet at the measured spots, plates behind mic and headphones, a lit strip', () => {
    const b = flagshipToBuild(four as unknown as F);
    const p = likenessPlan(resolveBuild(b));
    expect(p.pucks).toHaveLength(4);
    expect(p.pucks[0].r).toBe(35);
    expect(Math.abs(Math.abs(p.pucks[0].x) - (b.chassis.width / 2 - 52))).toBeLessThan(0.5);
    expect(p.plates).toHaveLength(2);
    expect(p.strip?.color).toBe('#2f7bff');
    expect(footSpots(b.chassis).x).toBeCloseTo(Math.abs(p.pucks[1].x), 3);
  });
  it('sanitize keeps the new fields exactly and drops bad ones', () => {
    const b = flagshipToBuild(four as unknown as F);
    const again = sanitizeBuild(JSON.parse(JSON.stringify(b)));
    expect(again!.chassis.puckFeet).toBe(70);
    expect(again!.chassis.ledStrip).toBe('#2f7bff');
    expect(again!.chassis.frontPlates).toBe(true);
    const bad = sanitizeBuild({ ...b, chassis: { ...b.chassis, puckFeet: 500, ledStrip: 'blue', capFeet: 'yes' } });
    expect(bad!.chassis.puckFeet).toBe(100);
    expect(bad!.chassis.ledStrip).toBeUndefined();
    expect(bad!.chassis.capFeet).toBeUndefined();
  });
  it('library units carry the fields and screen centres are drawn lit', async () => {
    const p = await buildFromLibrary('rane-performer');
    expect(p.chassis.frontRibs && p.chassis.capFeet).toBe(true);
    const jog = p.modules.find((m) => m.type === 'jog');
    expect(litScreenFor(String(jog?.params.display), String(jog?.params.displayContent))).toBe(true);
    const f = await buildFromLibrary('rane-four');
    expect(f.chassis.puckFeet).toBe(70);
    expect(litScreenFor('screen-small', 'bpm')).toBe(true);
    expect(litScreenFor('logo', 'bpm')).toBe(false);
    expect(litScreenFor('screen-round', 'time')).toBe(false);
  });
});
