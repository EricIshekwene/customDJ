/**
 * CORE15: REVIEW-7 (session/REVIEW-7.md) findings R7-1 to R7-19 that belong to core, one test (or more) each. Each
 * one failed on the round 14 tree before the fix (the repro probes of the review, as tests).
 */
import { beforeEach, describe, expect, it } from 'vitest';
import { bodyNeeds } from '../body';
import { buildFromLibrary } from '../library';
import { previewParamChange } from '../room';
import { sanitizeBuild } from '../sanitize';
import { useBuilder } from '../store';
import type { Build } from '../types';
import { breachesOf, breachKey } from './links';
import { bandStops } from './band';

const st = () => useBuilder.getState();
const keys = (b: Build): string[] => breachesOf(b).map(breachKey);
const jogsOf = (b: Build) => {
  const jogs = b.modules.filter((m) => m.type === 'jog');
  return (jogs[0].deck ?? 1) === 1 ? [jogs[0], jogs[1]] : [jogs[1], jogs[0]];
};
function fresh(mode: 'simple' | 'advanced' = 'simple', template = 'ctl-essentials', base: 'controller' | 'player' = 'controller'): Build {
  st().newBuild(base, template as never);
  useBuilder.setState({ past: [], future: [], mode, lastLayout: null, lastSettle: null });
  return st().build;
}

beforeEach(() => { st().setMode('simple'); });

describe('R7-1: pins use flow rank, a pin protects only what it names', () => {
  it('a colour pin on deck 2 does not stop deck 2 matching a bigger deck 1 jog', () => {
    fresh();
    const [j1, j2] = jogsOf(st().build);
    st().setModuleParam(j2.id, 'labelColor', '#ff0000');
    expect(st().build.pins).toEqual([`part:${j2.id}.labelColor`]);
    st().setModuleParam(j1.id, 'size', '7in');
    const b = st().build;
    expect(st().lastLayout?.refused).toBeFalsy();
    expect(b.modules.find((m) => m.id === j1.id)!.params.size).toBe('7in');
    expect(b.modules.find((m) => m.id === j2.id)!.params.size).toBe('7in');
    // the colour the person set on deck 2 stays
    expect(b.modules.find((m) => m.id === j2.id)!.params.labelColor).toBe('#ff0000');
  });

  it('a later-chapter place pin gives way to an earlier-chapter edit; the pinned field itself is kept', async () => {
    const { chapterOf, settleCtx, withPins } = await import('./pins');
    const b = fresh();
    const [j1] = jogsOf(b);
    const loop = b.modules.find((m) => m.type === 'loop' && m.deck === j1.deck)!;
    expect(chapterOf(b, `part:${loop.id}.place`)).toBeGreaterThan(chapterOf(b, `part:${j1.id}.size`));
    const pinned = withPins(b, [`part:${loop.id}.place`, `part:${loop.id}.variant`, `part:${j1.id}.place`]);
    // the jog's size (an earlier chapter) may move the loop the person placed, never change its own option
    const early = settleCtx(pinned, pinned, { kind: 'param', ids: [j1.id], field: 'size' });
    expect(early.protects(pinned, `part:${loop.id}.place`)).toBe(false);
    expect(early.protects(pinned, `part:${loop.id}.variant`)).toBe(true);
    // the loop's option (a later chapter) never moves the jog the person placed
    const late = settleCtx(pinned, pinned, { kind: 'param', ids: [loop.id], field: 'variant' });
    expect(late.protects(pinned, `part:${j1.id}.place`)).toBe(true);
    // a colour pin never covers the part, its size or its place
    const colour = withPins(b, [`part:${loop.id}.labelColor`]);
    const c = settleCtx(colour, colour, { kind: 'param', ids: [j1.id], field: 'size' });
    expect(c.protects(colour, `part:${loop.id}.place`)).toBe(false);
    expect(c.protects(colour, `part:${loop.id}`)).toBe(false);
    // who gives way: the part with an earlier-chapter pin ranks before a free one
    expect(late.rankOf(`part:${j1.id}`)).toBeLessThan(late.rankOf(`part:${b.modules.find((m) => m.type === 'browse')!.id}`));
  });

  it('through the store: a loop placed by hand still makes room for a bigger jog on its deck', () => {
    fresh();
    const [j1] = jogsOf(st().build);
    const loop = st().build.modules.find((m) => m.type === 'loop' && m.deck === j1.deck)!;
    st().moveModule(loop.id, loop.x, loop.y + 2);
    expect(st().build.pins).toContain(`part:${loop.id}.place`);
    st().setModuleParam(j1.id, 'size', '7in');
    expect(st().lastLayout?.refused).toBeFalsy();
    expect(st().build.modules.find((m) => m.id === j1.id)!.params.size).toBe('7in');
    expect(keys(st().build)).toEqual([]);
  });
});

