/** Lofted fader caps and slot, the turntable parts (record platter, tonearm) and the XY pad. Same conventions as Prims: y = 0 is the plate, mm. */
import { useFrame } from '@react-three/fiber';
import { easing } from 'maath';
import { useEffect, useMemo, useRef } from 'react';
import * as THREE from 'three';
import { useBuilder } from '../core/store';
import { jogAngle } from '../play/store';
import type { FaderPrim, JogPrim, Look, ResolvedPrimitive, TonearmPrim, XYPadPrim } from '../core/types';
import { BOX, D2R, FLAT, cached, cachedBig, canvasTex, dimEnv, disc, lathe, live, makeCanvas, rng, rrBox, std, useLed, wake } from './shared';
import { brushedTex, grainTex, knurlTex, recordGrooveTex, recordLabelTex, screenTex } from './textures';

const NS = { ns: 1 };
const HALF = Math.PI / 2;

/* shared materials (same cache keys as Prims, so both files draw with the same instances) */
const darkPlastic = (): THREE.Material => cached('mat:darkplastic', () => dimEnv(new THREE.MeshStandardMaterial({ color: '#0b0b0d', roughness: 0.55 }), 0.4));
const chrome = (): THREE.Material => std('chrome', { color: '#dfe2e8', metalness: 1, roughness: 0.16 });
const alu = (): THREE.Material => std('alu', { color: '#c9ccd2', metalness: 1, roughness: 0.52, roughnessMap: brushedTex(), bumpMap: brushedTex(), bumpScale: 0.25 });
const rubber = (): THREE.Material => std('rubber', { color: '#0d0d0f', roughness: 0.96 });
const blackMetal = (): THREE.Material => std('blackmetal', { color: '#17171a', metalness: 0.7, roughness: 0.42 });
const inkWhite = (): THREE.Material => std('white:2s', { color: '#f4f4f6', roughness: 0.5, side: THREE.DoubleSide });

/* ------------------------------------------------------------------ */
/* Fader caps: lofted rounded-rectangle sections, dished top            */
/* ------------------------------------------------------------------ */

interface Sec { y: number; w: number; l: number; r: number }
interface CapSpec { secs: Sec[]; dish: number; line: number; lineFrom: number }
/** w = across the slot (x), l = along the travel (z) */
const CAPS: Record<FaderPrim['cap'], CapSpec> = {
  // channel fader: flange, waist, flared finger rest with a shallow dish
  line: { dish: 0.85, line: 0.9, lineFrom: 3, secs: [{ y: 0, w: 11, l: 22, r: 1.6 }, { y: 1, w: 11, l: 22, r: 1.6 }, { y: 1.7, w: 10.2, l: 20.6, r: 1.5 }, { y: 4.2, w: 8.9, l: 16.2, r: 1.4 }, { y: 6, w: 8.7, l: 15.4, r: 1.4 }, { y: 8.6, w: 9.6, l: 18.6, r: 1.6 }, { y: 10.1, w: 10.3, l: 20.2, r: 1.9 }, { y: 10.75, w: 10.1, l: 20, r: 1.9 }, { y: 11, w: 9.5, l: 19.3, r: 1.7 }] },
  // pitch fader: slim along the travel, low, with a full-width index line
  tempo: { dish: 0.3, line: 1, lineFrom: 0.9, secs: [{ y: 0, w: 16, l: 9.4, r: 1.3 }, { y: 0.8, w: 16, l: 9.4, r: 1.3 }, { y: 1.4, w: 15.2, l: 8.4, r: 1.2 }, { y: 5.4, w: 14.4, l: 6.4, r: 1.1 }, { y: 7, w: 14.4, l: 6.6, r: 1.1 }, { y: 7.7, w: 14.1, l: 6.3, r: 1.1 }, { y: 8, w: 13.4, l: 5.6, r: 1 }] },
  // crossfader: low and wide, sloped faces (the grip ridges are separate meshes)
  cross: { dish: 0.12, line: 0, lineFrom: 0, secs: [{ y: 0, w: 14, l: 21, r: 1.8 }, { y: 1, w: 14, l: 21, r: 1.8 }, { y: 1.7, w: 13.2, l: 19.6, r: 1.7 }, { y: 7.2, w: 12.4, l: 9, r: 1.5 }, { y: 8.4, w: 12.2, l: 8, r: 1.5 }, { y: 9, w: 11.4, l: 7, r: 1.3 }] },
  // battle cap: chunky, deep dish
  fat: { dish: 1.3, line: 1.1, lineFrom: 3.4, secs: [{ y: 0, w: 15.6, l: 23, r: 2.4 }, { y: 1.2, w: 15.6, l: 23, r: 2.4 }, { y: 2, w: 14.6, l: 21.4, r: 2.2 }, { y: 5, w: 12.8, l: 16.4, r: 2 }, { y: 7, w: 12.6, l: 15.8, r: 2 }, { y: 9.8, w: 13.8, l: 19.4, r: 2.3 }, { y: 11.2, w: 14.4, l: 20.6, r: 2.5 }, { y: 11.75, w: 14.2, l: 20.4, r: 2.5 }, { y: 12, w: 13.4, l: 19.6, r: 2.2 }] },
  slim: { dish: 0.5, line: 0.7, lineFrom: 2.6, secs: [{ y: 0, w: 7, l: 18, r: 1.2 }, { y: 0.9, w: 7, l: 18, r: 1.2 }, { y: 1.5, w: 6.4, l: 16.8, r: 1.1 }, { y: 4, w: 5.5, l: 12.8, r: 1 }, { y: 5.6, w: 5.4, l: 12.4, r: 1 }, { y: 8.4, w: 6.1, l: 15, r: 1.2 }, { y: 9.6, w: 6.5, l: 16, r: 1.3 }, { y: 10, w: 5.9, l: 15.3, r: 1.1 }] },
};
const CORNER = 4;
const DISH = [0.8, 0.52, 0.24];

