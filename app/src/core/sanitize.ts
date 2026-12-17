import { DEFAULT_LOOK, MAX_CHANNELS, MAX_DECKS, MAX_MODULES, SIZE_LIMITS, defaultChassis, defaultSystem, uid } from './defaults';
import { getModuleDef } from './registry';
import type { BaseKind, Build, Engraving, Params, PlacedModule } from './types';

const BASES: BaseKind[] = ['controller', 'player', 'mixer'];
const FONTS: Engraving['font'][] = ['sans', 'mono', 'serif', 'script', 'stencil'];
const STYLES: Engraving['style'][] = ['engraved', 'printed', 'inlay'];

const isObj = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);
const num = (v: unknown, fallback: number): number => (typeof v === 'number' && Number.isFinite(v) ? v : fallback);
const str = (v: unknown, fallback: string): string => (typeof v === 'string' ? v : fallback);

/** Copy of `defaults` where every key present in `input` with the same kind of value (string, number, boolean, array) wins. */
function mergeOver<T extends object>(defaults: T, input: unknown): T {
  const out = { ...defaults } as Record<string, unknown>;
  if (!isObj(input)) return out as T;
  for (const key of Object.keys(out)) {
    const d = out[key];
    const v = input[key];
    if (v === undefined || v === null) continue;
    if (Array.isArray(d)) { if (Array.isArray(v)) out[key] = v.filter((x) => typeof x === 'string'); continue; }
    if (isObj(d)) continue; // nested objects are merged by the caller
    if (typeof v === typeof d && (typeof v !== 'number' || Number.isFinite(v))) out[key] = v;
  }
  return out as T;
}

function sanitizeParams(input: unknown): Params {
  const out: Params = {};
  if (!isObj(input)) return out;
  for (const [k, v] of Object.entries(input)) {
    if (typeof v === 'string' || typeof v === 'boolean' || (typeof v === 'number' && Number.isFinite(v))) out[k] = v;
  }
  return out;
}

function sanitizeModule(input: unknown): PlacedModule | null {
  if (!isObj(input) || typeof input.type !== 'string' || input.type === '') return null;
  const rot = input.rot === 90 || input.rot === 180 || input.rot === 270 ? input.rot : 0;
  const m: PlacedModule = {
    id: typeof input.id === 'string' && input.id ? input.id : uid('m'),
    type: input.type,
    x: num(input.x, 0),
    y: num(input.y, 0),
    rot,
    params: sanitizeParams(input.params),
  };
  if (typeof input.deck === 'number' && Number.isFinite(input.deck)) m.deck = input.deck;
  if (typeof input.channel === 'number' && Number.isFinite(input.channel)) m.channel = input.channel;
  if (typeof input.mirrored === 'boolean') m.mirrored = input.mirrored;
  return m;
}

function sanitizeEngraving(input: unknown, width: number): Engraving | null {
  if (!isObj(input) || typeof input.text !== 'string') return null;
  return {
    id: typeof input.id === 'string' && input.id ? input.id : uid('e'),
    text: input.text,
    x: num(input.x, width / 2),
    y: num(input.y, 14),
    size: num(input.size, 7),
    rot: num(input.rot, 0),
    font: FONTS.includes(input.font as Engraving['font']) ? (input.font as Engraving['font']) : 'sans',
    style: STYLES.includes(input.style as Engraving['style']) ? (input.style as Engraving['style']) : 'engraved',
    color: str(input.color, '#e9e9ee'),
    letterSpacing: num(input.letterSpacing, 0.12),
  };
}

export interface SanitizeReport {
  /** null when the input is not a build at all */
  build: Build | null;
  /** plain-language list of what was clamped or dropped, for the user ("Width limited to 1600 mm") */
  changes: string[];
}

const clampTo = (v: number, [lo, hi]: readonly [number, number]): number => Math.min(Math.max(v, lo), hi);
/** an engraving may sit this far outside the faceplate at most (the rules flag it; it must not be astronomically far) */
const FAR = 200;

