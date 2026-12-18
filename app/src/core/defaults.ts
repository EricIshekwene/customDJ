import { getModuleDef } from './registry';
import type { BaseKind, Build, Chassis, ChassisSection, Engraving, EngravingSurface, Look, ModuleFace, Params, PlacedModule, SystemSpec } from './types';

let counter = 0;
export function uid(prefix = 'm'): string {
  counter += 1;
  return `${prefix}_${Date.now().toString(36)}${counter.toString(36)}${Math.random().toString(36).slice(2, 5)}`;
}

export const DEFAULT_LOOK: Look = {
  accent: '#ff5a1f',
  capColor: '#1b1b1d',
  buttonColor: '#232326',
  padColor: '#2a2a2e',
  legendColor: '#c9c9cf',
  legends: true,
  glow: 0.8,
};

export function defaultChassis(base: BaseKind): Chassis {
  const size =
    base === 'controller' ? { width: 680, depth: 360, height: 48 }
    : base === 'player' ? { width: 330, depth: 420, height: 90 }
    : base === 'turntable' ? { width: 453, depth: 353, height: 110 }
    : base === 'addon' ? { width: 320, depth: 220, height: 40 }
    : { width: 320, depth: 400, height: 95 };
  return {
    ...size,
    corner: 10,
    material: 'abs',
    finish: 'matte',
    color: '#151517',
    faceColor: '#1c1c1f',
    faceMaterial: 'aluminum',
    faceFinish: 'brushed',
    skin: { pattern: 'none', colorA: '#1c1c1f', colorB: '#ff5a1f', scale: 1 },
    sideCheeks: 'none',
    cheekColor: '#7a4a25',
    tilt: 0,
    // one-to-one body fields, all "off" (they are in the default chassis so that save and reload keeps them)
    rearRise: 0,
    rearRiseDepth: 0,
    rearRiseShape: 'wedge',
    trayColor: '',
    trayInset: 0,
    trayHeight: 0.4,
    feetHeight: 4,
  };
}

/** The one-to-one body fields of a chassis with every default filled in (old builds have none of them). */
export interface BodyShape {
  rearRise: number; rearRiseDepth: number; rearRiseShape: 'wedge' | 'step';
  /** '' = same colour as the body */
  trayColor: string; trayInset: number; trayHeight: number; feetHeight: number;
  /** true when the body has a raised rear section to draw */
  raised: boolean;
  /** true when the bottom tray differs from the top shell (own colour or set in) */
  twoTone: boolean;
  /** faceplate panels, cleaned (see sectionsOf); [] = one plain plate */
  sections: ChassisSection[];
  endCaps: 'none' | 'rails' | 'handles';
  feet: 'round' | 'wedge' | 'tall';
  /** round 8: tilt in degrees (0 to 15), the mm it lifts the rear edge, the chosen rear support and the top-edge chamfer */
  tilt: number;
  tiltRise: number;
  rearLegs: 'auto' | 'legs' | 'wedge' | 'none';
  bevel: number;
  /** round 11 likeness (BODY.md section 21): ribbed front wall, framed front plates, end caps as feet, puck feet (mm, 0 = off), LED strip colour ('' = none) */
  frontRibs: boolean; frontPlates: boolean; capFeet: boolean; puckFeet: number; ledStrip: string;
}
const lim = (v: unknown, lo: number, hi: number, d: number): number => (typeof v === 'number' && Number.isFinite(v) ? Math.min(Math.max(v, lo), hi) : d);
export function bodyShape(c: Partial<Chassis>): BodyShape {
  const rearRise = bodyLimit('rearRise', c.rearRise, 0);
  const rearRiseDepth = bodyLimit('rearRiseDepth', c.rearRiseDepth, 0);
  const trayColor = typeof c.trayColor === 'string' ? c.trayColor : '';
  const trayInset = bodyLimit('trayInset', c.trayInset, 0);
  return {
    rearRise, rearRiseDepth, rearRiseShape: c.rearRiseShape === 'step' ? 'step' : 'wedge',
    trayColor, trayInset, trayHeight: bodyLimit('trayHeight', c.trayHeight, 0.4), feetHeight: bodyLimit('feetHeight', c.feetHeight, 4),
    raised: rearRise > 0 && rearRiseDepth > 0,
    twoTone: trayInset > 0 || (trayColor !== '' && trayColor.toLowerCase() !== String(c.color ?? '').toLowerCase()),
    sections: sectionsOf(c),
    endCaps: c.endCaps === 'rails' || c.endCaps === 'handles' ? c.endCaps : 'none',
    feet: c.feet === 'wedge' || c.feet === 'tall' ? c.feet : 'round',
    tilt: bodyLimit('tilt', c.tilt, 0),
    tiltRise: bodyLimit('tilt', c.tilt, 0) > 0 ? Math.round(lim(c.depth, 0, BODY_LIMITS.depth[1], 0) * Math.tan((bodyLimit('tilt', c.tilt, 0) * Math.PI) / 180) * 10) / 10 : 0,
    rearLegs: c.rearLegs === 'legs' || c.rearLegs === 'wedge' || c.rearLegs === 'none' ? c.rearLegs : 'auto',
    bevel: bodyLimit('bevel', c.bevel, 0),
    // round 11 likeness
    frontRibs: c.frontRibs === true, frontPlates: c.frontPlates === true, capFeet: c.capFeet === true,
    puckFeet: typeof c.puckFeet === 'number' && c.puckFeet >= PUCK_FEET_LIMITS[0] ? lim(c.puckFeet, PUCK_FEET_LIMITS[0], PUCK_FEET_LIMITS[1], 0) : 0,
    ledStrip: typeof c.ledStrip === 'string' && isHexColor(c.ledStrip) ? c.ledStrip : '',
  };
}
/** round 11 likeness: `chassis.puckFeet` diameter range, mm */
export const PUCK_FEET_LIMITS = [30, 100] as const;

