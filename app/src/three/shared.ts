/**
 * Shared 3D plumbing: caches, live (eased) scene values, geometry builders and surface materials.
 * 1 three unit = 1 mm.
 */
import type { CameraControls } from '@react-three/drei';
import { useEffect, useMemo } from 'react';
import * as THREE from 'three';
import type { ChassisFinish, ChassisMaterial } from '../core/types';

export const D2R = Math.PI / 180;
export const SANS = '-apple-system, "SF Pro Display", "Helvetica Neue", Arial, sans-serif';
export const MONO = 'ui-monospace, Menlo, monospace';
export const SERIF = 'Georgia, serif';
export const SCRIPT = '"Snell Roundhand", "Brush Script MT", cursive';
export const CONDENSED = '"Arial Narrow", "Helvetica Neue", Arial, sans-serif';

/* ---------------- live values (eased once per frame by the ticker in Stage) ---------------- */

export const live = {
  club: 0,
  clubTarget: 0,
  glow: 0.8,
  cap: new THREE.Color('#1b1b1d'),
  button: new THREE.Color('#232326'),
  pad: new THREE.Color('#2a2a2e'),
  /** seconds (clock time) until which the shadow map keeps refreshing */
  shadowUntil: 0,
  now: 0,
  /** play mode on (mirrors usePlay.enabled, refreshed every frame by the ticker) */
  play: false,
};
/** keys of the controls currently held down in play mode */
export const pressed = new Set<string>();
/** shared camera / plate handles (also used by the dev harness) */
export const stageHandles = { controls: null as CameraControls | null, plate: new THREE.Plane(), body: null as THREE.Group | null };
export function touchShadows(seconds = 1.4): void {
  live.shadowUntil = Math.max(live.shadowUntil, live.now + seconds);
}

/* ---------------- generic caches with LRU eviction ---------------- */

type Pool = Map<string, unknown>;
const cache: Pool = new Map();
/** large canvases (1024 px platter tops, screens, socket strips) and the materials that hold them: kept few */
const bigCache: Pool = new Map();
function lookup<T>(pool: Pool, max: number, drop: number, key: string, make: () => T): T {
  let v = pool.get(key) as T | undefined;
  if (v !== undefined) {
    // refresh recency so entries still on screen are the last to go
    pool.delete(key);
    pool.set(key, v);
    return v;
  }
  v = make();
  pool.set(key, v);
  if (pool.size > max) {
    let n = drop;
    for (const [k, old] of pool) {
      if (n-- <= 0) break;
      if (k.startsWith('look:')) continue; // colour-eased by the ticker for the whole session
      // an evicted entry that is still mounted keeps working: three re-uploads it on its next draw
      (old as { dispose?: () => void }).dispose?.();
      haloMats.delete(old as THREE.MeshBasicMaterial);
      envMats.delete(old as THREE.MeshStandardMaterial);
      pool.delete(k);
    }
  }
  return v;
}
export function cached<T>(key: string, make: () => T): T {
  return lookup(cache, 900, 150, key, make);
}
export function cachedBig<T>(key: string, make: () => T): T {
  return lookup(bigCache, 40, 8, key, make);
}

/* ---------------- canvas helpers ---------------- */

export function makeCanvas(w: number, h: number): [HTMLCanvasElement, CanvasRenderingContext2D] {
  const c = document.createElement('canvas');
  c.width = Math.max(2, Math.round(w));
  c.height = Math.max(2, Math.round(h));
  return [c, c.getContext('2d')!];
}
export function canvasTex(c: HTMLCanvasElement, srgb = true, repeat = false): THREE.CanvasTexture {
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
  t.anisotropy = 8;
  if (repeat) t.wrapS = t.wrapT = THREE.RepeatWrapping;
  return t;
}
/** deterministic rng */
export function rng(seed: number): () => number {
  let s = seed >>> 0 || 1;
  return () => {
    s = (s + 0x6d2b79f5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const tmpA = new THREE.Color();
const tmpB = new THREE.Color();
export function mix(a: string, b: string, t: number): string {
  return `#${tmpA.set(a).lerp(tmpB.set(b), t).getHexString()}`;
}
export function luminance(hex: string): number {
  tmpA.set(hex);
  return 0.2126 * tmpA.r + 0.7152 * tmpA.g + 0.0722 * tmpA.b;
}

/* ---------------- geometry builders ---------------- */

export const BOX = new THREE.BoxGeometry(1, 1, 1);
/** unit plane lying flat on XZ, facing up */
export const FLAT = new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2);
export const SPHERE = new THREE.SphereGeometry(1, 10, 8);
export const CYL = new THREE.CylinderGeometry(1, 1, 1, 20);

export function rrShape(w: number, h: number, r: number): THREE.Shape {
  const s = new THREE.Shape();
  rrPath(s, w, h, r);
  return s;
}
export function rrPath(s: THREE.Path, w: number, h: number, r: number): void {
  const x = -w / 2, y = -h / 2;
  r = Math.max(0.01, Math.min(r, w / 2 - 0.001, h / 2 - 0.001));
  s.moveTo(x + r, y);
  s.lineTo(x + w - r, y);
  s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0, false);
  s.lineTo(x + w, y + h - r);
  s.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2, false);
  s.lineTo(x + r, y + h);
  s.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI, false);
  s.lineTo(x, y + r);
  s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5, false);
}