describe('R7-2: Put it back in line repairs the breach of a part override', () => {
  it('controls-clear: the overlap is gone, not only the override', () => {
    const b = fresh('advanced');
    const loop = b.modules.find((m) => m.type === 'loop')!;
    const jog = b.modules.find((m) => m.type === 'jog' && m.deck === loop.deck)!;
    st().moveModule(loop.id, jog.x, jog.y);
    const o = st().build.overrides!.find((x) => x.ids.includes(loop.id))!;
    expect(o.link).toBe('controls-clear');
    const i = st().build.overrides!.indexOf(o);
    expect(st().putBackInLine(i)).toBe(true);
    expect(st().build.overrides?.some((x) => x.ids.includes(loop.id)) ?? false).toBe(false);
    expect(keys(st().build).filter((k) => k.includes(loop.id))).toEqual([]);
  });

  it('on-body: a part a forced narrower body left over the edge comes back on', () => {
    fresh('advanced');
    st().forcing(() => st().setChassis({ width: st().build.chassis.width - 150 }));
    const i = (st().build.overrides ?? []).findIndex((x) => x.link === 'on-body' && x.ids.length > 0);
    expect(i).toBeGreaterThanOrEqual(0);
    const ids = st().build.overrides![i].ids;
    expect(st().putBackInLine(i)).toBe(true);
    expect(keys(st().build).filter((k) => k.startsWith('on-body') && ids.some((id) => k.includes(id)))).toEqual([]);
  });

  it('mirror-partner: Keep it my way on deck 2, then Put it back in line re-matches deck 1', () => {
    const b = fresh('advanced');
    const [j1, j2] = jogsOf(b);
    st().setModuleParam(j1.id, 'size', '7in');
    expect(st().build.modules.find((m) => m.id === j2.id)!.params.size).toBe('7in');
    expect(st().keepItMyWay()).toBe(true);
    expect(st().build.modules.find((m) => m.id === j2.id)!.params.size).not.toBe('7in');
    const i = (st().build.overrides ?? []).findIndex((x) => x.link === 'mirror-partner');
    expect(i).toBeGreaterThanOrEqual(0);
    expect(st().putBackInLine(i)).toBe(true);
    expect(st().build.modules.find((m) => m.id === j2.id)!.params.size).toBe('7in');
  });
});

describe('R7-3: a slider drag gets the release settle in endGesture', () => {
  for (const mode of ['simple', 'advanced'] as const) {
    it(`Exact height scrubbed down to 10 mm (${mode}): never left too low, one history entry`, () => {
      fresh(mode);
      const need = bodyNeeds(st().build).minHeight;
      st().beginGesture();
      for (const h of [40, 30, 20, 12, 10]) st().setChassis({ height: h }, true);
      // frames run the cheap links only
      expect(st().build.chassis.height).toBe(10);
      st().endGesture();
      expect(st().build.chassis.height).toBeGreaterThanOrEqual(need);
      expect(keys(st().build).filter((k) => k.startsWith('height-needs'))).toEqual([]);
      expect(st().past.length).toBe(1);
      st().undo();
      expect(st().build.chassis.height).toBeGreaterThan(need);
    });
  }
  it('a drag in Advanced mode: the release keeps what it forced as overrides, in one entry', () => {
    const b = fresh('advanced');
    const loop = b.modules.find((m) => m.type === 'loop')!;
    const jog = b.modules.find((m) => m.type === 'jog' && m.deck === loop.deck)!;
    st().beginGesture();
    st().moveModule(loop.id, (loop.x + jog.x) / 2, (loop.y + jog.y) / 2, true);
    st().moveModule(loop.id, jog.x, jog.y, true);
    st().endGesture();
    expect(st().build.overrides?.some((o) => o.link === 'controls-clear' && o.ids.includes(loop.id))).toBe(true);
    expect(st().build.pins).toContain(`part:${loop.id}.place`);
    expect(st().past.length).toBe(1);
    st().undo();
    expect(st().build).toBe(b);
  });
  it('a strip slider release runs strip-set (not cheap): the other strip matches', () => {
    const b = fresh();
    const strips = b.modules.filter((m) => m.type === 'channel-strip');
    expect(strips.length).toBeGreaterThan(1);
    st().beginGesture();
    st().setModuleParam(strips[0].id, 'travel', '60', true);
    st().endGesture();
    const after = st().build.modules.filter((m) => m.type === 'channel-strip');
    expect(after.every((m) => m.params.travel === '60')).toBe(true);
  });
});