/* ------------------------------------------------------------------ */
/* Round 7 body contract: sections and walls (core/BODY.md)            */
/* ------------------------------------------------------------------ */

/** most faceplate panels one body can carry */
export const MAX_SECTIONS = 12;
/** a section's `drop` stays inside this range, mm (+ = recessed, - = raised) */
export const DROP_LIMITS = [-20, 20] as const;
/** round 10: a section's `frontExtend` (the mixer nose) stays inside this range, mm */
export const FRONT_EXTEND_LIMITS = [0, 20] as const;
/** round 10: `chassis.feetWidth` stays inside this range, mm (0 = automatic) */
export const FEET_WIDTH_LIMITS = [0, 70] as const;
/** the smallest panel that is kept, mm (each side) */
export const MIN_SECTION = 4;
/** a part on the front or rear wall keeps this far (mm) from the wall's top and bottom edge and from its ends */
export const WALL_MARGIN = 2;
/** `chassis.endCaps` and `chassis.feet` choices, for pickers */
export const END_CAPS = ['none', 'rails', 'handles'] as const;
export const FEET = ['round', 'wedge', 'tall'] as const;

/** a css hex colour: #rgb or #rrggbb */
export const isHexColor = (v: unknown): v is string => typeof v === 'string' && /^#([0-9a-f]{3}|[0-9a-f]{6})$/i.test(v);

/** The sections of a chassis that can be drawn: finite rectangles with a size, at most MAX_SECTIONS. Never throws on old or odd data. */
export function sectionsOf(c: Partial<Chassis>): ChassisSection[] {
  if (!Array.isArray(c.sections)) return [];
  const ok = (v: unknown): v is number => typeof v === 'number' && Number.isFinite(v);
  return c.sections.filter((s) => s && typeof s === 'object' && ok(s.x) && ok(s.y) && ok(s.w) && ok(s.h) && s.w > 0 && s.h > 0).slice(0, MAX_SECTIONS);
}

/**
 * The section a faceplate point (mm from the faceplate's top-left) lies in, or null. Where sections overlap the LATER
 * one in the list wins (it is drawn on top). A point exactly on a shared border belongs to the section that starts there.
 */
export function sectionAt(chassis: Partial<Chassis>, x: number, y: number): ChassisSection | null {
  const list = sectionsOf(chassis);
  for (let i = list.length - 1; i >= 0; i--) {
    const s = list[i];
    if (x >= s.x && x < s.x + s.w && y >= s.y && y < s.y + s.h) return s;
  }
  return null;
}

/** mm the faceplate surface at a point lies below (+) or above (-) the main plate: the `drop` of the section there, 0 outside every section */
export function dropAt(chassis: Partial<Chassis>, x: number, y: number): number {
  return lim(sectionAt(chassis, x, y)?.drop, DROP_LIMITS[0], DROP_LIMITS[1], 0);
}

export interface WallSize {
  /** usable width of the wall, mm: `x0` .. `x0 + width` in wall x (mm from the body's left edge as the DJ sees it) */
  width: number;
  /** usable height, mm: `y0` .. `y0 + height` in wall y (mm down from the wall's top edge) */
  height: number;
  x0: number;
  y0: number;
  /** the whole wall, mm (the rear wall includes a raised rear section) */
  fullWidth: number;
  fullHeight: number;
}

/**
 * Width and usable height of the front or rear wall. The usable band leaves WALL_MARGIN at the top and the ends
 * (the rounded corners when they are larger), stops above a bottom tray that is set in (parts cannot sit across the
 * step), and keeps controls clear of the table when the feet are lower than 4 mm. Never negative.
 */
