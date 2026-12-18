// Device-specific shapes the engine does not draw yet (engine extend hook, see engine/README.md).
// Everything comes from dossier.json; nothing is traced from a maker image and no logo is drawn.
//  1. pads lit at the edge only: a dark top face on each lit pad (performance_pad.top)
//  2. jog centre print: a ring of printed ticks and a silver ring on the glossy centre disc (jog_wheel.centre_print)
//  3. a legend rotated to any angle, in a frame (panels_and_prints kind 'printed_text_rotated')
//  4. rear and front face legends, frames and icons (the engine skips face prints on a drafted shell)
const FONT = '"Barlow Condensed", "Arial Narrow", system-ui, sans-serif';

function canvasOf(wmm, hmm, S) {
  const c = document.createElement('canvas'); c.width = Math.max(2, Math.round(wmm * S)); c.height = Math.max(2, Math.round(hmm * S));
  const x = c.getContext('2d'); x.scale(S, S); return [c, x];
}
function txt(x, s, cx, cy, size, color, align = 'center') {
  x.save(); x.fillStyle = color; x.textAlign = align; x.textBaseline = 'middle'; x.font = `600 ${size * 1.38}px ${FONT}`;
  if ('letterSpacing' in x) x.letterSpacing = `${size * 0.06}px`; x.fillText(s, cx, cy); x.restore();
}
function rrect(x, x0, y0, x1, y1, r) {
  r = Math.max(0, Math.min(r, (x1 - x0) / 2, (y1 - y0) / 2)); x.beginPath(); x.moveTo(x0 + r, y0); x.lineTo(x1 - r, y0); x.arcTo(x1, y0, x1, y0 + r, r);
  x.lineTo(x1, y1 - r); x.arcTo(x1, y1, x1 - r, y1, r); x.lineTo(x0 + r, y1); x.arcTo(x0, y1, x0, y1 - r, r); x.lineTo(x0, y0 + r); x.arcTo(x0, y0, x0 + r, y0, r); x.closePath();
}
// small face icons, drawn with lines in a box of `s` mm centred at (cx, cy)
function faceIcon(x, name, cx, cy, s, col) {
  x.save(); x.strokeStyle = col; x.fillStyle = col; x.lineWidth = Math.max(0.25, s * 0.08); x.lineJoin = 'round'; x.lineCap = 'round';
  const L = (pts) => { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(cx + a * s, cy + b * s) : x.moveTo(cx + a * s, cy + b * s))); x.stroke(); };
  if (name === 'lock') { rrect(x, cx - 0.3 * s, cy - 0.05 * s, cx + 0.3 * s, cy + 0.42 * s, 0.05 * s); x.stroke(); x.beginPath(); x.arc(cx, cy - 0.05 * s, 0.2 * s, Math.PI, 0); x.stroke(); }
  else if (name === 'phone') { rrect(x, cx - 0.22 * s, cy - 0.45 * s, cx + 0.22 * s, cy + 0.45 * s, 0.06 * s); x.stroke(); }
  else if (name === 'laptop') { rrect(x, cx - 0.36 * s, cy - 0.32 * s, cx + 0.36 * s, cy + 0.12 * s, 0.03 * s); x.stroke(); L([[-0.5, 0.3], [0.5, 0.3]]); }
  else if (name === 'plug') { rrect(x, cx - 0.2 * s, cy - 0.15 * s, cx + 0.2 * s, cy + 0.2 * s, 0.05 * s); x.stroke(); L([[-0.1, -0.15], [-0.1, -0.4]]); L([[0.1, -0.15], [0.1, -0.4]]); L([[0, 0.2], [0, 0.45]]); }
  else if (name === 'headphones') { x.beginPath(); x.arc(cx, cy + 0.08 * s, 0.38 * s, Math.PI, 0); x.stroke(); x.fillRect(cx - 0.48 * s, cy + 0.05 * s, 0.2 * s, 0.36 * s); x.fillRect(cx + 0.28 * s, cy + 0.05 * s, 0.2 * s, 0.36 * s); }
  x.restore();
}
function decalMat(THREE, cv) {
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 0.8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
}
function roundedRectGeo(THREE, w, d, r) {
  const s = new THREE.Shape(); const x0 = -w / 2, y0 = -d / 2, x1 = w / 2, y1 = d / 2; r = Math.min(r, w / 2 - 0.01, d / 2 - 0.01);
  s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
  s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, Math.PI * 1.5);
  const g = new THREE.ShapeGeometry(s, 8); g.rotateX(-Math.PI / 2); return g;
}

