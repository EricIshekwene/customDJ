import { describe, expect, it } from 'vitest';
import { priceBuild } from './pricing/engine';
import { resolveBuild } from './resolve';
import { validate } from './rules';
import { TEMPLATES, buildFromTemplate } from './templates';

/** estimated weight each template should land in, kg, taken from comparable real gear */
const WEIGHT_RANGE: Record<string, [number, number]> = {
  'ctl-essentials': [3, 4.5],
  'ctl-performance': [6, 9],
  'ctl-battle': [9, 13],
  'ctl-pocket': [0.5, 2.5],
  'ply-club': [4.5, 6.5],
  'mix-club': [6, 9],
  'mix-battle': [4, 6],
  'mix-rotary': [4, 7],
};

describe('starting templates', () => {
  for (const t of TEMPLATES) {
    it(`${t.id} is a complete, valid build`, () => {
      const b = buildFromTemplate(t.base, t.id);
      const r = resolveBuild(b);
      expect(r.unknown).toEqual([]);
      const v = validate(r);
      const bad = v.issues.filter((i) => i.severity !== 'info').map((i) => `${i.severity}: ${i.id}: ${i.title}`);
      expect(bad).toEqual([]);
      expect(v.buildable).toBe(true);
      expect(v.score).toBe(100);
      const p = priceBuild(r);
      expect(p.total).toBeGreaterThan(100);
      console.log(`${t.id}: ${b.chassis.width}x${b.chassis.depth}mm $${p.total} ${p.weightKg.toFixed(1)}kg ${p.powerW.toFixed(1)}W info=[${v.issues.map((i) => i.id).join(', ')}]`);
    });
  }

  for (const [id, [min, max]] of Object.entries(WEIGHT_RANGE)) {
    it(`${id} weighs about what comparable real gear weighs (${min} to ${max} kg)`, () => {
      const info = TEMPLATES.find((t) => t.id === id);
      expect(info, id).toBeDefined();
      const kg = priceBuild(resolveBuild(buildFromTemplate(info!.base, id))).weightKg;
      expect(kg, `${id} weight`).toBeGreaterThanOrEqual(min);
      expect(kg, `${id} weight`).toBeLessThanOrEqual(max);
    });
  }

  it('the pocket template is genuinely small', () => {
    const pocket = buildFromTemplate('controller', 'ctl-pocket');
    const essentials = buildFromTemplate('controller', 'ctl-essentials');
    expect(pocket.chassis.width).toBeLessThan(480);
    expect(pocket.chassis.depth).toBeLessThan(300);
    expect(pocket.chassis.width).toBeLessThan(essentials.chassis.width);
  });

  it('the mixers and the battle controller have a steel body', () => {
    for (const id of ['mix-club', 'mix-battle', 'mix-rotary', 'ctl-battle']) {
      const info = TEMPLATES.find((t) => t.id === id)!;
      expect(buildFromTemplate(info.base, id).chassis.material, id).toBe('steel');
    }
  });

  it('no template name uses a slash', () => {
    for (const t of TEMPLATES) expect(t.name).not.toContain('/');
  });
});

