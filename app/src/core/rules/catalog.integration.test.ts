/** Integration: the real catalog, default params, conventional 2-deck controller → no errors. */
import { beforeAll, describe, expect, it } from 'vitest';
import { autoArrange } from '../arrange';
import { loadCatalog } from '../catalog';
import { emptyBuild } from '../defaults';
import { priceBuild } from '../pricing/engine';
import { getModuleDef } from '../registry';
import { resolveBuild } from '../resolve';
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
});
