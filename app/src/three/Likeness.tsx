/**
 * Round 11 likeness: the body details real units have and a plain body does not (core/BODY.md section 18).
 *
 *   frontRibs    horizontal ribs across the front wall in anthracite, outside the mixer nose and the front plates
 *   frontPlates  a framed plate behind each group of front-wall parts (mic, headphones)
 *   capFeet      the end caps carry on below the body at the four corners and stand on the desk as bracket feet
 *   puckFeet     round puck feet under the decks (diameter, mm)
 *   ledStrip     a lit strip along the front edge of the top, in its colour (lit the same in light and dark mode)
 *
 * Round 12 (REVIEW-6 R6-4): puck feet and end-cap feet stand in for the ROUND feet only (`bodyShape(ch).feet ===
 * 'round'`, as `footSpots` in tilt.ts assumes). With wedge or tall feet there are no pucks, and the end caps stop at the
 * underside of the shell, so a body never stands on two sets of feet.
 *
 * Everything is in the body's own frame (the frame `ChassisBody` in Stage.tsx draws in: x right, y up from the
 * underside of the shell, z toward the DJ, the faceplate at y = height), so it follows tilt, feet and the size ease.
 * Mount: `<BodyLikeness r={r} />` inside ChassisBody's group. `likenessPlan` is pure (tested), `likenessGroup` builds
 * plain three.js objects from it (so tools can add it to a scene by hand).
 */
import { useEffect, useMemo } from 'react';
import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { bodyShape } from '../core/defaults';
import type { Chassis, ResolvedBuild } from '../core/types';
import { envMats, leds, luminance, mix, noseOf, rrBox, std, wake } from './shared';
import type { Led } from './shared';
import { puckSpots } from './tilt';
export { puckSpots, capFootSpots } from './tilt';

export interface Rect { x0: number; x1: number; y0: number; y1: number }
export interface LikenessPlan {
  /** front-wall rib panels, device x and y (mm) */
  ribs: Rect[];
  /** framed plates behind groups of front parts, device x and y, and how far out the wall is there (a nose) */
  plates: Array<Rect & { z: number }>;
  /** end-cap brackets down to the desk: centre x, z, size w (x) by d (z), from y0 up to y1 */
  brackets: Array<{ x: number; z: number; w: number; d: number; y0: number; y1: number }>;
  /** puck feet: centre x, z, radius, height (they hang from y = 0 down to the desk) */
  pucks: Array<{ x: number; z: number; r: number; h: number }>;
  /** the lit strip along the front edge of the top, or null */
  strip: { x0: number; x1: number; y: number; z: number; color: string } | null;
  ribColor: string;
  plateColor: string;
  /** a signature: the plan changes exactly when this does */
  key: string;
}

