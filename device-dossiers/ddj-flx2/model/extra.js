// Device-specific shapes the engine does not draw yet (engine extend hook, see engine/README.md).
// Everything comes from dossier.json; nothing is traced from a maker image and no logo is drawn.
//  0. a low fill light from behind (rear view)
//  1. pads lit at the edge only: a dark top face on each lit pad (performance_pad.top)
//  2. round keys with a lit ring and a dark face with a lit legend (button.cap_face.ring)
//  3. jog rim dimples on the slope at the measured phase, with small dots between them (jog_wheel.scallop)
//  4. jog centre print: a white ring with a gap and a ring of slanted ticks (jog_wheel.centre_print)
//  5. legends rotated to any angle in a pointed frame (panels_and_prints kind 'printed_text_rotated')
//  6. small top icons the engine has no drawing for (kind 'printed_icon_x': speaker)
//  7. rear and left-end face legends (the engine skips face prints: body.engine.skip_face_prints)
//  8. the rear wall goes straight down (body.measured.wall_draft_mm.rear_wall_vertical): fill the drafted shell back in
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
// small icons drawn with lines in a box of `s` mm centred at (cx, cy)
function drawIcon(x, name, cx, cy, s, col) {
  x.save(); x.strokeStyle = col; x.fillStyle = col; x.lineWidth = Math.max(0.25, s * 0.08); x.lineJoin = 'round'; x.lineCap = 'round';
  const L = (pts) => { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(cx + a * s, cy + b * s) : x.moveTo(cx + a * s, cy + b * s))); x.stroke(); };
  if (name === 'lock') { rrect(x, cx - 0.3 * s, cy - 0.05 * s, cx + 0.3 * s, cy + 0.42 * s, 0.05 * s); x.stroke(); x.beginPath(); x.arc(cx, cy - 0.05 * s, 0.2 * s, Math.PI, 0); x.stroke(); }
  else if (name === 'phone') { rrect(x, cx - 0.22 * s, cy - 0.45 * s, cx + 0.22 * s, cy + 0.45 * s, 0.06 * s); x.stroke(); }
  else if (name === 'laptop') { rrect(x, cx - 0.36 * s, cy - 0.32 * s, cx + 0.36 * s, cy + 0.12 * s, 0.03 * s); x.stroke(); L([[-0.5, 0.3], [0.5, 0.3]]); }
  else if (name === 'speaker') { // box, cone and two sound arcs, facing right
    x.beginPath(); x.moveTo(cx - 0.5 * s, cy - 0.13 * s); x.lineTo(cx - 0.3 * s, cy - 0.13 * s); x.lineTo(cx - 0.06 * s, cy - 0.36 * s); x.lineTo(cx - 0.06 * s, cy + 0.36 * s);
    x.lineTo(cx - 0.3 * s, cy + 0.13 * s); x.lineTo(cx - 0.5 * s, cy + 0.13 * s); x.closePath(); x.fill();
    x.lineWidth = s * 0.07; for (const r of [0.16, 0.3, 0.44]) { x.beginPath(); x.arc(cx - 0.02 * s, cy, r * s, -0.9, 0.9); x.stroke(); } }
  x.restore();
}
function decalMat(THREE, cv, emissive = 0) {
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const o = { map: t, transparent: true, roughness: 0.8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 };
  if (emissive) Object.assign(o, { emissiveMap: t, emissive: '#ffffff', emissiveIntensity: emissive });
  return new THREE.MeshStandardMaterial(o);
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
  const partsAt = (c) => panel.children.filter((o) => o.type === 'Group' && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01);
  const litMat = (col, k = 1.1) => (K && K.lit ? K.lit(col, k) : new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: 0.9 }));

  // 0. low fill from behind
  const rearFill = new THREE.DirectionalLight(0xffffff, 1.6); rearFill.position.set(0, 0.1 * D * 4, -D * 4); group.add(rearFill);

  // 1. pads: grey translucent body, a lit ring at the top edge and a dark top
  const padGrey = new THREE.MeshStandardMaterial({ color: '#6b6c70', roughness: 0.6 });
  for (const c of ctrls) if (c.type === 'performance_pad' && c.top && c.top.w) {
    for (const o of partsAt(c)) o.traverse((m) => { if (m.isMesh) m.material = padGrey; });
    const h = (c.h || 2); const col = c.photo_color || c.light || '#ff8f2e';
    const w = c.w, dd = c.d, r = Math.min(c.corner_r || 1.0, w / 2 - 0.1);
    const ring = new THREE.Shape(); ring.moveTo(-w / 2 + r, -dd / 2); ring.lineTo(w / 2 - r, -dd / 2); ring.absarc(w / 2 - r, -dd / 2 + r, r, -Math.PI / 2, 0); ring.lineTo(w / 2, dd / 2 - r);
    ring.absarc(w / 2 - r, dd / 2 - r, r, 0, Math.PI / 2); ring.lineTo(-w / 2 + r, dd / 2); ring.absarc(-w / 2 + r, dd / 2 - r, r, Math.PI / 2, Math.PI); ring.lineTo(-w / 2, -dd / 2 + r);
    ring.absarc(-w / 2 + r, -dd / 2 + r, r, Math.PI, Math.PI * 1.5);
    const iw = c.top.w + 0.2, id = c.top.d + 0.2, ir = 0.6; const hole = new THREE.Path();
    hole.moveTo(-iw / 2 + ir, -id / 2); hole.lineTo(iw / 2 - ir, -id / 2); hole.absarc(iw / 2 - ir, -id / 2 + ir, ir, -Math.PI / 2, 0); hole.lineTo(iw / 2, id / 2 - ir); hole.absarc(iw / 2 - ir, id / 2 - ir, ir, 0, Math.PI / 2);
    hole.lineTo(-iw / 2 + ir, id / 2); hole.absarc(-iw / 2 + ir, id / 2 - ir, ir, Math.PI / 2, Math.PI); hole.lineTo(-iw / 2, -id / 2 + ir); hole.absarc(-iw / 2 + ir, -id / 2 + ir, ir, Math.PI, Math.PI * 1.5);
    ring.holes.push(hole); const rg = new THREE.ShapeGeometry(ring, 8); rg.rotateX(-Math.PI / 2);
    const rm = new THREE.Mesh(rg, litMat(col, 1.1)); rm.position.set(X(c.x), h + 0.02, c.y); panel.add(rm);
    const m = new THREE.Mesh(roundedRectGeo(THREE, c.top.w, c.top.d, 0.6), new THREE.MeshStandardMaterial({ color: c.top.color || '#19191b', roughness: 0.55 }));
    m.position.set(X(c.x), h + 0.03, c.y); m.receiveShadow = true; panel.add(m);
  }

  // 2. round keys: lit ring and a dark face with a lit legend or icon
  for (const c of ctrls) if (c.type === 'button' && c.cap_face && c.dia) {
    const f = c.cap_face; const dia = f.dia || c.dia; const h = c.h || 2;
    if (f.ring) { const rg = new THREE.Mesh(new THREE.RingGeometry(f.ring.inner_dia / 2 - 0.05, f.ring.outer_dia / 2, 64), litMat(f.ring.color, 1.25)); rg.rotation.x = -Math.PI / 2; rg.position.set(X(c.x), h + 0.05, c.y); panel.add(rg); }
    const S = 40; const n = Math.round(dia * S); const R = dia / 2;
    const mk = () => { const cv = document.createElement('canvas'); cv.width = cv.height = n; const x = cv.getContext('2d'); x.scale(S, S); return [cv, x]; };
    const [cv, x] = mk(); const [ce, xe] = mk();
    x.fillStyle = f.bg || '#141416'; x.beginPath(); x.arc(R, R, R, 0, 7); x.fill(); xe.fillStyle = '#000'; xe.fillRect(0, 0, dia, dia);
    for (const ctx of [x, xe]) {
      const tc = f.text_color || '#e8e8ea';
      if (f.text) { const L = String(f.text).split('\n'); L.forEach((t, i) => txt(ctx, t, R, R + (i - (L.length - 1) / 2) * f.text_mm * 1.2, f.text_mm, tc)); }
      if (f.icon === 'play_pause') { const s2 = f.icon_mm || 4.4; ctx.fillStyle = f.icon_color || '#e8e8ea';
        ctx.beginPath(); ctx.moveTo(R - s2 * 0.9, R - s2 * 0.36); ctx.lineTo(R - s2 * 0.15, R); ctx.lineTo(R - s2 * 0.9, R + s2 * 0.36); ctx.closePath(); ctx.fill();
        ctx.fillRect(R + s2 * 0.3, R - s2 * 0.32, s2 * 0.17, s2 * 0.64); ctx.fillRect(R + s2 * 0.6, R - s2 * 0.32, s2 * 0.17, s2 * 0.64);
        ctx.save(); ctx.strokeStyle = ctx.fillStyle; ctx.lineWidth = s2 * 0.08; ctx.beginPath(); ctx.moveTo(R - s2 * 0.02, R + s2 * 0.4); ctx.lineTo(R + s2 * 0.16, R - s2 * 0.4); ctx.stroke(); ctx.restore(); }
    }
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; const emt = new THREE.CanvasTexture(ce); emt.colorSpace = THREE.SRGBColorSpace;
    const mat = new THREE.MeshStandardMaterial({ map: tex, emissiveMap: emt, emissive: '#ffffff', emissiveIntensity: 0.95, roughness: 0.45 });
    const disc = new THREE.Mesh(new THREE.CircleGeometry(R - 0.02, 64), mat); disc.rotation.x = -Math.PI / 2; disc.position.set(X(c.x), h + 0.07, c.y); panel.add(disc);
  }

  // 3. jog rim dimples: dished ovals that follow the slope, at the measured phase; small dots between them
  for (const c of ctrls) if (c.type === 'jog_wheel' && c.scallop) {
    for (const o of partsAt(c)) o.traverse((m) => { if (m.isInstancedMesh && m.geometry.type === 'SphereGeometry') m.visible = false; });
    const sc = c.scallop; const R = c.dia / 2, RT = (c.top_dia || c.dia * 0.88) / 2, h = c.h || 10; const ph = (sc.phase_deg || 0) * Math.PI / 180;
    const P0 = [R - 0.3, h * 0.35], P1 = [RT + 1.4, h - 1.0]; const dr = P1[0] - P0[0], dz = P1[1] - P0[1]; const len = Math.hypot(dr, dz); const nr = dz / len, nz = -dr / len;
    const sc0 = (P0[0] - sc.r_mm) / (P0[0] - P1[0]); const cosA = Math.abs(dr) / len; const halfS = Math.min(0.48, (sc.d_mm / cosA) / 2 / len);
    const s0 = Math.max(0.02, sc0 - halfS), s1 = Math.min(0.98, sc0 + halfS); const dth = (sc.w_mm / 2) / sc.r_mm;
    const cv = document.createElement('canvas'); cv.width = 256; cv.height = 128; const x = cv.getContext('2d');
    const g = x.createRadialGradient(128, 72, 8, 128, 64, 128); g.addColorStop(0, '#020202'); g.addColorStop(0.6, '#08080a'); g.addColorStop(0.86, '#3a3b3e'); g.addColorStop(1, '#5e5f63');
    x.fillStyle = g; x.beginPath(); x.ellipse(128, 64, 126, 62, 0, 0, 7); x.fill();
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    const mat = new THREE.MeshStandardMaterial({ map: tex, transparent: true, alphaTest: 0.5, roughness: 0.45, metalness: 0.1, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
    const NU = 16, NV = 8; const grp = new THREE.Group(); grp.position.set(X(c.x), 0, c.y); panel.add(grp);
    const at = (s, th, off) => { const rr = P0[0] + dr * s + nr * off, zz = P0[1] + dz * s + nz * off; return [rr * Math.cos(th), zz, rr * Math.sin(th)]; };
    for (let k = 0; k < sc.count; k++) { const a0 = ph + k / sc.count * Math.PI * 2; const pos = [], uv = [], idx = [];
      for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) { pos.push(...at(s0 + (s1 - s0) * j / NV, a0 - dth + 2 * dth * i / NU, 0.12)); uv.push(i / NU, j / NV); }
      for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) { const a = j * (NU + 1) + i, b = a + 1, cc = a + NU + 1, d2 = cc + 1; idx.push(a, cc, b, b, cc, d2); }
      const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(idx); geo.computeVertexNormals();
      grp.add(new THREE.Mesh(geo, mat)); }
    const nd = sc.dots_between || 0; if (nd) { const im = new THREE.InstancedMesh(new THREE.SphereGeometry(0.32, 8, 6), new THREE.MeshStandardMaterial({ color: '#4a4b4f', roughness: 0.5 }), sc.count * nd); const m4 = new THREE.Matrix4(); let q = 0;
      for (let k = 0; k < sc.count; k++) { const th = ph + (k + 0.5) / sc.count * Math.PI * 2; for (let j = 0; j < nd; j++) { const p = at(s0 + (s1 - s0) * (j + 0.5) / nd, th, 0.05); m4.makeTranslation(p[0], p[1], p[2]); im.setMatrixAt(q++, m4); } }
      grp.add(im); }
  }

  // 4. jog centre print: a ring with a gap and a ring of slanted ticks, printed on the flat top
  for (const c of ctrls) if (c.type === 'jog_wheel' && c.centre_print) {
    const cp = c.centre_print; const y = (c.h || 10) + 0.04; const g = new THREE.Group(); g.position.set(X(c.x), y, c.y); panel.add(g);
    if (cp.ring) { const r = cp.ring; const [ga, gb] = (r.gap_deg || [0, 0]).map((v) => v * Math.PI / 180); const span = Math.PI * 2 - (gb - ga);
      // RingGeometry runs counter-clockwise in its own x-y plane; after rotation.x = -PI/2 its angle t sits at canvas angle -t (y down = +z)
      const geo = new THREE.RingGeometry(r.r_in, r.r_out, 160, 1, -(ga + Math.PI * 2) + 0, span); // from canvas angle gb to ga + 2PI
      const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: r.color || '#d4d5d7', roughness: 0.5, emissive: r.color || '#d4d5d7', emissiveIntensity: 0.12 }));
      m.rotation.x = -Math.PI / 2; g.add(m); }
    if (cp.ticks) { const t = cp.ticks; const n = t.count || 60; const sl = (t.slant_deg || 0) * Math.PI / 180;
      const im = new THREE.InstancedMesh(new THREE.BoxGeometry(t.len_mm, 0.04, t.w_mm || 0.5), new THREE.MeshStandardMaterial({ color: t.color || '#c9cacc', roughness: 0.5, emissive: t.color || '#c9cacc', emissiveIntensity: 0.12 }), n);
      const m4 = new THREE.Matrix4(); const q = new THREE.Quaternion(); const ax = new THREE.Vector3(0, 1, 0);
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; q.setFromAxisAngle(ax, -(a + sl)); m4.compose(new THREE.Vector3(t.r_mid * Math.cos(a), 0.01, t.r_mid * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4); }
      g.add(im); }
  }

  // 5. rotated legends in a pointed frame
  for (const p of (d.top_panel.panels_and_prints || [])) if (p.kind === 'printed_text_rotated') {
    const sz = p.text_size || 2; const fw = (p.frame && p.frame.w) || String(p.text).length * sz * 0.8; const fd = (p.frame && p.frame.d) || sz * 1.6;
    const S = 24; const [cv, x] = canvasOf(fw + 1, fd + 1, S); const col = p.color || legend;
    if (p.frame) { x.strokeStyle = col; x.lineWidth = 0.3; const a = 0.5, b = 0.5 + fw, c0 = 0.5, c1 = 0.5 + fd, k = fd / 2;
      x.beginPath(); x.moveTo(a + k, c0); x.lineTo(b - k, c0); x.lineTo(b, (c0 + c1) / 2); x.lineTo(b - k, c1); x.lineTo(a + k, c1); x.lineTo(a, (c0 + c1) / 2); x.closePath(); x.stroke(); }
    txt(x, String(p.text), (fw + 1) / 2, (fd + 1) / 2 + 0.05, sz, col);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(fw + 1, fd + 1), decalMat(THREE, cv)); m.rotation.order = 'YXZ'; m.rotation.x = -Math.PI / 2;
    m.rotation.y = -(p.rotate_deg || 0) * Math.PI / 180; m.position.set(X(p.centre[0]), 0.05, p.centre[1]); panel.add(m);
  }

  // 6. extra top icons
  for (const p of (d.top_panel.panels_and_prints || [])) if (p.kind === 'printed_icon_x') {
    const [x0, y0, x1, y1] = p.rect; const w = x1 - x0, h = y1 - y0; const S = 40; const [cv, x] = canvasOf(w + 1, h + 1, S);
    drawIcon(x, p.icon, (w + 1) / 2, (h + 1) / 2, Math.max(w, h), p.color || legend);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w + 1, h + 1), decalMat(THREE, cv)); m.rotation.x = -Math.PI / 2; m.position.set(X((x0 + x1) / 2), 0.05, (y0 + y1) / 2); panel.add(m);
  }

  // 7. face prints: rear (x in the unit frame, mirrored in the rear view) and left end (y from the rear)
  const z0 = 7.6, z1 = TOP - 0.7;
  for (const side of ['rear', 'left']) {
    const P = (d[side + '_panel'] || {}).prints || []; if (!P.length) continue;
    const width = side === 'rear' ? W : D; const S = 14; const [cv, x] = canvasOf(width, z1 - z0, S); const Zc = (z) => z1 - z;
    const U = (p) => (side === 'rear' ? W - p.x : p.y);
    for (const p of P) {
      if (p.kind === 'brand_mark') continue; const col = p.color || legend;
      if (p.kind === 'printed_text') txt(x, p.text, U(p), Zc(p.z), p.size || 1.8, col);
      else if (p.kind === 'printed_icon') drawIcon(x, p.icon, U(p), Zc(p.z), p.size || 3, col);
      else if (p.kind === 'printed_arc') { x.save(); x.strokeStyle = col; x.lineWidth = p.line_mm || 0.3; x.beginPath(); x.arc(U(p), Zc(p.z), p.r, p.from_deg * Math.PI / 180, p.to_deg * Math.PI / 180); x.stroke(); x.restore(); }
    }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(width, z1 - z0), decalMat(THREE, cv));
    if (side === 'rear') { m.position.set(0, (z0 + z1) / 2, -D / 2 - 0.06); m.rotation.y = Math.PI; }
    else { m.position.set(-W / 2 - 0.06, (z0 + z1) / 2, 0); m.rotation.y = -Math.PI / 2; }
    group.add(m);
  }

  // 7b. rear sockets: sit them 0.9 mm into the wall and give the USB-C shell a dark metal finish (the engine draws bright chrome)
  const darkMetal = new THREE.MeshStandardMaterial({ color: '#4a4c50', roughness: 0.35, metalness: 0.8 });
  for (const o of group.children) if (o.type === 'Group' && o !== panel && Math.abs(o.position.z + D / 2) < 0.5 && o.position.y > 5 && o.position.y < TOP) {
    o.position.z += 0.9; o.traverse((m) => { if (m.isMesh && K && m.material === K.M.chrome) m.material = darkMetal; });
  }

  // 8. vertical rear wall below the lip: an extrusion of the end-chamfer outline, 14 mm deep from the rear face
  const wd = (d.body.measured || {}).wall_draft_mm; const lip = (d.body.measured || {}).top_plate_lip_mm;
  if (wd && lip && wd.rear_wall_vertical) {
    const r = ((d.body.silhouette_top || {}).corner_radius_mm || {}).v || 7.8; const zb = wd.at_z[2], zm = wd.at_z[1], zt = lip.z0;
    const b = 0.6; // bevel: the shape is drawn b inside the outline
    const sh = new THREE.Shape([new THREE.Vector2(-W / 2 + wd.inset[2] + b, zb + b), new THREE.Vector2(W / 2 - wd.inset[2] - b, zb + b), new THREE.Vector2(W / 2 - Math.max(wd.inset[1], r) - b, zm),
      new THREE.Vector2(W / 2 - r - b, zt), new THREE.Vector2(-W / 2 + r + b, zt), new THREE.Vector2(-W / 2 + Math.max(wd.inset[1], r) + b, zm)]);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: 14, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelSegments: 2 });
    geo.translate(0, 0, -D / 2 + 0.6);
    const mat = new THREE.MeshStandardMaterial({ color: E.body_color || '#29292a', roughness: E.body_roughness ?? 0.78, metalness: 0.05 });
    const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true; group.add(m);
  }
}

if (typeof window !== 'undefined') window.__EXTEND__ = extend;
