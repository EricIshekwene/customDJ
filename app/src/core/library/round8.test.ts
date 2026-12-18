/**
 * Round 8: hand-laid units keep their wall parts and body blocks, and their layout is tested on real control
 * footprints (a key may tuck beside a round platter), not on part rectangles.
 */
import { beforeAll, describe, expect, it } from 'vitest';
import { wallSize } from '../defaults';
import { resolveBuild } from '../resolve';
import { validate } from '../rules';
import { faceCode, flagshipToBuild, handLaidModules, layoutProblems, toHandLaid, validateFlagship } from './flagship';
import type { FlagshipFile } from './flagship';
import { buildRecord, layoutIsClean, loadLibrary, loadLibraryRecords } from './index';
import type { LibraryRecord } from './index';

const BODY = { width: 600, depth: 320, height: 60 };
const file = (parts: FlagshipFile['parts'], body: Partial<FlagshipFile['body']> = {}): FlagshipFile => ({ id: 'test-unit', body: { ...BODY, ...body }, parts });
const jog = { type: 'jog', deck: 1, params: { size: 'custom', diameter: 200, spacing: 'tight' }, x: 20, y: 20 };
const key = (x: number, y: number, extra: Record<string, unknown> = {}): FlagshipFile['parts'][number] => ({ type: 'single-button', params: { size: 'custom', w: 12, h: 12, spacing: 'tight' }, x, y, ...extra });

describe('round 8: face goes through the hand-laid pipeline', () => {
  it('toHandLaid stores the wall as an optional 8th entry and handLaidModules reads it back', () => {
    const parts: FlagshipFile['parts'] = [key(40, 40), key(100, 10, { face: 'front' })];
    const hl = toHandLaid(parts);
    expect(hl[0]).toHaveLength(7);
    expect(hl[1][7]).toBe(faceCode('front'));
    const { modules, unknown } = handLaidModules(hl);
    expect(unknown).toEqual([]);
    expect(modules[0].face).toBeUndefined();
    expect(modules[1].face).toBe('front');
    expect([modules[1].x, modules[1].y, modules[1].rot]).toEqual([100, 10, 0]);
  });

  it('an old 7-entry list still reads as top parts, and a part that may not sit on a wall stays on top', () => {
    const { modules } = handLaidModules([['single-button', {}, 10, 10, 0, 0, 0], ['jog', {}, 50, 50, 0, 1, 0, 1]]);
    expect(modules.map((m) => m.face)).toEqual([undefined, undefined]);
  });

  it('validateFlagship: a wall the catalog does not allow, a bad face, and the body blocks', () => {
    expect(validateFlagship(file([key(100, 10, { face: 'front' })]), 'test-unit')).toEqual([]);
    expect(validateFlagship(file([{ ...jog, face: 'front' }]), 'test-unit').join(' ')).toMatch(/cannot sit on the front wall/);
    expect(validateFlagship(file([key(10, 10, { face: 'side' as never })]), 'test-unit').join(' ')).toMatch(/face must be top, front or rear/);
    const good = file([key(10, 10)], { endCaps: 'rails', feet: 'round', feetHeight: 8, sections: [{ id: 'a', x: 0, y: 0, w: 300, h: 320 }, { id: 'b', x: 300, y: 0, w: 300, h: 320, drop: 2, color: '#202024', finish: 'matte' }] });
    expect(validateFlagship(good, 'test-unit')).toEqual([]);
    const bad = file([key(10, 10)], { endCaps: 'spikes' as never, feetHeight: 90, sections: [{ id: '', x: 0, y: 0, w: 0, h: 10, drop: 40 }] });
    const said = validateFlagship(bad, 'test-unit').join(' | ');
    for (const word of ['endCaps', 'feetHeight', '"id" is missing', 'w and h above 0', 'drop must be']) expect(said).toContain(word);
  });

  it('flagshipToBuild keeps sections, end caps, feet and wall parts as given', () => {
    const b = flagshipToBuild(file([jog, key(100, 10, { face: 'front' })], { endCaps: 'rails', feet: 'tall', feetHeight: 12, sections: [{ id: 'a', x: 0, y: 0, w: 300, h: 320 }] }));
    expect(b.chassis.endCaps).toBe('rails');
    expect(b.chassis.feet).toBe('tall');
    expect(b.chassis.sections).toHaveLength(1);
    const r = resolveBuild(b);
    expect(r.modules.map((m) => m.face ?? 'top')).toEqual(['top', 'front']);
  });
});

