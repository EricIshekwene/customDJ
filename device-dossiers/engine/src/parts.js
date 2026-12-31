// Part builders for the device engine. Each returns a THREE.Group whose origin sits on the panel surface
// at the control's centre, with +y pointing out of the panel. Sizes come from the dossier record (mm);
// `style` picks the look, and missing values fall back to sensible defaults so any dossier renders.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { capTexture, glowTexture, screenTexture, litColor } from './textures.js';

const std = (o) => new THREE.MeshStandardMaterial(o);
const isHex = (v) => typeof v === 'string' && /^#[0-9a-fA-F]{6}$/.test(v);

export function makeKit() {
  const M = {
    knob: std({ color: 0x18191b, roughness: 0.6 }), knobTop: std({ color: 0x1f2023, roughness: 0.45 }), rubber: std({ color: 0x111112, roughness: 0.92 }),
    white: std({ color: 0xececee, roughness: 0.45 }), grey: std({ color: 0x75787e, roughness: 0.5 }), black: std({ color: 0x08080a, roughness: 0.7 }),
    hole: std({ color: 0x040405, roughness: 0.95 }), chrome: std({ color: 0xd4d6da, roughness: 0.18, metalness: 1 }), nickel: std({ color: 0xb7babf, roughness: 0.32, metalness: 0.9 }),
    alu: std({ color: 0xb9bcc1, roughness: 0.34, metalness: 0.85 }), aluDark: std({ color: 0x55585e, roughness: 0.4, metalness: 0.8 }), gold: std({ color: 0xd6b45c, roughness: 0.3, metalness: 1 }),
    faderCap: std({ color: 0x1d1e21, roughness: 0.55 }), keyCap: std({ color: 0x121214, roughness: 0.55 }), gloss: std({ color: 0x050506, roughness: 0.32, metalness: 0.0, envMapIntensity: 0.35 }),
    lens: new THREE.MeshPhysicalMaterial({ color: 0x050608, roughness: 0.3, metalness: 0, clearcoat: 0.5, clearcoatRoughness: 0.25, envMapIntensity: 0.35 }),
  };
  const glow = glowTexture();
  const cache = new Map();
  const vivid = (hex) => { const c = new THREE.Color(hex), h = {}; c.getHSL(h); if (h.s > 0.12) c.setHSL(h.h, Math.min(1, h.s * 1.25), h.l * 0.92); return c; };
  const lit = (hex, k = 1, map = null) => { const key = hex + k + (map ? 'g' : ''); if (cache.has(key)) return cache.get(key);
    const c = vivid(hex); const m = std({ color: c.clone().multiplyScalar(0.2), emissive: c, emissiveIntensity: 0.9 * k, emissiveMap: map, roughness: 0.5 }); cache.set(key, m); return m; };
  const solid = (hex, rough = 0.55, metal = 0) => { const key = 's' + hex + rough + metal; if (!cache.has(key)) cache.set(key, std({ color: hex, roughness: rough, metalness: metal })); return cache.get(key); };
  return { M, glow, lit, solid, vivid };
}

export const lathe = (pts, mat, seg = 48) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg), mat);
function ribs(rad, y0, y1, n, mat, w = 0.55, dep = 0.55) {
  const im = new THREE.InstancedMesh(new THREE.BoxGeometry(w, y1 - y0, dep), mat, n); const m4 = new THREE.Matrix4();
  for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; m4.makeRotationY(-a); m4.setPosition(rad * Math.cos(a), (y0 + y1) / 2, rad * Math.sin(a)); im.setMatrixAt(i, m4); } return im;
}
const box = (w, h, d, mat, r = 0) => new THREE.Mesh(r > 0 ? new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2 - 0.01, h / 2 - 0.01, d / 2 - 0.01)) : new THREE.BoxGeometry(w, h, d), mat);
const cyl = (r0, r1, h, mat, seg = 40) => new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), mat);
const at = (m, x, y, z) => { m.position.set(x, y, z); return m; };

