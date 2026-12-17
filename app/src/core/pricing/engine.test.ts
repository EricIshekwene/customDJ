import { beforeAll, describe, expect, it } from 'vitest';
import type { PriceBreakdown, ResolvedBuild } from '../types';
import { brandPattern, completeController, deckModules, make, makeBuild, mod, registerTestModules } from '../rules/testkit';
import { resolveBuild } from '../resolve';
import { ANCHORS } from './anchors';
import { COST } from './costTable';
import { anchorClass, estimatePowerW, estimateWeightKg, priceBuild, pricePrimitive } from './engine';
import { partPrice } from './partPrice';

beforeAll(() => registerTestModules());

const BRANDS = brandPattern();

const sum = (p: PriceBreakdown, pred: (g: string) => boolean): number => p.lines.filter((l) => pred(l.group)).reduce((s, l) => s + l.cost, 0);

/** invariants every breakdown must satisfy */
function checkBreakdown(p: PriceBreakdown): void {
  for (const v of [p.parts, p.assembly, p.margin, p.total, p.low, p.high, p.weightKg, p.powerW]) expect(Number.isFinite(v)).toBe(true);
  for (const l of p.lines) {
    expect(Number.isFinite(l.cost), l.id).toBe(true);
    expect(l.cost).toBeGreaterThanOrEqual(0);
    expect(l.qty).toBeGreaterThanOrEqual(1);
    expect(l.label.length).toBeGreaterThan(0);
    expect(l.label).not.toMatch(BRANDS);
  }
  const ids = p.lines.map((l) => l.id);
  expect(new Set(ids).size).toBe(ids.length);
  expect(p.total % 10).toBe(0);
  expect(p.low % 10).toBe(0);
  expect(p.high % 10).toBe(0);
  expect(p.low).toBeLessThanOrEqual(p.total);
  expect(p.total).toBeLessThanOrEqual(p.high);
  expect(p.parts).toBeCloseTo(sum(p, (g) => g !== 'assembly'), 1);
  expect(p.assembly).toBeCloseTo(sum(p, (g) => g === 'assembly'), 1);
  expect(p.total).toBe(Math.round(((p.parts + p.assembly) * COST.margin.multiplier) / 10) * 10);
  expect(p.margin).toBeCloseTo(p.total - p.parts - p.assembly, 2);
  expect(p.anchors.length).toBeLessThanOrEqual(3);
}

function price(r: ResolvedBuild): PriceBreakdown {
  const p = priceBuild(r);
  checkBreakdown(p);
  return p;
}

