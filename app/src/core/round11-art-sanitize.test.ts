import { describe, expect, it } from 'vitest';
import { sanitizeBuild } from './sanitize';
import { buildFromTemplate } from './templates';
import type { Build } from './types';

/** Round 11 (D9): a picture skin and a picture engraving survive a reload or a build code (they were dropped once). */
describe('own pictures in the build survive sanitize', () => {
  const withArt = (): Build => {
    const b = buildFromTemplate('controller');
    return {
      ...b,
      chassis: { ...b.chassis, skin: { ...b.chassis.skin, pattern: 'artwork', art: 'art-abc12345', fit: 'contain', posX: 0.25, posY: 0.8 } },
      engravings: [{ id: 'e1', text: 'my logo', surface: 'front', x: 60, y: 20, size: 14, rot: 0, font: 'sans', style: 'printed', color: '#ffffff', letterSpacing: 0.1, art: 'art-def67890' }],
    };
  };

  it('keeps the skin picture, its fit and place, and the logo picture', () => {
    const out = sanitizeBuild(JSON.parse(JSON.stringify(withArt())))!;
    expect(out.chassis.skin).toMatchObject({ pattern: 'artwork', art: 'art-abc12345', fit: 'contain', posX: 0.25, posY: 0.8 });
    expect(out.engravings[0].art).toBe('art-def67890');
  });

  it('drops a picture id the app did not make, and an artwork skin without one reads as plain', () => {
    const b = withArt();
    const bad = { ...b, chassis: { ...b.chassis, skin: { ...b.chassis.skin, art: 'javascript:alert(1)', posX: 7 } }, engravings: [{ ...b.engravings[0], art: '<svg>' }] };
    const out = sanitizeBuild(JSON.parse(JSON.stringify(bad)))!;
    expect(out.chassis.skin.art).toBeUndefined();
    expect(out.chassis.skin.pattern).toBe('none');
    expect(out.engravings[0].art).toBeUndefined();
  });

  it('clamps the place of the picture to the panel', () => {
    const b = withArt();
    const out = sanitizeBuild(JSON.parse(JSON.stringify({ ...b, chassis: { ...b.chassis, skin: { ...b.chassis.skin, posX: -3, posY: 9 } } })))!;
    expect(out.chassis.skin.posX).toBe(0);
    expect(out.chassis.skin.posY).toBe(1);
  });
});