// ---------------- knobs, encoders, selectors ----------------
export function knob(c, K) {
  const { M, lit, solid } = K; const o = new THREE.Group(); const st = c.style || ''; const r0 = (c.dia || 14) / 2; const h = c.h || c.protrude || 14;
  const sk = (c.skirt_dia || 0) / 2; const has = (t) => st.includes(t);
  const bodyMat = c.body_color ? solid(c.body_color, 0.6) : has('metal') || has('alu') ? M.alu : has('rubber') ? M.rubber : M.knob;
  const capMat = c.cap_color ? solid(c.cap_color, 0.45) : has('white') ? M.white : has('grey') ? M.grey : has('lit') && isHex(c.light) ? lit(c.light, 1.2) : has('chrome') ? M.chrome : M.knobTop;
  if (has('fx_led_ring') || c.ring_dia) { const rd = (c.ring_dia || c.dia + 4) / 2; o.add(lathe([[rd - 1.8, 0], [rd, 0], [rd, 0.6], [rd - 1.8, 0.6]], isHex(c.light) ? lit(c.light, 1.3) : M.white, 48)); }
  if (has('ring') && !has('led_ring')) o.add(lathe([[0, 0], [r0 + 1.2, 0], [r0 + 1.2, 1.5], [r0, 2.1], [0, 2.1]], M.alu, 48));
  if (sk > r0) o.add(lathe([[0, 0], [sk, 0], [sk, 1.2], [sk - 0.5, 1.9], [r0, 2.3], [0, 2.3]], bodyMat, 56));
  const y0 = sk > r0 || has('ring') ? 1.8 : 0; const topR = has('cap') || has('white') || has('grey') ? r0 * 0.66 : r0 - 1.1;
  o.add(lathe([[0, y0], [r0, y0], [r0, h * 0.62], [r0 - 0.35, h - 1.4], [r0 - 0.9, h - 0.25], [topR + 0.3, h], [0, h]], bodyMat, 56));
  if (!has('smooth') && !has('metal') && !has('alu')) o.add(ribs(r0 - 0.15, y0 + 1.0, h * 0.62, Math.round(r0 * 4.2), bodyMat, 0.55, 0.5));
  if (has('cap') || has('white') || has('grey') || has('lit') || has('chrome')) { const cap = cyl(topR, topR + 0.05, 0.8, capMat, 40); at(cap, 0, h + 0.15, 0); o.add(cap); }
  if (!has('no_pointer') && c.type !== 'encoder') { // pointer: a white line on the top and down the side
    const pm = has('lit') && isHex(c.light) ? lit(c.light, 1.3) : M.white; const len = Math.max(1.5, topR - 0.5);
    o.add(at(box(0.9, 0.35, len, pm), 0, h + (has('cap') || has('white') || has('grey') ? 0.6 : 0.08), -(r0 - len / 2 - 0.9)));
    if (!has('top_pointer_only')) o.add(at(box(0.9, h * 0.42, 0.35, pm), 0, h - h * 0.25, -(r0 - 0.02)));
  }
  if (typeof c.angle_deg === 'number') o.rotation.y = -c.angle_deg * Math.PI / 180;
  return o;
}

export function encoder(c, K) {
  const { M, lit } = K; const o = new THREE.Group(); const st = c.style || ''; const r0 = (c.dia || 12) / 2, h = c.h || 12; const big = st.includes('large') || r0 > 8;
  const base = (c.ring_dia || c.skirt_dia || (big ? c.dia + 2 : c.dia + 1.2)) / 2;
  o.add(lathe([[0, 0], [base, 0], [base, 1.0], [r0, 1.6], [0, 1.6]], M.knob, 56));
  if (st.includes('lit_ring') && isHex(c.light)) o.add(lathe([[base, 0], [base + 1.4, 0], [base + 1.4, 0.5], [base, 0.5]], lit(c.light, 1.3), 48));
  o.add(lathe([[0, 1.4], [r0 - 0.2, 1.4], [r0 - 0.2, h - 1.4], [r0 - 0.8, h - 0.3], [r0 - 1.4, h], [0, h]], st.includes('metal') ? M.alu : M.knob, 64));
  o.add(ribs(r0 - 0.25, 2.2, h - 1.5, big ? 48 : 30, M.knob, 0.6, 0.55));
  o.add(at(cyl(r0 - 1.4, r0 - 1.4, 0.05, M.knobTop, 48), 0, h + 0.01, 0));
  if (st.includes('pointer')) o.add(at(box(0.8, 0.3, r0 * 0.6, M.white), 0, h + 0.05, -r0 * 0.45));
  return o;
}

export function joystick(c, K) {
  const o = new THREE.Group(); const r = (c.dia || 8) / 2, h = c.h || 11;
  o.add(lathe([[0, 0], [r + 3, 0], [r + 3, 0.8], [r + 1, 1.8], [0, 1.8]], K.M.knob, 40));
  o.add(at(cyl(1.2, 1.4, h - 3, K.M.nickel, 16), 0, (h - 3) / 2 + 1.5, 0)); o.add(at(new THREE.Mesh(new THREE.SphereGeometry(r * 0.75, 24, 16), K.M.knob), 0, h - r * 0.5, 0));
  return o;
}

export function toggle(c, K) {
  const o = new THREE.Group(); const st = c.style || ''; const w = c.w || 5, d = c.d || c.hgt || 9, h = c.h || c.protrude || 6;
  if (c.shape === 'slide' || st.startsWith('slide')) { o.add(at(box(w + 1, 0.6, d + 1, K.M.black), 0, 0.3, 0)); const lev = box(Math.min(w, 3), h, Math.min(d * 0.4, 3), K.M.knob, 0.4); lev.position.set(0, h / 2, c.position === 1 ? d * 0.25 : -d * 0.25); o.add(lev); return o; }
  o.add(at(cyl(3, 3.2, 1.2, K.M.nickel, 24), 0, 0.6, 0)); o.add(at(cyl(2.2, 2.2, 1.4, K.M.chrome, 6), 0, 1.6, 0));
  const lev = new THREE.Group(); lev.add(at(cyl(0.7, 1.0, h, K.M.chrome, 12), 0, h / 2, 0)); lev.add(at(new THREE.Mesh(new THREE.SphereGeometry(1.1, 12, 8), K.M.chrome), 0, h, 0));
  lev.rotation.x = (c.position === 1 ? 1 : -1) * 0.32; lev.position.y = 1.8; o.add(lev); return o;
}

