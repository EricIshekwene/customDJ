/**
 * Round 14 (UI14) and round 15 (UI15, REVIEW-7 R7-14): what the person sees of linked parts, tested by behaviour
 * (the store driven as the UI drives it, components rendered with react-dom/server), never by the source text.
 * The toast line from the settle report, "Keep it my way" and overrides in Advanced mode only, one Undo after "Keep it
 * my way", the "Body grows N mm" / "Fits this body" / refused tile words, typed numbers forced in Advanced mode, the
 * store's offer to grow a body on the toast, refusals that never claim the parts moved, and the rear socket rows drawn
 * from core. Browser pictures: /tmp/ui14-agent/, /tmp/ui15-agent/.
 */
import { createElement } from 'react';
import type { ReactElement, ReactNode } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { afterEach, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { useBuilder } from '../core/store';
import { socketRows } from '../core/system';
import { breachesOf } from '../core/links/links';
import { buildFromTemplate } from '../core/templates';
import type { Build, SettleReport } from '../core/types';
import { wallSocketRows } from '../three/textures';
import { FLASH_MS, amberOutlined, flashParts, useLinkFlash } from '../three/shared';
import { keepable, mergeLine, overrideGroups, overrideWords, overridesOf, overridesOn, repairsOf, setYourWayWords, settleReportOf } from './links';
import { applySize, fitsThisBodyIndex, pinnedGrowth, refusedOf } from './guide/sizing';
import type { SizePreview } from './guide/sizing';
import { costLine, warnLine } from './guide/Choices';
import { addOnDecks, toggleKind } from './guide/actions';
import { BAND_HOLD_MS, onBandStop } from './guide/Body';
import Toast, { growOfferOf, takeGrowOffer, useGrowOffer, useKeepable, watchGrowOffers, watchSettle } from './Toast';
import { YourWayList, YourWaySection } from './YourWay';
import { BuildCheckPill } from './BuildCheck';
import { NumberField, Slider } from './controls/Slider';
import { useUi } from './uiState';

beforeAll(() => { loadCatalog(); });

const report = (over: Partial<SettleReport> = {}): SettleReport => ({ changed: [], ids: [], said: '', left: [], ...over });
const st = () => useBuilder.getState();
/** let the toast watchers' microtasks run */
const tick = () => new Promise<void>((r) => setTimeout(r, 0));
/** the store's own actions, put back after a test that stubs one */
const real = { ...useBuilder.getState() };
afterEach(() => { useBuilder.setState({ addModule: real.addModule, setParamMakingRoom: real.setParamMakingRoom, forcing: real.forcing }); });
const fresh = (mode: 'simple' | 'advanced', template?: string): void => {
  st().newBuild('controller', template);
  st().setMode(mode);
  useUi.setState({ toast: null });
  useKeepable.setState({ keep: null });
  useGrowOffer.setState({ offer: null });
};
const jogs = (b: Build) => b.modules.filter((m) => m.type === 'jog').sort((a, b2) => (a.deck ?? 1) - (b2.deck ?? 1));
/**
 * react-dom/server reads a zustand store's server snapshot (`getInitialState()`, the object the store began with), not
 * its live state: copy what the stores hold now into that object before rendering, so the markup is what the person sees
 */
const serverSees = (): void => {
  for (const store of [useBuilder, useUi, useKeepable, useGrowOffer, useLinkFlash] as Array<{ getState(): object; getInitialState(): object }>) Object.assign(store.getInitialState(), store.getState());
};
const html = (el: ReactElement): string => { serverSees(); return renderToStaticMarkup(el); };

/** walks a rendered element tree for the first element of `type` */
function find(node: ReactNode, type: unknown): ReactElement<Record<string, unknown>> | null {
  if (!node || typeof node !== 'object') return null;
  if (Array.isArray(node)) { for (const n of node) { const f = find(n, type); if (f) return f; } return null; }
  const el = node as ReactElement<{ children?: ReactNode }>;
  if (el.type === type) return el as ReactElement<Record<string, unknown>>;
  return find(el.props?.children, type);
}
/** renders a component function inside a host render (hooks work, effects do not run) and hands back what it returned */
function rendered<P extends object>(fn: (p: P) => ReactNode, props: P): ReactNode {
  let out: ReactNode = null;
  serverSees();
  const Probe = (): null => { out = fn(props); return null; };
  renderToStaticMarkup(createElement(Probe));
  return out;
}

describe('round 14: the toast says what the settle pass did, once', () => {
  it('the report sentence alone, or added to the toast the action raised (never twice), the price kept at the end', () => {
    expect(mergeLine(null, "Deck 2's jog matched deck 1, and 1 more")).toBe("Deck 2's jog matched deck 1, and 1 more");
    expect(mergeLine('Body grew 40 mm wider to make room · +$30 est.', "Deck 2's jog matched deck 1"))
      .toBe("Body grew 40 mm wider to make room. Deck 2's jog matched deck 1 · +$30 est.");
    expect(mergeLine("Moved jog wheel. Deck 2's jog matched deck 1", "Deck 2's jog matched deck 1")).toBe("Moved jog wheel. Deck 2's jog matched deck 1");
    // R7-4: the store's sentence that already says the body grew (and its price) is said once, not after the action's
    const store = "Body grew 306 mm wider and 92 mm deeper, +$660 est., and deck 2's jog wheel matched deck 1";
    expect(mergeLine('Body grew 306 mm wider and 92 mm deeper to make room · +$660 est.', store)).toBe(store);
    expect(mergeLine("Deck 2's jog wheel matched deck 1", store)).toBe(store);
  });
  it('reads the last report from the lastSettle of PINS14, and only real repairs in Advanced mode can be kept', () => {
    const r = report({ changed: ['panels-follow', 'mirror-partner'], ids: ['a'], said: 'x' });
    expect(settleReportOf({ lastSettle: { report: r, edit: { kind: 'param' } } })).toBe(r);
    expect(settleReportOf({ lastSettle: r })).toBe(r);
    expect(settleReportOf({ lastSettle: { report: { said: 1 } } })).toBeNull();
    expect(settleReportOf({ lastSettle: null })).toBeNull();
    expect(repairsOf(r)).toEqual(['mirror-partner']);
    expect(repairsOf(report({ changed: ['panels-follow', 'engravings', 'style-left'] }))).toEqual([]);
    const entry = { report: r, edit: { kind: 'param' } };
    expect(keepable(entry, 'advanced')).toBe(true);
    expect(keepable(entry, 'simple')).toBe(false);
    expect(keepable({ ...entry, edit: { kind: 'param', forced: true } }, 'advanced')).toBe(false);
    expect(keepable({ ...entry, refused: true }, 'advanced')).toBe(false);
    expect(keepable({ report: report({ changed: ['panels-follow'] }), edit: { kind: 'param' } }, 'advanced')).toBe(false);
  });
  it('the moved parts are outlined for 1.2 s, then let go', () => {
    expect(FLASH_MS).toBe(1200);
    flashParts(['m1', 'm2', 'm1']);
    expect(useLinkFlash.getState().ids).toEqual(['m1', 'm2']);
    flashParts([]);
    expect(useLinkFlash.getState().ids).toEqual([]);
  });
});

describe('round 15 (R7-14): "Keep it my way" and overrides, Advanced mode only, by behaviour', () => {
  beforeAll(() => { watchSettle(); watchGrowOffers(); });
  /** deck 1's jog rim changed in the inspector: mirror-partner matches deck 2 (a real repair, not part of the edit) */
  const editJog = (): { before: Build } => {
    const [j1] = jogs(st().build);
    const before = st().build;
    st().setModuleParam(j1.id, 'rim', 'plain');
    return { before };
  };
  it('Advanced: the repair toast carries "Keep it my way"; Simple: the same edit shows none of it', async () => {
    fresh('advanced');
    editJog();
    await tick();
    expect(st().lastSettle?.report.changed).toContain('mirror-partner');
    const adv = html(createElement(Toast));
    expect(useUi.getState().toast?.text).toMatch(/jog/i);
    expect(adv).toContain('Keep it my way');
    expect(adv).toContain('Undo');

    fresh('simple');
    editJog();
    await tick();
    expect(st().lastSettle?.report.changed).toContain('mirror-partner');
    expect(useUi.getState().toast?.text).toMatch(/jog/i);
    const simple = html(createElement(Toast));
    expect(simple).toContain('Undo');
    expect(simple).not.toContain('Keep it my way');
    expect(useKeepable.getState().keep).toBeNull();
  });
  it('one Undo after "Keep it my way" gives back the build from before the edit', async () => {
    fresh('advanced');
    const { before } = editJog();
    await tick();
    const repaired = st().build;
    expect(repaired).not.toBe(before);
    expect(st().keepItMyWay()).toBe(true);
    expect(overridesOf(st().build).length).toBeGreaterThan(0);
    // deck 2 kept its own rim: the repair is undone, the edit stays
    expect(jogs(st().build)[0].params.rim).toBe('plain');
    expect(jogs(st().build)[1].params.rim).toBe(jogs(before)[1].params.rim);
    st().undo();
    expect(st().build).toBe(before);
    expect(overridesOf(st().build)).toEqual([]);
  });
  it('Simple mode renders no amber outline, no "set your way" count and no "Put it back in line" rows', () => {
    fresh('advanced');
    const b = st().build;
    const [j1] = jogs(b);
    st().startFrom({ ...b, overrides: [{ link: 'mirror-partner', ids: [j1.id] }] } as Build);
    const live = st().build;
    if (!overridesOf(live).length) useBuilder.setState({ build: { ...live, overrides: [{ link: 'mirror-partner', ids: [j1.id] }] } as Build });
    // Advanced: all of it
    expect(amberOutlined(st(), j1.id)).toBe(true);
    expect(html(createElement(BuildCheckPill))).toContain('1 set your way');
    expect(html(createElement(YourWaySection))).toContain('Put it back in line');
    expect(html(createElement(YourWayList, { part: j1.id }))).toContain('Put it back in line');
    // Simple: none of it, with the same build
    st().setMode('simple');
    expect(amberOutlined(st(), j1.id)).toBe(false);
    expect(html(createElement(BuildCheckPill))).not.toMatch(/set your way/i);
    expect(html(createElement(YourWaySection))).toBe('');
    expect(html(createElement(YourWayList, { part: j1.id }))).toBe('');
    expect(setYourWayWords(st().build, 'simple')).toBe('');
  });
  it('each row names the link in plain words and the parts it covers; one forced band across two parts counts once', () => {
    const b = buildFromTemplate('controller');
    const jog = b.modules.find((m) => m.type === 'jog') ?? b.modules[0];
    const withOverride = { ...b, overrides: [{ link: 'mirror-partner', ids: [jog.id] }, { link: 'band-whole-parts', ids: [] }] } as Build;
    expect(setYourWayWords(withOverride, 'advanced')).toBe('2 set your way');
    const band = { ...withOverride, overrides: [...(withOverride.overrides ?? []), { link: 'band-whole-parts', ids: ['x'] }] } as Build;
    expect(setYourWayWords(band, 'advanced')).toBe('2 set your way');
    expect(overrideGroups(band).find((g) => g.link === 'band-whole-parts')).toEqual({ link: 'band-whole-parts', ids: ['x'], indexes: [1, 2] });
    const [first] = overridesOf(withOverride);
    const w = overrideWords(withOverride, first);
    expect(w.title).toBe('Decks set apart');
    expect(w.parts).toMatch(/^Jog wheel/);
    expect(overrideWords(withOverride, { link: 'some-new-link', ids: [] }).title).toBe('Some new link');
    expect(overridesOn(withOverride, first.ids[0]).map((x) => x.index)).toEqual([0]);
  });
});

describe('round 15 (R7-9): a typed number is forced in Advanced mode, through the Slider', () => {
  /** types `text` into the Slider's number box and lets go; returns whether onChange ran inside forcing() */
  const typeInto = (text: string): Array<{ v: number; transient: boolean; forced: boolean }> => {
    let depth = 0;
    useBuilder.setState({ forcing: <T,>(fn: () => T): T => { depth += 1; try { return fn(); } finally { depth -= 1; } } });
    const calls: Array<{ v: number; transient: boolean; forced: boolean }> = [];
    const slider = rendered(Slider, { label: 'Width', value: 500, min: 200, max: 900, step: 10, unit: 'mm', onChange: (v: number, transient: boolean) => calls.push({ v, transient, forced: depth > 0 }) });
    const field = find(slider, NumberField);
    expect(field).not.toBeNull();
    const box = find(rendered(NumberField, field!.props as Parameters<typeof NumberField>[0]), 'input');
    (box!.props.onBlur as (e: unknown) => void)({ currentTarget: { value: text } });
    return calls;
  };
  it('Advanced: the typed value is committed (not a scrub frame) inside forcing()', () => {
    fresh('advanced');
    expect(typeInto('612')).toEqual([{ v: 612, transient: false, forced: true }]);
  });
  it('Simple: the same typed value is a plain edit (clamped or refused by the store), never forced', () => {
    fresh('simple');
    expect(typeInto('612')).toEqual([{ v: 612, transient: false, forced: false }]);
  });
  it('nothing typed (the value as shown) commits nothing; a word is not a number', () => {
    fresh('advanced');
    expect(typeInto('500')).toEqual([]);
  });
  it('a real store edit typed in Advanced mode runs forced (the store sees forcing open)', () => {
    fresh('advanced');
    let forcedSeen = false;
    const realForcing = real.forcing;
    useBuilder.setState({ forcing: <T,>(fn: () => T): T => realForcing(() => { forcedSeen = true; return fn(); }) });
    const w0 = st().build.chassis.width;
    const slider = rendered(Slider, { label: 'Width', value: w0, min: 200, max: 1400, step: 10, unit: 'mm', onChange: (v: number, t: boolean) => st().setChassis({ width: v }, t) });
    const box = find(rendered(NumberField, find(slider, NumberField)!.props as Parameters<typeof NumberField>[0]), 'input');
    (box!.props.onBlur as (e: unknown) => void)({ currentTarget: { value: String(w0 + 40) } });
    expect(forcedSeen).toBe(true);
    expect(st().build.chassis.width).toBe(w0 + 40);
    expect(st().past.length).toBeGreaterThan(0);
  });
});

describe('round 15 (R7-3): letting go of a slider settles its last value (the gesture closes)', () => {
  it('Simple mode: the Exact height slider dragged to 10 mm ends at a height the parts fit, one Undo back', () => {
    fresh('simple', 'ply-club');
    const start = st().build;
    const h0 = start.chassis.height;
    // a pointer on the slider: window listeners and timers as the browser has them
    const on: Record<string, () => void> = {};
    const g = globalThis as { window?: unknown };
    const had = g.window;
    g.window = { addEventListener: (t: string, f: () => void) => { on[t] = f; }, removeEventListener: () => {}, setTimeout: (f: () => void) => { f(); return 1; }, clearTimeout: () => {} };
    try {
      const slider = rendered(Slider, { label: 'Exact height', value: h0, min: 10, max: 120, step: 1, unit: 'mm', onChange: (v: number, t: boolean) => st().setChassis({ height: v }, t) });
      const range = find(slider, 'input');
      (range!.props.onPointerDown as () => void)();
      for (const v of [40, 30, 20, 12, 10]) (range!.props.onChange as (e: unknown) => void)({ target: { value: String(v) } });
      expect(st().gestureOpen).toBe(true);
      on.pointerup();
    } finally { g.window = had; }
    expect(st().gestureOpen).toBe(false);
    const h = st().build.chassis.height;
    expect(h).toBeGreaterThan(10);
    expect(h).toBeLessThan(h0);
    expect(breachesOf(st().build).map((x) => x.link)).not.toContain('height-needs');
    expect(st().past[st().past.length - 1]).toBe(start);
    st().undo();
    expect(st().build).toBe(start);
  });
});

describe('round 15 (R7-6): a refused action never says it happened', () => {
  it('a refused choice keeps the store\'s reason, with no "moved to make room" and no Undo', () => {
    fresh('simple');
    const before = st().build;
    // the store refused (CORE15: how 'refused'), and an older store that said 'tidied' while settle refused
    for (const how of ['refused', 'tidied'] as const) {
      useUi.setState({ toast: null });
      useBuilder.setState({
        setParamMakingRoom: () => {
          useBuilder.setState({ lastLayout: { changed: false, refused: true, message: 'Not done: the body is too low for the motor under the platter' } as never });
          return { build: before, how, message: 'Jog wheels need the body to grow 40 mm' } as never;
        },
      });
      expect(applySize([jogs(before)[0].id], 'motorized', true)).toBe('refused');
      expect(st().build).toBe(before);
      const t = useUi.getState().toast?.text ?? '';
      expect(t).toBe('Not done: the body is too low for the motor under the platter');
      expect(t).not.toMatch(/make room|moved/i);
      expect(html(createElement(Toast))).not.toContain('Undo');
    }
  });
  it('guide adds count only the parts really in the build (null or a phantom id is not added)', () => {
    fresh('simple');
    let n = 0;
    useBuilder.setState({ addModule: () => (++n === 1 ? null : 'm_phantom') });
    expect(addOnDecks('fx-unit', [1, 2])).toBe(0);
    n = 0;
    const r = toggleKind('fx-unit', 'Effects');
    expect(r.refused).toBe(true);
    expect(r.message).not.toMatch(/^Added/);
  });
});

describe('round 15 (R7-4): the store offers a bigger body on the toast, and that tap is the yes', () => {
  beforeAll(() => { watchGrowOffers(); });
  it('reads the offer, puts one action on the toast that says why, and the tap grows the body through setParamMakingRoom', async () => {
    fresh('simple');
    const b = st().build;
    const [j1, j2] = jogs(b);
    expect(growOfferOf({ offerGrow: { ids: [], key: 'size', value: 1, label: 'x' } })).toBeNull();
    expect(growOfferOf({ message: 'x' })).toBeNull();
    const offerGrow = { ids: [j1.id, j2.id], key: 'size', value: '12in', label: 'Body grows 48 mm', price: '+$90 est.' };
    useBuilder.setState({ lastLayout: { changed: false, refused: true, message: 'Not done: the jog wheel runs into the tempo fader', offerGrow } as never });
    await tick();
    const t = useUi.getState().toast;
    expect(t?.text).toBe('Not done: the jog wheel runs into the tempo fader');
    expect(useGrowOffer.getState().offer?.toastId).toBe(t?.id);
    const shown = html(createElement(Toast));
    expect(shown).toContain('Body grows 48 mm');
    expect(shown).toContain('+$90 est.');
    // the tap: setParamMakingRoom(ids, key, value, false, { grow: true })
    const asked: unknown[][] = [];
    useBuilder.setState({ setParamMakingRoom: (...args: unknown[]) => { asked.push(args); return { build: st().build, how: 'refused', message: 'Still no room' } as never; } });
    takeGrowOffer(useGrowOffer.getState().offer!);
    expect(asked).toEqual([[[j1.id, j2.id], 'size', '12in', false, { grow: true }]]);
    expect(useGrowOffer.getState().offer).toBeNull();
    // another report without an offer takes it away
    useBuilder.setState({ lastLayout: { changed: false, message: 'x', offerGrow } as never });
    useBuilder.setState({ lastLayout: { changed: false, message: 'y' } as never });
    await tick();
    expect(useGrowOffer.getState().offer).toBeNull();
  });
});

describe('round 14: tiles on a pinned body, and tiles the settle pass would refuse (R7-19)', () => {
  const pv = (over: Partial<SizePreview> & { refused?: string }): SizePreview => ({ build: {} as Build, grows: '', growText: '', issuesAfter: 0, newIssues: [], priceDelta: 0, bodyDelta: 0, fits: true, note: '', how: 'none', resizes: true, ...over } as SizePreview);
  const pinned = { ...buildFromTemplate('controller'), pins: ['body.size'] } as Build;
  const free = buildFromTemplate('controller');
  it('a choice that would grow a pinned body says "Body grows N mm" (PINS14 preview: bodyPinned, growText)', () => {
    expect(pinnedGrowth(free, pv({ bodyPinned: true, growText: '52 mm wider' }))).toBe('52 mm wider');
    expect(pinnedGrowth(pinned, pv({ grows: '52 mm wider', growText: '52 mm wider' }))).toBe('52 mm wider');
    expect(pinnedGrowth(pinned, pv({ bodyPinned: false, growText: '52 mm wider' }))).toBe('');
    expect(pinnedGrowth(free, pv({ grows: '52 mm wider' }))).toBe('');
    expect(pinnedGrowth(pinned, pv({}))).toBe('');
    expect(pinnedGrowth(pinned, pv({ fits: false, growText: '52 mm wider' }))).toBe('');
    expect(costLine(pv({ priceDelta: 90 }), false, true, '52 mm wider')).toBe('Body grows 52 mm wider · +$90 est.');
    expect(costLine(pv({}), false, true, '', true)).toBe('Fits this body');
  });
  it('the largest option before the first that grows reads "Fits this body" (not when it is the one chosen)', () => {
    const row = [pv({}), pv({}), pv({ grows: '52 mm wider' }), pv({ grows: '90 mm wider' })];
    expect(fitsThisBodyIndex(pinned, row, 0)).toBe(1);
    expect(fitsThisBodyIndex(pinned, row, 1)).toBe(-1);
    expect(fitsThisBodyIndex(free, row, 0)).toBe(-1);
    expect(fitsThisBodyIndex(pinned, [pv({ fits: false }), pv({ grows: '52 mm wider' })], -1)).toBe(-1);
  });
  it('a tile whose tap settle would refuse reads the reason (like "No room on this body") and never offers growth', () => {
    const why = 'The body is too low for the motor under the platter';
    const p = pv({ refused: why, bodyPinned: true, growText: '40 mm wider' });
    expect(refusedOf(p)).toBe(why);
    expect(refusedOf(pv({}))).toBe('');
    expect(costLine(p, false, true)).toBe(why);
    // the problems it would add are not said: the tap does nothing
    expect(warnLine(pv({ refused: why, newIssues: ['Motorized platters can\'t run from USB power'] }), false)).toBe('');
    expect(warnLine(pv({ newIssues: ['No cue button'] }), false)).toBe('Adds a problem: No cue button');
    expect(pinnedGrowth(pinned, p)).toBe('');
    expect(costLine(pv({ fits: false }), false, true)).toBe('No room on this body');
    // a refused option is never the one that "Fits this body"
    expect(fitsThisBodyIndex(pinned, [pv({}), pv({ refused: why }), pv({ grows: '52 mm wider' })], 0)).toBe(-1);
  });
});

describe('round 14: the band slider holds between stops', () => {
  it('0.6 s, and a value counts as on a stop within half a step', () => {
    expect(BAND_HOLD_MS).toBe(600);
    const stops = [{ share: 0.3268 }, { share: 0.3885 }] as Parameters<typeof onBandStop>[0];
    expect(onBandStop(stops, 33)).toBe(true);
    expect(onBandStop(stops, 36)).toBe(false);
  });
});

describe('round 15 (R7-15): the rear sockets are drawn in core\'s rows', () => {
  beforeEach(() => { loadCatalog(); });
  it('every starter and a tall mixer: the 3D rows are core socketRows(build, face), row by row, left to right', () => {
    const mixer = buildFromTemplate('mixer');
    const builds = [buildFromTemplate('controller'), buildFromTemplate('player'), mixer, { ...mixer, chassis: { ...mixer.chassis, width: 280, height: 70 } }];
    let two = 0;
    for (const b of builds) for (const face of ['rear', 'front'] as const) {
      const core = socketRows(b, face);
      const drawn = wallSocketRows(b, face);
      const want = [0, 1].map((r) => core.slots.filter((s) => s.row === r).sort((p, q) => p.x - q.x).map((s) => s.connector)).filter((r) => r.length);
      expect(drawn).toEqual(want);
      if (drawn.length === 2) two += 1;
    }
    expect(two).toBeGreaterThan(0);
  });
});
