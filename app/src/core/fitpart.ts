/**
 * Round 12 (user test R10-3): one small part added to a real unit must not blow the body up.
 *
 * `smallerVersions` lists the versions of a part that keep every control and job it has (same controls by role and
 * kind, same capabilities) but take less faceplate: hot cues in two rows instead of one, smaller buttons, a shorter
 * fader. An add that finds no free spot for the part as asked tries these before it grows the body.
 */
import { isControl } from './primitives';
import { fillParams } from './resolve';
import type { Build, ModuleDef, ModuleLayout, ParamValue, Params } from './types';

export interface SmallerVersion {
  /** the part's params with the one change applied */
  params: Params;
  key: string;
  value: ParamValue;
  /** "arrangement set to Two rows", for the toast */
  label: string;
  w: number;
  h: number;
}

/** what a person keeps of a part: its controls (kind and job) and what it gives the build */
const signature = (l: ModuleLayout): string =>
  [
    l.primitives.filter(isControl).map((p) => `${p.kind}:${p.role ?? ''}`).sort().join(','),
    [...new Set(l.provides)].sort().join(','),
  ].join('|');

/**
 * Versions of `def` with `params` that change one setting (a select in the Size or Layout group) and keep the same
 * controls and jobs, smaller in area than the part as asked, the closest to it first (largest area first).
 * `rot` is the part's rotation (90 / 270 swap w and h).
 */
export function smallerVersions(b: Build, def: ModuleDef, params: Params, ctx: { deck?: number; channel?: number; mirrored?: boolean; rot?: number } = {}): SmallerVersion[] {
  const lay = (p: Params): ModuleLayout | null => {
    try { return def.layout(fillParams(def, p), { base: b.base, deck: ctx.deck, channel: ctx.channel, mirrored: ctx.mirrored }); } catch { return null; }
  };
  const swap = ((ctx.rot ?? 0) % 180) !== 0;
  const size = (l: ModuleLayout): { w: number; h: number } => (swap ? { w: l.d, h: l.w } : { w: l.w, h: l.d });
  const base = lay(params);
  if (!base) return [];
  const sig = signature(base);
  const area0 = base.w * base.d;
  const filled = fillParams(def, params);
  const out: SmallerVersion[] = [];
  for (const pd of def.params) {
    if (pd.type !== 'select' || !pd.options || (pd.group !== 'Size' && pd.group !== 'Layout')) continue;
    if (pd.visibleIf && !pd.visibleIf.in.includes(filled[pd.visibleIf.key])) continue;
    for (const o of pd.options) {
      if (o.value === filled[pd.key] || o.value === 'custom') continue;
      const next = { ...params, [pd.key]: o.value };
      const l = lay(next);
      if (!l || l.w * l.d > area0 * 0.92 || signature(l) !== sig) continue;
      out.push({ params: next, key: pd.key, value: o.value, label: `${pd.label.toLowerCase()} set to ${o.label}`, ...size(l) });
    }
  }
  return out.sort((a, c) => c.w * c.h - a.w * a.h);
}
