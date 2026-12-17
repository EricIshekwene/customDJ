import type { BaseKind, Build, Chassis, Look, SystemSpec } from './types';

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
  };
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