export default function extend(group, d, THREE, { panel, K, X, W, D, TOP }) {
  const E = d.body.engine || {}; const legend = E.legend_color || '#e3e4e6';
  const ctrls = d.top_panel.controls;

  // engine objects of a top control (placed by the engine at its x, y)
  const partsAt = (c) => panel.children.filter((o) => o.type === 'Group' && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01);

  // 0. low fill from behind, mirroring the engine's low front fill, so the rear panel reads in a straight rear view
  const rearFill = new THREE.DirectionalLight(0xffffff, 1.9); rearFill.position.set(0, 0.1 * D * 4, -D * 4); group.add(rearFill);

  // 1. pads: grey translucent body, a lit ring at the top edge and a dark top (the engine lights the whole pad)
  const padGrey = new THREE.MeshStandardMaterial({ color: '#6b6c70', roughness: 0.6 });
  for (const c of ctrls) if (c.type === 'performance_pad' && c.top && c.top.w) {
    for (const o of partsAt(c)) o.traverse((m) => { if (m.isMesh) m.material = padGrey; });
    const h = (c.h || 2); const col = c.photo_color || c.light || '#ff8f2e';
    const ring = new THREE.Shape(); const w = c.w, dd = c.d, r = Math.min(c.corner_r || 1.4, w / 2 - 0.1);
    ring.moveTo(-w / 2 + r, -dd / 2); ring.lineTo(w / 2 - r, -dd / 2); ring.absarc(w / 2 - r, -dd / 2 + r, r, -Math.PI / 2, 0); ring.lineTo(w / 2, dd / 2 - r); ring.absarc(w / 2 - r, dd / 2 - r, r, 0, Math.PI / 2);
    ring.lineTo(-w / 2 + r, dd / 2); ring.absarc(-w / 2 + r, dd / 2 - r, r, Math.PI / 2, Math.PI); ring.lineTo(-w / 2, -dd / 2 + r); ring.absarc(-w / 2 + r, -dd / 2 + r, r, Math.PI, Math.PI * 1.5);
    const iw = c.top.w + 0.25, id = c.top.d + 0.25, ir = 1.0; const hole = new THREE.Path();
    hole.moveTo(-iw / 2 + ir, -id / 2); hole.lineTo(iw / 2 - ir, -id / 2); hole.absarc(iw / 2 - ir, -id / 2 + ir, ir, -Math.PI / 2, 0); hole.lineTo(iw / 2, id / 2 - ir); hole.absarc(iw / 2 - ir, id / 2 - ir, ir, 0, Math.PI / 2);
    hole.lineTo(-iw / 2 + ir, id / 2); hole.absarc(-iw / 2 + ir, id / 2 - ir, ir, Math.PI / 2, Math.PI); hole.lineTo(-iw / 2, -id / 2 + ir); hole.absarc(-iw / 2 + ir, -id / 2 + ir, ir, Math.PI, Math.PI * 1.5);
    ring.holes.push(hole); const rg = new THREE.ShapeGeometry(ring, 8); rg.rotateX(-Math.PI / 2);
    const lit = K && K.lit ? K.lit(col, 1.1) : new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: 0.9 });
    const rm = new THREE.Mesh(rg, lit); rm.position.set(X(c.x), h + 0.02, c.y); panel.add(rm);
    const m = new THREE.Mesh(roundedRectGeo(THREE, c.top.w, c.top.d, 1.0), new THREE.MeshStandardMaterial({ color: c.top.color || '#19191b', roughness: 0.55 }));
    m.position.set(X(c.x), h + 0.03, c.y); m.receiveShadow = true; panel.add(m);
  }

  // 1b. round key faces: legend size, spun-metal finish, lit face colour (the engine caps these)
  for (const c of ctrls) if (c.type === 'button' && c.cap_face && c.dia) {
    const f = c.cap_face; const dia = f.dia || c.dia; const S = 32; const n = Math.round(dia * S);
    const mk = () => { const cv = document.createElement('canvas'); cv.width = cv.height = n; const x = cv.getContext('2d'); x.scale(S, S); return [cv, x]; };
    const [cv, x] = mk(); const [ce, xe] = mk(); const R = dia / 2;
    x.fillStyle = f.bg || '#121214'; x.beginPath(); x.arc(R, R, R, 0, 7); x.fill(); xe.fillStyle = '#000'; xe.fillRect(0, 0, dia, dia);
    if (f.finish === 'spun_black' && x.createConicGradient) { const g = x.createConicGradient(0.6, R, R); // brushed, spun look: soft highlight sectors
      for (const [t, cc] of [[0, '#0c0c0d'], [0.1, '#3a3b3e'], [0.2, '#0e0e10'], [0.5, '#0c0c0d'], [0.6, '#38393c'], [0.7, '#0e0e10'], [1, '#0c0c0d']]) g.addColorStop(t, cc);
      x.fillStyle = g; x.beginPath(); x.arc(R, R, R * 0.98, 0, 7); x.fill(); }
    if (f.lit && f.bg) { xe.fillStyle = f.bg; xe.beginPath(); xe.arc(R, R, R, 0, 7); xe.fill(); }
    for (const [ctx, emi] of [[x, false], [xe, true]]) {
      const tc = emi && f.lit && f.bg ? '#000' : (f.text_color || '#e8e8ea');
      if (f.text) { const L = String(f.text).split('\n'); L.forEach((t, i) => txt(ctx, t, R, R + (i - (L.length - 1) / 2) * f.text_mm * 1.25, f.text_mm, tc)); }
      if (f.icon === 'play_pause') { const s2 = f.icon_mm || 5; ctx.fillStyle = emi && f.lit && f.bg ? '#000' : (f.icon_color || '#e8e8ea');
        ctx.beginPath(); ctx.moveTo(R - s2 * 0.85, R - s2 * 0.4); ctx.lineTo(R - s2 * 0.05, R); ctx.lineTo(R - s2 * 0.85, R + s2 * 0.4); ctx.closePath(); ctx.fill();
        ctx.fillRect(R + s2 * 0.12, R - s2 * 0.38, s2 * 0.17, s2 * 0.76); ctx.fillRect(R + s2 * 0.45, R - s2 * 0.38, s2 * 0.17, s2 * 0.76);
        ctx.save(); ctx.strokeStyle = ctx.fillStyle; ctx.lineWidth = s2 * 0.08; ctx.beginPath(); ctx.moveTo(R + s2 * 0.02, R + s2 * 0.42); ctx.lineTo(R + s2 * 0.1, R - s2 * 0.42); ctx.stroke(); ctx.restore(); }
    }
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; const emt = new THREE.CanvasTexture(ce); emt.colorSpace = THREE.SRGBColorSpace;
    const mat = new THREE.MeshStandardMaterial({ map: tex, emissiveMap: emt, emissive: '#ffffff', emissiveIntensity: f.lit && f.bg ? 0.4 : 0.9, roughness: f.finish === 'spun_black' ? 0.32 : 0.5, metalness: f.finish === 'spun_black' ? 0.35 : 0 });
    const disc = new THREE.Mesh(new THREE.CircleGeometry(R, 64), mat); disc.rotation.x = -Math.PI / 2; disc.position.set(X(c.x), (c.h || 2) + 0.07, c.y); panel.add(disc);
  }

  // 1c. jog rim dimples: dished ovals that follow the slope (the engine draws small dark beads)
  for (const c of ctrls) if (c.type === 'jog_wheel' && c.scallop) {
    for (const o of partsAt(c)) o.traverse((m) => { if (m.isInstancedMesh && m.geometry.type === 'SphereGeometry') m.visible = false; });
    const sc = c.scallop; const R = c.dia / 2, RT = (c.top_dia || c.dia * 0.88) / 2, h = c.h || 10;
    const P0 = [R - 0.3, h * 0.35], P1 = [RT + 1.4, h - 1.0]; const dr = P1[0] - P0[0], dz = P1[1] - P0[1]; const len = Math.hypot(dr, dz); const nr = dz / len, nz = -dr / len;
    const sc0 = (P0[0] - sc.r_mm) / (P0[0] - P1[0]); const cosA = Math.abs(dr) / len; const halfS = Math.min(0.48, (sc.d_mm / cosA) / 2 / len);
    const s0 = Math.max(0.02, sc0 - halfS), s1 = Math.min(0.98, sc0 + halfS); const dth = (sc.w_mm / 2) / sc.r_mm;
    const cv = document.createElement('canvas'); cv.width = 256; cv.height = 128; const x = cv.getContext('2d');
    const g = x.createRadialGradient(128, 70, 8, 128, 64, 128); g.addColorStop(0, '#0a0a0b'); g.addColorStop(0.55, '#141416'); g.addColorStop(0.85, '#3a3b3f'); g.addColorStop(1, '#5a5b60');
    x.fillStyle = g; x.beginPath(); x.ellipse(128, 64, 126, 62, 0, 0, 7); x.fill();
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    const mat = new THREE.MeshStandardMaterial({ map: tex, transparent: true, alphaTest: 0.5, roughness: 0.42, metalness: 0.1, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
    const NU = 16, NV = 8; const grp = new THREE.Group(); grp.position.set(X(c.x), 0, c.y); panel.add(grp);
    for (let k = 0; k < sc.count; k++) { const a0 = k / sc.count * Math.PI * 2; const pos = [], uv = [], idx = [];
      for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) { const s = s0 + (s1 - s0) * j / NV, th = a0 - dth + 2 * dth * i / NU;
        const rr = P0[0] + dr * s + nr * 0.12, zz = P0[1] + dz * s + nz * 0.12; pos.push(rr * Math.cos(th), zz, rr * Math.sin(th)); uv.push(i / NU, j / NV); }
      for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) { const a = j * (NU + 1) + i, b = a + 1, cc = a + NU + 1, d2 = cc + 1; idx.push(a, cc, b, b, cc, d2); }
      const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(idx); geo.computeVertexNormals();
      const m = new THREE.Mesh(geo, mat); m.material.side = THREE.DoubleSide; grp.add(m); }
  }

  // 2. jog centre print on the hub
  for (const c of ctrls) if (c.type === 'jog_wheel' && c.centre_print) {
    const cp = c.centre_print; const y = (c.h || 10) + (c.hub_dia ? 0.8 : 0) + 0.03;
    const g = new THREE.Group(); g.position.set(X(c.x), y, c.y); panel.add(g);
    if (cp.silver_ring) { const s = cp.silver_ring; const m = new THREE.Mesh(new THREE.RingGeometry(s.inner_dia / 2, s.outer_dia / 2, 160),
      new THREE.MeshStandardMaterial({ color: s.color || '#c2c4c7', roughness: 0.35, metalness: 0.45, emissive: s.color || '#c2c4c7', emissiveIntensity: 0.05 }));
      m.rotation.x = -Math.PI / 2; m.position.y = 0.02; g.add(m); }
    if (cp.tick_ring) { const t = cp.tick_ring; const n = t.count || 120; const len = t.r1 - t.r0; const rm = (t.r0 + t.r1) / 2;
      const im = new THREE.InstancedMesh(new THREE.BoxGeometry(len, 0.04, t.tick_w_mm || 0.45),
        new THREE.MeshStandardMaterial({ color: t.color || '#b9babc', roughness: 0.5, emissive: t.color || '#b9babc', emissiveIntensity: 0.15 }), n);
      const m4 = new THREE.Matrix4(); const q = new THREE.Quaternion(); const ax = new THREE.Vector3(0, 1, 0);
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; q.setFromAxisAngle(ax, -a); m4.compose(new THREE.Vector3(rm * Math.cos(a), 0.02, rm * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4); }
      g.add(im); }
  }

  // 3. rotated legends in a frame
  for (const p of (d.top_panel.panels_and_prints || [])) if (p.kind === 'printed_text_rotated') {
    const sz = p.text_size || 2; const fw = (p.frame && p.frame.w) || String(p.text).length * sz * 0.8; const fd = (p.frame && p.frame.d) || sz * 1.6;
    const S = 24; const [cv, x] = canvasOf(fw + 1, fd + 1, S); const col = p.color || legend;
    if (p.frame) { x.strokeStyle = col; x.lineWidth = 0.3; // a frame with pointed ends, like an arrow both ways
      const a = 0.5, b = 0.5 + fw, c0 = 0.5, c1 = 0.5 + fd, k = fd / 2; x.beginPath(); x.moveTo(a + k, c0); x.lineTo(b - k, c0); x.lineTo(b, (c0 + c1) / 2); x.lineTo(b - k, c1); x.lineTo(a + k, c1); x.lineTo(a, (c0 + c1) / 2); x.closePath(); x.stroke(); }
    txt(x, String(p.text), (fw + 1) / 2, (fd + 1) / 2 + 0.05, sz, col);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(fw + 1, fd + 1), decalMat(THREE, cv)); m.rotation.order = 'YXZ'; m.rotation.x = -Math.PI / 2;
    m.rotation.y = -(p.rotate_deg || 0) * Math.PI / 180; m.position.set(X(p.centre[0]), 0.05, p.centre[1]); panel.add(m);
  }

  // 4. rear and front face prints (z above the desk; x in the unit frame, the rear canvas is mirrored)
  const lip = (d.body.measured || {}).top_plate_lip_mm; const z0 = 4.6, z1 = TOP - 0.6;
  for (const side of ['rear', 'front']) {
    const P = (d[side + '_panel'] || {}).prints || []; if (!P.length) continue;
    const S = 12; const [cv, x] = canvasOf(W, z1 - z0, S); const Zc = (z) => z1 - z; const U = (xx) => (side === 'rear' ? W - xx : xx); const col = legend;
    for (const p of P) {
      if (p.kind === 'brand_mark') continue;
      if (p.kind === 'printed_text') txt(x, p.text, U(p.x), Zc(p.z), p.size || 1.8, p.color || col);
      else if (p.kind === 'printed_icon') faceIcon(x, p.icon, U(p.x), Zc(p.z), p.size || 3, p.color || col);
      else if (p.kind === 'printed_arc') { x.save(); x.strokeStyle = p.color || col; x.lineWidth = p.line_mm || 0.3; x.beginPath(); x.arc(U(p.x), Zc(p.z), p.r, p.from_deg * Math.PI / 180, p.to_deg * Math.PI / 180); x.stroke(); x.restore(); }
      else if (p.kind === 'recess_circle') { x.fillStyle = p.color || '#0d0d0f'; x.beginPath(); x.arc(U(p.x), Zc(p.z), p.r, 0, 7); x.fill(); }
      else if (p.kind === 'printed_ring') { x.save(); x.strokeStyle = p.color || col; x.lineWidth = p.line_mm || 0.3; const cx = U(p.x), cy = Zc(p.z); x.beginPath(); x.arc(cx, cy, p.r, 0, 7); x.stroke();
        const k = p.r * 0.7; x.beginPath(); x.moveTo(cx - k, cy - k); x.lineTo(cx + k, cy + k); x.moveTo(cx + k, cy - k); x.lineTo(cx - k, cy + k); x.stroke(); x.restore(); }
      else if (p.rect_xz && (p.kind === 'printed_frame' || p.kind === 'recess')) { const [a, zb, b, zt] = p.rect_xz; const u0 = Math.min(U(a), U(b)), u1 = Math.max(U(a), U(b));
        rrect(x, u0, Zc(zt), u1, Zc(zb), p.r || 0.8); if (p.kind === 'recess') { x.fillStyle = p.color || '#111113'; x.fill(); } else { x.strokeStyle = p.color || col; x.lineWidth = p.line_mm || 0.3; x.stroke(); } }
    }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(W, z1 - z0), decalMat(THREE, cv)); m.position.set(0, (z0 + z1) / 2, side === 'rear' ? -D / 2 - 0.06 : D / 2 + 0.06);
    if (side === 'rear') m.rotation.y = Math.PI; group.add(m);
  }
}

// Workaround for the engine's build shim: it assigns window.__EXTEND__ only after main.js has run (ES imports are
// evaluated before the shim's own body), so main.js never sees the hook. This module is imported first, so register here.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