/** the plan of every likeness detail for a resolved build (pure) */
export function likenessPlan(r: Pick<ResolvedBuild, 'build' | 'modules'>): LikenessPlan {
  const ch = r.build.chassis;
  const s = bodyShape(ch);
  const W = ch.width, D = ch.depth, H = ch.height, feetH = s.feetHeight;
  const edge = Math.max(3, Math.min(ch.corner ?? 0, 30)) + (s.endCaps === 'rails' ? 7.5 : s.endCaps === 'handles' ? 2 : 0) + (s.capFeet ? 13 : 0);
  // the nose ranges (a panel standing proud of the front wall) in device x
  const noses = s.sections.filter((q) => noseOf(q, D) > 0).map((q) => ({ x0: q.x - W / 2, x1: q.x + q.w - W / 2, e: noseOf(q, D) }));
  const noseAtX = (x: number): number => noses.reduce((m, n) => (x >= n.x0 && x <= n.x1 ? Math.max(m, n.e) : m), 0);
  // front parts in device x / y
  const front = r.modules.filter((m) => m.face === 'front').map((m) => ({ x0: m.bounds.x - W / 2, x1: m.bounds.x + m.bounds.w - W / 2, y1: H - m.bounds.y, y0: H - (m.bounds.y + m.bounds.h) }))
    .sort((a, b) => a.x0 - b.x0);
  // the deck panels (sections named deck...): plates and ribs stay on them when the body has them
  const decks = s.sections.filter((q) => /deck/i.test(q.id) && q.y + q.h >= D - 1).map((q) => ({ x0: q.x - W / 2, x1: q.x + q.w - W / 2 }));
  const onDeck = (x: number): boolean => !decks.length || decks.some((q) => x >= q.x0 && x <= q.x1);
  const plates: LikenessPlan['plates'] = [];
  if (s.frontPlates) {
    let cur: Rect | null = null;
    const push = (c: Rect): void => {
      const x0 = Math.max(-W / 2 + edge, c.x0 - 12), x1 = Math.min(W / 2 - edge, c.x1 + 12);
      const y0 = Math.max(2.5, c.y0 - 5), y1 = Math.min(H - 3.5, c.y1 + 5);
      if (onDeck((x0 + x1) / 2) && x1 - x0 > 8 && y1 - y0 > 6) plates.push({ x0, x1, y0, y1, z: noseAtX((x0 + x1) / 2) });
    };
    for (const p of front) {
      if (cur && p.x0 - cur.x1 < 18) cur = { x0: cur.x0, x1: Math.max(cur.x1, p.x1), y0: Math.min(cur.y0, p.y0), y1: Math.max(cur.y1, p.y1) };
      else { if (cur) push(cur); cur = { ...p }; }
    }
    if (cur) push(cur);
  }
  const ribs: Rect[] = [];
  if (s.frontRibs) {
    // what the ribs keep clear of: noses, plates (or the parts themselves, 4 mm round them)
    const holes = [
      ...noses.map((n) => ({ x0: n.x0 - 0.5, x1: n.x1 + 0.5 })),
      ...(plates.length ? plates.map((p) => ({ x0: p.x0 - 3, x1: p.x1 + 3 })) : front.map((p) => ({ x0: p.x0 - 4, x1: p.x1 + 4 }))),
    ].sort((a, b) => a.x0 - b.x0);
    let x = -W / 2 + edge;
    const end = W / 2 - edge, y0 = 1.5, y1 = H - 3.2;
    for (const h of holes) {
      if (h.x1 <= x) continue;
      if (h.x0 > x && h.x0 - x >= 10) ribs.push({ x0: x, x1: Math.min(h.x0, end), y0, y1 });
      x = Math.max(x, h.x1);
      if (x >= end) break;
    }
    if (end - x >= 10) ribs.push({ x0: x, x1: end, y0, y1 });
    // ribs only on the deck panels when the body has them (the mixer front stays plain)
    if (decks.length) {
      const cut = ribs.splice(0).flatMap((q) => decks.map((d) => ({ ...q, x0: Math.max(q.x0, d.x0 + (d.x0 > -W / 2 + 1 ? 1.5 : 0)), x1: Math.min(q.x1, d.x1 - (d.x1 < W / 2 - 1 ? 1.5 : 0)) })));
      ribs.push(...cut.filter((q) => q.x1 - q.x0 >= 10));
    }
  }
  // round 12 (R6-4): the likeness feet replace the round feet only; wedge and tall feet are drawn by the stage instead
  const roundFeet = s.feet === 'round';
  const brackets: LikenessPlan['brackets'] = [];
  if (s.capFeet) {
    const y0 = roundFeet ? -feetH : 0;
    for (const sx of [-1, 1]) {
      brackets.push({ x: sx * (W / 2 - 8.8), z: D / 2 - 8.8, w: 22.4, d: 30.4, y0, y1: H + 2.6 });
      brackets.push({ x: sx * (W / 2 - 8.8), z: -(D / 2 - 10.2), w: 22.4, d: 27.6, y0, y1: H + 2.6 });
    }
  }
  const pucks: LikenessPlan['pucks'] = [];
  if (roundFeet && s.puckFeet > 0 && feetH > 0.5) {
    const at = puckSpots(ch, s.puckFeet);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) pucks.push({ x: sx * at.x, z: sz * at.z, r: s.puckFeet / 2, h: feetH });
  }
  const strip = s.ledStrip ? { x0: -W / 2 + edge + 2, x1: W / 2 - edge - 2, y: H - 2.4, z: D / 2 + 0.3, color: s.ledStrip } : null;
  const dark = luminance(ch.color) < 0.3;
  const ribColor = dark ? '#2a2b2f' : mix(ch.color, '#1a1b1e', 0.25);
  const plateColor = dark ? '#17181b' : mix(ch.color, '#0e0e10', 0.4);
  const plan = { ribs, plates, brackets, pucks, strip, ribColor, plateColor };
  return { ...plan, key: JSON.stringify(plan) };
}

/* ------------------------------------------------------------------ */

const box = (w: number, h: number, d: number, x: number, y: number, z: number): THREE.BufferGeometry => new THREE.BoxGeometry(w, h, d).translate(x, y, z);