/**
 * Turn anything (a stored build, a pasted build code) into a Build that cannot crash the app, and say what was changed.
 * Accepted: an object with `schema: 1`, a known `base`, and arrays for `modules` and `engravings`.
 * Chassis, skin, look and system are merged over the defaults for that base; modules without a type are dropped.
 * Sizes are clamped to SIZE_LIMITS, deck / channel numbers to MAX_DECKS / MAX_CHANNELS, the part count to
 * MAX_MODULES, numeric settings to the range their control allows, positions to the neighbourhood of the faceplate.
 */
export function sanitizeBuildReport(input: unknown): SanitizeReport {
  const changes: string[] = [];
  if (!isObj(input) || input.schema !== 1) return { build: null, changes };
  if (!BASES.includes(input.base as BaseKind)) return { build: null, changes };
  if (!Array.isArray(input.modules) || !Array.isArray(input.engravings)) return { build: null, changes };
  const base = input.base as BaseKind;
  const dc = defaultChassis(base);
  const chassis = mergeOver(dc, input.chassis);
  chassis.skin = mergeOver(dc.skin, isObj(input.chassis) ? input.chassis.skin : undefined);
  if (!(chassis.width > 0)) chassis.width = dc.width;
  if (!(chassis.depth > 0)) chassis.depth = dc.depth;
  if (!(chassis.height > 0)) chassis.height = dc.height;
  for (const [key, label] of [['width', 'Width'], ['depth', 'Depth'], ['height', 'Height']] as const) {
    const lim = SIZE_LIMITS[key];
    const v = clampTo(chassis[key], lim);
    if (v !== chassis[key]) { changes.push(`${label} ${chassis[key] > lim[1] ? 'limited' : 'raised'} to ${v} mm (was ${Math.round(chassis[key])} mm)`); chassis[key] = v; }
  }
  const corner = clampTo(chassis.corner, [0, 60]); if (corner !== chassis.corner) { changes.push(`Corner radius limited to ${corner} mm`); chassis.corner = corner; }
  const tilt = clampTo(chassis.tilt, [0, 30]); if (tilt !== chassis.tilt) { changes.push(`Tilt limited to ${tilt}°`); chassis.tilt = tilt; }

  const seen = new Set<string>();
  const modules: PlacedModule[] = [];
  let dropped = 0; let overflow = 0; let decksFixed = 0; let channelsFixed = 0; let paramsFixed = 0; let movedBack = 0;
  for (const raw of input.modules) {
    if (modules.length >= MAX_MODULES) { overflow += 1; continue; }
    const m = sanitizeModule(raw);
    if (!m) { dropped += 1; continue; }
    if (seen.has(m.id)) m.id = uid('m');
    seen.add(m.id);
    if (m.deck !== undefined) {
      const d = clampTo(Math.round(m.deck), [1, MAX_DECKS]);
      if (d !== m.deck) { m.deck = d; decksFixed += 1; }
    }
    if (m.channel !== undefined) {
      const c = clampTo(Math.round(m.channel), [1, MAX_CHANNELS]);
      if (c !== m.channel) { m.channel = c; channelsFixed += 1; }
    }
    // settings: numbers stay inside the range their control allows, choices must be one of the options
    const def = getModuleDef(m.type);
    if (def) {
      for (const p of def.params) {
        const v = m.params[p.key];
        if (v === undefined) continue;
        if (p.type === 'range') {
          const n = typeof v === 'number' ? v : Number(v);
          if (!Number.isFinite(n)) { delete m.params[p.key]; paramsFixed += 1; continue; }
          const c = clampTo(n, [p.min ?? -Infinity, p.max ?? Infinity]);
          if (c !== v) { m.params[p.key] = c; paramsFixed += 1; }
        } else if (p.type === 'select' && p.options && !p.options.some((o) => o.value === String(v))) {
          delete m.params[p.key]; paramsFixed += 1;
        } else if (p.type === 'text' && typeof v === 'string' && v.length > 80) {
          m.params[p.key] = v.slice(0, 80); paramsFixed += 1;
        }
      }
    }
    const x = clampTo(m.x, [-FAR, chassis.width + FAR]); const y = clampTo(m.y, [-FAR, chassis.depth + FAR]);
    if (x !== m.x || y !== m.y) { m.x = x; m.y = y; movedBack += 1; }
    modules.push(m);
  }
  const s = (n: number, one: string, many: string): string => (n === 1 ? one : many.replace('#', String(n)));
  if (overflow) changes.push(`Only the first ${MAX_MODULES} parts were loaded (${overflow} more were left out)`);
  if (dropped) changes.push(s(dropped, '1 unreadable part was left out', '# unreadable parts were left out'));
  if (decksFixed) changes.push(s(decksFixed, `1 part was moved onto deck 1 to ${MAX_DECKS} (the most this builder supports)`, `# parts were moved onto decks 1 to ${MAX_DECKS} (the most this builder supports)`));
  if (channelsFixed) changes.push(s(channelsFixed, `1 part was moved onto channel 1 to ${MAX_CHANNELS}`, `# parts were moved onto channels 1 to ${MAX_CHANNELS}`));
  if (paramsFixed) changes.push(s(paramsFixed, '1 setting was outside its allowed range and was corrected', '# settings were outside their allowed range and were corrected'));
  if (movedBack) changes.push(s(movedBack, '1 part was far outside the faceplate and was moved back', '# parts were far outside the faceplate and were moved back'));

  const MAX_ENGRAVINGS = 24;
  let engravingsFixed = 0;
  const allEngravings = input.engravings
    .map((e) => sanitizeEngraving(e, chassis.width))
    .filter((e): e is Engraving => e !== null);
  const engravings = allEngravings.slice(0, MAX_ENGRAVINGS).map((e) => {
    const fixed: Engraving = {
      ...e,
      text: e.text.slice(0, 40),
      size: clampTo(e.size, [3, 40]),
      x: clampTo(e.x, [-FAR, chassis.width + FAR]),
      y: clampTo(e.y, [-FAR, chassis.depth + FAR]),
      letterSpacing: clampTo(e.letterSpacing, [-0.1, 1]),
    };
    if (fixed.text !== e.text || fixed.size !== e.size || fixed.x !== e.x || fixed.y !== e.y || fixed.letterSpacing !== e.letterSpacing) engravingsFixed += 1;
    return fixed;
  });
  if (allEngravings.length > MAX_ENGRAVINGS) changes.push(`Only the first ${MAX_ENGRAVINGS} engravings were loaded`);
  if (engravingsFixed) changes.push(s(engravingsFixed, '1 engraving was shortened, resized or moved back', '# engravings were shortened, resized or moved back'));

  const look = mergeOver(DEFAULT_LOOK, input.look);
  look.glow = clampTo(look.glow, [0, 1]);
  const system = mergeOver(defaultSystem(base), input.system);
  for (const key of ['micInputs', 'lineInputs', 'phonoInputs', 'mediaSlots', 'usbPorts'] as const) {
    const v = clampTo(Math.round(system[key]), [0, 8]);
    if (v !== system[key]) { changes.push('A connector count was outside 0 to 8 and was corrected'); system[key] = v; }
  }
  const build: Build = {
    schema: 1,
    id: typeof input.id === 'string' && input.id ? input.id : uid('build'),
    name: str(input.name, base === 'controller' ? 'My controller' : base === 'player' ? 'My player' : 'My mixer').slice(0, 80),
    base,
    chassis,
    look,
    system,
    modules,
    engravings,
  };
  if (typeof input.templateId === 'string') build.templateId = input.templateId;
  return { build, changes };
}

/** sanitizeBuildReport without the list of changes */
export function sanitizeBuild(input: unknown): Build | null {
  return sanitizeBuildReport(input).build;
}
