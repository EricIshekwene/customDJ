/** The live 3D stage: chassis + primitives, studio / club lighting, camera, selection and drag. */
import { CameraControls, Environment, Html, Lightformer } from '@react-three/drei';
import { Canvas, useFrame, useThree } from '@react-three/fiber';
import type { ThreeEvent } from '@react-three/fiber';
import { easing } from 'maath';
import { memo, useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react';
import * as THREE from 'three';
import { ENGRAVING_MARGIN } from '../core/arrange';
import { rectsOverlap } from '../core/resolve';
import { bodyShape } from '../core/defaults';
import { useBuilder, useResolved } from '../core/store';
import { deriveConnectors } from '../core/system';
import { litOverride, usePlay } from '../play/store';
import type { Chassis, ChassisSection, Engraving, Look, ResolvedBuild, ResolvedModule } from '../core/types';
import { useEngraveFocus } from '../ui/engraveFocus';
import { clientToPlate } from './drop';
import { reducedMotion, useStageFocus } from './focus';
import type { FocusTarget } from './focus';
import { riseOf, shellDims, shellGeo, socketGeos, trayGeo } from './Body';
import type { ShellDims } from './Body';
import { PrimView } from './Prims';
import {
  BOX as BOXGEO, D2R, FLAT, SANS, basic, cachedBig, colorFar, demand, disc, envMats, cacheStats, halos, lathe, leds, live, lookMats, luminance, mix, pressed, rrBand, rrBox, rrFlat, rrShape, stageHandles, std, surfaceParams, touchShadows, wake,
} from './shared';
import { createFaceTextures, drawModulePrint, neverBlack, floorGlowTex, floorReflectionTex, grainTex, groundShadowTex, skinBase, socketsNaturalWidth, socketsTex, woodTex } from './textures';

/** meshes added in round 6 (dev stats count them to compare with the earlier body) */
const R6 = { r6: 1 };
export { stageHandles };
if (import.meta.env.DEV) (window as unknown as { __stage: typeof stageHandles }).__stage = stageHandles;

/* ------------------------------------------------------------------ */
/* Ticker: eases every shared value once per frame                      */
/* ------------------------------------------------------------------ */

function Ticker({ look }: { look: Look }) {
  const stage = useBuilder((s) => s.stage);
  const key = useRef<THREE.DirectionalLight>(null!);
  const fill = useRef<THREE.HemisphereLight>(null!);
  const rim = useRef<THREE.DirectionalLight>(null!);
  const clubA = useRef<THREE.DirectionalLight>(null!);
  const clubB = useRef<THREE.DirectionalLight>(null!);
  const clubC = useRef<THREE.DirectionalLight>(null!);
  const get = useThree((s) => s.get);
  const gl = useThree((s) => s.gl);
  const scene = useThree((s) => s.scene);
  const invalidate = useThree((s) => s.invalidate);
  const ch = useBuilder((s) => s.build.chassis);
  live.clubTarget = stage === 'club' ? 1 : 0;
  live.glow = look.glow;
  const targets = useMemo(() => ({ cap: new THREE.Color(), button: new THREE.Color(), pad: new THREE.Color() }), []);
  targets.cap.set(look.capColor); targets.button.set(look.buttonColor); targets.pad.set(look.padColor);
  useLayoutEffect(() => { stageHandles.memory = () => ({ ...gl.info.memory, ...cacheStats() }); stageHandles.stats = () => ({ frame: gl.info.render.frame, calls: gl.info.render.calls, triangles: gl.info.render.triangles, programs: gl.info.programs?.length ?? 0 }); gl.toneMapping = THREE.ACESFilmicToneMapping; gl.toneMappingExposure = 1.04; gl.outputColorSpace = THREE.SRGBColorSpace; gl.shadowMap.autoUpdate = false; gl.shadowMap.needsUpdate = true; gl.domElement.style.touchAction = 'none'; }, [gl]);
  useEffect(() => { touchShadows(2); }, [stage, ch]);
  useLayoutEffect(() => {
    // one fresh frame, read back in the same task (the drawing buffer is only valid until the browser composites)
    stageHandles.snapshot = () => {
      const st = get();
      st.gl.render(st.scene, st.camera);
      const src = st.gl.domElement;
      try {
        const out = document.createElement('canvas');
        out.width = src.width; out.height = src.height;
        const ctx = out.getContext('2d');
        if (!ctx) return src.toDataURL('image/png');
        const club = live.clubTarget > 0.5;
        const g = ctx.createRadialGradient(out.width / 2, out.height * 0.44, 0, out.width / 2, out.height * 0.44, Math.max(out.width, out.height) * 0.75);
        g.addColorStop(0, club ? '#2b2c3a' : '#ffffff'); g.addColorStop(0.55, club ? '#13131a' : '#f5f5f7'); g.addColorStop(1, club ? '#060608' : '#e3e3e9');
        ctx.fillStyle = g; ctx.fillRect(0, 0, out.width, out.height);
        ctx.drawImage(src, 0, 0);
        return out.toDataURL('image/png');
      } catch { return src.toDataURL('image/png'); }
    };
    return () => { stageHandles.snapshot = null; };
  }, [get]);
  useLayoutEffect(() => {
    const c = key.current.shadow.camera;
    const r = Math.hypot(ch.width, ch.depth) / 2 + 30;
    c.left = -r; c.right = r; c.top = r; c.bottom = -r; c.near = 100; c.far = 3000;
    c.updateProjectionMatrix();
  }, [ch.width, ch.depth]);
  // the canvas draws on demand: any change in a store that feeds the scene asks for frames, and every animation keeps asking until it has arrived
  useEffect(() => {
    const kick = (): void => wake(3);
    const off = [useBuilder.subscribe(kick), usePlay.subscribe(kick), useEngraveFocus.subscribe(kick)];
    const el = gl.domElement;
    for (const ev of ['wheel', 'pointerdown', 'pointerup'] as const) el.addEventListener(ev, kick, { passive: true });
    wake(3);
    return () => { off.forEach((f) => f()); for (const ev of ['wheel', 'pointerdown', 'pointerup'] as const) el.removeEventListener(ev, kick); };
  }, [gl]);
  useEffect(() => { wake(3); });
  // first callback of every frame: bookkeeping for wake()
  useFrame((s) => { demand.clock = s.clock; demand.last = performance.now(); demand.scheduled = false; }, -2);
  useFrame((_, d) => {
    const dt = Math.min(d, 0.05), k = 1 - Math.exp(-dt * 7);
    let moving = false;
    live.now += dt; // animation time: dt is clamped, so on a slow device the shadow window still outlasts the eased motion
    if (Math.abs(live.clubTarget - live.club) > 0.001) { live.club += (live.clubTarget - live.club) * (1 - Math.exp(-dt * 4)); moving = true; } else live.club = live.clubTarget;
    const club = live.club;
    for (const m of lookMats) { const t = targets[m.src]; if (colorFar(m.mat.color, t)) { m.mat.color.lerp(t, k); moving = true; } else m.mat.color.copy(t); }
    const play = usePlay.getState().enabled;
    if (live.play && !play) pressed.clear();
    live.play = play;
    const kLed = play ? 1 - Math.exp(-dt * 22) : k;
    for (const l of leds) {
      if (colorFar(l.mat.emissive, l.target)) { l.mat.emissive.lerp(l.target, k); moving = true; } else l.mat.emissive.copy(l.target);
      let level = l.level;
      if (play && l.key) {
        const ov = litOverride(l.key);
        if (ov !== undefined) level = ov ? 1 : l.dim;
        if (pressed.has(l.key)) level = Math.max(level, 0.75) * 1.6;
      }
      const goal = level * l.gain * (play ? Math.max(live.glow, 0.6) : live.glow) * (1.1 + club * 1.5);
      if (Math.abs(goal - l.mat.emissiveIntensity) > 0.002) { l.mat.emissiveIntensity += (goal - l.mat.emissiveIntensity) * kLed; moving = true; } else l.mat.emissiveIntensity = goal;
    }
    for (const h of halos) {
      let hk = h.k, floor = 0.1;
      if (play && h.key) {
        const ov = litOverride(h.key);
        if (ov !== undefined) hk = ov ? h.kOn : h.kOff;
        if (pressed.has(h.key)) hk = Math.max(hk, h.kOn);
        if (ov || pressed.has(h.key)) floor = 0.34; // a lit control keeps a visible bloom in studio light too
      }
      const goal = hk * (floor + 1.7 * club) * (play && h.key ? Math.max(live.glow, 0.6) : live.glow);
      if (Math.abs(goal - h.mat.opacity) > 0.002) { h.mat.opacity += (goal - h.mat.opacity) * kLed; moving = true; } else h.mat.opacity = goal;
    }
    stageHandles.scene = scene;
    if (!stageHandles.memory) stageHandles.memory = () => ({ ...gl.info.memory, ...cacheStats() });
    scene.environmentIntensity = 1 - club * 0.56;
    const env = scene.environment;
    if (env) for (const m of envMats) {
      if (m.envMap !== env) { m.envMap = env; m.needsUpdate = true; }
      m.envMapIntensity = (m.userData.envK as number) * scene.environmentIntensity;
    }
    key.current.intensity = 2.3 - club * 1.55;
    fill.current.intensity = 0.46 - club * 0.36;
    // club: the cool back light stays up (and the front wash below is stronger) so every edge of the body keeps a rim
    rim.current.intensity = 0.8 + club * 0.7;
    // club: coloured rim lights from behind and the sides pick the gear out of the dark
    clubA.current.intensity = club * 3.4;
    clubB.current.intensity = club * 3.0;
    clubC.current.intensity = club * 1.9;
    if (live.now < live.shadowUntil) gl.shadowMap.needsUpdate = true;
    // play mode animates all the time (platters, blinking transport lights); otherwise draw only while something is still easing
    if (moving || play) demand.frames = Math.max(demand.frames, 2);
    if (demand.frames > 0) { demand.frames--; invalidate(); }
    else live.shadowUntil = Math.min(live.shadowUntil, live.now); // settled: later camera moves need no shadow refresh
  });
  return (
    <>
      <hemisphereLight ref={fill} args={['#ffffff', '#b9b9c4', 0.55]} />
      <directionalLight ref={key} position={[-380, 900, 420]} intensity={2.1} castShadow shadow-mapSize={[2048, 2048]} shadow-bias={-0.0004} shadow-normalBias={0.6} shadow-radius={5} />
      <directionalLight ref={rim} position={[500, 380, -700]} intensity={0.7} color="#cfe0ff" />
      <directionalLight ref={clubA} position={[-760, 300, -520]} intensity={0} color="#ff2e9a" />
      <directionalLight ref={clubB} position={[780, 340, -420]} intensity={0} color="#1fb8ff" />
      <directionalLight ref={clubC} position={[120, 260, 900]} intensity={0} color="#8a5cff" />
    </>
  );
}

/* ------------------------------------------------------------------ */
/* Chassis                                                              */
/* ------------------------------------------------------------------ */

function useSizeEase(ref: React.RefObject<THREE.Group | null>, w: number, h: number, d: number): void {
  const st = useRef({ w, h, d, comp: new THREE.Vector3(1, 1, 1) }).current;
  if (st.w !== w || st.h !== h || st.d !== d) {
    st.comp.set((st.comp.x * st.w) / w, (st.comp.y * st.h) / h, (st.comp.z * st.d) / d);
    st.w = w; st.h = h; st.d = d;
  }
  useFrame((_, dt) => {
    if (easing.damp3(st.comp, 1, 0.18, Math.min(dt, 0.05))) wake();
    ref.current?.scale.copy(st.comp);
  });
}

function Sockets({ r, light, dims }: { r: ResolvedBuild; light: boolean; dims: ShellDims }) {
  const ch = r.build.chassis;
  const all = useMemo(() => deriveConnectors(r.build.system, r.build.base), [r.build.system, r.build.base]);
  const metal = std('sock:metal2', { vertexColors: true, metalness: 1, roughness: 0.2 });
  const plastic = std('sock:plastic', { vertexColors: true, roughness: 0.42 });
  return (
    <>
      {(['rear', 'front'] as const).map((face) => {
        const list = all.filter((c) => c.face === face);
        if (!list.length) return null;
        // the flat band of the wall the sockets sit on: the recessed channel at the back, the upright part above the taper at the front
        const lo = face === 'rear' ? (dims.recess ? dims.yA + 1.4 : dims.y0 + 1.2) : Math.max(dims.taper ? dims.yT : 0, dims.y0 + 1.2);
        const hi = (face === 'rear' && dims.recess ? dims.yB - 1.4 : ch.height - 2.6) + (face === 'rear' ? bodyShape(ch).rearRise * (bodyShape(ch).raised ? 1 : 0) : 0);
        const h = Math.max(8, hi - lo);
        const maxW = Math.max(60, ch.width - ch.corner * 2 - 10);
        const w = Math.round(socketsNaturalWidth(list, face === 'rear' && maxW > 260 ? maxW - 40 : maxW));
        const lock = face === 'rear' && maxW - w >= 40 && h >= 14;
        const tex = socketsTex(list, w, Math.round(h), light, true);
        const geos = cachedBig(`sockgeo:${JSON.stringify(list)}:${w}:${Math.round(h)}:${lock}`, () => {
          const g = socketGeos(list, w, Math.round(h), lock);
          return { ...g, geometry: g.metal ?? g.plastic, dispose: () => { g.metal?.dispose(); g.plastic?.dispose(); } };
        });
        const x = face === 'front' ? ch.width / 2 - ch.corner - 14 - w / 2 : 0;
        const z = face === 'rear' ? -(ch.depth / 2 - dims.recess) : ch.depth / 2;
        return (
          <group key={face} position={[x, (lo + hi) / 2, z]} rotation-y={face === 'rear' ? Math.PI : 0}>
            <mesh position-z={0.07} scale={[w, Math.round(h), 1]} material={basicLit(tex)} userData={{ ns: 1 }}>
              <planeGeometry args={[1, 1]} />
            </mesh>
            {geos.metal && <mesh geometry={geos.metal} material={metal} receiveShadow userData={R6} />}
            {geos.plastic && <mesh geometry={geos.plastic} material={plastic} receiveShadow userData={R6} />}
          </group>
        );
      })}
    </>
  );
}
const lightBodyish = (hex: string): boolean => luminance(hex) > 0.45;
function basicLit(tex: THREE.Texture): THREE.Material {
  return cachedBig(`sock:${tex.uuid}`, () => new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: 0.6, metalness: 0, polygonOffset: true, polygonOffsetFactor: -2, depthWrite: false }));
}

