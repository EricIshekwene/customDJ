/**
 * PARTS16 (owner's north star): "Use a part from another unit". Tested by behaviour: the real library, the store
 * driven as the picker drives it, the menus as `itemsFor` lists them.
 */
import { beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { buildFromLibrary, loadLibraryRecords } from '../core/library';
import type { LibraryRecord } from '../core/library';
import { FROM_UNIT, FROM_UNIT_NAME, fromUnitOf, groupByUnit, isSameAs, planSwap, searchTemplates, templateTitle, templatesFor } from '../core/library/parts';
import { useBuilder } from '../core/store';
import { buildFromTemplate } from '../core/templates';
import type { Build } from '../core/types';
import { previewSwap, swapIds, swapPart } from './PartPicker';
import { itemsFor } from './menu/items';

const st = () => useBuilder.getState();
let records: LibraryRecord[] = [];
const size = (b: Build) => [Math.round(b.chassis.width), Math.round(b.chassis.depth)];
const jogOf = (b: Build, deck = 1) => b.modules.find((m) => m.type === 'jog' && (m.deck ?? 1) === deck)!;

beforeAll(async () => { loadCatalog(); records = await loadLibraryRecords(); }, 60_000);
beforeEach(() => { st().startFrom(buildFromTemplate('controller')); });

describe('templates of one kind of part from the real units', () => {
  it('lists the jogs of the library, one per unit and settings, hand-laid units first, grouped and searchable', () => {
    const b = st().build;
    const list = templatesFor(records, jogOf(b), b);
    expect(list.length).toBeGreaterThan(50);
    expect(list.every((t) => t.type === 'jog')).toBe(true);
    expect(list[0].handLaid).toBe(true);
    const perf = searchTemplates(list, 'performer');
    expect(perf.length).toBeGreaterThan(0);
    expect(perf[0].unitName).toBe('PERFORMER style');
    expect(perf[0].count).toBe(2);
    expect(perf[0].w).toBeGreaterThan(200);
    expect(templateTitle('Jog wheel', perf[0])).toBe('Jog wheel in the style of the PERFORMER');
    // the unit's packing is not part of the part
    expect(perf[0].params.spacing).toBeUndefined();
    const groups = groupByUnit(list);
    expect(new Set(groups.map((g) => g.unitId)).size).toBe(groups.length);
    expect(searchTemplates(list, 'flx4').some((t) => /FLX4/.test(t.unitName))).toBe(true);
  });

  it('matches a generic single control by its job (a SYNC key lists SYNC keys, never SHIFT)', () => {
    const b = st().build;
    const sync = { id: 'x', type: 'single-button', x: 0, y: 0, rot: 0 as const, params: { function: 'sync' } };
    const list = templatesFor(records, sync, b);
    expect(list.length).toBeGreaterThan(0);
    expect(list.every((t) => t.params.function === 'sync')).toBe(true);
  });
});

describe('the swap', () => {
  it('a tempo fader from the DDJ-FLX4 style: the part takes its settings, remembers where it came from, one Undo', () => {
    const b0 = st().build;
    const tempo = b0.modules.find((m) => m.type === 'tempo')!;
    expect(tempo).toBeTruthy();
    const list = templatesFor(records, tempo, b0);
    const flx4 = searchTemplates(list, 'flx4').find((t) => t.unitName === 'DDJ-FLX4 style')!;
    expect(flx4).toBeTruthy();
    const ids = swapIds(b0, tempo.id);
    const plan = previewSwap(tempo.id, flx4, ids);
    expect(plan.same).toBe(false);
    const out = swapPart(tempo.id, flx4, { quiet: true, grow: !plan.fits });
    expect(out.done).toBe(true);
    const after = st().build.modules.find((m) => m.id === tempo.id)!;
    expect(isSameAs(after, flx4)).toBe(true);
    expect(fromUnitOf(after)).toEqual({ id: flx4.unitId, name: 'DDJ-FLX4 style' });
    expect(out.message).toMatch(/in the style of the DDJ-FLX4/);
    st().undo();
    expect(st().build).toBe(b0);
  });

  it('on a real unit (PERFORMER) the body never grows without the yes: no grow keeps it, "its look, your size" keeps it, the grow button grows it', async () => {
    st().startFrom(await buildFromLibrary('rane-performer'));
    const b0 = st().build;
    const jog = jogOf(b0);
    const list = templatesFor(records, jog, b0);
    const ids = swapIds(b0, jog.id);
    expect(ids.length).toBe(2);
    for (const t of [[...list].sort((a, b) => b.w * b.d - a.w * a.d)[0], [...list].filter((x) => x.w > 0).sort((a, b) => a.w * a.d - b.w * b.d)[0]]) {
      st().startFrom(b0);
      const plan = previewSwap(jog.id, t, ids);
      expect(plan.pinned).toBe(true);
      // without the yes the body keeps its size, whatever the store does
      swapPart(jog.id, t, { quiet: true });
      expect(size(st().build)).toEqual(size(b0));
      st().startFrom(b0);
      if (plan.fits) continue;
      if (plan.lookOnly) {
        const look = swapPart(jog.id, t, { quiet: true, lookOnly: true });
        expect(look.done).toBe(true);
        expect(size(st().build)).toEqual(size(b0));
        // both decks' jogs swap together and both remember the unit
        expect(jogOf(st().build, 1).params[FROM_UNIT]).toBe(t.unitId);
        expect(jogOf(st().build, 2).params[FROM_UNIT_NAME]).toBe(t.unitName);
        st().startFrom(b0);
      }
      if (!plan.refused && plan.grows) {
        const grown = swapPart(jog.id, t, { quiet: true, grow: true });
        expect(grown.done).toBe(true);
        expect(isSameAs(jogOf(st().build), t)).toBe(true);
        const s1 = size(st().build);
        expect(s1[0] >= size(b0)[0] && s1[1] >= size(b0)[1] && s1.join() !== size(b0).join()).toBe(true);
      }
    }
  }, 60_000);
});

describe('right-click menus fit the thing clicked (UC9)', () => {
  it('a jog: size, ring, centre display, one from another unit; no quarter turn', () => {
    const b = st().build;
    const labels = itemsFor(b, { kind: 'part', id: jogOf(b).id }).map((i) => i.label);
    expect(labels).toContain('Use a jog wheel from another unit…');
    expect(labels).toContain('Wheel size');
    expect(labels.some((l) => /ring/i.test(l))).toBe(true);
    expect(labels.some((l) => /centre/i.test(l))).toBe(true);
    expect(labels.some((l) => /quarter turn/i.test(l))).toBe(false);
  });
  it('a channel strip: match all strips; a fader: its length; the body: tilt, feet, fit body', () => {
    const b = st().build;
    const strip = b.modules.find((m) => m.type === 'channel-strip');
    if (strip) {
      const labels = itemsFor(b, { kind: 'part', id: strip.id }).map((i) => i.label);
      expect(labels.some((l) => /match all strips/i.test(l))).toBe(true);
      expect(labels.some((l) => /eq/i.test(l))).toBe(true);
    }
    const tempo = b.modules.find((m) => m.type === 'tempo')!;
    expect(itemsFor(b, { kind: 'part', id: tempo.id }).map((i) => i.label).some((l) => /fader length/i.test(l))).toBe(true);
    const body = itemsFor(b, { kind: 'body', surface: 'top' }).map((i) => i.label);
    expect(body.some((l) => /tilt/i.test(l))).toBe(true);
    expect(body.some((l) => /feet/i.test(l))).toBe(true);
    expect(body.some((l) => /fit body/i.test(l))).toBe(true);
  });
});
