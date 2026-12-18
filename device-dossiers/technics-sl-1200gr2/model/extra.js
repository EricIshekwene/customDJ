// extra.js for this direct-drive turntable (silver variant): shapes the engine does not have. Adapted from the sl-1200mk7 extra.js:
// turntable platter with strobe dots and a grooved rubber sheet, a parametric tone arm with a silver gimbal bar, insulators under
// conical corner bosses, a stepped lower body with a round under-platter cover, rear dust-cover fitting blocks and a small PHONO
// bracket, power knob with a blue strobe light, raised stylus light with its switch, blue key LEDs.
// Everything is read from dossier.json. The tone arm builder only uses the `tonearm` block of the control with type "tonearm".
// Query options: ?cover=1 (dust cover closed), ?light=down (stylus light lowered), ?arm=<deg> (swing the arm about its pivot).
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const Q = new URLSearchParams(typeof location !== 'undefined' ? location.search : '');
  const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);
  const ctl = (id) => dossier.top_panel.controls.find((c) => c.id === id);
  const byType = (t) => dossier.top_panel.controls.find((c) => c.type === t);
  const B = dossier.body; const E = B.engine || {}; const M = B.measured;
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const BLUE = 0x3aa0ff;
  const mat = {
    body: std({ color: E.body_color || '#26282c', roughness: 0.55, metalness: 0.1 }),
    band: std({ color: 0x3a3b3f, roughness: 0.5, metalness: 0.15, side: THREE.DoubleSide }),
    satin: std({ color: 0x16171a, roughness: 0.45, metalness: 0.35 }),
    black: std({ color: 0x0c0c0e, roughness: 0.6, metalness: 0.1 }),
    hole: std({ color: 0x040405, roughness: 0.95 }),
    rubber: std({ color: 0x0e0e10, roughness: 0.95 }),
    chrome: std({ color: 0xd6d8dc, roughness: 0.16, metalness: 1 }),
    bright: std({ color: 0xe2e3e6, roughness: 0.28, metalness: 0.55, emissive: 0x505154, emissiveIntensity: 0.6 }),
    alu: std({ color: 0xc9cacd, roughness: 0.3, metalness: 0.85 }),
    silver: std({ color: 0xd2d3d6, roughness: 0.24, metalness: 0.92 }),
    plateSilver: std({ color: 0xcdc8c0, roughness: 0.4, metalness: 0.6 }),
    key: std({ color: 0xbfc0c3, roughness: 0.4, metalness: 0.5 }),
    darkGrey: std({ color: 0x2a2b2e, roughness: 0.5, metalness: 0.3 }),
    blueLit: std({ color: 0x06243f, emissive: BLUE, emissiveIntensity: 1.7, roughness: 0.4 }),
    blueOff: std({ color: 0x3a3c40, roughness: 0.35, metalness: 0.1 }),
  };
  const add = (parent, m, sh = true) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = sh; o.receiveShadow = true; } }); parent.add(m); return m; };
  const lathe = (pts, m, seg = 96, p0 = 0, pl = Math.PI * 2) => { if (m && !Array.isArray(m)) m.side = THREE.DoubleSide; return new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg, p0, pl), m); };
  const cyl = (r0, r1, h, m, seg = 48) => new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m);
  const box = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  const P = (x, y, h = 0) => new THREE.Vector3(X(x), h, y); // a point in the panel group (deck mm, height above the top face)
  const G = (x, y, z = 0) => new THREE.Vector3(X(x), z, Z(y)); // a point in the device group (deck mm, height above the desk)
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
  const ribTex = (n = 72, light = '#e4e5e8', dark = '#8a8b90') => { const cv = canvas(n * 8, 16); const x = cv.getContext('2d'); // vertical straight knurl (silver)
    for (let i = 0; i < n; i++) { const g = x.createLinearGradient(i * 8, 0, i * 8 + 8, 0); g.addColorStop(0, dark); g.addColorStop(0.5, light); g.addColorStop(1, dark); x.fillStyle = g; x.fillRect(i * 8, 0, 8, 16); } return tex(cv); };
  const brushedTex = (size = 512, base = 150, spread = 70) => { // radially brushed metal disc seen from above
    const cv = canvas(size, size); const x = cv.getContext('2d'); const c = size / 2;
    for (let a = 0; a < 360; a += 1) { const v = Math.round(base + spread * Math.cos((a * 2) * Math.PI / 180) * 0.6 + (Math.random() - 0.5) * 30); x.fillStyle = `rgb(${v},${v},${v + 3})`;
      x.beginPath(); x.moveTo(c, c); x.arc(c, c, c, a * Math.PI / 180, (a + 1.2) * Math.PI / 180); x.fill(); } return tex(cv); };
  const txt = (x, s, cx, cy, mm, al = 'center', col = '#2a2b2e', wgt = 600) => { font(x, mm, wgt); x.fillStyle = col; x.textAlign = al; x.textBaseline = 'middle'; x.fillText(s, cx, cy); };

  // ---------- hide the engine's plain body box and cylinder feet: replaced below ----------
  for (const o of [...group.children]) {
    const g = o.geometry && o.geometry.parameters;
    if (o.isMesh && o.geometry) { o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox; if (Math.abs(bb.max.x - bb.min.x - W) < 0.05 && Math.abs(bb.max.z - bb.min.z - D) < 0.05) o.visible = false; }
    if (o.isMesh && o.geometry.type === 'CylinderGeometry' && g && Math.abs(g.radiusTop - val(B.feet.diameter_mm) / 2) < 0.01) o.visible = false;
  }

  // ---------- body: vertical wall under the plate, chamfered lower band, round under-platter cover, corner bosses ----------
  const UW = M.upper_wall, LB = M.lower_body, UD = M.under_dome, FB = M.foot_boss; const plateBottom = TOP - val(M.top_plate_band_mm, 10.4);
  const rrect = (ins, r, n = 6) => { const pts = []; const cs = [[W - ins - r, ins + r, -Math.PI / 2], [W - ins - r, D - ins - r, 0], [ins + r, D - ins - r, Math.PI / 2], [ins + r, ins + r, Math.PI]];
    for (const [cx, cy, a0] of cs) for (let i = 0; i <= n; i++) { const a = a0 + i / n * Math.PI / 2; pts.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); } return pts; };
  const loft = (rings) => { // outlines with the same vertex count at rising heights -> side walls + bottom cap
    const pos = []; const v = (p, z) => [X(p[0]), z, Z(p[1])];
    for (let k = 0; k < rings.length - 1; k++) { const [bot, z0] = rings[k], [top, z1] = rings[k + 1]; const n = bot.length;
      for (let i = 0; i < n; i++) { const j = (i + 1) % n; pos.push(...v(bot[i], z0), ...v(top[j], z1), ...v(bot[j], z0), ...v(bot[i], z0), ...v(top[i], z1), ...v(top[j], z1)); } }
    const [b0, z0] = rings[0]; for (const t of THREE.ShapeUtils.triangulateShape(b0.map((p) => new THREE.Vector2(p[0], p[1])), [])) pos.push(...t.flatMap((k) => v(b0[k], z0)));
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals(); return g; };
  { const s = new THREE.Shape(rrect(UW.inset_mm, 2.0).map(([x, y]) => new THREE.Vector2(x, y)));
    const g = new THREE.ExtrudeGeometry(s, { depth: plateBottom - UW.z0, bevelEnabled: false, curveSegments: 6 }); g.rotateX(Math.PI / 2); g.translate(-W / 2, plateBottom, -D / 2); add(group, new THREE.Mesh(g, mat.body)); }
  add(group, new THREE.Mesh(loft([[rrect(LB.inset_bottom_mm, 4.0), LB.z0], [rrect(UW.inset_mm, 2.0), LB.z1]]), mat.band));
  { const dm = add(group, lathe([[0, UD.z_bottom], [UD.r_bottom - 4, UD.z_bottom], [UD.r_bottom + 2, UD.z_bottom + 0.6], [UD.r_bottom + 18, UD.z_bottom + 3.6], [UD.r_top - 14, UD.z_top - 2.2], [UD.r_top, UD.z_top + 0.05]], mat.body, 128)); dm.position.copy(G(UD.x, UD.y)); }
  // ---------- insulators under conical corner bosses ----------
  const F = B.feet; const kt = knurlTex(96, 14); const knurl = std({ color: 0xffffff, map: kt, roughness: 0.55, metalness: 0.4, bumpMap: kt, bumpScale: 0.6 });
  for (const f of F.centres_mm) { const o = new THREE.Group(); o.position.copy(G(f.x, f.y)); add(group, o);
    o.add(lathe([[0, 0], [F.pad.dia / 2, 0], [F.pad.dia / 2, F.pad.z1], [0, F.pad.z1]], mat.rubber, 64));
    const ring = cyl(F.ring.dia / 2, F.ring.dia / 2, F.ring.z1 - F.ring.z0 - 1.2, [knurl, mat.satin, mat.satin], 96); ring.position.y = (F.ring.z0 + F.ring.z1 - 1.2) / 2; o.add(ring);
    o.add(lathe([[F.ring.dia / 2, F.ring.z1 - 1.2], [F.ring.dia / 2 - 0.6, F.ring.z1], [0, F.ring.z1]], mat.satin, 96));
    const rb = FB.dia_bottom / 2, rt = FB.dia_top / 2; o.add(lathe([[0, FB.z_bottom], [rb, FB.z_bottom], [rb + 0.8, FB.z_bottom + 2.5], [rb + 3.5, FB.z_bottom + 9], [rt - 3, FB.z_top - 6], [rt, FB.z_top - 0.2], [0, FB.z_top - 0.2]], mat.body, 64)); }

  // ---------- rear: dust cover fitting blocks, cable recess, PHONO bracket ----------
  const R = dossier.rear_panel; const wallZ = -D / 2 + UW.inset_mm;
  for (const h of R.controls.filter((c) => c.type === 'hinge_block')) { const pro = val(h.protrude, 4); const hb = new THREE.Group(); hb.position.set(X(h.x), 0, 0); add(group, hb);
    const fr = add(hb, box(h.recess.w, h.recess.z1 - h.recess.z0, 1.0, mat.black)); fr.position.set(0, (h.recess.z0 + h.recess.z1) / 2, wallZ - 0.5);
    const bl = add(hb, box(h.w, h.z1 - h.z0, pro + UW.inset_mm + 1, std({ color: 0x141416, roughness: 0.5, metalness: 0.2 }))); bl.position.set(0, (h.z0 + h.z1) / 2, -D / 2 - pro + (pro + UW.inset_mm + 1) / 2);
    const sl = add(hb, box(h.slot_w, h.z1 - h.z0 - 6, 1.2, mat.hole)); sl.position.set(0, (h.z0 + h.z1) / 2 - 2, -D / 2 - pro - 0.45);
    for (const dx of h.screws_dx) { const sc = add(hb, cyl(2.6, 2.6, 0.8, mat.chrome, 24)); sc.rotation.x = Math.PI / 2; sc.position.set(dx, h.z0 + 10, -D / 2 - pro - 0.3);
      for (const a of [0, Math.PI / 2]) { const cr = add(hb, box(3.2, 0.5, 0.3, mat.black)); cr.rotation.z = a; cr.position.set(dx, h.z0 + 10, -D / 2 - pro - 0.75); } } }
  const AR = R.ac_recess; const recM = std({ color: 0x0d0e10, roughness: 0.8 }); { const wr = add(group, box(AR.x1 - AR.x0, AR.z1 - UW.z0, 0.2, recM)); wr.position.set(X((AR.x0 + AR.x1) / 2), (UW.z0 + AR.z1) / 2, wallZ - 0.1);
    const sl = Math.atan((LB.inset_bottom_mm - UW.inset_mm) / (LB.z1 - LB.z0)); const len = (LB.z1 - LB.z0) / Math.cos(sl);
    const lr = add(group, box(AR.x1 - AR.x0, len, 0.2, recM)); lr.rotation.x = -sl; lr.position.set(X((AR.x0 + AR.x1) / 2), (LB.z0 + LB.z1) / 2, -D / 2 + (UW.inset_mm + LB.inset_bottom_mm) / 2 - 0.12); }
  const rearLabel = (wmm, hmm, cx, cz, draw) => { const m = decal(wmm, hmm, draw, 20, { color: 0xffffff }); m.rotation.set(0, Math.PI, 0); m.position.set(X(cx), cz, wallZ - 0.05); group.add(m); };
  for (const p of R.prints.filter((q) => q.kind === 'printed_text')) rearLabel(30, 6, p.x, p.z, (x) => txt(x, p.text, 15, 3, 3.0, 'center', '#c9cacd', 500));
  const TB = R.terminal_bracket; const tby0 = 3.0, tby1 = 24.0;
  { const bk = add(group, box(TB.x1 - TB.x0, TB.z1 - TB.z0, tby1 - tby0, mat.black)); bk.position.set(X((TB.x0 + TB.x1) / 2), (TB.z0 + TB.z1) / 2, Z((tby0 + tby1) / 2)); }
  for (const o of group.children) { // engine rear sockets sit on the outer face: move the PHONO ones onto the bracket, the AC inlet into the recess
    if (o.isGroup && Math.abs(o.position.z - (-D / 2 - 0.02)) < 0.06) { const c = R.controls.find((q) => Math.abs(X(q.x) - o.position.x) < 0.2 && Math.abs(q.z - o.position.y) < 0.2);
      if (c && c.id.startsWith('rear.phono')) o.position.z = Z(tby0) - 0.02; else if (c && c.id === 'rear.ac_in') o.position.z = wallZ + val(c.depth_mm, 18); } }

  // ---------- platter, strobe dots, grooved rubber sheet, spindle ----------
  const PL = byType('turntable_platter'); const rim = PL.rim; const g0 = new THREE.Group(); g0.position.copy(P(PL.x, PL.y)); panel.add(g0);
  const platMat = std({ color: PL.platter_color || '#141416', roughness: 0.42, metalness: 0.55 });
  add(g0, lathe([[0, rim.top_h - 0.4], [rim.chamfer_top_r - 0.6, rim.top_h - 0.4], [rim.chamfer_top_r - 0.2, rim.top_h]], platMat, 160));
  add(g0, lathe([[rim.chamfer_top_r - 0.2, rim.top_h], [rim.chamfer_top_r, rim.top_h], [rim.cone_top_r, rim.cone_top_h]], mat.bright, 200));
  add(g0, lathe([[rim.cone_top_r, rim.cone_top_h], [rim.bottom_r - 0.9, rim.bottom_h + 0.6]], platMat, 200));
  add(g0, lathe([[rim.bottom_r - 0.9, rim.bottom_h + 0.6], [rim.bottom_r, rim.bottom_h], [rim.bottom_r, rim.bottom_h - 0.35], [rim.bottom_r - 4, rim.bottom_h - 0.5]], mat.bright, 200));
  const slope = [rim.bottom_r - rim.cone_top_r, rim.bottom_h - rim.cone_top_h]; const sl = Math.hypot(...slope); const nrm = new THREE.Vector3(-slope[1] / sl, slope[0] / sl, 0);
  const sc = PL.strobe; const strobe = ctl('deck.strobe_light'); const litA = Math.atan2(strobe.y - PL.y, strobe.x - PL.x);
  const dotMat = std({ color: PL.dot_color || '#d9dadd', roughness: 0.18, metalness: 0.75, emissive: 0x6c6e72, emissiveIntensity: 0.55 });
  const dotLit = std({ color: 0x8fd0ff, roughness: 0.2, metalness: 0.3, emissive: 0x2a8cff, emissiveIntensity: 1.8 });
  const disc = new THREE.CircleGeometry(0.5, 14); const all = [];
  for (const row of sc.rows) { const t = (row.r_top_view - rim.cone_top_r) / slope[0]; const h = rim.cone_top_h + t * slope[1]; const r = row.r_top_view;
    for (let i = 0; i < row.count; i++) { const a = (i + (row.count % 2 ? 0.5 : 0)) / row.count * Math.PI * 2; const da = Math.abs(((a - litA + Math.PI * 3) % (Math.PI * 2)) - Math.PI);
      all.push({ a, r, h, s: row.dot_mm, lit: da < 0.17 + 0.05 * Math.random() }); } }
  for (const lit of [false, true]) { const list = all.filter((q) => q.lit === lit); const im = new THREE.InstancedMesh(disc, lit ? dotLit : dotMat, list.length); const m4 = new THREE.Matrix4(); const q4 = new THREE.Quaternion(); const zA = new THREE.Vector3(0, 0, 1);
    list.forEach((q, i) => { const n = new THREE.Vector3(nrm.x * Math.cos(q.a), nrm.y, nrm.x * Math.sin(q.a)); q4.setFromUnitVectors(zA, n);
      m4.compose(new THREE.Vector3(q.r * Math.cos(q.a), q.h, q.r * Math.sin(q.a)).addScaledVector(n, 0.04), q4, new THREE.Vector3(q.s, q.s, 1)); im.setMatrixAt(i, m4); });
    im.renderOrder = 1; g0.add(im); }
  const SM = PL.mat; const N = 2048; const mcv = canvas(N, N), bcv = canvas(N, N); { const k = N / 2 / (SM.dia / 2);
    const x = mcv.getContext('2d'); x.fillStyle = SM.color; x.fillRect(0, 0, N, N); const im = x.getImageData(0, 0, N, N); for (let i = 0; i < im.data.length; i += 4) { const n = (Math.random() - 0.5) * 10; im.data[i] += n; im.data[i + 1] += n; im.data[i + 2] += n; } x.putImageData(im, 0, 0);
    const b = bcv.getContext('2d'); b.fillStyle = '#808080'; b.fillRect(0, 0, N, N);
    const grooves = [...SM.groove_r]; for (let r = 9; r < SM.groove_r[0] - 1; r += 1.6) grooves.push(r); // fine inner grooves (not resolved in the renders)
    for (const r of grooves) { const w = r < SM.groove_r[0] ? 0.45 : SM.groove_w_mm;
      x.strokeStyle = 'rgba(0,0,0,0.85)'; x.lineWidth = w * k; x.beginPath(); x.arc(N / 2, N / 2, r * k, 0, 7); x.stroke();
      x.strokeStyle = 'rgba(120,122,128,0.35)'; x.lineWidth = 0.35 * k; x.beginPath(); x.arc(N / 2, N / 2, (r + w * 0.9) * k, 0, 7); x.stroke();
      b.strokeStyle = '#000'; b.lineWidth = w * k; b.beginPath(); b.arc(N / 2, N / 2, r * k, 0, 7); b.stroke(); } }
  const matTop = std({ map: tex(mcv), bumpMap: tex(bcv), bumpScale: 1.2, roughness: 0.92 }); const mside = std({ color: SM.color, roughness: 0.9 });
  const mm2 = cyl(SM.dia / 2, SM.dia / 2, SM.thickness, [mside, matTop, mside], 200); mm2.position.y = SM.top_h - SM.thickness / 2; add(g0, mm2);
  const sp = ctl('deck.spindle'); add(g0, lathe([[0, SM.top_h], [sp.dia / 2 + 2.2, SM.top_h], [sp.dia / 2 + 1.4, SM.top_h + 0.9], [sp.dia / 2, SM.top_h + 1.0], [sp.dia / 2, sp.h - 1.6], [sp.dia / 2 - 1.1, sp.h - 0.3], [0, sp.h]], mat.chrome, 40));

  // ---------- tone arm (parametric, silver) ----------
  const TA = byType('tonearm'); const T = TA.tonearm; const pv = T.pivot; const H = val(T.arm_axis_h_mm); const tr = val(T.tube_dia_mm) / 2;
  const yaw = (parseFloat(Q.get('arm')) || 0) * Math.PI / 180;
  const arm = new THREE.Group(); arm.position.copy(P(pv.x, pv.y)); arm.rotation.y = -yaw; panel.add(arm);
  const A = (x, y, h) => new THREE.Vector3(x - pv.x, h, y - pv.y);
  const armMat = mat.silver;
  const curve = new THREE.CatmullRomCurve3(T.tube_path_rest_xy.points.map(([x, y]) => A(x, y, H)), false, 'centripetal');
  add(arm, new THREE.Mesh(new THREE.TubeGeometry(curve, 140, tr, 24, false), armMat));
  const rd = T.rear_stub.dir_xy; const rear = new THREE.Group(); rear.rotation.y = Math.atan2(rd[0], rd[1]); rear.position.y = H; arm.add(rear); // local +z points backward
  const along = (m, z0, z1) => { m.rotation.x = Math.PI / 2; m.position.z = (z0 + z1) / 2; rear.add(m); m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  along(cyl(T.rear_stub.dia_mm / 2, T.rear_stub.dia_mm / 2, T.rear_stub.length_mm, armMat), -6, T.rear_stub.length_mm);
  const CW = T.counterweight; const c0 = val(CW.centre_behind_pivot_mm) - val(CW.length_mm) / 2; const cwr = val(CW.dia_mm) / 2; const cwMat = std({ color: 0xc6c7ca, roughness: 0.3, metalness: 0.9 });
  const scaleCv = canvas(1024, 64); { const x = scaleCv.getContext('2d'); x.fillStyle = '#c8c9cc'; x.fillRect(0, 0, 1024, 64); x.fillStyle = '#1a1b1e'; font(x, 30);
    x.textAlign = 'center'; x.textBaseline = 'middle'; for (let i = 0; i < 40; i++) { const u = i / 40 * 1024; x.fillRect(u, 0, 3, i % 5 ? 14 : 24); if (i % 5 === 0) x.fillText(String((i / 5) * 0.5).replace(/\.0$/, ''), u + 10, 44); } }
  const scaleMat = std({ map: tex(scaleCv), roughness: 0.4, metalness: 0.6 });
  along(cyl(cwr * 0.84, cwr * 0.7, 4, [scaleMat, cwMat, cwMat], 64), c0 - 4, c0);
  along(cyl(CW.pressure_ring.dia_mm / 2, CW.pressure_ring.dia_mm / 2, CW.pressure_ring.len_mm, [std({ map: knurlTex(110, 6, '#e8e9ec', '#8a8b90'), roughness: 0.35, metalness: 0.85 }), cwMat, cwMat], 96), c0, c0 + CW.pressure_ring.len_mm);
  along(cyl(cwr, cwr, val(CW.length_mm) - CW.pressure_ring.len_mm - CW.end_cap.len_mm, cwMat, 96), c0 + CW.pressure_ring.len_mm, c0 + val(CW.length_mm) - CW.end_cap.len_mm);
  along(lathe([[0, 0], [CW.end_cap.dia_mm / 2, 0], [CW.end_cap.dia_mm / 2, CW.end_cap.len_mm - 1.5], [CW.end_cap.dia_mm / 2 - 1.5, CW.end_cap.len_mm], [0, CW.end_cap.len_mm]], cwMat, 64), c0 + val(CW.length_mm) - CW.end_cap.len_mm, c0 + val(CW.length_mm) - CW.end_cap.len_mm).rotation.x = Math.PI / 2;
  along(lathe([[cwr - 0.2, 0], [cwr, 0], [cwr - 2.2, 2.2], [CW.end_cap.dia_mm / 2, 2.2]], cwMat, 96), c0 + val(CW.length_mm) - CW.end_cap.len_mm - 2.2, c0 + val(CW.length_mm) - CW.end_cap.len_mm - 2.2).rotation.x = Math.PI / 2;
  // gimbal bearing bar (silver) with the bearing screw
  const GY = T.gimbal_yoke; const yoke = new THREE.Group(); yoke.rotation.y = -GY.yaw_deg * Math.PI / 180; arm.add(yoke);
  const off = GY.centre_offset_xy || [0, 0]; yoke.position.set(off[0], 0, off[1]);
  const ys = new THREE.Shape(); const yl = GY.len_mm / 2, yh0 = GY.bottom_h_mm || 30, yh1 = GY.top_h_mm; ys.moveTo(-yl + 3, yh0); ys.lineTo(yl - 3, yh0); ys.quadraticCurveTo(yl, yh0, yl, yh0 + 3); ys.lineTo(yl, yh1 - 3); ys.quadraticCurveTo(yl, yh1, yl - 3, yh1); ys.lineTo(-yl + 3, yh1); ys.quadraticCurveTo(-yl, yh1, -yl, yh1 - 3); ys.lineTo(-yl, yh0 + 3); ys.quadraticCurveTo(-yl, yh0, -yl + 3, yh0);
  if (GY.window) { const wn = GY.window, wx = yl - wn.inset_x_mm; const hp = new THREE.Path(); hp.moveTo(-wx + 2, wn.z0); hp.lineTo(-wx, wn.z0 + 2); hp.lineTo(-wx, wn.z1 - 2); hp.lineTo(-wx + 2, wn.z1); hp.lineTo(wx - 2, wn.z1); hp.lineTo(wx, wn.z1 - 2); hp.lineTo(wx, wn.z0 + 2); hp.lineTo(wx - 2, wn.z0); hp.closePath(); ys.holes.push(hp); }
  const yg = new THREE.ExtrudeGeometry(ys, { depth: GY.w_mm - 1.2, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelSegments: 3 }); yg.translate(0, 0, -(GY.w_mm - 1.2) / 2); add(yoke, new THREE.Mesh(yg, armMat));
  for (const sx of (GY.screws_local_x || [0])) { const s2 = add(yoke, cyl(3.4, 3.4, 1.0, mat.chrome, 32)); s2.position.set(sx, yh1 + 0.5, 0); const hx = add(yoke, cyl(1.5, 1.5, 0.3, mat.darkGrey, 6)); hx.position.set(sx, yh1 + 1.05, 0); }
  // head shell (black) + locking nut (silver knurl)
  const HS = T.headshell; const ha = val(T.headshell_axis_deg) * Math.PI / 180; const hs = new THREE.Group(); hs.position.copy(A(HS.root_xy[0], HS.root_xy[1], H)); hs.rotation.y = ha; arm.add(hs);
  const nut = add(hs, cyl(HS.nut_dia_mm / 2, HS.nut_dia_mm / 2, HS.nut_len_mm, [std({ map: knurlTex(48, 4, '#eeeff2', '#7a7b80'), roughness: 0.3, metalness: 0.85 }), armMat, armMat], 48)); nut.rotation.x = Math.PI / 2; nut.position.z = -HS.nut_len_mm / 2;
  const plateMat = std({ color: 0x1c1d20, roughness: 0.35, metalness: 0.5 });
  const hsShape = new THREE.Shape(); const pw = HS.plate_w_mm / 2, pw0 = (HS.plate_root_w_mm || 14) / 2, plen = HS.plate_len_mm;
  hsShape.moveTo(-pw0, 0); hsShape.lineTo(pw0, 0); hsShape.lineTo(pw, 14); hsShape.lineTo(pw, plen - 3); hsShape.quadraticCurveTo(pw, plen, pw - 3, plen); hsShape.lineTo(-pw + 3, plen); hsShape.quadraticCurveTo(-pw, plen, -pw, plen - 3); hsShape.lineTo(-pw, 14); hsShape.closePath();
  for (const zc of [20, 29]) { const hp = new THREE.Path(); hp.absarc(0, zc, 3.2, 0, Math.PI * 2, true); hsShape.holes.push(hp); }
  for (const sx of [-5.2, 5.2]) { const sp2 = new THREE.Path(); sp2.moveTo(sx - 1.5, 36); sp2.lineTo(sx - 1.5, 47); sp2.absarc(sx, 47, 1.5, Math.PI, 0, true); sp2.lineTo(sx + 1.5, 36); sp2.absarc(sx, 36, 1.5, 0, Math.PI, true); hsShape.holes.push(sp2); }
  const hg = new THREE.ExtrudeGeometry(hsShape, { depth: HS.plate_t_mm, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2 }); hg.rotateX(Math.PI / 2);
  const hpl = add(hs, new THREE.Mesh(hg, plateMat)); hpl.position.y = 1.4;
  for (const s of [-1, 1]) { const fl = add(hs, box(0.8, 4.5, plen - 16, plateMat)); fl.position.set(s * (pw - 0.4), -1.6, 14 + (plen - 16) / 2 - 1); }
  const conn = add(hs, box(10, 8, 10, plateMat)); conn.position.set(0, -1.5, 3);
  const fingerPts = [[pw, 0.5, 38], [pw + 8, 1.2, 42], [pw + 16, 3.5, 45], [pw + 20, 5.5, 45.5]].map(([x, y, z]) => new THREE.Vector3(x, y, z));
  add(hs, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(fingerPts), 24, 1.0, 8, false), plateMat));
  // arm base: well bowl, height ring with its scale, turret
  const base = new THREE.Group(); base.position.copy(P(pv.x, pv.y)); panel.add(base);
  const BW = T.base_well; const wr = val(BW.dia_mm) / 2; const bowl = BW.bowl;
  add(base, lathe([[wr - 4, 0.03], [wr - 0.4, 0.03], [wr, 0.6], [wr + 0.6, 0.6]], mat.darkGrey, 128));
  add(base, lathe([[bowl.r0, 0.04], [bowl.r1, 0.04], [wr - 4, 0.03]], std({ color: 0x8e8f93, roughness: 0.42, metalness: 0.85 }), 128));
  const HR = T.height_ring; const hr = val(HR.dia_mm) / 2; const hh = val(HR.h_mm);
  const ringCv = canvas(1024, 1024); { const x = ringCv.getContext('2d'); x.fillStyle = '#26272a'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); const k = 512 / hr; x.scale(k, k);
    x.fillStyle = '#e4e5e8'; for (let i = 0; i <= 12; i++) { const a = (155 - i * 10) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(hr - 3.2, -0.15, i % 2 ? 1.0 : 2.0, 0.3); x.restore();
      if (i % 2 === 0) { const rr = hr - 5.4; x.save(); x.translate(rr * Math.cos(a), rr * Math.sin(a)); x.rotate(a - Math.PI / 2); font(x, 2.2); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(i / 2), 0, 0); x.restore(); } } }
  const hrm = add(base, cyl(hr, hr, hh, [std({ map: knurlTex(170, 3, '#55565b', '#121315'), roughness: 0.5, metalness: 0.45 }), mat.darkGrey, mat.darkGrey], 160)); hrm.position.y = hh / 2;
  const capDecal = (parent, r, h, m) => { const c2 = new THREE.Mesh(new THREE.CircleGeometry(r, 96), m); c2.rotation.x = -Math.PI / 2; c2.position.y = h + 0.02; parent.add(c2); return c2; };
  capDecal(base, hr, hh, std({ map: tex(ringCv), roughness: 0.5, metalness: 0.3 }));
  const TU = T.turret; add(base, lathe([[0, hh], [35.5, hh], [35.5, hh + 2.5], [34.5, hh + 3], [0, hh + 3]], std({ color: 0x9fa0a4, roughness: 0.4, metalness: 0.8 }), 96));
  add(base, lathe([[0, hh + 3], [TU.dia_mm / 2 - 6, hh + 3], [TU.dia_mm / 2 - 6, TU.h_mm - 2], [TU.dia_mm / 2 - 8, TU.h_mm], [0, TU.h_mm]], armMat, 64));
  add(base, lathe([[0, TU.h_mm - 6], [9, TU.h_mm - 6], [8, (GY.bottom_h_mm || 30) + 0.5], [0, (GY.bottom_h_mm || 30) + 0.5]], armMat, 32));
  // anti-skating dial, arm lock, cue lever, arm lift, arm rest + clamp
  const AS = ctl('tonearm.anti_skating'); const asg = new THREE.Group(); asg.position.copy(P(AS.x, AS.y, AS.base_z)); panel.add(asg);
  add(asg, lathe([[0, -AS.base_z + hh], [AS.dia / 2 + 1.5, -AS.base_z + hh], [AS.dia / 2 + 1.5, 0], [0, 0]], mat.alu, 64));
  const asCv = canvas(512, 512); { const x = asCv.getContext('2d'); x.drawImage(brushedTex(512, 200, 40).image, 0, 0); x.translate(256, 256); const k = 256 / (AS.dia / 2); x.scale(k, k); x.fillStyle = '#1e1f22';
    for (let i = 0; i <= 15; i++) { const a = (-200 + i * 14) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(AS.dia / 2 - 2.4, -0.12, i % 5 ? 1.0 : 1.8, 0.24); x.restore(); if (i % 5 === 0) { const rr = AS.dia / 2 - 4.4; font(x, 2.2); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(i / 5), rr * Math.cos(a), rr * Math.sin(a)); } }
    x.beginPath(); x.arc(0, 0, 3.2, 0, 7); x.fillStyle = 'rgba(255,255,255,0.35)'; x.fill(); }
  const asm = add(asg, cyl(AS.dia / 2, AS.dia / 2, AS.h - AS.base_z, [std({ map: ribTex(90), roughness: 0.35, metalness: 0.85 }), mat.silver, mat.silver], 96)); asm.position.y = (AS.h - AS.base_z) / 2; capDecal(asg, AS.dia / 2, AS.h - AS.base_z, std({ map: tex(asCv), roughness: 0.3, metalness: 0.8 }));
  const asLbl = decal(34, 34, (x) => { x.translate(17, 17); font(x, 2.0); x.fillStyle = '#1e1f22'; x.textAlign = 'center'; x.textBaseline = 'middle'; const s = 'ANTI-SKATING'; const r = AS.dia / 2 + 2.4;
    [...s].forEach((ch, i) => { const a = (-40 + (i - (s.length - 1) / 2) * 7.4) * Math.PI / 180; x.save(); x.translate(r * Math.cos(a), r * Math.sin(a)); x.rotate(a + Math.PI / 2); x.fillText(ch, 0, 0); x.restore(); }); });
  asLbl.position.y = 0.05; asg.add(asLbl);
  const LK = ctl('tonearm.arm_lock'); const lk = new THREE.Group(); lk.position.copy(P(LK.x, LK.y, hh + 3)); panel.add(lk);
  add(lk, cyl(LK.dia / 2, LK.dia / 2 + 0.6, 7, mat.black, 40)).position.y = 3.5;
  const tab = add(lk, box(3.2, 5, 7, mat.black)); tab.position.set(3.2, 4.5, -4.5); tab.rotation.y = -0.6;
  const lkl = decal(16, 16, (x) => { x.translate(8, 8); txt(x, 'LOCK', 0, 0, 1.7, 'center', '#e8e9ec'); }); lkl.position.y = 7.05; lk.add(lkl);
  const CL = ctl('tonearm.cue_lever'); const clPost = add(panel, cyl(2.6, 2.6, 8, mat.black, 24)); clPost.position.copy(P(CL.x, CL.y, hh + 5));
  const clPts = [[CL.x, CL.y, hh + 8], [CL.x + 3.5, CL.y + 14, hh + 8.5], [CL.tip.x - 2, CL.tip.y - 10, hh + 7], [CL.tip.x - 0.5, CL.tip.y - 4, hh + 6.5]].map(([x, y, h]) => P(x, y, h));
  add(panel, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(clPts), 24, 1.1, 10, false), mat.silver));
  const pad = add(panel, box(4.4, 1.6, 12, mat.silver)); pad.position.copy(P(CL.tip.x - 0.6, CL.tip.y - 4, hh + 6.5)); pad.rotation.y = -Math.atan2(CL.tip.x - CL.x, CL.tip.y - CL.y) * 0.6;
  const AL = T.arm_lift; const al = new THREE.Group(); al.position.copy(P(AL.x, AL.y)); panel.add(al);
  add(al, cyl(AL.dia_mm / 2, AL.dia_mm / 2, H - tr - 3, mat.alu, 32)).position.y = (H - tr - 3) / 2;
  const lb = add(al, cyl(2.2, 2.2, 14, std({ color: 0xe8e8e6, roughness: 0.5 }), 20)); lb.rotation.z = Math.PI / 2; lb.rotation.y = 0.35; lb.position.y = H - tr - 1.6;
  add(al, cyl(1.6, 1.6, 1, mat.chrome, 16)).position.y = H - tr - 2.6 + 1.6;
  const ARs = T.arm_rest; const ar = new THREE.Group(); ar.position.copy(P(ARs.x, ARs.y)); panel.add(ar);
  add(ar, lathe([[0, 0], [5.5, 0], [5.2, 3], [3.6, 6], [3.6, H - tr - 3], [0, H - tr - 3]], mat.black, 32));
  const cr = add(ar, box(12, 4, 7, mat.black)); cr.position.y = H - tr - 3;
  for (const s of [-1, 1]) { const w3 = add(ar, box(1.6, 7, 7, mat.black)); w3.position.set(s * (tr + 1.0), H - tr + 1.5, 0); }
  const clamp = add(ar, new THREE.Mesh(new THREE.TorusGeometry(tr + 1.2, 1.0, 8, 20, Math.PI * 1.1), mat.black)); clamp.position.set(0, H, 0); clamp.rotation.z = -0.05 * Math.PI;
  const clArm = add(ar, box(9, 2, 4, mat.black)); clArm.position.set(tr + 5, H + tr + 1, 0);

  // ---------- power knob (silver) with the blue strobe light in its base ring ----------
  const PW = ctl('deck.power'); const pk = new THREE.Group(); pk.position.copy(P(PW.x, PW.y)); panel.add(pk);
  add(pk, lathe([[0, 0.02], [PW.dia / 2 + 0.9, 0.02], [PW.dia / 2 + 0.9, 1.4], [PW.dia / 2 + 0.3, 2.0], [0, 2.0]], mat.alu, 96));
  add(pk, cyl(PW.dia / 2, PW.dia / 2, PW.h - 4.6, [std({ map: ribTex(80), roughness: 0.35, metalness: 0.85 }), mat.silver, mat.silver], 96)).position.y = 2 + (PW.h - 4.6) / 2;
  const topCv = canvas(1024, 1024); { const x = topCv.getContext('2d'); const k = 1024 / PW.dia; x.fillStyle = '#9a9ba0'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); x.scale(k, k);
    for (let i = 0; i < 72; i++) { x.save(); x.rotate(i / 72 * Math.PI * 2); x.fillStyle = '#5a5b60'; x.beginPath(); x.moveTo(PW.top_dia / 2, -0.3); x.lineTo(PW.dia / 2, -0.5); x.lineTo(PW.dia / 2, 0.5); x.lineTo(PW.top_dia / 2, 0.3); x.fill(); x.restore(); }
    x.save(); x.beginPath(); x.arc(0, 0, PW.top_dia / 2, 0, 7); x.clip(); x.drawImage(brushedTex(512, 205, 45).image, -PW.top_dia / 2, -PW.top_dia / 2, PW.top_dia, PW.top_dia); x.restore();
    x.save(); x.rotate(-Math.PI / 2 - 0.5); x.translate(7.6, 0); x.rotate(Math.PI / 2); txt(x, 'OFF', 0, 0.1, 2.3, 'center', '#1e1f22', 700); x.restore();
    x.save(); x.rotate(0.35); x.translate(7.6, 0); x.rotate(Math.PI / 2); txt(x, 'ON', 0, 0.1, 2.3, 'center', '#1e1f22', 700); x.restore();
    x.strokeStyle = '#1e1f22'; x.lineWidth = 0.3; x.beginPath(); x.arc(0, 0, 7.6, -Math.PI / 2 - 0.15, 0.05); x.stroke(); }
  const pc = add(pk, cyl(PW.dia / 2, PW.dia / 2 - 0.6, 2.6, [std({ map: ribTex(80), roughness: 0.35, metalness: 0.85 }), mat.silver, mat.silver], 96)); pc.position.y = PW.h - 1.3 - 0.0;
  capDecal(pk, PW.dia / 2 - 0.6, PW.h, std({ map: tex(topCv), roughness: 0.3, metalness: 0.8 }));
  const SLA = strobe.arc; const lensP0 = Math.PI / 2 - SLA.to_deg * Math.PI / 180; const lensPL = (SLA.to_deg - SLA.from_deg) * Math.PI / 180;
  add(pk, lathe([[SLA.r, 0.02], [SLA.r + 1.3, 0.02], [SLA.r + 1.3, 2.2], [SLA.r, 2.8]], mat.blueLit, 32, lensP0, lensPL), false);
  const glow = decal(50, 50, (x) => { const g = x.createRadialGradient(25, 25, 1, 25, 25, 25); g.addColorStop(0, 'rgba(40,140,255,0.6)'); g.addColorStop(1, 'rgba(40,140,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 50, 50); }, 8,
    { blending: THREE.AdditiveBlending, emissive: BLUE, emissiveIntensity: 0.2 });
  glow.position.copy(P(strobe.x + 8, strobe.y - 6, 0.12)); panel.add(glow);

  // ---------- EP adaptor, stylus light (raised) and its switch ----------
  const EP = ctl('deck.ep_adaptor'); const ep = new THREE.Group(); ep.position.copy(P(EP.x, EP.y)); panel.add(ep);
  const epCv = canvas(1024, 1024); { const x = epCv.getContext('2d'); x.fillStyle = '#c9cbcf'; x.fillRect(0, 0, 1024, 1024); for (let r = 4; r < 512; r += 2) { const v = 180 + Math.round((Math.random() - 0.5) * 50); x.strokeStyle = `rgb(${v},${v},${v + 4})`; x.lineWidth = 1.5; x.beginPath(); x.arc(512, 512, r, 0, 7); x.stroke(); }
    const g = x.createLinearGradient(0, 0, 1024, 1024); g.addColorStop(0, 'rgba(255,255,255,0.3)'); g.addColorStop(0.5, 'rgba(0,0,0,0.2)'); g.addColorStop(1, 'rgba(255,255,255,0.25)'); x.fillStyle = g; x.fillRect(0, 0, 1024, 1024); }
  add(ep, lathe([[EP.dia / 2, 0.02], [EP.seat_dia / 2, 0.02], [EP.seat_dia / 2, 0.5], [EP.dia / 2, 0.5]], mat.darkGrey, 96));
  const epT = std({ map: tex(epCv), color: 0xe2e3e6, roughness: 0.3, metalness: 0.25 });
  const epm = add(ep, cyl(EP.dia / 2, EP.dia / 2, EP.h - 0.8, [mat.alu, epT, mat.alu], 128)); epm.position.y = (EP.h - 0.8) / 2;
  add(ep, lathe([[EP.dia / 2 - 0.1, EP.h - 0.8], [EP.dia / 2 - 1.0, EP.h - 0.25], [EP.dia / 2 - 1.6, EP.h - 0.25]], mat.bright, 128));
  const ept = add(ep, new THREE.Mesh(new THREE.CircleGeometry(EP.dia / 2 - 1.5, 96), epT)); ept.rotation.x = -Math.PI / 2; ept.position.y = EP.h - 0.24;
  add(ep, cyl(EP.hole_dia / 2, EP.hole_dia / 2, 0.1, mat.hole, 32)).position.y = EP.h - 0.18;
  const SLt = ctl('deck.stylus_light'); const down = Q.get('light') === 'down'; const st = new THREE.Group(); st.position.copy(P(SLt.x, SLt.y)); panel.add(st);
  add(st, lathe([[SLt.post_dia / 2 + 0.2, 0.02], [SLt.dia / 2, 0.02], [SLt.dia / 2, 0.6], [SLt.post_dia / 2 + 0.2, 0.6]], mat.darkGrey, 48));
  const sh2 = down ? SLt.h : SLt.h_up; const pr = SLt.post_dia / 2;
  add(st, lathe([[0, 0.02], [pr, 0.02], [pr, sh2 - 1.8], [pr - 0.6, sh2 - 0.4], [pr - 2, sh2], [0, sh2]], mat.silver, 48));
  if (!down) { const win = add(st, box(4.6, 3.6, 0.6, std({ color: 0x15171b, roughness: 0.15, metalness: 0.3 }))); win.position.set(0, sh2 - 4.5, -pr + 0.2); }
  const SW = ctl('deck.stylus_light_switch'); const sw = new THREE.Group(); sw.position.copy(P(SW.x, SW.y)); panel.add(sw);
  add(sw, lathe([[SW.dia / 2 + 0.3, 0.02], [SW.hole_dia / 2, 0.02], [SW.hole_dia / 2, 0.4], [SW.dia / 2 + 0.3, 0.4]], mat.darkGrey, 48));
  add(sw, cyl(SW.dia / 2 - 0.2, SW.dia / 2 - 0.2, 0.15, [mat.alu, std({ map: brushedTex(256, 200, 40), roughness: 0.3, metalness: 0.85 }), mat.alu], 40)).position.y = SW.h + 0.08;

  // ---------- pitch frame (silver), slot, key legends + blue LEDs, RESET top and LED ----------
  const PF = ctl('pitch.fader'); const es = PF.escutcheon; const [ex0, ey0, ex1, ey1] = es.rect; const fr = new THREE.Shape(); fr.moveTo(ex0, ey0); fr.lineTo(ex1, ey0); fr.lineTo(ex1, ey1); fr.lineTo(ex0, ey1); fr.closePath();
  const inner = new THREE.Path(); inner.moveTo(ex0 + 1.5, ey0 + 1.5); inner.lineTo(ex0 + 1.5, ey1 - 1.5); inner.lineTo(ex1 - 1.5, ey1 - 1.5); inner.lineTo(ex1 - 1.5, ey0 + 1.5); inner.closePath(); fr.holes.push(inner);
  const fg = new THREE.ExtrudeGeometry(fr, { depth: es.h, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2 }); fg.rotateX(Math.PI / 2); fg.translate(-W / 2, es.h, 0);
  add(panel, new THREE.Mesh(fg, std({ color: es.color, roughness: 0.3, metalness: 0.8 })));
  const floor = add(panel, box(ex1 - ex0 - 3, 0.6, ey1 - ey0 - 3, std({ color: 0xb4b5b8, roughness: 0.45, metalness: 0.5 }))); floor.position.copy(P((ex0 + ex1) / 2, (ey0 + ey1) / 2, 0.3));
  const sl2 = PF.slot; const slot = add(panel, box(sl2.w, 0.1, sl2.y1 - sl2.y0, mat.hole)); slot.position.copy(P(sl2.x, (sl2.y0 + sl2.y1) / 2, 0.62));
  for (const id of ['deck.start_stop', 'deck.speed_33', 'deck.speed_45', 'pitch.range_x2']) { const c = ctl(id); // recolour the engine's dark key caps to the silver-grey keys
    for (const o of panel.children) if (o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.05 && Math.abs(o.position.z - c.y) < 0.05) o.traverse((m) => { if (m.isMesh) m.material = mat.key; }); }
  const keyLegend = (c) => { const m = decal(c.w, c.d, (x) => { const big = c.id === 'deck.start_stop';
      if (c.led) { txt(x, c.cap_text, 1.6, c.d / 2 + 0.1, 3.0, 'left', '#2a2b2e'); const l0 = c.led.x0 - (c.x - c.w / 2), l1 = c.led.x1 - (c.x - c.w / 2), t0 = c.led.y0 - (c.y - c.d / 2);
        x.fillStyle = '#1a1b1e'; x.fillRect(l0 - 0.3, t0 - 0.3, l1 - l0 + 0.6, c.led.y1 - c.led.y0 + 0.6); x.fillStyle = c.led.lit ? '#6cc4ff' : '#4a4c50'; x.fillRect(l0, t0, l1 - l0, c.led.y1 - c.led.y0); }
      else txt(x, c.cap_text, c.w / 2, c.d / 2, big ? 3.0 : 3.0, 'center', '#2a2b2e', 500); }, 30);
    m.position.copy(P(c.x, c.y, c.h + 0.03)); panel.add(m);
    if (c.led && c.led.lit) { const l = add(panel, box(c.led.x1 - c.led.x0, 0.12, c.led.y1 - c.led.y0, mat.blueLit), false); l.position.copy(P((c.led.x0 + c.led.x1) / 2, (c.led.y0 + c.led.y1) / 2, c.h + 0.05)); } };
  for (const id of ['deck.start_stop', 'deck.speed_33', 'deck.speed_45', 'pitch.range_x2']) keyLegend(ctl(id));
  const RS = ctl('pitch.reset'); const rt = add(panel, cyl(RS.dia / 2 - 0.6, RS.dia / 2 - 0.6, 0.2, [mat.alu, std({ map: brushedTex(512, 200, 45), roughness: 0.3, metalness: 0.85 }), mat.alu], 64)); rt.position.copy(P(RS.x, RS.y, RS.h + 0.1));
  const RL = ctl('pitch.reset_led'); const rlg = new THREE.Shape(); const rw = RL.w / 2, rd2 = RL.d / 2; rlg.absarc(rw - rd2, 0, rd2, -Math.PI / 2, Math.PI / 2); rlg.absarc(-rw + rd2, 0, rd2, Math.PI / 2, Math.PI * 1.5);
  const rlgeo = new THREE.ExtrudeGeometry(rlg, { depth: 0.5, bevelEnabled: false }); rlgeo.rotateX(-Math.PI / 2); const rl = add(panel, new THREE.Mesh(rlgeo, mat.blueLit), false); rl.position.copy(P(RL.x, RL.y, 0.02));

  // ---------- optional dust cover (?cover=1), hinged at the rear blocks ----------
  if (Q.get('cover') === '1') { const DC = B.dust_cover; const cm = new THREE.MeshPhysicalMaterial({ color: 0x1c1e22, roughness: 0.08, metalness: 0, transparent: true, opacity: 0.3, depthWrite: false, side: THREE.DoubleSide });
    const fh = val(DC.height_above_top_mm); const c1 = new THREE.Mesh(new THREE.BoxGeometry(W - 1, fh, D - 1), cm); c1.position.copy(P(W / 2, D / 2, fh / 2)); c1.renderOrder = 5; panel.add(c1); }
}
