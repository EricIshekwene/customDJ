/** The live 3D stage: chassis + primitives, studio / club lighting, camera, selection and drag. */
import { CameraControls, Environment, Html, Lightformer } from '@react-three/drei';
import { Canvas, useFrame, useThree } from '@react-three/fiber';
import type { ThreeEvent } from '@react-three/fiber';
import { easing } from 'maath';
import { memo, useEffect, useLayoutEffect, useMemo, useRef } from 'react';
import * as THREE from 'three';
import { rectsOverlap } from '../core/resolve';
import { useBuilder, useResolved } from '../core/store';
import { deriveConnectors } from '../core/system';
import { litOverride, usePlay } from '../play/store';
import type { Chassis, Engraving, Look, ResolvedBuild, ResolvedModule } from '../core/types';
import { PrimView } from './Prims';
import {
  D2R, FLAT, SANS, basic, cachedBig, disc, envMats, cacheStats, halos, lathe, leds, live, lookMats, luminance, pressed, rrBand, rrBox, rrFlat, rrShape, stageHandles, std, surfaceParams, touchShadows,
} from './shared';
import { createFaceTextures, drawModulePrint, grainTex, groundShadowTex, socketsNaturalWidth, socketsTex, woodTex } from './textures';

const FEET = 3;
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
  const gl = useThree((s) => s.gl);
  const scene = useThree((s) => s.scene);
  const ch = useBuilder((s) => s.build.chassis);
  live.clubTarget = stage === 'club' ? 1 : 0;
  live.glow = look.glow;
  const targets = useMemo(() => ({ cap: new THREE.Color(), button: new THREE.Color(), pad: new THREE.Color() }), []);
  targets.cap.set(look.capColor); targets.button.set(look.buttonColor); targets.pad.set(look.padColor);
  useLayoutEffect(() => { stageHandles.memory = () => ({ ...gl.info.memory, ...cacheStats() }); gl.toneMapping = THREE.ACESFilmicToneMapping; gl.toneMappingExposure = 1.04; gl.outputColorSpace = THREE.SRGBColorSpace; gl.shadowMap.autoUpdate = false; gl.shadowMap.needsUpdate = true; gl.domElement.style.touchAction = 'none'; }, [gl]);
  useEffect(() => { touchShadows(2); }, [stage, ch]);
  useLayoutEffect(() => {
    const c = key.current.shadow.camera;
    const r = Math.hypot(ch.width, ch.depth) / 2 + 30;
    c.left = -r; c.right = r; c.top = r; c.bottom = -r; c.near = 100; c.far = 3000;
    c.updateProjectionMatrix();
  }, [ch.width, ch.depth]);
  useFrame((_, d) => {
    const dt = Math.min(d, 0.05), k = 1 - Math.exp(-dt * 7);
    live.now += dt; // animation time: dt is clamped, so on a slow device the shadow window still outlasts the eased motion
    live.club += (live.clubTarget - live.club) * (1 - Math.exp(-dt * 4));
    const club = live.club;
    for (const m of lookMats) m.mat.color.lerp(targets[m.src], k);
    const play = usePlay.getState().enabled;
    if (live.play && !play) pressed.clear();
    live.play = play;
    const kLed = play ? 1 - Math.exp(-dt * 22) : k;
    for (const l of leds) {
      l.mat.emissive.lerp(l.target, k);
      let level = l.level;
      if (play && l.key) {
        const ov = litOverride(l.key);
        if (ov !== undefined) level = ov ? 1 : l.dim;
        if (pressed.has(l.key)) level = Math.max(level, 0.75) * 1.6;
      }
      const goal = level * l.gain * (play ? Math.max(live.glow, 0.6) : live.glow) * (1.1 + club * 1.5);
      l.mat.emissiveIntensity += (goal - l.mat.emissiveIntensity) * kLed;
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
      h.mat.opacity += (goal - h.mat.opacity) * kLed;
    }
    stageHandles.scene = scene;
    if (!stageHandles.memory) stageHandles.memory = () => ({ ...gl.info.memory, ...cacheStats() });
    scene.environmentIntensity = 1 - club * 0.66;
    const env = scene.environment;
    if (env) for (const m of envMats) {
      if (m.envMap !== env) { m.envMap = env; m.needsUpdate = true; }
      m.envMapIntensity = (m.userData.envK as number) * scene.environmentIntensity;
    }
    key.current.intensity = 2.1 - club * 1.5;
    fill.current.intensity = 0.55 - club * 0.47;
    rim.current.intensity = 0.7 - club * 0.2;
    if (live.now < live.shadowUntil) gl.shadowMap.needsUpdate = true;
  });
  return (
    <>
      <hemisphereLight ref={fill} args={['#ffffff', '#b9b9c4', 0.55]} />
      <directionalLight ref={key} position={[-380, 900, 420]} intensity={2.1} castShadow shadow-mapSize={[2048, 2048]} shadow-bias={-0.0004} shadow-normalBias={0.6} shadow-radius={5} />
      <directionalLight ref={rim} position={[500, 380, -700]} intensity={0.7} color="#cfe0ff" />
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
    easing.damp3(st.comp, 1, 0.18, Math.min(dt, 0.05));
    ref.current?.scale.copy(st.comp);
  });
}

