// Canvas drawing for the device engine: the printed layer of every face (legends, scales, frames, slots),
// key-cap faces, small screens and glow maps. Everything is drawn from dossier data; nothing is traced
// from a maker image, and brand_mark zones are left blank on purpose.
import * as THREE from 'three';

export const FONT = '"Barlow Condensed", "Arial Narrow", system-ui, sans-serif';

export function canvas(w, h) { const c = document.createElement('canvas'); c.width = Math.max(2, Math.round(w)); c.height = Math.max(2, Math.round(h)); return c; }
export function toTex(cv, srgb = true) { const t = new THREE.CanvasTexture(cv); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }

export function rr(x, x0, y0, x1, y1, r) {
  r = Math.max(0, Math.min(r, (x1 - x0) / 2, (y1 - y0) / 2)); x.beginPath(); x.moveTo(x0 + r, y0); x.lineTo(x1 - r, y0); x.arcTo(x1, y0, x1, y0 + r, r);
  x.lineTo(x1, y1 - r); x.arcTo(x1, y1, x1 - r, y1, r); x.lineTo(x0 + r, y1); x.arcTo(x0, y1, x0, y1 - r, r); x.lineTo(x0, y0 + r); x.arcTo(x0, y0, x0 + r, y0, r); x.closePath();
}

// text in mm units on a context already scaled to px per mm; size is the cap height in mm (roughly)
export function text(x, s, cx, cy, size, color = '#e8e8ea', align = 'center', weight = 600, maxW = 0) {
  if (s === null || s === undefined || s === '') return; s = String(s);
  x.save(); x.fillStyle = color; x.textAlign = align; x.textBaseline = 'middle'; x.font = `${weight} ${size * 1.38}px ${FONT}`;
  if ('letterSpacing' in x) x.letterSpacing = `${size * 0.06}px`;
  let w = x.measureText(s).width; if (maxW && w > maxW) { x.translate(cx, cy); x.scale(maxW / w, 1); x.fillText(s, 0, 0); } else x.fillText(s, cx, cy);
  x.restore();
}

export function noise(x, w, h, amount = 6, seed = 7) { // fine powder-coat grain
  const img = x.getImageData(0, 0, w, h); const p = img.data; let s = seed;
  for (let i = 0; i < p.length; i += 4) { s = (s * 1103515245 + 12345) & 0x7fffffff; const n = ((s >> 16) / 32768 - 0.5) * amount; p[i] += n; p[i + 1] += n; p[i + 2] += n; }
  x.putImageData(img, 0, 0);
}

const isHex = (v) => typeof v === 'string' && /^#[0-9a-fA-F]{6}$/.test(v);
export const litColor = (c, fallback = '#e8e8ea') => (isHex(c.light) ? c.light : isHex(c.photo_color) ? c.photo_color : fallback);

