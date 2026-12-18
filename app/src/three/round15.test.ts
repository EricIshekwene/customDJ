import { beforeAll, describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { BODY_LIMITS, bodyShape } from '../core/defaults';
import { resolveBuildFresh } from '../core/resolve';
import { buildFromTemplate } from '../core/templates';
import type { Chassis, Look } from '../core/types';
import { focusParts, grewBody } from './focus';
import { footWidthOf, partsLookKey } from './shared';
import { printKey } from './textures';
import { feetOf, tiltBox, tiltRad } from './tilt';

const D2R = Math.PI / 180;
beforeAll(() => { loadCatalog(); });

describe('round 15 (C1-6): the 3D reads the one limits table the rules use', () => {
  it('feet, tilt and foot width are drawn no taller or steeper than the checks count', () => {
    const ch = { ...buildFromTemplate('controller').chassis, feetHeight: 60, tilt: 25, feetWidth: 500 } as Chassis & { feetWidth: number };
    expect(feetOf(ch)).toBe(BODY_LIMITS.feetHeight[1]);
    expect(feetOf(ch)).toBe(bodyShape(ch).feetHeight);
    expect(tiltRad(ch)).toBeCloseTo(BODY_LIMITS.tilt[1] * D2R, 9);
    expect(footWidthOf(ch, feetOf(ch))).toBe(BODY_LIMITS.feetWidth[1]);
    // the framing box stands on the same feet: its floor is the limit, not the 60 mm asked for
    expect(tiltBox({ ...ch, tilt: 5 }).y0).toBeGreaterThanOrEqual(-BODY_LIMITS.feetHeight[1] - 1e-6);
  });
  it('a body inside the limits draws as before', () => {
    const ch = { ...buildFromTemplate('controller').chassis, feetHeight: 12, tilt: 6 };
    expect(feetOf(ch)).toBe(12);
    expect(tiltRad(ch)).toBeCloseTo(6 * D2R, 9);
    expect(feetOf({ ...ch, feetHeight: undefined } as unknown as Chassis)).toBe(bodyShape({}).feetHeight);
  });
});

describe('round 15 (C1-8): a colour or glow change does not redraw the parts', () => {
  const look: Look = { accent: '#ff6a00', capColor: '#202024', buttonColor: '#2a2a2e', padColor: '#303034', legendColor: '#d8d8de', legends: true, glow: 0.6 };
  const r = resolveBuildFresh(buildFromTemplate('controller', 'ctl-essentials'));
  it('the print key ignores accent, cap, button and pad colours and the glow', () => {
    for (const rm of r.modules) {
      const k = printKey(rm, look, '#151517');
      for (const change of [{ accent: '#00aaff' }, { capColor: '#eeeeee' }, { buttonColor: '#ff0000' }, { padColor: '#00ff00' }, { glow: 0 }, { glow: 1 }]) {
        expect(printKey(rm, { ...look, ...change }, '#151517')).toBe(k);
      }
      // a slightly different dark plate prints the same
      expect(printKey(rm, look, '#18181b')).toBe(k);
    }
  });
  it('the print key follows the legend ink, the legends switch and a plate that turns light', () => {
    const rm = r.modules[0];
    const k = printKey(rm, look, '#151517');
    expect(printKey(rm, { ...look, legendColor: '#ffcc00' }, '#151517')).not.toBe(k);
    expect(printKey(rm, { ...look, legends: false }, '#151517')).not.toBe(k);
    expect(printKey(rm, look, '#f2f2f2')).not.toBe(k);
  });
  it('the parts see one look while only the glow moves', () => {
    const key = partsLookKey(look);
    for (const glow of [0, 0.2, 0.9, 1]) expect(partsLookKey({ ...look, glow } as Look)).toBe(key);
    expect(partsLookKey({ ...look, accent: '#00aaff' })).not.toBe(key);
    expect(partsLookKey({ ...look, buttonColor: '#ffffff' })).not.toBe(key);
  });
});

describe('round 15 (D-1): chapter close-ups frame every deck', () => {
  const r = resolveBuildFresh(buildFromTemplate('controller', 'ctl-essentials'));
  const jogs = r.modules.filter((m) => m.placed.type === 'jog');
  const deck1 = jogs.find((m) => (m.placed.deck ?? 1) === 1)!;
  it('a guided view of deck 1 jog also frames the deck 2 jog (and nothing else)', () => {
    expect(jogs.length).toBe(2);
    const got = focusParts({ moduleIds: [deck1.placed.id], orbit: true }, r.modules);
    expect(got.map((m) => m.placed.id).sort()).toEqual(jogs.map((m) => m.placed.id).sort());
    expect(focusParts({ moduleIds: [deck1.placed.id], pad: 40 }, r.modules)).toHaveLength(2);
  });
  it('the inspector close-up and an explicit partners: false keep to the part named', () => {
    expect(focusParts({ moduleIds: [deck1.placed.id], pad: 6 }, r.modules)).toEqual([deck1]);
    expect(focusParts({ moduleIds: [deck1.placed.id], partners: false }, r.modules)).toEqual([deck1]);
  });
  it('a shared part (the mixer) and unknown ids add no partners', () => {
    const shared = r.modules.find((m) => m.def.scope !== 'deck')!;
    expect(focusParts({ moduleIds: [shared.placed.id] }, r.modules)).toEqual([shared]);
    expect(focusParts({ moduleIds: ['nope'] }, r.modules)).toEqual([]);
    expect(focusParts({ face: 'rear' }, r.modules)).toEqual([]);
  });
  it('a body that grew is shown whole for a moment; a shrink or a hair is not', () => {
    const b = { width: 592, depth: 396, height: 50 };
    expect(grewBody(b, { ...b, width: 644 })).toBe(true);
    expect(grewBody(b, { ...b, depth: 498 })).toBe(true);
    expect(grewBody(b, { ...b, width: 540 })).toBe(false);
    expect(grewBody(b, { ...b, width: 593 })).toBe(false);
  });
});