function Sockets({ r, light }: { r: ResolvedBuild; light: boolean }) {
  const ch = r.build.chassis;
  const all = useMemo(() => deriveConnectors(r.build.system), [r.build.system]);
  const H = ch.height - 1.2;
  return (
    <>
      {(['rear', 'front'] as const).map((face) => {
        const list = all.filter((c) => c.face === face);
        if (!list.length) return null;
        const h = Math.max(10, H - 5);
        const w = socketsNaturalWidth(list, Math.max(60, ch.width - ch.corner * 2 - 10));
        const tex = socketsTex(list, Math.round(w), Math.round(h), light);
        const x = face === 'front' ? ch.width / 2 - ch.corner - 14 - w / 2 : 0;
        return (
          <mesh key={face} position={[face === 'rear' ? x : x, H / 2, (face === 'rear' ? -1 : 1) * (ch.depth / 2 + 0.12)]} rotation-y={face === 'rear' ? Math.PI : 0} scale={[w, h, 1]}
            material={basicLit(tex)}>
            <planeGeometry args={[1, 1]} />
          </mesh>
        );
      })}
    </>
  );
}
function basicLit(tex: THREE.Texture): THREE.Material {
  return cachedBig(`sock:${tex.uuid}`, () => new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: 0.45, metalness: 0.2, polygonOffset: true, polygonOffsetFactor: -2, depthWrite: false }));
}

