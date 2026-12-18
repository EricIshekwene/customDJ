/**
 * Deck catalog internals: every deck module lays its controls out around a local origin and calls
 * finish(), which measures the real extent of the controls (plus room for printed legends), adds the
 * 6 mm module padding and returns a tight footprint. No dead space, nothing can stick out.
 */
import type { ButtonPrim, Capability, LayoutContext, ModuleLayout, Primitive } from '../../types';
import { extentOf, mirrorLayout } from '../helpers';

/** module padding on every side, mm */
export const PAD = 6;
/** minimum clearance between neighbouring controls, mm */
export const GAP = 4;
/** room reserved for a legend printed above / below a control, mm */
export const LEG = 5;
/** room reserved for a second legend line (round 8), mm */
export const LEG2 = 3.5;
/** approximate printed width of one legend character, mm */
const CHAR_W = 1.6;

export const clamp = (v: number, lo: number, hi: number): number => (Number.isFinite(v) ? Math.min(hi, Math.max(lo, v)) : lo);

export function oneOf<T extends string>(v: string, allowed: readonly T[], fallback: T): T {
  return (allowed as readonly string[]).includes(v) ? (v as T) : fallback;
}

/** Small rubber / hard function button with the legend printed on the cap. */
export function btn(id: string, x: number, y: number, w: number, h: number, o: Partial<ButtonPrim> = {}): ButtonPrim {
  return { id, kind: 'button', x, y, w, h, shape: 'rect', style: 'rubber', led: 'single', legendPos: 'on', ...o };
}

interface Box { x0: number; y0: number; x1: number; y1: number }

/** The area a primitive needs, including its printed legend and fader scale marks. */
function reach(p: Primitive): Box {
  if (p.kind === 'label') {
    const w = p.text.length * p.size * 0.6;
    const h = Math.max(LEG, p.size * 1.3);
    const x0 = p.align === 'left' ? p.x : p.align === 'right' ? p.x - w : p.x - w / 2;
    return { x0, y0: p.y - h / 2, x1: x0 + w, y1: p.y + h / 2 };
  }
  const e = extentOf(p);
  const swap = (p.rot ?? 0) % 180 !== 0;
  let w = swap ? e.h : e.w;
  let h = swap ? e.w : e.h;
  if (p.kind === 'fader' && p.scale) { if (p.orientation === 'vertical') w += 8; else h += 8; }
  if (p.kind === 'jog' && p.ring === 'halo') { w += 4; h += 4; }
  const b: Box = { x0: p.x - w / 2, y0: p.y - h / 2, x1: p.x + w / 2, y1: p.y + h / 2 };
  const pos = p.legendPos ?? 'above';
  if (p.legend && pos !== 'on' && pos !== 'none') {
    const lw = p.legend.length * CHAR_W;
    if (pos === 'above' || pos === 'below') {
      if (pos === 'above') b.y0 -= LEG; else b.y1 += LEG;
      b.x0 = Math.min(b.x0, p.x - lw / 2);
      b.x1 = Math.max(b.x1, p.x + lw / 2);
    } else if (pos === 'left') b.x0 -= lw + 2;
    else b.x1 += lw + 2;
  }
  // round 8: a second legend line. It stacks under the first one when that is printed above or below the control,
  // and goes under the control when the first legend is on the cap (or there is none)
  if (p.legend2) {
    const lw2 = p.legend2.length * CHAR_W * 0.75;
    if (p.legend && pos === 'above') b.y0 -= LEG2;
    else if (pos === 'left' || pos === 'right') { if (pos === 'left') b.x0 = Math.min(b.x0, p.x - w / 2 - lw2 - 2); else b.x1 = Math.max(b.x1, p.x + w / 2 + lw2 + 2); }
    else b.y1 += LEG2;
    if (pos !== 'left' && pos !== 'right') { b.x0 = Math.min(b.x0, p.x - lw2 / 2); b.x1 = Math.max(b.x1, p.x + lw2 / 2); }
  }
  return b;
}

const r2 = (v: number): number => Math.round(v * 100) / 100;
const up05 = (v: number): number => Math.ceil(v * 2 - 1e-6) / 2;

/**
 * Normalise a free-form layout into a ModuleLayout: translate so the content starts at the padding,
 * size the footprint to content + padding, de-duplicate capabilities, and mirror when asked.
 * `keepOrder` lists groups of same-sized controls (left to right) whose reading order must survive
 * mirroring (A B C D stays A B C D, back stays left of forward).
 */
export function finish(prims: Primitive[], provides: Capability[], ctx: LayoutContext | undefined, keepOrder: string[][] = []): ModuleLayout {
  let x0 = Infinity; let y0 = Infinity; let x1 = -Infinity; let y1 = -Infinity;
  for (const p of prims) {
    const b = reach(p);
    x0 = Math.min(x0, b.x0); y0 = Math.min(y0, b.y0); x1 = Math.max(x1, b.x1); y1 = Math.max(y1, b.y1);
  }
  if (!Number.isFinite(x0)) { x0 = 0; y0 = 0; x1 = 0; y1 = 0; }
  const dx = PAD - x0; const dy = PAD - y0;
  const layout: ModuleLayout = {
    w: up05(x1 - x0 + PAD * 2),
    d: up05(y1 - y0 + PAD * 2),
    primitives: prims.map((p) => ({ ...p, x: r2(p.x + dx), y: r2(p.y + dy) }) as Primitive),
    provides: [...new Set(provides)],
  };
  if (!ctx?.mirrored) return layout;
  const m = mirrorLayout(layout);
  for (const p of m.primitives) p.x = r2(p.x);
  const byId = new Map(m.primitives.map((p) => [p.id, p]));
  for (const group of keepOrder) {
    const members = group.map((id) => byId.get(id)).filter((p): p is Primitive => p !== undefined);
    const spots = members.map((p) => ({ x: p.x, y: p.y })).reverse();
    members.forEach((p, i) => { p.x = spots[i].x; p.y = spots[i].y; });
  }
  return m;
}
