import { describe, expect, it } from 'vitest';
import { checkModuleDef } from '../testkit';
import { emptyBuild } from '../../defaults';
import { resolveBuild } from '../../resolve';
import type { Capability, LayoutContext, ModuleDef, ModuleLayout, Params, PlacedModule } from '../../types';
import { loadCatalog } from '../index';
import { mixerModules } from './index';

const ctx: LayoutContext = { base: 'mixer', channel: 2 };
const get = (type: string): ModuleDef => {
  const def = mixerModules.find((m) => m.type === type);
  if (!def) throw new Error(`missing module ${type}`);
  return def;
};
const run = (type: string, over: Params = {}, c: LayoutContext = ctx): ModuleLayout => {
  const def = get(type);
  const params: Params = {};
  for (const p of def.params) params[p.key] = p.default;
  return def.layout({ ...params, ...over }, c);
};
const ids = (l: ModuleLayout): string[] => l.primitives.map((p) => p.id);

const EXPECTED = [
  'channel-strip', 'crossfader', 'master', 'mic', 'fx-unit', 'browse', 'main-display', 'master-meter',
  'single-button', 'single-pad', 'single-knob', 'single-encoder', 'single-fader', 'single-switch', 'single-strip', 'single-screen', 'single-meter',
];

describe('mixer catalog', () => {
  it('exports every module exactly once', () => {
    expect(mixerModules.map((m) => m.type).sort()).toEqual([...EXPECTED].sort());
  });

  for (const def of mixerModules) {
    it(`${def.type} passes the layout sanity sweep`, () => {
      expect(checkModuleDef(def)).toEqual([]);
    });
    it(`${def.type} has well-formed params`, () => {
      const keys = new Set<string>();
      for (const p of def.params) {
        expect(keys.has(p.key), `${def.type}.${p.key} duplicated`).toBe(false);
        keys.add(p.key);
        expect(['Size', 'Feel', 'Layout', 'Look', 'Extras']).toContain(p.group);
        if (p.type === 'select') expect(p.options?.some((o) => o.value === p.default), `${def.type}.${p.key} default`).toBe(true);
        if (p.visibleIf) expect(def.params.some((q) => q.key === p.visibleIf?.key)).toBe(true);
      }
      expect(() => def.layout({}, { base: 'player' })).not.toThrow();
      expect(() => def.layout({ function: 'nope', size: 'nope', travel: 'x', variant: 7, eq: true, width: -4 }, { base: 'player' })).not.toThrow();
    });
  }

  it('channel strip: 3-band emits hi/mid/low and provides mix.eq', () => {
    const l = run('channel-strip', { eq: '3' });
    expect(ids(l)).toEqual(expect.arrayContaining(['eq-hi', 'eq-mid', 'eq-low', 'trim', 'filter', 'cue', 'fader', 'meter']));
    expect(l.provides).toEqual(expect.arrayContaining(['mix.eq', 'mix.trim', 'mix.filter', 'mix.cue', 'mix.meter', 'mix.channelFader']));
    expect(l.w).toBe(44);
    expect(l.d).toBeGreaterThanOrEqual(250);
    expect(l.d).toBeLessThanOrEqual(300);
    expect(l.primitives.find((p) => p.id === 'title')).toMatchObject({ kind: 'label', text: 'CH 2' });
  });

  it('channel strip: a 45 mm fader makes a shorter strip, 4-band adds the two mids', () => {
    expect(run('channel-strip', { travel: '45' }).d).toBe(run('channel-strip').d - 15);
    expect(ids(run('channel-strip', { eq: '4' }))).toEqual(expect.arrayContaining(['eq-hi', 'eq-himid', 'eq-lowmid', 'eq-low']));
    const iso = run('channel-strip', { eq: 'isolator' }).primitives.find((p) => p.id === 'eq-hi');
    expect(iso).toMatchObject({ kind: 'knob', diameter: 20, detent: true });
  });

  it('channel strip: rotary volume has no fader but still provides mix.channelFader', () => {
    const l = run('channel-strip', { level: 'rotary' });
    expect(l.primitives.some((p) => p.kind === 'fader')).toBe(false);
    expect(l.primitives.find((p) => p.id === 'volume')).toMatchObject({ kind: 'knob', role: 'channel-fader' });
    expect(l.provides).toContain('mix.channelFader');
  });

  it('channel strip: optional parts drop their capabilities', () => {
    const l = run('channel-strip', { trim: false, filter: false, cue: false, meter: 'none', xfAssign: true, fxAssign: true });
    expect(l.provides).not.toEqual(expect.arrayContaining(['mix.trim']));
    expect(l.provides).not.toContain('mix.filter');
    expect(l.provides).not.toContain('mix.cue');
    expect(l.provides).not.toContain('mix.meter');
    expect(l.provides).toEqual(expect.arrayContaining(['mix.crossfaderAssign', 'mix.fxAssign']));
  });

  it('crossfader: tech passes through and the section is 110–130 mm wide', () => {
    const l = run('crossfader', { tech: 'magnetic' });
    expect(l.primitives.find((p) => p.id === 'xfader')).toMatchObject({ kind: 'fader', tech: 'magnetic', orientation: 'horizontal', travel: 45 });
    expect(l.w).toBeGreaterThanOrEqual(110);
    expect(l.w).toBeLessThanOrEqual(130);
    expect(l.provides).toEqual(['mix.crossfader']);
    // the exact travel is ignored unless the preset is 'custom'
    expect(run('crossfader', { travelMm: 30 }).primitives.find((p) => p.id === 'xfader')).toMatchObject({ travel: 45 });
    expect(run('crossfader', { travel: 'custom', travelMm: 30 }).primitives.find((p) => p.id === 'xfader')).toMatchObject({ travel: 30 });
  });

  it('master: provides follow the toggles', () => {
    expect(run('master').provides).toEqual(expect.arrayContaining(['mix.masterLevel', 'mix.boothLevel', 'mix.headphoneLevel', 'mix.headphoneMix', 'mix.masterMeter']));
    const bare = run('master', { booth: false, phonesMix: false, meter: false });
    expect(bare.provides.sort()).toEqual(['mix.headphoneLevel', 'mix.masterLevel']);
    expect(ids(bare)).not.toContain('booth');
  });

  it('browse: 4 load buttons emit load-1..load-4 in club order', () => {
    const l = run('browse', { loads: '4' });
    const loads = l.primitives.filter((p) => p.id.startsWith('load-')).sort((a, b) => a.x - b.x).map((p) => p.role);
    expect(loads).toEqual(['load-3', 'load-1', 'load-2', 'load-4']);
    expect(l.provides).toEqual(expect.arrayContaining(['browse.encoder', 'browse.load', 'browse.view']));
    expect(run('browse', { loads: '0' }).provides).not.toContain('browse.load');
    // deck order survives mirroring
    const m = run('browse', { loads: '2' }, { base: 'controller', mirrored: true });
    expect(m.primitives.find((p) => p.id === 'load-1')!.x).toBeLessThan(m.primitives.find((p) => p.id === 'load-2')!.x);
  });

  it('fx unit: each style provides the right capabilities', () => {
    expect(run('fx-unit').provides).toEqual(expect.arrayContaining(['fx.unit', 'fx.beatFx']));
    expect(run('fx-unit', { variant: 'paddles' }).provides).toEqual(expect.arrayContaining(['fx.unit', 'fx.paddle']));
    expect(run('fx-unit', { variant: 'touch' }).provides).toEqual(expect.arrayContaining(['fx.unit', 'display.touch']));
    expect(run('fx-unit', { variant: 'paddles', paddles: '2' }).primitives.filter((p) => p.role === 'fx-paddle')).toHaveLength(2);
    expect(run('fx-unit', { variant: 'knobs' }).primitives.filter((p) => p.kind === 'knob')).toHaveLength(3);
  });

  it('main display: 16:10 active area from the diagonal', () => {
    const s = run('main-display', { size: '10.1' }).primitives[0];
    if (s.kind !== 'screen') throw new Error('expected a screen');
    expect(Math.hypot(s.w, s.h) / 25.4).toBeCloseTo(10.1, 1);
    expect(s.w / s.h).toBeCloseTo(1.6, 1);
    expect(run('main-display', { touch: false }).provides).toEqual(['display.main']);
  });

  it('singles: deck jobs provide the matching deck capability', () => {
    const cases: Array<[string, string, Capability[]]> = [
      ['single-button', 'play', ['deck.play']], ['single-button', 'cue', ['deck.cue']], ['single-button', 'sync', ['deck.sync']],
      ['single-button', 'shift', ['deck.shift']], ['single-button', 'loop', ['deck.loop']], ['single-button', 'slip', ['deck.slip']],
      ['single-button', 'censor', ['deck.censor']], ['single-button', 'load', ['deck.load', 'browse.load']],
      ['single-pad', 'hotcue', ['deck.hotcues', 'deck.pads']], ['single-pad', 'sampler', ['deck.sampler']], ['single-pad', 'stem', ['deck.stems']],
      ['single-encoder', 'loop', ['deck.loop']], ['single-encoder', 'beatjump', ['deck.beatjump']],
      ['single-fader', 'tempo', ['deck.tempo']],
      ['single-strip', 'needle', ['deck.needleSearch']], ['single-strip', 'pitch-bend', ['deck.pitchBend']],
    ];
    for (const [type, fn, caps] of cases) expect(run(type, { function: fn }).provides, `${type} ${fn}`).toEqual(caps);
    expect(run('single-button', { function: 'play' }).primitives[0]).toMatchObject({ role: 'play', icon: 'play-pause' });
  });

  it('singles: channel jobs provide the per-channel capability', () => {
    const cases: Array<[string, string, Capability[]]> = [
      ['single-fader', 'channel', ['mix.channelFader']], ['single-knob', 'trim', ['mix.trim']],
      ['single-knob', 'eq-hi', ['mix.eq']], ['single-knob', 'eq-mid', ['mix.eq']], ['single-knob', 'eq-low', ['mix.eq']],
      ['single-knob', 'filter', ['mix.filter', 'fx.colorFx']], ['single-button', 'headphone-cue', ['mix.cue']],
      ['single-meter', 'channel', ['mix.meter']], ['single-switch', 'xfader-assign', ['mix.crossfaderAssign']],
    ];
    for (const [type, fn, caps] of cases) expect(run(type, { function: fn }).provides, `${type} ${fn}`).toEqual(caps);
    for (const def of mixerModules.filter((m) => m.category === 'single')) expect(run(def.type, { function: 'custom' }).provides).toEqual([]);
  });

  it('resolveBuild: a lone play button assigned to deck 2 gives deck 2 its play capability', () => {
    loadCatalog();
    const place = (id: string, type: string, params: Params, where: { deck?: number; channel?: number } = {}): PlacedModule =>
      ({ id, type, x: 0, y: 0, rot: 0, params, ...where });
    const b = emptyBuild('controller');
    b.modules = [
      place('play-2', 'single-button', { function: 'play' }, { deck: 2 }),
      place('cue-1', 'single-button', { function: 'cue' }),
      place('fader-3', 'single-fader', { function: 'channel' }, { channel: 3 }),
      place('master', 'single-knob', { function: 'master' }, { deck: 2, channel: 3 }),
    ];
    const r = resolveBuild(b);
    expect(r.deckCaps[2]?.has('deck.play')).toBe(true);
    expect(r.deckCaps[1]?.has('deck.play') ?? false).toBe(false);
    expect(r.deckCaps[1]?.has('deck.cue')).toBe(true);
    expect(r.channelCaps[3]?.has('mix.channelFader')).toBe(true);
    expect(r.globalCaps.has('mix.masterLevel')).toBe(true);
    expect(r.globalCaps.has('deck.play')).toBe(false);
    expect(r.decks).toEqual([1, 2]);
    expect(r.channels).toEqual([3]);
  });

  it('singles: global jobs keep their global capabilities', () => {
    expect(run('single-fader', { function: 'xfader' }).provides).toEqual(['mix.crossfader']);
    expect(run('single-encoder', { function: 'browse' }).provides).toEqual(['browse.encoder']);
    expect(run('single-knob', { function: 'master' }).provides).toEqual(['mix.masterLevel']);
    expect(run('single-meter').provides).toEqual(['mix.masterMeter']);
    expect(run('single-button', { legend: 'drop it' }).primitives[0].legend).toBe('DROP IT');
    for (const def of mixerModules.filter((m) => m.category === 'single')) {
      expect(def.unique).toBe(false);
      expect(def.scope).toBe('global');
      expect(def.params.some((p) => p.key === 'function')).toBe(true);
      expect(def.params.some((p) => p.key === 'legend')).toBe(true);
    }
  });
});
