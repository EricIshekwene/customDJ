// extra.js for this direct-drive turntable: shapes the engine does not have (measured shell with a rear bay and a motor cover,
// insulators, platter with strobe dots on a cone, a parametric silver tone arm, power knob with its strobe window, small parts).
// Everything is read from dossier.json. The tone arm builder only uses the `tonearm` block of the control with type "tonearm"
// (adapted from the sl-1200mk7 builder), so another turntable can reuse it with its own values.
// Query options: ?light=down (stylus illuminator lowered), ?arm=<deg> (swing the arm about its pivot), ?mat=0 (slipmat off: rubber sheet
// and the two platter holes show), ?shell=0 (no head shell), ?ep=0 (EP adaptor removed), ?used=1 (all four, as in the used-unit photos).
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const Q = new URLSearchParams(typeof location !== 'undefined' ? location.search : ''); const used = Q.get('used') === '1';
  const off = (k) => used || Q.get(k) === '0';
  const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);
  const ctl = (id) => dossier.top_panel.controls.find((c) => c.id === id);
  const byType = (t) => dossier.top_panel.controls.find((c) => c.type === t);
  const B = dossier.body; const E = B.engine || {}; const MS = B.measured;
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv, rep) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; };
  const font = (x, mm, wgt = 600) => { x.font = `${wgt} ${mm}px Helvetica, Arial, sans-serif`; };
  const knurlTex = (n = 72, rows = 8, light = '#3a3b40', dark = '#0b0b0d') => { const cv = canvas(n * 8, rows * 8); const x = cv.getContext('2d'); x.fillStyle = dark; x.fillRect(0, 0, cv.width, cv.height);
    for (let i = 0; i < n; i++) for (let j = 0; j < rows; j++) { const g = x.createLinearGradient(i * 8, 0, i * 8 + 8, 0); g.addColorStop(0, dark); g.addColorStop(0.45, light); g.addColorStop(1, dark); x.fillStyle = g; x.fillRect(i * 8 + 1, j * 8 + 1, 6, 6); }
    return tex(cv); };
  const brushedTex = (size = 512, base = 150, spread = 70) => { // radially brushed metal disc seen from above
    const cv = canvas(size, size); const x = cv.getContext('2d'); const c = size / 2;
    for (let a = 0; a < 360; a += 1) { const v = Math.round(base + spread * Math.cos((a * 2) * Math.PI / 180) * 0.6 + (Math.random() - 0.5) * 30); x.fillStyle = `rgb(${v},${v},${v + 3})`;
      x.beginPath(); x.moveTo(c, c); x.arc(c, c, c, a * Math.PI / 180, (a + 1.2) * Math.PI / 180); x.fill(); } return tex(cv); };
  const mat = {
    body: std({ color: E.body_color || '#141416', roughness: 0.62, metalness: 0.08, side: THREE.DoubleSide }),
    plate: std({ color: 0x19191b, roughness: 0.38, metalness: 0.55, side: THREE.DoubleSide }),
    seam: std({ color: 0x050506, roughness: 0.9 }),
    satin: std({ color: 0x141416, roughness: 0.42, metalness: 0.35 }),
    black: std({ color: 0x0b0b0d, roughness: 0.55, metalness: 0.15 }),
    hole: std({ color: 0x030304, roughness: 0.95 }),
    rubber: std({ color: 0x0e0e10, roughness: 0.95 }),
    chrome: std({ color: 0xdcdde0, roughness: 0.14, metalness: 1 }),
    silver: std({ color: 0xc9cacd, roughness: 0.26, metalness: 0.92 }),
    bright: std({ color: 0xe9eaec, roughness: 0.2, metalness: 0.7, emissive: 0x4a4b4e, emissiveIntensity: 0.5, side: THREE.DoubleSide }),
    alu: std({ color: 0xbfc1c5, roughness: 0.3, metalness: 0.85 }),
    bluLit: std({ color: 0x062033, emissive: 0x3fb4e8, emissiveIntensity: 1.7, roughness: 0.35 }),
  };
  const add = (parent, m, sh = true) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = sh; o.receiveShadow = true; } }); parent.add(m); return m; };
  const lathe = (pts, m, seg = 96, p0 = 0, pl = Math.PI * 2) => { if (m && !Array.isArray(m)) m.side = THREE.DoubleSide; return new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg, p0, pl), m); };
  const cyl = (r0, r1, h, m, seg = 48) => new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m);
  const box = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  const P = (x, y, h = 0) => new THREE.Vector3(X(x), h, y); // a point in the panel group (deck mm, height above the top face)
  const decal = (wmm, dmm, draw, pxmm = 24, opts = {}) => { // a transparent printed plane, drawn in mm with the origin at its top-left
    const cv = canvas(Math.round(wmm * pxmm), Math.round(dmm * pxmm)); const x = cv.getContext('2d'); x.scale(pxmm, pxmm); draw(x);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(wmm, dmm), new THREE.MeshStandardMaterial({ map: tex(cv), transparent: true, roughness: 0.6, depthWrite: false, ...opts }));
    m.rotation.x = -Math.PI / 2; m.renderOrder = 2; return m; };
  const capDecal = (parent, r, h, m) => { const c2 = new THREE.Mesh(new THREE.CircleGeometry(r, 96), m); c2.rotation.x = -Math.PI / 2; c2.position.y = h + 0.02; parent.add(c2); return c2; };
  const txt = (x, s, cx, cy, mm, al = 'center', col = '#e6e7ea', wgt = 600) => { font(x, mm, wgt); x.fillStyle = col; x.textAlign = al; x.textBaseline = 'middle'; x.fillText(s, cx, cy); };

  // ---------- hide the engine's plain body box and cylinder feet: replaced below ----------
  const F = B.feet;
  for (const o of [...group.children]) {
    const g = o.geometry && o.geometry.parameters;
    if (o.isMesh && o.geometry) { o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox; if (Math.abs(bb.max.x - bb.min.x - W) < 0.05 && Math.abs(bb.max.z - bb.min.z - D) < 0.05) o.visible = false; }
    if (o.isMesh && o.geometry.type === 'CylinderGeometry' && g && Math.abs(g.radiusTop - val(F.diameter_mm) / 2) < 0.01) o.visible = false;
  }

  // ---------- top face: inset to the chamfer, brushed ----------
  const CH = MS.top_plate.chamfer; const tin = CH.inset1;
  const topMesh = panel.children.find((o) => o.isMesh && o.geometry && o.geometry.type === 'ShapeGeometry' && o.material && o.material.map);
  if (topMesh) {
    const s = new THREE.Shape(); const w2 = W / 2 - tin, d2 = D / 2 - tin; s.moveTo(-w2, -d2); s.lineTo(w2, -d2); s.lineTo(w2, d2); s.lineTo(-w2, d2); s.closePath();
    const tg = new THREE.ShapeGeometry(s); const uv = tg.attributes.uv, tp = tg.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, tp.getX(i) / W + 0.5, tp.getY(i) / D + 0.5);
    tg.rotateX(-Math.PI / 2); topMesh.geometry.dispose(); topMesh.geometry = tg;
    const bc = canvas(64, 2048); const bx = bc.getContext('2d'); for (let j = 0; j < 2048; j++) { const v = 150 + Math.round((Math.random() - 0.5) * 120); bx.fillStyle = `rgb(${v},${v},${v})`; bx.fillRect(0, j, 64, 1); }
    const bt = new THREE.CanvasTexture(bc); bt.wrapS = bt.wrapT = THREE.RepeatWrapping; bt.repeat.set(1, 1.4);
    topMesh.material.roughnessMap = bt; topMesh.material.roughness = 0.6; topMesh.material.metalness = 0.18; topMesh.material.needsUpdate = true;
  }

  // ---------- shell: base slab, lower cabinet with the rear bay, seam, top plate band, bright chamfer ----------
  const R = dossier.rear_panel; const RB = R.recess; const wd = val(RB.depth_mm, 14); const NX0 = RB.x0, NX1 = RB.x1;
  const outline = (ins, notch) => [[ins, ins], [NX0, ins], [NX0, notch ? wd : ins], [NX1, notch ? wd : ins], [NX1, ins], [W - ins, ins], [W - ins, D - ins], [ins, D - ins]];
  const loft = (rings, cap = true) => { // outlines with the same vertex count at rising heights -> side walls (+ bottom cap)
    const pos = []; const v = (p, z) => [X(p[0]), z, Z(p[1])];
    for (let k = 0; k < rings.length - 1; k++) { const [bot, z0] = rings[k], [top, z1] = rings[k + 1]; const n = bot.length;
      for (let i = 0; i < n; i++) { const j = (i + 1) % n; pos.push(...v(bot[i], z0), ...v(top[j], z1), ...v(bot[j], z0), ...v(bot[i], z0), ...v(top[i], z1), ...v(top[j], z1)); } }
    if (cap) { const [b0, z0] = rings[0]; for (const t of THREE.ShapeUtils.triangulateShape(b0.map((p) => new THREE.Vector2(p[0], p[1])), [])) pos.push(...t.flatMap((k) => v(b0[k], z0))); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals(); return g; };
  const LB = MS.lower_body, BS = MS.base, TPB = MS.top_plate; const bc0 = LB.bottom_chamfer;
  add(group, new THREE.Mesh(loft([
    [outline(BS.slab.inset_mm, true), BS.slab.z0], [outline(BS.slab.inset_mm, true), BS.slab.z1], [outline(bc0.inset0, true), bc0.z0], [outline(bc0.inset1, true), bc0.z1],
    [outline(LB.inset_top_mm + 0.2, true), RB.z1], [outline(LB.inset_top_mm + 0.2, false), RB.z1], [outline(LB.inset_top_mm, false), LB.z1]]), mat.body));
  add(group, new THREE.Mesh(loft([[outline(LB.inset_top_mm + 0.3, false), LB.z1 - 0.01], [outline(LB.inset_top_mm + 0.3, false), TPB.z0 + 0.01]], false), mat.seam));
  add(group, new THREE.Mesh(loft([[outline(TPB.inset_z0, false), TPB.z0], [outline(TPB.inset_z1, false), TPB.z1]]), mat.plate));
  add(group, new THREE.Mesh(loft([[outline(CH.inset0, false), CH.z0], [outline(CH.inset1, false), CH.z1]], false), mat.bright));
  // base plate under the slab and the motor cover (trapezoid from the end, sloped from behind)
  const BP = BS.plate; { const s = new THREE.Shape(); const r = BP.end_r; s.moveTo(BP.x0 + r, BP.y0); s.lineTo(BP.x1 - r, BP.y0); s.quadraticCurveTo(BP.x1, BP.y0, BP.x1, BP.y0 + r); s.lineTo(BP.x1, BP.y1 - r);
    s.quadraticCurveTo(BP.x1, BP.y1, BP.x1 - r, BP.y1); s.lineTo(BP.x0 + r, BP.y1); s.quadraticCurveTo(BP.x0, BP.y1, BP.x0, BP.y1 - r); s.lineTo(BP.x0, BP.y0 + r); s.quadraticCurveTo(BP.x0, BP.y0, BP.x0 + r, BP.y0);
    const g = new THREE.ExtrudeGeometry(s, { depth: BP.z1 - BP.z0, bevelEnabled: false, curveSegments: 6 }); g.rotateX(Math.PI / 2); g.translate(-W / 2, BP.z1, -D / 2); add(group, new THREE.Mesh(g, mat.body)); }
  const BC = BS.bottom_cover; { const ev = BC.end_view, rv = BC.rear_view; const zt = BC.top_z; const k0 = (ev.y_bottom[0] - ev.y_top[0]) / (zt - ev.z_bottom), k1 = (ev.y_top[1] - ev.y_bottom[1]) / (zt - ev.z_bottom);
    const xs = [rv.x_low, rv.x_low + 0.01, rv.x_high, rv.x_high + 8.2]; const zb = [zt - 0.01, rv.z_low, rv.z_high, zt - 0.01];
    const sec = (z) => [[ev.y_top[0], zt], [ev.y_top[1], zt], [ev.y_top[1] - (zt - z) * k1, z], [ev.y_top[0] + (zt - z) * k0, z]];
    const pos = []; const v = (x, p) => [X(x), p[1], Z(p[0])];
    for (let i = 0; i < xs.length - 1; i++) { const a = sec(zb[i]), b = sec(zb[i + 1]); for (let j = 0; j < 4; j++) { const q = (j + 1) % 4; pos.push(...v(xs[i], a[j]), ...v(xs[i + 1], b[j]), ...v(xs[i], a[q]), ...v(xs[i], a[q]), ...v(xs[i + 1], b[j]), ...v(xs[i + 1], b[q])); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals(); add(group, new THREE.Mesh(g, mat.body)); }

  // ---------- rear bay: I/O plate and AC plate, labels; sockets moved back onto the plates ----------
  const backZ = -D / 2 + wd; const plateT = 1.2;
  const rearPlate = (pl, draw) => { const w = pl.x1 - pl.x0, h = pl.z1 - pl.z0; const m = add(group, box(w, h, plateT, mat.satin)); m.position.set(X((pl.x0 + pl.x1) / 2), (pl.z0 + pl.z1) / 2, backZ - plateT / 2);
    const lb = decal(w, h, (x) => draw(x, w, h), 20, { color: 0xffffff }); lb.rotation.set(0, Math.PI, 0); lb.position.set(X((pl.x0 + pl.x1) / 2), (pl.z0 + pl.z1) / 2, backZ - plateT - 0.05); group.add(lb); };
  const rc = R.controls; const RR = rc.find((c) => c.id === 'rear.phono_out_r'), RL = rc.find((c) => c.id === 'rear.phono_out_l'), GND = rc.find((c) => c.id === 'rear.signal_gnd'), KS = rc.find((c) => c.id === 'rear.kensington'), AC = rc.find((c) => c.id === 'rear.ac_in');
  const IO = R.io_plate; rearPlate(IO, (x, w, h) => { // seen from behind: u = x_rear - IO.x_rear0, v = IO.z1 - z
    const u = (xr) => xr - IO.x_rear0, vv = (z) => IO.z1 - z; const grey = '#b9babd';
    x.strokeStyle = grey; x.lineWidth = 0.7; x.strokeRect(u(134.4), vv(63.9), 64.7, 27.4); x.fillStyle = grey; x.fillRect(u(134.4), vv(40.2), 64.7, 4.1);
    txt(x, 'PHONO OUT', u(166.75), vv(38.15), 2.6, 'center', '#151517', 700); txt(x, 'R', u(RR.x_rear_view + 5.0), vv(44.5), 2.4); txt(x, 'L', u(RL.x_rear_view + 5.0), vv(44.5), 2.4);
    x.strokeRect(u(200.9), vv(61.6), 20.2, 25.1); x.fillRect(u(200.9), vv(40.2), 20.2, 4.1); txt(x, 'SIGNAL GND', u(211.0), vv(38.15), 1.75, 'center', '#151517', 700);
    x.strokeStyle = '#e6e7ea'; x.lineWidth = 0.35; const gx = u(217.3), gz = vv(49.5); x.beginPath(); x.moveTo(gx, gz - 3); x.lineTo(gx, gz + 1); x.moveTo(gx - 2.2, gz + 1); x.lineTo(gx + 2.2, gz + 1); x.moveTo(gx - 1.4, gz + 2); x.lineTo(gx + 1.4, gz + 2); x.stroke();
    x.strokeRect(u(KS.x_rear_view) - 1.6, vv(43.8), 3.2, 4.2); x.beginPath(); x.arc(u(KS.x_rear_view), vv(43.8) + 0.1, 1.2, Math.PI, 0); x.stroke(); txt(x, 'K', u(KS.x_rear_view), vv(41.5), 1.6);
    for (const [a, b] of [[136.2, 62.0], [197.5, 62.0], [136.2, 38.0], [197.5, 38.0]]) { x.fillStyle = '#4a4b4f'; x.beginPath(); x.arc(u(a), vv(b), 1.1, 0, 7); x.fill(); } });
  const ACP = R.ac_plate; rearPlate(ACP, (x) => { const u = (xr) => xr - ACP.x_rear0, vv = (z) => ACP.z1 - z; txt(x, 'AC IN', u(AC.x_rear_view), vv(63.2), 2.4);
    for (const xr of [283.3, 319.7]) { x.fillStyle = '#4a4b4f'; x.beginPath(); x.arc(u(xr), vv(49.6), 1.2, 0, 7); x.fill(); } });
  for (const o of group.children) { // engine rear sockets sit on the outer face: move them back onto the plates
    if (o.isGroup && Math.abs(o.position.z - (-D / 2 - 0.02)) < 0.06) { const c = rc.find((q) => Math.abs(X(q.x) - o.position.x) < 0.2 && Math.abs(q.z - o.position.y) < 0.2); if (c) o.position.z += wd - plateT; } }

  // ---------- insulators: rubber pad, knurled ring, cap band, dome ----------
  const kt = knurlTex(110, 14); const knurl = std({ color: 0xffffff, map: kt, roughness: 0.55, metalness: 0.4, bumpMap: kt, bumpScale: 0.6 });
  for (const f of F.centres_mm) { const o = new THREE.Group(); o.position.set(X(f.x), 0, Z(f.y));
    o.add(lathe([[0, 0], [F.pad.dia / 2, 0], [F.pad.dia / 2, F.pad.z1], [0, F.pad.z1]], mat.rubber, 64));
    const ring = cyl(F.ring.dia / 2, F.ring.dia / 2, F.ring.z1 - F.ring.z0, [knurl, mat.satin, mat.satin], 112); ring.position.y = (F.ring.z0 + F.ring.z1) / 2; o.add(ring);
    o.add(lathe([[0, F.cap.z0], [F.cap.dia / 2, F.cap.z0], [F.cap.dia / 2, F.cap.z1 - 1.2], [F.cap.dia / 2 - 1.2, F.cap.z1], [F.dome.dia / 2 + 2, F.cap.z1]], mat.satin, 96));
    o.add(lathe([[F.dome.dia / 2 + 2, F.dome.z0], [F.dome.dia / 2, F.dome.z0 + 1.5], [F.dome.dia / 2 - 3, F.dome.z1 - 0.6], [F.dome.dia / 2 - 7, F.dome.z1], [0, F.dome.z1]], mat.black, 64));
    add(group, o); }

  // ---------- platter: rim cone with strobe dots, bright chamfer and lip, slipmat, spindle ----------
  const PL = byType('turntable_platter'); const rim = PL.rim; const g0 = new THREE.Group(); g0.position.copy(P(PL.x, PL.y)); panel.add(g0);
  const platMat = std({ color: PL.platter_color || '#161618', roughness: 0.45, metalness: 0.45, side: THREE.DoubleSide });
  const RS0 = PL.rubber_sheet.dia / 2; add(g0, lathe([[0, rim.top_h - 0.3], [RS0 - 0.2, rim.top_h - 0.3]], platMat, 160));
  add(g0, lathe([[RS0 - 0.2, rim.top_h - 0.3], [RS0 + 0.4, rim.top_h], [rim.chamfer_top_r - 0.4, rim.top_h], [rim.chamfer_top_r, rim.top_h]], std({ color: 0x8e9094, roughness: 0.3, metalness: 0.85, side: THREE.DoubleSide }), 200));
  add(g0, lathe([[rim.chamfer_top_r, rim.top_h], [rim.cone_top_r, rim.cone_top_h]], mat.bright, 200));
  add(g0, lathe([[rim.cone_top_r, rim.cone_top_h], [rim.lip_r, rim.cone_bottom_h]], platMat, 200));
  add(g0, lathe([[rim.lip_r, rim.cone_bottom_h], [rim.bottom_r - 0.4, rim.bottom_h + 0.2], [rim.bottom_r, rim.bottom_h - 0.3], [rim.bottom_r, -1.5], [rim.bottom_r - 4, -1.6]],
    std({ color: 0xc3c4c5, roughness: 0.25, metalness: 0.8, side: THREE.DoubleSide }), 200));
  const slope = [rim.lip_r - rim.cone_top_r, rim.cone_bottom_h - rim.cone_top_h]; const sl = Math.hypot(...slope); const nrm = new THREE.Vector3(-slope[1] / sl, slope[0] / sl, 0);
  const sc = PL.strobe; const strobe = ctl('deck.strobe_light'); const litA = Math.atan2(strobe.y - PL.y, strobe.x - PL.x);
  const dotMat = std({ color: PL.dot_color || '#d6d7da', roughness: 0.16, metalness: 0.8, emissive: 0x7a7c80, emissiveIntensity: 0.55 });
  const dotLit = std({ color: 0x7fd4f5, roughness: 0.2, metalness: 0.3, emissive: 0x2aa6e8, emissiveIntensity: 1.9 });
  const disc = new THREE.CircleGeometry(0.5, 14); const all = [];
  for (const row of sc.rows) { const t = (row.r_top_view - rim.cone_top_r) / slope[0]; const h = rim.cone_top_h + t * slope[1]; const r = row.r_top_view;
    for (let i = 0; i < row.count; i++) { const a = (i + 0.5) / row.count * Math.PI * 2; const da = Math.abs(((a - litA + Math.PI * 3) % (Math.PI * 2)) - Math.PI);
      all.push({ a, r, h, s: row.dot_mm, lit: da < 0.07 + 0.03 * Math.random() }); } }
  for (const lit of [false, true]) { const list = all.filter((q) => q.lit === lit); if (!list.length) continue; const im = new THREE.InstancedMesh(disc, lit ? dotLit : dotMat, list.length); const m4 = new THREE.Matrix4(); const q4 = new THREE.Quaternion(); const zA = new THREE.Vector3(0, 0, 1);
    list.forEach((q, i) => { const n = new THREE.Vector3(nrm.x * Math.cos(q.a), nrm.y, nrm.x * Math.sin(q.a)); q4.setFromUnitVectors(zA, n);
      m4.compose(new THREE.Vector3(q.r * Math.cos(q.a), q.h, q.r * Math.sin(q.a)).addScaledVector(n, 0.04), q4, new THREE.Vector3(q.s, q.s * 0.86, 1)); im.setMatrixAt(i, m4); });
    im.renderOrder = 1; g0.add(im); }
  const SM = PL.slipmat; const mcv = canvas(2048, 2048); { const x = mcv.getContext('2d'); x.fillStyle = SM.color; x.fillRect(0, 0, 2048, 2048);
    const im = x.getImageData(0, 0, 2048, 2048); for (let i = 0; i < im.data.length; i += 4) { const n = (Math.random() - 0.5) * 20; im.data[i] += n; im.data[i + 1] += n; im.data[i + 2] += n; } x.putImageData(im, 0, 0);
    const k = 1024 / (SM.dia / 2); x.strokeStyle = SM.ring_color; x.lineWidth = SM.ring_w * k; x.beginPath(); x.arc(1024, 1024, SM.ring_r * k, 0, 7); x.stroke(); }
  const matOn = !off('mat'); const baseH = matOn ? SM.top_h : rim.top_h + 0.6;
  if (matOn) { const matTop = std({ map: tex(mcv), roughness: 0.97 }); const mat2 = cyl(SM.dia / 2, SM.dia / 2, SM.thickness, [std({ color: SM.color, roughness: 0.97 }), matTop, matTop], 160); mat2.position.y = SM.top_h - SM.thickness / 2; add(g0, mat2); }
  else { const sh = add(g0, cyl(RS0, RS0, 0.9, std({ color: 0x141415, roughness: 0.85 }), 160)); sh.position.y = rim.top_h + 0.15;
    for (const hl of PL.holes) { const hm = add(g0, cyl(hl.dia / 2, hl.dia / 2, 0.1, mat.hole, 48)); hm.position.set(hl.x - PL.x, rim.top_h + 0.62, hl.y - PL.y); } }
  const sp = ctl('deck.spindle'); add(g0, lathe([[0, baseH], [5.0, baseH], [4.6, baseH + 0.8], [sp.dia / 2, baseH + 1.0], [sp.dia / 2, sp.h - 1.6], [sp.dia / 2 - 1.2, sp.h - 0.3], [0, sp.h]], mat.chrome, 40));

  // ---------- tone arm (parametric, silver) ----------
  const TA = byType('tonearm'); const T = TA.tonearm; const pv = T.pivot; const H = val(T.arm_axis_h_mm); const tr = val(T.tube_dia_mm) / 2;
  const yaw = (parseFloat(Q.get('arm')) || 0) * Math.PI / 180;
  const arm = new THREE.Group(); arm.position.copy(P(pv.x, pv.y)); arm.rotation.y = -yaw; panel.add(arm);
  const A = (x, y, h) => new THREE.Vector3(x - pv.x, h, y - pv.y); // deck point -> arm group (at rest)
  const armMat = std({ color: 0xc4c6c9, roughness: 0.24, metalness: 0.92 }); const blk = std({ color: 0x101012, roughness: 0.38, metalness: 0.45 });
  const curve = new THREE.CatmullRomCurve3(T.tube_path_rest_xy.points.map(([x, y]) => A(x, y, H)), false, 'centripetal');
  add(arm, new THREE.Mesh(new THREE.TubeGeometry(curve, 160, tr, 24, false), armMat));
  // rear stub and balance weight (silver, knurled bands, stylus-pressure scale ring at the front)
  const rd = T.rear_stub.dir_xy; const rear = new THREE.Group(); rear.rotation.y = Math.atan2(rd[0], rd[1]); rear.position.y = H; arm.add(rear); // local +z points backward
  const along = (m, z0, z1) => { m.rotation.x = Math.PI / 2; m.position.z = (z0 + z1) / 2; rear.add(m); m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  along(cyl(T.rear_stub.dia_mm / 2, T.rear_stub.dia_mm / 2, T.rear_stub.length_mm + 6, armMat), -6, T.rear_stub.length_mm);
  along(cyl(4.5, 4.5, 6, armMat), T.rear_stub.length_mm, T.rear_stub.length_mm + 6);
  const CW = T.counterweight; const cwl = val(CW.length_mm); const c0 = val(CW.centre_behind_pivot_mm) - cwl / 2; const cwr = val(CW.dia_mm) / 2; const cwMat = std({ color: 0xd2d3d6, roughness: 0.22, metalness: 0.92 });
  const scaleCv = canvas(1024, 64); { const x = scaleCv.getContext('2d'); x.fillStyle = '#cfd0d3'; x.fillRect(0, 0, 1024, 64); x.fillStyle = '#141416'; font(x, 26);
    x.textAlign = 'center'; x.textBaseline = 'middle'; for (let i = 0; i < 40; i++) { const u = i / 40 * 1024; x.fillRect(u, 0, 3, i % 5 ? 12 : 22); if (i % 5 === 0) x.fillText(String((i / 5) * 0.5).replace(/\.0$/, ''), u + 10, 44); } }
  const PRr = CW.pressure_ring; const kn = knurlTex(96, 4, '#e2e3e6', '#77787c'); const knMat = std({ map: kn, roughness: 0.3, metalness: 0.85 });
  along(cyl(PRr.dia_mm / 2, PRr.dia_mm / 2, 3.2, [std({ map: tex(scaleCv), roughness: 0.4, metalness: 0.5 }), cwMat, cwMat], 96), c0, c0 + 3.2);
  along(cyl(PRr.dia_mm / 2, PRr.dia_mm / 2, PRr.len_mm - 3.2, [knMat, cwMat, cwMat], 96), c0 + 3.2, c0 + PRr.len_mm);
  along(cyl(cwr, cwr, cwl - PRr.len_mm - CW.end_cap.len_mm - 5, cwMat, 96), c0 + PRr.len_mm, c0 + cwl - CW.end_cap.len_mm - 5);
  along(cyl(cwr, cwr, 5, [knMat, cwMat, cwMat], 96), c0 + cwl - CW.end_cap.len_mm - 5, c0 + cwl - CW.end_cap.len_mm);
  along(cyl(CW.end_cap.dia_mm / 2, CW.end_cap.dia_mm / 2 - 1, CW.end_cap.len_mm, cwMat, 64), c0 + cwl - CW.end_cap.len_mm, c0 + cwl);
  // gimbal: black arched yoke across the pivot, two silver screws on top
  const GY = T.gimbal_yoke; const yoke = new THREE.Group(); yoke.rotation.y = -GY.yaw_deg * Math.PI / 180; arm.add(yoke);
  const yoff = GY.centre_offset_xy || [0, 0]; yoke.position.set(yoff[0], 0, yoff[1]);
  const ys = new THREE.Shape(); const yl = GY.len_mm / 2, yh0 = GY.bottom_h_mm, yh1 = GY.top_h_mm; ys.moveTo(-yl, yh0); ys.lineTo(-yl + 6, yh0); ys.lineTo(-yl + 9, yh1 - 12); ys.quadraticCurveTo(0, yh1 + 1, yl - 9, yh1 - 12); ys.lineTo(yl - 6, yh0); ys.lineTo(yl, yh0); ys.lineTo(yl - 3, yh1 - 9);
  ys.quadraticCurveTo(0, yh1 + 8, -yl + 3, yh1 - 9); ys.closePath();
  const yg = new THREE.ExtrudeGeometry(ys, { depth: GY.w_mm - 1.2, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelSegments: 3 }); yg.translate(0, 0, -(GY.w_mm - 1.2) / 2); add(yoke, new THREE.Mesh(yg, blk));
  const hub = add(arm, cyl(7.5, 7.5, 14, blk, 32)); hub.rotation.z = Math.PI / 2; hub.rotation.y = -GY.yaw_deg * Math.PI / 180; hub.position.set(0, H, 0);
  for (const sx of [-yl + 4.5, yl - 4.5]) { const s2 = add(yoke, cyl(2.4, 2.4, 2.2, mat.chrome, 20)); s2.position.set(sx * 0.82, yh0 + 13, 0); s2.rotation.x = Math.PI / 2; }
  // head shell + locking nut (silver)
  const HS = T.headshell; const ha = val(T.headshell_axis_deg) * Math.PI / 180; const hs = new THREE.Group(); hs.position.copy(A(HS.root_xy[0], HS.root_xy[1], H)); hs.rotation.y = ha; arm.add(hs); const hsOn = !off('shell');
  const nut = add(hs, cyl(HS.nut_dia_mm / 2, HS.nut_dia_mm / 2, HS.nut_len_mm, [knMat, armMat, armMat], 48)); nut.rotation.x = Math.PI / 2; nut.position.z = -HS.nut_len_mm / 2;
  const plateMat = std({ color: 0xa9abae, roughness: 0.34, metalness: 0.85 }); const hsParts = new THREE.Group(); hs.add(hsParts); hsParts.visible = hsOn;
  const hsShape = new THREE.Shape(); const pw = HS.plate_w_mm / 2, plen = HS.plate_len_mm;
  hsShape.moveTo(-5, 0); hsShape.lineTo(5, 0); hsShape.lineTo(pw, 12); hsShape.lineTo(pw, plen - 3); hsShape.quadraticCurveTo(pw, plen, pw - 3, plen); hsShape.lineTo(-pw + 3, plen); hsShape.quadraticCurveTo(-pw, plen, -pw, plen - 3); hsShape.lineTo(-pw, 12); hsShape.closePath();
  for (const sx of [-4.8, 4.8]) { const sp2 = new THREE.Path(); sp2.moveTo(sx - 1.4, 30); sp2.lineTo(sx - 1.4, 40); sp2.absarc(sx, 40, 1.4, Math.PI, 0, true); sp2.lineTo(sx + 1.4, 30); sp2.absarc(sx, 30, 1.4, 0, Math.PI, true); hsShape.holes.push(sp2); }
  const hg = new THREE.ExtrudeGeometry(hsShape, { depth: HS.plate_t_mm, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2 }); hg.rotateX(Math.PI / 2);
  const hpl = add(hsParts, new THREE.Mesh(hg, plateMat)); hpl.position.y = 1.2;
  for (const s of [-1, 1]) { const fl = add(hsParts, box(0.8, 5, plen - 12, plateMat)); fl.position.set(s * (pw - 0.4), -1.6, 12 + (plen - 12) / 2 - 1); }
  const conn = add(hsParts, box(10, 8, 12, plateMat)); conn.position.set(0, -1.5, 4);
  const fingerPts = [[pw, 0.5, 32], [pw + 7, 0.2, 37], [pw + 15, -3.5, 41], [pw + HS.finger_lift_len_mm - 2, -6.5, 43]].map(([x, y, z]) => new THREE.Vector3(x, y, z));
  add(hsParts, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(fingerPts), 24, 1.1, 8, false), plateMat));
  // arm base: well, HEIGHT ADJUST dial with its scale, turret, column
  const base = new THREE.Group(); base.position.copy(P(pv.x, pv.y)); panel.add(base);
  const BW = T.base_well; const wr = val(BW.dia_mm) / 2; add(base, lathe([[wr - 1.2, 0.03], [wr + 0.4, 0.03], [wr + 0.4, 0.5], [wr - 1.2, 0.5]], mat.satin, 120));
  add(base, lathe([[0, 0.04], [wr - 1.2, 0.04]], std({ color: 0x050506, roughness: 0.85 }), 96));
  const HR = T.height_ring; const hr = val(HR.dia_mm) / 2; const hh = val(HR.h_mm);
  add(base, lathe([[hr, 0.05], [BW.rings_dia_mm[1] / 2, 0.05], [BW.rings_dia_mm[1] / 2, 1.2], [hr, 1.2]], mat.black, 120));
  const ringCv = canvas(1024, 1024); { const x = ringCv.getContext('2d'); x.fillStyle = '#0c0c0e'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); const k = 512 / hr; x.scale(k, k);
    x.fillStyle = '#e4e5e8'; for (let i = 0; i <= 12; i++) { const a = (125 + i * 9) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(hr - 3.2, -0.16, i % 2 ? 1.0 : 2.0, 0.32); x.restore();
      if (i % 2 === 0) { const rr = hr - 5.4; x.save(); x.translate(rr * Math.cos(a), rr * Math.sin(a)); x.rotate(a - Math.PI / 2); font(x, 2.3); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(i === 12 ? '6mm' : String(i / 2), 0, 0); x.restore(); } }
    const s = 'HEIGHT ADJUST'; const r2 = hr - 5.4; font(x, 2.2); x.textAlign = 'center'; x.textBaseline = 'middle'; [...s].forEach((ch, i) => { const a = (34 - i * 3.6) * Math.PI / 180; x.save(); x.translate(r2 * Math.cos(a), r2 * Math.sin(a)); x.rotate(a - Math.PI / 2); x.fillText(ch, 0, 0); x.restore(); }); }
  const ringTop = std({ map: tex(ringCv), roughness: 0.45, metalness: 0.3 }); const kn2 = knurlTex(180, 3);
  const hrm = add(base, cyl(hr, hr, hh, [std({ map: kn2, roughness: 0.5, metalness: 0.45 }), mat.satin, mat.satin], 160)); hrm.position.y = hh / 2; capDecal(base, hr, hh, ringTop);
  const TU = T.turret; add(base, lathe([[0, hh], [TU.dia_mm / 2, hh], [TU.dia_mm / 2, TU.h_mm - 1.5], [TU.dia_mm / 2 - 1.5, TU.h_mm], [0, TU.h_mm]], std({ color: 0x111113, roughness: 0.4, metalness: 0.4 }), 64));
  add(base, lathe([[0, TU.h_mm], [10, TU.h_mm], [8.5, H - 6], [0, H - 6]], blk, 32));
  // ANTI SKATING dial (black knurled, white scale), HEIGHT ADJUST lock, lifter lever, arm lifter, arm rest + clamper
  const AS = ctl('tonearm.anti_skating'); const asg = new THREE.Group(); asg.position.copy(P(AS.x, AS.y, AS.base_z)); panel.add(asg);
  add(asg, lathe([[0, -AS.base_z], [AS.dia / 2 + 1.8, -AS.base_z], [AS.dia / 2 + 1.8, 0], [0, 0]], mat.satin, 64));
  const asCv = canvas(512, 512); { const x = asCv.getContext('2d'); x.fillStyle = '#0e0e10'; x.fillRect(0, 0, 512, 512); x.translate(256, 256); const k = 256 / (AS.dia / 2); x.scale(k, k); x.fillStyle = '#f2f2f4';
    for (let i = 0; i <= 16; i++) { const a = (-180 + i * 15) * Math.PI / 180; x.save(); x.rotate(a); x.fillRect(AS.dia / 2 - 2.2, -0.12, i % 4 ? 0.9 : 1.7, 0.24); x.restore(); if (i % 4 === 0) { const rr = AS.dia / 2 - 4.2; font(x, 2.3); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(i / 4), rr * Math.cos(a), rr * Math.sin(a)); } } }
  const asTop = std({ map: tex(asCv), roughness: 0.4, metalness: 0.3 });
  const asm = add(asg, cyl(AS.dia / 2, AS.dia / 2, AS.h - AS.base_z, [std({ map: knurlTex(90, 3), roughness: 0.45, metalness: 0.5 }), mat.satin, mat.satin], 96)); asm.position.y = (AS.h - AS.base_z) / 2; capDecal(asg, AS.dia / 2, AS.h - AS.base_z, asTop);
  const asLbl = decal(34, 34, (x) => { x.translate(17, 17); font(x, 1.9); x.fillStyle = '#e6e7ea'; x.textAlign = 'center'; x.textBaseline = 'middle'; const s = 'ANTI-SKATING'; const r = AS.dia / 2 + 3.0;
    [...s].forEach((ch, i) => { const a = (-90 + (i - (s.length - 1) / 2) * 6.6) * Math.PI / 180; x.save(); x.translate(r * Math.cos(a), r * Math.sin(a)); x.rotate(a + Math.PI / 2); x.fillText(ch, 0, 0); x.restore(); }); });
  asLbl.position.y = 0.05; asg.add(asLbl);
  const LK = ctl('tonearm.height_lock'); const lk = new THREE.Group(); lk.position.copy(P(LK.x, LK.y, LK.base_z)); panel.add(lk);
  add(lk, cyl(LK.dia / 2, LK.dia / 2, LK.h - LK.base_z, [std({ map: knurlTex(40, 2), roughness: 0.45, metalness: 0.5 }), blk, blk], 48)).position.y = (LK.h - LK.base_z) / 2;
  const lev = add(lk, box(3.0, 2.2, 13, blk)); lev.position.set(0, LK.h - LK.base_z - 2, -7);
  const CL = ctl('tonearm.lifter_lever'); const clPts = [[CL.x, CL.y, hh + 9], [CL.x + 4, CL.y + 14, hh + 12], [CL.tip.x - 2, CL.tip.y - 12, CL.h - 3], [CL.tip.x, CL.tip.y - 4, CL.h - 1.5]].map(([x, y, h]) => P(x, y, h));
  add(panel, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(clPts), 28, 1.3, 10, false), std({ color: 0x9a9ca0, roughness: 0.3, metalness: 0.9 })));
  const pad = add(panel, box(6.0, 2.4, 16, blk)); pad.position.copy(P(CL.tip.x, CL.tip.y - 6, CL.h - 1.2)); pad.rotation.y = -Math.atan2(CL.tip.x - CL.x, CL.tip.y - CL.y) * 0.5;
  add(panel, cyl(3.0, 3.0, 8, blk, 24)).position.copy(P(CL.x, CL.y, hh + 6));
  const AL = T.arm_lift; const al = new THREE.Group(); al.position.copy(P(AL.x, AL.y)); panel.add(al);
  add(al, cyl(AL.dia_mm / 2, AL.dia_mm / 2, AL.h_mm, mat.satin, 32)).position.y = AL.h_mm / 2;
  const lb = add(al, box(18, 2, 3.4, mat.rubber)); lb.position.set(4, AL.h_mm + 0.5, 0); lb.rotation.y = 0.15;
  const AR = T.arm_rest; const ar = new THREE.Group(); ar.position.copy(P(AR.x, AR.y)); panel.add(ar);
  add(ar, lathe([[0, 0], [5.5, 0], [5.0, 3], [3.4, 6], [3.4, H - tr - 3], [0, H - tr - 3]], mat.satin, 32));
  const cr = add(ar, box(12, 4, 7, mat.satin)); cr.position.y = H - tr - 3;
  for (const s of [-1, 1]) { const w3 = add(ar, box(1.6, 7, 7, mat.satin)); w3.position.set(s * (tr + 1.0), H - tr + 1.5, 0); }
  const AC2 = ctl('tonearm.arm_clamper'); const clamp = add(ar, new THREE.Mesh(new THREE.TorusGeometry(tr + 1.2, 1.0, 8, 20, Math.PI * 1.1), mat.satin)); clamp.position.set(0, H, 0); clamp.rotation.z = -0.05 * Math.PI;
  const clArm = add(ar, box(2.2, AC2.h - H - tr, 4, mat.satin)); clArm.position.set(tr + 2.5, H + tr + (AC2.h - H - tr) / 2 - 1, 0);

  // ---------- POWER knob: polished silver body with the blue strobe window, black serrated crown, printed top ----------
  const PW = ctl('deck.power'); const pk = new THREE.Group(); pk.position.copy(P(PW.x, PW.y)); panel.add(pk);
  const pr0 = PW.dia / 2; const crownZ = PW.h - 5.6;
  add(pk, lathe([[0, 0.02], [pr0 + 0.6, 0.02], [pr0 + 0.6, 0.4], [0, 0.4]], mat.black, 96));
  add(pk, lathe([[0, 0.4], [pr0, 0.4], [pr0, crownZ - 0.6], [pr0 - 0.6, crownZ], [0, crownZ]], std({ color: 0xd8d9dc, roughness: 0.12, metalness: 1 }), 128));
  const SLc = strobe.arc; const lensP0 = Math.PI / 2 - SLc.to_deg * Math.PI / 180; const lensPL = (SLc.to_deg - SLc.from_deg) * Math.PI / 180;
  add(pk, lathe([[pr0 + 0.05, 1.6], [pr0 + 0.05, crownZ - 1.6]], std({ color: 0x0a3550, emissive: 0x4bc2e0, emissiveIntensity: 1.8, roughness: 0.3 }), 32, lensP0, lensPL), false);
  const ktop = knurlTex(64, 3, '#3a3b40'); add(pk, cyl(PW.top_dia / 2, PW.top_dia / 2 + 0.4, PW.h - crownZ - 0.6, [std({ map: ktop, roughness: 0.45, metalness: 0.4, bumpMap: ktop, bumpScale: 0.5 }), mat.satin, mat.satin], 96)).position.y = crownZ + (PW.h - crownZ - 0.6) / 2;
  const topCv = canvas(1024, 1024); { const x = topCv.getContext('2d'); const k = 1024 / PW.top_dia; x.fillStyle = '#0d0d0f'; x.fillRect(0, 0, 1024, 1024); x.translate(512, 512); x.scale(k, k);
    for (let i = 0; i < 48; i++) { x.save(); x.rotate(i / 48 * Math.PI * 2); x.fillStyle = '#3c3d42'; x.beginPath(); x.moveTo(PW.face_dia / 2, -0.5); x.lineTo(PW.top_dia / 2, -0.9); x.lineTo(PW.top_dia / 2, 0.9); x.lineTo(PW.face_dia / 2, 0.5); x.fill(); x.restore(); }
    x.fillStyle = '#ffffff'; font(x, 2.3, 700); x.textAlign = 'center'; x.textBaseline = 'middle';
    const arcTxt = (s, r, a0, step, inward) => [...s].forEach((ch, i) => { const a = (a0 + i * step) * Math.PI / 180; x.save(); x.translate(r * Math.cos(a), r * Math.sin(a)); x.rotate(a + (inward ? -Math.PI / 2 : Math.PI / 2)); x.fillText(ch, 0, 0); x.restore(); });
    arcTxt('OFF', 8.6, -150, 10, false); arcTxt('ON', 8.6, -10, 11, false); arcTxt('POWER', 8.6, 152, -9.5, true);
    x.strokeStyle = '#fff'; x.lineWidth = 0.35; x.beginPath(); x.arc(0, 0, 8.6, -118 * Math.PI / 180, -30 * Math.PI / 180); x.stroke();
    x.beginPath(); const ah = -30 * Math.PI / 180; x.moveTo(8.6 * Math.cos(ah) + 0.9, 8.6 * Math.sin(ah) - 0.4); x.lineTo(8.6 * Math.cos(ah) - 0.6, 8.6 * Math.sin(ah) - 1.2); x.lineTo(8.6 * Math.cos(ah), 8.6 * Math.sin(ah) + 0.9); x.fill(); }
  capDecal(pk, PW.top_dia / 2 + 0.3, PW.h - 0.6, std({ map: tex(topCv), roughness: 0.4, metalness: 0.3 }));
  const glow = decal(60, 60, (x) => { const g = x.createRadialGradient(30, 30, 1, 30, 30, 30); g.addColorStop(0, 'rgba(60,170,240,0.5)'); g.addColorStop(1, 'rgba(60,170,240,0)'); x.fillStyle = g; x.fillRect(0, 0, 60, 60); }, 8,
    { blending: THREE.AdditiveBlending, emissive: 0x3fb4e8, emissiveIntensity: 0.15 });
  glow.position.copy(P(PW.x + 16, PW.y - 5, 0.12)); panel.add(glow);

  // ---------- START/STOP: polished bezel, lit ring, brushed domed cap with its legend ----------
  const SS = ctl('deck.start_stop'); const ss = new THREE.Group(); ss.position.copy(P(SS.x, SS.y)); panel.add(ss);
  add(ss, lathe([[SS.ring.outer_dia / 2, 0.02], [SS.bezel_dia / 2, 0.02], [SS.bezel_dia / 2, 0.6], [SS.bezel_dia / 2 - 0.8, 1.2], [SS.ring.outer_dia / 2 + 0.2, 1.2]], mat.chrome, 128));
  add(ss, lathe([[SS.ring.inner_dia / 2, 0.6], [SS.ring.outer_dia / 2, 0.6], [SS.ring.outer_dia / 2, 1.0], [SS.ring.inner_dia / 2, 1.0]], mat.bluLit, 128), false);
  const sr = SS.dia / 2 + 0.05; const ssCv = canvas(1024, 1024); { const x = ssCv.getContext('2d'); x.drawImage(brushedTex(1024, 170, 60).image, 0, 0); x.translate(512, 512); const k = 512 / sr; x.scale(k, k);
    x.fillStyle = '#1a1a1c'; font(x, 3.4, 600); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('START/', 0, -2.2); x.fillText('STOP', 0, 2.2); }
  const ssTop = std({ map: tex(ssCv), roughness: 0.3, metalness: 0.85 });
  add(ss, lathe([[sr, 0], [sr, SS.h - 0.6], [sr - 0.6, SS.h], [0, SS.h + 0.6]], std({ color: 0xc9cacd, roughness: 0.25, metalness: 0.9 }), 128));
  const ssc = new THREE.Mesh(new THREE.SphereGeometry(1, 64, 8, 0, Math.PI * 2, 0, 0.35), ssTop); const sk = (sr - 0.6) / Math.sin(0.35); ssc.scale.set(sk, 0.6 / (1 - Math.cos(0.35)), sk);
  ssc.position.y = SS.h + 0.6 - ssc.scale.y; { const uvA = ssc.geometry.attributes.uv, pA = ssc.geometry.attributes.position; for (let i = 0; i < uvA.count; i++) uvA.setXY(i, pA.getX(i) / Math.sin(0.35) / 2 + 0.5, -pA.getZ(i) / Math.sin(0.35) / 2 + 0.5); }
  add(ss, ssc);

  // ---------- key legends (33/45 lit blue, TEMPO RANGE), range windows, RESET indicator and ring ----------
  const keyTop = (c, draw, lit) => { const m = decal(c.w, c.d, draw, 40, lit ? { emissive: 0xffffff, emissiveIntensity: 0.0 } : {}); m.position.copy(P(c.x, c.y, c.h + 0.03)); panel.add(m); return m; };
  for (const id of ['deck.speed_33', 'deck.speed_45']) { const c = ctl(id); keyTop(c, (x) => txt(x, c.cap_text, c.legend_x - (c.x - c.w / 2) + 0.4, c.d / 2 + 0.1, 3.0, 'center', c.lit ? '#7fd0ff' : '#5a5a5e', 600));
    if (c.lit) { const g = decal(c.w, c.d, (x) => txt(x, c.cap_text, c.legend_x - (c.x - c.w / 2) + 0.4, c.d / 2 + 0.1, 3.0, 'center', '#7fd0ff', 600), 40, { emissive: 0x3fb4e8, emissiveIntensity: 1.2, blending: THREE.AdditiveBlending }); g.position.copy(P(c.x, c.y, c.h + 0.05)); panel.add(g); } }
  { const c = ctl('pitch.range'); keyTop(c, (x) => { txt(x, 'TEMPO', c.w / 2, c.d / 2 - 1.55, 2.3, 'center', '#e8e8ea'); txt(x, 'RANGE', c.w / 2, c.d / 2 + 1.55, 2.3, 'center', '#e8e8ea'); }); }
  for (const c of dossier.top_panel.controls.filter((q) => q.type === 'led' && q.window_text)) {
    const m = add(panel, box(c.w, c.h, c.d, c.lit ? std({ color: 0x6aaecb, emissive: 0x7fd0f2, emissiveIntensity: 1.4, roughness: 0.3 }) : std({ color: 0x76767e, roughness: 0.35, metalness: 0.2 })), false); m.position.copy(P(c.x, c.y, c.h / 2));
    const t = decal(c.w, c.d, (x) => txt(x, c.window_text, c.w / 2, c.d / 2 + 0.1, 2.5, 'center', c.lit ? '#2c6f8f' : '#2a2a2e', 500), 40); t.position.copy(P(c.x, c.y, c.h + 0.03)); panel.add(t); }
  const RL2 = ctl('pitch.reset_led'); const rl = add(panel, box(RL2.w, 0.5, RL2.d, std({ color: 0x4a4c10, emissive: 0xe8f07a, emissiveIntensity: 1.5, roughness: 0.4 })), false); rl.position.copy(P(RL2.x, RL2.y, 0.25));
  const RS = ctl('pitch.reset'); add(panel, lathe([[RS.hole_dia / 2, 0.02], [RS.bezel_dia / 2, 0.02], [RS.bezel_dia / 2 - 0.4, 0.8], [RS.hole_dia / 2 + 0.2, 0.9]], std({ color: 0x1c1c1f, roughness: 0.25, metalness: 0.6 }), 64)).position.copy(P(RS.x, RS.y));
  add(panel, cyl(RS.dia / 2 - 0.2, RS.dia / 2 - 0.2, 0.12, std({ color: 0x0c0c0e, roughness: 0.45, metalness: 0.2 }), 48)).position.copy(P(RS.x, RS.y, RS.h + 0.06));

  // ---------- TEMPO escutcheon: raised frame, recessed well with the slot and its label ----------
  const PF = ctl('pitch.fader'); const es = PF.escutcheon; const [ex0, ey0, ex1, ey1] = es.rect; const [ix0, iy0, ix1, iy1] = es.inner;
  const rrect = (s, x0, y0, x1, y1, r) => { s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.quadraticCurveTo(x1, y0, x1, y0 + r); s.lineTo(x1, y1 - r); s.quadraticCurveTo(x1, y1, x1 - r, y1); s.lineTo(x0 + r, y1); s.quadraticCurveTo(x0, y1, x0, y1 - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  const fr = rrect(new THREE.Shape(), ex0, ey0, ex1, ey1, es.r); fr.holes.push(rrect(new THREE.Path(), ix0, iy0, ix1, iy1, es.r - 1.2));
  const fg = new THREE.ExtrudeGeometry(fr, { depth: es.h, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2 }); fg.rotateX(Math.PI / 2); fg.translate(-W / 2, es.h, 0);
  add(panel, new THREE.Mesh(fg, std({ color: es.color, roughness: 0.3, metalness: 0.5 })));
  const floor = decal(ix1 - ix0, iy1 - iy0, (x) => { x.fillStyle = '#121214'; x.fillRect(0, 0, ix1 - ix0, iy1 - iy0); const sl2 = PF.slot; x.fillStyle = '#020203';
    const sx = sl2.x - ix0, w = sl2.w; x.beginPath(); x.moveTo(sx - w / 2, sl2.y0 - iy0 + w / 2); x.arc(sx, sl2.y0 - iy0 + w / 2, w / 2, Math.PI, 0); x.lineTo(sx + w / 2, sl2.y1 - iy0 - w / 2); x.arc(sx, sl2.y1 - iy0 - w / 2, w / 2, 0, Math.PI); x.fill();
    txt(x, 'TEMPO', (ix1 - ix0) / 2 + 0.2, 327.96 - iy0, 2.5, 'center', '#e6e7ea'); }, 20, { transparent: false });
  floor.position.copy(P((ix0 + ix1) / 2, (iy0 + iy1) / 2, 0.05)); panel.add(floor);

  // ---------- EP adaptor, head shell stand, stylus illuminator and its switch ----------
  const EP = ctl('deck.ep_adaptor'); const ep = new THREE.Group(); ep.position.copy(P(EP.x, EP.y)); panel.add(ep);
  const epCv = canvas(1024, 1024); { const x = epCv.getContext('2d'); x.fillStyle = '#c4c6ca'; x.fillRect(0, 0, 1024, 1024); for (let r = 4; r < 512; r += 2) { const v = 175 + Math.round((Math.random() - 0.5) * 55); x.strokeStyle = `rgb(${v},${v},${v + 4})`; x.lineWidth = 1.5; x.beginPath(); x.arc(512, 512, r, 0, 7); x.stroke(); } }
  add(ep, lathe([[EP.dia / 2, 0.02], [EP.seat_dia / 2, 0.02], [EP.seat_dia / 2 - 0.6, 0.35], [EP.dia / 2, 0.35]], std({ color: 0x8a8b8e, roughness: 0.3, metalness: 0.8 }), 96));
  const epT = std({ map: tex(epCv), color: 0xb2b4b8, roughness: 0.32, metalness: 0.7 });
  if (!off('ep')) { const epm = add(ep, cyl(EP.dia / 2, EP.dia / 2, EP.h, [mat.alu, epT, mat.alu], 128)); epm.position.y = EP.h / 2;
    add(ep, cyl(EP.hole_dia / 2, EP.hole_dia / 2, 0.1, mat.hole, 32)).position.y = EP.h + 0.02; } else add(ep, cyl(EP.dia / 2, EP.dia / 2, 0.1, mat.hole, 96)).position.y = 0.03;
  const HSS = ctl('deck.headshell_stand'); const hst = new THREE.Group(); hst.position.copy(P(HSS.x, HSS.y)); panel.add(hst);
  add(hst, lathe([[HSS.hole_dia / 2 + 0.6, 0.02], [HSS.dia / 2, 0.02], [HSS.dia / 2 - 0.4, HSS.h], [HSS.hole_dia / 2 + 0.6, HSS.h]], mat.satin, 48));
  add(hst, cyl(HSS.hole_dia / 2 + 0.6, HSS.hole_dia / 2 + 0.6, 0.1, mat.hole, 32)).position.y = 0.05; const ks = add(hst, box(HSS.slot.w, 0.1, HSS.slot.y1 - HSS.slot.y0, mat.hole)); ks.position.set(0, 0.06, (HSS.slot.y0 + HSS.slot.y1) / 2 - HSS.y);
  const SLt = ctl('deck.stylus_light'); const up = Q.get('light') !== 'down' && !used; const st = new THREE.Group(); st.position.copy(P(SLt.x, SLt.y)); panel.add(st);
  add(st, lathe([[SLt.body_dia / 2, 0.02], [SLt.dia / 2, 0.02], [SLt.dia / 2, 0.5], [SLt.body_dia / 2, 0.5]], mat.satin, 48));
  const sh2 = up ? SLt.h_up : SLt.h; add(st, lathe([[0, 0.02], [SLt.body_dia / 2, 0.02], [SLt.body_dia / 2, sh2 - 0.8], [SLt.body_dia / 2 - 0.8, sh2], [0, sh2]], std({ color: 0x1a1b1e, roughness: 0.3, metalness: 0.6 }), 48));
  if (up) { const dir = Math.atan2(316.8 - SLt.y, 332.7 - SLt.x); const lens = add(st, cyl(2.0, 2.0, 0.8, std({ color: 0xffffff, emissive: SLt.light, emissiveIntensity: 2.0 }), 20), false);
    lens.rotation.z = Math.PI / 2; lens.rotation.y = -dir; lens.position.set((SLt.body_dia / 2) * Math.cos(dir), sh2 - 4.5, (SLt.body_dia / 2) * Math.sin(dir)); }
  const SW = ctl('deck.stylus_light_switch'); add(panel, lathe([[SW.dia / 2 + 0.1, 0.02], [SW.hole_dia / 2, 0.02], [SW.hole_dia / 2 - 0.3, 0.6], [SW.dia / 2 + 0.1, 0.6]], std({ color: 0x2a2b2e, roughness: 0.35, metalness: 0.6 }), 48)).position.copy(P(SW.x, SW.y));
}
