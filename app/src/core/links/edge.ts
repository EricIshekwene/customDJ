/**
 * LINK13: where the raised band at the back of the top ends, and how high it lifts what it carries.
 * Pure geometry on the chassis numbers only (no resolve, no store), so `core/resolve` and the 3D view can read it.
 * Millimetres from the back edge of the faceplate (+y toward the DJ), as everywhere in core.
 */
import type { Chassis, ChassisSection } from '../types';

/** the band's edge keeps at least this far (mm) from the parts on either side of it */
export const BAND_MARGIN = 2;
/** the range of `chassis.rearRiseDepth` the controls offer (share of the depth): 10 % to 60 % */
export const BAND_SHARE: readonly [number, number] = [0.1, 0.6];
/** tolerance for touching edges, mm */
export const BAND_EPS = 0.01;

const num = (v: unknown, lo: number, hi: number): number => (typeof v === 'number' && Number.isFinite(v) ? Math.min(Math.max(v, lo), hi) : 0);

/** mm from the back edge to the band's front edge (its hinge line), or null when the body has no raised band */
export function bandEdge(c: Pick<Chassis, 'depth'> & Partial<Pick<Chassis, 'rearRise' | 'rearRiseDepth'>>): number | null {
  const rise = num(c.rearRise, 0, 80), share = num(c.rearRiseDepth, 0, 0.6);
  return rise > 0 && share > 0 && c.depth > 0 ? c.depth * share : null;
}

/**
 * How high (mm) the band lifts a part whose back edge is `y` mm from the back: the full rise on a step, the height of
 * the ramp under that edge on a wedge (the part is then tipped along the ramp). 0 in front of the edge or without a band.
 * Same numbers as three/Body.ts `riseOf(...).at(z)` with z = y - depth / 2.
 */
export function bandLiftAt(c: Pick<Chassis, 'depth'> & Partial<Pick<Chassis, 'rearRise' | 'rearRiseDepth' | 'rearRiseShape'>>, y: number): number {
  const edge = bandEdge(c);
  if (edge === null) return 0;
  const rise = num(c.rearRise, 0, 80);
  if (c.rearRiseShape === 'step') return y <= edge + BAND_EPS ? rise : 0;
  return rise * Math.min(1, Math.max(0, (edge - y) / edge));
}

/** true when the band reaches over (part of) this panel: the panel is then drawn flush, on or behind the band */
export function panelUnderBand(c: Pick<Chassis, 'depth'> & Partial<Pick<Chassis, 'rearRise' | 'rearRiseDepth'>>, s: Pick<ChassisSection, 'y'>): boolean {
  const edge = bandEdge(c);
  return edge !== null && s.y < edge - BAND_EPS;
}

/** a part from `y` to `y + h` lies wholly on the band */
export const wholeOnBand = (edge: number, y: number, h: number): boolean => y + h <= edge + BAND_EPS;
/** the band's edge runs through a part from `y` to `y + h` */
export const edgeCuts = (edge: number, y: number, h: number): boolean => y < edge - BAND_EPS && y + h > edge + BAND_EPS;

/**
 * LINKS14: how far (mm) a rectangle on the faceplate reaches past the body's rounded corners (`chassis.corner`, the
 * radius in plan view): 0 when every corner of the rectangle is inside the outline. The edges themselves are the
 * rule `fit.out-of-bounds`' plain test; this adds the round corner, so a round corner never clips a part.
 */
export function cornerClip(c: Pick<Chassis, 'width' | 'depth'> & Partial<Pick<Chassis, 'corner'>>, r: { x: number; y: number; w: number; h: number }): number {
  const R = Math.min(num(c.corner, 0, 60), c.width / 2, c.depth / 2);
  if (!(R > 0)) return 0;
  let worst = 0;
  const check = (px: number, py: number, cx: number, cy: number, inX: boolean, inY: boolean): void => {
    if (!inX || !inY) return;
    const d = Math.hypot(px - cx, py - cy) - R;
    if (d > worst) worst = d;
  };
  const { x, y, w, h } = r; const W = c.width, D = c.depth;
  check(x, y, R, R, x < R, y < R);
  check(x + w, y, W - R, R, x + w > W - R, y < R);
  check(x, y + h, R, D - R, x < R, y + h > D - R);
  check(x + w, y + h, W - R, D - R, x + w > W - R, y + h > D - R);
  return worst;
}