describe('round 8: overlaps are tested on control footprints', () => {
  it('a key in the corner of a platter\'s square is tucked, not an overlap; a key on the platter is an overlap', () => {
    // the jog's footprint is a square from (20, 20); its corner is free of the round wheel
    const corner = layoutProblems(flagshipToBuild(file([jog, key(22, 22)])));
    expect(corner.overlaps).toEqual([]);
    expect(corner.tucked).toHaveLength(1);
    expect(layoutIsClean(flagshipToBuild(file([jog, key(22, 22)])), true)).toBe(true);
    expect(layoutIsClean(flagshipToBuild(file([jog, key(22, 22)])))).toBe(false); // the arranged layouts still keep rectangles apart
    const onTop = layoutProblems(flagshipToBuild(file([jog, key(110, 110)])));
    expect(onTop.overlaps).toHaveLength(1);
    expect(layoutIsClean(flagshipToBuild(file([jog, key(110, 110)])), true)).toBe(false);
  });

  it('a wall part never collides with a top part, collides with its wall neighbour, and must stay on its wall', () => {
    const apart = layoutProblems(flagshipToBuild(file([key(100, 10), key(100, 10, { face: 'front' })])));
    expect(apart.overlaps).toEqual([]);
    expect(apart.outside).toEqual([]);
    const same = layoutProblems(flagshipToBuild(file([key(100, 10, { face: 'front' }), key(104, 12, { face: 'front' })])));
    expect(same.overlaps).toHaveLength(1);
    const wall = wallSize(flagshipToBuild(file([key(0, 0)])).chassis, 'front');
    const low = layoutProblems(flagshipToBuild(file([key(100, wall.y0 + wall.height - 4, { face: 'front' })])));
    expect(low.outside).toHaveLength(1);
    expect(low.outside[0].front).toBeGreaterThan(0);
  });
});

describe('round 8: the two proof units in the library', () => {
  let records: LibraryRecord[] = [];
  beforeAll(async () => { records = await loadLibraryRecords(); }, 60_000);

  it('load with panels, end caps, feet and front-wall parts, clean under the full rules', () => {
    for (const id of ['rane-performer', 'rane-four']) {
      const rec = records.find((r) => r.i === id)!;
      expect(rec.x.hl, id).toBeTruthy();
      const { build, report } = buildRecord(rec);
      expect(report.fixes, id).toEqual([]);
      expect(build.modules.length, id).toBeLessThanOrEqual(80);
      expect(build.modules.filter((m) => m.face === 'front').length, id).toBeGreaterThanOrEqual(10);
      expect(build.chassis.sections?.length ?? 0, id).toBeGreaterThanOrEqual(4);
      expect(build.chassis.endCaps, id).toBe('rails');
      const lp = layoutProblems(build);
      expect(lp.overlaps, id).toEqual([]);
      expect(lp.outside, id).toEqual([]);
      expect(lp.tucked.length, id).toBeGreaterThan(0);
      const v = validate(resolveBuild(build));
      expect(v.issues.filter((i) => i.severity === 'error' || i.severity === 'warning').map((i) => i.ruleId), id).toEqual([]);
    }
  });

  it('no hand-laid part carries a maker or partner name in its settings', () => {
    const banned = /serato|rekordbox|traktor|virtualdj|djay|pioneer|alphatheta|denon|rane|numark|technics|roland|hercules|allen|heath|native instruments/i;
    const bad: string[] = [];
    for (const rec of records.filter((r) => r.x.hl)) for (const spec of rec.x.hl!) {
      for (const v of Object.values(spec[1])) if (typeof v === 'string' && banned.test(v)) bad.push(`${rec.i}: ${spec[0]} "${v}"`);
    }
    expect(bad).toEqual([]);
  });
});

