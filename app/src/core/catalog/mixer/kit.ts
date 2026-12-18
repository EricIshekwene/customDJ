/**
 * Tiny layout kit for the mixer / global / single-control modules.
 * Everything is an Item (a box with optional legend room on top); items are composed with
 * hgroup / vgroup and turned into a ModuleLayout with finish(). All sizes in millimetres.
 */
import type { Capability, KnobPrim, LayoutContext, ModuleLayout, ParamDef, Params, Primitive } from '../../types';
import { color, extentOf, mirrorLayout, num, opt, select, str } from '../helpers';

/** module padding on every side */
export const PAD = 6;
/** room reserved above a control for its printed legend */
export const LEGEND = 5;
/** minimum gap between neighbouring controls */
export const GAP = 4;

export const clamp = (v: number, lo: number, hi: number): number => Math.min(hi, Math.max(lo, Number.isFinite(v) ? v : lo));
const r2 = (v: number): number => Math.round(v * 100) / 100;
const c05 = (v: number): number => Math.ceil(v * 2 - 1e-9) / 2;

/** pick a value from a fixed list, falling back when the param holds anything else */
export function pick<T extends string>(p: Params, key: string, allowed: readonly T[], fallback: T): T {
  const v = str(p, key, fallback) as T;
  return allowed.includes(v) ? v : fallback;
}

/** preset select + exact range: returns the exact value when the preset is 'custom', else the preset number */
export function presetOr(p: Params, presetKey: string, exactKey: string, fallback: number, min: number, max: number): number {
  const preset = str(p, presetKey, String(fallback));
  const v = preset === 'custom' ? num(p, exactKey, fallback) : num(p, presetKey, fallback);
  return clamp(v, min, max);
}

type NoXY<T> = T extends Primitive ? Omit<T, 'x' | 'y'> : never;
export type Draft = NoXY<Primitive>;

export interface Item {
  w: number;
  h: number;
  /** legend room above the box */
  top: number;
  /** build primitives with the BOX centred on (x, y) */
  make(x: number, y: number): Primitive[];
}
type MaybeItem = Item | null | false | undefined;
const real = (items: MaybeItem[]): Item[] => items.filter((i): i is Item => Boolean(i));

export function item(d: Draft, top?: number): Item {
  const e = extentOf({ ...d, x: 0, y: 0 } as Primitive);
  const swap = (d.rot ?? 0) % 180 !== 0;
  const above = Boolean(d.legend) && (d.legendPos === undefined || d.legendPos === 'above');
  return {
    w: swap ? e.h : e.w, h: swap ? e.w : e.h, top: top ?? (above ? LEGEND + (d.legend2 ? 3.5 : 0) : 0),
    make: (x, y) => [{ ...d, x: r2(x), y: r2(y) } as Primitive],
  };
}

/** printed text that takes part in the flow (zero-extent primitive, but reserves its own line) */
export function labelItem(id: string, text: string, size = 3, weight: 'regular' | 'bold' = 'bold'): Item {
  return { w: 0, h: size + 1, top: 0, make: (x, y) => [{ id, kind: 'label', x: r2(x), y: r2(y), text, size, align: 'center', weight }] };
}

export const spacer = (w: number, h: number): Item => ({ w, h, top: 0, make: () => [] });

/** make an item at least minW wide (legend room left and right) */
export const widen = (it: Item, minW: number): Item => ({ ...it, w: Math.max(it.w, minW) });

/** items side by side, centres on one line. minCell widens narrow items so legends do not collide. */
export function hgroup(list: MaybeItem[], gap = GAP, minCell = 0): Item {
  const items = real(list);
  const cells = items.map((i) => Math.max(i.w, minCell));
  const w = cells.reduce((a, b) => a + b, 0) + gap * Math.max(0, items.length - 1);
  const h = Math.max(0, ...items.map((i) => i.h));
  const top = Math.max(0, ...items.map((i) => i.top - (h - i.h) / 2));
  return {
    w, h, top,
    make(x, y) {
      const out: Primitive[] = [];
      let cx = x - w / 2;
      items.forEach((it, i) => { out.push(...it.make(cx + cells[i] / 2, y)); cx += cells[i] + gap; });
      return out;
    },
  };
}