export function wallSize(chassis: Partial<Chassis>, face: ModuleFace): WallSize {
  const shape = bodyShape(chassis);
  const fullWidth = lim(chassis.width, 0, SIZE_LIMITS.width[1], 0);
  const shell = lim(chassis.height, 0, SIZE_LIMITS.height[1], 0);
  const fullHeight = shell + (face === 'rear' && shape.raised ? shape.rearRise : 0);
  const x0 = Math.min(fullWidth / 2, Math.max(WALL_MARGIN, lim(chassis.corner, 0, 60, 0)));
  // an inset tray takes the lower share of the shell; a low body on low feet keeps a finger's room over the table
  const tray = shape.trayInset > 0 ? shell * shape.trayHeight : 0;
  const bottom = Math.max(WALL_MARGIN, tray, 4 - shape.feetHeight);
  return {
    width: Math.max(0, fullWidth - 2 * x0), height: Math.max(0, fullHeight - WALL_MARGIN - bottom),
    x0, y0: WALL_MARGIN, fullWidth, fullHeight,
  };
}

/** the surface a placed part sits on ('top' when missing or unreadable) */

/**
 * Round 13 (LIB12: the Xone:92 style's back wall): how sockets of these sizes fit along a wall, in one row or in two
 * rows of their OWN heights. The old check stacked two rows only when the wall took two of the tallest socket; real
 * back panels put the tall sockets (XLR, mic combo) in one row and stack the short ones (RCA, jacks, MIDI) in the
 * other, so a row is as tall as its tallest socket. Returns the fewest rows that fit (1 or 2), the width they need
 * (cut-outs plus `gap` between neighbours; the narrowest arrangement when nothing fits) and whether it fits.
 * `core/system` `socketsFit` can use it for its rows and `minWidth` (the 3D strip and the arranger follow socketsFit).
 */
export function packSocketRows(sizes: Array<{ w: number; h: number }>, wall: { width: number; height: number }, gap: number): { rows: number; width: number; fits: boolean } {
  const list = sizes.filter((s) => Number.isFinite(s.w) && Number.isFinite(s.h) && s.w > 0 && s.h > 0);
  if (list.length === 0) return { rows: 0, width: 0, fits: true };
  const tallest = Math.max(...list.map((s) => s.h));
  const oneRow = list.reduce((a, s) => a + s.w, 0) + (list.length - 1) * gap;
  const heightFits = tallest <= wall.height + 0.01;
  if (oneRow <= wall.width + 0.01 || list.length === 1) return { rows: 1, width: oneRow, fits: heightFits && oneRow <= wall.width + 0.01 };
  // two rows: the first row is as tall as the tallest socket; a socket may go to the second row when both rows fit
  const room = wall.height - tallest - gap;
  const rowA: number[] = []; const rowB: number[] = []; const free: number[] = [];
  for (const s of list) (s.h <= room + 0.01 ? free : rowA).push(s.w);
  const width = (row: number[]): number => (row.length ? row.reduce((a, w) => a + w, 0) + (row.length - 1) * gap : 0);
  if (free.length > 0) {
    // widest first, each to the row that is narrower now (the second row only takes the short ones)
    for (const w of free.sort((a, b) => b - a)) (width(rowB) + (rowB.length ? gap : 0) + w <= width(rowA) + (rowA.length ? gap : 0) + w ? rowB : rowA).push(w);
    const two = Math.max(width(rowA), width(rowB));
    if (two < oneRow) return { rows: 2, width: two, fits: heightFits && two <= wall.width + 0.01 };
  }
  return { rows: 1, width: oneRow, fits: false };
}
export const faceOf = (m: { face?: unknown }): ModuleFace => (m.face === 'front' || m.face === 'rear' ? m.face : 'top');

/** true when a part type may sit on this face. Read from ModuleDef.faces; a part without `faces` is top only. */
export function faceAllowed(def: unknown, face: ModuleFace): boolean {
  const faces = (def as { faces?: string[] } | null | undefined)?.faces;
  return Array.isArray(faces) ? faces.includes(face) : face === 'top';
}

/**
 * Body shell height from a published overall height. Real spec sheets measure to the top of the tallest control and
 * include the feet; `chassis.height` is the shell only.
 * `tallest` = height of the tallest control above the faceplate (a club jog about 22, knobs about 18, a turntable
 * platter and arm about 45, pads and buttons about 6), `feet` about 4 to 8, `rearRise` the hump when there is one.
 */