const railMat = (): THREE.Material => std('rail', { color: '#0e0e10', roughness: 0.4, metalness: 0.6, bumpMap: grainTex(0.14), bumpScale: 0.08 });
/** a section's drop in mm, limited to what the contract allows (+ = recessed) */
function sectionDrop(s: ChassisSection): number {
  const d = s.drop;
  return typeof d === 'number' && Number.isFinite(d) ? THREE.MathUtils.clamp(d, -20, 20) : 0;
}
/** a section in device space (x, z), kept `edge` mm inside the plate; null when nothing is left */
function sectionRect(s: ChassisSection, W: number, D: number, edge: number): { x0: number; x1: number; z0: number; z1: number } | null {
  const x0 = Math.max(s.x, edge) - W / 2 + 0.05, x1 = Math.min(s.x + s.w, W - edge) - W / 2 - 0.05;
  const z0 = Math.max(s.y, edge) - D / 2 + 0.05, z1 = Math.min(s.y + s.h, D - edge) - D / 2 - 0.05;
  return x1 - x0 > 3 && z1 - z0 > 3 ? { x0, x1, z0, z1 } : null;
}
/** the four sloped walls between the plate (y = 0) and a section panel at y = dy, the panel edge set in by b */
function sectionWallGeo(r: { x0: number; x1: number; z0: number; z1: number }, b: number, dy: number): THREE.BufferGeometry {
  const a = [[r.x0, r.z0], [r.x1, r.z0], [r.x1, r.z1], [r.x0, r.z1]];
  const c = [[r.x0 + b, r.z0 + b], [r.x1 - b, r.z0 + b], [r.x1 - b, r.z1 - b], [r.x0 + b, r.z1 - b]];
  const v: number[] = [];
  for (let i = 0; i < 4; i++) {
    const j = (i + 1) % 4;
    v.push(a[i][0], 0, a[i][1], a[j][0], 0, a[j][1], c[j][0], dy, c[j][1], a[i][0], 0, a[i][1], c[j][0], dy, c[j][1], c[i][0], dy, c[i][1]);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3));
  g.computeVertexNormals();
  return g;
}
/** wedge foot: a block whose underside slopes up toward the outside end (+z) */
function wedgeFootGeo(h: number): THREE.BufferGeometry {
  return cachedBig(`foot:wedge:${h}`, () => {
    const g = new THREE.BoxGeometry(17, h, 44).translate(0, -h / 2, 0);
    const pos = g.attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < pos.count; i++) if (pos.getY(i) < -h / 2 && pos.getZ(i) > 0) pos.setY(i, -h * 0.18);
    g.computeVertexNormals();
    return g;
  });
}

