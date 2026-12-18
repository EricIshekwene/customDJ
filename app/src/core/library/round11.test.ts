/**
 * Round 11 (POCKET11): the pocket size outliers are hand-laid at their carried size (pocket parts, pocket spacing),
 * and no listed unit is built over OUTLIER (1.3x) its carried top area, with one named exception.
 */
import { describe, expect, it } from 'vitest';
import { OUTLIER, loadLibrary } from './index';

/** units still built over 1.3x, each with the reason it cannot be fixed in the library files */
const EXCEPTIONS: Record<string, string> = {
  // six channel faders: the engine's fader body is 16 mm wide (core/primitives.ts FADER_BODY), so six need 101 mm or
  // more; the carried 90 x 62 mm (an estimate) cannot hold them until the catalog has a mini fader
  'teenage-engineering-tx-6': 'six faders need more width than the whole unit has',
};

const FIXED = ['monster-go-dj', 'stokyo-record-mate', 'numark-dj2go2-touch', 'hercules-djcontrol-mix', 'hercules-djcontrol-starlight'];

describe('round 11: pocket size outliers', () => {
  it('no listed unit is built over 1.3x its carried size, except the named ones', async () => {
    const entries = await loadLibrary();
    const over = entries
      .filter((e) => e.realWidth && e.realDepth && e.width * e.depth > e.realWidth * e.realDepth * OUTLIER)
      .map((e) => e.id).sort();
    expect(over).toEqual(Object.keys(EXCEPTIONS).sort());
  });

  it('the fixed units are hand-laid within 10 % of their carried size and carry no oversize note', async () => {
    const entries = await loadLibrary();
    for (const id of FIXED) {
      const e = entries.find((q) => q.id === id)!;
      expect(e.handLaid, id).toBe(true);
      expect(e.realWidth && e.realDepth, id).toBeTruthy();
      const ratio = (e.width * e.depth) / (e.realWidth! * e.realDepth!);
      expect(ratio, id).toBeGreaterThanOrEqual(0.9);
      expect(ratio, id).toBeLessThanOrEqual(1.1);
      expect(e.sizeNote ?? '', id).not.toMatch(/bigger than its own/);
    }
    // the only published size among them is the DJControl Mix: built at exactly that size
    const mix = entries.find((q) => q.id === 'hercules-djcontrol-mix')!;
    expect(mix.realSizeSource).toBe('published');
    expect([mix.width, mix.depth]).toEqual([340, 100]);
  });
});
