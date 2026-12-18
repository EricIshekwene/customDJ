/**
 * Pointer to faceplate maths for drag and drop from the options panel (same maths as the part drag in Stage).
 * Faceplate millimetres: origin top-left, +x right, +y toward the DJ.
 */
import * as THREE from 'three';
import { bodyShape, dropAt, surfaceFrame, surfacesOf } from '../core/defaults';
import type { SurfaceInfo } from '../core/defaults';
import type { Chassis, EngravingSurface } from '../core/types';
import { useBuilder } from '../core/store';
import { stageHandles } from './shared';

const ray = new THREE.Raycaster();
const ndc = new THREE.Vector2();
const inv = new THREE.Matrix4();
const localRay = new THREE.Ray();
const hit = new THREE.Vector3();
const v = new THREE.Vector3();
const toBody = new THREE.Matrix4();
const plane = new THREE.Plane();

/**
 * World matrix of the device space (X = x - width/2, Z = y - depth/2). The body handle is the tilt group, which
 * pivots on the front edge and holds the device in a single offset child, so that child is the device space.
 */
function deviceMatrix(body: THREE.Object3D): THREE.Matrix4 {
  const only = body.children.length === 1 ? body.children[0] : null;
  const device = only && (only as THREE.Group).isGroup ? only : body;
  device.updateWorldMatrix(true, false);
  return device.matrixWorld;
}

export function stageCanvas(): HTMLCanvasElement | null {
  return document.querySelector<HTMLCanvasElement>('.stage-canvas canvas') ?? stageHandles.canvas;
}

/** Faceplate point (mm) under a client position, or null when the ray misses the plate or the stage is not ready. */
export function clientToPlate(cx: number, cy: number): { x: number; y: number } | null {
  const el = stageCanvas();
  const camera = stageHandles.controls?.camera;
  const body = stageHandles.body;
  if (!el || !camera || !body) return null;
  const rect = el.getBoundingClientRect();
  if (rect.width < 1 || rect.height < 1) return null;
  ndc.set(((cx - rect.left) / rect.width) * 2 - 1, -((cy - rect.top) / rect.height) * 2 + 1);
  camera.updateMatrixWorld();
  ray.setFromCamera(ndc, camera);
  const device = deviceMatrix(body);
  inv.copy(body.matrixWorld).invert();
  localRay.copy(ray.ray).applyMatrix4(inv);
  if (!localRay.intersectPlane(stageHandles.plate, hit)) return null;
  const chassis = useBuilder.getState().build.chassis;
  const { width, depth } = chassis;
  const toDevice = toBody.copy(device).invert().multiply(body.matrixWorld);
  v.copy(hit).applyMatrix4(toDevice);
  // round 7: over a recessed or raised section the pointer is on that panel, not on the main plate: intersect again at its height
  const d = dropAt(chassis, v.x + width / 2, v.z + depth / 2);
  if (d) {
    plane.copy(stageHandles.plate); plane.constant += d;
    if (localRay.intersectPlane(plane, hit)) {
      const p2 = hit.clone().applyMatrix4(toDevice);
      // keep the second hit only when it is still over the same height (near a bevelled wall the first answer stands)
      if (dropAt(chassis, p2.x + width / 2, p2.z + depth / 2) === d) v.copy(p2);
    }
  }
  return { x: v.x + width / 2, y: v.z + depth / 2 };
}

/**
 * Point on the front or rear wall (mm: x from the body's left edge as the DJ sees it, y down from the wall's top edge)
 * under a client position, or null when the ray misses that wall's plane, hits it from behind, or the stage is not ready.
 */
export function clientToWall(cx: number, cy: number, face: 'front' | 'rear'): { x: number; y: number } | null {
  const el = stageCanvas();
  const camera = stageHandles.controls?.camera;
  const body = stageHandles.body;
  if (!el || !camera || !body) return null;
  const rect = el.getBoundingClientRect();
  if (rect.width < 1 || rect.height < 1) return null;
  ndc.set(((cx - rect.left) / rect.width) * 2 - 1, -((cy - rect.top) / rect.height) * 2 + 1);
  camera.updateMatrixWorld();
  ray.setFromCamera(ndc, camera);
  const chassis = useBuilder.getState().build.chassis;
  const { width, depth, height } = chassis;
  const rise = face === 'rear' ? (bodyShape(chassis).raised ? bodyShape(chassis).rearRise : 0) : 0;
  // device space: the front wall is the plane z = +depth / 2, the rear wall z = -depth / 2
  inv.copy(deviceMatrix(body)).invert();
  localRay.copy(ray.ray).applyMatrix4(inv);
  const out = face === 'front' ? 1 : -1;
  if (localRay.direction.z * out >= 0) return null; // looking at the wall from inside or edge-on
  plane.set(v.set(0, 0, 1), -out * depth / 2);
  if (!localRay.intersectPlane(plane, hit)) return null;
  return { x: hit.x + width / 2, y: height + rise - hit.y };
}

export interface SurfaceHit {
  /** the surface under the pointer, as stored in `Engraving.surface` */
  surface: EngravingSurface;
  /** the same as a string key ('top', 'front', 'rear', 'left', 'right', 'part:<id>') */
  id: string;
  /** which wall of the body it belongs to (part faces and the faceplate are 'top'; the sides have none) */
  face?: 'top' | 'front' | 'rear';
  /** the point in the surface's own frame, mm (origin top-left as seen facing it from outside) */
  x: number;
  y: number;
}

