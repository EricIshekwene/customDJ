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
