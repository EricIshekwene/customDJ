import { EDGE_MARGIN, GRID, findFreeSpot, fitChassisRaw, overLimits, snap, tryArrange } from './arrange';
import { BEVEL_LIMITS, BODY_LIMITS, MAX_OVERALL_HEIGHT, PUCK_FEET_LIMITS, REAR_LEGS, TILT_LIMITS, maxTilt, BASE_NAME, DEFAULT_LOOK, DROP_LIMITS, FEET_WIDTH_LIMITS, FRONT_EXTEND_LIMITS, MAX_CHANNELS, MAX_DECKS, MAX_MODULES, MAX_SECTIONS, MIN_SECTION, SIZE_LIMITS, clampToSurface, defaultChassis, defaultSystem, engravingLimits, faceAllowed, isHexColor, onTopSurface, shortName, surfaceInfo, surfaceOf, uid, wallSize } from './defaults';
import { getModuleDef } from './registry';
import { KNOWN_LINKS, wholeLinkOk } from './links/pins';
import { rectsOverlap, resolveBuild, resolveModule } from './resolve';
import type { BaseKind, Build, Chassis, ChassisSection, Engraving, Params, PlacedModule, ResolvedModule, SystemSpec } from './types';

const BASES: BaseKind[] = ['controller', 'player', 'mixer', 'turntable', 'addon'];
const FONTS: Engraving['font'][] = ['sans', 'mono', 'serif', 'script', 'stencil'];
const STYLES: Engraving['style'][] = ['engraved', 'printed', 'inlay'];

/** Every choice field and the values it may have. Anything else falls back to the default for the base, with a note. */
const MATERIALS: Chassis['material'][] = ['abs', 'polycarbonate', 'aluminum', 'steel'];
const FINISHES: Chassis['finish'][] = ['matte', 'satin', 'gloss', 'brushed', 'anodized'];
const PATTERNS: Chassis['skin']['pattern'][] = ['none', 'two-tone', 'stripe', 'carbon', 'camo', 'gradient', 'speckle', 'grid', 'wood', 'artwork'];
/** a picture id the app made (core/artwork.ts): 'art-' and lower-case letters or digits */
export const ART_ID = /^art-[a-z0-9]{6,40}$/;
const CHEEKS: Chassis['sideCheeks'][] = ['none', 'wood', 'aluminum', 'color'];
const MODES: SystemSpec['mode'][] = ['controller', 'standalone', 'hybrid'];
const AUDIO: SystemSpec['audio'][] = ['none', '2-out', '4-out', '4-in-4-out'];
const POWER: SystemSpec['power'][] = ['usb-bus', 'dc-adapter', 'internal-psu', 'battery'];
const END_CAP_CHOICES: NonNullable<Chassis['endCaps']>[] = ['none', 'rails', 'handles'];
const FEET_CHOICES: NonNullable<Chassis['feet']>[] = ['round', 'wedge', 'tall'];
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

interface ModuleFlags { rotReset: boolean; assignDropped: boolean; noPosition: boolean; snapped: boolean; faceDropped: boolean }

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
  // the surface the part sits on: only the three faces; anything else is the faceplate
  if (input.face === 'top' || input.face === 'front' || input.face === 'rear') m.face = input.face;
  else if (input.face !== undefined && input.face !== null) flags.faceDropped = true;
  return m;
}