// ---------- small icons, drawn centred at (cx, cy) with size s (mm) ----------
export function icon(x, name, cx, cy, s, color) {
  x.save(); x.fillStyle = color; x.strokeStyle = color; x.lineWidth = s * 0.12; x.lineJoin = 'round'; x.lineCap = 'round';
  const tri = (dir) => { x.beginPath(); const a = s * 0.5; if (dir === 'r') { x.moveTo(cx - a * 0.6, cy - a); x.lineTo(cx + a * 0.8, cy); x.lineTo(cx - a * 0.6, cy + a); }
    else if (dir === 'l') { x.moveTo(cx + a * 0.6, cy - a); x.lineTo(cx - a * 0.8, cy); x.lineTo(cx + a * 0.6, cy + a); }
    else if (dir === 'u') { x.moveTo(cx - a, cy + a * 0.6); x.lineTo(cx, cy - a * 0.8); x.lineTo(cx + a, cy + a * 0.6); } else { x.moveTo(cx - a, cy - a * 0.6); x.lineTo(cx, cy + a * 0.8); x.lineTo(cx + a, cy - a * 0.6); } x.closePath(); x.fill(); };
  switch (name) {
    case 'play': tri('r'); break;
    case 'play_pause': { const a = s * 0.42; x.beginPath(); x.moveTo(cx - s * 0.75, cy - a); x.lineTo(cx - s * 0.05, cy); x.lineTo(cx - s * 0.75, cy + a); x.closePath(); x.fill();
      x.fillRect(cx + s * 0.15, cy - a, s * 0.16, 2 * a); x.fillRect(cx + s * 0.45, cy - a, s * 0.16, 2 * a); break; }
    case 'pause': x.fillRect(cx - s * 0.3, cy - s * 0.42, s * 0.18, s * 0.84); x.fillRect(cx + s * 0.12, cy - s * 0.42, s * 0.18, s * 0.84); break;
    case 'arrow_left': tri('l'); break; case 'arrow_right': tri('r'); break; case 'arrow_up': tri('u'); break; case 'arrow_down': tri('d'); break;
    case 'record': x.beginPath(); x.arc(cx, cy, s * 0.42, 0, 7); x.stroke(); x.beginPath(); x.arc(cx, cy, s * 0.1, 0, 7); x.fill(); break;
    case 'headphones': x.beginPath(); x.arc(cx, cy + s * 0.05, s * 0.38, Math.PI, 0); x.stroke(); x.fillRect(cx - s * 0.48, cy, s * 0.2, s * 0.36); x.fillRect(cx + s * 0.28, cy, s * 0.2, s * 0.36); break;
    case 'note': x.beginPath(); x.ellipse(cx - s * 0.15, cy + s * 0.25, s * 0.18, s * 0.13, -0.4, 0, 7); x.fill(); x.fillRect(cx - s * 0.0, cy - s * 0.4, s * 0.09, s * 0.65); break;
    case 'loop': x.beginPath(); x.arc(cx, cy, s * 0.36, 0.3, Math.PI * 1.8); x.stroke(); break;
    case 'lock': x.fillRect(cx - s * 0.3, cy - s * 0.05, s * 0.6, s * 0.45); x.beginPath(); x.arc(cx, cy - s * 0.05, s * 0.2, Math.PI, 0); x.stroke(); break;
    case 'mic': x.beginPath(); x.ellipse(cx, cy - s * 0.12, s * 0.14, s * 0.24, 0, 0, 7); x.fill(); x.fillRect(cx - s * 0.03, cy + s * 0.12, s * 0.06, s * 0.3); break;
    case 'power': x.beginPath(); x.arc(cx, cy, s * 0.36, -1.1, Math.PI + 1.1); x.stroke(); x.fillRect(cx - s * 0.05, cy - s * 0.48, s * 0.1, s * 0.4); break;
    default: if (name) text(x, name, cx, cy, s * 0.5, color);
  }
  x.restore();
}

// ---------- the printed layer of the top face ----------
// d: dossier, S: px per mm. Returns { map, rough } textures covering [0, W] x [0, D] mm.
export function topPrint(d, S, opts = {}) {
  const [W, D] = d.top_panel.size_mm; const cv = canvas(W * S, D * S); const x = cv.getContext('2d'); x.scale(S, S);
  const E = d.body.engine || {}; const base = E.top_color || (d.materials || []).map((m) => m.color_hex && m.color_hex.v || m.color).find(isHex) || '#1c1c1e';
  x.fillStyle = base; x.fillRect(0, 0, W, D);
  const legend = E.legend_color || '#e6e7ea'; const dim = E.legend_dim_color || '#9a9ca1';
  const P = d.top_panel.panels_and_prints || [];
  // module plates with their own colour (a silver mixer plate, a lighter fader plate)
  for (const m of (d.body.modules || [])) if (isHex(m.color) && m.rect) { x.fillStyle = m.color; rr(x, ...m.rect, m.r || 0); x.fill(); }
  // panels first (fills), then lines and text
  const order = { raised_inset: 0, removable_plate: 0, printed_fill: 0, printed_pattern: 1, printed_box: 2, printed_frame: 3, printed_line: 3, printed_lines: 3, printed_arc: 3, printed_icon: 4, printed_text: 4, recess_ring: 5 };
  for (const p of [...P].sort((a, b) => (order[a.kind] ?? 3) - (order[b.kind] ?? 3))) drawPrint(x, p, legend);
  // seams on the top face
  for (const s of (d.body.seams || [])) if (typeof s.x === 'number') { x.fillStyle = '#070708'; x.fillRect(s.x - (s.width_mm || 0.8) / 2, s.y0 ?? 0, s.width_mm || 0.8, (s.y1 ?? D) - (s.y0 ?? 0)); }
    else if (typeof s.y === 'number') { x.fillStyle = '#070708'; x.fillRect(s.x0 ?? 0, s.y - (s.width_mm || 0.8) / 2, (s.x1 ?? W) - (s.x0 ?? 0), s.width_mm || 0.8); }
  // per control: holes, slots, scales and legends
  for (const c of d.top_panel.controls) controlPrint(x, c, legend, dim);
  if (opts.grain !== false) { x.setTransform(1, 0, 0, 1, 0, 0); noise(x, cv.width, cv.height, 5); }
  return toTex(cv);
}