export function shellHeightFrom(published: number, opts: { tallest?: number; feet?: number; rearRise?: number; tiltRise?: number } = {}): number {
  // a tilted unit is measured at its raised rear edge: pass `tiltRise` (tiltRise(chassis)) so the slope is not counted as shell
  const h = published - (opts.tallest ?? 18) - (opts.feet ?? 5) - (opts.rearRise ?? 0) - (opts.tiltRise ?? 0);
  return Math.round(Math.min(Math.max(h, SIZE_LIMITS.height[0]), SIZE_LIMITS.height[1]));
}

/* ------------------------------------------------------------------ */
/* Round 8: tilt, rear legs, overall height (core/BODY.md)             */
/* ------------------------------------------------------------------ */

/** `chassis.tilt` in degrees: the one range for the slider, sanitize and the store */
export const TILT_LIMITS = [0, 15] as const;
/** `chassis.bevel` in mm */
export const BEVEL_LIMITS = [0, 12] as const;
export const REAR_LEGS = ['auto', 'legs', 'wedge', 'none'] as const;
/**
 * Tallest a body may stand at its rear edge, mm, controls not counted: feet + shell + raised rear + tilt rise.
 * It is the sum of each part's own limit (30 + 220 + 80), so only a tilt can push a body past it.
 */
export const MAX_OVERALL_HEIGHT = 330;

const tiltOf = (c: Partial<Chassis>): number => lim(c.tilt, TILT_LIMITS[0], TILT_LIMITS[1], 0);

/** mm the REAR edge of a tilted unit is lifted off its flat position: depth x tan(tilt). 0 when flat. 0.1 mm precision. */
export function tiltRise(c: Partial<Chassis>): number {
  const t = tiltOf(c);
  if (t <= 0) return 0;
  return Math.round(lim(c.depth, 0, SIZE_LIMITS.depth[1], 0) * Math.tan((t * Math.PI) / 180) * 10) / 10;
}

/** the tilt (degrees, 0.5 steps, inside TILT_LIMITS) that lifts the rear edge by about `mm`: for a "rear leg height" slider */
export function tiltForRise(c: Partial<Chassis>, mm: number): number {
  const depth = lim(c.depth, 0, SIZE_LIMITS.depth[1], 0);
  if (!(depth > 0) || !(mm > 0)) return 0;
  const deg = (Math.atan(mm / depth) * 180) / Math.PI;
  return Math.min(TILT_LIMITS[1], Math.max(0, Math.round(deg * 2) / 2));
}

/**
 * Heights of the body as it stands on the desk, mm. `front` = feet + shell at the front edge; `rear` = the same plus
 * a raised rear section and the tilt rise; `overall` = `rear` plus `tallest` (the tallest control above the
 * faceplate, 0 when not given). `rise` = tiltRise.
 */
export function overallHeight(c: Partial<Chassis>, tallest = 0): { front: number; rear: number; overall: number; rise: number } {
  const shape = bodyShape(c);
  const shell = lim(c.height, 0, SIZE_LIMITS.height[1], 0);
  const rise = tiltRise(c);
  const front = shape.feetHeight + shell;
  const rear = Math.round((front + (shape.raised ? shape.rearRise : 0) + rise) * 10) / 10;
  return { front, rear, overall: Math.round((Math.max(front, rear) + Math.max(0, tallest)) * 10) / 10, rise };
}

/** the largest tilt (degrees, 0.5 steps) this body can take before its rear edge passes MAX_OVERALL_HEIGHT */
export function maxTilt(c: Partial<Chassis>): number {
  const flat = overallHeight({ ...c, tilt: 0 }).rear;
  const depth = lim(c.depth, 0, SIZE_LIMITS.depth[1], 0);
  const room = MAX_OVERALL_HEIGHT - flat;
  if (!(depth > 0)) return TILT_LIMITS[1];
  if (room <= 0) return 0;
  const deg = (Math.atan(room / depth) * 180) / Math.PI;
  return Math.min(TILT_LIMITS[1], Math.floor(deg * 2 + 1e-9) / 2);
}

export interface RearSupport {
  /** what to draw under the rear edge: 'none' when the unit is flat or the person chose none */
  kind: 'none' | 'legs' | 'wedge';
  /** how tall the support stands, mm: the tilt rise plus the feet height (the legs replace the rear feet) */
  height: number;
  /** true when the unit is tilted and so needs holding up */
  needed: boolean;
  /** true when it is tilted and something holds it (false = the rules speak up) */
  held: boolean;
}
/** What holds a tilted unit up at the back. Flat = nothing. Tilted = legs unless `rearLegs` says wedge or none. */
export function rearSupport(c: Partial<Chassis>): RearSupport {
  const rise = tiltRise(c);
  const needed = rise > 0;
  const choice = c.rearLegs === 'wedge' || c.rearLegs === 'none' || c.rearLegs === 'legs' ? c.rearLegs : 'auto';
  const kind = !needed || choice === 'none' ? 'none' : choice === 'wedge' ? 'wedge' : 'legs';
  return { kind, height: needed ? Math.round((rise + bodyShape(c).feetHeight) * 10) / 10 : 0, needed, held: needed && kind !== 'none' };
}

