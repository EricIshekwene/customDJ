// extra.js for this direct-drive turntable: shapes the engine does not have (turntable platter with strobe dots, a parametric tone arm,
// height-adjustable insulators under corner pockets, a recessed rear terminal well, power knob with strobe light, small parts).
// Everything is read from dossier.json. The tone arm builder only uses the `tonearm` block of the control with
// type "tonearm", so another turntable can reuse it with its own values.
// Query options: ?cover=1 (lift-off dust cover), ?light=up (stylus light raised), ?arm=<deg> (swing the arm about its pivot).
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const Q = new URLSearchParams(typeof location !== 'undefined' ? location.search : '');
  const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);
  const ctl = (id) => dossier.top_panel.controls.find((c) => c.id === id);
  const byType = (t) => dossier.top_panel.controls.find((c) => c.type === t);
  const B = dossier.body; const E = B.engine || {};
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const mat = {
    body: std({ color: E.body_color || '#28292c', roughness: 0.7, metalness: 0.05 }),
    satin: std({ color: 0x16171a, roughness: 0.45, metalness: 0.35 }),
    black: std({ color: 0x0c0c0e, roughness: 0.6, metalness: 0.1 }),
    hole: std({ color: 0x040405, roughness: 0.95 }),
    rubber: std({ color: 0x0e0e10, roughness: 0.95 }),
    chrome: std({ color: 0xd6d8dc, roughness: 0.16, metalness: 1 }),
    bright: std({ color: 0xe2e3e6, roughness: 0.28, metalness: 0.55, emissive: 0x505154, emissiveIntensity: 0.6 }),
    alu: std({ color: 0xbfc1c5, roughness: 0.3, metalness: 0.85 }),
    plate: std({ color: 0x323337, roughness: 0.65, metalness: 0.1 }),
    redLit: std({ color: 0x3a0503, emissive: 0xff2a1f, emissiveIntensity: 1.6, roughness: 0.4 }),
    redOff: std({ color: 0x2a1514, roughness: 0.35, metalness: 0.1 }),
  };
  const add = (parent, m, sh = true) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = sh; o.receiveShadow = true; } }); parent.add(m); return m; };
  const lathe = (pts, m, seg = 96, p0 = 0, pl = Math.PI * 2) => { if (m && !Array.isArray(m)) m.side = THREE.DoubleSide; return new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg, p0, pl), m); };
  const cyl = (r0, r1, h, m, seg = 48) => new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m);
  const box = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  const P = (x, y, h = 0) => new THREE.Vector3(X(x), h, y); // a point in the panel group (deck mm, height above the top face)
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv, rep) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; };
  const decal = (wmm, dmm, draw, pxmm = 24, opts = {}) => { // a transparent printed plane, drawn in mm with the origin at its top-left
    const cv = canvas(Math.round(wmm * pxmm), Math.round(dmm * pxmm)); const x = cv.getContext('2d'); x.scale(pxmm, pxmm); draw(x);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(wmm, dmm), new THREE.MeshStandardMaterial({ map: tex(cv), transparent: true, roughness: 0.6, depthWrite: false, ...opts }));
    m.rotation.x = -Math.PI / 2; m.renderOrder = 2; return m; };
  const font = (x, mm, wgt = 600) => { x.font = `${wgt} ${mm}px Helvetica, Arial, sans-serif`; };
  const knurlTex = (n = 72, rows = 8, light = '#3a3b40', dark = '#0b0b0d') => { const cv = canvas(n * 8, rows * 8); const x = cv.getContext('2d'); x.fillStyle = dark; x.fillRect(0, 0, cv.width, cv.height);
    for (let i = 0; i < n; i++) for (let j = 0; j < rows; j++) { const g = x.createLinearGradient(i * 8, 0, i * 8 + 8, 0); g.addColorStop(0, dark); g.addColorStop(0.45, light); g.addColorStop(1, dark); x.fillStyle = g; x.fillRect(i * 8 + 1, j * 8 + 1, 6, 6); }
    return tex(cv); };
  const brushedTex = (size = 512, base = 150, spread = 70) => { // radially brushed metal disc seen from above
    const cv = canvas(size, size); const x = cv.getContext('2d'); const c = size / 2;
    for (let a = 0; a < 360; a += 1) { const v = Math.round(base + spread * Math.cos((a * 2) * Math.PI / 180) * 0.6 + (Math.random() - 0.5) * 30); x.fillStyle = `rgb(${v},${v},${v + 3})`;
      x.beginPath(); x.moveTo(c, c); x.arc(c, c, c, a * Math.PI / 180, (a + 1.2) * Math.PI / 180); x.fill(); } return tex(cv); };

  // ---------- hide the engine's plain body box and cylinder feet: replaced below ----------
  for (const o of [...group.children]) {
    const g = o.geometry && o.geometry.parameters;
    if (o.isMesh && o.geometry) { o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox; if (Math.abs(bb.max.x - bb.min.x - W) < 0.05 && Math.abs(bb.max.z - bb.min.z - D) < 0.05) o.visible = false; }
    if (o.isMesh && o.geometry.type === 'CylinderGeometry' && g && Math.abs(g.radiusTop - val(B.feet.diameter_mm) / 2) < 0.01) o.visible = false;
  }

  // ---------- lower body with corner pockets and the rear well ----------
  const LB = B.measured.lower_body, CP = B.measured.corner_pockets; const e = LB.inset_per_side_mm; const R = dossier.rear_panel; const WL = R.well; const wd = val(WL.depth_mm, 22);
  const outline = (a, ins) => [[a, ins], [WL.x0, ins], [WL.x0, wd], [WL.x1, wd], [WL.x1, ins], [W - a, ins], [W - a, a], [W - ins, a], [W - ins, D - a], [W - a, D - a], [W - a, D - ins], [a, D - ins], [a, D - a], [ins, D - a], [ins, a], [a, a]];
  const loft = (rings) => { // outlines with the same vertex count at rising heights -> side walls + bottom cap (flat shaded, double sided)
    const pos = []; const v = (p, z) => [X(p[0]), z, Z(p[1])];
    for (let k = 0; k < rings.length - 1; k++) { const [bot, z0] = rings[k], [top, z1] = rings[k + 1]; const n = bot.length;
      for (let i = 0; i < n; i++) { const j = (i + 1) % n; pos.push(...v(bot[i], z0), ...v(top[j], z1), ...v(bot[j], z0), ...v(bot[i], z0), ...v(top[i], z1), ...v(top[j], z1)); } }
    const [b0, z0] = rings[0]; for (const t of THREE.ShapeUtils.triangulateShape(b0.map((p) => new THREE.Vector2(p[0], p[1])), [])) pos.push(...t.flatMap((k) => v(b0[k], z0)));
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals(); return g; };
  const PS = LB.plinth || { inset_mm: 0, z_top: LB.z0, chamfer_top_z: LB.z0 };
  const notchAt = (z) => CP.notch_bottom_mm - (z - LB.z0) / (CP.ceiling_z - LB.z0) * (CP.notch_bottom_mm - CP.notch_top_mm);
  const rings = [[LB.z0, PS.inset_mm], [PS.z_top, PS.inset_mm], [PS.chamfer_top_z, e], [CP.ceiling_z, e]].map(([z, ins]) => [outline(notchAt(z), ins), z]);
  add(group, new THREE.Mesh(loft(rings), std({ color: E.body_color || '#28292c', roughness: 0.7, metalness: 0.05, side: THREE.DoubleSide })));
  const slab = (z0, z1, notch) => { const s = new THREE.Shape(); const r = 3; const x0 = e, x1 = W - e, y0 = e, y1 = D - e;
    s.moveTo(x0 + r, y0); if (notch) { s.lineTo(WL.x0, y0); s.lineTo(WL.x0, wd); s.lineTo(WL.x1, wd); s.lineTo(WL.x1, y0); }
    s.lineTo(x1 - r, y0); s.quadraticCurveTo(x1, y0, x1, y0 + r); s.lineTo(x1, y1 - r); s.quadraticCurveTo(x1, y1, x1 - r, y1); s.lineTo(x0 + r, y1); s.quadraticCurveTo(x0, y1, x0, y1 - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0);
    const g = new THREE.ExtrudeGeometry(s, { depth: z1 - z0, bevelEnabled: false, curveSegments: 6 }); g.rotateX(Math.PI / 2); g.translate(-W / 2, z1, -D / 2); return add(group, new THREE.Mesh(g, mat.body)); };
  slab(CP.ceiling_z, WL.z1, true); slab(WL.z1, val(B.measured.top_plate_band_mm) ? TOP - val(B.measured.top_plate_band_mm) : LB.z1, false);
  // rear well contents: partition, terminal plate, labels; sockets moved back onto the plate
  const PT = R.partition; const part = add(group, box(PT.x1 - PT.x0, PT.z1 - PT.z0, wd - 4, mat.body)); part.position.set(X((PT.x0 + PT.x1) / 2), (PT.z0 + PT.z1) / 2, -D / 2 + 4 + (wd - 4) / 2);
  const TPL = R.terminal_plate; const tp = add(group, box(TPL.x1 - TPL.x0, TPL.z1 - TPL.z0, 1.2, mat.plate)); tp.position.set(X((TPL.x0 + TPL.x1) / 2), (TPL.z0 + TPL.z1) / 2, -D / 2 + wd - 0.6);
  const acp = add(group, box(PT.x0 - WL.x0 - 1, 40, 1.2, mat.plate)); acp.position.set(X((WL.x0 + PT.x0) / 2), 44, -D / 2 + wd - 0.6);
  const rearLabel = (wmm, hmm, cx, cz, draw) => { const m = decal(wmm, hmm, draw, 20, { color: 0xffffff }); m.rotation.set(0, Math.PI, 0); m.position.set(X(cx), cz, -D / 2 + wd - 1.25); group.add(m); };
  const rc = R.controls; const L = rc.find((c) => c.id === 'rear.phono_out_l'), Rr = rc.find((c) => c.id === 'rear.phono_out_r'), EA = rc.find((c) => c.id === 'rear.phono_earth'), AC = rc.find((c) => c.id === 'rear.ac_in');
  const txt = (x, s, cx, cy, mm, al = 'center', col = '#d8d9dc') => { font(x, mm); x.fillStyle = col; x.textAlign = al; x.textBaseline = 'middle'; x.fillText(s, cx, cy); };
  rearLabel(TPL.x1 - TPL.x0, TPL.z1 - TPL.z0, (TPL.x0 + TPL.x1) / 2, (TPL.z0 + TPL.z1) / 2, (x) => { // seen from behind: u = TPL.x1 - x
    const u = (xx) => TPL.x1 - xx, zz = (z) => TPL.z1 - z;
    txt(x, 'PHONO', u(EA.x), zz(EA.z + 15.5), 2.2); txt(x, 'EARTH', u(EA.x), zz(EA.z + 12.6), 2.2);
    txt(x, 'PHONO OUT', u(L.x) - 2, zz(Rr.z - 9.2), 2.2); txt(x, 'L', u(L.x) + 9.5, zz(L.z + 4.2), 2.0); txt(x, 'R', u(Rr.x) + 9.5, zz(Rr.z + 4.2), 2.0);
    x.strokeStyle = '#d8d9dc'; x.lineWidth = 0.25; x.strokeRect(u(L.x) + 8.2, zz(L.z + 5.5), 2.6, 2.6); x.strokeRect(u(Rr.x) + 8.2, zz(Rr.z + 5.5), 2.6, 2.6);
    x.beginPath(); x.arc(u(L.x) - 8.5, zz((L.z + Rr.z) / 2), 2.2, 0, 7); x.stroke(); x.beginPath(); x.moveTo(u(L.x) - 10.7, zz((L.z + Rr.z) / 2)); x.lineTo(u(L.x) - 6.3, zz((L.z + Rr.z) / 2)); x.moveTo(u(L.x) - 8.5, zz((L.z + Rr.z) / 2) - 2.2); x.lineTo(u(L.x) - 8.5, zz((L.z + Rr.z) / 2) + 2.2); x.stroke(); });
  rearLabel(PT.x0 - WL.x0 - 1, 40, (WL.x0 + PT.x0) / 2, 44, (x) => txt(x, 'AC IN ~', (PT.x0 - WL.x0 - 1) / 2, 37.5, 2.6));
  for (const o of group.children) { // engine rear sockets sit on the outer face: move them back onto the plate
    if (o.isGroup && Math.abs(o.position.z - (-D / 2 - 0.02)) < 0.06) { const c = rc.find((q) => Math.abs(X(q.x) - o.position.x) < 0.2 && Math.abs(q.z - o.position.y) < 0.2); if (c) o.position.z += Math.min(c.depth_mm || wd, wd) - 1.2; } }

  // ---------- insulators: rubber pad, knurled ring, cup ----------
  const F = B.feet; const kt = knurlTex(96, 14); const knurl = std({ color: 0xffffff, map: kt, roughness: 0.55, metalness: 0.4, bumpMap: kt, bumpScale: 0.6 });
  for (const f of F.centres_mm) { const o = new THREE.Group(); o.position.set(X(f.x), 0, Z(f.y));
    o.add(lathe([[0, 0], [F.pad.dia / 2, 0], [F.pad.dia / 2, F.pad.z1], [0, F.pad.z1]], mat.rubber, 64));
    const ring = cyl(F.ring.dia / 2, F.ring.dia / 2, F.ring.z1 - F.ring.z0, [knurl, mat.satin, mat.satin], 96); ring.position.y = (F.ring.z0 + F.ring.z1) / 2; o.add(ring);
    o.add(lathe([[F.ring.dia / 2 - 1.6, F.ring.z1], [23, F.ring.z1 + 1.2], [22.5, F.cup.z0 + 1.6]], mat.black, 64));
    o.add(lathe([[0, F.cup.z0 + 1.5], [F.cup.dia_bottom / 2, F.cup.z0 + 1.6], [F.cup.dia_bottom / 2, F.cup.z0 + 3.4], [F.cup.dia_bottom / 2 - 3.5, F.cup.z0 + 6], [F.cup.dia_top / 2 + 1, F.cup.z1 - 6], [F.cup.dia_top / 2, F.cup.z1 + 0.5], [0, F.cup.z1 + 0.5]], mat.satin, 64));
    add(group, o); }

  // ---------- platter, strobe dots, slipmat, spindle ----------
  const PL = byType('turntable_platter'); const rim = PL.rim; const g0 = new THREE.Group(); g0.position.copy(P(PL.x, PL.y)); panel.add(g0);
  const platMat = std({ color: PL.platter_color || '#121214', roughness: 0.42, metalness: 0.55 });
  add(g0, lathe([[0, rim.top_h - 0.4], [rim.chamfer_top_r - 0.6, rim.top_h - 0.4], [rim.chamfer_top_r - 0.2, rim.top_h]], platMat, 160));
  add(g0, lathe([[rim.chamfer_top_r - 0.2, rim.top_h], [rim.chamfer_top_r, rim.top_h], [rim.cone_top_r, rim.cone_top_h]], mat.bright, 200));
  add(g0, lathe([[rim.cone_top_r, rim.cone_top_h], [rim.bottom_r - 0.9, rim.bottom_h + 0.6]], platMat, 200));
  add(g0, lathe([[rim.bottom_r - 0.9, rim.bottom_h + 0.6], [rim.bottom_r, rim.bottom_h], [rim.bottom_r, rim.bottom_h - 0.35], [rim.bottom_r - 4, rim.bottom_h - 0.5]], mat.bright, 200));
  const slope = [rim.bottom_r - rim.cone_top_r, rim.bottom_h - rim.cone_top_h]; const sl = Math.hypot(...slope); const nrm = new THREE.Vector3(-slope[1] / sl, slope[0] / sl, 0); // outward-up normal in (r, h)
  const sc = PL.strobe; const strobe = ctl('deck.strobe_light'); const litA = Math.atan2(strobe.y - PL.y, strobe.x - PL.x);
  const dotMat = std({ color: PL.dot_color || '#d9dadd', roughness: 0.18, metalness: 0.75, emissive: 0x6c6e72, emissiveIntensity: 0.55 });
  const dotLit = std({ color: 0xff6a5a, roughness: 0.2, metalness: 0.3, emissive: 0xff1a10, emissiveIntensity: 1.8 });
  const disc = new THREE.CircleGeometry(0.5, 14); const mats = []; const all = [];
  for (const row of sc.rows) { const t = (row.r_top_view - rim.cone_top_r) / slope[0]; const h = rim.cone_top_h + t * slope[1]; const r = row.r_top_view;
    for (let i = 0; i < row.count; i++) { const a = (i + (row.count % 2 ? 0.5 : 0)) / row.count * Math.PI * 2; let da = Math.abs(((a - litA + Math.PI * 3) % (Math.PI * 2)) - Math.PI);
      all.push({ a, r, h, s: row.dot_mm, lit: da < 0.2 + 0.06 * Math.random() }); } }
  for (const lit of [false, true]) { const list = all.filter((q) => q.lit === lit); const im = new THREE.InstancedMesh(disc, lit ? dotLit : dotMat, list.length); const m4 = new THREE.Matrix4(); const q4 = new THREE.Quaternion(); const zA = new THREE.Vector3(0, 0, 1);
    list.forEach((q, i) => { const n = new THREE.Vector3(nrm.x * Math.cos(q.a), nrm.y, nrm.x * Math.sin(q.a)); q4.setFromUnitVectors(zA, n);
      m4.compose(new THREE.Vector3(q.r * Math.cos(q.a), q.h, q.r * Math.sin(q.a)).addScaledVector(n, 0.04), q4, new THREE.Vector3(q.s, q.s, 1)); im.setMatrixAt(i, m4); });
    im.renderOrder = 1; g0.add(im); }
  const SM = PL.slipmat; const mcv = canvas(2048, 2048); { const x = mcv.getContext('2d'); x.fillStyle = SM.color; x.fillRect(0, 0, 2048, 2048);
    const im = x.getImageData(0, 0, 2048, 2048); for (let i = 0; i < im.data.length; i += 4) { const n = (Math.random() - 0.5) * 22; im.data[i] += n; im.data[i + 1] += n; im.data[i + 2] += n; } x.putImageData(im, 0, 0);
    const k = 1024 / (SM.dia / 2); x.strokeStyle = SM.ring_color; x.lineWidth = 1.3 * k; x.beginPath(); x.arc(1024, 1024, SM.ring_r * k, 0, 7); x.stroke(); }
  const matTop = std({ map: tex(mcv), roughness: 0.97 }); const mat2 = cyl(SM.dia / 2, SM.dia / 2, SM.thickness, [std({ color: SM.color, roughness: 0.97 }), matTop, matTop], 160); mat2.position.y = SM.top_h - SM.thickness / 2; add(g0, mat2);
  const sp = ctl('deck.spindle'); add(g0, lathe([[0, SM.top_h], [sp.dia / 2 + 1.8, SM.top_h], [sp.dia / 2 + 1.2, SM.top_h + 0.8], [sp.dia / 2, SM.top_h + 0.9], [sp.dia / 2, sp.h - 1.6], [sp.dia / 2 - 1.2, sp.h - 0.3], [0, sp.h]], mat.chrome, 40));

  // ---------- tone arm (parametric) ----------
  const TA = byType('tonearm'); const T = TA.tonearm; const pv = T.pivot; const H = val(T.arm_axis_h_mm); const tr = val(T.tube_dia_mm) / 2;
  const yaw = (parseFloat(Q.get('arm')) || 0) * Math.PI / 180;
  const arm = new THREE.Group(); arm.position.copy(P(pv.x, pv.y)); arm.rotation.y = -yaw; panel.add(arm);
  const A = (x, y, h) => new THREE.Vector3(x - pv.x, h, y - pv.y); // deck point -> arm group (at rest)
  const armMat = std({ color: 0x141416, roughness: 0.32, metalness: 0.6 });
  const curve = new THREE.CatmullRomCurve3(T.tube_path_rest_xy.points.map(([x, y]) => A(x, y, H)), false, 'centripetal');
  add(arm, new THREE.Mesh(new THREE.TubeGeometry(curve, 120, tr, 24, false), armMat));
  // rear stub and balance weight
  const rd = T.rear_stub.dir_xy; const rear = new THREE.Group(); rear.rotation.y = Math.atan2(rd[0], rd[1]); rear.position.y = H; arm.add(rear); // local +z points backward
  const along = (m, z0, z1) => { m.rotation.x = Math.PI / 2; m.position.z = (z0 + z1) / 2; rear.add(m); m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  along(cyl(T.rear_stub.dia_mm / 2, T.rear_stub.dia_mm / 2, T.rear_stub.length_mm, armMat), -6, T.rear_stub.length_mm);
  const CW = T.counterweight; const c0 = val(CW.centre_behind_pivot_mm) - val(CW.length_mm) / 2; const cwr = val(CW.dia_mm) / 2; const cwMat = std({ color: 0x18191c, roughness: 0.36, metalness: 0.55 });
  const scaleCv = canvas(1024, 64); { const x = scaleCv.getContext('2d'); x.fillStyle = '#101113'; x.fillRect(0, 0, 1024, 64); x.fillStyle = '#e8e8ea'; font(x, 30);
    x.textAlign = 'center'; x.textBaseline = 'middle'; for (let i = 0; i < 40; i++) { const u = i / 40 * 1024; x.fillRect(u, 0, 3, i % 5 ? 14 : 24); if (i % 5 === 0) x.fillText(String((i / 5) * 0.5).replace(/\.0$/, ''), u + 10, 44); } }
  const sTex = tex(scaleCv); const scaleMat = std({ map: sTex, roughness: 0.5, metalness: 0.3 });
  along(cyl(cwr * 0.84, cwr * 0.7, 4, [scaleMat, cwMat, cwMat], 64), c0 - 4, c0); // stylus-pressure scale ring
  along(cyl(CW.pressure_ring.dia_mm / 2, CW.pressure_ring.dia_mm / 2, CW.pressure_ring.len_mm, [std({ map: knurlTex(110, 6), roughness: 0.5, metalness: 0.5 }), cwMat, cwMat], 96), c0, c0 + CW.pressure_ring.len_mm);
  along(cyl(cwr, cwr, val(CW.length_mm) - CW.pressure_ring.len_mm - CW.end_cap.len_mm, cwMat, 96), c0 + CW.pressure_ring.len_mm, c0 + val(CW.length_mm) - CW.end_cap.len_mm);
  along(lathe([[0, 0], [CW.end_cap.dia_mm / 2, 0], [CW.end_cap.dia_mm / 2, CW.end_cap.len_mm - 2], [CW.end_cap.dia_mm / 2 - 2, CW.end_cap.len_mm], [0, CW.end_cap.len_mm]], cwMat, 64), c0 + val(CW.length_mm) - CW.end_cap.len_mm, c0 + val(CW.length_mm) - CW.end_cap.len_mm).rotation.x = Math.PI / 2;
  // gimbal yoke (inverted U over the tube) with two screws
  const GY = T.gimbal_yoke; const yoke = new THREE.Group(); yoke.rotation.y = -GY.yaw_deg * Math.PI / 180; arm.add(yoke);
  const off = GY.centre_offset_xy || [0, 0]; yoke.position.set(off[0], 0, off[1]);
  const ys = new THREE.Shape(); const yl = GY.len_mm / 2, yh0 = GY.bottom_h_mm || 28, yh1 = GY.top_h_mm; ys.moveTo(-yl, yh0); ys.lineTo(yl, yh0); ys.lineTo(yl, yh1 - 4); ys.quadraticCurveTo(yl, yh1, yl - 4, yh1); ys.lineTo(-yl + 4, yh1); ys.quadraticCurveTo(-yl, yh1, -yl, yh1 - 4); ys.closePath();
  const yg = new THREE.ExtrudeGeometry(ys, { depth: GY.w_mm - 1.2, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelSegments: 3 }); yg.translate(0, 0, -(GY.w_mm - 1.2) / 2); add(yoke, new THREE.Mesh(yg, armMat));
  for (const sx of (GY.screws_local_x || [0])) { const sc2 = add(yoke, cyl(2.6, 2.6, 0.8, mat.chrome, 24)); sc2.position.set(sx, yh1 + 0.4, 0); const hx = add(yoke, cyl(1.2, 1.2, 0.3, mat.black, 6)); hx.position.set(sx, yh1 + 0.85, 0); }
  // head shell + locking nut
  const HS = T.headshell; const ha = val(T.headshell_axis_deg) * Math.PI / 180; const hs = new THREE.Group(); hs.position.copy(A(HS.root_xy[0], HS.root_xy[1], H)); hs.rotation.y = ha; arm.add(hs);
  const nut = add(hs, cyl(HS.nut_dia_mm / 2, HS.nut_dia_mm / 2, HS.nut_len_mm, [std({ map: knurlTex(48, 4, '#4a4b50'), roughness: 0.4, metalness: 0.7 }), armMat, armMat], 48)); nut.rotation.x = Math.PI / 2; nut.position.z = -HS.nut_len_mm / 2;
  const plateMat = std({ color: 0x2a2b2e, roughness: 0.35, metalness: 0.6 });
  const hsShape = new THREE.Shape(); const pw = HS.plate_w_mm / 2, plen = HS.plate_len_mm + 4;
  hsShape.moveTo(-5, 0); hsShape.lineTo(5, 0); hsShape.lineTo(pw, 10); hsShape.lineTo(pw, plen - 3); hsShape.quadraticCurveTo(pw, plen, pw - 3, plen); hsShape.lineTo(-pw + 3, plen); hsShape.quadraticCurveTo(-pw, plen, -pw, plen - 3); hsShape.lineTo(-pw, 10); hsShape.closePath();
  for (const zc of [16, 24, 32]) { const hp = new THREE.Path(); hp.absarc(0, zc, 3.0, 0, Math.PI * 2, true); hsShape.holes.push(hp); }
  for (const sx of [-4.8, 4.8]) { const sp2 = new THREE.Path(); sp2.moveTo(sx - 1.4, 40); sp2.lineTo(sx - 1.4, 50); sp2.absarc(sx, 50, 1.4, Math.PI, 0, true); sp2.lineTo(sx + 1.4, 40); sp2.absarc(sx, 40, 1.4, 0, Math.PI, true); hsShape.holes.push(sp2); }
  const hg = new THREE.ExtrudeGeometry(hsShape, { depth: HS.plate_t_mm, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2 }); hg.rotateX(Math.PI / 2); // shape y -> +z (toward the stylus), extrude downward
  const hpl = add(hs, new THREE.Mesh(hg, plateMat)); hpl.position.y = 1.4;
  for (const s of [-1, 1]) { const fl = add(hs, box(0.8, 4.5, HS.plate_len_mm - 8, plateMat)); fl.position.set(s * (pw - 0.4), -1.6, 10 + (HS.plate_len_mm - 8) / 2 - 2); }
  const conn = add(hs, box(10, 8, 10, plateMat)); conn.position.set(0, -1.5, 3);
  const fingerPts = [[pw, 0.5, 36], [pw + 8, 1.2, 40], [pw + 16, 3.5, 43], [pw + 19, 5.5, 43.5]].map(([x, y, z]) => new THREE.Vector3(x, y, z));
  add(hs, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(fingerPts), 24, 1.0, 8, false), plateMat));
  for (const [i, col] of ['#d02a22', '#2a9a3a', '#e8e8ea', '#2a55c8'].entries()) { const w2 = add(hs, cyl(0.45, 0.45, 18, std({ color: col, roughness: 0.5 }), 8)); w2.rotation.x = Math.PI / 2; w2.position.set(-2.4 + i * 1.6, -1.2, 18); }
  // arm-base: well rim, height ring with its scale, turret, yoke column
  const base = new THREE.Group(); base.position.copy(P(pv.x, pv.y)); panel.add(base);
  const BW = T.base_well; const wr = val(BW.dia_mm) / 2; add(base, lathe([[wr - 1.5, 0.03], [wr + 0.6, 0.03], [wr + 0.6, 0.6], [wr - 0.6, 0.6]], mat.satin, 120));
  add(base, lathe([[0, 0.04], [wr - 1.5, 0.04]], std({ color: 0x0b0b0d, roughness: 0.6 }), 96));
  add(base, lathe([[BW.rings_dia_mm[2] / 2, 0.05], [BW.rings_dia_mm[2] / 2 + 0.7, 0.05], [BW.rings_dia_mm[2] / 2 + 0.7, 0.8], [BW.rings_dia_mm[2] / 2, 0.8]], mat.satin, 120));
  const HR = T.height_ring; const hr = val(HR.dia_mm) / 2; const hh = val(HR.h_mm);
  const ringCv = canvas(1024, 1024); { const x = ringCv.getContext('2d'); x.fillStyle = '#121315'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); const k = 512 / hr; x.scale(k, k);
    x.fillStyle = '#e4e5e8'; x.strokeStyle = '#e4e5e8'; for (let i = 0; i <= 12; i++) { const a = (155 - i * 10) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(hr - 3.6, -0.18, i % 2 ? 1.2 : 2.2, 0.36); x.restore();
      if (i % 2 === 0) { const rr = hr - 6.2; x.save(); x.translate(rr * Math.cos(a), rr * Math.sin(a)); x.rotate(a - Math.PI / 2); font(x, 2.6); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(i === 12 ? '6mm' : String(i / 2), 0, 0); x.restore(); } } }
  const ringTop = std({ map: tex(ringCv), roughness: 0.5, metalness: 0.3 }); const kn2 = knurlTex(160, 3);
  const hrm = add(base, cyl(hr, hr, hh, [std({ map: kn2, roughness: 0.5, metalness: 0.45 }), mat.satin, mat.satin], 160)); hrm.position.y = hh / 2;
  const capDecal = (parent, r, h, m) => { const c2 = new THREE.Mesh(new THREE.CircleGeometry(r, 96), m); c2.rotation.x = -Math.PI / 2; c2.position.y = h + 0.02; parent.add(c2); return c2; };
  capDecal(base, hr, hh, ringTop);
  const TU = T.turret; add(base, lathe([[0, hh], [35, hh], [35, hh + 3.5], [33.5, hh + 4], [0, hh + 4]], mat.satin, 96));
  add(base, lathe([[0, hh + 4], [TU.dia_mm / 2, hh + 4], [TU.dia_mm / 2, TU.h_mm - 2], [TU.dia_mm / 2 - 2, TU.h_mm], [0, TU.h_mm]], std({ color: 0x0e0e10, roughness: 0.4, metalness: 0.4 }), 64));
  add(base, lathe([[0, TU.h_mm], [9, TU.h_mm], [8, H - tr - 1], [0, H - tr - 1]], armMat, 32));
  // anti-skating dial, arm lock, cue lever, arm lift, arm rest + clamp
  const AS = ctl('tonearm.anti_skating'); const asg = new THREE.Group(); asg.position.copy(P(AS.x, AS.y, AS.base_z)); panel.add(asg);
  add(asg, lathe([[0, -AS.base_z], [AS.dia / 2 + 1.5, -AS.base_z], [AS.dia / 2 + 1.5, 0], [0, 0]], mat.satin, 64));
  const asCv = canvas(512, 512); { const x = asCv.getContext('2d'); const bt = brushedTex(512, 120, 60).image; x.drawImage(bt, 0, 0); x.translate(256, 256); const k = 256 / (AS.dia / 2); x.scale(k, k); x.fillStyle = '#f2f2f4'; x.strokeStyle = '#f2f2f4';
    for (let i = 0; i <= 15; i++) { const a = (-200 + i * 14) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(AS.dia / 2 - 2.4, -0.12, i % 5 ? 1.0 : 1.8, 0.24); x.restore(); if (i % 5 === 0) { const rr = AS.dia / 2 - 4.4; font(x, 2.2); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(i / 5), rr * Math.cos(a), rr * Math.sin(a)); } }
    x.fillRect(-0.25, -AS.dia / 2 + 2.6, 0.5, AS.dia / 2 - 3); }
  const asTop = std({ map: tex(asCv), roughness: 0.3, metalness: 0.8 });
  const asm = add(asg, cyl(AS.dia / 2, AS.dia / 2, AS.h - AS.base_z, [std({ map: knurlTex(90, 3, '#44454a'), roughness: 0.45, metalness: 0.6 }), mat.satin, mat.satin], 96)); asm.position.y = (AS.h - AS.base_z) / 2; capDecal(asg, AS.dia / 2, AS.h - AS.base_z, asTop);
  const asLbl = decal(30, 30, (x) => { x.translate(15, 15); font(x, 2.0); x.fillStyle = '#e6e7ea'; x.textAlign = 'center'; x.textBaseline = 'middle'; const s = 'ANTI-SKATING'; const r = AS.dia / 2 + 2.6;
    [...s].forEach((ch, i) => { const a = (-90 + (i - (s.length - 1) / 2) * 7.4) * Math.PI / 180; x.save(); x.translate(r * Math.cos(a), r * Math.sin(a)); x.rotate(a + Math.PI / 2); x.fillText(ch, 0, 0); x.restore(); }); });
  asLbl.position.y = 0.05; asg.add(asLbl);
  const LK = ctl('tonearm.arm_lock'); const lk = new THREE.Group(); lk.position.copy(P(LK.x, LK.y, hh + 4)); panel.add(lk);
  add(lk, cyl(LK.dia / 2, LK.dia / 2, 6, [std({ map: knurlTex(40, 2, '#55565b'), roughness: 0.45, metalness: 0.6 }), std({ map: brushedTex(256, 110, 50), roughness: 0.3, metalness: 0.8 }), mat.satin], 48)).position.y = 3;
  const lkl = decal(16, 16, (x) => { x.translate(8, 8); font(x, 1.8); x.fillStyle = '#e6e7ea'; x.textAlign = 'center'; x.fillText('LOCK', -1, -6.6); x.fillRect(6.2, -2, 0.35, 4); });
  lkl.position.y = 0.06; lk.add(lkl);
  const CL = ctl('tonearm.cue_lever'); const clPts = [[CL.x, CL.y, hh + 9], [CL.x + 4, CL.y + 14, hh + 9.5], [CL.tip.x - 2, CL.tip.y - 8, hh + 7], [CL.tip.x, CL.tip.y, hh + 6]].map(([x, y, h]) => P(x, y, h));
  add(panel, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(clPts.slice(0, 3)), 24, 1.1, 10, false), std({ color: 0x9a9ca0, roughness: 0.3, metalness: 0.9 })));
  const pad = add(panel, box(4.2, 1.6, 12, mat.black)); pad.position.copy(P(CL.tip.x - 1, CL.tip.y - 4, hh + 7)); pad.rotation.y = -Math.atan2(CL.tip.x - CL.x, CL.tip.y - CL.y) * 0.4;
  add(panel, cyl(2.6, 2.6, 6, mat.satin, 24)).position.copy(P(CL.x, CL.y, hh + 7));
  const AL = T.arm_lift; const al = new THREE.Group(); al.position.copy(P(AL.x, AL.y)); panel.add(al);
  add(al, cyl(AL.dia_mm / 2, AL.dia_mm / 2, H - tr - 3, mat.satin, 32)).position.y = (H - tr - 3) / 2;
  const lb = add(al, box(16, 2, 3.2, mat.rubber)); lb.position.y = H - tr - 2.2; lb.rotation.y = 0.2;
  add(al, cyl(1.6, 1.6, 1, mat.chrome, 16)).position.y = H - tr - 2.6 + 1.6;
  const AR = T.arm_rest; const ar = new THREE.Group(); ar.position.copy(P(AR.x, AR.y)); panel.add(ar);
  add(ar, lathe([[0, 0], [6, 0], [5.5, 3], [3.6, 6], [3.6, H - tr - 3], [0, H - tr - 3]], mat.satin, 32));
  const cr = add(ar, box(12, 4, 7, mat.satin)); cr.position.y = H - tr - 3;
  for (const s of [-1, 1]) { const w3 = add(ar, box(1.6, 7, 7, mat.satin)); w3.position.set(s * (tr + 1.0), H - tr + 1.5, 0); }
  const clamp = add(ar, new THREE.Mesh(new THREE.TorusGeometry(tr + 1.2, 1.0, 8, 20, Math.PI * 1.1), mat.satin)); clamp.position.set(0, H, 0); clamp.rotation.z = -0.05 * Math.PI;
  const clArm = add(ar, box(9, 2, 4, mat.satin)); clArm.position.set(tr + 5, H + tr + 1, 0);

  // ---------- power knob with the strobe light in its base ----------
  const PW = ctl('deck.power'); const pk = new THREE.Group(); pk.position.copy(P(PW.x, PW.y)); panel.add(pk);
  add(pk, lathe([[0, 0.02], [PW.base_dia / 2, 0.02], [PW.base_dia / 2 - 0.6, 1.6], [PW.dia / 2 + 0.5, 2.0], [0, 2.0]], std({ color: 0x141417, roughness: 0.5, metalness: 0.3 }), 96));
  add(pk, lathe([[0, 2], [PW.dia / 2, 2], [PW.dia / 2, PW.h - 4.6], [PW.top_dia / 2 + 0.2, PW.h - 4.2], [0, PW.h - 4.2]], std({ color: 0x1a1b1e, roughness: 0.4, metalness: 0.5 }), 96));
  const topCv = canvas(1024, 1024); { const x = topCv.getContext('2d'); const k = 1024 / PW.top_dia; x.fillStyle = '#0e0e10'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); x.scale(k, k);
    for (let i = 0; i < 64; i++) { x.save(); x.rotate(i / 64 * Math.PI * 2); x.fillStyle = '#6a6b70'; x.beginPath(); x.moveTo(9.9, -0.35); x.lineTo(12.4, -0.55); x.lineTo(12.4, 0.55); x.lineTo(9.9, 0.35); x.fill(); x.restore(); }
    x.save(); x.beginPath(); x.arc(0, 0, 9.6, 0, 7); x.clip(); x.drawImage(brushedTex(512, 150, 80).image, -9.6, -9.6, 19.2, 19.2); x.restore();
    x.fillStyle = '#ffffff'; font(x, 2.4, 700); x.textAlign = 'center'; x.textBaseline = 'middle';
    x.save(); x.rotate(-Math.PI / 2 - 0.42); x.translate(11.1, 0); x.rotate(Math.PI / 2); x.fillStyle = '#0e0e10'; x.fillRect(-2.9, -1.4, 5.8, 2.8); x.fillStyle = '#fff'; x.fillText('OFF', 0, 0.1); x.restore();
    x.save(); x.rotate(0.55); x.translate(11.1, 0); x.rotate(Math.PI / 2); x.fillStyle = '#0e0e10'; x.fillRect(-2.2, -1.4, 4.4, 2.8); x.fillStyle = '#fff'; x.fillText('ON', 0, 0.1); x.restore();
    x.strokeStyle = '#fff'; x.lineWidth = 0.35; x.beginPath(); x.arc(0, 0, 11.1, -Math.PI / 2 + 0.05, 0.25); x.stroke(); }
  const pTop = std({ map: tex(topCv), roughness: 0.32, metalness: 0.75 }); const ktop = knurlTex(64, 3, '#55565b');
  const pc = add(pk, cyl(PW.top_dia / 2, PW.top_dia / 2, 4.2, [std({ map: ktop, roughness: 0.45, metalness: 0.6 }), mat.satin, mat.satin], 96)); pc.position.y = PW.h - 2.1; capDecal(pk, PW.top_dia / 2, PW.h, pTop);
  const SL = strobe.arc; const lensP0 = Math.PI / 2 - SL.to_deg * Math.PI / 180; const lensPL = (SL.to_deg - SL.from_deg) * Math.PI / 180;
  add(pk, lathe([[SL.r - 2.2, 0.02], [SL.r, 0.02], [SL.r, 5.5], [SL.r - 2.2, 6.2]], mat.redLit, 32, lensP0, lensPL), false);
  const glow = decal(46, 46, (x) => { const g = x.createRadialGradient(23, 23, 1, 23, 23, 23); g.addColorStop(0, 'rgba(255,40,25,0.55)'); g.addColorStop(1, 'rgba(255,40,25,0)'); x.fillStyle = g; x.fillRect(0, 0, 46, 46); }, 8,
    { blending: THREE.AdditiveBlending, emissive: 0xff2a1f, emissiveIntensity: 0.2 });
  glow.position.copy(P(strobe.x + 6, strobe.y - 4, 0.12)); panel.add(glow);

  // ---------- EP adaptor, head shell stand, stylus light ----------
  const EP = ctl('deck.ep_adaptor'); const ep = new THREE.Group(); ep.position.copy(P(EP.x, EP.y)); panel.add(ep);
  const epCv = canvas(1024, 1024); { const x = epCv.getContext('2d'); x.fillStyle = '#b9bbbf'; x.fillRect(0, 0, 1024, 1024); for (let r = 4; r < 512; r += 2) { const v = 170 + Math.round((Math.random() - 0.5) * 60); x.strokeStyle = `rgb(${v},${v},${v + 4})`; x.lineWidth = 1.5; x.beginPath(); x.arc(512, 512, r, 0, 7); x.stroke(); }
    const g = x.createLinearGradient(0, 0, 1024, 1024); g.addColorStop(0, 'rgba(255,255,255,0.25)'); g.addColorStop(0.5, 'rgba(0,0,0,0.25)'); g.addColorStop(1, 'rgba(255,255,255,0.2)'); x.fillStyle = g; x.fillRect(0, 0, 1024, 1024); }
  add(ep, lathe([[EP.dia / 2, 0.02], [EP.seat_dia / 2, 0.02], [EP.seat_dia / 2, 0.5], [EP.dia / 2, 0.5]], mat.black, 96));
  const epT = std({ map: tex(epCv), color: 0x606266, roughness: 0.22, metalness: 1.0 });
  const epm = add(ep, cyl(EP.dia / 2, EP.dia / 2, EP.h - 0.8, [mat.alu, epT, mat.alu], 128)); epm.position.y = (EP.h - 0.8) / 2;
  add(ep, lathe([[EP.dia / 2 - 0.1, EP.h - 0.8], [EP.dia / 2 - 1.0, EP.h - 0.25], [EP.dia / 2 - 1.6, EP.h - 0.25]], mat.bright, 128));
  const ept = add(ep, new THREE.Mesh(new THREE.CircleGeometry(EP.dia / 2 - 1.5, 96), epT)); ept.rotation.x = -Math.PI / 2; ept.position.y = EP.h - 0.24;
  add(ep, cyl(EP.hole_dia / 2, EP.hole_dia / 2, 0.1, mat.hole, 32)).position.y = EP.h - 0.18;
  const HSS = ctl('deck.headshell_stand'); const hst = new THREE.Group(); hst.position.copy(P(HSS.x, HSS.y)); panel.add(hst);
  add(hst, lathe([[HSS.hole_dia / 2, 0.02], [HSS.dia / 2, 0.02], [HSS.dia / 2 - 0.4, HSS.h], [HSS.hole_dia / 2, HSS.h]], mat.satin, 48));
  add(hst, cyl(HSS.hole_dia / 2, HSS.hole_dia / 2, 0.1, mat.hole, 32)).position.y = 0.05; const ks = add(hst, box(2.2, 0.1, 5, mat.hole)); ks.position.set(0, 0.06, 3);
  const SLt = ctl('deck.stylus_light'); const up = Q.get('light') === 'up'; const st = new THREE.Group(); st.position.copy(P(SLt.x, SLt.y)); panel.add(st);
  add(st, lathe([[SLt.dia / 2, 0.02], [SLt.dia / 2 + 0.8, 0.02], [SLt.dia / 2 + 0.8, 0.5], [SLt.dia / 2, 0.5]], mat.satin, 48));
  const sh2 = up ? SLt.h_up : SLt.h; add(st, lathe([[0, 0.02], [SLt.dia / 2 - 0.2, 0.02], [SLt.dia / 2 - 0.2, sh2 - 0.6], [SLt.dia / 2 - 1, sh2], [0, sh2]], std({ color: 0x18191c, roughness: 0.35, metalness: 0.6 }), 48));
  if (up) { const led = add(st, cyl(1.6, 1.6, 0.6, std({ color: 0xffffff, emissive: 0xf4f4ff, emissiveIntensity: 1.5 }), 16)); led.rotation.z = Math.PI / 2; led.position.set(-SLt.dia / 2, sh2 - 3, 0); }
  else { add(st, lathe([[SLt.dia / 2 - 2.2, sh2 + 0.01], [SLt.dia / 2 - 1.6, sh2 + 0.01], [SLt.dia / 2 - 1.6, sh2 + 0.03], [SLt.dia / 2 - 2.2, sh2 + 0.03]], mat.alu, 48)); }

  // ---------- pitch escutcheon, key legends, LEDs, RESET top ----------
  const PF = ctl('pitch.fader'); const es = PF.escutcheon; const [ex0, ey0, ex1, ey1] = es.rect; const fr = new THREE.Shape(); fr.moveTo(ex0, ey0); fr.lineTo(ex1, ey0); fr.lineTo(ex1, ey1); fr.lineTo(ex0, ey1); fr.closePath();
  const inner = new THREE.Path(); inner.moveTo(ex0 + 1.9, ey0 + 1.9); inner.lineTo(ex0 + 1.9, ey1 - 1.9); inner.lineTo(ex1 - 1.9, ey1 - 1.9); inner.lineTo(ex1 - 1.9, ey0 + 1.9); inner.closePath(); fr.holes.push(inner);
  const fg = new THREE.ExtrudeGeometry(fr, { depth: es.h, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2 }); fg.rotateX(Math.PI / 2); fg.translate(-W / 2, es.h, 0);
  add(panel, new THREE.Mesh(fg, std({ color: es.color, roughness: 0.45, metalness: 0.3 })));
  const floor = add(panel, box(ex1 - ex0 - 3.8, 0.6, ey1 - ey0 - 3.8, std({ color: 0x1b1c1f, roughness: 0.6 }))); floor.position.copy(P((ex0 + ex1) / 2, (ey0 + ey1) / 2, 0.3));
  const sl2 = PF.slot; const slot = add(panel, box(sl2.w, 0.1, sl2.y1 - sl2.y0, mat.hole)); slot.position.copy(P(sl2.x, (sl2.y0 + sl2.y1) / 2, 0.62));
  const keyLegend = (c) => { const m = decal(c.w, c.d, (x) => { font(x, c.id === 'deck.start_stop' ? 3.4 : 3.2, 600); x.fillStyle = '#ececee'; x.textBaseline = 'middle';
      if (c.led) { x.textAlign = 'left'; x.fillText(c.cap_text, 1.6, c.d / 2 + 0.15); const l0 = c.led.x0 - (c.x - c.w / 2), l1 = c.led.x1 - (c.x - c.w / 2), t0 = c.led.y0 - (c.y - c.d / 2);
        x.fillStyle = '#050506'; x.fillRect(l0 - 0.4, t0 - 0.4, l1 - l0 + 0.8, c.led.y1 - c.led.y0 + 0.8); x.fillStyle = c.led.lit ? '#ff4a3f' : '#3a3536'; x.fillRect(l0, t0, l1 - l0, c.led.y1 - c.led.y0); }
      else { x.textAlign = 'center'; x.fillText(c.cap_text, c.w / 2, c.d / 2); } }, 30, c.led && c.led.lit ? { emissive: 0xffffff, emissiveIntensity: 0.0 } : {});
    m.position.copy(P(c.x, c.y, c.h + 0.03)); panel.add(m);
    if (c.led && c.led.lit) { const l = add(panel, box(c.led.x1 - c.led.x0, 0.12, c.led.y1 - c.led.y0, mat.redLit), false); l.position.copy(P((c.led.x0 + c.led.x1) / 2, (c.led.y0 + c.led.y1) / 2, c.h + 0.05)); } };
  for (const id of ['deck.start_stop', 'deck.speed_33', 'deck.speed_45', 'pitch.range_x2']) keyLegend(ctl(id));
  const RS = ctl('pitch.reset'); const rt = add(panel, cyl(RS.dia / 2 - 0.6, RS.dia / 2 - 0.6, 0.2, [mat.alu, std({ map: brushedTex(512, 120, 70), roughness: 0.3, metalness: 0.85 }), mat.alu], 64)); rt.position.copy(P(RS.x, RS.y, RS.h + 0.1));
  const RL = ctl('pitch.reset_led'); const rl = add(panel, box(RL.w, 0.5, RL.d, mat.redLit), false); rl.position.copy(P(RL.x, RL.y, 0.25));

  // ---------- optional lift-off dust cover (?cover=1) ----------
  if (Q.get('cover') === '1') { const DC = B.dust_cover; const cm = new THREE.MeshPhysicalMaterial({ color: 0x1c1e22, roughness: 0.08, metalness: 0, transparent: true, opacity: 0.32, depthWrite: false, side: THREE.DoubleSide });
    const mh = val(DC.main_height_mm), fh = val(DC.height_above_top_mm); const [bx0, by0, bx1, by1] = val(DC.bubble_rect_mm);
    const c1 = new THREE.Mesh(new THREE.BoxGeometry(W - 1, mh, D - 1), cm); c1.position.copy(P(W / 2, D / 2, mh / 2)); c1.renderOrder = 5; panel.add(c1);
    const c2 = new THREE.Mesh(new THREE.BoxGeometry(bx1 - bx0, fh - mh, by1 - by0), cm); c2.position.copy(P((bx0 + bx1) / 2, (by0 + by1) / 2, mh + (fh - mh) / 2)); c2.renderOrder = 5; panel.add(c2); }
}
