import { EDGE_MARGIN, GRID, findFreeSpot, fitChassisRaw, overLimits, snap, tryArrange } from './arrange';
import { BASE_NAME, DEFAULT_LOOK, MAX_CHANNELS, MAX_DECKS, MAX_MODULES, SIZE_LIMITS, defaultChassis, defaultSystem, uid } from './defaults';
import { getModuleDef } from './registry';
import { rectsOverlap, resolveBuild } from './resolve';
import type { BaseKind, Build, Chassis, Engraving, Params, PlacedModule, SystemSpec } from './types';

const BASES: BaseKind[] = ['controller', 'player', 'mixer', 'turntable', 'addon'];
const FONTS: Engraving['font'][] = ['sans', 'mono', 'serif', 'script', 'stencil'];
const STYLES: Engraving['style'][] = ['engraved', 'printed', 'inlay'];

/** Every choice field and the values it may have. Anything else falls back to the default for the base, with a note. */
const MATERIALS: Chassis['material'][] = ['abs', 'polycarbonate', 'aluminum', 'steel'];
const FINISHES: Chassis['finish'][] = ['matte', 'satin', 'gloss', 'brushed', 'anodized'];
const PATTERNS: Chassis['skin']['pattern'][] = ['none', 'two-tone', 'stripe', 'carbon', 'camo', 'gradient', 'speckle', 'grid', 'wood'];
const CHEEKS: Chassis['sideCheeks'][] = ['none', 'wood', 'aluminum', 'color'];
const MODES: SystemSpec['mode'][] = ['controller', 'standalone', 'hybrid'];
const AUDIO: SystemSpec['audio'][] = ['none', '2-out', '4-out', '4-in-4-out'];
const POWER: SystemSpec['power'][] = ['usb-bus', 'dc-adapter', 'internal-psu'];
const MASTER_OUT: SystemSpec['masterOut'] = ['xlr', 'rca', 'trs'];
const HEADPHONES: SystemSpec['headphones'] = ['6.35', '3.5'];
/** the range of the "Pattern scale" slider */
export const SKIN_SCALE_LIMITS = [0.25, 4] as const;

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

interface ModuleFlags { rotReset: boolean; assignDropped: boolean; noPosition: boolean; snapped: boolean }