// ---------------- keys and pads ----------------
export function button(c, K) {
  const { M, lit } = K; const o = new THREE.Group(); const st = c.style || ''; const h = c.h || 2;
  const col = litColor(c, null); const unlit = st.includes('rubber') || st.includes('unlit') || (!col && !c.cap_text && !c.cap_icon);
  if (c.dia) { // round keys: CUE/PLAY, small lit dots, metal push buttons
    const r = c.dia / 2;
    if (st.includes('metal_bezel')) { o.add(lathe([[r, 0], [r + 2, 0], [r + 2, 1.2], [r, 1.6]], M.chrome, 48)); }
    const big = r > 9 || st.includes('transport');
    const bodyMat = unlit ? M.rubber : M.keyCap;
    o.add(lathe([[0, 0], [r, 0], [r, h - 0.6], [r - 0.6, h], [0, h]], bodyMat, 56));
    if (big && col && !st.includes('cap_lit')) o.add(lathe([[r - 1.4, h - 0.01], [r - 0.4, h - 0.01], [r - 0.6, h + 0.02], [r - 1.4, h + 0.02]], lit(col, 1.3), 56)); // lit ring
    if (c.cap_text || c.cap_icon) { const t = capTexture({ ...c, w: c.dia, d: c.dia, style: big ? 'icon_lit' : st, cap_color: big ? '#141416' : null }); const f = new THREE.Mesh(new THREE.CircleGeometry(r - (big ? 1.5 : 0.2), 48), std({ color: 0xffffff, map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: big ? 0.9 : 0.8, roughness: 0.45 })); f.rotation.x = -Math.PI / 2; f.position.y = h + 0.03; o.add(f); }
    else if (col && !unlit) { const f = new THREE.Mesh(new THREE.CircleGeometry(r - 0.3, 40), lit(col, 1.1)); f.rotation.x = -Math.PI / 2; f.position.y = h + 0.02; o.add(f); }
    return o;
  }
  const w = c.w || 10, d = c.d || 8; const cr = Math.min(c.corner_r ?? 1.0, w / 2 - 0.05, d / 2 - 0.05);
  if (unlit) { o.add(at(box(w, h, d, st.includes('grey') ? K.solid(0x3a3c40, 0.8) : M.rubber, cr), 0, h / 2, 0)); return o; }
  if (st === 'rect' || st === 'pad_like' || st.includes('lit_full')) { const m = lit(col || '#ffffff', 1.1, K.glow); o.add(at(box(w, h, d, m, cr), 0, h / 2, 0)); if (c.cap_text || c.cap_icon) { const t = capTexture({ ...c, cap_color: '#000', style: 'plain' }); const f = new THREE.Mesh(new THREE.PlaneGeometry(w - 0.4, d - 0.4), std({ map: t, transparent: true, opacity: 0.75, roughness: 0.5 })); f.rotation.x = -Math.PI / 2; f.position.y = h + 0.02; o.add(f); } return o; }
  // framed / dark caps with a lit legend or frame
  const t = capTexture({ ...c, style: st || 'framed' }); const face = std({ color: 0xffffff, map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: 0.85, roughness: 0.5 });
  const m = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(cr, h / 2 - 0.05)), [M.keyCap, M.keyCap, face, M.keyCap, M.keyCap, M.keyCap]); m.position.y = h / 2; o.add(m);
  return o;
}

export function pad(c, K) {
  const o = new THREE.Group(); const w = c.w || 20, d = c.d || 20, h = c.h || 2.5; const st = c.style || ''; const cr = Math.min(c.corner_r ?? 1.2, w / 2 - 0.1);
  if (st.includes('unlit') || st.includes('rubber_grey')) { o.add(at(box(w, h, d, K.solid(c.cap_color || 0x2a2b2e, 0.85), cr), 0, h / 2, 0)); return o; }
  const col = isHex(c.photo_color) ? c.photo_color : isHex(c.light) ? c.light : '#d0d4e0';
  o.add(at(box(w, h, d, K.lit(col, 1.05, K.glow), cr), 0, h / 2, 0));
  if (c.cap_text) { const t = capTexture({ ...c, style: 'plain', cap_color: '#000' }); const f = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.9, d * 0.9), std({ map: t, transparent: true, opacity: 0.6 })); f.rotation.x = -Math.PI / 2; f.position.y = h + 0.02; o.add(f); }
  return o;
}

