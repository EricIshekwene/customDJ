// Device-specific geometry the shared engine cannot draw yet (see REPORT.md, "3D model"):
//  1. the two U-shaped front bumper handles (round bar, 17 mm proud of the front face);
//  2. black Phillips screws on the top plate, the effects plate, the front face and the end panels (engine screws are nickel);
//  3. the raised black housings with chamfered wells around the two effects paddles;
//  4. the glossy black glass panel around the touchscreen (engine lens is matte) and a PORTRAIT screen picture with two
//     vertical waveforms (engine screens are landscape);
//  5. three pressed grooves front and rear on each steel end panel;
//  6. the double steel top plate edge (two 1.4 mm sheets) and the darker lower fader plate edge.
// All sizes come from dossier.json (top_panel.screw_positions, panels_and_prints effects_plate, controls paddle/display,
// front_panel.handles, left_panel prints).
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);
  const shade = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (c) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const T = dossier.top_panel; const ctrl = (id) => T.controls.find((c) => c.id === id);
  const barMat = std({ color: 0x141517, roughness: 0.55, metalness: 0.35 });
  const blackGloss = new THREE.MeshPhysicalMaterial({ color: 0x030304, roughness: 0.22, metalness: 0.0, specularIntensity: 0.18, envMapIntensity: 0.12 });
  const housingMat = std({ color: 0x0f1011, roughness: 0.35, metalness: 0.2 });
  const wellMat = std({ color: 0x050506, roughness: 0.9, side: THREE.DoubleSide });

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
  const topScrews = [...val(T.screw_positions, [])]; for (const p of T.panels_and_prints) for (const s of (p.screw_positions || [])) topScrews.push(s);
  for (const [x, y] of topScrews) { const s = screw(); s.position.set(X(x), 0.02, y); panel.add(shade(s)); }
  for (const [x, z] of [[28.99, 45.7], [124.9, 22.0], [218.4, 46.0]]) { const s = screw(4.6); s.rotation.x = Math.PI / 2; s.position.set(X(x), z, D / 2 + 0.05); group.add(shade(s)); }
  for (const sx of [-1, 1]) { const s = screw(4.6); s.rotation.z = -sx * Math.PI / 2; s.position.set(sx * (W / 2 + 0.05), 79.0, Z(401.6)); group.add(shade(s)); }

  // ---------------- 3. paddle housings ----------------
  for (const id of ['deck1.fx_paddle', 'deck2.fx_paddle']) {
    const c = ctrl(id); if (!c) continue; const hs = c.housing || {}; const hw = hs.w || 33.1, hd = hs.d || 33.1, raise = 2.5; const [fw, fd] = hs.well_floor || [23.1, 25.4];
    const ring = new THREE.Shape(); const R = 2.2; const rr = (s, w, d, r) => { s.moveTo(-w / 2 + r, -d / 2); s.lineTo(w / 2 - r, -d / 2); s.quadraticCurveTo(w / 2, -d / 2, w / 2, -d / 2 + r); s.lineTo(w / 2, d / 2 - r); s.quadraticCurveTo(w / 2, d / 2, w / 2 - r, d / 2); s.lineTo(-w / 2 + r, d / 2); s.quadraticCurveTo(-w / 2, d / 2, -w / 2, d / 2 - r); s.lineTo(-w / 2, -d / 2 + r); s.quadraticCurveTo(-w / 2, -d / 2, -w / 2 + r, -d / 2); };
    rr(ring, hw, hd, R); const hole = new THREE.Path(); rr(hole, fw + 4.0, fd + 4.0, 1.6); ring.holes.push(hole);
    const geo = new THREE.ExtrudeGeometry(ring, { depth: raise - 0.6, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelSegments: 2 }); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, housingMat); m.position.set(X(c.x), 0.0, c.y); panel.add(shade(m));
    // chamfer: a sloped dark band from the housing top down to the well floor
    const ch = new THREE.Mesh(new THREE.CylinderGeometry(Math.SQRT1_2 * (fw + 4.0), Math.SQRT1_2 * fw, raise, 4, 1, true), wellMat); ch.rotation.y = Math.PI / 4; ch.scale.set(1, 1, (fd + 2) / (fw + 2)); ch.position.set(X(c.x), raise / 2, c.y); panel.add(ch);
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(fw, fd), wellMat); fl.rotation.x = -Math.PI / 2; fl.position.set(X(c.x), 0.06, c.y); panel.add(fl);
    // lit bar above and dot below the paddle
    const lit = K.lit ? K.lit(c.light || '#59f86c', 1.2) : std({ color: 0x59f86c, emissive: 0x59f86c });
    const bar = new THREE.Mesh(new THREE.BoxGeometry(4.0, 0.3, 1.0), lit); bar.position.set(X(c.x), raise + 0.1, 160.9); panel.add(bar);
    const dot = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.9, 0.3, 16), lit); dot.position.set(X(c.x), raise + 0.1, 187.6); panel.add(dot);
  }

  // ---------------- 4. screen glass and a portrait screen picture ----------------
  const scr = ctrl('screen');
  if (scr) {
    const [x0, y0, x1, y1] = scr.housing.rect; const gw = x1 - x0, gd = y1 - y0;
    const glass = new THREE.Mesh(new THREE.BoxGeometry(gw, 1.0, gd), blackGloss); glass.position.set(X((x0 + x1) / 2), 0.5, (y0 + y1) / 2); panel.add(shade(glass));
    // hide the engine's display parts (lens box and landscape picture)
    panel.traverse((o) => { if (o.isMesh && o !== glass && o.parent && Math.abs(o.parent.position.x - X(scr.x)) < 0.01 && Math.abs(o.parent.position.z - scr.y) < 0.01) o.visible = false; });
    // legends printed on the glass and the two keys that stand on it (lifted by the glass thickness)
    const gS = 12, gc = canvas(Math.round(gw * gS), Math.round(gd * gS)); const gx = gc.getContext('2d'); gx.scale(gS, gS);
    gx.fillStyle = '#e9eaec'; gx.font = '700 2.1px "Helvetica Neue", Arial, sans-serif'; gx.textAlign = 'center'; gx.textBaseline = 'middle';
    for (const k of ['centre.view_menu', 'centre.tap_effects']) { const kc = ctrl(k); if (!kc) continue;
      if (kc.label) gx.fillText(kc.label, kc.x - x0, kc.y - y0 - kc.d / 2 - 2.0); if (kc.sublabel) gx.fillText(kc.sublabel, kc.x - x0, kc.y - y0 + kc.d / 2 + 2.0);
      panel.children.forEach((o) => { if (Math.abs(o.position.x - X(kc.x)) < 0.01 && Math.abs(o.position.z - kc.y) < 0.01) o.position.y = 1.0; }); }
    const gl = new THREE.Mesh(new THREE.PlaneGeometry(gw, gd), new THREE.MeshStandardMaterial({ map: tex(gc), transparent: true, roughness: 0.4 })); gl.rotation.x = -Math.PI / 2; gl.position.set(X((x0 + x1) / 2), 1.02, (y0 + y1) / 2); panel.add(gl);
    const S = 10, s = scr.screen; const c = canvas(Math.round(s.w * S), Math.round(s.d * S)); const x = c.getContext('2d'); x.scale(S, S);
    x.fillStyle = '#04060a'; x.fillRect(0, 0, s.w, s.d);
    const txt = (t, cx, cy, size, col, align = 'center') => { x.fillStyle = col; x.font = `700 ${size}px "Helvetica Neue", Arial, sans-serif`; x.textAlign = align; x.textBaseline = 'middle'; x.fillText(t, cx, cy); };
    txt('10A', 4.5, 3.0, 2.6, '#3ec7ff'); txt('10A', s.w - 4.5, 3.0, 2.6, '#3ec7ff'); txt('1:53', s.w * 0.33, 3.0, 3.0, '#f2f4f8'); txt('4:02', s.w * 0.67, 3.0, 3.0, '#f2f4f8');
    const wave = (cx, w, ya, yb, seed, cols) => { let v = seed; for (let y = ya; y < yb; y += 0.5) { v = (v * 9301 + 49297) % 233280; const a = 0.2 + 0.8 * (v / 233280) * (0.55 + 0.45 * Math.sin(y * 0.3 + seed));
      x.fillStyle = cols[Math.floor((v / 233280) * cols.length)]; x.fillRect(cx - w * a / 2, y, w * a, 0.38); } };
    wave(s.w * 0.33, 15, 9, s.d - 9, 11, ['#b6f23a', '#f0e43a', '#ff8a2a', '#ff4d6d', '#c86bff']); wave(s.w * 0.67, 15, 9, s.d - 9, 37, ['#ff5a2a', '#ff2a4a', '#ff9a2a', '#ffd23a']);
    wave(5, 3.5, 9, s.d - 9, 5, ['#6bff6b', '#ffd23a']); wave(s.w - 5, 3.5, 9, s.d - 9, 9, ['#ff4d4d', '#ffd23a']);
    x.fillStyle = '#ffffff'; x.fillRect(8, s.d * 0.5, s.w - 16, 0.25);
    x.fillStyle = '#1e66ff'; x.fillRect(1.5, s.d - 6.2, 8, 4.4); txt('SYNC', 5.5, s.d - 4.0, 2.0, '#ffffff'); txt('SYNC', s.w - 5.5, s.d - 4.0, 2.0, '#ffffff');
    txt('126.0', s.w * 0.36, s.d - 4.0, 3.0, '#f2f4f8'); txt('126.0', s.w * 0.64, s.d - 4.0, 3.0, '#f2f4f8');
    const pic = new THREE.Mesh(new THREE.PlaneGeometry(s.w, s.d), new THREE.MeshBasicMaterial({ map: tex(c), toneMapped: false })); pic.rotation.x = -Math.PI / 2; pic.position.set(X(s.x), 1.03, s.y); panel.add(pic);
  }

  // ---------------- 5. pressed grooves on the end panels ----------------
  const grooveMat = std({ color: 0x0a0a0b, roughness: 0.7 }); const hiMat = std({ color: 0x2c2d31, roughness: 0.5 });
  for (const pnl of [dossier.left_panel, dossier.right_panel]) for (const p of (pnl.prints || [])) if (p.kind === 'printed_lines' && p.z_list) {
    const sx = pnl === dossier.left_panel ? -1 : 1; const [ya, yb] = p.y;
    for (const zz of p.z_list) { const g = new THREE.Mesh(new THREE.BoxGeometry(0.5, 1.2, yb - ya), grooveMat); g.position.set(sx * (W / 2 + 0.06), zz, Z((ya + yb) / 2)); group.add(g);
      const h = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.5, yb - ya), hiMat); h.position.set(sx * (W / 2 + 0.07), zz - 0.9, Z((ya + yb) / 2)); group.add(h); }
  }

  // ---------------- 6. double top plate edge ----------------
  const tp = val(dossier.body.measured.top_plate_mm, 2.8); const lineMat = std({ color: 0x0b0b0c, roughness: 0.8 });
  for (const [w, d, px, pz] of [[W + 0.1, 0.35, 0, -D / 2], [W + 0.1, 0.35, 0, D / 2], [0.35, D + 0.1, -W / 2, 0], [0.35, D + 0.1, W / 2, 0]]) {
    const l = new THREE.Mesh(new THREE.BoxGeometry(w, 0.3, d), lineMat); l.position.set(px, TOP - tp / 2, pz); group.add(l); }
}
