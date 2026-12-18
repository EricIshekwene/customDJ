/**
 * Round 15, CORE16-B: one body limits table (C1-6), body features in the estimate (C1-7), one resolve, verdict and
 * price per build (C1-9), plain totals and honest compare words (D-11, UC6), a stray deck is moved before a deck is
 * grown (SF-1), a drop lands near the pointer (UC3), quick engraving spots clear of parts (SF-4), a real unit's own
 * shared space (UC10), and fix wording that names steps and chapters that exist (S5, P3).
 */
import { describe, expect, it } from 'vitest';
import '../catalog';
import { MODULE_GAP, NEAR_SLACK, findFreeSpot } from '../arrange';
import { BODY_LIMITS, bodyShape } from '../defaults';
import { buildFromLibrary } from '../library';
import { anchorClass, bodyFeatures, compareWords, priceBuild, priceTotalsRows } from '../pricing/engine';
import { isFreshResolve, resolveBuild } from '../resolve';
import { sanitizeBuildReport } from '../sanitize';
import { engravingCovers, engravingQuickSpots } from '../spots';
import { buildFromTemplate } from '../templates';
import type { Build, Engraving, ResolvedBuild } from '../types';
import { spacingWords, validate } from './index';

const clone = <T,>(v: T): T => JSON.parse(JSON.stringify(v)) as T;

describe('C1-6: one table of body limits', () => {
  it('sanitize clamps every body number to BODY_LIMITS, and bodyShape reads the same values back', () => {
    const b = clone(buildFromTemplate('controller', 'ctl-essentials')) as Build & Record<string, unknown>;
    Object.assign(b.chassis, { feetHeight: 60, rearRise: 200, rearRiseDepth: 0.9, trayInset: 99, trayHeight: 2, tilt: 40, bevel: 50 });
    const rep = sanitizeBuildReport(b);
    const c = rep.build!.chassis;
    expect(c.feetHeight).toBe(BODY_LIMITS.feetHeight[1]);
    expect(c.rearRise).toBe(BODY_LIMITS.rearRise[1]);
    expect(c.rearRiseDepth).toBe(BODY_LIMITS.rearRiseDepth[1]);
    expect(c.trayInset).toBe(BODY_LIMITS.trayInset[1]);
    expect(c.trayHeight).toBe(BODY_LIMITS.trayHeight[1]);
    const shape = bodyShape(c);
    for (const k of ['feetHeight', 'rearRise', 'rearRiseDepth', 'trayInset', 'trayHeight', 'tilt', 'bevel'] as const) expect(shape[k], k).toBe(c[k] ?? 0);
    expect(rep.changes.some((t) => /Feet height limited to 30/.test(t))).toBe(true);
  });
  it('a build inside the limits comes back with no notes', () => {
    const rep = sanitizeBuildReport(clone(buildFromTemplate('controller', 'ctl-essentials')));
    expect(rep.changes).toEqual([]);
  });
});

describe('C1-7: the estimate counts the body features the 3D draws', () => {
  it('each likeness field adds to the parts, the LED strip to the power, and real units carry them', async () => {
    const base = buildFromTemplate('controller', 'ctl-essentials');
    const p0 = priceBuild(resolveBuild(base));
    const withFront: Build = { ...base, modules: [...base.modules, { id: 'hp1', type: 'headphones', face: 'front', x: 40, y: 6, rot: 0, params: {} }] };
    const pf = priceBuild(resolveBuild(withFront));
    const cases: Array<[string, Build, number]> = [
      ['ledStrip', { ...base, chassis: { ...base.chassis, ledStrip: '#ff0000' } }, p0.parts],
      ['frontRibs', { ...base, chassis: { ...base.chassis, frontRibs: true } }, p0.parts],
      ['frontPlates', { ...withFront, chassis: { ...withFront.chassis, frontPlates: true } }, pf.parts],
      ['puckFeet', { ...base, chassis: { ...base.chassis, puckFeet: 70 } }, p0.parts],
      ['capFeet', { ...base, chassis: { ...base.chassis, capFeet: true } }, p0.parts],
      ['feetWidth', { ...base, chassis: { ...base.chassis, feetWidth: 60 } }, p0.parts],
      ['nose', { ...base, chassis: { ...base.chassis, sections: [{ id: 'mix', x: 250, y: 0, w: 180, h: base.chassis.depth, frontExtend: 10 }] } }, -1],
    ];
    for (const [k, b, before] of cases) {
      const p = priceBuild(resolveBuild(b));
      if (k === 'nose') {
        const flat = priceBuild(resolveBuild({ ...b, chassis: { ...b.chassis, sections: [{ id: 'mix', x: 250, y: 0, w: 180, h: base.chassis.depth }] } }));
        expect(p.parts, k).toBeGreaterThan(flat.parts);
      } else expect(p.parts, k).toBeGreaterThan(before);
    }
    const lit = priceBuild(resolveBuild(cases[0][1]));
    expect(lit.powerW).toBeGreaterThan(p0.powerW);
    expect(lit.lines.some((l) => /LED strip/.test(l.label))).toBe(true);
    const four = resolveBuild(await buildFromLibrary('rane-four'));
    expect(bodyFeatures(four).stripMm).toBeGreaterThan(0);
    expect(priceBuild(four).lines.map((l) => l.id)).toEqual(expect.arrayContaining(['chassis:led-strip', 'chassis:puck-feet']));
    const performer = priceBuild(resolveBuild(await buildFromLibrary('rane-performer')));
    expect(performer.lines.map((l) => l.id)).toEqual(expect.arrayContaining(['chassis:front-ribs', 'chassis:cap-feet', 'chassis:nose']));
  });
});