function drawPrint(x, p, legend) {
  if (p.rot_deg) { const R = p.rect; const c = p.centre || (R ? [(R[0] + R[2]) / 2, (R[1] + R[3]) / 2] : [p.x || 0, p.y || 0]);
    x.save(); x.translate(c[0], c[1]); x.rotate(p.rot_deg * Math.PI / 180); x.translate(-c[0], -c[1]); drawPrint(x, { ...p, rot_deg: 0 }, legend); x.restore(); return; }
  const col = p.color || legend; const R = p.rect; const lw = p.line_mm || 0.35;
  switch (p.kind) {
    case 'raised_inset': case 'removable_plate': case 'printed_fill': x.fillStyle = col; rr(x, ...R, p.r || 0); x.fill();
      if (p.kind === 'removable_plate') { x.strokeStyle = 'rgba(0,0,0,0.6)'; x.lineWidth = 0.5; rr(x, ...R, p.r || 0); x.stroke(); }
      if (p.text) text(x, p.text, (R[0] + R[2]) / 2, (R[1] + R[3]) / 2, p.text_size || 2.2, p.text_color || legend); break;
    case 'printed_box': x.fillStyle = col; rr(x, ...R, p.r || 0); x.fill(); if (p.text) text(x, p.text, (R[0] + R[2]) / 2, (R[1] + R[3]) / 2, p.text_size || Math.min(2.6, (R[3] - R[1]) * 0.55), p.text_color || '#ffffff', 'center', 600, R[2] - R[0] - 1); break;
    case 'printed_frame': x.strokeStyle = col; x.lineWidth = lw; rr(x, ...R, p.r || 0); x.stroke();
      if (p.title) { const tw = Math.min(R[2] - R[0] - 4, p.title.length * 1.5 + 3); x.fillStyle = p.bg || '#1c1c1e'; x.fillRect((R[0] + R[2]) / 2 - tw / 2, R[1] - 1.4, tw, 2.8); text(x, p.title, (R[0] + R[2]) / 2, R[1], p.text_size || 2.0, p.text_color || col); } break;
    case 'printed_line': x.fillStyle = col; x.fillRect(R[0], R[1], Math.max(R[2] - R[0], lw), Math.max(R[3] - R[1], lw)); break;
    case 'printed_lines': { x.fillStyle = col; const ys = Array.isArray(p.y) ? p.y : R ? [R[1], R[3]] : null, xs = R ? [R[0], R[2]] : Array.isArray(p.x) && p.x.length === 2 ? p.x : null;
      if (ys) for (const v of (Array.isArray(p.x) ? p.x : p.x_list || [])) x.fillRect(v - lw / 2, ys[0], lw, ys[1] - ys[0]);
      if (xs) for (const v of (p.y_list || [])) x.fillRect(xs[0], v - lw / 2, xs[1] - xs[0], lw); break; }
    case 'printed_pattern': { x.fillStyle = col; const step = p.step_mm || 1.2, dot = p.dot_mm || 0.45; for (let yy = R[1] + step / 2; yy < R[3]; yy += step) for (let xx = R[0] + step / 2; xx < R[2]; xx += step) x.fillRect(xx - dot / 2, yy - dot / 2, dot, dot); break; }
    case 'printed_arc': x.strokeStyle = col; x.lineWidth = lw; x.beginPath(); x.arc(p.centre[0], p.centre[1], p.r, (p.from_deg) * Math.PI / 180, (p.to_deg) * Math.PI / 180); x.stroke();
      if (p.text) { const a = ((p.from_deg + p.to_deg) / 2) * Math.PI / 180; text(x, p.text, p.centre[0] + (p.r + 2) * Math.cos(a), p.centre[1] + (p.r + 2) * Math.sin(a), 1.8, col); } break;
    case 'printed_icon': if (p.icon) icon(x, p.icon, (R[0] + R[2]) / 2, (R[1] + R[3]) / 2, Math.min(R[2] - R[0], R[3] - R[1]), col); else { x.strokeStyle = col; x.lineWidth = lw; rr(x, ...R, p.r || 0.5); x.stroke(); } break;
    case 'printed_text': { const lines = Array.isArray(p.text) ? p.text : [p.text]; const h = (R[3] - R[1]) / lines.length; const vertical = (R[3] - R[1]) > (R[2] - R[0]) * 2.5 && lines.length > 0 && p.vertical !== false;
      lines.forEach((t, i) => { const cy = R[1] + h * (i + 0.5); if (vertical && p.rotate) { x.save(); x.translate((R[0] + R[2]) / 2, cy); x.rotate(-Math.PI / 2); text(x, t, 0, 0, p.text_size || Math.min(2.2, R[2] - R[0]), col); x.restore(); }
        else text(x, t, p.align === 'left' ? R[0] : p.align === 'right' ? R[2] : (R[0] + R[2]) / 2, cy, p.text_size || Math.min(2.4, h * 0.7), col, p.align || 'center'); }); break; }
    case 'recess_ring': x.strokeStyle = p.color || '#0b0b0c'; x.lineWidth = p.r1 - p.r0; x.beginPath(); x.arc(p.centre[0], p.centre[1], (p.r0 + p.r1) / 2, 0, 7); x.stroke(); break;
    case 'recess': x.fillStyle = p.color || '#0b0b0c'; rr(x, ...R, p.r || 0); x.fill(); break;
    case 'brand_mark': default: break; // left blank on purpose
  }
}

