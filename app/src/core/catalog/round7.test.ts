/**
 * Round 7: every new option resolves inside its footprint at every spacing, role banks give their capabilities to
 * the right channels, no part outgrows the largest body, and the defaults (so the templates) did not move.
 */
import { beforeAll, describe, expect, it } from 'vitest';
import { SIZE_LIMITS, emptyBuild } from '../defaults';
import { priceBuild, pricePrimitive } from '../pricing/engine';
import { partPrice } from '../pricing/partPrice';
import { allModuleDefs, getModuleDef } from '../registry';
import { fillParams, resolveBuild, resolveModule } from '../resolve';
import { validate } from '../rules';
import { TEMPLATES, buildFromTemplate } from '../templates';
import type { Build, ModuleLayout, Params, PlacedModule } from '../types';
import { fitCells } from './extra/banks';
import { loadCatalog } from './index';
import { PART_MAX_D, PART_MAX_W, SPACINGS } from './spacing';
import { layoutProblems, paramSweep } from './testkit';

beforeAll(() => loadCatalog());

const lay = (type: string, params: Params = {}, channel = 1): ModuleLayout => {
  const def = getModuleDef(type)!;
  return def.layout(fillParams(def, params), { base: 'controller', deck: 1, channel });
};

/** the round 7 options, one or two at a time on top of the defaults */
const NEW: Array<[string, Params]> = [
  ['jog', { rim: 'strobe', slipmat: 'grey', platterColor: '#101014', center: 'screen-round', motorized: true, size: '7in' }],
  ['jog', { rim: 'ribbed', center: 'screen-round' }],
  ['jog', { rim: 'dimpled', slipmat: 'custom', slipmatColor: '#aa0000', size: 'mini' }],
  ['pads', { led: 'rainbow', modeRow: '4', modeStyle: 'backlit' }],
  ['pads', { modeRow: '8', grid: '2x2', padSize: 'mini' }],
  ['pads', { modeRow: '2', grid: '1x8' }],
  ['pads', { padShape: 'wide', rowGap: 8, gap: 2, grid: 'custom', rows: 8, cols: 16 }],
  ['pads', { padShape: 'wide', grid: '4x8', padSize: 'custom', padMm: 15, modeRow: '5' }],
  ['transport', { style: 'square-stack' }],
  ['transport', { style: 'square-stack', shift: true, scale: 45 }],
  ['transport', { style: 'single-start' }],
  ['transport', { style: 'compact', scale: 45, shift: true }],
  ['knob-bank', { role: 'eq', rows: 4, cols: 4, legends: 'jobs', tickRing: true, pointer: '#ffffff' }],
  ['knob-bank', { role: 'filter', rows: 1, cols: 4, firstChannel: 3, legends: 'custom', legendText: 'A,B,C,D' }],
  ['knob-bank', { role: 'eq', rows: 6, cols: 8, eqRows: 'gain,hi,himid,lowmid,low,filter', rowGap: 4, size: 'mini', gap: 3 }],
  ['encoder-bank', { role: 'fx', ring: 'blue', cols: 4, legends: 'jobs' }],
  ['encoder-bank', { ring: 'rgb', ringColor: '#ff00aa', rows: 2 }],
  ['fader-bank', { role: 'channel-faders', count: 4, buttons: 'below', legends: 'jobs' }],
  ['fader-bank', { role: 'channel-faders', count: 4, buttons: 'above', legends: 'jobs', orientation: 'horizontal' }],
  ['button-grid', { legends: 'custom', legendText: 'A,B,C' }],
  ['channel-strip', { level: 'none', sends: '2', secondKnob: 'colour', cueStyle: 'ab' }],
  ['channel-strip', { knobSize: 'pocket', width: '28', travel: 'custom', travelMm: 20, sends: '1', tickRing: true }],
  ['channel-strip', { knobSize: 'large', eq: 'isolator', level: 'rotary', secondKnob: 'fx', cueStyle: 'ab', width: 'custom', widthMm: 18 }],
  ['single-button', { style: 'backlit', size: 'big-square', glow: '#2bff6a' }],
  ['single-button', { size: 'mini' }],
  ['single-knob', { tickRing: true, pointer: '#ffd400', size: '11' }],
  ['single-encoder', { ring: 'white' }],
  ['single-switch', { style: 'joystick', scale: 60 }],
  ['single-switch', { style: 'lever' }],
  ['single-screen', { frame: 'thin', shape: 'round' }],
  ['single-meter', { style: 'needle', stereo: true }],
  ['text-display', { lines: '2', width: '80', shows: 'deck' }],
  ['fx-paddles', { display: true, depth: true, size: 'large', gap: 120 }],
  ['fx-paddles', { count: '1', size: 'small', display: true }],
  ['media-slot', { media: 'sd', count: '2' }],
  ['headphones', { split: true, knobSize: 'pocket' }],
  ['headphones', { layout: 'column', mix: false }],
  ['mic', { layout: 'row', knobSize: 'pocket', mics: '2' }],
  ['tonearm', { length: '150', heightRing: false }],
  // asked for by the flagship author at 22:43
  ['pads', { modeRow: '4', modeRowGap: 27, modeRowHeight: 10, displayStrip: true, padShape: 'wide-4-3', padSize: 'custom', padMm: 21, led: 'rainbow' }],
  ['pads', { modeRow: '8', displayStrip: true, grid: '2x2', padSize: 'mini' }],
  ['transport', { style: 'square-stack', keyGap: 10.5, bigKeyGap: 14.5 }],
  ['knob-bank', { role: 'eq', rows: 4, cols: 4, size: 'custom', knobMm: 10, gap: 26, rowGap: 16, rowColors: '#8a8a90,#f2f2f2,#f2f2f2,#f2f2f2', tickRing: true }],
  ['encoder-bank', { rows: 2, cols: 4, rowGap: 30, ring: 'blue' }],
  ['fader-bank', { role: 'channel-faders', count: 4, buttons: 'above', buttonGap: 13, pitch: 46, travel: '45' }],
  ['button-grid', { style: 'backlit', rows: 1, cols: 4, keyW: 28, keyH: 10, gap: 5, color: '#3b9dff' }],
  ['button-grid', { style: 'hard', rows: 3, cols: 2, keyW: 12.5, keyH: 6.5, rowGap: 9, legends: 'custom', legendText: 'A,B,C,D,E,F' }],
  ['master', { knobSize: 'pocket', layout: 'row' }],
  ['hotcues', { size: 'mini' }],
];