describe('round 8: user-test fixes in the library (R7 real gear, R7-6)', () => {
  let records: LibraryRecord[] = [];
  beforeAll(async () => { records = await loadLibraryRecords(); }, 60_000);
  const rec = (id: string): LibraryRecord => records.find((r) => r.i === id)!;

  it('Push 3, Xone:K2 and Mixtour Pro are hand-laid at their size and load clean', () => {
    for (const [id, w, d] of [['ableton-push-3', 380, 318], ['allen-heath-xone-k2', 135, 358], ['reloop-mixtour-pro', 129, 310]] as const) {
      const r = rec(id);
      expect(r.x.hl, id).toBeTruthy();
      const { build, report } = buildRecord(r);
      expect(report.fixes, id).toEqual([]);
      expect([Math.round(build.chassis.width), Math.round(build.chassis.depth)], id).toEqual([w, d]);
      expect(layoutIsClean(build, true), id).toBe(true);
      const v = validate(resolveBuild(build));
      expect(v.issues.filter((i) => i.severity === 'error' || i.severity === 'warning').map((i) => i.ruleId), id).toEqual([]);
    }
    // Push 3: ONE 8 x 8 grid; Xone:K2: the faders lie above the 4 x 4 key matrix
    const push = rec('ableton-push-3').x.hl!;
    expect(push.filter((p) => p[0] === 'button-grid' && p[1].rows === 8 && p[1].cols === 8)).toHaveLength(1);
    const k2 = rec('allen-heath-xone-k2').x.hl!;
    const faders = k2.find((p) => p[0] === 'fader-bank')!;
    const matrix = k2.find((p) => p[0] === 'button-grid' && p[1].rows === 4 && p[1].cols === 4)!;
    expect(faders[3]).toBeLessThan(matrix[3]);
  });

  it('the sizes the user test called wrong are fixed, and none is borrowed from a sibling any more', () => {
    const want: Record<string, [number, number]> = {
      'numark-ns7': [762, 403], 'rane-sixty-one': [254, 363], 'rane-sixty-two': [254, 363], 'native-instruments-traktor-kontrol-z2': [320, 355],
      'pioneer-dj-xdj-aero': [620, 341], 'pioneer-dj-xdj-r1': [617, 354], 'denon-dj-dn-hc4500': [482, 133], 'hercules-djcontrol-jogvision': [530, 275],
    };
    for (const [id, [w, d]] of Object.entries(want)) {
      const r = rec(id);
      expect([r.x.tw, r.x.td, r.x.sz === 'sib'], id).toEqual([w, d, false]);
      expect(r.x.gr, id).toBeUndefined();
    }
  });

  it('ONE MKII is black, battle-mixer pads light in colours', () => {
    const mk2 = buildRecord(rec('rane-one-mkii')).build;
    expect(mk2.chassis.faceColor?.toLowerCase()).toBe('#19191b');
    for (const id of ['pioneer-dj-djm-s11', 'rane-seventy-two-mkii']) {
      const pads = rec(id).x.hl!.filter((p) => p[0] === 'pads');
      expect(pads.length, id).toBeGreaterThan(0);
      expect(pads.every((p) => p[1].led === 'rainbow'), id).toBe(true);
    }
  });

  it('R7-6: the Performer row explains top size against published size', async () => {
    const perf = (await loadLibrary()).find((e) => e.id === 'rane-performer')!;
    expect(perf.sizeNote).toBe('top 783 × 376 mm, overall 783 × 402 mm with what sticks out');
    const push = (await loadLibrary()).find((e) => e.id === 'ableton-push-3')!;
    expect(push.sizeNote).toBeUndefined();
  });
});