describe('one-to-one body fields', () => {
  it('default to off on every base, so old builds and the templates look as before', async () => {
    const { bodyShape, defaultChassis } = await import('./defaults');
    for (const base of ['controller', 'player', 'mixer', 'turntable', 'addon'] as const) {
      const s = bodyShape(defaultChassis(base));
      expect([s.rearRise, s.rearRiseDepth, s.trayInset, s.trayColor, s.raised, s.twoTone]).toEqual([0, 0, 0, '', false, false]);
      expect([s.rearRiseShape, s.trayHeight, s.feetHeight]).toEqual(['wedge', 0.4, 4]);
    }
    // a chassis saved before round 6 has none of the fields
    const { rearRise: _a, rearRiseDepth: _b, trayColor: _c, trayInset: _d, rearRiseShape: _e, trayHeight: _f, feetHeight: _g, ...old } = defaultChassis('player');
    expect(bodyShape(old).raised).toBe(false);
    for (const t of TEMPLATES) expect(bodyShape(buildFromTemplate(t.base, t.id).chassis).raised, t.id).toBe(false);
  });

  it('reads a raised rear section and a two-tone tray, clamped to sane values', async () => {
    const { bodyShape, defaultChassis } = await import('./defaults');
    const s = bodyShape({ ...defaultChassis('player'), rearRise: 30, rearRiseDepth: 0.35, rearRiseShape: 'step', trayColor: '#888888', trayInset: 6 });
    expect([s.raised, s.twoTone, s.rearRise, s.rearRiseDepth, s.rearRiseShape, s.trayInset]).toEqual([true, true, 30, 0.35, 'step', 6]);
    const wild = bodyShape({ rearRise: 999, rearRiseDepth: 5, trayInset: -3, feetHeight: Number.NaN });
    expect([wild.rearRise, wild.rearRiseDepth, wild.trayInset, wild.feetHeight]).toEqual([80, 0.6, 0, 4]);
    // the same colour as the body is not two-tone
    expect(bodyShape({ color: '#151517', trayColor: '#151517' }).twoTone).toBe(false);
  });

  it('survive save and reload (sanitize keeps them) and do not change the price', async () => {
    const { sanitizeBuild } = await import('./sanitize');
    const { priceBuild } = await import('./pricing/engine');
    const { resolveBuild } = await import('./resolve');
    const b = buildFromTemplate('player', 'ply-club');
    const shaped = { ...b, chassis: { ...b.chassis, rearRise: 28, rearRiseDepth: 0.33, rearRiseShape: 'step' as const, trayColor: '#2a2a2e', trayInset: 4, trayHeight: 0.5, feetHeight: 8 } };
    const back = sanitizeBuild(JSON.parse(JSON.stringify(shaped)))!;
    expect([back.chassis.rearRise, back.chassis.rearRiseDepth, back.chassis.trayColor, back.chassis.trayInset]).toEqual([28, 0.33, '#2a2a2e', 4]);
    expect([back.chassis.rearRiseShape, back.chassis.trayHeight, back.chassis.feetHeight]).toEqual(['step', 0.5, 8]);
    // round 12 (R10-7): the raised rear is a priced part now (line chassis:rear-rise); nothing else moves
    const without = (x: typeof b): number => priceBuild(resolveBuild(x)).lines.filter((l) => l.id !== 'chassis:rear-rise').reduce((t, l) => t + l.cost, 0);
    expect(without(shaped)).toBeCloseTo(without(b), 6);
    expect(priceBuild(resolveBuild(shaped)).lines.map((l) => l.id)).toContain('chassis:rear-rise');
    // a build saved before round 6 loads with the fields off
    const { rearRise: _a, rearRiseDepth: _b, trayColor: _c, trayInset: _d, rearRiseShape: _e, trayHeight: _f, feetHeight: _g, ...oldChassis } = b.chassis;
    const old = sanitizeBuild(JSON.parse(JSON.stringify({ ...b, chassis: oldChassis })))!;
    expect([old.chassis.rearRise, old.chassis.rearRiseDepth, old.chassis.trayColor, old.chassis.trayInset]).toEqual([0, 0, '', 0]);
  });

  it('shell height from a published overall height leaves out the feet and the tallest control', async () => {
    const { shellHeightFrom } = await import('./defaults');
    expect(shellHeightFrom(73, { tallest: 22, feet: 5 })).toBe(46);          // slim club controller
    expect(shellHeightFrom(118, { tallest: 22, feet: 6, rearRise: 30 })).toBe(60); // club player with a screen hump
    expect(shellHeightFrom(20)).toBe(10);                                     // never below the smallest body
  });

  it('a part keeps its spacing through save and reload', async () => {
    const { sanitizeBuild } = await import('./sanitize');
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const compact = { ...b, modules: b.modules.map((m, i) => ({ ...m, params: { ...m.params, spacing: i % 2 ? 'compact' : 'tight' } })) };
    const back = sanitizeBuild(JSON.parse(JSON.stringify(compact)))!;
    expect(back.modules.map((m) => m.params.spacing)).toEqual(compact.modules.map((m) => m.params.spacing));
    const junk = { ...b, modules: b.modules.map((m) => ({ ...m, params: { ...m.params, spacing: 'squashed' } })) };
    expect(sanitizeBuild(JSON.parse(JSON.stringify(junk)))!.modules.every((m) => m.params.spacing === undefined || m.params.spacing === 'standard')).toBe(true);
  });
});