describe('R7-4: the inspector goes through the make-room ladder; a real unit protects its body', () => {
  it('a pinned body: a 10 inch jog is refused with the grow offer; its tap grows the body', () => {
    fresh();
    st().setChassis({ width: st().build.chassis.width + 2 });
    expect(st().build.pins).toContain('body.size');
    const [j1] = jogsOf(st().build);
    const w = st().build.chassis.width;
    st().setModuleParam(j1.id, 'size', '10in');
    expect(st().build.chassis.width).toBe(w);
    const ll = st().lastLayout!;
    expect(ll.refused).toBe(true);
    expect(ll.message).toMatch(/need the body to grow/);
    expect(ll.offerGrow).toBeTruthy();
    expect(ll.offerGrow!.ids).toContain(j1.id);
    expect(ll.offerGrow!.label).toMatch(/^Body grows /);
    const o = ll.offerGrow!;
    const res = st().setParamMakingRoom(o.ids, o.key, o.value, false, { grow: true });
    expect(res.how).not.toBe('refused');
    expect(st().build.chassis.width).toBeGreaterThan(w);
    expect(st().build.modules.find((m) => m.id === j1.id)!.params.size).toBe('10in');
    // the body that grew is said first, with the price
    expect(st().lastSettle?.report.said).toMatch(/^Body grew .*est\./);
  });

  it('a real unit (DDJ-FLX4 style): a 12 inch jog in the inspector never grows the body silently', async () => {
    const b = await buildFromLibrary('pioneer-dj-ddj-flx4');
    st().loadBuild(b);
    useBuilder.setState({ past: [], future: [], mode: 'simple' });
    const b0 = st().build;
    const jog = b0.modules.find((m) => m.type === 'jog')!;
    st().setModuleParam(jog.id, 'size', '12in');
    const b1 = st().build;
    expect([b1.chassis.width, b1.chassis.depth]).toEqual([b0.chassis.width, b0.chassis.depth]);
    expect(b1.modules.filter((m) => { const o = b0.modules.find((x) => x.id === m.id)!; return o.x !== m.x || o.y !== m.y; })).toEqual([]);
    expect(st().lastLayout?.refused).toBe(true);
    expect(st().lastLayout?.offerGrow?.label).toMatch(/^Body grows /);
  });

  it('a body that is not pinned grows, and the toast says so first with the price', () => {
    fresh();
    const [j1] = jogsOf(st().build);
    st().setModuleParam(j1.id, 'size', '10in');
    expect(st().lastLayout?.refused).toBeFalsy();
    expect(st().lastSettle?.report.said).toMatch(/^Body grew .*est\./);
  });
});

describe('R7-5: pins are written only on a release', () => {
  it('a hover preview (transient frames, no gesture) writes no pin', () => {
    fresh();
    const [j1, j2] = jogsOf(st().build);
    for (const m of [j1, j2]) st().setModuleParam(m.id, 'ring', 'halo', true);
    for (const m of [j1, j2]) st().setModuleParam(m.id, 'ring', (m.params.ring ?? 'none') as never, true);
    expect(st().build.pins).toBeUndefined();
    expect(st().past.length).toBe(0);
  });
  it('a gesture release writes the pin', () => {
    fresh();
    st().beginGesture();
    st().setChassis({ width: st().build.chassis.width + 20 }, true);
    expect(st().build.pins).toBeUndefined();
    st().endGesture();
    expect(st().build.pins).toContain('body.size');
  });
});

describe('R7-6: actions see commit refuse', () => {
  it('addModule returns null and selects nothing; the reason stays', () => {
    fresh();
    const need = bodyNeeds(st().build);
    st().setChassis({ height: need.minHeight });
    st().select(null);
    const n = st().build.modules.length;
    const id = st().addModule('jog', { params: { motorized: true } } as never);
    expect(id).toBeNull();
    expect(st().build.modules.length).toBe(n);
    expect(st().selectedModuleId).toBeNull();
    expect(st().lastLayout?.refused).toBe(true);
    expect(st().lastLayout?.message).toMatch(/Not done: .*motor/);
  });
  it('setParamMakingRoom returns how: refused', () => {
    fresh();
    st().setChassis({ height: bodyNeeds(st().build).minHeight });
    const jogs = st().build.modules.filter((m) => m.type === 'jog').map((m) => m.id);
    const res = st().setParamMakingRoom(jogs, 'motorized', true, false, { grow: false });
    expect(res.how).toBe('refused');
    expect(res.message).toMatch(/motor/);
    expect(st().lastLayout?.refused).toBe(true);
  });
});

