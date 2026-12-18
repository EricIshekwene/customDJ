/**
 * Body shell and modelled sockets. Everything is generated: a side profile swept around the rounded outline of the
 * body (chamfers, tapered lower sides, a recessed rear channel for the sockets), and connectors built from small
 * turned and boxed pieces merged into two meshes per face (metal and plastic, vertex-coloured).
 */
import * as THREE from 'three';
import type { PanelConnector } from '../core/system';
import { rrPath, rrShape } from './shared';
import { rowsSqueeze, socketWidth } from './textures';

/* ---------------- swept shell ---------------- */

/** one height of the side profile: y in mm, o = outward offset from the nominal outline (negative = inset); wr = 1 on the rear face, 0 elsewhere */
export interface ProfPt { y: number; o: (wr: number) => number; /** 1 = this height follows the raised rear section */ lift?: number }
/** extra height of the top at a given z (raised rear section), and the z values on the straight sides that need a column */
export interface Rise { at: (z: number) => number; breaks: number[] }

const smooth = (t: number): number => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };

/** a side profile swept around a w x d rounded rectangle (corner radius r). Profile runs bottom to top; edges between profile segments stay crisp. */
export function sweepShell(w: number, d: number, r: number, prof: ProfPt[], rise?: Rise, cs = 10): THREE.BufferGeometry {
  r = Math.max(0.6, Math.min(r, w / 2 - 0.01, d / 2 - 0.01));
  // outline, clockwise seen from above, starting mid-rear
  const pts: Array<{ x: number; z: number; nx: number; nz: number; u: number }> = [];
  const push = (x: number, z: number, nx: number, nz: number): void => {
    const last = pts[pts.length - 1];
    pts.push({ x, z, nx, nz, u: last ? last.u + Math.hypot(x - last.x, z - last.z) : 0 });
  };
  const arc = (cx: number, cz: number, a0: number): void => {
    for (let i = 0; i <= cs; i++) { const a = a0 + (i / cs) * (Math.PI / 2); push(cx + Math.sin(a) * r, cz - Math.cos(a) * r, Math.sin(a), -Math.cos(a)); }
  };
  push(0, -d / 2, 0, -1);
  arc(w / 2 - r, -d / 2 + r, 0);
  const brk = (rise?.breaks ?? []).filter((z) => z > -d / 2 + r + 0.2 && z < d / 2 - r - 0.2).sort((a, b) => a - b);
  for (const z of brk) push(w / 2, z, 1, 0);
  arc(w / 2 - r, d / 2 - r, Math.PI / 2);
  arc(-w / 2 + r, d / 2 - r, Math.PI);
  for (const z of [...brk].reverse()) push(-w / 2, z, -1, 0);
  arc(-w / 2 + r, -d / 2 + r, Math.PI * 1.5);
  push(0, -d / 2, 0, -1);
  const cols = pts.length, segs = prof.length - 1;
  const pos = new Float32Array(cols * segs * 2 * 3), uv = new Float32Array(cols * segs * 2 * 2);
  const idx: number[] = [];
  let v = 0;
  for (let j = 0; j < segs; j++) {
    const a = prof[j], b = prof[j + 1];
    for (let row = 0; row < 2; row++) {
      const pp = row ? b : a;
      for (let i = 0; i < cols; i++) {
        const p = pts[i];
        const wr = smooth((-p.nz - 0.75) / 0.2);
        const o = Math.max(pp.o(wr), -(r - 0.3));
        const k = (j * 2 + row) * cols + i;
        pos[k * 3] = p.x + p.nx * o; pos[k * 3 + 1] = pp.y + (pp.lift && rise ? pp.lift * rise.at(p.z) : 0); pos[k * 3 + 2] = p.z + p.nz * o;
        uv[k * 2] = p.u; uv[k * 2 + 1] = v + (row ? Math.hypot(b.y - a.y, b.o(0) - a.o(0)) : 0);
      }
    }
    v += Math.hypot(b.y - a.y, b.o(0) - a.o(0));
    const base = j * 2 * cols;
    for (let i = 0; i < cols - 1; i++) {
      const A = base + i, B = base + i + 1, C = base + cols + i + 1, D = base + cols + i;
      idx.push(A, D, C, A, C, B);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  g.setIndex(idx);
  g.computeVertexNormals();
  // close the seam: first and last column share a normal
  const n = g.attributes.normal as THREE.BufferAttribute;
  for (let rw = 0; rw < segs * 2; rw++) {
    const a = rw * cols, b = rw * cols + cols - 1;
    const x = n.getX(a) + n.getX(b), y = n.getY(a) + n.getY(b), z = n.getZ(a) + n.getZ(b), l = Math.hypot(x, y, z) || 1;
    n.setXYZ(a, x / l, y / l, z / l); n.setXYZ(b, x / l, y / l, z / l);
  }
  return g;
}

export interface ShellDims {
  /** tray (base pan) height */ trayH: number;
  /** y where the upper shell starts (just above the tray: the gap reads as a shadow seam) */ y0: number;
  /** inward slope of the lower sides and front, mm */ taper: number;
  /** y where the taper ends */ yT: number;
  /** rear socket channel: depth and the y range of its flat wall (0 depth = sockets sit on the plain wall) */ recess: number; yA: number; yB: number;
  /** top of the lip around the faceplate */ top: number;
  /** width of the lip: the faceplate is inset by this much on every side */ lip: number;
  /** how far the base pan is set in under the shell */ inset: number;
}
export function shellDims(H: number, corner: number, rearSockets: boolean, tray?: { twoTone: boolean; trayInset: number; trayHeight: number }): ShellDims {
  const thin = H < 26;
  const trayH = tray?.twoTone ? Math.max(2.5, Math.min(H - 6, H * tray.trayHeight)) : thin ? Math.max(2.5, H * 0.2) : Math.min(11, Math.max(6, H * 0.2));
  const taper = thin ? 0 : Math.min(4, H * 0.08, Math.max(0, corner - 2.4));
  const y0 = trayH + 0.5;
  const recess = rearSockets && H - y0 >= 26 ? Math.min(6, Math.max(0, corner - 1)) : 0;
  return { trayH, y0, taper, yT: y0 + (H - y0) * 0.34, recess, yA: y0 + 2.2, yB: H - 5.5, top: H + 0.35, lip: 2.5, inset: Math.max(taper ? 1.5 : 0.9, tray?.trayInset ?? 0) };
}
/** the raised rear section as a height function of z (body space, z = -d/2 at the back) */
export function riseOf(d: number, rearRise: number, rearRiseDepth: number, shape: 'wedge' | 'step'): Rise | undefined {
  if (!(rearRise > 0 && rearRiseDepth > 0)) return undefined;
  const zh = -d / 2 + d * rearRiseDepth;
  if (shape === 'step') return { at: (z) => (z <= zh + 0.01 ? rearRise : 0), breaks: [zh, zh + 0.06] };
  return { at: (z) => rearRise * Math.min(1, Math.max(0, (zh - z) / (d * rearRiseDepth))), breaks: [zh] };
}
const lerp = (a: number, b: number, t: number): number => a + (b - a) * Math.min(1, Math.max(0, t));

/** upper shell: underside lip, tapered lower sides, rear socket channel, top chamfer, lip around the faceplate */
export function shellGeo(w: number, d: number, corner: number, s: ShellDims, rise?: Rise): THREE.BufferGeometry {
  const side = (y: number): number => (s.taper && y < s.yT ? -s.taper * (1 - (y - s.y0) / (s.yT - s.y0)) : 0);
  const rear = (y: number): number => {
    if (!s.recess || y <= s.yA || y >= s.yB) return 0;
    return -s.recess * Math.min(1, (y - s.yA) / 1.4, (s.yB - y) / 1.4);
  };
  const c = 1.5;
  const ys = [s.y0, s.yT, s.top - c];
  if (s.recess) ys.push(s.yA, s.yA + 1.4, s.yB - 1.4, s.yB);
  const uniq = [...new Set(ys.map((y) => Math.round(y * 100) / 100))].filter((y) => y >= s.y0 && y <= s.top - c).sort((a, b) => a - b);
  const prof: ProfPt[] = [{ y: s.y0, o: (wr) => side(s.y0) * (1 - wr) - s.inset - 0.7 }];
  // the upper edge of the socket channel and everything above it follow the raised rear section
  for (const y of uniq) prof.push({ y, o: (wr) => lerp(side(y), rear(y), wr), lift: (s.recess ? y >= s.yB - 1.41 : y >= s.top - c - 0.001) ? 1 : 0 });
  prof.push({ y: s.top, o: () => -c, lift: 1 }, { y: s.top, o: () => -(s.lip - 0.25), lift: 1 }, { y: s.top - 1.3, o: () => -s.lip, lift: 1 });
  return sweepShell(w, d, corner, prof, rise);
}
/** base pan: slightly inset under the shell, chamfered bottom edge */
export function trayGeo(w: number, d: number, corner: number, s: ShellDims): THREE.BufferGeometry {
  const inset = s.inset;
  const base = (wr: number): number => -s.taper * (1 - wr) - inset;
  const ch = Math.min(1.6, s.trayH * 0.35);
  return sweepShell(w, d, corner, [
    { y: 0, o: (wr) => base(wr) - ch - 6 }, { y: 0, o: (wr) => base(wr) - ch }, { y: ch, o: base }, { y: s.y0 + 0.05, o: base },
  ]);
}

/* ---------------- sockets ---------------- */

const col = new THREE.Color();
function paint(g: THREE.BufferGeometry, hex: string): THREE.BufferGeometry {
  const out = g.index ? g.toNonIndexed() : g;
  col.set(hex);
  const n = out.attributes.position.count, a = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { a[i * 3] = col.r; a[i * 3 + 1] = col.g; a[i * 3 + 2] = col.b; }
  out.setAttribute('color', new THREE.BufferAttribute(a, 3));
  return out;
}
/** turned piece around the Z axis from a [radius, z] profile (z = 0 on the panel, + is out of the panel) */
const rev = (pts: Array<[number, number]>, seg = 16): THREE.BufferGeometry =>
  new THREE.LatheGeometry(pts.map(([r, z]) => new THREE.Vector2(Math.max(r, 0.0001), z)), seg).rotateX(Math.PI / 2);
const cyl = (r: number, z0: number, z1: number, seg = 8, x = 0, y = 0): THREE.BufferGeometry =>
  new THREE.CylinderGeometry(r, r, z1 - z0, seg).rotateX(Math.PI / 2).translate(x, y, (z0 + z1) / 2);
const box = (w: number, h: number, z0: number, z1: number, x = 0, y = 0): THREE.BufferGeometry =>
  new THREE.BoxGeometry(w, h, z1 - z0).translate(x, y, (z0 + z1) / 2);
const dot = (r: number, z: number, seg = 12, x = 0, y = 0): THREE.BufferGeometry => new THREE.CircleGeometry(r, seg).translate(x, y, z);
/** rounded plate lying on the panel */
const plate = (w: number, h: number, r: number, z0: number, z1: number, x = 0, y = 0): THREE.BufferGeometry =>
  new THREE.ExtrudeGeometry(rrShape(w, h, r), { depth: z1 - z0, bevelEnabled: false, curveSegments: 3 }).translate(x, y, z0);
/** rounded frame (a rim around an opening) */
function frame(w: number, h: number, r: number, t: number, z0: number, z1: number, x = 0, y = 0): THREE.BufferGeometry {
  const s = rrShape(w, h, r);
  const hole = new THREE.Path();
  rrPath(hole, w - 2 * t, h - 2 * t, Math.max(0.05, r - t));
  s.holes.push(hole);
  return new THREE.ExtrudeGeometry(s, { depth: z1 - z0, bevelEnabled: false, curveSegments: 3 }).translate(x, y, z0);
}

const NICKEL = '#b4b6bc', SILVER = '#c9cbd0', GOLD = '#d4b463', BLACK = '#0d0d0f', HOLE = '#020203', DARK = '#1d1e22';
type Bag = { metal: THREE.BufferGeometry[]; plastic: THREE.BufferGeometry[] };

function xlr(b: Bag, x: number, female: boolean): void {
  b.plastic.push(paint(plate(23, 24.6, 2.6, 0, 1.5, x), DARK));
  b.metal.push(paint(rev([[11, 1.5], [11, 3.1], [10.5, 3.6], [9.7, 3.6], [9.7, 0.5], [0, 0.5]], 20).translate(x, 0, 0), NICKEL));
  for (const [sx, sy] of [[-8.8, 9.6], [8.8, -9.6]]) b.metal.push(paint(rev([[1.7, 1.5], [1.7, 1.9], [1.1, 2.3], [0, 2.3]], 8).translate(x + sx, sy, 0), SILVER));
  if (female) {
    b.plastic.push(paint(dot(9.7, 2.6, 20, x), BLACK));
    b.plastic.push(paint(dot(3.3, 2.65, 14, x), HOLE));
    for (const a of [210, 330, 90]) b.plastic.push(paint(dot(1.25, 2.65, 8, x + Math.cos((a * Math.PI) / 180) * 6.1, Math.sin((a * Math.PI) / 180) * 6.1), HOLE));
    b.metal.push(paint(box(5.2, 2.4, 3, 4.4, x, 9.2), SILVER));
  } else {
    b.plastic.push(paint(dot(9.7, 0.55, 20, x), HOLE));
    for (const a of [210, 330, 90]) b.metal.push(paint(cyl(1.15, 0.5, 3.2, 8, x + Math.cos((a * Math.PI) / 180) * 4.3, Math.sin((a * Math.PI) / 180) * 4.3), GOLD));
  }
}
function rca(b: Bag, x: number, ring: string): void {
  b.plastic.push(paint(rev([[5.5, 0], [5.5, 0.9], [5, 1.3], [4.1, 1.3]], 16).translate(x, 0, 0), ring));
  b.metal.push(paint(rev([[4.1, 1.3], [4.1, 7.4], [3.8, 7.8], [3.25, 7.8], [3.25, 2.2], [0, 2.2]], 16).translate(x, 0, 0), GOLD));
  b.plastic.push(paint(dot(3.25, 2.25, 14, x), ring));
  b.plastic.push(paint(dot(1.15, 2.3, 8, x), HOLE));
}
function jack(b: Bag, x: number, big: boolean): void {
  if (big) {
    b.metal.push(paint(rev([[7.3, 0], [7.3, 0.5], [6.3, 0.5]], 18).translate(x, 0, 0), NICKEL));
    b.metal.push(paint(cyl(6.5, 0.5, 2.6, 6, x), SILVER));
    b.metal.push(paint(rev([[4.9, 2.6], [4.9, 4.3], [4.5, 4.7], [3.3, 4.7], [3.3, 0.6], [0, 0.6]], 16).translate(x, 0, 0), NICKEL));
    b.plastic.push(paint(dot(3.3, 0.65, 12, x), HOLE));
  } else {
    b.metal.push(paint(rev([[3.9, 0], [3.9, 1.5], [3.5, 1.9], [2.9, 1.9], [2.9, 2.6], [1.8, 2.6], [1.8, 0.4], [0, 0.4]], 14).translate(x, 0, 0), NICKEL));
    b.plastic.push(paint(dot(1.8, 0.45, 10, x), HOLE));
  }
}
function opening(b: Bag, w: number, h: number, r: number, metal = true, rim = 0.55): void {
  b.plastic.push(paint(plate(w, h, r, 0, 0.12), HOLE));
  (metal ? b.metal : b.plastic).push(paint(frame(w + rim * 2, h + rim * 2, r + rim, rim, 0, 0.7), metal ? NICKEL : DARK));
}
function connector(c: PanelConnector['connector']): Bag {
  const b: Bag = { metal: [], plastic: [] };
  switch (c) {
    case 'xlr-pair': xlr(b, -13, false); xlr(b, 13, false); break;
    case 'mic-combo': xlr(b, 0, true); break;
    case 'rca-pair': case 'rca-in-pair': rca(b, -7, '#ececf0'); rca(b, 7, '#d6352d'); break;
    case 'trs-pair': jack(b, -8.5, true); jack(b, 8.5, true); break;
    case 'phones-6.35': jack(b, 0, true); break;
    case 'phones-3.5': jack(b, 0, false); break;
    case 'usb-c': opening(b, 8.5, 2.7, 1.3); b.plastic.push(paint(box(6.5, 0.75, 0.1, 0.45), '#2c2d33')); break;
    case 'usb-b': opening(b, 8.2, 7.6, 1); b.plastic.push(paint(box(5.4, 3, 0.1, 0.5), '#dcdce0')); break;
    case 'usb-a': opening(b, 12.6, 5, 0.4); b.plastic.push(paint(box(11, 1.7, 0.1, 0.5, 0, 0.9), '#e6e6ea')); for (const dx of [-3.6, -1.2, 1.2, 3.6]) b.metal.push(paint(box(1.1, 0.25, 0.4, 0.56, dx, 0), GOLD)); break;
    case 'sd': opening(b, 24.6, 2.4, 0.5, false, 0.7); b.plastic.push(paint(box(23, 0.6, 0.1, 0.3, 0, -0.5), '#2a2b30')); break;
    case 'ethernet': opening(b, 15.6, 12.4, 0.6); b.plastic.push(paint(box(6, 2.6, 0.1, 0.16, 0, -5.4), '#101012')); for (let i = 0; i < 8; i++) b.metal.push(paint(box(0.5, 2.4, 0.1, 0.4, -3.5 + i, 4.4), GOLD)); b.plastic.push(paint(box(2, 1.2, 0.12, 0.3, -5.6, 5.2), '#27e06a')); break;
    case 'iec':
      b.plastic.push(paint(frame(29, 21, 2.6, 2.4, 0, 2.2), '#141416'));
      b.plastic.push(paint(plate(24.4, 16.4, 1.6, 0, 0.1), HOLE));
      for (const dx of [-7, 0, 7]) b.metal.push(paint(box(2, 5.6, 0.1, 1.9, dx, dx === 0 ? 3 : -1.6), SILVER));
      break;
    // 5-pin DIN (MIDI): a 15 mm round metal shell, a dark insert and the five contacts on an arc
    case 'midi-din': b.metal.push(paint(rev([[7.6, 0], [7.6, 1.1], [6.9, 1.6], [6.3, 1.6], [6.3, 0.3], [0, 0.3]], 20), NICKEL)); b.plastic.push(paint(cyl(6.2, 0.2, 0.34, 20), '#0d0d0f')); for (let i = 0; i < 5; i++) { const a = (-150 + i * 30) * (Math.PI / 180) + Math.PI; b.metal.push(paint(cyl(0.55, 0.3, 0.5, 6, Math.cos(a) * 3.6, -Math.sin(a) * 3.6), GOLD)); } b.plastic.push(paint(box(1.6, 1.2, 0.2, 0.5, 0, -5.4), '#0d0d0f')); break;
    case 'dc-in': b.plastic.push(paint(rev([[5, 0], [5, 1.2], [4.5, 1.7], [3.2, 1.7], [3.2, 0.3], [0, 0.3]], 16), '#141416')); b.metal.push(paint(cyl(0.95, 0.3, 1.7, 8), SILVER)); break;
    case 'ground-post': b.metal.push(paint(rev([[4.3, 0], [4.3, 0.8], [3.3, 0.8], [3.3, 1.3], [4, 1.8], [4, 5.6], [3.4, 6.2], [0, 6.2]], 14), NICKEL)); break;
  }
  return b;
}
/** security slot: a small rounded opening with a metal rim */
function lockSlot(): Bag {
  const b: Bag = { metal: [], plastic: [] };
  b.plastic.push(paint(plate(7, 3, 1.4, 0, 0.12), HOLE));
  b.metal.push(paint(frame(8.6, 4.6, 2.2, 0.8, 0, 0.5), NICKEL));
  return b;
}

function mergeGeos(list: THREE.BufferGeometry[]): THREE.BufferGeometry | null {
  if (!list.length) return null;
  let n = 0;
  for (const g of list) n += g.attributes.position.count;
  const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), colr = new Float32Array(n * 3);
  let o = 0;
  for (const g of list) {
    pos.set(g.attributes.position.array as Float32Array, o); nor.set(g.attributes.normal.array as Float32Array, o); colr.set(g.attributes.color.array as Float32Array, o);
    o += g.attributes.position.count * 3;
    g.dispose();
  }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
  out.setAttribute('color', new THREE.BufferAttribute(colr, 3));
  return out;
}

/**
 * Every connector of one panel face, laid out like the label strip (same rows, same centres) and merged into one metal and one
 * plastic geometry. Local space: x along the panel (centred), y up (centred on the strip), z out of the panel.
 */
export function socketGeos(rows: PanelConnector[][], widthMm: number, heightMm: number, lock: boolean): { metal: THREE.BufferGeometry | null; plastic: THREE.BufferGeometry | null } {
  const all: Bag = { metal: [], plastic: [] };
  const add = (b: Bag, x: number, y: number, k: number): void => {
    for (const key of ['metal', 'plastic'] as const) for (const g of b[key]) { g.scale(k, k, k).translate(x, y, 0); all[key].push(g); }
  };
  // R7-15: the rows are core's (`wallSocketRows`), the same the label strip draws
  const squeeze = rowsSqueeze(rows, widthMm);
  const rowH = heightMm / Math.max(1, rows.length);
  rows.forEach((row, ri) => {
    const used = row.reduce((a, s) => a + socketWidth(s), 0) * squeeze;
    const gap = (widthMm - used) / row.length;
    const k = Math.max(0.5, Math.min(1, squeeze, (rowH * 0.62) / 24));
    const cy = heightMm / 2 - (ri * rowH + rowH * 0.6);
    let left = 0;
    for (const s of row) {
      const wS = socketWidth(s) * squeeze + gap;
      add(connector(s.connector), left + wS / 2 - widthMm / 2, cy, k);
      left += wS;
    }
  });
  if (lock) add(lockSlot(), widthMm / 2 + 13, heightMm / 2 - rowH * 0.6, 1);
  return { metal: mergeGeos(all.metal), plastic: mergeGeos(all.plastic) };
}
