/** Integration: the real catalog, default params, conventional 2-deck controller → no errors. */
import { beforeAll, describe, expect, it } from 'vitest';
import { autoArrange, fitChassis } from '../arrange';
import { loadCatalog } from '../catalog';
import { emptyBuild } from '../defaults';
import { priceBuild } from '../pricing/engine';
import { getModuleDef } from '../registry';
import { resolveBuild } from '../resolve';
import { TEMPLATES, buildFromTemplate } from '../templates';
import type { PlacedModule } from '../types';
import { validate } from './index';

beforeAll(() => loadCatalog());

const m = (type: string, where: { deck?: number; channel?: number } = {}): PlacedModule =>
  ({ id: `${type}-${where.deck ?? where.channel ?? 'g'}`, type, x: 0, y: 0, rot: 0, params: {}, ...where });

describe('real catalog', () => {
  it('a default 2-deck controller validates with zero errors and prices sensibly', () => {
    const types = ['jog', 'transport', 'tempo', 'pads', 'channel-strip', 'crossfader', 'master', 'browse'];
    for (const t of types) expect(getModuleDef(t), `catalog is missing "${t}"`).toBeDefined();
    const b = emptyBuild('controller');
    b.modules = [
      ...[1, 2].flatMap((deck) => [m('jog', { deck }), m('transport', { deck }), m('tempo', { deck }), m('pads', { deck })]),
      m('channel-strip', { channel: 1 }), m('channel-strip', { channel: 2 }), m('crossfader'), m('master'), m('browse'),
    ];
    const r = resolveBuild(autoArrange(b));
    const v = validate(r);
    expect(v.issues.filter((i) => i.severity === 'error').map((i) => `${i.id}: ${i.title}`)).toEqual([]);
    expect(v.buildable).toBe(true);
    for (const i of v.issues) expect(i.title.length).toBeLessThanOrEqual(60);
    const p = priceBuild(r);
    expect(Number.isFinite(p.total)).toBe(true);
    expect(p.total).toBeGreaterThan(0);
    expect(p.total % 10).toBe(0);
    console.log('2-deck default controller:', { total: p.total, low: p.low, high: p.high, kg: p.weightKg, W: p.powerW, score: v.score,
      issues: v.issues.map((i) => `${i.severity[0]} ${i.id} — ${i.title}`), open: v.checklist.filter((c) => !c.done).map((c) => c.id) });
  });

  const loud = (ids: ReturnType<typeof validate>): string[] => ids.issues.filter((i) => i.severity !== 'info').map((i) => `${i.severity} ${i.id}`).sort();

  it('every starting template is free of errors and warnings', () => {
    expect(TEMPLATES.length).toBeGreaterThan(0);
    for (const t of TEMPLATES) {
      const v = validate(resolveBuild(buildFromTemplate(t.base, t.id)));
      expect(loud(v), `template ${t.id}`).toEqual([]);
      expect(v.score, `template ${t.id}`).toBe(100);
      // an auto-arranged template is already tight: no "empty faceplate" note and no do-nothing shrink button
      expect(v.issues.filter((i) => i.ruleId === 'fit.unused-space' || i.fix?.kind === 'fitChassis').map((i) => i.id), `template ${t.id}`).toEqual([]);
    }
  });

  it('a shrink fix is only offered when it changes the chassis', () => {
    const b = buildFromTemplate('controller');
    const roomy = { ...b, chassis: { ...b.chassis, width: b.chassis.width + 200, depth: b.chassis.depth + 80 } };
    const note = validate(resolveBuild(roomy)).issues.find((i) => i.ruleId === 'fit.unused-space');
    expect(note).toMatchObject({ severity: 'info', fix: { kind: 'fitChassis' } });
    const after = fitChassis(roomy, true);
    expect([after.chassis.width, after.chassis.depth]).toEqual([b.chassis.width, b.chassis.depth]);
    expect(validate(resolveBuild(after)).issues.filter((i) => i.ruleId === 'fit.unused-space')).toEqual([]);
  });

  it('picking sound card "None" on any template raises nothing above info', () => {
    for (const t of TEMPLATES) {
      const b = buildFromTemplate(t.base, t.id);
      const v = validate(resolveBuild({ ...b, system: { ...b.system, audio: 'none' } }));
      // the one exception: a unit that plays music by itself cannot work without a sound card
      const standalone = b.system.mode !== 'controller';
      expect(loud(v), `template ${t.id}`).toEqual(standalone ? ['error standalone.audio'] : []);
      if (!standalone) {
        expect(v.buildable, `template ${t.id}`).toBe(true);
        expect(v.score, `template ${t.id}`).toBe(100);
      }
      for (const i of v.issues) expect(i.title.length, i.title).toBeLessThanOrEqual(60);
    }
  });

  it('a touch screen lets a standalone build browse without a knob; a plain screen does not', () => {
    const b = buildFromTemplate('player');
    expect(b.system.mode).not.toBe('controller');
    const rest = b.modules.filter((x) => x.type !== 'browse' && x.type !== 'main-display' && x.type !== 'deck-display');
    const browseIssues = (touch: boolean): string[] => {
      const r = resolveBuild(autoArrange({ ...b, modules: [...rest, { ...m('main-display'), params: { touch } }] }));
      expect(r.globalCaps.has('display.touch')).toBe(touch);
      return validate(r).issues.filter((i) => i.ruleId === 'standalone.browse').map((i) => i.severity);
    };
    expect(browseIssues(true)).toEqual([]);
    expect(browseIssues(false)).toEqual(['error']);
  });

  it('a motorized 6 inch platter warns and offers the 7 inch preset', () => {
    const b = emptyBuild('controller');
    b.system = { ...b.system, power: 'dc-adapter' };
    b.modules = [{ ...m('jog', { deck: 1 }), params: { size: '6in', motorized: true } }, m('transport', { deck: 1 })];
    const r = resolveBuild(autoArrange(b));
    const jog = r.primitives.find((p) => p.prim.kind === 'jog');
    const found = validate(r).issues.filter((i) => i.ruleId === 'ergo.small-motor-platter');
    expect(jog?.prim).toMatchObject({ kind: 'jog', motorized: true, diameter: 152 });
    expect(found).toHaveLength(1);
    expect(found[0]).toMatchObject({ severity: 'warning', fix: { kind: 'setParam', moduleId: 'jog-1', key: 'size', value: '7in', label: 'Make it a 7 inch platter' } });
    const fixed = resolveBuild(autoArrange({ ...b, modules: b.modules.map((x) => (x.type === 'jog' ? { ...x, params: { ...x.params, size: '7in' } } : x)) }));
    expect(validate(fixed).issues.filter((i) => i.ruleId === 'ergo.small-motor-platter')).toEqual([]);
  });
});
