import { describe, expect, it } from 'vitest';
import { checkModuleDef } from '../testkit';
import type { LayoutContext, ModuleDef, ModuleLayout, Params } from '../../types';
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

  it('singles: global functions provide capabilities, deck functions only set the role', () => {
    const play = run('single-button', { function: 'play' });
    expect(play.provides).toEqual([]);
    expect(play.primitives[0]).toMatchObject({ role: 'play', icon: 'play-pause' });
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
