import { beforeAll, describe, expect, it } from 'vitest';
import { loadCatalog } from './catalog';
import { getModuleDef } from './registry';
import { primExtent } from './primitives';
import type { FaderPrim, LayoutContext } from './types';

beforeAll(() => { loadCatalog(); });
const ctx = (over: Partial<LayoutContext> = {}): LayoutContext => ({ base: 'mixer', channel: 1, deck: 1, ...over } as LayoutContext);
const faders = (type: string, params: Record<string, unknown>) => {
  const lay = getModuleDef(type)!.layout(params as never, ctx());
  return { lay, f: lay.primitives.filter((p): p is FaderPrim => p.kind === 'fader') };
};

describe('round 12: mini fader (faderSize)', () => {
  it('a mini fader is 10 mm wide with 5 mm ends; standard stays 16 mm', () => {
    expect(primExtent({ id: 'f', kind: 'fader', x: 0, y: 0, travel: 30, orientation: 'vertical', cap: 'line', tech: 'carbon', mini: true } as FaderPrim)).toEqual({ w: 10, h: 40 });
    expect(primExtent({ id: 'f', kind: 'fader', x: 0, y: 0, travel: 30, orientation: 'horizontal', cap: 'cross', tech: 'carbon' } as FaderPrim)).toEqual({ w: 48, h: 16 });
  });
  it.each(['channel-strip', 'crossfader', 'single-fader', 'fader-bank'])('%s takes faderSize mini and gets smaller', (type) => {
    const std = faders(type, { travel: '30' });
    const mini = faders(type, { travel: '30', faderSize: 'mini' });
    expect(std.f.length).toBeGreaterThan(0);
    expect(mini.f.every((p) => p.mini === true)).toBe(true);
    expect(std.f.every((p) => p.mini === undefined)).toBe(true);
    const area = (l: typeof std.lay) => l.w * l.d;
    expect(area(mini.lay)).toBeLessThan(area(std.lay));
  });
  it('a pocket strip with a mini fader is 28 mm wide', () => {
    const { lay } = faders('channel-strip', { width: '28', knobSize: 'pocket', faderSize: 'mini', travel: 'custom', travelMm: 25, meter: 'none' });
    expect(lay.w).toBeLessThanOrEqual(28);
  });
});

describe('round 12 R10-2: real units have room to grow', () => {
  it('MAX_MODULES leaves every library unit room for at least 40 more parts, and the check stays quick', async () => {
    const { MAX_MODULES, FULL_MESSAGE } = await import('./defaults');
    const { loadLibrary, buildFromLibrary } = await import('./library');
    const { addModuleToBuild } = await import('./store');
    const { resolveBuild } = await import('./resolve');
    const { validate } = await import('./rules');
    const all = await loadLibrary({ includeHidden: true });
    const most = Math.max(...all.map((e) => e.parts));
    expect(MAX_MODULES - most).toBeGreaterThanOrEqual(40);
    expect(FULL_MESSAGE).toBe(`A build can hold ${MAX_MODULES} parts. Remove one to add another.`);
    // the Performer style takes parts again, up to the cap
    let b = await buildFromLibrary('rane-performer');
    for (let i = 0; i < 45 && b.modules.length < MAX_MODULES; i++) b = addModuleToBuild(b, 'single-button')?.build ?? b;
    expect(b.modules.length).toBeGreaterThan(most);
    const t0 = performance.now();
    validate(resolveBuild(b));
    expect(performance.now() - t0).toBeLessThan(1500);
  }, 120_000);
});