// ---------------- jog wheels and platters ----------------
// One parametric builder. Style presets: jog_static_display (big, grooved top, centre screen), jog_compact_scalloped,
// jog_metal_top (silver top plate, ribbed rim), jog_display_centre (metal top with a round screen), jog_led_ring
// (capacitive top with a lit ring), jog_platter_motorized (vinyl on a platter), jog_flat_touch (flat touch wheel).
export function jog(c, K) {
  const { M, lit, solid } = K; const o = new THREE.Group(); const st = c.style || 'jog';
  const R = (c.dia || 100) / 2; const RT = (c.top_dia || c.dia * 0.88) / 2; const h = c.h || 10; const has = (t) => st.includes(t);
  const rimMat = c.rim_color ? solid(c.rim_color, 0.45, 0.2) : solid(0x18181a, 0.5, 0.1);
  if (c.recess_dia) o.add(lathe([[c.recess_dia / 2, 0], [c.recess_dia / 2, 0.1], [R + 0.6, 0.1], [R + 0.6, -0.5]], M.hole, 120));
  if (has('platter')) { // motorised platter: low metal platter, strobe dots, slipmat, 7 inch vinyl, centre spindle or screen
    o.add(lathe([[0, 0], [R, 0], [R, h * 0.45], [R - 0.8, h * 0.5], [0, h * 0.5]], solid(c.platter_color || 0x202124, 0.35, 0.6), 160));
    if (c.strobe_dots !== false) { const n = c.strobe_count || 180; const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.8, 0.6, 1.0), M.alu, n); const m4 = new THREE.Matrix4();
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; m4.makeRotationY(-a); m4.setPosition((R + 0.05) * Math.cos(a), h * 0.25, (R + 0.05) * Math.sin(a)); im.setMatrixAt(i, m4); } o.add(im); }
    const vr = (c.vinyl_dia || 177.8) / 2; const mat = new THREE.Mesh(new THREE.CylinderGeometry(Math.min(vr + 4, R - 2), Math.min(vr + 4, R - 2), 1.2, 120), solid(c.slipmat_color || 0x111111, 0.95)); mat.position.y = h * 0.5 + 0.6; o.add(mat);
    const vinyl = new THREE.Mesh(new THREE.CylinderGeometry(vr, vr, 1.6, 160), new THREE.MeshPhysicalMaterial({ color: 0x0a0a0b, roughness: 0.28, clearcoat: 0.6, clearcoatRoughness: 0.3 })); vinyl.position.y = h * 0.5 + 2.0; o.add(vinyl);
    for (let i = 0; i < 6; i++) { const rr0 = vr * (0.45 + i * 0.09); const g = new THREE.Mesh(new THREE.RingGeometry(rr0, rr0 + 0.35, 160), solid(0x1c1c1e, 0.6)); g.rotation.x = -Math.PI / 2; g.position.y = h * 0.5 + 2.82; o.add(g); }
    const lab = new THREE.Mesh(new THREE.CircleGeometry(vr * 0.33, 64), solid(c.label_color || 0x2b2d31, 0.7)); lab.rotation.x = -Math.PI / 2; lab.position.y = h * 0.5 + 2.83; o.add(lab);
    if (c.display_dia) { const s = new THREE.Mesh(new THREE.CircleGeometry(c.display_dia / 2, 64), new THREE.MeshBasicMaterial({ map: screenTexture(c.display_dia, c.display_dia, 'round', '#3aa0ff', c.x || 1), toneMapped: false })); s.rotation.x = -Math.PI / 2; s.position.y = h + 0.6; o.add(s);
      o.add(at(cyl(c.display_dia / 2 + 1.2, c.display_dia / 2 + 1.2, h - h * 0.5 - 2.5, M.gloss, 48), 0, h * 0.5 + 2.8 + (h - h * 0.5 - 2.5) / 2 - 0.4, 0)); }
    else o.add(at(cyl(3.6, 3.6, 12, M.chrome, 24), 0, h * 0.5 + 6, 0));
    return o;
  }
  // rim / wall
  const wall = [[R, 0], [R, h * 0.25], [R - 0.3, h * 0.35]];
  if (has('scalloped')) wall.push([RT + 1.4, h - 1.0], [RT + 0.5, h - 0.25], [RT, h]); else if (has('cone') || has('static_display')) wall.push([RT + 0.6, h - 0.4], [RT, h]); else wall.push([R - 0.3, h - 1.2], [R - 1.0, h - 0.2], [RT, h]);
  const rim = lathe(wall, rimMat, 160); o.add(rim);
  const nr = c.rim_ribs ?? (has('metal') || has('display_centre') ? 0 : has('scalloped') ? 0 : 0);
  if (nr) o.add(ribs(R - 0.1, h * 0.35, h - 1.4, nr, rimMat, 1.2, 0.8));
  if (has('scalloped') || c.scallops) { const n = c.scallops || 15; const im = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 16, 10), solid(0x0b0b0c, 0.6), n); const m4 = new THREE.Matrix4(); const rr0 = (R + RT) / 2;
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; m4.compose(new THREE.Vector3(rr0 * Math.cos(a), h * 0.62, rr0 * Math.sin(a)), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, -a, 0)), new THREE.Vector3(1.6, 0.6, (c.scallop_len_mm || 10) / 2)); im.setMatrixAt(i, m4); } o.add(im); }
  // top surface
  const topFinish = c.top_finish || (has('metal') || has('display_centre') ? 'metal' : has('static_display') ? 'grooved' : 'satin');
  const topMat = topFinish === 'metal' ? solid(c.top_color || 0xb9bcc1, 0.32, 0.85) : topFinish === 'grooved' ? solid(c.top_color || 0x141416, 0.4, 0.05) : topFinish === 'gloss' ? M.gloss : solid(c.top_color || 0x161618, 0.5, 0.05);
  const hub = (c.hub_dia || 0) / 2; const top = new THREE.Mesh(new THREE.RingGeometry(hub, RT, 160, 1), topMat); top.rotation.x = -Math.PI / 2; top.position.y = h + 0.01; o.add(top);
  if (topFinish === 'grooved' || topFinish === 'metal') { const n = c.ring_count || (topFinish === 'grooved' ? 18 : 6); for (let i = 1; i <= n; i++) { const rr0 = hub + (RT - hub) * i / (n + 1); const g = new THREE.Mesh(new THREE.RingGeometry(rr0, rr0 + 0.3, 160), solid(topFinish === 'metal' ? 0x8f9297 : 0x0a0a0b, 0.5, topFinish === 'metal' ? 0.8 : 0)); g.rotation.x = -Math.PI / 2; g.position.y = h + 0.03; o.add(g); } }
  if (c.top_ring) { const tr = c.top_ring; const m = new THREE.Mesh(new THREE.RingGeometry(tr.inner_dia / 2, tr.outer_dia / 2, 160), isHex(tr.color) ? (tr.lit ? lit(tr.color, 1.2) : solid(tr.color, 0.3, 0.6)) : M.alu); m.rotation.x = -Math.PI / 2; m.position.y = h + 0.04; o.add(m); }
  if (c.led_ring) { const lr = c.led_ring; const n = lr.count || 0; const col = isHex(lr.color) ? lr.color : '#ffffff';
    if (n) { const im = new THREE.InstancedMesh(new THREE.BoxGeometry(lr.led_w || 2, 0.3, lr.led_d || 1.2), lit(col, 1.3), n); const m4 = new THREE.Matrix4(); const rr0 = lr.dia / 2;
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; m4.makeRotationY(-a + Math.PI / 2); m4.setPosition(rr0 * Math.cos(a), (lr.z ?? h) + 0.1, rr0 * Math.sin(a)); im.setMatrixAt(i, m4); } o.add(im); }
    else { const m = new THREE.Mesh(new THREE.RingGeometry(lr.inner_dia / 2, lr.outer_dia / 2, 160), lit(col, 1.2)); m.rotation.x = -Math.PI / 2; m.position.y = (lr.z ?? h) + 0.05; o.add(m); } }
  if (hub > 0) { o.add(at(cyl(hub, hub, 0.8, c.hub_color ? solid(c.hub_color, 0.3) : M.gloss, 64), 0, h + 0.4, 0)); }
  if (c.display_dia) { const s = new THREE.Mesh(new THREE.CircleGeometry(c.display_dia / 2, 64), new THREE.MeshBasicMaterial({ map: screenTexture(c.display_dia, c.display_dia, 'round', isHex(c.display_accent) ? c.display_accent : '#ff7a1a', Math.round(c.x || 1)), toneMapped: false })); s.rotation.x = -Math.PI / 2; s.position.y = h + (hub ? 0.85 : 0.06); o.add(s); }
  if (c.centre_cap_dia) o.add(at(cyl(c.centre_cap_dia / 2, c.centre_cap_dia / 2, 0.8, solid(c.centre_cap_color || 0x0c0c0d, 0.4), 48), 0, h + 0.4, 0));
  return o;
}

