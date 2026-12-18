/**
 * Shared 3D plumbing: caches, live (eased) scene values, geometry builders and surface materials.
 * 1 three unit = 1 mm.
 */
import type { CameraControls } from '@react-three/drei';
import { useEffect, useMemo } from 'react';
import { invalidate } from '@react-three/fiber';
import * as THREE from 'three';
import { create } from 'zustand';
import { BODY_LIMITS, PUCK_FEET_LIMITS } from '../core/defaults';
import type { ChassisFinish, ChassisMaterial, EngravingSurface } from '../core/types';

export const D2R = Math.PI / 180;
export const SANS = '-apple-system, "SF Pro Display", "Helvetica Neue", Arial, sans-serif';
export const MONO = 'ui-monospace, Menlo, monospace';
export const SERIF = 'Georgia, serif';
export const SCRIPT = '"Snell Roundhand", "Brush Script MT", cursive';
export const CONDENSED = '"Arial Narrow", "Helvetica Neue", Arial, sans-serif';

/* ---------------- live values (eased once per frame by the ticker in Stage) ---------------- */

export const live = {
  glow: 0.8,
  cap: new THREE.Color('#1b1b1d'),
  button: new THREE.Color('#232326'),
  pad: new THREE.Color('#2a2a2e'),
  /** seconds (clock time) until which the shadow map keeps refreshing */
  shadowUntil: 0,
  now: 0,
  /** play mode on (mirrors usePlay.enabled, refreshed every frame by the ticker) */
  play: false,
  /** current (eased) tilt of the body in radians, written by the scene every frame */
  tilt: 0,
  /**
   * dark mode, eased 0..1 over 400 ms (round 8). Round 12: dark mode is the app's theme only. The device is drawn and
   * lit the same way in light and dark (the backdrop is darker); only a piece made to glow in the dark (the jog's
   * "Glow under the wheel") shines more. No bloom pass, no extra drive, no halos round keys, pads, rings or screens.
   */
  dark: 0,
  darkLin: 0,
  darkTarget: 0,
};

/**
 * Round 12: how hard an LED is driven (its emissive intensity before play-mode overrides). The same in light and dark
 * mode: dark mode is only the app's theme. A piece made to glow in the dark (`darkBoost` > 0, only the jog's underglow)
 * shines `1 + darkBoost` times as bright once the room is dark (`dark` 0..1).
 */
export function ledDrive(level: number, gain: number, glow: number, play: boolean, dark: number, darkBoost = 0): number {
  return level * gain * (play ? Math.max(glow, 0.6) : glow) * 1.1 * (1 + Math.max(0, darkBoost) * Math.min(1, Math.max(0, dark)));
}
/**
 * Round 12: the opacity of a soft pool of light on the panel (`useHalo`). Only the jog's underglow has one: faint in
 * light mode, stronger in the dark (`darkBoost`), never through a bloom pass.
 */
export function haloDrive(k: number, glow: number, dark: number, darkBoost: number): number {
  return k * glow * (0.22 + Math.max(0, darkBoost) * Math.min(1, Math.max(0, dark)));
}
/** keys of the controls currently held down in play mode */
export const pressed = new Set<string>();
/** shared camera / plate handles (also used by the dev harness) */
export const stageHandles = {
  controls: null as CameraControls | null, plate: new THREE.Plane(), body: null as THREE.Group | null,
  scene: null as THREE.Scene | null,
  /** the canvas element the stage draws into */
  canvas: null as HTMLCanvasElement | null,
  /** renderer.info.memory + cache sizes (dev / tests) */
  memory: null as (() => Record<string, number>) | null,
  /** renders one frame and returns a PNG data URL of the stage (set by Stage; used by Review "Save picture") */
  snapshot: null as (() => string) | null,
  /** renderer counters: frames drawn so far, draw calls / triangles of the last frame, shader programs (dev / tests) */
  stats: null as (() => { frame: number; calls: number; triangles: number; programs: number }) | null,
  /** request a redraw (the canvas only draws on demand); `frames` keeps it drawing for at least that many frames */
  invalidate: (frames = 2): void => wake(frames),
};
export function touchShadows(seconds = 1.4): void {
  live.shadowUntil = Math.max(live.shadowUntil, live.now + seconds);
  wake(3);
}

/* ---------------- generic caches with LRU eviction ---------------- */