/** items stacked top to bottom on one centre line; each item's legend room is kept above it */
export function vgroup(list: MaybeItem[], gap = GAP): Item {
  const items = real(list);
  const w = Math.max(0, ...items.map((i) => i.w));
  const h = items.reduce((a, it, i) => a + it.h + (i > 0 ? it.top + gap : 0), 0);
  return {
    w, h, top: items[0]?.top ?? 0,
    make(x, y) {
      const out: Primitive[] = [];
      let cy = y - h / 2;
      items.forEach((it, i) => { if (i > 0) cy += it.top; out.push(...it.make(x, cy + it.h / 2)); cy += it.h + gap; });
      return out;
    },
  };
}

/** footprint = content + padding. minW lets a module keep a fixed strip width / hand room. */
export function finish(root: Item, provides: Capability[], ctx: LayoutContext, o: { minW?: number; mirror?: boolean } = {}): ModuleLayout {
  const w = c05(Math.max(root.w + PAD * 2, o.minW ?? 0));
  const d = c05(root.top + root.h + PAD * 2);
  const layout: ModuleLayout = { w, d, primitives: root.make(w / 2, PAD + root.top + root.h / 2), provides: [...new Set(provides)] };
  return ctx.mirrored && o.mirror !== false ? mirrorLayout(layout) : layout;
}

/* ---------- shared params ---------- */

export const KNOB_CAPS = ['soft-touch', 'chroma', 'aluminum', 'fat', 'slim', 'pointer'] as const;
export type KnobCap = KnobPrim['cap'];

export const knobCapParam = (def: KnobCap = 'soft-touch'): ParamDef => select('knobCap', 'Knob caps', 'Look', def, [
  opt('soft-touch', 'Soft touch', 'Rubberised grip, the club standard'),
  opt('chroma', 'Chrome ring', 'Soft cap with a shiny metal collar'),
  opt('aluminum', 'Solid aluminium', 'Cool, heavy, hi-fi feel'),
  opt('fat', 'Fat', 'Chunky cap that is easy to grab'),
  opt('slim', 'Slim', 'Narrow cap, more finger room'),
  opt('pointer', 'Pointer', 'Classic chicken-head style, position readable at a glance'),
], { help: 'The shape and material of the knob caps.' });

export const knobColorParam = (): ParamDef => color('knobColor', 'Knob colour');

export const FADER_TECHS = ['carbon', 'conductive-plastic', 'magnetic'] as const;
export const faderTechParam = (key: string, label: string, def: (typeof FADER_TECHS)[number]): ParamDef => select(key, label, 'Feel', def, [
  opt('carbon', 'Carbon track', 'Budget fader, wears with heavy use'),
  opt('conductive-plastic', 'Conductive plastic', 'Smooth pro-grade fader with a long life'),
  opt('magnetic', 'Magnetic (contactless)', 'Scratch-grade: nothing touches, so nothing wears out'),
], { help: 'What is inside the fader. It changes the feel, the lifespan and the price.' });

/** round 12: the fader's body size. 'mini' = the 10 mm pocket-mixer fader with a small cap (FaderPrim.mini) */
export const faderSizeParam = (): ParamDef => select('faderSize', 'Fader size', 'Size', 'standard', [
  opt('standard', 'Standard (16 mm)', 'The club fader: a 16 mm wide body and a full-size cap'),
  opt('mini', 'Mini (10 mm)', 'The slim fader pocket mixers use: a 10 mm body and a small cap. Pair it with a short length'),
], { help: 'How wide the fader body and its cap are.' });
/** `{ mini: true }` when the part's faderSize is 'mini', else nothing (keeps old builds byte for byte) */
export const miniOf = (p: Params): { mini?: true } => (str(p, 'faderSize', 'standard') === 'mini' ? { mini: true } : {});

/* ---- round 8: one colour for every light of a level meter (white, blue or green on some club gear) ---- */
const METER_COLOURS: Record<string, string | undefined> = { classic: undefined, white: '#f2f4f8', blue: '#3b9dff', green: '#2bff6a' };
export const meterColourParam = (): ParamDef => select('ledColor', 'Light colour', 'Look', 'classic', [
  opt('classic', 'Green, amber, red', 'Green for safe, amber for loud, red for too loud.'),
  opt('white', 'White', 'All white, as on some battle mixers.'), opt('blue', 'Blue'), opt('green', 'Green'),
], { help: 'The colour of the lights in the meter.' });
export const meterColourOf = (p: Params): { color?: string } => { const c = METER_COLOURS[str(p, 'ledColor', 'classic')]; return c ? { color: c } : {}; };