function sanitizeModule(input: unknown, flags: ModuleFlags): PlacedModule | null {
  if (!isObj(input) || typeof input.type !== 'string' || input.type === '') return null;
  const rot = input.rot === 90 || input.rot === 180 || input.rot === 270 ? input.rot : 0;
  if (input.rot !== undefined && input.rot !== null && input.rot !== rot) flags.rotReset = true;
  const finite = (v: unknown): v is number => typeof v === 'number' && Number.isFinite(v);
  // a position that is not a number cannot be kept: the part is put back in free space afterwards
  if (!finite(input.x) || !finite(input.y)) flags.noPosition = true;
  const m: PlacedModule = {
    id: typeof input.id === 'string' && input.id ? input.id : uid('m'),
    type: input.type,
    x: finite(input.x) ? input.x : 0,
    y: finite(input.y) ? input.y : 0,
    rot,
    params: sanitizeParams(input.params),
  };
  // a deck or channel given as a numeric string ("2") is read as that number; anything else is dropped (with a note)
  for (const key of ['deck', 'channel'] as const) {
    const v = input[key];
    if (v === undefined || v === null) continue;
    if (finite(v)) m[key] = v;
    else if (typeof v === 'string' && v.trim() !== '' && Number.isFinite(Number(v))) { m[key] = Number(v); flags.assignDropped = true; }
    else flags.assignDropped = true;
  }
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
  // choice fields: only values the controls offer
  let choicesFixed = 0;
  const choice = <T extends object, K extends keyof T>(obj: T, key: K, allowed: readonly T[K][], fallback: T[K]): void => {
    if (!allowed.includes(obj[key])) { obj[key] = fallback; choicesFixed += 1; }
  };
  choice(chassis, 'material', MATERIALS, dc.material);
  choice(chassis, 'finish', FINISHES, dc.finish);
  choice(chassis, 'faceMaterial', MATERIALS, dc.faceMaterial);
  choice(chassis, 'faceFinish', FINISHES, dc.faceFinish);
  choice(chassis, 'sideCheeks', CHEEKS, dc.sideCheeks);
  choice(chassis.skin, 'pattern', PATTERNS, dc.skin.pattern);
  const scale = clampTo(chassis.skin.scale, SKIN_SCALE_LIMITS);
  if (scale !== chassis.skin.scale) { changes.push(`Pattern scale limited to ${scale}×`); chassis.skin.scale = scale; }
  if (!(chassis.width > 0)) chassis.width = dc.width;
  if (!(chassis.depth > 0)) chassis.depth = dc.depth;
  if (!(chassis.height > 0)) chassis.height = dc.height;
  let limitedSize = false;
  for (const [key, label] of [['width', 'Width'], ['depth', 'Depth'], ['height', 'Height']] as const) {
    const lim = SIZE_LIMITS[key];
    const v = clampTo(chassis[key], lim);
    if (v !== chassis[key]) {
      if (chassis[key] > lim[1] && key !== 'height') limitedSize = true;
      changes.push(`${label} ${chassis[key] > lim[1] ? 'limited' : 'raised'} to ${v} mm (was ${Math.round(chassis[key])} mm)`); chassis[key] = v;
    }
  }
  const corner = clampTo(chassis.corner, [0, 60]); if (corner !== chassis.corner) { changes.push(`Corner radius limited to ${corner} mm`); chassis.corner = corner; }
  const tilt = clampTo(chassis.tilt, [0, 30]); if (tilt !== chassis.tilt) { changes.push(`Tilt limited to ${tilt}°`); chassis.tilt = tilt; }

  const seen = new Set<string>();
  const modules: PlacedModule[] = [];
  let dropped = 0; let overflow = 0; let decksFixed = 0; let channelsFixed = 0; let paramsFixed = 0; let movedBack = 0;
  let rotReset = 0; let assignRead = 0; let snapped = 0;
  const unplaced = new Set<string>();
  for (const raw of input.modules) {
    if (modules.length >= MAX_MODULES) { overflow += 1; continue; }
    const flags: ModuleFlags = { rotReset: false, assignDropped: false, noPosition: false, snapped: false };
    const m = sanitizeModule(raw, flags);
    if (!m) { dropped += 1; continue; }
    if (seen.has(m.id)) m.id = uid('m');
    seen.add(m.id);
    if (flags.rotReset) rotReset += 1;
    if (flags.assignDropped) assignRead += 1;
    if (flags.noPosition) unplaced.add(m.id);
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
        } else if (p.type === 'toggle' && typeof v !== 'boolean') {
          // an on/off setting stored as text or a number: read it as on/off
          m.params[p.key] = v === 'true' || v === 'on' || v === '1' || v === 1; paramsFixed += 1;
        } else if (p.type === 'text' && typeof v === 'string' && v.length > 80) {
          m.params[p.key] = v.slice(0, 80); paramsFixed += 1;
        }
      }
    }
    const x = clampTo(m.x, [-FAR, chassis.width + FAR]); const y = clampTo(m.y, [-FAR, chassis.depth + FAR]);
    if (x !== m.x || y !== m.y) { m.x = x; m.y = y; movedBack += 1; }
    // positions keep half-millimetre precision: hand-laid real-gear layouts sit finer than the 2 mm drag grid,
    // and snapping them made neighbours overlap. Dragging in the app still snaps to the grid.
    const gx = Math.round(m.x * 2) / 2; const gy = Math.round(m.y * 2) / 2;
    if (gx !== m.x || gy !== m.y) { m.x = gx; m.y = gy; snapped += 1; }
    modules.push(m);
  }
  const s = (n: number, one: string, many: string): string => (n === 1 ? one : many.replace('#', String(n)));
  if (overflow) changes.push(`This code had ${MAX_MODULES + overflow} parts. Kept the first ${MAX_MODULES}, the most a build can hold.`);
  if (dropped) changes.push(s(dropped, '1 unreadable part was left out', '# unreadable parts were left out'));
  if (decksFixed) changes.push(s(decksFixed, `1 part was moved onto deck 1 to ${MAX_DECKS} (the most this builder supports)`, `# parts were moved onto decks 1 to ${MAX_DECKS} (the most this builder supports)`));
  if (channelsFixed) changes.push(s(channelsFixed, `1 part was moved onto channel 1 to ${MAX_CHANNELS}`, `# parts were moved onto channels 1 to ${MAX_CHANNELS}`));
  if (paramsFixed) changes.push(s(paramsFixed, '1 setting was outside its allowed range and was corrected', '# settings were outside their allowed range and were corrected'));
  if (rotReset) changes.push(s(rotReset, '1 part had a rotation that is not a quarter turn and was set straight', '# parts had a rotation that is not a quarter turn and were set straight'));
  if (assignRead) changes.push(s(assignRead, '1 part had a deck or channel that was not a number and it was corrected', '# parts had a deck or channel that was not a number and they were corrected'));
  if (snapped) changes.push(s(snapped, '1 part position was rounded to half a millimetre', '# part positions were rounded to half a millimetre'));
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
  const ds = defaultSystem(base);
  const system = mergeOver(ds, input.system);
  choice(system, 'mode', MODES, ds.mode);
  choice(system, 'audio', AUDIO, ds.audio);
  choice(system, 'power', POWER, ds.power);
  for (const [key, allowed] of [['masterOut', MASTER_OUT], ['headphones', HEADPHONES]] as const) {
    const list = system[key] as string[];
    const kept = [...new Set(list.filter((v) => (allowed as readonly string[]).includes(v)))];
    if (kept.length !== list.length) {
      // unknown sockets are left out; when nothing readable is left, the default sockets for this base come back
      (system as unknown as Record<string, string[]>)[key] = kept.length || list.every((v) => (allowed as readonly string[]).includes(v)) ? kept : [...ds[key]];
      choicesFixed += 1;
    }
  }
  if (choicesFixed) changes.push(s(choicesFixed, '1 choice was not one this builder offers and was set back to the default', '# choices were not ones this builder offers and were set back to the default'));
  // optional count: MIDI sockets on add-on units and older gear
  const midiIn = isObj(input.system) ? (input.system as Record<string, unknown>).midiPorts : undefined;
  if (typeof midiIn === 'number' && Number.isFinite(midiIn)) system.midiPorts = clampTo(Math.round(midiIn), [0, 8]);
  for (const key of ['micInputs', 'lineInputs', 'phonoInputs', 'mediaSlots', 'usbPorts'] as const) {
    const v = clampTo(Math.round(system[key]), [0, 8]);
    if (v !== system[key]) { changes.push('A connector count was outside 0 to 8 and was corrected'); system[key] = v; }
  }
  let build: Build = {
    schema: 1,
    id: typeof input.id === 'string' && input.id ? input.id : uid('build'),
    name: str(input.name, BASE_NAME[base] ?? 'My build').slice(0, 80),
    base,
    chassis,
    look,
    system,
    modules,
    engravings,
  };
  if (typeof input.templateId === 'string') build.templateId = input.templateId;
  const inspiredBy = sanitizeInspiredBy(input.inspiredBy);
  if (inspiredBy) build.inspiredBy = inspiredBy;
  build = replaceUnplaced(build, unplaced, changes);
  if (overflow) build = fitAfterCut(build, changes);
  build = keepOnBody(build, limitedSize, changes);
  return { build, changes };
}

