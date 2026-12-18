/**
 * Round 16 (LIKE16): the CDJ-3000 and Xone:92 styles read as the real units (USERTEST-C, UC4 and UC5).
 *  - CDJ-3000 style: a near-black jog top with a silver rim and a dimpled side, tall metal-look puck feet, CUE and PLAY
 *    as dark keys lit round the edge, USB and SD on the top left of the screen.
 *  - Xone:92 style: silver, two MIC/RTN columns with their own short faders bottom left, the two filter sections as
 *    columns either side of the four channels; the MK2 has the same layout, dark, and the list counts both alike.
 */
import { describe, expect, it } from 'vitest';
import { resolveBuild } from '../resolve';
import { validate } from '../rules';
import { buildFromLibrary, layoutIsClean, loadLibrary } from './index';
import type { Build, PlacedModule } from '../types';

const luminance = (hex: string): number => {
  const n = parseInt(hex.replace('#', ''), 16);
  return (0.2126 * ((n >> 16) & 255) + 0.7152 * ((n >> 8) & 255) + 0.0722 * (n & 255)) / 255;
};
const centreX = (b: Build, m: PlacedModule): number => {
  const r = resolveBuild(b).modules.find((x) => x.placed.id === m.id)!;
  return r.bounds.x + r.bounds.w / 2;
};

describe('UC4: the CDJ-3000 style', () => {
  it('jog: near-black top, silver chrome rim, dimpled side; still touch-sensitive', async () => {
    const b = await buildFromLibrary('pioneer-dj-cdj-3000');
    const jog = b.modules.find((m) => m.type === 'jog')!;
    expect(luminance(String(jog.params.platterColor))).toBeLessThan(0.12);
    expect(jog.params.top).not.toBe('touch-metal'); // a metal top mirrors the studio and reads light grey from above
    expect(jog.params.touch ?? 'auto').not.toBe('off');
    expect(jog.params.rimFinish).toBe('chrome');
    expect(luminance(String(jog.params.rimColor))).toBeGreaterThan(0.75);
    expect(jog.params.side).toBe('dimpled');
  });

  it('stands on tall puck feet; CUE and PLAY are dark keys lit round the edge; USB and SD on the top, left of the screen', async () => {
    const b = await buildFromLibrary('pioneer-dj-cdj-3000');
    expect(b.chassis.feetHeight).toBe(30);
    expect(b.chassis.puckFeet).toBeGreaterThanOrEqual(50);
    expect(b.modules.find((m) => m.type === 'transport')!.params.keyLight).toBe('edge');
    const slots = b.modules.filter((m) => m.type === 'media-slot');
    expect(slots.map((m) => m.params.media).sort()).toEqual(['sd', 'usb']);
    const screen = b.modules.find((m) => m.type === 'deck-display')!;
    for (const s of slots) {
      expect(s.face ?? 'top').toBe('top');
      expect(s.x).toBeLessThan(screen.x);
      expect(s.y).toBeLessThan(screen.y + 140);
    }
    const v = validate(resolveBuild(b));
    expect(v.issues.filter((i) => i.severity !== 'info').map((i) => i.ruleId)).toEqual([]);
    expect(v.issues.map((i) => i.ruleId)).toEqual([]);
    expect(layoutIsClean(b, true)).toBe(true);
  }, 30_000);
});

describe('UC5: the Xone:92 style', () => {
  it('silver with dark legends (the MK2 is the dark one)', async () => {
    const b = await buildFromLibrary('allen-heath-xone-92');
    expect(luminance(b.chassis.faceColor)).toBeGreaterThan(0.55);
    const hex = b.chassis.faceColor.replace('#', '');
    const [r, g, bl] = [0, 2, 4].map((i) => parseInt(hex.slice(i, i + 2), 16));
    expect(Math.max(r, g, bl) - Math.min(r, g, bl)).toBeLessThan(16); // grey, not slate blue
    expect(luminance(b.look.legendColor)).toBeLessThan(0.3);
    const mk2 = await buildFromLibrary('allen-heath-xone-92-mk2');
    expect(luminance(mk2.chassis.faceColor)).toBeLessThan(0.3);
  });

  it('two short MIC/RTN faders bottom left; the filters are columns either side of the four channels', async () => {
    for (const id of ['allen-heath-xone-92', 'allen-heath-xone-92-mk2']) {
      const b = await buildFromLibrary(id);
      const strips = b.modules.filter((m) => m.type === 'channel-strip');
      expect(strips, id).toHaveLength(4);
      const stripXs = strips.map((m) => centreX(b, m));
      const mic = b.modules.find((m) => m.type === 'fader-bank')!;
      expect(Number(mic.params.count), id).toBe(2);
      expect(centreX(b, mic), id).toBeLessThan(Math.min(...stripXs));
      expect(mic.y, id).toBeGreaterThan(b.chassis.depth / 2);
      const freq = b.modules.filter((m) => m.type === 'single-knob' && m.params.legend === 'FREQ').map((m) => centreX(b, m)).sort((a, c) => a - c);
      expect(freq, id).toHaveLength(2);
      expect(freq[0], id).toBeLessThan(Math.min(...stripXs));
      expect(freq[0], id).toBeGreaterThan(centreX(b, mic));
      expect(freq[1], id).toBeGreaterThan(Math.max(...stripXs));
      expect(b.modules.filter((m) => m.type === 'single-knob' && m.params.legend === 'RESONANCE'), id).toHaveLength(2);
      expect(validate(resolveBuild(b)).issues.map((i) => i.ruleId), id).toEqual([]);
      expect(layoutIsClean(b, true), id).toBe(true);
    }
  }, 30_000);

  it('the list counts the Xone:92 and the MK2 alike', async () => {
    const lib = await loadLibrary();
    const one = lib.find((e) => e.id === 'allen-heath-xone-92')!;
    const mk2 = lib.find((e) => e.id === 'allen-heath-xone-92-mk2')!;
    expect(one.channels).toBe(mk2.channels);
    expect(mk2.fidelity).toBe('detailed');
  });
});
