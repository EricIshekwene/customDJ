// extra.js for this hybrid direct-drive DJ turntable: shapes the engine does not have. Everything is read from dossier.json.
// Draws: a drafted lower body with the open rear connection well and two cover-mount pockets, two-tier damper feet,
// underside plate and damper pad, the platter (stepped strobe cone with four dot rows, lit by the white platter light),
// slipmat and spindle, a parametric S-shaped tone arm without head shell (SME collar, counterweight with scale ring,
// inverted-U gimbal yoke, knurled height ring, anti-skating wheel, lock, cue lever, lift bar, arm rest with clamp),
// the motor knob with its light lens, the stylus light post, key legends, the mode-key frames, the LCD digits and the reset LED.
// Adapted from the sl-1200mk7 arm/platter builder. Query options: ?arm=<deg> (swing the arm about its pivot), ?lights=0 (unpowered look).
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const Q = new URLSearchParams(typeof location !== 'undefined' ? location.search : '');
  const powered = Q.get('lights') !== '0';
  const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);
  const ctl = (id) => dossier.top_panel.controls.find((c) => c.id === id);
  const byType = (t) => dossier.top_panel.controls.find((c) => c.type === t);
  const B = dossier.body; const E = B.engine || {}; const M = B.measured;
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const mat = {
    body: std({ color: E.body_color || '#222326', roughness: E.body_roughness ?? 0.55, metalness: E.body_metalness ?? 0.2, side: THREE.DoubleSide }),
    satin: std({ color: 0x151619, roughness: 0.42, metalness: 0.45 }),
    gloss: std({ color: 0x0c0c0e, roughness: 0.18, metalness: 0.35 }),
    black: std({ color: 0x0b0b0d, roughness: 0.6, metalness: 0.1 }),
    hole: std({ color: 0x030304, roughness: 0.95 }),
    rubber: std({ color: 0x0d0d0f, roughness: 0.92 }),
    chrome: std({ color: 0xd8dadd, roughness: 0.14, metalness: 1 }),
    bright: std({ color: 0xd4d6da, roughness: 0.22, metalness: 0.85, emissive: 0x3a3b3e, emissiveIntensity: 0.5 }),
    plate: std({ color: 0x28292d, roughness: 0.6, metalness: 0.15 }),
    gold: std({ color: 0xb08a3a, roughness: 0.35, metalness: 0.9 }),
  };
  const add = (parent, m, sh = true) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = sh; o.receiveShadow = true; } }); parent.add(m); return m; };
  const lathe = (pts, m, seg = 96, p0 = 0, pl = Math.PI * 2) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg, p0, pl), m);
  const cyl = (r0, r1, h, m, seg = 48) => new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m);
  const box = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  const P = (x, y, h = 0) => new THREE.Vector3(X(x), h, y); // deck mm -> panel group (height above the top face)
  const G = (x, y, z) => new THREE.Vector3(X(x), z, Z(y)); // deck mm + height above the desk -> body group
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const font = (x, mm, wgt = 600) => { x.font = `${wgt} ${mm}px Helvetica, Arial, sans-serif`; };
  const decal = (wmm, dmm, draw, pxmm = 24, opts = {}) => { // transparent printed plane, drawn in mm, origin top-left, lying flat
    const cv = canvas(Math.round(wmm * pxmm), Math.round(dmm * pxmm)); const x = cv.getContext('2d'); x.scale(pxmm, pxmm); draw(x);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(wmm, dmm), new THREE.MeshStandardMaterial({ map: tex(cv), transparent: true, roughness: 0.6, depthWrite: false, ...opts }));
    m.rotation.x = -Math.PI / 2; m.renderOrder = 2; return m; };
  const knurlTex = (n = 72, rows = 8, light = '#3a3b40', dark = '#0b0b0d') => { const cv = canvas(n * 8, rows * 8); const x = cv.getContext('2d'); x.fillStyle = dark; x.fillRect(0, 0, cv.width, cv.height);
    for (let i = 0; i < n; i++) for (let j = 0; j < rows; j++) { const g = x.createLinearGradient(i * 8, 0, i * 8 + 8, 0); g.addColorStop(0, dark); g.addColorStop(0.45, light); g.addColorStop(1, dark); x.fillStyle = g; x.fillRect(i * 8 + 1, j * 8 + 1, 6, 6); }
    return tex(cv); };
  const capDecal = (parent, r, h, m) => { const c2 = new THREE.Mesh(new THREE.CircleGeometry(r, 96), m); c2.rotation.x = -Math.PI / 2; c2.position.y = h + 0.02; parent.add(c2); return c2; };
  const txt = (x, s, cx, cy, mm, col = '#e8e9ec', al = 'center', wgt = 600) => { font(x, mm, wgt); x.fillStyle = col; x.textAlign = al; x.textBaseline = 'middle'; x.fillText(s, cx, cy); };
  const LEG = E.legend_color || '#e8e9ec';

  // ---------- hide the engine's plain lower shell, cylinder feet and the plain face print planes: replaced below ----------
  const footR = val(B.feet.diameter_mm) / 2;
  for (const o of [...group.children]) {
    if (o.isMesh && o.geometry) { const g = o.geometry; g.computeBoundingBox(); const bb = g.boundingBox;
      if (g.type === 'BufferGeometry' && bb.min.y > M.lower_body.z0 - 1 && bb.max.y < M.lower_body.z1 + 0.5 && bb.max.x - bb.min.x > W - 3) o.visible = false;
      if (g.type === 'CylinderGeometry' && Math.abs(g.parameters.radiusTop - footR) < 0.01) o.visible = false; }
    if (o.isGroup && o !== panel) for (const m of o.children) if (m.isMesh && m.geometry.type === 'PlaneGeometry' && m.material.map) m.visible = false; // face prints carry only brand marks and the well
  }

  // ---------- lower body: drafted walls, rear well (open at the bottom) and two cover-mount pockets ----------
  const dr = M.wall_draft_mm; const z0 = M.lower_body.z0, z1 = M.lower_body.z1;
  const prof = [[z1, dr.inset[0]], [dr.at_z[1], dr.inset[1]], [36.0, 3.3], [33.0, 4.4], [30.5, 6.0], [z0, dr.inset[2]]]; // rounding under the draft (rear elevation)
  const insetAt = (z) => { for (let i = 0; i < prof.length - 1; i++) { const [za, ia] = prof[i], [zb, ib] = prof[i + 1]; if (z <= za && z >= zb) return ia + (ib - ia) * (za - z) / (za - zb); } return z > z1 ? prof[0][1] : prof[prof.length - 1][1]; };
  const SI = B.side_insets.find((s) => s.face === 'rear'); const wx0 = W - SI.y1, wx1 = W - SI.y0, wd = val(SI.depth_mm, 25); const wz1 = SI.z1;
  const pockets = (B.rear_pockets || []).map((p) => ({ x0: W - p.u1, x1: W - p.u0, z0: p.z0, z1: p.z1, d: p.depth_mm })).sort((a, b) => a.x0 - b.x0);
  const outline = (ins, z) => { const notches = []; if (z <= wz1 + 1e-6) notches.push({ x0: wx0, x1: wx1, d: wd });
    for (const p of pockets) if (z >= p.z0 - 1e-6) notches.push(p); notches.sort((a, b) => a.x0 - b.x0);
    const pts = [[ins, ins]]; for (const n of notches) pts.push([n.x0, ins], [n.x0, n.d], [n.x1, n.d], [n.x1, ins]);
    pts.push([W - ins, ins], [W - ins, D - ins], [ins, D - ins]); return pts; };
  const loft = (zs, notchZ, cap) => { const pos = []; const v = (p, z) => [X(p[0]), z, Z(p[1])]; const rings = zs.map((z) => [outline(insetAt(z), notchZ), z]);
    for (let k = 0; k < rings.length - 1; k++) { const [bot, za] = rings[k], [top, zb] = rings[k + 1]; const n = bot.length;
      for (let i = 0; i < n; i++) { const j = (i + 1) % n; pos.push(...v(bot[i], za), ...v(top[j], zb), ...v(bot[j], za), ...v(bot[i], za), ...v(top[i], zb), ...v(top[j], zb)); } }
    if (cap) { const [b0, zc] = rings[0]; for (const t of THREE.ShapeUtils.triangulateShape(b0.map((p) => new THREE.Vector2(p[0], p[1])), [])) pos.push(...t.flatMap((k) => v(b0[k], zc))); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals(); return add(group, new THREE.Mesh(g, mat.body)); };
  const pz = pockets.length ? pockets[0].z0 : 42;
  loft([z0, 30.5, 33.0, 36.0, dr.at_z[1], pz], pz - 0.5, true); // well notch only
  loft([pz, wz1], pz + 0.5); // well + pockets
  loft([wz1, z1], wz1 + 0.5); // pockets only
  const hquad = (xa, xb, ya, yb, z) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(xb - xa, yb - ya), mat.body); m.rotation.x = -Math.PI / 2; m.position.copy(G((xa + xb) / 2, (ya + yb) / 2, z)); return add(group, m); };
  hquad(wx0, wx1, insetAt(wz1) - 0.2, wd, wz1); for (const p of pockets) hquad(p.x0, p.x1, insetAt(p.z0) - 0.2, p.d, p.z0);
  // underside: bottom plate and square damper pad
  const UB = B.bottom_parts.bottom_plate; const ub = add(group, box(UB.x1 - UB.x0, UB.z1 - UB.z0, UB.y1 - UB.y0, mat.black)); ub.position.copy(G((UB.x0 + UB.x1) / 2, (UB.y0 + UB.y1) / 2, (UB.z0 + UB.z1) / 2));
  const DP = B.bottom_parts.damper_pad; const dps = new THREE.Shape(); { const r = DP.r, a = DP.x0, b = DP.x1, c = DP.y0, d = DP.y1; dps.moveTo(a + r, c); dps.lineTo(b - r, c); dps.quadraticCurveTo(b, c, b, c + r); dps.lineTo(b, d - r); dps.quadraticCurveTo(b, d, b - r, d); dps.lineTo(a + r, d); dps.quadraticCurveTo(a, d, a, d - r); dps.lineTo(a, c + r); dps.quadraticCurveTo(a, c, a + r, c); }
  const dpg = new THREE.ExtrudeGeometry(dps, { depth: DP.z1 - DP.z0, bevelEnabled: false }); dpg.rotateX(Math.PI / 2); dpg.translate(-W / 2, DP.z1, -D / 2); add(group, new THREE.Mesh(dpg, mat.rubber));
  // rear well: plate colour on the back wall, frames, labels, screws; sockets moved back onto it
  const RP = dossier.rear_panel; const wallZ = Z(wd) - 0.03;
  const wellW = SI.y1 - SI.y0, wellH = wz1 - z0;
  { const cv = canvas(Math.round(wellW * 16), Math.round(wellH * 16)); const x = cv.getContext('2d'); x.scale(16, 16); x.fillStyle = '#26272b'; x.fillRect(0, 0, wellW, wellH);
    const U = (xx) => (W - xx) - SI.y0, V = (z) => wz1 - z; const rc = (id) => RP.controls.find((c) => c.id === id);
    x.strokeStyle = '#4a4c51'; x.lineWidth = 0.35; const frame = (ua, ub2, za, zb) => { x.beginPath(); x.roundRect(ua, V(zb), ub2 - ua, zb - za, 1.2); x.stroke(); };
    const rcaU = ['rear.phono_out_r', 'rear.phono_out_l', 'rear.line_out_r', 'rear.line_out_l'].map((id) => U(rc(id).x));
    frame(Math.min(...rcaU) - 8.5, Math.max(...rcaU) + 8.5, 36.0, 56.5); frame(U(rc('rear.tt_link').x) - 10, U(rc('rear.usb').x) + 9, 36.0, 56.5);
    for (const p of RP.prints) { if (p.kind === 'printed_text' && p.x !== undefined) txt(x, p.text, U(p.x), V(p.z), 1.7, '#9fa1a6', 'center', 500);
      if (p.kind === 'printed_icon' && p.icon === 'weee') { const cx = U(p.x), cz = V(p.z), s = p.size_mm / 2; x.strokeStyle = '#9fa1a6'; x.lineWidth = 0.3; x.strokeRect(cx - s * 0.45, cz - s * 0.55, s * 0.9, s * 1.05);
        x.beginPath(); x.moveTo(cx - s * 0.75, cz - s * 0.8); x.lineTo(cx + s * 0.75, cz + s * 0.7); x.moveTo(cx + s * 0.75, cz - s * 0.8); x.lineTo(cx - s * 0.75, cz + s * 0.7); x.stroke(); x.fillStyle = '#9fa1a6'; x.fillRect(cx - s * 0.6, cz + s * 0.85, s * 1.2, 0.7); } }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(wellW, wellH), std({ map: tex(cv), roughness: 0.7 })); m.rotation.y = Math.PI; m.position.set(X((wx0 + wx1) / 2), (z0 + wz1) / 2, wallZ); group.add(m); }
  for (const p of RP.prints) if (p.kind === 'screws') for (const [sx, sz] of p.points_xz) { const s = add(group, cyl(p.dia / 2, p.dia / 2, 0.8, mat.satin, 20)); s.rotation.x = Math.PI / 2; s.position.copy(G(sx, wd - 0.4, sz)); }
  for (const p of pockets) for (const [du, dz] of [[6, 5], [p.x1 - p.x0 - 6, 5], [6, p.z1 - p.z0 - 7], [p.x1 - p.x0 - 6, p.z1 - p.z0 - 7]]) { const s = add(group, cyl(1.3, 1.3, 0.6, mat.hole, 16)); s.rotation.x = Math.PI / 2; s.position.copy(G(p.x0 + du, p.d - 0.3, p.z0 + dz)); }
  for (const o of group.children) { // engine rear parts sit on the outer wall: move them back onto the well wall
    if (!o.isGroup || o === panel || o.position.z > -D / 2 + 4) continue; const c = RP.controls.find((q) => Math.abs(X(q.x) - o.position.x) < 0.3 && Math.abs(q.z - o.position.y) < 0.3); if (c) { o.position.z = Z(wd) - 0.02; if (c.style === 'rocker') o.visible = false; } }
  for (const c of RP.controls.filter((q) => q.style === 'rocker')) { // rocker power switch: flush frame, rocker tilted toward ON (right in the rear view)
    const fr = add(group, box(c.w, c.hgt, 2.2, mat.black)); fr.position.copy(G(c.x, wd - 1.1, c.z));
    const rk = add(group, box(c.rocker.w, c.rocker.h, 2.6, mat.gloss)); rk.position.copy(G(c.rocker.x, wd - 2.4, c.z)); rk.rotation.y = 0.14; }

  // ---------- damper feet from the rear-elevation profile ----------
  const F = B.feet; const fp = F.profile_z_r; const split = 13.7;
  for (const f of F.centres_mm) { const o = new THREE.Group(); o.position.copy(G(f.x, f.y, 0));
    const lo = fp.filter(([z]) => z <= split).map(([z, r]) => [r, z]), hi = fp.filter(([z]) => z >= split).map(([z, r]) => [r, z]);
    o.add(lathe([[0, 0], ...lo, [0, split]], mat.rubber, 72)); o.add(lathe([[0, split], ...hi, [0, val(F.height_mm)]], mat.satin, 72));
    const band = cyl(34.05, 34.05, 6, std({ color: 0x1a1b1e, roughness: 0.3, metalness: 0.5 }), 72); band.position.y = 7.6; o.add(band); add(group, o); }

  // ---------- platter: stepped strobe cone, dot rows, slipmat, spindle ----------
  const PL = byType('turntable_platter'); const rim = PL.rim; const g0 = new THREE.Group(); g0.position.copy(P(PL.x, PL.y)); panel.add(g0);
  const platMat = std({ color: PL.platter_color || '#141518', roughness: 0.4, metalness: 0.55 });
  add(g0, lathe([[0, rim.top_h - 0.3], [rim.chamfer_top_r - 0.4, rim.top_h - 0.3], [rim.chamfer_top_r, rim.top_h]], std({ color: 0x0e0e10, roughness: 0.85 }), 160)); // rubber-lined top
  add(g0, lathe([[rim.chamfer_top_r, rim.top_h], [rim.cone_top_r, rim.cone_top_h]], mat.bright, 200)); // bright chamfer
  add(g0, lathe([[rim.cone_top_r, rim.cone_top_h], [rim.lip_r, rim.lip_top_h]], platMat, 200)); // strobe cone
  add(g0, lathe([[rim.lip_r, rim.lip_top_h], [rim.bottom_r, rim.lip_top_h - 0.3], [rim.bottom_r, rim.bottom_h], [rim.bottom_r - 3, rim.bottom_h - 0.3]], mat.bright, 200)); // turned lip
  add(g0, lathe([[rim.bottom_r - 3, rim.bottom_h - 0.3], [150, 2.0], [0, 2.0]], mat.black, 120)); // underside
  const slope = [rim.lip_r - rim.cone_top_r, rim.lip_top_h - rim.cone_top_h]; const sl = Math.hypot(...slope); const nrm = new THREE.Vector3(-slope[1] / sl, slope[0] / sl, 0);
  const SLt0 = byType('strobe_light'); const litA = Math.atan2(SLt0.y - PL.y, SLt0.x - PL.x);
  const dotMat = std({ color: PL.dot_color || '#d6d8dc', roughness: 0.2, metalness: 0.8, emissive: 0x5a5c60, emissiveIntensity: 0.5 });
  const dotLit = std({ color: 0xffffff, roughness: 0.2, metalness: 0.2, emissive: 0xe8f0ff, emissiveIntensity: powered ? 1.6 : 0.4 });
  const disc = new THREE.CircleGeometry(0.5, 14); const all = [];
  for (const row of PL.strobe.rows) { const t = (row.r_top_view - rim.cone_top_r) / slope[0]; const h = rim.cone_top_h + t * slope[1]; const r = row.r_top_view;
    for (let i = 0; i < row.count; i++) { const a = (i + (row.count % 2 ? 0.5 : 0)) / row.count * Math.PI * 2; const da = Math.abs(((a - litA + Math.PI * 3) % (Math.PI * 2)) - Math.PI);
      all.push({ a, r, h, s: row.dot_mm, lit: powered && da < 0.32 }); } }
  for (const lit of [false, true]) { const list = all.filter((q) => q.lit === lit); if (!list.length) continue; const im = new THREE.InstancedMesh(disc, lit ? dotLit : dotMat, list.length); const m4 = new THREE.Matrix4(); const q4 = new THREE.Quaternion(); const zA = new THREE.Vector3(0, 0, 1);
    list.forEach((q, i) => { const n = new THREE.Vector3(nrm.x * Math.cos(q.a), nrm.y, nrm.x * Math.sin(q.a)); q4.setFromUnitVectors(zA, n);
      m4.compose(new THREE.Vector3(q.r * Math.cos(q.a), q.h, q.r * Math.sin(q.a)).addScaledVector(n, 0.04), q4, new THREE.Vector3(q.s, q.s, 1)); im.setMatrixAt(i, m4); });
    im.renderOrder = 1; g0.add(im); }
  const SM = PL.slipmat; const mcv = canvas(2048, 2048); { const x = mcv.getContext('2d'); x.fillStyle = SM.color; x.fillRect(0, 0, 2048, 2048);
    const im = x.getImageData(0, 0, 2048, 2048); for (let i = 0; i < im.data.length; i += 4) { const n = (Math.random() - 0.5) * 18; im.data[i] += n; im.data[i + 1] += n; im.data[i + 2] += n; } x.putImageData(im, 0, 0);
    const k = 1024 / (SM.dia / 2); x.strokeStyle = SM.ring_color; x.lineWidth = (SM.ring_r1 - SM.ring_r0) * k; x.beginPath(); x.arc(1024, 1024, (SM.ring_r0 + SM.ring_r1) / 2 * k, 0, 7); x.stroke(); }
  const matTop = std({ map: tex(mcv), roughness: 0.97 }); const sm = add(g0, cyl(SM.dia / 2, SM.dia / 2, SM.thickness, [std({ color: SM.color, roughness: 0.97 }), matTop, matTop], 160)); sm.position.y = SM.top_h - SM.thickness / 2;
  const sp = ctl('deck.spindle'); add(g0, lathe([[0, SM.top_h], [sp.dia / 2 + 2.2, SM.top_h], [sp.dia / 2 + 1.6, SM.top_h + 1.2], [sp.dia / 2, SM.top_h + 1.4], [sp.dia / 2, sp.h - 2.2], [sp.dia / 2 - 1.0, sp.h - 0.8], [1.2, sp.h], [0, sp.h]], mat.chrome, 40));

  // ---------- tone arm (parametric, no head shell) ----------
  const TA = byType('tonearm'); const T = TA.tonearm; const pv = T.pivot; const H = val(T.arm_axis_h_mm); const Hend = val(T.collar_axis_h_mm, H); const tr = val(T.tube_dia_mm) / 2;
  const yaw = (parseFloat(Q.get('arm')) || 0) * Math.PI / 180;
  const arm = new THREE.Group(); arm.position.copy(P(pv.x, pv.y)); arm.rotation.y = -yaw; panel.add(arm);
  const A = (x, y, h) => new THREE.Vector3(x - pv.x, h, y - pv.y);
  const armMat = std({ color: 0x111113, roughness: 0.34, metalness: 0.55 });
  const tp = T.tube_path_rest_xy.points; let acc = 0; const lens = tp.map((p, i) => (i ? (acc += Math.hypot(p[0] - tp[i - 1][0], p[1] - tp[i - 1][1])) : 0));
  const curve = new THREE.CatmullRomCurve3(tp.map(([x, y], i) => A(x, y, H + (Hend - H) * lens[i] / acc)), false, 'centripetal');
  add(arm, new THREE.Mesh(new THREE.TubeGeometry(curve, 140, tr, 24, false), armMat));
  const SC = T.sme_collar; const ca = Math.atan2(SC.end_xy[0] - SC.start_xy[0], SC.end_xy[1] - SC.start_xy[1]); const coll = new THREE.Group(); coll.position.copy(A(SC.start_xy[0], SC.start_xy[1], Hend)); coll.rotation.y = ca; arm.add(coll);
  const ckn = std({ map: knurlTex(40, 3, '#3c3d42'), roughness: 0.45, metalness: 0.6 });
  const c1 = add(coll, cyl(SC.dia_mm / 2 - 1.2, SC.dia_mm / 2, 3, armMat, 40)); c1.rotation.x = Math.PI / 2; c1.position.z = 1.5;
  const c2 = add(coll, cyl(SC.dia_mm / 2, SC.dia_mm / 2, SC.len_mm - 4, [ckn, armMat, armMat], 40)); c2.rotation.x = Math.PI / 2; c2.position.z = 3 + (SC.len_mm - 4) / 2;
  const c3 = add(coll, cyl(SC.dia_mm / 2 - 0.4, SC.dia_mm / 2 - 0.4, 1, armMat, 40)); c3.rotation.x = Math.PI / 2; c3.position.z = SC.len_mm - 0.5;
  const c4 = add(coll, cyl(4.2, 4.2, 0.2, mat.hole, 24)); c4.rotation.x = Math.PI / 2; c4.position.z = SC.len_mm + 0.02;
  for (let i = 0; i < 4; i++) { const a = Math.PI / 4 + i * Math.PI / 2; const pin = add(coll, cyl(0.5, 0.5, 2, mat.gold, 8)); pin.rotation.x = Math.PI / 2; pin.position.set(2.6 * Math.cos(a), 2.6 * Math.sin(a), SC.len_mm - 0.6); }
  // rear stub, counterweight with the stylus-pressure scale ring
  const rd = T.rear_stub.dir_xy; const rear = new THREE.Group(); rear.rotation.y = Math.atan2(rd[0], rd[1]); rear.position.y = H; arm.add(rear);
  const along = (m, za, zb) => { m.rotation.x = Math.PI / 2; m.position.z = (za + zb) / 2; add(rear, m); return m; };
  along(cyl(T.rear_stub.dia_mm / 2, T.rear_stub.dia_mm / 2, T.rear_stub.length_mm - 8, armMat), 8, T.rear_stub.length_mm);
  const CW = T.counterweight; const cl = val(CW.length_mm); const c0 = val(CW.centre_behind_pivot_mm) - cl / 2; const cwr = val(CW.dia_mm) / 2; const cwMat = std({ color: 0x141518, roughness: 0.36, metalness: 0.55 });
  const scaleCv = canvas(1024, 64); { const x = scaleCv.getContext('2d'); x.fillStyle = '#101113'; x.fillRect(0, 0, 1024, 64); x.fillStyle = '#dfe2e8'; font(x, 30);
    x.textAlign = 'center'; x.textBaseline = 'middle'; for (let i = 0; i < 40; i++) { const u = i / 40 * 1024; x.fillRect(u, 0, 3, i % 5 ? 14 : 24); if (i % 5 === 0) x.fillText(String((i / 5) * 0.5).replace(/\.0$/, ''), u + 10, 44); } }
  const PR = CW.pressure_ring; const scaleMat = std({ map: tex(scaleCv), roughness: 0.45, metalness: 0.3 });
  along(cyl(PR.dia_mm / 2, PR.dia_mm / 2 - 0.8, PR.len_mm, [scaleMat, cwMat, cwMat], 64), c0 - PR.len_mm, c0);
  const kw = std({ map: knurlTex(110, 6, '#3a3b40'), roughness: 0.5, metalness: 0.5 });
  const gr = CW.grip_rows.from_end_mm; along(cyl(cwr, cwr, cl, [cwMat, cwMat, cwMat], 96), c0, c0 + cl);
  for (const g of gr) along(cyl(cwr + 0.15, cwr + 0.15, 4.5, [kw, cwMat, cwMat], 96), c0 + cl - g - 4.5, c0 + cl - g);
  const ec = CW.end_cap; const endZ = c0 + cl; along(cyl(ec.dia_mm / 2, ec.dia_mm / 2, 0.6, cwMat, 64), endZ, endZ + 0.6);
  const hole = along(cyl(ec.dia_mm / 2 - 4.5, ec.dia_mm / 2 - 4.5, 0.2, mat.hole, 48), endZ + 0.6, endZ + 0.8); const gring = along(new THREE.Mesh(new THREE.TorusGeometry(ec.dia_mm / 2 - 4.3, 0.35, 8, 48), mat.gold), endZ + 0.7, endZ + 0.7); gring.rotation.x = 0;
  // gimbal: housing, inverted-U yoke over the tube, bearing screws
  const GB = T.gimbal; const BS = T.base; const ringH = val(BS.ring_h_mm), platH = val(BS.platform_h_mm);
  const yoke = new THREE.Group(); yoke.rotation.y = -GB.yaw_deg * Math.PI / 180; const yo = GB.centre_offset_xy || [0, 0]; yoke.position.set(yo[0], 0, yo[1]); arm.add(yoke); // yaw: degrees from +x toward the front
  const yl = GB.yoke_len_mm / 2, yh0 = GB.bottom_h_mm, yh1 = val(GB.top_h_mm), leg = 4.5, ih = H + tr + 4.5; const yw = GB.yoke_w_mm * 0.7;
  const ys = new THREE.Shape(); ys.moveTo(-yl, yh0); ys.absellipse(0, yh0, yl, yh1 - yh0, Math.PI, 0, true); ys.lineTo(yl - leg, yh0); ys.absellipse(0, yh0, yl - leg, ih - yh0, 0, Math.PI, false); ys.closePath(); // slim arch over the tube
  const yg = new THREE.ExtrudeGeometry(ys, { depth: yw - 1.2, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelSegments: 3, curveSegments: 24 }); yg.translate(0, 0, -(yw - 1.2) / 2); add(yoke, new THREE.Mesh(yg, armMat));
  for (const s of [-1, 1]) { const b = add(yoke, cyl(2.4, 2.4, 1.6, mat.chrome, 20)); b.rotation.z = Math.PI / 2; b.position.set(s * (yl * Math.sqrt(Math.max(0, 1 - ((H - yh0) / (yh1 - yh0)) ** 2)) + 0.6), H, 0); }
  const tsc = add(yoke, cyl(GB.pivot_screw_dia_mm / 2, GB.pivot_screw_dia_mm / 2, 2.2, mat.black, 32)); tsc.position.y = yh1 + 1.1; const tsc2 = add(yoke, cyl(3, 3, 1.2, mat.chrome, 24)); tsc2.position.y = yh1 + 2.6;
  const hub = add(yoke, cyl(3.2, 3.2, 2 * (yl - leg) - 1, armMat, 24)); hub.rotation.z = Math.PI / 2; hub.position.y = H; // bearing sleeve around the tube
  const base = new THREE.Group(); base.position.copy(P(pv.x, pv.y)); panel.add(base);
  const hr = val(BS.height_ring_dia_mm) / 2; const ringCv = canvas(1024, 1024); { const x = ringCv.getContext('2d'); x.fillStyle = '#111214'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); const k = 512 / hr; x.scale(k, k);
    x.fillStyle = '#dfe1e5'; for (let i = 0; i <= 12; i++) { const a = (110 - i * 15) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(39.6, -0.17, i % 2 ? 1.4 : 2.6, 0.34); x.restore();
      if (i % 2 === 0) { const rr = 37.9; x.save(); x.translate(rr * Math.cos(a), rr * Math.sin(a)); x.rotate(a - Math.PI / 2); font(x, 2.4); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(i / 2), 0, 0); x.restore(); } }
    const s = 'HEIGHT ADJ.'; [...s].forEach((ch, i) => { const a = (-112 - (i - (s.length - 1) / 2) * 3.6) * Math.PI / 180; x.save(); x.translate(41 * Math.cos(a), 41 * Math.sin(a)); x.rotate(a - Math.PI / 2); font(x, 2.2); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(ch, 0, 0); x.restore(); }); }
  const hrm = add(base, cyl(hr, hr, ringH, [std({ map: knurlTex(220, 3, '#36373c'), roughness: 0.5, metalness: 0.45 }), mat.satin, mat.satin], 160)); hrm.position.y = ringH / 2;
  capDecal(base, hr, ringH, std({ map: tex(ringCv), roughness: 0.5, metalness: 0.3 }));
  const pr = val(BS.platform_dia_mm) / 2; add(base, lathe([[0, ringH], [pr, ringH], [pr, platH - 0.8], [pr - 0.8, platH], [0, platH]], mat.satin, 120));
  const slotCv = canvas(512, 512); { const x = slotCv.getContext('2d'); x.clearRect(0, 0, 512, 512); x.translate(256, 256); const k = 256 / pr; x.scale(k, k); x.strokeStyle = '#050506'; x.lineWidth = 3.2; x.beginPath(); x.arc(0, 0, pr - 6, Math.PI * 0.55, Math.PI * 1.15); x.stroke(); x.beginPath(); x.arc(0, 0, pr - 6, -Math.PI * 0.05, Math.PI * 0.3); x.stroke(); }
  const sd = new THREE.Mesh(new THREE.CircleGeometry(pr, 96), std({ map: tex(slotCv), transparent: true, roughness: 0.6, depthWrite: false })); sd.rotation.x = -Math.PI / 2; sd.position.y = platH + 0.03; base.add(sd);
  add(base, lathe([[0, platH], [GB.housing_dia_mm / 2 + 3, platH], [GB.housing_dia_mm / 2 + 3, platH + 2.5], [GB.housing_dia_mm / 2, platH + 3.5], [GB.housing_dia_mm / 2, yh0 + 1], [0, yh0 + 1]], armMat, 64));
  // anti-skating wheel, ring lock, cue lever, lift bar, arm rest with clamp
  const AS = T.anti_skating; const asg = new THREE.Group(); asg.position.copy(P(AS.x, AS.y, ringH)); panel.add(asg); const asH = val(ctl('tonearm.anti_skating').h) - ringH;
  add(asg, cyl(AS.knurl_dia_mm / 2 - 3, AS.knurl_dia_mm / 2 - 2, asH - 5.5, mat.satin, 48)).position.y = (asH - 5.5) / 2;
  const asCv = canvas(512, 512); { const x = asCv.getContext('2d'); x.fillStyle = '#16171a'; x.fillRect(0, 0, 512, 512); x.translate(256, 256); const R = AS.dia_mm / 2; const k = 256 / R; x.scale(k, k); x.fillStyle = '#e4e6ea';
    for (let i = 0; i <= 30; i++) { const a = (-215 + i * 8.33) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(R - 2.2, -0.1, i % 10 ? 0.9 : 1.6, 0.2); x.restore(); if (i % 10 === 0) { const rr = R - 3.9; font(x, 1.9); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(i / 10), rr * Math.cos(a), rr * Math.sin(a)); } }
    const s = 'ANTI-SKATING'; [...s].forEach((ch, i) => { const a = (-90 + (i - (s.length - 1) / 2) * 11) * Math.PI / 180; const rr = R - 4.4; x.save(); x.translate(rr * Math.cos(a), rr * Math.sin(a)); x.rotate(a + Math.PI / 2); font(x, 1.7); x.fillText(ch, 0, 0); x.restore(); });
    x.fillStyle = '#0c0c0e'; x.beginPath(); x.arc(0, 0, AS.cap_dia_mm / 2, 0, 7); x.fill(); }
  const asm = add(asg, cyl(AS.dia_mm / 2, AS.dia_mm / 2, 5.5, [std({ map: knurlTex(90, 2, '#44454a'), roughness: 0.45, metalness: 0.6 }), mat.satin, mat.satin], 96)); asm.position.y = asH - 2.75; capDecal(asg, AS.dia_mm / 2, asH, std({ map: tex(asCv), roughness: 0.4, metalness: 0.4 }));
  const LK = T.lock; const lkg = new THREE.Group(); lkg.position.copy(P(LK.x, LK.y, ringH)); panel.add(lkg);
  add(lkg, cyl(LK.dia_mm / 2, LK.dia_mm / 2, 5, [std({ map: knurlTex(36, 2, '#4a4b50'), roughness: 0.45, metalness: 0.6 }), mat.satin, mat.satin], 40)).position.y = 2.5;
  const CL = T.cue_lever; const clH = platH + 3.5; const tipL = CL.tip_d;
  add(panel, cyl(3.2, 3.2, 4, mat.satin, 24)).position.copy(P(CL.x, CL.y0, platH + 2));
  add(panel, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([P(CL.x, CL.y0, clH), P(CL.x, (CL.y0 + CL.y1) / 2, clH + 1.2), P(CL.x, CL.tip[1] - tipL, clH + 2.2)]), 24, 1.0, 10, false), std({ color: 0x1a1b1e, roughness: 0.3, metalness: 0.8 })));
  const tip = add(panel, cyl(CL.tip_w / 2, CL.tip_w / 2 - 0.4, tipL, mat.gloss, 24)); tip.rotation.x = Math.PI / 2; tip.position.copy(P(CL.x, CL.tip[1] - tipL / 2, clH + 2.4));
  const AL = T.arm_lift; const lift = add(panel, box(AL.w, 2.2, 3.4, mat.rubber)); lift.position.copy(P(AL.x, AL.y, H - tr - 2.6)); lift.rotation.y = 0.15;
  add(panel, cyl(1.8, 1.8, H - tr - 3.7 - platH, mat.satin, 16)).position.copy(P(AL.x + AL.w / 2 - 3, AL.y, platH + (H - tr - 3.7 - platH) / 2));
  const AR = T.arm_rest; const rH = Hend + (H - Hend) * 0.5; const ar = new THREE.Group(); ar.position.copy(P(AR.x, AR.y)); panel.add(ar);
  add(ar, lathe([[0, 0.02], [AR.d / 2 + 1.2, 0.02], [AR.d / 2 + 0.6, 2.5], [3.0, 5], [3.0, rH - tr - 3], [0, rH - tr - 3]], mat.satin, 32));
  const cr = add(ar, box(AR.w, 3, AR.d, mat.satin)); cr.position.y = rH - tr - 1.5;
  for (const s of [-1, 1]) { const w3 = add(ar, box(1.6, 6, AR.d, mat.satin)); w3.position.set(s * (tr + 1.2), rH - tr + 2, 0); }
  const clamp = add(ar, new THREE.Mesh(new THREE.TorusGeometry(tr + 1.2, 1.0, 8, 20, Math.PI * 1.05), mat.satin)); clamp.position.set(0, rH, 0);

  // ---------- motor knob with the platter-light lens in its base ----------
  const MK = byType('power_switch_knob'); const mk = new THREE.Group(); mk.position.copy(P(MK.x, MK.y)); panel.add(mk); const kr = MK.dia / 2;
  add(mk, lathe([[0, 0.02], [MK.base_dia / 2, 0.02], [MK.base_dia / 2, 1.0], [MK.ring_dia / 2, 1.6], [0, 1.6]], mat.satin, 96));
  add(mk, lathe([[0, 1.6], [kr, 1.6], [kr, MK.h - 1.0], [kr - 0.8, MK.h], [0, MK.h]], mat.gloss, 96));
  const kcv = canvas(1024, 1024); { const x = kcv.getContext('2d'); const k = 1024 / MK.dia; x.fillStyle = '#0c0c0e'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); x.scale(k, k);
    const g = x.createRadialGradient(0, 0, 1, 0, 0, kr); g.addColorStop(0, '#1d1e22'); g.addColorStop(1, '#0a0a0c'); x.fillStyle = g; x.beginPath(); x.arc(0, 0, kr - 0.8, 0, 7); x.fill();
    x.fillStyle = LEG; font(x, 2.4, 600); x.textAlign = 'center'; x.textBaseline = 'middle';
    for (const t of MK.cap_texts) { const a = Math.atan2(t.y - MK.y, t.x - MK.x); x.save(); x.rotate(a); x.translate(kr - 3.6, 0); x.rotate(Math.PI / 2 * (Math.sin(a) > 0.3 ? -1 : 1)); x.fillText(t.text, 0, 0); x.restore(); }
    const aOff = Math.atan2(MK.cap_texts[0].y - MK.y, MK.cap_texts[0].x - MK.x), aOn = Math.atan2(MK.cap_texts[1].y - MK.y, MK.cap_texts[1].x - MK.x);
    x.strokeStyle = LEG; x.lineWidth = 0.3; x.beginPath(); x.arc(0, 0, kr - 3.6, aOff + 0.42, aOn - 0.32); x.stroke(); x.beginPath(); x.moveTo((kr - 3.6) * Math.cos(aOn - 0.32), (kr - 3.6) * Math.sin(aOn - 0.32)); x.lineTo((kr - 2.6) * Math.cos(aOn - 0.38), (kr - 2.6) * Math.sin(aOn - 0.38)); x.stroke(); }
  capDecal(mk, kr - 0.8, MK.h, std({ map: tex(kcv), roughness: 0.25, metalness: 0.3 }));
  const SA = SLt0.arc; const p0 = Math.PI / 2 - SA.to_deg * Math.PI / 180; const pl = (SA.to_deg - SA.from_deg) * Math.PI / 180;
  const lensMat = std({ color: 0xdfe8ff, emissive: powered ? 0xdfe8ff : 0x000000, emissiveIntensity: powered ? 1.8 : 0, roughness: 0.2, transparent: true, opacity: 0.95 });
  add(mk, lathe([[SA.r - 2.6, 0.03], [SA.r, 0.03], [SA.r, 3.2], [SA.r - 2.6, 3.6]], lensMat, 32, p0, pl), false);
  if (powered) { const glow = decal(60, 60, (x) => { const g = x.createRadialGradient(30, 30, 1, 30, 30, 30); g.addColorStop(0, 'rgba(225,235,255,0.6)'); g.addColorStop(1, 'rgba(225,235,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 60, 60); }, 8, { blending: THREE.AdditiveBlending });
    glow.position.copy(P(SLt0.x + 8, SLt0.y - 6, 0.15)); panel.add(glow); }

  // ---------- stylus light post ----------
  const ST = byType('target_light'); const st = new THREE.Group(); st.position.copy(P(ST.x, ST.y)); panel.add(st);
  add(st, lathe([[ST.post_dia / 2, 0.02], [ST.dia / 2, 0.02], [ST.dia / 2, 0.8], [ST.post_dia / 2, 1.0]], mat.satin, 48));
  add(st, lathe([[0, 0.02], [ST.post_dia / 2, 0.02], [ST.post_dia / 2, ST.h - 0.8], [ST.post_dia / 2 - 0.8, ST.h], [0, ST.h]], mat.gloss, 48));
  const toward = Math.atan2(PL.y - ST.y, PL.x - ST.x); const win = add(st, box(0.4, 7, 3.4, std({ color: 0xffffff, emissive: powered ? 0xf4f6ff : 0x000000, emissiveIntensity: powered ? 1.4 : 0, roughness: 0.3 })), false);
  win.position.set((ST.post_dia / 2) * Math.cos(toward), ST.h - 6, (ST.post_dia / 2) * Math.sin(toward)); win.rotation.y = -toward;

  // ---------- key legends (white print on black rubber keys) ----------
  const keyLegend = (c, mm) => { const fw = (c.face && c.face.w) || c.w, fd = (c.face && c.face.d) || c.d;
    const m = decal(fw, fd, (x) => { const s = c.cap_text.replace('+/-', '\u00b1'); let size = mm; font(x, size); while (x.measureText(s).width > fw - 2 && size > 1.4) { size -= 0.1; font(x, size); } txt(x, s, fw / 2, fd / 2 + 0.1, size, LEG); }, 40);
    m.position.copy(P(c.x, c.y, (c.h || 3) + 0.03)); panel.add(m); };
  keyLegend(ctl('deck.start_stop'), 3.0); for (const id of ['deck.reverse', 'deck.speed_33', 'deck.speed_45', 'pitch.range_8', 'pitch.range_16', 'pitch.reset']) keyLegend(ctl(id), 2.6);
  // performance mode keys: light frame, legends turned 90 degrees, boxed sub-legend; the active (CUE) frame lit red
  for (const c of dossier.top_panel.controls.filter((q) => q.section === 'performance' && q.type === 'button')) {
    const lit = powered && c.light; const fc = lit ? c.light : '#c9ccd2';
    const m = decal(c.w, c.d, (x) => { x.strokeStyle = fc; x.lineWidth = 0.7; x.beginPath(); x.roundRect(0.5, 0.5, c.w - 1, c.d - 1, 0.9); x.stroke();
      x.save(); x.translate(c.w / 2, c.d / 2); x.rotate(Math.PI / 2); // text runs from the rear edge toward the front
      const lines = c.cap_lines || [c.cap_text]; const n = lines.length; lines.forEach((s, i) => txt(x, s, c.cap_box_text ? -0.6 : 0, (i - (n - 1) / 2) * 2.3 - (c.cap_box_text ? 0.6 : 0), 1.85, lit ? '#ffd9dd' : LEG, 'center', 700));
      if (c.cap_box_text) { x.fillStyle = '#c9ccd2'; x.fillRect(-4.4, 3.5, 8.8, 2.1); txt(x, c.cap_box_text, 0, 4.6, 1.5, '#16171a', 'center', 700); }
      x.restore(); }, 48, lit ? { emissive: 0xff4a5a, emissiveIntensity: 0.25 } : {});
    m.position.copy(P(c.x, c.y, c.h + 0.03)); panel.add(m); }

  // ---------- LCD digits, reset LED ----------
  const LC = byType('display'); const dg = LC.digits; const scr = LC.screen;
  const lcd = decal(scr.w, scr.d, (x) => { x.fillStyle = '#060607'; x.fillRect(0, 0, scr.w, scr.d); const shows = powered ? ' 0.00' : '';
    const seg = { 0: 'abcdef', 8: 'abcdefg' }; const draw = (cx, ch, on) => { const w = dg.w_mm, h = dg.h_mm, t = 1.05; const top = scr.d / 2 - h / 2, l = cx - w / 2;
      const S = { a: [l + t * 0.6, top, w - t * 1.2, t], g: [l + t * 0.6, top + h / 2 - t / 2, w - t * 1.2, t], d: [l + t * 0.6, top + h - t, w - t * 1.2, t], f: [l, top + t * 0.6, t, h / 2 - t * 1.1], b: [l + w - t, top + t * 0.6, t, h / 2 - t * 1.1], e: [l, top + h / 2 + t * 0.5, t, h / 2 - t * 1.1], c: [l + w - t, top + h / 2 + t * 0.5, t, h / 2 - t * 1.1] };
      for (const k of 'abcdefg') { const lit2 = on && (seg[ch] || '').includes(k); x.fillStyle = lit2 ? (dg.color || '#f2f6ff') : '#151618'; const r = S[k]; x.save(); x.translate(r[0] + r[2] / 2, r[1] + r[3] / 2); x.transform(1, 0, -0.08, 1, 0, 0); x.fillRect(-r[2] / 2, -r[3] / 2, r[2], r[3]); x.restore(); } };
    const chars = []; for (const ch of shows) { if (ch === '.') chars[chars.length - 1].dot = true; else chars.push({ ch }); }
    for (let i = 0; i < dg.count; i++) { const cx = dg.x0 + i * dg.pitch_mm - (scr.x - scr.w / 2); const c = chars[i] || { ch: ' ' }; draw(cx, c.ch === ' ' ? 8 : Number(c.ch), c.ch !== ' ');
      x.fillStyle = c.dot ? (dg.color || '#f2f6ff') : '#151618'; x.beginPath(); x.arc(cx + dg.w_mm / 2 + 0.9, scr.d / 2 + dg.h_mm / 2 - 0.6, 0.6, 0, 7); x.fill(); } }, 40, powered ? { emissive: 0xffffff, emissiveIntensity: 0.35, transparent: false } : { transparent: false });
  lcd.material.emissiveMap = lcd.material.map; lcd.position.copy(P(scr.x, scr.y, 0.68)); panel.add(lcd); // only the lit segments glow
  const RL = byType('led'); const rlm = add(panel, box(RL.w, 0.5, RL.d, std({ color: powered ? RL.light : 0x1d2a1d, emissive: powered ? RL.light : 0x000000, emissiveIntensity: powered ? 1.5 : 0, roughness: 0.3 })), false); rlm.position.copy(P(RL.x, RL.y, 0.25));
}