function ChassisBody({ r }: { r: ResolvedBuild }) {
  const ch = r.build.chassis;
  const group = useRef<THREE.Group>(null!);
  useSizeEase(group, ch.width, ch.height, ch.depth);
  const bodyH = ch.height - 1.2;
  const hasRear = useMemo(() => deriveConnectors(r.build.system, r.build.base).some((c) => c.face === 'rear'), [r.build.system, r.build.base]);
  // shell: a side profile swept around the outline (underside lip, tapered lower sides, rear socket channel, chamfer, lip around the faceplate)
  const shape = bodyShape(ch);
  const feetH = shape.feetHeight;
  const secKey = JSON.stringify(shape.sections);
  const sunk = shape.sections.filter((s) => sectionDrop(s) > 0);
  const dims = useMemo(() => shellDims(ch.height, ch.corner, hasRear, shape), [ch.height, ch.corner, hasRear, shape.twoTone, shape.trayInset, shape.trayHeight]); // eslint-disable-line react-hooks/exhaustive-deps
  const rise = useMemo(() => riseOf(ch.depth, shape.rearRise, shape.rearRiseDepth, shape.rearRiseShape), [ch.depth, shape.rearRise, shape.rearRiseDepth, shape.rearRiseShape]);
  const bodyGeo = useMemo(() => shellGeo(ch.width, ch.depth, ch.corner, dims, rise), [ch.width, ch.depth, ch.corner, dims, rise]);
  const trayGeom = useMemo(() => trayGeo(ch.width, ch.depth, ch.corner, dims), [ch.width, ch.depth, ch.corner, dims]);
  useEffect(() => () => bodyGeo.dispose(), [bodyGeo]);
  useEffect(() => () => trayGeom.dispose(), [trayGeom]);
  const faceGeo = useMemo(() => {
    const w = ch.width - dims.lip * 2 - 0.1, d = ch.depth - dims.lip * 2 - 0.1, cr = Math.max(1, ch.corner - dims.lip);
    const opts = { depth: 0.3, bevelEnabled: true, bevelSize: 0.45, bevelThickness: 0.45, bevelOffset: -0.45, bevelSegments: 3, curveSegments: 12 };
    const finish = (g: THREE.BufferGeometry): THREE.BufferGeometry => {
      g.rotateX(-Math.PI / 2); g.translate(0, 0.45, 0);
      const pos = g.attributes.position, uv = g.attributes.uv as THREE.BufferAttribute;
      for (let i = 0; i < pos.count; i++) uv.setXY(i, (pos.getX(i) + ch.width / 2) / ch.width, 1 - (pos.getZ(i) + ch.depth / 2) / ch.depth);
      return g;
    };
    if (!rise) {
      // round 7: a recessed section is a real opening in the plate (its floor panel and bevelled walls are drawn below)
      const sh = rrShape(w, d, cr);
      for (const s of sunk) {
        const r = sectionRect(s, ch.width, ch.depth, dims.lip + 1.4);
        if (!r) continue;
        const hole = new THREE.Path();
        hole.moveTo(r.x0, -r.z0); hole.lineTo(r.x0, -r.z1); hole.lineTo(r.x1, -r.z1); hole.lineTo(r.x1, -r.z0); hole.closePath();
        sh.holes.push(hole);
      }
      return finish(new THREE.ExtrudeGeometry(sh, opts));
    }
    // raised rear section: the plate is cut along the hinge line; the back piece is lifted (step) or tipped up (wedge)
    const zh = rise.breaks[0], x = w / 2, zf = d / 2, zb = -d / 2;
    const front = new THREE.Shape(), back = new THREE.Shape();
    // shape space is (x, -z): y up = towards the back
    front.moveTo(-x, -zh); front.lineTo(-x, -zf + cr); front.absarc(-x + cr, -zf + cr, cr, Math.PI, Math.PI * 1.5, false); front.lineTo(x - cr, -zf); front.absarc(x - cr, -zf + cr, cr, -Math.PI / 2, 0, false); front.lineTo(x, -zh); front.closePath();
    back.moveTo(x, -zh); back.lineTo(x, -zb - cr); back.absarc(x - cr, -zb - cr, cr, 0, Math.PI / 2, false); back.lineTo(-x + cr, -zb); back.absarc(-x + cr, -zb - cr, cr, Math.PI / 2, Math.PI, false); back.lineTo(-x, -zh); back.closePath();
    const gf = finish(new THREE.ExtrudeGeometry(front, opts)), gb = finish(new THREE.ExtrudeGeometry(back, opts));
    const pos = gb.attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < pos.count; i++) pos.setY(i, pos.getY(i) + rise.at(Math.min(pos.getZ(i), zh)));
    gb.computeVertexNormals();
    const n = gf.attributes.position.count, m = pos.count;
    const out = new THREE.BufferGeometry();
    for (const [name, size] of [['position', 3], ['normal', 3], ['uv', 2]] as const) {
      const a = new Float32Array((n + m) * size);
      a.set(gf.attributes[name].array as Float32Array, 0); a.set(gb.attributes[name].array as Float32Array, n * size);
      out.setAttribute(name, new THREE.BufferAttribute(a, size));
    }
    gf.dispose(); gb.dispose();
    return out;
  }, [ch.width, ch.depth, ch.corner, dims.lip, rise, secKey]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => faceGeo.dispose(), [faceGeo]);
  // section panels that are their own piece of metal: recessed or raised ones, and flush ones with their own finish
  const panels = useMemo(() => {
    const out: Array<{ s: ChassisSection; drop: number; panel: THREE.BufferGeometry; wall: THREE.BufferGeometry | null }> = [];
    for (const s of shape.sections) {
      const drop = rise ? 0 : sectionDrop(s);
      const ownFinish = !!s.finish && s.finish !== ch.faceFinish;
      if (!drop && !ownFinish) continue;
      const r = sectionRect(s, ch.width, ch.depth, dims.lip + 1.4);
      if (!r) continue;
      const b = drop ? Math.min(1.4, Math.abs(drop) * 0.4) : 0.2;
      const pw = r.x1 - r.x0 - b * 2, pd = r.z1 - r.z0 - b * 2;
      if (pw < 2 || pd < 2) continue;
      const g = new THREE.ExtrudeGeometry(rrShape(pw, pd, 0.6), { depth: 0.12, bevelEnabled: true, bevelSize: 0.2, bevelThickness: 0.2, bevelOffset: -0.2, bevelSegments: 2, curveSegments: 3 });
      g.rotateX(-Math.PI / 2); g.translate((r.x0 + r.x1) / 2, 0.2, (r.z0 + r.z1) / 2);
      const pos = g.attributes.position, uv = g.attributes.uv as THREE.BufferAttribute;
      for (let i = 0; i < pos.count; i++) uv.setXY(i, (pos.getX(i) + ch.width / 2) / ch.width, 1 - (pos.getZ(i) + ch.depth / 2) / ch.depth);
      out.push({ s, drop, panel: g, wall: drop ? sectionWallGeo(r, b, -drop) : null });
    }
    return out;
  }, [secKey, ch.width, ch.depth, dims.lip, !!rise, ch.faceFinish]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => { for (const q of panels) { q.panel.dispose(); q.wall?.dispose(); } }, [panels]);

  const bodyMat = useMemo(() => new THREE.MeshPhysicalMaterial({ color: neverBlack(ch.color) }), []); // eslint-disable-line react-hooks/exhaustive-deps
  const faceMat = useMemo(() => new THREE.MeshPhysicalMaterial({ color: '#ffffff' }), []);
  const face = useMemo(() => createFaceTextures(), []);
  useEffect(() => () => { face.dispose(); bodyMat.dispose(); faceMat.dispose(); }, [face, bodyMat, faceMat]);
  useLayoutEffect(() => {
    const metal = ch.material === 'aluminum' || ch.material === 'steel';
    // moulded / powder-coated shells carry a fine grain; lacquered and bare-metal ones stay smooth
    const grain = ch.finish === 'gloss' ? 0 : metal ? (ch.finish === 'matte' ? 0.12 : 0.04) : ch.finish === 'matte' ? 0.3 : 0.14;
    bodyMat.setValues({ ...surfaceParams(ch.material, ch.finish), bumpMap: grain ? grainTex(0.14) : null, bumpScale: grain });
    // near-black gear is painted or powder-coated metal: as a pure metal a dark shell has no diffuse light at all and its walls go black
    if (luminance(ch.color) < 0.08 && ch.finish !== 'brushed' && ch.finish !== 'anodized') { bodyMat.metalness = Math.min(bodyMat.metalness, 0.25); bodyMat.roughness = Math.min(bodyMat.roughness, 0.7); }
    // gloss shells: a lacquer coat and a stronger studio reflection
    bodyMat.envMapIntensity = ch.finish === 'gloss' ? 1.75 : 1.1;
    if (ch.finish === 'gloss') { bodyMat.clearcoat = Math.max(bodyMat.clearcoat, 0.9); bodyMat.clearcoatRoughness = Math.min(bodyMat.clearcoatRoughness, 0.06); }
    bodyMat.needsUpdate = true;
  }, [bodyMat, ch.material, ch.finish, luminance(ch.color) < 0.08]); // eslint-disable-line react-hooks/exhaustive-deps
  useLayoutEffect(() => {
    faceMat.setValues({ ...surfaceParams(ch.faceMaterial, ch.faceFinish), map: face.map, bumpMap: face.bump, bumpScale: 0.7 });
    faceMat.envMapIntensity = ch.faceFinish === 'gloss' ? 1.7 : 1.1;
    if (ch.faceFinish === 'gloss') { faceMat.clearcoat = Math.max(faceMat.clearcoat, 0.9); faceMat.clearcoatRoughness = Math.min(faceMat.clearcoatRoughness, 0.07); }
    faceMat.needsUpdate = true;
  }, [faceMat, face, ch.faceMaterial, ch.faceFinish]);
  // panels with their own finish share the plate's canvas (so skins and engravings run across them) under a different surface
  const finishKey = [...new Set(panels.map((q) => q.s.finish).filter((f) => f && f !== ch.faceFinish))].join(',');
  const finishMats = useMemo(() => {
    const m = new Map<string, THREE.MeshPhysicalMaterial>();
    for (const f of finishKey ? finishKey.split(',') : []) {
      const mat = new THREE.MeshPhysicalMaterial({ color: '#ffffff', ...surfaceParams(ch.faceMaterial, f as Chassis['faceFinish']), map: face.map, bumpMap: face.bump, bumpScale: 0.7 });
      mat.envMapIntensity = f === 'gloss' ? 1.7 : 1.1;
      if (f === 'gloss') { mat.clearcoat = 0.9; mat.clearcoatRoughness = 0.07; }
      m.set(f, mat);
    }
    return m;
  }, [finishKey, face, ch.faceMaterial]);
  useEffect(() => () => { for (const m of finishMats.values()) m.dispose(); }, [finishMats]);
  // redraw the faceplate canvas on the next animation frame after the relevant state changed
  const pending = useRef<{ ch: Chassis; e: Engraving[] } | null>(null);
  const engr = r.build.engravings;
  useLayoutEffect(() => { pending.current = { ch, e: engr }; wake(3); }, [ch.width, ch.depth, ch.faceColor, ch.faceFinish, ch.skin, engr, secKey]); // eslint-disable-line react-hooks/exhaustive-deps
  const bodyColor = neverBlack(ch.color);
  useFrame((_, dt) => {
    if (pending.current) { face.draw(pending.current.ch, pending.current.e); pending.current = null; }
    if (easing.dampC(bodyMat.color, bodyColor, 0.2, Math.min(dt, 0.05))) wake();
  });
  useEffect(() => { wake(3); });

  const cheekMat = ch.sideCheeks === 'wood'
    ? std(`cheek:wood2:${ch.cheekColor}`, { map: woodTex(ch.cheekColor, '#2a1608'), bumpMap: woodTex(ch.cheekColor, '#2a1608'), bumpScale: 0.5, roughness: 0.46, envMapIntensity: 1.2 })
    : ch.sideCheeks === 'aluminum' ? std('cheek:alu', { color: '#c4c7cd', metalness: 1, roughness: 0.32 })
    : std(`cheek:${ch.cheekColor}`, { color: ch.cheekColor, roughness: 0.5 });
  // own UVs: the grain runs along the cheek (front to back) and wraps over its top edge, inside the 0..1 texture
  const cheekH = ch.height + 2.5;
  const cheekGeo = useMemo(() => {
    const g = rrBox(8, ch.depth + 6, cheekH, 2.5, 1.2, 3).clone();
    g.computeBoundingBox();
    const bb = g.boundingBox!, pos = g.attributes.position, uv = g.attributes.uv as THREE.BufferAttribute;
    const sy = bb.max.y - bb.min.y, sx = bb.max.x - bb.min.x, sz = bb.max.z - bb.min.z;
    for (let i = 0; i < pos.count; i++) {
      uv.setXY(i, 0.02 + 0.96 * ((pos.getZ(i) - bb.min.z) / sz), 0.04 + 0.92 * ((pos.getY(i) - bb.min.y + (pos.getX(i) - bb.min.x)) / (sy + sx)));
    }
    uv.needsUpdate = true;
    return g;
  }, [ch.depth, cheekH]);
  useEffect(() => () => cheekGeo.dispose(), [cheekGeo]);
  // base pan colour: its own colour when the build names one, otherwise a darker shade of the body
  const trayColor = shape.trayColor || mix(ch.color, '#050506', lightBodyish(ch.color) ? 0.6 : 0.42);
  const trayMat = std(`tray:${trayColor}`, { color: trayColor, roughness: 0.82, bumpMap: grainTex(0.14), bumpScale: 0.2 });
  const fx = ch.width / 2 - Math.max(22, ch.corner + 12), fz = ch.depth / 2 - Math.max(22, ch.corner + 12);
  const lightBody = luminance(ch.color) > 0.45;
  const lightFace = luminance(skinBase(ch)) > 0.45;
  const scr = Math.max(6.2, ch.corner * 0.62);
  return (
    <group ref={group}>
      <mesh geometry={bodyGeo} material={bodyMat} castShadow receiveShadow userData={R6} />
      {/* base pan: a darker tray set in under the shell */}
      <mesh geometry={trayGeom} material={trayMat} castShadow receiveShadow userData={R6} />
      {/* step riser: the upright wall between the main plate and a raised rear shelf */}
      {rise && shape.rearRiseShape === 'step' && <mesh geometry={BOXGEO} material={bodyMat} position={[0, ch.height + shape.rearRise / 2 - 0.2, rise.breaks[0] - 0.4]} scale={[ch.width - dims.lip * 2, shape.rearRise, 0.8]} castShadow receiveShadow />}
      <mesh geometry={faceGeo} material={faceMat} position-y={bodyH} receiveShadow
        onClick={(e) => { if (e.delta < 4) { e.stopPropagation(); if (!usePlay.getState().enabled) useBuilder.getState().select(null); } }}
        onPointerOver={() => useBuilder.getState().hover(null)} />
      {ch.sideCheeks !== 'none' && [-1, 1].map((s) => (
        <mesh key={s} geometry={cheekGeo} material={cheekMat} position={[s * (ch.width / 2 + 4), -1, 0]} castShadow receiveShadow />
      ))}
      {feetH > 0.2 && [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => (
        shape.feet === 'wedge'
          ? <mesh key={`${sx}${sz}`} geometry={wedgeFootGeo(feetH)} material={std('foot2', { color: '#121214', roughness: 0.88 })} position={[sx * (ch.width / 2 - 11), 0, sz * (ch.depth / 2 - 24)]} scale={[1, 1, sz]} />
          : shape.feet === 'tall'
            ? <mesh key={`${sx}${sz}`} geometry={lathe(`foot:tall:${feetH}`, [[0, 0], [15.5, 0], [17, 1.2], [17, feetH * 0.72], [15, feetH], [0, feetH]], 32)} material={std('foot2', { color: '#121214', roughness: 0.88 })} position={[sx * Math.min(fx, ch.width / 2 - 30), -feetH, sz * Math.min(fz, ch.depth / 2 - 30)]} />
            : <mesh key={`${sx}${sz}`} geometry={lathe(`foot:${feetH}`, [[0, 0], [7.6, 0], [9, Math.min(1, feetH * 0.3)], [9.4, feetH], [0, feetH]], 28)} material={std('foot2', { color: '#121214', roughness: 0.88 })} position={[sx * fx, -feetH, sz * fz]} />
      ))}
      {/* round 7 end caps: black rails that stand proud of the body and wrap the front corners, or grab handles */}
      {shape.endCaps === 'rails' && [-1, 1].map((sx) => (
        <group key={`rail${sx}`} position-x={sx * (ch.width / 2 - 2.6)}>
          <mesh geometry={rrBox(9, ch.depth + 7, ch.height + 3.4, 1.4, 0.7, 2)} material={railMat()} position-y={-0.8} castShadow receiveShadow />
          <mesh geometry={rrBox(20, 3.6, ch.height + 3.4, 1.2, 0.6, 2)} material={railMat()} position={[-sx * 6.5, -0.8, ch.depth / 2 + 1.75]} castShadow receiveShadow />
          <mesh geometry={BOXGEO} material={std('rail:groove', { color: '#030304', roughness: 0.7 })} position={[sx * 4.56, ch.height * 0.5, 0]} scale={[0.12, 0.9, ch.depth - 30]} />
        </group>
      ))}
      {shape.endCaps === 'handles' && [-1, 1].map((sx) => (
        <group key={`handle${sx}`} position={[sx * (ch.width / 2), Math.max(6, ch.height * 0.5 - 5), 0]}>
          {[-1, 1].map((sz) => <mesh key={sz} geometry={rrBox(20, 9, 10, 2.5, 1, 2)} material={railMat()} position={[sx * 9, 0, sz * ch.depth * 0.2]} castShadow />)}
          <mesh geometry={rrBox(10, ch.depth * 0.4 + 14, 10, 4, 2.2, 3)} material={railMat()} position-x={sx * 17} castShadow receiveShadow />
        </group>
      ))}
      {/* round 7 section panels: the floor of a recess (or the top of a raised block) and its small bevelled walls */}
      {panels.map((q) => (
        <group key={q.s.id}>
          <mesh geometry={q.panel} material={(q.s.finish && finishMats.get(q.s.finish)) || faceMat} position-y={bodyH + 0.33 - q.drop} receiveShadow castShadow={q.drop < 0}
            onClick={(e) => { if (e.delta < 4) { e.stopPropagation(); if (!usePlay.getState().enabled) useBuilder.getState().select(null); } }}
            onPointerOver={() => useBuilder.getState().hover(null)} />
          {q.wall && <mesh geometry={q.wall} material={std(`secwall:${lightFace}`, { color: lightFace ? '#8d9098' : '#060607', roughness: 0.5, metalness: 0.4, side: THREE.DoubleSide })} position-y={bodyH + 0.75} receiveShadow />}
        </group>
      ))}
      {/* faceplate fixing screws (hex socket heads) */}
      {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => (
        <group key={`s${sx}${sz}`} position={[sx * (ch.width / 2 - scr), bodyH + 1.2, sz * (ch.depth / 2 - scr)]}>
          <mesh geometry={lathe('screwhead', [[1.9, 0], [1.9, 0.3], [1.55, 0.55], [0, 0.55]], 20)} material={lightFace ? std('screw:steel', { color: '#b9bcc3', metalness: 1, roughness: 0.3 }) : std('screw:black', { color: '#3a3b40', metalness: 1, roughness: 0.38 })} receiveShadow />
          <mesh geometry={disc(0.85, 6)} material={std('screw:socket', { color: '#050506', roughness: 0.8 })} position-y={0.57} />
        </group>
      ))}
      {/* seam: a hairline shadow gap between the faceplate and the shell */}
      <mesh geometry={rrBand(ch.width - dims.lip * 2 + 1, ch.depth - dims.lip * 2 + 1, Math.max(1, ch.corner - dims.lip + 0.5), 1.5)} material={std('faceseam2', { color: '#020203', roughness: 0.9 })} position-y={ch.height - 0.85} />
      {/* maker's badge: a small brushed plate let into the front edge */}
      {bodyH > 16 && ch.width > 220 && (
        <group position={[-(ch.width / 2 - Math.max(ch.corner, 10) - 30), Math.min(bodyH - 6, Math.max(bodyH * 0.56, dims.taper ? dims.yT + 5.2 : 0)), ch.depth / 2]}>
          <mesh geometry={rrBox(31, 8.6, 0.5, 1.6, 0.1, 1)} material={std('badge:bed', { color: '#050506', roughness: 0.85 })} rotation-x={Math.PI / 2} position={[0, 0, 0.42]} />
          <mesh geometry={rrBox(29.6, 7.2, 0.7, 1.2, 0.22, 2)} material={std('badge:plate', { color: lightBody ? '#8f939b' : '#c5c8cf', metalness: 1, roughness: 0.3, bumpMap: grainTex(0.14), bumpScale: 0.08 })} rotation-x={Math.PI / 2} position={[0, 0, 0.86]} />
        </group>
      )}
      {/* under-body darkness: the gap the feet leave above the table */}
      <mesh geometry={rrFlat(Math.max(10, ch.width - 8), Math.max(10, ch.depth - 8), ch.corner)} material={basic('underbody', { color: '#000000', transparent: true, opacity: 0.62, depthWrite: false, toneMapped: false })} position-y={-feetH + 0.08} />
      <Sockets r={r} light={lightBody} dims={dims} />
    </group>
  );
}