function ringXZ(w: number, l: number, r: number): Array<[number, number]> {
  const rr = Math.max(0.05, Math.min(r, w / 2 - 0.01, l / 2 - 0.01));
  const cx = w / 2 - rr, cz = l / 2 - rr;
  // starts and ends in the middle of the +x face, so the UV seam sits on a flat side
  const pts: Array<[number, number]> = [[w / 2, 0]];
  const corners: Array<[number, number, number]> = [[cx, cz, 0], [-cx, cz, HALF], [-cx, -cz, Math.PI], [cx, -cz, Math.PI * 1.5]];
  for (const [x, z, a0] of corners) for (let i = 0; i <= CORNER; i++) { const a = a0 + (i / CORNER) * HALF; pts.push([x + Math.cos(a) * rr, z + Math.sin(a) * rr]); }
  pts.push([w / 2, 0]);
  return pts;
}

export interface FaderCap { body: THREE.BufferGeometry; line: THREE.BufferGeometry | null; h: number; topW: number; /** footprint of the cap's base: across the slot (x) and along the travel (z), mm */ w: number; l: number }
export function faderCap(kind: FaderPrim['cap']): FaderCap {
  const spec = CAPS[kind] ?? CAPS.line;
  const top = spec.secs[spec.secs.length - 1];
  const body = cached(`fcap2:${kind}`, () => {
    const rings: Array<{ y: number; pts: Array<[number, number]> }> = spec.secs.map((s) => ({ y: s.y, pts: ringXZ(s.w, s.l, s.r) }));
    for (const s of DISH) rings.push({ y: top.y - spec.dish * (1 - s * s), pts: ringXZ(top.w * s, top.l * s, top.r * s) });
    const P = rings[0].pts.length;
    const pos: number[] = [], uv: number[] = [], idx: number[] = [];
    const u: number[] = [0];
    for (let j = 1; j < P; j++) u.push(u[j - 1] + Math.hypot(rings[0].pts[j][0] - rings[0].pts[j - 1][0], rings[0].pts[j][1] - rings[0].pts[j - 1][1]));
    let v = 0;
    rings.forEach((rg, k) => {
      if (k) v += Math.hypot(rg.y - rings[k - 1].y, rg.pts[0][0] - rings[k - 1].pts[0][0]);
      rg.pts.forEach(([x, z], j) => { pos.push(x, rg.y, z); uv.push(u[j], v); });
    });
    for (let k = 0; k < rings.length - 1; k++) for (let j = 0; j < P - 1; j++) {
      const a = k * P + j, b = a + P;
      idx.push(a, b, a + 1, b, b + 1, a + 1);
    }
    const c = pos.length / 3, last = (rings.length - 1) * P;
    pos.push(0, top.y - spec.dish, 0); uv.push(u[P - 1] / 2, v + top.w * 0.12);
    for (let j = 0; j < P - 1; j++) idx.push(last + j, c, last + j + 1);
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    g.setIndex(idx);
    g.computeVertexNormals();
    return g;
  });
  const line = spec.line ? cached(`fcapline:${kind}`, () => {
    // an inlaid index line: up one side, across the dished top, down the other side
    const half: Array<[number, number]> = [];
    for (const s of spec.secs) if (s.y >= spec.lineFrom) half.push([s.w / 2 + 0.05, s.y + (s === top ? 0.05 : 0)]);
    for (const s of DISH) half.push([(top.w * s) / 2, top.y - spec.dish * (1 - s * s) + 0.05]);
    const pl: Array<[number, number]> = [...half.map(([x, y]) => [-x, y] as [number, number]), [0, top.y - spec.dish + 0.05], ...half.reverse()];
    const pos: number[] = [], z = spec.line / 2;
    for (let i = 0; i < pl.length - 1; i++) {
      const [x0, y0] = pl[i], [x1, y1] = pl[i + 1];
      pos.push(x0, y0, -z, x0, y0, z, x1, y1, z, x0, y0, -z, x1, y1, z, x1, y1, -z);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.computeVertexNormals();
    return g;
  }) : null;
  return { body, line, h: top.y, topW: top.w, w: spec.secs[0].w, l: spec.secs[0].l };
}
/** round 13: the small cap of a mini fader (pocket mixers, BODY.md section 22): about 6 mm across the slot, 8 mm along it, 6 mm tall */
export const MINI_CAP = { w: 6, l: 8, h: 6 } as const;
/** scale that turns a full-size cap of this kind into the mini cap (x across the slot, y up, z along the travel) */
export function miniCapScale(fc: Pick<FaderCap, 'w' | 'l' | 'h'>): [number, number, number] {
  return [MINI_CAP.w / fc.w, MINI_CAP.h / fc.h, MINI_CAP.l / fc.l];
}

function sealTex(): THREE.CanvasTexture {
  return cached('tex:dustseal', () => {
    const [c, ctx] = makeCanvas(64, 64);
    // two rubber lips that meet in the middle of the slot, fine moulding lines across them
    const g = ctx.createLinearGradient(0, 0, 64, 0);
    g.addColorStop(0, '#060607'); g.addColorStop(0.16, '#2b2b30'); g.addColorStop(0.42, '#17171a'); g.addColorStop(0.47, '#000000'); g.addColorStop(0.53, '#000000'); g.addColorStop(0.58, '#17171a'); g.addColorStop(0.84, '#2b2b30'); g.addColorStop(1, '#060607');
    ctx.fillStyle = g; ctx.fillRect(0, 0, 64, 64);
    const r = rng(5);
    for (let y = 0; y < 64; y += 2) { ctx.fillStyle = `rgba(0,0,0,${0.1 + r() * 0.3})`; ctx.fillRect(0, y, 64, 1); }
    const t = canvasTex(c, true, true);
    t.repeat.set(1, 10);
    return t;
  });
}
function slotFrame(len: number, w = 6.2): THREE.BufferGeometry {
  return cached(`slotframe:${Math.round(len * 10)}:${Math.round(w * 10)}`, () => {
    const t = w < 6 ? 0.95 : 1.25;
    const rr = (s: THREE.Path, ww: number, dd: number, rad: number): void => {
      const x = -ww / 2, y = -dd / 2;
      s.moveTo(x + rad, y); s.lineTo(x + ww - rad, y); s.absarc(x + ww - rad, y + rad, rad, -HALF, 0, false);
      s.lineTo(x + ww, y + dd - rad); s.absarc(x + ww - rad, y + dd - rad, rad, 0, HALF, false);
      s.lineTo(x + rad, y + dd); s.absarc(x + rad, y + dd - rad, rad, HALF, Math.PI, false);
      s.lineTo(x, y + rad); s.absarc(x + rad, y + rad, rad, Math.PI, Math.PI * 1.5, false);
    };
    const sh = new THREE.Shape();
    rr(sh, w, len + 2.6, Math.min(3, w / 2 - 0.05));
    const hole = new THREE.Path();
    rr(hole, w - 2 * t, len + 2.6 - 2 * t, Math.min(1.8, w / 2 - t - 0.05));
    sh.holes.push(hole);
    const g = new THREE.ExtrudeGeometry(sh, { depth: 0.25, bevelEnabled: true, bevelThickness: 0.2, bevelSize: 0.2, bevelOffset: -0.2, bevelSegments: 1, curveSegments: 3 });
    g.rotateX(-HALF);
    return g;
  });
}
/** the slot the lever travels in: a low satin escutcheon, a dark recess and the rubber dust seal. Local z = travel.
 *  round 13: `mini` = the slim slot of a pocket fader (4.4 mm escutcheon, 2.5 mm seal) */
export function FaderSlot({ len, mini = false }: { len: number; mini?: boolean }) {
  return (
    <>
      <mesh geometry={slotFrame(len, mini ? 4.4 : 6.2)} material={std('slotframe', { color: '#2c2d32', metalness: 0.85, roughness: 0.36 })} position-y={0.07} userData={NS} />
      <mesh geometry={FLAT} material={cached('mat:dustseal', () => new THREE.MeshStandardMaterial({ map: sealTex(), roughness: 0.92 }))} position-y={0.24} scale={[mini ? 2.5 : 3.75, 1, len + 0.1]} userData={NS} />
    </>
  );
}
/** grip ridges of the crossfader cap: a tall centre ridge with the index line, two low ones on the slopes */
export function CrossRidges({ mat }: { mat: THREE.Material }) {
  return (
    <>
      <mesh geometry={rrBox(10.6, 2, 1.5, 0.7, 0.5, 2, 3)} material={mat} position-y={8.8} />
      <mesh geometry={BOX} material={inkWhite()} position-y={10.31} scale={[9, 0.08, 0.55]} userData={NS} />
      {[-1, 1].map((s) => <mesh key={s} geometry={rrBox(11, 1.5, 1.1, 0.6, 0.4, 1, 2)} material={mat} position={[0, 4.15, s * 7.05]} rotation-x={s * 0.75} />)}
    </>
  );
}
export { inkWhite };

/* ------------------------------------------------------------------ */
/* Record platter (a `jog` primitive with record: true)                 */
/* ------------------------------------------------------------------ */

/** flat ring whose UVs are polar (u = radius, v = angle): the tangent runs outward, so anisotropic highlights fan out across the grooves */
export function polarRing(r0: number, r1: number): THREE.BufferGeometry {
  return cached(`polar2:${Math.round(r0)}:${Math.round(r1)}`, () => {
    const g = new THREE.RingGeometry(r0, r1, 96, 1).rotateX(-HALF);
    const pos = g.attributes.position, uv = g.attributes.uv as THREE.BufferAttribute;
    // RingGeometry lays its vertices out ring by ring, 97 per ring: the duplicate at the seam gets v = 1
    const n = 97;
    // explicit radial tangents: derived per triangle from the UVs they would step from wedge to wedge and the sheen would break into spokes
    const tan = new Float32Array(pos.count * 4);
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i), z = pos.getZ(i), r = Math.hypot(x, z) || 1;
      uv.setXY(i, (r - r0) / (r1 - r0), (i % n) / (n - 1));
      tan.set([x / r, 0, z / r, 1], i * 4);
    }
    g.setAttribute('tangent', new THREE.BufferAttribute(tan, 4));
    return g;
  });
}