// ---------------- faders ----------------
export function fader(c, K) {
  const { M, solid } = K; const o = new THREE.Group(); const cp = c.cap || {}; const horiz = c.orientation === 'horizontal';
  const st = (cp.shape || c.style || '').toLowerCase(); const w = cp.w || (horiz ? 8 : 18), d = cp.d || (horiz ? 18 : 8), h = cp.h || c.h || 12;
  const mat = isHex(cp.color) ? solid(cp.color, cp.finish && /metal|silver|chrome|alu/i.test(cp.finish) ? 0.3 : 0.55, cp.finish && /metal|silver|chrome|alu/i.test(cp.finish) ? 0.8 : 0) : M.faderCap;
  const stem = box(horiz ? 6 : 2.2, 4, horiz ? 2.2 : 6, M.black); stem.position.y = 2; o.add(stem);
  if (st.includes('fin')) { // tall fin cap, narrowing to a ridge
    const L = horiz ? d : w, T = horiz ? w : d; const sh = new THREE.Shape();
    sh.moveTo(-T / 2, 3.5); sh.lineTo(T / 2, 3.5); sh.lineTo(T / 2 - 0.6, h - 3); sh.quadraticCurveTo(T / 2 - 1.2, h, T / 2 - 2.4, h); sh.lineTo(-T / 2 + 2.4, h); sh.quadraticCurveTo(-T / 2 + 1.2, h, -T / 2 + 0.6, h - 3); sh.closePath();
    const geo = new THREE.ExtrudeGeometry(sh, { depth: L - 1.2, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.5, bevelSegments: 3, curveSegments: 8 }); geo.translate(0, 0, -(L - 1.2) / 2);
    const m = new THREE.Mesh(geo, mat); m.rotation.y = horiz ? 0 : Math.PI / 2; o.add(m);
  } else { // flat-topped cap with a slight waist
    const b = box(w, h - 3, d, mat, Math.min(1.2, w / 3, d / 3)); b.position.y = 3 + (h - 3) / 2; o.add(b);
    if (st.includes('pitch') || c.type === 'pitch_fader') { const s2 = box(w - 1.6, 1.2, d * 0.42, mat, 0.5); s2.position.y = h + 0.3; o.add(s2); }
  }
  const line = cp.line_color ? solid(cp.line_color, 0.5) : M.white; if (cp.line !== false) { const ln = box(horiz ? 0.9 : w * 0.86, 0.3, horiz ? d * 0.86 : 0.9, line); ln.position.y = h + (st.includes('pitch') || c.type === 'pitch_fader' ? 0.95 : 0.05); o.add(ln); }
  return o;
}