/* ------------------------------------------------------------------ */
/* Modules                                                              */
/* ------------------------------------------------------------------ */

const ModulePrims = memo(function ModulePrims({ rm, look, face }: { rm: ResolvedModule; sig: string; look: Look; face: string }) {
  const print = useMemo(() => drawModulePrint(rm, look, face), [rm, look, face]);
  useEffect(() => () => print.tex.dispose(), [print]);
  // matte ink: diffuse only, so a printed shadow can never catch the softbox and read lighter than the plate under it
  const mat = useMemo(() => new THREE.MeshLambertMaterial({ map: print.tex, transparent: true, depthWrite: false, emissive: '#ffffff', emissiveMap: print.tex, emissiveIntensity: 0.1 }), [print]);
  useEffect(() => () => mat.dispose(), [mat]);
  const b = rm.bounds;
  return (
    <>
      <mesh geometry={FLAT} material={mat} position={[b.w / 2, 0.06, b.h / 2]} scale={[print.w, 1, print.h]} receiveShadow renderOrder={1} />
      {rm.primitives.map((rp) => <PrimView key={rp.key} rp={rp} ox={b.x} oy={b.y} look={look} deck={rm.placed.deck ?? 1} />)}
    </>
  );
}, (a, b) => a.sig === b.sig && a.look === b.look && a.face === b.face);

const COL = { hover: new THREE.Color('#ffffff'), ok: new THREE.Color('#30d158'), bad: new THREE.Color('#ff453a'), warn: new THREE.Color('#ffb020') };

interface DragState { id: string; startX: number; startY: number; active: boolean; offX: number; offY: number; pointerId: number }
const drag = { current: null as DragState | null, justDragged: 0 };
const ray = new THREE.Raycaster();
const ndc = new THREE.Vector2();
const hit = new THREE.Vector3();
const inv = new THREE.Matrix4();
const localRay = new THREE.Ray();

/* snapping while a part is dragged: the mirror position of its twin on the other deck, and neighbours' edges and centres */
const SNAP_MM = 4;
const snapCtx = { r: null as ResolvedBuild | null, gx: null as number | null, gz: null as number | null };
function snapMove(id: string, x: number, y: number, w: number, h: number): { x: number; y: number } {
  const r = snapCtx.r;
  snapCtx.gx = snapCtx.gz = null;
  const me = r?.modules.find((m) => m.placed.id === id);
  if (!r || !me) return { x, y };
  const W = r.build.chassis.width;
  let bx = SNAP_MM, by = SNAP_MM, nx = x, ny = y;
  const tryX = (cand: number, guide: number, bonus = 1): void => { const d = Math.abs(cand - x) * bonus; if (d <= bx) { bx = d; nx = cand; snapCtx.gx = guide; } };
  const tryY = (cand: number, guide: number, bonus = 1): void => { const d = Math.abs(cand - y) * bonus; if (d <= by) { by = d; ny = cand; snapCtx.gz = guide; } };
  for (const o of r.modules) {
    if (o === me) continue;
    const b = o.bounds;
    if (me.def.scope === 'deck' && o.placed.type === me.placed.type && (o.placed.deck ?? 1) !== (me.placed.deck ?? 1)) {
      // twin on the other deck: mirror across the centre line, same row (wins over a plain edge)
      tryX(W - b.x - b.w + (b.w - w), W / 2, 0.5);
      tryY(b.y + (b.h - h) / 2, b.y + b.h / 2, 0.5);
    }
    tryX(b.x, b.x); tryX(b.x + b.w - w, b.x + b.w); tryX(b.x + (b.w - w) / 2, b.x + b.w / 2);
    tryY(b.y, b.y); tryY(b.y + b.h - h, b.y + b.h); tryY(b.y + (b.h - h) / 2, b.y + b.h / 2);
  }
  // the body's own centre lines
  tryX((W - w) / 2, W / 2); tryY((r.build.chassis.depth - h) / 2, r.build.chassis.depth / 2);
  return { x: nx, y: ny };
}
/* F8 alignment guides: while a part is dragged, a thin line wherever its centre or an edge lines up with another part's centre or edge, or with the body's centre lines */
const ALIGN_MM = 1.5;
interface Guide { at: number; a: number; b: number }
const guides = { v: [] as Guide[], h: [] as Guide[] };
const GUIDE_POOL = 4;
function clearGuides(): void { guides.v.length = 0; guides.h.length = 0; wake(); }
function findGuides(id: string, x: number, y: number, w: number, h: number): void {
  guides.v.length = 0; guides.h.length = 0;
  const r = snapCtx.r;
  if (!r) return;
  const W = r.build.chassis.width, D = r.build.chassis.depth;
  const add = (list: Guide[], at: number, a: number, b: number): void => {
    const g = list.find((q) => Math.abs(q.at - at) < 0.05);
    if (g) { g.a = Math.min(g.a, a); g.b = Math.max(g.b, b); } else if (list.length < GUIDE_POOL) list.push({ at, a, b });
  };
  const xs = [x, x + w / 2, x + w], ys = [y, y + h / 2, y + h];
  for (const c of xs) if (Math.abs(c - W / 2) <= ALIGN_MM) add(guides.v, W / 2, 0, D);
  for (const c of ys) if (Math.abs(c - D / 2) <= ALIGN_MM) add(guides.h, D / 2, 0, W);
  for (const o of r.modules) {
    if (o.placed.id === id) continue;
    const b = o.bounds;
    for (const c of xs) for (const t of [b.x, b.x + b.w / 2, b.x + b.w]) if (Math.abs(c - t) <= ALIGN_MM) add(guides.v, t, Math.min(y, b.y) - 5, Math.max(y + h, b.y + b.h) + 5);
    for (const c of ys) for (const t of [b.y, b.y + b.h / 2, b.y + b.h]) if (Math.abs(c - t) <= ALIGN_MM) add(guides.h, t, Math.min(x, b.x) - 5, Math.max(x + w, b.x + b.w) + 5);
  }
}
function SnapGuides({ W, D, accent }: { W: number; D: number; accent: string }) {
  const group = useRef<THREE.Group>(null!);
  const camera = useThree((s) => s.camera);
  const mat = basic(`guide:${accent}`, { color: accent, transparent: true, opacity: 0.95, depthTest: false, depthWrite: false, toneMapped: false });
  useFrame(() => {
    const on = useBuilder.getState().dragging;
    const kids = group.current.children;
    // about one screen pixel wide at any zoom
    const t = THREE.MathUtils.clamp(camera.position.length() * 0.0011, 0.45, 2.2);
    for (let i = 0; i < GUIDE_POOL; i++) {
      const gv = on ? guides.v[i] : undefined, gh = on ? guides.h[i] : undefined;
      const mv = kids[i], mh = kids[GUIDE_POOL + i];
      mv.visible = !!gv; mh.visible = !!gh;
      if (gv) { mv.position.set(gv.at - W / 2, 0.45, (gv.a + gv.b) / 2 - D / 2); mv.scale.set(t, 1, gv.b - gv.a); }
      if (gh) { mh.position.set((gh.a + gh.b) / 2 - W / 2, 0.45, gh.at - D / 2); mh.scale.set(gh.b - gh.a, 1, t); }
    }
  });
  return (
    <group ref={group}>
      {Array.from({ length: GUIDE_POOL * 2 }, (_, i) => <mesh key={i} geometry={FLAT} material={mat} visible={false} renderOrder={6} userData={{ ns: 1 }} />)}
    </group>
  );
}

/** how a part on the front or rear wall is turned: its own "up" points out of the wall, its "down the plate" runs down the wall */
const WALL_Q = {
  front: new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(new THREE.Vector3(1, 0, 0), new THREE.Vector3(0, 0, 1), new THREE.Vector3(0, -1, 0))),
  rear: new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(new THREE.Vector3(-1, 0, 0), new THREE.Vector3(0, 0, -1), new THREE.Vector3(0, -1, 0))),
};
const wallOf = (rm: ResolvedModule): 'front' | 'rear' | null => { const f = (rm as { face?: string }).face; return f === 'front' || f === 'rear' ? f : null; };
const dragPlane = new THREE.Plane();
const FRONT_N = new THREE.Vector3(0, 0, 1);