describe('round 12 R10-3: one small part does not blow a real unit up', () => {
  it.each(['pioneer-dj-ddj-flx4', 'rane-performer', 'pioneer-dj-ddj-1000', 'pioneer-dj-cdj-3000'])('%s + hot cue buttons grows at most 40 mm and stays by deck 1', async (id) => {
    const { buildFromLibrary } = await import('./library');
    const { addModuleToBuild } = await import('./store');
    const { resolveBuild } = await import('./resolve');
    const b = await buildFromLibrary(id);
    const res = addModuleToBuild(b, 'hotcues')!;
    expect(res).not.toBeNull();
    expect(res.build.chassis.width - b.chassis.width).toBeLessThanOrEqual(40);
    expect(res.build.chassis.depth - b.chassis.depth).toBeLessThanOrEqual(40);
    // next to its deck: its centre is within the span of deck 1's parts (left to right)
    const r = resolveBuild(res.build);
    const m = r.modules.find((q) => q.placed.id === res.id)!;
    const deck1 = r.modules.filter((q) => q.def.scope === 'deck' && (q.placed.deck ?? 1) === (m.placed.deck ?? 1) && q.placed.id !== res.id).map((q) => q.bounds);
    const x0 = Math.min(...deck1.map((o) => o.x)); const x1 = Math.max(...deck1.map((o) => o.x + o.w));
    const cx = m.bounds.x + m.bounds.w / 2;
    expect(cx).toBeGreaterThanOrEqual(x0 - 20);
    expect(cx).toBeLessThanOrEqual(x1 + 20);
  }, 60_000);
  it('Two-deck essentials: "Add a part here" with hot cues grows the body by at most 60 mm anywhere on it', async () => {
    const { buildFromTemplate } = await import('./templates');
    const { addModuleToBuild } = await import('./store');
    const b = buildFromTemplate('controller', 'ctl-essentials');
    for (let x = 40; x < b.chassis.width; x += 80) for (let y = 30; y < b.chassis.depth; y += 60) {
      const res = addModuleToBuild(b, 'hotcues', { x: x - 123, y: y - 11 })!;
      expect(res).not.toBeNull();
      expect(Math.max(res.build.chassis.width - b.chassis.width, res.build.chassis.depth - b.chassis.depth), `${x},${y}`).toBeLessThanOrEqual(60);
    }
  }, 60_000);
  it('a smaller version keeps every control: hot cues in two rows or smaller keys, never fewer cues', async () => {
    const { smallerVersions } = await import('./fitpart');
    const { buildFromTemplate } = await import('./templates');
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const v = smallerVersions(b, getModuleDef('hotcues')!, {}, { deck: 1 });
    expect(v.length).toBeGreaterThan(0);
    expect(v.map((x) => x.key)).not.toContain('count');
    expect(v.some((x) => x.key === 'rows' || x.key === 'size')).toBe(true);
  });
});

describe('round 12 R10-5: four decks', () => {
  it('the default is 4 channels on 2 jogs with a deck switch; 4 separate jogs sit side by side', async () => {
    const { buildFromTemplate } = await import('./templates');
    const { withDeckCount, deckSetupOf, decksIn } = await import('./store');
    const { resolveBuild } = await import('./resolve');
    const { validate } = await import('./rules');
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const sw = withDeckCount(b, 4);
    expect(deckSetupOf(sw.build)).toEqual({ decks: 4, jogs: 2, switched: true });
    expect(sw.build.modules.filter((m) => m.type === 'channel-strip').map((m) => m.channel).sort()).toEqual([1, 2, 3, 4]);
    expect(sw.build.chassis.depth).toBeLessThanOrEqual(b.chassis.depth + 1);
    expect(validate(resolveBuild(sw.build)).issues.filter((i) => i.severity !== 'info')).toEqual([]);
    const sep = withDeckCount(b, 4, 'separate');
    expect(decksIn(sep.build)).toEqual([1, 2, 3, 4]);
    expect(sep.build.chassis.depth).toBeLessThan(500);
    // and back: 4 (switch) -> 1 -> 2 is the start again
    const back = withDeckCount(withDeckCount(sw.build, 1).build, 2).build;
    expect([back.chassis.width, back.chassis.depth]).toEqual([b.chassis.width, b.chassis.depth]);
    expect(deckSetupOf(back)).toEqual({ decks: 2, jogs: 2, switched: false });
    // the four-channel template already plays four decks on two jogs
    expect(deckSetupOf(buildFromTemplate('controller', 'ctl-performance')).decks).toBe(4);
  }, 60_000);
});