export function paddle(c, K) {
  const o = new THREE.Group(); const w = c.w || 20, d = c.d || 7, h = c.h || 14; const cp = c.cap || {};
  const mat = isHex(cp.color) ? K.solid(cp.color, 0.35, 0.7) : K.M.alu; o.add(at(box(4, h - 3, 3, K.M.black), 0, (h - 3) / 2, 0));
  const p = box(w, 3.5, d, mat, 1.2); p.position.y = h - 1.75; o.add(p);
  if (isHex(c.light)) o.add(at(box(w * 0.6, 0.3, 1.2, K.lit(c.light, 1.3)), 0, h + 0.05, 0)); return o;
}

// ---------------- screens and meters ----------------
export function display(c, K) {
  const o = new THREE.Group(); const st = c.style || ''; const w = c.w || 60, d = c.d || 40;
  const bezel = c.bezel_mm ?? (st.includes('oled') ? 0.6 : 2.0); o.add(at(box(w, 0.6, d, K.M.lens, 0.8), 0, 0.3, 0));
  const kind = st.includes('oled') ? 'oled' : st.includes('segment') ? 'segment' : 'lcd';
  const areas = c.oleds && c.oleds.length ? c.oleds.map((a) => ({ x: a.x - c.x, y: a.y - c.y, w: a.w, d: a.d })) : [{ x: c.screen ? c.screen.x - c.x : 0, y: c.screen ? c.screen.y - c.y : 0, w: c.screen ? c.screen.w : w - 2 * bezel, d: c.screen ? c.screen.d : d - 2 * bezel }];
  areas.forEach((a, i) => { const s = new THREE.Mesh(new THREE.PlaneGeometry(a.w, a.d), new THREE.MeshBasicMaterial({ map: screenTexture(a.w, a.d, kind, isHex(c.accent) ? c.accent : '#2f8cff', i + 1 + Math.round(c.x)), toneMapped: false }));
    s.rotation.x = -Math.PI / 2; s.position.set(a.x, 0.62, a.y); o.add(s); });
  // a screen in a raised housing, tilted toward the DJ about its front edge: tilt_deg, raise_mm (housing height at the front)
  if (c.tilt_deg || c.raise_mm) { const t = (c.tilt_deg || 0) * Math.PI / 180, rz = c.raise_mm || 0; const hw = (c.housing && c.housing.w) || w + 6, hd = (c.housing && c.housing.d) || d + 6;
    const inner = new THREE.Group(); while (o.children.length) inner.add(o.children[0]); inner.position.set(0, 0, -d / 2); const piv = new THREE.Group(); piv.position.set(0, rz, d / 2); piv.rotation.x = t; inner.position.set(0, 0, -d / 2); piv.add(inner);
    const hz = (y) => Math.max(0.5, rz + Math.sin(t) * (d / 2 - y) - 1.6); // housing: a wedge from the panel up to the tilted screen
    const sh = new THREE.Shape([new THREE.Vector2(-hd / 2, 0), new THREE.Vector2(hd / 2, 0), new THREE.Vector2(hd / 2, hz(-hd / 2)), new THREE.Vector2(-hd / 2, hz(hd / 2))]);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: hw, bevelEnabled: true, bevelThickness: 1, bevelSize: 1, bevelSegments: 2 }); geo.rotateY(Math.PI / 2); geo.translate(-hw / 2, 0, 0);
    const hm = new THREE.Mesh(geo, c.housing && c.housing.color ? K.solid(c.housing.color, 0.6) : K.M.knob); o.add(hm); o.add(piv); }
  return o;
}