const fo = new THREE.Vector3(), fu = new THREE.Vector3(), fv = new THREE.Vector3(), fn = new THREE.Vector3();
/** the pointer ray in the body's own frame (through tilt and feet), or false when the stage is not ready */
function deviceRay(cx: number, cy: number): boolean {
  const el = stageCanvas();
  const camera = stageHandles.controls?.camera;
  const body = stageHandles.body;
  if (!el || !camera || !body) return false;
  const rect = el.getBoundingClientRect();
  if (rect.width < 1 || rect.height < 1) return false;
  ndc.set(((cx - rect.left) / rect.width) * 2 - 1, -((cy - rect.top) / rect.height) * 2 + 1);
  camera.updateMatrixWorld();
  ray.setFromCamera(ndc, camera);
  inv.copy(deviceMatrix(body)).invert();
  localRay.copy(ray.ray).applyMatrix4(inv);
  return true;
}
/** how far a side surface stands out from the nominal body side: cheeks and rails sit over it */
export function sideOffset(chassis: Chassis): number {
  if (chassis.sideCheeks && chassis.sideCheeks !== 'none') return 8.1;
  return bodyShape(chassis).endCaps === 'rails' ? 2 : 0;
}
/**
 * The point on ONE surface's plane under a client position, in that surface's frame (not limited to its outline:
 * a drag can run past the edge and the store clamps). Null when the ray is parallel to it or the surface is gone.
 */
export function clientOnSurface(cx: number, cy: number, surface: EngravingSurface, frontOnly = false): { x: number; y: number; t: number } | null {
  if (!deviceRay(cx, cy)) return null;
  const build = useBuilder.getState().build;
  const f = surfaceFrame(build, surface);
  if (!f) return null;
  fo.fromArray(f.origin); fu.fromArray(f.u); fv.fromArray(f.v); fn.fromArray(f.n);
  if (surface === 'left' || surface === 'right') fo.addScaledVector(fn, sideOffset(build.chassis));
  const facing = localRay.direction.dot(fn);
  if (Math.abs(facing) < 1e-5 || (frontOnly && facing > 0)) return null;
  const t = fo.clone().sub(localRay.origin).dot(fn) / facing;
  if (t <= 0) return null;
  hit.copy(localRay.direction).multiplyScalar(t).add(localRay.origin).sub(fo);
  return { x: hit.dot(fu), y: hit.dot(fv), t };
}

/**
 * Which surface a client position points at (round 8): the faceplate, the front or back wall, the left or right side,
 * or the large face of a part (a jog or platter top, a plate). The nearest surface the ray meets inside its outline
 * wins. `x`, `y` are in that surface's own frame (core/BODY.md "Engraving surfaces"). `options.body` = body surfaces only.
 */
export function clientToSurface(cx: number, cy: number, options?: { body?: boolean }): SurfaceHit | null {
  const build = useBuilder.getState().build;
  let best: (SurfaceHit & { t: number }) | null = null;
  let list: SurfaceInfo[];
  try { list = surfacesOf(build); } catch { return null; }
  for (const info of list) {
    if (options?.body && info.kind === 'part') continue;
    const p = clientOnSurface(cx, cy, info.surface, true);
    if (!p || (best && p.t >= best.t)) continue;
    const inside = info.round ? Math.hypot(p.x - info.w / 2, p.y - info.h / 2) <= info.w / 2 : p.x >= 0 && p.x <= info.w && p.y >= 0 && p.y <= info.h;
    if (!inside) continue;
    best = { surface: info.surface, id: info.id, face: info.kind === 'side' ? undefined : info.id === 'front' || info.id === 'rear' ? info.id : 'top', x: p.x, y: p.y, t: p.t };
  }
  if (!best) return null;
  if (best.id === 'top') {
    // the faceplate answer follows recessed and raised panels
    const q = clientToPlate(cx, cy);
    if (q) { best.x = q.x; best.y = q.y; }
  }
  const { t: _t, ...out } = best;
  void _t;
  return out;
}

/** Client position of a point on a surface (its own frame, mm), or null when it is behind the camera or the stage is not ready. */
export function surfaceToClient(surface: EngravingSurface, x: number, y: number): { x: number; y: number } | null {
  const el = stageCanvas();
  const camera = stageHandles.controls?.camera;
  const body = stageHandles.body;
  if (!el || !camera || !body) return null;
  const build = useBuilder.getState().build;
  const f = surfaceFrame(build, surface);
  if (!f) return null;
  fo.fromArray(f.origin).addScaledVector(fu.fromArray(f.u), x).addScaledVector(fv.fromArray(f.v), y);
  if (surface === 'left' || surface === 'right') fo.addScaledVector(fn.fromArray(f.n), sideOffset(build.chassis));
  camera.updateMatrixWorld();
  fo.applyMatrix4(deviceMatrix(body)).project(camera);
  if (fo.z > 1 || fo.z < -1) return null;
  const rect = el.getBoundingClientRect();
  return { x: rect.left + ((fo.x + 1) / 2) * rect.width, y: rect.top + ((1 - fo.y) / 2) * rect.height };
}

/** Client position of a faceplate point (mm), or null when it is behind the camera or the stage is not ready. */
export function plateToClient(x: number, y: number): { x: number; y: number } | null {
  const el = stageCanvas();
  const camera = stageHandles.controls?.camera;
  const body = stageHandles.body;
  if (!el || !camera || !body) return null;
  const rect = el.getBoundingClientRect();
  const { width, depth } = useBuilder.getState().build.chassis;
  // device space to body space, where the plate plane lives
  toBody.copy(body.matrixWorld).invert().multiply(deviceMatrix(body));
  v.set(x - width / 2, 0, y - depth / 2).applyMatrix4(toBody);
  stageHandles.plate.projectPoint(v, v);
  v.applyMatrix4(body.matrixWorld).project(camera);
  if (v.z > 1 || v.z < -1) return null;
  return { x: rect.left + ((v.x + 1) / 2) * rect.width, y: rect.top + ((1 - v.y) / 2) * rect.height };
}