function ModuleGroup({ rm, look, W, D, face, lift, pitch }: { rm: ResolvedModule; look: Look; W: number; D: number; face: string; lift: number; pitch: number }) {
  const id = rm.placed.id;
  const selected = useBuilder((s) => s.selectedModuleId === id);
  const hovered = useBuilder((s) => s.hoveredModuleId === id);
  const dragging = useBuilder((s) => s.dragging && s.selectedModuleId === id);
  const highlighted = useBuilder((s) => s.highlightModuleIds.includes(id));
  const play = usePlay((s) => s.enabled);
  // on the Engrave step the engravings are the things you drag: parts are locked
  const locked = useBuilder((s) => s.step === 'engrave');
  const camera = useThree((s) => s.camera);
  const gl = useThree((s) => s.gl);
  const group = useRef<THREE.Group>(null!);
  const outline = useRef<THREE.Mesh>(null!);
  const fillRef = useRef<THREE.Mesh>(null!);
  const b = rm.bounds;
  const st = useRef({ pos: new THREE.Vector3(), init: false, bad: false, accent: new THREE.Color() }).current;
  // a part on the raised rear section sits on that surface: lifted (step) or lifted and tipped along the ramp (wedge)
  const wall = wallOf(rm);
  if (wall === 'front') st.pos.set(b.x - W / 2, lift - b.y, D / 2 + (dragging ? 2 : 0));
  else if (wall === 'rear') st.pos.set(b.x + b.w - W / 2, lift - b.y, -D / 2 - (dragging ? 2 : 0));
  else st.pos.set(b.x - W / 2, (dragging ? 2 : 0) + lift, b.y - D / 2);
  st.accent.set(look.accent);
  const rmRef = useRef(rm);
  rmRef.current = rm;
  const lineMat = useMemo(() => new THREE.MeshBasicMaterial({ transparent: true, opacity: 0, depthWrite: false, toneMapped: false }), []);
  const fillMat = useMemo(() => new THREE.MeshBasicMaterial({ transparent: true, opacity: 0, depthWrite: false, toneMapped: false }), []);
  useEffect(() => () => { lineMat.dispose(); fillMat.dispose(); }, [lineMat, fillMat]);
  const sig = useMemo(() => `${rm.placed.rot}|${JSON.stringify(rm.layout.primitives)}`, [rm]);

  useFrame((s, d) => {
    const dt = Math.min(d, 0.05), g = group.current;
    if (!st.init) { g.position.copy(st.pos); st.init = true; }
    let moving = easing.damp3(g.position, st.pos, dragging ? 0.05 : 0.16, dt);
    if (wall) g.quaternion.copy(WALL_Q[wall]);
    else if (easing.damp(g.rotation, 'x', pitch, 0.16, dt)) moving = true;
    if (dragging) touchShadows(0.5);
    let op = 0, fillOp = 0, col = COL.hover, grow = 1;
    if (dragging) { col = st.bad ? COL.bad : COL.ok; op = 1; fillOp = 0.16; }
    else if (highlighted) { col = COL.warn; op = 0.55 + 0.45 * Math.sin(s.clock.elapsedTime * 6); fillOp = 0.1; }
    else if (selected) { col = st.accent; op = 1; fillOp = 0.05; }
    else if (hovered) { op = 0.4; grow = 1; }
    if (play) { op = 0; fillOp = 0; }
    const k = 1 - Math.exp(-dt * 14);
    if (Math.abs(op - lineMat.opacity) > 0.003) { lineMat.opacity += (op - lineMat.opacity) * k; moving = true; } else lineMat.opacity = op;
    if (Math.abs(fillOp - fillMat.opacity) > 0.002) { fillMat.opacity += (fillOp - fillMat.opacity) * k; moving = true; } else fillMat.opacity = fillOp;
    if (lineMat.opacity <= 0.01 && op === 0) lineMat.color.copy(col); // hidden: nothing to ease
    else if (colorFar(lineMat.color, col)) { lineMat.color.lerp(col, 1 - Math.exp(-dt * 18)); moving = true; } else lineMat.color.copy(col);
    // the warning highlight pulses for as long as it is shown
    if (highlighted && !play) moving = true;
    fillMat.color.copy(lineMat.color);
    outline.current.visible = lineMat.opacity > 0.01;
    fillRef.current.visible = fillMat.opacity > 0.005;
    const target = selected || dragging ? 1 : 1.03;
    let sc = outline.current.scale.x + (target * grow - outline.current.scale.x) * k;
    if (Math.abs(target * grow - sc) < 0.0004) sc = target * grow; else if (outline.current.visible) moving = true;
    outline.current.scale.set(sc, 1, sc);
    if (moving) wake();
  });
  useEffect(() => { wake(3); });

  const onDown = (e: ThreeEvent<PointerEvent>): void => {
    if (e.button !== 0) return;
    const s = useBuilder.getState();
    // A drag that starts on a part orbits the camera unless that part is already selected:
    // click to select, then drag to move. Stops parts moving by accident while orbiting.
    if (s.selectedModuleId !== id) return;
    e.stopPropagation();
    if (stageHandles.controls) stageHandles.controls.enabled = false;
    const el = gl.domElement;
    const toPlate = (cx: number, cy: number): boolean => {
      const rect = el.getBoundingClientRect();
      ndc.set(((cx - rect.left) / rect.width) * 2 - 1, -((cy - rect.top) / rect.height) * 2 + 1);
      ray.setFromCamera(ndc, camera);
      if (!stageHandles.body) return false;
      inv.copy(stageHandles.body.matrixWorld).invert();
      localRay.copy(ray.ray).applyMatrix4(inv);
      // the plane the part slides on: its section's own height (recessed or raised), or the wall it sits on
      const cur = rmRef.current, cc = useBuilder.getState().build.chassis;
      const w = wallOf(cur);
      if (w) dragPlane.set(FRONT_N, w === 'front' ? 0 : cc.depth);
      else dragPlane.set(THREE.Object3D.DEFAULT_UP, -(cc.height - ((cur as { drop?: number }).drop ?? 0)));
      if (!localRay.intersectPlane(dragPlane, hit)) return false;
      if (w) hit.z = cc.height - hit.y - cc.depth / 2; // wall y (mm down from the top edge) rides in the slot the plate uses for depth
      return true;
    };
    const ds: DragState = { id, startX: e.clientX, startY: e.clientY, active: false, offX: 0, offY: 0, pointerId: e.pointerId };
    drag.current = ds;
    // keep receiving this pointer (mouse, pen or touch) even when it leaves the canvas
    try { el.setPointerCapture(e.pointerId); } catch { /* pointer already gone */ }
    const move = (ev: PointerEvent): void => {
      if (ev.pointerId !== ds.pointerId) return;
      const st0 = useBuilder.getState();
      const rb = st0.build;
      if (!ds.active) {
        if (Math.hypot(ev.clientX - ds.startX, ev.clientY - ds.startY) <= 3) return;
        const m = rb.modules.find((x) => x.id === id);
        if (!m || !toPlate(ds.startX, ds.startY)) return;
        ds.active = true;
        ds.offX = m.x - (hit.x + rb.chassis.width / 2);
        ds.offY = m.y - (hit.z + rb.chassis.depth / 2);
        st0.beginGesture();
        st0.select(id);
        st0.setDragging(true);
        el.style.cursor = 'grabbing';
      }
      if (!toPlate(ev.clientX, ev.clientY)) return;
      const bw = boundsRef.current.w, bh = boundsRef.current.h;
      const fx = THREE.MathUtils.clamp(hit.x + rb.chassis.width / 2 + ds.offX, 0, Math.max(0, rb.chassis.width - bw));
      const onWall = !!wallOf(rmRef.current);
      const span = onWall ? rb.chassis.height : rb.chassis.depth;
      const fy = THREE.MathUtils.clamp(hit.z + rb.chassis.depth / 2 + ds.offY, 0, Math.max(0, span - bh));
      // hold Alt to place freely (a wall has no neighbours on the plate to snap to)
      const sn = ev.altKey || onWall ? (snapCtx.gx = snapCtx.gz = null, { x: fx, y: fy }) : snapMove(id, fx, fy, bw, bh);
      const x = THREE.MathUtils.clamp(sn.x, 0, Math.max(0, rb.chassis.width - bw));
      const y = THREE.MathUtils.clamp(sn.y, 0, Math.max(0, span - bh));
      st0.moveModule(id, x, y, true);
      if (!onWall) findGuides(id, x, y, bw, bh);
    };
    const up = (ev: Event): void => {
      const pe = ev as PointerEvent;
      if (ev.type !== 'blur' && pe.pointerId !== ds.pointerId) return;
      window.removeEventListener('pointermove', move);
      window.removeEventListener('pointerup', up);
      window.removeEventListener('pointercancel', up);
      window.removeEventListener('blur', up);
      el.removeEventListener('lostpointercapture', lost);
      try { if (el.hasPointerCapture(ds.pointerId)) el.releasePointerCapture(ds.pointerId); } catch { /* already released */ }
      if (stageHandles.controls) stageHandles.controls.enabled = true;
      const st0 = useBuilder.getState();
      snapCtx.gx = snapCtx.gz = null;
      clearGuides();
      if (ds.active) { st0.setDragging(false); drag.justDragged = performance.now(); el.style.cursor = ''; }
      else if (ev.type === 'pointerup') st0.select(id);
      drag.current = null;
    };
    // capture lost without a pointerup (pointer removed, OS gesture): end the drag cleanly
    const lost = (ev: PointerEvent): void => { if (drag.current === ds && ev.pointerId === ds.pointerId) setTimeout(() => { if (drag.current === ds) up(new Event('blur')); }, 0); };
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', up);
    window.addEventListener('pointercancel', up);
    window.addEventListener('blur', up);
    el.addEventListener('lostpointercapture', lost);
  };
  const boundsRef = useRef(b);
  boundsRef.current = b;
  // overlap state is derived from the resolved build by the parent and pushed through a ref (no re-render per frame)
  st.bad = (rm as ResolvedModule & { __bad?: boolean }).__bad === true;
  const hitH = 14;
  return (
    <group ref={group}>
      <ModulePrims rm={rm} sig={sig} look={look} face={face} />
      <mesh ref={outline} geometry={rrBand(b.w + 2, b.h + 2, 5, selected || dragging ? 0.9 : 0.6)} material={lineMat} position={[b.w / 2, 0.2, b.h / 2]} renderOrder={4} userData={{ ns: 1 }} />
      <mesh ref={fillRef} geometry={rrFlat(b.w + 2, b.h + 2, 5)} material={fillMat} position={[b.w / 2, 0.16, b.h / 2]} renderOrder={2} userData={{ ns: 1 }} />
      {!play && !locked && (
        <mesh visible={false} position={[b.w / 2, hitH / 2, b.h / 2]} scale={[b.w, hitH, b.h]}
          onPointerDown={onDown}
          onPointerOver={(e) => { e.stopPropagation(); if (!drag.current) useBuilder.getState().hover(id); }}
          onPointerOut={() => { const s = useBuilder.getState(); if (s.hoveredModuleId === id && !drag.current) s.hover(null); }}
          onClick={(e) => {
            e.stopPropagation();
            // a touch tap selects (touch only drags a part that is already selected, so one finger can still orbit)
            if (e.delta < 6 && performance.now() - drag.justDragged > 250) useBuilder.getState().select(id);
          }}
          onDoubleClick={(e) => { e.stopPropagation(); useBuilder.getState().focusModule(id); }}>
          <boxGeometry args={[1, 1, 1]} />
        </mesh>
      )}
      {selected && !dragging && !play && (
        <Html position={[b.w / 2, 30, -5]} center zIndexRange={[20, 0]} style={{ pointerEvents: 'none' }}>
          {/* the tag floats clear of the part: above its far edge, never on top of it */}
          <div style={{ font: `600 12px ${SANS}`, color: '#fff', background: 'rgba(20,20,24,0.82)', padding: '5px 10px', borderRadius: 999, whiteSpace: 'nowrap', boxShadow: '0 4px 14px rgba(0,0,0,0.25)', backdropFilter: 'blur(8px)', letterSpacing: '0.01em', transform: 'translateY(-18px)' }}>
            <span style={{ display: 'inline-block', width: 7, height: 7, borderRadius: 4, background: look.accent, marginRight: 7 }} />
            {rm.def.name}
          </div>
        </Html>
      )}
    </group>
  );
}