describe('C1-9: one resolve, verdict and price per build', () => {
  it('the same build object gives the same results; an in-place edit gives fresh ones', () => {
    const b = clone(buildFromTemplate('controller', 'ctl-essentials'));
    const r = resolveBuild(b);
    expect(resolveBuild(b)).toBe(r);
    expect(isFreshResolve(r)).toBe(true);
    expect(validate(r, { vet: false })).toBe(validate(r, { vet: false }));
    expect(priceBuild(r)).toBe(priceBuild(r));
    b.modules[0].x += 10;
    const r2 = resolveBuild(b);
    expect(r2).not.toBe(r);
    expect(r2.modules[0].bounds.x).toBe(r.modules[0].bounds.x + 10);
    b.chassis.width += 20;
    expect(resolveBuild(b)).not.toBe(r2);
    // a hand-made resolved build is never cached
    const hand = { ...r2 } as ResolvedBuild;
    expect(isFreshResolve(hand)).toBe(false);
    expect(priceBuild(hand)).not.toBe(priceBuild(hand));
  });
});

describe('D-11 and UC6: totals and compare words that agree with the numbers', () => {
  it('two plain totals rows add up to the estimate, with no margin line', () => {
    const p = priceBuild(resolveBuild(buildFromTemplate('controller', 'ctl-essentials')));
    const rows = priceTotalsRows(p);
    expect(rows.map((x) => x.label)).toEqual(['Parts', 'Build, test and support']);
    expect(Math.round(rows.reduce((n, x) => n + x.amount, 0))).toBe(p.total);
    expect(rows.some((x) => /margin/i.test(x.label))).toBe(false);
  });
  it('"costs more" only when it does; a fader club mixer is compared with fader club mixers, a rotary with rotaries', async () => {
    expect(compareWords({ total: 500, anchors: [{ label: 'a', price: 1000 }, { label: 'b', price: 1600 }] })?.costs).toBe('less');
    expect(compareWords({ total: 1200, anchors: [{ label: 'a', price: 1000 }, { label: 'b', price: 1600 }] })?.costs).toBe('within');
    expect(compareWords({ total: 2000, anchors: [{ label: 'a', price: 1000 }] })?.text).toMatch(/costs more/);
    expect(compareWords({ total: 2000, anchors: [] })).toBeNull();
    for (const id of ['pioneer-dj-cdj-3000', 'allen-heath-xone-92']) {
      const p = priceBuild(resolveBuild(await buildFromLibrary(id)));
      const w = compareWords(p)!;
      if (p.total <= Math.max(...p.anchors.map((a) => a.price))) expect(w.text, id).not.toMatch(/costs more/);
    }
    const xone = resolveBuild(await buildFromLibrary('allen-heath-xone-92'));
    expect(anchorClass(xone)).toBe('mixer-4');
    expect(priceBuild(xone).anchors.every((a) => !/rotary/i.test(a.label))).toBe(true);
    expect(anchorClass(resolveBuild(buildFromTemplate('mixer', 'mix-rotary')))).toBe('mixer-rotary');
  });
});

describe('SF-1: a stray deck is moved to a deck that plays before a new deck is grown', () => {
  it('pads given deck 3 on a two-deck build: the first fix moves them to deck 1 or 2', () => {
    const b = buildFromTemplate('controller', 'ctl-essentials');
    const pads = b.modules.find((m) => m.type === 'pads')!;
    const stray: Build = { ...b, modules: [...b.modules, { ...pads, id: 'stray', deck: 3, x: 20, y: b.chassis.depth - 80 }] };
    const v = validate(resolveBuild(stray), { vet: false });
    const play = v.issues.find((i) => i.ruleId === 'deck.play' && (i.deck === 3 || i.decks?.includes(3)))!;
    expect(play).toBeTruthy();
    const fixes = play.fixes ?? [play.fix!];
    expect(fixes[0]).toMatchObject({ kind: 'assign', moduleId: 'stray' });
    expect([1, 2]).toContain((fixes[0] as { deck?: number }).deck);
    expect(fixes[0].label).toMatch(/^Move the .* to deck [12]$/);
    expect(fixes.findIndex((f) => f.kind === 'addModule')).toBeGreaterThan(0);
  });
});