function ChassisBody({ r }: { r: ResolvedBuild }) {
  const ch = r.build.chassis;
  const group = useRef<THREE.Group>(null!);
  useSizeEase(group, ch.width, ch.height, ch.depth);
  const bodyH = ch.height - 1.2;
  const bodyGeo = useMemo(() => rrBox(ch.width, ch.depth, bodyH, ch.corner, 1.6, 3, 12), [ch.width, ch.depth, bodyH, ch.corner]);
  const faceGeo = useMemo(() => {
    const w = ch.width - 3, d = ch.depth - 3;
    const g = new THREE.ExtrudeGeometry(rrShape(w, d, Math.max(1, ch.corner - 1.5)), { depth: 0.6, bevelEnabled: true, bevelSize: 0.3, bevelThickness: 0.3, bevelOffset: -0.3, bevelSegments: 2, curveSegments: 12 });
    g.rotateX(-Math.PI / 2); g.translate(0, 0.3, 0);
    const pos = g.attributes.position, uv = g.attributes.uv as THREE.BufferAttribute;
    for (let i = 0; i < pos.count; i++) uv.setXY(i, (pos.getX(i) + ch.width / 2) / ch.width, 1 - (pos.getZ(i) + ch.depth / 2) / ch.depth);
    return g;
  }, [ch.width, ch.depth, ch.corner]);
  useEffect(() => () => faceGeo.dispose(), [faceGeo]);

  const bodyMat = useMemo(() => new THREE.MeshPhysicalMaterial({ color: ch.color }), []); // eslint-disable-line react-hooks/exhaustive-deps
  const faceMat = useMemo(() => new THREE.MeshPhysicalMaterial({ color: '#ffffff' }), []);
  const face = useMemo(() => createFaceTextures(), []);
  useEffect(() => () => { face.dispose(); bodyMat.dispose(); faceMat.dispose(); }, [face, bodyMat, faceMat]);
  useLayoutEffect(() => {
    const metal = ch.material === 'aluminum' || ch.material === 'steel';
    // moulded / powder-coated shells carry a fine grain; lacquered and bare-metal ones stay smooth
    const grain = ch.finish === 'gloss' ? 0 : metal ? (ch.finish === 'matte' ? 0.12 : 0.04) : ch.finish === 'matte' ? 0.3 : 0.14;
    bodyMat.setValues({ ...surfaceParams(ch.material, ch.finish), bumpMap: grain ? grainTex(0.14) : null, bumpScale: grain });
    bodyMat.needsUpdate = true;
  }, [bodyMat, ch.material, ch.finish]);
  useLayoutEffect(() => {
    faceMat.setValues({ ...surfaceParams(ch.faceMaterial, ch.faceFinish), map: face.map, bumpMap: face.bump, bumpScale: 0.7 });
    faceMat.needsUpdate = true;
  }, [faceMat, face, ch.faceMaterial, ch.faceFinish]);
  // redraw the faceplate canvas on the next animation frame after the relevant state changed
  const pending = useRef<{ ch: Chassis; e: Engraving[] } | null>(null);
  const engr = r.build.engravings;
  useLayoutEffect(() => { pending.current = { ch, e: engr }; }, [ch.width, ch.depth, ch.faceColor, ch.faceFinish, ch.skin, engr]); // eslint-disable-line react-hooks/exhaustive-deps
  useFrame((_, dt) => {
    if (pending.current) { face.draw(pending.current.ch, pending.current.e); pending.current = null; }
    easing.dampC(bodyMat.color, ch.color, 0.2, Math.min(dt, 0.05));
  });

  const cheekMat = ch.sideCheeks === 'wood'
    ? std(`cheek:wood:${ch.cheekColor}`, { map: woodTex(ch.cheekColor, '#2a1608'), roughness: 0.55 })
    : ch.sideCheeks === 'aluminum' ? std('cheek:alu', { color: '#c4c7cd', metalness: 1, roughness: 0.32 })
    : std(`cheek:${ch.cheekColor}`, { color: ch.cheekColor, roughness: 0.5 });
  const cheekGeo = rrBox(8, ch.depth + 6, ch.height + 2.5, 2.5, 1.2, 3);
  const fx = ch.width / 2 - Math.max(22, ch.corner + 12), fz = ch.depth / 2 - Math.max(22, ch.corner + 12);
  const lightBody = luminance(ch.color) > 0.45;
  const lightFace = luminance(ch.skin.pattern === 'none' ? ch.faceColor : ch.skin.colorA) > 0.45;
  const scr = Math.max(6.2, ch.corner * 0.62);
  return (
    <group ref={group}>
      <mesh geometry={bodyGeo} material={bodyMat} castShadow receiveShadow />
      <mesh geometry={faceGeo} material={faceMat} position-y={bodyH} receiveShadow
        onClick={(e) => { if (e.delta < 4) { e.stopPropagation(); if (!usePlay.getState().enabled) useBuilder.getState().select(null); } }}
        onPointerOver={() => useBuilder.getState().hover(null)} />
      {ch.sideCheeks !== 'none' && [-1, 1].map((s) => (
        <mesh key={s} geometry={cheekGeo} material={cheekMat} position={[s * (ch.width / 2 + 4), -1, 0]} castShadow receiveShadow />
      ))}
      {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => (
        <mesh key={`${sx}${sz}`} geometry={lathe('foot', [[0, 0], [7.6, 0], [9, 1], [9.4, FEET], [0, FEET]], 28)} material={std('foot', { color: '#0a0a0b', roughness: 0.92 })} position={[sx * fx, -FEET, sz * fz]} />
      ))}
      {/* base-plate seam: a hairline shadow gap around the shell */}
      {bodyH > 16 && <mesh geometry={rrBox(ch.width + 0.1, ch.depth + 0.1, 0.55, ch.corner, 0, 1, 12)} material={std('seam', { color: '#030304', roughness: 0.9 })} position-y={4.2} />}
      {/* faceplate fixing screws (hex socket heads) */}
      {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => (
        <group key={`s${sx}${sz}`} position={[sx * (ch.width / 2 - scr), bodyH + 1.2, sz * (ch.depth / 2 - scr)]}>
          <mesh geometry={lathe('screwhead', [[1.9, 0], [1.9, 0.3], [1.55, 0.55], [0, 0.55]], 20)} material={lightFace ? std('screw:steel', { color: '#b9bcc3', metalness: 1, roughness: 0.3 }) : std('screw:black', { color: '#3a3b40', metalness: 1, roughness: 0.38 })} receiveShadow />
          <mesh geometry={disc(0.85, 6)} material={std('screw:socket', { color: '#050506', roughness: 0.8 })} position-y={0.57} />
        </group>
      ))}
      <Sockets r={r} light={lightBody} />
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