export function RecordPlatter({ p, look, deck }: { p: JogPrim; look: Look; deck: number }) {
  const spin = useRef<THREE.Group>(null!);
  useFrame(() => { spin.current.rotation.y = live.play ? -jogAngle(deck) : 0; });
  const R = p.diameter / 2;
  const H = Math.max(8, p.drive === 'belt' ? Math.min(p.height, 12) : p.height);
  const metal = p.color ?? '#c3c6cc';
  const platterMat = std(`platter:${metal}`, { color: metal, metalness: 1, roughness: 0.3, roughnessMap: brushedTex(), bumpMap: brushedTex(), bumpScale: 0.12 });
  const rows = Math.max(0, Math.min(6, Math.round(p.strobeDots ?? 0)));
  const dots = useMemo(() => {
    if (!rows) return null;
    // real decks: four rows with slightly different counts (one row stands still per speed and mains frequency)
    const per = Math.round((2 * Math.PI * R) / 5.6);
    const counts = Array.from({ length: rows }, (_, i) => Math.round(per * (1 + (i - (rows - 1) / 2) * 0.022)));
    const m = new THREE.InstancedMesh(BOX, chrome(), counts.reduce((a, b) => a + b, 0));
    const mat = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(1.1, 1.5, 2), v = new THREE.Vector3();
    const span = (rows - 1) * 2.5, y0 = Math.max(2.2, (H - 2.4) / 2 - span / 2 + 0.3);
    let k = 0;
    counts.forEach((n, row) => {
      for (let i = 0; i < n; i++) {
        const a = (i / n) * Math.PI * 2;
        v.set(Math.cos(a) * (R - 0.2), y0 + row * 2.5, Math.sin(a) * (R - 0.2));
        q.setFromAxisAngle(THREE.Object3D.DEFAULT_UP, -a);
        m.setMatrixAt(k++, mat.compose(v, q, s));
      }
    });
    m.userData.ns = 1;
    m.raycast = () => undefined;
    return m;
  }, [rows, R, H]);
  useEffect(() => () => { dots?.dispose(); }, [dots]);
  const matKind = p.platterMat ?? 'slipmat';
  const matH = matKind === 'slipmat' ? 2 : matKind === 'rubber' ? 4 : matKind === 'cork' ? 3 : 0;
  const Rm = R - 2;
  const matCol = matKind === 'cork' ? '#b58a5c' : matKind === 'rubber' ? '#0b0b0c' : p.slipmatColor ?? '#141416';
  const matMat = matKind === 'slipmat'
    ? cached(`mat:felt:${matCol}`, () => new THREE.MeshPhysicalMaterial({ color: matCol, roughness: 1, sheen: 0.22, sheenRoughness: 0.8, sheenColor: new THREE.Color('#6a6a74'), bumpMap: grainTex(40, 14), bumpScale: 0.5 }))
    : matKind === 'rubber' ? std('mat:rubbermat', { color: matCol, roughness: 0.82, bumpMap: brushedTex(), bumpScale: 1.4 })
    : std('mat:cork', { color: matCol, roughness: 0.95, bumpMap: grainTex(30, 10), bumpScale: 0.9 });
  const top = H + matH;
  const Rr = p.diameter >= 320 ? 151 : Math.max(40, R - 15);
  const Rl = Math.min(50, Rr * 0.42);
  const labelCol = p.labelColor ?? look.accent;
  const vinyl = cached('mat:vinylgroove2', () => new THREE.MeshPhysicalMaterial({ color: '#0a0a0c', map: recordGrooveTex().map, bumpMap: recordGrooveTex().bump, bumpScale: 0.2, roughness: 0.3, metalness: 0, anisotropy: 0.7, specularIntensity: 0.7 }));
  const sp = (p.spindle ?? 0) > 0 ? (p.spindle as number) / 2 : 0;
  return (
    <>
      {/* the well the platter turns in */}
      <mesh geometry={lathe(`platterwell:${R}`, [[R + 2.2, 0], [R + 2.2, 0.7], [R + 0.8, 1.1], [R - 4, 1.1]], 96)} material={darkPlastic()} userData={NS} />
      <group ref={spin} position-y={0.9}>
        <mesh geometry={lathe(`platter:${R}:${H}`, [[R - 2.4, 0], [R - 0.2, 0.9], [R, 1.6], [R, H - 3.4], [R - 0.9, H - 2.2], [R - 1.1, H - 0.8], [R - 1.9, H], [R * 0.6, H], [0, H]], 128)} material={platterMat} />
        {dots && <primitive object={dots} />}
        {matH > 0
          ? <mesh geometry={lathe(`pmat:${Rm}:${matH}`, [[Rm, 0], [Rm, matH - 0.5], [Rm - 0.5, matH], [Rm * 0.5, matH], [3.2, matH], [3.2, 0]], 96)} material={matMat} position-y={H} />
          : <mesh geometry={lathe(`pbare:${R}`, [[R - 3, 0], [R - 3, 0.25], [R * 0.7, 0.3], [R * 0.35, 0.3], [0, 0.3]], 96)} material={alu()} position-y={H} />}
        {p.recordOn && (
          <group position-y={top}>
            <mesh geometry={lathe(`recedge:${Rr}`, [[Rr - 0.5, 0], [Rr, 0.45], [Rr, 1], [Rr - 0.5, 1.45]], 96)} material={std('vinyledge', { color: '#060607', roughness: 0.25 })} />
            <mesh geometry={polarRing(Rl - 0.5, Rr - 0.4)} material={vinyl} position-y={1.46} userData={NS} />
            <mesh geometry={disc(Rl, 64)} material={cachedBig(`mat:reclabel:${labelCol}`, () => new THREE.MeshStandardMaterial({ map: recordLabelTex(labelCol), roughness: 0.72 }))} position-y={1.5} userData={NS} />
          </group>
        )}
        {sp > 0 && <mesh geometry={lathe(`spindle2:${sp}`, [[sp, 0], [sp, 8.4], [sp * 0.86, 9.4], [sp * 0.45, 10], [0, 10]], 20)} material={chrome()} position-y={top} />}
      </group>
    </>
  );
}