/** `inspiredBy` is kept only when it is well formed: three strings under 80 characters and a boolean flag */
function sanitizeInspiredBy(v: unknown): Build['inspiredBy'] | undefined {
  if (!isObj(v)) return undefined;
  const short = (x: unknown): x is string => typeof x === 'string' && x.length < 80;
  if (!short(v.id) || !short(v.brand) || !short(v.model) || typeof v.approximate !== 'boolean') return undefined;
  return { id: v.id, brand: v.brand, model: v.model, approximate: v.approximate };
}

/** true when two parts overlap or a part hangs off the body */
function untidy(build: Build): boolean {
  if (partsOffBody(build) > 0) return true;
  const rects = resolveBuild(build).modules.map((m) => m.bounds);
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) if (rectsOverlap(rects[i], rects[j])) return true;
  return false;
}

/** every part in rows across the largest body, in the saved order; null when they do not all fit */
function packRows(build: Build): Build | null {
  const r = resolveBuild(build);
  const size = new Map(r.modules.map((m) => [m.placed.id, m.bounds]));
  const maxW = SIZE_LIMITS.width[1] - EDGE_MARGIN; const maxD = SIZE_LIMITS.depth[1] - EDGE_MARGIN;
  let x = EDGE_MARGIN; let y = EDGE_MARGIN; let rowH = 0;
  const modules: PlacedModule[] = [];
  for (const m of build.modules) {
    const s = size.get(m.id);
    if (!s) { modules.push(m); continue; }
    if (x > EDGE_MARGIN && x + s.w > maxW) { x = EDGE_MARGIN; y = snap(y + rowH + 6); rowH = 0; }
    if (x + s.w > maxW || y + s.h > maxD) return null;
    modules.push({ ...m, x, y });
    x = Math.ceil((x + s.w + 6) / GRID) * GRID; rowH = Math.max(rowH, s.h);
  }
  const out = fitChassisRaw({ ...build, modules }, true);
  return overLimits(out.chassis) ? null : out;
}

/**
 * A code that was cut to the largest part count rarely still makes a layout: the kept parts are arranged again so
 * they fit (auto-arrange, else plain rows). When not even that fits in the largest body, only as many parts as do
 * fit are kept, and the note says how many.
 */
function fitAfterCut(build: Build, changes: string[]): Build {
  if (!untidy(build)) return build;
  const fit = (b: Build): Build | null => { const a = tryArrange(b); return a && !untidy(a) ? a : packRows(b); };
  const all = fit(build);
  if (all) { changes.push('The kept parts were arranged again so they fit.'); return all; }
  // largest count from the front of the list that fits
  let lo = 0; let hi = build.modules.length; let best: Build = { ...build, modules: [] };
  while (lo < hi) {
    const mid = Math.ceil((lo + hi) / 2);
    const cand = fit({ ...build, modules: build.modules.slice(0, mid) });
    if (cand) { lo = mid; best = cand; } else hi = mid - 1;
  }
  changes.push(`Only ${lo} of them fit on the largest body (${SIZE_LIMITS.width[1]} × ${SIZE_LIMITS.depth[1]} mm), so the rest were left out. The layout was arranged again.`);
  return best;
}

