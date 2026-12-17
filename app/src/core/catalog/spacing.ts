/**
 * SPACING: how much air a part keeps around and between its controls.
 *
 *   roomy    = 30 % more air than standard
 *   standard = the part exactly as its layout function draws it (the default: nothing changes)
 *   compact  = real-gear pitch: gaps halved down to a finger-safe minimum, legends keep their room
 *   tight    = the densest pitch real gear ships at: legends go onto the caps (buttons, pads) or are dropped,
 *              section titles are dropped
 *
 * Control SIZES never change. Only the empty bands between controls and the padding to the footprint edge shrink
 * (or grow). The method is the same for every part, so every catalog part supports all four values:
 *   per axis, the extents of all controls are merged into occupied runs; every completely empty band between two
 *   runs is scaled, never below the minimum for the controls on either side of it; the edge padding is cut to the
 *   edge minimum. Controls inside one run keep their exact relative positions, so nothing that did not overlap
 *   before can overlap after.
 */
import { extentOf } from './helpers';
import type { ModuleDef, ModuleLayout, ParamDef, Primitive, PrimitiveKind } from '../types';

export type Spacing = 'roomy' | 'standard' | 'compact' | 'tight';
/** R4-11: no single part may be larger than the largest body (SIZE_LIMITS in core/defaults.ts: 1600 x 700 mm) */
export const PART_MAX_W = 1600;
export const PART_MAX_D = 700;
export const SPACINGS: Spacing[] = ['roomy', 'standard', 'compact', 'tight'];
/** the next denser spacing, or null at 'tight' */
export const denser = (s: Spacing): Spacing | null => (s === 'roomy' ? 'standard' : s === 'standard' ? 'compact' : s === 'compact' ? 'tight' : null);
export const asSpacing = (v: unknown): Spacing => (v === 'roomy' || v === 'compact' || v === 'tight' ? v : 'standard');

/** smallest clear gap between the edge of this control and its neighbour, mm: [compact, tight] */
export const MIN_CLEAR: Record<PrimitiveKind, [number, number]> = {
  knob: [7, 5], encoder: [7, 5], button: [3, 2], pad: [4, 3], fader: [5, 3.5], jog: [4.5, 3], screen: [3, 2],
  meter: [3, 2], touchstrip: [3, 2], switch: [4, 3], tonearm: [3, 2], xypad: [3, 2], label: [1.5, 1.5],
};
/** smallest padding from a control to the footprint edge, mm: [compact, tight]. A jog ends up diameter + 9 / + 6. */
export const MIN_EDGE: Record<PrimitiveKind, [number, number]> = {
  knob: [3.5, 2.5], encoder: [3.5, 2.5], button: [2.5, 1.5], pad: [2.5, 1.5], fader: [3, 2], jog: [4.5, 3], screen: [2.5, 1.5],
  meter: [2.5, 1.5], touchstrip: [2.5, 1.5], switch: [3, 2], tonearm: [2, 2], xypad: [2.5, 1.5], label: [1.5, 1.5],
};
/** share of a standard gap that is kept: compact halves it, tight keeps 30 % (never below MIN_CLEAR) */
export const GAP_SCALE: Record<Spacing, number> = { roomy: 1.3, standard: 1, compact: 0.5, tight: 0.3 };
/** room a printed legend above or below a control needs, mm (cap height 2.6 mm plus air) */
export const LEGEND_ROOM = 4;

const half = (v: number): number => Math.round(v * 2) / 2;

interface Span { lo: number; hi: number; kind: PrimitiveKind; legendLo: number; legendHi: number }

/** the area a primitive keeps to itself, as [x0, x1, y0, y1] in module coordinates */
function reserved(p: Primitive, layout: ModuleLayout, withLabels: boolean): [number, number, number, number] | null {
  if (p.kind === 'label') return withLabels ? [p.x, p.x, p.y - p.size / 2, p.y + p.size / 2] : null;
  if (p.kind === 'tonearm') {
    // the pivot base is the extent, but the tube, the headshell and the counterweight need their room too:
    // the arm keeps everything the module gave it, less a small rim
    const rim = 2;
    return [Math.min(rim, p.x), Math.max(layout.w - rim, p.x), Math.min(rim, p.y), Math.max(layout.d - rim, p.y)];
  }
  const e = extentOf(p);
  const swap = (p.rot ?? 0) % 180 !== 0;
  const w = swap ? e.h : e.w; const h = swap ? e.w : e.h;
  return [p.x - w / 2, p.x + w / 2, p.y - h / 2, p.y + h / 2];
}

function legendRoom(p: Primitive, side: 'above' | 'below' | 'left' | 'right'): number {
  if (!p.legend || p.kind === 'label') return 0;
  const pos = p.legendPos ?? 'above';
  if (pos !== side) return 0;
  return side === 'above' || side === 'below' ? LEGEND_ROOM : 2 + p.legend.length * 1.9;
}

