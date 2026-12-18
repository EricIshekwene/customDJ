// Device-specific shapes for the 2-channel battle mixer (numark-scratch).
// The engine draws the body, top print, knobs, keys, pads, faders, meters and sockets from dossier.json.
// This file adds what the engine has no part for yet, all sized from the dossier:
//  1. black Phillips screws on the top plate (body.top_screws), the front (front_panel.screws) and the rear (rear_panel.screws);
//  2. the effect paddle housings: a raised black frame round a dark well (control.housing) and a dark lever body under the chrome face;
//  3. ball-shaped levers on the slide switches (control.ball);
//  4. the chrome top plate on the channel fader caps (cap.top_plate);
//  5. the lit red ring round the CUE keys (control.ring);
//  6. the perforated vent across the rear (rear_panel.vent) and the headphone icon on the front (front_panel.icons).
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const shade = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const ctrls = d.top_panel.controls;

  // ---------------------------------------------------------------- 1. screws
  const screwMat = (hex) => std({ color: hex || '#0c0c0d', roughness: 0.35, metalness: 0.6 });
  const slotMat = std({ color: '#000000', roughness: 0.9 });
  const screw = (dia, hex) => { // pan head, axis along +y, with a cross recess
    const g = new THREE.Group(); const r = dia / 2;
    const pts = [[0, 0], [r, 0], [r, 0.25], [r * 0.85, 0.6], [r * 0.5, 0.78], [0, 0.8]].map(([a, b]) => new THREE.Vector2(a, b));
    g.add(new THREE.Mesh(new THREE.LatheGeometry(pts, 28), screwMat(hex)));
    for (const rot of [0, Math.PI / 2]) { const s = new THREE.Mesh(new THREE.BoxGeometry(dia * 0.62, 0.3, dia * 0.13), slotMat); s.position.y = 0.72; s.rotation.y = rot; g.add(s); }
    return g;
  };
  const TS = d.body.top_screws || {};
  for (const [x, y] of (TS.positions || [])) { const s = screw(TS.head_dia_mm || 5.6, TS.color); s.position.set(X(x), 0.0, y); s.rotation.y = 0.4; panel.add(shade(s)); }
  const FS = (d.front_panel || {}).screws || {};
  for (const [x, z] of (FS.positions_xz || [])) { const s = screw(FS.head_dia_mm || 5.0, FS.color); s.rotation.x = Math.PI / 2; s.position.set(X(x), z, D / 2 + 0.05); group.add(shade(s)); }
  const RS = (d.rear_panel || {}).screws || {};
  for (const [xrv, z] of (RS.positions_xrv_z || [])) { const s = screw(RS.head_dia_mm || 5.6, RS.color); s.rotation.x = -Math.PI / 2; s.position.set(W / 2 - xrv, z, -D / 2 - 0.05); group.add(shade(s)); }

  // ---------------------------------------------------------------- 2. paddle housings and lever bodies
  for (const c of ctrls) {
    if (c.type !== 'paddle_lever' || !c.housing) continue;
    const Hs = c.housing; const [x0, y0, x1, y1] = Hs.rect; const [i0, j0, i1, j1] = Hs.inner; const fh = Hs.frame_h || 2.5;
    const sh = new THREE.Shape(); sh.moveTo(X(x0), y0); sh.lineTo(X(x1), y0); sh.lineTo(X(x1), y1); sh.lineTo(X(x0), y1); sh.closePath();
    const hole = new THREE.Path(); hole.moveTo(X(i0), j0); hole.lineTo(X(i0), j1); hole.lineTo(X(i1), j1); hole.lineTo(X(i1), j0); hole.closePath(); sh.holes.push(hole);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: fh - 0.5, bevelEnabled: true, bevelThickness: 0.25, bevelSize: 0.25, bevelSegments: 2, curveSegments: 4 });
    geo.rotateX(Math.PI / 2); geo.translate(0, fh - 0.25, 0);
    panel.add(shade(new THREE.Mesh(geo, std({ color: Hs.frame_color || '#141416', roughness: 0.45, metalness: 0.3 }))));
    const well = new THREE.Mesh(new THREE.PlaneGeometry(i1 - i0, j1 - j0), std({ color: Hs.well_color || '#1a1a1c', roughness: 0.9 }));
    well.rotation.x = -Math.PI / 2; well.position.set(X((i0 + i1) / 2), 0.06, (j0 + j1) / 2); panel.add(well);
    // dark lever body under the chrome face, sloping down toward the DJ
    const h = c.h || 12; const body = new THREE.Mesh(new THREE.BoxGeometry(c.w - 0.8, h - 3.0, c.d * 0.85), std({ color: '#151517', roughness: 0.4, metalness: 0.4 }));
    body.position.set(X(c.x), (h - 3.0) / 2, c.y + 0.4); panel.add(shade(body));
  }

  // ---------------------------------------------------------------- 3. ball levers on slide switches
  for (const c of ctrls) {
    if (c.type !== 'switch' || !c.ball) continue;
    const off = (c.position === 1 ? 1 : -1) * (c.d || 8) * 0.25; const a = -(c.rotation_deg || 0) * Math.PI / 180;
    const lx = off * Math.sin(a), lz = off * Math.cos(a); const r = c.ball.dia / 2;
    const b = new THREE.Mesh(new THREE.SphereGeometry(r, 24, 16), std({ color: c.ball.color || '#d6d6d8', roughness: 0.28, metalness: 0.2 }));
    b.position.set(X(c.x) + lx, (c.h || 1.6) + r * 0.35, c.y + lz); panel.add(shade(b));
  }

  // ---------------------------------------------------------------- 4. chrome tops on the channel fader caps
  for (const c of ctrls) {
    const tp = c.cap && c.cap.top_plate; if (!tp) continue;
    const m = new THREE.Mesh(new THREE.BoxGeometry(tp.w, 0.5, tp.d), std({ color: tp.color || '#a9a9ad', roughness: 0.3, metalness: 0.85 }));
    m.position.set(X(c.x), (c.cap.h || c.h) + 0.2, c.y); panel.add(shade(m));
  }

  // ---------------------------------------------------------------- 5. lit rings round the CUE keys
  for (const c of ctrls) {
    if (!c.ring) continue; const ro = c.ring.outer_dia / 2, ri = c.ring.inner_dia / 2;
    const pts = [[ri, 0], [ro, 0], [ro, 1.4], [ri, 1.4]].map(([a, b]) => new THREE.Vector2(a, b));
    const m = new THREE.Mesh(new THREE.LatheGeometry(pts, 40), K.lit(c.ring.color || '#ff4b4e', 1.2)); m.position.set(X(c.x), 0, c.y); panel.add(m);
  }

  // ---------------------------------------------------------------- 6. rear vent and front icon
  const V = (d.rear_panel || {}).vent;
  if (V && V.rows) {
    const pos = [];
    V.rows.forEach((row) => { for (const [a, b] of row.spans_xrv) for (let u = a + (V.hole_dia_mm / 2); u <= b - V.hole_dia_mm / 2 + 0.01; u += V.pitch_x_mm) pos.push([u, row.z]); });
    const im = new THREE.InstancedMesh(new THREE.CircleGeometry(V.hole_dia_mm / 2, 16), std({ color: '#030304', roughness: 1.0 }), pos.length);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, Math.PI, 0)), s1 = new THREE.Vector3(1, 1, 1);
    pos.forEach(([u, z], i) => { m4.compose(new THREE.Vector3(W / 2 - u, z, -D / 2 - 0.12), q, s1); im.setMatrixAt(i, m4); });
    group.add(im);
  }
  for (const ic of ((d.front_panel || {}).icons || [])) {
    const S = 64, cv = document.createElement('canvas'); cv.width = cv.height = S; const x = cv.getContext('2d');
    x.strokeStyle = x.fillStyle = '#e6e6e8'; x.lineWidth = S * 0.09; x.beginPath(); x.arc(S / 2, S * 0.52, S * 0.33, Math.PI, 0); x.stroke();
    x.fillRect(S * 0.12, S * 0.5, S * 0.17, S * 0.3); x.fillRect(S * 0.71, S * 0.5, S * 0.17, S * 0.3);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
    const p = new THREE.Mesh(new THREE.PlaneGeometry(ic.size_mm, ic.size_mm), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 0.8 }));
    p.position.set(X(ic.x), ic.z, D / 2 + 0.1); group.add(p);
  }
}
