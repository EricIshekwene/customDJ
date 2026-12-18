/**
 * Engraving surfaces on the model (round 8): the text drawn on every surface (walls, sides, part faces; the top panel
 * is part of the faceplate canvas), the highlight of the surface under the pointer in placement mode, the handles
 * that move an engraving within its surface and across to a neighbouring one, and the right-click / long-press target.
 * Everything here lives in the body's own frame, so it follows tilt and feet.
 */
import { useFrame, useThree } from '@react-three/fiber';
import type { ThreeEvent } from '@react-three/fiber';
import { useEffect, useMemo, useRef, useState } from 'react';
import * as THREE from 'three';
import { ENGRAVING_MARGIN } from '../core/arrange';
import { sameSurface, surfaceFrame, surfaceId, surfaceInfo, surfaceOf } from '../core/defaults';
import type { SurfaceInfo } from '../core/defaults';
import { useBuilder } from '../core/store';
import { jogAngle, usePlay } from '../play/store';
import type { Build, Engraving, EngravingSurface, JogPrim, ResolvedBuild } from '../core/types';
import { useEngraveFocus } from '../ui/engraveFocus';
import { clientOnSurface, clientToSurface, sideOffset } from './drop';
import { D2R, FLAT, SANS, basic, disc, live, noseAt, ringFlat, rrBand, rrFlat, stageHandles, useStagePointer, wake } from './shared';
import type { StageContext } from './shared';
import { engravingDecalTex, neverBlack, skinBase } from './textures';
import { artEngravingWidth, artworkStatus, useArtwork } from '../core/artwork';
import { likenessPlan } from './Likeness';
import type { LikenessPlan } from './Likeness';

/** shared with the stage: a press or drag on the model that must not be read as a click on empty space */
export const gesture = { justDragged: 0, engravePress: 0, orbiting: 0 };

let measureCtx: CanvasRenderingContext2D | null | undefined;
/** Footprint of an engraving on its surface in millimetres (text extents plus a little air). */
export function engravingSize(e: Engraving): { w: number; h: number } {
  // round 11: a logo is its height (`size`) by that times the picture's ratio, plus the same air as text; a logo whose
  // picture is not on this device shows its name, so it measures as text
  if (e.art && artworkStatus(e.art) !== 'missing') return { w: Math.max(8, artEngravingWidth(e) + 4), h: Math.max(8, e.size + 4) };
  if (measureCtx === undefined) measureCtx = typeof document === 'undefined' ? null : document.createElement('canvas').getContext('2d');
  // measured at 10x so sub-pixel font sizes do not get rounded by the canvas
  const fpx = (e.size / 0.72) * (e.font === 'script' ? 1.25 : 1);
  const n = [...(e.text ?? '')].length;
  let w = n * fpx * 0.62;
  if (measureCtx) {
    const fam = e.font === 'mono' ? 'ui-monospace, Menlo, monospace' : e.font === 'serif' ? 'Georgia, serif' : e.font === 'script' ? 'cursive' : SANS;
    measureCtx.font = `${e.font === 'stencil' ? 800 : 600} ${fpx * 10}px ${fam}`;
    w = measureCtx.measureText(e.text ?? '').width / 10;
  }
  w += n * ((e.letterSpacing || 0) * fpx + (e.font === 'stencil' ? fpx * 0.12 : 0));
  // an engraving with no text yet still shows where it will go
  return { w: e.text ? Math.max(14, w + 5) : Math.max(48, fpx * 5), h: Math.max(8, fpx * 1.2 + 4) };
}

