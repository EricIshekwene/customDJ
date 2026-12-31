// Device-specific shapes for the 4-channel all-in-one DJ system (opus-quad). Everything here is driven by dossier.json.
// The engine lacks: a body that is not a box (plan splayed 4.3 deg per side, V-shaped front with a rounded nose), grooved
// bronze end panels and front band, a set-back base tray, a screen housing standing out behind the body with its own
// 14 deg top and a filleted rear, keeping plan y on a tilted top (the engine measures y along the slope), per-control seat
// tilt for parts on the housing, front-face parts on an angled face, a cone jog with swirl grooves and a segmented jog
// display, copper metal knobs, lit rings on small round keys, lit bars on hot cue keys, LED dots, left-right slide levers
// and flip covers over top USB ports. This module adds them and hides the engine parts it replaces.
export default function extend(g, d, THREE, { panel, K, X, Z, W, D }) {
  const B = d.body, me = B.measured || {}, E = B.engine || {};
  const rad = (a) => a * Math.PI / 180, TH = rad(5), HT = rad(14);
  const REAR = E.top_tilt.rear_z, ztop = (y) => REAR - Math.tan(TH) * y;
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const shadowed = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const DS = THREE.DoubleSide;
  const mat = {
    body: std({ color: '#19191b', roughness: 0.58, metalness: 0.05, side: DS }),
    lip: std({ color: '#1a1a1c', roughness: 0.62, metalness: 0.02, side: DS }),
    tray: std({ color: '#0e0e0f', roughness: 0.8, side: DS }),
    house: std({ color: '#151618', roughness: 0.6, metalness: 0.05, side: DS }),
    plate: std({ color: '#111113', roughness: 0.7, side: DS }),
    copper: std({ color: '#c58467', roughness: 0.3, metalness: 0.85 }),
    copperDark: std({ color: '#9a6248', roughness: 0.35, metalness: 0.8 }),
    dish: std({ color: '#121214', roughness: 0.45, metalness: 0.2 }),
  };

  // ---- 1. keep plan y on the tilted top: the engine measures y along the slope, the dossier in plan
  panel.scale.z = 1 / Math.cos(TH);

  // ---- 2. hide the engine body (rounded box + wedge); feet stay
  for (const o of g.children) if (o.isMesh && o.geometry) {
    if (o.geometry.type === 'ExtrudeGeometry') { o.visible = false; continue; }
    if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); const sz = new THREE.Vector3(); o.geometry.boundingBox.getSize(sz);
    if (Math.abs(sz.x - W) < 0.5 && Math.abs(sz.z - D) < 0.5) o.visible = false;
  }

  // ---- helpers
  const V = (x, y, z) => new THREE.Vector3(X(x), z, Z(y));
  // a smooth surface through rows of [x, y, z] points (all rows the same length); uvf(k, i, p) gives uv
  const loft = (rows, m, uvf) => {
    const n = rows[0].length, pos = [], uv = [], idx = [];
    rows.forEach((r, k) => r.forEach((p, i) => { const v = V(...p); pos.push(v.x, v.y, v.z); const t = uvf ? uvf(k, i, p) : [i / (n - 1), k / (rows.length - 1)]; uv.push(t[0], t[1]); }));
    for (let k = 0; k < rows.length - 1; k++) for (let i = 0; i < n - 1; i++) { const a = k * n + i, b = a + 1, c = a + n, e = c + 1; idx.push(a, c, b, b, c, e); }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    geo.setIndex(idx); geo.computeVertexNormals(); const mm = new THREE.Mesh(geo, m); g.add(shadowed(mm)); return mm;
  };
  // a flat polygon through 3D points [x, y, z] (planar or nearly), triangulated in the projection given by axes
  const cap = (pts, m, axes = 'xy') => {
    const pr = pts.map((p) => axes === 'xy' ? new THREE.Vector2(p[0], p[1]) : axes === 'yz' ? new THREE.Vector2(p[1], p[2]) : new THREE.Vector2(p[0], p[2]));
    const tris = THREE.ShapeUtils.triangulateShape(pr, []); const pos = []; pts.forEach((p) => { const v = V(...p); pos.push(v.x, v.y, v.z); });
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setIndex(tris.flat()); geo.computeVertexNormals();
    const mm = new THREE.Mesh(geo, m); g.add(shadowed(mm)); return mm;
  };
  // a side profile (y, z) extruded across x0..x1
  const prof = (pts, x0, x1, m) => {
    const s = new THREE.Shape(pts.map(([y, z]) => new THREE.Vector2(-Z(y), z)));
    const geo = new THREE.ExtrudeGeometry(s, { depth: x1 - x0, bevelEnabled: false, curveSegments: 12 }); geo.rotateY(Math.PI / 2);
    const mm = new THREE.Mesh(geo, m); mm.position.x = X(x0); g.add(shadowed(mm)); return mm;
  };
  const canvasTex = (w, h, draw, repeat) => { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const x = cv.getContext('2d'); draw(x, w, h);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; } return t; };
  const lerp = (a, b, t) => a + (b - a) * t;

  // ---- 3. top face: the real outline (rear corners, splayed sides, V-shaped front crease) instead of a rectangle
  const topMesh = panel.children.find((o) => o.isMesh && o.geometry && o.geometry.type === 'ShapeGeometry' && o.material && o.material.map);
  const TO = (B.silhouette_top || {}).top_face_outline_mm;
  if (topMesh && TO) {
    const s = new THREE.Shape(TO.map(([x, y]) => new THREE.Vector2(x - W / 2, D / 2 - y)));
    const geo = new THREE.ShapeGeometry(s); const uv = geo.attributes.uv, ps = geo.attributes.position;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, ps.getX(i) / W + 0.5, ps.getY(i) / D + 0.5);
    geo.rotateX(-Math.PI / 2); topMesh.geometry.dispose(); topMesh.geometry = geo;
  }

  // ---- 4. grooved bronze: ribs parallel to the top plane (v = distance below the top edge / pitch)
  const PITCH = (me.cheeks_mm && me.cheeks_mm.rib_pitch_mm) || 3.9;
  const ribTex = canvasTex(8, 64, (x, w, h) => { x.fillStyle = '#6e5241'; x.fillRect(0, 0, w, h); x.fillStyle = '#86664f'; x.fillRect(0, 4, w, 10);
    x.fillStyle = '#2c2019'; x.fillRect(0, h - 16, w, 12); x.fillStyle = '#4a3729'; x.fillRect(0, h - 20, w, 4); }, true);
  const bronze = std({ map: ribTex, roughness: 0.5, metalness: 0.35, side: DS });

  // ---- 5. body: rear wall, splayed sides with bronze cheeks, rounded V nose, bronze front band, lower lip, bottom, base tray
  const ZB = (me.front_face_mm && me.front_face_mm.body_bottom_z) || 16.26;
  const side = (s) => s < 0 ? [[29.97, 2.34], [1.0, 384.52]] : [[895.72, 2.34], [924.68, 384.52]];
  const sideX = (s, y) => { const [[x0, y0], [x1, y1]] = side(s); return x0 + (x1 - x0) * (y - y0) / (y1 - y0); };
  const ch = me.cheeks_mm || {}; const chBot = (y) => Math.max(ZB - 1.3, (ch.bottom_rear_z || 28.87) + ((ch.bottom_front_z || 12.79) - (ch.bottom_rear_z || 28.87)) * (y - 2) / (308.9 - 2));
  const chFront = Math.min(ch.front_y || 389.9, 385.0); // the cheek ends under the nose
  // rear wall (y = 0) with its rear corners
  loft([[[29.97, 2.34, ztop(2.34)], [32.45, 0, REAR], [893.23, 0, REAR], [895.72, 2.34, ztop(2.34)]], [[29.97, 2.34, ZB], [32.45, 0, ZB], [893.23, 0, ZB], [895.72, 2.34, ZB]]], mat.body);
  for (const s of [-1, 1]) {
    const ys = []; for (let y = 2.34; y < chFront; y += 24) ys.push(y); ys.push(chFront);
    const inset = 3.2;
    // black top edge strip above the cheek, and the body wall under it (set in)
    loft([ys.map((y) => [sideX(s, y), y, ztop(y) + 0.01]), ys.map((y) => [sideX(s, y), y, ztop(y) - 1.6])], mat.lip);
    loft([ys.map((y) => [sideX(s, y) - s * inset, y, chBot(y) + 0.5]), ys.map((y) => [sideX(s, y) - s * inset, y, ZB])], mat.body);
    // the cheek: outer face with ribs, its bottom and its front end
    const zt = (y) => ztop(y) - 1.6; const vOf = (y, z) => (zt(y) - z) / PITCH;
    loft([ys.map((y) => [sideX(s, y), y, zt(y)]), ys.map((y) => [sideX(s, y), y, chBot(y)])], bronze, (k, i, p) => [p[1] / 40, vOf(p[1], p[2])]);
    loft([ys.map((y) => [sideX(s, y), y, chBot(y)]), ys.map((y) => [sideX(s, y) - s * inset, y, chBot(y)])], mat.body);
    loft([[[sideX(s, chFront), chFront, zt(chFront)], [sideX(s, chFront) - s * inset, chFront, zt(chFront)]], [[sideX(s, chFront), chFront, chBot(chFront)], [sideX(s, chFront) - s * inset, chFront, chBot(chFront)]]], bronze,
      (k, i, p) => [i * 0.1, vOf(chFront, p[2])]);
    loft([[[sideX(s, 2.34), 2.34, zt(2.34)], [sideX(s, 2.34) - s * inset, 2.34, zt(2.34)]], [[sideX(s, 2.34), 2.34, chBot(2.34)], [sideX(s, 2.34) - s * inset, 2.34, chBot(2.34)]]], bronze,
      (k, i, p) => [i * 0.1, vOf(2.34, p[2])]);
  }
  // nose, band and lower lip along the V front: crease polyline C (top plane ends) and front polyline F
  const Cc = [[1.54, 385.67], [340.14, 410.55], [585.54, 410.55], [924.15, 385.72]];
  const Ff = [[0.74, 397.48], [340.14, 422.44], [585.54, 422.44], [924.94, 397.48]];
  const ff = me.front_face_mm || {}; const zF = ff.top_z || 61.5, zBand = 57.6, zLow = ff.lower_edge_z || 31.2;
  const at = (t) => Cc.map((c, i) => [lerp(c[0], Ff[i][0], t), lerp(c[1], Ff[i][1], t)]);
  const R = 12.0; const nose = [0, 0.3, 0.55, 0.75, 0.88, 0.96, 1.0].map((t) => at(t).map(([x, y], i) => [x, y, ztop(Cc[i][1]) - (ztop(Cc[i][1]) - zF) * (1 - Math.sqrt(Math.max(0, 1 - t * t)))]));
  loft(nose, mat.lip);
  loft([Ff.map(([x, y]) => [x, y, zF]), Ff.map(([x, y]) => [x, y, zBand])], mat.lip);
  const ulen = (k, i) => { let u = 0; for (let j = 1; j <= i; j++) u += Math.hypot(Ff[j][0] - Ff[j - 1][0], Ff[j][1] - Ff[j - 1][1]); return u; };
  loft([Ff.map(([x, y]) => [x, y, zBand]), Ff.map(([x, y]) => [x, y, zLow])], bronze, (k, i, p) => [ulen(k, i) / 40, (zBand - p[2]) / PITCH]);
  const low = [[1.0, zLow], [1.0, 24.0], [0.93, 19.5], [0.78, 17.0], [0.5, ZB], [0.0, ZB]].map(([t, z]) => at(t).map(([x, y]) => [x, y, z]));
  loft(low, mat.lip);
  // end caps of the nose / front band at both ends
  for (const i of [0, 3]) {
    const prof2 = [...nose.map((r) => r[i]), [Ff[i][0], Ff[i][1], zBand], [Ff[i][0], Ff[i][1], zLow], ...low.slice(1).map((r) => r[i])];
    cap(prof2, mat.lip, 'yz');
  }
  // bottom of the main block
  cap([[32.45, 0, ZB], [893.23, 0, ZB], [895.72, 2.34, ZB], ...Cc.slice().reverse().map(([x, y]) => [x, y, ZB]), [29.97, 2.34, ZB]].reverse(), mat.body, 'xy');
  // base tray, set back from the sides and the front
  const bt = me.base_tray_mm || { x0: 45.3, x1: 880.4, y0: 2.15, y1: 353.6, z0: 2.72, z1: 14.52 };
  const tr = [[bt.x0, bt.y0], [bt.x1, bt.y0], [bt.x1, bt.y1 - 6], [bt.x1 - 6, bt.y1], [bt.x0 + 6, bt.y1], [bt.x0, bt.y1 - 6]];
  loft([[...tr, tr[0]].map(([x, y]) => [x, y, ZB + 0.2]), [...tr, tr[0]].map(([x, y]) => [x, y, bt.z0])], mat.tray);
  cap(tr.map(([x, y]) => [x, y, bt.z0]), mat.tray, 'xy');
  // rear connector plate (flush) and its screws
  const RP = d.rear_panel || {}; const io = (RP.prints || []).find((p) => p.id === 'rear.io_plate');
  if (io) { const [x0, z0, x1, z1] = io.rect_xz; const sh = new THREE.Shape(); const c = 4;
    sh.moveTo(X(x0), z1); sh.lineTo(X(x1), z1); sh.lineTo(X(x1), z0 + c); sh.lineTo(X(x1) - c, z0); sh.lineTo(X(x0) + c, z0); sh.lineTo(X(x0), z0 + c); sh.lineTo(X(x0), z1);
    const m = new THREE.Mesh(new THREE.ShapeGeometry(sh), mat.plate); m.position.z = Z(0) - 0.012; g.add(shadowed(m)); }
  const scr = (RP.prints || []).find((p) => p.kind === 'screws');
  if (scr) for (const [x, z] of scr.points_xz) { const m = new THREE.Mesh(new THREE.CylinderGeometry(scr.dia_mm / 2 * 0.55, scr.dia_mm / 2 * 0.6, 0.6, 20), std({ color: '#2a2a2c', roughness: 0.4, metalness: 0.6 }));
    m.rotation.x = Math.PI / 2; m.position.set(X(x), z, Z(0) - 0.3); g.add(m); }

  // ---- 6. screen housing: 14 deg top, steep back edge, sloped and filleted rear down to the body
  const H = me.housing_mm || {}; const hx0 = H.x0 || 290.84, hx1 = H.x1 || 634.84;
  const zh = (y) => 141.62 - Math.tan(HT) * (y + 65.25); const yMeet = 98.43;
  const curve = H.rear_curve || [[0, 67], [-41.9, 98.05], [-75.53, 108.62]];
  prof([[yMeet + 1.2, ztop(yMeet + 1.2) - 0.2], [yMeet, zh(yMeet)], [-65.25, zh(-65.25)], [-66.6, 141.3], [-67.31, 140.6], ...curve.slice().reverse(), [1.5, ztop(1.5) - 3], [yMeet + 1.2, ztop(yMeet + 1.2) - 3]], hx0, hx1, mat.house);

  // ---- 7. controls by id; parts on the housing sit on its 14 deg top (9 deg to the deck plane)
  const byId = Object.fromEntries(d.top_panel.controls.map((c) => [c.id, c]));
  const groupOf = (c) => panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);
  const G = Object.fromEntries(d.top_panel.controls.map((c) => [c.id, groupOf(c)]));
  for (const c of d.top_panel.controls) { const o = G[c.id]; if (!o) continue;
    if (c.base_z) o.position.z = c.y - c.base_z * Math.sin(TH);
    if (c.housing_tilt_deg) o.rotation.x = rad(c.housing_tilt_deg); }
  // main screen: a black cover glass without the bright grazing rim
  const glass = std({ color: '#050506', roughness: 0.3, metalness: 0.0, envMapIntensity: 0.12 });
  for (const c of d.top_panel.controls) if (c.type === 'display') { const o = G[c.id]; if (!o) continue;
    o.traverse((m) => { if (m.isMesh && m.material === K.M.lens) m.material = glass; if (m.isMesh && m.material && m.material.isMeshBasicMaterial) m.position.y += 0.25; }); }

  // ---- 8. copper parts: BEAT LOOP knobs, COLOR knobs, the smart rotary selector
  const isCopper = (m) => m.material && m.material.color && m.material.color.getHexString() === 'b77a5e';
  for (const c of d.top_panel.controls) if ((c.body_color || '').toLowerCase() === '#b77a5e') { const o = G[c.id]; if (!o) continue;
    o.traverse((m) => { if (m.isMesh && isCopper(m)) m.material = mat.copper; if (m.isInstancedMesh && isCopper(m)) m.material = mat.copperDark; });
    if (c.type === 'encoder') { // engine encoder: base dish, body, ribs, top
      o.children.forEach((m, i) => { if (!m.isMesh) return; m.material = i === 0 ? mat.dish : i === o.children.length - 1 ? mat.copperDark : m.isInstancedMesh ? mat.copperDark : mat.copper; });
      const dish = c.dish || { dia: 41.5 }; const r = dish.dia / 2; const tri = new THREE.Shape([new THREE.Vector2(-1.1, 0), new THREE.Vector2(1.1, 0), new THREE.Vector2(0, 1.6)]);
      for (let k = 0; k < 4; k++) { const m = new THREE.Mesh(new THREE.ShapeGeometry(tri), std({ color: '#d9dadd' })); m.rotation.x = -Math.PI / 2; m.rotation.z = k * Math.PI / 2;
        const a = k * Math.PI / 2; m.position.set(Math.sin(a) * (r - 3.2) * -1, 1.65, -Math.cos(a) * (r - 3.2)); o.add(m); }
      const sk = new THREE.Mesh(new THREE.RingGeometry(c.dia / 2, (c.skirt_dia || c.dia + 4) / 2, 64), mat.copperDark); sk.rotation.x = -Math.PI / 2; sk.position.y = 1.7; o.add(sk);
    } }

  // ---- 9. lit rings on round keys, LED dots, transport rings
  const ringOn = (o, r0, r1, y, col, k = 1.35) => { const m = new THREE.Mesh(new THREE.RingGeometry(r0, r1, 72), K.lit(col, k)); m.rotation.x = -Math.PI / 2; m.position.y = y; o.add(m); };
  for (const c of d.top_panel.controls) { const o = G[c.id]; if (!o || c.type !== 'button' || !c.dia) continue; const st = c.style || ''; const r = c.dia / 2, h = c.h || 2;
    if (st.includes('lit_ring') || st.includes('round_framed')) ringOn(o, r - 1.1, r - 0.25, h + 0.04, c.light);
    if (st.includes('transport_ring')) { ringOn(o, c.inner_dia ? c.inner_dia / 2 : r - (c.ring_width_mm || 2.3), r - 0.3, h + 0.05, c.light);
      if (!c.cap_text && !c.cap_icon) o.traverse((m) => { if (m.isMesh && m.geometry.type === 'CircleGeometry') m.material = std({ color: '#141416', roughness: 0.5 }); }); }
    if (c.led_dot) { const m = new THREE.Mesh(new THREE.CircleGeometry(c.led_dot.dia / 2, 24), K.lit(c.led_dot.color, 1.6)); m.rotation.x = -Math.PI / 2; m.position.y = h + 0.06; o.add(m); } }

  // ---- 10. hot cue keys: dark caps with a lit bar and a letter
  const keyMat = std({ color: '#2a2b2f', roughness: 0.75 });
  const letterTex = {};
  for (const c of d.top_panel.controls) if (c.light_bar) { const o = G[c.id]; if (!o) continue; const h = c.h || 3;
    o.traverse((m) => { if (m.isMesh) m.material = keyMat; });
    const lb = c.light_bar; const bar = new THREE.Mesh(new THREE.BoxGeometry(lb.w, 0.3, lb.d), K.lit(lb.color, 1.4)); bar.position.set(0, h + 0.1, lb.dy || 0); o.add(bar);
    if (c.cap_letter) { const L = c.cap_letter; letterTex[L] = letterTex[L] || canvasTex(64, 64, (x) => { x.fillStyle = '#e8e8ec'; x.font = '600 50px "Barlow Condensed", sans-serif'; x.textBaseline = 'middle'; x.fillText(L, 8, 34); });
      const p = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 3.2), std({ map: letterTex[L], transparent: true, roughness: 0.6 })); p.rotation.x = -Math.PI / 2; p.position.set(-c.w / 2 + 2.4, h + 0.03, -c.d / 2 + 2.6); o.add(p); } }

  // ---- 11. horizontal slide switches (MIC 1): wide lever sliding left-right
  for (const c of d.top_panel.controls) if (c.type === 'switch' && c.lever && c.orientation === 'horizontal') { const o = G[c.id]; if (!o) continue;
    o.children.forEach((q, i) => { if (i > 0 && q.isMesh) q.visible = false; });
    const L = c.lever, n = (c.positions || [0, 1, 2]).length, lx = -(c.w - L.w) / 2 + (n > 1 ? (L.position || 0) * (c.w - L.w) / (n - 1) : 0);
    const lev = new THREE.Mesh(new THREE.BoxGeometry(L.w, L.h, L.d), std({ color: '#2b2b2e', roughness: 0.55 })); lev.position.set(lx, L.h / 2 + 0.6, 0); o.add(shadowed(lev)); }

  // ---- 12. top USB ports under flip covers
  for (const c of d.top_panel.controls) if (c.cover) { const o = G[c.id]; if (!o) continue; o.children.forEach((q) => { q.visible = false; });
    const cv = c.cover; const lid = new THREE.Mesh(new THREE.BoxGeometry(cv.w - 0.6, 1.0, cv.d - 0.6), std({ color: cv.color || '#1c1c1e', roughness: 0.55 })); lid.position.y = 0.5; o.add(shadowed(lid));
    const nt = new THREE.Mesh(new THREE.CircleGeometry((cv.notch_dia || 10) / 2, 32, 0, Math.PI), std({ color: '#060607', roughness: 0.9 })); nt.rotation.x = -Math.PI / 2; nt.rotation.z = Math.PI; nt.position.set(0, 1.02, cv.d / 2 - 0.3); o.add(nt); }

  // ---- 13. jog: a cone with swirl grooves up to a flat touch top; segmented jog display
  const swirl = canvasTex(2048, 64, (x, w, h) => { x.fillStyle = '#131315'; x.fillRect(0, 0, w, h); x.strokeStyle = '#060607'; x.lineWidth = 9;
    const n = 48; for (let i = -4; i < n + 4; i++) { const x0 = i / n * w; x.beginPath(); x.moveTo(x0, 0); x.lineTo(x0 + w / n * 3.2, h); x.stroke(); } }, true);
  const coneMat = std({ map: swirl, roughness: 0.48, metalness: 0.2 });
  const jogDisp = canvasTex(512, 512, (x, w) => { const c0 = w / 2; x.fillStyle = '#07080a'; x.beginPath(); x.arc(c0, c0, c0, 0, 7); x.fill();
    for (let i = 0; i < 64; i++) { const a = i / 64 * Math.PI * 2; x.strokeStyle = i % 2 ? '#b9b6cf' : '#8a87a3'; x.lineWidth = 10; x.beginPath(); x.moveTo(c0 + Math.cos(a) * 150, c0 + Math.sin(a) * 150); x.lineTo(c0 + Math.cos(a) * 225, c0 + Math.sin(a) * 225); x.stroke(); }
    for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; x.strokeStyle = '#5d5a72'; x.lineWidth = 12; x.beginPath(); x.moveTo(c0 + Math.cos(a) * 110, c0 + Math.sin(a) * 110); x.lineTo(c0 + Math.cos(a) * 138, c0 + Math.sin(a) * 138); x.stroke(); }
    x.strokeStyle = '#f4f4f8'; x.lineWidth = 16; x.beginPath(); x.arc(c0, c0, 70, 0, 7); x.stroke(); x.fillStyle = '#ff8a1e'; x.fillRect(c0 - 7, c0 - 228, 14, 30); });
  for (const c of d.top_panel.controls) if (c.type === 'jog_wheel') { const o = G[c.id]; if (!o) continue; const Rj = c.dia / 2, RT = c.top_dia / 2, h = c.h, Rc = (c.cone_dia || c.dia * 0.93) / 2;
    for (const m of o.children) { if (m.isMesh && m.geometry.type === 'LatheGeometry') { const pts = m.geometry.parameters.points; if (Math.abs(Math.max(...pts.map((q) => q.x)) - Rj) < 0.01 && Math.abs(Math.max(...pts.map((q) => q.y)) - h) < 0.01) m.visible = false; }
      if (m.isMesh && m.material && m.material.isMeshBasicMaterial && m.material.map) { m.material = new THREE.MeshBasicMaterial({ map: jogDisp, toneMapped: false }); m.position.y += 0.05; } }
    const lathe = (pts, mm, seg = 160) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mm);
    o.add(shadowed(lathe([[Rj, 0], [Rj, 2.5], [Rj - 0.6, 6.5]], std({ color: '#1b1b1e', roughness: 0.5 }))));
    o.add(shadowed(lathe([[Rj - 0.6, 6.5], [Rj - 2.2, 11.5], [Rc + 1.5, 16.2], [Rc, h - 1.0], [RT + 4, h - 0.3], [RT, h]], coneMat)));
    const tr2 = new THREE.Mesh(new THREE.RingGeometry(c.display_dia / 2 + 0.2, c.display_dia / 2 + 1.6, 96), std({ color: '#0a0a0b', roughness: 0.3 })); tr2.rotation.x = -Math.PI / 2; tr2.position.y = h + 0.05; o.add(tr2); }

  // ---- 14. front face: parts of the deck fronts sit on faces angled in plan; legends printed on the left front
  const FP = d.front_panel || {}; const fyaw = (x) => x <= 340.14 ? -Math.atan2(422.44 - 397.48, 340.14 - 0.74) : x >= 585.54 ? Math.atan2(422.44 - 397.48, 924.94 - 585.54) : 0;
  for (const c of (FP.controls || [])) { const o = g.children.find((q) => q.isGroup && Math.abs(q.position.x - (-W / 2 + c.x)) < 1e-3 && Math.abs(q.position.y - c.z) < 1e-3 && q.position.z > D / 2 - 1);
    if (!o) continue; o.position.z = Z(c.face_y) + 0.05; o.rotation.order = 'YXZ'; o.rotation.y = fyaw(c.x); }
  // legends on the left deck front (our own text): z0..z1 tall decal from x 75 to 305
  { const x0 = 75, x1 = 305, zt0 = 61.0, Hd = 27.0, k = 6; const yaw = fyaw(100);
    const lab = canvasTex((x1 - x0) * k, Hd * k, (x) => { x.scale(k, k); x.fillStyle = '#ececef'; x.textAlign = 'center'; x.textBaseline = 'middle';
      const T = (t, u, z, sz = 1.8) => { x.font = `600 ${sz}px "Barlow Condensed", sans-serif`; x.fillText(t, u - x0, zt0 - z); };
      const F = Object.fromEntries((FP.controls || []).map((c) => [c.id, c])); const jack = F['front.mic2'], sw = F['front.mic2_switch'];
      if (jack) { T('MIC 2', jack.x + 18.0, jack.z + 4.0, 2.2); T('BALANCED', jack.x + 19.5, jack.z - 9.5, 1.6); }
      if (sw) { T('OFF', sw.x - 6.5, sw.z + 7.2, 1.6); T('ON', sw.x, sw.z + 7.2, 1.6); T('TALKOVER', sw.x + 8.6, sw.z + 7.2, 1.6); }
      for (const id of ['front.mic2_level', 'front.mic2_low', 'front.mic2_mid', 'front.mic2_hi']) { const c = F[id]; if (!c) continue;
        T(c.label, c.x + 8.5, c.z + 6.2, 1.7); const ends = id.endsWith('level') ? ['-\u221e', '0'] : ['-12', '+12']; T(ends[0], c.x - 6.0, c.z - 8.2, 1.5); T(ends[1], c.x + 6.5, c.z - 8.2, 1.5); } });
    const xm = (x0 + x1) / 2, ym = 397.48 + (xm - 0.74) * (422.44 - 397.48) / (340.14 - 0.74);
    const pl = new THREE.Mesh(new THREE.PlaneGeometry((x1 - x0) / Math.cos(yaw), Hd), std({ map: lab, transparent: true, roughness: 0.6 }));
    pl.position.set(X(xm), zt0 - Hd / 2, Z(ym) + 0.1); pl.rotation.y = yaw; g.add(pl); }
}
// build.mjs sets window.__EXTEND__ after its imports run (ES imports are hoisted), so main.js would start without the hook.
// Registering it here, while this module is evaluated (before main.js), makes the hook take effect.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