/* ------------------------------------------------------------------ */
/* Tonearm                                                              */
/* ------------------------------------------------------------------ */

/** tube axis above the plate */
const AY = 41;
const TUBE_R = 3.4;

function armCurve(shape: TonearmPrim['shape'], L: number): THREE.CatmullRomCurve3 {
  const s = L - 30;
  const pts: Array<[number, number]> = shape === 'straight' ? [[0, 8], [0, -s * 0.5], [0, -s]]
    : shape === 'j' ? [[0, 8], [1.5, -s * 0.3], [5, -s * 0.6], [8.5, -s * 0.8], [7, -s * 0.9], [2, -s * 0.985]]
    : [[0, 8], [0, -s * 0.16], [7, -s * 0.36], [15, -s * 0.56], [17, -s * 0.72], [13, -s * 0.86], [6, -s * 0.97]];
  return new THREE.CatmullRomCurve3(pts.map(([x, z]) => new THREE.Vector3(x, 0, z)), false, 'centripetal');
}
function counterTex(): THREE.CanvasTexture {
  return cached('tex:cwring', () => {
    const [c, ctx] = makeCanvas(512, 48);
    ctx.fillStyle = '#0c0c0e'; ctx.fillRect(0, 0, 512, 48);
    ctx.fillStyle = '#e9e9ee'; ctx.font = '700 20px "Helvetica Neue", Arial, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    for (let i = 0; i < 40; i++) {
      const x = (i + 0.5) * (512 / 40), major = i % 10 === 0, mid = i % 5 === 0;
      ctx.fillRect(x - (major ? 1.5 : 1), 0, major ? 3 : 2, major ? 18 : mid ? 14 : 9);
      if (major) ctx.fillText(String(i / 10), x, 34);
    }
    return canvasTex(c);
  });
}

