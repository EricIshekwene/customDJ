// extra.js for this direct-drive DJ turntable: shapes the engine does not have (platter with four strobe rows on a cone,
// a parametric S tone arm with its base, stepped lower body with corner pods, belly and a rear I/O bay, round feet,
// power dial with the strobe light, 45 adapter, target light, recessed pitch well, raised key bezels, optional dust cover).
// Everything is read from dossier.json. The tone arm builder uses only the `tonearm` block of the control with
// type "tonearm", so another turntable can reuse it with its own values (template: sl-1200mk7/model/extra.js).
// Query options: ?cover=1 (closed dust cover with its hinges), ?light=up (target light raised), ?arm=<deg> (swing the arm).
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const Q = new URLSearchParams(typeof location !== 'undefined' ? location.search : '');
  const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);
  const ctl = (id) => dossier.top_panel.controls.find((c) => c.id === id);
  const byType = (t) => dossier.top_panel.controls.find((c) => c.type === t);
  const B = dossier.body; const E = B.engine || {}; const M = B.measured;
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const BLUE = 0x3c6cff;
  const mat = {
    body: std({ color: E.body_color || '#1c1d20', roughness: 0.72, metalness: 0.05 }),
    top: std({ color: E.top_color || '#212225', roughness: 0.6, metalness: 0.08 }),
    satin: std({ color: 0x16171a, roughness: 0.45, metalness: 0.35 }),
    black: std({ color: 0x0c0c0e, roughness: 0.6, metalness: 0.1 }),
    hole: std({ color: 0x040405, roughness: 0.95 }),
    rubber: std({ color: 0x0e0e10, roughness: 0.95 }),
    chrome: std({ color: 0xd6d8dc, roughness: 0.16, metalness: 1 }),
    bright: std({ color: 0xe2e3e6, roughness: 0.26, metalness: 0.6, emissive: 0x505154, emissiveIntensity: 0.55 }),
    alu: std({ color: 0xc4c6ca, roughness: 0.3, metalness: 0.85 }),
    plate: std({ color: 0x0f1012, roughness: 0.6, metalness: 0.1 }),
    blueLit: std({ color: 0x0a1440, emissive: BLUE, emissiveIntensity: 1.7, roughness: 0.4 }),
    gold: std({ color: 0xc9a55a, roughness: 0.3, metalness: 1 }),
  };
  const add = (parent, m, sh = true) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = sh; o.receiveShadow = true; } }); parent.add(m); return m; };
  const lathe = (pts, m, seg = 96, p0 = 0, pl = Math.PI * 2) => { if (m && !Array.isArray(m)) m.side = THREE.DoubleSide; return new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg, p0, pl), m); };
  const cyl = (r0, r1, h, m, seg = 48) => new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m);
  const box = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  const P = (x, y, h = 0) => new THREE.Vector3(X(x), h, y); // a point in the panel group (deck mm, height above the top face)
  const G = (x, y, z) => new THREE.Vector3(X(x), z, Z(y)); // a point in the root group (deck mm, height above the desk)
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv, rep) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; };
  const decal = (wmm, dmm, draw, pxmm = 24, opts = {}) => {
    const cv = canvas(Math.round(wmm * pxmm), Math.round(dmm * pxmm)); const x = cv.getContext('2d'); x.scale(pxmm, pxmm); draw(x);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(wmm, dmm), new THREE.MeshStandardMaterial({ map: tex(cv), transparent: true, roughness: 0.6, depthWrite: false, ...opts }));
    m.rotation.x = -Math.PI / 2; m.renderOrder = 2; return m; };
  const font = (x, mm, wgt = 600) => { x.font = `${wgt} ${mm}px Helvetica, Arial, sans-serif`; };
  const knurlTex = (n = 72, rows = 8, light = '#3a3b40', dark = '#0b0b0d') => { const cv = canvas(n * 8, rows * 8); const x = cv.getContext('2d'); x.fillStyle = dark; x.fillRect(0, 0, cv.width, cv.height);
    for (let i = 0; i < n; i++) for (let j = 0; j < rows; j++) { const g = x.createLinearGradient(i * 8, 0, i * 8 + 8, 0); g.addColorStop(0, dark); g.addColorStop(0.45, light); g.addColorStop(1, dark); x.fillStyle = g; x.fillRect(i * 8 + 1, j * 8 + 1, 6, 6); }
    return tex(cv); };
  const brushedTex = (size = 512, base = 150, spread = 70) => { const cv = canvas(size, size); const x = cv.getContext('2d'); const c = size / 2;
    for (let a = 0; a < 360; a += 1) { const v = Math.round(base + spread * Math.cos((a * 2) * Math.PI / 180) * 0.6 + (Math.random() - 0.5) * 30); x.fillStyle = `rgb(${v},${v},${v + 3})`;
      x.beginPath(); x.moveTo(c, c); x.arc(c, c, c, a * Math.PI / 180, (a + 1.2) * Math.PI / 180); x.fill(); } return tex(cv); };
  const txt = (x, s, cx, cy, mm, al = 'center', col = '#e4e5e8', wgt = 600) => { font(x, mm, wgt); x.fillStyle = col; x.textAlign = al; x.textBaseline = 'middle'; x.fillText(s, cx, cy); };
  const capDecal = (parent, r, h, m) => { const c2 = new THREE.Mesh(new THREE.CircleGeometry(r, 96), m); c2.rotation.x = -Math.PI / 2; c2.position.y = h + 0.02; parent.add(c2); return c2; };

  // ---------- hide the engine's plain body box and cylinder feet: replaced below ----------
  for (const o of [...group.children]) {
    const g = o.geometry && o.geometry.parameters;
    if (o.isMesh && o.geometry) { o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox; const sx = o.scale.x, sz = o.scale.z;
      if ((Math.abs((bb.max.x - bb.min.x) * sx - W) < 0.6 && Math.abs((bb.max.z - bb.min.z) * sz - D) < 0.6)) o.visible = false; }
    if (o.isMesh && o.geometry.type === 'CylinderGeometry' && g && Math.abs(g.radiusTop * o.scale.x - val(B.feet.diameter_mm) / 2) < 0.6) o.visible = false;
  }

  // ---------- body: top plate, upper shell, skirt, corner pods, belly, rear bay ----------
  const R = dossier.rear_panel; const BY = R.bay; const bd = val(BY.depth_mm, 12);
  const rr = (s, x0, y0, x1, y1, r, notch) => { // rounded rect, optional rear notch [nx0, nx1, ny]
    s.moveTo(x0 + r, y0); if (notch) { s.lineTo(notch[0], y0); s.lineTo(notch[0], notch[2]); s.lineTo(notch[1], notch[2]); s.lineTo(notch[1], y0); }
    s.lineTo(x1 - r, y0); s.quadraticCurveTo(x1, y0, x1, y0 + r); s.lineTo(x1, y1 - r); s.quadraticCurveTo(x1, y1, x1 - r, y1); s.lineTo(x0 + r, y1); s.quadraticCurveTo(x0, y1, x0, y1 - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  const slab = (x0, y0, x1, y1, z0, z1, m, r = 2, notch = null, bevel = 0) => { const s = rr(new THREE.Shape(), x0 + bevel, y0 + bevel, x1 - bevel, y1 - bevel, Math.max(0.3, r - bevel), notch);
    const g = new THREE.ExtrudeGeometry(s, { depth: z1 - z0 - 2 * bevel, bevelEnabled: bevel > 0, bevelThickness: bevel, bevelSize: bevel, bevelSegments: 3, curveSegments: 6 });
    g.rotateX(Math.PI / 2); g.translate(-W / 2, z1 - bevel, -D / 2); return add(group, new THREE.Mesh(g, m)); };
  const tp = val(M.top_plate_band_mm, 5.6); const US = M.upper_shell; const LB = M.lower_body; const rad = val(B.silhouette_top.corner_radius_mm, 2);
  slab(0, 0, W, D, TOP - tp, TOP, mat.top, rad, null, 1.2);
  slab(0.3, 0.3, W - 0.3, D - 0.3, BY.z1, TOP - tp + 0.4, mat.body, rad);
  slab(0.3, 0.3, W - 0.3, D - 0.3, US.z0, BY.z1, mat.body, rad, [BY.x0, BY.x1, bd]);
  const SK = LB.skirt; slab(SK.inset_mm, SK.inset_mm, W - SK.inset_mm, D - SK.inset_mm, SK.z0, SK.z1, mat.body, 3, [BY.x0, BY.x1, bd]);
  const CPd = LB.corner_pods; for (const f of B.feet.centres_mm) { const left = f.x < W / 2; const x0 = left ? CPd.x0 : W - CPd.x1, x1 = left ? CPd.x1 : W - CPd.x0;
    const y0 = Math.max(CPd.inset_mm, f.y - 34), y1 = Math.min(D - CPd.inset_mm, f.y + 34); slab(x0, y0, x1, y1, CPd.z0, CPd.z1, mat.body, 6); }
  const BL = LB.belly; slab(BL.x0, SK.inset_mm, BL.x1, BL.y1 + 30, BY.z0, BL.z1, mat.body, 4, [BY.x0, BY.x1, bd]);
  slab(BL.x0, SK.inset_mm + 4, BL.x1, BL.y1 + 26, BL.z0, BY.z0, mat.body, 4);
  slab(BL.low_part.x0, SK.inset_mm + 8, BL.low_part.x1, BL.y1 + 20, BL.low_part.z0, BL.z0 + 0.2, mat.body, 3);
  // ribbed finger grips under the overhanging shell at both ends
  for (const s of [0, 1]) for (let y = 70; y <= 282; y += 6) { const rib = add(group, box(SK.inset_mm - 0.6, 5, 1.2, mat.body)); rib.position.copy(G(s ? W - SK.inset_mm / 2 - 0.3 : SK.inset_mm / 2 + 0.3, y, SK.z1 - 2.5)); }
  // rear bay: plates on the back wall, labels, screws; engine sockets moved back onto the plates
  const rearDecal = (wmm, hmm, cx, cz, yback, draw, pxmm = 20) => { const m = decal(wmm, hmm, draw, pxmm, { color: 0xffffff }); m.rotation.set(0, Math.PI, 0); m.position.copy(G(cx, yback, cz)); group.add(m); return m; };
  for (const PLt of R.plates) { const pl = add(group, box(PLt.x1 - PLt.x0, PLt.z1 - PLt.z0, 1.2, mat.plate)); pl.position.copy(G((PLt.x0 + PLt.x1) / 2, bd - 0.6, (PLt.z0 + PLt.z1) / 2)); }
  const bayWall = add(group, box(BY.x1 - BY.x0, BY.z1 - BY.z0, 0.6, std({ color: 0x0a0a0c, roughness: 0.8 }))); bayWall.position.copy(G((BY.x0 + BY.x1) / 2, bd + 0.3, (BY.z0 + BY.z1) / 2));
  for (const PLt of R.plates) rearDecal(PLt.x1 - PLt.x0, PLt.z1 - PLt.z0, (PLt.x0 + PLt.x1) / 2, (PLt.z0 + PLt.z1) / 2, bd - 1.25, (x) => { // seen from behind: u = x1 - x
    const u = (xx) => PLt.x1 - xx, zz = (z) => PLt.z1 - z;
    for (const p of R.prints) { if (p.kind === 'printed_text' && p.x > PLt.x0 && p.x < PLt.x1) txt(x, p.text, u(p.x), zz(p.z), 2.4); }
    const sc = R.prints.find((p) => p.id === 'rear.screws'); for (const [sx, sz] of sc.points_xz) if (sx > PLt.x0 && sx < PLt.x1) { x.fillStyle = '#5a5b60'; x.beginPath(); x.arc(u(sx), zz(sz), sc.dia / 2 - 0.6, 0, 7); x.fill();
      x.strokeStyle = '#1a1a1c'; x.lineWidth = 0.5; x.beginPath(); x.moveTo(u(sx) - 1.6, zz(sz)); x.lineTo(u(sx) + 1.6, zz(sz)); x.moveTo(u(sx), zz(sz) - 1.6); x.lineTo(u(sx), zz(sz) + 1.6); x.stroke(); } });
  for (const o of group.children) { if (o.isGroup && o !== panel && Math.abs(o.position.z - (-D / 2 - 0.02)) < 0.01) o.position.z += bd - 1.2; } // rear sockets only (the panel group sits at -D/2)
  // rear labels and hinge-holder pockets on the upper shell
  for (const p of R.prints) if (p.kind === 'printed_box') { const lb = add(group, box(p.x1 - p.x0, p.z1 - p.z0, 0.3, std({ color: p.color, roughness: 0.7 }))); lb.position.copy(G((p.x0 + p.x1) / 2, 0.15, (p.z0 + p.z1) / 2)); }
  for (const hh of R.hinge_holders) { const cx = (hh.flange_x0 + hh.flange_x1) / 2; const pk = add(group, box(hh.flange_x1 - hh.flange_x0, hh.z1 - hh.z0, 0.4, std({ color: 0x0b0b0d, roughness: 0.8 }))); pk.position.copy(G(cx, 0.2, (hh.z0 + hh.z1) / 2));
    const sl = add(group, box(hh.slot.w, hh.slot.h, 0.5, mat.hole)); sl.position.copy(G(cx, 0.3, hh.z1 - hh.slot.h / 2 - 1));
    for (const s of hh.screws) { const sc = add(group, cyl(2.6, 2.6, 0.8, mat.satin, 20)); sc.rotation.x = Math.PI / 2; sc.position.copy(G(cx + s.dx, 0.0, s.z)); } }

  // ---------- feet: rubber pad, round body, domed neck ----------
  const F = B.feet;
  for (const f of F.centres_mm) { const o = new THREE.Group(); o.position.copy(G(f.x, f.y, 0));
    o.add(lathe([[0, 0], [F.pad.dia / 2, 0], [F.pad.dia / 2 + 1, F.pad.z1], [0, F.pad.z1]], mat.rubber, 64));
    o.add(lathe([[0, F.ring.z0], [F.ring.dia / 2 - 1.2, F.ring.z0], [F.ring.dia / 2, F.ring.z0 + 1.5], [F.ring.dia / 2, F.ring.z1 - 2], [F.ring.dia / 2 - 2.5, F.ring.z1], [0, F.ring.z1]], std({ color: 0x141416, roughness: 0.55, metalness: 0.15 }), 96));
    o.add(lathe([[0, F.neck.z0], [F.neck.dia_bottom / 2, F.neck.z0], [F.neck.dia_bottom / 2 - 3, F.neck.z0 + 2.5], [F.neck.dia_top / 2, F.neck.z1], [0, F.neck.z1]], mat.satin, 64));
    add(group, o); }

  // ---------- platter, strobe dots, felt mat, spindle ----------
  const PL = byType('turntable_platter'); const rim = PL.rim; const g0 = new THREE.Group(); g0.position.copy(P(PL.x, PL.y)); panel.add(g0);
  const platMat = std({ color: PL.platter_color || '#151517', roughness: 0.42, metalness: 0.55 });
  add(g0, lathe([[rim.bottom_r - 4, rim.edge_h[0]], [rim.bottom_r, rim.edge_h[0]], [rim.bottom_r, rim.edge_h[1]], [rim.chamfer_r, rim.chamfer_h]], mat.bright, 220));
  add(g0, lathe([[rim.chamfer_r, rim.chamfer_h], [rim.cone_top_r, rim.cone_top_h]], platMat, 220));
  add(g0, lathe([[rim.cone_top_r, rim.cone_top_h], [rim.top_r, rim.top_h], [rim.top_r - 0.3, rim.top_h]], mat.bright, 220));
  const SM = PL.slipmat; const matBot = SM.top_h - SM.thickness;
  add(g0, lathe([[rim.top_r - 0.3, rim.top_h], [SM.dia / 2 + 0.6, rim.top_h], [SM.dia / 2 + 0.6, matBot], [0, matBot]], platMat, 200));
  const slope = [rim.chamfer_r - rim.cone_top_r, rim.chamfer_h - rim.cone_top_h]; const sl = Math.hypot(...slope); const nrm = new THREE.Vector3(-slope[1] / sl, slope[0] / sl, 0);
  const sc = PL.strobe; const strobe = ctl('deck.strobe_light'); const litA = Math.atan2(strobe.y - PL.y, strobe.x - PL.x); const glow2 = strobe.second_glow; const litB = glow2 ? Math.atan2(glow2.y - PL.y, glow2.x - PL.x) : 0;
  const dotMat = std({ color: PL.dot_color || '#d4d5d8', roughness: 0.18, metalness: 0.75, emissive: 0x6c6e72, emissiveIntensity: 0.5 });
  const dotLit = std({ color: 0x8aa8ff, roughness: 0.2, metalness: 0.3, emissive: BLUE, emissiveIntensity: 1.9 });
  const disc = new THREE.CircleGeometry(0.5, 14); const all = [];
  for (const row of sc.rows) { const tt = (row.r_top_view - rim.cone_top_r) / slope[0]; const h = rim.cone_top_h + tt * slope[1]; const r = row.r_top_view;
    for (let i = 0; i < row.count; i++) { const a = (i + 0.5) / row.count * Math.PI * 2; const da = Math.abs(((a - litA + Math.PI * 3) % (Math.PI * 2)) - Math.PI);
      const db = glow2 ? Math.abs(((a - litB + Math.PI * 3) % (Math.PI * 2)) - Math.PI) : 9;
      all.push({ a, r, h, s: row.dot_mm, lit: da < 0.22 + 0.05 * Math.random() || db < 0.09 + 0.03 * Math.random() }); } }
  for (const lit of [false, true]) { const list = all.filter((q) => q.lit === lit); const im = new THREE.InstancedMesh(disc, lit ? dotLit : dotMat, list.length); const m4 = new THREE.Matrix4(); const q4 = new THREE.Quaternion(); const zA = new THREE.Vector3(0, 0, 1);
    list.forEach((q, i) => { const n = new THREE.Vector3(nrm.x * Math.cos(q.a), nrm.y, nrm.x * Math.sin(q.a)); q4.setFromUnitVectors(zA, n);
      m4.compose(new THREE.Vector3(q.r * Math.cos(q.a), q.h, q.r * Math.sin(q.a)).addScaledVector(n, 0.04), q4, new THREE.Vector3(q.s, q.s, 1)); im.setMatrixAt(i, m4); });
    im.renderOrder = 1; g0.add(im); }
  const mcv = canvas(2048, 2048); { const x = mcv.getContext('2d'); x.fillStyle = SM.color; x.fillRect(0, 0, 2048, 2048);
    const im = x.getImageData(0, 0, 2048, 2048); for (let i = 0; i < im.data.length; i += 4) { const n = (Math.random() - 0.5) * 18; im.data[i] += n; im.data[i + 1] += n; im.data[i + 2] += n; } x.putImageData(im, 0, 0);
    const k = 1024 / (SM.dia / 2); x.strokeStyle = '#2c2c2f'; x.lineWidth = 0.6 * k; x.beginPath(); x.arc(1024, 1024, SM.inner_ring_dia / 2 * k, 0, 7); x.stroke(); }
  const matTop = std({ map: tex(mcv), roughness: 0.97 }); const mat2 = cyl(SM.dia / 2, SM.dia / 2, SM.thickness, [std({ color: SM.color, roughness: 0.97 }), matTop, matTop], 160); mat2.position.y = SM.top_h - SM.thickness / 2; add(g0, mat2);
  const sp = ctl('deck.spindle'); add(g0, lathe([[0, SM.top_h], [sp.dia / 2 + 1.6, SM.top_h], [sp.dia / 2 + 1.0, SM.top_h + 0.8], [sp.dia / 2, SM.top_h + 0.9], [sp.dia / 2, sp.h - 4.5], [sp.dia / 2 - 0.5, sp.h - 3.2], [0.5, sp.h - 0.2], [0, sp.h]], mat.chrome, 40));

  // ---------- tone arm (parametric) ----------
  const TA = byType('tonearm'); const T = TA.tonearm; const pv = T.pivot; const H = val(T.arm_axis_h_mm); const tr = val(T.tube_dia_mm) / 2;
  const yaw = (parseFloat(Q.get('arm')) || 0) * Math.PI / 180;
  const arm = new THREE.Group(); arm.position.copy(P(pv.x, pv.y)); arm.rotation.y = -yaw; panel.add(arm);
  const A = (x, y, h) => new THREE.Vector3(x - pv.x, h, y - pv.y);
  const armMat = std({ color: 0x141416, roughness: 0.3, metalness: 0.6 });
  const curve = new THREE.CatmullRomCurve3(T.tube_path_rest_xy.points.map(([x, y]) => A(x, y, H)), false, 'centripetal');
  add(arm, new THREE.Mesh(new THREE.TubeGeometry(curve, 160, tr, 24, false), armMat));
  const rd = T.rear_stub.dir_xy; const rear = new THREE.Group(); rear.rotation.y = Math.atan2(rd[0], rd[1]); rear.position.y = H; arm.add(rear);
  const along = (m, z0, z1) => { m.rotation.x = Math.PI / 2; m.position.z = (z0 + z1) / 2; rear.add(m); m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  along(cyl(T.rear_stub.dia_mm / 2, T.rear_stub.dia_mm / 2, T.rear_stub.length_mm, armMat), -6, T.rear_stub.length_mm);
  const CW = T.counterweight; const cwl = val(CW.length_mm); const c0 = val(CW.centre_behind_pivot_mm) - cwl / 2; const cwr = val(CW.dia_mm) / 2;
  const cwBody = std({ map: brushedTex(256, 200, 25), color: 0xe4e6ea, roughness: 0.28, metalness: 0.75, emissive: 0x3a3b3e, emissiveIntensity: 0.4 }); const cwBlack = std({ color: 0x141416, roughness: 0.4, metalness: 0.5 });
  const scaleCv = canvas(1024, 64); { const x = scaleCv.getContext('2d'); x.fillStyle = '#101113'; x.fillRect(0, 0, 1024, 64); x.fillStyle = '#e8e8ea'; font(x, 30);
    x.textAlign = 'center'; x.textBaseline = 'middle'; for (let i = 0; i < 40; i++) { const u = i / 40 * 1024; x.fillRect(u, 0, 3, i % 5 ? 14 : 24); if (i % 5 === 0) x.fillText(String((i / 5) * 0.5).replace(/\.0$/, ''), u + 10, 44); } }
  const PRg = CW.pressure_ring; along(cyl(PRg.dia_mm / 2, PRg.dia_mm / 2, PRg.len_mm, [std({ map: tex(scaleCv), roughness: 0.5, metalness: 0.3 }), cwBlack, cwBlack], 96), c0, c0 + PRg.len_mm);
  along(cyl(cwr, cwr, cwl - PRg.len_mm - CW.end_cap.len_mm, [cwBody, cwBlack, cwBlack], 96), c0 + PRg.len_mm, c0 + cwl - CW.end_cap.len_mm);
  along(lathe([[0, 0], [CW.end_cap.dia_mm / 2 + 2, 0], [CW.end_cap.dia_mm / 2, CW.end_cap.len_mm - 1.5], [CW.end_cap.dia_mm / 2 - 2, CW.end_cap.len_mm], [0, CW.end_cap.len_mm]], cwBlack, 64), c0 + cwl - CW.end_cap.len_mm, c0 + cwl - CW.end_cap.len_mm).rotation.x = Math.PI / 2;
  const GY = T.gimbal_yoke; const yoke = new THREE.Group(); yoke.rotation.y = -GY.yaw_deg * Math.PI / 180; arm.add(yoke);
  const off = GY.centre_offset_xy || [0, 0]; yoke.position.set(off[0], 0, off[1]);
  const ys = new THREE.Shape(); const yl = GY.len_mm / 2, yh0 = GY.bottom_h_mm || 28, yh1 = GY.top_h_mm; ys.moveTo(-yl, yh0); ys.lineTo(yl, yh0); ys.lineTo(yl, yh1 - 4); ys.quadraticCurveTo(yl, yh1, yl - 4, yh1); ys.lineTo(-yl + 4, yh1); ys.quadraticCurveTo(-yl, yh1, -yl, yh1 - 4); ys.closePath();
  const yg = new THREE.ExtrudeGeometry(ys, { depth: GY.w_mm - 1.2, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelSegments: 3 }); yg.translate(0, 0, -(GY.w_mm - 1.2) / 2); add(yoke, new THREE.Mesh(yg, armMat));
  for (const sx of (GY.screws_local_x || [0])) { const s2 = add(yoke, cyl(2.8, 2.8, 0.8, mat.chrome, 24)); s2.position.set(sx, yh1 + 0.4, 0); const hx = add(yoke, cyl(1.3, 1.3, 0.3, mat.black, 6)); hx.position.set(sx, yh1 + 0.85, 0); }
  // head shell, locking ring, cartridge
  const HS = T.headshell; const ha = val(T.headshell_axis_deg) * Math.PI / 180; const hs = new THREE.Group(); hs.position.copy(A(HS.root_xy[0], HS.root_xy[1], H)); hs.rotation.y = ha; arm.add(hs);
  const nut = add(hs, cyl(HS.nut_dia_mm / 2, HS.nut_dia_mm / 2, HS.nut_len_mm, [std({ map: knurlTex(48, 5, '#4a4b50'), roughness: 0.4, metalness: 0.7 }), armMat, armMat], 48)); nut.rotation.x = Math.PI / 2; nut.position.z = -HS.nut_len_mm / 2;
  const plateMat = std({ color: 0x1a1b1e, roughness: 0.35, metalness: 0.55 });
  const hsShape = new THREE.Shape(); const pw = HS.plate_w_mm / 2, plen = HS.plate_len_mm;
  hsShape.moveTo(-5, 0); hsShape.lineTo(5, 0); hsShape.lineTo(pw, 12); hsShape.lineTo(pw, plen - 3); hsShape.quadraticCurveTo(pw, plen, pw - 3, plen); hsShape.lineTo(-pw + 3, plen); hsShape.quadraticCurveTo(-pw, plen, -pw, plen - 3); hsShape.lineTo(-pw, 12); hsShape.closePath();
  for (const sx of [-6.4, 6.4]) { const sp2 = new THREE.Path(); sp2.moveTo(sx - 1.4, 30); sp2.lineTo(sx - 1.4, 40); sp2.absarc(sx, 40, 1.4, Math.PI, 0, true); sp2.lineTo(sx + 1.4, 30); sp2.absarc(sx, 30, 1.4, 0, Math.PI, true); hsShape.holes.push(sp2); }
  const hg = new THREE.ExtrudeGeometry(hsShape, { depth: HS.plate_t_mm, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2 }); hg.rotateX(Math.PI / 2);
  const hpl = add(hs, new THREE.Mesh(hg, plateMat)); hpl.position.y = 1.6;
  for (const s of [-1, 1]) { const fl = add(hs, box(0.8, 4.5, plen - 14, plateMat)); fl.position.set(s * (pw - 0.4), -1.6, 12 + (plen - 14) / 2 - 1); }
  const conn = add(hs, box(10, 8, 12, plateMat)); conn.position.set(0, -1.5, 4);
  const fingerPts = [[pw, 0.5, 30], [pw + 7, 1.5, 33], [pw + 14, 4.0, 35], [pw + 17, 6.0, 35.5]].map(([x, y, z]) => new THREE.Vector3(x, y, z));
  add(hs, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(fingerPts), 24, 1.1, 8, false), plateMat));
  for (const sx of [-6.4, 6.4]) { const sc3 = add(hs, cyl(1.6, 1.6, 0.6, mat.chrome, 16)); sc3.position.set(sx, 1.9, 36); }
  const cart = new THREE.Group(); cart.position.set(0, -1.1, 36); hs.add(cart); const cb = add(cart, box(16, 9.5, 24, std({ color: 0x111113, roughness: 0.5 }))); cb.position.set(0, -4.8, -2);
  const side = add(cart, box(16.2, 6, 10, mat.alu)); side.position.set(0, -6.5, -8);
  const stylusHouse = add(cart, box(15, 7, 11, std({ color: 0x1d3cc8, roughness: 0.15, metalness: 0.1, transparent: true, opacity: 0.85 }))); stylusHouse.position.set(0, -8.5, 6.5); stylusHouse.rotation.x = 0.25;
  // arm base: height adjustment dial with scale, well, speckled ring, turret, column
  const base = new THREE.Group(); base.position.copy(P(pv.x, pv.y)); panel.add(base);
  const HR = T.height_ring; const hro = val(HR.dia_mm) / 2, hri = val(HR.inner_dia_mm) / 2; const hh = val(HR.h_mm);
  const ringCv = canvas(1024, 1024); { const x = ringCv.getContext('2d'); x.fillStyle = '#1a1b1e'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); const k = 512 / hro; x.scale(k, k);
    x.fillStyle = '#e4e5e8'; const marks = [['6mm', 200], ['4', 240], ['2', 280], ['1', 310], ['0', 340]];
    for (let i = 0; i <= 14; i++) { const a = (200 + i * 10) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(hro - 4.2, -0.2, i % 2 ? 1.4 : 2.6, 0.4); x.restore(); }
    for (const [s, deg] of marks) { const a = deg * Math.PI / 180; const r2 = hro - 7.0; x.save(); x.translate(r2 * Math.cos(a), r2 * Math.sin(a)); x.rotate(a + Math.PI / 2); font(x, 2.6); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(s, 0, 0); x.restore(); }
    const s = 'HEIGHT ADJUST'; font(x, 2.0); [...s].forEach((ch, i) => { const a = (62 - i * 1.9) * Math.PI / 180; const r2 = hro - 5.2; x.save(); x.translate(r2 * Math.cos(a), r2 * Math.sin(a)); x.rotate(a - Math.PI / 2); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(ch, 0, 0); x.restore(); }); }
  const ringTop = std({ map: tex(ringCv), roughness: 0.5, metalness: 0.25 });
  const ringGeo = new THREE.RingGeometry(hri, hro, 160, 1); const rtop = new THREE.Mesh(ringGeo, ringTop); // map the ring texture by position
  { const uv = ringGeo.attributes.uv, pos = ringGeo.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, pos.getX(i) / (2 * hro) + 0.5, pos.getY(i) / (2 * hro) + 0.5); }
  rtop.rotation.x = -Math.PI / 2; rtop.position.y = hh + 0.02; add(base, rtop);
  add(base, lathe([[hri, 0], [hri, hh], [hro - 0.8, hh], [hro, hh - 0.8], [hro, 0]], std({ color: 0x1c1d20, roughness: 0.55, metalness: 0.2 }), 160));
  add(base, lathe([[0, 0.05], [hri, 0.05]], std({ color: 0x0b0b0d, roughness: 0.7 }), 96));
  const spk = canvas(1024, 64); { const x = spk.getContext('2d'); x.fillStyle = '#1a1a1c'; x.fillRect(0, 0, 1024, 64); for (let i = 0; i < 2600; i++) { const v = 90 + Math.random() * 140; x.fillStyle = `rgb(${v},${v},${v})`; x.fillRect(Math.random() * 1024, Math.random() * 64, 1.4, 1.4); } }
  const spkM = std({ map: tex(spk, [6, 1]), roughness: 0.4, metalness: 0.6 });
  const ring2 = add(base, cyl(T.base_well.rings_dia_mm[1] / 2, T.base_well.rings_dia_mm[1] / 2, 2.2, [spkM, std({ color: 0x1c1c1f, roughness: 0.5, metalness: 0.4 }), mat.satin], 120)); ring2.position.y = 1.1;
  add(base, lathe([[0, 2.2], [T.base_well.rings_dia_mm[0] / 2, 2.2], [T.base_well.rings_dia_mm[0] / 2, 4.0], [T.base_well.rings_dia_mm[0] / 2 - 1, 4.6], [0, 4.6]], std({ color: 0x101113, roughness: 0.45, metalness: 0.3 }), 120));
  const TU = T.turret; add(base, lathe([[0, 4.6], [TU.dia_mm / 2, 4.6], [TU.dia_mm / 2, TU.h_mm - 2], [TU.dia_mm / 2 - 2, TU.h_mm], [0, TU.h_mm]], std({ color: 0x0e0e10, roughness: 0.4, metalness: 0.4 }), 64));
  add(base, lathe([[0, TU.h_mm], [8, TU.h_mm], [7, H - tr - 1], [0, H - tr - 1]], armMat, 32));
  // anti-skate dial, height lock, lift lever, curved lift bar, rest with clamp
  const AS = ctl('tonearm.anti_skate'); const asg = new THREE.Group(); asg.position.copy(P(AS.x, AS.y, AS.base_z)); panel.add(asg);
  add(asg, lathe([[0, -AS.base_z], [AS.dia / 2 + 1.5, -AS.base_z], [AS.dia / 2 + 1.5, 0], [0, 0]], std({ color: 0x101113, roughness: 0.45, metalness: 0.3 }), 64));
  const asCv = canvas(512, 512); { const x = asCv.getContext('2d'); x.fillStyle = '#111214'; x.fillRect(0, 0, 512, 512); x.translate(256, 256); const k = 256 / (AS.dia / 2); x.scale(k, k); x.fillStyle = '#f2f2f4';
    for (let i = 0; i <= 28; i++) { const a = (-230 + i * 10) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(AS.dia / 2 - 1.8, -0.1, i % 4 ? 0.9 : 1.6, 0.2); x.restore(); if (i % 4 === 0) { const r2 = AS.dia / 2 - 3.4; font(x, 1.7); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(i / 4), r2 * Math.cos(a), r2 * Math.sin(a)); } }
    const s = 'ANTI-SKATING'; font(x, 1.4); [...s].forEach((ch, i) => { const a = (-150 + i * 10) * Math.PI / 180; const r2 = 4.6; x.save(); x.translate(r2 * Math.cos(a), r2 * Math.sin(a)); x.rotate(a + Math.PI / 2); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(ch, 0, 0); x.restore(); }); }
  const asm = add(asg, cyl(AS.dia / 2, AS.dia / 2, AS.h - AS.base_z, [std({ map: knurlTex(90, 3, '#44454a'), roughness: 0.45, metalness: 0.6 }), mat.satin, mat.satin], 96)); asm.position.y = (AS.h - AS.base_z) / 2;
  capDecal(asg, AS.dia / 2, AS.h - AS.base_z, std({ map: tex(asCv), roughness: 0.4, metalness: 0.4 }));
  const LK = ctl('tonearm.height_lock'); const lk = new THREE.Group(); lk.position.copy(P(LK.x, LK.y, LK.base_z)); panel.add(lk);
  add(lk, cyl(LK.dia / 2 + 1.5, LK.dia / 2 + 1.5, LK.base_z, mat.satin, 32)).position.y = -LK.base_z / 2;
  add(lk, cyl(LK.dia / 2, LK.dia / 2, LK.h - LK.base_z, [std({ map: knurlTex(40, 2, '#55565b'), roughness: 0.45, metalness: 0.6 }), std({ map: brushedTex(256, 160, 40), roughness: 0.3, metalness: 0.85 }), mat.satin], 48)).position.y = (LK.h - LK.base_z) / 2;
  const lkl = decal(6, 6, (x) => { x.fillStyle = '#1a1a1c'; x.fillRect(2.6, 0.5, 0.8, 5); txt(x, 'LOCK', 3, 3, 1.1, 'center', '#1a1a1c', 700); }, 60); lkl.position.y = LK.h - LK.base_z + 0.05; lk.add(lkl);
  const CL = ctl('tonearm.lift_lever'); const clPts = [[CL.x, CL.y, 8], [CL.x + 1.5, CL.y + 10, 9.5], [CL.tip.x - 0.5, CL.tip.y - 6, 10], [CL.tip.x, CL.tip.y, 10.5]].map(([x, y, h]) => P(x, y, h));
  add(panel, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(clPts), 24, 1.4, 10, false), std({ color: 0x9a9ca0, roughness: 0.3, metalness: 0.9 })));
  const knob = add(panel, cyl(2.4, 2.4, 6, mat.black, 16)); knob.position.copy(P(CL.tip.x, CL.tip.y - 1, 10.5)); knob.rotation.x = Math.PI / 2;
  add(panel, cyl(3.2, 3.2, 8, mat.satin, 24)).position.copy(P(CL.x, CL.y, 4));
  const AL = T.arm_lift; const lh = H - tr - 1.2; const arcG = new THREE.TorusGeometry(AL.r_mm, AL.w_mm / 2, 8, 48, (AL.to_deg - AL.from_deg) * Math.PI / 180);
  const lift = add(panel, new THREE.Mesh(arcG, std({ color: 0x1a1b1e, roughness: 0.4, metalness: 0.5 }))); lift.rotation.x = Math.PI / 2; lift.rotation.z = AL.from_deg * Math.PI / 180; lift.position.copy(P(AL.arc_centre[0], AL.arc_centre[1], lh)); lift.scale.z = 0.6;
  for (const deg of [AL.from_deg + 4, AL.to_deg - 4]) { const a = deg * Math.PI / 180; const post = add(panel, cyl(1.6, 1.6, lh, mat.satin, 12)); post.position.copy(P(AL.arc_centre[0] + AL.r_mm * Math.cos(a), AL.arc_centre[1] + AL.r_mm * Math.sin(a), lh / 2)); }
  const AR = T.arm_rest; const ar = new THREE.Group(); ar.position.copy(P(AR.x, AR.y)); ar.rotation.y = -AR.rot_deg * Math.PI / 180; panel.add(ar);
  add(ar, box(AR.w_mm, 3, AR.d_mm, mat.satin)).position.y = 1.5;
  const post = add(ar, box(5, AR.h_mm - 3, 5, mat.satin)); post.position.y = 3 + (AR.h_mm - 3) / 2;
  const cr = add(ar, box(12, 2.5, 6, mat.rubber)); cr.position.y = H - tr - 1.25;
  for (const s of [-1, 1]) { const w3 = add(ar, box(1.6, 6, 6, mat.satin)); w3.position.set(s * (tr + 1.0), H - tr + 1.5, 0); }
  const clamp = add(ar, new THREE.Mesh(new THREE.TorusGeometry(tr + 1.2, 0.9, 8, 20, Math.PI * 1.05), mat.satin)); clamp.position.set(0, H, 0);

  // ---------- power dial with the strobe light under it ----------
  const PW = ctl('deck.power'); const pk = new THREE.Group(); pk.position.copy(P(PW.x, PW.y)); panel.add(pk);
  add(pk, lathe([[0, 0.02], [PW.base_dia / 2, 0.02], [PW.base_dia / 2 - 0.5, 1.2], [0, 1.2]], std({ color: 0x0f1012, roughness: 0.5, metalness: 0.2 }), 96));
  const saw = canvas(1024, 64); { const x = saw.getContext('2d'); x.fillStyle = '#0c0c0e'; x.fillRect(0, 0, 1024, 64); for (let i = 0; i < 60; i++) { const u = i / 60 * 1024; const g = x.createLinearGradient(u, 0, u + 1024 / 60, 0); g.addColorStop(0, '#0c0c0e'); g.addColorStop(0.5, '#56575c'); g.addColorStop(1, '#0c0c0e'); x.fillStyle = g; x.fillRect(u, 0, 1024 / 60, 64); } }
  add(pk, cyl(PW.knurl_dia / 2, PW.knurl_dia / 2, PW.h - 6.5, [std({ map: tex(saw), roughness: 0.45, metalness: 0.5, bumpMap: tex(saw), bumpScale: 0.8 }), mat.satin, mat.satin], 120)).position.y = 1.2 + (PW.h - 6.5) / 2;
  add(pk, lathe([[0, PW.h - 5.3], [PW.dia / 2, PW.h - 5.3], [PW.dia / 2, PW.h - 1.5], [PW.top_dia / 2, PW.h], [0, PW.h]], std({ color: 0x141416, roughness: 0.4, metalness: 0.35 }), 96));
  const topCv = canvas(1024, 1024); { const x = topCv.getContext('2d'); const k = 1024 / PW.top_dia; x.fillStyle = '#121214'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); x.scale(k, k);
    x.fillStyle = '#f2f2f4'; font(x, 2.4, 600); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('off', -2.6, -7.6);
    x.save(); x.rotate(Math.PI * 0.30); x.translate(8.4, 0); x.rotate(Math.PI / 2); x.fillText('on', 0, 0); x.restore();
    x.save(); x.rotate(Math.PI * 0.80); x.translate(8.3, 0); x.rotate(-Math.PI / 2); x.fillText('Power', 0, 0); x.restore();
    x.strokeStyle = '#f2f2f4'; x.lineWidth = 0.3; x.beginPath(); x.arc(0, 0, 8.2, -Math.PI * 0.43, Math.PI * 0.12); x.stroke();
    x.beginPath(); const ea = Math.PI * 0.12; x.moveTo(8.2 * Math.cos(ea) - 0.9, 8.2 * Math.sin(ea) - 0.6); x.lineTo(8.2 * Math.cos(ea) + 0.2, 8.2 * Math.sin(ea) + 0.9); x.lineTo(8.2 * Math.cos(ea) + 1.0, 8.2 * Math.sin(ea) - 0.5); x.fill();
    x.fillRect(0.5, -8.9, 2.0, 0.35); }
  capDecal(pk, PW.top_dia / 2, PW.h, std({ map: tex(topCv), roughness: 0.4, metalness: 0.3 }));
  const SLa = strobe.arc; const p0 = Math.PI / 2 - SLa.to_deg * Math.PI / 180; const pl = (SLa.to_deg - SLa.from_deg) * Math.PI / 180;
  add(pk, lathe([[PW.base_dia / 2 - 0.4, 0.3], [PW.base_dia / 2 + 0.4, 0.3], [PW.base_dia / 2 + 0.3, 1.6], [PW.base_dia / 2 - 0.6, 1.8]], mat.blueLit, 48, p0, pl), false);
  const glow = decal(60, 60, (x) => { const g = x.createRadialGradient(30, 30, 1, 30, 30, 30); g.addColorStop(0, 'rgba(60,108,255,0.55)'); g.addColorStop(1, 'rgba(60,108,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 60, 60); }, 8,
    { blending: THREE.AdditiveBlending, emissive: BLUE, emissiveIntensity: 0.25 });
  glow.position.copy(P(strobe.x + 4, strobe.y - 6, 0.12)); panel.add(glow);
  if (glow2) { const g2 = glow.clone(); g2.scale.set(0.55, 0.55, 0.55); g2.position.copy(P(glow2.x, glow2.y, 11.5)); panel.add(g2); }

  // ---------- 45 adapter, head shell receptacle, target light ----------
  const EP = ctl('deck.adapter_45'); const ep = new THREE.Group(); ep.position.copy(P(EP.x, EP.y)); panel.add(ep);
  const epCv = canvas(1024, 1024); { const x = epCv.getContext('2d'); x.fillStyle = '#c4c6ca'; x.fillRect(0, 0, 1024, 1024); for (let r = 4; r < 512; r += 2) { const v = 180 + Math.round((Math.random() - 0.5) * 50); x.strokeStyle = `rgb(${v},${v},${v + 4})`; x.lineWidth = 1.5; x.beginPath(); x.arc(512, 512, r, 0, 7); x.stroke(); } }
  add(ep, lathe([[EP.dia / 2, 0.02], [EP.seat_dia / 2, 0.02], [EP.seat_dia / 2, 0.6], [EP.dia / 2, 0.6]], std({ color: 0x0d0d0f, roughness: 0.5 }), 96));
  const epT = std({ map: tex(epCv), color: 0x8c8e92, roughness: 0.3, metalness: 0.9 });
  const epm = add(ep, cyl(EP.dia / 2, EP.dia / 2, EP.h - 1.5, [mat.alu, epT, mat.alu], 128)); epm.position.y = (EP.h - 1.5) / 2;
  const ridge = add(ep, box(EP.dia - 2.5, 1.5, EP.ridge.y1 - EP.ridge.y0, std({ color: 0x75777b, roughness: 0.3, metalness: 0.9 }))); ridge.position.set(0, EP.h - 0.75, (EP.ridge.y0 + EP.ridge.y1) / 2 - EP.y);
  add(ep, cyl(EP.hole_dia / 2, EP.hole_dia / 2, 0.1, mat.hole, 32)).position.set(0, EP.h - 1.44, 0);
  const HSS = ctl('deck.headshell_receptacle'); const hst = new THREE.Group(); hst.position.copy(P(HSS.x, HSS.y)); panel.add(hst);
  add(hst, lathe([[HSS.hole_dia / 2, 0.02], [HSS.dia / 2, 0.02], [HSS.dia / 2 - 0.3, HSS.h], [HSS.hole_dia / 2, HSS.h]], mat.satin, 48));
  add(hst, cyl(HSS.hole_dia / 2, HSS.hole_dia / 2, 0.1, mat.hole, 32)).position.y = 0.05; const ks = add(hst, box(3.0, 0.1, 6, mat.hole)); ks.position.set(0, 0.06, 3.5);
  const SLt = ctl('deck.target_light'); const up = Q.get('light') === 'up'; const st = new THREE.Group(); st.position.copy(P(SLt.x, SLt.y)); panel.add(st);
  const pb = ctl('deck.target_light_post');
  { const s = rr(new THREE.Shape(), 252.5, 326.9, 281.2, 341.2, 7.1); const g = new THREE.ExtrudeGeometry(s, { depth: 0.8, bevelEnabled: true, bevelThickness: 0.2, bevelSize: 0.2, bevelSegments: 2 }); g.rotateX(Math.PI / 2); g.translate(-W / 2, 0.8, 0); add(panel, new THREE.Mesh(g, std({ color: 0x0c0c0e, roughness: 0.45, metalness: 0.2 }))); }
  const sh2 = up ? SLt.h_up : SLt.h + 0.8; add(st, lathe([[0, 0.8], [SLt.dia / 2 - 0.2, 0.8], [SLt.dia / 2 - 0.2, sh2 - 0.8], [SLt.dia / 2 - 1, sh2], [0, sh2]], std({ color: 0x18191c, roughness: 0.3, metalness: 0.6 }), 48));
  add(st, lathe([[0, sh2 + 0.01], [SLt.dia / 2 - 1.4, sh2 + 0.01], [SLt.dia / 2 - 1.4, sh2 + 0.15], [0, sh2 + 0.15]], std({ color: 0x2a3a6a, roughness: 0.15, metalness: 0.4 }), 48));
  if (up) { const led = add(st, cyl(1.8, 1.8, 0.6, std({ color: 0xffffff, emissive: 0xf4f4ff, emissiveIntensity: 1.5 }), 16)); led.rotation.z = Math.PI / 2; led.position.set(-SLt.dia / 2, sh2 - 3, 0); }
  const pg = new THREE.Group(); pg.position.copy(P(pb.x, pb.y)); panel.add(pg);
  add(pg, lathe([[pb.dia / 2, 0.8], [pb.ring_dia / 2, 0.8], [pb.ring_dia / 2 - 0.3, 1.6], [pb.dia / 2, 1.6]], mat.satin, 48));
  add(pg, lathe([[pb.inner_dia / 2, 0.8], [pb.dia / 2, 0.8], [pb.dia / 2, pb.h - 0.6], [pb.dia / 2 - 0.6, pb.h], [pb.inner_dia / 2, pb.h], [pb.inner_dia / 2, pb.h - 1.5]], std({ color: 0x1a1b1e, roughness: 0.3, metalness: 0.6 }), 48));
  add(pg, cyl(pb.inner_dia / 2, pb.inner_dia / 2, 0.1, mat.hole, 24)).position.y = pb.h - 1.5;

  // ---------- pitch well, slot, indicator LED; key bezels, legends, LEDs; START/STOP dome; REVERSE cap ----------
  const PF = ctl('pitch.fader'); const es = PF.escutcheon; const [ex0, ey0, ex1, ey1] = es.rect; const [ix0, iy0, ix1, iy1] = es.inner;
  const fr = rr(new THREE.Shape(), ex0, ey0, ex1, ey1, 2.0); const inner = new THREE.Path(); inner.moveTo(ix0, iy0); inner.lineTo(ix0, iy1); inner.lineTo(ix1, iy1); inner.lineTo(ix1, iy0); inner.closePath(); fr.holes.push(inner);
  const fg = new THREE.ExtrudeGeometry(fr, { depth: es.h, bevelEnabled: true, bevelThickness: 0.25, bevelSize: 0.25, bevelSegments: 2 }); fg.rotateX(Math.PI / 2); fg.translate(-W / 2, es.h, 0);
  add(panel, new THREE.Mesh(fg, std({ color: 0x2a2b2f, roughness: 0.4, metalness: 0.35 })));
  const floor = add(panel, box(ix1 - ix0, 0.3, iy1 - iy0, std({ color: es.color, roughness: 0.65 }))); floor.position.copy(P((ix0 + ix1) / 2, (iy0 + iy1) / 2, 0.16));
  const sl2 = PF.slot; const slot = add(panel, box(sl2.w, 0.1, sl2.y1 - sl2.y0, mat.hole)); slot.position.copy(P(sl2.x, (sl2.y0 + sl2.y1) / 2, 0.36));
  const PI_ = ctl('pitch.indicator'); { const s = rr(new THREE.Shape(), PI_.x - PI_.w / 2, PI_.y - PI_.d / 2, PI_.x + PI_.w / 2, PI_.y + PI_.d / 2, PI_.d / 2 - 0.01); const g = new THREE.ShapeGeometry(s); g.rotateX(Math.PI / 2); g.translate(-W / 2, 0.08, 0);
    const m = new THREE.Mesh(g, mat.blueLit); m.material.side = THREE.DoubleSide; panel.add(m); }
  for (const [x0, y0, x1, y1] of [[61.1, 331.0, 109.6, 340.2], [389.7, 331.0, 438.2, 340.2]]) { const s = rr(new THREE.Shape(), x0, y0, x1, y1, 1.0); const hole = new THREE.Path(); hole.moveTo(x0 + 1.5, y0 + 1.5); hole.lineTo(x0 + 1.5, y1 - 1.5); hole.lineTo(x1 - 1.5, y1 - 1.5); hole.lineTo(x1 - 1.5, y0 + 1.5); hole.closePath(); s.holes.push(hole);
    const g = new THREE.ExtrudeGeometry(s, { depth: 1.1, bevelEnabled: true, bevelThickness: 0.2, bevelSize: 0.2, bevelSegments: 2 }); g.rotateX(Math.PI / 2); g.translate(-W / 2, 1.1, 0); add(panel, new THREE.Mesh(g, std({ color: 0x0d0d0f, roughness: 0.4, metalness: 0.25 })));
    const fl2 = add(panel, box(x1 - x0 - 3, 0.2, y1 - y0 - 3, mat.hole)); fl2.position.copy(P((x0 + x1) / 2, (y0 + y1) / 2, 0.1)); }
  const keyLegend = (c) => { const m = decal(c.w, c.d, (x) => { x.fillStyle = '#ececee'; x.textBaseline = 'middle'; font(x, 3.0, 600); x.textAlign = 'left'; x.fillText(c.cap_text, 1.6, c.d / 2 + 0.15);
      const l0 = c.led.x0 - (c.x - c.w / 2), l1 = c.led.x1 - (c.x - c.w / 2), t0 = c.led.y0 - (c.y - c.d / 2); x.fillStyle = '#050506'; x.fillRect(l0 - 0.4, t0 - 0.4, l1 - l0 + 0.8, c.led.y1 - c.led.y0 + 0.8);
      x.fillStyle = c.led.lit ? '#6a8cff' : '#2e3034'; x.fillRect(l0, t0, l1 - l0, c.led.y1 - c.led.y0); }, 30);
    m.position.copy(P(c.x, c.y, c.h + 0.03)); panel.add(m);
    if (c.led.lit) { const l = add(panel, box(c.led.x1 - c.led.x0, 0.12, c.led.y1 - c.led.y0, mat.blueLit), false); l.position.copy(P((c.led.x0 + c.led.x1) / 2, (c.led.y0 + c.led.y1) / 2, c.h + 0.05)); } };
  for (const id of ['deck.speed_33', 'deck.speed_45', 'pitch.range_8', 'pitch.range_16']) keyLegend(ctl(id));
  const SS = ctl('deck.start_stop'); for (const o of panel.children) if (o.isGroup && Math.abs(o.position.x - X(SS.x)) < 0.05 && Math.abs(o.position.z - SS.y) < 0.05) o.visible = false;
  const ssg = new THREE.Group(); ssg.position.copy(P(SS.x, SS.y)); panel.add(ssg);
  add(ssg, lathe([[SS.dia / 2 + 0.3, 0.02], [SS.hole_dia / 2, 0.02], [SS.hole_dia / 2 - 0.4, 1.0], [SS.dia / 2 + 0.6, 1.2]], std({ color: 0x18191c, roughness: 0.35, metalness: 0.5 }), 96));
  const domePts = []; for (let i = 0; i <= 12; i++) { const a = i / 12 * Math.PI / 2; domePts.push([(SS.dia / 2) * Math.cos(a) * (1 - 0.0 * i), 2.6 + 2.6 * Math.sin(a) * 0.98]); } domePts.unshift([SS.dia / 2, 0.5]);
  const ssCv = canvas(1024, 1024); { const x = ssCv.getContext('2d'); const k = 1024 / SS.dia; const g = x.createRadialGradient(400, 380, 30, 512, 512, 520); g.addColorStop(0, '#3a3b40'); g.addColorStop(1, '#0d0d0f'); x.fillStyle = g; x.fillRect(0, 0, 1024, 1024);
    x.scale(k, k); txt(x, 'START', SS.dia / 2, SS.dia / 2 - 1.75, 2.6, 'center', '#f2f2f4', 700); x.fillStyle = '#f2f2f4'; x.fillRect(SS.dia / 2 - 6, SS.dia / 2 - 0.2, 12, 0.4); txt(x, 'STOP', SS.dia / 2, SS.dia / 2 + 1.9, 2.6, 'center', '#f2f2f4', 700); }
  const domeGeo = new THREE.LatheGeometry(domePts.map(([r, y]) => new THREE.Vector2(r, y)), 96);
  { const uv = domeGeo.attributes.uv, pos = domeGeo.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, pos.getX(i) / SS.dia + 0.5, 0.5 - pos.getZ(i) / SS.dia); }
  add(ssg, new THREE.Mesh(domeGeo, std({ map: tex(ssCv), roughness: 0.35, metalness: 0.3 })));
  const RV = ctl('pitch.reverse'); const rvc = add(panel, cyl(RV.dia / 2 - 0.2, RV.dia / 2, 0.4, std({ color: 0x9da3ac, roughness: 0.4, metalness: 0.1, emissive: 0x30343a, emissiveIntensity: 0.2 }), 48)); rvc.position.copy(P(RV.x, RV.y, RV.h + 0.2));

  // ---------- optional closed dust cover with hinges (?cover=1) ----------
  if (Q.get('cover') === '1') { const DC = B.dust_cover; const cm = new THREE.MeshPhysicalMaterial({ color: 0x1c1e22, roughness: 0.08, metalness: 0, transparent: true, opacity: 0.3, depthWrite: false, side: THREE.DoubleSide });
    const [cx0, cx1] = val(DC.footprint_mm); const ch = val(DC.height_above_top_mm); const c1 = new THREE.Mesh(new THREE.BoxGeometry(cx1 - cx0, ch, D - 3), cm); c1.position.copy(P((cx0 + cx1) / 2, D / 2, ch / 2)); c1.renderOrder = 5; panel.add(c1);
    for (const hh of R.hinge_holders) { const hb = add(group, box(hh.x1 - hh.x0 - 8, hh.z1 - hh.z0 + 30, hh.protrude_mm, std({ color: 0x0f1012, roughness: 0.5 }))); hb.position.copy(G((hh.x0 + hh.x1) / 2, -hh.protrude_mm / 2, (hh.z0 + hh.z1) / 2 + 15)); } }
}
