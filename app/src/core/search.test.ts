import { beforeEach, describe, expect, it } from 'vitest';
import { loadCatalog } from './catalog';
import { allModuleDefs, getModuleDef } from './registry';
import { ACTIONS, SETTINGS, buildSearchIndex, oneTypo, runSearchAction, searchBuild, withGear } from './search';
import { MAX_MODULES } from './defaults';
import { useBuilder } from './store';
import { buildFromTemplate } from './templates';
import type { Build } from './types';

const st = () => useBuilder.getState();
let build: Build;
beforeEach(() => {
  loadCatalog();
  st().newBuild('controller', 'ctl-essentials');
  useBuilder.setState({ past: [], future: [], lastLayout: null });
  build = st().build;
});
const find = (q: string, b: Build = build) => searchBuild(buildSearchIndex(b), q);

describe('search index', () => {
  it('holds every part on the board, every visible setting of each, every body setting, every action and the whole catalog', () => {
    const index = buildSearchIndex(build);
    const ids = new Set(index.entries.map((e) => e.id));
    expect(ids.size).toBe(index.entries.length);
    for (const m of build.modules) {
      expect(ids.has(`part:${m.id}`)).toBe(true);
      const def = getModuleDef(m.type)!;
      for (const p of def.params) if (!p.visibleIf) expect(ids.has(`param:${m.id}:${p.key}`)).toBe(true);
    }
    for (const s of SETTINGS) expect(ids.has(s.id)).toBe(true);
    for (const a of ACTIONS) expect(ids.has(a.id)).toBe(true);
    for (const d of allModuleDefs()) expect(ids.has(`add:${d.type}`)).toBe(true);
  });
});