function sanitizeEngraving(input: unknown, width: number): Engraving | null {
  if (!isObj(input) || typeof input.text !== 'string') return null;
  // the surface is kept exactly as given when it is one the app knows; anything else reads as the top panel
  const surface = input.surface === undefined || input.surface === null ? undefined : surfaceOf(input);
  return {
    id: typeof input.id === 'string' && input.id ? input.id : uid('e'),
    text: input.text,
    ...(surface !== undefined ? { surface } : {}),
    x: num(input.x, width / 2),
    y: num(input.y, 14),
    size: num(input.size, 7),
    rot: num(input.rot, 0),
    font: FONTS.includes(input.font as Engraving['font']) ? (input.font as Engraving['font']) : 'sans',
    style: STYLES.includes(input.style as Engraving['style']) ? (input.style as Engraving['style']) : 'engraved',
    color: str(input.color, '#e9e9ee'),
    letterSpacing: num(input.letterSpacing, 0.12),
    ...(typeof input.art === 'string' && ART_ID.test(input.art) ? { art: input.art } : {}),
    ...(typeof input.art === 'string' && ART_ID.test(input.art) && typeof input.artAspect === 'number' && Number.isFinite(input.artAspect)
      ? { artAspect: Math.round(Math.min(10, Math.max(0.1, input.artAspect)) * 100) / 100 } : {}),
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
  // the picture fields are not in the defaults (mergeOver keeps only default keys): copy them over, checked
  {
    const inSkin = isObj(input.chassis) && isObj(input.chassis.skin) ? input.chassis.skin : {};
    if (typeof inSkin.art === 'string') chassis.skin.art = inSkin.art;
    if (inSkin.fit === 'cover' || inSkin.fit === 'contain') chassis.skin.fit = inSkin.fit;
    for (const k of ['posX', 'posY'] as const) {
      const v = inSkin[k];
      if (typeof v === 'number' && Number.isFinite(v)) chassis.skin[k] = Math.min(1, Math.max(0, v));
    }
  }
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
  // a picture skin needs a picture id the app made; anything else is dropped (and an artwork skin without one is plain)
  if (chassis.skin.art !== undefined && !(typeof chassis.skin.art === 'string' && ART_ID.test(chassis.skin.art))) { delete chassis.skin.art; choicesFixed += 1; }
  if (chassis.skin.pattern === 'artwork' && !chassis.skin.art) { chassis.skin.pattern = 'none'; choicesFixed += 1; }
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
  const corner = clampTo(chassis.corner, BODY_LIMITS.corner); if (corner !== chassis.corner) { changes.push(`Corner radius limited to ${corner} mm`); chassis.corner = corner; }
  // round 15 (C1-6): every body number is clamped to the one table (BODY_LIMITS) the rules, the price and the 3D read
  for (const [key, label, unit] of [['feetHeight', 'Feet height', ' mm'], ['rearRise', 'Raised rear', ' mm'], ['rearRiseDepth', 'Raised rear depth', ''],
    ['trayInset', 'Bottom tray inset', ' mm'], ['trayHeight', 'Bottom tray height', '']] as const) {
    const cur = chassis[key];
    if (typeof cur !== 'number') continue;
    const v = clampTo(cur, BODY_LIMITS[key]);
    if (v !== cur) { changes.push(`${label} limited to ${v}${unit}`); chassis[key] = v; }
  }
  const tilt = clampTo(chassis.tilt, TILT_LIMITS); if (tilt !== chassis.tilt) { changes.push(`Tilt limited to ${tilt}°`); chassis.tilt = tilt; }
  // round 8: a tilt lifts the rear edge by depth x tan(tilt); it may not push the unit past the overall height limit
  const tiltRoom = maxTilt(chassis);
  if (chassis.tilt > tiltRoom) { changes.push(`Tilt limited to ${tiltRoom}° so the rear edge stays under ${MAX_OVERALL_HEIGHT} mm`); chassis.tilt = tiltRoom; }
  // round 7 body fields (core/BODY.md): kept only when present, so a build without them comes back without them
  const rawChassis = isObj(input.chassis) ? input.chassis : {};
  if (rawChassis.endCaps !== undefined && rawChassis.endCaps !== null) {
    if (END_CAP_CHOICES.includes(rawChassis.endCaps as NonNullable<Chassis['endCaps']>)) chassis.endCaps = rawChassis.endCaps as Chassis['endCaps'];
    else choicesFixed += 1;
  }
  if (rawChassis.feet !== undefined && rawChassis.feet !== null) {
    if (FEET_CHOICES.includes(rawChassis.feet as NonNullable<Chassis['feet']>)) chassis.feet = rawChassis.feet as Chassis['feet'];
    else choicesFixed += 1;
  }
  if (rawChassis.rearLegs !== undefined && rawChassis.rearLegs !== null) {
    if ((REAR_LEGS as readonly unknown[]).includes(rawChassis.rearLegs)) chassis.rearLegs = rawChassis.rearLegs as Chassis['rearLegs'];
    else choicesFixed += 1;
  }
  // round 10: width of the feet (0 to 70 mm, 0 = automatic)
  if (rawChassis.feetWidth !== undefined && rawChassis.feetWidth !== null) {
    if (typeof rawChassis.feetWidth === 'number' && Number.isFinite(rawChassis.feetWidth)) {
      chassis.feetWidth = Math.round(clampTo(rawChassis.feetWidth, FEET_WIDTH_LIMITS) * 10) / 10;
      if (chassis.feetWidth !== rawChassis.feetWidth) changes.push(`Feet width limited to ${chassis.feetWidth} mm`);
    } else choicesFixed += 1;
  }
  // round 11 likeness: ribbed front, front plates, end caps as feet (true or left out), puck feet (30..100 mm), LED strip colour
  for (const k of ['frontRibs', 'frontPlates', 'capFeet'] as const) {
    if (rawChassis[k] === true) chassis[k] = true;
    else if (rawChassis[k] !== undefined && rawChassis[k] !== null && rawChassis[k] !== false) choicesFixed += 1;
  }
  if (rawChassis.puckFeet !== undefined && rawChassis.puckFeet !== null && rawChassis.puckFeet !== 0) {
    if (typeof rawChassis.puckFeet === 'number' && Number.isFinite(rawChassis.puckFeet) && rawChassis.puckFeet > 0) {
      chassis.puckFeet = Math.round(clampTo(rawChassis.puckFeet, PUCK_FEET_LIMITS) * 10) / 10;
      if (chassis.puckFeet !== rawChassis.puckFeet) changes.push(`Puck feet limited to ${chassis.puckFeet} mm`);
    } else choicesFixed += 1;
  }
  if (rawChassis.ledStrip !== undefined && rawChassis.ledStrip !== null) {
    if (isHexColor(rawChassis.ledStrip)) chassis.ledStrip = rawChassis.ledStrip; else choicesFixed += 1;
  }
  if (typeof rawChassis.bevel === 'number' && Number.isFinite(rawChassis.bevel)) {
    chassis.bevel = clampTo(rawChassis.bevel, BEVEL_LIMITS);
    if (chassis.bevel !== rawChassis.bevel) changes.push(`Edge bevel limited to ${chassis.bevel} mm`);
  }
  if (rawChassis.sections !== undefined && rawChassis.sections !== null) {
    const cleaned = cleanSections(rawChassis.sections, chassis);
    chassis.sections = cleaned.sections;
    changes.push(...cleaned.notes);
  }

  const seen = new Set<string>();
  const modules: PlacedModule[] = [];
  let dropped = 0; let overflow = 0; let decksFixed = 0; let channelsFixed = 0; let paramsFixed = 0; let movedBack = 0;
  let rotReset = 0; let assignRead = 0; let snapped = 0; let faceFixed = 0; let wallFixed = 0;
  const unplaced = new Set<string>();
  for (const raw of input.modules) {
    if (modules.length >= MAX_MODULES) { overflow += 1; continue; }
    const flags: ModuleFlags = { rotReset: false, assignDropped: false, noPosition: false, snapped: false, faceDropped: false };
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
        } else if (p.type === 'color' && v !== '' && !(typeof v === 'string' && isHexColor(v))) {
          // R5-13: a colour is a css hex (or empty: follow the build colours); anything else goes back to the default
          delete m.params[p.key]; paramsFixed += 1;
        }
      }
    }
    // a face the part type does not allow: back onto the faceplate, in free space
    if (flags.faceDropped) faceFixed += 1;
    if (m.face !== undefined && m.face !== 'top' && def && !faceAllowed(def, m.face)) { delete m.face; faceFixed += 1; unplaced.add(m.id); }
    const onWall = m.face === 'front' || m.face === 'rear';
    if (onWall && m.rot !== 0) { m.rot = 0; if (!flags.rotReset) rotReset += 1; }
    const x = clampTo(m.x, [-FAR, chassis.width + FAR]); const y = clampTo(m.y, [-FAR, chassis.depth + FAR]);
    if (!onWall && (x !== m.x || y !== m.y)) { m.x = x; m.y = y; movedBack += 1; }
    // positions keep half-millimetre precision: hand-laid real-gear layouts sit finer than the 2 mm drag grid,
    // and snapping them made neighbours overlap. Dragging in the app still snaps to the grid.
    const gx = Math.round(m.x * 2) / 2; const gy = Math.round(m.y * 2) / 2;
    if (gx !== m.x || gy !== m.y) { m.x = gx; m.y = gy; snapped += 1; }
    if (onWall && def && !unplaced.has(m.id)) {
      // a front or rear part stays inside its wall (x from the body's left edge, y down from the wall's top edge)
      const wall = wallSize(chassis, m.face!);
      const size = resolveModule(m, def, { base, chassis } as Build).bounds;
      const half = (v: number): number => Math.round(v * 2) / 2;
      const wx = half(Math.max(wall.x0, Math.min(m.x, wall.x0 + wall.width - size.w)));
      const wy = half(Math.max(wall.y0, Math.min(m.y, wall.y0 + wall.height - size.h)));
      if (wx !== m.x || wy !== m.y) { m.x = wx; m.y = wy; wallFixed += 1; }
    }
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
  if (faceFixed) changes.push(s(faceFixed, '1 part was on a side of the body it cannot sit on and was put on the faceplate', '# parts were on a side of the body they cannot sit on and were put on the faceplate'));
  if (wallFixed) changes.push(s(wallFixed, '1 part on the front or rear wall was moved back inside the wall', '# parts on the front or rear wall were moved back inside the wall'));
  if (movedBack) changes.push(s(movedBack, '1 part was far outside the faceplate and was moved back', '# parts were far outside the faceplate and were moved back'));

  const MAX_ENGRAVINGS = 24;
  let engravingsFixed = 0;
  const allEngravings = input.engravings
    .map((e) => sanitizeEngraving(e, chassis.width))
    .filter((e): e is Engraving => e !== null);
  const engravings = allEngravings.slice(0, MAX_ENGRAVINGS).map((e) => {
    // far-away limits here; an engraving on a wall, a side or a part is clamped onto its own surface at the end (settleEngravings)
    const far = Math.max(chassis.width, chassis.depth) + FAR;
    const top = onTopSurface(e);
    const fixed: Engraving = {
      ...e,
      text: e.text.slice(0, 40),
      size: clampTo(e.size, [3, 40]),
      x: clampTo(e.x, top ? [-FAR, chassis.width + FAR] : [-far, far]),
      y: clampTo(e.y, top ? [-FAR, chassis.depth + FAR] : [-far, far]),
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
  // R5-13: the software list is short plain words (search chips), never an unbounded array
  const sw = Array.isArray(system.software) ? system.software : [];
  const software = [...new Set(sw.filter((v): v is string => typeof v === 'string' && v.trim() !== '').map((v) => v.trim().slice(0, MAX_SOFTWARE_NAME)))].slice(0, MAX_SOFTWARE);
  if (software.length !== sw.length || software.some((v, i) => v !== sw[i])) { if (sw.length > MAX_SOFTWARE || !Array.isArray(system.software)) changes.push(`Only the first ${MAX_SOFTWARE} software names were kept`); }
  system.software = software;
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
    name: shortName(str(input.name, BASE_NAME[base] ?? 'My build')),
    base,
    chassis,
    look,
    system,
    modules,
    engravings,
  };
  if (build.name !== input.name && typeof input.name === 'string' && input.name.length > NAME_LIMIT) changes.push(`The name was shortened to fit ${NAME_LIMIT} characters`);
  if (typeof input.templateId === 'string') build.templateId = input.templateId;
  const inspiredBy = sanitizeInspiredBy(input.inspiredBy);
  if (inspiredBy) build.inspiredBy = inspiredBy;
  if (input.handArranged === true) build.handArranged = true;
  build = replaceUnplaced(build, unplaced, changes);
  if (overflow) build = fitAfterCut(build, changes);
  build = keepOnBody(build, limitedSize, changes);
  build = settleEngravings(build, changes);
  // R5-13: whatever the layout steps did to the panels, they leave as a second pass would read them (idempotent)
  if (Array.isArray(build.chassis.sections) && build.chassis.sections.length > 0) {
    const again = cleanSections(build.chassis.sections, build.chassis);
    if (JSON.stringify(again.sections) !== JSON.stringify(build.chassis.sections)) {
      build = { ...build, chassis: { ...build.chassis, sections: again.sections.length ? again.sections : undefined } };
      if (!again.sections.length) delete build.chassis.sections;
      changes.push(...again.notes);
    }
  }
  // PINS14: the person's pins and the links they forced survive a reload and the build code (old builds have none)
  build = keepPinsAndOverrides(build, input.pins, input.overrides);
  return { build, changes };
}

const PIN_TARGET = /^(body\.[a-z]+|look\.[A-Za-z]+|engraving:\S{1,80}|part:\S{1,120})$/;
const PIN_FIELD = /^[A-Za-z][\w]{0,40}$/;
const LINK_ID = /^[a-z][a-z0-9-]{0,40}$/;
const MAX_PINS = 400;
const MAX_OVERRIDES = 120;

/**
 * PINS14: `pins` (well-formed targets, no repeats, parts that are still there, the most recent last) and `overrides`
 * (`{ link, ids }` with a link id and the ids of parts that are still there) are kept; anything else is dropped
 * silently (they are the person's history, never a reason to warn). Missing or empty: the keys stay absent.
 */
function keepPinsAndOverrides(build: Build, pinsIn: unknown, overridesIn: unknown): Build {
  const live = new Set(build.modules.map((m) => m.id));
  // 'part:<id>' or 'part:<id>.<field>' of a part that is still there (ids may hold dots: match the longest live id)
  const partOk = (t: string): boolean => {
    if (!t.startsWith('part:')) return true;
    const rest = t.slice(5);
    if (live.has(rest)) return true;
    const dot = rest.lastIndexOf('.');
    return dot > 0 && live.has(rest.slice(0, dot)) && PIN_FIELD.test(rest.slice(dot + 1));
  };
  let next = build;
  if (Array.isArray(pinsIn)) {
    const seen = new Set<string>();
    const pins: string[] = [];
    for (let i = pinsIn.length - 1; i >= 0 && pins.length < MAX_PINS; i--) {
      const t = pinsIn[i];
      if (typeof t !== 'string' || seen.has(t) || !PIN_TARGET.test(t) || !partOk(t)) continue;
      seen.add(t); pins.unshift(t);
    }
    if (pins.length) next = { ...next, pins };
  }
  if (Array.isArray(overridesIn)) {
    const overrides: Array<{ link: string; ids: string[] }> = [];
    for (const o of overridesIn) {
      if (overrides.length >= MAX_OVERRIDES) break;
      if (!o || typeof o !== 'object') continue;
      const { link, ids } = o as { link?: unknown; ids?: unknown };
      if (typeof link !== 'string' || !LINK_ID.test(link) || !KNOWN_LINKS.has(link) || !Array.isArray(ids)) continue;
      const kept = [...new Set(ids.filter((id): id is string => typeof id === 'string' && live.has(id)))].sort();
      if (ids.length > 0 && kept.length === 0) continue;
      // R7-10: no parts named is the whole link, allowed only for the body-level links (height, tilt, the band)
      if (kept.length === 0 && !wholeLinkOk(link)) continue;
      if (overrides.some((x) => x.link === link && x.ids.length === kept.length && x.ids.every((id, i) => id === kept[i]))) continue;
      overrides.push({ link, ids: kept });
    }
    if (overrides.length) next = { ...next, overrides };
  }
  return next;
}

/**
 * Engravings that are not on the faceplate (round 8): each is kept on its own surface (centre clamped onto it, text
 * size inside that surface's limits). One whose part is gone, or can no longer be engraved, moves to the top panel:
 * at the place the part's face was when the part is still there, otherwise at the centre of the faceplate.
 * An engraving that already obeys all of this is returned untouched (same object).
 */
/**
 * Settings saved by an older version, read as today's (ModuleDef.upgrade: a jog's old `center` becomes its centre
 * display, so the editor shows it and "Nothing" removes it). Pure; the same object when nothing changes. The store
 * runs it after sanitizeBuild on every load (startFrom, loadBuild, the saved build) and templates are built upgraded.
 * Not inside sanitizeBuild itself: library units must round-trip sanitize unchanged (core/library tests) until the
 * library builder upgrades too.
 */
export function upgradeBuild(b: Build): Build {
  let changed = false;
  const modules = b.modules.map((m) => {
    const up = getModuleDef(m.type)?.upgrade?.(m.params);
    if (!up || up === m.params) return m;
    changed = true;
    return { ...m, params: { ...up } };
  });
  return changed ? { ...b, modules } : b;
}

/** R5-13: at most this many software names, each at most this long */
export const MAX_SOFTWARE = 12;
export const MAX_SOFTWARE_NAME = 40;

export function settleEngravings(build: Build, changes?: string[]): Build {
  if (!build.engravings.some((e) => !onTopSurface(e))) return build;
  let orphans = 0; let clamped = 0;
  const c2 = (v: number): number => Math.round(v * 100) / 100;
  const engravings = build.engravings.map((e) => {
    const surface = surfaceOf(e);
    if (surface === 'top') return e;
    const info = surfaceInfo(build, surface);
    if (!info) {
      orphans += 1;
      const part = typeof surface === 'object' ? build.modules.find((m) => m.id === surface.part) : undefined;
      const at = part && part.face !== 'front' && part.face !== 'rear'
        ? { x: clampTo(part.x + e.x, [0, build.chassis.width]), y: clampTo(part.y + e.y, [0, build.chassis.depth]) }
        : { x: build.chassis.width / 2, y: build.chassis.depth / 2 };
      const { surface: _gone, ...rest } = e;
      return { ...rest, x: c2(at.x), y: c2(at.y) };
    }
    const at = clampToSurface(info, e.x, e.y);
    const size = clampTo(e.size, engravingLimits(build, surface));
    if (at.x === e.x && at.y === e.y && size === e.size) return e;
    clamped += 1;
    return { ...e, x: at.x, y: at.y, size };
  });
  const s = (n: number, one: string, many: string): string => (n === 1 ? one : many.replace('#', String(n)));
  if (orphans) changes?.push(s(orphans, '1 engraving was on a part that is gone and was moved to the top panel', '# engravings were on parts that are gone and were moved to the top panel'));
  if (clamped) changes?.push(s(clamped, '1 engraving was moved or resized to stay on its surface', '# engravings were moved or resized to stay on their surface'));
  return orphans || clamped ? { ...build, engravings } : build;
}

/** `inspiredBy` is kept only when it is well formed: three strings under 80 characters and a boolean flag */
function sanitizeInspiredBy(v: unknown): Build['inspiredBy'] | undefined {
  if (!isObj(v)) return undefined;
  const short = (x: unknown): x is string => typeof x === 'string' && x.length < 80;
  if (!short(v.id) || !short(v.brand) || !short(v.model) || typeof v.approximate !== 'boolean') return undefined;
  return { id: v.id, brand: v.brand, model: v.model, approximate: v.approximate };
}

/** the resolved faceplate parts (front and rear parts live on their own wall and are kept there by the clamp above) */
const tops = (build: Build): ResolvedModule[] => resolveBuild(build).modules.filter((m) => m.face === 'top');

/**
 * Faceplate panels as the app keeps them: at most MAX_SECTIONS, each a finite rectangle clipped to the faceplate
 * (a panel that ends under MIN_SECTION mm is left out), `drop` inside DROP_LIMITS, colour a css hex, finish one of
 * the finishes, ids unique. 0.01 mm precision. `notes` says what was corrected (empty = kept as given).
 */
export function cleanSections(input: unknown, chassis: { width: number; depth: number }): { sections: ChassisSection[]; notes: string[] } {
  const notes: string[] = [];
  if (!Array.isArray(input)) return { sections: [], notes: ['The faceplate panels could not be read and were left out'] };
  const out: ChassisSection[] = [];
  let dropped = 0; let fixed = 0;
  const seen = new Set<string>();
  const fin = (v: unknown): v is number => typeof v === 'number' && Number.isFinite(v);
  const c2 = (v: number): number => Math.round(v * 100) / 100;
  for (const raw of input) {
    if (out.length >= MAX_SECTIONS) break;
    if (!isObj(raw) || !fin(raw.x) || !fin(raw.y) || !fin(raw.w) || !fin(raw.h)) { dropped += 1; continue; }
    const x0 = c2(clampTo(raw.x, [0, chassis.width])); const y0 = c2(clampTo(raw.y, [0, chassis.depth]));
    const x1 = c2(clampTo(raw.x + raw.w, [0, chassis.width])); const y1 = c2(clampTo(raw.y + raw.h, [0, chassis.depth]));
    const w = c2(x1 - x0); const h = c2(y1 - y0);
    if (w < MIN_SECTION || h < MIN_SECTION) { dropped += 1; continue; }
    let changed = x0 !== raw.x || y0 !== raw.y || w !== raw.w || h !== raw.h;
    let id = typeof raw.id === 'string' && raw.id !== '' && raw.id.length <= 40 ? raw.id : '';
    if (id === '' || seen.has(id)) { id = uid('s'); changed = true; }
    seen.add(id);
    const sec: ChassisSection = { id, x: x0, y: y0, w, h };
    if (raw.drop !== undefined && raw.drop !== null) {
      if (fin(raw.drop)) { sec.drop = c2(clampTo(raw.drop, DROP_LIMITS)); if (sec.drop !== raw.drop) changed = true; } else changed = true;
    }
    if (raw.color !== undefined && raw.color !== null) { if (isHexColor(raw.color)) sec.color = raw.color; else changed = true; }
    if (raw.finish !== undefined && raw.finish !== null) { if (FINISHES.includes(raw.finish as Chassis['finish'])) sec.finish = raw.finish as Chassis['finish']; else changed = true; }
    // round 10: the mixer nose, kept and clamped (0 to 20 mm)
    if (raw.frontExtend !== undefined && raw.frontExtend !== null) {
      if (fin(raw.frontExtend)) { sec.frontExtend = c2(clampTo(raw.frontExtend, FRONT_EXTEND_LIMITS)); if (sec.frontExtend !== raw.frontExtend) changed = true; } else changed = true;
    }
    if (changed) fixed += 1;
    out.push(sec);
  }
  if (input.length - dropped > MAX_SECTIONS) notes.push(`Only the first ${MAX_SECTIONS} faceplate panels were kept`);
  if (dropped) notes.push(dropped === 1 ? '1 faceplate panel was unreadable or off the faceplate and was left out' : `${dropped} faceplate panels were unreadable or off the faceplate and were left out`);
  if (fixed) notes.push(fixed === 1 ? '1 faceplate panel was corrected (kept on the faceplate, depth within 20 mm, a readable colour)' : `${fixed} faceplate panels were corrected (kept on the faceplate, depth within 20 mm, a readable colour)`);
  return { sections: out, notes };
}

/** the longest build name that is kept */
export const NAME_LIMIT = 80;

/** true when two parts overlap or a part hangs off the body */
function untidy(build: Build): boolean {
  if (partsOffBody(build) > 0) return true;
  const rects = tops(build).map((m) => m.bounds);
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) if (rectsOverlap(rects[i], rects[j])) return true;
  return false;
}