export function defaultSystem(base: BaseKind): SystemSpec {
  if (base === 'player') {
    return {
      mode: 'standalone', audio: '2-out', power: 'internal-psu', masterOut: ['rca'], boothOut: false,
      headphones: [], micInputs: 0, lineInputs: 0, phonoInputs: 0, mediaSlots: 2, link: true, usbPorts: 1,
      software: [],
    };
  }
  if (base === 'mixer') {
    return {
      mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true,
      headphones: ['6.35', '3.5'], micInputs: 1, lineInputs: 2, phonoInputs: 2, mediaSlots: 0, link: false, usbPorts: 2,
      software: [],
    };
  }
  if (base === 'turntable') {
    // a record deck: phono/line out on RCA and a ground post; no headphones, no microphone, no computer needed
    return {
      mode: 'standalone', audio: '2-out', power: 'internal-psu', masterOut: ['rca'], boothOut: false,
      headphones: [], micInputs: 0, lineInputs: 0, phonoInputs: 0, mediaSlots: 0, link: false, usbPorts: 0,
      software: [],
    };
  }
  if (base === 'addon') {
    // an add-on surface: one USB cable to the computer, no sound card of its own
    return {
      mode: 'controller', audio: 'none', power: 'usb-bus', masterOut: [], boothOut: false,
      headphones: [], micInputs: 0, lineInputs: 0, phonoInputs: 0, mediaSlots: 0, link: false, usbPorts: 1,
      software: [],
    };
  }
  return {
    mode: 'controller', audio: '4-out', power: 'usb-bus', masterOut: ['rca'], boothOut: false,
    headphones: ['6.35', '3.5'], micInputs: 1, lineInputs: 0, phonoInputs: 0, mediaSlots: 0, link: false, usbPorts: 1,
    software: [],
  };
}

/** default build name per base ("My turntable"); also the fallback any other file can use */
export const BASE_NAME: Record<BaseKind, string> = {
  controller: 'My controller', player: 'My player', mixer: 'My mixer', turntable: 'My turntable', addon: 'My add-on',
};
/** one word for a base, lower case, for sentences ("this started as a mixer") */
export const BASE_WORD: Record<BaseKind, string> = {
  controller: 'controller', player: 'player', mixer: 'mixer', turntable: 'turntable', addon: 'add-on unit',
};
/** every base kind, in the order the picker shows them */
export const BASE_KINDS: BaseKind[] = ['controller', 'player', 'mixer', 'turntable', 'addon'];

export function emptyBuild(base: BaseKind): Build {
  return {
    schema: 1,
    id: uid('build'),
    name: BASE_NAME[base] ?? 'My build',
    base,
    chassis: defaultChassis(base),
    look: { ...DEFAULT_LOOK },
    system: defaultSystem(base),
    modules: [],
    engravings: [],
  };
}

/** Most decks and mixer channels one build can carry. One limit, used by the catalog, the inspector, the rules and sanitize. */
export const MAX_DECKS = 6;
export const MAX_CHANNELS = 8;
/** Faceplate size limits in millimetres. One limit used everywhere (size controls, auto-arrange, build codes). */
export const SIZE_LIMITS = { width: [60, 1600], depth: [60, 700], height: [10, 220] } as const;
/**
 * Round 15 (C1-6): THE one table of body limits, [min, max]. Sanitize clamps to it, `bodyShape` reads through it, the
 * rules, the price, the sliders and the 3D (three/tilt.ts) must use it and never a range of their own.
 * Units: mm, except `tilt` (degrees) and `rearRiseDepth` / `trayHeight` (share of the depth / the shell height).
 */