/* ------------------------------------------------------------------ */
/* Engravings: outline, hit area and drag (Engrave step)                */
/* ------------------------------------------------------------------ */

let measureCtx: CanvasRenderingContext2D | null | undefined;
/** Footprint of an engraving on the faceplate in millimetres (text extents plus a little air). */
function engravingSize(e: Engraving): { w: number; h: number } {
  if (measureCtx === undefined) measureCtx = typeof document === 'undefined' ? null : document.createElement('canvas').getContext('2d');
  // measured at 10x so sub-pixel font sizes do not get rounded by the canvas
  const fpx = (e.size / 0.72) * (e.font === 'script' ? 1.25 : 1);
  const n = [...e.text].length;
  let w = n * fpx * 0.62;
  if (measureCtx) {
    const fam = e.font === 'mono' ? 'ui-monospace, Menlo, monospace' : e.font === 'serif' ? 'Georgia, serif' : e.font === 'script' ? 'cursive' : SANS;
    measureCtx.font = `${e.font === 'stencil' ? 800 : 600} ${fpx * 10}px ${fam}`;
    w = measureCtx.measureText(e.text).width / 10;
  }
  w += n * (e.letterSpacing * fpx + (e.font === 'stencil' ? fpx * 0.12 : 0));
  // an engraving with no text yet still shows where it will go
  return { w: e.text ? Math.max(14, w + 5) : Math.max(48, fpx * 5), h: Math.max(8, fpx * 1.2 + 4) };
}
/** set when an engraving is pressed on the model, so the camera does not fly away under the pointer */
const engravePress = { at: 0 };

function EngravingHandle({ e, W, D, accent }: { e: Engraving; W: number; D: number; accent: string }) {
  const focused = useEngraveFocus((s) => s.id === e.id);
  const gl = useThree((s) => s.gl);
  const [hover, setHover] = useState(false);
  const [moving, setMoving] = useState(false);
  const { w, h } = useMemo(() => engravingSize(e), [e.text, e.size, e.font, e.letterSpacing]); // eslint-disable-line react-hooks/exhaustive-deps
  const live0 = useRef({ w, h, rot: e.rot });
  live0.current = { w, h, rot: e.rot };
  useEffect(() => () => { gl.domElement.style.cursor = ''; }, [gl]);
  const lineMat = basic(`engr:line:${accent}`, { color: accent, transparent: true, opacity: 1, depthWrite: false, depthTest: false, toneMapped: false });
  const softMat = basic('engr:hover', { color: '#ffffff', transparent: true, opacity: 0.55, depthWrite: false, depthTest: false, toneMapped: false });
  const fillMat = basic(`engr:fill:${accent}`, { color: accent, transparent: true, opacity: 0.1, depthWrite: false, depthTest: false, toneMapped: false });

  const onDown = (ev: ThreeEvent<PointerEvent>): void => {
    if (ev.button !== 0) return;
    ev.stopPropagation();
    const el = gl.domElement;
    const pid = ev.pointerId, sx = ev.clientX, sy = ev.clientY;
    engravePress.at = performance.now();
    useEngraveFocus.getState().set(e.id);
    if (stageHandles.controls) stageHandles.controls.enabled = false;
    try { el.setPointerCapture(pid); } catch { /* pointer already gone */ }
    let active = false, offX = 0, offY = 0;
    const move = (pe: PointerEvent): void => {
      if (pe.pointerId !== pid) return;
      const st = useBuilder.getState();
      const cur = st.build.engravings.find((x) => x.id === e.id);
      if (!cur) return;
      if (!active) {
        if (Math.hypot(pe.clientX - sx, pe.clientY - sy) <= 3) return;
        const p0 = clientToPlate(sx, sy);
        if (!p0) return;
        active = true;
        offX = cur.x - p0.x; offY = cur.y - p0.y;
        st.beginGesture();
        setMoving(true);
        el.style.cursor = 'grabbing';
      }
      const p = clientToPlate(pe.clientX, pe.clientY);
      if (!p) return;
      // keep the whole text on the faceplate
      const { width, depth } = st.build.chassis;
      const a = live0.current.rot * D2R, c = Math.abs(Math.cos(a)), sn = Math.abs(Math.sin(a));
      const hw = Math.min((live0.current.w * c + live0.current.h * sn) / 2 + ENGRAVING_MARGIN, width / 2);
      const hh = Math.min((live0.current.w * sn + live0.current.h * c) / 2 + ENGRAVING_MARGIN, depth / 2);
      const x = Math.round(THREE.MathUtils.clamp(p.x + offX, hw, width - hw) * 2) / 2;
      const y = Math.round(THREE.MathUtils.clamp(p.y + offY, hh, depth - hh) * 2) / 2;
      st.updateEngraving(e.id, { x, y }, true);
    };
    const up = (pe: Event): void => {
      if (pe.type !== 'blur' && (pe as PointerEvent).pointerId !== pid) return;
      window.removeEventListener('pointermove', move);
      window.removeEventListener('pointerup', up);
      window.removeEventListener('pointercancel', up);
      window.removeEventListener('blur', up);
      try { if (el.hasPointerCapture(pid)) el.releasePointerCapture(pid); } catch { /* already released */ }
      if (stageHandles.controls) stageHandles.controls.enabled = true;
      if (active) { useBuilder.getState().endGesture(); drag.justDragged = performance.now(); setMoving(false); el.style.cursor = ''; }
    };
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', up);
    window.addEventListener('pointercancel', up);
    window.addEventListener('blur', up);
  };
  const show = focused || hover || moving;
  return (
    <group position={[e.x - W / 2, 0, e.y - D / 2]} rotation-y={-e.rot * D2R}>
      {show && <mesh geometry={rrBand(w + 5, h + 5, 2.6, focused || moving ? 0.8 : 0.5)} material={focused || moving ? lineMat : softMat} position-y={0.3} renderOrder={5} userData={{ ns: 1 }} />}
      {(focused || moving) && <mesh geometry={rrFlat(w + 5, h + 5, 2.6)} material={fillMat} position-y={0.26} renderOrder={4} userData={{ ns: 1 }} />}
      <mesh visible={false} position-y={11} scale={[w + 14, 22, h + 14]}
        onPointerDown={onDown}
        onClick={(ev) => { ev.stopPropagation(); }}
        onPointerOver={(ev) => { ev.stopPropagation(); setHover(true); gl.domElement.style.cursor = 'grab'; }}
        onPointerOut={() => { setHover(false); gl.domElement.style.cursor = ''; }}>
        <boxGeometry args={[1, 1, 1]} />
      </mesh>
    </group>
  );
}

function Engravings({ r }: { r: ResolvedBuild }) {
  const on = useBuilder((s) => s.step === 'engrave');
  const play = usePlay((s) => s.enabled);
  const ch = r.build.chassis;
  if (!on || play) return null;
  return <>{r.build.engravings.map((e) => <EngravingHandle key={e.id} e={e} W={ch.width} D={ch.depth} accent={r.build.look.accent} />)}</>;
}

function Modules({ r }: { r: ResolvedBuild }) {
  const ch = r.build.chassis;
  const deck = useRef<THREE.Group>(null!);
  const dragging = useBuilder((s) => s.dragging);
  const sel = useBuilder((s) => s.selectedModuleId);
  const first = useRef(true);
  useFrame((_, dt) => {
    if (first.current) { deck.current.position.y = ch.height; first.current = false; }
    if (easing.damp(deck.current.position, 'y', ch.height, 0.18, Math.min(dt, 0.05))) wake();
  });
  useEffect(() => { wake(3); });
  stageHandles.plate.set(THREE.Object3D.DEFAULT_UP, -ch.height);
  snapCtx.r = r;
  const shape = bodyShape(ch);
  const rise = riseOf(ch.depth, shape.rearRise, shape.rearRiseDepth, shape.rearRiseShape);
  const hover = useBuilder((s) => s.hoveredModuleId);
  const gl = useThree((s) => s.gl);
  const play = usePlay((s) => s.enabled);
  useEffect(() => { if (!dragging) gl.domElement.style.cursor = hover && !play ? 'grab' : ''; }, [hover, dragging, gl, play]);
  useEffect(() => { if (play) useBuilder.getState().hover(null); }, [play]);
  return (
    <group ref={deck}>
      {r.modules.map((rm) => {
        const wall = wallOf(rm);
        (rm as ResolvedModule & { __bad?: boolean }).__bad = dragging && sel === rm.placed.id && r.modules.some((o) => o !== rm && wallOf(o) === wall && rectsOverlap(rm.bounds, o.bounds));
        const raised = !wall && rise && rm.bounds.y + rm.bounds.h / 2 < ch.depth * shape.rearRiseDepth;
        const wedge = raised && shape.rearRiseShape === 'wedge';
        // a part sits at its section's height (recessed = lower); a rear-wall part hangs from the top of a raised rear section
        const drop = wall || rise ? 0 : Number((rm as { drop?: number }).drop) || 0;
        const lift = wall ? (wall === 'rear' && rise ? shape.rearRise : 0) : raised ? rise!.at(rm.bounds.y - ch.depth / 2) : -drop;
        return <ModuleGroup key={rm.placed.id} rm={rm} look={r.build.look} W={ch.width} D={ch.depth} face={wall ? neverBlack(ch.color) : skinBase(ch)}
          lift={lift} pitch={wedge ? Math.atan2(shape.rearRise, ch.depth * shape.rearRiseDepth) : 0} />;
      })}
      <Engravings r={r} />
      <SnapGuides W={ch.width} D={ch.depth} accent="#ff2d95" />
    </group>
  );
}

/* ------------------------------------------------------------------ */
/* Camera                                                               */
/* ------------------------------------------------------------------ */

const camT = new THREE.Vector3();
const camP = new THREE.Vector3();