describe('round 7 options', () => {
  it.each(NEW)('%s %j resolves inside its footprint at every spacing', (type, params) => {
    for (const spacing of SPACINGS) {
      const l = lay(type, { ...params, spacing });
      expect(layoutProblems(l, `${type} ${spacing}`)).toEqual([]);
      expect(l.w).toBeLessThanOrEqual(PART_MAX_W);
      expect(l.d).toBeLessThanOrEqual(PART_MAX_D);
      for (const p of l.primitives) expect(Number.isFinite(p.x) && Number.isFinite(p.y)).toBe(true);
    }
  });

  it('every part, every option, every spacing: inside its footprint, and never larger than the largest body (R4-11)', () => {
    expect([PART_MAX_W, PART_MAX_D]).toEqual([SIZE_LIMITS.width[1], SIZE_LIMITS.depth[1]]);
    const problems: string[] = [];
    for (const def of allModuleDefs()) for (const params of paramSweep(def)) for (const spacing of SPACINGS) {
      const l = def.layout({ ...params, spacing }, { base: 'controller', deck: 1, channel: 1 });
      problems.push(...layoutProblems(l, `${def.type} ${spacing} ${JSON.stringify(params)}`));
      if (l.w > PART_MAX_W || l.d > PART_MAX_D) problems.push(`${def.type} ${spacing}: ${l.w} x ${l.d} is larger than the body limits`);
    }
    expect(problems).toEqual([]);
  });

  it('bank maximums are clamped together with spacing so the part fits the largest body', () => {
    const extremes: Array<[string, Params]> = [
      ['knob-bank', { rows: 8, cols: 16, size: 'custom', knobMm: 55, gap: 40, rowGap: 40, legends: 'numbers', title: 'BIG' }],
      ['knob-bank', { rows: 8, cols: 16, size: 'xl', gap: 40 }],
      ['encoder-bank', { rows: 8, cols: 16, size: 'custom', knobMm: 60, gap: 40, legends: 'numbers' }],
      ['fader-bank', { count: 16, pitch: 60, orientation: 'horizontal', travel: 'custom', travelMm: 125, scale: true, buttons: 'below' }],
      ['fader-bank', { count: 16, pitch: 60, travel: '100', buttons: 'above', legends: 'numbers' }],
      ['button-grid', { rows: 8, cols: 16, size: 'custom', sizeMm: 40, gap: 20, style: 'rubber', shape: 'wide' }],
      ['pads', { grid: 'custom', rows: 8, cols: 16, padSize: 'custom', padMm: 40, gap: 10, rowGap: 14, padShape: 'wide', modes: '8' }],
    ];
    for (const [type, params] of extremes) for (const spacing of SPACINGS) {
      const l = lay(type, { ...params, spacing });
      expect(l.w, `${type} ${spacing} width`).toBeLessThanOrEqual(PART_MAX_W);
      expect(l.d, `${type} ${spacing} depth`).toBeLessThanOrEqual(PART_MAX_D);
      expect(layoutProblems(l, `${type} ${spacing}`)).toEqual([]);
    }
    // the gap gives way before the count does
    expect(fitCells(16, 55, 40, 1600, 2)).toEqual({ n: 16, gap: 40 });
    expect(fitCells(8, 55, 40, 700, 2).n).toBe(8);
    expect(fitCells(8, 55, 40, 700, 2).gap).toBeLessThan(40);
    expect(fitCells(8, 100, 40, 700, 2).n).toBeLessThan(8);
  });

  it('jog: a motorized platter keeps its vinyl top while colour, rim, slipmat and the round screen vary', () => {
    const jog = lay('jog', { motorized: true, size: '7in', top: 'acrylic', rim: 'strobe', slipmat: 'grey', platterColor: '#1a1a1e', center: 'screen-round' });
    const wheel = jog.primitives.find((p) => p.kind === 'jog')!;
    expect(wheel).toMatchObject({ top: 'vinyl', motorized: true, rim: 'strobe', slipmat: '#8a8d93', platterColor: '#1a1a1e', center: 'screen-round' });
    expect(jog.provides).toContain('deck.display');
    // defaults set none of the new fields
    const plain = lay('jog').primitives.find((p) => p.kind === 'jog')!;
    expect('rim' in plain || 'slipmat' in plain || 'platterColor' in plain).toBe(false);
    expect(pricePrimitive(wheel)).toBeGreaterThan(pricePrimitive({ ...wheel, rim: undefined, slipmat: undefined, center: 'none' } as typeof wheel));
  });

  it('pads: rainbow gives every pad its own colour, the mode row has 2 to 8 keys, wide pads are w x h', () => {
    const rainbow = lay('pads', { led: 'rainbow' }).primitives.filter((p) => p.kind === 'pad');
    expect(new Set(rainbow.map((p) => (p.kind === 'pad' ? p.color : ''))).size).toBe(8);
    for (let n = 2; n <= 8; n++) {
      const keys = lay('pads', { modeRow: String(n) }).primitives.filter((p) => p.kind === 'button');
      expect(keys).toHaveLength(n);
      expect(new Set(keys.map((k) => k.y)).size).toBe(1);
    }
    const wide = lay('pads', { padShape: 'wide', padSize: 'small' }).primitives.find((p) => p.kind === 'pad')!;
    expect(wide).toMatchObject({ w: 33, h: 22, size: 33 });
    const grid = lay('pads', { grid: 'custom', rows: 8, cols: 16 }).primitives.filter((p) => p.kind === 'pad');
    expect(grid).toHaveLength(128);
    const gapped = lay('pads', { rowGap: 12, gap: 2 }).primitives.filter((p) => p.kind === 'pad');
    expect(gapped[4].y - gapped[0].y).toBe(26 + 12);
    expect(gapped[1].x - gapped[0].x).toBe(26 + 2);
  });

  it('transport: the square stack is SYNC, CUE and a big square START/STOP in one column; single-start is one key', () => {
    const stack = lay('transport', { style: 'square-stack' });
    const ids = [...stack.primitives].sort((a, b) => a.y - b.y).map((p) => p.id);
    expect(ids).toEqual(['sync', 'cue', 'play']);
    expect(new Set(stack.primitives.map((p) => p.x)).size).toBe(1);
    const play = stack.primitives.find((p) => p.id === 'play')!;
    expect(play).toMatchObject({ kind: 'button', style: 'backlit', size: 'large', w: 34, h: 34 });
    expect(stack.provides).toEqual(expect.arrayContaining(['deck.play', 'deck.cue', 'deck.sync']));
    const lone = lay('transport', { style: 'single-start' });
    expect(lone.primitives.map((p) => p.id)).toEqual(['play']);
    expect(lone.provides).toEqual(['deck.play']);
  });

  it('small gear: the pocket options reach 10 mm keys, 12 mm knobs, 20 mm faders, 60 mm jogs and 15 mm pads', () => {
    const key = lay('transport', { style: 'compact', scale: 45 }).primitives.find((p) => p.id === 'play')!;
    expect(key.kind === 'button' && key.w).toBeLessThanOrEqual(10);
    expect(lay('single-button', { size: 'mini' }).primitives[0]).toMatchObject({ w: 10, h: 10 });
    const strip = lay('channel-strip', { knobSize: 'pocket', width: '28', travel: 'custom', travelMm: 20 });
    expect(Math.max(...strip.primitives.filter((p) => p.kind === 'knob').map((p) => (p.kind === 'knob' ? p.diameter : 0)))).toBeLessThanOrEqual(14);
    expect(strip.primitives.find((p) => p.kind === 'fader')).toMatchObject({ travel: 20 });
    expect(strip.w).toBeLessThanOrEqual(28);
    expect(lay('jog', { size: 'mini' }).primitives[0]).toMatchObject({ diameter: 60 });
    expect(lay('pads', { padSize: 'mini' }).primitives[0]).toMatchObject({ size: 15 });
    // a pocket two-channel mixer strip is a fraction of the club one
    const tight = lay('channel-strip', { knobSize: 'pocket', width: '28', travel: 'custom', travelMm: 20, spacing: 'tight' });
    expect(tight.w * tight.d).toBeLessThan(lay('channel-strip').w * lay('channel-strip').d * 0.4);
  });

  it('the flagship requests: exact pitches, a display strip, backlit keys that glow', () => {
    const pads = lay('pads', { modeRow: '4', modeRowGap: 27, modeRowHeight: 10, displayStrip: true, padShape: 'wide-4-3', padSize: 'custom', padMm: 21 });
    const pad = pads.primitives.find((p) => p.kind === 'pad')!;
    const key = pads.primitives.find((p) => p.id === 'pad-mode-1')!;
    expect(pad).toMatchObject({ w: 28, h: 21 });
    expect(key).toMatchObject({ h: 10 });
    expect(pad.y - 10.5 - (key.y + 5)).toBeCloseTo(27, 6);
    expect(pads.primitives.find((p) => p.id === 'mode-display')).toMatchObject({ kind: 'screen', content: 'text' });
    const stack = lay('transport', { style: 'square-stack', keyGap: 10.5, bigKeyGap: 14.5 }).primitives;
    const at = (id: string) => stack.find((p) => p.id === id)!;
    expect(at('cue').y - at('sync').y).toBeCloseTo(13 + 10.5, 6);
    expect(at('play').y - at('cue').y).toBeCloseTo(6.5 + 14.5 + 17, 6);
    const grid = lay('knob-bank', { rows: 4, cols: 4, size: 'custom', knobMm: 10, gap: 26.2, rowGap: 16, rowColors: '#8a8a90,#f2f2f2' }).primitives;
    expect(grid[1].x - grid[0].x).toBeCloseTo(36.2, 6);
    expect(grid[4].y - grid[0].y).toBeCloseTo(26, 6);
    expect([grid[0], grid[4], grid[8]].map((k) => (k.kind === 'knob' ? k.color : ''))).toEqual(['#8a8a90', '#f2f2f2', undefined]);
    const fb = lay('fader-bank', { buttons: 'above', buttonGap: 13, count: 2 }).primitives;
    expect(fb[0].y - fb[1].y).toBeCloseTo(39 + 13 + 5, 6);
    // every backlit key is lit, or the scene draws it dark
    for (const [type, params] of [['single-button', { style: 'backlit' }], ['button-grid', { style: 'backlit' }], ['pads', { modeRow: '4', modeStyle: 'backlit' }]] as Array<[string, Params]>) {
      const keys = lay(type, params).primitives.filter((p) => p.kind === 'button' && p.style === 'backlit');
      expect(keys.length, type).toBeGreaterThan(0);
      for (const k of keys) expect(k.kind === 'button' && k.lit === true && Boolean(k.glow), `${type} ${k.id}`).toBe(true);
    }
    expect(lay('button-grid', { style: 'hard', keyW: 28, keyH: 10 }).primitives[0]).toMatchObject({ w: 28, h: 10 });
    expect(lay('button-grid', { style: 'backlit', rows: 1, cols: 3, color: '#ffffff', keyColors: '#3b9dff,,#2bff6a' }).primitives.map((k) => (k.kind === 'button' ? k.glow : ''))).toEqual(['#3b9dff', '#ffffff', '#2bff6a']);
  });

  it('front-face parts declare their faces; everything else is top only', () => {
    const fronts = allModuleDefs().filter((d) => d.faces?.includes('front')).map((d) => d.type).sort();
    expect(fronts).toEqual(['headphones', 'media-slot', 'mic', 'single-button', 'single-knob', 'single-switch', 'socket', 'text-display']);
    expect(getModuleDef('media-slot')!.faces).toContain('rear');
    // a front-lip row is low enough for a 40 mm wall
    for (const [type, params] of [['mic', { layout: 'row' }], ['headphones', {}], ['single-knob', {}], ['single-switch', {}], ['single-button', {}]] as Array<[string, Params]>) {
      expect(lay(type, { ...params, spacing: 'tight' }).d, type).toBeLessThanOrEqual(36);
    }
  });
});