export const BODY_LIMITS = {
  width: SIZE_LIMITS.width, depth: SIZE_LIMITS.depth, height: SIZE_LIMITS.height,
  corner: [0, 60], feetHeight: [0, 30], feetWidth: FEET_WIDTH_LIMITS, puckFeet: PUCK_FEET_LIMITS,
  tilt: TILT_LIMITS, bevel: BEVEL_LIMITS, rearRise: [0, 80], rearRiseDepth: [0, 0.6],
  trayInset: [0, 30], trayHeight: [0.1, 0.9], drop: DROP_LIMITS, frontExtend: FRONT_EXTEND_LIMITS,
} as const;
export type BodyLimitKey = keyof typeof BODY_LIMITS;
/** clamp a body number to BODY_LIMITS[key]; anything not a finite number gives `fallback` */
export function bodyLimit(key: BodyLimitKey, v: unknown, fallback: number): number {
  const [lo, hi] = BODY_LIMITS[key];
  return typeof v === 'number' && Number.isFinite(v) ? Math.min(Math.max(v, lo), hi) : fallback;
}
/** Upper bound on parts in one build (build codes are clamped to this). Round 12: 120, so the largest real units (80 parts) have room for 40 more */
export const MAX_MODULES = 120;
/** shown (as `lastLayout.message`) when an add, bundle, duplicate, drop or fix would pass MAX_MODULES */
export const FULL_MESSAGE = `A build can hold ${MAX_MODULES} parts. Remove one to add another.`;

/**
 * A name of at most `max` characters (default 80). A longer one is cut at a word boundary and ends with an ellipsis;
 * it is never cut in the middle of a word (only a single word longer than the limit is). Trailing punctuation left
 * hanging by the cut is removed.
 */
