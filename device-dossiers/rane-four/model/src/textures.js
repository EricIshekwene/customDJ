// Canvas textures drawn from dossier data. No maker logos are drawn: brand_mark zones stay blank.
import * as THREE from 'three';

export const PX = 6; // texture pixels per mm
const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';

function rr(ctx, x0, y0, x1, y1, r) {
  ctx.beginPath(); ctx.roundRect(x0 * PX, y0 * PX, (x1 - x0) * PX, (y1 - y0) * PX, r * PX);
}
function text(ctx, s, x, y, size, color = '#e6e7ea', align = 'center', weight = 600, spacing = 0.25) {
  if (size < 3.2) size *= 1.18;
  ctx.font = `${weight} ${size * PX}px ${FONT}`; ctx.fillStyle = color; ctx.textAlign = align; ctx.textBaseline = 'middle';
  try { ctx.letterSpacing = `${spacing * PX * 0.4}px`; } catch (e) {}
  ctx.fillText(s, x * PX, y * PX);
}
function noise(ctx, w, h, amount, seed = 1) {
  const img = ctx.getImageData(0, 0, w, h); const d = img.data; let s = seed * 9301 + 49297;
  for (let i = 0; i < d.length; i += 4) { s = (s * 1103515245 + 12345) & 0x7fffffff; const n = ((s >> 8) % 255) / 255 - 0.5; const v = n * amount; d[i] += v; d[i + 1] += v; d[i + 2] += v; }
  ctx.putImageData(img, 0, 0);
}
function knobScale(ctx, c, col = '#d9dadd') {
  const r = (c.dia || 15) / 2 + 3.4; const n = 11;
  for (let i = 0; i < n; i++) {
    const a = (225 - i * 27) * Math.PI / 180; const x = c.x + r * Math.cos(a), y = c.y - r * Math.sin(a);
    ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x * PX, y * PX, (i === 5 ? 0.55 : 0.38) * PX, 0, 7); ctx.fill();
  }
}