/** piecewise-linear, monotone map of one axis: runs keep their size, bands and padding are rescaled */
function squeeze(spans: Span[], size: number, spacing: Spacing): { map: (v: number) => number; size: number } {
  if (spans.length === 0) return { map: (v) => v, size };
  const idx = spacing === 'tight' ? 1 : 0;
  const sorted = [...spans].sort((a, b) => a.lo - b.lo || a.hi - b.hi);
  const runs: Array<{ lo: number; hi: number; members: Span[] }> = [];
  for (const s of sorted) {
    const last = runs[runs.length - 1];
    if (last && s.lo <= last.hi + 0.01) { last.hi = Math.max(last.hi, s.hi); last.members.push(s); } else runs.push({ lo: s.lo, hi: s.hi, members: [s] });
  }
  const atLo = (r: typeof runs[number]): Span[] => r.members.filter((s) => s.lo <= r.lo + 0.01);
  const atHi = (r: typeof runs[number]): Span[] => r.members.filter((s) => s.hi >= r.hi - 0.01);
  const edge = (orig: number, border: Span[], legend: number): number => {
    if (orig <= 0) return orig;
    if (spacing === 'roomy') return half(orig * GAP_SCALE.roomy);
    const need = Math.max(...border.map((s) => MIN_EDGE[s.kind][idx])) + (spacing === 'tight' ? 0 : legend);
    return Math.min(orig, need);
  };
  const first = runs[0]; const last = runs[runs.length - 1];
  const lead = first.lo; const trail = size - last.hi;
  const newLead = edge(lead, atLo(first), Math.max(...atLo(first).map((s) => s.legendLo)));
  const newTrail = edge(trail, atHi(last), Math.max(...atHi(last).map((s) => s.legendHi)));
  const starts: number[] = [newLead];
  for (let i = 1; i < runs.length; i++) {
    const a = runs[i - 1]; const b = runs[i];
    const gap = b.lo - a.hi;
    let next: number;
    if (spacing === 'roomy') next = half(gap * GAP_SCALE.roomy);
    else {
      const clear = Math.max(...atHi(a).map((s) => MIN_CLEAR[s.kind][idx]), ...atLo(b).map((s) => MIN_CLEAR[s.kind][idx]));
      const legend = spacing === 'tight' ? 0 : Math.max(...atHi(a).map((s) => s.legendHi), ...atLo(b).map((s) => s.legendLo));
      next = Math.min(gap, half(Math.max(Math.min(gap, Math.max(clear, legend)), gap * GAP_SCALE[spacing])));
    }
    starts.push(starts[i - 1] + (a.hi - a.lo) + next);
  }
  const end = starts[runs.length - 1] + (last.hi - last.lo);
  const map = (v: number): number => {
    if (v <= first.lo) return lead > 0 ? newLead - (first.lo - v) * (newLead / lead) : v - first.lo + newLead;
    for (let i = 0; i < runs.length; i++) {
      const r = runs[i];
      if (v <= r.hi) return starts[i] + (v - r.lo);
      const n = runs[i + 1];
      if (n && v < n.lo) return starts[i] + (r.hi - r.lo) + ((v - r.hi) / (n.lo - r.hi)) * (starts[i + 1] - starts[i] - (r.hi - r.lo));
    }
    return trail > 0 ? end + (v - last.hi) * (newTrail / trail) : end + (v - last.hi);
  };
  return { map, size: end + newTrail };
}

/** A layout at another spacing. 'standard' returns the layout untouched (the same object). Pure and deterministic. */
export function applySpacing(layout: ModuleLayout, spacing: Spacing): ModuleLayout {
  if (spacing === 'standard') return layout;
  const tight = spacing === 'tight';
  // tight: section titles go, legends move onto the caps of buttons and pads and are dropped elsewhere
  const prims = tight
    ? layout.primitives.filter((p) => p.kind !== 'label').map((p): Primitive => {
      if (!p.legend || p.legendPos === 'on' || p.legendPos === 'none') return p;
      return { ...p, legendPos: p.kind === 'button' || p.kind === 'pad' ? 'on' : 'none' } as Primitive;
    })
    : layout.primitives;
  const xs: Span[] = []; const ys: Span[] = [];
  for (const p of prims) {
    const b = reserved(p, layout, true);
    if (!b) continue;
    if (p.kind !== 'label') xs.push({ lo: b[0], hi: b[1], kind: p.kind, legendLo: legendRoom(p, 'left'), legendHi: legendRoom(p, 'right') });
    ys.push({ lo: b[2], hi: b[3], kind: p.kind, legendLo: legendRoom(p, 'above'), legendHi: legendRoom(p, 'below') });
  }
  const sx = squeeze(xs, layout.w, spacing);
  const sy = squeeze(ys, layout.d, spacing);
  const q = (v: number): number => Math.round(v * 100) / 100;
  return {
    ...layout,
    w: q(sx.size),
    d: q(sy.size),
    primitives: prims.map((p) => ({ ...p, x: q(sx.map(p.x)), y: q(sy.map(p.y)) }) as Primitive),
  };
}

export const SPACING_PARAM: ParamDef = {
  key: 'spacing', label: 'Spacing', type: 'select', level: 'advanced', group: 'Layout', default: 'standard',
  help: 'How much air the controls keep between them. The controls themselves stay the same size. A very large part is drawn at a denser spacing when it would otherwise be bigger than the largest body (1600 by 700 mm).',
  options: [
    { value: 'roomy', label: 'Roomy', hint: 'Extra air between the controls. Easy on big hands.' },
    { value: 'standard', label: 'Standard', hint: 'Comfortable spacing with room for every label.' },
    { value: 'compact', label: 'Compact', hint: 'The spacing most real gear uses. Labels keep their place.' },
    { value: 'tight', label: 'Tight', hint: 'As dense as pocket-size gear. Labels move onto the caps or are left off.' },
  ],
};

/** Give a part the `spacing` setting. Safe to call twice. */
export function withSpacing(def: ModuleDef): ModuleDef {
  if (def.params.some((p) => p.key === 'spacing')) return def;
  const inner = def.layout;
  return {
    ...def,
    params: [...def.params, SPACING_PARAM],
    layout: (params, ctx) => {
      const base = inner(params, ctx);
      let s: Spacing | null = asSpacing(params.spacing);
      let out = applySpacing(base, s);
      // R4-11: a part that would outgrow the largest body at this spacing is drawn at the next denser one
      while ((out.w > PART_MAX_W || out.d > PART_MAX_D) && (s = denser(s)) !== null) out = applySpacing(base, s);
      return out;
    },
  };
}