export function Tonearm({ p, rp }: { p: TonearmPrim; rp: ResolvedPrimitive }) {
  // which side the record is on decides which way the arm bends and swings; with no platter in the build, assume the usual deck (platter on the left of a parked arm)
  const side = useBuilder((s) => {
    const me = s.build.modules.find((m) => m.id === rp.moduleId);
    if (!me) return -1;
    let best = Infinity, dot = 0;
    const a = rp.frot * D2R, ax = Math.cos(a), ay = Math.sin(a);
    for (const o of s.build.modules) {
      if (o.type !== 'platter') continue;
      const dx = o.x - me.x, dy = o.y - me.y, d = Math.hypot(dx, dy);
      if (d < best) { best = d; dot = dx * ax + dy * ay; }
    }
    return dot < 0 ? 1 : -1;
  });
  const swing = useRef<THREE.Group>(null!);
  const first = useRef(true);
  const goal = THREE.MathUtils.clamp(p.swing ?? 0, -5, 40) * D2R;
  useFrame((_, d) => {
    if (first.current) { swing.current.rotation.y = goal; first.current = false; }
    if (easing.dampAngle(swing.current.rotation, 'y', goal, 0.3, Math.min(d, 0.05))) wake();
  });
  const L = THREE.MathUtils.clamp(p.length || 230, 120, 320);
  const R = Math.max(16, p.baseDiameter / 2);
  const path = useMemo(() => {
    const c = armCurve(p.shape, L);
    const end = c.getPoint(1), t = c.getTangent(1);
    const at = (z: number): THREE.Vector3 => { let b = c.getPoint(0); for (let i = 1; i <= 60; i++) { const q = c.getPoint(i / 60); if (Math.abs(q.z - z) < Math.abs(b.z - z)) b = q; } return b; };
    return { end, heading: Math.atan2(-t.x, -t.z), rest: at(-L * 0.6), lift: at(-38) };
  }, [p.shape, L]);
  const tube = cached(`armtube:${p.shape}:${L}`, () => new THREE.TubeGeometry(armCurve(p.shape, L), p.shape === 'straight' ? 8 : 44, TUBE_R, 10, false));
  const col = p.color ?? '#c9cbd0';
  const tubeMat = std(`armtube:${col}`, { color: col, metalness: 1, roughness: 0.24 });
  const yb = p.heightRing ? 12 : 6;
  const parked = Math.abs(p.swing ?? 0) < 1;
  return (
    <group scale={[side, 1, 1]}>
      {/* base: knurled height ring or a plain boss */}
      <mesh geometry={lathe(`armflange:${R}`, [[R + 1.4, 0], [R + 1.4, 0.9], [R + 0.4, 1.5], [0, 1.5]], 64)} material={darkPlastic()} />
      {p.heightRing
        ? <mesh geometry={lathe(`armring:${R}`, [[R, 0.6], [R - 0.5, 1.2], [R - 0.5, 10.4], [R - 1.7, 12], [R * 0.6, 12], [0, 12]], Math.round(R * 3) * 4, { n: Math.round(R * 3), depth: 0.4, y0: 1.5, y1: 10.2 })}
            material={cached('mat:armknurl', () => new THREE.MeshStandardMaterial({ color: '#c9ccd2', metalness: 1, roughness: 0.4, roughnessMap: brushedTex(), bumpMap: knurlTex(90, 4), bumpScale: 0.4 }))} />
        : <mesh geometry={lathe(`armboss:${R}`, [[R, 0.6], [R, 3.4], [R - 1.6, 5.2], [R * 0.6, 6], [0, 6]], 64)} material={blackMetal()} />}
      <mesh geometry={lathe(`armtower:${yb}`, [[11.5, yb], [11.5, 21], [10.4, 22.4], [8, 22.4], [8, AY - 11.5], [0, AY - 11.5]], 40)} material={alu()} />
      <group ref={swing}>
        {/* gimbal: bearing ring on the vertical axis, the arm passes through it */}
        <group position-y={AY} rotation-x={HALF}>
          <mesh geometry={lathe('armgimbal', [[6.4, -4.4], [10.4, -4.4], [11.2, -3.6], [11.2, 3.6], [10.4, 4.4], [6.4, 4.4]], 40)} material={chrome()} />
          <mesh geometry={lathe('armhousing', [[0.01, -9], [5.4, -9], [6.2, -8.2], [6.2, 8.2], [5.4, 9], [0.01, 9]], 28)} material={darkPlastic()} />
          {/* rear stub with the counterweight and its numbered ring */}
          <mesh geometry={lathe('armstub', [[3.7, 8], [3.7, 64], [3, 65], [0.01, 65]], 20)} material={blackMetal()} />
          {p.counterweight && (
            <group position-y={45}>
              <mesh geometry={lathe('armcw', [[4, -7.2], [14.3, -7.2], [15, -6.5], [15, 12.6], [13.8, 14], [4, 14]], 48)} material={alu()} />
              <mesh geometry={cached('geo:cwring', () => new THREE.CylinderGeometry(13.7, 13.7, 6.6, 48, 1, true))} material={cached('mat:cwring', () => new THREE.MeshStandardMaterial({ map: counterTex(), roughness: 0.5 }))} position-y={-10.5} />
              <mesh geometry={lathe('armcwface', [[4, -13.8], [13.2, -13.8], [13.7, -13.3]], 48)} material={blackMetal()} />
            </group>
          )}
        </group>
        {[-1, 1].map((s) => <mesh key={s} geometry={lathe('armscrew', [[2.3, 0], [2.3, 1.5], [1.6, 2.1], [0, 2.1]], 16)} material={chrome()} position={[s * 11, AY, 0]} rotation-z={-s * HALF} />)}
        <mesh geometry={lathe('armscrew', [[2.3, 0], [2.3, 1.5], [1.6, 2.1], [0, 2.1]], 16)} material={chrome()} position-y={AY + 11} />
        <mesh geometry={tube} material={tubeMat} position-y={AY} />
        {/* headshell */}
        <group position={[path.end.x, AY, path.end.z]} rotation-y={path.heading}>
          <mesh geometry={lathe('hscollar', [[TUBE_R, -1], [4.5, -0.2], [4.5, 6], [3.7, 6.9], [0.01, 6.9]], 24)} material={chrome()} rotation-x={-HALF} />
          {p.cartridge === 'integrated' ? (
            <>
              <mesh geometry={rrBox(13, 31, 10, 2.4, 1.2, 2, 4)} material={std('cart:body', { color: '#111114', roughness: 0.3 })} position={[0, -7, -21.5]} />
              <mesh geometry={rrBox(8.5, 9, 5, 1.2, 0.5, 1, 3)} material={std('cart:stylus', { color: '#e8e5dc', roughness: 0.45 })} position={[0, -11.6, -33.5]} />
              <mesh geometry={BOX} material={chrome()} position={[0, -12.6, -37.2]} rotation-x={0.45} scale={[0.5, 0.5, 5]} />
            </>
          ) : (
            <>
              <mesh geometry={rrBox(7.4, 9, 3.4, 1.4, 0.5, 1, 3)} material={tubeMat} position={[0, -3, -9.5]} />
              <mesh geometry={rrBox(17.5, 42, 1.7, 3, 0.5, 2, 4)} material={tubeMat} position={[0, -3, -29]} />
              {[-1, 1].map((s) => <mesh key={s} geometry={lathe('hsscrew', [[1.6, 0], [1.6, 0.5], [1.1, 0.85], [0, 0.85]], 12)} material={chrome()} position={[s * 6.35, -1.3, -34]} />)}
              {p.cartridge === 'headshell' && (
                <>
                  <mesh geometry={rrBox(14.5, 21, 12.5, 1.6, 0.8, 2, 3)} material={std('cart:body', { color: '#111114', roughness: 0.3 })} position={[0, -15.5, -34]} />
                  <mesh geometry={rrBox(9, 9, 5, 1.2, 0.5, 1, 3)} material={std('cart:stylus', { color: '#e8e5dc', roughness: 0.45 })} position={[0, -17.6, -45]} />
                  <mesh geometry={BOX} material={chrome()} position={[0, -18.6, -48.6]} rotation-x={0.45} scale={[0.5, 0.5, 5]} />
                </>
              )}
            </>
          )}
          {/* finger lift */}
          <group position={[p.cartridge === 'integrated' ? 6 : 8.2, -1.6, p.cartridge === 'integrated' ? -27 : -42]} rotation-z={0.42}>
            <mesh geometry={rrBox(15, 3.2, 1.1, 1.5, 0.3, 1, 3)} material={chrome()} position-x={7} />
          </group>
        </group>
      </group>
      {/* arm rest with its clip */}
      <group position={[path.rest.x, 0, path.rest.z]}>
        <mesh geometry={lathe('armrest', [[6.4, 0], [6.4, 1.4], [3.2, 2.4], [2.6, 3], [2.6, AY - 7], [0, AY - 7]], 24)} material={blackMetal()} />
        <mesh geometry={rrBox(13.4, 6.4, 3, 1.4, 0.6, 2, 3)} material={rubber()} position-y={AY - 7} />
        {[-1, 1].map((s) => <mesh key={s} geometry={rrBox(2.8, 6.4, 7.4, 1.1, 0.6, 2, 3)} material={rubber()} position={[s * 5.3, AY - 4.2, 0]} />)}
        <group position={[6.4, AY + 3.5, 0]} rotation-z={parked ? 0 : -1.25}>
          <mesh geometry={rrBox(12.6, 2.6, 0.9, 0.8, 0.25, 1, 2)} material={chrome()} position-x={-5.6} />
        </group>
      </group>
      {p.cueLever && (
        <>
          <mesh geometry={rrBox(11, 18, 6.5, 2.4, 0.9, 2, 4)} material={darkPlastic()} position={[28, 0, -30]} />
          <group position={[28, 6, -24]} rotation-x={0.42}>
            <mesh geometry={rrBox(4.6, 20, 2.6, 1.3, 0.6, 2, 3)} material={chrome()} position-z={-10} />
            <mesh geometry={rrBox(6.4, 6.5, 3.6, 1.8, 0.9, 2, 3)} material={darkPlastic()} position={[0, -0.4, -21]} />
          </group>
          {/* the lift platform under the tube */}
          <group position={[path.lift.x, 0, path.lift.z]}>
            <mesh geometry={lathe('armliftpost', [[2, 0], [2, AY - 7.4], [0, AY - 7.4]], 14)} material={blackMetal()} />
            <mesh geometry={rrBox(15, 4.4, 2.2, 1.6, 0.6, 2, 3)} material={rubber()} position-y={AY - 7.4} />
          </group>
        </>
      )}
      {p.antiSkate && (
        <group position={[30, 0, 0]}>
          <mesh geometry={lathe('askbase', [[9.4, 0], [9.4, 0.8], [8.4, 1.2], [0, 1.2]], 32)} material={blackMetal()} />
          <mesh geometry={lathe('askknob', [[8, 1], [8, 5.2], [7.1, 6.4], [0, 6.4]], 16 * 6, { n: 16, depth: 0.55, y0: 1.2, y1: 5.2 })} material={darkPlastic()} />
          <mesh geometry={BOX} material={inkWhite()} position={[0, 6.43, -3.9]} scale={[1.1, 0.1, 5.4]} userData={NS} />
        </group>
      )}
    </group>
  );
}

