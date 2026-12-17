/**
 * Pointer to faceplate maths for drag and drop from the options panel (same maths as the part drag in Stage).
 * Faceplate millimetres: origin top-left, +x right, +y toward the DJ.
 */
import * as THREE from 'three';
import { bodyShape, dropAt } from '../core/defaults';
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
  return document.querySelector<HTMLCanvasElement>('.stage-canvas canvas');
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

/** Which surface a client position points at: a wall when the ray meets it inside its outline before the plate, otherwise the plate. */
export function clientToSurface(cx: number, cy: number): { face: 'top' | 'front' | 'rear'; x: number; y: number } | null {
  const { width, height } = useBuilder.getState().build.chassis;
  for (const face of ['front', 'rear'] as const) {
    const w = clientToWall(cx, cy, face);
    if (w && w.x >= 0 && w.x <= width && w.y >= 0 && w.y <= height) return { face, ...w };
  }
  const p = clientToPlate(cx, cy);
  return p ? { face: 'top', ...p } : null;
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