/** every part in rows across the largest body, in the saved order; null when they do not all fit */
function packRows(build: Build): Build | null {
  const size = new Map(tops(build).map((m) => [m.placed.id, m.bounds]));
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
  return tops(build).filter((m) => m.bounds.x < -0.01 || m.bounds.y < -0.01 || m.bounds.x + m.bounds.w > width + 0.01 || m.bounds.y + m.bounds.h > depth + 0.01).length;
}

/**
 * After the body was limited to the largest size, parts may hang off it. A saved build must not come back broken:
 * the layout is shifted back onto the body when it fits as it is, otherwise it is arranged again (wrapped rows).
 * A build whose body was not limited is left exactly as it was saved.
 */
function keepOnBody(build: Build, limited: boolean, changes: string[]): Build {
  if (!limited || partsOffBody(build) === 0) return build;
  const size = `${build.chassis.width} × ${build.chassis.depth} mm`;
  const r = { modules: tops(build) };
  const minX = Math.min(...r.modules.map((m) => m.bounds.x)); const maxX = Math.max(...r.modules.map((m) => m.bounds.x + m.bounds.w));
  const minY = Math.min(...r.modules.map((m) => m.bounds.y)); const maxY = Math.max(...r.modules.map((m) => m.bounds.y + m.bounds.h));
  if (maxX - minX <= build.chassis.width - 2 * EDGE_MARGIN + 0.01 && maxY - minY <= build.chassis.depth - 2 * EDGE_MARGIN + 0.01) {
    // it fits: slide the whole layout back, keeping its shape
    const dx = Math.round((Math.min(Math.max(minX, EDGE_MARGIN), build.chassis.width - EDGE_MARGIN - (maxX - minX)) - minX) / GRID) * GRID;
    const dy = Math.round((Math.min(Math.max(minY, EDGE_MARGIN), build.chassis.depth - EDGE_MARGIN - (maxY - minY)) - minY) / GRID) * GRID;
    const moved = { ...build, modules: build.modules.map((m) => (m.face === 'front' || m.face === 'rear' ? m : { ...m, x: m.x + dx, y: m.y + dy })), engravings: build.engravings.map((e) => (onTopSurface(e) ? { ...e, x: e.x + dx, y: e.y + dy } : e)) };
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
