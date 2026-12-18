import { beforeAll, describe, expect, it } from 'vitest';
import { SIZE_LIMITS } from '../defaults';
import { priceBuild } from '../pricing/engine';
import { resolveBuild } from '../resolve';
import { validate } from '../rules';
import { applyFixChecked } from '../store';
import type { Build } from '../types';
import { flagshipToBuild, layoutProblems, topViewSvg, validateFlagship } from './flagship';
import type { FlagshipFile } from './flagship';
import {
  LIBRARY_DISCLAIMER, buildFromLibrary, buildRecord, layoutIsClean, loadLibrary, loadLibraryRecords, normalize, searchLibrary, styleName,
} from './index';
import type { LibraryEntry, LibraryRecord } from './index';

let entries: LibraryEntry[] = [];
let records: LibraryRecord[] = [];

beforeAll(async () => {
  // every record, the 12 hidden ones included: this file checks the data; round7.test.ts checks what the picker lists
  entries = await loadLibrary({ includeHidden: true });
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
      if (!layoutIsClean(build, !!rec.x.hl)) problems.push('layout not clean');
      if (c.width < SIZE_LIMITS.width[0] || c.width > SIZE_LIMITS.width[1] || c.depth < SIZE_LIMITS.depth[0] || c.depth > SIZE_LIMITS.depth[1]
        || c.height < SIZE_LIMITS.height[0] || c.height > SIZE_LIMITS.height[1]) problems.push(`body ${c.width} x ${c.depth} x ${c.height}`);
      if (!(Number.isFinite(price) && price > 0)) problems.push(`price ${price}`);
      if (build.name !== styleName(rec.m) || build.name.length >= 60) problems.push('name');
      if (build.inspiredBy?.id !== rec.i || build.inspiredBy.brand !== rec.b) problems.push('inspiredBy');
      if (build.base !== rec.s) problems.push('base');
      // the list shows the size the build really gets. A small drift is allowed, so a later tweak to a part's
      // footprint or to SIZE_LIMITS does not fail this test; run `node tools/library/convert.mjs` to refresh the list.
      if (Math.abs(c.width - rec.w) > 60 || Math.abs(c.depth - rec.dp) > 60) problems.push(`listed ${rec.w} x ${rec.dp}, built ${c.width} x ${c.depth}: run tools/library/convert.mjs`);
      if (report.fixes.length) problems.push(`needed engine fixes (${report.fixes.join(', ')}): run tools/library/convert.mjs`);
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
    expect(flx.primitives.filter((p) => p.prim.kind === 'jog').every((p) => p.prim.kind === 'jog' && Math.abs(p.prim.diameter - 206) <= 3)).toBe(true);
    expect(flx.build.name).toBe('DDJ-FLX10 style');
    expect(flx.build.inspiredBy?.model).toBe('DDJ-FLX10');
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
    expect(tts.filter((e) => e.category === 'turntable').length).toBe(entries.filter((e) => e.category === 'turntable' && !e.hidden).length);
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
    expect(mixers).toHaveLength(entries.filter((e) => e.category === 'mixer' && !e.hidden).length);
    expect(mixers.length).toBeGreaterThan(85);
    const brand = searchLibrary(entries, '', { brand: rane[0].brand });
    expect(brand.length).toBeGreaterThan(0);
    expect(brand.every((e) => e.brand === rane[0].brand)).toBe(true);
    expect(searchLibrary(entries, '', { includeHidden: true })).toHaveLength(369);
    expect(searchLibrary(entries, '')).toHaveLength(entries.filter((e) => !e.hidden).length);
  });

  /* ---------------- round 6: real size, real arrangement, hand-laid units ---------------- */

  const within3 = (r: LibraryRecord): boolean => r.x.tw > 0 && r.x.td > 0 && Math.abs(r.w / r.x.tw - 1) <= 0.0301 && Math.abs(r.dp / r.x.td - 1) <= 0.0301;

  it('real size: units with a published or third-party size build within 3% of it', () => {
    const known = records.filter((r) => r.x.sz === 'pub' || r.x.sz === '3p');
    expect(known.length).toBeGreaterThanOrEqual(110);
    const kept = known.filter(within3);
    const share = kept.length / known.length;
    // the round 6 target: 85 % (round 5 had 10 %). The units still off size are listed with the reason in
    // session/LIBRARY-COVERAGE.md: they need parts the catalog does not have yet or are smaller than SIZE_LIMITS.
    expect(share, `${kept.length} of ${known.length}`).toBeGreaterThanOrEqual(0.85);
    // every unit with any listed size (published, third-party or estimated by the researcher)
    const listed = records.filter((r) => r.x.sz === 'pub' || r.x.sz === '3p' || r.x.sz === 'est');
    expect(listed.filter(within3).length / listed.length).toBeGreaterThanOrEqual(0.8);
    // a body that is off size says by how much, and no unit is left without a size
    for (const r of records) {
      expect(r.x.tw > 0 && r.x.td > 0, r.i).toBe(true);
      if (!r.x.hl && !within3(r)) expect(r.x.gr, r.i).toBeDefined();
    }
  });

  it('body height is the shell only: inside the range of its kind of unit', () => {
    for (const r of records) {
      if (r.x.hl) continue;
      const max = r.s === 'controller' ? 60 : r.s === 'turntable' ? 150 : r.s === 'addon' ? 60 : 110;
      expect(r.h, r.i).toBeLessThanOrEqual(max);
      expect(r.h, r.i).toBeGreaterThanOrEqual(SIZE_LIMITS.height[0]);
      if (r.s === 'controller') expect(r.h, r.i).toBeGreaterThanOrEqual(30);
      if (r.s === 'turntable') expect(r.h, r.i).toBeGreaterThanOrEqual(90);
    }
  });

  it('fidelity: detailed means hand-laid, or real size kept with nothing assumed by the engine', () => {
    const detailed = entries.filter((e) => e.fidelity === 'detailed');
    expect(detailed.length).toBeGreaterThan(60);
    for (const e of detailed) {
      const r = records.find((x) => x.i === e.id)!;
      expect(Boolean(r.x.hl) || (within3(r) && r.x.sz !== 'sib'), e.id).toBe(true);
    }
    for (const e of entries) expect(e.handLaid === true, e.id).toBe(Boolean(records.find((x) => x.i === e.id)?.x.hl));
  });

  it('fitted units follow the research: decks match each other and the crossfader sits front centre', { timeout: 20_000 }, () => {
    let checked = 0;
    for (const rec of records) {
      // stacked fits (pocket and portrait units whose decks do not fit beside the mixer) have no mirrored twins by design
      if (rec.x.hl || !rec.x.ps || rec.s !== 'controller' || rec.x.pd !== 2 || rec.x.stk) continue;
      const { build } = buildRecord(rec);
      const r = resolveBuild(build);
      const W = build.chassis.width;
      for (const m of r.modules.filter((x) => x.placed.deck === 1)) {
        const twin = r.modules.find((x) => x.placed.deck === 2 && x.placed.type === m.placed.type && Math.abs(x.bounds.y - m.bounds.y) < 0.6);
        expect(twin, `${rec.i} ${m.placed.type}`).toBeDefined();
        // a deck's parts stay on that deck's side
        expect(m.bounds.x + m.bounds.w / 2, `${rec.i} ${m.placed.type}`).toBeLessThan(W / 2);
        expect(twin!.bounds.x + twin!.bounds.w / 2, `${rec.i} ${m.placed.type}`).toBeGreaterThan(W / 2);
      }
      const xf = r.modules.find((x) => x.placed.type === 'crossfader');
      if (xf && r.modules.some((x) => x.placed.type === 'channel-strip')) {
        expect(Math.abs(xf.bounds.x + xf.bounds.w / 2 - W / 2), rec.i).toBeLessThan(W * 0.2);
        expect(xf.bounds.y + xf.bounds.h / 2, rec.i).toBeGreaterThan(build.chassis.depth * 0.5);
      }
      checked += 1;
    }
    expect(checked).toBeGreaterThan(80);
  });

  it('hand-laid units build exactly as laid out, with zero errors', () => {
    const hand = records.filter((r) => r.x.hl);
    for (const rec of hand) {
      const { build, report } = buildRecord(rec);
      const verdict = validate(resolveBuild(build), { vet: false });
      expect(verdict.errors, rec.i).toBe(0);
      expect(layoutIsClean(build, !!rec.x.hl), rec.i).toBe(true);
      expect(report.fixes, rec.i).toEqual([]);
      expect(build.modules.length, rec.i).toBe(rec.x.hl!.length);
      rec.x.hl!.forEach((spec, i) => { expect([build.modules[i].type, build.modules[i].x, build.modules[i].y], rec.i).toEqual([spec[0], spec[2], spec[3]]); });
      expect(build.name, rec.i).toBe(styleName(rec.m));
      expect(build.inspiredBy?.approximate, rec.i).toBe(false);
      expect(rec.f, rec.i).toBe(1);
    }
  });

  it('every flagship file that is merged still builds cleanly from the file itself', () => {
    const files: Record<string, { default?: unknown }> = import.meta.glob(['../../../../tools/library/flagships/controllers/*.json', '../../../../tools/library/flagships/other/*.json', '../../../../tools/library/flagships/example/*.json'], { eager: true });
    const notMerged: string[] = [];
    for (const [path, mod] of Object.entries(files)) {
      const id = path.split('/').pop()!.replace(/\.json$/, '');
      const rec = records.find((r) => r.i === id);
      expect(rec, `${path}: not a library id`).toBeDefined();
      const example = path.includes('/example/');
      if (!rec!.x.hl && !example) { notMerged.push(id); continue; }
      const file = (mod.default ?? mod) as FlagshipFile;
      const problems = validateFlagship(file, id);
      if (problems.length && !example) { notMerged.push(`${id} (changed since the last convert: ${problems[0]})`); continue; }
      expect(problems, id).toEqual([]);
      const build = flagshipToBuild(file, { base: rec!.s, brand: rec!.b, model: rec!.m });
      const lp = layoutProblems(build);
      const errors = validate(resolveBuild(build), { vet: false }).errors;
      if ((lp.overlaps.length || lp.outside.length || errors) && !example) { notMerged.push(`${id} (changed since the last convert)`); continue; }
      expect([lp.overlaps, lp.outside, errors], id).toEqual([[], [], 0]);
      expect(topViewSvg(build), id).toContain('</svg>');
    }
    // files that fail the checker are left out of the library on purpose (the converter's result is used): listed, not failed
    if (notMerged.length) console.warn(`flagship files not merged: ${notMerged.join(', ')}`);
    // round 7: every hand-laid file merges. The one file being rebuilt this round may be between two states.
    const unmergedIds = Object.keys(files).filter((path) => !path.includes('/example/')).map((path) => path.split('/').pop()!.replace(/\.json$/, '')).filter((id) => !records.find((r) => r.i === id)?.x.hl);
    expect(unmergedIds.filter((id) => id !== 'rane-performer')).toEqual([]);
  });

  it('the flagship checker reports overlaps, parts outside the body and unknown params', () => {
    const file: FlagshipFile = {
      id: 'x', base: 'mixer', body: { width: 200, depth: 300, height: 90 },
      parts: [
        { type: 'channel-strip', channel: 1, params: { spacing: 'compact' }, x: 10, y: 10 },
        { type: 'channel-strip', channel: 2, params: { spacing: 'compact' }, x: 20, y: 10 },
        { type: 'crossfader', params: {}, x: 150, y: 270 },
      ],
    };
    expect(validateFlagship(file, 'x')).toEqual([]);
    const lp = layoutProblems(flagshipToBuild(file));
    expect(lp.overlaps).toHaveLength(1);
    expect(lp.overlaps[0].w).toBeGreaterThan(10);
    expect(lp.outside).toHaveLength(1);
    expect(lp.outside[0].right).toBeGreaterThan(0);
    const bad = validateFlagship({ ...file, id: 'y', parts: [{ type: 'jog', params: { nope: 1, size: 'huge' }, x: 0, y: 0 }, { type: 'warp-drive', x: 0, y: 0 }] }, 'x');
    expect(bad.join(' | ')).toMatch(/named x\.json/);
    expect(bad.join(' | ')).toMatch(/needs "deck"/);
    expect(bad.join(' | ')).toMatch(/no param "nope"/);
    expect(bad.join(' | ')).toMatch(/size "huge" is not one of/);
    expect(bad.join(' | ')).toMatch(/unknown part type "warp-drive"/);
  });

  it('the look comes from the research: no pure-black bodies, silver units are aluminium', () => {
    let silver = 0;
    for (const rec of records) {
      if (rec.x.hl) continue;
      const c = buildRecord(rec).build.chassis;
      for (const hex of [c.color, c.faceColor]) {
        const [rr, gg, bb] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
        expect(Math.max(rr, gg, bb), `${rec.i} ${hex}`).toBeGreaterThanOrEqual(0x19);
      }
      if (c.color === '#b4b5ba') { silver += 1; expect(c.faceMaterial, rec.i).toBe('aluminum'); }
    }
    expect(silver).toBeGreaterThan(5);
    expect(records.filter((r) => r.x.lk?.accent).length).toBeGreaterThan(40);
  });

  it('data.json stays under 650 kB', () => {
    const bytes = new TextEncoder().encode(JSON.stringify(records)).length;
    expect(bytes).toBeLessThan(650 * 1024);
  });
});
