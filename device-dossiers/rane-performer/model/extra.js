// Device-specific geometry the shared engine cannot draw yet (see REPORT.md, "3D model"):
//  1. motorised platters: dark die-cast platter with four rows of raised dots, a bright bevel ring, a 7 in grooved
//     acrylic disc, a fixed hub and a PORTRAIT rectangular colour screen (the engine only has round platter screens
//     and always adds a chrome spindle when there is no round screen);
//  2. the fader-plate lip that overhangs the mixer front by 7.4 mm with chamfered ends;
//  3. the end-cap front bumpers, inset 3.9 mm from the ends (engine bumpers sit flush with the outer edge).
// All sizes come from dossier.json (top_panel.controls[type=jog_wheel], body.front_lip, body.end_caps).
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);
  const shade = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const lathe = (pts, mat, seg = 180) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg), mat);
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (c) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };

  // ---------------- 1. platters ----------------
  const alu = std({ color: 0xbfc2c7, roughness: 0.3, metalness: 0.9 });
  const chrome = std({ color: 0xe2e4e8, roughness: 0.14, metalness: 1.0 });
  const plate = std({ color: 0x2c2d31, roughness: 0.42, metalness: 0.55 });
  const felt = std({ color: 0x0d0d0e, roughness: 0.95 });
  const hubMat = std({ color: 0x060607, roughness: 0.5, metalness: 0, envMapIntensity: 0.15 });

  function discTexture(rOut, rGroove0, rHub) { // grooves on the acrylic disc, drawn in a square canvas covering the disc
    const px = 2048, s = px / (2 * rOut); const c = canvas(px, px); const x = c.getContext('2d');
    x.fillStyle = '#0b0b0d'; x.fillRect(0, 0, px, px); x.translate(px / 2, px / 2); x.scale(s, s);
    for (let r = rGroove0; r < rOut - 0.2; r += 1.27) { x.strokeStyle = (Math.round(r * 10) % 3) ? '#17171a' : '#1f1f23'; x.lineWidth = 0.45; x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke(); }
    x.strokeStyle = '#26262b'; x.lineWidth = 0.5; x.beginPath(); x.arc(0, 0, rGroove0 - 0.6, 0, 7); x.stroke(); // run-in edge
    x.strokeStyle = '#2c2c31'; x.lineWidth = 0.35; x.beginPath(); x.arc(0, 0, rOut - 0.4, 0, 7); x.stroke();
    return tex(c);
  }
  function screenTex(wmm, dmm, deck, accent) { // our own generic deck screen: deck number, tempo, two vertical waveforms, a position ring and time
    const S = 12, c = canvas(Math.round(wmm * S), Math.round(dmm * S)); const x = c.getContext('2d'); x.scale(S, S);
    x.fillStyle = '#05070b'; x.fillRect(0, 0, wmm, dmm);
    const txt = (t, cx, cy, size, col, align = 'center', wgt = 700) => { x.fillStyle = col; x.font = `${wgt} ${size}px "Helvetica Neue", Arial, sans-serif`; x.textAlign = align; x.textBaseline = 'middle'; x.fillText(t, cx, cy); };
    x.fillStyle = accent; x.fillRect(2, 2.2, 5.2, 5.2); txt(String(deck), 4.6, 4.9, 4.2, '#05070b');
    txt('124.0', wmm / 2 + 2, 5.0, 6.2, '#f2f4f8'); txt('+0.0%', wmm - 2.2, 4.0, 2.4, '#9aa3b2', 'right', 600); txt('BPM', wmm - 2.2, 6.6, 2.0, '#9aa3b2', 'right', 600);
    // two vertical waveforms (track overview on the left, zoomed on the right), made up procedurally
    const wave = (x0, w, y0, y1, seed, cols) => { let v = seed; for (let y = y0; y < y1; y += 0.55) { v = (v * 9301 + 49297) % 233280; const a = 0.25 + 0.75 * (v / 233280) * (0.6 + 0.4 * Math.sin(y * 0.35 + seed));
      x.fillStyle = cols[Math.floor((v / 233280) * cols.length)]; x.fillRect(x0 + (w - w * a) / 2, y, w * a, 0.4); } };
    wave(2.0, 7.0, 10, dmm - 10, deck * 77 + 3, ['#f0662d', '#f5a623', '#e8433a', '#ffd35a']);
    wave(wmm - 9.0, 7.0, 10, dmm - 10, deck * 31 + 11, ['#3aa0ff', '#7fd0ff', '#2f6bff', '#b6e3ff']);
    x.fillStyle = '#ffffff'; x.fillRect(1.5, dmm / 2 - 0.15, 8, 0.3); x.fillRect(wmm - 9.5, dmm / 2 - 0.15, 8, 0.3);
    // position ring and needle
    const cx = wmm / 2, cy = dmm / 2 + 1; x.strokeStyle = '#30343c'; x.lineWidth = 1.6; x.beginPath(); x.arc(cx, cy, 12, 0, 7); x.stroke();
    x.strokeStyle = accent; x.beginPath(); x.arc(cx, cy, 12, -Math.PI / 2, -Math.PI / 2 + 4.1); x.stroke();
    x.strokeStyle = '#f4f6fa'; x.lineWidth = 0.9; x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + 11 * Math.cos(-0.6), cy + 11 * Math.sin(-0.6)); x.stroke();
    x.fillStyle = '#f4f6fa'; x.beginPath(); x.arc(cx, cy, 1.3, 0, 7); x.fill();
    txt('-02:14.6', wmm / 2, dmm - 6.0, 4.6, '#f2f4f8'); txt('A', 4.0, dmm - 5.6, 2.6, accent); txt('8A', wmm - 4.0, dmm - 5.6, 2.6, '#9aa3b2');
    x.fillStyle = '#1b2230'; x.fillRect(2, dmm - 2.6, wmm - 4, 1.0); x.fillStyle = accent; x.fillRect(2, dmm - 2.6, (wmm - 4) * 0.42, 1.0);
    return tex(c);
  }

  for (const c of dossier.top_panel.controls.filter((q) => q.type === 'jog_wheel')) {
    // remove the engine's own platter (it would add a spindle and a round screen)
    for (const o of [...panel.children]) if (Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01) panel.remove(o);
    const g = new THREE.Group(); g.position.set(X(c.x), 0, c.y); panel.add(g);
    const R = c.dia / 2, hTop = c.h; const rV = c.vinyl_dia / 2; const rB = (c.bevel_ring || {}).outer_dia / 2 || 96.15; const rHub = c.hub_dia / 2;
    const hBand = 9.5, hBevel = 12.6, hFelt = 13.2;
    // die-cast platter: satin side wall, dark top band with a small bright chamfer at the edge
    g.add(lathe([[R - 0.6, 0], [R, 0.6], [R, hBand - 1.1]], std({ color: 0x3a3c41, roughness: 0.38, metalness: 0.75 }))); // dark anodised side wall
    g.add(lathe([[R, hBand - 1.1], [R - 0.9, hBand], [R - 1.6, hBand], [R - 1.6, hBand - 0.01]], chrome)); // bright turned top edge
    g.add(lathe([[R - 1.6, hBand], [rB, hBand]], plate)); // profiles run inward on top faces so their normals point up
    // four rows of raised dots, 90 spokes (drawing p6: rows at r 97.4 / 100.3 / 103.6 / 107.0, dots 2.3 / 2.3 / 3.0 / 2.2 mm)
    const rows = [[97.4, 2.3], [100.3, 2.3], [103.6, 3.0], [107.0, 2.2]]; const n = 90; const m4 = new THREE.Matrix4();
    for (const [rr, dd] of rows) { const im = new THREE.InstancedMesh(new THREE.CylinderGeometry(dd / 2 - 0.25, dd / 2 - 0.1, 0.55, 14), alu, n);
      for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2; m4.makeTranslation(rr * Math.cos(a), hBand + 0.27, rr * Math.sin(a)); im.setMatrixAt(i, m4); } g.add(im); }
    // bright bevel ring from the dotted band up to the disc
    g.add(lathe([[rB, hBand], [rB - 0.4, hBand + 0.4], [rV + 0.5, hBevel], [rV - 0.5, hBevel]], chrome));
    // slip ring and acrylic disc
    g.add(lathe([[rHub + 1, hBevel], [rV - 0.2, hBevel], [rV - 0.2, hFelt], [rHub + 1, hFelt]], felt));
    const discTop = new THREE.Mesh(new THREE.RingGeometry(rHub + 0.5, rV, 180, 1), std({ map: discTexture(rV, (c.groove_band_dia || [105.7])[0] / 2, rHub), roughness: 0.5, metalness: 0, envMapIntensity: 0.12 }));
    { const uv = discTop.geometry.attributes.uv, p = discTop.geometry.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / (2 * rV) + 0.5, p.getY(i) / (2 * rV) + 0.5); }
    discTop.rotation.x = -Math.PI / 2; discTop.position.y = hTop; g.add(discTop);
    g.add(lathe([[rV, hFelt], [rV, hTop - 0.5], [rV - 0.5, hTop], [rV - 0.6, hTop]], new THREE.MeshPhysicalMaterial({ color: 0x0b0b0d, roughness: 0.35, clearcoat: 0.3, envMapIntensity: 0.4 })));
    g.add(lathe([[rHub + 0.5, hTop], [rHub + 0.5, hFelt]], new THREE.MeshPhysicalMaterial({ color: 0x0b0b0d, roughness: 0.3 })));
    // fixed hub with the portrait screen
    g.add(lathe([[rHub, hFelt], [rHub, hTop - 0.4], [0, hTop - 0.4]], hubMat));
    const sc = c.screen; const deck = c.section === 'deck_right' ? 2 : 1;
    const scr = new THREE.Mesh(new THREE.PlaneGeometry(sc.w, sc.d), new THREE.MeshBasicMaterial({ map: screenTex(sc.w, sc.d, deck, deck === 1 ? '#ff8a1e' : '#2f8cff'), toneMapped: false }));
    scr.rotation.x = -Math.PI / 2; scr.position.set(sc.x - c.x, hTop - 0.33, sc.y - c.y); g.add(scr);
    // white index mark on the bevel at about half past one (drawing p6)
    const mk = new THREE.Mesh(new THREE.BoxGeometry(2.4, 0.4, 8.5), std({ color: 0xf2f2f4, roughness: 0.5 })); const a = Math.atan2(-64.8, 66.3);
    mk.position.set(92.7 * Math.cos(a), (hBand + hBevel) / 2 + 0.3, 92.7 * Math.sin(a)); mk.rotation.y = -a + Math.PI / 2; mk.rotation.x = 0; g.add(mk);
    shade(g);
  }

  // ---------------- 2. fader-plate lip ----------------
  const lip = dossier.body.front_lip;
  if (lip && lip.polygon_xy_mm) {
    const pts = lip.polygon_xy_mm.map(([x, y]) => [X(x), y]); const sh = new THREE.Shape();
    sh.moveTo(pts[0][0], D - 0.3); pts.forEach(([x, y]) => sh.lineTo(x, y)); sh.lineTo(pts[pts.length - 1][0], D - 0.3); sh.closePath();
    const t = val(lip.thickness_mm, 2.5); const geo = new THREE.ExtrudeGeometry(sh, { depth: t, bevelEnabled: true, bevelThickness: 0.4, bevelSize: 0.4, bevelSegments: 2 });
    geo.rotateX(Math.PI / 2); const plateCol = ((dossier.body.modules || []).find((m) => m.id === 'mixer_fader_plate') || {}).color || '#242528';
    const m = new THREE.Mesh(geo, std({ color: plateCol, roughness: 0.75, metalness: 0.1 })); m.position.y = -0.45; panel.add(shade(m)); // top 0.05 mm under the printed top face
  }

  // ---------------- fader-plate screws (dark heads; the engine's screws are bright nickel) ----------------
  const scrMat = std({ color: 0x0f0f11, roughness: 0.45, metalness: 0.6 });
  for (const p of (dossier.top_panel.panels_and_prints || [])) for (const q of (p.screw_positions || [])) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(1.7, 1.8, 0.5, 20), scrMat); m.position.set(X(q[0]), 0.25, q[1]); panel.add(m);
    const sl = new THREE.Mesh(new THREE.BoxGeometry(1.8, 0.1, 0.35), std({ color: 0x050505, roughness: 0.9 })); sl.position.set(X(q[0]), 0.52, q[1]); panel.add(sl); }

  // ---------------- screens: black glass (the engine's clearcoat lens turns grey under the top lights) ----------------
  const glass = std({ color: 0x030304, roughness: 0.3, metalness: 0, envMapIntensity: 0.08 });
  for (const c of dossier.top_panel.controls.filter((q) => q.type === 'display'))
    for (const o of panel.children) if (Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01)
      o.traverse((m) => { if (m.isMesh && m.material && m.material.isMeshPhysicalMaterial) m.material = glass; });

  // ---------------- rear fill light (the engine's front fill has no rear twin, so the connector face renders near black) ----------------
  const rl = new THREE.DirectionalLight(0xffffff, 1.8); rl.position.set(0, 1200, -5200); group.add(rl);

  // ---------------- 3. end-cap front bumpers ----------------
  const ec = dossier.body.end_caps || {}; const bw = val(ec.bumper_width_mm, 15), proj = val(ec.front_projection_mm, 14.4), inset = 3.9;
  const bm = std({ color: 0x141416, roughness: 0.55, metalness: 0.1 });
  for (const s of [-1, 1]) {
    const depth = proj + 4, hh = TOP - FOOT - 0.8; const b = new THREE.Mesh(roundedBox(bw, hh, depth, 3.5), bm);
    b.position.set(s * (W / 2 - inset - bw / 2), FOOT + 0.4 + hh / 2, D / 2 + proj - depth / 2); group.add(shade(b));
  }
  function roundedBox(w, h, d, r) { // a box whose four vertical edges are rounded (plan view), extruded up
    const sh = new THREE.Shape(); const x0 = -w / 2, x1 = w / 2, z0 = -d / 2, z1 = d / 2;
    sh.moveTo(x0, z0 + r); sh.lineTo(x0, z1 - r); sh.quadraticCurveTo(x0, z1, x0 + r, z1); sh.lineTo(x1 - r, z1); sh.quadraticCurveTo(x1, z1, x1, z1 - r); sh.lineTo(x1, z0 + r); sh.quadraticCurveTo(x1, z0, x1 - r, z0); sh.lineTo(x0 + r, z0); sh.quadraticCurveTo(x0, z0, x0, z0 + r);
    const g2 = new THREE.ExtrudeGeometry(sh, { depth: h - 1.2, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelSegments: 2, curveSegments: 6 });
    g2.rotateX(-Math.PI / 2); g2.translate(0, -(h - 1.2) / 2, 0); return g2;
  }
}

// build.mjs sets window.__EXTEND__ in its entry shim after its imports, but ES imports run first, so main.js has
// already read the (still empty) hook by then. Registering here, while this module is evaluated (before main.js),
// makes the hook take effect. Remove once the engine's shim is fixed.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
