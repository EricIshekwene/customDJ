// Shapes the engine does not draw yet for the 4-deck standalone unit with a tilting 10.1 in screen. Everything is read
// from dossier.json; nothing here is traced from a maker file.
// - the upper shell with the screen well (a pocket open at the rear, floor 19 mm below the top face) in place of the
//   engine's plain box, and the printed top re-cut round the well
// - the hinged screen housing (tilt from body.measured.screen_tilt_deg, or ?screen=<deg> in the URL), its hinge blocks
//   and wire kickstand; the engine's own flat display is moved onto the housing
// - the lower base box with its end wings and slanted vents, the grooves round the four tall feet
// - the rear: I/O panel with chamfered ends and legends, vent slots and the POWER legend on the shell
// - pad light bars, jog side (collar, turbine fins, plate edge), browse lit band, thin-framed CUE / PLAY legends, brushed streaks on the deck plates, dark screws, USB dust flaps,
//   a centred lever on 3-position switches
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const B = d.body; const meas = B.measured || {}; const C = d.top_panel.controls; const byId = (id) => C.find((c) => c.id === id);
  const E = B.engine || {}; const bodyHex = E.body_color || '#161617'; const bodyMat = K.solid(bodyHex, E.body_roughness ?? 0.65, 0.05);
  const val = (v) => (v && typeof v === 'object' && 'v' in v ? v.v : v);
  const shadow = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const canvasTex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const findAt = (c) => panel.children.find((o) => Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);
  const font = (px, w = 600) => `${w} ${px}px Helvetica, Arial, sans-serif`;
  const r = val((B.silhouette_top || {}).corner_radius_mm) || 5;
  const well = meas.screen_well; const floorZ = well.floor_z;

  // outline of the top face in plan (x, y), with the well cut from the rear edge
  const outline = (notch) => { const p = []; const arc = (cx, cy, a0) => { for (let i = 0; i <= 6; i++) { const a = a0 + i / 6 * Math.PI / 2; p.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); } };
    if (notch) p.push([well.x0, 0], [well.x0, well.y1], [well.x1, well.y1], [well.x1, 0]);
    arc(W - r, r, -Math.PI / 2); arc(W - r, D - r, 0); arc(r, D - r, Math.PI / 2); arc(r, r, Math.PI); return p; };
  const plan = (pts, z0, z1, mat) => { const sh = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(X(x), -Z(y))));
    const geo = new THREE.ExtrudeGeometry(sh, { depth: z1 - z0, bevelEnabled: false, curveSegments: 4 }); geo.rotateX(-Math.PI / 2);
    const m = shadow(new THREE.Mesh(geo, mat)); m.position.y = z0; group.add(m); return m; };

  // ---------- upper shell with the screen well ----------
  const engBody = group.children.find((o) => o.isMesh && o.geometry && /Box/.test(o.geometry.type) && Math.abs(o.position.y - (FOOT + (TOP - FOOT) / 2)) < 0.05);
  if (engBody) engBody.visible = false;
  plan(outline(false), FOOT, floorZ, bodyMat);
  plan(outline(true), floorZ - 0.01, TOP - 0.02, bodyMat);
  { const g = new THREE.PlaneGeometry(well.x1 - well.x0, well.y1 - well.y0); g.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g, K.solid('#0c0c0d', 0.8)); m.receiveShadow = true;
    m.position.set(X((well.x0 + well.x1) / 2), floorZ + 0.02, Z((well.y0 + well.y1) / 2)); group.add(m); }
  // re-cut the engine's printed top round the well (same UV mapping as the engine: u = sx / W + 0.5, v = sy / D + 0.5)
  const top = panel.children.find((o) => o.isMesh && o.material && o.material.map && o.material.map.image && o.material.map.image.getContext && o.geometry.type === 'ShapeGeometry');
  if (top) { const sh = new THREE.Shape(outline(true).map(([x, y]) => new THREE.Vector2(X(x), D / 2 - y))); const g = new THREE.ShapeGeometry(sh, 8);
    const uv = g.attributes.uv, ps = g.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, ps.getX(i) / W + 0.5, ps.getY(i) / D + 0.5);
    g.rotateX(-Math.PI / 2); top.geometry.dispose(); top.geometry = g; }

  // ---------- lower base box, end wings with slanted vents, foot grooves ----------
  const bm = meas.base_mm; const baseMat = K.solid('#141415', 0.75, 0.05);
  { const m = bm.main; const geo = new THREE.BoxGeometry(m.x1 - m.x0, bm.z1 - bm.z0 + 0.3, m.y1 - m.y0); const b = shadow(new THREE.Mesh(geo, baseMat));
    b.position.set(X((m.x0 + m.x1) / 2), (bm.z0 + bm.z1 + 0.3) / 2, Z((m.y0 + m.y1) / 2)); group.add(b); }
  const wg = bm.wings; const slope = wg.slope_mm;
  for (const s of [-1, 1]) { const xo = s < 0 ? wg.x_out : W - wg.x_out, xi = s < 0 ? bm.main.x0 : bm.main.x1; const wdt = Math.abs(xi - xo);
    const sh = new THREE.Shape([new THREE.Vector2(wg.y0 + slope, bm.z0), new THREE.Vector2(wg.y1 - slope, bm.z0), new THREE.Vector2(wg.y1, bm.z1 + 0.3), new THREE.Vector2(wg.y0, bm.z1 + 0.3)].map((v) => new THREE.Vector2(Z(v.x), v.y)));
    const geo = new THREE.ExtrudeGeometry(sh, { depth: wdt + 1, bevelEnabled: false }); geo.rotateY(-Math.PI / 2); // shape x -> -z ... fix below
    // after rotateY(-90): (sx, sy, sz) -> (-sz, sy, sx): shape x (= world z) stays world z, extrusion runs along -x
    const m = shadow(new THREE.Mesh(geo, baseMat)); m.position.x = s < 0 ? X(xi) + 0.5 : X(xo); group.add(m);
    // vents on the outer face: slanted slots
    const v = wg.vents; const n = Math.round((v.y1 - v.y0) / v.pitch_mm) + 1; const hz = v.z1 - v.z0; const sl = hz * Math.tan((v.slant_deg || 45) * Math.PI / 180);
    for (let i = 0; i < n; i++) { const y0 = v.y0 + i * v.pitch_mm; if (y0 + 6 > v.y1 + 6) break;
      const ps = new THREE.Shape([new THREE.Vector2(y0, v.z0), new THREE.Vector2(y0 + 5.5, v.z0), new THREE.Vector2(y0 + 5.5 - sl * 0.55, v.z1), new THREE.Vector2(y0 - sl * 0.55, v.z1)].map((q) => new THREE.Vector2(Z(q.x), q.y)));
      const g2 = new THREE.ShapeGeometry(ps); const vm = new THREE.Mesh(g2, K.M.hole); vm.rotation.y = s < 0 ? -Math.PI / 2 : Math.PI / 2;
      // ShapeGeometry lies in xy; turned about y, shape x becomes -z (left face) or +z (right face)
      if (s > 0) vm.scale.x = -1;
      vm.position.x = s < 0 ? X(xo) - 0.56 : X(xo) + 0.06; /* the left wing's outer face sits at X(xo) - 0.5 */ group.add(vm); } }
  const F = B.feet; const grooveZ = F.groove_z_mm || 28; const fr = val(F.diameter_mm) / 2;
  for (const f of F.centres_mm) { const g = new THREE.Mesh(new THREE.CylinderGeometry(fr + 0.15, fr + 0.15, 0.9, 48, 1, true), K.solid('#060607', 0.9)); g.position.set(X(f.x), grooveZ, Z(f.y)); group.add(g);
    const tier = new THREE.Mesh(new THREE.CylinderGeometry(fr - 0.8, fr - 0.8, FOOT - grooveZ - 0.5, 48), K.solid('#1c1c1e', 0.6, 0.15)); tier.position.set(X(f.x), grooveZ + 0.45 + (FOOT - grooveZ - 0.5) / 2, Z(f.y)); group.add(shadow(tier)); }
  // the engine's feet are the lower tier; make them a dark satin instead of rubber
  for (const o of group.children) if (o.isMesh && o.geometry && o.geometry.type === 'CylinderGeometry' && Math.abs(o.geometry.parameters.radiusTop - fr) < 0.01) { o.material = K.solid('#19191a', 0.55, 0.15); o.scale.y = grooveZ / (FOOT + 0.3); o.position.y = grooveZ / 2 - 0.3 * o.scale.y; }

  // ---------- screen: hinged housing, glass, hinge blocks, kickstand ----------
  const scr = byId('screen.touchscreen'); const hz = scr.housing, hi = scr.hinge;
  const q = (typeof location !== 'undefined') ? new URLSearchParams(location.search) : null;
  const tilt = (q && q.has('screen') ? parseFloat(q.get('screen')) : val(meas.screen_tilt_deg) || hi.tilt_deg || 30) * Math.PI / 180;
  const hg = new THREE.Group(); hg.position.set(X((hz.x0 + hz.x1) / 2), hi.z_above_top || 0, hi.y); hg.rotation.x = tilt; panel.add(hg);
  { const hw = hz.x1 - hz.x0, hd = hz.y1 - hz.y0, t = hz.thickness_mm, bev = 1.2, rr = 6; const s = new THREE.Shape(); const x0 = -hw / 2 + bev, x1 = hw / 2 - bev, y0 = hz.y0 - hi.y + bev, y1 = hz.y1 - hi.y - bev, rc = rr - bev;
    s.moveTo(x0 + rc, y0); s.lineTo(x1 - rc, y0); s.quadraticCurveTo(x1, y0, x1, y0 + rc); s.lineTo(x1, y1 - rc); s.quadraticCurveTo(x1, y1, x1 - rc, y1); s.lineTo(x0 + rc, y1); s.quadraticCurveTo(x0, y1, x0, y1 - rc); s.lineTo(x0, y0 + rc); s.quadraticCurveTo(x0, y0, x0 + rc, y0);
    const geo = new THREE.ExtrudeGeometry(s, { depth: t - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 3, curveSegments: 6 }); geo.rotateX(Math.PI / 2); // extrusion runs down (-y), shape y -> +z
    const m = shadow(new THREE.Mesh(geo, K.solid(hz.color || '#121213', 0.85, 0.0))); m.position.y = -bev; hg.add(m); }
  const disp = findAt(scr); if (disp) { panel.remove(disp); disp.position.set(0, 0.05, scr.y - hi.y); hg.add(disp); }
  // a thin dark bezel line round the glass so the glass edge reads
  const back = (s) => ({ h: -hz.thickness_mm * Math.cos(tilt) + s * Math.sin(tilt), y: hi.y - hz.thickness_mm * Math.sin(tilt) - s * Math.cos(tilt) }); // a point on the housing back, s mm behind the hinge
  const metal = K.solid('#0e0e0f', 0.45, 0.4);
  const rod = (a, b, rad = 1.6) => { const va = new THREE.Vector3(...a), vb = new THREE.Vector3(...b); const len = va.distanceTo(vb); const m = new THREE.Mesh(new THREE.CylinderGeometry(rad, rad, len, 12), metal);
    m.position.copy(va.clone().add(vb).multiplyScalar(0.5)); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), vb.clone().sub(va).normalize()); panel.add(shadow(m)); };
  const sr = d.rear_panel.screen_rear || {};
  for (const [a, b] of (sr.hinge_blocks_x || [])) { const m = shadow(new THREE.Mesh(new THREE.BoxGeometry(b - a, 17.0, 14.0), K.solid('#1a1a1b', 0.6))); m.position.set(X((a + b) / 2), floorZ - TOP + 8.5 + 0.1, hi.y + 6); panel.add(m); }
  if (tilt > 0.09 && sr.kickstand_x) { const [ka, kb] = sr.kickstand_x; const p = back(55); const foot = { h: floorZ - TOP + 1.6, y: Math.max(well.y0 + 8, p.y - 34) };
    rod([X(ka), p.h, p.y], [X(kb), p.h, p.y]); rod([X(ka), p.h, p.y], [X(ka), foot.h, foot.y]); rod([X(kb), p.h, p.y], [X(kb), foot.h, foot.y]); rod([X(ka), foot.h, foot.y], [X(kb), foot.h, foot.y]); }

  // ---------- rear: I/O panel, shell legends, vents ----------
  const R = d.rear_panel; const rp = group.children.find((o) => o.isMesh && o.geometry && o.geometry.type === 'PlaneGeometry' && Math.abs(o.position.z + D / 2 + 0.06) < 0.02);
  if (rp) rp.visible = false; // the engine's rear print would float over the well; the rear is drawn here instead
  const io = R.io_panel; const S = 10;
  { const [u0, u1] = io.x_rear_view, z0 = Math.max(io.z[0], bm.z0), z1 = io.z[1], ch = io.chamfer_mm || 9, zb = FOOT; const cw = u1 - u0, chh = z1 - z0;
    const cv = document.createElement('canvas'); cv.width = Math.round(cw * S); cv.height = Math.round(chh * S); const x = cv.getContext('2d'); x.scale(S, S);
    x.fillStyle = io.color || '#2a2a2c'; x.fillRect(0, 0, cw, chh); const U = (u) => u - u0, Zc = (z) => z1 - z;
    const txt = (s, u, z, size, col = '#e6e7ea') => { x.fillStyle = col; x.font = font(size); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(s, U(u), Zc(z)); };
    for (const p of R.prints) {
      if (p.kind === 'label_groups') for (const g of p.groups) txt(g.text, g.x_rear_view, g.z ?? p.z, g.size || p.size || 2.7);
      else if (p.kind === 'printed_lines') { x.fillStyle = '#e6e7ea'; for (const u of p.x_rear_view) for (let z = p.z[0]; z < p.z[1]; z += 1.6) x.fillRect(U(u) - 0.25, Zc(z + 0.8), 0.5, 0.8); }
      else if (p.kind === 'printed_text' && Array.isArray(p.text) && p.z < 20) p.text.forEach((t, i) => txt(t, p.x_rear_view, p.z - i * 3.9, 2.9)); }
    // shape: rectangle with chamfers at the top corners, from the shell's lower edge (z 39.5) up to z 50
    const pts = [[u0, z0], [u1, z0], [u1, zb], [u1 - ch, z1], [u0 + ch, z1], [u0, zb]];
    const sh = new THREE.Shape(pts.map(([u, z]) => new THREE.Vector2(u - W / 2, z))); const g = new THREE.ShapeGeometry(sh); const uv = g.attributes.uv, ps = g.attributes.position;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, (ps.getX(i) + W / 2 - u0) / cw, (ps.getY(i) - z0) / chh);
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.8 })); m.rotation.y = Math.PI; m.position.z = -D / 2 - 0.07; m.receiveShadow = true; group.add(m); }
  { const p = R.prints.find((q2) => q2.kind === 'printed_text' && q2.text === 'POWER'); if (p) { const cv = document.createElement('canvas'); cv.width = 200; cv.height = 50; const x = cv.getContext('2d');
      x.fillStyle = bodyHex; x.fillRect(0, 0, 200, 50); x.fillStyle = '#e6e7ea'; x.font = font(30); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('POWER', 100, 26);
      const m = new THREE.Mesh(new THREE.PlaneGeometry(20, 5), new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.8 })); m.rotation.y = Math.PI; m.position.set(W / 2 - p.x_rear_view, p.z, -D / 2 - 0.05); group.add(m); } }
  { const p = R.prints.find((q2) => q2.kind === 'printed_pattern' && q2.rect_xz_rear_view); if (p) { const [a, z0, b, z1] = p.rect_xz_rear_view; const rows = p.rows || 3, n = p.cols || 19; const [sw, sh] = p.slot_mm || [2.6, 5];
      const geo = new THREE.CapsuleGeometry(sw / 2, sh - sw, 3, 8); const im = new THREE.InstancedMesh(geo, K.M.hole, rows * n); const m4 = new THREE.Matrix4(); let k = 0;
      for (let rr = 0; rr < rows; rr++) for (let i = 0; i < n; i++) { m4.makeTranslation(W / 2 - (a + sw / 2 + i * (b - a - sw) / (n - 1)), z0 + sh / 2 + rr * (z1 - z0 - sh) / (rows - 1), -D / 2 - 0.2); m4.scale(new THREE.Vector3(1, 1, 0.12)); im.setMatrixAt(k++, m4); }
      group.add(im); } }

  // ---------- dark screws (top, front, rear) ----------
  const screwMat = K.solid('#1b1b1c', 0.4, 0.5); const hexMat = K.solid('#050506', 0.8);
  const screwTop = (x, y, dia) => { const s = new THREE.Mesh(new THREE.CylinderGeometry(dia / 2, dia / 2, 0.5, 20), screwMat); s.position.set(X(x), 0.25, y); panel.add(s);
    const h = new THREE.Mesh(new THREE.CylinderGeometry(dia * 0.22, dia * 0.22, 0.52, 6), hexMat); h.position.set(X(x), 0.27, y); panel.add(h); };
  for (const p of d.top_panel.panels_and_prints) if (p.kind === 'screws') for (const [x, y] of p.screws_dark) screwTop(x, y, Math.min(p.dia_mm || 3.6, 4.2));
  const plate = d.top_panel.panels_and_prints.find((p) => p.kind === 'screws' && p.dia_mm > 5); // crossfader plate hex screws are bigger
  if (plate) for (const [x, y] of plate.screws_dark) { const s = new THREE.Mesh(new THREE.CylinderGeometry(3.1, 3.1, 0.6, 6), screwMat); s.position.set(X(x), 0.3, y); panel.add(s); }
  const faceScrew = (wx, z, wz, ry) => { const s = new THREE.Mesh(new THREE.CylinderGeometry(1.9, 1.9, 0.4, 20), screwMat); s.rotation.x = Math.PI / 2; s.position.set(wx, z, wz); group.add(s); };
  for (const p of d.front_panel.prints) if (p.kind === 'screws') for (const x of p.x_list) faceScrew(X(x), p.z, D / 2 + 0.15);
  for (const p of R.prints) if (p.kind === 'screws') for (const [u, z] of p.x_rear_view_list) faceScrew(W / 2 - u, z, -D / 2 - 0.2);

  // ---------- FX OLED bands: black glass, not the engine's glossy lens (it mirrors the sky in a straight top view) ----------
  for (const c of C) if (c.type === 'display' && /fx\d_display$/.test(c.id)) { const o = findAt(c); if (o) for (const ch of o.children) if (ch.isMesh && ch.geometry.type !== 'PlaneGeometry') ch.material = K.solid('#060607', 0.5, 0.0); }

  // ---------- pad light bars, USB dust flaps, 3-position switches ----------
  for (const c of C) if (c.type === 'performance_pad' && c.light_bar) { const lb = c.light_bar;
    const m = new THREE.Mesh(new THREE.BoxGeometry(lb.w, 0.25, lb.d), K.lit(c.photo_color || '#ffffff', 1.5)); m.position.set(X(c.x), (c.h || 3.5) + 0.06, c.y + lb.dy); panel.add(m); }
  for (const c of C) if (c.dust_cover) { const dc = c.dust_cover; const m = shadow(new THREE.Mesh(new THREE.BoxGeometry(dc.w, 1.4, dc.d), K.solid(dc.color || '#141415', 0.85))); m.position.set(X(c.x), 0.7, c.y - 1.0); panel.add(m);
    const tab = shadow(new THREE.Mesh(new THREE.BoxGeometry(dc.w * 0.45, 1.6, 2.6), K.solid(dc.color || '#141415', 0.85))); tab.position.set(X(c.x), 0.8, c.y + dc.d / 2 - 0.2); panel.add(tab); }
  for (const c of C) if (c.type === 'switch' && c.position === 'centre') { const o = findAt(c); const lever = o && o.children[1]; if (lever) lever.position.z = 0; }

  // ---------- jog side: dark collar, flared cone of angled turbine fins, touch plate with a bright metal edge ----------
  const latheM = (pts, mat, seg = 120) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([rr0, y]) => new THREE.Vector2(rr0, y)), seg), mat);
  for (const c of C) if (c.type === 'jog_wheel' && c.side_profile) { const sp = c.side_profile; const h = c.h || 16; const o = findAt(c); if (!o) continue;
    for (const ch of o.children) if (ch.isMesh && ch.geometry && ch.geometry.type === 'LatheGeometry' && ch.material !== K.M.hole) ch.visible = false; // the engine's plain rim wall
    const Rc = sp.collar_dia / 2, Rb = sp.fin_base_dia / 2, Rt = sp.fin_top_dia / 2, Rp = sp.top_plate_dia / 2, tp = sp.top_plate_t, chh = sp.collar_h;
    const dark = K.solid('#0b0b0c', 0.5, 0.2);
    o.add(shadow(latheM([[Rc - 6, 0], [Rc, 0], [Rc, chh], [Rb - 2.5, chh + 0.3]], dark)));
    o.add(shadow(latheM([[Rb - 2.5, chh], [Rt - 2.5, h - tp], [0, h - tp]], dark)));
    // the finned cone as one sawtooth surface: each fin face runs from proud to recessed, then a step back out; the teeth twist with height
    const n = sp.fins || 24, y0 = chh, y1 = h - tp, dep = 3.0, tw = 0.09, pos = []; const Rr = (y) => Rb + (Rt - Rb) * (y - y0) / (y1 - y0);
    const P = (an, rad, y) => [rad * Math.cos(an), y, rad * Math.sin(an)]; const quad = (a, b, c2, d2) => pos.push(...a, ...b, ...c2, ...a, ...c2, ...d2);
    for (let i = 0; i < n; i++) { const a0 = i / n * Math.PI * 2, a1 = (i + 1) / n * Math.PI * 2;
      const A = P(a0, Rr(y0), y0), Bi = P(a1, Rr(y0) - dep, y0), Ci = P(a1 + tw, Rr(y1) - dep, y1), Dd = P(a0 + tw, Rr(y1), y1);
      quad(A, Bi, Ci, Dd); quad(Bi, P(a1, Rr(y0), y0), P(a1 + tw, Rr(y1), y1), Ci); }
    const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); sg.computeVertexNormals();
    const fins = new THREE.Mesh(sg, new THREE.MeshStandardMaterial({ color: sp.fin_color || '#3b3c40', roughness: 0.36, metalness: 0.55, side: THREE.DoubleSide, flatShading: true }));
    fins.castShadow = true; fins.receiveShadow = true; o.add(fins);
    const plate = new THREE.Mesh(new THREE.CylinderGeometry(Rp, Rp, tp, 160, 1, true), K.solid(sp.edge_color || '#a7aab0', 0.3, 0.85)); plate.position.y = h - tp / 2; o.add(plate);
    const lip = new THREE.Mesh(new THREE.RingGeometry(Rp - 0.6, Rp, 160), K.solid(sp.edge_color || '#a7aab0', 0.3, 0.85)); lip.rotation.x = -Math.PI / 2; lip.position.y = h + 0.05; o.add(lip); }

  // ---------- browse knob: the wide white lit band round its base ----------
  for (const c of C) if (c.lit_band) { const o = findAt(c); if (!o) continue; const lb = c.lit_band;
    const ri = lb.inner_dia / 2, ro = lb.outer_dia / 2; o.add(latheM([[ro, 0], [ro, 1.2], [ro - 1.0, 2.6], [ri, 2.6]], K.lit(c.light || '#ffffff', 1.3), 96)); }

  // ---------- CUE and PLAY keys: thin lit frame, small legend (the engine draws a heavy frame and a large icon) ----------
  for (const c of C) if (/\.(cue|play_pause)$/.test(c.id) && c.w && /^framed/.test(c.style || '')) { const o = findAt(c); if (!o) continue;
    const mesh = o.children.find((ch) => ch.isMesh && Array.isArray(ch.material)); if (!mesh) continue; const face = mesh.material[2];
    const pm = 24, w = c.w, dd = c.d, cv = document.createElement('canvas'); cv.width = Math.round(w * pm); cv.height = Math.round(dd * pm); const x = cv.getContext('2d'); x.scale(pm, pm);
    const col = c.light || '#f2f2f4'; x.fillStyle = '#121214'; x.fillRect(0, 0, w, dd);
    x.strokeStyle = col; x.lineWidth = 0.5; const ins = 1.3, rr = 0.8; x.beginPath(); x.roundRect(ins, ins, w - 2 * ins, dd - 2 * ins, rr); x.stroke();
    x.fillStyle = col;
    if (c.cap_icon === 'play_pause') { const cx = w / 2, cy = dd / 2, s = 3.6; x.beginPath(); x.moveTo(cx - 5.6, cy - s / 2); x.lineTo(cx - 5.6 + s * 0.9, cy); x.lineTo(cx - 5.6, cy + s / 2); x.closePath(); x.fill();
      x.lineWidth = 0.55; x.strokeStyle = col; x.beginPath(); x.moveTo(cx - 0.2, cy + s / 2); x.lineTo(cx + 1.2, cy - s / 2); x.stroke(); x.fillRect(cx + 2.4, cy - s / 2, 0.75, s); x.fillRect(cx + 4.0, cy - s / 2, 0.75, s); }
    else if (c.cap_text) { x.font = font(3.3, 500); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(c.cap_text, w / 2, dd / 2 + 0.1); }
    const t = canvasTex(cv); const nf = face.clone(); nf.map = t; nf.emissiveMap = t; nf.emissiveIntensity = 0.75; nf.needsUpdate = true; const mats = mesh.material.slice(); mats[2] = nf; mesh.material = mats; }

  // ---------- brushed streaks on the deck plates (drawn into the engine's printed top) ----------
  if (top) { const cv = top.material.map.image; const x = cv.getContext('2d'); const Sx = cv.width / W; x.save(); x.setTransform(Sx, 0, 0, Sx, 0, 0);
    let seed = 7; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    for (const mo of B.modules) if (/^deck_/.test(mo.id)) { const [a, b, c2, e] = mo.rect;
      for (let yy = b; yy < e; yy += 0.16) { const l = 30 + rnd() * 140; const x0 = a + rnd() * (c2 - a - 10); x.fillStyle = rnd() < 0.5 ? `rgba(255,255,255,${0.015 + rnd() * 0.035})` : `rgba(0,0,0,${0.04 + rnd() * 0.06})`; x.fillRect(x0, yy, Math.min(l, c2 - x0), 0.11); } }
    x.restore(); top.material.map.needsUpdate = true; }

  // ---------- rear: a dark 1/4 in hole in each combo centre; the ground post as dull metal instead of mirror chrome ----------
  { const dull = K.solid('#6a6c71', 0.4, 0.7); const todo = [];
    group.traverse((o) => { if (!o.isMesh || !o.geometry || o.geometry.type !== 'CylinderGeometry') return; const pr = o.geometry.parameters;
      if (o.material === K.M.nickel && Math.abs(pr.radiusTop - 3.2) < 1e-3 && Math.abs(pr.height - 0.5) < 1e-3) todo.push(o);
      if (o.material === K.M.chrome && (Math.abs(pr.radiusTop - 3.25) < 1e-3 || Math.abs(pr.radiusTop - 1.6) < 1e-3)) o.material = dull; });
    for (const o of todo) { const hole = new THREE.Mesh(new THREE.CylinderGeometry(2.1, 2.1, 0.2, 24), K.M.hole); hole.position.y = 0.2; o.add(hole); } }
}

if (typeof window !== 'undefined') window.__EXTEND__ = extend;
