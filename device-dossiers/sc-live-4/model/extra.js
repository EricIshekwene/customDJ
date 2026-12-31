// Shapes the engine does not draw yet for the 4-deck standalone unit. Everything is read from dossier.json.
// - the lower base box (set back at the ends and front, flush at the rear) and the two short centre pads
// - the screen pod: its true side profile (front lip, 19 deg top, rear bevel, sloped upper back, vertical lower back),
//   the pod-key tilt, and the printed legends on the pod top
// - pad light bars, angled ribs round the platter sides, brushed streaks on the deck plates
// - the rear legend strip and vent slots on the base, the cable hook, a centred lever on 3-position switches
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const B = d.body; const meas = B.measured || {}; const C = d.top_panel.controls; const byId = (id) => C.find((c) => c.id === id);
  const bodyHex = (B.engine || {}).body_color || '#19191a'; const bodyMat = K.solid(bodyHex, 0.65, 0.05);
  const val = (v) => (v && typeof v === 'object' && 'v' in v ? v.v : v);
  const rrect = (w, h, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -h / 2; s.moveTo(x0 + r, y0); s.lineTo(x0 + w - r, y0); s.quadraticCurveTo(x0 + w, y0, x0 + w, y0 + r); s.lineTo(x0 + w, y0 + h - r); s.quadraticCurveTo(x0 + w, y0 + h, x0 + w - r, y0 + h); s.lineTo(x0 + r, y0 + h); s.quadraticCurveTo(x0, y0 + h, x0, y0 + h - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  const shadow = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const canvasTex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const findAt = (c) => panel.children.find((o) => Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);

  // ---------- lower base and centre pads ----------
  const bm = meas.base_mm || { z0: 4.5, z1: 24.5, inset_sides: 45, inset_front: 45, inset_rear: 0 };
  { const w = W - 2 * bm.inset_sides, dd = D - bm.inset_front - bm.inset_rear, h = bm.z1 - bm.z0 + 0.5;
    const geo = new THREE.ExtrudeGeometry(rrect(w, dd, 3), { depth: h, bevelEnabled: false, curveSegments: 6 }); geo.rotateX(-Math.PI / 2);
    const m = shadow(new THREE.Mesh(geo, K.solid('#141415', 0.7, 0.05))); m.position.set(0, bm.z0, Z(bm.inset_rear + dd / 2)); group.add(m); }
  const lip = B.mixer_front_lip; // the mixer front drops lower than the deck fronts
  if (lip) { const w = lip.x1 - lip.x0, hh = lip.z1 - lip.z0 + 0.4; const m = shadow(new THREE.Mesh(new THREE.BoxGeometry(w, hh, lip.depth_mm), K.solid((B.engine || {}).face_color || '#161617', 0.8, 0.05)));
    m.position.set(X((lip.x0 + lip.x1) / 2), lip.z0 + hh / 2, D / 2 - (lip.setback_mm || 0) - lip.depth_mm / 2); group.add(m);
    for (const sx of lip.screws_x || []) { const s = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 1.5, 0.4, 16), K.M.black); s.rotation.x = Math.PI / 2; s.position.set(X(sx), lip.screw_z, D / 2 - (lip.setback_mm || 0) + 0.15); group.add(s); } }
  const cp = (B.feet || {}).centre_pads;
  if (cp) for (const f of cp.centres_mm) { const m = new THREE.Mesh(new THREE.CylinderGeometry(cp.diameter_mm / 2, cp.diameter_mm / 2 * 0.94, cp.height_mm + 0.3, 40), K.M.rubber); m.position.set(X(f.x), (cp.height_mm + 0.3) / 2 - 0.3, Z(f.y)); group.add(shadow(m)); }

  // ---------- screen pod ----------
  const scr = byId('screen_pod.touchscreen'); const t = (scr.tilt_deg || 19) * Math.PI / 180; const pod = B.silhouette_top.pod;
  const frontH = val(meas.pod_front_above_top_mm) || 2.0; const rearTop = scr.housing.rear_top_h || 43.1; const tanT = Math.tan(t);
  const hAt = (y) => frontH + (pod.y1 - y) * tanT; // pod top surface height above the top face at plan y
  const yTopRear = pod.y1 - (rearTop - 0.35 - frontH) / tanT; // where the slope meets the rear bevel
  const lowBand = 19.1; // vertical lower back band (rear elevation), screws in it
  const sink = 0.5; // the extrude bevel grows the outline by about this much
  const prof = [[pod.y1, 0], [pod.y1, frontH - sink], [yTopRear, hAt(yTopRear) - sink], [yTopRear - 2.6, rearTop - sink], [pod.y0, lowBand], [pod.y0, 0]];
  { const sh = new THREE.Shape(prof.map(([y, h]) => new THREE.Vector2(y, h))); const bev = 0.8; const pw = pod.x1 - pod.x0;
    const geo = new THREE.ExtrudeGeometry(sh, { depth: pw - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev * 0.6, bevelSegments: 2 });
    geo.rotateY(-Math.PI / 2); // shape x (= plan y) runs along +z after the turn; the extrusion runs along -x
    const m = new THREE.Mesh(geo, K.solid(scr.housing.color || '#141415', 0.55, 0.05)); m.position.set(X(pod.x1) - bev, -0.06, 0); panel.add(shadow(m));
    // screws in the lower back band
    for (const x of [480.1, 399.7, 319.3, 238.9]) { const s = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 0.4, 16), K.M.black); s.rotation.x = Math.PI / 2; s.position.set(X(x), 15.8, pod.y0 - 0.15); panel.add(s); } }
  // hide the engine's own wedge (centred on the glass) and keep its tilted glass
  const scrObj = findAt(scr); if (scrObj) for (const ch of scrObj.children) if (ch.isMesh && ch.geometry && ch.geometry.type === 'ExtrudeGeometry') ch.visible = false;
  // tilt every pod key about its own base so it stands square to the 19 deg surface
  for (const c of C) if (c.surface === 'screen_pod' && c.type !== 'display') { const o = findAt(c); if (o) o.rotation.x = t; }
  // printed pod top: holes under the keys, legends, glass edge (brand marks left blank)
  { const pw = pod.x1 - pod.x0, y0 = yTopRear, y1 = pod.y1, ph = y1 - y0, S = 12; const cv = document.createElement('canvas'); cv.width = Math.round(pw * S); cv.height = Math.round(ph * S);
    const x = cv.getContext('2d'); x.scale(S, S); x.fillStyle = '#0d0d0e'; x.fillRect(0, 0, pw, ph);
    const U = (px) => px - pod.x0, V = (py) => py - y0; const cosT = Math.cos(t);
    const rr = (a, b, c2, e, r) => { x.beginPath(); x.roundRect(U(a), V(b), c2 - a, e - b, r); };
    x.fillStyle = '#070708';
    for (const c of C) if (c.surface === 'screen_pod' && c.type !== 'display') {
      if (c.dia) { const r = (c.ring_outer_dia || c.skirt_dia || c.dia + 1.5) / 2; x.beginPath(); x.ellipse(U(c.x), V(c.y), r, r * cosT, 0, 0, 7); x.fill(); }
      else if (c.w) { const hw = c.w / 2 + 0.6, hd = (c.d / 2 + 0.6) * cosT; rr(c.x - hw, c.y - hd, c.x + hw, c.y + hd, 1.2); x.fill(); } }
    const txt = (s, cx, cy, size, col = '#e8e8ea') => { x.save(); x.translate(U(cx), V(cy)); x.scale(1, cosT); x.fillStyle = col; x.font = `600 ${size}px Helvetica, Arial, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(s, 0, 0); x.restore(); };
    for (const p of d.top_panel.panels_and_prints) if (p.surface === 'screen_pod') { const R = p.rect;
      if (p.kind === 'printed_box') { x.fillStyle = p.color || '#d9d9db'; rr(R[0], R[1], R[2], R[3], 0.4); x.fill(); txt(p.text, (R[0] + R[2]) / 2, (R[1] + R[3]) / 2, 2.0, p.text_color || '#121214'); }
      else if (p.kind === 'printed_text') txt(p.text, (R[0] + R[2]) / 2, (R[1] + R[3]) / 2, 2.0);
      else if (p.kind === 'printed_frame') { x.strokeStyle = p.color || '#2a2a2c'; x.lineWidth = 0.8; rr(R[0], R[1], R[2], R[3], 1.0); x.stroke(); } }
    const L = ph / cosT; const geo = new THREE.PlaneGeometry(pw, L); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: canvasTex(cv), color: 0x8c8c8c, roughness: 0.8 })); m.receiveShadow = true;
    const fr = new THREE.Group(); fr.position.set(X((pod.x0 + pod.x1) / 2), frontH + 0.06, pod.y1); fr.rotation.x = t; m.position.set(0, 0, -L / 2); fr.add(m); panel.add(fr); }

  // ---------- pad light bars ----------
  for (const c of C) if (c.type === 'performance_pad' && c.light_bar) { const lb = c.light_bar;
    const m = new THREE.Mesh(new THREE.BoxGeometry(lb.w, 0.25, lb.d), K.lit(c.photo_color || '#ffffff', 1.5)); m.position.set(X(c.x), (c.h || 3.5) + 0.06, c.y + lb.dy); panel.add(m); }

  // ---------- angled ribs round the platter sides ----------
  for (const c of C) if (c.type === 'jog_wheel' && c.side_grip) { const n = c.side_grip.teeth || 30; const R = c.dia / 2; const h = c.h || 17;
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(3.6, h * 0.72, 3.2), K.solid('#0c0c0d', 0.3, 0.15), n); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion();
    for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2; q.setFromEuler(new THREE.Euler(0.72, -a, 0, 'YXZ')); // lean about the radial axis
      m4.compose(new THREE.Vector3((R - 0.4) * Math.cos(a), h * 0.5, (R - 0.4) * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4); }
    im.position.set(X(c.x), 0, c.y); im.castShadow = true; panel.add(im); }

  // ---------- brushed streaks on the deck plates (drawn into the engine's printed top) ----------
  const top = panel.children.find((o) => o.isMesh && o.material && o.material.map && o.material.map.image && o.material.map.image.getContext && o.geometry.type === 'ShapeGeometry');
  if (top) { const cv = top.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0);
    let seed = 7; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    for (const mo of B.modules) if (/^deck_/.test(mo.id)) { const [a, b, c2, e] = mo.rect;
      for (let yy = b; yy < e; yy += 0.18) { const l = 20 + rnd() * 120; const x0 = a + rnd() * (c2 - a - 10); x.fillStyle = rnd() < 0.5 ? `rgba(255,255,255,${0.012 + rnd() * 0.03})` : `rgba(0,0,0,${0.03 + rnd() * 0.05})`; x.fillRect(x0, yy, Math.min(l, c2 - x0), 0.12); } }
    x.restore(); top.material.map.needsUpdate = true; }

  // ---------- 3-position switches drawn at the centre position ----------
  for (const c of C) if (c.type === 'switch' && c.position === 'centre') { const o = findAt(c); const lever = o && o.children[1]; if (lever) lever.position.z = 0; }

  // ---------- rear: legend strip and vents on the base, cable hook ----------
  const R = d.rear_panel; const strip = (R.prints || []).find((p) => p.kind === 'label_strip');
  { const xr0 = bm.inset_sides, xr1 = W - bm.inset_sides, z0 = bm.z0 + 0.2, z1 = FOOT - 0.2, S = 10; const cv = document.createElement('canvas'); cv.width = Math.round((xr1 - xr0) * S); cv.height = Math.round((z1 - z0) * S);
    const x = cv.getContext('2d'); x.scale(S, S); x.fillStyle = '#141415'; x.fillRect(0, 0, xr1 - xr0, z1 - z0); const U = (u) => u - xr0, Zc = (z) => z1 - z;
    if (strip) for (const g of strip.groups) { const [a, b] = g.x_rear_view; x.fillStyle = '#d9d9db'; x.fillRect(U(a) + 0.3, Zc(strip.z[1]), b - a - 0.6, strip.z[1] - strip.z[0]);
      x.fillStyle = '#121214'; x.font = '600 2.3px Helvetica, Arial, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(g.text, U((a + b) / 2), Zc((strip.z[0] + strip.z[1]) / 2)); }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(xr1 - xr0, z1 - z0), new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.8 }));
    m.rotation.y = Math.PI; m.position.set(W / 2 - (xr0 + xr1) / 2, (z0 + z1) / 2, -D / 2 - 0.07); group.add(m); }
  const vent = (R.prints || []).find((p) => p.kind === 'printed_pattern' && p.rect_xz_rear_view);
  if (vent) { const [a, z0, b, z1] = vent.rect_xz_rear_view; const rows = 4, n = 22; const sw = (b - a) / n - 0.9, sh = (z1 - z0) / rows - 1.0;
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(sw, sh, 0.3), K.M.hole, rows * n); const m4 = new THREE.Matrix4(); let k = 0;
    for (let r = 0; r < rows; r++) for (let i = 0; i < n; i++) { m4.makeTranslation(W / 2 - (a + (i + 0.5) * (b - a) / n), z0 + (r + 0.5) * (z1 - z0) / rows, -D / 2 - 0.1); im.setMatrixAt(k++, m4); } group.add(im); }
  const hook = (R.controls || []).find((c) => c.style === 'cable_hook');
  if (hook) { const m = shadow(new THREE.Mesh(new THREE.BoxGeometry(hook.w, hook.hgt, 6), K.solid('#101011', 0.6))); m.position.set(W / 2 - hook.x_rear_view, hook.z, -D / 2 - 3); group.add(m);
    const lip = shadow(new THREE.Mesh(new THREE.BoxGeometry(hook.w, 2.0, 2.0), K.solid('#101011', 0.6))); lip.position.set(W / 2 - hook.x_rear_view, hook.z + hook.hgt / 2 + 1.0, -D / 2 - 5); group.add(lip); }
}

// The build shim sets window.__EXTEND__ after main.js has already checked it (imports run first), so the hook would
// never be called. Registering here, while this module is evaluated before main.js, makes it run.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
