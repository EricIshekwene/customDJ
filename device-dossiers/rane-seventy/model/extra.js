// Device-specific geometry the shared engine cannot draw yet (see REPORT.md, "3D model"). Adapted from the
// rane-seventy-two-mkii worker's extra.js (copied, not imported):
//  1. the two U-shaped front bumper handles (round bar, centre line 17 mm in front of the face);
//  2. black Phillips screws on the top plate, the FX plate, the front face and the end panels (engine screws are nickel);
//  3. the raised black Lock FX housings with chamfered wells, their lit bar and ON dot, and a block-shaped paddle
//     (black body, satin silver top, green lens) in place of the engine's thin lever;
//  4. the raised edge of the separate FX plate (the plate itself stays printed so its legends show);
//  5. three pressed grooves front and rear on each steel end panel;
//  6. the double steel top plate edge (two sheets, 2.76 mm).
// All sizes come from dossier.json (top_panel.screw_positions, panels_and_prints fx_plate, controls deck*.lock_fx,
// front_panel.handles / screw_positions, left/right_panel prints and screw_positions).
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);
  const shade = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const T = dossier.top_panel; const ctrl = (id) => T.controls.find((c) => c.id === id);
  const barMat = std({ color: 0x141517, roughness: 0.55, metalness: 0.35 });
  const housingMat = std({ color: 0x0d0e10, roughness: 0.38, metalness: 0.2 });
  const wellMat = std({ color: 0x050506, roughness: 0.9, side: THREE.DoubleSide });
  const rr = (s, w, d, r) => { s.moveTo(-w / 2 + r, -d / 2); s.lineTo(w / 2 - r, -d / 2); s.quadraticCurveTo(w / 2, -d / 2, w / 2, -d / 2 + r); s.lineTo(w / 2, d / 2 - r); s.quadraticCurveTo(w / 2, d / 2, w / 2 - r, d / 2); s.lineTo(-w / 2 + r, d / 2); s.quadraticCurveTo(-w / 2, d / 2, -w / 2, d / 2 - r); s.lineTo(-w / 2, -d / 2 + r); s.quadraticCurveTo(-w / 2, -d / 2, -w / 2 + r, -d / 2); };
  const ringGeo = (w, d, r, wi, di, ri, h) => { const s = new THREE.Shape(); rr(s, w, d, r); const hole = new THREE.Path(); rr(hole, wi, di, ri); s.holes.push(hole);
    const g = new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); return g; };
  const rbox = (w, h, d, mat, r) => { const s = new THREE.Shape(); rr(s, w, d, r); const g = new THREE.ExtrudeGeometry(s, { depth: h - 0.4, bevelEnabled: true, bevelThickness: 0.2, bevelSize: 0.2, bevelSegments: 2 }); g.rotateX(-Math.PI / 2); g.translate(0, 0.2, 0); return new THREE.Mesh(g, mat); };

  // ---------------- 1. front bumper handles ----------------
  const H = dossier.front_panel.handles; const proj = val(H.projection_mm, 17); const rBar = 3.0;
  for (const hx of H.x) {
    const z0 = H.z0 + rBar, z1 = H.z1 - rBar, rc = 4.5; const p = new THREE.CurvePath();
    const v = (dz, zz) => new THREE.Vector3(0, zz, dz);
    p.add(new THREE.LineCurve3(v(-2, z1), v(proj - rc, z1))); p.add(new THREE.QuadraticBezierCurve3(v(proj - rc, z1), v(proj, z1), v(proj, z1 - rc)));
    p.add(new THREE.LineCurve3(v(proj, z1 - rc), v(proj, z0 + rc))); p.add(new THREE.QuadraticBezierCurve3(v(proj, z0 + rc), v(proj, z0), v(proj - rc, z0)));
    p.add(new THREE.LineCurve3(v(proj - rc, z0), v(-2, z0)));
    const m = new THREE.Mesh(new THREE.TubeGeometry(p, 96, rBar, 20, false), barMat); m.position.set(X(hx), 0, D / 2); group.add(shade(m));
    for (const zz of [z0, z1]) { const f = new THREE.Mesh(new THREE.CylinderGeometry(rBar + 1.6, rBar + 1.6, 1.2, 24), barMat); f.rotation.x = Math.PI / 2; f.position.set(X(hx), zz, D / 2 + 0.6); group.add(shade(f)); }
  }

  // ---------------- 2. black screws ----------------
  const screwMat = std({ color: 0x18191b, roughness: 0.4, metalness: 0.6 });
  const slotMat = std({ color: 0x040405, roughness: 0.9 });
  const screw = (dia = 5.2) => { const g = new THREE.Group(); const head = new THREE.Mesh(new THREE.CylinderGeometry(dia / 2 - 0.3, dia / 2, 0.9, 24), screwMat); head.position.y = 0.45; g.add(head);
    for (const a of [0, Math.PI / 2]) { const s = new THREE.Mesh(new THREE.BoxGeometry(dia * 0.62, 0.2, 0.55), slotMat); s.rotation.y = a; s.position.y = 0.92; g.add(s); } return g; };
  const fxp = T.panels_and_prints.find((p) => p.id === 'fx_plate'); const fxH = fxp ? val(fxp.height_mm, 1.2) : 0;
  for (const [x, y] of val(T.screw_positions, [])) { const s = screw(); s.position.set(X(x), 0.02, y); panel.add(shade(s)); }
  for (const [x, y] of (fxp ? fxp.screw_positions || [] : [])) { const s = screw(); s.position.set(X(x), 0.02, y); panel.add(shade(s)); }
  for (const [x, z] of val(dossier.front_panel.screw_positions, [])) { const s = screw(5.6); s.rotation.x = Math.PI / 2; s.position.set(X(x), z, D / 2 + 0.05); group.add(shade(s)); }
  for (const [pnl, sx] of [[dossier.left_panel, -1], [dossier.right_panel, 1]]) for (const [y, z] of val(pnl.screw_positions, [])) {
    const s = screw(4.6); s.rotation.z = -sx * Math.PI / 2; s.position.set(sx * (W / 2 + 0.05), z, Z(y)); group.add(shade(s)); }

  // ---------------- 3. Lock FX housings and block paddles ----------------
  const silver = std({ color: 0xd9dcdf, roughness: 0.32, metalness: 0.75 });
  const paddleBody = std({ color: 0x141416, roughness: 0.5, metalness: 0.1 });
  const litMat = (col, k) => (K.lit ? K.lit(col, k) : std({ color: col, emissive: col }));
  for (const id of ['deck1.lock_fx', 'deck2.lock_fx']) {
    const c = ctrl(id); if (!c) continue; const hs = c.housing || {}; const hw = hs.w || 33.8, hd = hs.d || 33.8; const [fw, fd] = hs.well || [25.2, 25.2]; const raise = 2.2;
    const hm = new THREE.Mesh(ringGeo(hw, hd, 2.0, fw + 3.0, fd + 3.0, 1.6, raise), housingMat); hm.position.set(X(c.x), 0, c.y); panel.add(shade(hm));
    // inner ring line (31.65 mm) printed on the housing top
    const il = new THREE.Mesh(ringGeo((hs.inner_ring || 31.65) + 0.3, (hs.inner_ring || 31.65) + 0.3, 1.8, hs.inner_ring || 31.65, hs.inner_ring || 31.65, 1.7, 0.02), std({ color: 0x2a2c30, roughness: 0.6 }));
    il.position.set(X(c.x), raise + 0.005, c.y); panel.add(il);
    const ch = new THREE.Mesh(new THREE.CylinderGeometry(Math.SQRT1_2 * (fw + 3.0), Math.SQRT1_2 * fw, raise, 4, 1, true), wellMat); ch.rotation.y = Math.PI / 4; ch.position.set(X(c.x), raise / 2, c.y); panel.add(ch);
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(fw, fd), wellMat); fl.rotation.x = -Math.PI / 2; fl.position.set(X(c.x), 0.06, c.y); panel.add(fl);
    const lit = litMat(c.light || '#59f86c', 1.2);
    if (hs.led_bar) { const b = new THREE.Mesh(new THREE.BoxGeometry(hs.led_bar.w, 0.25, hs.led_bar.d), lit); b.position.set(X(hs.led_bar.x), 0.15, hs.led_bar.y); panel.add(b); }
    if (hs.led_dot) { const dt = new THREE.Mesh(new THREE.CylinderGeometry(hs.led_dot.w / 2, hs.led_dot.w / 2, 0.25, 16), lit); dt.position.set(X(hs.led_dot.x), 0.15, hs.led_dot.y); panel.add(dt); }
    // replace the engine's thin lever with a block paddle
    panel.children.forEach((o) => { if (o !== hm && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01 && o.isGroup) o.visible = false; });
    const h = c.h || 11; const g = new THREE.Group();
    const body = rbox(c.w - 1.4, h - 2.6, c.d - 1.6, paddleBody, 1.0); g.add(body);
    const top = rbox(c.w, 2.6, c.d, silver, 1.4); top.position.y = h - 2.6; g.add(top);
    const lens = new THREE.Mesh(new THREE.BoxGeometry((c.cap && c.cap.lens && c.cap.lens.w) || 15.3, 0.3, (c.cap && c.cap.lens && c.cap.lens.d) || 1.5), litMat(c.light || '#59f86c', 1.4)); lens.position.y = h + 0.12; g.add(lens);
    g.position.set(X(c.x), 0, c.y); panel.add(shade(g));
  }

  // ---------------- 3b. FX joystick: round base, thin lever, rounded top (engine joystick base is too wide) ----------------
  const js = ctrl('fx.beat');
  if (js) {
    panel.children.forEach((o) => { if (o.isGroup && Math.abs(o.position.x - X(js.x)) < 0.01 && Math.abs(o.position.z - js.y) < 0.01) o.visible = false; });
    const jm = std({ color: 0x111113, roughness: 0.35, metalness: 0.15 }); const r = js.dia / 2, h = js.h || 11; const g = new THREE.Group();
    g.add(new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [r, 0], [r, 0.8], [r - 1.2, 2.2], [0, 2.6]].map(([a, b]) => new THREE.Vector2(a, b)), 48), jm));
    const lev = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 2.1, h - 4.5, 24), jm); lev.position.y = 2.2 + (h - 4.5) / 2; g.add(lev);
    const tp = new THREE.Mesh(new THREE.SphereGeometry(2.6, 24, 16), jm); tp.scale.set(1, 0.9, 1); tp.position.y = h - 2.4; g.add(tp);
    g.position.set(X(js.x), 0, js.y); panel.add(shade(g));
  }

  // ---------------- 4. raised edge of the FX plate ----------------
  if (fxp && fxH > 0) { const [x0, y0, x1, y1] = fxp.rect; const w = x1 - x0, d = y1 - y0;
    const e = new THREE.Mesh(ringGeo(w, d, fxp.r || 1.2, w - 1.6, d - 1.6, 0.6, fxH), std({ color: 0x2a2b2f, roughness: 0.55, metalness: 0.25 }));
    e.position.set(X((x0 + x1) / 2), 0, (y0 + y1) / 2); panel.add(shade(e)); }

  // ---------------- 5. pressed grooves on the end panels ----------------
  const grooveMat = std({ color: 0x0a0a0b, roughness: 0.7 }); const hiMat = std({ color: 0x2c2d31, roughness: 0.5 });
  for (const pnl of [dossier.left_panel, dossier.right_panel]) for (const p of (pnl.prints || [])) if (p.kind === 'printed_lines' && p.z_list) {
    const sx = pnl === dossier.left_panel ? -1 : 1; const [ya, yb] = p.y;
    for (const zz of p.z_list) { const g = new THREE.Mesh(new THREE.BoxGeometry(0.5, 1.2, yb - ya), grooveMat); g.position.set(sx * (W / 2 + 0.06), zz, Z((ya + yb) / 2)); group.add(g);
      const h = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.5, yb - ya), hiMat); h.position.set(sx * (W / 2 + 0.07), zz - 0.9, Z((ya + yb) / 2)); group.add(h); }
  }

  // ---------------- 6. double top plate edge ----------------
  const tp = val(dossier.body.measured.top_plate_mm, 2.76); const lineMat = std({ color: 0x0b0b0c, roughness: 0.8 });
  for (const [w, d, px, pz] of [[W + 0.1, 0.35, 0, -D / 2], [W + 0.1, 0.35, 0, D / 2], [0.35, D + 0.1, -W / 2, 0], [0.35, D + 0.1, W / 2, 0]]) {
    const l = new THREE.Mesh(new THREE.BoxGeometry(w, 0.3, d), lineMat); l.position.set(px, TOP - tp / 2, pz); group.add(l); }
}