describe('UC3: a drop lands near the pointer', () => {
  it('a spot with less room beside the pointer wins over a roomy one in the far corner', () => {
    // a 600 x 300 body: a block fills the left half except a slot just wider than the part, flush against it
    const W = 600, D = 300, w = 40, h = 40;
    const mods = [
      { id: 'a', x: 10, y: 10, w: 240, h: 280 },
      { id: 'b', x: 250 + w + 2, y: 10, w: 100, h: 280 },
    ];
    const r = { build: { chassis: { width: W, depth: D } }, modules: mods.map((m) => ({ placed: { id: m.id, face: 'top' }, bounds: { x: m.x, y: m.y, w: m.w, h: m.h } })) } as unknown as ResolvedBuild;
    const near = { x: 250 + w / 2, y: 150 };
    const old = findFreeSpot(r, w, h, undefined, near);
    const now = findFreeSpot(r, w, h, undefined, near, NEAR_SLACK);
    // without slack the full-gap search sends it right of everything; with slack it lands in the slot by the pointer
    expect(old.x).toBeGreaterThan(250 + w + 2 + 100);
    expect(Math.abs(now.x + w / 2 - near.x)).toBeLessThan(MODULE_GAP + 4);
  });
});

describe('SF-4: quick engraving spots keep clear of parts', () => {
  it('Front centre never sits under the crossfader', () => {
    for (const id of ['ctl-essentials', 'ctl-battle', 'ctl-performance']) {
      const b = buildFromTemplate('controller', id);
      const e: Engraving = { id: 'e1', text: 'DJ SAM', surface: 'top', x: 0, y: 0, size: 10, rot: 0, font: 'sans', style: 'engraved', color: '#ffffff', letterSpacing: 0.12 };
      for (const s of engravingQuickSpots(b, e)) {
        const placed = { ...e, x: s.x, y: s.y };
        expect(engravingCovers({ ...b, engravings: [placed] }, placed).map((o) => o.label), `${id} ${s.label}`).toEqual([]);
      }
    }
  });
});

describe('UC10 and S5: real units keep their own shared space; words name steps that exist', () => {
  it('a freshly loaded real unit raises no shared space; moved by hand, the note names the parts', async () => {
    const b = await buildFromLibrary('rane-performer');
    expect(validate(resolveBuild(b), { vet: false }).issues.filter((i) => i.ruleId === 'fit.shared-space')).toEqual([]);
    const moved = validate(resolveBuild({ ...b, handArranged: true }), { vet: false }).issues.find((i) => i.ruleId === 'fit.shared-space');
    if (moved && (moved.moduleIds?.length ?? 0) > 2) expect(moved.detail).toMatch(/They are .+ and .+/);
  });
  it('no issue or checklist hint points to the Layout, Look or Engrave step', async () => {
    const builds: Build[] = [buildFromTemplate('controller', 'ctl-essentials'), buildFromTemplate('mixer', 'mix-club'), buildFromTemplate('player', 'ply-club'), buildFromTemplate('controller')];
    builds.push(await buildFromLibrary('rane-performer'));
    const stripped = { ...builds[0], modules: builds[0].modules.filter((m) => m.type !== 'transport' && m.type !== 'master') };
    builds.push(stripped);
    for (const b of builds) {
      const v = validate(resolveBuild(b));
      const words = [...v.issues.map((i) => i.detail), ...v.checklist.map((c) => c.hint ?? '')].join(' | ');
      expect(words).not.toMatch(/(Layout|Look|Engrave) step/);
    }
  });
  it('spacing words say "on top of each other" when one part sits inside the other', () => {
    expect(spacingWords({ x: 0, y: 0, w: 100, h: 100 }, { x: 10, y: 10, w: 20, h: 20 }).title).toBe('Parts on top of each other');
    expect(spacingWords({ x: 0, y: 0, w: 100, h: 100 }, { x: 90, y: 10, w: 20, h: 20 }).title).toBe('Parts overlap');
    expect(spacingWords({ x: 0, y: 0, w: 100, h: 100 }, { x: 103, y: 10, w: 20, h: 20 }).title).toBe('Parts closer than usual');
  });
});