function controlPrint(x, c, legend, dim) {
  const lc = c.legend_color || legend;
  const t = c.type; const round = !!c.dia; const cx = c.x, cy = c.y;
  const halfD = round ? (c.skirt_dia || c.ring_outer_dia || c.dia) / 2 : (c.d || 0) / 2; const halfW = round ? halfD : (c.w || 0) / 2;
  // panel opening under keys and pads
  if (t === 'button' || t === 'performance_pad') {
    x.fillStyle = '#070708';
    if (round) { x.beginPath(); x.arc(cx, cy, (c.hole_dia || c.dia + 0.8) / 2, 0, 7); x.fill(); }
    else { const hw = c.hole ? c.hole.w : c.w + 0.8, hd = c.hole ? c.hole.d : c.d + 0.8; rr(x, cx - hw / 2, cy - hd / 2, cx + hw / 2, cy + hd / 2, (c.corner_r || 1) + 0.3); x.fill(); }
  }
  // fader slots and their scales
  if (c.slot) {
    const s = c.slot; x.fillStyle = '#050506';
    if ('x' in s) rr(x, s.x - s.w / 2, s.y0, s.x + s.w / 2, s.y1, s.w / 2); else rr(x, s.x0, s.y - s.w / 2, s.x1, s.y + s.w / 2, s.w / 2); x.fill();
    const sc = c.scale; if (sc && typeof sc === 'object' && sc.ticks) {
      x.fillStyle = sc.color || dim; const vert = c.orientation !== 'horizontal'; const n = sc.ticks;
      for (let i = 0; i < n; i++) { const f = i / (n - 1); const major = i === 0 || i === n - 1 || i === (n - 1) / 2 || (sc.major_every && i % sc.major_every === 0);
        if (vert) { const yy = sc.y0 + f * (sc.y1 - sc.y0); const len = major ? 3.2 : 2.0; x.fillRect(sc.x0, yy - 0.15, len, 0.3); x.fillRect(sc.x1 - len, yy - 0.15, len, 0.3); }
        else { const xx = sc.x0 + f * (sc.x1 - sc.x0); const len = major ? 3.2 : 2.0; x.fillRect(xx - 0.15, sc.y0, 0.3, len); x.fillRect(xx - 0.15, sc.y1 - len, 0.3, len); } }
      if (Array.isArray(sc.labels) && vert) { const L = sc.labels; L.forEach((s2, i) => text(x, s2, sc.x1 + 2.2, sc.y0 + (i / Math.max(1, L.length - 1)) * (sc.y1 - sc.y0), 1.6, dim, 'left')); }
    }
  }
  // knob scales: dots or an arc around the knob, 7 o'clock to 5 o'clock
  if ((t === 'knob' || t === 'rotary_switch') && c.scale && typeof c.scale === 'object') {
    const r = (c.skirt_dia || c.dia) / 2 + (c.scale.gap_mm || 1.6); x.fillStyle = c.scale.color || dim; x.strokeStyle = c.scale.color || dim; const a0 = Math.PI * 0.75, a1 = Math.PI * 2.25;
    if (c.scale.arc) { x.lineWidth = 0.35; x.beginPath(); x.arc(cx, cy, r, a0, a1); x.stroke(); }
    const n = c.scale.dots || c.scale.ticks || (c.scale.arc ? 0 : 11);
    for (let i = 0; i < n; i++) { const a = a0 + (a1 - a0) * i / (n - 1); if (c.scale.dots) { x.beginPath(); x.arc(cx + r * Math.cos(a), cy + r * Math.sin(a), 0.38, 0, 7); x.fill(); }
      else { x.save(); x.translate(cx, cy); x.rotate(a); x.fillRect(r - 0.2, -0.15, 1.4, 0.3); x.restore(); } }
    if (c.scale.centre_mark) { x.beginPath(); x.arc(cx, cy - r - 0.9, 0.45, 0, 7); x.fill(); }
  }
  // legends: label above, sublabel below, side labels left and right
  const above = cy - halfD - (c.label_gap_mm || 2.4), below = cy + halfD + (c.sublabel_gap_mm || 2.4);
  const size = c.legend_mm || (halfW > 18 ? 2.4 : 2.0);
  if (c.label && t !== 'display') text(x, c.label, cx, above, size, c.label_color || lc, 'center', 600);
  if (c.sublabel) text(x, c.sublabel + (c.sublabel_tag ? ' ' + c.sublabel_tag : ''), cx, below, size * 0.92, c.sublabel_color || lc, 'center', 600);
  if (c.group_label) text(x, c.group_label, cx, above - size * 1.6, size, lc);
  const side = c.side_label || c.side_labels; if (side) { const L = Array.isArray(side) ? side : [side];
    if (L.length >= 1) text(x, L[0], cx - halfW - 1.6, cy + (L.length > 2 ? -2 : 0), size * 0.85, lc, 'right'); if (L.length >= 2) text(x, L[1], cx + halfW + 1.6, cy + (L.length > 2 ? -2 : 0), size * 0.85, lc, 'left'); if (L.length >= 3) text(x, L[2], cx, below, size * 0.85, lc); }
}