export function meter(c, K) {
  const o = new THREE.Group(); const L = c.leds || {}; const n = L.count || 8; const cols = L.colors || []; const pitch = L.pitch || 4; const dia = L.dia || 2;
  const columns = L.columns ? L.columns.map((x) => x - c.x) : [0]; const vertical = c.orientation !== 'horizontal'; const first = L.y0 !== undefined ? L.y0 - c.y : -((n - 1) * pitch) / 2;
  for (const cx of columns) for (let i = 0; i < n; i++) { const col = cols[i] || cols[cols.length - 1] || '#22c55e'; const on = i >= n - (L.lit ?? Math.ceil(n * 0.6));
    const m = new THREE.Mesh(L.shape === 'rect' ? new THREE.BoxGeometry(L.w || dia, 0.4, L.d || dia * 0.6) : new THREE.CylinderGeometry(dia / 2, dia / 2, 0.4, 16), on ? K.lit(col, 1.1) : K.solid('#' + new THREE.Color(col).multiplyScalar(0.25).getHexString(), 0.4));
    if (vertical) m.position.set(cx, 0.2, first + i * pitch); else m.position.set(first + i * pitch, 0.2, cx); o.add(m); }
  return o;
}

export function touchStrip(c, K) {
  const o = new THREE.Group(); const w = c.w || 60, d = c.d || 8; o.add(at(box(w, 0.6, d, K.M.lens, 1), 0, 0.3, 0));
  const n = c.leds ? c.leds.count : Math.round(Math.max(w, d) / 4); const col = isHex(c.light) ? c.light : '#3aa0ff'; const horiz = w >= d;
  for (let i = 0; i < n; i++) { const f = (i + 0.5) / n - 0.5; const m = new THREE.Mesh(new THREE.BoxGeometry(horiz ? 1.2 : w * 0.5, 0.2, horiz ? d * 0.5 : 1.2), i % 3 === 0 ? K.lit(col, 1.2) : K.solid(0x1a2230, 0.4)); m.position.set(horiz ? f * w : 0, 0.65, horiz ? 0 : f * d); o.add(m); }
  return o;
}

