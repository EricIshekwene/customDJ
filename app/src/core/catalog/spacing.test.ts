import { describe, expect, it } from 'vitest';
import { allModuleDefs } from '../registry';
import type { ModuleDef, Params } from '../types';
import { loadCatalog } from './index';
import { SPACINGS, applySpacing } from './spacing';
import { layoutProblems, paramSweep } from './testkit';

loadCatalog();
const defs = (): ModuleDef[] => allModuleDefs();
const base = (def: ModuleDef): Params => Object.fromEntries(def.params.map((p) => [p.key, p.default]));

describe('spacing on every catalog part', () => {
  it('every part has the spacing setting, default standard', () => {
    expect(defs().length).toBeGreaterThan(20);
    for (const def of defs()) {
      const p = def.params.find((q) => q.key === 'spacing');
      expect(p, def.type).toBeDefined();
      expect(p!.default).toBe('standard');
      expect((p!.options ?? []).map((o) => o.value)).toEqual(SPACINGS);
    }
  });

  it('standard is exactly the layout the part draws (nothing existing changes)', () => {
    for (const def of defs()) {
      const params = base(def);
      const a = def.layout(params, { base: 'controller', deck: 1, channel: 1 });
      expect(applySpacing(a, 'standard')).toBe(a);
      const { spacing: _s, ...rest } = params;
      expect(JSON.stringify(def.layout(rest, { base: 'controller', deck: 1, channel: 1 }))).toBe(JSON.stringify(a));
    }
  });

  it('each part at each spacing, for every option of every setting: inside its footprint, no control overlaps', () => {
    const problems: string[] = [];
    for (const def of defs()) for (const spacing of SPACINGS) for (const sweep of paramSweep(def)) {
      for (const mirrored of [false, true]) {
        const params = { ...sweep, spacing };
        const l = def.layout(params, { base: 'controller', deck: mirrored ? 2 : 1, channel: 1, mirrored });
        problems.push(...layoutProblems(l, `${def.type} ${spacing} ${JSON.stringify(sweep)}${mirrored ? ' mirrored' : ''}`));
        if (JSON.stringify(def.layout(params, { base: 'controller', deck: mirrored ? 2 : 1, channel: 1, mirrored })) !== JSON.stringify(l)) problems.push(`${def.type} ${spacing}: not deterministic`);
      }
    }
    expect(problems.slice(0, 12)).toEqual([]);
  });

  it('footprints only shrink from roomy to tight, and control sizes never change', () => {
    for (const def of defs()) for (const sweep of paramSweep(def)) {
      const at = SPACINGS.map((spacing) => def.layout({ ...sweep, spacing }, { base: 'controller', deck: 1, channel: 1 }));
      for (let i = 1; i < at.length; i++) {
        expect(at[i].w, `${def.type} width`).toBeLessThanOrEqual(at[i - 1].w + 0.01);
        expect(at[i].d, `${def.type} depth`).toBeLessThanOrEqual(at[i - 1].d + 0.01);
      }
      const strip = (l: typeof at[number]): string => JSON.stringify(l.primitives.filter((p) => p.kind !== 'label').map((p) => ({ ...p, x: 0, y: 0, legendPos: undefined })));
      for (const l of at) expect(strip(l)).toBe(strip(at[1]));
      expect(at[3].provides).toEqual(at[1].provides);
    }
  });

  it('tight has no legends beside controls and no section titles', () => {
    for (const def of defs()) {
      const l = def.layout({ ...base(def), spacing: 'tight' }, { base: 'controller', deck: 1, channel: 1 });
      for (const p of l.primitives) {
        expect(p.kind).not.toBe('label');
        if (p.legend) expect(['on', 'none']).toContain(p.legendPos);
      }
    }
  });

  it('compact and tight reach real-world control pitch', () => {
    const get = (type: string, params: Params) => defs().find((d) => d.type === type)!.layout({ ...base(defs().find((d) => d.type === type)!), ...params }, { base: 'controller', deck: 1, channel: 1 });
    // a jog is its diameter plus 6 to 10 mm
    for (const spacing of ['compact', 'tight'] as const) {
      const l = get('jog', { spacing });
      const jog = l.primitives.find((p) => p.kind === 'jog')!;
      if (jog.kind === 'jog' && l.primitives.filter((p) => p.kind !== 'label').length === 1) {
        expect(l.w - jog.diameter).toBeGreaterThanOrEqual(6);
        expect(l.w - jog.diameter).toBeLessThanOrEqual(10);
      }
    }
    // EQ knobs: 20 to 24 mm pitch, and the strip itself is 28 to 35 mm wide (compact controllers)
    for (const spacing of ['compact', 'tight'] as const) {
      const l = get('channel-strip', { spacing });
      const eq = l.primitives.filter((p) => p.kind === 'knob' && (p.role ?? '').startsWith('eq-')).sort((a, b) => a.y - b.y);
      expect(eq.length).toBeGreaterThanOrEqual(3);
      const pitch = eq[1].y - eq[0].y;
      expect(pitch, `${spacing} EQ pitch`).toBeGreaterThanOrEqual(20);
      expect(pitch, `${spacing} EQ pitch`).toBeLessThanOrEqual(24);
      expect(l.w).toBeGreaterThanOrEqual(28);
      expect(l.w).toBeLessThanOrEqual(35);
    }
    // transport buttons keep their real size and sit 2 to 5 mm apart
    {
      const l = get('transport', { spacing: 'compact', arrangement: 'horizontal' });
      const b = l.primitives.filter((p) => p.kind === 'button').sort((a, c) => a.x - c.x);
      const last = b[b.length - 1]; const prev = b[b.length - 2];
      const gap = last.kind === 'button' && prev.kind === 'button' ? last.x - prev.x - (last.w + prev.w) / 2 : -1;
      expect(gap).toBeGreaterThanOrEqual(2);
      expect(gap).toBeLessThanOrEqual(5);
    }
    // pads keep a 3 to 5 mm gap
    for (const spacing of ['compact', 'tight'] as const) {
      const pads = get('pads', { spacing }).primitives.filter((p) => p.kind === 'pad');
      const xs = [...new Set(pads.map((p) => p.x))].sort((a, b) => a - b);
      const sizeMm = pads[0].kind === 'pad' ? pads[0].size : 0;
      const gap = xs[1] - xs[0] - sizeMm;
      expect(gap).toBeGreaterThanOrEqual(3);
      expect(gap).toBeLessThanOrEqual(5);
    }
  });
});