describe('priceBuild', () => {
  it('empty build: no control lines, a finite total', () => {
    for (const base of ['controller', 'player', 'mixer'] as const) {
      const p = price(make(base, []));
      const groups = new Set(p.lines.map((l) => l.group));
      expect(groups.has('controls') || groups.has('jogs') || groups.has('screens')).toBe(false);
      expect(groups.has('chassis') && groups.has('electronics') && groups.has('assembly')).toBe(true);
      expect(p.total).toBeGreaterThan(0);
    }
  });

  it('bare empty build has only chassis, electronics and assembly lines', () => {
    const bare = make('controller', [], {
      system: { audio: 'none', masterOut: [], headphones: [], micInputs: 0, usbPorts: 0, boothOut: false, link: false, mediaSlots: 0, lineInputs: 0, phonoInputs: 0 },
      chassis: { finish: 'matte', faceFinish: 'matte', sideCheeks: 'none' },
    });
    const p = price(bare);
    expect([...new Set(p.lines.map((l) => l.group))].sort()).toEqual(['assembly', 'chassis', 'electronics']);
  });

  it('never returns NaN on broken input', () => {
    const b = makeBuild('controller', completeController(), { chassis: { width: Number.NaN, depth: -5, material: 'unobtainium' as never } });
    b.system = { ...b.system, audio: 'weird' as never, micInputs: Number.NaN };
    price(resolveBuild(b));
  });

  it('merges identical parts into one line with a quantity', () => {
    const p = price(make('controller', completeController()));
    const pads = p.lines.filter((l) => /pad/i.test(l.label));
    expect(pads).toHaveLength(1);
    expect(pads[0]).toMatchObject({ group: 'controls', qty: 16, label: 'RGB performance pads' });
    expect(p.lines.filter((l) => l.group === 'jogs')).toHaveLength(1);
    expect(p.lines.find((l) => l.group === 'jogs')!.qty).toBe(2);
  });

  it('adding pads raises the total by more than their parts cost', () => {
    const base = [mod('transport', { deck: 1 }), mod('jog', { deck: 1 })];
    const without = make('controller', base, { chassis: { width: 700, depth: 400 } });
    const withPads = make('controller', [...base, mod('pads', { deck: 1, params: { count: 64 } })], { chassis: { width: 700, depth: 400 } });
    const padsCost = withPads.primitives.filter((x) => x.prim.kind === 'pad').reduce((s, x) => s + pricePrimitive(x.prim), 0);
    expect(padsCost).toBeGreaterThan(0);
    expect(price(withPads).total - price(without).total).toBeGreaterThan(padsCost);
  });

  it('an aluminum body costs more than ABS, and weighs more', () => {
    const abs = make('controller', completeController(), { chassis: { material: 'abs' } });
    const alu = make('controller', completeController(), { chassis: { material: 'aluminum' } });
    expect(price(alu).total).toBeGreaterThan(price(abs).total);
    expect(estimateWeightKg(alu)).toBeGreaterThan(estimateWeightKg(abs));
  });

  it('standalone mode adds a computer line, cost and power', () => {
    const ctl = make('controller', completeController());
    const solo = make('controller', completeController(), { system: { mode: 'standalone' } });
    const a = price(ctl); const b = price(solo);
    expect(a.lines.some((l) => l.id === 'electronics:compute')).toBe(false);
    expect(b.lines.find((l) => l.id === 'electronics:compute')!.cost).toBeCloseTo(COST.electronics.standaloneCompute, 2);
    expect(b.total).toBeGreaterThan(a.total);
    expect(b.powerW).toBeCloseTo(a.powerW + COST.power.standaloneCompute, 1);
  });

  it('prices sockets, preamps, finish, cheeks, skin and engraving', () => {
    const b = makeBuild('mixer', [mod('channel-strip', { channel: 1 }), mod('channel-strip', { channel: 2 }), mod('master'), mod('jog', { deck: 1, params: { engraving: 'DJ NOVA' } })]);
    b.chassis = { ...b.chassis, sideCheeks: 'wood', finish: 'anodized', skin: { ...b.chassis.skin, pattern: 'camo' } };
    b.engravings = [{ id: 'e1', text: 'MADE FOR ME', x: 50, y: 50, size: 6, rot: 0, font: 'sans', style: 'engraved', color: '#fff', letterSpacing: 0 }];
    const p = price(resolveBuild(b));
    const id = (x: string) => p.lines.find((l) => l.id === x);
    expect(id('io:xlr-pair')!.cost).toBeCloseTo(COST.io['xlr-pair'], 2);
    expect(id('io:phono-preamp')!).toMatchObject({ qty: 2 });
    expect(id('io:phono-preamp')!.cost).toBeCloseTo(2 * COST.io.phonoPreamp, 2);
    expect(id('io:mic-preamp')!.cost).toBeCloseTo(COST.io.micPreamp, 2);
    expect(id('finish:cheeks')!.cost).toBeCloseTo(COST.chassis.cheeks.wood, 2);
    expect(id('finish:skin')!.cost).toBeCloseTo(COST.chassis.skin, 2);
    expect(id('finish:body-finish')!.cost).toBeCloseTo(COST.chassis.finish.anodized, 2);
    expect(id('finish:engraving')!.qty).toBe(2);
    expect(id('finish:engraving')!.cost).toBeCloseTo(COST.chassis.engraving.setup + COST.chassis.engraving.perChar * ('DJNOVA'.length + 'MADEFORME'.length), 2);
    expect(id('assembly:jogs')!.cost).toBeCloseTo(COST.assembly.perJog, 2);
  });

  it('anchors: up to three reference points of the same class of gear, nearest in price', () => {
    const r = make('controller', completeController());
    const p = priceBuild(r);
    const pool = ANCHORS.filter((a) => a.cls === anchorClass(r));
    expect(pool.length).toBeGreaterThan(0);
    expect(p.anchors).toHaveLength(Math.min(3, pool.length));
    for (const a of p.anchors) {
      expect(pool.some((x) => x.label === a.label && x.price === a.price)).toBe(true);
      expect(Object.keys(a).sort()).toEqual(['label', 'price']);
    }
    const worstPicked = Math.max(...p.anchors.map((a) => Math.abs(a.price - p.total)));
    const rest = pool.filter((x) => !p.anchors.some((a) => a.label === x.label && a.price === x.price));
    for (const x of rest) expect(Math.abs(x.price - p.total)).toBeGreaterThanOrEqual(worstPicked);
  });

  it('anchors: a plain two-deck controller is only compared with two-deck controllers', () => {
    const r = make('controller', completeController());
    expect(anchorClass(r)).toBe('ctl-2');
    const pool = ANCHORS.filter((a) => a.cls === 'ctl-2');
    for (const a of priceBuild(r).anchors) expect(pool.some((x) => x.label === a.label)).toBe(true);
  });

  it('every class has at least two anchors, and a part price is stable and never negative', () => {
    for (const cls of ['ctl-2', 'ctl-4', 'ctl-motor', 'aio-2', 'aio-4', 'player', 'mixer-2', 'mixer-4']) {
      expect(ANCHORS.filter((a) => a.cls === cls).length).toBeGreaterThanOrEqual(2);
    }
    const type = completeController()[0].type;
    expect(partPrice(type)).toBeGreaterThan(0);
    expect(partPrice(type)).toBe(partPrice(type));
    expect(partPrice('no-such-part')).toBe(0);
  });
});