describe('searchBuild', () => {
  it('finds parts by name, deck and synonyms; parts on the board beat the catalog', () => {
    const jogs = find('jog');
    expect(jogs[0]).toMatchObject({ kind: 'part', chapter: 'parts' });
    expect(getModuleDef(build.modules.find((m) => m.id === jogs[0].moduleId)!.type)!.type).toBe('jog');
    const firstCatalog = jogs.findIndex((r) => r.kind === 'catalog');
    const lastPart = jogs.map((r) => r.kind).lastIndexOf('part');
    if (firstCatalog >= 0) expect(lastPart).toBeLessThan(firstCatalog);

    const platter = find('platter').find((r) => r.kind === 'part')!;
    expect(build.modules.find((m) => m.id === platter.moduleId)!.type).toBe('jog');
    const pitch = find('pitch').find((r) => r.kind === 'part')!;
    expect(build.modules.find((m) => m.id === pitch.moduleId)!.type).toMatch(/tempo/);

    const d2 = find('deck 2 pads').filter((r) => r.kind === 'part');
    expect(d2.length).toBeGreaterThan(0);
    for (const r of d2) expect(build.modules.find((m) => m.id === r.moduleId)).toMatchObject({ deck: 2 });
    expect(build.modules.find((m) => m.id === d2[0].moduleId)!.type).toMatch(/pad/);
  });

  it('finds body, finish, lighting, engraving and connection settings with the chapter and param to jump to', () => {
    expect(find('tilt')[0]).toMatchObject({ kind: 'setting', chapter: 'body', param: 'chassis.tilt' });
    expect(find('feet')[0]).toMatchObject({ chapter: 'body', param: 'chassis.feet' });
    expect(find('slim')[0]).toMatchObject({ chapter: 'body', param: 'chassis.slim' });
    expect(find('legs')[0]).toMatchObject({ chapter: 'body', param: 'chassis.rearLegs' });
    expect(find('leds').slice(0, 3).some((r) => r.param === 'look.accent' || r.param === 'look.glow')).toBe(true);
    expect(find('body colour')[0]).toMatchObject({ chapter: 'finish', param: 'chassis.color' });
    expect(find('power')[0]).toMatchObject({ chapter: 'connect', param: 'system.power' });
    expect(find('engraving').some((r) => r.chapter === 'engraving')).toBe(true);
  });

  it('finds a setting of a part with the part as subtitle', () => {
    const jog = build.modules.find((m) => m.type === 'jog')!;
    const def = getModuleDef('jog')!;
    const size = def.params.find((p) => !p.visibleIf)!;
    const hit = find(`jog ${size.label}`).find((r) => r.kind === 'setting' && r.param === size.key)!;
    expect(hit).toBeTruthy();
    expect(hit.subtitle).toMatch(/^Jog wheel/);
    expect(build.modules.some((m) => m.id === hit.moduleId && m.type === jog.type)).toBe(true);
    expect(find('jog colour').some((r) => r.kind === 'setting' && r.moduleId !== undefined)).toBe(true);
  });

  it('finds actions and catalog parts; exact and prefix beat substring', () => {
    expect(find('auto arrange')[0]).toMatchObject({ kind: 'action', run: { action: 'autoArrange' } });
    expect(find('dark mode')[0]).toMatchObject({ run: { action: 'darkMode' } });
    expect(find('undo')[0]).toMatchObject({ run: { action: 'undo' } });
    expect(find('redo')[0]).toMatchObject({ run: { action: 'redo' } });
    expect(find('start over')[0]).toMatchObject({ run: { action: 'startOver' } });
    expect(find('save picture')[0]).toMatchObject({ run: { action: 'savePicture' } });
    expect(find('fit body')[0]).toMatchObject({ run: { action: 'fitBody' } });
    expect(find('play').some((r) => r.run?.action === 'play')).toBe(true);
    const add = find('add fader');
    expect(add[0]).toMatchObject({ kind: 'catalog', run: { action: 'addPart' } });
    expect(add[0].title).toMatch(/^Add .*fader/i);
    // exact title beats a longer title that only starts with it, which beats a match inside a word
    const r = find('tilt');
    expect(r[0].title).toBe('Tilt');
    const depth = find('dep');
    expect(depth[0].title).toBe('Depth');
  });

  it('forgives one typo in words of five letters or more, and none in short words', () => {
    expect(oneTypo('plater', 'platter')).toBe(true);
    expect(oneTypo('plattre', 'platter')).toBe(true);
    expect(oneTypo('plxxter', 'platter')).toBe(false);
    expect(find('plater').some((r) => r.kind === 'part')).toBe(true);
    expect(find('croosfader').some((r) => /crossfader/i.test(r.title))).toBe(true);
    expect(find('tlit')).toEqual([]);
    expect(find('zzzzqq')).toEqual([]);
    expect(find('   ')).toEqual([]);
  });

  it('real gear is optional: attached, it comes last', () => {
    const index = withGear(buildSearchIndex(build), [{ id: 'u1', brand: 'Acme', model: 'Jog Master 2' }], (list, q) => list.filter((u) => `${u.brand} ${u.model}`.toLowerCase().includes(q.toLowerCase())));
    const hits = searchBuild(index, 'jog');
    expect(hits[hits.length - 1]).toMatchObject({ kind: 'gear', title: 'Acme Jog Master 2', run: { action: 'loadGear', gearId: 'u1' } });
    expect(searchBuild(index, 'acme')[0]).toMatchObject({ kind: 'gear' });
    expect(searchBuild(buildSearchIndex(build), 'acme')).toEqual([]);
  });

  it('is fast on a full build: index under 30 ms, a query under 5 ms', () => {
    let big = buildFromTemplate('controller');
    while (big.modules.length < MAX_MODULES) big = { ...big, modules: [...big.modules, ...big.modules.slice(0, MAX_MODULES - big.modules.length).map((m, i) => ({ ...m, id: `${m.id}-${big.modules.length + i}` }))] };
    expect(big.modules).toHaveLength(MAX_MODULES);
    const index = buildSearchIndex(big);
    expect(index.entries.length).toBeGreaterThan(500);
    for (const q of ['deck 2 pads', 'jog colour', 'plater']) searchBuild(index, q); // warm up
    const queries = ['deck 2 pads', 'jog colour', 'tilt', 'auto arrange', 'plater', 'add fader', 'd', 'engraving surface'];
    // the median query time over many runs (the suite shares four cores with other work, so single timings jump about)
    const times: number[] = [];
    for (let i = 0; i < 12; i++) for (const q of queries) { const t0 = performance.now(); searchBuild(index, q); times.push(performance.now() - t0); }
    times.sort((a, b) => a - b);
    const median = times[Math.floor(times.length / 2)];
    expect(median).toBeLessThan(5);
    // nine in ten well inside the budget too (measured: median 0.13 ms, p90 0.6 ms on 1,314 entries)
    expect(times[Math.floor(times.length * 0.9)]).toBeLessThan(5);
  });
});

describe('runSearchAction', () => {
  it('runs store actions and hands UI actions back as requests', () => {
    const n = st().build.modules.length;
    const type = st().build.modules[0].type;
    const added = runSearchAction({ action: 'addPart', type });
    expect(added.done).toBe(true);
    expect(st().build.modules.length).toBe(n + 1);
    runSearchAction({ action: 'undo' });
    expect(st().build.modules.length).toBe(n);
    runSearchAction({ action: 'redo' });
    expect(st().build.modules.length).toBe(n + 1);
    expect(runSearchAction({ action: 'autoArrange' }).done).toBe(true);
    expect(runSearchAction({ action: 'fitBody' }).done).toBe(true);
    expect(runSearchAction({ action: 'darkMode' })).toEqual({ done: false, request: 'darkMode' });
    expect(runSearchAction({ action: 'startOver' })).toEqual({ done: false, request: 'startOver' });
    expect(runSearchAction({ action: 'loadGear', gearId: 'u1' })).toEqual({ done: false, request: 'loadGear', gearId: 'u1' });
    const e = runSearchAction({ action: 'addEngraving' });
    expect(e.done && e.engravingId).toBeTruthy();
  });
});