// ---------- a vertical face (front, rear, left, right) ----------
// face: { width, z0, z1 } in mm; controls with u (along the face, from the viewer's left) and z; prints likewise.
export function facePrint(face, controls, prints, S, base, legend = '#e6e7ea') {
  const w = face.width, h = face.z1 - face.z0; const cv = canvas(w * S, h * S); const x = cv.getContext('2d'); x.scale(S, S);
  x.fillStyle = base; x.fillRect(0, 0, w, h); const Zc = (z) => face.z1 - z; // canvas y from the face top
  for (const p of prints) {
    const col = p.color || legend;
    if (p.kind === 'brand_mark') continue;
    if (p.rect_u) { const [u0, z0, u1, z1] = p.rect_u; if (p.kind === 'printed_frame') { x.strokeStyle = col; x.lineWidth = 0.35; rr(x, u0, Zc(z1), u1, Zc(z0), p.r || 1); x.stroke(); if (p.title) text(x, p.title, (u0 + u1) / 2, Zc(z1) + 1.8, 2.0, col); }
      else if (p.kind === 'recess' || p.kind === 'well') { x.fillStyle = p.color || '#0d0d0e'; rr(x, u0, Zc(z1), u1, Zc(z0), p.r || 1.5); x.fill(); }
      else if (p.kind === 'printed_box') { x.fillStyle = col; rr(x, u0, Zc(z1), u1, Zc(z0), p.r || 0); x.fill(); if (p.text) text(x, p.text, (u0 + u1) / 2, Zc((z0 + z1) / 2), 1.8, p.text_color || '#fff'); }
      else if (p.kind === 'printed_line') { x.fillStyle = col; x.fillRect(u0, Zc(z1), Math.max(0.3, u1 - u0), Math.max(0.3, z1 - z0)); } }
    if (p.lines_u) { x.fillStyle = col; for (const u of p.lines_u) x.fillRect(u - 0.18, Zc(p.z[1]), 0.36, p.z[1] - p.z[0]); }
    if (p.text && p.u !== undefined) text(x, p.text, p.u, Zc(p.z), p.size || 1.7, col, p.align || 'center');
  }
  for (const c of controls) { const lab = c.label && !/icon$/.test(c.label) ? c.label : null; if (lab && c.print_label !== false) text(x, lab, c.u, Zc(c.z + (c.dia || c.hgt || 8) / 2 + 2.2), 1.6, legend); }
  return toTex(cv);
}