/** Parts that came without a readable position are put in free space one by one (never stacked on one spot). */
function replaceUnplaced(build: Build, unplaced: Set<string>, changes: string[]): Build {
  if (unplaced.size === 0) return build;
  let out: Build = { ...build, modules: build.modules.filter((m) => !unplaced.has(m.id)) };
  for (const m of build.modules) {
    if (!unplaced.has(m.id)) continue;
    const probe = resolveBuild({ ...out, modules: [...out.modules, m] }).modules.find((x) => x.placed.id === m.id);
    if (!probe) { out = { ...out, modules: [...out.modules, m] }; continue; } // unknown type: nothing to place
    const spot = findFreeSpot(resolveBuild(out), probe.bounds.w, probe.bounds.h);
    out = { ...out, modules: [...out.modules, { ...m, x: spot.x, y: spot.y }] };
  }
  // keep the saved order of the parts
  const byId = new Map(out.modules.map((m) => [m.id, m]));
  out = { ...out, modules: build.modules.map((m) => byId.get(m.id) ?? m) };
  const n = unplaced.size;
  let note = n === 1 ? '1 part had no readable position and was placed in free space' : `${n} parts had no readable position and were placed in free space`;
  // no room on the body for all of them: lay everything out again, or grow the body up to the limit
  const hangs = partsOffBody(out) > 0;
  if (hangs) {
    const arranged = tryArrange(out);
    const grown = fitChassisRaw(out, false);
    if (arranged) { out = arranged; note = n === 1 ? '1 part had no readable position, so the layout was arranged again' : `${n} parts had no readable position, so the layout was arranged again`; }
    else if (!overLimits(grown.chassis)) out = grown;
  }
  changes.push(note);
  return out;
}

function partsOffBody(build: Build): number {
  const { width, depth } = build.chassis;
  return resolveBuild(build).modules.filter((m) => m.bounds.x < -0.01 || m.bounds.y < -0.01 || m.bounds.x + m.bounds.w > width + 0.01 || m.bounds.y + m.bounds.h > depth + 0.01).length;
}

/**
 * After the body was limited to the largest size, parts may hang off it. A saved build must not come back broken:
 * the layout is shifted back onto the body when it fits as it is, otherwise it is arranged again (wrapped rows).
 * A build whose body was not limited is left exactly as it was saved.
 */
function keepOnBody(build: Build, limited: boolean, changes: string[]): Build {
  if (!limited || partsOffBody(build) === 0) return build;
  const size = `${build.chassis.width} × ${build.chassis.depth} mm`;
  const r = resolveBuild(build);
  const minX = Math.min(...r.modules.map((m) => m.bounds.x)); const maxX = Math.max(...r.modules.map((m) => m.bounds.x + m.bounds.w));
  const minY = Math.min(...r.modules.map((m) => m.bounds.y)); const maxY = Math.max(...r.modules.map((m) => m.bounds.y + m.bounds.h));
  if (maxX - minX <= build.chassis.width - 2 * EDGE_MARGIN + 0.01 && maxY - minY <= build.chassis.depth - 2 * EDGE_MARGIN + 0.01) {
    // it fits: slide the whole layout back, keeping its shape
    const dx = Math.round((Math.min(Math.max(minX, EDGE_MARGIN), build.chassis.width - EDGE_MARGIN - (maxX - minX)) - minX) / GRID) * GRID;
    const dy = Math.round((Math.min(Math.max(minY, EDGE_MARGIN), build.chassis.depth - EDGE_MARGIN - (maxY - minY)) - minY) / GRID) * GRID;
    const moved = { ...build, modules: build.modules.map((m) => ({ ...m, x: m.x + dx, y: m.y + dy })), engravings: build.engravings.map((e) => ({ ...e, x: e.x + dx, y: e.y + dy })) };
    if (partsOffBody(moved) === 0) { changes.push(`The parts were moved back onto the ${size} body`); return moved; }
  }
  const arranged = tryArrange(build);
  if (arranged) { changes.push(`The parts did not fit on the largest body as they were, so the layout was arranged again (${arranged.chassis.width} × ${arranged.chassis.depth} mm)`); return arranged; }
  changes.push(`Some parts do not fit on the largest body (${size}). Remove parts or make them smaller.`);
  return build;
}

/** sanitizeBuildReport without the list of changes */
export function sanitizeBuild(input: unknown): Build | null {
  return sanitizeBuildReport(input).build;
}