/** one rib panel: a thin backing and horizontal ribs every 4.2 mm, merged into one geometry */
function ribGeo(q: Rect, z: number): THREE.BufferGeometry {
  // the backing is 1.9 mm thick so the stage's small badge plate on the front edge is buried under it
  const w = q.x1 - q.x0, cx = (q.x0 + q.x1) / 2, list = [box(w, q.y1 - q.y0, 1.9, cx, (q.y0 + q.y1) / 2, z + 0.95)];
  for (let y = q.y0 + 2.6; y <= q.y1 - 2; y += 5.2) list.push(box(w - 0.6, 2.4, 1.2, cx, y, z + 2.2));
  const g = mergeGeometries(list)!;
  list.forEach((l) => l.dispose());
  return g;
}
/** a framed plate: a flat panel and a raised frame 1.6 mm wide round it */
function plateGeos(q: Rect & { z: number }, z: number): { plate: THREE.BufferGeometry; frame: THREE.BufferGeometry } {
  const w = q.x1 - q.x0, h = q.y1 - q.y0, cx = (q.x0 + q.x1) / 2, cy = (q.y0 + q.y1) / 2, f = 1.6, zz = z + q.z;
  const frame = mergeGeometries([
    box(w, f, 1.6, cx, q.y1 - f / 2, zz + 0.8), box(w, f, 1.6, cx, q.y0 + f / 2, zz + 0.8),
    box(f, h - 2 * f, 1.6, q.x0 + f / 2, cy, zz + 0.8), box(f, h - 2 * f, 1.6, q.x1 - f / 2, cy, zz + 0.8),
  ])!;
  return { plate: box(w - 2 * f, h - 2 * f, 0.9, cx, cy, zz + 0.45), frame };
}
function puckGeo(r: number, h: number): THREE.BufferGeometry {
  const pts = [[0, 0], [r - 2.5, 0], [r - 0.6, 0.9], [r, 2.6], [r, h - 1.2], [r - 1.2, h], [0, h]].map(([x, y]) => new THREE.Vector2(x, y));
  return new THREE.LatheGeometry(pts, 48);
}

export interface LikenessObject { group: THREE.Group; led: Led | null; dispose: () => void }
/** plain three.js objects for a plan; register `led` in `leds` while it is shown (BodyLikeness does) */
export function likenessGroup(plan: LikenessPlan, ch: Pick<Chassis, 'depth' | 'height'>): LikenessObject {
  const g = new THREE.Group();
  g.userData.likeness = 1;
  const geos: THREE.BufferGeometry[] = [];
  const add = (geo: THREE.BufferGeometry, mat: THREE.Material, shadow = true): void => {
    geos.push(geo);
    const m = new THREE.Mesh(geo, mat);
    m.castShadow = shadow; m.receiveShadow = true; m.userData.ns = 1; m.raycast = () => undefined;
    g.add(m);
  };
  const z = ch.depth / 2;
  const ribMat = std(`likeness:rib:${plan.ribColor}`, { color: plan.ribColor, roughness: 0.52, metalness: 0.45 });
  for (const q of plan.ribs) add(ribGeo(q, z), ribMat, false);
  const plateMat = std(`likeness:plate:${plan.plateColor}`, { color: plan.plateColor, roughness: 0.6, metalness: 0.3 });
  const frameMat = std('likeness:frame', { color: '#3b3d43', roughness: 0.38, metalness: 0.8 });
  for (const q of plan.plates) { const p = plateGeos(q, z); add(p.plate, plateMat, false); add(p.frame, frameMat, false); }
  const capMat = std('likeness:cap', { color: '#0d0d0f', roughness: 0.55, metalness: 0.2 });
  for (const b of plan.brackets) {
    const geo = rrBox(b.w, b.d, b.y1 - b.y0, 1.6, 0.8, 2).clone().translate(b.x, b.y0, b.z);
    add(geo, capMat);
  }
  const puckMat = std('likeness:puck', { color: '#121214', roughness: 0.85, metalness: 0 });
  for (const p of plan.pucks) add(puckGeo(p.r, p.h).translate(p.x, -p.h, p.z), puckMat);
  let led: Led | null = null;
  if (plan.strip) {
    const s = plan.strip;
    const mat = new THREE.MeshStandardMaterial({ color: mix(s.color, '#0a0a0c', 0.55), roughness: 0.35, emissive: new THREE.Color(s.color), emissiveIntensity: 0 });
    mat.userData.envK = 0.5;
    led = { mat, target: new THREE.Color(s.color), level: 1, gain: 0.9, dim: 0.35 };
    add(box(s.x1 - s.x0, 2.2, 1.4, (s.x0 + s.x1) / 2, s.y, s.z), mat, false);
  }
  return {
    group: g, led,
    dispose: () => { geos.forEach((q) => q.dispose()); if (led) led.mat.dispose(); },
  };
}

/** the likeness details of the body; renders nothing for a body without any of the round 11 fields */
export function BodyLikeness({ r }: { r: ResolvedBuild }) {
  const plan = useMemo(() => likenessPlan(r), [r]);
  const ch = r.build.chassis;
  const obj = useMemo(() => likenessGroup(plan, ch), [plan.key, ch.depth, ch.height]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => {
    if (obj.led) { leds.add(obj.led); envMats.add(obj.led.mat); }
    wake(3);
    return () => { if (obj.led) { leds.delete(obj.led); envMats.delete(obj.led.mat); } obj.dispose(); };
  }, [obj]);
  if (!plan.ribs.length && !plan.plates.length && !plan.brackets.length && !plan.pucks.length && !plan.strip) return null;
  return <primitive object={obj.group} />;
}