describe('pricePrimitive, power and weight', () => {
  it('prices each primitive from the cost table', () => {
    expect(pricePrimitive({ id: 'a', kind: 'label', x: 0, y: 0, text: 'HI', size: 3, align: 'left' })).toBe(0);
    expect(pricePrimitive({ id: 'b', kind: 'button', x: 0, y: 0, w: 10, h: 10, shape: 'rect', style: 'rubber', led: 'rgb' }))
      .toBeCloseTo(COST.button.style.rubber + COST.button.led.rgb, 2);
    const fader = (tech: 'carbon' | 'magnetic') => pricePrimitive({ id: 'f', kind: 'fader', x: 0, y: 0, travel: 45, orientation: 'horizontal', cap: 'cross', tech });
    expect(fader('magnetic')).toBeGreaterThan(fader('carbon'));
    const jog = (diameter: number, motorized: boolean) => pricePrimitive({ id: 'j', kind: 'jog', x: 0, y: 0, diameter, height: 18, top: 'textured', side: 'smooth', ring: 'none', center: 'none', motorized, tensionAdjust: false });
    expect(jog(206, false)).toBeGreaterThan(jog(100, false));
    expect(jog(180, true) - jog(180, false)).toBeCloseTo(COST.jog.motorized, 2);
    expect(Number.isFinite(jog(9999, false))).toBe(true);
  });

  it('a motorized platter adds its motor to the power draw and weight', () => {
    const plain = make('controller', deckModules(1, { size: 180 }));
    const motor = make('controller', deckModules(1, { size: 180, motorized: true }));
    expect(estimatePowerW(motor) - estimatePowerW(plain)).toBeCloseTo(COST.power.motorizedJog, 1);
    expect(estimateWeightKg(motor) - estimateWeightKg(plain)).toBeCloseTo(COST.weight.motorizedJog, 1);
  });

  it('power and weight are finite and positive on an empty build', () => {
    const r = make('player', []);
    expect(estimatePowerW(r)).toBeGreaterThan(0);
    expect(estimateWeightKg(r)).toBeGreaterThan(0);
    expect(priceBuild(r).powerW).toBe(estimatePowerW(r));
    expect(priceBuild(r).weightKg).toBe(estimateWeightKg(r));
  });
});

describe('review fixes: weight, empty build, jog counting, anchor data', () => {
  it('a taller body weighs more, and so does a steel one', () => {
    const low = make('mixer', completeController(), { chassis: { height: 48 } });
    const tall = make('mixer', completeController(), { chassis: { height: 150 } });
    expect(estimateWeightKg(tall)).toBeGreaterThan(estimateWeightKg(low) + 0.2);
    const steel = make('mixer', completeController(), { chassis: { height: 150, material: 'steel' } });
    expect(estimateWeightKg(steel)).toBeGreaterThan(estimateWeightKg(tall));
  });

  it('an internal power supply adds its mass, an external adapter adds none', () => {
    const usb = make('controller', completeController(), { system: { power: 'usb-bus' } });
    const dc = make('controller', completeController(), { system: { power: 'dc-adapter' } });
    const psu = make('controller', completeController(), { system: { power: 'internal-psu' } });
    expect(estimateWeightKg(dc)).toBe(estimateWeightKg(usb));
    expect(estimateWeightKg(psu) - estimateWeightKg(usb)).toBeCloseTo(COST.weight.powerSupply['internal-psu'], 2);
    expect(COST.weight.powerSupply['internal-psu']).toBeCloseTo(0.45, 1);
  });

  it('an empty build is priced but shows no market anchors', () => {
    const p = priceBuild(make('mixer', []));
    expect(p.total).toBeGreaterThan(0);
    expect(p.anchors).toEqual([]);
    expect(priceBuild(make('mixer', completeController())).anchors.length).toBeGreaterThan(0);
  });

  it('a jog is not also counted as a per-control item', () => {
    const p = priceBuild(make('controller', [mod('jog', { deck: 1 })]));
    expect(p.lines.find((l) => l.id === 'assembly:jogs')?.qty).toBe(1);
    expect(p.lines.find((l) => l.id === 'assembly:controls')).toBeUndefined();
    expect(p.lines.find((l) => l.id === 'electronics:control-scan')).toBeUndefined();
  });

  it('anchor data carries no product names or web addresses', () => {
    for (const a of ANCHORS) {
      expect(a.ref).toBeUndefined();
      expect(a.source).toBeUndefined();
      expect(a.label).not.toMatch(BRANDS);
      expect(JSON.stringify(a)).not.toMatch(/https?:/);
    }
  });
});