/* ------------------------------------------------------------------ */
/* XY pad                                                               */
/* ------------------------------------------------------------------ */

function xyTex(w: number, h: number, cols: number, rows: number, grid: boolean, cross: boolean): THREE.CanvasTexture {
  return cachedBig(`xytex:${Math.round(w)}:${Math.round(h)}:${cols}:${rows}:${grid}:${cross}`, () => {
    const px = Math.min(8, 1024 / Math.max(w, h));
    const [c, ctx] = makeCanvas(w * px, h * px);
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, c.width, c.height);
    ctx.scale(px, px);
    if (grid) {
      // every LED shows softly through the smoked glass; the ones around the finger position are brighter
      const m = 6, tx = w * 0.62, ty = h * 0.4, fall = Math.max(w, h) * 0.3;
      for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
        const x = cols > 1 ? m + ((w - 2 * m) * i) / (cols - 1) : w / 2, y = rows > 1 ? m + ((h - 2 * m) * j) / (rows - 1) : h / 2;
        const k = 0.16 + 0.84 * Math.exp(-((x - tx) ** 2 + (y - ty) ** 2) / (fall * fall));
        const g = ctx.createRadialGradient(x, y, 0, x, y, 2.6);
        g.addColorStop(0, `rgba(255,255,255,${k})`); g.addColorStop(0.36, `rgba(255,255,255,${k * 0.8})`); g.addColorStop(0.55, `rgba(255,255,255,${k * 0.22})`); g.addColorStop(1, 'rgba(255,255,255,0)');
        ctx.fillStyle = g; ctx.fillRect(x - 2.6, y - 2.6, 5.2, 5.2);
      }
    }
    if (cross) {
      ctx.fillStyle = grid ? 'rgba(255,255,255,0.3)' : 'rgba(255,255,255,0.55)';
      ctx.fillRect(w / 2 - 0.2, 3, 0.4, h - 6); ctx.fillRect(3, h / 2 - 0.2, w - 6, 0.4);
      ctx.beginPath(); ctx.arc(w / 2, h / 2, 2.4, 0, Math.PI * 2); ctx.lineWidth = 0.4; ctx.strokeStyle = ctx.fillStyle; ctx.stroke();
    }
    return canvasTex(c);
  });
}
function frameGeo(w: number, d: number, r: number, t: number): THREE.BufferGeometry {
  return cached(`xyframe:${Math.round(w * 10)}:${Math.round(d * 10)}`, () => {
    const rr = (s: THREE.Path, ww: number, dd: number, rad: number): void => {
      const x = -ww / 2, y = -dd / 2;
      s.moveTo(x + rad, y); s.lineTo(x + ww - rad, y); s.absarc(x + ww - rad, y + rad, rad, -HALF, 0, false);
      s.lineTo(x + ww, y + dd - rad); s.absarc(x + ww - rad, y + dd - rad, rad, 0, HALF, false);
      s.lineTo(x + rad, y + dd); s.absarc(x + rad, y + dd - rad, rad, HALF, Math.PI, false);
      s.lineTo(x, y + rad); s.absarc(x + rad, y + rad, rad, Math.PI, Math.PI * 1.5, false);
    };
    const sh = new THREE.Shape();
    rr(sh, w, d, r);
    const hole = new THREE.Path();
    rr(hole, w - 2 * t, d - 2 * t, Math.max(0.4, r - t));
    sh.holes.push(hole);
    const g = new THREE.ExtrudeGeometry(sh, { depth: 0.5, bevelEnabled: true, bevelThickness: 0.7, bevelSize: 0.7, bevelOffset: -0.7, bevelSegments: 2, curveSegments: 6 });
    g.rotateX(-HALF);
    return g;
  });
}