function CameraRig({ r }: { r: ResolvedBuild }) {
  const ref = useRef<CameraControls>(null);
  const view = useBuilder((s) => s.view);
  const frameNonce = useBuilder((s) => s.frameNonce);
  const focusNonce = useBuilder((s) => s.focusNonce);
  const size = useThree((s) => s.size);
  const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  const gl = useThree((s) => s.gl);
  const ch = r.build.chassis;
  const latest = useRef(r);
  latest.current = r;
  const booted = useRef(false);
  const lim = useRef({ min: 170, max: 6000 });
  /** focus flight (round 7): a timed, eased move in orbit coordinates, then an optional slow drift around the target */
  const fly = useRef<FocusFlight | null>(null);

  const place = (az: number, polar: number, dist: number, ty: number, animate: boolean, tx = 0, tz = 0): void => {
    const c = ref.current;
    if (!c) return;
    const sp = Math.sin(polar);
    fly.current = null; // any other camera request (view buttons, double-click focus, engraving) ends a focus flight or drift
    wake(3);
    void c.setLookAt(tx + dist * sp * Math.sin(az), ty + dist * Math.cos(polar), tz + dist * sp * Math.cos(az), tx, ty, tz, animate);
  };
  /** Smallest camera distance at which a w×h×d box (centred on the target) fits the stage from this angle, with margin for the overlays. */
  const fitDist = (w: number, h: number, d: number, az = -26 * D2R, polar = 50 * D2R, margin = 0.8): number => {
    const tv = Math.tan((camera.fov * D2R) / 2) * margin;
    const th = tv * (size.width / Math.max(1, size.height));
    const sp = Math.sin(polar);
    // camera basis: forward points from the camera to the target
    const f = new THREE.Vector3(-sp * Math.sin(az), -Math.cos(polar), -sp * Math.cos(az)).normalize();
    const right = new THREE.Vector3().crossVectors(f, polar < 0.01 ? new THREE.Vector3(0, 0, -1) : THREE.Object3D.DEFAULT_UP).normalize();
    const up = new THREE.Vector3().crossVectors(right, f).normalize();
    let need = 0;
    for (const sx of [-1, 1]) for (const sy of [-1, 1]) for (const sz of [-1, 1]) {
      const p = new THREE.Vector3((sx * w) / 2, (sy * h) / 2, (sz * d) / 2);
      const depth = p.dot(f); // how far the corner sits beyond the target along the view direction
      need = Math.max(need, Math.abs(p.dot(right)) / th - depth, Math.abs(p.dot(up)) / tv - depth);
    }
    return Math.max(need, 80);
  };
  const VIEWS: Record<string, [number, number]> = { top: [0, 0.0001], front: [0, 78 * D2R], back: [Math.PI, 66 * D2R], orbit: [-26 * D2R, 50 * D2R] };
  const goView = (animate: boolean): void => {
    const c = latest.current.build.chassis;
    const ty = c.height * 0.5;
    const [az, polar] = VIEWS[view] ?? VIEWS.orbit;
    place(az, polar, fitDist(c.width, c.height + 24, c.depth, az, polar), ty, animate);
  };
  useEffect(() => {
    const c = ref.current;
    if (!c) return;
    stageHandles.controls = c;
    c.dollyToCursor = true;
    c.dollySpeed = 0.32; // small wheel steps: a notch is a nudge, not a jump
    c.minPolarAngle = 0; c.maxPolarAngle = 84 * D2R; // never below the table
    c.smoothTime = 0.32; c.draggingSmoothTime = 0.12;
    if (!booted.current) {
      booted.current = true;
      const cc = latest.current.build.chassis;
      const dist = fitDist(cc.width, cc.height + 24, cc.depth, -52 * D2R, 34 * D2R);
      place(-52 * D2R, 34 * D2R, dist * 1.35, cc.height * 0.5, false);
      c.smoothTime = 0.85;
      goView(true);
      const t = setTimeout(() => { c.smoothTime = 0.32; }, 1800);
      return () => clearTimeout(t);
    }
    goView(true);
  }, [view, frameNonce]); // eslint-disable-line react-hooks/exhaustive-deps
  // gentle re-frame when the chassis size changes
  const sizeKey = `${ch.width}:${ch.depth}:${ch.height}`;
  const lastSize = useRef(sizeKey);
  useEffect(() => {
    if (lastSize.current === sizeKey) return;
    lastSize.current = sizeKey;
    const t = setTimeout(() => goView(true), 260);
    return () => clearTimeout(t);
  }, [sizeKey]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => {
    const c = ref.current;
    if (!c) return;
    // zoom limits follow the fitted size: close enough to admire a knob, never through the surface, never so far the model is a dot
    const d = fitDist(ch.width, ch.height + 24, ch.depth);
    lim.current = { min: Math.max(170, d * 0.24), max: d * 2.1 };
    c.minDistance = lim.current.min; c.maxDistance = lim.current.max;
    // the orbit target stays on the device, so panning or zooming to the cursor can never lose the model
    c.setBoundary(new THREE.Box3(new THREE.Vector3(-ch.width / 2, 0, -ch.depth / 2), new THREE.Vector3(ch.width / 2, ch.height + 8, ch.depth / 2)));
  }, [sizeKey, size.width, size.height]); // eslint-disable-line react-hooks/exhaustive-deps
  // the camera may not sit inside the device: the nearest allowed distance is where the view line leaves its bounding box
  useFrame(() => {
    const c = ref.current;
    if (!c) return;
    const cc = latest.current.build.chassis;
    c.getTarget(camT, true); c.getPosition(camP, true);
    camP.sub(camT);
    const dist = camP.length();
    if (dist < 1) return;
    camP.divideScalar(dist);
    let exit = Infinity;
    if (camP.y > 1e-4) exit = Math.min(exit, (cc.height + 50 - camT.y) / camP.y);
    if (Math.abs(camP.x) > 1e-4) exit = Math.min(exit, (Math.sign(camP.x) * (cc.width / 2 + 16) - camT.x) / camP.x);
    if (Math.abs(camP.z) > 1e-4) exit = Math.min(exit, (Math.sign(camP.z) * (cc.depth / 2 + 16) - camT.z) / camP.z);
    const need = Math.min(Math.max(lim.current.min, exit + 70), lim.current.max);
    c.minDistance = need;
    if (dist < need - 0.5) { void c.dollyTo(need, true); wake(); }
  });
  // user input on the camera: draw (the controls keep asking for frames themselves while they glide to rest)
  useEffect(() => {
    const c = ref.current;
    if (!c) return;
    const kick = (): void => wake(2);
    const evs = ['controlstart', 'control', 'controlend', 'transitionstart', 'wake'] as const;
    for (const ev of evs) c.addEventListener(ev, kick);
    return () => { for (const ev of evs) c.removeEventListener(ev, kick); };
  }, []);
  // keep the build framed when the stage itself is resized (window resize, phone rotation)
  const stageKey = `${Math.round(size.width / 40)}:${Math.round(size.height / 40)}`;
  const lastStage = useRef(stageKey);
  useEffect(() => {
    if (lastStage.current === stageKey) return;
    lastStage.current = stageKey;
    const t = setTimeout(() => goView(true), 200);
    return () => clearTimeout(t);
  }, [stageKey]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => {
    if (!focusNonce) return;
    const s = useBuilder.getState();
    const rm = latest.current.modules.find((m) => m.placed.id === s.selectedModuleId);
    const c = ref.current;
    if (!rm || !c) return;
    const cc = latest.current.build.chassis;
    const b = rm.bounds;
    // loose framing: the part with its neighbours, never a macro shot and never closer than about half the whole-device view
    const az = c.azimuthAngle, polar = 40 * D2R;
    const whole = fitDist(cc.width, cc.height + 24, cc.depth, az, polar);
    const part = fitDist(b.w + 170, 34, b.h + 130, az, polar, 0.72);
    place(az, polar, Math.min(whole, Math.max(part, whole * 0.5, lim.current.min)), cc.height, true, b.x + b.w / 2 - cc.width / 2, b.y + b.h / 2 - cc.depth / 2);
  }, [focusNonce]); // eslint-disable-line react-hooks/exhaustive-deps
  // Engrave step: fly to the engraving whose card is open (top-ish, the text upright and readable)
  const engraveId = useEngraveFocus((s) => s.id);
  const engraveThere = r.build.engravings.some((e) => e.id === engraveId);
  useEffect(() => {
    const c = ref.current;
    const e = latest.current.build.engravings.find((x) => x.id === engraveId);
    if (!c || !e) return;
    if (performance.now() - engravePress.at < 600) return; // picked on the model: it is already in view
    const cc = latest.current.build.chassis;
    const { w, h } = engravingSize(e);
    const polar = 22 * D2R;
    const whole = fitDist(cc.width, cc.height + 24, cc.depth, 0, polar);
    const near = fitDist(Math.max(w + 240, 400), 12, h + 200, 0, polar, 0.74);
    place(0, polar, Math.min(whole, Math.max(near, lim.current.min)), cc.height, true, e.x - cc.width / 2, e.y - cc.depth / 2);
  }, [engraveId, engraveThere]); // eslint-disable-line react-hooks/exhaustive-deps
  /* ---- round 7: guided focus (useStageFocus) ---- */
  const focusNonce7 = useStageFocus((s) => s.nonce);
  /** nearest distance the camera may sit at from this target and angle (same rule as the limiter above) */
  const nearest = (tx: number, ty: number, tz: number, az: number, polar: number): number => {
    const cc = latest.current.build.chassis;
    const sp = Math.sin(polar), dx = sp * Math.sin(az), dy = Math.cos(polar), dz = sp * Math.cos(az);
    let exit = Infinity;
    if (dy > 1e-4) exit = Math.min(exit, (cc.height + 50 - ty) / dy);
    if (Math.abs(dx) > 1e-4) exit = Math.min(exit, (Math.sign(dx) * (cc.width / 2 + 16) - tx) / dx);
    if (Math.abs(dz) > 1e-4) exit = Math.min(exit, (Math.sign(dz) * (cc.depth / 2 + 16) - tz) / dz);
    return Math.min(Math.max(lim.current.min, exit + 70), lim.current.max);
  };
  const flyTo = (goal: FocusGoal, orbit: boolean): void => {
    const c = ref.current;
    if (!c) return;
    const still = reducedMotion();
    c.getTarget(camT, false); c.getPosition(camP, false);
    camP.sub(camT);
    const d0 = Math.max(1, camP.length());
    const az0 = Math.atan2(camP.x, camP.z), po0 = Math.acos(THREE.MathUtils.clamp(camP.y / d0, -1, 1));
    // shortest way round
    let daz = (goal.az - az0) % (Math.PI * 2);
    if (daz > Math.PI) daz -= Math.PI * 2; else if (daz < -Math.PI) daz += Math.PI * 2;
    fly.current = {
      t: 0, dur: still ? 0 : 0.7, drift: orbit && !still, driftT: 0, swing: goal.swing,
      from: { az: az0, polar: po0, dist: d0, x: camT.x, y: camT.y, z: camT.z },
      to: { ...goal, az: az0 + daz },
    };
    void c.stop?.();
    wake(3);
  };
  /** where the camera should sit for a focus target, or for the whole unit when there is none */
  const goalFor = (t: FocusTarget | null): FocusGoal => {
    const res = latest.current, cc = res.build.chassis;
    const c = ref.current;
    if (!t) {
      const [az, polar] = VIEWS[view] ?? VIEWS.orbit;
      return { az, polar, dist: fitDist(cc.width, cc.height + 24, cc.depth, az, polar), x: 0, y: cc.height * 0.5, z: 0, swing: 30 * D2R };
    }
    const mods = t.moduleIds?.length ? res.modules.filter((m) => t.moduleIds!.includes(m.placed.id)) : [];
    const face = t.face ?? (mods.length && mods.every((m) => ((m as { face?: string }).face ?? 'top') === ((mods[0] as { face?: string }).face ?? 'top')) ? (((mods[0] as { face?: string }).face ?? 'top') as 'top' | 'front' | 'rear') : 'top');
    // the framed rectangle in that face's own millimetres
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    const grow = (x: number, y: number, w: number, h: number): void => {
      if (![x, y, w, h].every(Number.isFinite)) return;
      x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x + w); y1 = Math.max(y1, y + h);
    };
    for (const m of mods) if (((m as { face?: string }).face ?? 'top') === face) grow(m.bounds.x, m.bounds.y, m.bounds.w, m.bounds.h);
    if (t.rect) grow(t.rect.x, t.rect.y, t.rect.w, t.rect.h);
    const wallH = cc.height;
    if (x0 > x1) { x0 = 0; y0 = 0; x1 = cc.width; y1 = face === 'top' ? cc.depth : wallH; } // nothing to frame on this face: the whole face
    const pad = Math.max(0, Number.isFinite(t.pad) ? (t.pad as number) : 45);
    const w = x1 - x0, h = y1 - y0, cx = (x0 + x1) / 2 - cc.width / 2;
    const whole = (az: number, polar: number): number => fitDist(cc.width, cc.height + 24, cc.depth, az, polar);
    const cur = c ? c.azimuthAngle : 0;
    if (face === 'top') {
      const cz = (y0 + y1) / 2 - cc.depth / 2;
      // look from the side the target is on (so taller parts nearer the middle never hide it), a little from the front
      const side = Math.abs(cx) < cc.width * 0.08 ? (Math.sin(cur) > 0.05 ? 1 : -1) : Math.sign(cx);
      const az = side * 24 * D2R, polar = 37 * D2R;
      const dist = Math.min(whole(az, polar), Math.max(fitDist(w + pad * 2, 30, h + pad * 2, az, polar, 0.74), nearest(cx, cc.height, cz, az, polar)));
      return { az, polar, dist, x: cx, y: cc.height, z: cz, swing: 32 * D2R };
    }
    const rear = face === 'rear';
    const side = Math.abs(cx) < cc.width * 0.08 ? -1 : Math.sign(cx);
    const az = (rear ? Math.PI : 0) + (rear ? -1 : 1) * side * 16 * D2R, polar = 76 * D2R;
    const ty = THREE.MathUtils.clamp(cc.height - (y0 + y1) / 2, 0, cc.height), tz = (rear ? -1 : 1) * cc.depth / 2;
    const dist = Math.min(whole(az, polar), Math.max(fitDist(w + pad * 2, h + pad * 2, 20, az, polar, 0.7), nearest(cx, ty, tz, az, polar)));
    return { az, polar, dist, x: cx, y: ty, z: tz, swing: 20 * D2R };
  };
  const firstFocus = useRef(true);
  useEffect(() => {
    const t = useStageFocus.getState().target;
    if (firstFocus.current) { firstFocus.current = false; if (!t) return; }
    flyTo(goalFor(t), !!t?.orbit);
  }, [focusNonce7]); // eslint-disable-line react-hooks/exhaustive-deps
  // the person takes the camera (drag, pinch, wheel) or presses on the model: the flight or drift ends there
  useEffect(() => {
    const c = ref.current;
    if (!c) return;
    const el = gl.domElement;
    const stop = (): void => {
      if (fly.current) { fly.current = null; wake(2); }
      if (useStageFocus.getState().target) useStageFocus.getState().markUserMoved();
    };
    c.addEventListener('controlstart', stop);
    el.addEventListener('pointerdown', stop, { passive: true });
    el.addEventListener('wheel', stop, { passive: true });
    return () => { c.removeEventListener('controlstart', stop); el.removeEventListener('pointerdown', stop); el.removeEventListener('wheel', stop); };
  }, [gl]);
  useFrame(() => {
    const f = fly.current, c = ref.current;
    if (!f || !c) return;
    // wall-clock time (a slow device still arrives in 700 ms); a long pause between frames counts as a quarter second at most
    const now = performance.now();
    const dt = f.last ? Math.min((now - f.last) / 1000, 1) : 0;
    f.last = now;
    let az: number, polar: number, dist: number, x: number, y: number, z: number;
    if (f.t < f.dur) {
      f.t = Math.min(f.dur, f.t + dt);
      const u = f.t / f.dur, k = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; // ease in-out cubic: no overshoot
      const a = f.from, b = f.to;
      az = a.az + (b.az - a.az) * k; polar = a.polar + (b.polar - a.polar) * k; dist = a.dist + (b.dist - a.dist) * k;
      x = a.x + (b.x - a.x) * k; y = a.y + (b.y - a.y) * k; z = a.z + (b.z - a.z) * k;
    } else {
      const b = f.to;
      az = b.az; polar = b.polar; dist = b.dist; x = b.x; y = b.y; z = b.z;
      if (f.drift) {
        // a slow sweep around the target: 4 degrees a second through the middle, easing round at the ends, with a small bob
        f.driftT += dt;
        const w = (4 * D2R) / f.swing;
        az += f.swing * Math.sin(f.driftT * w);
        polar = Math.min(polar + 2.2 * D2R * Math.sin(f.driftT * w * 2.3), c.maxPolarAngle);
        dist = Math.max(dist, Math.min(nearest(x, y, z, az, polar), f.to.dist * 1.6));
      } else if (f.dur === 0 || f.t >= f.dur) fly.current = null;
    }
    polar = THREE.MathUtils.clamp(polar, Math.max(c.minPolarAngle, 0.0001), c.maxPolarAngle);
    const sp = Math.sin(polar);
    void c.setLookAt(x + dist * sp * Math.sin(az), y + dist * Math.cos(polar), z + dist * sp * Math.cos(az), x, y, z, false);
    wake(fly.current ? 2 : 3);
  });
  return <CameraControls ref={ref} makeDefault />;
}
interface FocusGoal { az: number; polar: number; dist: number; x: number; y: number; z: number; swing: number }
interface FocusFlight { last?: number; t: number; dur: number; drift: boolean; driftT: number; swing: number; from: Omit<FocusGoal, 'swing'>; to: FocusGoal }

