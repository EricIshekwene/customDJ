/**
 * Shared sanity checks for module layouts. Catalog tasks call checkModuleDef(def) from their vitest files.
 * It sweeps every select option and range min/max (one param at a time, others at default) and asserts:
 *  - footprint positive, primitive ids unique
 *  - every primitive's extent stays inside the footprint
 *  - no two controls overlap (labels excluded), with at least MIN_GAP mm between them
 *  - layout is deterministic, and the mirrored variant is also valid
 */
import { primExtent } from '../primitives';
import type { LayoutContext, ModuleDef, ModuleLayout, Params, Primitive } from '../types';

export const MIN_GAP = 1.5;

export function paramSweep(def: ModuleDef): Params[] {
  const base: Params = {};
  for (const p of def.params) base[p.key] = p.default;
  const out: Params[] = [base];
  for (const p of def.params) {
    if (p.type === 'select') for (const o of p.options ?? []) if (o.value !== p.default) out.push({ ...base, [p.key]: o.value });
    if (p.type === 'range') {
      if (p.min !== undefined && p.min !== p.default) out.push({ ...base, [p.key]: p.min });
      if (p.max !== undefined && p.max !== p.default) out.push({ ...base, [p.key]: p.max });
    }
    if (p.type === 'toggle') out.push({ ...base, [p.key]: !p.default });
  }
  return out;
}

function box(p: Primitive): { x0: number; y0: number; x1: number; y1: number } {
  const e = primExtent(p);
  const swap = (p.rot ?? 0) % 180 !== 0;
  const w = swap ? e.h : e.w; const h = swap ? e.w : e.h;
  return { x0: p.x - w / 2, y0: p.y - h / 2, x1: p.x + w / 2, y1: p.y + h / 2 };
}

export function layoutProblems(layout: ModuleLayout, name: string): string[] {
  const problems: string[] = [];
  if (!(layout.w > 0 && layout.d > 0)) problems.push(`${name}: bad footprint ${layout.w}x${layout.d}`);
  const ids = new Set<string>();
  for (const p of layout.primitives) {
    if (ids.has(p.id)) problems.push(`${name}: duplicate primitive id ${p.id}`);
    ids.add(p.id);
    if (p.kind === 'label') continue;
    const b = box(p);
    if (b.x0 < -0.01 || b.y0 < -0.01 || b.x1 > layout.w + 0.01 || b.y1 > layout.d + 0.01) {
      problems.push(`${name}: ${p.kind} ${p.id} sticks out of the ${layout.w}x${layout.d} footprint (${b.x0.toFixed(1)},${b.y0.toFixed(1)} → ${b.x1.toFixed(1)},${b.y1.toFixed(1)})`);
    }
  }
  const solid = layout.primitives.filter((p) => p.kind !== 'label');
  for (let i = 0; i < solid.length; i++) for (let j = i + 1; j < solid.length; j++) {
    const a = box(solid[i]); const b = box(solid[j]);
    // a jog's bounding square is generous: use circle-vs-box distance for jogs
    const overlap = a.x0 < b.x1 + MIN_GAP && a.x1 + MIN_GAP > b.x0 && a.y0 < b.y1 + MIN_GAP && a.y1 + MIN_GAP > b.y0;
    if (!overlap) continue;
    const round = (p: Primitive): boolean => p.kind === 'jog' || p.kind === 'knob' || p.kind === 'encoder' || (p.kind === 'button' && p.shape === 'round');
    if (round(solid[i]) || round(solid[j])) {
      const [c, o, ob] = round(solid[i]) ? [solid[i], solid[j], b] : [solid[j], solid[i], a];
      const r = primExtent(c).w / 2;
      const nx = Math.max(ob.x0, Math.min(c.x, ob.x1)); const ny = Math.max(ob.y0, Math.min(c.y, ob.y1));
      const rr = round(o) ? primExtent(o).w / 2 : 0;
      const dist = round(o) ? Math.hypot(c.x - o.x, c.y - o.y) - rr : Math.hypot(c.x - nx, c.y - ny);
      if (dist >= r + MIN_GAP) continue;
    }
    problems.push(`${name}: ${solid[i].kind} ${solid[i].id} overlaps ${solid[j].kind} ${solid[j].id}`);
  }
  return problems;
}

export function checkModuleDef(def: ModuleDef): string[] {
  const problems: string[] = [];
  const ctxs: LayoutContext[] = [{ base: 'controller', deck: 1, channel: 1 }, { base: 'controller', deck: 2, channel: 2, mirrored: true }];
  if (!def.blurb || !def.origin) problems.push(`${def.type}: missing blurb/origin`);
  for (const params of paramSweep(def)) for (const ctx of ctxs) {
    const tag = `${def.type} ${JSON.stringify(params)}${ctx.mirrored ? ' mirrored' : ''}`;
    let a: ModuleLayout;
    try { a = def.layout(params, ctx); } catch (e) { problems.push(`${tag}: threw ${(e as Error).message}`); continue; }
    const b = def.layout(params, ctx);
    if (JSON.stringify(a) !== JSON.stringify(b)) problems.push(`${tag}: not deterministic`);
    if (a.provides.length === 0 && def.category !== 'single') problems.push(`${tag}: provides nothing`);
    problems.push(...layoutProblems(a, tag));
  }
  return problems;
}
