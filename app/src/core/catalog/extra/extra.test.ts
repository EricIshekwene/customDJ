import { beforeAll, describe, expect, it } from 'vitest';
import { loadCatalog } from '..';
import { autoArrange } from '../../arrange';
import { priceBuild } from '../../pricing/engine';
import { allModuleDefs, getModuleDef } from '../../registry';
import { fillParams, resolveBuild } from '../../resolve';
import { validate } from '../../rules';
import { TEMPLATES, buildFromTemplate } from '../../templates';
import type { ModuleDef, Params } from '../../types';
import { checkModuleDef, layoutProblems } from '../testkit';
import { extraModules } from '.';

beforeAll(() => loadCatalog());

const lay = (def: ModuleDef, params: Params = {}) => def.layout(fillParams(def, params), { base: 'addon' });

describe('round 5 parts', () => {
  it('all seven are registered through the catalog', () => {
    for (const t of ['platter', 'tonearm', 'knob-bank', 'encoder-bank', 'fader-bank', 'button-grid', 'xy-pad']) expect(getModuleDef(t), t).toBeDefined();
    expect(extraModules).toHaveLength(12); // round 8 adds `socket`
  });

  for (const def of extraModules) {
    it(`${def.type}: every option keeps every control inside the footprint, with no overlap`, () => {
      expect(checkModuleDef(def)).toEqual([]);
      expect(def.name).not.toMatch(/—/);
      expect(def.blurb).not.toMatch(/—/);
    });
  }

  it('banks: every rows x columns size from 1 x 1 to 8 x 16 resolves to that many controls inside the footprint', () => {
    for (const type of ['knob-bank', 'encoder-bank', 'button-grid']) {
      const def = getModuleDef(type)!;
      for (const rows of [1, 2, 3, 5, 8]) for (const cols of [1, 2, 4, 8, 9, 16]) {
        for (const extra of [{}, { legends: 'numbers', title: 'Bank' }] as Params[]) {
          const l = lay(def, { rows, cols, ...extra });
          expect(l.primitives.filter((p) => p.kind !== 'label'), `${type} ${rows}x${cols}`).toHaveLength(rows * cols);
          expect(layoutProblems(l, `${type} ${rows}x${cols}`)).toEqual([]);
        }
      }
    }
  });

  it('button grid: every kind, size and shape fits, and pads come out as pad primitives', () => {
    const def = getModuleDef('button-grid')!;
    for (const style of ['pad', 'rubber', 'hard', 'tact', 'arcade']) for (const size of ['mini', 'small', 'medium', 'large', 'pad', 'big-pad']) for (const shape of ['square', 'wide', 'round', 'pill']) {
      const l = lay(def, { rows: 5, cols: 8, style, size, shape });
      expect(layoutProblems(l, `${style} ${size} ${shape}`)).toEqual([]);
      expect(l.primitives.every((p) => p.kind === (style === 'pad' ? 'pad' : 'button'))).toBe(true);
    }
    expect(lay(def, { rows: 5, cols: 8 }).primitives).toHaveLength(40);
  });

  it('fader bank: 1 to 16 faders at 30, 45, 60 and 100 mm, upright or sideways, with or without buttons', () => {
    const def = getModuleDef('fader-bank')!;
    for (const count of [1, 4, 8, 9, 16]) for (const travel of ['30', '45', '60', '100']) for (const orientation of ['vertical', 'horizontal']) for (const buttons of ['none', 'below', 'above']) {
      for (const scale of [false, true]) {
        const l = lay(def, { count, travel, orientation, buttons, scale, legends: 'numbers' });
        const faders = l.primitives.filter((p) => p.kind === 'fader');
        expect(faders).toHaveLength(count);
        expect(faders.every((f) => f.kind === 'fader' && f.travel === Number(travel))).toBe(true);
        expect(layoutProblems(l, `faders ${count} ${travel} ${orientation} ${buttons}`)).toEqual([]);
      }
    }
  });

  it('platter: 12, 10 and 7 inch, direct or belt, with every button set, is a record platter inside its footprint', () => {
    const def = getModuleDef('platter')!;
    const sizes: Record<string, number> = { '12in': 332, '10in': 280, '7in': 200 };
    for (const size of Object.keys(sizes)) for (const drive of ['direct', 'belt']) for (const buttons of ['start-33-45', 'start-33-45-78', 'start', 'none']) for (const startShape of ['rect', 'round']) {
      const l = lay(def, { size, drive, buttons, startShape });
      expect(layoutProblems(l, `platter ${size} ${drive} ${buttons} ${startShape}`)).toEqual([]);
      const jog = l.primitives.find((p) => p.kind === 'jog');
      expect(jog && jog.kind === 'jog' && jog.record && jog.diameter === sizes[size] && jog.drive === drive && jog.spindle === 7.2).toBe(true);
      expect(l.provides.includes('tt.startStop')).toBe(buttons !== 'none');
      expect(l.provides.includes('tt.speed')).toBe(buttons.includes('33'));
    }
    for (const diameter of [170, 175, 250, 340]) expect(layoutProblems(lay(def, { size: 'custom', diameter, buttons: 'start-33-45-78' }), `platter ${diameter}`)).toEqual([]);
    const plain = lay(def, { strobe: false, targetLight: false, adaptor: false, buttons: 'none' });
    expect(plain.primitives).toHaveLength(1);
  });

  it('tonearm: every shape and length reserves the room of the parked arm', () => {
    const def = getModuleDef('tonearm')!;
    for (const shape of ['s', 'straight', 'j']) for (const length of ['200', '230', '250']) {
      const l = lay(def, { shape, length });
      const arm = l.primitives[0];
      expect(arm.kind === 'tonearm' && arm.shape === shape && arm.length === Number(length)).toBe(true);
      expect(l.d).toBeGreaterThan(Number(length) + 60);
      expect(layoutProblems(l, `tonearm ${shape} ${length}`)).toEqual([]);
    }
  });

  it('xy pad: every size and surface', () => {
    const def = getModuleDef('xy-pad')!;
    for (const size of ['small', 'medium', 'large', 'wide']) for (const surface of ['none', 'grid', 'screen']) for (const hold of [false, true]) {
      const l = lay(def, { size, surface, hold });
      expect(layoutProblems(l, `xy ${size} ${surface}`)).toEqual([]);
      const pad = l.primitives[0];
      expect(pad.kind === 'xypad' && pad.surface === surface && (surface === 'grid') === (pad.ledCols !== undefined)).toBe(true);
    }
  });

  it('older parts take the sizes real gear uses', () => {
    const jog = getModuleDef('jog')!;
    for (const diameter of [30, 60, 90, 216, 240, 332]) {
      const l = jog.layout(fillParams(jog, { size: 'custom', diameter, slipButton: true, vinylButton: true, tensionAdjust: true }), { base: 'controller', deck: 1 });
      expect(l.primitives.find((p) => p.kind === 'jog')).toMatchObject({ diameter });
      expect(layoutProblems(l, `jog ${diameter}`)).toEqual([]);
    }
    const pads = getModuleDef('pads')!;
    for (const [grid, n] of [['4x4', 16], ['2x8', 16], ['1x8', 8], ['8x8', 64], ['4x8', 32], ['5x8', 40], ['2x5', 10]] as Array<[string, number]>) {
      const l = pads.layout(fillParams(pads, { grid, modes: 'none' }), { base: 'controller', deck: 1 });
      expect(l.primitives.filter((p) => p.kind === 'pad'), grid).toHaveLength(n);
      expect(layoutProblems(l, `pads ${grid}`)).toEqual([]);
    }
    const strip = getModuleDef('channel-strip')!;
    for (const eq of ['none', '2', '3', '4', 'isolator']) for (const level of ['fader', 'rotary']) for (const filter of [true, false]) {
      const l = strip.layout(fillParams(strip, { eq, level, filter }), { base: 'mixer', channel: 8 });
      expect(layoutProblems(l, `strip ${eq} ${level}`)).toEqual([]);
      expect(l.primitives.filter((p) => p.role?.startsWith('eq-'))).toHaveLength(eq === 'none' ? 0 : eq === 'isolator' ? 3 : Number(eq));
      expect(l.provides.includes('mix.eq')).toBe(eq !== 'none');
    }
    const tempo = getModuleDef('tempo')!;
    for (const travelMm of [30, 60, 100, 125]) expect(layoutProblems(tempo.layout(fillParams(tempo, { travel: 'custom', travelMm }), { base: 'turntable', deck: 1 }), `tempo ${travelMm}`)).toEqual([]);
  });

  it('every part in the catalog has a beginner name, a blurb and params with labels', () => {
    for (const def of allModuleDefs()) {
      expect(def.name.length, def.type).toBeGreaterThan(2);
      expect(def.blurb.length, def.type).toBeGreaterThan(20);
      for (const p of def.params) expect(p.label.length, `${def.type}.${p.key}`).toBeGreaterThan(0);
    }
  });
});