function ModuleGroup({ rm, look, W, D, face }: { rm: ResolvedModule; look: Look; W: number; D: number; face: string }) {
  const id = rm.placed.id;
  const selected = useBuilder((s) => s.selectedModuleId === id);
  const hovered = useBuilder((s) => s.hoveredModuleId === id);
  const dragging = useBuilder((s) => s.dragging && s.selectedModuleId === id);
  const highlighted = useBuilder((s) => s.highlightModuleIds.includes(id));
  const play = usePlay((s) => s.enabled);
  const camera = useThree((s) => s.camera);
  const gl = useThree((s) => s.gl);
  const group = useRef<THREE.Group>(null!);
  const outline = useRef<THREE.Mesh>(null!);
  const fillRef = useRef<THREE.Mesh>(null!);
  const b = rm.bounds;
  const st = useRef({ pos: new THREE.Vector3(), init: false, bad: false, accent: new THREE.Color() }).current;
  st.pos.set(b.x - W / 2, dragging ? 2 : 0, b.y - D / 2);
  st.accent.set(look.accent);
  const lineMat = useMemo(() => new THREE.MeshBasicMaterial({ transparent: true, opacity: 0, depthWrite: false, toneMapped: false }), []);
  const fillMat = useMemo(() => new THREE.MeshBasicMaterial({ transparent: true, opacity: 0, depthWrite: false, toneMapped: false }), []);
  useEffect(() => () => { lineMat.dispose(); fillMat.dispose(); }, [lineMat, fillMat]);
  const sig = useMemo(() => `${rm.placed.rot}|${JSON.stringify(rm.layout.primitives)}`, [rm]);

  useFrame((s, d) => {
    const dt = Math.min(d, 0.05), g = group.current;
    if (!st.init) { g.position.copy(st.pos); st.init = true; }
    easing.damp3(g.position, st.pos, dragging ? 0.05 : 0.16, dt);
    if (dragging) touchShadows(0.5);
    let op = 0, fillOp = 0, col = COL.hover, grow = 1;
    if (dragging) { col = st.bad ? COL.bad : COL.ok; op = 1; fillOp = 0.16; }
    else if (highlighted) { col = COL.warn; op = 0.55 + 0.45 * Math.sin(s.clock.elapsedTime * 6); fillOp = 0.1; }
    else if (selected) { col = st.accent; op = 1; fillOp = 0.05; }
    else if (hovered) { op = 0.4; grow = 1; }
    if (play) { op = 0; fillOp = 0; }
    const k = 1 - Math.exp(-dt * 14);
    lineMat.opacity += (op - lineMat.opacity) * k;
    fillMat.opacity += (fillOp - fillMat.opacity) * k;
    lineMat.color.lerp(col, 1 - Math.exp(-dt * 18));
    fillMat.color.copy(lineMat.color);
    outline.current.visible = lineMat.opacity > 0.01;
    fillRef.current.visible = fillMat.opacity > 0.005;
    const target = selected || dragging ? 1 : 1.03;
    const sc = outline.current.scale.x + (target * grow - outline.current.scale.x) * k;
    outline.current.scale.set(sc, 1, sc);
  });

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
      return !!localRay.intersectPlane(stageHandles.plate, hit);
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
      const x = THREE.MathUtils.clamp(hit.x + rb.chassis.width / 2 + ds.offX, 0, Math.max(0, rb.chassis.width - bw));
      const y = THREE.MathUtils.clamp(hit.z + rb.chassis.depth / 2 + ds.offY, 0, Math.max(0, rb.chassis.depth - bh));
      st0.moveModule(id, x, y, true);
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
      {!play && (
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
        <Html position={[b.w / 2, 26, 0]} center zIndexRange={[20, 0]} style={{ pointerEvents: 'none' }}>
          <div style={{ font: `600 12px ${SANS}`, color: '#fff', background: 'rgba(20,20,24,0.82)', padding: '5px 10px', borderRadius: 999, whiteSpace: 'nowrap', boxShadow: '0 4px 14px rgba(0,0,0,0.25)', backdropFilter: 'blur(8px)', letterSpacing: '0.01em', transform: 'translateY(-6px)' }}>
            <span style={{ display: 'inline-block', width: 7, height: 7, borderRadius: 4, background: look.accent, marginRight: 7 }} />
            {rm.def.name}
          </div>
        </Html>
      )}
    </group>
  );
}

