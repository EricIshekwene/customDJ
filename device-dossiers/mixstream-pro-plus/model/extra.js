// Device-specific shapes for the 2-deck standalone unit with speakers (engine extension, our own geometry only).
// The engine draws a plain rounded box. This unit is a flat slab whose two end blocks sweep inward at the bottom along the
// whole depth (front elevation), with a rounded top edge, perforated speaker grilles in the top plate and on the front of both
// end blocks, a ribbed carry recess under each end and a row of vent slots on the rear. Also: platters with 27 oval finger
// scallops and a red under-glow at the front, pads with a lit red rim and a dark centre, silver transport keys, a grey SHIFT key,
// a gear icon on the Control Center key, chrome FX toggles and a faint brushed grain on the mixer plate.
// All sizes come from dossier.json (body, controls); nothing here is traced from a maker image.
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const B = d.body, E = B.engine || {}; const meas = B.measured || {};
  const low = meas.lower_body_mm || {}; const SW0 = low.z1 || 17.3; const EDGE = 2.0;
  const R = (B.silhouette_top && B.silhouette_top.corner_radius_mm && B.silhouette_top.corner_radius_mm.v) || 3.0;
  const bodyMat = std({ color: E.body_color || '#2e3035', roughness: E.body_roughness ?? 0.7, metalness: 0.08 });
  const shade = (o) => { o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };
  const ctx2 = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
  const tex = (c) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';

  // ---------- helpers ----------
  const rrPts = (w, dd, r, seg = 8) => { const pts = []; r = Math.max(0.3, Math.min(r, w / 2 - 0.01, dd / 2 - 0.01));
    for (const [cx, cz, a0] of [[w / 2 - r, -dd / 2 + r, -Math.PI / 2], [w / 2 - r, dd / 2 - r, 0], [-w / 2 + r, dd / 2 - r, Math.PI / 2], [-w / 2 + r, -dd / 2 + r, Math.PI]])
      for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + r * Math.cos(a), cz + r * Math.sin(a)]); } return pts; };
  const rrShape = (w, dd, r) => new THREE.Shape(rrPts(w, dd, r).map(([x, z]) => new THREE.Vector2(x, z)));
  const loft = (rings) => { const R2 = rings.map(([y, w, dd, r]) => rrPts(w, dd, r).map(([x, z]) => [x, y, z])); const n = R2[0].length; const pos = [], idx = [];
    R2.forEach((rg) => rg.forEach((p) => pos.push(...p)));
    for (let k = 0; k < R2.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, c, b, b, c, e); }
    const last = R2.length - 1, ci = pos.length / 3; pos.push(0, R2[last][0][1], 0); for (let i = 0; i < n; i++) idx.push(last * n + i, last * n + (i + 1) % n, ci);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; };
  const sweep = (low.end_sweep_x_by_z || [[17.3, 0], [15.3, 1.9], [13.7, 5.1], [11.3, 8.5], [8.5, 11.2], [5.8, 12.9], [2.5, 13.9], [1.8, 14.0]]).slice().sort((a, b) => b[0] - a[0]);
  const xin = (z) => { if (z >= sweep[0][0]) return 0; for (let i = 0; i < sweep.length - 1; i++) { const [z0, x0] = sweep[i], [z1, x1] = sweep[i + 1]; if (z <= z0 && z >= z1) return x0 + (x1 - x0) * (z0 - z) / (z0 - z1); } return sweep[sweep.length - 1][1]; };

  // ---------- 1. body: hide the engine box; a straight block above the sweep and a lofted lower body ----------
  const bb = new THREE.Box3(), sz = new THREE.Vector3();
  for (const m of group.children) if (m.isMesh && m.geometry) { bb.setFromObject(m); bb.getSize(sz); if (Math.abs(sz.x - W) < 0.5 && Math.abs(sz.z - D) < 0.5 && sz.y > 10) m.visible = false; }
  const upH = TOP - EDGE - SW0; const up = new THREE.Mesh(new THREE.ExtrudeGeometry(rrShape(W, D, R), { depth: upH, bevelEnabled: false, curveSegments: 8 }), bodyMat);
  up.geometry.rotateX(Math.PI / 2); up.position.y = TOP - EDGE; group.add(shade(up));
  const rings = []; const NZ = 18;
  for (let i = 0; i <= NZ; i++) { const z = SW0 - (SW0 - FOOT) * i / NZ; const xi = xin(z); rings.push([z, W - 2 * xi, D - 0.2 * i / NZ, Math.min(R + xi * 0.2, 6)]); }
  group.add(shade(new THREE.Mesh(loft(rings), bodyMat)));

  // carry recess under each end: a dark ribbed patch on the swept surface (y 101.6-184.4, up to z 11)
  for (const si of (B.side_insets || [])) {
    const s = si.face === 'left' ? -1 : 1; const ny = 40, nz = 10; const pos = [], idx = [], col = [];
    for (let j = 0; j <= nz; j++) for (let i = 0; i <= ny; i++) { const z = si.z0 + (si.z1 - si.z0) * j / nz; const y = si.y0 + (si.y1 - si.y0) * i / ny;
      pos.push(s * (W / 2 - xin(z) + 0.08), z, y - D / 2); const rib = (i % 2 === 0) ? 0.16 : 0.07; col.push(rib, rib, rib * 1.05); }
    for (let j = 0; j < nz; j++) for (let i = 0; i < ny; i++) { const a = j * (ny + 1) + i, b = a + 1, c = a + ny + 1, e = c + 1; if (s > 0) idx.push(a, b, c, b, e, c); else idx.push(a, c, b, b, c, e); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setIndex(idx); g.computeVertexNormals();
    group.add(new THREE.Mesh(g, std({ vertexColors: true, roughness: 0.9, side: THREE.DoubleSide })));
  }

  // ---------- 2. top face with a rounded edge (replaces the flat print plane, same texture) ----------
  const topM = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.geometry.type === 'ShapeGeometry');
  if (topM) {
    // paint the perforated top grilles and a faint brushed grain on the mixer plate into the engine's top print
    const cv = topM.material.map.image; const S = cv.width / W; const x = cv.getContext('2d'); x.setTransform(S, 0, 0, S, 0, 0);
    for (const p of d.top_panel.panels_and_prints) if (p.kind === 'printed_fill' && /grille$/.test(p.id)) {
      const [x0, y0, x1, y1] = p.rect; x.save(); x.beginPath(); x.rect(x0, y0, x1 - x0, y1 - y0); x.clip(); x.fillStyle = '#1e1e21'; x.fillRect(x0, y0, x1 - x0, y1 - y0);
      x.fillStyle = '#060607'; const st = E.grille_pitch_mm || 1.8, hr = (E.grille_hole_mm || 1.1) / 2; let row = 0;
      for (let yy = y0 + 0.9; yy < y1; yy += st * 0.866, row++) for (let xx = x0 + 0.9 + (row % 2) * st / 2; xx < x1; xx += st) { x.beginPath(); x.arc(xx, yy, hr, 0, Math.PI * 2); x.fill(); }
      x.restore(); }
    const mix = (B.modules || []).find((m) => m.id === 'mixer');
    if (mix) { const [x0, , x1] = mix.rect; let s = 7; const rnd = () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
      for (let yy = 114.2; yy < D; yy += 0.18) { x.fillStyle = rnd() > 0.5 ? 'rgba(255,255,255,0.035)' : 'rgba(0,0,0,0.05)'; x.fillRect(x0 + 0.4, yy, x1 - x0 - 0.8, 0.09); } }
    topM.material.map.needsUpdate = true;
    const xs = [], ys = []; const edge = [0, 0.15, 0.4, 0.7, 1.0, 1.35, 1.7, 2.0, 2.4, 2.9];
    const axis = (L, arr) => { for (const e of edge) arr.push(e); for (let v = 4; v < L - 3.9; v += 2) arr.push(v); for (const e of edge.slice().reverse()) arr.push(L - e); };
    axis(W, xs); axis(D, ys); const nx = xs.length, ny = ys.length; const pos = new Float32Array(nx * ny * 3), uv = new Float32Array(nx * ny * 2); const idx = [];
    const sd = (x, y) => { const qx = Math.abs(x - W / 2) - (W / 2 - R), qy = Math.abs(y - D / 2) - (D / 2 - R);
      if (qx > 0 && qy > 0) { const L = Math.hypot(qx, qy); return [R - L, L > R ? [W / 2 + Math.sign(x - W / 2) * (W / 2 - R + qx * R / L), D / 2 + Math.sign(y - D / 2) * (D / 2 - R + qy * R / L)] : null]; }
      return [Math.min(x, W - x, y, D - y), null]; };
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { let x = xs[i], y = ys[j]; let [dist, cl] = sd(x, y); if (dist < 0 && cl) { [x, y] = cl; dist = 0; }
      const t = Math.max(0, EDGE - Math.max(0, dist)); const drop = dist >= EDGE ? 0 : EDGE - Math.sqrt(Math.max(0, EDGE * EDGE - t * t));
      const k = j * nx + i; pos[k * 3] = x - W / 2; pos[k * 3 + 1] = 0.02 - drop; pos[k * 3 + 2] = y; uv[k * 2] = x / W; uv[k * 2 + 1] = 1 - y / D; }
    for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) { const a = j * nx + i, b = a + 1, c = a + nx, e = c + 1; idx.push(a, c, b, b, c, e); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
    const nm = new THREE.Mesh(g, topM.material); nm.receiveShadow = true; panel.add(nm); topM.visible = false;
  }

  // ---------- 3. face prints: front and rear follow the swept outline; paint grilles and vents; hide the end planes ----------
  const r0 = Math.max(0.3, R); const zTop = TOP - EDGE - 0.05;
  const faceShape = () => { const pts = []; const N = 14; // (u, z) outline, counter-clockwise from the bottom left
    for (let i = 0; i <= N; i++) { const z = FOOT + (SW0 - FOOT) * i / N; pts.push([Math.max(r0, xin(z)), z]); } pts.push([r0, zTop]); pts.push([W - r0, zTop]);
    for (let i = N; i >= 0; i--) { const z = FOOT + (SW0 - FOOT) * i / N; pts.push([W - Math.max(r0, xin(z)), z]); } return pts.reverse(); };
  for (const m of group.children.slice()) if (m.isMesh && m.geometry && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map && Math.abs(m.position.y - (FOOT + TOP) / 2) < 1) {
    const isFront = Math.abs(m.position.z - D / 2) < 1, isRear = Math.abs(m.position.z + D / 2) < 1;
    if (!isFront && !isRear) { m.visible = false; continue; }
    const cv = m.material.map.image; const S = cv.width / W; const x = cv.getContext('2d'); x.setTransform(S, 0, 0, S, 0, 0); const Zc = (z) => TOP - z;
    if (isFront) {
      for (const gr of (E.front_grilles || [])) { const [u0, z0, u1, z1] = gr; const L = u0 < W / 2 ? 0 : u0 - 1.6, Rr = u0 < W / 2 ? u1 + 1.5 : W;
        x.fillStyle = E.base_band_color || '#3e3e40'; x.fillRect(L, Zc(TOP), Rr - L, TOP - FOOT); // end-block frame and base band
        x.save(); x.beginPath(); x.rect(u0, Zc(z1), u1 - u0, z1 - z0); x.clip(); x.fillStyle = E.front_grille_color || '#262628'; x.fillRect(u0, Zc(z1), u1 - u0, z1 - z0);
        x.fillStyle = '#050506'; const st = E.grille_pitch_mm || 1.8, hr = (E.grille_hole_mm || 1.1) / 2; let row = 0;
        for (let zz = z1 - 0.9; zz > z0; zz -= st * 0.866, row++) for (let uu = u0 + 0.9 + (row % 2) * st / 2; uu < u1; uu += st) { x.beginPath(); x.arc(uu, Zc(zz), hr, 0, Math.PI * 2); x.fill(); }
        x.restore(); }
      if (E.front_middle_rect_xz) { const [u0, z0, u1, z1] = E.front_middle_rect_xz; let s = 3; const rnd = () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
        x.fillStyle = 'rgba(0,0,0,0.35)'; x.fillRect(u0 - 0.5, Zc(z1), 0.5, z1 - z0); x.fillRect(u1, Zc(z1), 0.5, z1 - z0);
        for (let zz = z0; zz < z1; zz += 0.16) { x.fillStyle = rnd() > 0.5 ? 'rgba(255,255,255,0.03)' : 'rgba(0,0,0,0.05)'; x.fillRect(u0, Zc(zz), u1 - u0, 0.08); } } }
    if (isRear && B.rear_vents) { const v = B.rear_vents; const n = v.count; x.fillStyle = '#060607';
      for (let i = 0; i < n; i++) { const u = W - (v.x0 + (v.x1 - v.x0) * i / (n - 1)); const w = v.w_mm || 1.6; x.beginPath(); x.roundRect(u - w / 2, Zc(v.z1), w, v.z1 - v.z0, w / 2); x.fill(); } }
    m.material.map.needsUpdate = true;
    // new geometry: the swept outline, UVs matched to the engine's texture (it is offset by the corner radius)
    const rr = (Number(m.geometry.parameters.width) && (W - m.geometry.parameters.width) / 2) || r0; const zc = m.position.y;
    const shp = new THREE.Shape(faceShape().map(([u, z]) => new THREE.Vector2(u - W / 2, z - zc))); const g = new THREE.ShapeGeometry(shp, 4);
    const pa = g.attributes.position, ua = g.attributes.uv; for (let i = 0; i < ua.count; i++) { const u = pa.getX(i) + W / 2, z = pa.getY(i) + zc; ua.setXY(i, (u - rr) / (W - 2 * rr), (z - FOOT) / (TOP - FOOT)); }
    m.geometry = g;
  }

  // ---------- 4. per-control tweaks ----------
  const byPos = new Map(); for (const c of d.top_panel.controls) byPos.set(`${X(c.x).toFixed(2)}|${c.y.toFixed(2)}`, c);
  const ctlOf = (o) => byPos.get(`${o.position.x.toFixed(2)}|${o.position.z.toFixed(2)}`);
  for (const o of panel.children.slice()) {
    if (!o.isGroup) continue; const c = ctlOf(o); if (!c) continue;
    if (c.type === 'performance_pad') { // dark rubber pad with a lit red rim
      const h = c.h || 3, w = c.w, dd = c.d; const red = c.light || '#ff2a2a'; o.traverse((m) => { if (m.isMesh) m.material = K.lit(red, 1.15); });
      const inset = 0.9; const g = new THREE.ShapeGeometry(rrShape(w - 2 * inset, dd - 2 * inset, 0.6), 6); g.rotateX(-Math.PI / 2);
      const top = new THREE.Mesh(g, std({ color: c.cap_color || '#16171a', roughness: 0.85 })); top.position.y = h + 0.03; o.add(top);
    }
    if (c.type === 'button' && /silver_cap/.test(c.style || '')) { // silver keys with big coloured legends (our own drawing)
      const silver = std({ color: c.cap_color || '#cfd0d2', roughness: 0.35, metalness: 0.55 }); const px = 48; const w = c.w, dd = c.d;
      const [cv, x] = ctx2(Math.round(w * px), Math.round(dd * px)); const gr = x.createLinearGradient(0, 0, cv.width, cv.height);
      gr.addColorStop(0, '#9a9ca0'); gr.addColorStop(0.42, '#e4e5e7'); gr.addColorStop(0.5, '#f4f4f5'); gr.addColorStop(0.58, '#d2d3d6'); gr.addColorStop(1, '#8e9094'); x.fillStyle = gr; x.fillRect(0, 0, cv.width, cv.height);
      const col = c.light || '#ff2a2a'; x.fillStyle = col; x.strokeStyle = 'rgba(0,0,0,0.35)'; x.lineWidth = 0.15 * px;
      if (c.cap_text) { const hgt = Math.min(dd * 0.62, 8.0); x.font = `600 ${hgt * 1.38 * px}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle';
        x.save(); const tw = x.measureText(c.cap_text).width; const sc = Math.min(1, (w - 2.2) * px / tw); x.translate(cv.width / 2, cv.height / 2 + 0.05 * hgt * px); x.scale(sc, 1); x.fillText(c.cap_text, 0, 0); x.restore(); }
      if (c.cap_icon === 'play_pause') { const s = dd * 0.5 * px, cx = cv.width / 2, cy = cv.height / 2; x.beginPath(); x.moveTo(cx - s * 0.95, cy - s / 2); x.lineTo(cx - s * 0.1, cy); x.lineTo(cx - s * 0.95, cy + s / 2); x.closePath(); x.fill();
        x.fillRect(cx + s * 0.15, cy - s / 2, s * 0.22, s); x.fillRect(cx + s * 0.55, cy - s / 2, s * 0.22, s); }
      const t = tex(cv); const face = std({ map: t, roughness: 0.3, metalness: 0.45, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.12 });
      o.traverse((m) => { if (m.isMesh && Array.isArray(m.material)) m.material = m.material.map((mm, i) => (i === 2 ? face : silver)); });
    }
    if (c.type === 'button' && /grey_key/.test(c.style || '')) { // grey SHIFT key with a red legend
      const grey = std({ color: c.cap_color || '#a2a4a8', roughness: 0.45, metalness: 0.2 });
      o.traverse((m) => { if (m.isMesh && Array.isArray(m.material)) { m.material = m.material.map((mm, i) => { if (i === 2) { const f = mm.clone(); f.emissiveIntensity = 0.25; return f; } return grey; }); } });
    }
    if (c.type === 'button' && /gear_icon/.test(c.style || '')) { // gear icon on the Control Center key (our own drawing)
      const [cv, x] = ctx2(256, 256); x.fillStyle = '#000'; x.fillRect(0, 0, 256, 256); x.translate(128, 128); x.fillStyle = c.light || '#f2f2f2';
      for (let i = 0; i < 8; i++) { x.save(); x.rotate(i * Math.PI / 4); x.fillRect(-11, -62, 22, 26); x.restore(); }
      x.beginPath(); x.arc(0, 0, 44, 0, Math.PI * 2); x.fill(); x.fillStyle = '#000'; x.beginPath(); x.arc(0, 0, 18, 0, Math.PI * 2); x.fill();
      const t = tex(cv); const f = new THREE.Mesh(new THREE.CircleGeometry(c.dia / 2 - 0.2, 40), std({ color: 0xffffff, map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: 0.8 }));
      f.rotation.x = -Math.PI / 2; f.position.y = (c.h || 2.5) + 0.05; o.add(f);
    }
    if (c.type === 'display') { o.traverse((m) => { if (m.isMesh && !(m.material && m.material.isMeshBasicMaterial)) m.material = std({ color: '#050506', roughness: 0.32, metalness: 0.1 }); }); }
    if (c.type === 'paddle_lever') { // chrome lever
      const hh = c.h || 14; o.traverse((m) => { if (m.isMesh && Math.abs(m.position.y - (hh - 1.75)) < 0.01) m.material = std({ color: '#8d9095', roughness: 0.42, metalness: 0.85 }); });
    }
    if (c.type === 'jog_wheel') { // platter side with 27 oval scallops, a centre ring with ticks, a red glow at the front
      const Rb = c.dia / 2, Rt = (c.top_dia || c.dia * 0.9) / 2, h = c.h || 14;
      o.traverse((m) => { if (m.isInstancedMesh) m.visible = false; });
      const rim = o.children.find((m) => m.isMesh && m.geometry.type === 'LatheGeometry' && m.geometry.parameters.points.some((p) => Math.abs(p.y - h) < 0.01));
      const prof = [[Rb, 0], [Rb, 1.0], [Rt + 1.2, h - 1.2], [Rt + 0.4, h - 0.2], [Rt, h]].map(([r, y]) => new THREE.Vector2(r, y));
      if (rim) rim.geometry = new THREE.LatheGeometry(prof, 216);
      const n = c.scallops || 27; const slope = Math.atan2(Rb - Rt, h); const gm = std({ color: '#08080a', roughness: 0.45, metalness: 0.3 });
      const geo = new THREE.SphereGeometry(1, 24, 18); const L = Math.hypot(Rb - Rt, h);
      { const gp = geo.attributes.position; for (let i = 0; i < gp.count; i++) { const y = gp.getY(i); const k = y > 0 ? 1 - 0.45 * y : 1 - 0.1 * y * y; gp.setX(i, gp.getX(i) * k); gp.setZ(i, gp.getZ(i) * k); } geo.computeVertexNormals(); }
      const im = new THREE.InstancedMesh(geo, gm, n); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler();
      const a0 = ((c.scallop_first_deg ?? 180) * Math.PI) / 180;
      for (let i = 0; i < n; i++) { const a = a0 + i / n * Math.PI * 2; const yy = h * 0.48; const rr = Rb - (Rb - Rt - 1.2) * (yy - 1.0) / (h - 2.2) - 0.5;
        e.set(0, -a, 0, 'YXZ'); q.setFromEuler(e); const tilt = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), slope); q.multiply(tilt);
        m4.compose(new THREE.Vector3(rr * Math.cos(a), yy, rr * Math.sin(a)), q, new THREE.Vector3(1.3, (c.scallop_len_mm || 8.1) / 2, (c.scallop_w_mm || 5.7) / 2)); im.setMatrixAt(i, m4); }
      o.add(im);
      for (const m of o.children) if (m.isMesh && m.geometry.type === 'RingGeometry' && Math.abs(m.geometry.parameters.outerRadius - Rt) < 0.05 && m.geometry.parameters.innerRadius < 10) m.material = std({ color: c.top_color || '#0b0b0d', roughness: 0.82, metalness: 0.05 });
      // centre: thin silver ring, a ring of short ticks and a plain satin disc where the maker emblem sits (left blank)
      const cr = c.centre_ring || {}; const RR = ((cr.outer_dia || 58) / 2) + 0.5; const [cv, x] = ctx2(1024, 1024); const k = 512 / RR; x.translate(512, 512);
      x.strokeStyle = '#c8cacd'; x.lineWidth = 0.7 * k; x.beginPath(); x.arc(0, 0, ((cr.inner_dia || 56.6) / 2 + 0.35) * k, 0, Math.PI * 2); x.stroke();
      const [t0, t1] = (cr.tick_ring_dia || [44, 54]).map((v) => v / 2 * k); x.strokeStyle = '#d2d4d7'; x.lineWidth = 0.55 * k;
      for (let i = 0; i < 90; i++) { const a = i / 90 * Math.PI * 2; x.beginPath(); x.moveTo(t0 * Math.cos(a), t0 * Math.sin(a)); x.lineTo(t1 * Math.cos(a), t1 * Math.sin(a)); x.stroke(); }
      x.strokeStyle = '#5c5f63'; x.lineWidth = 0.5 * k; x.beginPath(); x.arc(0, 0, 21.2 * k, 0, Math.PI * 2); x.stroke();
      const gr = x.createRadialGradient(-6 * k, -6 * k, 2 * k, 0, 0, 20 * k); gr.addColorStop(0, '#3c3e42'); gr.addColorStop(1, '#17181b'); x.fillStyle = gr; x.beginPath(); x.arc(0, 0, (c.centre_cap_dia || 40) / 2 * k, 0, Math.PI * 2); x.fill();
      const t = tex(cv); const disc = new THREE.Mesh(new THREE.CircleGeometry(RR, 96), std({ map: t, transparent: true, roughness: 0.35, metalness: 0.5 }));
      disc.rotation.x = -Math.PI / 2; disc.position.y = h + 0.05; o.add(disc);
      const glowCol = (c.under_glow && c.under_glow.v) || '#ff2a2a';
      const ring = new THREE.Mesh(new THREE.RingGeometry(Rb + 0.2, Rb + 3.2, 96, 1, Math.PI * 7 / 6, Math.PI * 2 / 3), K.lit(glowCol, 0.7)); ring.rotation.x = -Math.PI / 2; ring.position.y = 0.06; o.add(ring);
    }
  }
}

if (typeof window !== 'undefined') window.__EXTEND__ = extend;