type Pool = Map<string, unknown>;
const cache: Pool = new Map();
/** large canvases (screens, socket strips, platter tops) and the materials that hold them: kept few */
const bigCache: Pool = new Map();
/** small per-family pools for content-keyed canvases (platter engravings ...) */
const families = new Map<string, Pool>();

const TEX_SLOTS = ['map', 'bumpMap', 'emissiveMap', 'normalMap', 'roughnessMap', 'metalnessMap', 'alphaMap'] as const;
/** every geometry, material, texture and instance buffer that a mesh in the scene references right now */
function mountedResources(): Set<unknown> | null {
  const scene = stageHandles.scene;
  if (!scene) return null;
  const used = new Set<unknown>();
  scene.traverse((o) => {
    const m = o as THREE.InstancedMesh;
    if (!m.geometry && !m.material) return;
    used.add(m.geometry);
    if (m.instanceMatrix) used.add(m.instanceMatrix);
    for (const mat of Array.isArray(m.material) ? m.material : [m.material]) {
      if (!mat) continue;
      used.add(mat);
      for (const slot of TEX_SLOTS) { const t = (mat as unknown as Record<string, unknown>)[slot]; if (t) used.add(t); }
    }
  });
  return used;
}
function isMounted(v: unknown, used: Set<unknown>): boolean {
  if (used.has(v)) return true;
  const o = v as { map?: unknown; bump?: unknown; instanceMatrix?: unknown; geometry?: unknown };
  return (!!o.map && used.has(o.map)) || (!!o.bump && used.has(o.bump)) || (!!o.instanceMatrix && used.has(o.instanceMatrix));
}
function release(v: unknown): void {
  const o = v as { dispose?: () => void; map?: THREE.Texture; bump?: THREE.Texture; isTexture?: boolean };
  if (typeof o.dispose === 'function') o.dispose();
  else { o.map?.dispose?.(); o.bump?.dispose?.(); }
  envMats.delete(v as THREE.MeshStandardMaterial);
}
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
    // oldest first, and never anything a mounted mesh still draws with
    const used = mountedResources();
    if (used) {
      let n = Math.max(drop, pool.size - max);
      for (const [k, old] of pool) {
        if (n <= 0) break;
        if (k === key || k.startsWith('look:') || isMounted(old, used)) continue;
        release(old);
        pool.delete(k);
        n--;
      }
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
/** content-keyed entry in a small LRU of its own (for example 24 platter engravings) */
export function cachedIn<T>(family: string, max: number, key: string, make: () => T): T {
  let pool = families.get(family);
  if (!pool) families.set(family, (pool = new Map()));
  return lookup(pool, max, 1, key, make);
}
/** live sizes of the caches and registries (dev / tests) */
export function cacheStats(): Record<string, number> {
  const out: Record<string, number> = { cache: cache.size, big: bigCache.size, lookMats: lookMats.length, halos: halos.size, leds: leds.size, envMats: envMats.size };
  for (const [k, p] of families) out[k] = p.size;
  return out;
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
  let roughness = 0.65, metalness = 0, clearcoat = 0, anisotropy = 0, sheen = 0, clearcoatRoughness = 0.12;
  if (material === 'polycarbonate') { roughness = 0.25; clearcoat = 0.6; }
  if (material === 'aluminum') { roughness = 0.35; metalness = 1; }
  if (material === 'steel') { roughness = 0.5; metalness = 1; }
  const metal = metalness > 0;
  switch (finish) {
    // powder coat: very diffuse with a faint soft sheen at grazing angles
    case 'matte': roughness = Math.min(0.94, roughness + 0.24); clearcoat = 0; sheen = metal ? 0 : 0.12; break;
    // satin: a broad, soft highlight
    case 'satin': roughness = metal ? roughness : 0.46; clearcoat = metal ? 0 : Math.max(clearcoat, 0.18); clearcoatRoughness = 0.45; break;
    // gloss: lacquered, sharp reflections of the softboxes
    // round 13: gloss on a metal body is lacquered paint (colour under a clear coat), not a coloured mirror: a bare
    // red mirror went near-black from the usual three-quarter view and pastel from above
    case 'gloss': if (metal) { metalness = 0.3; roughness = 0.3; } else roughness = Math.min(roughness, 0.16); clearcoat = 1; clearcoatRoughness = 0.04; break;
    case 'brushed': anisotropy = 0.8; roughness = Math.max(0.3, roughness); break;
    case 'anodized': metalness = Math.max(metalness, 0.85); roughness = Math.max(0.45, roughness + 0.1); break;
  }
  return { roughness, metalness, clearcoat, clearcoatRoughness, anisotropy, sheen, sheenRoughness: 0.6, sheenColor: new THREE.Color('#b8b8c4') };
}

/**
 * Round 13: how much of the studio a GLOSS top reflects, by how squarely the camera looks down on it (`facing` = the
 * cosine between the view direction and the top's normal; 1 = straight from above). From above, a lacquered top would
 * mirror the big overhead softbox over its whole face and its colour washed out to a pastel (LIB12's gloss variants);
 * a real one seen from above mirrors the dark room and the camera. So the reflection fades out over the last 30 degrees
 * to `GLOSS_TOP_K` straight down, and stays as it was (1) from the usual three-quarter views.
 */
export const GLOSS_TOP_K = 0.3;
export function glossViewK(facing: number): number {
  const t = THREE.MathUtils.clamp((facing - 0.86) / (0.985 - 0.86), 0, 1);
  return 1 - (1 - GLOSS_TOP_K) * t * t * (3 - 2 * t);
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

/**
 * C1-8: the look as the parts draw it: every colour and the legends, not the glow (the Ticker eases each LED and the jog
 * underglow to live.glow every frame, so no part reads look.glow). Equal keys: the parts need no re-render.
 */
export function partsLookKey(look: { accent: string; capColor: string; buttonColor: string; padColor: string; legendColor: string; legends: boolean }): string {
  return `${look.accent}|${look.capColor}|${look.buttonColor}|${look.padColor}|${look.legendColor}|${look.legends ? 1 : 0}`;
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

export interface Led { mat: THREE.MeshStandardMaterial; target: THREE.Color; level: number; gain: number; dim: number; key?: string; /** eased intensity */ cur?: number; /** round 12: only a glow-in-the-dark piece (the jog's underglow) shines more in the dark: 1 + darkBoost times */ darkBoost?: number }
export const leds = new Set<Led>();
export function useLed(color: string, lit: boolean, opts: { base?: string; gain?: number; dim?: number; roughness?: number; key?: string; coat?: number; bump?: THREE.Texture; bumpScale?: number; darkBoost?: number } = {}): THREE.MeshStandardMaterial {
  const led = useMemo<Led>(() => ({
    // a clear-coated cap (gloss plastic over the LED) is physical; everything else stays on the cheaper standard shader
    // registered in envMats by the effect below, never here: a render that React throws away (strict mode, suspense) must not leave an orphan in the set
    mat: opts.coat
      ? new THREE.MeshPhysicalMaterial({ color: opts.base ?? '#101012', roughness: opts.roughness ?? 0.4, emissive: new THREE.Color(color), emissiveIntensity: 0, clearcoat: opts.coat, clearcoatRoughness: 0.1 })
      : new THREE.MeshStandardMaterial({ color: opts.base ?? '#101012', roughness: opts.roughness ?? 0.4, emissive: new THREE.Color(color), emissiveIntensity: 0, bumpMap: opts.bump ?? null, bumpScale: opts.bumpScale ?? 1 }),
    target: new THREE.Color(color), level: 0, gain: 1, dim: 0.05,
  }), []); // eslint-disable-line react-hooks/exhaustive-deps
  led.mat.userData.envK = 0.5;
  led.target.set(color);
  led.dim = opts.dim ?? 0.05;
  led.level = lit ? 1 : led.dim;
  led.key = opts.key;
  led.gain = opts.gain ?? 1;
  led.darkBoost = opts.darkBoost;
  if (opts.base) led.mat.color.set(opts.base);
  useEffect(() => {
    leds.add(led);
    envMats.add(led.mat);
    return () => { leds.delete(led); envMats.delete(led.mat); led.mat.dispose(); };
  }, [led]);
  return led.mat;
}

/* ----- the soft pool of light under a jog (round 12: the one glow-in-the-dark piece; additive, opacity eased by the ticker) ----- */

export interface HaloRec { mat: THREE.MeshBasicMaterial; k: number; darkBoost: number; cur?: number }
export const halos = new Set<HaloRec>();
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
/** k = design-time strength; `darkBoost` = how much stronger the pool gets in the dark (see `haloDrive`) */
export function useHalo(color: string, k: number, darkBoost = 0): THREE.MeshBasicMaterial {
  const rec = useMemo<HaloRec>(() => ({
    mat: new THREE.MeshBasicMaterial({ map: haloTex(), color, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }),
    k, darkBoost,
  }), []); // eslint-disable-line react-hooks/exhaustive-deps
  rec.mat.color.set(color);
  rec.k = k;
  rec.darkBoost = darkBoost;
  useEffect(() => {
    halos.add(rec);
    return () => { halos.delete(rec); rec.mat.dispose(); };
  }, [rec]);
  return rec.mat;
}

/* ---------------- on-demand drawing ---------------- */

/** frames still owed after the last change (counted down by the ticker in Stage) */
export const demand = { frames: 0, clock: null as THREE.Clock | null, last: 0, scheduled: false };
/**
 * Something changed: draw, and keep drawing for at least `frames` frames so every eased value gets going.
 * Animations call this every frame until they reach their goal; when nobody calls it the canvas stops drawing.
 */
export function wake(frames = 2): void {
  // waking from idle: drop the idle time from the clock, so the first frame is a normal short step (camera moves would otherwise jump to their end)
  if (!demand.scheduled && demand.clock && performance.now() - demand.last > 250) demand.clock.getDelta();
  demand.scheduled = true;
  if (frames > demand.frames) demand.frames = frames;
  invalidate();
}
/** true when two colours still differ visibly (an eased colour has not arrived yet) */
export function colorFar(a: THREE.Color, b: THREE.Color): boolean {
  return Math.abs(a.r - b.r) + Math.abs(a.g - b.g) + Math.abs(a.b - b.b) > 0.003;
}

/* ---------------- pointer state shared with the UI (round 8 contract) ---------------- */

/** what a right-click or long-press landed on; the UI renders the menu and clears it */
export interface StageContext {
  kind: 'part' | 'body' | 'engraving';
  /** the part's or the engraving's id */
  id?: string;
  /** the surface under the pointer and the point on it, mm in that surface's own frame */
  surface?: EngravingSurface;
  x: number;
  y: number;
  clientX: number;
  clientY: number;
}
export interface StagePointerState {
  context: StageContext | null;
  /** engraving placement: the surface to light up on the model (the placement layer of the UI sets it from `clientToSurface`; null = none) */
  hoverSurface: EngravingSurface | null;
  setContext(c: StageContext | null): void;
  setHoverSurface(s: EngravingSurface | null): void;
}
export const useStagePointer = create<StagePointerState>((set) => ({
  context: null,
  hoverSurface: null,
  setContext: (context) => set({ context }),
  setHoverSurface: (hoverSurface) => set({ hoverSurface }),
}));
if (import.meta.env?.DEV && typeof window !== 'undefined') (window as unknown as { __pointer: typeof useStagePointer }).__pointer = useStagePointer;

/**
 * UI14 (round 14): the parts the settle pass just moved or resized (`SettleReport.ids`). They are outlined in the calm
 * blue-white of guided focus for about 1.2 s (the same thin line and faint fill as any highlight: no LED, no glow),
 * then let go. Set through `flashParts`; separate from the store's `highlightModuleIds` (a hovered problem).
 */
export const FLASH_MS = 1200;
export interface LinkFlashState { ids: string[]; until: number }
export const useLinkFlash = create<LinkFlashState>(() => ({ ids: [], until: 0 }));
let flashTimer: ReturnType<typeof setTimeout> | null = null;
/** outline these parts for `ms` (1.2 s); an empty list clears at once */
export function flashParts(ids: string[], ms = FLASH_MS): void {
  if (flashTimer) clearTimeout(flashTimer);
  flashTimer = null;
  const list = [...new Set(ids.filter((id) => typeof id === 'string' && id))];
  useLinkFlash.setState({ ids: list, until: list.length ? Date.now() + ms : 0 });
  if (list.length) flashTimer = setTimeout(() => { flashTimer = null; useLinkFlash.setState({ ids: [], until: 0 }); wake(); }, ms);
  wake();
}

/** UI14: the outline of a part the person set their own way (an override, Advanced mode): thin, amber, steady */
export const OVERRIDE_AMBER = '#e8a33c';

/** UI14: true when an override (`build.overrides`, PINS14) names this part */
export function overrideHas(overrides: unknown, id: string): boolean {
  return Array.isArray(overrides) && overrides.some((o) => !!o && Array.isArray((o as { ids?: unknown }).ids) && (o as { ids: unknown[] }).ids.includes(id));
}
/**
 * R7-14: whether a part gets the thin amber outline of a part set its own way: Advanced mode only (Simple mode shows
 * none of the override machinery), and only a part an override names. Stage's ModuleGroup draws from this.
 */
export function amberOutlined(s: { mode: string; build: { overrides?: unknown } }, id: string): boolean {
  return s.mode === 'advanced' && overrideHas(s.build.overrides, id);
}

/** R5-9: a guided focus drift lasts this long (seconds of drift, after the flight), then the camera rests */
export const DRIFT_S = 8;
/** R5-9: speed of the drift at `age` seconds: full, then easing to a stop over the last 2 s (0 from DRIFT_S on) */
export function driftSpeed(age: number): number {
  const k = Math.min(1, Math.max(0, (DRIFT_S - age) / 2));
  return k * k * (3 - 2 * k);
}

/**
 * Round 9: the mixer "nose". A section that reaches the front edge may stand `frontExtend` mm proud of the front wall
 * (0..20, read defensively: old builds and codes have none). Its front corners are chamfered.
 */
export const NOSE_MAX = 20;
export function noseOf(s: unknown, depth: number): number {
  if (!s || typeof s !== 'object') return 0;
  const o = s as { frontExtend?: unknown; y?: unknown; h?: unknown };
  const e = typeof o.frontExtend === 'number' && Number.isFinite(o.frontExtend) ? Math.min(NOSE_MAX, Math.max(0, o.frontExtend)) : 0;
  if (e < 0.5) return 0;
  const y = Number(o.y), h = Number(o.h);
  return Number.isFinite(y) && Number.isFinite(h) && y + h >= depth - 1 ? e : 0;
}
/** how far the front wall stands out at `x` mm from the body's left edge (the deepest nose covering it; 0 = flush) */
export function noseAt(ch: { width: number; depth: number; sections?: unknown }, x: number): number {
  if (!Array.isArray(ch.sections)) return 0;
  let out = 0;
  for (const s of ch.sections as Array<{ x?: number; w?: number }>) {
    const e = noseOf(s, ch.depth);
    if (e && Number(s.x) <= x && x <= Number(s.x) + Number(s.w)) out = Math.max(out, e);
  }
  return out;
}
/**
 * Round 9: feet of big controllers are wide blocks (the four on a 780 mm unit are about 68 mm wide). The foot width in
 * mm: `feetWidth` when the build carries one (0..70), otherwise from the body: wide blocks only on bodies 600 mm and
 * wider standing on visible feet (12 mm or taller), up to 70 mm; 0 = the round lathe foot.
 */
export function footWidthOf(ch: { width: number; feetHeight?: number; feetWidth?: unknown; puckFeet?: unknown; capFeet?: unknown }, feetH: number): number {
  // round 11 likeness: under puck feet or end-cap feet the stage's own feet are the small round ones (they hide inside)
  if ((typeof ch.puckFeet === 'number' && ch.puckFeet >= PUCK_FEET_LIMITS[0]) || ch.capFeet === true) return 0;
  // C1-6: the one limits table the rules use (core/defaults BODY_LIMITS)
  const most = BODY_LIMITS.feetWidth[1];
  const own = Number(ch.feetWidth);
  if (Number.isFinite(own) && own > 0) return Math.min(most, own);
  if (ch.width < 600 || feetH < 12) return 0;
  return Math.min(most, Math.round(ch.width * 0.087));
}

/** round 9: the LED ladder of a level meter: how many round LEDs, in how many columns, at what pitch and size (mm) */
export function meterDots(p: { segments: number; w: number; h: number; orientation: string; stereo: boolean }): { n: number; cols: number; pitch: number; dot: number } {
  const vert = p.orientation === 'vertical';
  const cols = p.stereo ? 2 : 1;
  const len = vert ? p.h : p.w, wid = vert ? p.w : p.h;
  const n = Math.max(1, Math.round(p.segments));
  const pitch = (len - 2) / n, cw = (wid - 1.2) / cols;
  // a round LED: never wider than its column, always a visible gap to the next one along the ladder
  const dot = Math.max(0.8, Math.min(cw * 0.78, pitch * 0.66, 3.2));
  return { n, cols, pitch, dot };
}