/* ------------------------------------------------------------------ */
/* Scene + Stage                                                        */
/* ------------------------------------------------------------------ */

function Ground({ ch }: { ch: Chassis }) {
  const ref = useRef<THREE.Mesh>(null!);
  const mat = basic('ground', { map: groundShadowTex(), transparent: true, opacity: 0.5, depthWrite: false, toneMapped: false });
  const glowRef = useRef<THREE.Mesh>(null!);
  const glow = basic('floorglow', { map: floorGlowTex(), color: '#6a70a8', transparent: true, opacity: 0, depthWrite: false, toneMapped: false, blending: THREE.AdditiveBlending });
  const target = useRef(new THREE.Vector3()).current;
  const FEET = bodyShape(ch).feetHeight;
  const reflRef = useRef<THREE.Mesh>(null!);
  const reflLen = Math.max(20, ch.height * 0.85);
  const refl = basic(`floorrefl:${neverBlack(ch.color)}`, { map: floorReflectionTex(), color: neverBlack(ch.color), transparent: true, opacity: 0.2, depthWrite: false, toneMapped: false });
  target.set((ch.width + (ch.sideCheeks !== 'none' ? 16 : 0)) * 1.76, 1, ch.depth * 1.76);
  useFrame((_, dt) => {
    if (easing.damp3(ref.current.scale, target, 0.18, Math.min(dt, 0.05))) wake();
    mat.opacity = 0.85 - live.club * 0.45;
    // studio: a faint reflection of the front wall on the floor (it fades out in club light, where the floor is dark)
    refl.opacity = 0.2 * (1 - live.club);
    reflRef.current.visible = refl.opacity > 0.01;
    const g = glowRef.current;
    g.visible = live.club > 0.01;
    glow.opacity = live.club * 0.5;
    g.scale.set(ref.current.scale.x * 1.75, 1, ref.current.scale.z * 2.1);
  });
  return (
    <>
      {/* club: a pool of light on the floor around the device, so its outline reads against the dark */}
      <mesh ref={glowRef} geometry={FLAT} material={glow} position={[0, -FEET + 0.02, 0]} renderOrder={-2} visible={false} />
      <mesh ref={reflRef} geometry={FLAT} material={refl} position={[0, -FEET + 0.07, ch.depth / 2 + reflLen / 2 + FEET * 0.5]} scale={[ch.width - 4, 1, reflLen]} renderOrder={0} userData={{ ns: 1 }} />
      <mesh ref={ref} geometry={FLAT} material={mat} position={[0, -FEET + 0.05, 6]} scale={[ch.width * 1.76, 1, ch.depth * 1.76]} renderOrder={-1} />
    </>
  );
}

function Scene() {
  const r = useResolved();
  const ch = r.build.chassis;
  const tilt = useRef<THREE.Group>(null!);
  useLayoutEffect(() => { stageHandles.body = tilt.current; return () => { stageHandles.body = null; }; }, []);
  useFrame((_, dt) => {
    const a = easing.damp(tilt.current.rotation, 'x', ch.tilt * D2R, 0.2, Math.min(dt, 0.05));
    const b = easing.damp(tilt.current.position, 'z', ch.depth / 2, 0.18, Math.min(dt, 0.05));
    const c = easing.damp(tilt.current.children[0].position, 'z', -ch.depth / 2, 0.18, Math.min(dt, 0.05));
    if (a || b || c) wake();
  });
  useEffect(() => { wake(3); });
  return (
    <>
      <Ticker look={r.build.look} />
      <Environment resolution={256} frames={1}>
        <color attach="background" args={['#34363d']} />
        {/* large soft key overhead, slightly towards the viewer */}
        <Lightformer form="rect" intensity={3.3} position={[-1, 9, 2]} rotation-x={Math.PI / 2} scale={[18, 11, 1]} />
        {/* side fills: warm left, cooler right */}
        <Lightformer form="rect" intensity={2.3} color="#fff6ea" position={[-11, 3, 3]} rotation-y={Math.PI / 2} scale={[12, 5, 1]} />
        <Lightformer form="rect" intensity={1.5} color="#eaf1ff" position={[11, 3, -3]} rotation-y={-Math.PI / 2} scale={[12, 4, 1]} />
        {/* rim strip behind: a crisp line on bevels, platter edges and gloss caps */}
        <Lightformer form="rect" intensity={3.6} position={[0, 4, -11]} scale={[15, 2.2, 1]} />
        <Lightformer form="rect" intensity={0.9} position={[0, 3, 11]} rotation-y={Math.PI} scale={[16, 4, 1]} />
        <Lightformer form="ring" intensity={2.2} color="#dfe8ff" position={[7, 7, -6]} rotation-x={Math.PI / 2.4} scale={3} />
        {/* ground bounce: the white sweep under the device lifts the undersides of knobs and chamfers */}
        <Lightformer form="rect" intensity={0.55} color="#f1f1f5" position={[0, -6, 0]} rotation-x={-Math.PI / 2} scale={[30, 30, 1]} />
      </Environment>
      <CameraRig r={r} />
      <Ground ch={ch} />
      <group ref={tilt} position={[0, 0, ch.depth / 2]}>
        <group position={[0, 0, -ch.depth / 2]}>
          <ChassisBody r={r} />
          <Modules r={r} />
        </group>
      </group>
    </>
  );
}

const BACKDROP = {
  studio: 'radial-gradient(ellipse 90% 80% at 50% 42%, #ffffff 0%, #f5f5f7 46%, #e3e3e9 100%)',
  // R7: a touch of light behind the model, so a black body never melts into the backdrop
  club: 'radial-gradient(ellipse 90% 80% at 50% 46%, #2b2c3a 0%, #13131a 52%, #060608 100%)',
};

export default function Stage() {
  const stage = useBuilder((s) => s.stage);
  return (
    <div style={{ position: 'relative', width: '100%', height: '100%', overflow: 'hidden', background: '#f5f5f7', touchAction: 'none', userSelect: 'none' }}>
      <div style={{ position: 'absolute', inset: 0, background: BACKDROP.studio }} />
      <div style={{ position: 'absolute', inset: 0, background: BACKDROP.club, opacity: stage === 'club' ? 1 : 0, transition: 'opacity 0.9s ease' }} />
      <Canvas
        style={{ position: 'absolute', inset: 0, touchAction: 'none' }}
        dpr={[1, 2]}
        frameloop="demand"
        shadows="percentage"
        gl={{ antialias: true, alpha: true, powerPreference: 'high-performance' }}
        camera={{ fov: 30, near: 20, far: 12000, position: [-900, 900, 1400] }}
        onPointerMissed={(e) => { if (e.type === 'click' && performance.now() - drag.justDragged > 250 && !usePlay.getState().enabled) useBuilder.getState().select(null); }}
      >
        <Scene />
      </Canvas>
    </div>
  );
}
