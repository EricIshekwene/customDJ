import type { BaseKind, Build, Chassis, ChassisSection, Look, ModuleFace, SystemSpec } from './types';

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
}
const lim = (v: unknown, lo: number, hi: number, d: number): number => (typeof v === 'number' && Number.isFinite(v) ? Math.min(Math.max(v, lo), hi) : d);
export function bodyShape(c: Partial<Chassis>): BodyShape {
  const rearRise = lim(c.rearRise, 0, 80, 0);
  const rearRiseDepth = lim(c.rearRiseDepth, 0, 0.6, 0);
  const trayColor = typeof c.trayColor === 'string' ? c.trayColor : '';
  const trayInset = lim(c.trayInset, 0, 30, 0);
  return {
    rearRise, rearRiseDepth, rearRiseShape: c.rearRiseShape === 'step' ? 'step' : 'wedge',
    trayColor, trayInset, trayHeight: lim(c.trayHeight, 0.1, 0.9, 0.4), feetHeight: lim(c.feetHeight, 0, 30, 4),
    raised: rearRise > 0 && rearRiseDepth > 0,
    twoTone: trayInset > 0 || (trayColor !== '' && trayColor.toLowerCase() !== String(c.color ?? '').toLowerCase()),
    sections: sectionsOf(c),
    endCaps: c.endCaps === 'rails' || c.endCaps === 'handles' ? c.endCaps : 'none',
    feet: c.feet === 'wedge' || c.feet === 'tall' ? c.feet : 'round',
  };
}

/* ------------------------------------------------------------------ */
/* Round 7 body contract: sections and walls (core/BODY.md)            */
/* ------------------------------------------------------------------ */

/** most faceplate panels one body can carry */
export const MAX_SECTIONS = 12;
/** a section's `drop` stays inside this range, mm (+ = recessed, - = raised) */
export const DROP_LIMITS = [-20, 20] as const;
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
export function shellHeightFrom(published: number, opts: { tallest?: number; feet?: number; rearRise?: number } = {}): number {
  const h = published - (opts.tallest ?? 18) - (opts.feet ?? 5) - (opts.rearRise ?? 0);
  return Math.round(Math.min(Math.max(h, SIZE_LIMITS.height[0]), SIZE_LIMITS.height[1]));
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
/** Upper bound on parts in one build (build codes are clamped to this). */
export const MAX_MODULES = 80;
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