describe('the two new bases', () => {
  for (const base of ['turntable', 'addon'] as const) {
    it(`${base}: the default template is a complete build with no issues and a price`, () => {
      const b = buildFromTemplate(base);
      expect(b.base).toBe(base);
      const r = resolveBuild(b);
      expect(r.unknown).toEqual([]);
      const v = validate(r);
      expect(v.issues.filter((i) => i.severity !== 'info').map((i) => `${i.severity}: ${i.id}: ${i.title}`)).toEqual([]);
      expect(v.score).toBe(100);
      expect(v.done).toBe(v.total);
      expect(v.status.startsWith('Complete')).toBe(true);
      const p = priceBuild(r);
      expect(p.total).toBeGreaterThan(100);
      expect(Number.isFinite(p.weightKg) && Number.isFinite(p.powerW)).toBe(true);
      // arranging again changes nothing: the template is already in its arranged place
      expect(autoArrange(b).modules.map((m) => [m.x, m.y])).toEqual(b.modules.map((m) => [m.x, m.y]));
    });
  }

  it('turntable layout: platter left, tonearm to its right, pitch fader on the far right', () => {
    const b = buildFromTemplate('turntable');
    const x = (t: string): number => b.modules.find((m) => m.type === t)!.x;
    expect(x('platter')).toBeLessThan(x('tonearm'));
    expect(x('tonearm')).toBeLessThan(x('tempo'));
    // a real 12 inch deck is about 453 x 353 mm: ours must be the same class of size
    expect(b.chassis.width).toBeGreaterThan(420);
    expect(b.chassis.width).toBeLessThan(560);
    expect(b.chassis.depth).toBeLessThan(420);
  });

  it('a real size deck (453 x 353 mm) holds a 12 inch platter, a 9 inch arm and a 100 mm pitch fader side by side', () => {
    const b = buildFromTemplate('turntable');
    const r = resolveBuild(b);
    const w = (t: string): number => r.modules.find((m) => m.placed.type === t)!.bounds.w;
    const h = (t: string): number => r.modules.find((m) => m.placed.type === t)!.bounds.h;
    expect(w('platter') + w('tonearm') + w('tempo')).toBeLessThanOrEqual(453);
    const at: Record<string, [number, number]> = {
      platter: [0, 353 - h('platter')], tonearm: [w('platter'), 353 - h('tonearm') - 4], tempo: [w('platter') + w('tonearm'), 353 - h('tempo') - 4],
    };
    const real = { ...b, chassis: { ...b.chassis, width: 453, depth: 353 }, modules: b.modules.map((m) => ({ ...m, x: at[m.type][0], y: at[m.type][1] })) };
    const v = validate(resolveBuild(real));
    expect(v.issues.filter((i) => i.severity !== 'info').map((i) => `${i.id}: ${i.title}`)).toEqual([]);
  });

  it('each base has exactly one template of its own and the nine older ones are still there', () => {
    expect(TEMPLATES.filter((t) => t.base === 'turntable')).toHaveLength(1);
    expect(TEMPLATES.filter((t) => t.base === 'addon')).toHaveLength(1);
    expect(TEMPLATES).toHaveLength(11);
  });
});
