import { describe, expect, it } from 'vitest';
import type { LayoutContext, ModuleDef, Params } from '../../types';
import { checkModuleDef, layoutProblems } from '../testkit';
import { deckModules } from './index';

const ctx: LayoutContext = { base: 'controller', deck: 1 };
const get = (type: string): ModuleDef => {
  const def = deckModules.find((m) => m.type === type);
  if (!def) throw new Error(`missing module ${type}`);
  return def;
};
const defaults = (def: ModuleDef): Params => Object.fromEntries(def.params.map((p) => [p.key, p.default]));
const lay = (type: string, over: Params = {}, c: LayoutContext = ctx) => get(type).layout({ ...defaults(get(type)), ...over }, c);

describe('deck catalog', () => {
  it('ships the ten deck sections with unique ids', () => {
    expect(deckModules.map((m) => m.type)).toEqual(['jog', 'transport', 'tempo', 'pads', 'hotcues', 'loop', 'stems', 'deck-display', 'search', 'deck-select']);
    for (const m of deckModules) { expect(m.category).toBe('deck'); expect(m.scope).toBe('deck'); }
  });

  for (const def of deckModules) {
    it(`${def.type}: passes the shared layout checks`, () => {
      expect(checkModuleDef(def)).toEqual([]);
    });
    it(`${def.type}: params are well formed and layout survives junk input`, () => {
      for (const p of def.params) {
        expect(p.group, `${def.type}.${p.key}`).toMatch(/^(Size|Feel|Layout|Look|Extras|Top|Centre display|Rim|Lights)$/);
        if (p.type === 'select') expect(p.options?.some((o) => o.value === p.default), `${def.type}.${p.key} default`).toBe(true);
        if (p.visibleIf) {
          const master = def.params.find((q) => q.key === p.visibleIf?.key);
          expect(master, `${def.type}.${p.key} visibleIf`).toBeDefined();
        }
      }
      expect(() => def.layout({}, { base: 'mixer' })).not.toThrow();
      const junk: Params = Object.fromEntries(def.params.map((p) => [p.key, p.type === 'range' ? Number.NaN : 'nonsense']));
      expect(layoutProblems(def.layout(junk, ctx), `${def.type} junk`)).toEqual([]);
    });
  }

  it('every toggle/select pair combination stays valid', () => {
    for (const def of deckModules) {
      const keys = def.params.filter((p) => p.type === 'select' || p.type === 'toggle');
      const values = (k: (typeof keys)[number]) => (k.type === 'toggle' ? [true, false] : (k.options ?? []).map((o) => o.value));
      for (let i = 0; i < keys.length; i++) for (let j = i + 1; j < keys.length; j++) {
        for (const a of values(keys[i])) for (const b of values(keys[j])) {
          const params = { ...defaults(def), [keys[i].key]: a, [keys[j].key]: b };
          for (const mirrored of [false, true]) {
            const l = def.layout(params, { base: 'player', deck: 2, mirrored });
            expect(layoutProblems(l, `${def.type} ${keys[i].key}=${a} ${keys[j].key}=${b}`)).toEqual([]);
            expect(l.provides.length).toBeGreaterThan(0);
          }
        }
      }
    }
  });

  it('jog: motorized forces a vinyl top and scratch but never resizes the platter', () => {
    const l = lay('jog', { size: '6in', top: 'textured', motorized: true });
    const j = l.primitives.find((p) => p.kind === 'jog');
    expect(j?.kind === 'jog' && j.diameter).toBe(152);
    expect(j?.kind === 'jog' && j.top).toBe('vinyl');
    expect(j?.kind === 'jog' && j.motorized).toBe(true);
    expect(l.provides).toContain('deck.scratch');
    const small = lay('jog', { size: 'compact', motorized: true });
    expect(small.primitives.find((p) => p.kind === 'jog')).toMatchObject({ diameter: 100, top: 'vinyl' });
    expect(small.provides).toContain('deck.scratch');
    expect(lay('jog', { size: 'custom', diameter: 140, motorized: true }).primitives.find((p) => p.kind === 'jog')).toMatchObject({ diameter: 140 });
    expect(lay('jog', { size: '7in', motorized: true }).w).toBe(lay('jog', { size: '7in' }).w);
    // the top-surface choice is hidden while motorized, because it does nothing then
    expect(get('jog').params.find((p) => p.key === 'top')?.visibleIf).toEqual({ key: 'motorized', in: [false] });
    expect(lay('jog', { size: 'compact' }).provides).not.toContain('deck.scratch');
    expect(lay('jog', { top: 'textured' }).provides).not.toContain('deck.scratch');
  });

  it('jog: default footprint is the platter plus padding, extras add capabilities', () => {
    const l = lay('jog');
    expect(l.w).toBe(164); expect(l.d).toBe(164);
    const full = lay('jog', { center: 'lcd', slipButton: true, tensionAdjust: true });
    expect(full.provides).toEqual(expect.arrayContaining(['deck.jog', 'deck.pitchBend', 'deck.display', 'deck.slip']));
    expect(full.primitives.find((p) => p.id === 'jog-adjust')?.legend).toBe('JOG ADJUST');
    expect(lay('jog', { size: 'custom', diameter: 999 }).w).toBe(352); // custom jogs go up to 340 mm (round 5)
  });

  it('pads: 2×4 emits 8 pads, 4×4 emits 16, mode buttons add sampler', () => {
    expect(lay('pads').primitives.filter((p) => p.kind === 'pad')).toHaveLength(8);
    expect(lay('pads', { grid: '4x4' }).primitives.filter((p) => p.kind === 'pad')).toHaveLength(16);
    expect(lay('pads').provides).toContain('deck.sampler');
    expect(lay('pads', { modes: 'none' }).provides).not.toContain('deck.sampler');
    expect(lay('pads', { modes: '8' }).primitives.filter((p) => p.kind === 'button')).toHaveLength(8);
  });

  it('tempo: long fader travel is 100, custom travel is clamped', () => {
    const f = lay('tempo', { travel: 'long' }).primitives.find((p) => p.kind === 'fader');
    expect(f?.kind === 'fader' && f.travel).toBe(100);
    const c = lay('tempo', { travel: 'custom', travelMm: 500 }).primitives.find((p) => p.kind === 'fader');
    expect(c?.kind === 'fader' && c.travel).toBe(130);
    expect(lay('tempo').provides).toEqual(expect.arrayContaining(['deck.tempo', 'deck.keylock']));
  });

  it('transport: mirrored flips x and keeps ids', () => {
    const a = lay('transport', { arrangement: 'horizontal' });
    const b = lay('transport', { arrangement: 'horizontal' }, { ...ctx, mirrored: true });
    const play = (l: typeof a) => l.primitives.find((p) => p.id === 'play')!;
    const cue = (l: typeof a) => l.primitives.find((p) => p.id === 'cue')!;
    expect(play(b).x).toBeCloseTo(a.w - play(a).x);
    expect(play(a).x).toBeGreaterThan(cue(a).x);
    expect(play(b).x).toBeLessThan(cue(b).x);
    expect(a.provides).toEqual(expect.arrayContaining(['deck.play', 'deck.cue', 'deck.sync']));
  });

  it('mirroring keeps reading order for lettered and paired buttons', () => {
    const h = lay('hotcues', {}, { ...ctx, mirrored: true });
    const xs = ['hotcue-1', 'hotcue-2', 'hotcue-8'].map((id) => h.primitives.find((p) => p.id === id)!.x);
    expect(xs[0]).toBeLessThan(xs[1]); expect(xs[1]).toBeLessThan(xs[2]);
    expect(h.primitives.find((p) => p.id === 'delete')!.x).toBeLessThan(xs[0]);
    const s = lay('search', { searchButtons: true }, { ...ctx, mirrored: true });
    expect(s.primitives.find((p) => p.id === 'track-prev')!.x).toBeLessThan(s.primitives.find((p) => p.id === 'track-next')!.x);
  });

  it('display: 7 inch 16:9 active area, touch adds display.touch', () => {
    const l = lay('deck-display', { touch: true });
    const s = l.primitives.find((p) => p.kind === 'screen');
    expect(s?.kind === 'screen' && Math.hypot(s.w, s.h) / 25.4).toBeCloseTo(7, 1);
    expect(l.provides).toEqual(['deck.display', 'display.touch']);
  });

  it('deck-select follows the deck side, search never ends up empty', () => {
    expect(lay('deck-select', {}, { base: 'controller', deck: 2 }).primitives.map((p) => p.legend)).toEqual(['DECK 2', 'DECK 4']);
    const empty = lay('search', { strip: 'none', trackButtons: false });
    expect(empty.provides).toContain('deck.search');
    expect(lay('search').provides).toEqual(expect.arrayContaining(['deck.needleSearch', 'deck.search']));
  });

  it('contains no brand names', () => {
    const sources = import.meta.glob('./*.ts', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
    const banned = new RegExp(['pio' + 'neer', 'alpha' + 'theta', 'c' + 'dj', 'ser' + 'ato', 'rekord' + 'box', 'den' + 'on', 'tech' + 'nics', 'trak' + 'tor', 'nu' + 'mark', 'x' + 'dj', 'd' + 'dj'].join('|'), 'i');
    const files = Object.keys(sources).filter((f) => !f.endsWith('.test.ts'));
    expect(files.length).toBeGreaterThanOrEqual(11);
    for (const f of files) expect(banned.test(sources[f]), f).toBe(false);
  });
});
