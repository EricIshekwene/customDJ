/** One small component per primitive kind. All sit on the faceplate (y = 0 is the plate surface), local to their module group. */
import { useFrame, useThree } from '@react-three/fiber';
import type { ThreeEvent } from '@react-three/fiber';
import { easing } from 'maath';
import { memo, useEffect, useLayoutEffect, useMemo, useRef } from 'react';
import type { ReactNode } from 'react';
import * as THREE from 'three';
import { faderEnd, primExtent } from '../core/primitives';
import { jogAngle, useDeckBpm, usePlay, valueOverride } from '../play/store';
import type {
  ButtonPrim, EncoderPrim, FaderPrim, JogPrim, KnobPrim, Look, MeterPrim, PadPrim, ResolvedPrimitive, ScreenPrim, SwitchPrim, TouchStripPrim,
} from '../core/types';
import {
  BOX, CYL, D2R, FLAT, SPHERE, basic, cached, cachedBig, canvasTex, colorFar, dimEnv, disc, envMats, lathe, live, lookMat, luminance, makeCanvas, pressed, ringFlat, rrBox, rrFlat as rrFlatGeo, stageHandles, std, touchShadows, useHalo, useLed, wake, meterDots,
} from './shared';
import { CrossRidges, FaderSlot, RecordPlatter, Tonearm, XYPad, faderCap, inkWhite, miniCapScale, polarRing } from './Parts';
import { drawLitJogScreen, litScreenFor } from './jogScreen';
import { brushedTex, drawJogCenter, drawJogDisplay, drawScreen, glyphTex, grainTex, jogEngraveTex, jogLabelTex, jogTopTex, knurlTex, needleMeterTex, rainbowRingTex, recordGrooveTex, rimTex, screenCanvasSize, screenShowsBpm, screenTex, textScreenTex, vinylLabelTex } from './textures';
import { JOG_DISPLAY_COLORS, deckColor, jogDisplay } from '../core/catalog/deck/jog';

const ONE = new THREE.Vector3(1, 1, 1);
const WHITE = new THREE.Color('#ffffff');
const NS = { ns: 1 };
/** not a shadow caster, and counted as new in the round 6 render budget (dev stats) */
const R6 = { ns: 1, r6: 1 };
const backOut = (t: number): number => { const c = 2.2; const u = t - 1; return 1 + (c + 1) * u * u * u + c * u * u; };

/** animated mount: eases local position / rotation, scales in on mount, and smooths size changes */
function Mount({ x, z, rot, sx, sy, sz, children }: { x: number; z: number; rot: number; sx: number; sy: number; sz: number; children: ReactNode }) {
  const ref = useRef<THREE.Group>(null!);
  const st = useRef({ t: 0, comp: new THREE.Vector3(1, 1, 1), pos: new THREE.Vector3(), sx, sy, sz, init: false }).current;
  if (st.init && (st.sx !== sx || st.sy !== sy || st.sz !== sz)) {
    st.comp.set(THREE.MathUtils.clamp((st.comp.x * st.sx) / sx, 0.3, 3), THREE.MathUtils.clamp((st.comp.y * st.sy) / sy, 0.3, 3), THREE.MathUtils.clamp((st.comp.z * st.sz) / sz, 0.3, 3));
  }
  st.sx = sx; st.sy = sy; st.sz = sz;
  st.pos.set(x, 0, z);
  useLayoutEffect(() => {
    const g = ref.current;
    g.position.copy(st.pos); g.rotation.y = -rot * D2R; g.scale.setScalar(0.6); st.init = true;
  }, []); // eslint-disable-line react-hooks/exhaustive-deps
  useLayoutEffect(() => {
    ref.current.traverse((o) => { if ((o as THREE.Mesh).isMesh && !o.userData.ns) { o.castShadow = true; o.receiveShadow = true; } });
    touchShadows();
  });
  useFrame((_, d) => {
    const dt = Math.min(d, 0.05), g = ref.current;
    const a = easing.damp3(g.position, st.pos, 0.14, dt);
    const b = easing.dampAngle(g.rotation, 'y', -rot * D2R, 0.16, dt);
    const c = st.t < 1;
    if (c) st.t = Math.min(1, st.t + dt / 0.55);
    if (easing.damp3(st.comp, ONE, 0.16, dt) || a || b || c) wake();
    const s = 0.6 + 0.4 * backOut(st.t);
    g.scale.set(s * st.comp.x, s * st.comp.y, s * st.comp.z);
  });
  return <group ref={ref}>{children}</group>;
}

/** round 12: a soft pool of light on the panel. Only the jog's "Glow under the wheel" has one (the glow-in-the-dark piece) */
function Halo({ w, d, color, k = 1, y = 0.3, darkBoost = 0 }: { w: number; d: number; color: string; k?: number; y?: number; darkBoost?: number }) {
  const mat = useHalo(color, k, darkBoost);
  return <mesh geometry={FLAT} material={mat} position-y={y} scale={[w, 1, d]} userData={NS} renderOrder={3} />;
}

const white = (): THREE.Material => std('white', { color: '#f4f4f6', roughness: 0.5 });
const darkPlastic = (): THREE.Material => cached('mat:darkplastic', () => dimEnv(new THREE.MeshStandardMaterial({ color: '#151517', roughness: 0.58, bumpMap: grainTex(10, 4), bumpScale: 0.12 }), 0.45));
const chrome = (): THREE.Material => std('chrome', { color: '#dfe2e8', metalness: 1, roughness: 0.16 });
/** lathe-turned aluminium: fine concentric tool lines in roughness + bump (for lathe geometry) */
const alu = (): THREE.Material => std('alu', { color: '#c9ccd2', metalness: 1, roughness: 0.52, roughnessMap: brushedTex(), bumpMap: brushedTex(), bumpScale: 0.25 });
const SHEEN = new THREE.Color('#8c8c9a');
/** soft-touch rubberised plastic: very diffuse, a faint velvety sheen at grazing angles, fine moulded grain. `x` = extruded geometry (mm UVs) */
const soft = (src: 'cap' | 'button' | 'pad', x = false): THREE.MeshPhysicalMaterial =>
  lookMat(src, x ? 'softx' : 'soft', { roughness: 0.78, sheen: 0.1, sheenRoughness: 0.38, sheenColor: SHEEN, bumpMap: x ? grainTex(0.16) : grainTex(10, 4), bumpScale: 0.22 });
