// Shapes the engine does not draw yet for the 4-channel club mixer. Everything is read from dossier.json.
// - the lower base: chamfered in at the ends and front below the upper shell, flush at the rear; the rear-face print cut to that outline
// - the raised end rails, black hex / cross-head screw heads
// - knob dials: 300 deg dot scales with a bigger 12 o'clock dot and a hollow 0 dB ring, filter crescents, selector position dots,
//   small printed symbols (USB trident, fader-curve marks)
// - knobs on a light base ring, white levers on the slide switches, rubber covers over the USB ports
// - the time-division touch strip: bevelled well, LED windows and printed divisions
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const B = d.body; const meas = B.measured || {}; const C = d.top_panel.controls; const PR = d.top_panel.panels_and_prints || [];
  const E = B.engine || {}; const bodyHex = E.body_color || '#141416';
  const FONT = '"Barlow Condensed", "Arial Narrow", system-ui, sans-serif';
  const shadow = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const findAt = (c) => panel.children.find((o) => Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);
  const rrect = (w, h, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -h / 2; r = Math.min(r, w / 2 - 0.01, h / 2 - 0.01);
    s.moveTo(x0 + r, y0); s.lineTo(x0 + w - r, y0); s.quadraticCurveTo(x0 + w, y0, x0 + w, y0 + r); s.lineTo(x0 + w, y0 + h - r); s.quadraticCurveTo(x0 + w, y0 + h, x0 + w - r, y0 + h);
    s.lineTo(x0 + r, y0 + h); s.quadraticCurveTo(x0, y0 + h, x0, y0 + h - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  const slab = (w, dd, h, r, mat, bev = 0.3) => { const g = new THREE.ExtrudeGeometry(rrect(w - 2 * bev, dd - 2 * bev, Math.max(0.05, r - bev)), { depth: Math.max(0.05, h - 2 * bev), bevelEnabled: bev > 0, bevelThickness: bev, bevelSize: bev, bevelSegments: 2, curveSegments: 6 });
    g.rotateX(-Math.PI / 2); g.translate(0, bev, 0); return new THREE.Mesh(g, mat); };

  // ---------- lower base: chamfer in below the upper shell, then straight down to the feet; flush at the rear ----------
  const lb = meas.lower_base || { chamfer_from_z: 61.1, chamfer_to_z: 45.3, inset_sides: 10.15, inset_front: 10.15, inset_rear: 0, z_bottom: 3.2 };
  const levels = [[lb.chamfer_from_z + 0.35, 0.3, 0.3], [lb.chamfer_to_z, lb.inset_sides, lb.inset_front], [lb.z_bottom + 0.05, lb.inset_sides, lb.inset_front]];
  { const pos = []; const ring = ([z, s, f]) => [[-W / 2 + s, z, -D / 2 + lb.inset_rear], [W / 2 - s, z, -D / 2 + lb.inset_rear], [W / 2 - s, z, D / 2 - f], [-W / 2 + s, z, D / 2 - f]];
    const R = levels.map(ring); const quad = (a, b, c, e) => pos.push(...a, ...b, ...c, ...a, ...c, ...e);
    for (let k = 0; k < R.length - 1; k++) for (let i = 0; i < 4; i++) { const j = (i + 1) % 4; quad(R[k][i], R[k + 1][i], R[k + 1][j], R[k][j]); }
    const bt = R[R.length - 1]; quad(bt[0], bt[3], bt[2], bt[1]);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals();
    const m = new THREE.Mesh(g, K.solid(bodyHex, E.body_roughness ?? 0.6, 0.05)); m.material.side = THREE.DoubleSide; group.add(shadow(m)); }

  // ---------- rear-face print cut to the body outline (the engine's plane is a full rectangle) ----------
  const rearPl = group.children.find((o) => o.isMesh && o.geometry && o.geometry.type === 'PlaneGeometry' && o.material && o.material.map && o.position.z < -D / 2);
  if (rearPl) { const z0 = FOOT, z1 = TOP, zc = (z0 + z1) / 2, s = lb.inset_sides, e = 0.45;
    const pts = [[e, lb.chamfer_from_z], [e, z1 - 0.7], [W - e, z1 - 0.7], [W - e, lb.chamfer_from_z], [W - s, lb.chamfer_to_z], [W - s, z0 + 0.3], [s, z0 + 0.3], [s, lb.chamfer_to_z]];
    const sh = new THREE.Shape(pts.map(([u, z]) => new THREE.Vector2(u - W / 2, z - zc))); const g = new THREE.ShapeGeometry(sh);
    const p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, (p.getX(i) + W / 2) / W, (p.getY(i) + zc - z0) / (z1 - z0));
    rearPl.geometry.dispose(); rearPl.geometry = g; rearPl.material.map.repeat.set(1, 1); rearPl.material.map.offset.set(0, 0); rearPl.material.map.needsUpdate = true; }

  // ---------- raised end rails ----------
  const sr = meas.side_rails; if (sr) for (const [x0, x1] of sr.x) { const w = x1 - x0, hh = sr.above_top_mm + 0.6;
    const m = slab(w, D, hh, 0.8, K.solid(bodyHex, 0.5, 0.1), 0.35); m.position.set(X((x0 + x1) / 2), -0.6, D / 2); panel.add(shadow(m)); }

  // ---------- screw heads ----------
  const screwMat = K.solid('#0d0d0f', 0.45, 0.3), sockMat = K.solid('#000000', 0.9);
  for (const p of PR) if (p.kind === 'screw_heads') for (const [x, y] of p.points) { const r = (p.dia || 3.6) / 2;
    const h = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.5, 24), screwMat); h.position.set(X(x), 0.25, y); panel.add(h);
    if (/hex/.test(p.style)) { const s = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.45, r * 0.45, 0.06, 6), sockMat); s.position.set(X(x), 0.52, y); panel.add(s); }
    else for (const a of [0, Math.PI / 2]) { const b = new THREE.Mesh(new THREE.BoxGeometry(r * 1.4, 0.06, 0.35), sockMat); b.rotation.y = a; b.position.set(X(x), 0.52, y); panel.add(b); } }

  // ---------- printed dials and symbols, drawn into the engine's top print ----------
  const top = panel.children.find((o) => o.isMesh && o.geometry.type === 'ShapeGeometry' && o.material && o.material.map && o.material.map.image && o.material.map.image.getContext);
  if (top) { const cv = top.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0);
    const legend = E.legend_color || '#e9eaec'; const rad = Math.PI / 180;
    const P = (c, r, a) => [c.x + r * Math.sin(a * rad), c.y - r * Math.cos(a * rad)];
    for (const c of C) { const g = c.dial; if (!g) continue;
      if (!g.kind) { const n = g.dots || 11, sw = g.sweep_deg || 300; for (let i = 0; i < n; i++) { const a = -sw / 2 + sw * i / (n - 1); const [px, py] = P(c, g.r, a);
          if ((g.hollow_deg || []).some((h) => Math.abs(h - a) < 1)) { x.strokeStyle = legend; x.lineWidth = 0.28; x.beginPath(); x.arc(px, py, 0.62, 0, 7); x.stroke(); continue; }
          const dd = Math.abs(a) < 1 && g.top_dot_dia ? g.top_dot_dia : g.dot_dia; x.fillStyle = legend; x.beginPath(); x.arc(px, py, dd / 2, 0, 7); x.fill(); } }
      else if (g.kind === 'position_dots') { x.fillStyle = legend; for (const a of g.angles_deg) { const [px, py] = P(c, g.r, a); x.beginPath(); x.arc(px, py, g.dot_dia / 2, 0, 7); x.fill(); } }
      else if (g.kind === 'crescent') { x.fillStyle = g.color || legend; for (const s of [-1, 1]) { x.beginPath(); const N = 40;
          for (let i = 0; i <= N; i++) { const a = s * (g.from_deg + (g.to_deg - g.from_deg) * i / N); const [px, py] = P(c, g.r_in, a); i ? x.lineTo(px, py) : x.moveTo(px, py); }
          for (let i = N; i >= 0; i--) { const f = i / N; const a = s * (g.from_deg + (g.to_deg - g.from_deg) * f); const [px, py] = P(c, g.r_in + 0.15 + g.w_max * Math.pow(f, 0.8), a); x.lineTo(px, py); }
          x.closePath(); x.fill(); } } }
    x.strokeStyle = legend; x.fillStyle = legend; x.lineCap = 'round'; x.lineJoin = 'round';
    for (const p of PR) if (p.kind === 'printed_symbol') { const [a, b, c2, e] = p.rect, cx = (a + c2) / 2, cy = (b + e) / 2, w = c2 - a, h = e - b; x.lineWidth = 0.28; x.beginPath();
      if (p.symbol === 'usb') { x.moveTo(a, cy); x.lineTo(c2 - 0.3, cy); x.moveTo(a + w * 0.3, cy); x.lineTo(a + w * 0.5, b + 0.2); x.lineTo(c2 - 0.6, b + 0.2); x.moveTo(a + w * 0.4, cy); x.lineTo(a + w * 0.6, e - 0.2); x.lineTo(c2 - 0.9, e - 0.2); x.stroke();
        x.beginPath(); x.arc(a + 0.3, cy, 0.35, 0, 7); x.fill(); x.beginPath(); x.moveTo(c2, cy); x.lineTo(c2 - 0.6, cy - 0.35); x.lineTo(c2 - 0.6, cy + 0.35); x.closePath(); x.fill(); continue; }
      if (p.symbol === 'curve_slow') { x.moveTo(a, e); x.lineTo(a + w * 0.45, e); x.lineTo(c2, b + h * 0.15); }
      if (p.symbol === 'curve_fast') { x.moveTo(a, e); x.lineTo(a + w * 0.45, b); x.lineTo(c2, b); }
      if (p.symbol === 'curve_cross') { x.moveTo(a, b); x.quadraticCurveTo(cx, cy + h * 0.2, c2, e); x.moveTo(a, e); x.quadraticCurveTo(cx, cy - h * 0.2, c2, b); x.moveTo(a, cy); x.lineTo(c2, cy); }
      if (p.symbol === 'curve_cut') { x.moveTo(a, e); x.lineTo(a + w * 0.12, b); x.lineTo(c2 - w * 0.12, b); x.lineTo(c2, e); }
      x.stroke(); }
    x.restore(); top.material.map.needsUpdate = true; }

  // ---------- knobs on a light base ring; white slide levers; USB covers ----------
  for (const c of C) { const o = findAt(c); if (!o) continue; const part = o.children[0] && o.children[0].isGroup ? o.children[0] : o;
    if ((c.type === 'knob' || c.type === 'rotary_switch') && /ring/.test(c.style || '') && c.ring_color) { const ring = part.children[0], skirt = part.children[1];
      if (ring) { ring.material = K.solid(c.ring_color, 0.45, 0.1); const k = (c.skirt_dia / 2) / (c.dia / 2 + 1.2); ring.scale.set(k, 1, k); }
      if (skirt && c.skirt_dia / 2 > c.dia / 2) skirt.visible = false; }
    if (c.type === 'button' && c.dia && /ring_lit/.test(c.style || '') && !c.cap_text) part.children.forEach((m) => { if (m.geometry && m.geometry.type === 'CircleGeometry') m.visible = false; });
    if (c.type === 'display' && part.children[0]) part.children[0].material = K.solid('#0c0d0f', 0.9, 0);
    if (c.type === 'touch_strip' && part.children[0]) part.children[0].material = K.solid('#1d1e21', 0.3, 0.05);
    if (c.type === 'switch' && c.lever) { const L = c.lever; part.children.slice(1).forEach((m) => { m.visible = false; });
      const off = L.pos === 'left' ? -L.travel_mm / 2 : L.pos === 'right' ? L.travel_mm / 2 : 0; const hh = 3.2;
      const lv = new THREE.Mesh(new THREE.BoxGeometry(L.w, hh, L.d), K.M.knob); lv.position.set(off, hh / 2, 0); part.add(lv);
      const tp = new THREE.Mesh(new THREE.BoxGeometry(L.w * 0.9, 0.12, L.d * 0.92), K.solid(L.color || '#f2f2f2', 0.4)); tp.position.set(off, hh + 0.06, 0); part.add(tp); }
    if (c.type === 'socket' && c.cover) { const cv = c.cover; const mat = K.solid(cv.color || '#19191b', 0.85);
      const m = slab(cv.w, cv.d, cv.h, 2.2, mat, 0.5); part.add(m);
      if (cv.tab) { const t = slab(cv.tab.w, cv.tab.d + 1.5, cv.h - 0.6, 0.8, mat, 0.3); t.position.set(0, 0, -cv.d / 2 - cv.tab.d / 2 + 0.75); part.add(t); }
      const tc = document.createElement('canvas'); tc.width = 128; tc.height = 160; const q = tc.getContext('2d'); q.fillStyle = '#1b1b1d'; q.fillRect(0, 0, 128, 160);
      q.strokeStyle = '#2c2c30'; q.lineWidth = 4; q.lineCap = 'round'; q.beginPath(); q.moveTo(64, 30); q.lineTo(64, 130); q.moveTo(64, 95); q.lineTo(40, 72); q.lineTo(40, 58); q.moveTo(64, 85); q.lineTo(88, 62); q.lineTo(88, 50); q.stroke();
      const tex = new THREE.CanvasTexture(tc); tex.colorSpace = THREE.SRGBColorSpace; const pl = new THREE.Mesh(new THREE.PlaneGeometry(cv.w - 2, cv.d - 2), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.85 }));
      pl.rotation.x = -Math.PI / 2; pl.position.y = cv.h + 0.02; part.add(pl);
      shadow(part); } }

  // ---------- time-division touch strip ----------
  const ts = C.find((c) => c.type === 'touch_strip' && c.pills);
  if (ts) { const fr = PR.find((p) => p.kind === 'printed_fill' && /touch strip/.test(p.note || ''));
    if (fr) { const [a, b, c2, e] = fr.rect, x0 = ts.x - ts.w / 2, x1 = ts.x + ts.w / 2, y0 = ts.y - ts.d / 2, y1 = ts.y + ts.d / 2; const bm = K.solid('#2b2c30', 0.35, 0.2), hh = 0.9;
      for (const [cx, cy, w, dd] of [[(a + c2) / 2, (b + y0) / 2, c2 - a, y0 - b], [(a + c2) / 2, (y1 + e) / 2, c2 - a, e - y1], [(a + x0) / 2, (b + e) / 2, x0 - a, e - b], [(x1 + c2) / 2, (b + e) / 2, c2 - x1, e - b]]) {
        const m = new THREE.Mesh(new THREE.BoxGeometry(w, hh, dd), bm); m.position.set(X(cx), hh / 2, cy); panel.add(shadow(m)); } }
    const pm = K.solid(ts.pills.color || '#3a3b3f', 0.35, 0.1);
    ts.pills.y.forEach((y, i) => ts.pills.x.forEach((px) => { const w = i === ts.pills.wide_row ? ts.pills.wide_w : ts.pills.w;
      const m = new THREE.Mesh(new THREE.BoxGeometry(w, 0.2, ts.pills.d), pm); m.position.set(X(px), 0.7, y); panel.add(m); }));
    const Sx = 16, cv = document.createElement('canvas'); cv.width = Math.round(ts.w * Sx); cv.height = Math.round(ts.d * Sx); const q = cv.getContext('2d'); q.scale(Sx, Sx);
    const L = ts.labels; const u = (xx) => xx - (ts.x - ts.w / 2), v = (yy) => yy - (ts.y - ts.d / 2);
    q.textAlign = 'center'; q.textBaseline = 'middle';
    L.text.forEach((t, i) => { const col = t === L.lit ? '#ffffff' : '#e4e5e8'; q.fillStyle = col; const cx = u(L.x), cy = v(L.y[i]);
      if (t.includes('/')) { const [n1, n2] = t.split('/'); q.font = `700 ${3.3}px ${FONT}`; q.fillText(n1, cx, cy - 2.2); q.fillText(n2, cx, cy + 2.4); q.fillRect(cx - 1.6, cy - 0.15, 3.2, 0.32); }
      else { q.font = `700 ${5.6}px ${FONT}`; q.fillText(t, cx, cy); } });
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(ts.w, ts.d), new THREE.MeshBasicMaterial({ map: tex, transparent: true, toneMapped: false }));
    pl.rotation.x = -Math.PI / 2; pl.position.set(X(ts.x), 0.66, ts.y); panel.add(pl); }
}