const q = (n: number): number => Math.round(n * 100) / 100;

/** rounded box standing on the XZ plane (base y=0, top y=h), w along X, d along Z, bevelled top edge */
export function rrBox(w: number, d: number, h: number, r: number, bevel = 0.4, bseg = 2, curve = 6): THREE.BufferGeometry {
  return cached(`rrbox:${q(w)}:${q(d)}:${q(h)}:${q(r)}:${bevel}:${bseg}:${curve}`, () => {
    const b = Math.max(0, Math.min(bevel, h / 2 - 0.01, w / 2 - 0.05, d / 2 - 0.05));
    const g = new THREE.ExtrudeGeometry(rrShape(w, d, Math.max(r, b + 0.05)), {
      depth: h - 2 * b, bevelEnabled: b > 0, bevelThickness: b, bevelSize: b, bevelOffset: -b, bevelSegments: bseg, curveSegments: curve,
    });
    g.rotateX(-Math.PI / 2);
    g.translate(0, b, 0);
    return g;
  });
}

/** flat rounded-rectangle outline band on the XZ plane */
export function rrBand(w: number, d: number, r: number, t: number): THREE.BufferGeometry {
  return cached(`rrband:${q(w)}:${q(d)}:${q(r)}:${t}`, () => {
    const s = rrShape(w, d, r);
    const hole = new THREE.Path();
    rrPath(hole, w - 2 * t, d - 2 * t, Math.max(0.2, r - t));
    s.holes.push(hole);
    return new THREE.ShapeGeometry(s, 8).rotateX(-Math.PI / 2);
  });
}
export function rrFlat(w: number, d: number, r: number): THREE.BufferGeometry {
  return cached(`rrflat:${q(w)}:${q(d)}:${q(r)}`, () => new THREE.ShapeGeometry(rrShape(w, d, r), 8).rotateX(-Math.PI / 2));
}

export interface Flute { n: number; depth: number; y0: number; y1: number; pow?: number }
/** solid of revolution around Y from a bottom-to-top [radius, y] profile, optionally fluted (ribs / scallops) */
export function lathe(key: string, pts: Array<[number, number]>, seg = 40, flute?: Flute): THREE.BufferGeometry {
  return cached(`lathe:${key}`, () => {
    const g = new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(r, 0.0001), y)), seg);
    if (flute) {
      const pos = g.attributes.position as THREE.BufferAttribute;
      for (let i = 0; i < pos.count; i++) {
        const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
        const r = Math.hypot(x, z);
        if (r < 0.01 || y < flute.y0 - 1e-4 || y > flute.y1 + 1e-4) continue;
        const a = Math.atan2(z, x);
        const k = Math.pow(0.5 - 0.5 * Math.cos(flute.n * a), flute.pow ?? 1);
        const nr = r - flute.depth * k;
        pos.setXYZ(i, Math.cos(a) * nr, y, Math.sin(a) * nr);
      }
      g.computeVertexNormals();
    }
    return g;
  });
}
export function ringFlat(r0: number, r1: number, seg = 64): THREE.BufferGeometry {
  return cached(`ring:${q(r0)}:${q(r1)}:${seg}`, () => new THREE.RingGeometry(r0, r1, seg).rotateX(-Math.PI / 2));
}
export function disc(r: number, seg = 64): THREE.BufferGeometry {
  return cached(`disc:${q(r)}:${seg}`, () => new THREE.CircleGeometry(r, seg).rotateX(-Math.PI / 2));
}

/* ---------------- materials ---------------- */

export function std(key: string, p: THREE.MeshStandardMaterialParameters): THREE.MeshStandardMaterial {
  return cached(`std:${key}`, () => new THREE.MeshStandardMaterial(p));
}
export function phys(key: string, p: THREE.MeshPhysicalMaterialParameters): THREE.MeshPhysicalMaterial {
  return cached(`phys:${key}`, () => new THREE.MeshPhysicalMaterial(p));
}
export function basic(key: string, p: THREE.MeshBasicMaterialParameters): THREE.MeshBasicMaterial {
  return cached(`basic:${key}`, () => new THREE.MeshBasicMaterial(p));
}

