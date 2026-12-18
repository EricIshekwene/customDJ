/**
 * Round 12 (LIB12): real units look like the real thing.
 *  - The Kontrol S8 style is black from every angle: "glossy display windows" no longer makes the whole top plate a
 *    gloss metal mirror (it read light grey from above); a gloss top on a plastic unit is gloss plastic.
 *  - NS7, Sixty-One and Kontrol Z2 styles are hand-laid at their carried size instead of a few parts on an empty plate.
 *  - Xone:92 and Xone:96: the knob column above each strip is that channel's gain and EQ, so no "no trim" note.
 *  - TX-6 at its carried 90 x 62 mm with six mini faders (core/BODY.md section 22).
 */
import { describe, expect, it } from 'vitest';
import { resolveBuild } from '../resolve';
import { validate } from '../rules';
import { buildFromLibrary, layoutIsClean, loadLibrary } from './index';

const verdictOf = async (id: string) => {
  const b = await buildFromLibrary(id);
  return { b, v: validate(resolveBuild(b)) };
};

describe('round 12: colours follow the record', () => {
  it('the Kontrol S8 style has a matte black top, not a gloss metal one', async () => {
    const { b } = await verdictOf('native-instruments-traktor-kontrol-s8');
    expect(b.chassis.faceFinish).not.toBe('gloss');
    expect(b.chassis.faceColor).toBe('#28282c');
    expect(b.chassis.color).toBe('#1f1f22');
  });

  it('a gloss display strip does not make the top gloss; a gloss top is drawn satin so it keeps its colour', async () => {
    expect((await buildFromLibrary('alphatheta-euphonia')).chassis.faceFinish).toBe('matte');
    for (const id of ['stanton-scs-3d-dascratch', 'stanton-scs-3m-damix', 'pioneer-dj-ddj-wego4']) {
      const ch = (await buildFromLibrary(id)).chassis;
      expect(ch.faceFinish, id).toBe('satin');
      expect(ch.faceMaterial, id).toBe('abs');
    }
    // the gloss red battle mixer reads red from above, not pink
    expect((await buildFromLibrary('pioneer-dj-djm-s5')).chassis.faceFinish).toBe('satin');
    // no library unit has a gloss top plate
    const { loadLibraryRecords } = await import('./index');
    expect((await loadLibraryRecords()).filter((r) => r.x.ch?.faceFinish === 'gloss').map((r) => r.i)).toEqual([]);
  });
});

describe('round 12: sparse real units are laid out like the real ones', () => {
  const UNITS: Array<[string, number, number, number]> = [
    // id, carried width, carried depth, at least this many parts (was 11, 4 and 4)
    ['numark-ns7', 762, 403, 20],
    ['rane-sixty-one', 254, 363, 12],
    ['native-instruments-traktor-kontrol-z2', 320, 355, 15],
  ];
  it.each(UNITS)('%s is hand-laid at its carried size, clean and with nothing to fix', async (id, w, d, min) => {
    const e = (await loadLibrary()).find((q) => q.id === id)!;
    expect(e.handLaid).toBe(true);
    expect([e.width, e.depth]).toEqual([w, d]);
    const { b, v } = await verdictOf(id);
    expect(b.modules.length).toBeGreaterThanOrEqual(min);
    expect(layoutIsClean(b, true)).toBe(true);
    expect(v.errors).toBe(0);
    expect(v.warnings).toBe(0);
  });
});

describe('round 12: the Xone mixers have a trim on every channel', () => {
  it.each(['allen-heath-xone-92', 'allen-heath-xone-96'])('%s: no "no trim" note, the trim row is ticked', async (id) => {
    const { v } = await verdictOf(id);
    expect(v.issues.filter((i) => i.ruleId === 'mixer.trim')).toEqual([]);
    expect(v.checklist.find((c) => c.id === 'trim')?.state).not.toBe('optional');
    expect(v.limits).toEqual([]);
    expect(v.tone).toBe('ok');
  });
});

describe('round 12: TX-6 at its real size', () => {
  it('is hand-laid at 90 x 62 mm with six mini faders and nothing to fix', async () => {
    const e = (await loadLibrary()).find((q) => q.id === 'teenage-engineering-tx-6')!;
    expect(e.handLaid).toBe(true);
    expect([e.width, e.depth]).toEqual([90, 62]);
    const { b, v } = await verdictOf('teenage-engineering-tx-6');
    const faders = b.modules.filter((m) => m.type === 'single-fader');
    expect(faders.length).toBe(6);
    expect(faders.every((m) => m.params.faderSize === 'mini')).toBe(true);
    expect(layoutIsClean(b, true)).toBe(true);
    expect(v.errors).toBe(0);
  });
});