// ---------- key caps ----------
export function capTexture(c, pxmm = 24) {
  const w = c.w || c.dia, d = c.d || c.dia; const cv = canvas(w * pxmm, d * pxmm); const x = cv.getContext('2d'); x.scale(pxmm, pxmm);
  const lit = litColor(c); const st = c.style || '';
  const framed = st.startsWith('framed'); const capBg = c.cap_color || (framed ? '#151517' : '#000000');
  x.fillStyle = capBg; x.fillRect(0, 0, w, d);
  if (framed) { x.strokeStyle = lit; x.lineWidth = Math.max(0.35, Math.min(w, d) * 0.06); rr(x, 0.55, 0.55, w - 0.55, d - 0.55, 0.6); x.stroke(); }
  const fg = framed || c.cap_text_lit !== false ? lit : '#e8e8ea';
  if (c.cap_icon) icon(x, c.cap_icon, w / 2, d / 2, Math.min(w, d) * 0.55, fg);
  else if (c.cap_text) { const lines = String(c.cap_text).split('\n'); const sz = Math.min(d * 0.32 / lines.length * 1.6, 2.8); lines.forEach((t, i) => text(x, t, w / 2, d / 2 + (i - (lines.length - 1) / 2) * sz * 1.5, sz, fg, 'center', 600, w - 1.4)); }
  return toTex(cv);
}

export function glowTexture() { // a backlit silicone pad: brighter middle, darker rim
  const cv = canvas(128, 128); const x = cv.getContext('2d'); const g = x.createRadialGradient(64, 64, 6, 64, 64, 92);
  g.addColorStop(0, '#ffffff'); g.addColorStop(0.55, '#d8d8d8'); g.addColorStop(1, '#7c7c7c'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return toTex(cv);
}

// generic screen content, our own drawing: two waveform lanes, a track list, a few UI bars
export function screenTexture(w, h, kind = 'lcd', accent = '#2f8cff', seed = 1) {
  const S = Math.max(4, Math.min(12, 2048 / Math.max(w, h))); const cv = canvas(w * S, h * S); const x = cv.getContext('2d'); x.scale(S, S);
  x.fillStyle = '#05070a'; x.fillRect(0, 0, w, h); let s = seed * 9301;
  const rnd = () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
  if (kind === 'oled') { x.fillStyle = '#d8dde3'; for (let i = 0; i < 3; i++) x.fillRect(w * 0.08, h * (0.25 + i * 0.22), w * (0.3 + rnd() * 0.5), h * 0.08); return toTex(cv); }
  if (kind === 'segment') { x.fillStyle = accent; text(x, '128.0', w / 2, h / 2, h * 0.5, accent); return toTex(cv); }
  if (kind === 'round') { x.fillStyle = '#0a0d12'; x.beginPath(); x.arc(w / 2, h / 2, w / 2, 0, 7); x.fill(); x.strokeStyle = accent; x.lineWidth = w * 0.05; x.beginPath(); x.arc(w / 2, h / 2, w * 0.38, -1.4, 3.2); x.stroke();
    text(x, '00:00', w / 2, h / 2, w * 0.1, '#e9eef5'); return toTex(cv); }
  const lane = (y0, y1, col) => { const mid = (y0 + y1) / 2; x.fillStyle = col; for (let u = 0.02 * w; u < w * 0.98; u += 0.35) { const a = (0.25 + 0.75 * Math.abs(Math.sin(u * 0.37 + seed) * Math.sin(u * 0.071))) * (y1 - y0) * 0.45; x.fillRect(u, mid - a, 0.25, 2 * a); } };
  lane(h * 0.05, h * 0.2, accent); lane(h * 0.22, h * 0.37, '#ff8a3d');
  x.fillStyle = '#151a22'; x.fillRect(0, h * 0.42, w, h * 0.58);
  for (let i = 0; i < 7; i++) { const yy = h * (0.46 + i * 0.075); x.fillStyle = i === 2 ? '#1f3550' : '#10141b'; x.fillRect(w * 0.02, yy, w * 0.96, h * 0.065); x.fillStyle = '#9aa6b5'; x.fillRect(w * 0.05, yy + h * 0.022, w * (0.25 + rnd() * 0.35), h * 0.02); }
  return toTex(cv);
}
