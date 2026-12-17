/**
 * Pointer to faceplate maths for drag and drop from the options panel (same maths as the part drag in Stage).
 * Faceplate millimetres: origin top-left, +x right, +y toward the DJ.
 */
import * as THREE from 'three';
import { useBuilder } from '../core/store';
import { stageHandles } from './shared';

const ray = new THREE.Raycaster();
const ndc = new THREE.Vector2();
const inv = new THREE.Matrix4();
const localRay = new THREE.Ray();
const hit = new THREE.Vector3();
const v = new THREE.Vector3();
const toBody = new THREE.Matrix4();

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
  // body space to world to device space
  hit.applyMatrix4(body.matrixWorld).applyMatrix4(inv.copy(device).invert());
  const { width, depth } = useBuilder.getState().build.chassis;
  return { x: hit.x + width / 2, y: hit.z + depth / 2 };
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