describe('round 12 R10-7: engine words and prices', () => {
  it('a verdict "with limits" names its limits and marks the suggestions behind them', async () => {
    const { buildFromTemplate } = await import('./templates');
    const { resolveBuild } = await import('./resolve');
    const { validate } = await import('./rules');
    const b = buildFromTemplate('mixer');
    const noTrim = { ...b, modules: b.modules.map((m) => (m.type === 'channel-strip' ? { ...m, params: { ...m.params, trim: false } } : m)) };
    const v = validate(resolveBuild(noTrim));
    if (v.tone === 'limits') {
      expect(v.limits.length).toBeGreaterThan(0);
      expect(v.issues.some((i) => i.limit)).toBe(true);
    }
    // every library-like case: a limits headline always comes with at least one named limit
    for (const id of ['ctl-essentials', 'ctl-performance']) {
      const r = validate(resolveBuild(buildFromTemplate('controller', id)));
      if (r.headline === 'Playable, with limits') expect(r.limits.length).toBeGreaterThan(0);
    }
  });
  it('Duplicate on a jog says it made a new deck; the deck-change toast quotes the header\'s rounded move', async () => {
    const { buildFromTemplate } = await import('./templates');
    const { useBuilder } = await import('./store');
    const { estimateDelta } = await import('./place');
    const s = useBuilder.getState();
    s.startFrom(buildFromTemplate('controller', 'ctl-essentials'));
    const jog = useBuilder.getState().build.modules.find((m) => m.type === 'jog')!;
    useBuilder.getState().duplicateModule(jog.id);
    expect(useBuilder.getState().lastLayout?.message).toMatch(/^Copied to deck 3, a new deck/);
    s.startFrom(buildFromTemplate('controller', 'ctl-essentials'));
    const before = useBuilder.getState().build;
    const r = useBuilder.getState().setDeckCount(4, 'separate');
    const d = Math.round(estimateDelta(before, useBuilder.getState().build));
    expect(d % 10).toBe(0);
    expect(r.message).toContain(`$${Math.abs(d).toLocaleString('en-US')} est.`);
  });
  it('auto-arrange on a real unit says why nothing moved', async () => {
    const { buildFromLibrary } = await import('./library');
    const { useBuilder } = await import('./store');
    useBuilder.getState().startFrom(await buildFromLibrary('pioneer-dj-ddj-flx4'));
    expect(useBuilder.getState().autoArrange().message).toMatch(/^This is laid out like the real unit/);
  });
  it('body choices are priced from real parts: chunky, rails, panels and a raised rear add more than $50 of parts', async () => {
    const { buildFromTemplate } = await import('./templates');
    const { resolveBuild } = await import('./resolve');
    const { priceBuild } = await import('./pricing/engine');
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const body = { ...b, chassis: { ...b.chassis, height: 100, endCaps: 'rails' as const, rearRise: 30, rearRiseDepth: 0.3,
      sections: [{ id: 'a', x: 0, y: 0, w: 200, h: b.chassis.depth, drop: 0 }, { id: 'b', x: 200, y: 0, w: 192, h: b.chassis.depth, drop: 2 }] } };
    const lines = priceBuild(resolveBuild(body)).lines;
    const ids = lines.map((l) => l.id);
    for (const id of ['chassis:tall-body', 'chassis:panels', 'chassis:end-caps', 'chassis:rear-rise']) expect(ids).toContain(id);
    const extra = lines.filter((l) => ['chassis:tall-body', 'chassis:panels', 'chassis:end-caps', 'chassis:rear-rise'].includes(l.id)).reduce((s, l) => s + l.cost, 0);
    expect(extra).toBeGreaterThan(50);
    // the plain template costs what it did: no new lines at its defaults
    expect(priceBuild(resolveBuild(b)).lines.map((l) => l.id).filter((id) => ['chassis:tall-body', 'chassis:panels', 'chassis:end-caps', 'chassis:rear-rise'].includes(id))).toEqual([]);
  });
});