describe('role banks', () => {
  it('an EQ knob bank gives trim and EQ to one channel per column, from firstChannel', () => {
    const eq = lay('knob-bank', { role: 'eq', rows: 4, cols: 4, legends: 'jobs' });
    expect(eq.providesFor).toEqual([1, 2, 3, 4].map((channel) => ({ channel, caps: ['mix.trim', 'mix.eq'] })));
    expect(eq.provides).toEqual(expect.arrayContaining(['ctl.knobs', 'mix.trim', 'mix.eq']));
    expect(eq.primitives.filter((p) => p.kind === 'knob').slice(0, 4).map((p) => p.role)).toEqual(['trim', 'trim', 'trim', 'trim']);
    expect(eq.primitives.filter((p) => p.kind === 'knob').map((p) => p.legend).filter((_, i) => i % 4 === 0)).toEqual(['TRIM', 'HIGH', 'MID', 'LOW']);
    const from3 = lay('knob-bank', { role: 'eq', rows: 3, cols: 2, firstChannel: 3, eqRows: 'high,mid,low' });
    expect(from3.providesFor).toEqual([{ channel: 3, caps: ['mix.eq'] }, { channel: 4, caps: ['mix.eq'] }]);
    // a bank that starts on channel 3 gives channel 1 nothing
    expect(from3.provides).toEqual(['ctl.knobs']);
    expect(lay('knob-bank').providesFor).toBeUndefined();
    expect(lay('knob-bank').provides).toEqual(['ctl.knobs']);
  });

  it('filter, fx and channel-fader jobs provide what the matching channel strip parts would', () => {
    expect(lay('encoder-bank', { role: 'filter', cols: 4 }).providesFor).toEqual([1, 2, 3, 4].map((channel) => ({ channel, caps: ['mix.filter'] })));
    expect(lay('encoder-bank', { role: 'filter', cols: 4 }).provides).toEqual(expect.arrayContaining(['fx.colorFx', 'mix.filter']));
    expect(lay('knob-bank', { role: 'fx' }).provides).toContain('fx.unit');
    const faders = lay('fader-bank', { role: 'channel-faders', count: 4, buttons: 'below' });
    expect(faders.providesFor).toEqual([1, 2, 3, 4].map((channel) => ({ channel, caps: ['mix.channelFader', 'mix.cue'] })));
    expect(faders.primitives.filter((p) => p.kind === 'fader').every((p) => p.role === 'channel-fader')).toBe(true);
  });

  /** place parts left to right, top aligned, on a body that holds them */
  function mixerOf(parts: Array<{ type: string; params?: Params; channel?: number }>): Build {
    const b = emptyBuild('mixer');
    let x = 12; let depth = 0;
    const modules: PlacedModule[] = parts.map((part, i) => {
      const placed: PlacedModule = { id: `m${i}`, type: part.type, x, y: 12, rot: 0, params: part.params ?? {}, channel: part.channel };
      const rm = resolveModule(placed, getModuleDef(part.type)!, b);
      x += Math.ceil(rm.bounds.w) + 6; depth = Math.max(depth, rm.bounds.h);
      return placed;
    });
    return { ...b, chassis: { ...b.chassis, width: x + 12, depth: Math.ceil(depth) + 24 }, modules };
  }

  it('a mixer built from an EQ knob bank, a channel-fader bank, a crossfader and a master section has no errors', () => {
    const banks = mixerOf([
      { type: 'knob-bank', params: { role: 'eq', rows: 4, cols: 4, legends: 'jobs' } },
      { type: 'fader-bank', params: { role: 'channel-faders', count: 4, buttons: 'below', tech: 'conductive-plastic' } },
      { type: 'crossfader' },
      { type: 'master' },
    ]);
    const r = resolveBuild(banks);
    const v = validate(r);
    expect(v.issues.filter((i) => i.severity === 'error').map((i) => `${i.ruleId}: ${i.title}`)).toEqual([]);
    expect(v.errors).toBe(0);
  });

  // resolveBuild (core/resolve.ts) has to add ModuleLayout.providesFor to each channel's set. Until it does, a role bank
  // only reaches the channel it is assigned to, and this comparison cannot run.
  const routed = (): boolean => resolveBuild(mixerOf([{ type: 'knob-bank', params: { role: 'eq', rows: 4, cols: 4 } }])).channels.length === 4;
  it('with providesFor routed by resolveBuild, the banks satisfy the same channel rules as four channel strips', () => {
    expect(routed()).toBe(true);
    const banks = mixerOf([
      { type: 'knob-bank', params: { role: 'eq', rows: 4, cols: 4, legends: 'jobs' } },
      { type: 'fader-bank', params: { role: 'channel-faders', count: 4, buttons: 'below', tech: 'conductive-plastic' } },
      { type: 'crossfader' },
      { type: 'master' },
    ]);
    const r = resolveBuild(banks);
    // the same capabilities, channel by channel, as four channel strips give
    expect(r.channels).toEqual([1, 2, 3, 4]);
    const strips = resolveBuild(mixerOf([1, 2, 3, 4].map((channel) => ({ type: 'channel-strip', channel, params: { filter: false, meter: 'none' } }))));
    for (const ch of [1, 2, 3, 4]) expect([...r.channelCaps[ch]].sort()).toEqual([...strips.channelCaps[ch]].sort());
    // and the checks that look at channels agree: nothing the strips pass is an error or a warning for the banks
    const loud = (b: Build): string[] => validate(resolveBuild(b)).issues.filter((i) => i.severity !== 'info').map((i) => i.ruleId).filter((id) => /mix|channel|eq|trim|cue/.test(id)).sort();
    expect(loud(banks)).toEqual(loud(mixerOf([
      ...[1, 2, 3, 4].map((channel) => ({ type: 'channel-strip', channel, params: { filter: false, meter: 'none' } })), { type: 'crossfader' }, { type: 'master' },
    ])));
  });
});