export function XYPad({ p, look, k }: { p: XYPadPrim; look: Look; k: string }) {
  const color = p.color ?? look.accent;
  const w = Math.max(12, p.w), h = Math.max(12, p.h);
  const grid = p.surface === 'grid', screen = p.surface === 'screen';
  const cols = THREE.MathUtils.clamp(Math.round(p.ledCols ?? 8), 1, 16), rows = THREE.MathUtils.clamp(Math.round(p.ledRows ?? 8), 1, 16);
  const lit = grid || !!p.crosshair;
  const led = useLed(color, lit && !screen, { key: k, base: '#050506', gain: grid ? 1.5 : 0.7, dim: 0, roughness: 0.08, coat: 1 });
  const tex = lit && !screen ? xyTex(w - 6, h - 6, cols, rows, grid, !!p.crosshair) : null;
  if (led.emissiveMap !== tex) { led.emissiveMap = tex; led.needsUpdate = true; }
  const glass = screen
    ? cachedBig(`screenmat:fx:${Math.round(w - 6)}:${Math.round(h - 6)}:${color}`, () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#000', emissive: '#fff', emissiveMap: screenTex('fx', w - 6, h - 6, color), emissiveIntensity: 1.25, roughness: 0.2, clearcoat: 0.5, clearcoatRoughness: 0.06 }), 0.14))
    : lit ? led
    // plain touch plate: fine-etched matte glass
    : cached('mat:xyplain', () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#0c0c0e', roughness: 0.42, clearcoat: 0.3, clearcoatRoughness: 0.5, bumpMap: grainTex(0.3), bumpScale: 0.06 }), 0.5));
  return (
    <>
      <mesh geometry={rrBox(w, h, 1.5, 3.4, 0.4, 2, 6)} material={cached('mat:bezel', () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#08080a', roughness: 0.22, clearcoat: 0.8 }), 0.3))} />
      <mesh geometry={FLAT} material={glass} position-y={1.56} scale={[w - 5.6, 1, h - 5.6]} userData={NS} />
      <mesh geometry={frameGeo(w - 0.2, h - 0.2, 3.3, 3)} material={std('xyframe', { color: '#1b1c20', metalness: 0.85, roughness: 0.34 })} position-y={1.1} />
    </>
  );
}