export function shortName(name: string, max = 80): string {
  if (name.length <= max) return name;
  const head = name.slice(0, max - 1);
  let cut = head;
  // the cut fell inside a word: go back to the end of the word before it
  if (!/\s/.test(name.charAt(max - 1))) { const at = head.search(/\s+\S*$/); if (at > 0) cut = head.slice(0, at); }
  cut = cut.replace(/[\s,;:(\[\-\/·]+$/, '');
  return `${cut}…`;
}

/* ------------------------------------------------------------------ */
/* Round 8: engraving surfaces (core/BODY.md "Engraving surfaces")     */
/* ------------------------------------------------------------------ */

/** a surface smaller than this (mm) cannot be engraved: keys, pads, knobs and fader caps never qualify */
export const MIN_ENGRAVE_SURFACE = { w: 30, h: 12 } as const;
/** part types whose large top face can always be engraved; other parts qualify when the catalog marks them `engravable` */
export const ENGRAVABLE_TYPES: readonly string[] = ['jog', 'platter'];
/** the five body surfaces, in the order pickers show them */
export const BODY_SURFACES = ['top', 'front', 'rear', 'left', 'right'] as const;
export type BodySurface = (typeof BODY_SURFACES)[number];
export const SURFACE_LABEL: Record<BodySurface, string> = {
  top: 'Top panel', front: 'Front wall', rear: 'Back wall', left: 'Left side', right: 'Right side',
};

export interface SurfaceInfo {
  /** stable key: 'top' | 'front' | 'rear' | 'left' | 'right' | `part:${moduleId}` (see surfaceId / surfaceFromId) */
  id: string;
  /** the value to store in `Engraving.surface` */
  surface: EngravingSurface;
  /** plain name for pickers: "Top panel", "Back wall", "Jog wheel, deck 2" */
  label: string;
  kind: 'top' | 'wall' | 'side' | 'part';
  /** size of the surface in its own frame, mm (a disc: w = h = diameter) */
  w: number;
  h: number;
  /** true when the surface is a disc (a jog or platter top): keep text inside the circle of diameter `w` */
  round?: boolean;
  /** part surfaces: the part's id */
  part?: string;
  /** part surfaces: the surface's top-left corner on the faceplate, mm (faceplate frame; the frame does not turn with the part) */
  x0?: number;
  y0?: number;
  /** part surfaces: mm the face stands above the faceplate under the part (a wheel: `jogTopHeight`, its height on its 1.2 mm base; 0 for a plate) */
  lift?: number;
}

/** the surface an engraving is on; old engravings and unreadable values read as 'top' */
export function surfaceOf(e: { surface?: unknown }): EngravingSurface {
  const s = e?.surface;
  if (s === 'front' || s === 'rear' || s === 'left' || s === 'right') return s;
  if (s && typeof s === 'object' && typeof (s as { part?: unknown }).part === 'string' && (s as { part: string }).part) return { part: (s as { part: string }).part };
  return 'top';
}
/** one string per surface: 'top', 'front', 'rear', 'left', 'right' or `part:${moduleId}` */
export const surfaceId = (s: EngravingSurface | undefined): string => (s && typeof s === 'object' ? `part:${s.part}` : s ?? 'top');
/** the reverse of surfaceId; anything unreadable is 'top' */
export function surfaceFromId(id: string): EngravingSurface {
  if (typeof id === 'string' && id.startsWith('part:') && id.length > 5) return { part: id.slice(5) };
  return surfaceOf({ surface: id });
}
export const sameSurface = (a: EngravingSurface | undefined, b: EngravingSurface | undefined): boolean => surfaceId(a) === surfaceId(b);
/** true for an engraving on the faceplate (the only engravings that take part in layout shifts and overlap rules) */
export const onTopSurface = (e: { surface?: unknown }): boolean => surfaceOf(e) === 'top';

function fillDefaults(def: { params: Array<{ key: string; default: Params[string] }> }, over: Params): Params {
  const out: Params = {};
  for (const p of def.params) out[p.key] = over?.[p.key] ?? p.default;
  return out;
}

/** round 13: the plinth a jog wheel stands on, mm (three/Prims.tsx draws the wheel from 1.2 mm above the panel) */
export const JOG_BASE = 1.2;
/** round 13: a motorized platter is drawn at least this tall above its base, mm (three/Prims.tsx) */
export const MOTOR_PLATTER_MIN_HEIGHT = 22;

/**
 * Round 13 (ART12): the height of a wheel's top face above the panel, mm: its `height` (a motorized platter at least
 * MOTOR_PLATTER_MIN_HEIGHT) on the JOG_BASE plinth. A sunk wheel ends at the same height (its wall reaches down into
 * the well). This is `SurfaceInfo.lift` of a wheel face; what lies ON the top (a record, a slipmat) is the
 * renderer's few tenths of a millimetre more.
 */
export function jogTopHeight(jog: { height?: number; motorized?: boolean }): number {
  const h = Number.isFinite(jog.height) ? Math.max(0, jog.height as number) : 0;
  return Math.round(((jog.motorized ? Math.max(h, MOTOR_PLATTER_MIN_HEIGHT) : h) + JOG_BASE) * 100) / 100;
}

/** The engravable face of one placed part, or null (unknown type, a wall part, a small part, a part the catalog does not mark). */
export function partSurface(build: Build, m: PlacedModule): SurfaceInfo | null {
  if (!m || faceOf(m) !== 'top') return null;
  const def = getModuleDef(m.type);
  if (!def) return null;
  const marked = (def as { engravable?: boolean }).engravable;
  if (marked === false || (marked !== true && !ENGRAVABLE_TYPES.includes(def.type))) return null;
  let layout;
  try { layout = def.layout(fillDefaults(def, m.params), { base: build.base, deck: m.deck, channel: m.channel, mirrored: m.mirrored }); } catch { return null; }
  const turned = m.rot === 90 || m.rot === 270;
  const where = def.scope === 'deck' ? `, deck ${m.deck ?? 1}` : def.scope === 'channel' ? `, channel ${m.channel ?? 1}` : '';
  const base = { id: `part:${m.id}`, surface: { part: m.id }, label: `${def.name}${where}`, kind: 'part' as const, part: m.id };
  const disc = layout.primitives.find((p) => p.kind === 'jog');
  let out: SurfaceInfo;
  if (disc && disc.kind === 'jog') {
    // the disc's centre after the part's quarter turns (same arithmetic as resolve.rotateLocal)
    const c = m.rot === 90 ? { x: layout.d - disc.y, y: disc.x } : m.rot === 180 ? { x: layout.w - disc.x, y: layout.d - disc.y } : m.rot === 270 ? { x: disc.y, y: layout.w - disc.x } : { x: disc.x, y: disc.y };
    const d = disc.diameter;
    out = { ...base, w: d, h: d, round: true, x0: m.x + c.x - d / 2, y0: m.y + c.y - d / 2, lift: jogTopHeight(disc) };
  } else {
    out = { ...base, w: turned ? layout.d : layout.w, h: turned ? layout.w : layout.d, x0: m.x, y0: m.y, lift: 0 };
  }
  if (!(out.w >= MIN_ENGRAVE_SURFACE.w && out.h >= MIN_ENGRAVE_SURFACE.h)) return null;
  return out;
}

function bodySurface(chassis: Partial<Chassis>, s: BodySurface): SurfaceInfo {
  const width = lim(chassis.width, 0, SIZE_LIMITS.width[1], 0);
  const depth = lim(chassis.depth, 0, SIZE_LIMITS.depth[1], 0);
  const shell = lim(chassis.height, 0, SIZE_LIMITS.height[1], 0);
  const base = { id: s, surface: s as EngravingSurface, label: SURFACE_LABEL[s] };
  if (s === 'top') return { ...base, kind: 'top', w: width, h: depth };
  if (s === 'front' || s === 'rear') return { ...base, kind: 'wall', w: wallSize(chassis, s).fullWidth, h: wallSize(chassis, s).fullHeight };
  return { ...base, kind: 'side', w: depth, h: shell };
}

/**
 * Every surface of this build that can carry an engraving: the five body surfaces (always), then one per part with a
 * large face, in part order. Sizes are mm in each surface's own frame (BODY.md "Engraving surfaces").
 */
export function surfacesOf(build: Build): SurfaceInfo[] {
  const out: SurfaceInfo[] = BODY_SURFACES.map((s) => bodySurface(build.chassis, s));
  for (const m of build.modules ?? []) { const p = partSurface(build, m); if (p) out.push(p); }
  return out;
}

/** One surface with its size, or null when it does not exist (a part that is gone, too small, or not engravable). */
export function surfaceInfo(build: Build, surface: EngravingSurface | undefined): SurfaceInfo | null {
  const s = surfaceOf({ surface });
  if (typeof s === 'string') return bodySurface(build.chassis, s);
  const m = (build.modules ?? []).find((x) => x.id === s.part);
  return m ? partSurface(build, m) : null;
}

/** Size of a surface in its own frame, mm: `{ w, h, round? }`, or null when the surface does not exist. */
export function surfaceSize(build: Build, surface: EngravingSurface | undefined): { w: number; h: number; round?: boolean } | null {
  const i = surfaceInfo(build, surface);
  if (!i) return null;
  return i.round ? { w: i.w, h: i.h, round: true } : { w: i.w, h: i.h };
}

/** Cap height limits (mm) for text on a surface: 3 to 40 on the faceplate, never taller than 60 % of a smaller surface's short side. */
export function engravingSizeLimits(size: { w: number; h: number } | null): readonly [number, number] {
  if (!size) return [3, 40];
  const max = Math.min(40, Math.max(3, Math.floor(Math.min(size.w, size.h) * 0.6)));
  return [Math.min(3, max), max];
}

/** Cap height limits (mm) for text on one surface of this build. The faceplate always takes 3 to 40 mm (as before round 8). */
export function engravingLimits(build: Build, surface: EngravingSurface | undefined): readonly [number, number] {
  const s = surfaceOf({ surface });
  return s === 'top' ? [3, 40] : engravingSizeLimits(surfaceSize(build, s));
}

/** A point kept on a surface: inside the rectangle, and inside the circle when the surface is a disc. */
export function clampToSurface(size: { w: number; h: number; round?: boolean }, x: number, y: number): { x: number; y: number } {
  let cx = Math.min(Math.max(x, 0), size.w); let cy = Math.min(Math.max(y, 0), size.h);
  if (size.round) {
    const r = size.w / 2; const dx = cx - r; const dy = cy - r; const dist = Math.hypot(dx, dy);
    if (dist > r && dist > 0) { cx = r + (dx / dist) * r; cy = r + (dy / dist) * r; }
  }
  return { x: Math.round(cx * 100) / 100, y: Math.round(cy * 100) / 100 };
}

/**
 * Where a surface sits in the body's own 3D frame, before tilt and feet (1 unit = 1 mm, X = x - width/2, Y up with
 * Y = 0 at the underside of the shell, Z = y - depth/2). A surface point (x, y) is `origin + u * x + v * y`; `n` points
 * out of the surface. Null when the surface does not exist.
 */
export function surfaceFrame(build: Build, surface: EngravingSurface | undefined): { origin: [number, number, number]; u: [number, number, number]; v: [number, number, number]; n: [number, number, number] } | null {
  const i = surfaceInfo(build, surface);
  if (!i) return null;
  const W = lim(build.chassis.width, 0, SIZE_LIMITS.width[1], 0) / 2; const D = lim(build.chassis.depth, 0, SIZE_LIMITS.depth[1], 0) / 2;
  const H = lim(build.chassis.height, 0, SIZE_LIMITS.height[1], 0);
  switch (i.id) {
    case 'top': return { origin: [-W, H, -D], u: [1, 0, 0], v: [0, 0, 1], n: [0, 1, 0] };
    case 'front': return { origin: [-W, i.h, D], u: [1, 0, 0], v: [0, -1, 0], n: [0, 0, 1] };
    case 'rear': return { origin: [W, i.h, -D], u: [-1, 0, 0], v: [0, -1, 0], n: [0, 0, -1] };
    case 'left': return { origin: [-W, H, -D], u: [0, 0, 1], v: [0, -1, 0], n: [-1, 0, 0] };
    case 'right': return { origin: [W, H, D], u: [0, 0, -1], v: [0, -1, 0], n: [1, 0, 0] };
    default: return { origin: [(i.x0 ?? 0) - W, H + (i.lift ?? 0) - dropAt(build.chassis, (i.x0 ?? 0) + i.w / 2, (i.y0 ?? 0) + i.h / 2), (i.y0 ?? 0) - D], u: [1, 0, 0], v: [0, 0, 1], n: [0, 1, 0] };
  }
}

/** engravings on one surface */
export const engravingsOn = (build: Build, surface: EngravingSurface): Engraving[] => (build.engravings ?? []).filter((e) => sameSurface(surfaceOf(e), surface));
