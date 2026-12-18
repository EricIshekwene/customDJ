// Shapes the engine does not draw yet for the 2-deck standalone unit with speakers. Everything is read from dossier.json.
// Adapted from the 4-deck sibling (sc-live-4/model/extra.js); the pod here is a tilted slab, not a wedge.
// - the lower base box (set back at the ends and front, flush at the rear), the block under the mixer that comes forward, the centre pads
// - the screen pod: a 25 mm slab tilted toward the DJ, square rear face, underside parallel to the top, screws under the overhang;
//   the pod-key tilt and the printed legends on the pod top
// - pad light bars, angled fins round the platter sides, printed platter centres, brushed streaks on the deck plates
// - the rear legend strip and vent slots, the cable hook, a centred lever on 3-position switches
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const B = d.body; const meas = B.measured || {}; const C = d.top_panel.controls; const byId = (id) => C.find((c) => c.id === id);
  const val = (v) => (v && typeof v === 'object' && 'v' in v ? v.v : v);
  const rrect = (w, h, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -h / 2; s.moveTo(x0 + r, y0); s.lineTo(x0 + w - r, y0); s.quadraticCurveTo(x0 + w, y0, x0 + w, y0 + r); s.lineTo(x0 + w, y0 + h - r); s.quadraticCurveTo(x0 + w, y0 + h, x0 + w - r, y0 + h); s.lineTo(x0 + r, y0 + h); s.quadraticCurveTo(x0, y0 + h, x0, y0 + h - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  const shadow = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const canvasTex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const findAt = (c) => panel.children.find((o) => Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);
  const baseMat = K.solid('#141415', 0.7, 0.05);

  // ---------- lower base, the block under the mixer, centre pads ----------
  const bm = meas.base_mm || { z0: 4.4, z1: 22.3, inset_sides: 47, inset_front: 44, inset_rear: 0 };
  { const w = W - 2 * bm.inset_sides, dd = D - bm.inset_front - bm.inset_rear, h = bm.z1 - bm.z0 + 0.5;
    const geo = new THREE.ExtrudeGeometry(rrect(w, dd, 3), { depth: h, bevelEnabled: false, curveSegments: 6 }); geo.rotateX(-Math.PI / 2);
    const m = shadow(new THREE.Mesh(geo, baseMat)); m.position.set(0, bm.z0, Z(bm.inset_rear + dd / 2)); group.add(m); }
  const lip = B.mixer_front_lip;
  if (lip) { const w = lip.x1 - lip.x0, hh = lip.z1 - lip.z0 + 0.4, ch = lip.chamfer_mm || 0; // front view outline with cut lower corners, extruded toward the rear
    const sh = new THREE.Shape([new THREE.Vector2(-w / 2 + ch, 0), new THREE.Vector2(w / 2 - ch, 0), new THREE.Vector2(w / 2, ch), new THREE.Vector2(w / 2, hh), new THREE.Vector2(-w / 2, hh), new THREE.Vector2(-w / 2, ch)]);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: lip.depth_mm, bevelEnabled: false }); // extrudes along +z (toward the DJ)
    const m = shadow(new THREE.Mesh(geo, K.solid((B.engine || {}).face_color || '#161617', 0.8, 0.05)));
    m.position.set(X((lip.x0 + lip.x1) / 2), lip.z0, D / 2 - (lip.setback_mm || 0) - lip.depth_mm); group.add(m);
    for (const sx of lip.screws_x || []) { const s = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 0.4, 16), K.M.black); s.rotation.x = Math.PI / 2; s.position.set(X(sx), lip.screw_z, D / 2 - (lip.setback_mm || 0) + 0.15); group.add(s); } }
  const cp = (B.feet || {}).centre_pads;
  if (cp) for (const f of cp.centres_mm) { const m = new THREE.Mesh(new THREE.CylinderGeometry(cp.diameter_mm / 2, cp.diameter_mm / 2 * 0.94, cp.height_mm + 0.3, 40), K.M.rubber); m.position.set(X(f.x), (cp.height_mm + 0.3) / 2 - 0.3, Z(f.y)); group.add(shadow(m)); }

  // ---------- screen pod: a tilted slab ----------
  const scr = byId('screen_pod.touchscreen'); const t = (scr.tilt_deg || 19.7) * Math.PI / 180; const tanT = Math.tan(t); const pod = B.silhouette_top.pod; const hs = scr.housing;
  const frontH = val(meas.pod_front_above_top_mm) || 1.0; const hAt = (y) => frontH + (pod.y1 - y) * tanT; // pod top height above the top face at plan y
  const yRT = hs.rear_top_y ?? -48.4; const hRT = hAt(yRT); const yR = pod.y0; const thick = (meas.pod_profile_yz || {}).thickness_mm || 25.5;
  const hRB = hRT - thick * Math.cos(t); // rear bottom edge (the rear face is square to the top)
  const yUnder0 = yR + hRB / tanT;          // where the underside (parallel to the top) comes down to the top-face level
  const sink = 0.45, rnd = 2.2;
  const prof = [[pod.y1, -0.5], [pod.y1, frontH - sink], [yRT + rnd, hAt(yRT + rnd) - sink], [yRT + 0.2, hRT - 1.0], [yRT - rnd * Math.sin(t) * 0.6, hRT - rnd * 1.1],
    [yR + 0.4, hRB + 0.6], [yR + 1.6, hRB - 0.3], [Math.min(-0.2, yUnder0), -0.2], [0, -0.5]];
  { const sh = new THREE.Shape(prof.map(([y, h]) => new THREE.Vector2(y, h))); const bev = 0.8; const pw = pod.x1 - pod.x0;
    const geo = new THREE.ExtrudeGeometry(sh, { depth: pw - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev * 0.6, bevelSegments: 2 });
    geo.rotateY(-Math.PI / 2); // shape x (= plan y) runs along +z after the turn; the extrusion runs along -x
    const m = new THREE.Mesh(geo, K.solid(hs.color || '#141415', 0.55, 0.05)); m.position.set(X(pod.x1) - bev, -0.06, 0); panel.add(shadow(m));
    const sc = (d.rear_panel.screen_pod_rear || {}).screws || {}; const hU = (y) => hRB - (y - yR) * tanT; // underside height at plan y
    for (const x of sc.x || []) { const s = new THREE.Mesh(new THREE.CylinderGeometry(1.7, 1.7, 0.4, 16), K.M.black); s.rotation.x = -t; s.position.set(X(x), hU(sc.y ?? -44) - 0.25, sc.y ?? -44); panel.add(s); } }
  // hide the engine's own wedge (centred on the glass) and keep its tilted glass
  const scrObj = findAt(scr); if (scrObj) for (const ch of scrObj.children) if (ch.isMesh && ch.geometry && ch.geometry.type === 'ExtrudeGeometry') ch.visible = false;
  // tilt every pod key about its own base so it stands square to the sloped surface
  for (const c of C) if (c.surface === 'screen_pod' && c.type !== 'display') { const o = findAt(c); if (o) o.rotation.x = t; }
  // printed pod top: openings under the keys, legends, glass edge (brand marks left blank)
  { const pw = pod.x1 - pod.x0, y0 = yRT + 0.6, y1 = pod.y1, ph = y1 - y0, S = 12; const cv = document.createElement('canvas'); cv.width = Math.round(pw * S); cv.height = Math.round(ph * S);
    const x = cv.getContext('2d'); x.scale(S, S); x.fillStyle = '#0e0e0f'; x.fillRect(0, 0, pw, ph);
    const U = (px) => px - pod.x0, V = (py) => py - y0; const cosT = Math.cos(t);
    const rr = (a, b, c2, e, r) => { x.beginPath(); x.roundRect(U(a), V(b), c2 - a, e - b, r); };
    x.fillStyle = '#060607';
    for (const c of C) if (c.surface === 'screen_pod' && c.type !== 'display') {
      if (c.dia) { const r = (c.ring_outer_dia || c.skirt_dia || c.dia + 1.5) / 2; x.beginPath(); x.ellipse(U(c.x), V(c.y), r, r * cosT, 0, 0, 7); x.fill(); }
      else if (c.w) { const hw = c.w / 2 + 0.6, hd = (c.d / 2 + 0.6) * cosT; rr(c.x - hw, c.y - hd, c.x + hw, c.y + hd, 1.2); x.fill(); } }
    const txt = (s, cx, cy, size, col = '#e8e8ea') => { x.save(); x.translate(U(cx), V(cy)); x.scale(1, cosT); x.fillStyle = col; x.font = `600 ${size}px Helvetica, Arial, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(s, 0, 0); x.restore(); };
    for (const p of d.top_panel.panels_and_prints) if (p.surface === 'screen_pod') { const R = p.rect;
      if (p.kind === 'printed_box') { x.fillStyle = p.color || '#d9d9db'; rr(R[0], R[1], R[2], R[3], 0.4); x.fill(); txt(p.text, (R[0] + R[2]) / 2, (R[1] + R[3]) / 2, 2.0, p.text_color || '#121214'); }
      else if (p.kind === 'printed_text') txt(p.text, (R[0] + R[2]) / 2, (R[1] + R[3]) / 2, 2.0);
      else if (p.kind === 'printed_frame' && p.round) { x.strokeStyle = '#2e2e31'; x.lineWidth = 0.7; x.beginPath(); x.ellipse(U((R[0] + R[2]) / 2), V((R[1] + R[3]) / 2), (R[2] - R[0]) / 2, (R[3] - R[1]) / 2, 0, 0, 7); x.stroke(); }
      else if (p.kind === 'printed_frame') { x.strokeStyle = p.color || '#2a2a2c'; x.lineWidth = 0.8; rr(R[0], R[1], R[2], R[3], 1.0); x.stroke(); } }
    const L = ph / cosT; const geo = new THREE.PlaneGeometry(pw, L); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: canvasTex(cv), color: 0x8c8c8c, roughness: 0.75 })); m.receiveShadow = true;
    const fr = new THREE.Group(); fr.position.set(X((pod.x0 + pod.x1) / 2), frontH + 0.06, pod.y1); fr.rotation.x = t; m.position.set(0, 0, -L / 2); fr.add(m); panel.add(fr); }

  // ---------- speaker grilles: a darker perforated sheet over the printed area (the shared top material is too light for them) ----------
  for (const p of d.top_panel.panels_and_prints) if (p.kind === 'printed_pattern' && p.section === 'body' && p.rect) { const [a, b, c2, e] = p.rect, gw = c2 - a, gd = e - b, S = 8;
    const cv = document.createElement('canvas'); cv.width = Math.round(gw * S); cv.height = Math.round(gd * S); const x = cv.getContext('2d'); x.scale(S, S);
    x.fillStyle = '#121213'; x.fillRect(0, 0, gw, gd); const st = p.step_mm || 1.7, r = (p.dot_mm || 1.0) / 2;
    for (let yy = st / 2, row = 0; yy < gd; yy += st * 0.866, row++) for (let xx = st / 2 + (row % 2 ? st / 2 : 0); xx < gw; xx += st) { x.fillStyle = '#000000'; x.beginPath(); x.arc(xx, yy, r, 0, 7); x.fill(); }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(gw, gd), new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.92, metalness: 0.1, color: 0x9a9a9a }));
    m.rotation.x = -Math.PI / 2; m.position.set(X((a + c2) / 2), 0.06, (b + e) / 2); m.receiveShadow = true; panel.add(m); }

  // ---------- pad light bars ----------
  for (const c of C) if (c.type === 'performance_pad' && c.light_bar) { const lb = c.light_bar;
    const m = new THREE.Mesh(new THREE.BoxGeometry(lb.w, 0.25, lb.d), K.lit(c.photo_color || '#ffffff', 1.5)); m.position.set(X(c.x), (c.h || 3.5) + 0.06, c.y + lb.dy); panel.add(m); }

  // ---------- platters: angled fins round the side, printed centre graphics ----------
  for (const c of C) if (c.type === 'jog_wheel') { const R = c.dia / 2; const h = c.h || 17;
    if (c.side_grip) { const n = c.side_grip.teeth || 32;
      const im = new THREE.InstancedMesh(new THREE.BoxGeometry(3.4, h * 0.72, 3.0), K.solid('#0c0c0d', 0.3, 0.15), n); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion();
      for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2; q.setFromEuler(new THREE.Euler(0.72, -a, 0, 'YXZ'));
        m4.compose(new THREE.Vector3((R - 0.4) * Math.cos(a), h * 0.5, (R - 0.4) * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4); }
      im.position.set(X(c.x), 0, c.y); im.castShadow = true; panel.add(im); }
    const g = c.centre_graphics; if (g) { const y = h + 0.07; const grp = new THREE.Group(); grp.position.set(X(c.x), 0, c.y);
      const ring = (r0, r1, mat, yy = y) => { const m = new THREE.Mesh(new THREE.RingGeometry(r0, r1, 128), mat); m.rotation.x = -Math.PI / 2; m.position.y = yy; grp.add(m); };
      ring(g.ring_dia / 2 - g.ring_line_mm / 2, g.ring_dia / 2 + g.ring_line_mm / 2, K.solid(g.ring_color || '#9b9ea4', 0.35, 0.6));
      if (g.inner_circle_dia) ring(g.inner_circle_dia / 2 - 0.5, g.inner_circle_dia / 2 - 0.15, K.solid('#6e7075', 0.4, 0.3));
      const sg = g.segments; if (sg) { const n = sg.count || 48, ri = sg.inner_dia / 2, ro = sg.outer_dia / 2, bw = 2 * Math.PI * ri / n * 0.55;
        const im = new THREE.InstancedMesh(new THREE.BoxGeometry(bw, 0.12, ro - ri), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.5 }), n); const m4 = new THREE.Matrix4();
        const c0 = new THREE.Color(sg.color || '#c9cbd0'), c1 = new THREE.Color(sg.fade_to || sg.color || '#5d5f63');
        for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 - Math.PI * 0.75; m4.makeRotationY(-a + Math.PI / 2); m4.setPosition((ri + ro) / 2 * Math.cos(a), y + 0.02, (ri + ro) / 2 * Math.sin(a)); im.setMatrixAt(i, m4);
          const f = Math.abs(((i / n) + 0.5) % 1 - 0.5) * 2; im.setColorAt(i, c0.clone().lerp(c1, f)); }
        grp.add(im); }
      panel.add(grp); } }

  // ---------- brushed streaks on the deck plates (drawn into the engine's printed top) ----------
  const top = panel.children.find((o) => o.isMesh && o.material && o.material.map && o.material.map.image && o.material.map.image.getContext && o.geometry.type === 'ShapeGeometry');
  if (top) { const cv = top.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0);
    let seed = 7; const rnd2 = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    for (const mo of B.modules) if (/^deck_/.test(mo.id)) { const [a, b, c2, e] = mo.rect;
      for (let yy = b; yy < e; yy += 0.18) { const l = 20 + rnd2() * 120; const x0 = a + rnd2() * (c2 - a - 10); x.fillStyle = rnd2() < 0.5 ? `rgba(255,255,255,${0.012 + rnd2() * 0.03})` : `rgba(0,0,0,${0.03 + rnd2() * 0.05})`; x.fillRect(x0, yy, Math.min(l, c2 - x0), 0.12); } }
    x.restore(); top.material.map.needsUpdate = true; }

  // ---------- 3-position switches drawn at the centre position ----------
  for (const c of C) if (c.type === 'switch' && c.position === 'centre') { const o = findAt(c); const lever = o && o.children[1]; if (lever) lever.position.z = 0; }

  // ---------- rear: legend strip and vents, cable hook ----------
  const R = d.rear_panel; const strip = (R.prints || []).find((p) => p.kind === 'label_strip');
  { const xr0 = bm.inset_sides, xr1 = W - bm.inset_sides, z0 = bm.z0 + 0.2, z1 = FOOT - 0.2, S = 10; const cv = document.createElement('canvas'); cv.width = Math.round((xr1 - xr0) * S); cv.height = Math.round((z1 - z0) * S);
    const x = cv.getContext('2d'); x.scale(S, S); x.fillStyle = '#141415'; x.fillRect(0, 0, xr1 - xr0, z1 - z0); const U = (u) => u - xr0, Zc = (z) => z1 - z;
    if (strip) for (const g of strip.groups) { const [a, b] = g.x_rear_view; if (!g.plain) { x.fillStyle = '#d9d9db'; x.fillRect(U(a) + 0.3, Zc(strip.z[1]), b - a - 0.6, strip.z[1] - strip.z[0]); }
      x.fillStyle = g.plain ? '#d9d9db' : '#121214'; x.font = `600 ${g.plain ? 1.6 : 2.2}px Helvetica, Arial, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(g.text, U((a + b) / 2), Zc((strip.z[0] + strip.z[1]) / 2)); }
    const sep = (R.prints || []).find((p) => p.kind === 'printed_lines' && Array.isArray(p.x_rear_view));
    if (sep) { x.fillStyle = '#55565a'; for (const u of sep.x_rear_view) x.fillRect(U(u) - 0.15, Zc(Math.min(sep.z[1], z1)), 0.3, Math.min(sep.z[1], z1) - sep.z[0]); }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(xr1 - xr0, z1 - z0), new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.8 }));
    m.rotation.y = Math.PI; m.position.set(W / 2 - (xr0 + xr1) / 2, (z0 + z1) / 2, -D / 2 - 0.07); group.add(m); }
  const vent = (R.prints || []).find((p) => p.kind === 'printed_pattern' && p.rect_xz_rear_view);
  if (vent) { const [a, z0, b, z1] = vent.rect_xz_rear_view; const rows = vent.rows || 3, n = 20; const sw = (b - a) / n - 0.9, sh = (z1 - z0) / rows - 1.2;
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(sw, sh, 0.3), K.M.hole, rows * n); const m4 = new THREE.Matrix4(); let k = 0;
    for (let r = 0; r < rows; r++) for (let i = 0; i < n; i++) { m4.makeTranslation(W / 2 - (a + (i + 0.5) * (b - a) / n), z0 + (r + 0.5) * (z1 - z0) / rows, -D / 2 - 0.1); im.setMatrixAt(k++, m4); } group.add(im); }
  const hook = (R.controls || []).find((c) => c.style === 'cable_hook');
  if (hook) { const m = shadow(new THREE.Mesh(new THREE.BoxGeometry(hook.w, hook.hgt, 5), K.solid('#101011', 0.6))); m.position.set(W / 2 - hook.x_rear_view, hook.z, -D / 2 - 2.5); group.add(m);
    const lip = shadow(new THREE.Mesh(new THREE.BoxGeometry(hook.w, 2.0, 2.0), K.solid('#101011', 0.6))); lip.position.set(W / 2 - hook.x_rear_view, hook.z + hook.hgt / 2 + 0.6, -D / 2 - 5.5); group.add(lip);
    const sc = new THREE.Mesh(new THREE.CylinderGeometry(1.4, 1.4, 0.4, 16), K.M.nickel); sc.rotation.x = Math.PI / 2; sc.position.set(W / 2 - hook.x_rear_view, hook.z - 1.0, -D / 2 - 5.1); group.add(sc); }
}
