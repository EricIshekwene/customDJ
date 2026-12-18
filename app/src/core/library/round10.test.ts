/**
 * Round 10 (UNITS10): library settings are stored upgraded (a jog's old `center` is its centre display), the
 * Performer's mixer nose, and size outliers that say so.
 */
import { describe, expect, it } from 'vitest';
import { sanitizeBuild } from '../sanitize';
import { OUTLIER, buildFromLibrary, buildRecord, loadLibrary, loadLibraryRecords, upgradeRecord } from './index';
import type { LibraryRecord } from './index';
import performerFile from '../../../../tools/library/flagships/controllers/rane-performer.json';

const jogsOf = (r: LibraryRecord): Array<Record<string, unknown>> => [
  ...r.x.dk, ...r.x.g, ...(r.x.hl ?? []),
].filter((s) => s[0] === 'jog').map((s) => s[1] as Record<string, unknown>);

describe('round 10: library jogs show their real centre display', () => {
  it('data.json is stored upgraded: no record changes under upgradeRecord, no jog keeps the old `center`', async () => {
    const recs = await loadLibraryRecords();
    const stale = recs.filter((r) => upgradeRecord(r) !== r).map((r) => r.i);
    expect(stale).toEqual([]);
    const old = recs.filter((r) => jogsOf(r).some((p) => 'center' in p)).map((r) => r.i);
    expect(old).toEqual([]);
    // the conversion carried the old centres over: plenty of library jogs have a centre display
    expect(recs.filter((r) => jogsOf(r).some((p) => typeof p.display === 'string' && p.display !== 'none')).length).toBeGreaterThan(20);
  });

  it('upgradeRecord turns an old `center` into the display (and is the same object when nothing changes)', async () => {
    const rec = (await loadLibraryRecords()).find((r) => r.i === 'pioneer-dj-ddj-800')!;
    const old: LibraryRecord = { ...rec, x: { ...rec.x, dk: rec.x.dk.map((s) => (s[0] === 'jog' ? ['jog', { size: '6in', center: 'screen-round' }] : s)) } };
    const up = upgradeRecord(old);
    expect(up).not.toBe(old);
    const jp = jogsOf(up)[0];
    expect(jp.center).toBeUndefined();
    expect(jp.display).toBe('screen-round');
    expect(upgradeRecord(up)).toBe(up);
    // buildRecord reads an old record the same way, and its build survives sanitize unchanged
    const b = buildRecord(old).build;
    const jogs = b.modules.filter((m) => m.type === 'jog');
    expect(jogs.length).toBe(2);
    for (const j of jogs) { expect(j.params.center).toBeUndefined(); expect(j.params.display).toBe('screen-round'); }
    expect(sanitizeBuild(JSON.parse(JSON.stringify(b)))).toEqual(b);
  });

  it('a library unit with a round jog screen loads with it in the editor', async () => {
    const b = await buildFromLibrary('pioneer-dj-ddj-800');
    const jog = b.modules.find((m) => m.type === 'jog')!;
    expect(jog.params.display).toBe('screen-round');
    expect(jog.params.center).toBeUndefined();
  });
});

describe('round 10: the Performer mixer nose', () => {
  it('the flagship file and the library unit carry frontExtend 7 on the mixer section', async () => {
    const file = performerFile as unknown as { body: { sections: Array<{ id: string; frontExtend?: number }> } };
    expect(file.body.sections.find((s) => s.id === 'mixer')?.frontExtend).toBe(7);
    const b = await buildFromLibrary('rane-performer');
    const mixer = (b.chassis.sections ?? []).find((s) => s.id === 'mixer') as { frontExtend?: number } | undefined;
    expect(mixer?.frontExtend).toBe(7);
    // only the mixer has a nose
    expect((b.chassis.sections ?? []).filter((s) => (s as { frontExtend?: number }).frontExtend).length).toBe(1);
  });
});

describe('round 10: size outliers', () => {
  it('every listed unit built over 1.3x its real top area says so in its row; the fixed ones fit', async () => {
    const entries = await loadLibrary();
    const over = entries.filter((e) => e.realWidth && e.realDepth && e.width * e.depth > e.realWidth * e.realDepth * OUTLIER);
    for (const e of over) expect(e.sizeNote, e.id).toMatch(/ours \d+ × \d+ mm: our parts are bigger than its own$/);
    // fixed this round: KAOSS DJ without needle strips, the DN-MC2000 / MC3000 and P32 DJ at their own size (not a sibling's)
    for (const id of ['korg-kaoss-dj', 'denon-dj-dn-mc3000', 'denon-dj-dn-mc2000', 'hercules-p32-dj']) {
      const e = entries.find((q) => q.id === id)!;
      expect(e.width * e.depth, id).toBeLessThanOrEqual((e.realWidth ?? 0) * (e.realDepth ?? 0) * OUTLIER);
    }
    // the GO-DJ has one touch screen in the middle, not one per deck
    const go = await buildFromLibrary('monster-go-dj');
    expect(go.modules.filter((m) => m.type === 'deck-display').length).toBe(0);
    expect(go.modules.filter((m) => m.type === 'main-display').length).toBe(1);
    expect(over.length).toBeLessThanOrEqual(6);
  });
});
