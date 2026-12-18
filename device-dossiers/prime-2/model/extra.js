// Shapes the engine does not draw yet for the 2-deck standalone unit. Everything is read from dossier.json.
// - the shell: an upper shell with a rear notch over the I/O panel, the lower base box between the feet, tall two-step feet
// - the screen slab (tilted glass on a thick slab) and the wedge stand under its rear end; the engine's own wedge is hidden
// - the four browse keys cut round the browse knob, the pad edge light, the finned cone skirt of the platters
// - brushed streaks on the deck and top-band plates; centred levers on the 3-position front switches; the headphone jack collar
// - the rear I/O panel (lighter trapezoid with its legends, dotted dividers and screws), the rear vents
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const B = d.body; const meas = B.measured || {}; const C = d.top_panel.controls; const byId = (id) => C.find((c) => c.id === id);
  const E = B.engine || {}; const bodyHex = E.body_color || '#161618'; const bodyMat = K.solid(bodyHex, E.body_roughness ?? 0.6, 0.05);
  const shadow = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const canvasTex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const findAt = (c) => panel.children.find((o) => Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);
  const font = (px) => `600 ${px}px "Barlow Condensed", Helvetica, Arial, sans-serif`;
  // plan outline (x right, y toward the DJ, mm) -> THREE.Shape that becomes horizontal after rotateX(-PI/2)
  const planShape = (pts) => new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x - W / 2, D / 2 - y)));
  const slabZ = (shape, z0, z1, mat) => { const g = new THREE.ExtrudeGeometry(shape, { depth: z1 - z0, bevelEnabled: false, curveSegments: 8 }); g.rotateX(-Math.PI / 2);
    const m = shadow(new THREE.Mesh(g, mat)); m.position.y = z0; group.add(m); return m; };
  const rounded = (x0, y0, x1, y1, r, n = 6) => { const p = []; const cs = [[x1 - r, y0 + r, -90], [x1 - r, y1 - r, 0], [x0 + r, y1 - r, 90], [x0 + r, y0 + r, 180]];
    for (const [cx, cy, a0] of cs) for (let i = 0; i <= n; i++) { const a = (a0 + 90 * i / n) * Math.PI / 180; p.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); } return p; };

  // ---------- shell: replace the engine's single box ----------
  const NOTCH_Z = 59.7; const io = (d.rear_panel || {}).io_panel || {}; const RD = (io.recess_mm && io.recess_mm.v) || 10;
  const tz = io.trapezoid_x_rear_view || { bottom: [105, 540], top: [92, 555] };
  const nx0 = W - tz.top[1], nx1 = W - tz.top[0]; // notch in unit x
  for (const o of group.children) if (o.isMesh && o.geometry && /BoxGeometry$/.test(o.geometry.type) && Math.abs(o.position.y - (FOOT + (TOP - FOOT) / 2)) < 1) { // the engine's shell (RoundedBoxGeometry reports BoxGeometry)
    o.geometry.computeBoundingBox(); const sz = o.geometry.boundingBox.getSize(new THREE.Vector3()); if (Math.abs(sz.x - W) < 1 && Math.abs(sz.z - D) < 1) o.visible = false; }
  const rC = 4.0;
  slabZ(planShape(rounded(0, 0, W, D, rC)), NOTCH_Z, TOP - 0.05, bodyMat);
  { // lower band: the same outline with the rear notch over the I/O panel. rounded() runs from (W-rC, 0) round the corners to (rC, 0),
    // so the rear edge is the closing segment: the notch goes in after the last point.
    const p = rounded(0, 0, W, D, rC); p.push([nx0, 0], [nx0, RD], [nx1, RD], [nx1, 0]);
    slabZ(planShape(p), FOOT, NOTCH_Z + 0.01, bodyMat); }
  const bm = meas.base_mm || { z0: 4.7, z1: FOOT, x0: 79.2, x1: 565.8, y0: RD, y1: 282 };
  { const m = shadow(new THREE.Mesh(new THREE.BoxGeometry(bm.x1 - bm.x0, bm.z1 - bm.z0 + 0.2, bm.y1 - bm.y0), K.solid('#121214', 0.7, 0.05)));
    m.position.set(X((bm.x0 + bm.x1) / 2), (bm.z0 + bm.z1) / 2, Z((bm.y0 + bm.y1) / 2)); group.add(m); }
  // the engine's rear face print: keep only the part above the notch
  for (const o of group.children) if (o.isMesh && o.geometry && o.geometry.type === 'PlaneGeometry' && Math.abs(o.position.z + D / 2 + 0.06) < 0.02 && o.material.map) {
    const h0 = o.geometry.parameters.height, zc = (NOTCH_Z + TOP) / 2, hh = TOP - NOTCH_Z - 0.2; o.scale.y = hh / h0; o.position.y = zc;
    const t = o.material.map; t.repeat.y = (TOP - NOTCH_Z) / (TOP - FOOT); t.offset.y = (NOTCH_Z - FOOT) / (TOP - FOOT); t.needsUpdate = true; }
  // rear sockets below the notch top sit on the recessed panel
  for (const o of group.children) if (!o.isMesh && Math.abs(o.position.z - (-D / 2 - 0.02)) < 0.01 && o.position.y < NOTCH_Z) o.position.z += RD;

  // ---------- feet: a rubber pad, a 68.8 mm body and a 75.4 mm boss under the shell ----------
  const F = B.feet || {}; const fm = meas.feet_mm || { body_dia: 68.8, boss_dia: 75.4, pad_dia: 40, pad_h: 2.6, boss_z0: 36.4 };
  for (const o of group.children) if (o.isMesh && o.geometry && o.geometry.type === 'CylinderGeometry' && o.position.y < FOOT && Math.abs(o.geometry.parameters.radiusTop - fm.body_dia / 2) < 0.5) o.visible = false;
  for (const f of F.centres_mm || []) { const rb = fm.body_dia / 2, rs = fm.boss_dia / 2, rp = fm.pad_dia / 2;
    const prof = [[0.01, fm.pad_h], [rb - 1.5, fm.pad_h], [rb, fm.pad_h + 1.5], [rb, fm.boss_z0 - 3.2], [rb - 0.8, fm.boss_z0 - 2.6], [rb - 0.8, fm.boss_z0 - 1.6], [rb, fm.boss_z0 - 1.0], [rs, fm.boss_z0 + 1.2], [rs, FOOT + 0.2], [0.01, FOOT + 0.2]];
    const m = shadow(new THREE.Mesh(new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(r, y)), 64), K.solid('#151517', 0.55, 0.08))); m.position.set(X(f.x), 0, Z(f.y)); group.add(m);
    const pad = shadow(new THREE.Mesh(new THREE.CylinderGeometry(rp, rp, fm.pad_h + 0.2, 40), K.M.rubber)); pad.position.set(X(f.x), (fm.pad_h + 0.2) / 2 - 0.1, Z(f.y)); group.add(pad); }

  // ---------- screen slab and stand ----------
  const scr = byId('screen.touchscreen'); const sl = meas.screen_slab;
  if (scr && sl) { const t = (scr.tilt_deg || 19.8) * Math.PI / 180, tanT = Math.tan(t); const h = (z) => z - TOP; // panel heights
    const yU = sl.y0 + (sl.rear_end_z[0] - TOP) / tanT; // where the slab underside meets the top face
    const prof = [[sl.y1, h(TOP) - 0.04], [sl.y1, h(sl.front_top_z) + 0.25], [sl.y0 + 0.9, h(sl.rear_top_z) - 0.05], [sl.y0, h(sl.rear_top_z) - 0.9], [sl.y0, h(sl.rear_end_z[0])], [yU, -0.04]];
    const sh = new THREE.Shape(prof.map(([y, z]) => new THREE.Vector2(y, z))); const bev = 0.8; const pw = sl.x1 - sl.x0;
    const geo = new THREE.ExtrudeGeometry(sh, { depth: pw - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev * 0.6, bevelSegments: 2 }); geo.rotateY(-Math.PI / 2);
    const slabMat = K.solid((scr.housing && scr.housing.color) || '#121214', 0.78, 0.02);
    const m = shadow(new THREE.Mesh(geo, slabMat)); m.position.set(X(sl.x1) - bev, 0, 0); panel.add(m);
    // stand: a wedge from the slab's rear underside down to the top face at the rear edge, narrower at the foot (chamfered sides)
    const st = sl.stand || { back_top: [sl.y0, sl.rear_end_z[0]], back_foot_y: 0, bottom_x: [249.8, 394.8] };
    const A0 = [st.back_top[0] + 0.5, h(st.back_top[1]) - 0.2], B0 = [st.back_foot_y, 0], C0 = [yU - 2, 0];
    const xa = [sl.x0 + 4, sl.x1 - 4], xb = st.bottom_x; const v = (x, [y, z]) => [X(x), z, y];
    const Al = v(xa[0], A0), Ar = v(xa[1], A0), Bl = v(xb[0], B0), Br = v(xb[1], B0), Cl = v(xb[0], C0), Cr = v(xb[1], C0);
    const tri = [Al, Bl, Cl, Ar, Cr, Br, Al, Ar, Br, Al, Br, Bl, Bl, Br, Cr, Bl, Cr, Cl, Al, Cl, Cr, Al, Cr, Ar];
    const g2 = new THREE.BufferGeometry(); g2.setAttribute('position', new THREE.Float32BufferAttribute(tri.flat(), 3)); g2.computeVertexNormals();
    panel.add(shadow(new THREE.Mesh(g2, K.solid('#111113', 0.55, 0.05))));
    // two screws on the stand back (rear elevation)
    const sx = (d.rear_panel.screen_rear || {}).screws_x_rear_view || [300, 345]; const nrm = new THREE.Vector3(0, -(B0[0] - A0[0]), -(A0[1] - B0[1])).normalize().negate();
    for (const xr of sx) { const s = new THREE.Mesh(new THREE.CylinderGeometry(1.7, 1.7, 0.6, 16), K.M.black); const mid = [(A0[0] + B0[0]) / 2, (A0[1] + B0[1]) / 2];
      s.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(0, -Math.abs(nrm.y), -Math.abs(nrm.z)).normalize()); s.position.set(X(W - xr), mid[1], mid[0] - 0.2); panel.add(s); }
    // hide the engine's own wedge housing under the glass, keep the tilted glass and screen
    const o = findAt(scr); if (o) o.traverse((ch) => { if (ch.isMesh && ch.geometry && ch.geometry.type === 'ExtrudeGeometry') ch.visible = false; }); }

  // ---------- browse keys: cut round the browse knob ----------
  for (const c of C) if (c.shape === 'quarter_key' && c.cutout) { const o = findAt(c); if (o) o.visible = false;
    const [kx, ky] = c.cutout.centre, R = c.cutout.r; const pts = []; const x0 = c.x - c.w / 2, x1 = c.x + c.w / 2, y0 = c.y - c.d / 2, y1 = c.y + c.d / 2; const step = 0.25;
    const per = [[x0, y0, x1, y0], [x1, y0, x1, y1], [x1, y1, x0, y1], [x0, y1, x0, y0]];
    for (const [a, b, e, f] of per) { const L = Math.hypot(e - a, f - b), n = Math.ceil(L / step); for (let i = 0; i < n; i++) { let px = a + (e - a) * i / n, py = b + (f - b) * i / n; const dd = Math.hypot(px - kx, py - ky);
      if (dd < R) { px = kx + (px - kx) * R / dd; py = ky + (py - ky) * R / dd; } pts.push([px - c.x, -(py - c.y)]); } }
    const shp = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x, y))); const hh = c.h || 2;
    const g = new THREE.ExtrudeGeometry(shp, { depth: hh - 0.4, bevelEnabled: true, bevelThickness: 0.4, bevelSize: 0.35, bevelSegments: 2, curveSegments: 4 }); g.rotateX(-Math.PI / 2);
    const S = 24, cw = c.w + 2, cd = c.d + 2; const cv = document.createElement('canvas'); cv.width = cw * S; cv.height = cd * S; const x = cv.getContext('2d'); x.scale(S, S); x.translate(cw / 2, cd / 2);
    x.fillStyle = '#121214'; x.fillRect(-cw / 2, -cd / 2, cw, cd); x.strokeStyle = c.light || '#f4f4f6'; x.lineWidth = 0.45; x.beginPath();
    pts.forEach(([px, py], i) => { const sx2 = px * 0.93, sy2 = -py * 0.93; if (i) x.lineTo(sx2, sy2); else x.moveTo(sx2, sy2); }); x.closePath(); x.stroke();
    const dx = Math.sign(c.x - kx) * 3.2, dy = Math.sign(c.y - ky) * 2.6; x.fillStyle = c.light || '#f4f4f6'; x.font = font(2.6); x.textAlign = 'center'; x.textBaseline = 'middle';
    const lab = c.cap_icon_extra === 'arrow_left' ? '\u25c0 ' + c.cap_text : c.cap_icon_extra === 'arrow_right' ? c.cap_text + ' \u25b6' : c.cap_text; x.fillText(lab, dx, dy);
    const tex = canvasTex(cv); tex.wrapS = tex.wrapT = THREE.ClampToEdgeWrapping; tex.repeat.set(1 / cw, 1 / cd); tex.offset.set(0.5, 0.5);
    const top = new THREE.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: 0.55, color: 0xffffff, roughness: 0.5 });
    const m = shadow(new THREE.Mesh(g, [top, K.M.keyCap])); m.position.set(X(c.x), 0.4, c.y); panel.add(m); }

  // ---------- chrome dome caps on the browse and auto-loop encoders ----------
  for (const c of C) if (c.style && c.style.includes('chrome_cap')) { const o = findAt(c); if (!o) continue; const r = c.dia / 2 - 0.9, h = c.h;
    const pts = [new THREE.Vector2(r, h - 2.2)]; for (let i = 0; i <= 12; i++) { const a = i / 12 * Math.PI / 2; pts.push(new THREE.Vector2(Math.max(0.01, r * Math.cos(a)), h + 2.4 * Math.sin(a))); }
    const dome = new THREE.Mesh(new THREE.LatheGeometry(pts, 48), K.M.chrome); o.add(shadow(dome)); }

  // ---------- pad edge light ----------
  for (const c of C) if (c.type === 'performance_pad' && c.edge_light) { const lw = c.edge_light.line_mm || 0.65; const r = c.corner_r || 1.2;
    const outer = new THREE.Shape(); const w = c.w, dd = c.d; const rr = (s, w2, d2, r2) => { s.moveTo(-w2 / 2 + r2, -d2 / 2); s.lineTo(w2 / 2 - r2, -d2 / 2); s.quadraticCurveTo(w2 / 2, -d2 / 2, w2 / 2, -d2 / 2 + r2); s.lineTo(w2 / 2, d2 / 2 - r2); s.quadraticCurveTo(w2 / 2, d2 / 2, w2 / 2 - r2, d2 / 2); s.lineTo(-w2 / 2 + r2, d2 / 2); s.quadraticCurveTo(-w2 / 2, d2 / 2, -w2 / 2, d2 / 2 - r2); s.lineTo(-w2 / 2, -d2 / 2 + r2); s.quadraticCurveTo(-w2 / 2, -d2 / 2, -w2 / 2 + r2, -d2 / 2); return s; };
    rr(outer, w + 0.3, dd + 0.3, r + 0.15); const hole = new THREE.Path(); rr(hole, w - 2 * lw, dd - 2 * lw, Math.max(0.3, r - lw)); outer.holes.push(hole);
    const g = new THREE.ExtrudeGeometry(outer, { depth: (c.h || 2.5) + 0.06, bevelEnabled: false, curveSegments: 4 }); g.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(g, K.lit(c.photo_color || '#29c4d6', 1.25)); m.position.set(X(c.x), 0, c.y); panel.add(m); }

  // ---------- platters: straight cone skirt from the panel to the top disc, angled fins ----------
  for (const c of C) if (c.type === 'jog_wheel' && c.cone) { const o = findAt(c); if (!o) continue; const R = c.dia / 2, rt = c.cone.top_dia / 2, ht = c.cone.top_h, h = c.h, RT = c.top_dia / 2;
    o.traverse((ch) => { if (ch.isMesh && ch.geometry && ch.geometry.type === 'LatheGeometry') { const p = ch.geometry.parameters.points; if (p.length === 5 && Math.abs(p[0].x - R) < 0.01 && p[0].y === 0)
      ch.geometry = new THREE.LatheGeometry([[R, 0], [R - 0.15, 0.6], [rt, ht], [RT, h]].map(([r, y]) => new THREE.Vector2(r, y)), 160); } });
    const n = c.cone.fins || 30; const finMat = K.solid(c.cone.fin_color || '#7d8086', 0.38, 0.65); const L = Math.hypot(R - rt, ht) - 2.0;
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(L, 2.2, 1.5), finMat, n); const m4 = new THREE.Matrix4(); const phi = 0.5;
    for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2; const rh = new THREE.Vector3(Math.cos(a), 0, Math.sin(a)), up = new THREE.Vector3(0, 1, 0);
      const s = rh.clone().multiplyScalar(-(R - rt)).add(up.clone().multiplyScalar(ht)).normalize(); const nn = rh.clone().multiplyScalar(ht).add(up.clone().multiplyScalar(R - rt)).normalize();
      const tt = new THREE.Vector3().crossVectors(s, nn).normalize(); const s2 = s.clone().multiplyScalar(Math.cos(phi)).add(tt.clone().multiplyScalar(Math.sin(phi))); const t2 = new THREE.Vector3().crossVectors(s2, nn).normalize();
      const rm = (R + rt) / 2, hm = ht / 2; m4.makeBasis(s2, nn, t2); m4.setPosition(rh.clone().multiplyScalar(rm).add(up.clone().multiplyScalar(hm)).add(nn.clone().multiplyScalar(0.4))); im.setMatrixAt(i, m4); }
    im.castShadow = true; o.add(im); }

  // ---------- brushed streaks on the deck and top-band plates (drawn into the engine's printed top) ----------
  const topM = panel.children.find((o) => o.isMesh && o.material && o.material.map && o.material.map.image && o.material.map.image.getContext && o.geometry.type === 'ShapeGeometry');
  if (topM) { const cv = topM.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0);
    let seed = 11; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    for (const mo of B.modules || []) if (/^(deck_|band_)/.test(mo.id)) { const [a, b, c2, e] = mo.rect;
      for (let yy = b; yy < e; yy += 0.18) { const l = 20 + rnd() * 120; const x0 = a + rnd() * (c2 - a - 10); x.fillStyle = rnd() < 0.5 ? `rgba(255,255,255,${0.012 + rnd() * 0.03})` : `rgba(0,0,0,${0.03 + rnd() * 0.05})`; x.fillRect(x0, yy, Math.min(l, c2 - x0), 0.12); } }
    x.restore(); topM.material.map.needsUpdate = true; }

  // ---------- front: centred levers on the 3-position assign switches, headphone jack collar ----------
  for (const c of (d.front_panel.controls || [])) { const o = group.children.find((g) => !g.isMesh && Math.abs(g.position.x - X(c.x)) < 1e-3 && Math.abs(g.position.y - c.z) < 1e-3 && g.position.z > D / 2 - 1);
    if (!o) continue;
    if (c.position === 'centre') { const lever = o.children[0] && o.children[0].children[1]; if (lever) lever.position.z = 0; }
    if (c.style && c.style.includes('6_35') && c.protrude > 3) { const col = new THREE.Mesh(new THREE.CylinderGeometry(5.6, 5.6, c.protrude - 1.2, 32), K.solid('#2b2c2f', 0.35, 0.7));
      col.rotation.x = Math.PI / 2; col.position.set(X(c.x), c.z, D / 2 + 1.2 + (c.protrude - 1.2) / 2); group.add(shadow(col));
      const hole = new THREE.Mesh(new THREE.CircleGeometry(3.2, 24), K.M.hole); hole.position.set(X(c.x), c.z, D / 2 + c.protrude + 0.02); group.add(hole); } }

  // ---------- rear: I/O panel with legends, dividers and screws; vents ----------
  const RP = d.rear_panel; const pr = RP.prints || [];
  { const u0 = W - bm.x1, u1 = W - bm.x0, z0 = bm.z0, z1 = NOTCH_Z, S = 12; const cw = u1 - u0, ch = z1 - z0; const cv = document.createElement('canvas'); cv.width = Math.round(cw * S); cv.height = Math.round(ch * S);
    const x = cv.getContext('2d'); x.scale(S, S); x.fillStyle = '#121214'; x.fillRect(0, 0, cw, ch); const U = (u) => u - u0, Zc = (z) => z1 - z;
    const zb = (io.z || [9.5, 59.7])[0], zt = (io.z || [9.5, 59.7])[1];
    x.fillStyle = io.color || '#3a3b3f'; x.beginPath(); x.moveTo(U(tz.bottom[0]), Zc(zb)); x.lineTo(U(tz.bottom[1]), Zc(zb)); x.lineTo(U(tz.top[1]), Zc(zt)); x.lineTo(U(tz.top[0]), Zc(zt)); x.closePath(); x.fill();
    x.fillStyle = '#e6e7ea'; x.textAlign = 'center'; x.textBaseline = 'middle';
    for (const p of pr) if (p.kind === 'io_label') { x.font = font(p.text.length > 12 ? 2.2 : 2.7); x.fillText(p.text, U(p.x_rear_view), Zc(p.z)); }
    const rule = pr.find((p) => p.kind === 'io_rule'); if (rule) { x.fillStyle = '#c9cacd'; for (const u of rule.x_rear_view_list) for (let z = rule.z[0]; z < rule.z[1]; z += 1.6) x.fillRect(U(u) - 0.18, Zc(z + 0.8), 0.36, 0.8); }
    for (const c of RP.controls || []) if (c.z < NOTCH_Z && c.type === 'socket' && /xlr|combo/.test(c.style)) { x.fillStyle = '#18181a'; x.beginPath(); x.arc(U(c.x_rear_view), Zc(c.z), c.dia / 2 + 1.2, 0, 7); x.fill(); }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(cw, ch), new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.75 })); m.rotation.y = Math.PI;
    m.position.set(W / 2 - (u0 + u1) / 2, (z0 + z1) / 2, -D / 2 + RD - 0.05); group.add(m);
    const sc = pr.find((p) => p.kind === 'screws'); if (sc) for (const [u, z] of sc.points_x_rear_view_z) { const s = new THREE.Mesh(new THREE.CylinderGeometry(sc.dia / 2 * 0.55, sc.dia / 2 * 0.55, 0.5, 16), K.M.nickel); s.rotation.x = Math.PI / 2; s.position.set(W / 2 - u, z, -D / 2 + RD - 0.25); group.add(s); } }
  const vent = pr.find((p) => p.kind === 'vents');
  if (vent) { const [a, z0, b, z1] = vent.rect_xz_rear_view; const n = vent.slots || 17; const pitch = (b - a) / n; const sw = vent.slot_w_mm || 2.4;
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(sw, z1 - z0, 0.4), K.M.hole, n); const m4 = new THREE.Matrix4();
    for (let i = 0; i < n; i++) { m4.makeTranslation(W / 2 - (a + (i + 0.5) * pitch), (z0 + z1) / 2, -D / 2 - 0.12); im.setMatrixAt(i, m4); } group.add(im); }
}

// The build shim sets window.__EXTEND__ after main.js has already checked it (imports run first), so the hook would
// never be called. Registering here, while this module is evaluated before main.js, makes it run.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
