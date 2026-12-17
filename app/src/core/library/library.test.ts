import { beforeAll, describe, expect, it } from 'vitest';
import { SIZE_LIMITS } from '../defaults';
import { priceBuild } from '../pricing/engine';
import { resolveBuild } from '../resolve';
import { validate } from '../rules';
import { applyFixChecked } from '../store';
import type { Build } from '../types';
import {
  LIBRARY_DISCLAIMER, buildFromLibrary, buildRecord, layoutIsClean, loadLibrary, loadLibraryRecords, normalize, searchLibrary,
} from './index';
import type { LibraryEntry, LibraryRecord } from './index';

let entries: LibraryEntry[] = [];
let records: LibraryRecord[] = [];

beforeAll(async () => {
  entries = await loadLibrary();
  records = await loadLibraryRecords();
});

/** a build without the ids that change on every run */
const shape = (b: Build): unknown => ({
  ...b, id: '', modules: b.modules.map((m) => ({ ...m, id: '' })),
});

describe('reference library', () => {
  it('has all 369 models with unique ids and complete entries', () => {
    expect(entries).toHaveLength(369);
    expect(new Set(entries.map((e) => e.id)).size).toBe(369);
    for (const e of entries) {
      expect(e.brand.length, e.id).toBeGreaterThan(0);
      expect(e.model.length, e.id).toBeGreaterThan(0);
      expect(['controller', 'player', 'mixer', 'turntable', 'addon'], e.id).toContain(e.base);
      expect(['detailed', 'approximate'], e.id).toContain(e.fidelity);
      expect(e.parts, e.id).toBeGreaterThan(0);
      expect(e.blurb, e.id).not.toMatch(/\u2014/);
      expect(e.width, e.id).toBeGreaterThanOrEqual(SIZE_LIMITS.width[0]);
      expect(e.depth, e.id).toBeGreaterThanOrEqual(SIZE_LIMITS.depth[0]);
    }
    expect(LIBRARY_DISCLAIMER).toMatch(/Not affiliated/);
  });

  it('builds every entry: no errors, nothing off the faceplate, no overlaps, body within limits, finite price', { timeout: 20_000 }, () => {
    const bad: string[] = [];
    for (const rec of records) {
      // the same path as buildFromLibrary: the engine's own fixes are the fallback when a rule changed after the conversion
      const first = buildRecord(rec);
      const { build, report } = first.report.remaining.length ? buildRecord(rec, applyFixChecked) : first;
      const r = resolveBuild(build);
      const verdict = validate(r, { vet: false });
      const c = build.chassis;
      const price = priceBuild(r).total;
      const problems: string[] = [];
      if (report.unknown.length) problems.push(`unknown parts ${report.unknown.join(', ')}`);
      if (r.unknown.length) problems.push('unresolved parts');
      if (build.modules.length === 0) problems.push('no parts');
      if (verdict.errors > 0) problems.push(verdict.issues.filter((i) => i.severity === 'error').map((i) => i.ruleId).join(', '));
      if (!layoutIsClean(build)) problems.push('layout not clean');
      if (c.width < SIZE_LIMITS.width[0] || c.width > SIZE_LIMITS.width[1] || c.depth < SIZE_LIMITS.depth[0] || c.depth > SIZE_LIMITS.depth[1]
        || c.height < SIZE_LIMITS.height[0] || c.height > SIZE_LIMITS.height[1]) problems.push(`body ${c.width} x ${c.depth} x ${c.height}`);
      if (!(Number.isFinite(price) && price > 0)) problems.push(`price ${price}`);
      if (build.name !== `In the style of ${rec.m}`) problems.push('name');
      if (build.inspiredBy?.id !== rec.i || build.inspiredBy.brand !== rec.b) problems.push('inspiredBy');
      if (build.base !== rec.s) problems.push('base');
      // the list shows the size the build really gets. A small drift is allowed, so a later tweak to a part's
      // footprint or to SIZE_LIMITS does not fail this test; run `node tools/library/convert.mjs` to refresh the list.
      if (Math.abs(c.width - rec.w) > 60 || Math.abs(c.depth - rec.dp) > 60) problems.push(`listed ${rec.w} x ${rec.dp}, built ${c.width} x ${c.depth}: run tools/library/convert.mjs`);
      if (Math.abs(build.modules.length - rec.p) > 2) problems.push(`listed ${rec.p} parts, built ${build.modules.length}`);
      if (problems.length) bad.push(`${rec.i}: ${problems.join('; ')}`);
    }
    expect(bad).toEqual([]);
  });

  it('is deterministic: the same build twice apart from ids', async () => {
    for (const id of ['pioneer-dj-ddj-flx10', records[40].i, records[200].i, records[368].i]) {
      const a = await buildFromLibrary(id);
      const b = await buildFromLibrary(id);
      expect(shape(a)).toEqual(shape(b));
      expect(a.id).not.toBe(b.id);
    }
    await expect(buildFromLibrary('no-such-model')).rejects.toThrow();
  });

  it('keeps deck and channel counts of the real unit', async () => {
    const flx = resolveBuild(await buildFromLibrary('pioneer-dj-ddj-flx10'));
    expect(flx.channels).toHaveLength(4);
    expect(flx.decks).toHaveLength(2);
    expect(flx.primitives.filter((p) => p.prim.kind === 'jog').every((p) => p.prim.kind === 'jog' && p.prim.diameter === 206)).toBe(true);
    expect(flx.build.name).toBe('In the style of DDJ-FLX10');
  });

  it('search: brand, model, kind of gear, every word must match, ranked', () => {
    const flx = searchLibrary(entries, 'ddj flx10');
    expect(flx[0].model).toBe('DDJ-FLX10');
    expect(searchLibrary(entries, 'DDJ-FLX10')[0].model).toBe('DDJ-FLX10');
    expect(searchLibrary(entries, 'flx10')[0].model).toBe('DDJ-FLX10');
    const rane = searchLibrary(entries, 'rane');
    expect(rane.length).toBeGreaterThan(3);
    expect(rane.every((e) => normalize(`${e.brand} ${e.model}`).includes('rane'))).toBe(true);
    const tts = searchLibrary(entries, 'turntable');
    expect(tts.length).toBeGreaterThanOrEqual(37);
    expect(tts.filter((e) => e.category === 'turntable').length).toBe(37);
    expect(searchLibrary(entries, 'rotary').length).toBeGreaterThan(0);
    const four = searchLibrary(entries, '4 channel mixer');
    expect(four.length).toBeGreaterThan(5);
    expect(four.every((e) => e.channels === 4)).toBe(true);
    // accents and case do not matter, newer first when nothing matches the model exactly
    expect(searchLibrary(entries, 'RANÉ').length).toBe(rane.length);
    const years = rane.map((e) => e.year ?? 0);
    expect(years.slice(0, 5)).toEqual([...years.slice(0, 5)].sort((a, b) => b - a));
    expect(searchLibrary(entries, 'zzzz nothing')).toEqual([]);
    // filters
    const mixers = searchLibrary(entries, '', { category: 'mixer' });
    expect(mixers).toHaveLength(91);
    const brand = searchLibrary(entries, '', { brand: rane[0].brand });
    expect(brand.length).toBeGreaterThan(0);
    expect(brand.every((e) => e.brand === rane[0].brand)).toBe(true);
    expect(searchLibrary(entries, '')).toHaveLength(369);
  });
});