/** physical surface parameters for a chassis material + finish */
export function surfaceParams(material: ChassisMaterial, finish: ChassisFinish): THREE.MeshPhysicalMaterialParameters {
  let roughness = 0.65, metalness = 0, clearcoat = 0, anisotropy = 0;
  if (material === 'polycarbonate') { roughness = 0.25; clearcoat = 0.6; }
  if (material === 'aluminum') { roughness = 0.35; metalness = 1; }
  if (material === 'steel') { roughness = 0.5; metalness = 1; }
  const metal = metalness > 0;
  switch (finish) {
    case 'matte': roughness = Math.min(0.92, roughness + 0.2); clearcoat = 0; break;
    case 'satin': break;
    case 'gloss': roughness = Math.min(roughness, metal ? 0.14 : 0.2); clearcoat = metal ? 0.5 : 1; break;
    case 'brushed': anisotropy = 0.75; roughness = Math.max(0.3, roughness); break;
    case 'anodized': metalness = Math.max(metalness, 0.85); roughness = Math.max(0.45, roughness + 0.1); break;
  }
  return { roughness, metalness, clearcoat, clearcoatRoughness: 0.12, anisotropy };
}

/* ----- materials that reflect less of the studio than the scene default -----
 * Material.envMapIntensity only applies to a material's own envMap, so the ticker hands these the scene
 * environment explicitly and scales it (glass over displays, lit caps and platter tops would otherwise
 * mirror the overhead softbox and wash out in the top view). */
export const envMats = new Set<THREE.MeshStandardMaterial>();
export function dimEnv<T extends THREE.MeshStandardMaterial>(mat: T, k: number): T {
  mat.userData.envK = k;
  envMats.add(mat);
  return mat;
}

/* ----- look-bound shared materials: their colour follows look.capColor / buttonColor / padColor smoothly ----- */

export const lookMats: Array<{ mat: THREE.MeshStandardMaterial; src: 'cap' | 'button' | 'pad' }> = [];
export function lookMat(src: 'cap' | 'button' | 'pad', variant: string, p: THREE.MeshPhysicalMaterialParameters): THREE.MeshPhysicalMaterial {
  return cached(`look:${src}:${variant}`, () => {
    const mat = new THREE.MeshPhysicalMaterial({ ...p, color: live[src].clone() });
    lookMats.push({ mat, src });
    return mat;
  });
}

/* ----- LED materials: one per lit thing, emissive colour + intensity eased by the ticker ----- */

export interface Led { mat: THREE.MeshStandardMaterial; target: THREE.Color; level: number; gain: number; dim: number; key?: string }
export const leds = new Set<Led>();
export function useLed(color: string, lit: boolean, opts: { base?: string; gain?: number; dim?: number; roughness?: number; key?: string } = {}): THREE.MeshStandardMaterial {
  const led = useMemo<Led>(() => ({
    mat: dimEnv(new THREE.MeshStandardMaterial({ color: opts.base ?? '#101012', roughness: opts.roughness ?? 0.4, emissive: new THREE.Color(color), emissiveIntensity: 0 }), 0.5),
    target: new THREE.Color(color), level: 0, gain: 1, dim: 0.05,
  }), []); // eslint-disable-line react-hooks/exhaustive-deps
  led.target.set(color);
  led.dim = opts.dim ?? 0.05;
  led.level = lit ? 1 : led.dim;
  led.key = opts.key;
  led.gain = opts.gain ?? 1;
  if (opts.base) led.mat.color.set(opts.base);
  useEffect(() => {
    leds.add(led);
    envMats.add(led.mat);
    return () => { leds.delete(led); envMats.delete(led.mat); led.mat.dispose(); };
  }, [led]);
  return led.mat;
}

/* ----- additive halos (fake bloom) ----- */

export const haloMats = new Set<THREE.MeshBasicMaterial>();
let haloTexture: THREE.CanvasTexture | null = null;
function haloTex(): THREE.CanvasTexture {
  if (haloTexture) return haloTexture;
  const [c, ctx] = makeCanvas(128, 128);
  const g = ctx.createRadialGradient(64, 64, 0, 64, 64, 64);
  g.addColorStop(0, 'rgba(255,255,255,0.9)');
  g.addColorStop(0.35, 'rgba(255,255,255,0.32)');
  g.addColorStop(0.7, 'rgba(255,255,255,0.07)');
  g.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 128, 128);
  haloTexture = canvasTex(c);
  return haloTexture;
}
export function haloMat(color: string, strength = 1): THREE.MeshBasicMaterial {
  return cached(`halo:${color}:${strength}`, () => {
    const m = new THREE.MeshBasicMaterial({
      map: haloTex(), color, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false,
    });
    m.userData.k = strength;
    haloMats.add(m);
    return m;
  });
}