const bx = new THREE.Vector3(), by = new THREE.Vector3(), bz = new THREE.Vector3(), bo = new THREE.Vector3();
/** the matrix of a surface: local X runs along the surface's +x, local Z along its +y (down), local Y out of it; null when the surface is gone */
export function surfaceMatrix(build: Build, surface: EngravingSurface, out: THREE.Matrix4): boolean {
  let f: ReturnType<typeof surfaceFrame> = null;
  try { f = surfaceFrame(build, surface); } catch { f = null; }
  if (!f) return false;
  bo.fromArray(f.origin); bx.fromArray(f.u); bz.fromArray(f.v); by.fromArray(f.n);
  if (surface === 'left' || surface === 'right') bo.addScaledVector(by, sideOffset(build.chassis));
  out.makeBasis(bx, by, bz).setPosition(bo);
  return true;
}
/** the colour a surface is made of (what an engraving is cut into) */
function surfaceBase(build: Build, info: SurfaceInfo): string {
  const ch = build.chassis;
  if (info.kind === 'top') return skinBase(ch);
  if (info.kind === 'side' && ch.sideCheeks && ch.sideCheeks !== 'none') return ch.sideCheeks === 'aluminum' ? '#c4c7cd' : ch.cheekColor || '#3a2a1c';
  if (info.kind === 'part') {
    const m = build.modules.find((x) => x.id === info.part);
    const pc = m?.params?.platterColor;
    if (typeof pc === 'string' && /^#[0-9a-f]{3,6}$/i.test(pc)) return pc;
    const top = m?.params?.top;
    if (info.round) return m?.type === 'platter' || m?.params?.motorized || top === 'vinyl' || top === 'glass' || top === 'textured' ? '#101012' : '#b4b7bd';
    return skinBase(ch);
  }
  return neverBlack(ch.color);
}

/** a group that sits in a surface's frame (and, for a round part face, turns with the disc in Play) */
function SurfaceGroup({ build, surface, spin, children }: { build: Build; surface: EngravingSurface; spin?: { deck: number; r: number }; children: React.ReactNode }) {
  const g = useRef<THREE.Group>(null!);
  const inner = useRef<THREE.Group>(null!);
  const m = useMemo(() => new THREE.Matrix4(), []);
  const ok = surfaceMatrix(build, surface, m);
  useEffect(() => { if (!ok) return; g.current.matrix.copy(m); g.current.matrixWorldNeedsUpdate = true; wake(2); });
  useFrame(() => { if (spin && inner.current) inner.current.rotation.y = live.play ? -jogAngle(spin.deck) : 0; });
  if (!ok) return null;
  return (
    <group ref={g} matrixAutoUpdate={false}>
      {spin ? <group position={[spin.r, 0, spin.r]}><group ref={inner}><group position={[-spin.r, 0, -spin.r]}>{children}</group></group></group> : children}
    </group>
  );
}

/**
 * Round 12 (R6-3): how far (mm) text on the front wall is drawn out from the wall so it sits ON whatever stands in
 * front of the wall there: the round 11 rib panels (their faces 2.8 mm out), a framed plate, the lit strip or a nose.
 * `box` is the text's rectangle in the front wall's engraving frame (x from the left end, y down from the top).
 * The end-cap brackets are not lifted onto: core/spots keeps text off them (`likenessObstacles`).
 */
export function decalLift(build: Pick<Build, 'chassis'>, plan: Pick<LikenessPlan, 'ribs' | 'plates' | 'strip'>, surface: EngravingSurface, box: { x: number; y: number; w: number; h: number }): number {
  if (surface !== 'front') return 0;
  const W = build.chassis.width, H = build.chassis.height;
  // the box in the plan's frame: x from the body's centre, y up from the underside
  const x0 = box.x - W / 2, x1 = box.x + box.w - W / 2, y0 = H - (box.y + box.h), y1 = H - box.y;
  const hit = (q: { x0: number; x1: number; y0: number; y1: number }): boolean => Math.min(x1, q.x1) - Math.max(x0, q.x0) > 0.01 && Math.min(y1, q.y1) - Math.max(y0, q.y0) > 0.01;
  let lift = 0;
  for (let i = 0; i <= 4; i++) lift = Math.max(lift, noseAt(build.chassis, box.x + (box.w * i) / 4));
  if (plan.ribs.some(hit)) lift = Math.max(lift, 2.8 + 0.1);
  for (const q of plan.plates) if (hit(q)) lift = Math.max(lift, q.z + 1.6 + 0.1);
  const st = plan.strip;
  if (st && hit({ x0: st.x0, x1: st.x1, y0: st.y - 1.1, y1: st.y + 1.1 })) lift = Math.max(lift, st.z + 0.7 + 0.1);
  return lift;
}

/**
 * Round 12: how far above a wheel's `lift` (core/defaults: the jog's `height`) its top is drawn (three/Prims.tsx): the
 * wheel stands on a 1.2 mm base, a motorized platter is at least 22 mm tall, and the top sits 0.14 mm up (the record
 * 0.16 mm, a record on a slipmat 2.4 mm). Text on the wheel sits just above that, or the top would hide it.
 */
export function wheelTopLift(jog: Pick<JogPrim, 'height' | 'top' | 'slipmat' | 'motorized'> | null | undefined): number {
  if (!jog) return 0;
  const vinyl = jog.top === 'vinyl';
  const onSlip = vinyl && typeof jog.slipmat === 'string' && /^#[0-9a-f]{3,8}$/i.test(jog.slipmat);
  // round 13: the 1.2 mm base and a motorized platter's height are already in the surface's lift (core/defaults
  // jogTopHeight); only what lies on the top is added here
  return (onSlip ? 1.0 + 0.14 + 1.25 : vinyl ? 0.16 : 0.14) + 0.08;
}

/** the text of one engraving on a wall, a side or a part face */
function Decal({ e, base, lift = 0 }: { e: Engraving; base: string; lift?: number }) {
  // a logo: renders again once its picture has loaded (or is found missing), then never again for it
  const art = useArtwork(e.art);
  const artState = e.art ? `${artworkStatus(e.art)}:${art ? art.w / art.h : 0}` : '';
  const { w, h } = useMemo(() => engravingSize(e), [e.text, e.size, e.font, e.letterSpacing, e.art, artState]); // eslint-disable-line react-hooks/exhaustive-deps
  const tex = engravingDecalTex(e, base, w + 4, h + 4);
  // deep cut and etched text is matte; paint and inlay keep a little sheen. Lit like the rest of the body, the same
  // in light and dark mode (round 12: no glow of its own)
  const paint = e.style === 'printed' || e.style === 'inlay';
  const mat = useMemo(() => new THREE.MeshStandardMaterial({ map: tex, transparent: true, depthWrite: false, roughness: paint ? 0.5 : 0.92, metalness: 0, polygonOffset: true, polygonOffsetFactor: -3 }), [tex, paint]);
  useEffect(() => () => mat.dispose(), [mat]);
  return <mesh geometry={FLAT} material={mat} position={[e.x, 0.12 + lift, e.y]} rotation-y={-e.rot * D2R} scale={[w + 4, 1, h + 4]} renderOrder={2} userData={{ ns: 1 }} />;
}

/* ---------------- the handle: outline, hit area and drag ---------------- */

function Handle({ e, info, accent }: { e: Engraving; info: SurfaceInfo; accent: string }) {
  useArtwork(e.art); // a logo's outline takes the picture's shape once it has loaded
  const focused = useEngraveFocus((s) => s.id === e.id);
  const gl = useThree((s) => s.gl);
  const [hover, setHover] = useState(false);
  const [moving, setMoving] = useState(false);
  const { w, h } = useMemo(() => engravingSize(e), [e.text, e.size, e.font, e.letterSpacing, e.art, artworkStatus(e.art)]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => { gl.domElement.style.cursor = ''; }, [gl]);
  const lineMat = basic(`engr:line:${accent}`, { color: accent, transparent: true, opacity: 1, depthWrite: false, depthTest: false, toneMapped: false });
  const softMat = basic('engr:hover', { color: '#ffffff', transparent: true, opacity: 0.55, depthWrite: false, depthTest: false, toneMapped: false });
  const fillMat = basic(`engr:fill:${accent}`, { color: accent, transparent: true, opacity: 0.1, depthWrite: false, depthTest: false, toneMapped: false });

  const onDown = (ev: ThreeEvent<PointerEvent>): void => {
    if (ev.button !== 0) return;
    ev.stopPropagation();
    const el = gl.domElement;
    const pid = ev.pointerId, sx = ev.clientX, sy = ev.clientY;
    gesture.engravePress = performance.now();
    useEngraveFocus.getState().set(e.id);
    if (stageHandles.controls) stageHandles.controls.enabled = false;
    try { el.setPointerCapture(pid); } catch { /* pointer already gone */ }
    let active = false, offX = 0, offY = 0;
    const move = (pe: PointerEvent): void => {
      if (pe.pointerId !== pid) return;
      const st = useBuilder.getState();
      const cur = st.build.engravings.find((x) => x.id === e.id);
      if (!cur) return;
      const on = surfaceOf(cur);
      if (!active) {
        if (Math.hypot(pe.clientX - sx, pe.clientY - sy) <= 3) return;
        const p0 = clientOnSurface(sx, sy, on);
        if (!p0) return;
        active = true;
        offX = cur.x - p0.x; offY = cur.y - p0.y;
        st.beginGesture();
        setMoving(true);
        el.style.cursor = 'grabbing';
      }
      // over the edge onto a neighbouring body surface (or off a part face back onto the panel): the engraving goes there
      const over = clientToSurface(pe.clientX, pe.clientY, { body: true });
      const onPart = typeof on === 'object';
      const leftPart = onPart && !clientInside(pe.clientX, pe.clientY, on);
      if (over && !sameSurface(over.surface, on) && (!onPart || leftPart)) {
        st.updateEngraving(e.id, { surface: over.surface, x: Math.round(over.x * 2) / 2, y: Math.round(over.y * 2) / 2 }, true);
        offX = 0; offY = 0;
        return;
      }
      const p = clientOnSurface(pe.clientX, pe.clientY, on);
      if (!p) return;
      let x = p.x + offX, y = p.y + offY;
      if (on === 'top') {
        // keep the whole text on the faceplate
        const { width, depth } = st.build.chassis;
        const s = engravingSize(cur);
        const a = cur.rot * D2R, c = Math.abs(Math.cos(a)), sn = Math.abs(Math.sin(a));
        const hw = Math.min((s.w * c + s.h * sn) / 2 + ENGRAVING_MARGIN, width / 2);
        const hh = Math.min((s.w * sn + s.h * c) / 2 + ENGRAVING_MARGIN, depth / 2);
        x = THREE.MathUtils.clamp(x, hw, width - hw); y = THREE.MathUtils.clamp(y, hh, depth - hh);
      }
      st.updateEngraving(e.id, { x: Math.round(x * 2) / 2, y: Math.round(y * 2) / 2 }, true);
    };
    const up = (pe: Event): void => {
      if (pe.type !== 'blur' && (pe as PointerEvent).pointerId !== pid) return;
      window.removeEventListener('pointermove', move);
      window.removeEventListener('pointerup', up);
      window.removeEventListener('pointercancel', up);
      window.removeEventListener('blur', up);
      try { if (el.hasPointerCapture(pid)) el.releasePointerCapture(pid); } catch { /* already released */ }
      if (stageHandles.controls) stageHandles.controls.enabled = true;
      if (active) { useBuilder.getState().endGesture(); gesture.justDragged = performance.now(); setMoving(false); el.style.cursor = ''; }
    };
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', up);
    window.addEventListener('pointercancel', up);
    window.addEventListener('blur', up);
  };
  const show = focused || hover || moving;
  void info;
  return (
    <group position={[e.x, 0, e.y]} rotation-y={-e.rot * D2R}>
      {show && <mesh geometry={rrBand(w + 5, h + 5, 2.6, focused || moving ? 0.8 : 0.5)} material={focused || moving ? lineMat : softMat} position-y={0.3} renderOrder={5} userData={{ ns: 1 }} />}
      {(focused || moving) && <mesh geometry={rrFlat(w + 5, h + 5, 2.6)} material={fillMat} position-y={0.26} renderOrder={4} userData={{ ns: 1 }} />}
      <mesh visible={false} position-y={6} scale={[w + 14, 12, h + 14]}
        onPointerDown={onDown}
        onClick={(ev) => { ev.stopPropagation(); }}
        onPointerOver={(ev) => { ev.stopPropagation(); setHover(true); gl.domElement.style.cursor = 'grab'; }}
        onPointerOut={() => { setHover(false); gl.domElement.style.cursor = ''; }}>
        <boxGeometry args={[1, 1, 1]} />
      </mesh>
    </group>
  );
}
/** true while the pointer is still over that part's face */
function clientInside(cx: number, cy: number, surface: EngravingSurface): boolean {
  const info = surfaceInfo(useBuilder.getState().build, surface);
  const p = info && clientOnSurface(cx, cy, surface);
  if (!info || !p) return false;
  return info.round ? Math.hypot(p.x - info.w / 2, p.y - info.h / 2) <= info.w / 2 : p.x >= 0 && p.x <= info.w && p.y >= 0 && p.y <= info.h;
}

/* ---------------- placement: the whole surface under the pointer lights up ---------------- */

const CALM = '#9fd0ff';
function Highlight({ info }: { info: SurfaceInfo }) {
  const fill = basic('surf:fill', { color: CALM, transparent: true, opacity: 0.16, depthWrite: false, depthTest: false, toneMapped: false, side: THREE.DoubleSide });
  const line = basic('surf:line', { color: '#d6ebff', transparent: true, opacity: 0.95, depthWrite: false, depthTest: false, toneMapped: false, side: THREE.DoubleSide });
  const t = Math.max(1.2, Math.min(info.w, info.h) * 0.012);
  if (info.round) {
    const r = info.w / 2;
    return (
      <group position={[r, 0.4, r]}>
        <mesh geometry={disc(r, 64)} material={fill} renderOrder={7} userData={{ ns: 1 }} />
        <mesh geometry={ringFlat(r - t, r, 96)} material={line} renderOrder={8} userData={{ ns: 1 }} />
      </group>
    );
  }
  const rad = Math.min(6, info.w / 4, info.h / 4);
  return (
    <group position={[info.w / 2, 0.4, info.h / 2]}>
      <mesh geometry={rrFlat(info.w, info.h, rad)} material={fill} renderOrder={7} userData={{ ns: 1 }} />
      <mesh geometry={rrBand(info.w, info.h, rad, t)} material={line} renderOrder={8} userData={{ ns: 1 }} />
    </group>
  );
}

export function SurfaceLayer({ r }: { r: ResolvedBuild }) {
  const build = r.build;
  // the likeness details standing in front of the walls (ribs, plates, the lit strip): front text is drawn on them
  const plan = useMemo(() => { try { return likenessPlan(r); } catch { return null; } }, [r]);
  const liftOf = (e: Engraving, info: SurfaceInfo): number => {
    if (info.kind === 'part' && info.round) return wheelTopLift(r.primitives.find((p) => p.moduleId === info.part && p.prim.kind === 'jog')?.prim as JogPrim | undefined);
    if (!plan || info.id !== 'front') return 0;
    const { w, h } = engravingSize(e);
    return decalLift(build, plan, 'front', { x: e.x - w / 2, y: e.y - h / 2, w, h });
  };
  const editing = useBuilder((s) => s.step === 'engrave');
  const play = usePlay((s) => s.enabled);
  const hover = useStagePointer((s) => s.hoverSurface);
  const hoverInfo = useMemo(() => { try { return hover ? surfaceInfo(build, surfaceOf({ surface: hover })) : null; } catch { return null; } }, [hover, build]);
  // one group per surface that carries something
  const groups = new Map<string, { info: SurfaceInfo; list: Engraving[] }>();
  for (const e of build.engravings ?? []) {
    let info: SurfaceInfo | null = null;
    try { info = surfaceInfo(build, surfaceOf(e)); } catch { info = null; }
    if (!info) continue;
    const g = groups.get(info.id) ?? { info, list: [] };
    g.list.push(e);
    groups.set(info.id, g);
  }
  const spinOf = (info: SurfaceInfo): { deck: number; r: number } | undefined => {
    if (!info.round || !info.part) return undefined;
    return { deck: build.modules.find((m) => m.id === info.part)?.deck ?? 1, r: info.w / 2 };
  };
  return (
    <>
      {[...groups.values()].map(({ info, list }) => (
        <SurfaceGroup key={info.id} build={build} surface={info.surface} spin={spinOf(info)}>
          {info.id !== 'top' && list.map((e) => <Decal key={e.id} e={e} base={surfaceBase(build, info)} lift={liftOf(e, info)} />)}
          {editing && !play && list.map((e) => <Handle key={`h${e.id}`} e={e} info={info} accent={build.look.accent} />)}
        </SurfaceGroup>
      ))}
      {hoverInfo && !play && (
        <SurfaceGroup key={`hl${hoverInfo.id}`} build={build} surface={hoverInfo.surface} spin={undefined}>
          <Highlight info={hoverInfo} />
        </SurfaceGroup>
      )}
    </>
  );
}

/* ---------------- right-click and long-press ---------------- */

/** hit boxes of the parts on the model, by part id (the stage registers them) */
export const partHits = new Map<string, THREE.Object3D>();
const ray = new THREE.Raycaster();
const ndc = new THREE.Vector2();

/** what lies under a client position: an engraving, a part, or the body (with the surface point); null off the model */
export function targetAt(cx: number, cy: number, resolved: ResolvedBuild | null): Omit<StageContext, 'clientX' | 'clientY'> | null {
  const build = useBuilder.getState().build;
  const s = clientToSurface(cx, cy);
  // an engraving under the pointer (its footprint on that surface)
  if (s) {
    for (const e of build.engravings ?? []) {
      if (surfaceId(surfaceOf(e)) !== s.id) continue;
      const size = engravingSize(e), a = -e.rot * D2R;
      const dx = s.x - e.x, dy = s.y - e.y;
      const lx = dx * Math.cos(a) - dy * Math.sin(a), ly = dx * Math.sin(a) + dy * Math.cos(a);
      if (Math.abs(lx) <= size.w / 2 + 2 && Math.abs(ly) <= size.h / 2 + 2) return { kind: 'engraving', id: e.id, surface: s.surface, x: s.x, y: s.y };
    }
  }
  // a part: its hit box on the model first (parts stand above the plate), then its footprint
  const el = stageHandles.canvas, camera = stageHandles.controls?.camera;
  let partId: string | undefined;
  if (el && camera && partHits.size) {
    const rect = el.getBoundingClientRect();
    ndc.set(((cx - rect.left) / rect.width) * 2 - 1, -((cy - rect.top) / rect.height) * 2 + 1);
    ray.setFromCamera(ndc, camera);
    const hits = ray.intersectObjects([...partHits.values()], false);
    partId = hits[0]?.object.userData.partId as string | undefined;
  }
  if (!partId && s && resolved) {
    const face = s.id === 'front' || s.id === 'rear' ? s.id : s.id === 'top' || s.id.startsWith('part:') ? 'top' : null;
    let px = s.x, py = s.y;
    if (s.id.startsWith('part:')) { const i = surfaceInfo(build, s.surface); px += i?.x0 ?? 0; py += i?.y0 ?? 0; }
    if (s.id === 'rear') px = build.chassis.width - px; // wall parts count x from the DJ's left on both walls
    let area = Infinity;
    if (face) for (const m of resolved.modules) {
      if (((m as { face?: string }).face ?? 'top') !== face) continue;
      const b = m.bounds;
      if (px >= b.x && px <= b.x + b.w && py >= b.y && py <= b.y + b.h && b.w * b.h < area) { area = b.w * b.h; partId = m.placed.id; }
    }
  }
  if (partId) return { kind: 'part', id: partId, surface: s?.surface, x: s?.x ?? 0, y: s?.y ?? 0 };
  if (!s) return null;
  return { kind: 'body', surface: s.surface, x: s.x, y: s.y };
}

/**
 * Right-click on the model, or a still 500 ms press with a finger: sets `useStagePointer.context` (the UI shows the
 * menu and clears it). The browser's own menu is stopped over the canvas only. Never fires after a drag or an orbit.
 */
export function ContextPointer({ resolved }: { resolved: React.RefObject<ResolvedBuild | null> }) {
  const gl = useThree((s) => s.gl);
  useEffect(() => {
    const el = gl.domElement;
    stageHandles.canvas = el;
    const fire = (cx: number, cy: number): boolean => {
      if (usePlay.getState().enabled) return false;
      const t = targetAt(cx, cy, resolved.current);
      if (!t) return false;
      useStagePointer.getState().setContext({ ...t, clientX: cx, clientY: cy });
      return true;
    };
    let right: { x: number; y: number; moved: boolean; id: number } | null = null;
    let menuAt: { x: number; y: number } | null = null;
    let press: { x: number; y: number; id: number; timer: ReturnType<typeof setTimeout> } | null = null;
    const pointers = new Set<number>();
    const cancelPress = (): void => { if (press) { clearTimeout(press.timer); press = null; } };
    const down = (e: PointerEvent): void => {
      pointers.add(e.pointerId);
      if (e.pointerType === 'mouse') {
        if (e.button === 2) { right = { x: e.clientX, y: e.clientY, moved: false, id: e.pointerId }; menuAt = null; }
        return;
      }
      cancelPress();
      if (pointers.size > 1) return; // a pinch, not a press
      const x = e.clientX, y = e.clientY, id = e.pointerId;
      press = { x, y, id, timer: setTimeout(() => {
        press = null;
        if (performance.now() - gesture.justDragged < 300 || useBuilder.getState().dragging) return;
        if (fire(x, y)) { gesture.justDragged = performance.now(); try { navigator.vibrate?.(8); } catch { /* no haptics */ } }
      }, 500) };
    };
    const move = (e: PointerEvent): void => {
      if (right && e.pointerId === right.id && Math.hypot(e.clientX - right.x, e.clientY - right.y) > 5) right.moved = true;
      if (press && e.pointerId === press.id && Math.hypot(e.clientX - press.x, e.clientY - press.y) > 8) cancelPress();
    };
    const up = (e: PointerEvent): void => {
      pointers.delete(e.pointerId);
      if (press && e.pointerId === press.id) cancelPress();
      if (right && e.pointerId === right.id) {
        // some systems send `contextmenu` on press, some on release: the menu opens once the button is up and the pointer has not travelled
        const r = right; right = null;
        if (!r.moved && e.type === 'pointerup') { if (menuAt) { menuAt = null; fire(r.x, r.y); } else { menuAt = { x: r.x, y: r.y }; setTimeout(() => { menuAt = null; }, 80); } }
      }
    };
    const menu = (e: MouseEvent): void => {
      e.preventDefault(); // never the browser's own menu over the model
      if (right) { if (!right.moved) menuAt = { x: right.x, y: right.y }; return; } // button still down: decided on release
      if (menuAt) { fire(menuAt.x, menuAt.y); menuAt = null; }
    };
    el.addEventListener('pointerdown', down, { passive: true });
    window.addEventListener('pointermove', move, { passive: true });
    window.addEventListener('pointerup', up, { passive: true });
    window.addEventListener('pointercancel', up, { passive: true });
    el.addEventListener('contextmenu', menu);
    return () => {
      cancelPress();
      el.removeEventListener('pointerdown', down);
      window.removeEventListener('pointermove', move);
      window.removeEventListener('pointerup', up);
      window.removeEventListener('pointercancel', up);
      el.removeEventListener('contextmenu', menu);
      if (stageHandles.canvas === el) stageHandles.canvas = null;
    };
  }, [gl, resolved]);
  return null;
}