/** injection-moulded gloss / satin plastic under a clear coat */
const gloss = (src: 'cap' | 'button' | 'pad'): THREE.MeshPhysicalMaterial => lookMat(src, 'gloss', { roughness: 0.24, clearcoat: 1, clearcoatRoughness: 0.06 });
const glyphMat = (icon: string | undefined, text: string | undefined, w: number, h: number, color: string, glow: number): THREE.Material =>
  cached(`glyphmat:${icon}:${text}:${w}:${h}:${color}:${glow}`, () => {
    const map = glyphTex(icon, text, w, h, color);
    return new THREE.MeshStandardMaterial({ map, transparent: true, roughness: 0.6, emissive: '#ffffff', emissiveMap: map, emissiveIntensity: glow, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
  });

const TINT = new THREE.Color();
/** a css hex colour or undefined (data from newer or hand-written builds may carry anything) */
const hex = (v: unknown): string | undefined => (typeof v === 'string' && /^#([0-9a-f]{3}|[0-9a-f]{6})$/i.test(v) ? v : undefined);
/** a translucent cap takes the colour of its LED while lit: body colour follows the (ticker-driven) emissive level, so lit and unlit differ clearly on dark and on white caps */
function useLitTint(mat: THREE.MeshStandardMaterial, base: string, color: string, gain: number, on = true, amount = 0.88): void {
  const st = useRef({ lit: new THREE.Color(), goal: new THREE.Color(), base: new THREE.Color(base) }).current;
  st.lit.set(color).multiplyScalar(0.6);
  st.goal.set(base);
  useFrame((_, d) => {
    if (!on) return;
    if (colorFar(st.base, st.goal)) { st.base.lerp(st.goal, 1 - Math.exp(-Math.min(d, 0.05) * 9)); wake(); } else st.base.copy(st.goal);
    // 1 when the LED is fully on at the current glow setting (the ticker eases the emissive level), 0 when it is off
    const t = live.glow < 0.02 ? 0 : Math.min(1, mat.emissiveIntensity / (gain * Math.max(live.glow, 0.25) * 0.95));
    mat.color.copy(st.base).lerp(TINT.copy(st.lit), t * amount);
  });
}
const darkGloss = (): THREE.Material => cached('mat:darkgloss', () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#0b0b0d', roughness: 0.2, clearcoat: 0.7, clearcoatRoughness: 0.1 }), 0.5));

/* ------------------------------ button ------------------------------ */

function Button({ p, look, k }: { p: ButtonPrim; look: Look; k: string }) {
  // round 7: a backlit key glows evenly in its light colour; a large one (START/STOP) keeps a dark cap inside a lit frame
  const backlit = p.style === 'backlit';
  const large = p.size === 'large';
  const color = hex(backlit || large ? p.glow : undefined) ?? hex(p.color) ?? look.accent;
  const hasLed = p.led !== 'none' || backlit;
  const lit = hasLed && (backlit ? p.lit !== false : !!p.lit);
  const face = backlit && !large; // the whole cap face is the light
  const rubbery = p.style === 'rubber' || p.style === 'tact';
  // lit caps read as coloured plastic lit from inside, not as a light source: modest emissive, the legend and the light pipe around the cap carry the glow
  // real caps stay dark: the lit legend, the light pipe around the cap (and the ring of a big transport button) carry the colour
  const gain = p.style === 'arcade' ? 1.1 : face ? 0.62 : large ? 0.005 : p.style === 'hard' ? 0.1 : 0.085;
  const capLed = useLed(color, lit, { key: k, base: look.buttonColor, gain, dim: p.style === 'arcade' ? 0.12 : 0.03, roughness: rubbery ? 0.74 : large ? 0.55 : 0.2, coat: rubbery || large ? 0 : 1, bump: p.shape === 'round' ? undefined : grainTex(0.16), bumpScale: 0.2 });
  // the well around the cap is a light pipe: light bleeds out around the edge onto the plate when lit
  const wellLed = useLed(color, lit, { key: k, gain: large ? 2.3 : 1.7, dim: large ? 0.12 : 0.02 });
  useLitTint(capLed, face ? '#1a1a1d' : look.buttonColor, color, gain, hasLed && p.style !== 'arcade', face ? 0.9 : large ? 0 : 0.07);
  const sink = usePressSink(k);
  const lightCap = luminance(look.buttonColor) > 0.5;
  // a lit legend takes the LED colour, lifted towards white so it reads on a dark cap
  const litInk = `#${TINT.set(color).lerp(WHITE, 0.45).getHexString()}`;
  const H = p.style === 'rubber' ? 2.8 : p.style === 'hard' ? 3.4 : p.style === 'tact' ? 1.7 : backlit ? (large ? 3.6 : 2.9) : 6;
  const R = Math.min(p.w, p.h) / 2;
  const plain = rubbery
    ? soft('button', p.shape !== 'round')
    : lookMat('button', 'hard', { roughness: 0.16, clearcoat: 1, clearcoatRoughness: 0.08 });
  const capMat = hasLed ? capLed : plain;
  const oval = p.shape === 'round' ? ([1, 1, p.h / p.w > 1 ? p.h / p.w : 1] as const) : ([1, 1, 1] as const);
  const sx = p.shape === 'round' && p.w > p.h ? p.w / p.h : 1;
  const showGlyph = (p.icon || (p.legend && p.legendPos === 'on')) && p.style !== 'tact';
  if (p.style === 'arcade') {
    return (
      <>
        <mesh geometry={lathe(`arcring:${R}`, [[R, 0], [R, 2.6], [R - 1.2, 3.6], [R * 0.8, 3.2], [R * 0.8, 0]], 40)} material={hasLed ? capLed : darkPlastic()} />
        <group ref={sink}>
          <mesh geometry={lathe(`arcplg:${R}`, [[R * 0.76, 0], [R * 0.76, 5], [R * 0.66, 5.8], [R * 0.4, 5.1], [0, 4.7]], 40)} material={plain} />
          {showGlyph && <mesh geometry={FLAT} material={lightCap ? glyphMat(p.icon, p.legend, p.w, p.h, '#1d1d21', 0) : glyphMat(p.icon, p.legend, p.w, p.h, lit ? litInk : '#d4d4da', lit ? 0.9 : 0.3)} position-y={5.9} scale={[p.w * 0.6, 1, p.h * 0.6]} userData={NS} />}
        </group>
      </>
    );
  }
  // round 8 edge-lit key: a dark face and a thin lit outline in the light colour
  if (p.edgeLit) return <EdgeLitKey p={p} color={hex(p.glow) ?? hex(p.color) ?? look.accent} lit={p.lit !== false} k={k} />;
  // cap: thin base flange, straight wall, rounded top edge, slightly dished (hard) or pillowed (rubber) top
  const inset = 0.35, e = rubbery ? Math.min(0.9, H * 0.4) : 0.55, dish = rubbery ? -0.12 : 0.32;
  const Rc = R - inset;
  const cr = p.shape === 'pill' ? R : Math.min(2.2, R * 0.4);
  const capGeo = p.shape === 'round'
    ? lathe(`btn3:${Rc}:${H}:${e}:${dish}`, [[Rc + 0.3, 0], [Rc + 0.3, 0.38], [Rc, 0.5], [Rc, H - e], [Rc - e * 0.13, H - e * 0.5], [Rc - e * 0.5, H - e * 0.13], [Rc - e, H], [Rc * 0.5, H - dish * 0.7], [0, H - dish]], 48)
    : rrBox(p.w - inset * 2, p.h - inset * 2, H, Math.max(0.3, cr - inset), e, 4, 8);
  const frame = large ? 2.3 : 0.85;
  const wellGeo = p.shape === 'round' ? disc(R + (large ? frame : R > 12 ? Math.max(1.9, R * 0.15) : 0.95), 48) : rrFlatGeo(p.w + frame * 2, p.h + frame * 2, cr + frame);
  // a lit face prints its legend dark; a dark cap prints it in the light colour
  const faceInk = luminance(color) > 0.18 ? '#101014' : '#f2f2f6';
  return (
    <group scale={[sx, 1, oval[2]]}>
      <mesh geometry={wellGeo} material={hasLed ? wellLed : darkPlastic()} position-y={0.09} userData={NS} />
      <group ref={sink}>
        {p.shape !== 'round' && <mesh geometry={rrBox(p.w - inset * 2 + 0.6, p.h - inset * 2 + 0.6, 0.42, Math.max(0.3, cr - inset) + 0.3, 0.1, 1, 8)} material={capMat} />}
        <mesh geometry={capGeo} material={capMat} />
        {showGlyph && (
          <mesh geometry={FLAT} material={face && lit ? glyphMat(p.icon, p.legend, p.w, p.h, faceInk, 0) : lightCap && !hasLed ? glyphMat(p.icon, p.legend, p.w, p.h, '#26262a', 0) : lightCap && !backlit ? glyphMat(p.icon, p.legend, p.w, p.h, '#1d1d21', 0) : glyphMat(p.icon, p.legend, p.w, p.h, lit ? litInk : '#e6e6ea', lit ? 1 : 0.3)} position-y={H + 0.05} scale={[p.w, 1, p.h]} userData={NS} />
        )}
      </group>
    </group>
  );
}

/** round 13: the dark face of an edge-lit key. Satin, and it reflects only half the studio: a clear-coated cap in the build's
 *  button colour mirrored the overhead softbox and read light grey from above (the Performer style's START/STOP) */
const edgeKeyFace = (): THREE.Material => cached('mat:edgekeyface', () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#141417', roughness: 0.42, clearcoat: 0.25, clearcoatRoughness: 0.35 }), 0.5));
/** round 13: the lit outline of an edge-lit key, mm: a big START/STOP key carries a bold frame, other keys a thin line */
export const edgeLineWidth = (p: Pick<ButtonPrim, 'size'>): number => (p.size === 'large' ? 1.9 : 0.95);

function EdgeLitKey({ p, color, lit, k }: { p: ButtonPrim; color: string; lit: boolean; k: string }) {
  // gain held where ACES keeps the hue: brighter only washed the line towards white (green read as pale mint)
  const line = useLed(color, lit, { key: k, gain: 1.35, dim: 0.06, base: '#151518' });
  const sink = usePressSink(k);
  const H = 3.2, round = p.shape === 'round', R = Math.min(p.w, p.h) / 2, cr = p.shape === 'pill' ? R : Math.min(2.2, R * 0.4);
  const lw = edgeLineWidth(p);
  const outline = round ? ringFlat(R + 0.75 - lw, R + 0.75, 48) : bandGeo(p.w + 1.4, p.h + 1.4, cr + 0.7, lw);
  // the face sits inside the line (a large key's bold frame is not covered by its cap)
  const fw = p.w - 0.8 - (lw - 0.95) * 2, fh = p.h - 0.8 - (lw - 0.95) * 2;
  const ink = lit ? `#${TINT.set(color).lerp(WHITE, 0.5).getHexString()}` : '#cfcfd6';
  return (
    <>
      <mesh geometry={round ? disc(R + 0.9, 48) : rrFlatGeo(p.w + 1.6, p.h + 1.6, cr + 0.8)} material={darkPlastic()} position-y={0.06} userData={NS} />
      <mesh geometry={outline} material={line} position-y={0.12} userData={NS} />
      <group ref={sink}>
        <mesh geometry={round ? lathe(`edgek:${R}:${lw}`, [[R - 0.4 - (lw - 0.95), 0], [R - 0.4 - (lw - 0.95), H - 0.5], [R - 0.9 - (lw - 0.95), H], [0, H]], 40) : rrBox(fw, fh, H, Math.max(0.3, cr - 0.4), 0.5, 4, 8)} material={edgeKeyFace()} />
        {(p.icon || (p.legend && p.legendPos === 'on')) && <mesh geometry={FLAT} material={glyphMat(p.icon, p.legend, p.w, p.h, ink, lit ? 0.7 : 0.2)} position-y={H + 0.05} scale={[p.w, 1, p.h]} userData={NS} />}
      </group>
    </>
  );
}

/* ------------------------------ pad ------------------------------ */

function Pad({ p, look, k }: { p: PadPrim; look: Look; k: string }) {
  const raw = hex(p.color) ?? look.accent;
  // light through milky rubber keeps its hue: a pastel data colour is pushed back toward the saturated LED behind it
  const color = p.material === 'translucent' ? vivid(raw) : raw;
  const on = p.led !== 'none';
  // round 7: a translucent pad is lit through its whole face (saturated colour through milky rubber) and sits in a dark gap; an opaque pad keeps its lit edge
  const through = p.material === 'translucent';
  const rim = useLed(color, on && !through, { key: k, gain: 1.4, dim: 0 });
  const sink = usePressSink(k);
  const body = useLed(color, on && through, { key: through ? k : undefined, base: look.padColor, gain: 0.34, dim: 0, roughness: 0.52, bump: grainTex(0.16), bumpScale: 0.2 });
  useLitTint(body, look.padColor, color, 0.34, through, 0.96);
  const s = p.size;
  const pw = typeof p.w === 'number' && p.w > 2 ? p.w : s, ph = typeof p.h === 'number' && p.h > 2 ? p.h : s;
  const mat = p.material === 'translucent' ? body
    : p.material === 'hard' ? lookMat('pad', 'hard', { roughness: 0.14, clearcoat: 1 })
    : soft('pad', true);
  return (
    <>
      {on && !through ? <mesh geometry={rrBox(pw + 1.1, ph + 1.1, 1.1, 2.9, 0.3, 2)} material={rim} />
        : <mesh geometry={rrBox(pw + 1.4, ph + 1.4, 0.4, 2.9, 0.12, 1)} material={padGap()} userData={NS} />}
      <group ref={sink}>
        <mesh geometry={rrBox(pw - 0.6, ph - 0.6, p.material === 'hard' ? 3.2 : through ? 3.6 : 4.2, 2.4, p.material === 'hard' ? 0.5 : through ? 0.9 : 1.3, 4)} material={mat} />
      </group>
    </>
  );
}

const HSL = { h: 0, s: 0, l: 0 };
function vivid(c: string): string {
  TINT.set(c).getHSL(HSL);
  if (HSL.s < 0.08) return c; // white or grey light stays as it is
  return `#${TINT.setHSL(HSL.h, Math.min(1, HSL.s * 1.5 + 0.1), Math.min(HSL.l, 0.5)).getHexString()}`;
}
const padGap = (): THREE.Material => std('padgap', { color: '#030304', roughness: 0.9 });

/* ------------------------------ knob / encoder ------------------------------ */

/** round 7: a lit collar around the base of an encoder cap (a translucent ring standing 2 mm proud) */
function LitCollar({ r, color }: { r: number; color: string }) {
  const mat = useLed(color, true, { gain: 1.05, dim: 0.1, base: '#16161a', roughness: 0.62 });
  mat.userData.envK = 0.2;
  useLitTint(mat, '#16161a', color, 1.05, true, 0.95);
  return (
    <>
      <mesh geometry={lathe(`collar:${Math.round(r * 10)}`, [[r - 0.2, 0], [r + 3.7, 0], [r + 3.7, 1.3], [r + 3.1, 2], [r - 0.2, 2]], 48)} material={mat} userData={NS} />
    </>
  );
}

function LedRing({ r, color, lit = true }: { r: number; color: string; lit?: boolean }) {
  const mat = useLed(color, lit, { gain: 1.6, dim: 0.08 });
  return (
    <>
      <mesh geometry={ringFlat(r, r + 1.3, 48)} material={mat} position-y={0.45} userData={NS} />
    </>
  );
}

function Knob({ p, look, k: pk }: { p: KnobPrim; look: Look; k: string }) {
  const R = p.diameter / 2, H = p.height;
  const spin = useRef<THREE.Group>(null!);
  useFrame((_, d) => {
    const v = (live.play ? valueOverride(pk) : undefined) ?? p.value ?? 0.5;
    if (easing.dampAngle(spin.current.rotation, 'y', -(v - 0.5) * 270 * D2R, live.play ? 0.05 : 0.18, Math.min(d, 0.05))) wake();
  });
  const k = `${p.cap}:${R}:${H}`;
  let geo: THREE.BufferGeometry;
  let mat: THREE.Material = soft('cap');
  let lineLen = R * 0.72, sideLine = true, darkLine = false;
  // the pointer has to read on every size: never thinner than 1 mm, wider on big caps
  let lineW = Math.max(1, R * 0.13);
  switch (p.cap) {
    case 'chroma': geo = lathe(`${k}:v2`, [[R, 0], [R * 0.97, H - 1], [R * 0.9, H], [R * 0.7, H - 0.25], [0, H - 0.25]], 48); mat = gloss('cap'); sideLine = false; lineLen = R * 0.36; break;
    case 'aluminum': {
      // machined aluminium: straight diamond-knurled wall between two polished chamfers, engraved (dark) pointer
      const n = Math.max(16, Math.round(R * 3.2));
      geo = lathe(`${k}:v3`, [[R, 0], [R - 0.5, 0.5], [R - 0.5, 1.1], [R, 1.5], [R, H - 1.1], [R - 1, H], [0, H]], n * 4, { n, depth: Math.min(0.34, R * 0.034), y0: 1.55, y1: H - 1.1 });
      mat = cached(`mat:aluknurl:${Math.round(R)}:${Math.round(H)}`, () => new THREE.MeshStandardMaterial({ color: '#c9ccd2', metalness: 1, roughness: 0.4, roughnessMap: brushedTex(), bumpMap: knurlTex(Math.round(R * 3.2), Math.max(2, Math.round(H / 2.2))), bumpScale: 0.5 }));
      sideLine = false; darkLine = true; break;
    }
    case 'fat': { const n = 2 * Math.max(8, Math.round(R * 1.1)); geo = lathe(`${k}:v2`, [[R, 0], [R, H * 0.62], [R * 0.84, H * 0.8], [R * 0.74, H], [0, H]], n * 4, { n, depth: Math.min(0.5, R * 0.05), y0: 0.01, y1: H * 0.62, pow: 1.5 }); lineLen = R * 0.6; lineW = Math.max(1.2, R * 0.14); sideLine = false; break; }
    case 'slim': geo = lathe(k, [[R * 0.74, 0], [R * 0.66, H - 0.5], [R * 0.6, H], [0, H]], 32); lineLen = R * 0.6; lineW = Math.max(0.9, R * 0.12); break;
    case 'pointer': geo = lathe(k, [[R * 0.72, 0], [R * 0.66, H * 0.55], [R * 0.58, H * 0.62], [0, H * 0.62]], 32); sideLine = false; break;
    default: {
      // skirt, tapered body with deep grip flutes you can see and feel, soft shoulder
      const n = Math.max(10, Math.round(R * 1.7));
      geo = lathe(`${k}:v4`, [[R + 0.7, 0], [R + 0.7, 0.6], [R, 1.3], [R, H * 0.16], [R * 0.84, H - 0.9], [R * 0.815, H - 0.3], [R * 0.76, H], [0, H]], n * 8, { n, depth: Math.min(0.62, R * 0.075), y0: H * 0.16 + 0.05, y1: H - 0.9, pow: 1.6 });
    }
  }
  const accent = p.color ?? look.accent;
  const ptr = hex(p.pointer);
  const lineMat = ptr ? std(`kptr:${ptr}`, { color: ptr, roughness: 0.5, emissive: ptr, emissiveIntensity: 0.18 }) : darkLine ? darkPlastic() : white();
  // a role colour (filter, FX, trim ...) shows as a coloured cap insert
  const insert = p.color && p.cap !== 'chroma' && p.cap !== 'pointer';
  const topR = p.cap === 'slim' ? R * 0.6 : p.cap === 'fat' ? R * 0.74 : p.cap === 'aluminum' ? R - 1 : R * 0.76;
  return (
    <>
      {p.ledRing && <LedRing r={R + 1.6} color={accent} />}
      <group ref={spin}>
        <mesh geometry={geo} material={mat} />
        {p.cap === 'pointer' && <mesh geometry={rrBox(R * 0.62, R * 2.05, H, R * 0.3, 0.6, 3)} material={mat} position-z={-R * 0.12} />}
        {p.cap === 'chroma' && <mesh geometry={ringFlat(R * 0.42, R * 0.66, 40)} material={std(`chroma:${accent}`, { color: accent, roughness: 0.3, emissive: accent, emissiveIntensity: 0.25 })} position-y={H - 0.2} userData={NS} />}
        {insert && <mesh geometry={disc(topR * 0.86, 40)} material={std(`knobcap:${p.color}`, { color: p.color, roughness: 0.42 })} position-y={H + 0.015} userData={NS} />}
        <mesh geometry={BOX} material={lineMat} position={[0, H + 0.03, p.cap === 'chroma' ? -R * 0.72 : -R * 0.78 + lineLen / 2]} scale={[lineW, 0.24, lineLen]} />
        {sideLine && <mesh geometry={BOX} material={ptr ? lineMat : white()} position={[0, H * 0.58, -R * (p.cap === 'slim' ? 0.7 : 0.9)]} rotation-x={p.cap === 'slim' ? -0.08 : -0.19} scale={[lineW, H * 0.7, 0.3]} />}
      </group>
    </>
  );
}

function Encoder({ p, look }: { p: EncoderPrim; look: Look }) {
  const R = p.diameter / 2, H = p.height;
  const n = Math.round(R * 4.4);
  const geo = p.cap === 'soft-touch'
    ? lathe(`enc:s2:${R}:${H}`, [[R, 0], [R, H - 1.2], [R - 0.4, H - 0.4], [R - 1.2, H], [R * 0.5, H - 0.45], [0, H - 0.6]], 40)
    : lathe(`enc:k2:${R}:${H}:${p.stepped}`, [[R, 0], [R, H - 1], [R - 1, H], [R * 0.5, H - 0.4], [0, H - 0.55]], n * 4, { n, depth: p.stepped ? 0.5 : 0.26, y0: 0.6, y1: H - 1 });
  const ringCol = p.ring === 'white' ? '#eef2ff' : p.ring === 'blue' ? '#1c6bff' : p.ring === 'rgb' ? hex(p.ringColor) ?? look.accent : null;
  const mat = p.cap === 'soft-touch' ? soft('cap') : p.cap === 'aluminum' ? alu() : std('knurl', { color: '#2b2c30', metalness: 0.9, roughness: 0.5, roughnessMap: brushedTex(), bumpMap: brushedTex(), bumpScale: 0.2 });
  return (
    <>
      {ringCol ? <LitCollar r={R + (p.push ? 1 : 0)} color={ringCol} /> : p.ledRing && <LedRing r={R + (p.push ? 3 : 1.6)} color={look.accent} />}
      {p.push && !ringCol && <mesh geometry={lathe(`encpush2:${R}`, [[R + 2.4, 0], [R + 2.4, 0.9], [R + 1.9, 1.5], [R + 0.5, 1.5], [R + 0.3, 1.1], [0, 1.1]], 40)} material={chrome()} />}
      <mesh geometry={geo} material={mat} position-y={p.push ? 1.2 : 0} />
      <mesh geometry={disc(Math.max(0.7, R * 0.14), 16)} material={p.cap === 'soft-touch' ? white() : darkPlastic()} position={[0, H + (p.push ? 1.2 : 0) - 0.12, -R * 0.62]} userData={NS} />
    </>
  );
}

/* ------------------------------ fader ------------------------------ */

function Fader({ p, look, k }: { p: FaderPrim; look: Look; k: string }) {
  const cap = useRef<THREE.Group>(null!);
  const fc = faderCap(p.cap);
  const vert = p.orientation === 'vertical';
  const first = useRef(true);
  useFrame((_, d) => {
    const v = THREE.MathUtils.clamp((live.play ? valueOverride(k) : undefined) ?? p.value ?? 0.5, 0, 1);
    const off = vert ? (0.5 - v) * p.travel : (v - 0.5) * p.travel;
    if (first.current) { cap.current.position.z = off; first.current = false; }
    if (easing.damp(cap.current.position, 'z', off, live.play ? 0.04 : 0.14, Math.min(d, 0.05))) wake();
  });
  const mat = p.capColor ? std(`fcap:${p.capColor}`, { color: p.capColor, roughness: 0.5, bumpMap: grainTex(0.16), bumpScale: 0.2 }) : p.cap === 'cross' ? gloss('cap') : soft('cap', true);
  // the index line has to read on any cap colour
  const lightCap = luminance(p.capColor ?? look.capColor) > 0.55;
  // round 13: a mini fader (pocket mixers): the slim slot `faderEnd(p)` past each end of the travel and a small cap
  const mini = !!p.mini;
  const slot = faderSlotLen(p);
  return (
    <group rotation-y={vert ? 0 : Math.PI / 2}>
      <FaderSlot len={slot} mini={mini} />
      {p.slotLight && <SlotPill len={slot - 4} x={mini ? 4 : 5.6} color={p.slotLight === 'accent' ? look.accent : hex(p.slotLight) ?? look.accent} />}
      <group ref={cap}>
        <mesh geometry={BOX} material={chrome()} position-y={mini ? 0.8 : 1} scale={mini ? [0.9, 1.6, 3] : [1.2, 2, 4.2]} />
        <group position-y={mini ? 1 : 1.3} scale={mini ? miniCapScale(fc) : 1}>
          <mesh geometry={fc.body} material={mat} />
          {fc.line && <mesh geometry={fc.line} material={lightCap ? std('fline:dark', { color: '#1b1b1f', roughness: 0.5, side: THREE.DoubleSide }) : inkWhite()} userData={NS} />}
          {p.cap === 'cross' && <CrossRidges mat={mat} />}
        </group>
      </group>
    </group>
  );
}

/** the drawn slot of a fader, mm: the travel plus `faderEnd(p)` at each end, less what the cap's stem hides (round 13: mini aware) */
export function faderSlotLen(p: Pick<FaderPrim, 'travel' | 'mini'>): number {
  return p.travel + faderEnd(p) * 2 - (p.mini ? 3 : 6);
}

/** round 8: a thin lit pill the length of the slot beside the cap (the blue pills beside club faders) */
function SlotPill({ len, color, x = 5.6 }: { len: number; color: string; x?: number }) {
  const mat = useLed(color, true, { gain: 1.6, dim: 0, base: '#1a1a1e' });
  return (
    <>
      <mesh geometry={rrFlatGeo(1.6, len, 0.8)} material={mat} position={[x, 0.16, 0]} userData={NS} />
    </>
  );
}

/* ------------------------------ jog ------------------------------ */

function instanced(key: string, geo: THREE.BufferGeometry, mat: THREE.Material, mats: THREE.Matrix4[]): THREE.InstancedMesh {
  return cached(`inst:${key}`, () => {
    const m = new THREE.InstancedMesh(geo, mat, mats.length);
    mats.forEach((x, i) => m.setMatrixAt(i, x));
    m.instanceMatrix.needsUpdate = true;
    m.castShadow = false;
    m.userData.ns = 1;
    m.raycast = () => undefined;
    return m;
  });
}
const markMatLight = (): THREE.Material => std('jogmark:w', { color: '#f6f6f8', emissive: '#ffffff', emissiveIntensity: 0.45, roughness: 0.4 });
/** clones share geometry + instance buffers so several jogs can show the same grip */
function Instances({ k, make }: { k: string; make: () => THREE.InstancedMesh }) {
  const obj = useMemo(() => {
    const src = make();
    const c = new THREE.InstancedMesh(src.geometry, src.material, src.count);
    c.instanceMatrix = src.instanceMatrix;
    c.userData.ns = 1;
    return c;
  }, [k]); // eslint-disable-line react-hooks/exhaustive-deps
  return <primitive object={obj} />;
}

/** a cone / cylinder band between two heights whose texture repeats n times round (strobe dots, ribs) */
function rimBandGeo(r0: number, r1: number, y0: number, y1: number, n: number, v: number): THREE.BufferGeometry {
  return cached(`rimband:${Math.round(r0 * 10)}:${Math.round(r1 * 10)}:${Math.round(y0 * 10)}:${Math.round(y1 * 10)}:${n}:${v}`, () => {
    const g = new THREE.LatheGeometry([new THREE.Vector2(r0, y0), new THREE.Vector2(r1, y1)], 96);
    const uv = g.attributes.uv as THREE.BufferAttribute;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * n, uv.getY(i) * v);
    return g;
  });
}
/* round 8: the band round the edge of the top (strobe dots, ribs, knurling, wide finger grooves), tinted by `rimColor`, surface by `rimFinish` */
type RimBand = 'strobe' | 'ribbed' | 'knurled' | 'finger-grooves';
const RIM_BANDS: readonly string[] = ['strobe', 'ribbed', 'knurled', 'finger-grooves'];
const FINISH: Record<string, { roughness: number; metalness: number }> = { matte: { roughness: 0.72, metalness: 0.6 }, gloss: { roughness: 0.16, metalness: 0.7 }, brushed: { roughness: 0.4, metalness: 1 }, chrome: { roughness: 0.07, metalness: 1 } };
const rimMat = (kind: RimBand, color?: string, finish = ''): THREE.Material => cached(`mat:rim2:${kind}:${color ?? ''}:${finish}`, () => {
  const f = FINISH[finish], knurl = kind === 'knurled';
  const t = knurl ? null : rimTex(kind === 'strobe' ? 'strobe' : 'ribbed');
  const m = new THREE.MeshStandardMaterial({ color: color ?? (knurl ? '#c3c6cc' : '#ffffff'), map: t?.map ?? null, bumpMap: knurl ? knurlTex(1, 1) : t!.bump, bumpScale: knurl ? 1.3 : 0.7, metalness: f?.metalness ?? 1, roughness: f?.roughness ?? (knurl ? 0.42 : 0.3) });
  if (finish === 'brushed') m.roughnessMap = brushedTex();
  return m;
});
const rimRepeat = (kind: RimBand, circ: number): number => Math.round(circ / (kind === 'strobe' ? 5 : kind === 'finger-grooves' ? 11 : 2.4));
const feltMat = (color: string): THREE.Material => cached(`mat:felt:${color}`, () => new THREE.MeshPhysicalMaterial({ color, roughness: 1, sheen: 0.22, sheenRoughness: 0.8, sheenColor: new THREE.Color('#6a6a74'), bumpMap: grainTex(40, 14), bumpScale: 0.5 }));
/** record surface: fine grooves on polar UVs, an anisotropic sheen that fans across them, never pure black */
const grooveMat = (color: string): THREE.Material => cached(`mat:groove3:${color}`, () => {
  const g = recordGrooveTex();
  const base = TINT.set(color);
  const l = 0.2126 * base.r + 0.7152 * base.g + 0.0722 * base.b;
  const grey = Math.max(base.r, base.g, base.b) - Math.min(base.r, base.g, base.b) < 0.012;
  // the groove canvas is dark grey: a near-black record gets a fixed tone that still shows the sheen, a coloured one is lifted so its hue survives
  const c = grey && l < 0.03 ? new THREE.Color('#101012') : grey ? base.clone().lerp(WHITE, 0.3) : base.clone().multiplyScalar(Math.min(6, 0.2 / Math.max(l, 0.01))).lerp(WHITE, 0.05);
  // the overhead softbox would turn a flat record grey in the top view: it reflects half of the studio
  return dimEnv(new THREE.MeshPhysicalMaterial({ color: c, map: g.map, bumpMap: g.bump, bumpScale: 0.2, roughness: 0.3, metalness: 0, anisotropy: 0.7, specularIntensity: 0.6 }), 0.5);
});
const roundBezel = (): THREE.Material => cached('mat:roundbezel', () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#09090b', roughness: 0.2, clearcoat: 0.8, clearcoatRoughness: 0.1 }), 0.4));

/**
 * A canvas texture owned by ONE mounted part (round 8 live screens): redrawn in place whenever `key` changes, so a
 * moving tempo never makes a new texture per value; disposed with the part.
 */
function useOwnCanvas(w: number, h: number, key: string, draw: (ctx: CanvasRenderingContext2D) => void): THREE.CanvasTexture {
  const st = useMemo(() => { const [c, ctx] = makeCanvas(w, h); return { ctx, tex: canvasTex(c), key: '' }; }, [w, h]);
  useEffect(() => () => st.tex.dispose(), [st]);
  if (st.key !== key) { draw(st.ctx); st.tex.needsUpdate = true; st.key = key; wake(2); }
  return st.tex;
}
/** a lit screen material for an owned canvas (disposed with the part) */
function useGlassMat(tex: THREE.CanvasTexture, intensity: number, logo = false): THREE.MeshStandardMaterial {
  const mat = useMemo(() => logo
    ? new THREE.MeshStandardMaterial({ map: tex, metalness: 0.7, roughness: 0.34 })
    : dimEnv(new THREE.MeshPhysicalMaterial({ color: '#000', emissive: '#fff', emissiveMap: tex, emissiveIntensity: intensity, roughness: 0.14, clearcoat: 1, clearcoatRoughness: 0.05 }), 0.22), [tex, logo]); // eslint-disable-line react-hooks/exhaustive-deps
  mat.emissiveIntensity = logo ? 0 : intensity;
  useEffect(() => () => { envMats.delete(mat); mat.dispose(); }, [mat]);
  return mat;
}

/**
 * The centre of a jog (round 8, `jogDisplay`): logo, light ring, small / round / square screen or a split ring with one
 * big number. Screens show the deck's LIVE tempo (`useDeckBpm`), redrawn only when the number to one decimal changes.
 * Builds that still carry a round 7 `center` keep their old picture (with the live tempo).
 */
function JogCentre({ p, deck, R, Rt, y, accent }: { p: JogPrim; deck: number; R: number; Rt: number; y: number; accent: string }) {
  const d = jogDisplay(p);
  const bpm = useDeckBpm(deck).toFixed(1);
  const turn = useRef<THREE.Group>(null!);
  const legacy = !p.display && (p.center === 'lcd' || p.center === 'screen-round') ? p.center : null;
  const kind = d?.kind ?? 'logo';
  const spins = !legacy && (kind === 'logo' || kind === 'led-ring');
  useFrame(() => { if (turn.current) turn.current.rotation.y = spins && live.play ? -jogAngle(deck) : 0; });
  const color = d?.color === 'deck' ? deckColor(deck) : JOG_DISPLAY_COLORS[d?.color ?? 'white'] ?? '#f4f6fa';
  const showsBpm = legacy ? true : !!d && (d.content === 'bpm' || d.content === 'waveform') && kind !== 'logo' && kind !== 'led-ring';
  // round 11 likeness: a screen showing the tempo, a waveform or art is a LIT colour screen (dark glass, art tile, gauge
  // arc, big figures in the display colour); legacy round 7 screens ('lcd', 'screen-round') too
  const lit = legacy ? true : !!d && litScreenFor(kind, d.content);
  const litShape = legacy === 'lcd' || kind === 'screen-small' ? 'small' : kind === 'screen-square' ? 'square' : 'round';
  const key = (lit ? 'lit:' : '') + (legacy ? `L:${legacy}:${accent}:${bpm}` : `${kind}:${d?.content}:${color}:${d?.color}:${d?.text}:${deck}:${showsBpm || lit ? bpm : ''}`);
  const tex = useOwnCanvas(512, 512, key, (ctx) => {
    if (lit) drawLitJogScreen(ctx, 512, { shape: litShape, content: legacy ? 'bpm' : d?.content ?? 'bpm', color: legacy ? accent : color, rainbow: !legacy && d?.color === 'rainbow', bpm, deck });
    else if (legacy) drawJogCenter(ctx, legacy, accent, bpm);
    else if (d) drawJogDisplay(ctx, 512, { kind, content: d.content, color, rainbow: d.color === 'rainbow', text: d.text, bpm, deck });
  });
  const mat = useGlassMat(tex, 1.3 * ((d?.brightness ?? 0.8) / 0.8), kind === 'logo' && !legacy);
  if (!d) return null;
  if (legacy === 'screen-round') {
    const Rs = Rt * 0.38;
    return (
      <group position-y={y}>
        {/* round 9: the bezel is an open ring (no cap under the glass): a cap 0.03 mm below the screen z-fought with it
            from far away (the comparison's top view showed a grey, blank deck 1 screen) */}
        <mesh geometry={lathe(`rscr9:${Math.round(Rs)}`, [[Rs + 1.7, 0], [Rs + 1.7, 0.8], [Rs + 1.1, 1.3], [Rs, 1.3], [Rs - 0.3, 1.05], [Rs - 0.3, 0.2]], 64)} material={roundBezel()} userData={NS} />
        <mesh geometry={disc(Rs - 0.25, 64)} position-y={1.08} userData={NS} material={mat} />
      </group>
    );
  }
  if (legacy === 'lcd') {
    return (
      <>
        <mesh geometry={disc(Rt * 0.39, 64)} position-y={y + 0.4} userData={NS} material={mat} />
        <mesh geometry={ringFlat(Rt * 0.39, Rt * 0.39 + 1.1, 64)} material={chrome()} position-y={y + 0.45} userData={NS} />
      </>
    );
  }
  const Rd = Math.max(6, Math.min(Rt - 3, d.size * R));
  if (kind === 'logo' || kind === 'led-ring') {
    return (
      <group ref={turn} position-y={y}>
        <mesh geometry={disc(Rd, 64)} material={mat} position-y={0.4} userData={NS} />
        <mesh geometry={ringFlat(Rd, Rd + 1.1, 64)} material={chrome()} position-y={0.45} userData={NS} />
      </group>
    );
  }
  if (kind === 'screen-square') {
    const side = Rd * Math.SQRT2 * 0.96;
    return (
      <group position-y={y}>
        <mesh geometry={lathe(`rsq9:${Math.round(Rd * 10)}`, [[Rd + 1.2, 0], [Rd + 1.2, 0.8], [Rd + 0.6, 1.2], [Rd, 1.2], [Rd, 0.7], [0, 0.7]], 64)} material={roundBezel()} userData={NS} />
        <mesh geometry={rrFlatGeo(side, side, Math.max(1, side * 0.08))} material={std('jog:sqframe', { color: '#020203', roughness: 0.3 })} position-y={1.22} userData={NS} />
        <mesh geometry={FLAT} material={mat} position-y={1.62} scale={[side - 1.2, 1, side - 1.2]} userData={NS} />
      </group>
    );
  }
  // small screen: the glass is 75 % of the display inside a wide bezel ring; round and split screens are glass to the edge
  const glass = kind === 'screen-small' ? Rd * 0.75 : Rd - 0.9;
  return (
    <group position-y={y}>
      <mesh geometry={lathe(`rscr9b:${Math.round(Rd * 10)}`, [[Rd + 0.6, 0], [Rd + 0.6, 0.8], [Rd, 1.3], [glass + 0.4, 1.3], [glass, 1.05], [glass, 0.2]], 64)} material={roundBezel()} userData={NS} />
      <mesh geometry={disc(glass, 64)} position-y={1.08} userData={NS} material={mat} />
    </group>
  );
}

/** rows of small lit dots round the side wall of a jog (round 8 `sideDots`): one instanced mesh */
function SideDots({ rows, color, R, at }: { rows: 1 | 2; color: string; R: number; at: (row: number) => { y: number; r: number } }) {
  const mat = useLed(color, true, { gain: 1.7, dim: 0, base: '#202024' });
  const circ = 2 * Math.PI * R, n = Math.max(12, Math.round(circ / 6));
  const spots = [0, 1].slice(0, rows).map(at);
  const sig = spots.map((s) => `${s.y.toFixed(2)}:${s.r.toFixed(2)}`).join('|');
  const obj = useMemo(() => {
    const m = new THREE.InstancedMesh(cached('geo:sidedot', () => new THREE.CircleGeometry(0.8, 12).rotateY(Math.PI / 2)), mat, n * spots.length);
    const q = new THREE.Quaternion(), v = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1), mm = new THREE.Matrix4();
    spots.forEach((s, row) => {
      for (let i = 0; i < n; i++) {
        const a = ((i + row * 0.5) / n) * Math.PI * 2;
        v.set(Math.cos(a) * (s.r + 0.45), s.y, Math.sin(a) * (s.r + 0.45));
        q.setFromAxisAngle(THREE.Object3D.DEFAULT_UP, -a);
        m.setMatrixAt(row * n + i, mm.compose(v, q, one));
      }
    });
    m.instanceMatrix.needsUpdate = true;
    m.userData.ns = 1;
    m.raycast = () => undefined;
    return m;
  }, [mat, n, sig]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => obj.dispose(), [obj]);
  return <primitive object={obj} />;
}

function Jog({ p, look, deck }: { p: JogPrim; look: Look; deck: number }) {
  const spin = useRef<THREE.Group>(null!);
  const head = useRef<THREE.Group>(null);
  useFrame((_, d) => {
    spin.current.rotation.y = live.play ? -jogAngle(deck) : 0;
    if (head.current) head.current.rotation.y = spin.current.rotation.y;
    const k = 1 - Math.exp(-Math.min(d, 0.05) * 7);
    if (colorFar(wallMat.color, tint.wall)) { wallMat.color.lerp(tint.wall, k); wake(); } else wallMat.color.copy(tint.wall);
    if (colorFar(topMat.color, tint.top)) { topMat.color.lerp(tint.top, k); wake(); } else topMat.color.copy(tint.top);
  });
  const R = p.diameter / 2;
  // round 8 `sink`: the wheel sits in a round well; `height` stays the height above the panel, so the wall simply reaches further down
  const sink = Math.max(0, Math.min(12, Number(p.sink) || 0));
  const H0 = p.motorized ? Math.max(p.height, 22) : p.height;
  const H = H0 + (sink > 0 ? sink + 1 : 0);
  const baseY = sink > 0 ? 0.2 - sink : 1.2;
  // round 7: the silver band round the edge. A motorized platter has always carried strobe dots; they are now a texture on the wall and on a real chamfer (visible from above), not hundreds of little spheres
  const rimKind = p.rim ?? (p.motorized ? 'strobe' : undefined);
  const band = rimKind && RIM_BANDS.includes(rimKind) ? (rimKind as RimBand) : null;
  const chW = band ? Math.min(6, Math.max(3, R * 0.065)) : 0, chH = band ? Math.min(5, H * 0.26) : 0;
  // round 8 `sideHeight`: a straight grip wall that high above the panel, then a bevel in to the top
  const shRaw = Number(p.sideHeight) || 0;
  const shW = !band && shRaw > 0 && shRaw < H0 - 2 ? shRaw + (sink > 0 ? sink : 0) : 0;
  const baseTaper = p.motorized ? R * 0.02 : Math.min(7, R * 0.075);
  const taper = band ? chW + 0.8 : shW ? Math.max(baseTaper, Math.min(R * 0.2, (H - shW) * 0.75)) : baseTaper;
  const Rt = R - taper;
  const vinyl = p.top === 'vinyl';
  const pc = hex(p.platterColor);
  const disp = jogDisplay(p);
  const legacyRound = !p.display && p.center === 'screen-round';
  // round 8 `ringMode`: one colour, the deck's colour, or a rainbow that runs once round the ring
  const rainbow = p.ringMode === 'rainbow';
  const ringColor = p.ringMode === 'deck' ? deckColor(deck) : p.ringColor ?? look.accent;
  const ringLed = useLed(rainbow ? '#ffffff' : ringColor, p.ring !== 'none', { gain: 1.8, dim: 0 });
  useEffect(() => {
    const want = rainbow ? rainbowRingTex() : null;
    if (ringLed.emissiveMap !== want) { ringLed.emissiveMap = want; ringLed.needsUpdate = true; wake(); }
  }, [rainbow, ringLed]);
  const headLed = useLed('#ffffff', !!p.playhead, { gain: 2.4, dim: 0, base: '#f4f4f6' });
  const glowColor = hex(p.underglowColor) ?? (rainbow ? '#b48cff' : ringColor);
  // round 12: the glow-in-the-dark piece: the one light that shines more in dark mode (and the only soft pool on the panel)
  const glowLed = useLed(glowColor, !!p.underglow, { gain: 1.1, dim: 0, base: '#0c0c0e', darkBoost: 0.8 });
  const wallColor = p.color ?? '#17171a';
  const fin = FINISH[p.rimFinish ?? ''];
  const metalWall = p.side === 'knurled' || p.motorized || !!band || (fin?.metalness ?? 0) >= 1;
  const circ = 2 * Math.PI * R;
  const prof: Array<[number, number]> = band
    ? [[R, 0], [R, H - chH], [R - chW, H - 0.5], [R - chW - 0.5, H - 0.1], [Rt - 1, H], [0, H]]
    : shW ? [[R, 0], [R, shW], [Rt + 0.3, H - 1.6], [Rt - 0.6, H - 0.6], [Rt - 1.8, H], [0, H]]
    : [[R, 0], [R, H * 0.1], [Rt, H - 1.6], [Rt - 0.6, H - 0.6], [Rt - 1.8, H], [0, H]];
  const gy1 = shW || H - 1.6;
  let wall: THREE.BufferGeometry;
  if (band) wall = lathe(`jog:b:${R}:${H}:${chW}:${chH}`, prof, 96);
  else if (p.side === 'ribbed') { const n = Math.round(circ / 3.6); wall = lathe(`jog:r:${R}:${H}:${taper}:${shW}`, prof, n * 4, { n, depth: 0.9, y0: H * 0.1, y1: gy1 }); }
  else if (p.side === 'finger-grooves') { const n = Math.max(8, Math.round(circ / 24)); wall = lathe(`jog:f:${R}:${H}:${taper}:${shW}`, prof, n * 12, { n, depth: Math.min(3.4, R * 0.045), y0: 0.01, y1: shW || H - 0.6, pow: 1.4 }); }
  else wall = lathe(`jog:s:${R}:${H}:${taper}:${shW}`, prof, 96);
  // colours tint through material.color (eased), so scrubbing a colour never draws or uploads a texture
  const knurlU = Math.round(circ / 2.4), knurlV = Math.round(H / 0.8);
  const metalTop = p.top === 'touch-metal' || p.top === 'brushed';
  const tintTop = !metalTop && p.top !== 'acrylic';
  // round 7: `platterColor` is honoured on every top (a touch-metal or acrylic top used to stay silver whatever the colour said)
  const topBase = pc ?? (tintTop ? p.color ?? (vinyl ? '#0c0c0e' : p.top === 'glass' ? '#060608' : '#1c1c1f') : '#ffffff');
  const tint = useRef({ wall: new THREE.Color(), top: new THREE.Color() }).current;
  tint.wall.set(band ? (hex(p.color) && luminance(p.color!) > 0.25 ? p.color! : '#c3c6cc') : p.side === 'knurled' || metalWall ? p.color ?? '#b9bcc3' : wallColor);
  tint.top.set(topBase);
  if (tintTop && p.top !== 'glass') tint.top.lerp(WHITE, vinyl ? 0.16 : p.top === 'textured' ? 0.07 : 0.3);
  else if (pc && p.top !== 'glass') tint.top.lerp(WHITE, 0.2); // the metal / acrylic canvases are light grey: lift a dark colour a little so the machining still shows
  const wallMat = useMemo(() => {
    const m = p.side === 'knurled'
      ? new THREE.MeshStandardMaterial({ metalness: 1, roughness: 0.42, bumpMap: knurlTex(circ / 2.4, 5 * (H / 16) * 1.6), bumpScale: 1.6 })
      : metalWall ? new THREE.MeshStandardMaterial({ metalness: 1, roughness: 0.34 })
      : new THREE.MeshStandardMaterial({ roughness: p.side === 'smooth' ? 0.32 : 0.62, metalness: p.side === 'smooth' ? 0.3 : 0 });
    // round 8 `rimFinish`: the surface of the side wall too
    if (fin) { m.roughness = fin.roughness; m.metalness = metalWall ? Math.max(0.85, fin.metalness) : 0.12; if (p.rimFinish === 'brushed') m.roughnessMap = brushedTex(); }
    m.color.copy(tint.wall);
    return m;
  }, [p.side, metalWall, knurlU, knurlV, p.rimFinish]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => wallMat.dispose(), [wallMat]);
  const hasCenter = !!disp;
  // a vinyl top is a record now (grooves on polar UVs, below): it needs no platter canvas; a glass top is plain black gloss
  const tt = vinyl || p.top === 'glass' ? null : jogTopTex(p.top, p.diameter, hasCenter);
  const topMat = useMemo(() => {
    let m: THREE.MeshStandardMaterial;
    if (p.top === 'glass') { m = new THREE.MeshPhysicalMaterial({ roughness: 0.05, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.02, specularIntensity: 1 }); m.userData.envK = 0.7; }
    else if (!tt) m = new THREE.MeshStandardMaterial({ roughness: 0.5 });
    else if (metalTop) { m = new THREE.MeshStandardMaterial({ map: tt.map, bumpMap: tt.bump, bumpScale: p.top === 'brushed' ? 0.3 : 0.12, metalness: 1, roughness: p.top === 'brushed' ? 0.36 : 0.42 }); m.userData.envK = 0.46; }
    else if (p.top === 'vinyl') m = new THREE.MeshPhysicalMaterial({ map: tt.map, bumpMap: tt.bump, bumpScale: 0.6, metalness: 0.2, roughness: 0.36, clearcoat: 0.35, clearcoatRoughness: 0.3, sheen: 0.4 });
    else if (p.top === 'acrylic') m = new THREE.MeshPhysicalMaterial({ map: tt.map, transparent: true, opacity: 0.46, roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.03 });
    else m = new THREE.MeshStandardMaterial({ map: tt.map, bumpMap: tt.bump, bumpScale: 1.6, roughness: 0.7 });
    m.color.copy(tint.top);
    return m;
  }, [p.top, tt]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => {
    if (topMat.userData.envK !== undefined) envMats.add(topMat);
    return () => { envMats.delete(topMat); topMat.dispose(); };
  }, [topMat]);
  const darkTop = pc ? luminance(pc) < 0.4 : p.top === 'acrylic' ? false : metalTop ? false : luminance(topBase) < 0.4;
  const engTex = p.engraving ? jogEngraveTex(p.engraving, darkTop) : null;
  const engMat = useMemo(() => engTex && new THREE.MeshStandardMaterial({ map: engTex, transparent: true, roughness: 0.7, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }), [engTex]);
  useEffect(() => () => engMat?.dispose(), [engMat]);
  const markW = Math.max(2, R * 0.045);
  const markMat = darkTop ? markMatLight() : std('jogmark:d', { color: '#141417', roughness: 0.45 });
  const dimpleKey = `dimple:${R}:${H}:${taper}:${p.motorized}`;
  const dots = rimKind === 'dimpled' || (!band && rimKind !== 'plain' && (p.side === 'dimpled' || p.motorized));
  // record on the platter: optional felt slipmat showing round the edge, the grooved record, a plain centre (or the round screen)
  const Rtop = Rt - 1.7;
  const slip = vinyl ? hex(p.slipmat) : undefined;
  const Rrec = slip ? Rtop - Math.max(2.6, R * 0.035) : Rtop;
  const recY = H + 0.14 + (slip ? 1.0 : 0);
  const Rs = Rt * 0.38;
  const Rdisp = disp ? Math.max(6, Math.min(Rt - 3, disp.size * R)) : 0;
  const Rlab = legacyRound ? Rs + Math.max(4, R * 0.07) : !p.display && hasCenter ? Rt * 0.39 : hasCenter ? Rdisp + Math.max(2, R * 0.03) : Rtop * 0.34;
  const recCol = pc ?? p.color ?? '#0b0b0d';
  const topY = vinyl ? recY + (slip ? 1.25 : 0.02) : H + 0.14;
  // round 8 paper label disc (33 % of the diameter); under a centre display it shows as a ring round it
  const labelR = Math.min(Rtop - 2, p.diameter * 0.165);
  const labelMat = p.labelDisc ? cached(`mat:joglabel:${p.labelDisc}:${p.labelColor ?? look.accent}:${p.labelText ?? ''}`, () => new THREE.MeshStandardMaterial({ map: jogLabelTex(p.labelDisc!, hex(p.labelColor) ?? look.accent, p.labelText ?? ''), roughness: 0.75 })) : null;
  // round 8 marker: a 3 mm stripe from the label (or 20 % radius) to the rim, or an 8 mm sticker at 85 % radius, both at 12 o'clock
  const mCol = hex(p.markerColor) ?? '#f6f6f8';
  const mMat = p.marker ? std(`jogmark2:${mCol}`, { color: mCol, emissive: mCol, emissiveIntensity: 0.3, roughness: 0.45 }) : null;
  const m0 = p.labelDisc ? labelR : Math.max(R * 0.2, hasCenter ? Rdisp + 2 : 0), m1 = Rtop - 1;
  // where a side-wall dot row sits: centred on the straight (or sloped) grip wall
  const wallTop = band ? H - chH : shW || H - 1.6, wallBot = sink > 0 ? sink + 1.2 : 0.6;
  const radiusAt = (y: number): number => (band || y <= (shW || H * 0.1) ? R : R + (Rt - R) * Math.min(1, (y - (shW || H * 0.1)) / Math.max(0.1, H - 1.6 - (shW || H * 0.1))));
  const dotRow = (row: number): { y: number; r: number } => {
    const yc = (wallBot + wallTop) / 2 + (p.sideDots === 2 ? (row - 0.5) * 3.5 : 0);
    return { y: yc, r: radiusAt(yc) };
  };
  const makeDots = (): THREE.InstancedMesh => {
    const mats: THREE.Matrix4[] = [];
    const rows = p.motorized ? 4 : Math.max(2, Math.round(H / 6.5));
    const rad = p.motorized ? 0.9 : Math.min(1.9, H / (rows * 3.2));
    const per = Math.round(circ / (p.motorized ? 4.2 : rad * 3.4));
    const q = new THREE.Quaternion(), s = new THREE.Vector3(), v = new THREE.Vector3();
    for (let r = 0; r < rows; r++) {
      const t = p.motorized ? 0.22 + (r / (rows - 1)) * 0.56 : (r + 0.75) / (rows + 0.5);
      const y = H * 0.1 + (H - 1.6 - H * 0.1) * t;
      const rr = R + (Rt - R) * t;
      const n = p.motorized ? Math.round(per * (1 - r * 0.045)) : per;
      for (let i = 0; i < n; i++) {
        const a = ((i + (r % 2) * 0.5) / n) * Math.PI * 2;
        v.set(Math.cos(a) * rr, y, Math.sin(a) * rr);
        q.setFromAxisAngle(THREE.Object3D.DEFAULT_UP, -a);
        s.set(rad * 0.55, rad, rad);
        mats.push(new THREE.Matrix4().compose(v, q, s));
      }
    }
    return instanced(dimpleKey, SPHERE, p.motorized ? chrome() : std('dimple', { color: '#3a3b40', roughness: 0.5, metalness: 0.2 }), mats);
  };
  const rimCol = hex(p.rimColor);
  const rimRing = rimCol || fin ? std(`jogrim:${rimCol ?? ''}:${p.rimFinish ?? ''}`, { color: rimCol ?? '#dfe2e8', metalness: fin?.metalness ?? 1, roughness: fin?.roughness ?? 0.16 }) : chrome();
  return (
    <>
      {p.ring === 'led-ring' && <mesh geometry={ringFlat(R + 1.2, R + 3.4, 96)} material={ringLed} position-y={0.5} userData={NS} />}
      {p.ring === 'halo' && <mesh geometry={ringFlat(R - 2, R + 7, 96)} material={ringLed} position-y={0.45} userData={NS} />}
      {/* round 8 underglow: a soft pool of light on the panel, a little wider than the wheel */}
      {p.underglow && <mesh geometry={ringFlat(R + 0.6, R + 6, 96)} material={glowLed} position-y={0.4} userData={NS} />}
      {p.underglow && <Halo w={p.diameter * 1.42} d={p.diameter * 1.42} color={glowColor} k={1.3} y={0.35} darkBoost={1.9} />}
      {/* round 8 playhead: one bright light on the base ring that travels round with the track in Play */}
      {p.playhead && (
        <group ref={head}>
          <mesh geometry={rrBox(3.2, 2.6, 0.5, 0.8, 0.2, 1)} material={headLed} position={[0, 0.55, -(R + 2.3)]} userData={NS} />
        </group>
      )}
      {sink > 0
        ? <mesh geometry={ringFlat(R + 0.1, R + 3, 96)} material={std('jog:well', { color: '#030304', roughness: 0.92 })} position-y={0.22} userData={NS} />
        : <mesh geometry={lathe(`jogbase:${R}`, [[R + 0.9, 0], [R + 0.9, 1.2], [R - 2, 1.6], [0, 1.6]], 96)} material={darkPlastic()} />}
      <group position-y={baseY}>
        <group ref={spin}>
          <mesh geometry={wall} material={wallMat} />
          {dots && <Instances k={dimpleKey} make={makeDots} />}
          {p.sideDots && <SideDots rows={p.sideDots === 2 ? 2 : 1} color={hex(p.sideDotsColor) ?? '#ffffff'} R={R} at={dotRow} />}
          {p.top === 'acrylic' && <mesh geometry={disc(Rt - 3, 64)} material={ringLed} position-y={H - 2.2} userData={NS} />}
          {band && (
            <>
              <mesh geometry={rimBandGeo(R + 0.04, R + 0.04, Math.min(H * 0.14, 2.4) + (sink > 0 ? sink : 0), H - chH - 0.35, rimRepeat(band, circ), band === 'knurled' ? 2 : 1)} material={rimMat(band, rimCol, p.rimFinish)} userData={NS} />
              <mesh geometry={rimBandGeo(R + 0.03, R - chW + 0.03, H - chH, H - 0.47, rimRepeat(band, circ), band === 'knurled' ? 1 : 0.5)} material={rimMat(band, rimCol, p.rimFinish)} userData={NS} />
            </>
          )}
          {!vinyl && <mesh geometry={disc(Rtop, 96)} material={topMat} position-y={H + 0.14} userData={NS} />}
          {vinyl && (
            <>
              {slip && <mesh geometry={lathe(`slip:${Rtop}`, [[Rtop, 0], [Rtop, 0.55], [Rtop - 0.6, 1], [0, 1]], 96)} material={feltMat(slip)} position-y={H + 0.1} userData={NS} />}
              {slip && <mesh geometry={lathe(`recedge2:${Rrec}`, [[Rrec - 0.5, 0], [Rrec, 0.4], [Rrec, 0.9], [Rrec - 0.5, 1.27]], 96)} material={std('vinyledge', { color: '#060607', roughness: 0.25 })} position-y={recY} userData={NS} />}
              <mesh geometry={polarRing(Rlab - 0.6, Rrec - 0.35)} material={grooveMat(recCol)} position-y={topY} userData={NS} />
              {hasCenter && <mesh geometry={disc(Rlab, 64)} material={std('vinyl:deadwax', { color: '#0c0c0e', roughness: 0.34, metalness: 0.1 })} position-y={topY + 0.01} userData={NS} />}
            </>
          )}
          <mesh geometry={ringFlat(Rt - 2.5, Rt - 1.55, 96)} material={rimRing} position-y={H + 0.16} userData={NS} />
          {engMat && <mesh geometry={disc(vinyl ? Rrec - 0.4 : Rt - 1.7, 48)} material={engMat} position-y={topY + 0.03} userData={NS} />}
          {labelMat && <mesh geometry={disc(labelR, 64)} material={labelMat} position-y={topY + 0.025} userData={NS} />}
          {/* position marker: turns with the platter, so a playing deck is obvious on any colour */}
          {mMat && p.marker === 'stripe' && <mesh geometry={rrBox(3, Math.max(4, m1 - m0), 0.3, 1.2, 0.08, 1)} material={mMat} position={[0, topY + 0.04, -(m0 + m1) / 2]} userData={NS} />}
          {mMat && p.marker === 'sticker' && <mesh geometry={disc(4, 24)} material={mMat} position={[0, topY + 0.05, -R * 0.85]} userData={NS} />}
          {!p.marker && !(vinyl && (slip || legacyRound)) && <mesh geometry={rrBox(markW, Rt * 0.26, 0.3, markW * 0.45, 0.08, 1)} material={markMat} position={[0, topY + 0.01, (p.engraving ? 1 : -1) * Rt * 0.74]} userData={NS} />}
          {!hasCenter && !p.labelDisc && p.top !== 'vinyl' && !p.motorized && (
            <>
              <mesh geometry={lathe(`jogcap:${Math.round(Rt)}`, [[Rt * 0.2, 0], [Rt * 0.2, 0.7], [Rt * 0.2 - 0.7, 1.3], [Rt * 0.1, 1.05], [0, 1]], 48)} material={darkGloss()} position-y={H} />
              <mesh geometry={ringFlat(Rt * 0.2, Rt * 0.2 + 0.9, 64)} material={chrome()} position-y={H + 0.18} userData={NS} />
              <mesh geometry={disc(Math.max(1, Rt * 0.022), 16)} material={markMatLight()} position={[0, H + 1.12, -Rt * 0.12]} userData={NS} />
            </>
          )}
          {vinyl && !hasCenter && !p.labelDisc && <mesh geometry={disc(Rlab, 48)} material={cached('mat:vinyllabel', () => new THREE.MeshStandardMaterial({ map: vinylLabelTex(), roughness: 0.7 }))} position-y={topY + 0.02} userData={NS} />}
        </group>
        {/* round 11: on a record (vinyl top) every centre display sits on the record, not under it (the Performer and Four
            screens were hidden under the dead-wax disc and read as flat grey discs) */}
        {hasCenter && <JogCentre p={p} deck={deck} R={R} Rt={Rt} y={topY} accent={ringColor} />}
        {(vinyl || p.motorized) && !hasCenter && <mesh geometry={lathe('spindle', [[3.4, 0], [3.4, 5], [2.4, 6.4], [0, 6.6]], 20)} material={chrome()} position-y={vinyl ? topY - 0.1 : H} />}
      </group>
    </>
  );
}

/* ------------------------------ screen / meter / strip / switch ------------------------------ */

/** a deck screen whose picture carries the tempo: its own canvas, redrawn in place when the live BPM (one decimal) changes */
function LiveScreenMat({ p, look, deck, children }: { p: ScreenPrim; look: Look; deck: number; children: (m: THREE.Material) => ReactNode }) {
  const bpm = useDeckBpm(deck).toFixed(1);
  const round = p.shape === 'round';
  const [W, H] = round ? [512, 512] : screenCanvasSize(p.w, p.h);
  const tex = useOwnCanvas(W, H, `${p.content}:${look.accent}:${bpm}:${round}`, (ctx) => (round ? drawJogCenter(ctx, 'screen-round', look.accent, bpm) : drawScreen(ctx, W, H, p.content, look.accent, bpm)));
  const mat = useGlassMat(tex, round ? 1.3 : 1.25);
  return <>{children(mat)}</>;
}

function Screen({ p, look, deck }: { p: ScreenPrim; look: Look; deck: number }) {
  const W = p.w + p.bezel * 2, D = p.h + p.bezel * 2;
  const tilt = p.tilt * D2R;
  const T = D * Math.tan(tilt) + 1.4;
  if (p.shape === 'round') {
    const Rr = Math.max(4, Math.min(Number(p.w) || 8, Number(p.h) || Number(p.w) || 8) / 2), bz = Math.max(0.8, Number(p.bezel) || 0);
    return (
      <>
        <mesh geometry={lathe(`rscr2:${Math.round(Rr * 10)}:${bz}`, [[Rr + bz, 0], [Rr + bz, 1.1], [Rr + bz * 0.6, 1.6], [Rr, 1.6], [Rr - 0.3, 1.35], [0, 1.35]], 64)} material={roundBezel()} />
        <LiveScreenMat p={p} look={look} deck={deck}>{(m) => <mesh geometry={disc(Rr - 0.25, 64)} position-y={1.38} userData={NS} material={m} />}</LiveScreenMat>
      </>
    );
  }
  const textual = p.content === 'text';
  const inkCol = hex(p.color) ?? '#f2f4f8';
  const mat = textual
    ? cachedBig(`screenmat:text:${p.text}:${p.lines}:${inkCol}:${Math.round(p.w)}:${Math.round(p.h)}`, () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#000', emissive: '#fff', emissiveMap: textScreenTex(String(p.text ?? ''), p.lines ?? 1, inkCol, p.w, p.h), emissiveIntensity: 1.15, roughness: 0.2, clearcoat: 0.5, clearcoatRoughness: 0.06 }), 0.14))
    : screenShowsBpm(p.content) ? null
    : cachedBig(`screenmat:${p.content}:${Math.round(p.w)}:${Math.round(p.h)}:${look.accent}`, () =>
    dimEnv(new THREE.MeshPhysicalMaterial({ color: '#000', emissive: '#fff', emissiveMap: screenTex(p.content, p.w, p.h, look.accent), emissiveIntensity: 1.25, roughness: 0.2, clearcoat: 0.5, clearcoatRoughness: 0.06 }), 0.14));
  const glass = (m: THREE.Material): ReactNode => <mesh geometry={FLAT} material={m} position-y={T + 0.04} scale={[p.w, 1, p.h]} userData={NS} />;
  return (
    <group position={[0, 1.4, D / 2]} rotation-x={tilt}>
      <group position={[0, -T, -D / 2]}>
        <mesh geometry={rrBox(W, D, T, 2.2, 0.5, 3)} material={cached('mat:bezel', () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#08080a', roughness: 0.22, clearcoat: 0.8 }), 0.3))} />
        {mat ? glass(mat) : <LiveScreenMat p={p} look={look} deck={deck}>{glass}</LiveScreenMat>}
        {p.bezel >= 1.2 && <mesh geometry={bandGeo(W - 0.3, D - 0.3, 2.1, Math.min(p.bezel * 0.55, 1.6))} material={bezelLip()} position-y={T + 0.3} userData={NS} />}
      </group>
    </group>
  );
}

const bezelLip = (): THREE.Material => cached('mat:bezellip', () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#101013', roughness: 0.35, clearcoat: 0.6, clearcoatRoughness: 0.2 }), 0.4));
/** a low raised frame (rounded-rectangle ring, 0.5 mm tall) */
function bandGeo(w: number, d: number, r: number, t: number): THREE.BufferGeometry {
  return cached(`band3d:${Math.round(w * 10)}:${Math.round(d * 10)}:${r}:${Math.round(t * 100)}`, () => {
    const sh = new THREE.Shape();
    const rr = (s: THREE.Path, ww: number, dd: number, rad: number): void => {
      const x = -ww / 2, y = -dd / 2;
      s.moveTo(x + rad, y); s.lineTo(x + ww - rad, y); s.absarc(x + ww - rad, y + rad, rad, -Math.PI / 2, 0, false);
      s.lineTo(x + ww, y + dd - rad); s.absarc(x + ww - rad, y + dd - rad, rad, 0, Math.PI / 2, false);
      s.lineTo(x + rad, y + dd); s.absarc(x + rad, y + dd - rad, rad, Math.PI / 2, Math.PI, false);
      s.lineTo(x, y + rad); s.absarc(x + rad, y + rad, rad, Math.PI, Math.PI * 1.5, false);
    };
    rr(sh, w, d, r);
    const hole = new THREE.Path();
    rr(hole, w - 2 * t, d - 2 * t, Math.max(0.3, r - t));
    sh.holes.push(hole);
    const g = new THREE.ExtrudeGeometry(sh, { depth: 0.3, bevelEnabled: true, bevelThickness: 0.12, bevelSize: 0.12, bevelOffset: -0.12, bevelSegments: 1, curveSegments: 6 });
    g.rotateX(-Math.PI / 2);
    return g;
  });
}

const METER_COLORS = ['#25e860', '#f5a81c', '#f2362c'].map((c) => new THREE.Color(c));
const METER_OFF = new THREE.Color('#d8dade');

function NeedleMeter({ p }: { p: MeterPrim }) {
  const mat = cachedBig(`needlemat:${Math.round(p.w)}:${Math.round(p.h)}`, () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#000', emissive: '#fff', emissiveMap: needleMeterTex(p.w, p.h), emissiveIntensity: 0.85, roughness: 0.15, clearcoat: 1, clearcoatRoughness: 0.05 }), 0.2));
  return (
    <>
      <mesh geometry={rrBox(p.w + 3, p.h + 3, 1.6, 1.4, 0.4, 2)} material={darkPlastic()} />
      <mesh geometry={FLAT} material={mat} position-y={1.64} scale={[p.w, 1, p.h]} userData={NS} />
    </>
  );
}

/**
 * An LED level meter as real club gear has it (round 9): a ladder of separate small round LEDs set into the panel, with
 * the panel showing between them, not a bar in a slot. Unlit LEDs read as pale dots; lit ones glow.
 */
function Meter({ p }: { p: MeterPrim }) {
  const vert = p.orientation === 'vertical';
  const len = vert ? p.h : p.w, wid = vert ? p.w : p.h;
  // round 8: one colour for every segment (white, blue or green on some club gear)
  const one = hex(p.color);
  const { n, cols, pitch, dot } = meterDots(p);
  const obj = useMemo(() => {
    const m = new THREE.InstancedMesh(CYL, basic('meterseg', { toneMapped: false }), n * cols);
    const mat = new THREE.Matrix4(), c = new THREE.Color();
    const cw = (wid - 1.2) / cols;
    for (let col = 0; col < cols; col++) for (let i = 0; i < n; i++) {
      const along = -len / 2 + 1 + pitch * (i + 0.5), across = -wid / 2 + 0.6 + cw * (col + 0.5);
      mat.makeScale(dot / 2, 0.36, dot / 2);
      mat.setPosition(vert ? across : along, 0.42, vert ? -along : across);
      m.setMatrixAt(col * n + i, mat);
      const f = i / n;
      if (one) c.set(one); else c.copy(METER_COLORS[f > 0.86 ? 2 : f > 0.66 ? 1 : 0]);
      // unlit LEDs are pale dots in the panel (a tint of their colour), lit ones full colour
      if (f > 0.62 - col * 0.1) c.lerp(METER_OFF, 0.86).multiplyScalar(0.34);
      m.setColorAt(col * n + i, c);
    }
    m.userData.ns = 1;
    return m;
  }, [n, cols, len, wid, vert, one, pitch, dot]);
  useEffect(() => () => obj.dispose(), [obj]);
  return (
    <>
      {/* a thin dark print under the ladder (the LEDs sit in the panel, not in a slot) */}
      <mesh geometry={rrFlatGeo(Math.max(1, p.w - 0.4), Math.max(1, p.h - 0.4), Math.min(p.w, p.h) * 0.3)} material={std('meter:print', { color: '#060607', roughness: 0.6 })} position-y={0.05} userData={NS} />
      <primitive object={obj} />
    </>
  );
}

function TouchStrip({ p, look }: { p: TouchStripPrim; look: Look }) {
  const vert = p.orientation === 'vertical';
  const n = Math.max(3, Math.round(p.length / 8));
  const obj = useMemo(() => {
    const m = new THREE.InstancedMesh(CYL, basic('stripdot', { toneMapped: false }), n);
    const mat = new THREE.Matrix4(), c = new THREE.Color();
    for (let i = 0; i < n; i++) {
      const t = -p.length / 2 + (p.length * (i + 0.5)) / n;
      mat.makeScale(0.7, 0.2, 0.7); mat.setPosition(t, 1.32, 0);
      m.setMatrixAt(i, mat);
      c.set(look.accent); if (i / n > 0.45) c.multiplyScalar(0.12);
      m.setColorAt(i, c);
    }
    m.userData.ns = 1;
    return m;
  }, [n, p.length, look.accent]);
  return (
    <group rotation-y={vert ? Math.PI / 2 : 0}>
      <mesh geometry={rrBox(p.length, p.w, 1.2, Math.min(2, p.w / 2 - 0.1), 0.3, 2)} material={cached('mat:strip', () => dimEnv(new THREE.MeshPhysicalMaterial({ color: '#060607', roughness: 0.1, clearcoat: 1 }), 0.25))} />
      {p.leds && <primitive object={obj} />}
    </group>
  );
}

function Switch({ p }: { p: SwitchPrim }) {
  if (p.style === 'toggle') {
    return (
      <>
        <mesh geometry={lathe('tognut', [[4.2, 0], [4.2, 1.6], [3, 2], [2.6, 3.4], [0, 3.4]], 6)} material={chrome()} />
        <group position-y={2.4} rotation-x={-0.36}>
          <mesh geometry={lathe('togbat', [[1.3, 0], [1.9, 8.4], [1.5, 9.4], [0, 9.6]], 16)} material={chrome()} />
        </group>
      </>
    );
  }
  if (p.style === 'slide') {
    return (
      <>
        <mesh geometry={rrBox(p.w, p.h, 0.6, 1, 0.15, 1)} material={darkPlastic()} />
        <mesh geometry={rrBox(p.w * 0.42, p.h * 0.72, 2.6, 0.6, 0.3, 2)} material={chrome()} position-x={-p.w * 0.2} />
      </>
    );
  }
  if (p.style === 'slot' && (p.media === 'jack-6.35' || p.media === 'jack-3.5' || p.media === 'xlr' || p.media === 'combo')) {
    // round 8 panel socket (headphones, mic): a metal nut and flange round a dark opening; xlr / combo show the three pin holes
    const Rf = Math.max(3, Math.min(p.w, p.h) / 2), xlr = p.media === 'xlr' || p.media === 'combo';
    const hole = p.media === 'jack-3.5' ? 1.8 : p.media === 'jack-6.35' ? 3.3 : Rf * 0.62;
    return (
      <>
        <mesh geometry={lathe(`sock:${Math.round(Rf * 10)}`, [[Rf, 0], [Rf, 0.9], [Rf - 0.6, 1.4], [hole + 0.8, 1.4], [hole, 1.1], [0, 1.1]], 6 * 6)} material={chrome()} />
        <mesh geometry={disc(hole, 32)} material={std('slot:dark', { color: '#020203', roughness: 0.9 })} position-y={1.15} userData={NS} />
        {xlr && [0, 1, 2].map((i) => <mesh key={i} geometry={disc(0.7, 10)} material={std('sock:pin', { color: '#8a8d93', metalness: 1, roughness: 0.4 })} position={[Math.cos(i * 2.1 + 0.5) * hole * 0.5, 1.2, Math.sin(i * 2.1 + 0.5) * hole * 0.5]} userData={NS} />)}
        {p.media === 'combo' && <mesh geometry={disc(1.8, 24)} material={std('sock:jack', { color: '#2a2a2e', roughness: 0.5 })} position-y={1.22} userData={NS} />}
      </>
    );
  }
  if (p.style === 'slot') {
    // media slot: a dark opening with a bright chamfer and the contact tongue (USB) or the card edge (SD) inside
    return (
      <>
        <mesh geometry={rrBox(p.w + 2, p.h + 2, 0.5, 1.2, 0.2, 1)} material={chrome()} />
        <mesh geometry={rrFlatGeo(p.w, p.h, 0.7)} material={std('slot:dark', { color: '#020203', roughness: 0.9 })} position-y={0.52} userData={NS} />
        <mesh geometry={BOX} material={p.media === 'usb' ? std('slot:tongue', { color: '#e8e8ec', roughness: 0.5 }) : std('slot:card', { color: '#2a3550', roughness: 0.5 })} position={[0, 0.3, p.media === 'usb' ? p.h * 0.12 : 0]} scale={[p.w * 0.78, 0.5, p.h * (p.media === 'usb' ? 0.3 : 0.5)]} userData={NS} />
      </>
    );
  }
  if (p.style === 'joystick') {
    const R = Math.max(3, Math.min(p.w, p.h) / 2);
    return (
      <>
        <mesh geometry={lathe(`joyboot:${R}`, [[R * 1.25, 0], [R * 1.25, 0.8], [R * 0.9, 2.2], [R * 0.45, 3], [0, 3]], 32)} material={darkPlastic()} />
        <mesh geometry={lathe(`joystick:${R}`, [[R * 0.3, 0], [R * 0.3, 7], [R * 0.85, 7.6], [R, 9], [R * 0.9, 10.4], [R * 0.5, 10], [0, 9.8]], 32)} material={soft('cap')} position-y={2.6} />
      </>
    );
  }
  if (p.style === 'lever') {
    const long = Math.max(p.w, p.h), across = Math.min(p.w, p.h), vert = p.h >= p.w;
    return (
      <group rotation-y={vert ? 0 : Math.PI / 2}>
        <mesh geometry={rrBox(across, long, 0.8, across * 0.4, 0.2, 2)} material={darkPlastic()} />
        <mesh geometry={rrFlatGeo(Math.max(1.6, across * 0.28), long - 5, 0.8)} material={std('slot:dark', { color: '#020203', roughness: 0.9 })} position-y={0.82} userData={NS} />
        <group position={[0, 0.6, long * 0.18]} rotation-x={-0.3}>
          <mesh geometry={lathe('leverbat', [[1.6, 0], [1.9, 11], [2.9, 12.5], [2.9, 15], [2, 16.2], [0, 16.4]], 20)} material={chrome()} />
        </group>
      </group>
    );
  }
  if (p.style === 'rotary') {
    const R = Math.min(p.w, p.h) / 2;
    return (
      <group rotation-y={0.6}>
        <mesh geometry={lathe(`rot:${R}`, [[R, 0], [R, 5], [R * 0.9, 9], [R * 0.84, 10], [0, 10]], 10 * 8, { n: 10, depth: 0.6, y0: 0.01, y1: 9 })} material={soft('cap')} />
        <mesh geometry={BOX} material={white()} position={[0, 10.03, -R * 0.45]} scale={[1.3, 0.24, R * 0.8]} />
      </group>
    );
  }
  if (p.flat) {
    // round 8 flat paddle: a wide flat lever lying across a square gloss well (w x h is the well)
    return (
      <>
        <mesh geometry={rrBox(p.w, p.h, 0.9, Math.min(3, p.w * 0.12), 0.3, 2)} material={darkGloss()} />
        <mesh geometry={rrBox(p.w * 0.84, Math.min(8, p.h * 0.32), 2.6, 1.4, 0.7, 3)} material={alu()} position-y={0.9} />
      </>
    );
  }
  return (
    <>
      <mesh geometry={rrBox(p.w, p.h, 1, 2, 0.25, 2)} material={darkPlastic()} />
      <group position-y={0.6} rotation-x={-0.24}>
        <mesh geometry={rrBox(p.w * 0.62, 5, 13, 1.6, 0.8, 3)} material={alu()} />
      </group>
    </>
  );
}

/* ------------------------------ play mode ------------------------------ */

const PLAYABLE = new Set(['button', 'pad', 'knob', 'encoder', 'fader', 'jog', 'touchstrip', 'switch']);

/** eases a cap ~1 mm into the plate while its control is held in play mode */
function usePressSink(key: string): React.RefObject<THREE.Group | null> {
  const ref = useRef<THREE.Group>(null);
  useFrame((_, d) => {
    const g = ref.current;
    if (!g) return;
    const goal = live.play && pressed.has(key) ? -1 : 0;
    if (g.position.y !== goal) {
      g.position.y += (goal - g.position.y) * (1 - Math.exp(-Math.min(d, 0.05) * 40));
      if (Math.abs(g.position.y - goal) < 0.005) g.position.y = goal;
      wake();
    }
  });
  return ref;
}

const pv = new THREE.Vector3();
/** invisible hit volume over one control: in play mode the pointer operates the control instead of selecting the module */
function PlayHit({ rp, w, d }: { rp: ResolvedPrimitive; w: number; d: number }) {
  const camera = useThree((s) => s.camera);
  const gl = useThree((s) => s.gl);
  const p = rp.prim;
  const round = p.kind === 'jog' || p.kind === 'knob' || p.kind === 'encoder';
  const h = p.kind === 'jog' ? Math.max(p.height, p.motorized ? 22 : 0) + 3 : p.kind === 'knob' || p.kind === 'encoder' ? p.height + 1 : p.kind === 'fader' ? 14 : p.kind === 'switch' ? 10 : 6;
  const onDown = (e: ThreeEvent<PointerEvent>): void => {
    if (e.button !== 0) return;
    e.stopPropagation();
    const key = rp.key, id = e.pointerId, el = gl.domElement;
    const api = usePlay.getState();
    if (stageHandles.controls) stageHandles.controls.enabled = false;
    try { el.setPointerCapture(id); } catch { /* pointer already gone */ }
    const rect = el.getBoundingClientRect();
    const mount = e.eventObject.parent!;
    mount.updateWorldMatrix(true, false);
    const toScreen = (x: number, y: number, z: number): [number, number] => {
      pv.set(x, y, z).applyMatrix4(mount.matrixWorld).project(camera);
      return [rect.left + ((pv.x + 1) / 2) * rect.width, rect.top + ((1 - pv.y) / 2) * rect.height];
    };
    // screen-space travel axis (value 0 -> value 1) for linear controls
    let ax = 0, ay = 0, len2 = 1;
    if (p.kind === 'fader' || p.kind === 'touchstrip') {
      const t = (p.kind === 'fader' ? p.travel : p.length) / 2;
      const along = p.orientation === 'vertical';
      const a = along ? toScreen(0, 0, t) : toScreen(-t, 0, 0), b = along ? toScreen(0, 0, -t) : toScreen(t, 0, 0);
      ax = b[0] - a[0]; ay = b[1] - a[1]; len2 = Math.max(1, ax * ax + ay * ay);
    }
    const centre = p.kind === 'jog' ? toScreen(0, h, 0) : [0, 0];
    let lx = e.clientX, ly = e.clientY;
    let la = Math.atan2(ly - centre[1], lx - centre[0]);
    pressed.add(key);
    api.press(key);
    el.style.cursor = p.kind === 'button' || p.kind === 'pad' || p.kind === 'switch' ? 'pointer' : 'grabbing';
    const move = (ev: PointerEvent): void => {
      if (ev.pointerId !== id) return;
      const dx = ev.clientX - lx, dy = ev.clientY - ly;
      lx = ev.clientX; ly = ev.clientY;
      if (p.kind === 'fader' || p.kind === 'touchstrip') { const dv = (dx * ax + dy * ay) / len2; if (dv) usePlay.getState().turn(key, dv); }
      else if (p.kind === 'knob' || p.kind === 'encoder') { if (dy) usePlay.getState().turn(key, -dy / 150); }
      else if (p.kind === 'jog') {
        if (Math.hypot(lx - centre[0], ly - centre[1]) < 6) return; // too close to the spindle for a stable angle
        const a = Math.atan2(ly - centre[1], lx - centre[0]);
        let da = a - la;
        if (da > Math.PI) da -= Math.PI * 2; else if (da < -Math.PI) da += Math.PI * 2;
        la = a;
        if (da) usePlay.getState().turn(key, da);
      }
    };
    const up = (ev: Event): void => {
      if (ev.type !== 'blur' && (ev as PointerEvent).pointerId !== id) return;
      window.removeEventListener('pointermove', move);
      window.removeEventListener('pointerup', up);
      window.removeEventListener('pointercancel', up);
      window.removeEventListener('blur', up);
      try { if (el.hasPointerCapture(id)) el.releasePointerCapture(id); } catch { /* already released */ }
      if (stageHandles.controls) stageHandles.controls.enabled = true;
      el.style.cursor = '';
      pressed.delete(key);
      usePlay.getState().release(key);
    };
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', up);
    window.addEventListener('pointercancel', up);
    window.addEventListener('blur', up);
  };
  return (
    <mesh visible={false} geometry={round ? CYL : BOX} position-y={h / 2} scale={round ? [w / 2, h, d / 2] : [w, h, d]} userData={NS}
      onPointerDown={onDown}
      onPointerOver={(e) => { e.stopPropagation(); if (!pressed.size) gl.domElement.style.cursor = 'pointer'; }}
      onPointerOut={() => { if (!pressed.size) gl.domElement.style.cursor = ''; }}
      onClick={(e) => e.stopPropagation()} />
  );
}

/* ------------------------------ dispatcher ------------------------------ */

const KNOWN = new Set(['button', 'pad', 'knob', 'encoder', 'fader', 'jog', 'screen', 'meter', 'touchstrip', 'switch', 'tonearm', 'xypad']);

export const PrimView = memo(function PrimView({ rp, ox, oy, look, deck }: { rp: ResolvedPrimitive; ox: number; oy: number; look: Look; deck: number }) {
  const play = usePlay((s) => s.enabled);
  const p = rp.prim;
  // labels are printed, and a kind this build of the scene does not know (newer data) is skipped quietly
  if (!p || !KNOWN.has(p.kind)) return null;
  const e = primExtent(p) ?? { w: 1, h: 1 };
  const sy = p.kind === 'jog' || p.kind === 'knob' || p.kind === 'encoder' ? p.height : 1;
  let node: ReactNode = null;
  switch (p.kind) {
    case 'button': node = <Button p={p} look={look} k={rp.key} />; break;
    case 'pad': node = <Pad p={p} look={look} k={rp.key} />; break;
    case 'knob': node = <Knob p={p} look={look} k={rp.key} />; break;
    case 'encoder': node = <Encoder p={p} look={look} />; break;
    case 'fader': node = <Fader p={p} look={look} k={rp.key} />; break;
    case 'jog': node = p.record ? <RecordPlatter p={p} look={look} deck={deck} /> : <Jog p={p} look={look} deck={deck} />; break;
    case 'screen': node = <Screen p={p} look={look} deck={deck} />; break;
    case 'meter': node = p.style === 'needle' ? <NeedleMeter p={p} /> : <Meter p={p} />; break;
    case 'touchstrip': node = <TouchStrip p={p} look={look} />; break;
    case 'switch': node = <Switch p={p} />; break;
    case 'tonearm': node = <Tonearm p={p} rp={rp} />; break;
    case 'xypad': node = <XYPad p={p} look={look} k={rp.key} />; break;
    default: return null;
  }
  return <Mount x={rp.fx - ox} z={rp.fy - oy} rot={rp.frot} sx={e.w || 1} sy={sy} sz={e.h || 1}>{node}{play && PLAYABLE.has(p.kind) && <PlayHit rp={rp} w={e.w || 1} d={e.h || 1} />}</Mount>;
});