export function topTexture(d) {
  const [W, D] = d.top_panel.size_mm; const cv = document.createElement('canvas'); cv.width = Math.round(W * PX); cv.height = Math.round(D * PX);
  const ctx = cv.getContext('2d'); ctx.fillStyle = '#1d1e20'; ctx.fillRect(0, 0, cv.width, cv.height);
  // removable plate first
  for (const p of d.top_panel.panels_and_prints) if (p.kind === 'removable_plate') {
    const [x0, y0, x1, y1] = p.rect; ctx.fillStyle = '#0c0c0d'; rr(ctx, x0 - 0.7, y0 - 0.7, x1 + 0.7, y1 + 0.7, p.r + 0.5); ctx.fill();
    const g = ctx.createLinearGradient(0, y0 * PX, 0, y1 * PX); g.addColorStop(0, '#2b313c'); g.addColorStop(1, '#252a34'); ctx.fillStyle = g; rr(ctx, x0, y0, x1, y1, p.r); ctx.fill();
  }
  noise(ctx, cv.width, cv.height, 9, 3);
  // seams
  for (const s of d.body.seams) if (s.x) { ctx.fillStyle = '#08080a'; ctx.fillRect((s.x - 0.5) * PX, 0, 1.0 * PX, cv.height); ctx.fillStyle = 'rgba(255,255,255,0.06)'; ctx.fillRect((s.x + 0.5) * PX, 0, 0.3 * PX, cv.height); }
  for (const p of d.top_panel.panels_and_prints) {
    const [x0, y0, x1, y1] = p.rect;
    if (p.kind === 'raised_inset') { ctx.fillStyle = 'rgba(0,0,0,0.5)'; rr(ctx, x0 - 0.4, y0 - 0.2, x1 + 0.4, y1 + 0.7, p.r + 0.3); ctx.fill(); ctx.fillStyle = '#2b2d31'; rr(ctx, x0, y0, x1, y1, p.r); ctx.fill(); ctx.strokeStyle = 'rgba(255,255,255,0.08)'; ctx.lineWidth = 0.25 * PX; ctx.stroke(); }
    if (p.kind === 'printed_frame') { ctx.strokeStyle = p.color; ctx.lineWidth = 0.45 * PX; rr(ctx, x0, y0, x1, y1, p.r); ctx.stroke(); }
    if (p.kind === 'printed_icon') { ctx.strokeStyle = p.color; ctx.lineWidth = 0.35 * PX; rr(ctx, x0, y0, x1, y1, p.r); ctx.stroke(); }
    if (p.kind === 'removable_plate') for (const [sx, sy] of p.screws) { ctx.fillStyle = '#15171b'; ctx.beginPath(); ctx.arc(sx * PX, sy * PX, 2.3 * PX, 0, 7); ctx.fill(); }
    if (p.id.endsWith('stems_frame')) { ctx.fillStyle = p.color; rr(ctx, x0, y0, x1, y0 + 3.6, 1.2); ctx.fill(); text(ctx, 'STEMS', (x0 + x1) / 2, y0 + 1.9, 2.6, '#10131a'); }
    if (p.id.endsWith('channel_fx_frame')) { ctx.fillStyle = '#1d1e20'; ctx.fillRect(381 * PX, (y0 - 1) * PX, 22 * PX, 2 * PX); text(ctx, 'CHANNEL FX', 392, y0 + 3.4, 2.7); }
    if (p.id.includes('stem_split_legend')) { text(ctx, 'STEM-SPLIT', (x0 + x1) / 2, (y0 + y1) / 2 + 0.1, 2.5, p.color); }
    if (p.id.endsWith('stem_split_frame')) { ctx.strokeStyle = p.color; ctx.lineWidth = 0.3 * PX; ctx.beginPath(); ctx.moveTo(x1 * PX, 51 * PX); ctx.lineTo((x1 + 8.3) * PX, 51 * PX); ctx.lineTo((x1 + 8.3) * PX, 95 * PX); ctx.stroke(); }
  }
  const grey = '#8d9096';
  for (const c of d.top_panel.controls) {
    const hw = (c.w || c.dia || (c.cap && c.cap.w) || 10) / 2, hd = (c.d || c.dia || (c.cap && c.cap.d) || 10) / 2;
    // dark recess under every part
    if (c.type === 'button' || c.type === 'performance_pad') { ctx.fillStyle = '#0b0b0c'; rr(ctx, c.x - hw - 0.6, c.y - hd - 0.6, c.x + hw + 0.6, c.y + hd + 0.6, 1.2); ctx.fill(); }
    if (c.type === 'knob' || c.type === 'rotary_switch') {
      if (c.style !== 'fx_led_ring') knobScale(ctx, c);
      const isMic = c.id.includes('mic1'); const lab = c.sublabel;
      const small = c.style === 'grey_cap_small';
      if (lab) text(ctx, lab, c.x, c.y + (c.style === 'fx_led_ring' ? hd + 6 : small ? 11.0 : 12.0), 2.6);
      if (small) { text(ctx, 'MIN', c.x - 7.3, c.y + 7.2, 1.9, grey); text(ctx, 'MAX', c.x + 6.9, c.y + 7.2, 1.9, grey); }
      else if (c.style.includes('ring') || c.style.includes('cap')) {
        const lvl = c.id.endsWith('_level'), mb = c.id.includes('main') || c.id.includes('booth');
        text(ctx, '-∞', c.x - 7.0, c.y + 9.3, 2.2, grey); text(ctx, lvl && !isMic && !mb ? '+15dB' : (mb ? '0dB' : '+10dB'), c.x + (mb ? 7.2 : 9.2), c.y + 9.3, 2.0, grey);
        if (lvl) text(ctx, mb ? '-15dB' : '0dB', c.x, c.y - 10.6, 2.0, grey);
      }
      if (c.label) text(ctx, c.label, c.x, c.y - hd - 4.5, 2.4, '#d9a441');
      if (c.side_label) text(ctx, c.side_label, c.x + 15.2, c.y + 8.3, 5.2);
      if (c.id.endsWith('_level') && !isMic && c.id.includes('.ch')) text(ctx, c.id.match(/ch(\d)/)[1], c.x + 15.0, c.y + 14.0, 5.6);
    } else if (c.type === 'led_meter') {
      const L = c.leds; (L.columns || [c.x]).forEach((cx) => { for (let i = 0; i < L.count; i++) { ctx.fillStyle = '#060607'; ctx.beginPath(); ctx.arc(cx * PX, (L.y0 + i * L.pitch) * PX, (L.dia / 2 + 0.35) * PX, 0, 7); ctx.fill(); } });
      if (L.scale) { L.scale.forEach((s, i) => { text(ctx, s, c.x - 8.6, L.y0 + i * L.pitch, 2.1, '#cfd1d4'); text(ctx, s, c.x + 8.8, L.y0 + i * L.pitch, 2.1, '#cfd1d4'); }); text(ctx, 'dB', c.x, L.y0 - 4.4, 2.0, grey); }
    } else if (c.slot) {
      const s = c.slot; const sc = c.scale; ctx.strokeStyle = '#d2d4d8'; ctx.lineWidth = 0.32 * PX;
      if (c.orientation === 'vertical') {
        for (let i = 0; i < sc.ticks; i++) { const y = sc.y0 + (sc.y1 - sc.y0) * i / (sc.ticks - 1); ctx.beginPath(); ctx.moveTo(sc.x0 * PX, y * PX); ctx.lineTo((s.x - 2.6) * PX, y * PX); ctx.moveTo((s.x + 2.6) * PX, y * PX); ctx.lineTo(sc.x1 * PX, y * PX); ctx.stroke(); }
        ctx.fillStyle = '#020202'; rr(ctx, s.x - s.w / 2, s.y0, s.x + s.w / 2, s.y1, 1.2); ctx.fill();
        if (c.type === 'pitch_fader') { text(ctx, '0', sc.x0 - 6.5, c.y, 2.4, '#d2d4d8'); ctx.fillStyle = '#d2d4d8'; ctx.fillRect((sc.x0 - 4.5) * PX, (c.y - 0.5) * PX, 3 * PX, 1 * PX); text(ctx, '▲', sc.x0 - 2.6, sc.y0, 2.6, '#d2d4d8'); text(ctx, '▼', sc.x0 - 2.6, sc.y1, 2.6, '#d2d4d8'); text(ctx, '–', sc.x1 + 5.2, sc.y0, 3, '#d2d4d8'); text(ctx, '+', sc.x1 + 5.2, sc.y1, 3, '#d2d4d8'); }
        if (c.label) text(ctx, c.label, s.x, s.y0 - 6.0, 5.2);
      } else {
        for (let i = 0; i < sc.ticks; i++) { const x = sc.x0 + (sc.x1 - sc.x0) * i / (sc.ticks - 1); ctx.beginPath(); ctx.moveTo(x * PX, sc.y0 * PX); ctx.lineTo(x * PX, (s.y - 2.6) * PX); ctx.moveTo(x * PX, (s.y + 2.6) * PX); ctx.lineTo(x * PX, sc.y1 * PX); ctx.stroke(); }
        ctx.fillStyle = '#020202'; rr(ctx, s.x0, s.y - s.w / 2, s.x1, s.y + s.w / 2, 1.2); ctx.fill();
      }
    } else if (c.type === 'jog_wheel') {
      ctx.fillStyle = '#131315'; ctx.beginPath(); ctx.arc(c.x * PX, c.y * PX, (c.dia / 2 + 2.2) * PX, 0, 7); ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.10)'; ctx.lineWidth = 0.4 * PX; ctx.beginPath(); ctx.arc(c.x * PX, c.y * PX, (c.dia / 2 + 2.4) * PX, 0, 7); ctx.stroke();
    } else if (c.type === 'paddle_lever') {
      const [x0, y0, x1, y1] = c.well.rect; ctx.fillStyle = '#0a0a0b'; rr(ctx, x0, y0, x1, y1, c.well.r); ctx.fill(); ctx.strokeStyle = 'rgba(255,255,255,0.10)'; ctx.lineWidth = 0.3 * PX; ctx.stroke();
      text(ctx, c.sublabel, c.x, y1 + 3.0, 2.3);
    } else if (c.type === 'display') {
      ctx.fillStyle = '#050506'; rr(ctx, c.x - hw - 0.5, c.y - hd - 0.5, c.x + hw + 0.5, c.y + hd + 0.5, 1.5); ctx.fill(); if (c.label) text(ctx, c.label, c.x, c.y - hd - 2.6, 2.4);
    } else if (c.type === 'switch') {
      if (c.label) text(ctx, c.label, c.x, c.y - hd - 2.0, 2.4); if (c.sublabel) text(ctx, c.sublabel, c.x, c.y + hd + 3.6, 2.4);
      ctx.fillStyle = '#050506'; rr(ctx, c.x - 2.6, c.y - 4.6, c.x + 2.6, c.y + 4.6, 2.2); ctx.fill();
    } else {
      const dy = c.type === 'encoder' || c.type === 'joystick' ? 3.4 : 2.9;
      if (c.label) text(ctx, c.label, c.x, c.y - hd - dy, 2.5, c.label_box ? '#10131a' : '#e6e7ea');
      if (c.sublabel) text(ctx, c.sublabel, c.x, c.y + hd + dy + (c.type === 'encoder' ? 3.4 : 0), 2.4, c.type === 'encoder' ? '#e6e7ea' : grey);
      if (c.label_box) { ctx.fillStyle = c.label_box; rr(ctx, c.x - 13.2, c.y - hd - 4.8, c.x + 13.2, c.y - hd - 1.0, 0.5); ctx.fill(); text(ctx, c.label, c.x, c.y - hd - 2.8, 2.5, '#10131a'); }
      if (c.side_label) { const left = c.id.includes('fx_assign_ch2') || c.id.includes('fx_assign_ch4'); if (c.id.includes('fx_assign')) text(ctx, c.side_label + (left ? '' : ' ▸'), c.x + (left ? -14 : 14), c.y, 2.5); else text(ctx, c.side_label, c.x + 9.6, c.y, 4.0); }
      if (c.group_label) text(ctx, c.group_label.includes('PITCH') ? c.group_label : `◂  ${c.group_label}  ▸`, c.x + 9.3, c.y - hd - 3.6, 2.5);
      if (c.side_labels) { text(ctx, '◂ BPM', c.x - 9.5, c.y, 2.1); text(ctx, 'BPM ▸', c.x + 9.5, c.y, 2.1); }
    }
  }
  // one-off legends
  for (const dx of [0, d.top_panel.deck_translation_mm]) {
    text(ctx, '◂    BEAT JUMP    ▸', 41.2 + dx, 30.6, 2.3); text(ctx, 'DECK', 248.7 + dx, 86.7, 2.6); text(ctx, '⏮', 29.1 + dx, 314.2, 2.6, '#8d9096');
    text(ctx, '•• INSTANT DOUBLE', 242 + dx, 34.9, 2.2);
  }
  text(ctx, 'MIC 1', 316, 55.4, 3.0); text(ctx, 'CUE', 345.7, 242, 2.6); text(ctx, 'CUE', 437.6, 242, 2.6);
  ctx.strokeStyle = '#d2d4d8'; ctx.lineWidth = 0.3 * PX; for (const [a, b] of [[330.5, 341.5], [350, 361], [422.4, 433.4], [441.8, 452.8]]) { ctx.beginPath(); ctx.moveTo(a * PX, 242 * PX); ctx.lineTo(b * PX, 242 * PX); ctx.stroke(); }
  text(ctx, '– SAVE', 332.4, 185.4, 2.0, '#8d9096'); text(ctx, 'RESET', 351, 185.4, 2.0, '#8d9096'); text(ctx, '– SAVE', 432.3, 185.4, 2.0, '#8d9096'); text(ctx, 'RESET', 450.9, 185.4, 2.0, '#8d9096');
  text(ctx, 'MIN', 383.5, 227.3, 1.9, '#8d9096'); text(ctx, 'MAX', 399.5, 227.3, 1.9, '#8d9096');
  // source brackets
  for (const [k, a, b] of [[356.3, 338.2, 373.9], [427.6, 409.4, 444.9]]) { ctx.beginPath(); ctx.moveTo(a * PX, 28 * PX); ctx.lineTo(a * PX, 22 * PX); ctx.lineTo((k - 8) * PX, 22 * PX); ctx.moveTo((k + 8) * PX, 22 * PX); ctx.lineTo(b * PX, 22 * PX); ctx.lineTo(b * PX, 28 * PX); ctx.stroke(); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}