// ---------------- sockets and face parts (origin on the face, +y out of it) ----------------
export function socket(c, K) {
  const { M, solid } = K; const o = new THREE.Group(); const st = (c.style || c.type || '').toLowerCase(); const add = (m, y) => { m.position.y = y; o.add(m); return m; };
  const pro = c.protrude ?? 1.5;
  if (st.startsWith('rca')) { const col = st.includes('red') ? 0xc8302a : st.includes('black') ? 0x1a1a1c : st.includes('yellow') ? 0xd8b520 : 0xe4e4e6; const r = (c.dia || 10) / 2;
    add(lathe([[2.6, 0], [r, 0], [r, 1.0], [2.6, 1.0]], solid(col, 0.45), 40), 0); add(lathe([[2.2, 0], [3.3, 0], [3.3, pro + 1.4], [2.2, pro + 1.4]], M.nickel, 32), 0); add(new THREE.Mesh(new THREE.CylinderGeometry(2.2, 2.2, 0.2, 20), M.black), pro + 1.3); add(new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.7, 0.3, 10), M.nickel), pro + 1.4); return o; }
  if (st.includes('xlr') || st.includes('combo')) { const r = (c.dia || 22) / 2; add(lathe([[0, 0], [r, 0], [r, 1.2], [r - 1, 1.6], [0, 1.6]], st.includes('silver') || st.includes('nickel') ? M.nickel : solid(0x151516, 0.5), 48), 0);
    add(new THREE.Mesh(new THREE.CylinderGeometry(r * 0.7, r * 0.7, 0.4, 40), M.hole), 1.5); if (st.includes('combo')) add(new THREE.Mesh(new THREE.CylinderGeometry(3.2, 3.2, 0.5, 24), M.nickel), 1.6);
    if (st.includes('male')) for (const [a, rr0] of [[0.5, 0.35], [2.6, 0.35], [-1.6, 0.35]]) add(at(cyl(0.6, 0.6, 2, M.gold, 10), Math.cos(a) * r * rr0, 0, Math.sin(a) * r * rr0), 1.8); return o; }
  if (st.includes('6_35') || st.includes('quarter') || st.includes('trs_1_4')) { add(lathe([[3.3, 0], [(c.dia || 13) / 2, 0], [(c.dia || 13) / 2, 1.2], [3.3, 1.2]], st.includes('black') ? solid(0x1a1a1c, 0.5) : M.nickel, st.includes('hex') ? 6 : 40), 0); add(new THREE.Mesh(new THREE.CylinderGeometry(3.2, 3.2, 0.3, 24), M.hole), 1.2); return o; }
  if (st.includes('3_5') || st.includes('mini')) { const r = (c.dia || 6) / 2; add(lathe([[1.75, 0], [r, 0], [r, pro], [1.75, pro]], solid(0x1a1a1c, 0.4), 32), 0); add(new THREE.Mesh(new THREE.CylinderGeometry(1.75, 1.75, 0.2, 20), M.hole), pro); return o; }
  if (st.startsWith('usb')) { const ow = c.opening ? c.opening.w : st.includes('usb_c') ? 9 : st.includes('usb_a') ? 12.5 : 8.5, oh = c.opening ? c.opening.hgt : st.includes('usb_c') ? 3.3 : st.includes('usb_a') ? 5.1 : 7.8;
    add(box(ow + 0.8, 1.2, oh + 0.8, M.chrome, st.includes('usb_c') ? 1.4 : 0.2), 0.6); add(box(ow - 0.4, 1.25, oh - 0.4, M.hole, st.includes('usb_c') ? 1.2 : 0.1), 0.65);
    if (!st.includes('usb_c')) add(box(st.includes('usb_a') ? ow - 1.6 : ow - 3.0, 1.3, st.includes('usb_a') ? 1.8 : oh - 3.2, st.includes('orange') ? solid(0xe0701a, 0.6) : st.includes('blue') ? solid(0x2a5bd6, 0.6) : solid(0xf2f2f2, 0.6)), 0.7); return o; }
  if (st.includes('rj45') || st.includes('ethernet') || st.includes('link')) { add(box(16, 1.2, 14, M.nickel), 0.6); add(box(12, 1.3, 9, M.hole), 0.65); return o; }
  if (st.includes('iec') || st.includes('ac_in')) { const w = c.w || 28, hh = c.hgt || 20; add(box(c.flange_w || w + 10, 1.4, hh + 4, solid(0x111112, 0.6), 1), 0.7); add(box(w - 4, 1.5, hh - 6, M.hole, 1.5), 0.75);
    if (st.includes('c8') || st.includes('figure8')) { add(at(cyl(2.2, 2.2, 1.6, M.nickel, 12), -3, 0.8, 0), 0.8); add(at(cyl(2.2, 2.2, 1.6, M.nickel, 12), 3, 0.8, 0), 0.8); } return o; }
  if (st.includes('dc')) { const r = (c.dia || 9) / 2; add(lathe([[2.5, 0], [r, 0], [r, 1.5], [2.5, 1.5]], M.nickel, 32), 0); add(new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.4, 0.3, 20), M.hole), 1.5); add(new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.7, 1, 10), M.nickel), 1.2); return o; }
  if (st.includes('kensington')) { add(box(c.w || 3, 0.4, c.hgt || 7, M.hole, 0.8), 0.2); return o; }
  if (st.includes('ground')) { add(at(cyl(1.6, 1.6, (c.protrude || 8), M.chrome, 16), 0, 0, 0), (c.protrude || 8) / 2); add(at(cyl((c.dia || 8) / 2, (c.dia || 8) / 2, 3, M.chrome, 24), 0, 0, 0), (c.protrude || 8) - 2); return o; }
  if (st.includes('sd')) { add(box(c.w || 26, 0.6, c.hgt || 3, M.hole, 0.4), 0.3); return o; }
  if (st.includes('din') || st.includes('midi')) { const r = (c.dia || 16) / 2; add(lathe([[0, 0], [r, 0], [r, 1], [0, 1]], M.nickel, 40), 0); add(new THREE.Mesh(new THREE.CylinderGeometry(r * 0.65, r * 0.65, 0.3, 32), M.hole), 1); return o; }
  // fallback: a dark round opening
  add(new THREE.Mesh(new THREE.CylinderGeometry((c.dia || 6) / 2, (c.dia || 6) / 2, 0.6, 24), M.hole), 0.3); return o;
}

// knob on a face: protrudes `protrude` mm, ribbed, pointer line
export function faceKnob(c, K) { const cc = { ...c, h: c.protrude || c.h || 10, style: c.style || 'knob_pointer' }; return knob(cc, K); }

export function partFor(c, K) {
  switch (c.type) {
    case 'knob': case 'rotary_switch': return knob(c, K);
    case 'encoder': return encoder(c, K);
    case 'joystick': return joystick(c, K);
    case 'switch': return toggle(c, K);
    case 'button': return button(c, K);
    case 'performance_pad': return pad(c, K);
    case 'jog_wheel': case 'platter': return jog(c, K);
    case 'pitch_fader': case 'channel_fader': case 'crossfader': case 'fader': return fader(c, K);
    case 'paddle_lever': return paddle(c, K);
    case 'display': return display(c, K);
    case 'led_meter': return meter(c, K);
    case 'touch_strip': return touchStrip(c, K);
    case 'socket': case 'terminal': return socket(c, K);
    default: return null;
  }
}
