// Shapes the engine does not draw yet, for this device dossier (all sizes come from dossier.json):
//  1. the raised rear strip (body.measured.raised_rear_strip_mm): a 6.9 mm step across the full width with a sloped front face;
//     its top shows the same printed top texture (u = x / W, v = 1 - y / D), so legends and holes stay where they were measured
//  2. sloped base (body.measured.base_chamfer_mm): straight walls, then a 45 degree base to the feet; face prints trimmed to the wall
//  3. jog wheels: flat grey platter, bevel, 45 degree rim with 24 finger pads, gloss centre with radial ticks and a red marker
//  4. lit details on keys: lit_strip (LED line on a key or pad), lit_ring (ring round a round key), centre_led (dot on a key)
//  5. key colours (cap_color on rubber keys), an orange pointer (pointer_color), the selector's tilt bezel (boss)
//  6. beat indicator legends: the indicator LEDs show their beat values (leds.legends)
export default function extend(group, dossier, THREE, { panel, K, X, W, D, TOP }) {
  const std = (o) => new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, ...o });
  const shadow = (o) => { o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };
  const findPart = (c) => panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01);
  const rrShape = (w, d, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -d / 2; r = Math.min(r, w / 2, d / 2);
    s.moveTo(x0 + r, y0); s.lineTo(x0 + w - r, y0); s.quadraticCurveTo(x0 + w, y0, x0 + w, y0 + r); s.lineTo(x0 + w, y0 + d - r); s.quadraticCurveTo(x0 + w, y0 + d, x0 + w - r, y0 + d);
    s.lineTo(x0 + r, y0 + d); s.quadraticCurveTo(x0, y0 + d, x0, y0 + d - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  const slab = (w, d, t, r, mat, bev = 0.5) => { const g = new THREE.ExtrudeGeometry(rrShape(w - 2 * bev, d - 2 * bev, Math.max(0.2, r - bev)), { depth: Math.max(0.05, t - 2 * bev), bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 3, curveSegments: 6 });
    g.translate(0, 0, bev); g.rotateX(-Math.PI / 2); return new THREE.Mesh(g, mat); };
  const lathe = (pts, mat, seg = 160) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg), mat);
  const flat = (geo, y) => { geo.rotateX(-Math.PI / 2); geo.translate(0, y, 0); return geo; };
  const B = dossier.body || {}; const meas = B.measured || {}; const r0 = ((B.silhouette_top || {}).corner_radius_mm || {}).v || 2;
  const bodyMesh = group.children.find((m) => { if (!m.isMesh || !m.geometry) return false; m.geometry.computeBoundingBox(); const b = m.geometry.boundingBox;
    return Math.abs(b.max.x - b.min.x - W) < 1 && Math.abs(b.max.z - b.min.z - D) < 1 && (b.max.y - b.min.y) > TOP * 0.6; });
  const bodyMat = bodyMesh ? bodyMesh.material : std({ color: '#141415', roughness: 0.55 });

  // ---- 1. raised rear strip
  const rs = meas.raised_rear_strip_mm;
  if (rs) {
    const h = rs.step_mm, y1 = rs.y1, y2 = rs.slope_to_y;
    // plan shape in panel coordinates (x right, y toward the DJ): rounded rear corners, square front corners
    const plan = (z0) => { const s = new THREE.Shape(); const xl = -W / 2, xr = W / 2, r = r0;
      s.moveTo(xl, -y1); s.lineTo(xr, -y1); s.lineTo(xr, -r); s.quadraticCurveTo(xr, 0, xr - r, 0); s.lineTo(xl + r, 0); s.quadraticCurveTo(xl, 0, xl, -r); s.closePath(); return s; };
    // shape y = -panel y, so after rotateX(-90 deg) the shape's y axis points to -z ... use +y mapping explicitly
    const ext = new THREE.ExtrudeGeometry(plan(), { depth: h, bevelEnabled: false, curveSegments: 10 }); ext.rotateX(-Math.PI / 2); // shape (x, y) -> (x, z = -y)
    const block = new THREE.Mesh(ext, bodyMat); block.position.set(0, 0, 0); panel.add(shadow(block));
    // printed top of the strip: same texture as the top face
    const topMesh = panel.children.find((o) => o.isMesh && o.geometry && o.geometry.type === 'ShapeGeometry' && o.material && o.material.map);
    if (topMesh) {
      const g2 = new THREE.ShapeGeometry(plan(), 10); const p = g2.attributes.position, uv = g2.attributes.uv;
      for (let i = 0; i < uv.count; i++) { const x = p.getX(i) + W / 2, y = -p.getY(i); uv.setXY(i, x / W, 1 - y / D); }
      g2.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g2, std({ map: topMesh.material.map, roughness: 0.35, metalness: 0.05 })); m.position.y = h + 0.02; m.receiveShadow = true; panel.add(m);
    }
    // sloped front face of the step, and its two end triangles
    const sl = meas.raised_rear_strip_mm.slope_color || '#56575b';
    const q = new THREE.BufferGeometry(); const v = [-W / 2, h, y1, W / 2, h, y1, W / 2, 0.02, y2, -W / 2, 0.02, y2];
    q.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); q.setIndex([0, 2, 1, 0, 3, 2]); q.computeVertexNormals();
    panel.add(shadow(new THREE.Mesh(q, std({ color: sl, roughness: 0.75, metalness: 0.0 }))));
    for (const s of [-1, 1]) { const t = new THREE.BufferGeometry(); t.setAttribute('position', new THREE.Float32BufferAttribute([s * W / 2, 0, y1, s * W / 2, h, y1, s * W / 2, 0, y2], 3)); t.computeVertexNormals(); panel.add(new THREE.Mesh(t, bodyMat)); }
  }

  // ---- 2. sloped base: straight walls down to profile[0].z, then a loft to the feet
  const bc = meas.base_chamfer_mm;
  if (bc && bc.profile_z_inset) {
    const prof = bc.profile_z_inset; const zTop = prof[0][0]; const FOOT = ((B.feet || {}).height_mm || {}).v || 2; const r = r0;
    const body = bodyMesh;
    if (body) {
      const mat = body.material; group.remove(body);
      const bev = 0.9; const ex = new THREE.ExtrudeGeometry(rrShape(W - 2 * bev, D - 2 * bev, r - bev), { depth: TOP - zTop - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 4, curveSegments: 12 });
      ex.rotateX(-Math.PI / 2); const top = new THREE.Mesh(ex, mat); top.position.y = zTop + bev; group.add(shadow(top));
      const seg = 8; const ring = (inset) => { const w = W - 2 * inset, d = D - 2 * inset, rr = Math.max(0.4, r - inset * 0.5); const pts = [];
        for (const [cx, cz, a0] of [[w / 2 - rr, -d / 2 + rr, -Math.PI / 2], [w / 2 - rr, d / 2 - rr, 0], [-w / 2 + rr, d / 2 - rr, Math.PI / 2], [-w / 2 + rr, -d / 2 + rr, Math.PI]])
          for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + rr * Math.cos(a), cz + rr * Math.sin(a)]); } return pts; };
      const rings = [[zTop + 0.6, 0.0], ...prof].map(([z, inset]) => ring(inset).map(([x, zz]) => [x, z, zz])); const n = rings[0].length; const pos = [], idx = [];
      rings.forEach((rg) => rg.forEach((pt) => pos.push(...pt)));
      for (let k = 0; k < rings.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, b, c, b, e, c); }
      const last = rings.length - 1, ci = pos.length / 3; pos.push(0, rings[last][0][1], 0); for (let i = 0; i < n; i++) idx.push(last * n + i, ci, last * n + (i + 1) % n);
      const lg = new THREE.BufferGeometry(); lg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); lg.setIndex(idx); lg.computeVertexNormals();
      group.add(shadow(new THREE.Mesh(lg, std({ color: mat.color, roughness: mat.roughness, metalness: mat.metalness }))));
      const zLo = zTop, zHi = TOP - 0.2, span = TOP - FOOT;
      for (const m of group.children) {
        if (!m.isMesh || !m.geometry || m.geometry.type !== 'PlaneGeometry' || !m.material.map) continue;
        const onFace = Math.abs(Math.abs(m.position.z) - D / 2) < 0.5 || Math.abs(Math.abs(m.position.x) - W / 2) < 0.5; if (!onFace) continue;
        const pw = m.geometry.parameters.width; m.geometry.dispose(); m.geometry = new THREE.PlaneGeometry(pw, zHi - zLo); m.position.y = (zLo + zHi) / 2;
        const t = m.material.map; t.offset.y = (zLo - FOOT) / span; t.repeat.y = (zHi - zLo) / span; t.needsUpdate = true;
      }
    }
  }

  // hub print: gloss black centre, a ring of radial ticks and a red marker (canvas, drawn here)
  const hubTexture = (hb) => { const N = 1024, cv = document.createElement('canvas'); cv.width = cv.height = N; const x = cv.getContext('2d'); const R = hb.dia / 2, k = N / hb.dia;
    x.fillStyle = '#0b0b0c'; x.beginPath(); x.arc(N / 2, N / 2, N / 2, 0, 7); x.fill();
    const tk = hb.ticks || {}; const n = tk.count || 72; x.strokeStyle = tk.color || '#6c6c70'; x.lineWidth = 0.55 * k;
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; x.beginPath(); x.moveTo(N / 2 + Math.cos(a) * tk.r0 * k, N / 2 + Math.sin(a) * tk.r0 * k); x.lineTo(N / 2 + Math.cos(a) * tk.r1 * k, N / 2 + Math.sin(a) * tk.r1 * k); x.stroke(); }
    const mk = hb.marker || {}; x.strokeStyle = mk.color || '#ff2a20'; x.lineWidth = (mk.width_mm || 2) * k * 0.45;
    for (const da of [-3.2, 0, 3.2]) { const a = ((mk.angle_deg ?? -120) + da) * Math.PI / 180; x.beginPath(); x.moveTo(N / 2 + Math.cos(a) * tk.r0 * k, N / 2 + Math.sin(a) * tk.r0 * k); x.lineTo(N / 2 + Math.cos(a) * tk.r1 * k, N / 2 + Math.sin(a) * tk.r1 * k); x.stroke(); }
    x.strokeStyle = '#1c1c1e'; x.lineWidth = 0.5 * k; x.beginPath(); x.arc(N / 2, N / 2, (hb.inner_dia / 2) * k, 0, 7); x.stroke();
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
  const textTex = (s, col, w, d) => { const k = 40, cv = document.createElement('canvas'); cv.width = Math.round(w * k); cv.height = Math.round(d * k); const x = cv.getContext('2d');
    x.fillStyle = '#05070a'; x.fillRect(0, 0, cv.width, cv.height); x.fillStyle = col; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `600 ${Math.round(d * k * 0.82)}px "Barlow Condensed", sans-serif`;
    x.fillText(s, cv.width / 2, cv.height / 2 + 1); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };

  for (const c of dossier.top_panel.controls) {
    const g = findPart(c); if (!g) continue; const h = c.h || 2;
    // ---- 3. jog wheels
    if (c.type === 'jog_wheel' && c.profile_rh) {
      for (const m of [...g.children]) { const gt = m.geometry && m.geometry.type; if (gt === 'LatheGeometry') { m.geometry.computeBoundingBox(); if (m.geometry.boundingBox.max.y > 1) g.remove(m); }
        if (gt === 'RingGeometry' && m.position.y > h - 0.2 && m.position.y < h + 0.2) g.remove(m); }
      const rTop = c.top_dia / 2, rEdge = (c.platter_edge_dia || c.top_dia + 7) / 2, R = c.dia / 2;
      const prof = c.profile_rh; const at = (r) => { for (let i = 1; i < prof.length; i++) if (r <= prof[i][0]) { const [ra, ya] = prof[i - 1], [rb, yb] = prof[i]; return ya + (yb - ya) * (r - ra) / Math.max(1e-6, rb - ra); } return 0; };
      const topMat = std({ color: c.top_color || '#4a4a4d', roughness: 0.55, metalness: 0.15 });
      const rimMat = std({ color: c.rim_color || '#242426', roughness: 0.5, metalness: 0.1 });
      g.add(shadow(lathe([[0, h + 0.01], [rTop, h + 0.01]], topMat)));
      g.add(shadow(lathe([[rTop, h + 0.01], [rEdge, at(rEdge)]], std({ color: '#3a3a3d', roughness: 0.45, metalness: 0.2 }))));
      g.add(shadow(lathe([[rEdge, at(rEdge)], ...prof.filter(([r]) => r > rEdge)], rimMat)));
      const gp = c.grips || {}; const n = gp.count || 24; const padMat = std({ color: gp.color || '#323235', roughness: 0.5, metalness: 0.05 });
      const ra = (gp.radius_mm || 94.5) - (gp.radial_mm || 13.5) / 2, rb = (gp.radius_mm || 94.5) + (gp.radial_mm || 13.5) / 2;
      const ya = at(ra), yb = at(rb); const len = Math.hypot(rb - ra, ya - yb), tilt = Math.atan2(ya - yb, rb - ra); const rm = (ra + rb) / 2, ym = (ya + yb) / 2;
      for (let i = 0; i < n; i++) {
        const a = (i + 0.5) / n * Math.PI * 2; const wTan = Math.min(gp.tangential_mm || 18, 2 * Math.PI * rm / n - 4.0);
        const p = slab(len, wTan, gp.raise_mm || 1.0, 4.0, padMat, 0.45); const holder = new THREE.Group(); p.position.y = -0.25; p.rotation.z = -tilt; holder.add(p);
        holder.position.set(rm * Math.cos(a), ym, rm * Math.sin(a)); holder.rotation.y = -a; g.add(shadow(holder));
      }
      if (c.hub) { const hb = c.hub; const t = hubTexture(hb); const disc = new THREE.Mesh(flat(new THREE.CircleGeometry(hb.dia / 2 - 0.2, 96), h + 0.82), std({ map: t, roughness: 0.4, metalness: 0.1 })); g.add(disc); }
    }
    // ---- 5a. key colours first (the lit parts added below keep their own materials)
    if (c.cap_color && /rubber/.test(c.style || '')) { const mat = K.solid(c.cap_color, 0.7); g.traverse((m) => { if (m.isMesh && m.material === K.M.rubber) m.material = mat; }); }
    // ---- 4. lit details
    if (c.lit_strip) { const s = c.lit_strip; const m = new THREE.Mesh(new THREE.BoxGeometry(s.w, 0.3, s.d), K.lit(s.color || '#ff8c1a', 1.25)); m.position.set(s.dx || 0, h + 0.12, s.dy || 0); g.add(m); }
    if (c.lit_ring) { const s = c.lit_ring; const m = new THREE.Mesh(flat(new THREE.RingGeometry(s.inner_dia / 2, s.outer_dia / 2, 64), 0.08), K.lit(s.color || '#ffffff', 1.2)); g.add(m); }
    if (c.centre_led) { const s = c.centre_led; const m = new THREE.Mesh(flat(new THREE.CircleGeometry(s.dia / 2, 32), h + 0.05), K.lit(s.color || '#ffffff', 1.3)); g.add(m); }
    // ---- 5. colours and the selector bezel
    if (c.pointer_color) { const pm = K.lit(c.pointer_color, 1.0); g.traverse((m) => { if (m.isMesh && m.material === K.M.white) m.material = pm; }); }
    if (c.boss) { const b = c.boss; const bm = std({ color: b.color || '#141416', roughness: 0.3, metalness: 0.1 }); const orig = [...g.children];
      const disc = new THREE.Mesh(new THREE.CylinderGeometry(b.dia / 2, b.dia / 2 + 0.3, b.h, 96), bm); disc.position.y = b.h / 2 - 0.3; g.add(shadow(disc));
      for (let i = 0; i < (b.segments || 4); i++) { const a = i / (b.segments || 4) * Math.PI * 2; const gap = new THREE.Mesh(new THREE.BoxGeometry((b.dia - (c.ring_dia || c.dia)) / 2 + 0.4, 0.2, 0.7), K.M.hole);
        const rr = ((c.ring_dia || c.dia) / 2 + b.dia / 2) / 2; gap.position.set(rr * Math.cos(a), b.h - 0.25, rr * Math.sin(a)); gap.rotation.y = -a; g.add(gap); }
      for (const m of orig) m.position.y += b.h - 0.3; }
    // ---- 5b. bright metal ring on the top edge of a knob (the browse selector)
    if (c.top_ring) { const r = c.top_ring; const lift = c.boss ? c.boss.h - 0.3 : 0; const tor = new THREE.TorusGeometry(r.dia / 2 - r.tube, r.tube, 12, 96); tor.rotateX(Math.PI / 2);
      const m = new THREE.Mesh(tor, std({ color: r.color || '#c9cacd', roughness: 0.25, metalness: 0.6 })); m.position.y = h + lift - r.tube * 0.7; g.add(shadow(m)); }
    // ---- 6. beat indicator legends
    const lg = c.leds && c.leds.legends;
    if (lg) { const meshes = g.children.filter((m) => m.isMesh); meshes.forEach((m, i) => { if (!lg[i]) return; const t = textTex(lg[i], (c.leds.colors || ['#4a8cff'])[0], c.leds.w, c.leds.d);
      m.material = std({ map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: 0.9, roughness: 0.4 }); }); }
  }
}

// Workaround for the engine's build shim: it sets window.__EXTEND__ only after main.js has run (ES imports are hoisted),
// and main.js reads it synchronously at start. This module is imported first, so register the hook here.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