export function faceTexture(d, which) { // front or rear fascia, drawn in the viewer's frame
  const W = 783.3, z0 = 33.0, z1 = 87.8, H = z1 - z0; const cv = document.createElement('canvas'); cv.width = Math.round(W * PX); cv.height = Math.round(H * PX);
  const ctx = cv.getContext('2d'); const T = (c2, str, x, y, size, ...r) => text(c2, str, x, y, size * 1.3, ...r); ctx.fillStyle = '#28282a'; ctx.fillRect(0, 0, cv.width, cv.height); noise(ctx, cv.width, cv.height, 10, which === 'front' ? 5 : 7);
  const Y = (z) => (z1 - z); const panel = d[which + '_panel']; const X = (c) => which === 'front' ? c.x : c.x_rear_view;
  for (const sx of [279.5, 504.3]) { ctx.fillStyle = '#060607'; ctx.fillRect((sx - 0.5) * PX, 0, PX, cv.height); }
  for (const p of panel.prints) {
    const r = p.rect_xz || p.rect_xz_rear_view;
    if (p.kind === 'printed_frame') { ctx.strokeStyle = p.color; ctx.lineWidth = 0.4 * PX; rr(ctx, r[0], Y(r[3]), r[2], Y(r[1]), p.r); ctx.stroke(); ctx.fillStyle = '#28282a'; const tw = p.title.length * 1.9 + 4; ctx.fillRect(((r[0] + r[2]) / 2 - tw / 2) * PX, (Y(r[3]) - 1) * PX, tw * PX, 2 * PX); T(ctx, p.title, (r[0] + r[2]) / 2, Y(r[3]), 2.5); }
    if (p.kind === 'printed_lines') for (const x of p.x_rear_view) { ctx.fillStyle = '#e6e7ea'; ctx.fillRect((x - 0.25) * PX, Y(p.z[1]) * PX, 0.5 * PX, (p.z[1] - p.z[0]) * PX); }
  }
  for (const c of panel.controls) {
    const x = X(c), y = Y(c.z); const r = (c.dia || c.hgt || 8) / 2;
    if (c.type === 'knob') { knobScale(ctx, { x, y, dia: c.dia }); if (c.label) c.label.split(' ').length > 1 && c.label.length > 12 ? (T(ctx, 'CROSSFADER', x, y - 15.2, 2.5), T(ctx, 'CONTOUR', x, y - 12.2, 2.5)) : T(ctx, c.label, x, y - 12.8, 2.6); const parts = (c.scale || '').split(' .. '); if (parts.length > 1) { T(ctx, parts[0].replace('-inf', '-∞'), x - 8.5, y + 9.6, 2.1); T(ctx, parts[parts.length - 1], x + 9, y + 9.6, 2.1); if (parts.length === 3) T(ctx, parts[1], x, y - 9.6, 2.0); } }
    else if (c.type === 'switch' && which === 'front') { if (c.shape === 'slide') { T(ctx, c.label, x, y - (c.positions === 3 ? 17 : 12.5), 2.7); if (c.positions === 3) { T(ctx, 'THRU', x, y - 10.5, 2.4); T(ctx, 'L  ı ı ı  R', x, y - 7.0, 2.6); } else T(ctx, 'ON • • OFF', x, y - 8.2, 2.1); } else T(ctx, c.label, x, y - 8.5, 2.5); }
    else if (c.type === 'switch') { const [a, b] = c.label.split(' / '); T(ctx, a, x, y + 6.5 - 13.5, 2.0); T(ctx, b, x, y + 7.5, 2.0); }
    else if (c.label && which === 'rear') { const dy = c.style.startsWith('rca') || c.style.startsWith('jack') ? 0 : -(r + 5.5); if (c.label.length <= 2) T(ctx, c.label, x + r + 3.2, y, 2.5, '#9a9da2'); else if (c.style.startsWith('rca') || c.style.startsWith('jack')) { const m = c.label.match(/^(.*) (L)$/); T(ctx, m[1], x, Y(c.id.includes('booth') ? 79.5 : 71.5), 2.6); T(ctx, 'L', x + r + 3.2, y, 2.5, '#9a9da2'); } else if (c.id.includes('ground')) { T(ctx, 'PHONO', x, y - 9.6, 2.3); T(ctx, 'GROUND', x, y - 6.8, 2.3); } else if (c.id.includes('xlr')) { if (c.id.endsWith('_r')) T(ctx, 'MAIN OUT', x + 13.7, y - 20, 2.7); T(ctx, c.label.slice(-1), x + 9.5, y - 13, 2.6); } else T(ctx, c.label, x, y + dy - (c.id.includes('ac_in') ? 6 : 1), 2.7); if (c.print) T(ctx, c.print, x, y + 17.5, 1.9); }
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}

export function jogTopTextures(c) { // colour + bump for the grooved disc
  const N = 1024, R = c.top_dia / 2; const mk = () => { const cv = document.createElement('canvas'); cv.width = cv.height = N; return cv; };
  const col = mk(), bmp = mk(); const a = col.getContext('2d'), b = bmp.getContext('2d'); a.fillStyle = '#0d0e0f'; a.fillRect(0, 0, N, N); b.fillStyle = '#808080'; b.fillRect(0, 0, N, N);
  const k = N / (2 * R);
  for (let r = c.hub_dia / 2 + 3; r < R - 1; r += 2.72) { for (const [ctx, st, lw] of [[a, 'rgba(0,0,0,0.75)', 0.5], [b, '#101010', 0.7]]) { ctx.strokeStyle = st; ctx.lineWidth = lw * k; ctx.beginPath(); ctx.arc(N / 2, N / 2, r * k, 0, 7); ctx.stroke(); } a.strokeStyle = 'rgba(255,255,255,0.07)'; a.lineWidth = 0.25 * k; a.beginPath(); a.arc(N / 2, N / 2, (r + 0.5) * k, 0, 7); a.stroke(); }
  // soft sheen wedges like a record under studio light
  const g = a.createConicGradient(-0.9, N / 2, N / 2); for (const [p, v] of [[0, 0], [0.06, 0.20], [0.10, 0.30], [0.16, 0], [0.5, 0], [0.56, 0.18], [0.60, 0.26], [0.66, 0], [1, 0]]) g.addColorStop(p, `rgba(255,255,255,${v})`); a.fillStyle = g; a.fillRect(0, 0, N, N);
  const tc = new THREE.CanvasTexture(col); tc.colorSpace = THREE.SRGBColorSpace; tc.anisotropy = 8; const tb = new THREE.CanvasTexture(bmp); return [tc, tb];
}

export function jogDisplayTexture(side) { // generic deck screen, our own drawing
  const N = 512; const cv = document.createElement('canvas'); cv.width = cv.height = N; const c = cv.getContext('2d'); c.fillStyle = '#050608'; c.fillRect(0, 0, N, N);
  c.strokeStyle = '#2f5fe8'; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.arc(N / 2, N / 2, 226, -Math.PI * 0.55, Math.PI * (side ? 0.1 : 1.0)); c.stroke();
  c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#e9eaee'; c.font = `600 34px ${FONT}`; c.fillText('BEAT JUMP 16', N / 2, 150); c.font = `600 76px ${FONT}`; c.fillText('124.0', N / 2 - 6, 212); c.font = `600 60px ${FONT}`; c.fillText(side ? '05:05.7' : '02:44.5', N / 2, 330); c.font = `500 30px ${FONT}`; c.fillStyle = '#9aa0aa'; c.fillText(side ? '2  DECK' : '1  DECK', N / 2, 392); c.fillText('±8', 150, 214); c.fillText(side ? '-1.6%' : '+0.0%', 372, 214);
  let s = 7 + side; const cols = ['#ff5a5a', '#ffd23f', '#52e08a', '#4aa3ff', '#d06bff', '#ff9a3c'];
  for (let x = 96; x < 416; x += 5) { s = (s * 16807) % 2147483647; const h = 8 + (s % 30); c.fillStyle = cols[(s >> 5) % cols.length]; c.fillRect(x, 268 - h / 2, 4, h); }
  c.fillStyle = '#fff'; c.fillRect(side ? 300 : 254, 244, 4, 48);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}

export function labelTexture(lines, w, h, fg = '#ffffff', bg = '#000000', size = 2.6, frame = null) { // small emissive textures (OLED text, key caps)
  const k = 16; const cv = document.createElement('canvas'); cv.width = Math.round(w * k); cv.height = Math.round(h * k); const c = cv.getContext('2d'); c.fillStyle = bg; c.fillRect(0, 0, cv.width, cv.height);
  if (frame) { c.fillStyle = frame.color; c.fillRect(0, 0, cv.width, cv.height); c.fillStyle = bg; const f = frame.w * k; c.fillRect(f, f, cv.width - 2 * f, cv.height - 2 * f); }
  c.fillStyle = fg; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = `600 ${size * k}px ${FONT}`;
  lines.forEach((s, i) => c.fillText(s, cv.width / 2, cv.height / 2 + (i - (lines.length - 1) / 2) * size * k * 1.05));
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}

export function glowTexture() { // brighter middle, darker rim, like a backlit silicone pad
  const cv = document.createElement('canvas'); cv.width = cv.height = 128; const x = cv.getContext('2d');
  const g = x.createRadialGradient(64, 64, 6, 64, 64, 92); g.addColorStop(0, '#ffffff'); g.addColorStop(0.55, '#d8d8d8'); g.addColorStop(1, '#8a8a8a'); x.fillStyle = g; x.fillRect(0, 0, 128, 128);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
