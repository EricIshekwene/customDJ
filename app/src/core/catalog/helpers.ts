/**
 * Shared helpers for catalog modules (owned by the session parent — catalog tasks import, never edit).
 *
 * ROLE VOCABULARY (Primitive.role) — use these exact strings so rules, labels and colours line up:
 *  deck:    play, cue, sync, shift, jog, tempo, tempo-range, keylock, pitch-bend-minus, pitch-bend-plus,
 *           loop-in, loop-out, loop-auto, loop-half, loop-double, reloop, beatjump-back, beatjump-fwd,
 *           hotcue-<n>, pad-<n>, pad-mode-<n>, stem-<n>, stem-fx, load, needle, search-back, search-fwd,
 *           track-prev, track-next, deck-select, slip, censor, vinyl, quantize, display
 *  channel: trim, eq-hi, eq-himid, eq-mid, eq-lowmid, eq-low, filter, channel-fader, cue-select,
 *           xfader-assign, fx-assign, meter-channel, input-select
 *  global:  xfader, xfader-curve, xfader-reverse, master-level, booth-level, phones-level, phones-mix,
 *           mic-level, mic-eq-hi, mic-eq-low, mic-on, fx-select, fx-param-<n>, fx-on, fx-beats, fx-paddle,
 *           fx-depth, browse, back, view, load-<deck>, meter-master, display, custom
 */
import { primExtent } from '../primitives';
import type { ModuleLayout, ParamDef, ParamOption, Params, Primitive } from '../types';

/** Physical extent of a control as the catalog lays it out: primExtent, plus non-square pads (`w` x `h`, round 7). */
export function extentOf(p: Primitive): { w: number; h: number } {
  if (p.kind === 'pad' && typeof p.w === 'number' && typeof p.h === 'number') return { w: p.w, h: p.h };
  return primExtent(p);
}

export const num = (p: Params, key: string, fallback = 0): number => {
  const v = p[key];
  return typeof v === 'number' ? v : typeof v === 'string' && v !== '' && !Number.isNaN(Number(v)) ? Number(v) : fallback;
};
export const str = (p: Params, key: string, fallback = ''): string => (p[key] === undefined ? fallback : String(p[key]));
export const bool = (p: Params, key: string, fallback = false): boolean => (p[key] === undefined ? fallback : Boolean(p[key]));
/** colour param: '' means "inherit the build's global look" -> undefined */
export const colorOr = (p: Params, key: string): string | undefined => {
  const v = str(p, key);
  return v ? v : undefined;
};

export const opt = (value: string, label: string, hint?: string): ParamOption => ({ value, label, hint });

/** Param builders keep module files short and consistent. */
export const select = (key: string, label: string, group: string, def: string, options: ParamOption[], extra: Partial<ParamDef> = {}): ParamDef =>
  ({ key, label, type: 'select', level: 'basic', group, default: def, options, ...extra });
export const range = (key: string, label: string, group: string, def: number, min: number, max: number, step: number, unit: string, extra: Partial<ParamDef> = {}): ParamDef =>
  ({ key, label, type: 'range', level: 'advanced', group, default: def, min, max, step, unit, ...extra });
export const toggle = (key: string, label: string, group: string, def: boolean, extra: Partial<ParamDef> = {}): ParamDef =>
  ({ key, label, type: 'toggle', level: 'basic', group, default: def, ...extra });
export const color = (key: string, label: string, group = 'Look', extra: Partial<ParamDef> = {}): ParamDef =>
  ({ key, label, type: 'color', level: 'advanced', group, default: '', help: 'Leave empty to follow the build colours.', ...extra });
export const text = (key: string, label: string, group: string, def = '', extra: Partial<ParamDef> = {}): ParamDef =>
  ({ key, label, type: 'text', level: 'advanced', group, default: def, ...extra });

/** Flip a layout left<->right (for right-hand decks). Legends on the left/right swap sides too. */
export function mirrorLayout(l: ModuleLayout): ModuleLayout {
  return {
    ...l,
    primitives: l.primitives.map((p): Primitive => {
      const flipped = { ...p, x: l.w - p.x } as Primitive;
      if (flipped.legendPos === 'left') flipped.legendPos = 'right';
      else if (flipped.legendPos === 'right') flipped.legendPos = 'left';
      if (flipped.kind === 'label' && flipped.align !== 'center') flipped.align = flipped.align === 'left' ? 'right' : 'left';
      return flipped;
    }),
  };
}

/** Round to 0.5 mm so layouts stay tidy and deterministic. */
export const r05 = (v: number): number => Math.round(v * 2) / 2;
