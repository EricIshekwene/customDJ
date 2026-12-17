import { describe, expect, it } from 'vitest';
import { priceBuild } from './pricing/engine';
import { resolveBuild } from './resolve';
import { validate } from './rules';
import { TEMPLATES, buildFromTemplate } from './templates';

describe('starting templates', () => {
  for (const t of TEMPLATES) {
    it(`${t.id} is a complete, valid build`, () => {
      const b = buildFromTemplate(t.base, t.id);
      const r = resolveBuild(b);
      expect(r.unknown).toEqual([]);
      const v = validate(r);
      const bad = v.issues.filter((i) => i.severity !== 'info').map((i) => `${i.severity}: ${i.id} — ${i.title}`);
      expect(bad).toEqual([]);
      expect(v.buildable).toBe(true);
      expect(v.score).toBe(100);
      const p = priceBuild(r);
      expect(p.total).toBeGreaterThan(100);
      console.log(`${t.id}: ${b.chassis.width}x${b.chassis.depth}mm $${p.total} ${p.weightKg.toFixed(1)}kg ${p.powerW.toFixed(1)}W info=[${v.issues.map((i) => i.id).join(', ')}]`);
    });
  }
});
