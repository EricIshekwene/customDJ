import type { Primitive } from './types';

/** Slot overhang beyond fader travel (each end), mm */
export const FADER_END = 9;
/** Fader slot/cap body width, mm */
export const FADER_BODY = 16;
/** Round 12: a mini fader (pocket mixers): 10 mm body, 5 mm slot overhang at each end */
export const MINI_FADER_BODY = 10;
export const MINI_FADER_END = 5;
/** body width of a fader primitive across its slot (16 mm, or 10 mm when `mini`) */
export const faderBody = (p: { mini?: boolean }): number => (p.mini ? MINI_FADER_BODY : FADER_BODY);
/** slot overhang beyond the travel at each end (9 mm, or 5 mm when `mini`) */
export const faderEnd = (p: { mini?: boolean }): number => (p.mini ? MINI_FADER_END : FADER_END);

/**
 * Physical extent of a primitive on the faceplate (mm, before its own rotation), centred on (x, y).
 * This is the area a finger / neighbouring control must not overlap. Labels have zero extent.
 */
export function primExtent(p: Primitive): { w: number; h: number } {
  switch (p.kind) {
    case 'button': return { w: p.w, h: p.h };
    case 'pad': return { w: p.w ?? p.size, h: p.h ?? p.size };
    case 'knob':
    case 'encoder': return { w: p.diameter, h: p.diameter };
    case 'fader': {
      const len = p.travel + faderEnd(p) * 2;
      const body = faderBody(p);
      return p.orientation === 'vertical' ? { w: body, h: len } : { w: len, h: body };
    }
    case 'jog': return { w: p.diameter, h: p.diameter };
    case 'screen': return { w: p.w + p.bezel * 2, h: p.h + p.bezel * 2 };
    case 'meter': return { w: p.w, h: p.h };
    case 'touchstrip': return p.orientation === 'vertical' ? { w: p.w, h: p.length } : { w: p.length, h: p.w };
    case 'switch': return { w: p.w, h: p.h };
    case 'label': return { w: 0, h: 0 };
    case 'xypad': return { w: p.w, h: p.h };
    // the arm is drawn parked: pivot base at (x, y), tube running away from the DJ. The extent is the pivot base only
    // (what a hand must not collide with on the faceplate); the tonearm module reserves the room for the tube itself.
    case 'tonearm': return { w: p.baseDiameter, h: p.baseDiameter };
    default: return { w: 0, h: 0 };
  }
}

/** Count of user-operable controls (everything except labels and meters). */
export function isControl(p: Primitive): boolean {
  return p.kind !== 'label' && p.kind !== 'meter' && p.kind !== 'screen';
}

export function screenAreaSqIn(w: number, h: number): number {
  return (w / 25.4) * (h / 25.4);
}

export function screenDiagonalIn(w: number, h: number): number {
  return Math.hypot(w, h) / 25.4;
}