function Modules({ r }: { r: ResolvedBuild }) {
  const ch = r.build.chassis;
  const deck = useRef<THREE.Group>(null!);
  const dragging = useBuilder((s) => s.dragging);
  const sel = useBuilder((s) => s.selectedModuleId);
  const first = useRef(true);
  useFrame((_, dt) => {
    if (first.current) { deck.current.position.y = ch.height; first.current = false; }
    easing.damp(deck.current.position, 'y', ch.height, 0.18, Math.min(dt, 0.05));
  });
  stageHandles.plate.set(THREE.Object3D.DEFAULT_UP, -ch.height);
  const hover = useBuilder((s) => s.hoveredModuleId);
  const gl = useThree((s) => s.gl);
  const play = usePlay((s) => s.enabled);
  useEffect(() => { if (!dragging) gl.domElement.style.cursor = hover && !play ? 'grab' : ''; }, [hover, dragging, gl, play]);
  useEffect(() => { if (play) useBuilder.getState().hover(null); }, [play]);
  return (
    <group ref={deck}>
      {r.modules.map((rm) => {
        (rm as ResolvedModule & { __bad?: boolean }).__bad = dragging && sel === rm.placed.id && r.modules.some((o) => o !== rm && rectsOverlap(rm.bounds, o.bounds));
        return <ModuleGroup key={rm.placed.id} rm={rm} look={r.build.look} W={ch.width} D={ch.depth} face={ch.skin.pattern === 'none' ? ch.faceColor : ch.skin.colorA} />;
      })}
    </group>
  );
}

/* ------------------------------------------------------------------ */
/* Camera                                                               */
/* ------------------------------------------------------------------ */

function CameraRig({ r }: { r: ResolvedBuild }) {
  const ref = useRef<CameraControls>(null);
  const view = useBuilder((s) => s.view);
  const frameNonce = useBuilder((s) => s.frameNonce);
  const focusNonce = useBuilder((s) => s.focusNonce);
  const size = useThree((s) => s.size);
  const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  const ch = r.build.chassis;
  const latest = useRef(r);
  latest.current = r;
  const booted = useRef(false);

  const place = (az: number, polar: number, dist: number, ty: number, animate: boolean, tx = 0, tz = 0): void => {
    const c = ref.current;
    if (!c) return;
    const sp = Math.sin(polar);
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
    c.minPolarAngle = 0; c.maxPolarAngle = 86 * D2R;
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
    if (c) { const d = fitDist(ch.width, ch.height, ch.depth); c.minDistance = 60; c.maxDistance = d * 2.6; }
  }, [sizeKey, size.width, size.height]); // eslint-disable-line react-hooks/exhaustive-deps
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
    place(c.azimuthAngle, 40 * D2R, fitDist(b.w, 30, b.h, c.azimuthAngle, 40 * D2R, 0.62), cc.height, true, b.x + b.w / 2 - cc.width / 2, b.y + b.h / 2 - cc.depth / 2);
  }, [focusNonce]); // eslint-disable-line react-hooks/exhaustive-deps
  return <CameraControls ref={ref} makeDefault />;
}

/* ------------------------------------------------------------------ */
/* Scene + Stage                                                        */
/* ------------------------------------------------------------------ */

function Ground({ ch }: { ch: Chassis }) {
  const ref = useRef<THREE.Mesh>(null!);
  const mat = basic('ground', { map: groundShadowTex(), transparent: true, opacity: 0.5, depthWrite: false, toneMapped: false });
  const target = useRef(new THREE.Vector3()).current;
  target.set((ch.width + (ch.sideCheeks !== 'none' ? 16 : 0)) * 1.76, 1, ch.depth * 1.76);
  useFrame((_, dt) => {
    easing.damp3(ref.current.scale, target, 0.18, Math.min(dt, 0.05));
    mat.opacity = 0.85 - live.club * 0.45;
  });
  return <mesh ref={ref} geometry={FLAT} material={mat} position={[0, -FEET + 0.05, 6]} scale={[ch.width * 1.76, 1, ch.depth * 1.76]} renderOrder={-1} />;
}

function Scene() {
  const r = useResolved();
  const ch = r.build.chassis;
  const tilt = useRef<THREE.Group>(null!);
  useLayoutEffect(() => { stageHandles.body = tilt.current; return () => { stageHandles.body = null; }; }, []);
  useFrame((_, dt) => {
    easing.damp(tilt.current.rotation, 'x', ch.tilt * D2R, 0.2, Math.min(dt, 0.05));
    easing.damp(tilt.current.position, 'z', ch.depth / 2, 0.18, Math.min(dt, 0.05));
    easing.damp(tilt.current.children[0].position, 'z', -ch.depth / 2, 0.18, Math.min(dt, 0.05));
  });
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
  club: 'radial-gradient(ellipse 90% 80% at 50% 46%, #1d1d26 0%, #0b0b0f 55%, #040405 100%)',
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
