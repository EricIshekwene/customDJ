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
  };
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
  return {
    mode: 'controller', audio: '4-out', power: 'usb-bus', masterOut: ['rca'], boothOut: false,
    headphones: ['6.35', '3.5'], micInputs: 1, lineInputs: 0, phonoInputs: 0, mediaSlots: 0, link: false, usbPorts: 1,
    software: [],
  };
}

export function emptyBuild(base: BaseKind): Build {
  return {
    schema: 1,
    id: uid('build'),
    name: base === 'controller' ? 'My controller' : base === 'player' ? 'My player' : 'My mixer',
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
export const MAX_CHANNELS = 6;
/** Faceplate size limits in millimetres. One limit used everywhere (size controls, auto-arrange, build codes). */
export const SIZE_LIMITS = { width: [200, 1600], depth: [120, 700], height: [20, 140] } as const;
/** Upper bound on parts in one build (build codes are clamped to this). */
export const MAX_MODULES = 80;
