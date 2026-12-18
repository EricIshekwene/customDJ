/**
 * FIX16 (user test after round 14), the toast side.
 * R13-1: a saved build that needed a change on load says so once ("Opened your saved build. 1 engraving was on a part
 * that is gone ..."). P3: a real unit's body is fitted around first and grows only on the "Body grows N mm" tap.
 * P3: every edit that grows the body says so first, with the size and the price ("Body grew 56 mm wider · +$85 est.").
 */
import { afterAll, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { buildFromLibrary } from '../core/library';
import { getModuleDef } from '../core/registry';
import { useBuilder } from '../core/store';
import { addOnDecks } from './guide/actions';
import { duplicateWithToast, estimateMove, growOfferOf, plainName, savedBuildNote, showUndoToast, takeGrowOffer, useGrowOffer, useKeepable, watchGrowOffers, watchGrowth, watchSettle, withoutGrowth } from './Toast';
import { useUi } from './uiState';

const st = () => useBuilder.getState();
const tick = () => new Promise<void>((r) => setTimeout(r, 0));
const toast = (): string => useUi.getState().toast?.text ?? '';

beforeAll(() => { loadCatalog(); watchSettle(); watchGrowOffers(); watchGrowth(); });
beforeEach(() => { useUi.setState({ toast: null }); useKeepable.setState({ keep: null }); useGrowOffer.setState({ offer: null }); });
afterAll(() => { useUi.setState({ toast: null }); });

describe('FIX16 R13-1: the saved build says what it needed on load', () => {
  it('one line, engravings first, nothing when it opened as saved', () => {
    expect(savedBuildNote([])).toBe('');
    expect(savedBuildNote(['1 engraving was on a part that is gone and was moved to the top panel']))
      .toBe('Opened your saved build. 1 engraving was on a part that is gone and was moved to the top panel.');
    expect(savedBuildNote(['1 part position was rounded to half a millimetre', '1 engraving was on a part that is gone and was moved to the top panel']))
      .toBe('Opened your saved build. 1 engraving was on a part that is gone and was moved to the top panel (and 1 more change).');
  });
});

describe('FIX16 P3: a real unit grows only on the tap', () => {
  it('Rane Performer style: Loop controls after a part that fits are refused with "Body grows N mm", nothing moves; the tap grows it and says so first', async () => {
    const lib = await buildFromLibrary('rane-performer');
    st().startFrom(lib);
    st().setMode('simple');
    expect(st().addModule('mic', { deck: 1 })).toBeTruthy();
    const before = st().build;
    expect(before.chassis.width).toBe(lib.chassis.width);
    const id = st().addModule('loop', { deck: 1 });
    await tick();
    expect(id).toBeNull();
    expect(st().build).toBe(before);
    const offer = growOfferOf(st().lastLayout);
    expect(offer?.add?.type).toBe('loop');
    expect(offer?.label).toMatch(/^Body grows \d+ mm (wider|deeper)/);
    expect(offer?.price).toMatch(/^\+\$[\d,]+ est\.$/);
    expect(useGrowOffer.getState().offer?.toastId).toBe(useUi.getState().toast?.id);
    expect(toast()).toMatch(/No room for the loop controls inside this body/);
    takeGrowOffer(useGrowOffer.getState().offer!);
    await tick();
    const after = st().build;
    expect(after.chassis.width + after.chassis.depth).toBeGreaterThan(before.chassis.width + before.chassis.depth);
    expect(after.modules.length).toBe(before.modules.length + 1);
    expect(toast()).toMatch(/^Body grew \d+ mm (wider|deeper) · \+\$[\d,]+ est\. Added loop controls\.$/);
  });

  it('a free spot on a real unit still adds without asking', async () => {
    st().startFrom(await buildFromLibrary('rane-performer'));
    const w = st().build.chassis.width;
    expect(st().addModule('mic', { deck: 1 })).toBeTruthy();
    expect(st().build.chassis.width).toBe(w);
  });
});

describe('FIX16 P3: a body that grew is said first, with size and price', () => {
  it('starter controller + "Add an effects unit" (the guide tile): "Body grew 56 mm wider · +$N est. Added effects unit."', async () => {
    st().newBuild('controller');
    const before = st().build;
    expect(before.chassis.width).toBe(592);
    // what the guide's AddOffer tile does
    const n = addOnDecks('fx-unit', [undefined]);
    showUndoToast(`Added ${plainName(getModuleDef('fx-unit')!.name)}${estimateMove(before)}`);
    await tick();
    expect(n).toBe(1);
    expect(st().build.chassis.width).toBe(648);
    expect(toast()).toMatch(/^Body grew 56 mm wider · \+\$[\d,]+ est\. Added effects unit\.$/i);
  });

  it('a duplicate that grows the body says it first', async () => {
    st().newBuild('controller');
    const before = st().build;
    const jog = before.modules.find((m) => m.type === 'jog')!;
    const copy = duplicateWithToast(jog.id);
    await tick();
    expect(copy).toBeTruthy();
    if (st().build.chassis.width > before.chassis.width || st().build.chassis.depth > before.chassis.depth) {
      expect(toast()).toMatch(/^Body grew \d+ mm (wider|deeper)( and \d+ mm deeper)? · [+\u2212]\$[\d,]+ est\. Copied jog wheel/);
    }
  });

  it('an inspector edit or a guide choice that grows the body says it first', async () => {
    st().newBuild('controller');
    const before = st().build;
    const jog = before.modules.find((m) => m.type === 'jog')!;
    const size = getModuleDef('jog')!.params.find((p) => p.key === 'size' || p.key === 'diameter');
    expect(size).toBeTruthy();
    const biggest = size!.options ? size!.options[size!.options.length - 1].value : size!.max;
    st().setParamMakingRoom([jog.id], size!.key, biggest as never, false, { grow: true });
    showUndoToast(`Jog wheel set${estimateMove(before)}`);
    await tick();
    if (st().build.chassis.width > before.chassis.width || st().build.chassis.depth > before.chassis.depth) {
      expect(toast()).toMatch(/^Body grew \d+ mm (wider|deeper)( and \d+ mm deeper)? · [+\u2212]\$[\d,]+ est\. Jog wheel set\.$/);
    }
  });

  it('withoutGrowth takes out the growth clauses and estimate tails the old lines carried', () => {
    expect(withoutGrowth('Added effects unit · +$105 est. · body grew 124 mm wider, +$45 est.')).toBe('Added effects unit');
    expect(withoutGrowth('Copied jog wheel to deck 3, a new deck. Body grew 40 mm wider · +$80 est.')).toBe('Copied jog wheel to deck 3, a new deck');
    expect(withoutGrowth('Body grew 53 mm wider to fit')).toBe('');
    expect(withoutGrowth('Added effects unit · +$140 est.')).toBe('Added effects unit');
  });
});

describe('FIX16 P3: the back wall "Centre" says why it sits off centre', () => {
  it('starter controller, NOVA on the back wall at Centre: the spot gives way to the sockets and says "Moved left to clear the sockets"', async () => {
    const { surfaceInfo } = await import('../core/defaults');
    const { clearSpotOn } = await import('../core/spots');
    const { engravingFootprint } = await import('../core/store');
    const { keepOnSurface, spotWhy } = await import('./guide/Engraving');
    st().newBuild('controller');
    const b = st().build;
    const info = surfaceInfo(b, 'rear')!;
    const e = { id: 'n', text: 'NOVA', x: 0, y: 0, size: Math.min(10, info.h * 0.6), rot: 0, font: 'sans' as const, style: 'engraved' as const, color: '#fff', letterSpacing: 0.12 };
    const box = engravingFootprint(e);
    const asked = keepOnSurface(info, { ...e, x: info.w / 2, y: info.h / 2 });
    const got = clearSpotOn(b, 'rear', box.w, box.h, asked, { except: 'n' })!;
    expect(got).toBeTruthy();
    expect(Math.abs(got.x - asked.x)).toBeGreaterThan(2);
    expect(spotWhy(b, 'rear', asked, got, box, 'n')).toBe(`Moved ${got.x < asked.x ? 'left' : 'right'} to clear the sockets`);
    // a spot that is where its name says says nothing
    expect(spotWhy(b, 'rear', asked, asked, box, 'n')).toBe('');
  });
});
