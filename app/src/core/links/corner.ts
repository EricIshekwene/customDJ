/**
 * LINKS14: a round body corner never clips a part. Tested on the part's real controls (a round jog may sit closer
 * to a round corner than its square box), the same footprints `fit.overlap` uses; a part with nothing on it but
 * print is tested by its rectangle. Pure geometry (no resolve), so rules and links share it.
 */
import { primExtent } from '../primitives';
import type { Chassis, ResolvedModule } from '../types';
import { cornerClip } from './edge';

type Corner = Pick<Chassis, 'width' | 'depth'> & Partial<Pick<Chassis, 'corner'>>;

/** how far (mm) a circle reaches past the rounded corners (0 = inside) */
function circleClip(c: Corner, cx: number, cy: number, rad: number): number {
  const R = Math.min(Math.max(0, Math.min(60, c.corner ?? 0)), c.width / 2, c.depth / 2);
  if (!(R > 0)) return 0;
  const ox = cx < R ? R : cx > c.width - R ? c.width - R : null;
  const oy = cy < R ? R : cy > c.depth - R ? c.depth - R : null;
  if (ox === null || oy === null) return 0;
  return Math.max(0, Math.hypot(cx - ox, cy - oy) + rad - R);
}

/** how far (mm) a part's controls reach past the body's rounded corners (0 = clear) */
export function partCornerClip(c: Corner, m: Pick<ResolvedModule, 'bounds' | 'primitives'>): number {
  if (!((c.corner ?? 0) > 0)) return 0;
  // quick out: the part's box is clear of every corner
  if (cornerClip(c, m.bounds) <= 0) return 0;
  let worst = 0, shapes = 0;
  for (const p of m.primitives) {
    const prim = p.prim;
    if (prim.kind === 'label') continue;
    const pf = (prim as { face?: unknown }).face;
    if (pf === 'front' || pf === 'rear') continue;
    const ext = primExtent(prim);
    if (!(ext.w > 0) || !(ext.h > 0)) continue;
    shapes++;
    const round = prim.kind === 'jog' || prim.kind === 'knob' || prim.kind === 'encoder' || prim.kind === 'tonearm'
      || (prim.kind === 'button' && prim.shape === 'round' && Math.abs(ext.w - ext.h) < 0.01);
    if (round) { worst = Math.max(worst, circleClip(c, p.fx, p.fy, Math.max(ext.w, ext.h) / 2)); continue; }
    const turned = Math.abs(Math.round(p.frot / 90)) % 2 === 1;
    const w = turned ? ext.h : ext.w, h = turned ? ext.w : ext.h;
    worst = Math.max(worst, cornerClip(c, { x: p.fx - w / 2, y: p.fy - h / 2, w, h }));
  }
  return shapes === 0 ? cornerClip(c, m.bounds) : worst;
}
