// extra.js for this hybrid direct-drive turntable: shapes the engine does not have (layered body with a set-back plinth,
// insulators, platter with four strobe rows lit blue by the target illuminator, slip mat, spindle and record clamp,
// a parametric tone arm, the raised tempo-slider housing, lit pad rims and dots, the target illuminator, face labels).
// Everything is read from dossier.json. The tone arm builder follows the sl-1200mk7 one (same `tonearm` block).
// Query options: ?light=down (illuminator lowered), ?arm=<deg> (swing the arm about its pivot), ?clamp=0 (no clamp), ?clamp=stored (clamp on its storage seat).
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const Q = new URLSearchParams(typeof location !== 'undefined' ? location.search : '');
  const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);
  const ctl = (id) => dossier.top_panel.controls.find((c) => c.id === id);
  const byType = (t) => dossier.top_panel.controls.find((c) => c.type === t);
  const B = dossier.body; const E = B.engine || {}; const L = B.measured.body_layers;
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const mat = {
    body: std({ color: E.body_color || '#1d1e21', roughness: 0.72, metalness: 0.05, side: THREE.DoubleSide }),
    top: std({ color: E.top_color || '#18191c', roughness: 0.6, metalness: 0.1, side: THREE.DoubleSide }),
    tray: std({ color: 0x111113, roughness: 0.8, metalness: 0.05, side: THREE.DoubleSide }),
    satin: std({ color: 0x16171a, roughness: 0.45, metalness: 0.35 }),
    black: std({ color: 0x0c0c0e, roughness: 0.6, metalness: 0.1 }),
    hole: std({ color: 0x040405, roughness: 0.95 }),
    rubber: std({ color: 0x0e0e10, roughness: 0.95 }),
    chrome: std({ color: 0xd6d8dc, roughness: 0.16, metalness: 1 }),
    bright: std({ color: 0xe2e3e6, roughness: 0.28, metalness: 0.55, emissive: 0x505154, emissiveIntensity: 0.6 }),
    alu: std({ color: 0xbfc1c5, roughness: 0.3, metalness: 0.85 }),
    white: std({ color: 0xffffff, emissive: 0xf4f4ff, emissiveIntensity: 1.3, roughness: 0.4 }),
  };
  const lit = (hex, k = 1.4) => std({ color: hex, emissive: hex, emissiveIntensity: k, roughness: 0.4 });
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
  const txt = (x, s, cx, cy, mm, al = 'center', col = '#e6e7ea', wgt = 600) => { font(x, mm, wgt); x.fillStyle = col; x.textAlign = al; x.textBaseline = 'middle'; x.fillText(s, cx, cy); };
  const rr = (x, x0, y0, x1, y1, r) => { x.beginPath(); x.moveTo(x0 + r, y0); x.lineTo(x1 - r, y0); x.quadraticCurveTo(x1, y0, x1, y0 + r); x.lineTo(x1, y1 - r); x.quadraticCurveTo(x1, y1, x1 - r, y1); x.lineTo(x0 + r, y1); x.quadraticCurveTo(x0, y1, x0, y1 - r); x.lineTo(x0, y0 + r); x.quadraticCurveTo(x0, y0, x0 + r, y0); x.closePath(); };
  const knurlTex = (n = 72, rows = 8, light = '#3a3b40', dark = '#0b0b0d') => { const cv = canvas(n * 8, rows * 8); const x = cv.getContext('2d'); x.fillStyle = dark; x.fillRect(0, 0, cv.width, cv.height);
    for (let i = 0; i < n; i++) for (let j = 0; j < rows; j++) { const g = x.createLinearGradient(i * 8, 0, i * 8 + 8, 0); g.addColorStop(0, dark); g.addColorStop(0.45, light); g.addColorStop(1, dark); x.fillStyle = g; x.fillRect(i * 8 + 1, j * 8 + 1, 6, 6); }
    return tex(cv); };
  const brushedTex = (size = 512, base = 150, spread = 70) => { const cv = canvas(size, size); const x = cv.getContext('2d'); const c = size / 2;
    for (let a = 0; a < 360; a += 1) { const v = Math.round(base + spread * Math.cos((a * 2) * Math.PI / 180) * 0.6 + (Math.random() - 0.5) * 30); x.fillStyle = `rgb(${v},${v},${v + 3})`;
      x.beginPath(); x.moveTo(c, c); x.arc(c, c, c, a * Math.PI / 180, (a + 1.2) * Math.PI / 180); x.fill(); } return tex(cv); };
  const capDecal = (parent, r, h, m) => { const c2 = new THREE.Mesh(new THREE.CircleGeometry(r, 96), m); c2.rotation.x = -Math.PI / 2; c2.position.y = h + 0.02; parent.add(c2); return c2; };

  // ---------- hide the engine's plain body box and cylinder feet: replaced below ----------
  const F = B.feet;
  for (const o of [...group.children]) {
    const g = o.geometry && o.geometry.parameters;
    if (o.isMesh && o.geometry) { o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox; if (Math.abs(bb.max.x - bb.min.x - W) < 0.05 && Math.abs(bb.max.z - bb.min.z - D) < 0.05) o.visible = false; }
    if (o.isMesh && o.geometry.type === 'CylinderGeometry' && g && Math.abs(g.radiusTop - val(F.diameter_mm) / 2) < 0.01) o.visible = false;
  }

  // ---------- body: top plate, main body, set-back tray, plinth (lofted rounded rectangles) ----------
  const ring = (x0, y0, x1, y1, r, seg = 6) => { const pts = []; r = Math.min(r, (x1 - x0) / 2 - 0.01, (y1 - y0) / 2 - 0.01);
    for (const [cx, cy, a0] of [[x1 - r, y0 + r, -Math.PI / 2], [x1 - r, y1 - r, 0], [x0 + r, y1 - r, Math.PI / 2], [x0 + r, y0 + r, Math.PI]])
      for (let i = 0; i <= seg; i++) { const a = a0 + i / seg * Math.PI / 2; pts.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); } return pts; };
  const loft = (rings, m) => { // [[outline, z], ...] bottom to top, same vertex count; closed with flat caps
    const pos = []; const v = (p, z) => [X(p[0]), z, Z(p[1])];
    for (let k = 0; k < rings.length - 1; k++) { const [bot, z0] = rings[k], [top, z1] = rings[k + 1]; const n = bot.length;
      for (let i = 0; i < n; i++) { const j = (i + 1) % n; pos.push(...v(bot[i], z0), ...v(top[j], z1), ...v(bot[j], z0), ...v(bot[i], z0), ...v(top[i], z1), ...v(top[j], z1)); } }
    for (const [o, z] of [rings[0], rings[rings.length - 1]]) for (const t of THREE.ShapeUtils.triangulateShape(o.map((p) => new THREE.Vector2(p[0], p[1])), [])) pos.push(...t.flatMap((k) => v(o[k], z)));
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals(); return add(group, new THREE.Mesh(g, m)); };
  const box3 = (ins, z, r = 2) => [ring(ins, ins, W - ins, D - ins, Math.max(0.6, r - ins * 0.3)), z];
  const TP = L.top_plate, MB = L.main_body, TR = L.tray, PL0 = L.plinth;
  loft([box3(0, TP.z0), box3(0, TOP - 1.6), box3(0.25, TOP - 0.7), box3(TP.edge_inset_top, TOP)], mat.top);
  // the rear I/O well and the left-end recess are real recesses: the body faces sit at their floors and skins carry the outer faces
  const RW = dossier.rear_panel.well, LR = dossier.left_panel.recess; const wd = val(RW.depth_mm, 4), ld = val(LR.depth_mm, 4.7);
  const MI = MB.inset, rearF = MI + wd, leftF = MI + ld;
  const mb = (z) => [ring(leftF, rearF, W - MI, D - MI, 1.6), z];
  loft([mb(MB.z0), mb(MB.z1 + 0.01)], mat.body);
  loft([box3(TR.inset, TR.z0, 4), box3(TR.inset, TR.z1 + 0.01, 4)], mat.tray);
  const pr = (ins, z, rear = rearF) => [ring(PL0.x0 + ins, rear + ins, PL0.x1 - ins, D - PL0.inset_y - ins, 3), z];
  loft([pr(PL0.bottom_chamfer.inset, PL0.z0, PL0.inset_y), pr(0, PL0.bottom_chamfer.z), pr(0, PL0.z1 + 0.01)], mat.body);
  const skin = (pts, depth, place) => { const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts.map(([a, b]) => new THREE.Vector2(a, b))), { depth, bevelEnabled: false }); place(g); return add(group, new THREE.Mesh(g, mat.body)); };
  const [wx0, wx1] = [RW.x0, RW.x1];
  skin([[MI, MB.z0], [wx0, MB.z0], [wx0, RW.z1], [wx1, RW.z1], [wx1, MB.z0], [W - MI, MB.z0], [W - MI, MB.z1], [MI, MB.z1]], wd, (g) => g.translate(-W / 2, 0, MI - D / 2));
  skin([[PL0.x0 + 0.8, PL0.bottom_chamfer.z], [PL0.x1 - 0.8, PL0.bottom_chamfer.z], [PL0.x1 - 0.8, PL0.z1], [wx1, PL0.z1], [wx1, RW.z0], [wx0, RW.z0], [wx0, PL0.z1], [PL0.x0 + 0.8, PL0.z1]], wd, (g) => g.translate(-W / 2, 0, MI - D / 2));
  skin([[rearF, MB.z0], [LR.y0, MB.z0], [LR.y0, LR.z1], [LR.y1, LR.z1], [LR.y1, MB.z0], [D - MI, MB.z0], [D - MI, MB.z1], [rearF, MB.z1]], ld, (g) => { g.rotateY(-Math.PI / 2); g.translate(leftF - W / 2, 0, -D / 2); });
  // a thin parting line between the top plate and the body
  loft([box3(0.9, TP.z0 - 0.35), box3(0.9, TP.z0 + 0.01)], mat.black);

  // ---------- insulators: rubber pad, knurled ring, cup ----------
  const kt = knurlTex(110, 16); const knurl = std({ color: 0xffffff, map: kt, roughness: 0.55, metalness: 0.4, bumpMap: kt, bumpScale: 0.6 });
  for (const f of F.centres_mm) { const o = new THREE.Group(); o.position.set(X(f.x), 0, Z(f.y));
    o.add(lathe([[0, 0], [F.pad.dia / 2, 0], [F.pad.dia / 2, F.pad.z1], [0, F.pad.z1]], mat.rubber, 64));
    const rg = cyl(F.ring.dia / 2, F.ring.dia / 2, F.ring.z1 - F.ring.z0, [knurl, mat.satin, mat.satin], 120); rg.position.y = (F.ring.z0 + F.ring.z1) / 2; o.add(rg);
    o.add(lathe([[F.ring.dia / 2 - 0.4, F.ring.z1], [F.ring.dia / 2 - 1.2, F.ring.z1 + 1.0], [F.cup.dia_bottom / 2, F.ring.z1 + 1.2], [F.cup.dia_top / 2, F.cup.z1], [0, F.cup.z1]], mat.satin, 64));
    add(group, o); }

  // ---------- platter, strobe dots, slip mat, spindle, clamp ----------
  const PL = byType('turntable_platter'); const rim = PL.rim; const g0 = new THREE.Group(); g0.position.copy(P(PL.x, PL.y)); panel.add(g0);
  const platMat = std({ color: PL.platter_color || '#121214', roughness: 0.42, metalness: 0.55 });
  add(g0, lathe([[0, rim.top_h - 0.4], [rim.chamfer_top_r - 0.6, rim.top_h - 0.4], [rim.chamfer_top_r - 0.2, rim.top_h]], platMat, 160));
  add(g0, lathe([[rim.chamfer_top_r - 0.2, rim.top_h], [rim.chamfer_top_r, rim.top_h], [rim.cone_top_r, rim.cone_top_h]], mat.bright, 200));
  add(g0, lathe([[rim.cone_top_r, rim.cone_top_h], [rim.bottom_r - 1.6, rim.bottom_h + 1.0]], platMat, 200));
  add(g0, lathe([[rim.bottom_r - 1.6, rim.bottom_h + 1.0], [rim.bottom_r, rim.bottom_h + 0.4], [rim.bottom_r, rim.bottom_h - 0.35], [rim.bottom_r - 4, rim.bottom_h - 0.5]], mat.bright, 200));
  const slope = [rim.bottom_r - 1.6 - rim.cone_top_r, rim.bottom_h + 1.0 - rim.cone_top_h]; const sl = Math.hypot(...slope); const nrm = new THREE.Vector3(-slope[1] / sl, slope[0] / sl, 0);
  const IL = ctl('deck.target_illuminator'); const litA = Math.atan2(IL.y - PL.y, IL.x - PL.x); const blue = IL.light || '#5b5cff';
  const dotMat = std({ color: PL.dot_color || '#d9dadd', roughness: 0.18, metalness: 0.75, emissive: 0x6c6e72, emissiveIntensity: 0.55 });
  const dotLit = std({ color: 0x8a8cff, roughness: 0.2, metalness: 0.3, emissive: blue, emissiveIntensity: 1.6 });
  const disc = new THREE.CircleGeometry(0.5, 14); const all = [];
  for (const row of PL.strobe.rows) { const t = (row.r_top_view - rim.cone_top_r) / slope[0]; const h = rim.cone_top_h + t * slope[1]; const r = row.r_top_view;
    for (let i = 0; i < row.count; i++) { const a = (i + (row.count % 2 ? 0.5 : 0)) / row.count * Math.PI * 2; const da = Math.abs(((a - litA + Math.PI * 3) % (Math.PI * 2)) - Math.PI);
      all.push({ a, r, h, s: row.dot_mm, lit: da < 0.15 + 0.05 * Math.random() }); } }
  for (const isLit of [false, true]) { const list = all.filter((q) => q.lit === isLit); const im = new THREE.InstancedMesh(disc, isLit ? dotLit : dotMat, list.length); const m4 = new THREE.Matrix4(); const q4 = new THREE.Quaternion(); const zA = new THREE.Vector3(0, 0, 1);
    list.forEach((q, i) => { const n = new THREE.Vector3(nrm.x * Math.cos(q.a), nrm.y, nrm.x * Math.sin(q.a)); q4.setFromUnitVectors(zA, n);
      m4.compose(new THREE.Vector3(q.r * Math.cos(q.a), q.h, q.r * Math.sin(q.a)).addScaledVector(n, 0.04), q4, new THREE.Vector3(q.s, q.s * 1.15, 1)); im.setMatrixAt(i, m4); });
    im.renderOrder = 1; g0.add(im); }
  const SM = PL.slipmat; const mcv = canvas(2048, 2048); { const x = mcv.getContext('2d'); x.fillStyle = SM.color; x.fillRect(0, 0, 2048, 2048);
    const im = x.getImageData(0, 0, 2048, 2048); for (let i = 0; i < im.data.length; i += 4) { const n = (Math.random() - 0.5) * 52; im.data[i] += n; im.data[i + 1] += n; im.data[i + 2] += n; } x.putImageData(im, 0, 0);
    const k = 1024 / (SM.dia / 2); x.strokeStyle = SM.ring_color; x.lineWidth = 1.2 * k; x.beginPath(); x.arc(1024, 1024, SM.ring_r * k, 0, 7); x.stroke(); }
  const matTop = std({ map: tex(mcv), roughness: 0.97 }); const mat2 = cyl(SM.dia / 2, SM.dia / 2, SM.thickness, [std({ color: SM.color, roughness: 0.97 }), matTop, matTop], 160); mat2.position.y = SM.top_h - SM.thickness / 2; add(g0, mat2);
  const sp = ctl('deck.spindle'); add(g0, lathe([[0, SM.top_h], [sp.dia / 2 + 1.6, SM.top_h], [sp.dia / 2, SM.top_h + 0.8], [sp.dia / 2, sp.h], [sp.top_dia / 2 + 0.4, sp.h + 0.6], [sp.top_dia / 2, sp.h + 1.2], [sp.top_dia / 2, sp.top_h - 0.6], [sp.top_dia / 2 - 0.6, sp.top_h], [0, sp.top_h]], mat.chrome, 40));
  const CLP = ctl('deck.magvel_clamp');
  if (Q.get('clamp') !== '0') { const cg = new THREE.Group(); const prof = CLP.profile_rh; const MS0 = ctl('deck.magvel_storage');
    if (Q.get('clamp') === 'stored') cg.position.copy(P(MS0.x, MS0.y, 1.6 - prof[0][1])); else cg.position.copy(P(CLP.x, CLP.y)); panel.add(cg); const cm = std({ color: 0x2a2b2e, roughness: 0.42, metalness: 0.55 });
    const pts = [[0, prof[0][1]], ...prof]; add(cg, lathe(pts, cm, 96));
    capDecal(cg, prof[10][0], prof[10][1], std({ map: brushedTex(512, 70, 40), roughness: 0.35, metalness: 0.7 }));
    const clampRing = decal(46, 46, (x) => { x.translate(23, 23); x.strokeStyle = '#8a8b90'; x.lineWidth = 0.35; x.beginPath(); x.arc(0, 0, 21.2, 0, 7); x.stroke();
      font(x, 1.9); x.fillStyle = '#d0d1d4'; x.textAlign = 'center'; x.textBaseline = 'middle';
      [['LIGHT', -2.3], ['HEAVY', -0.85]].forEach(([s, a0]) => [...s].forEach((ch, i) => { const a = a0 + i * 0.11; x.save(); x.translate(20.3 * Math.cos(a), 20.3 * Math.sin(a)); x.rotate(a + Math.PI / 2); x.fillText(ch, 0, 0); x.restore(); })); });
    clampRing.position.y = prof[7][1] + 0.03; cg.add(clampRing); }

  // ---------- tone arm (parametric, as in the sl-1200mk7 builder) ----------
  const TA = byType('tonearm'); const T = TA.tonearm; const pv = T.pivot; const H = val(T.arm_axis_h_mm); const tr = val(T.tube_dia_mm) / 2;
  const yaw = (parseFloat(Q.get('arm')) || 0) * Math.PI / 180;
  const arm = new THREE.Group(); arm.position.copy(P(pv.x, pv.y)); arm.rotation.y = -yaw; panel.add(arm);
  const A = (x, y, h) => new THREE.Vector3(x - pv.x, h, y - pv.y);
  const armMat = std({ color: 0x141416, roughness: 0.32, metalness: 0.6 });
  const curve = new THREE.CatmullRomCurve3(T.tube_path_rest_xy.points.map(([x, y]) => A(x, y, H)), false, 'centripetal');
  add(arm, new THREE.Mesh(new THREE.TubeGeometry(curve, 160, tr, 24, false), armMat));
  const rd = T.rear_stub.dir_xy; const rear = new THREE.Group(); rear.rotation.y = Math.atan2(rd[0], rd[1]); rear.position.y = H; arm.add(rear);
  const along = (m, z0, z1) => { m.rotation.x = Math.PI / 2; m.position.z = (z0 + z1) / 2; rear.add(m); m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  along(cyl(T.rear_stub.dia_mm / 2, T.rear_stub.dia_mm / 2, T.rear_stub.length_mm, armMat), -6, T.rear_stub.length_mm);
  const CW = T.counterweight; const c0 = val(CW.centre_behind_pivot_mm) - val(CW.length_mm) / 2; const cwr = val(CW.dia_mm) / 2; const cwMat = std({ color: 0x18191c, roughness: 0.36, metalness: 0.55 });
  const scaleCv = canvas(1024, 64); { const x = scaleCv.getContext('2d'); x.fillStyle = '#101113'; x.fillRect(0, 0, 1024, 64); x.fillStyle = '#e8e8ea'; font(x, 30);
    x.textAlign = 'center'; x.textBaseline = 'middle'; for (let i = 0; i < 40; i++) { const u = i / 40 * 1024; x.fillRect(u, 0, 3, i % 5 ? 14 : 24); if (i % 5 === 0) x.fillText(String((i / 5) * 0.5).replace(/\.0$/, ''), u + 10, 44); } }
  const scaleMat = std({ map: tex(scaleCv), roughness: 0.5, metalness: 0.3 });
  along(cyl(cwr * 0.84, cwr * 0.7, 4, [scaleMat, cwMat, cwMat], 64), c0 - 4, c0);
  const knM = std({ map: knurlTex(110, 6), roughness: 0.5, metalness: 0.5 });
  along(cyl(CW.pressure_ring.dia_mm / 2, CW.pressure_ring.dia_mm / 2, CW.pressure_ring.len_mm, [knM, cwMat, cwMat], 96), c0, c0 + CW.pressure_ring.len_mm);
  along(cyl(cwr, cwr, val(CW.length_mm) - CW.pressure_ring.len_mm - CW.end_cap.len_mm, cwMat, 96), c0 + CW.pressure_ring.len_mm, c0 + val(CW.length_mm) - CW.end_cap.len_mm);
  along(cyl(CW.end_cap.dia_mm / 2, CW.end_cap.dia_mm / 2 - 0.6, CW.end_cap.len_mm, [knM, cwMat, cwMat], 96), c0 + val(CW.length_mm) - CW.end_cap.len_mm, c0 + val(CW.length_mm));
  // gimbal yoke
  const GY = T.gimbal_yoke; const yoke = new THREE.Group(); yoke.rotation.y = -GY.yaw_deg * Math.PI / 180; arm.add(yoke);
  const off = GY.centre_offset_xy || [0, 0]; yoke.position.set(off[0], 0, off[1]);
  const ys = new THREE.Shape(); const yl = GY.len_mm / 2, yh0 = GY.bottom_h_mm || 28, yh1 = GY.top_h_mm; ys.moveTo(-yl, yh0); ys.lineTo(-yl + 4.5, yh0); ys.lineTo(-yl + 6, yh1 - 7); ys.quadraticCurveTo(0, yh1 - 4.5, yl - 6, yh1 - 7); ys.lineTo(yl - 4.5, yh0); ys.lineTo(yl, yh0); ys.lineTo(yl, yh1 - 6); ys.quadraticCurveTo(yl, yh1, yl - 6, yh1); ys.lineTo(-yl + 6, yh1); ys.quadraticCurveTo(-yl, yh1, -yl, yh1 - 6); ys.closePath();
  const yg = new THREE.ExtrudeGeometry(ys, { depth: GY.w_mm * 0.6 - 1.2, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelSegments: 3 }); yg.translate(0, 0, -(GY.w_mm * 0.6 - 1.2) / 2); add(yoke, new THREE.Mesh(yg, armMat));
  for (const sx of (GY.screws_local_x || [0])) { const sc2 = add(yoke, cyl(2.6, 2.6, 0.8, mat.chrome, 24)); sc2.position.set(sx, yh1 + 0.4, 0); }
  add(arm, cyl(6.5, 6.5, 16, armMat, 32)).position.set(0, H, 0);
  // head shell + locking nut
  const HS = T.headshell; const ha = val(T.headshell_axis_deg) * Math.PI / 180; const hs = new THREE.Group(); hs.position.copy(A(HS.root_xy[0], HS.root_xy[1], H)); hs.rotation.y = ha; arm.add(hs);
  const nut = add(hs, cyl(HS.nut_dia_mm / 2, HS.nut_dia_mm / 2, HS.nut_len_mm, [std({ map: knurlTex(48, 4, '#4a4b50'), roughness: 0.4, metalness: 0.7 }), armMat, armMat], 48)); nut.rotation.x = Math.PI / 2; nut.position.z = -HS.nut_len_mm / 2;
  const plateMat = std({ color: 0x2a2b2e, roughness: 0.35, metalness: 0.6 });
  const hsShape = new THREE.Shape(); const pw = HS.plate_w_mm / 2, plen = HS.plate_len_mm + 4;
  hsShape.moveTo(-5, 0); hsShape.lineTo(5, 0); hsShape.lineTo(pw, 14); hsShape.lineTo(pw, plen - 3); hsShape.quadraticCurveTo(pw, plen, pw - 3, plen); hsShape.lineTo(-pw + 3, plen); hsShape.quadraticCurveTo(-pw, plen, -pw, plen - 3); hsShape.lineTo(-pw, 14); hsShape.closePath();
  for (const sx of [-5.2, 5.2]) { const sp2 = new THREE.Path(); sp2.moveTo(sx - 1.4, 34); sp2.lineTo(sx - 1.4, 44); sp2.absarc(sx, 44, 1.4, Math.PI, 0, true); sp2.lineTo(sx + 1.4, 34); sp2.absarc(sx, 34, 1.4, 0, Math.PI, true); hsShape.holes.push(sp2); }
  const hg = new THREE.ExtrudeGeometry(hsShape, { depth: HS.plate_t_mm, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2 }); hg.rotateX(Math.PI / 2);
  const hpl = add(hs, new THREE.Mesh(hg, plateMat)); hpl.position.y = 1.4;
  for (const s of [-1, 1]) { const fl = add(hs, box(0.8, 4.5, HS.plate_len_mm - 14, plateMat)); fl.position.set(s * (pw - 0.4), -1.6, 14 + (HS.plate_len_mm - 14) / 2 - 2); }
  const conn = add(hs, box(10, 8, 12, plateMat)); conn.position.set(0, -1.5, 4);
  const fingerPts = [[-pw, 0.5, 30], [-pw - 6, 1.6, 26], [-pw - 13, 4.5, 21], [-pw - 17, 7.0, 19]].map(([x, y, z]) => new THREE.Vector3(x, y, z));
  add(hs, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(fingerPts), 24, 1.0, 8, false), plateMat));
  // arm base: well rim, height ring with its scale, turret, column
  const base = new THREE.Group(); base.position.copy(P(pv.x, pv.y)); panel.add(base);
  const BW = T.base_well; const wr = val(BW.dia_mm) / 2; add(base, lathe([[wr - 3.2, 0.03], [wr - 0.2, 0.03], [wr - 0.4, 0.9], [wr - 2.9, 0.9]], mat.satin, 120));
  add(base, lathe([[BW.rings_dia_mm[2] / 2, 0.05], [BW.rings_dia_mm[2] / 2 + 0.7, 0.05], [BW.rings_dia_mm[2] / 2 + 0.7, 0.8], [BW.rings_dia_mm[2] / 2, 0.8]], mat.satin, 120));
  const HR = T.height_ring; const hr = val(HR.dia_mm) / 2; const hh = val(HR.h_mm);
  const ringCv = canvas(1024, 1024); { const x = ringCv.getContext('2d'); x.fillStyle = '#121315'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); const k = 512 / hr; x.scale(k, k);
    x.fillStyle = '#e4e5e8'; for (let i = 0; i <= 12; i++) { const a = (-150 + i * 18) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(hr - 7.6, -0.18, i % 2 ? 1.2 : 2.2, 0.36); x.restore();
      if (i % 2 === 0) { const rr2 = hr - 10.2; x.save(); x.translate(rr2 * Math.cos(a), rr2 * Math.sin(a)); x.rotate(a + Math.PI / 2); font(x, 2.6); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(i === 0 ? '6mm' : String(6 - i / 2), 0, 0); x.restore(); } } }
  const ringTop = std({ map: tex(ringCv), roughness: 0.5, metalness: 0.3 }); const kn2 = knurlTex(170, 3);
  const hrm = add(base, cyl(hr, hr, hh, [std({ map: kn2, roughness: 0.5, metalness: 0.45 }), mat.satin, mat.satin], 160)); hrm.position.y = hh / 2; capDecal(base, hr, hh, ringTop);
  const TU = T.turret; add(base, lathe([[0, hh], [TU.dia_mm / 2 + 4, hh], [TU.dia_mm / 2 + 4, hh + 2.5], [0, hh + 2.5]], mat.satin, 96));
  add(base, lathe([[0, hh + 2.5], [TU.dia_mm / 2, hh + 2.5], [TU.dia_mm / 2, TU.h_mm - 2], [TU.dia_mm / 2 - 2, TU.h_mm], [0, TU.h_mm]], std({ color: 0x0e0e10, roughness: 0.4, metalness: 0.4 }), 64));
  add(base, lathe([[0, TU.h_mm], [8, TU.h_mm], [7, H - tr - 1], [0, H - tr - 1]], armMat, 32));
  // anti-skating dial
  const AS = ctl('tonearm.anti_skating'); const asg = new THREE.Group(); asg.position.copy(P(AS.x, AS.y, AS.base_z)); panel.add(asg);
  add(asg, lathe([[0, -AS.base_z], [AS.dia / 2 - 2, -AS.base_z], [AS.dia / 2 - 4, 0], [0, 0]], mat.satin, 64));
  const asCv = canvas(512, 512); { const x = asCv.getContext('2d'); x.fillStyle = '#141518'; x.fillRect(0, 0, 512, 512); x.translate(256, 256); const k = 256 / (AS.dia / 2); x.scale(k, k); x.fillStyle = '#f2f2f4';
    for (let i = 0; i <= 15; i++) { const a = (-200 + i * 14) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(AS.dia / 2 - 2.4, -0.12, i % 5 ? 1.0 : 1.8, 0.24); x.restore(); if (i % 5 === 0) { const r2 = AS.dia / 2 - 4.6; font(x, 2.1); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(i / 5 * 2), r2 * Math.cos(a), r2 * Math.sin(a)); } }
    x.beginPath(); x.arc(0, 0, 4.1, 0, 7); x.strokeStyle = '#55565b'; x.lineWidth = 0.4; x.stroke(); }
  const asm = add(asg, cyl(AS.dia / 2, AS.dia / 2, AS.h - AS.base_z, [std({ map: knurlTex(90, 3, '#44454a'), roughness: 0.45, metalness: 0.6 }), mat.satin, mat.satin], 96)); asm.position.y = (AS.h - AS.base_z) / 2;
  capDecal(asg, AS.dia / 2, AS.h - AS.base_z, std({ map: tex(asCv), roughness: 0.4, metalness: 0.5 }));
  // height lock with its tab
  const LK = ctl('tonearm.height_lock'); const lk = new THREE.Group(); lk.position.copy(P(LK.x, LK.y, hh)); panel.add(lk);
  add(lk, cyl(LK.dia / 2, LK.dia / 2, LK.h - hh, [std({ map: knurlTex(40, 2, '#55565b'), roughness: 0.45, metalness: 0.6 }), mat.satin, mat.satin], 48)).position.y = (LK.h - hh) / 2;
  const tab = add(lk, box(9, 2.2, 3.2, mat.satin)); tab.position.set(-8, LK.h - hh - 2.5, 0);
  // lifter lever with its capsule knob
  const CL = ctl('tonearm.lifter_lever'); const lv = [P(CL.x, CL.y, hh + 4), P(CL.x + 12, CL.y - 5, hh + 8), P(CL.tip.x - 9, CL.tip.y + 3.6, CL.h - 3), P(CL.tip.x - 4, CL.tip.y + 1.6, CL.h - 2.5)];
  add(panel, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(lv), 24, 1.6, 10, false), std({ color: 0x2a2b2e, roughness: 0.35, metalness: 0.7 })));
  const kd = new THREE.Vector3().subVectors(P(CL.tip.x, CL.tip.y), P(CL.x, CL.y)).normalize(); const knob = add(panel, new THREE.Mesh(new THREE.CapsuleGeometry(3.0, 12, 6, 16), mat.black));
  knob.position.copy(P(CL.tip.x - 1, CL.tip.y + 0.4, CL.h - 2.5)); knob.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), kd);
  add(panel, cyl(3.5, 3.5, hh + 4, mat.satin, 24)).position.copy(P(CL.x, CL.y, (hh + 4) / 2));
  // arm lift bar, arm rest + clamper
  const AL = T.arm_lift; const al = new THREE.Group(); al.position.copy(P(AL.x, AL.y)); panel.add(al);
  add(al, cyl(AL.dia_mm / 2, AL.dia_mm / 2, H - tr - 3, mat.satin, 32)).position.y = (H - tr - 3) / 2;
  const lb = add(al, box(4, 2, 16, mat.rubber)); lb.position.y = H - tr - 2.2;
  const AR = T.arm_rest; const ar = new THREE.Group(); ar.position.copy(P(AR.x, AR.y)); panel.add(ar);
  add(ar, lathe([[0, 0], [5.5, 0], [5.0, 3], [3.4, 6], [3.4, H - tr - 3], [0, H - tr - 3]], mat.satin, 32));
  const cr = add(ar, box(7, 4, 12, mat.satin)); cr.position.y = H - tr - 3;
  const clampM = add(ar, new THREE.Mesh(new THREE.TorusGeometry(tr + 1.2, 1.0, 8, 20, Math.PI * 1.1), mat.satin)); clampM.position.set(0, H, 0); clampM.rotation.set(0, Math.PI / 2, -0.05 * Math.PI);
  const clArm = add(ar, box(4, 2, 9, mat.satin)); clArm.position.set(0, H + tr + 1, -tr - 5);

  // ---------- tempo slider housing (raised rim, recessed floor, slot) ----------
  const PF = ctl('pitch.tempo_slider'); const es = PF.escutcheon; const [ex0, ey0, ex1, ey1] = es.rect;
  const rshape = (x0, y0, x1, y1, r) => { const s = new THREE.Shape(); s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.quadraticCurveTo(x1, y0, x1, y0 + r); s.lineTo(x1, y1 - r); s.quadraticCurveTo(x1, y1, x1 - r, y1); s.lineTo(x0 + r, y1); s.quadraticCurveTo(x0, y1, x0, y1 - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  const fr = rshape(ex0, ey0, ex1, ey1, es.r); const ii = es.inner_inset; const inner = rshape(ex0 + ii, ey0 + ii, ex1 - ii, ey1 - ii, Math.max(0.5, es.r - ii)); fr.holes.push(inner);
  const fg = new THREE.ExtrudeGeometry(fr, { depth: es.h, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2 }); fg.rotateX(Math.PI / 2); fg.translate(-W / 2, es.h, 0);
  add(panel, new THREE.Mesh(fg, std({ color: es.color, roughness: 0.45, metalness: 0.3 })));
  const floor = add(panel, box(ex1 - ex0 - 2 * ii, 0.5, ey1 - ey0 - 2 * ii, std({ color: 0x0d0d0f, roughness: 0.6 }))); floor.position.copy(P((ex0 + ex1) / 2, (ey0 + ey1) / 2, 0.25));
  const s2 = PF.slot; const trough = add(panel, box(s2.x1 - s2.x0 + 1.6, 0.1, 5.6, std({ color: 0x1a1b1e, roughness: 0.5 }))); trough.position.copy(P((s2.x0 + s2.x1) / 2, s2.y, 0.52));
  const slot = add(panel, box(s2.x1 - s2.x0, 0.1, s2.w, mat.hole)); slot.position.copy(P((s2.x0 + s2.x1) / 2, s2.y, 0.56));

  // ---------- lit parts: START/STOP ring, RESET and MOTOR OFF dots, pad rims, key labels ----------
  const SS = ctl('deck.start_stop'); add(panel, lathe([[SS.lit_ring.inner_dia / 2, 0.05], [SS.lit_ring.outer_dia / 2, 0.05], [SS.lit_ring.outer_dia / 2 - 0.3, 0.6], [SS.lit_ring.inner_dia / 2 + 0.3, 0.6]], lit(SS.lit_ring.color, 1.1), 96), false).position.copy(P(SS.x, SS.y));
  for (const id of ['pitch.reset_led', 'deck.motor_off_led']) { const c = ctl(id); add(panel, cyl(c.dia / 2, c.dia / 2, 0.2, mat.white, 32), false).position.copy(P(c.x, c.y, c.h + 0.05)); }
  for (const c of dossier.top_panel.controls.filter((q) => q.type === 'performance_pad')) {
    const [ow, od] = c.rim.outer, [iw, idd] = c.rim.inner; const s = rshape(-ow / 2, -od / 2, ow / 2, od / 2, 0.9); s.holes.push(rshape(-iw / 2, -idd / 2, iw / 2, idd / 2, 0.5));
    const g = new THREE.ShapeGeometry(s, 6); g.rotateX(-Math.PI / 2); const m = add(panel, new THREE.Mesh(g, lit(c.light, 2.4)), false); m.position.copy(P(c.x, c.y, c.h + 0.04)); m.renderOrder = 3;
    const hg2 = decal(c.w + 8, c.d + 8, (x) => { const g2 = x.createRadialGradient((c.w + 8) / 2, (c.d + 8) / 2, 2, (c.w + 8) / 2, (c.d + 8) / 2, (c.w + 8) / 2); g2.addColorStop(0, c.light + '80'); g2.addColorStop(1, c.light + '00'); x.fillStyle = g2; x.fillRect(0, 0, c.w + 8, c.d + 8); }, 8, { blending: THREE.AdditiveBlending });
    hg2.position.copy(P(c.x, c.y, 0.08)); panel.add(hg2); }
  const SH = ctl('pads.shift'); const shl = decal(8.4, 3.3, (x) => { x.fillStyle = '#e8e8ea'; x.fillRect(0, 0, 8.4, 3.3); txt(x, 'SHIFT', 4.2, 1.7, 2.3, 'center', '#141416', 700); }, 40); shl.position.copy(P(SH.x, SH.y, SH.h + 0.05)); panel.add(shl);
  const FE = ctl('pads.five_eight'); const fel = decal(8.6, 3.4, (x) => { x.fillStyle = '#242528'; x.fillRect(0, 0, 8.6, 3.4); x.strokeStyle = '#e8e8ea'; x.lineWidth = 0.35; x.strokeRect(0.3, 0.3, 8.0, 2.8); txt(x, '5-8', 4.3, 1.75, 2.3, 'center', '#e8e8ea', 700); }, 40); fel.position.copy(P(FE.x, FE.y, FE.h + 0.05)); panel.add(fel);

  // ---------- target illuminator (raised by default) and its switch cup ----------
  const up = Q.get('light') !== 'down'; const ig = new THREE.Group(); ig.position.copy(P(IL.x, IL.y)); panel.add(ig);
  add(ig, lathe([[IL.dia / 2, 0.02], [IL.bezel_dia / 2, 0.02], [IL.bezel_dia / 2, 0.6], [IL.dia / 2, 0.6]], mat.satin, 48));
  const brushedTop = std({ map: brushedTex(512, 110, 60), roughness: 0.3, metalness: 0.85 });
  if (up) { // a ribbed post with a brushed top and an LED window facing the platter (and a white one toward the stylus)
    const rib = canvas(64, 512); { const x = rib.getContext('2d'); x.fillStyle = '#17181b'; x.fillRect(0, 0, 64, 512); x.fillStyle = '#2c2d31'; for (let i = 0; i < 512; i += 8) x.fillRect(0, i, 64, 3); }
    const ribM = std({ map: tex(rib, [6, 1]), roughness: 0.45, metalness: 0.55 });
    const post = add(ig, cyl(IL.rod_dia / 2, IL.rod_dia / 2, IL.h, [ribM, brushedTop, mat.satin], 48)); post.position.y = IL.h / 2;
    const a2 = litA + Math.PI; const rr2 = IL.rod_dia / 2 + 0.05; const led = add(ig, box(0.3, 4.0, 1.6, lit(blue, 2.4)), false); led.position.set(rr2 * Math.cos(a2), IL.h - 5, rr2 * Math.sin(a2)); led.rotation.y = -a2;
    const da = Math.atan2(T.rest_stylus.y - IL.y, T.rest_stylus.x - IL.x); const led2 = add(ig, box(0.3, 2.0, 1.4, lit('#ffffff', 1.8)), false); led2.position.set(rr2 * Math.cos(da), IL.h - 4, rr2 * Math.sin(da)); led2.rotation.y = -da; }
  else { add(ig, cyl(IL.dia / 2, IL.dia / 2, IL.h_down, [mat.satin, brushedTop, mat.satin], 48)).position.y = IL.h_down / 2; }
  const SWc = ctl('deck.target_illuminator_switch'); add(panel, lathe([[SWc.hole_dia / 2, 0.02], [SWc.cup_dia / 2, 0.02], [SWc.cup_dia / 2 - 0.2, 0.5], [SWc.hole_dia / 2 + 0.2, 0.5]], mat.satin, 48)).position.copy(P(SWc.x, SWc.y));
  // Magvel Clamp storage seat
  const MS = ctl('deck.magvel_storage'); const ms = new THREE.Group(); ms.position.copy(P(MS.x, MS.y)); panel.add(ms);
  add(ms, lathe([[0, 0.02], [MS.dia / 2, 0.02], [MS.dia / 2, 1.0], [MS.dia / 2 - 0.8, 1.6], [0, 1.6]], mat.satin, 64));
  add(ms, lathe([[0, 1.6], [MS.post_dia / 2, 1.6], [MS.post_dia / 2, MS.h - 0.6], [MS.post_dia / 2 - 0.6, MS.h], [0, MS.h]], std({ color: 0x2a2b2e, roughness: 0.35, metalness: 0.7 }), 32));

  // ---------- faces: move the engine's face parts onto our inset walls; labels and recesses as decals ----------
  const ins = L.main_body.inset; const GND = dossier.rear_panel.controls.find((c) => c.id === 'rear.signal_gnd');
  for (const o of group.children) { if (!o.isGroup || o === panel) continue; const p = o.position;
    if (Math.abs(p.z - (D / 2 + 0.02)) < 0.005) p.z -= ins;
    else if (Math.abs(p.z - (-D / 2 - 0.02)) < 0.005) { p.z += rearF; if (Math.abs(p.x - (W / 2 - GND.x_rear_view)) < 0.05 && Math.abs(p.y - GND.z) < 0.05) o.visible = false; }
    else if (Math.abs(p.x - (-W / 2 - 0.02)) < 0.005) p.x += leftF; else if (Math.abs(p.x - (W / 2 + 0.02)) < 0.005) p.x -= ins; }
  { // SIGNAL GND: grey knurled thumb nut on a short post (the engine's ground terminal is a chrome post)
    const gk = new THREE.Group(); gk.position.set(W / 2 - GND.x_rear_view, GND.z, -D / 2 + rearF); gk.rotation.x = -Math.PI / 2; group.add(gk);
    const post = add(gk, cyl(2.2, 2.2, 2, mat.satin, 20)); post.position.y = 1;
    const nutG = add(gk, cyl(GND.dia / 2, GND.dia / 2, GND.protrude - 1.5, [std({ map: knurlTex(60, 3, '#8a8b90', '#3a3b3f'), roughness: 0.4, metalness: 0.7 }), std({ map: brushedTex(256, 150, 40), roughness: 0.3, metalness: 0.8 }), mat.satin], 48));
    nutG.position.y = 1.5 + (GND.protrude - 1.5) / 2; }
  const faceDecal = (side, u0, z0, u1, z1, draw, inset = ins, px = 16) => { // u along the face from the viewer's left; draw in (u, z-from-top) mm
    const w = u1 - u0, h = z1 - z0; const cv = canvas(Math.round(w * px), Math.round(h * px)); const x = cv.getContext('2d'); x.scale(px, px); draw(x, w, h);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex(cv), transparent: true, roughness: 0.7, depthWrite: false })); m.renderOrder = 2;
    const uc = (u0 + u1) / 2, zc = (z0 + z1) / 2;
    if (side === 'front') { m.position.set(-W / 2 + uc, zc, D / 2 - inset + 0.06); }
    if (side === 'rear') { m.position.set(W / 2 - uc, zc, -D / 2 + inset - 0.06); m.rotation.y = Math.PI; }
    if (side === 'left') { m.position.set(-W / 2 + inset - 0.06, zc, -D / 2 + uc); m.rotation.y = -Math.PI / 2; }
    group.add(m); return m; };
  // front: BRAKE recess, the three brake symbols and the label
  const BR = dossier.front_panel.controls[0]; const rc = BR.recess;
  faceDecal('front', rc.x0 - 2, 53.5, rc.x1 + 2, rc.z1 + 0.5, (x, w, h) => { const zt = (z) => rc.z1 + 0.5 - z; x.fillStyle = '#060607'; rr(x, 2, zt(rc.z1), 2 + rc.x1 - rc.x0, zt(rc.z0), 1.0); x.fill();
    x.strokeStyle = '#3a3b3f'; x.lineWidth = 0.3; rr(x, 2, zt(rc.z1), 2 + rc.x1 - rc.x0, zt(rc.z0), 1.0); x.stroke();
    txt(x, 'BRAKE', w / 2, zt(56.8), 2.2); });
  // rear: the I/O well, framed boxes, label bands
  const [wu0, wu1] = RW.x_rear_view;
  faceDecal('rear', wu0, RW.z0, wu1, RW.z1, (x, w, h) => { const U = (u) => u - wu0, Zt = (z) => RW.z1 - z; x.fillStyle = '#0b0b0c'; rr(x, 0, 0, w, h, 1.0); x.fill();
    for (const p of dossier.rear_panel.prints) { const r = p.rect_xz_rear_view; if (!r || p.kind === 'brand_mark') continue;
      if (p.kind === 'printed_frame') { x.strokeStyle = '#8e8f93'; x.lineWidth = 0.35; rr(x, U(r[0]), Zt(r[3]), U(r[2]), Zt(r[1]), 1.0); x.stroke(); }
      if (p.kind === 'printed_box') { x.fillStyle = '#e6e7ea'; x.fillRect(U(r[0]), Zt(r[3]), r[2] - r[0], r[3] - r[1]); txt(x, p.text, U((r[0] + r[2]) / 2), Zt((r[1] + r[3]) / 2) + 0.1, 2.0, 'center', '#0b0b0c', 700); } }
    for (const p of dossier.rear_panel.prints) if (p.kind === 'printed_text') txt(x, p.text, U(p.x_rear_view), Zt(p.z), 2.2);
    const pw2 = dossier.rear_panel.controls[0]; const cx = U(pw2.x_rear_view), cy = Zt(27.0); x.strokeStyle = '#e6e7ea'; x.lineWidth = 0.3; x.beginPath(); x.arc(cx, cy, 1.1, -1.1, 4.25); x.stroke(); x.beginPath(); x.moveTo(cx, cy - 1.5); x.lineTo(cx, cy); x.stroke();
    x.fillStyle = '#000'; x.fillRect(U(pw2.x_rear_view - pw2.frame.w / 2), Zt(pw2.z + pw2.frame.hgt / 2), pw2.frame.w, pw2.frame.hgt);
    const gx = U(146.7), gy = Zt(27.6); x.beginPath(); x.moveTo(gx, gy - 1.6); x.lineTo(gx, gy); x.moveTo(gx - 1.6, gy); x.lineTo(gx + 1.6, gy); x.moveTo(gx - 1.6, gy); x.lineTo(gx - 2.2, gy + 0.9); x.moveTo(gx, gy); x.lineTo(gx - 0.6, gy + 0.9); x.moveTo(gx + 1.6, gy); x.lineTo(gx + 1.0, gy + 0.9); x.stroke(); }, rearF);
  // left end: recess over the body and the set-back tray, the inlet plate, screws, lock icon and AC IN
  const leftDraw = (zTop) => (x, w, h) => { const Zt = (z) => zTop - z; x.fillStyle = '#08080a'; x.fillRect(0, 0, w, h); x.fillStyle = '#1a1b1e'; x.fillRect(LR.plate.y0 - LR.y0, 0, LR.plate.y1 - LR.plate.y0, h);
    const AC = dossier.left_panel.controls[1], KS = dossier.left_panel.controls[0];
    for (const sy of [AC.y - 19.9, AC.y + 20.2]) { x.fillStyle = '#2c2d31'; x.beginPath(); x.arc(sy - LR.y0, Zt(AC.z + 0.9), 1.9, 0, 7); x.fill(); x.strokeStyle = '#0a0a0b'; x.lineWidth = 0.3; x.beginPath(); x.moveTo(sy - LR.y0 - 1.2, Zt(AC.z + 0.9)); x.lineTo(sy - LR.y0 + 1.2, Zt(AC.z + 0.9)); x.moveTo(sy - LR.y0, Zt(AC.z + 0.9) - 1.2); x.lineTo(sy - LR.y0, Zt(AC.z + 0.9) + 1.2); x.stroke(); }
    txt(x, 'AC IN', AC.y - LR.y0, Zt(34.6), 2.4); const lx = KS.y - LR.y0, ly = Zt(41.0); x.fillStyle = '#d8d9dc'; x.fillRect(lx - 1.3, ly - 0.6, 2.6, 2.2); x.strokeStyle = '#d8d9dc'; x.lineWidth = 0.35; x.beginPath(); x.arc(lx, ly - 0.7, 0.9, Math.PI, 0); x.stroke(); };
  faceDecal('left', LR.y0, LR.z0, LR.y1, LR.z1, leftDraw(LR.z1), leftF);
}
