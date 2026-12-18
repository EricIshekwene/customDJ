import { describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { faderBody, faderEnd } from '../core/primitives';
import type { FaderPrim } from '../core/types';
import { refitTarget, resizeFraming } from './focus';
import { MINI_CAP, faderCap, miniCapScale } from './Parts';
import { edgeLineWidth, faderSlotLen } from './Prims';
import { GLOSS_TOP_K, glossViewK, surfaceParams } from './shared';
import stage from './Stage.tsx?raw';

loadCatalog();
const body = { width: 600, depth: 320, height: 50 };
const D2R = Math.PI / 180;

describe('round 13: mini faders are drawn small', () => {
  it('a mini cap is about 6 x 8 x 6 mm whatever its kind, inside the 10 mm body', () => {
    for (const kind of ['line', 'tempo', 'cross', 'fat', 'slim'] as Array<FaderPrim['cap']>) {
      const fc = faderCap(kind);
      const [sx, sy, sz] = miniCapScale(fc);
      expect(fc.w * sx).toBeCloseTo(MINI_CAP.w, 5);
      expect(fc.l * sz).toBeCloseTo(MINI_CAP.l, 5);
      expect(fc.h * sy).toBeCloseTo(MINI_CAP.h, 5);
      expect(fc.w * sx).toBeLessThan(faderBody({ mini: true }));
    }
  });
  it('the slot is faderEnd(p) past each end: the club fader is unchanged, the mini one shorter', () => {
    expect(faderSlotLen({ travel: 60 })).toBe(72); // as before round 13
    expect(faderSlotLen({ travel: 25, mini: true })).toBe(25 + faderEnd({ mini: true }) * 2 - 3);
    // the cap's stem still fits inside the slot at both ends of its travel
    expect(faderSlotLen({ travel: 25, mini: true }) / 2).toBeGreaterThan(25 / 2 + 1.5);
  });
});

describe('round 13: a body resize keeps the guided focus', () => {
  it('keeps flying to the target unless the person took the camera', () => {
    expect(resizeFraming({ target: { moduleIds: ['jog-1'] }, userMoved: false })).toBe('focus');
    expect(resizeFraming({ target: { moduleIds: ['jog-1'] }, userMoved: true })).toBe('whole');
    expect(resizeFraming({ target: null, userMoved: false })).toBe('whole');
  });
  it('a whole-face view grows with the body; parts and other areas stay as they are', () => {
    const grown = { ...body, width: 700, height: 60 };
    const top = { rect: { x: 0, y: 0, w: 600, h: 320 }, face: 'top' as const, pad: 24 };
    expect(refitTarget(top, body, grown).rect).toEqual({ x: 0, y: 0, w: 700, h: 320 });
    const front = { rect: { x: 0, y: 0, w: 600, h: 50 }, face: 'front' as const };
    expect(refitTarget(front, body, grown).rect).toEqual({ x: 0, y: 0, w: 700, h: 60 });
    const area = { rect: { x: 300, y: 250, w: 216, h: 150 } };
    expect(refitTarget(area, body, grown)).toBe(area);
    const parts = { moduleIds: ['pads-1'], orbit: true };
    expect(refitTarget(parts, body, grown)).toBe(parts);
    expect(refitTarget({ whole: true, face: 'rear' }, body, grown).rect).toEqual({ x: 0, y: 0, w: 700, h: 60 });
  });
  it('the stage re-frames through the focus rules, not straight to the whole unit', () => {
    const block = stage.slice(stage.indexOf('const reframeAfterResize'), stage.indexOf('const reframeAfterResize') + 1800);
    expect(block).toContain('resizeFraming(fs)');
    expect(block).toContain('refitTarget(');
    expect(stage).toMatch(/setTimeout\(\(\) => reframeAfterResize\(before\), 260\)/);
  });
});

describe('round 13: gloss tops from above', () => {
  it('a gloss top reflects the full studio from the usual views and much less of it straight from above', () => {
    expect(glossViewK(Math.cos(50 * D2R))).toBe(1); // the orbit view
    expect(glossViewK(Math.cos(37 * D2R))).toBe(1); // a guided part view
    expect(glossViewK(1)).toBeCloseTo(GLOSS_TOP_K, 5); // Top
    expect(glossViewK(Math.cos(8 * D2R))).toBeLessThan(0.6);
    // it never steps: monotone between the two
    let last = 2;
    for (let a = 0; a <= 40; a += 2) { const k = glossViewK(Math.cos((40 - a) * D2R)); expect(k).toBeLessThanOrEqual(last + 1e-9); last = k; }
  });
});

describe('round 13: likeness', () => {
  it('gloss on a metal top is lacquered paint, not a coloured mirror; other finishes keep their metal', () => {
    expect(surfaceParams('aluminum', 'gloss').metalness).toBeLessThanOrEqual(0.3);
    expect(surfaceParams('aluminum', 'gloss').clearcoat).toBe(1);
    expect(surfaceParams('steel', 'matte').metalness).toBe(1);
    expect(surfaceParams('aluminum', 'brushed').metalness).toBe(1);
  });
  it('a big edge-lit START/STOP key has a bold lit frame, other edge-lit keys a thin line', () => {
    expect(edgeLineWidth({ size: 'large' })).toBeGreaterThanOrEqual(1.8);
    expect(edgeLineWidth({})).toBeLessThan(1.2);
  });
});
