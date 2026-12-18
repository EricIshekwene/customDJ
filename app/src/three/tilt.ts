/**
 * Tilt (round 8): the whole unit slopes up toward the rear. The front feet stay on the desk (the body turns about the
 * front edge of the front feet) and fold-out rear legs reach down to the desk.
 *
 * Device space is the body's own frame (X = x - width/2, Y up with 0 at the underside of the shell, Z = y - depth/2).
 * World space has the desk at Y = -feet height. world = pivot + Rx(tilt) * (device - pivot).
 */
import * as THREE from 'three';
import { bodyShape } from '../core/defaults';
import type { Chassis } from '../core/types';

const D2R = Math.PI / 180;
const num = (v: unknown, lo: number, hi: number, d: number): number => (typeof v === 'number' && Number.isFinite(v) ? Math.min(hi, Math.max(lo, v)) : d);

/** tilt in radians (0 to 30 degrees) */
export const tiltRad = (ch: Partial<Chassis>): number => num(ch.tilt, 0, 30, 0) * D2R;
/** feet height in mm: drawn up to 70 mm (the body contract may allow less) */
export const feetOf = (ch: Partial<Chassis>): number => Math.max(bodyShape(ch).feetHeight, num(ch.feetHeight, 0, 70, 0));

export interface FootSpots { x: number; zFront: number; zRear: number; /** half length of a foot along z */ half: number; style: 'round' | 'wedge' | 'tall' }
/** round 11 likeness: where the puck feet stand, device x and z (the stage's own feet stand there too and hide inside) */
export function puckSpots(ch: Pick<Chassis, 'width' | 'depth'>, diameter: number): { x: number; z: number } {
  const r = diameter / 2;
  // the measured Four: 70 mm feet centred 52 mm in from the ends and 50 mm in from the front and back edges
  return { x: Math.max(r + 8, ch.width / 2 - (r + 17)), z: Math.max(r + 8, ch.depth / 2 - (r + 14)) };
}
/** where the stage's own feet go on a body standing on its end caps: inside the corner brackets */
export function capFootSpots(ch: Pick<Chassis, 'width' | 'depth'>): { x: number; z: number } {
  return { x: ch.width / 2 - 9, z: ch.depth / 2 - 12 };
}

/** where the four feet sit in device space (x is mirrored for the other side) */
export function footSpots(ch: Chassis): FootSpots {
  const shape = bodyShape(ch);
  const style = shape.feet;
  // round 11 likeness: puck feet under the decks, or feet tucked inside end caps that reach the desk (three/Likeness.tsx)
  if (style === 'round' && shape.puckFeet > 0) { const p = puckSpots(ch, shape.puckFeet); return { x: p.x, zFront: p.z, zRear: -p.z, half: shape.puckFeet / 2, style }; }
  if (style === 'round' && shape.capFeet) { const p = capFootSpots(ch); return { x: p.x, zFront: p.z, zRear: -p.z, half: 9.4, style }; }
  const corner = num(ch.corner, 0, 200, 4);
  const fx = ch.width / 2 - Math.max(22, corner + 12), fz = ch.depth / 2 - Math.max(22, corner + 12);
  if (style === 'wedge') return { x: ch.width / 2 - 11, zFront: ch.depth / 2 - 24, zRear: -(ch.depth / 2 - 24), half: 22, style };
  if (style === 'tall') { const z = Math.min(fz, ch.depth / 2 - 30); return { x: Math.min(fx, ch.width / 2 - 30), zFront: z, zRear: -z, half: 17, style }; }
  return { x: fx, zFront: fz, zRear: -fz, half: 9.4, style };
}
/** the line the body turns about, in device space: the front edge of the front feet at desk level */
export function tiltPivot(ch: Chassis): { y: number; z: number } {
  const feet = feetOf(ch);
  if (feet <= 0.2) return { y: 0, z: ch.depth / 2 };
  const f = footSpots(ch);
  return { y: -feet, z: Math.min(ch.depth / 2, f.zFront + f.half) };
}
/** how long a rear leg is at this tilt (mm from its hinge under the shell down to the desk), and where the hinge sits */
export function rearLeg(ch: Chassis, angle = tiltRad(ch)): { z: number; x: number; len: number } {
  const f = footSpots(ch), p = tiltPivot(ch);
  return { z: f.zRear, x: f.x, len: -p.y * Math.cos(angle) + (p.z - f.zRear) * Math.sin(angle) };
}
/** device point to world point at this tilt (in place) */
export function deviceToWorld(ch: Chassis, v: THREE.Vector3, angle = tiltRad(ch)): THREE.Vector3 {
  const p = tiltPivot(ch), c = Math.cos(angle), s = Math.sin(angle);
  const y = v.y - p.y, z = v.z - p.z;
  v.y = p.y + y * c - z * s;
  v.z = p.z + y * s + z * c;
  return v;
}
/** the box around the tilted unit in world space (feet to `top` mm above the faceplate) */
export function tiltBox(ch: Chassis, top = 24, angle = tiltRad(ch)): { w: number; h: number; d: number; cy: number; cz: number; y0: number; y1: number; z0: number; z1: number } {
  const feet = feetOf(ch), rise = bodyShape(ch).raised ? bodyShape(ch).rearRise : 0;
  let y0 = Infinity, y1 = -Infinity, z0 = Infinity, z1 = -Infinity;
  const v = new THREE.Vector3();
  for (const y of [0, ch.height + top]) for (const z of [-ch.depth / 2, ch.depth / 2]) {
    deviceToWorld(ch, v.set(0, y + (z < 0 && y > 0 ? rise : 0), z), angle);
    y0 = Math.min(y0, v.y); y1 = Math.max(y1, v.y); z0 = Math.min(z0, v.z); z1 = Math.max(z1, v.z);
  }
  y0 = Math.min(y0, -feet);
  // without tilt the frame is the shell only (as before round 8), so untilted builds keep their framing
  if (angle < 1e-4) { y0 = 0; y1 = ch.height + top; }
  return { w: ch.width, h: y1 - y0, d: z1 - z0, cy: angle < 1e-4 ? ch.height * 0.5 : (y0 + y1) / 2, cz: (z0 + z1) / 2, y0, y1, z0, z1 };
}