describe('R7-7: mirror-partner copies only what changed', () => {
  it("deck 2's own label colour survives a deck 1 size edit", () => {
    const b = fresh();
    const [j1, j2] = jogsOf(b);
    const raw = JSON.parse(JSON.stringify(b));
    raw.modules.find((m: { id: string }) => m.id === j2.id).params.labelColor = '#ff0000';
    st().loadBuild(raw);
    st().setModuleParam(j1.id, 'size', '7in');
    const a2 = st().build.modules.find((m) => m.id === j2.id)!;
    expect(a2.params.size).toBe('7in');
    expect(a2.params.labelColor).toBe('#ff0000');
  });
  it('a key pinned on the partner is not copied', () => {
    fresh();
    const [j1, j2] = jogsOf(st().build);
    st().setModuleParam(j2.id, 'ring', 'halo');
    st().setModuleParam(j1.id, 'ring', 'led-ring');
    expect(st().build.modules.find((m) => m.id === j2.id)!.params.ring).toBe('halo');
  });
});

describe('R7-8: a forced value inside a gesture is one Undo with it', () => {
  it('band held between stops: one entry, one Undo restores where it began', () => {
    fresh('advanced', 'ply-club', 'player');
    st().setRaisedRear({ rise: 18, shape: 'step' });
    const base = st().build; const p0 = st().past.length;
    expect(bandStops(base).length).toBeGreaterThan(1);
    st().beginGesture();
    for (const d of [0.3, 0.35, 0.4, 0.45]) st().setRaisedRear({ depth: d }, true);
    st().forcing(() => st().setChassis({ rearRiseDepth: 0.37 }));
    st().endGesture();
    expect(st().build.chassis.rearRiseDepth).toBe(0.37);
    expect(st().past.length - p0).toBe(1);
    st().undo();
    expect(st().build).toBe(base);
  });
});

describe('R7-10: overrides from a build code', () => {
  it('sanitize drops part-link overrides with no parts and unknown links', () => {
    const b = fresh();
    const raw = JSON.parse(JSON.stringify(b));
    raw.overrides = [{ link: 'controls-clear', ids: [] }, { link: 'on-body', ids: [] }, { link: 'made-up', ids: [b.modules[0].id] }, { link: 'height-needs', ids: [] }];
    expect(sanitizeBuild(raw)!.overrides).toEqual([{ link: 'height-needs', ids: [] }]);
  });
  it('Simple mode: an override with no parts never switches a required link off', () => {
    const b = fresh();
    const raw = JSON.parse(JSON.stringify(b));
    raw.overrides = [{ link: 'height-needs', ids: [] }];
    st().loadBuild(raw);
    useBuilder.setState({ mode: 'simple' });
    st().setChassis({ height: 10 });
    expect(st().build.chassis.height).toBeGreaterThanOrEqual(bodyNeeds(st().build).minHeight);
  });
});

describe('R7-12, R7-17: wording', () => {
  it('a clamped number names its field and unit', () => {
    fresh();
    st().setChassis({ width: st().build.chassis.width - 150 });
    expect(st().lastLayout?.message).toMatch(/^Width stopped at \d+ mm: .* \(deck \d\) hangs off the body$/);
  });
  it('a plural part takes a plural verb', () => {
    fresh();
    st().setChassis({ width: st().build.chassis.width + 2 });
    const jogs = st().build.modules.filter((m) => m.type === 'jog').map((m) => m.id);
    const r = st().setParamMakingRoom(jogs, 'size', '12in', false, { grow: false });
    expect(r.how).toBe('refused');
    expect(r.message).toMatch(/Jog wheels need the body/);
  });
});

describe('R7-16: setParamMakingRoom never grows a pinned body without the yes', () => {
  it('opts left out = grow: false', () => {
    fresh();
    st().setChassis({ width: st().build.chassis.width + 2 });
    const w = st().build.chassis.width;
    const jogs = st().build.modules.filter((m) => m.type === 'jog').map((m) => m.id);
    const r = st().setParamMakingRoom(jogs, 'size', '12in');
    expect(r.how).toBe('refused');
    expect(st().build.chassis.width).toBe(w);
  });
});

describe('R7-18: renaming the build settles as a look edit', () => {
  it('setName records the look edit', () => {
    fresh();
    st().setName('My unit');
    expect(st().lastSettle?.edit.kind).toBe('look');
  });
});

describe('R7-19: the tile preview predicts settle refusing the tap', () => {
  it('a motor jog on a pinned height: refused with the reason', () => {
    fresh();
    st().setChassis({ height: bodyNeeds(st().build).minHeight });
    const jogs = st().build.modules.filter((m) => m.type === 'jog').map((m) => m.id);
    const p = previewParamChange(st().build, jogs, 'motorized', true);
    expect(p.refused).toMatch(/motor/);
    const ok = previewParamChange(st().build, jogs, 'ring', 'halo');
    expect(ok.refused).toBeUndefined();
  });
});
