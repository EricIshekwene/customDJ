// Shapes the engine does not draw yet for the portable 2-deck standalone unit. Everything is read from dossier.json.
// - end faces: 10 slanted vent slots near the rear and the stepped panel seam (left_panel / right_panel .end_features)
// - rear: staggered vent holes, the power-cable thumbscrew clamp, panel screws (rear_panel / front_panel 'screw' prints)
// - jog: knurled ring on top, smooth inner ring, spun dark-metal touch plate
// - browse keys: four quadrant keys whose inner corner is cut round the knob (cut_circle), with their legends
// - wide lit rings (lit_ring) under the browse and auto-loop encoders, pad light bars
// - horizontal brushing on the deck and mixer plates (drawn into the engine's printed top)
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const B = d.body; const C = d.top_panel.controls;
  const shadow = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const canvasTex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const findAt = (c) => panel.children.find((o) => Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3);
  const dark = K.solid('#0a0a0b', 0.85, 0.0);

  // ---------- end faces: vent slots and the stepped seam ----------
  const two = (hex, r, m) => { const mt = K.solid(hex, r, m).clone(); mt.side = THREE.DoubleSide; return mt; };
  const slotMat = two('#0a0a0b', 0.85, 0.0), slatMat = two('#6a6b6f', 0.5, 0.3), seamMat = two('#2a2b2e', 0.7, 0.0);
  const endDecal = (pts, mat, s, off) => { // pts as [y from rear, z]; s = -1 left end, +1 right end
    const m = new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(pts.map(([y, z]) => new THREE.Vector2(y, z)))), mat);
    if (s < 0) m.rotation.y = -Math.PI / 2; else { m.rotation.y = Math.PI / 2; m.scale.x = -1; }
    m.position.set(s * (W / 2 + off), 0, -D / 2); group.add(m); return m; };
  for (const [side, P] of [['left', d.left_panel], ['right', d.right_panel]]) {
    const E = P && P.end_features; if (!E) continue; const s = side === 'left' ? -1 : 1;
    const v = E.vents; const pitch = (v.y1_from_rear - v.y0_from_rear - v.lean_mm - v.slot_w) / (v.count - 1);
    for (let i = 0; i < v.count; i++) { const yb = v.y0_from_rear + v.lean_mm + i * pitch; // bottom edge starts here; the top leans toward the rear
      endDecal([[yb, v.z0], [yb + v.slot_w, v.z0], [yb + v.slot_w - v.lean_mm, v.z1], [yb - v.lean_mm, v.z1]], slotMat, s, 0.09);
      endDecal([[yb + v.slot_w * 0.55, v.z0 + 0.5], [yb + v.slot_w - 0.25, v.z0 + 0.5], [yb + v.slot_w - 0.25 - v.lean_mm * 0.94, v.z1 - 0.5], [yb + v.slot_w * 0.55 - v.lean_mm * 0.94, v.z1 - 0.5]], slatMat, s, 0.1); }
    const a = [E.step_y0_from_rear, E.seam_upper_z], b = [E.step_y1_from_rear, E.seam_lower_z]; const L = Math.hypot(b[0] - a[0], b[1] - a[1]);
    const ny = -(b[1] - a[1]) / L * 0.17, nz = (b[0] - a[0]) / L * 0.17;
    endDecal([[a[0] + ny, a[1] + nz], [b[0] + ny, b[1] + nz], [b[0] - ny, b[1] - nz], [a[0] - ny, a[1] - nz]], seamMat, s, 0.1);
  }

  // ---------- rear vents, screws, cable clamp ----------
  const R = d.rear_panel;
  for (const p of R.prints || []) {
    if (p.kind === 'printed_pattern' && p.rect_xz_rear_view) { const [a, z0, b, z1] = p.rect_xz_rear_view; const rows = p.rows || 5, pit = p.pitch_mm || 4, r = (p.hole_dia || 2.2) / 2;
      const n = Math.floor((b - a) / pit) + 1; const im = new THREE.InstancedMesh(new THREE.CylinderGeometry(r, r, 0.3, 14), K.M.hole, rows * n); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.PI / 2, 0, 0)); let k = 0;
      for (let j = 0; j < rows; j++) for (let i = 0; i < n; i++) { const u = a + r + i * pit + (p.staggered && j % 2 ? pit / 2 : 0); if (u > b - r) continue;
        m4.compose(new THREE.Vector3(W / 2 - u, z0 + r + j * (z1 - z0 - 2 * r) / (rows - 1), -D / 2 - 0.1), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(k++, m4); }
      im.count = k; group.add(im); }
  }
  const screw = (x, y, z, rotX, rotY, dia) => { const g = new THREE.Group(); const r = dia / 2;
    g.add(new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.5, 20), K.solid('#1a1a1c', 0.45, 0.4)));
    for (const a of [0, Math.PI / 2]) { const sl = new THREE.Mesh(new THREE.BoxGeometry(r * 1.3, 0.2, 0.45), K.M.hole); sl.rotation.y = a; sl.position.y = 0.26; g.add(sl); }
    g.rotation.set(rotX, rotY, 0, 'YXZ'); g.position.set(x, y, z); group.add(g); };
  for (const p of R.prints || []) if (p.kind === 'screw') screw(W / 2 - p.x_rear_view, p.z, -D / 2 - 0.25, -Math.PI / 2, 0, p.dia || 6);
  for (const p of (d.front_panel.prints || [])) if (p.kind === 'screw') screw(X(p.x), p.z, D / 2 + 0.25, Math.PI / 2, 0, p.dia || 5);
  const clamp = (R.controls || []).find((c) => c.style === 'cable_clamp');
  if (clamp) { const x = W / 2 - clamp.x_rear_view; const br = shadow(new THREE.Mesh(new THREE.BoxGeometry(clamp.w, 12, 3), K.solid('#121213', 0.6, 0.1)));
    br.position.set(x, clamp.z - 4, -D / 2 - 1.5); group.add(br);
    const head = shadow(new THREE.Mesh(new THREE.CylinderGeometry(3.8, 3.8, 5.5, 24), K.M.nickel)); head.rotation.x = Math.PI / 2; head.position.set(x, clamp.z, -D / 2 - 3 - 2.75); group.add(head);
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.6, 5.4, 0.6), K.M.chrome, 24); const m4 = new THREE.Matrix4();
    for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; m4.makeRotationX(Math.PI / 2); m4.setPosition(x + 3.85 * Math.cos(a), clamp.z + 3.85 * Math.sin(a), -D / 2 - 5.75); im.setMatrixAt(i, m4); } group.add(im);
    const hidden = group.children.filter((o) => o.isGroup && Math.abs(o.position.x - x) < 0.01 && Math.abs(o.position.y - clamp.z) < 0.01); for (const o of hidden) o.visible = false; }

  // ---------- black screen glass (the engine lens reflects too much grey for this flush glass) ----------
  for (const c of C) if (c.type === 'display') { const o = findAt(c); if (o && o.children[0] && o.children[0].isMesh) o.children[0].material = new THREE.MeshStandardMaterial({ color: 0x050506, roughness: 0.22, metalness: 0.0 }); }

  // ---------- pad light bars ----------
  for (const c of C) if (c.type === 'performance_pad' && c.light_bar) { const lb = c.light_bar;
    const m = new THREE.Mesh(new THREE.BoxGeometry(lb.w, 0.25, lb.d), K.lit(c.photo_color || '#ffffff', 1.6)); m.position.set(X(c.x), (c.h || 3) + 0.06, c.y + lb.dy); panel.add(m); }

  // ---------- lit rings round encoders ----------
  for (const c of C) if (c.lit_ring) { const L = c.lit_ring; const m = new THREE.Mesh(new THREE.RingGeometry(L.inner_dia / 2, L.outer_dia / 2, 72), K.lit(L.color || '#ffffff', 1.4));
    m.rotation.x = -Math.PI / 2; m.position.set(X(c.x), 0.12, c.y); panel.add(m); }

  // ---------- jog: knurl, inner ring, spun top ----------
  for (const c of C) if (c.type === 'jog_wheel') { const h = c.h || 6.7; const o = new THREE.Group(); o.position.set(X(c.x), 0, c.y); panel.add(o);
    if (c.inner_ring) { const m = new THREE.Mesh(new THREE.RingGeometry(c.inner_ring.inner_dia / 2, c.inner_ring.outer_dia / 2, 120), K.solid(c.inner_ring.color || '#121213', 0.45, 0.1));
      m.rotation.x = -Math.PI / 2; m.position.y = h + 0.05; o.add(m);
      const ln = new THREE.Mesh(new THREE.RingGeometry(34.7, 35.0, 120), K.solid('#3a3b3f', 0.4, 0.3)); ln.rotation.x = -Math.PI / 2; ln.position.y = h + 0.07; o.add(ln); }
    if (c.knurl) { const kn = c.knurl; const n = kn.teeth || 110; const r0 = kn.inner_dia / 2, r1 = kn.outer_dia / 2;
      const base = new THREE.Mesh(new THREE.RingGeometry(r0, r1, 140), K.solid('#0d0d0e', 0.7)); base.rotation.x = -Math.PI / 2; base.position.y = h - 0.2; o.add(base);
      const im = new THREE.InstancedMesh(new THREE.BoxGeometry(r1 - r0 - 0.3, 0.55, 0.85), K.solid('#202022', 0.4, 0.2), n); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion();
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; q.setFromEuler(new THREE.Euler(0, -a, 0)); m4.compose(new THREE.Vector3((r0 + r1) / 2 * Math.cos(a), h - 0.05, (r0 + r1) / 2 * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4); }
      o.add(im); }
    if (c.spun_top) { const R0 = (c.top_dia || 66.7) / 2; const S = 8; const cv = document.createElement('canvas'); cv.width = cv.height = Math.round(2 * R0 * S); const x = cv.getContext('2d');
      const g = x.createConicGradient(Math.PI / 5, R0 * S, R0 * S); const st = ['#2a2b30', '#77787f', '#24252a', '#1b1c20', '#2a2b30', '#77787f', '#24252a', '#1b1c20', '#2a2b30'];
      st.forEach((col, i) => g.addColorStop(i / (st.length - 1), col)); x.fillStyle = g; x.beginPath(); x.arc(R0 * S, R0 * S, R0 * S, 0, 7); x.fill();
      x.globalAlpha = 0.07; for (let r = 2; r < R0 * S; r += 2.2) { x.strokeStyle = (r / 2.2) % 2 < 1 ? '#ffffff' : '#000000'; x.lineWidth = 1; x.beginPath(); x.arc(R0 * S, R0 * S, r, 0, 7); x.stroke(); }
      const m = new THREE.Mesh(new THREE.CircleGeometry(R0, 96), new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.35, metalness: 0.75 }));
      m.rotation.x = -Math.PI / 2; m.position.y = h + 0.04; o.add(m); } }

  // ---------- browse quadrant keys ----------
  const outline = (w, dd, cut) => { // rectangle (local, centred) minus a circle, as a list of points (x right, y toward the DJ)
    const per = []; const step = 0.2; const corners = [[-w / 2, -dd / 2], [w / 2, -dd / 2], [w / 2, dd / 2], [-w / 2, dd / 2]];
    for (let i = 0; i < 4; i++) { const [a0, b0] = corners[i], [a1, b1] = corners[(i + 1) % 4]; const L = Math.hypot(a1 - a0, b1 - b0); const n = Math.ceil(L / step);
      for (let k = 0; k < n; k++) per.push([a0 + (a1 - a0) * k / n, b0 + (b1 - b0) * k / n]); }
    const inside = (p) => Math.hypot(p[0] - cut.x, p[1] - cut.y) < cut.r; const out = [];
    for (let i = 0; i < per.length; i++) { const p = per[i], q = per[(i + 1) % per.length];
      if (!inside(p)) out.push(p);
      if (!inside(p) && inside(q)) { // walk the run inside the circle and replace it with an arc
        let j = (i + 1) % per.length; while (inside(per[j])) j = (j + 1) % per.length;
        const a0 = Math.atan2(p[1] - cut.y, p[0] - cut.x); let a1 = Math.atan2(per[j][1] - cut.y, per[j][0] - cut.x); let da = a1 - a0; if (da > Math.PI) da -= 2 * Math.PI; if (da < -Math.PI) da += 2 * Math.PI;
        for (let k = 1; k < 24; k++) { const a = a0 + da * k / 24; out.push([cut.x + cut.r * Math.cos(a), cut.y + cut.r * Math.sin(a)]); } } }
    return out; };
  for (const c of C) if (c.shape === 'quadrant_key' && c.cut_circle) { const obj = findAt(c); if (obj) obj.visible = false; const h = c.h || 2.5;
    const cut = { x: c.cut_circle.x - c.x, y: c.cut_circle.y - c.y, r: c.cut_circle.r + 0.3 }; const pts = outline(c.w - 0.5, c.d - 0.5, cut);
    const sh = new THREE.Shape(pts.map(([u, v]) => new THREE.Vector2(u, -v))); const bev = 0.35;
    const geo = new THREE.ExtrudeGeometry(sh, { depth: h - bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 2, curveSegments: 4 }); geo.rotateX(-Math.PI / 2);
    const m = shadow(new THREE.Mesh(geo, K.M.keyCap)); m.position.set(X(c.x), 0, c.y); panel.add(m);
    // legend on the cap top: drawn on a canvas covering the key rectangle, clipped by the shape
    const S = 24, w = c.w, dd = c.d; const cv = document.createElement('canvas'); cv.width = Math.round(w * S); cv.height = Math.round(dd * S); const x = cv.getContext('2d');
    x.fillStyle = c.cap_color || '#121213'; x.fillRect(0, 0, cv.width, cv.height); x.fillStyle = c.light || '#c9b48c'; x.textBaseline = 'middle'; x.font = `600 ${2.3 * S}px Helvetica, Arial, sans-serif`;
    const left = cut.x > 0; const top = cut.y > 0; const lines = String(c.cap_text || '').split('\n'); x.textAlign = left ? 'left' : 'right';
    const tx = left ? 1.6 * S : (w - 1.6) * S; lines.forEach((t, i) => { const ty = top ? (2.6 + i * 2.8) * S : (dd - 2.6 - (lines.length - 1 - i) * 2.8) * S; x.fillText(t, tx, ty); });
    const tg = new THREE.ShapeGeometry(sh, 8); const uv = tg.attributes.uv, pos = tg.attributes.position;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, (pos.getX(i) + w / 2) / w, (pos.getY(i) + dd / 2) / dd);
    tg.rotateX(-Math.PI / 2); const tm = new THREE.Mesh(tg, new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.55, emissive: 0xffffff, emissiveMap: canvasTex(cv), emissiveIntensity: 0.25 }));
    tm.position.set(X(c.x), h + 0.36, c.y); panel.add(tm); }

  // ---------- brushing on the deck and mixer plates (drawn into the engine's printed top) ----------
  const topMesh = panel.children.find((o) => o.isMesh && o.material && o.material.map && o.material.map.image && o.material.map.image.getContext && o.geometry.type === 'ShapeGeometry');
  if (topMesh) { const cv = topMesh.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0);
    let seed = 11; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    for (const mo of B.modules) if (/^deck_|^mixer$/.test(mo.id)) { const [a, b, c2, e] = mo.rect; x.save(); x.beginPath(); x.rect(a, b, c2 - a, e - b); x.clip();
      for (let yy = b; yy < e; yy += 0.16) { const l = 15 + rnd() * 90; const x0 = a - 10 + rnd() * (c2 - a); x.fillStyle = rnd() < 0.5 ? `rgba(255,255,255,${0.02 + rnd() * 0.05})` : `rgba(0,0,0,${0.02 + rnd() * 0.05})`; x.fillRect(x0, yy, l, 0.1); }
      x.restore(); }
    x.restore(); topMesh.material.map.needsUpdate = true; }
}

if (typeof window !== 'undefined') window.__EXTEND__ = extend;