describe('prices', () => {
  /** parts and assembly to the cent, and the rounded total, before round 7 (measured on the review 4 tree) */
  const BEFORE: Record<string, [number, number, number]> = {
    'ctl-essentials': [960, 444.02, 75.9], 'ctl-performance': [1760, 855.74, 96.6], 'ctl-battle': [1710, 850, 76.2], // round 12: taller bodies, end caps and panels are priced; round 13: motorized platters +$80 a deck (was 150)
    'ctl-pocket': [570, 244.88, 63.9], 'ply-club': [1110, 540.88, 59.2], 'ply-compact': [810, 380.17, 55],
    // R5-7 (round 9): mix-battle 10 mm wider so its back sockets fit (was 890, 428.87)
    'mix-club': [900, 427.85, 60.5], 'mix-battle': [750, 352.59, 54.5] /* round 13: magnetic line faders priced as line faders */, 'mix-rotary': [710, 329.72, 52.7],
    'tt-direct': [1350, 679.7, 52] /* round 13: motor adder 80 */, 'add-pads': [360, 141.6, 52.4],
  };
  it.each(Object.entries(BEFORE))('template %s keeps its exact price', (id, [total, parts, assembly]) => {
    const info = TEMPLATES.find((t) => t.id === id)!;
    const p = priceBuild(resolveBuild(buildFromTemplate(info.base, id)));
    expect([p.total, p.parts, p.assembly]).toEqual([total, parts, assembly]);
  });

  it('every part and every option has a real, finite, positive price', () => {
    for (const def of allModuleDefs()) {
      expect(partPrice(def.type), def.type).toBeGreaterThanOrEqual(5);
      for (const params of paramSweep(def)) {
        const l = def.layout(params, { base: 'controller', deck: 1, channel: 1 });
        for (const prim of l.primitives) {
          const cost = pricePrimitive(prim);
          expect(Number.isFinite(cost) && cost >= 0, `${def.type} ${prim.id}`).toBe(true);
          if (prim.kind !== 'label') expect(cost, `${def.type} ${prim.id} ${JSON.stringify(params)}`).toBeGreaterThan(0);
        }
      }
    }
    for (const [type, params] of NEW) expect(partPrice(type, params), type).toBeGreaterThanOrEqual(5);
  });

  it('the new looks cost more than the plain ones', () => {
    const cost = (type: string, params: Params): number => lay(type, params).primitives.reduce((s, p) => s + pricePrimitive(p), 0);
    expect(cost('jog', { center: 'screen-round' })).toBeGreaterThan(cost('jog', { center: 'lcd' }));
    expect(cost('jog', { rim: 'strobe' })).toBeGreaterThan(cost('jog', {}));
    expect(cost('jog', { slipmat: 'red' })).toBeGreaterThan(cost('jog', {}));
    expect(cost('encoder-bank', { ring: 'rgb' })).toBeGreaterThan(cost('encoder-bank', { ring: 'blue' }));
    expect(cost('encoder-bank', { ring: 'blue' })).toBeGreaterThan(cost('encoder-bank', {}));
    expect(cost('single-button', { style: 'backlit' })).toBeGreaterThan(cost('single-button', { style: 'hard' }));
    expect(cost('single-meter', { style: 'needle' })).toBeGreaterThan(cost('single-meter', {}));
    expect(cost('knob-bank', { tickRing: true })).toBe(cost('knob-bank', {}));
    expect(cost('transport', { style: 'square-stack' })).toBeGreaterThan(cost('transport', { style: 'compact' }));
  });

  it('a battery build is priced by its cells and weighs more', () => {
    const b = buildFromTemplate('addon');
    const usb = priceBuild(resolveBuild({ ...b, system: { ...b.system, power: 'usb-bus' } }));
    const bat = priceBuild(resolveBuild({ ...b, system: { ...b.system, power: 'battery' as never } }));
    expect(bat.lines.find((l) => l.id === 'electronics:power')).toMatchObject({ label: 'Rechargeable battery' });
    expect(bat.parts - usb.parts).toBeGreaterThanOrEqual(14 + 2 * 4.5);
    expect(bat.weightKg).toBeGreaterThan(usb.weightKg);
    for (const v of [bat.total, bat.parts, bat.weightKg, bat.powerW]) expect(Number.isFinite(v) && v >= 0).toBe(true);
  });
});
