// Shapes the engine does not draw yet for the standalone media player. Everything is read from dossier.json.
// - the tilted screen panel: the display pivot on the glass front edge, the key tilt, and the printed panel top
// - the printed deck cut to the deck only (the engine prints the full plan at deck height, which would float under the lid)
// - the base box with its recessed front chin, the rear I/O block under the lid, the set-back faces for the sockets
// - the two-part feet, the platter fins, pad light bars, brushed streaks, screws and the light strip under the slab
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP }) {
  const B = d.body; const meas = B.measured || {}; const C = d.top_panel.controls; const byId = (id) => C.find((c) => c.id === id);
  const shadow = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const canvasTex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const findAt = (c) => panel.children.find((o) => Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);
  const mat = (hex, r = 0.6, m = 0.05) => K.solid(hex, r, m);
  const sp = meas.screen_panel_surface; const TAN = -sp.slope; const zp = (y) => sp.z_at_y0 - TAN * y; const t = Math.atan(TAN); const cosT = Math.cos(t);
  let seed = 11; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  const brush = (x, a, b, c2, e, step = 0.2) => { for (let yy = b; yy < e; yy += step) { const l = 15 + rnd() * 90; const x0 = a + rnd() * (c2 - a - 8);
    x.fillStyle = rnd() < 0.5 ? `rgba(255,255,255,${0.012 + rnd() * 0.03})` : `rgba(0,0,0,${0.03 + rnd() * 0.05})`; x.fillRect(x0, yy, Math.min(l, c2 - x0), 0.12); } };
  const font = (x, size, weight = 600) => { x.font = `${weight} ${size}px Helvetica, Arial, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; };
  const screw = (r = 1.5) => { const g = new THREE.Group(); const h = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.5, 20), mat('#0c0c0d', 0.45, 0.4));
    const s = new THREE.Mesh(new THREE.BoxGeometry(r * 1.1, 0.55, r * 0.35), K.M.hole); s.position.y = 0.05; g.add(h, s); return g; };

  // ---------- 1. display: pivot on the glass front edge, engine wedge hidden ----------
  const scr = byId('screen_panel.touchscreen'); const so = findAt(scr);
  if (so) for (const ch of so.children) { if (ch.isMesh && ch.geometry && ch.geometry.type === 'ExtrudeGeometry') ch.visible = false;
    else if (ch.isGroup && Math.abs(ch.rotation.x) > 1e-4) ch.position.z = scr.glass_plan.y1 - scr.y; }

  // ---------- 2. screen-panel keys stand square to the slope ----------
  for (const c of C) if (c.surface === 'screen_panel' && c.type !== 'display') { const o = findAt(c); if (o) o.rotation.x = t; }

  // ---------- 3. printed screen-panel top (plan coordinates stretched along the slope) ----------
  { const y0 = 2.5, y1 = scr.glass_plan.y1, ph = y1 - y0, S = 10; const cv = document.createElement('canvas'); cv.width = Math.round(W * S); cv.height = Math.round(ph * S);
    const x = cv.getContext('2d'); x.scale(S, S); x.fillStyle = (B.modules.find((m) => m.id === 'screen_panel') || {}).color || '#1d2024'; x.fillRect(0, 0, W, ph);
    const V = (py) => py - y0; brush(x, 0, 0, W, ph, 0.22);
    const rr = (a, b, c2, e, r) => { x.beginPath(); x.roundRect(a, V(b), c2 - a, e - b, r); };
    x.fillStyle = '#08090a';
    for (const c of C) if (c.surface === 'screen_panel' && c.type !== 'display') {
      const r = (c.ring_outer_dia || c.hole_dia || c.ring_dia || c.dia || 0) / 2 + 0.4;
      if (c.dia) { x.beginPath(); x.ellipse(c.x, V(c.y), r, r * cosT, 0, 0, 7); x.fill(); }
      else if (c.w) { const hw = c.w / 2 + 0.5, hd = (c.d / 2 + 0.5) * cosT; rr(c.x - hw, c.y - hd, c.x + hw, c.y + hd, 1.2); x.fill(); } }
    const txt = (s, cx, cy, size, col = '#e8e8ea', align = 'center', ax = cx) => { x.save(); x.translate(ax, V(cy)); x.scale(1, cosT); x.fillStyle = col; font(x, size); x.textAlign = align; x.fillText(s, 0, 0); x.restore(); };
    for (const p of d.top_panel.panels_and_prints) if (p.surface === 'screen_panel') { const R = p.rect; const cx = (R[0] + R[2]) / 2, cy = (R[1] + R[3]) / 2;
      if (p.kind === 'printed_text') txt(p.text, cx, cy, p.text_size || 1.8, p.color || '#e8e8ea', p.align || 'center', p.align === 'left' ? R[0] : cx);
      else if (p.kind === 'printed_frame' && /recess/.test(p.note || '')) { x.fillStyle = p.color || '#0a0a0b'; rr(R[0], R[1], R[2], R[3], p.r || 1.5); x.fill(); }
      else if (p.kind === 'printed_frame') { x.strokeStyle = p.color || '#2a2c30'; x.lineWidth = p.line_mm || 0.4; rr(R[0], R[1], R[2], R[3], p.r || 1); x.stroke(); }
      else if (p.kind === 'printed_icon') { x.save(); x.translate(cx, V(cy)); x.scale(1, cosT); x.strokeStyle = '#d9d9db'; x.lineWidth = 0.35; x.beginPath(); x.arc(0, 0.2, 1.3, -1.1, 4.25); x.stroke(); x.fillStyle = '#d9d9db'; x.fillRect(-0.18, -1.6, 0.36, 1.6); x.restore(); } }
    // the tall keys next to the knob are cut round it (a dark arc over the key bottoms)
    const br = byId('screen_panel.browse'); x.fillStyle = '#0a0a0b'; x.beginPath(); x.ellipse(br.x, V(br.y), br.ring_dia / 2 + 1.0, (br.ring_dia / 2 + 1.0) * cosT, 0, 0, 7); x.fill();
    const L = ph / cosT; const geo = new THREE.PlaneGeometry(W - 1.2, L); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.55, metalness: 0.25 })); m.receiveShadow = true;
    const fr = new THREE.Group(); fr.position.set(0, zp(y1) - TOP + 0.06, y1); fr.rotation.x = t; m.position.set(0, 0, -L / 2); fr.add(m); panel.add(fr);
    // the short nose and step between the panel and the deck
    const sk = [[[171.91, 93.9], [174.45, 92.3], '#1e2124', 0.6, 0.15], [[174.45, 92.3], [178.5, 90.8], '#0b0b0c', 0.95, 0], [[178.5, 90.8], [182.9, TOP], '#0b0b0c', 0.95, 0]];
    for (const [[ya, za], [yb, zb], col, ro, me] of sk) { const L2 = Math.hypot(yb - ya, zb - za), a = Math.atan2(za - zb, yb - ya), ny = Math.cos(a), nz = Math.sin(a);
      const s2 = new THREE.Mesh(new THREE.PlaneGeometry(W - 1.2, L2), mat(col, ro, me)); s2.material.envMapIntensity = 0.3; s2.rotation.x = a - Math.PI / 2; s2.position.set(0, (za + zb) / 2 - TOP + 0.08 * ny, (ya + yb) / 2 + 0.08 * nz); s2.receiveShadow = true; panel.add(s2); } }

  // ---------- 4. printed deck: cut the engine's full-plan print down to the deck ----------
  const DY0 = 182.9, DY1 = 461.5;
  const top = panel.children.find((o) => o.isMesh && o.geometry && o.geometry.type === 'ShapeGeometry' && o.material && o.material.map);
  if (top) { const g2 = new THREE.PlaneGeometry(W - 1.0, DY1 - DY0, 8, 8); g2.rotateX(-Math.PI / 2); const pos = g2.attributes.position, uv = g2.attributes.uv; const zc = (DY0 + DY1) / 2;
    for (let i = 0; i < pos.count; i++) { const px = pos.getX(i), py = zc + pos.getZ(i); uv.setXY(i, (px + W / 2) / W, 1 - py / D); }
    top.geometry.dispose(); top.geometry = g2; top.position.set(0, 0.02, zc);
    const cv = top.material.map.image; if (cv && cv.getContext) { const x = cv.getContext('2d'); const S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0);
      brush(x, 0, DY0, W, D, 0.18); x.restore(); top.material.map.needsUpdate = true; }
    top.material.metalness = 0.25; top.material.roughness = 0.55; }

  // ---------- 5. base box, chin and rear I/O block ----------
  const bm = meas.base_mm; const ch = bm.chin; const bodyMat = mat((B.engine || {}).body_color || '#121315', 0.62, 0.1);
  { const si = bm.side_inset_mm || 4; const sh = new THREE.Shape(); const P = [[si, 75], [W - si, 75], [W - si, 390], [bm.x1, 390], [bm.x1, ch.y - 16], [ch.top_x1, ch.y], [ch.top_x0, ch.y], [bm.x0, ch.y - 16], [bm.x0, 390], [si, 390]];
    sh.moveTo(X(P[0][0]), -Z(P[0][1])); for (const [a, b] of P.slice(1)) sh.lineTo(X(a), -Z(b));
    const geo = new THREE.ExtrudeGeometry(sh, { depth: bm.z1 - bm.z0 + 0.3, bevelEnabled: false }); geo.rotateX(-Math.PI / 2);
    const m = shadow(new THREE.Mesh(geo, bodyMat)); m.position.y = bm.z0; group.add(m);
    // fan grille on the left side of the base box: dark disc, two rings and a cross of spokes
    for (const p of (d.left_panel.prints || [])) { if (p.kind !== 'fan_grille') continue; const S = 12, n = Math.round(p.dia * S) + 8; const cv = document.createElement('canvas'); cv.width = cv.height = n;
      const x = cv.getContext('2d'); const c = n / 2, r = p.dia * S / 2; x.fillStyle = '#121315'; x.fillRect(0, 0, n, n); x.fillStyle = '#030304'; x.beginPath(); x.arc(c, c, r, 0, 7); x.fill();
      x.strokeStyle = '#1b1c1f'; x.lineWidth = 1.6 * S; for (const k of [0.97, 0.62]) { x.beginPath(); x.arc(c, c, r * k, 0, 7); x.stroke(); }
      x.lineWidth = 1.4 * S; for (const a of [0.6, 2.17, 3.74, 5.31]) { x.beginPath(); x.moveTo(c, c); x.lineTo(c + Math.cos(a) * r, c + Math.sin(a) * r); x.stroke(); }
      x.fillStyle = '#1b1c1f'; x.beginPath(); x.arc(c, c, r * 0.3, 0, 7); x.fill();
      const g = new THREE.Mesh(new THREE.CircleGeometry(p.dia / 2 + 0.3, 48), new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.8 }));
      const uv = g.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, 0.5 + (uv.getX(i) - 0.5) * (p.dia + 0.6) / (n / S), 0.5 + (uv.getY(i) - 0.5) * (p.dia + 0.6) / (n / S));
      g.rotation.y = -Math.PI / 2; g.position.set(X(p.x_face) - 0.05, p.z, Z(p.y)); group.add(g); } }
  // chin face texture: labels under the sockets, light strip along the top
  { const fp = d.front_panel; const w = ch.top_x1 - ch.top_x0, h = bm.z1 - bm.z0, S = 10; const cv = document.createElement('canvas'); cv.width = Math.round(w * S); cv.height = Math.round(h * S);
    const x = cv.getContext('2d'); x.scale(S, S); x.fillStyle = '#0d0e0f'; x.fillRect(0, 0, w, h); const U = (u) => u - ch.top_x0, Zc = (z) => bm.z1 - z;
    // the chin is narrower at the bottom: paint the cheeks darker
    x.fillStyle = '#050506'; x.beginPath(); x.moveTo(0, 0); x.lineTo(U(ch.x0), h); x.lineTo(0, h); x.fill(); x.beginPath(); x.moveTo(w, 0); x.lineTo(U(ch.x1), h); x.lineTo(w, h); x.fill();
    for (const p of fp.prints || []) { if (p.kind === 'printed_text') { x.fillStyle = '#d9d9db'; font(x, 1.9); x.fillText(p.text, U(p.x), Zc(p.z)); }
      if (p.kind === 'light_strip') { const [a, z0, b, z1] = p.rect_xz; const g = x.createLinearGradient(0, Zc(z1), 0, Zc(z0) + 3); g.addColorStop(0, p.color); g.addColorStop(1, 'rgba(255,217,168,0)'); x.fillStyle = g; x.fillRect(U(a), Zc(z1), b - a, z1 - z0 + 3); } }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.7, emissive: 0x2a2014, emissiveIntensity: 0.0 }));
    m.position.set(X((ch.top_x0 + ch.top_x1) / 2), (bm.z0 + bm.z1) / 2, Z(ch.y) + 0.06); group.add(m);
    const ls = fp.prints.find((p) => p.kind === 'light_strip'); if (ls) { const [a, z0, b, z1] = ls.rect_xz; const s = new THREE.Mesh(new THREE.BoxGeometry(b - a, z1 - z0, 0.6), K.lit(ls.color, 1.2)); s.position.set(X((a + b) / 2), (z0 + z1) / 2, Z(ch.y) - 0.0); group.add(s); } }
  // rear block under the lid, its face carries the I/O plate
  const rp = d.rear_panel; const io = rp.io_plate; const lu = meas.lid_underside; const yF = io.y_from_rear_mm;
  { const xr = io.x_rear_view; const x0 = W - xr[1], x1 = W - xr[0]; const zTop = lu.z_at_y0 - TAN * yF;
    const sh = new THREE.Shape([new THREE.Vector2(yF, bm.z0), new THREE.Vector2(yF, zTop), new THREE.Vector2(lu.meets_slab_bottom_y, B.measured.slab.z0), new THREE.Vector2(lu.meets_slab_bottom_y, bm.z0)]);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: x1 - x0, bevelEnabled: false }); geo.rotateY(-Math.PI / 2); // shape x (plan y) -> +z, extrusion -> -x
    const m = shadow(new THREE.Mesh(geo, bodyMat)); m.position.set(X(x1), 0, -D / 2); group.add(m);
    // plate texture
    const S = 10, w = xr[1] - xr[0], zr0 = bm.z0, zr1 = zTop - 0.3, h = zr1 - zr0; const cv = document.createElement('canvas'); cv.width = Math.round(w * S); cv.height = Math.round(h * S);
    const x = cv.getContext('2d'); x.scale(S, S); x.fillStyle = '#0b0c0d'; x.fillRect(0, 0, w, h); const U = (u) => u - xr[0], Zc = (z) => zr1 - z;
    x.fillStyle = '#17181a'; x.fillRect(U(io.x_rear_view[0]), Zc(io.z[1]), io.x_rear_view[1] - io.x_rear_view[0], io.z[1] - io.z[0]);
    x.fillStyle = '#1d1e21'; x.fillRect(U(io.inner_x_rear_view[0]), Zc(io.inner_z[1]), io.inner_x_rear_view[1] - io.inner_x_rear_view[0], io.inner_z[1] - io.inner_z[0]);
    x.fillStyle = '#141517'; x.fillRect(U(io.lip_x_rear_view[0]), Zc(io.lip_z[1]), io.lip_x_rear_view[1] - io.lip_x_rear_view[0], io.lip_z[1] - io.lip_z[0]);
    for (const p of rp.prints) { if (p.face !== 'io_plate') continue;
      if (p.kind === 'printed_text') { x.fillStyle = '#e0e0e2'; font(x, p.size || 1.7); x.fillText(p.text, U(p.x_rear_view), Zc(p.z)); }
      if (p.kind === 'vent_holes') { x.fillStyle = '#020203'; for (const [a, b] of p.blocks_x_rear_view) p.rows_z.forEach((zz, ri) => { for (let u = a + (ri % 2) * p.pitch_mm / 2; u <= b; u += p.pitch_mm) { x.beginPath(); x.arc(U(u), Zc(zz), p.hole_dia / 2, 0, 7); x.fill(); } }); }
      if (p.kind === 'screw') { x.fillStyle = '#2a2b2e'; x.beginPath(); x.arc(U(p.x_rear_view), Zc(p.z), 2.6, 0, 7); x.fill(); x.fillStyle = '#060607'; x.fillRect(U(p.x_rear_view) - 1.6, Zc(p.z) - 0.3, 3.2, 0.6); x.fillRect(U(p.x_rear_view) - 0.3, Zc(p.z) - 1.6, 0.6, 3.2); } }
    const pm = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.75 }));
    pm.rotation.y = Math.PI; pm.position.set(W / 2 - (xr[0] + xr[1]) / 2, (zr0 + zr1) / 2, Z(yF) - 0.06); group.add(pm); }
  // lid rear band screws
  for (const p of rp.prints) if (p.face === 'lid_band' && p.kind === 'screw') { const s = screw(2.2); s.rotation.x = -Math.PI / 2 + Math.atan2(3.0, 24.7); s.position.set(W / 2 - p.x_rear_view, p.z, -D / 2 + 3.0 * (p.z - 124.2) / 24.7 - 0.35); group.add(s); }

  // ---------- 6. move the face sockets onto their set-back faces ----------
  for (const o of group.children) { if (!o.isGroup) continue;
    if (Math.abs(o.position.z - (-D / 2 - 0.02)) < 1e-3) o.position.z += yF;
    else if (Math.abs(o.position.z - (D / 2 + 0.02)) < 1e-3 && o.position.y < bm.z1) o.position.z = Z(ch.y) + 0.08; }
  // slab front screws
  for (const p of d.front_panel.prints) if (p.kind === 'screw') { const s = screw(1.5); s.rotation.x = Math.PI / 2; s.position.set(X(p.x), p.z, D / 2 + 0.2); group.add(s); }

  // ---------- 7. feet: rubber puck with a narrow pad, a groove, and the upper body ----------
  const F = B.feet; const fdia = F.diameter_mm.v; const fh = F.height_mm.v;
  for (const o of group.children) if (o.isMesh && o.geometry && o.geometry.type === 'CylinderGeometry' && F.centres_mm.some((f) => Math.abs(o.position.x - X(f.x)) < 1e-3 && Math.abs(o.position.z - Z(f.y)) < 1e-3)) o.visible = false;
  const rub = mat('#151516', 0.85, 0.0), upper = mat('#0f1011', 0.5, 0.15);
  for (const f of F.centres_mm) { const rear = f.y < D / 2; const U = rear ? F.upper_rear : F.upper_front; const R = fdia / 2, ru = U.dia / 2, rr = rear ? U.round_outer_top_r : 6;
    const lo = [[0, 0], [F.bottom_pad.dia / 2, 0], [F.bottom_pad.dia / 2, F.bottom_pad.z1], [R - 1.8, F.bottom_pad.z1], [R, F.bottom_pad.z1 + 2.0], [R, fh - 1.9], [R - 0.9, fh], [0, fh]];
    const up = [[0, fh - 0.5], [ru - 1.5, fh - 0.5], [ru - 1.5, U.z0], [ru, U.z0]]; for (let i = 0; i <= 8; i++) { const a = i / 8 * Math.PI / 2; up.push([ru - rr + rr * Math.cos(a), U.z1 - rr + rr * Math.sin(a)]); } up.push([0, U.z1]);
    for (const [pts, m] of [[lo, rub], [up, upper]]) { const geo = new THREE.LatheGeometry(pts.map(([r, z]) => new THREE.Vector2(r, z)), 64); const mesh = shadow(new THREE.Mesh(geo, m)); mesh.position.set(X(f.x), 0, Z(f.y)); group.add(mesh); } }

  // ---------- 8. platter fins ----------
  const jog = byId('deck.platter'); const fins = jog.side_fins;
  if (fins) { const R = fins.outer_dia / 2; const n = fins.count; const hh = fins.z1 - fins.z0;
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(7.0, hh, 4.2), mat('#242528', 0.42, 0.35), n); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion();
    for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2; q.setFromEuler(new THREE.Euler(fins.lean_rad, -a, 0, 'YXZ'));
      m4.compose(new THREE.Vector3((R - 2.2) * Math.cos(a), fins.z0 + hh / 2, (R - 2.2) * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4); }
    im.position.set(X(jog.x), 0, jog.y); im.castShadow = true; panel.add(im); }

  // vinyl-look platter top: our own drawing of grooves and a soft sheen; the engine's groove rings are hidden
  { const jo = findAt(jog); const R = jog.top_dia / 2, hub = (jog.hub_dia || 0) / 2;
    if (jo) { const N = 1024; const cv = document.createElement('canvas'); cv.width = cv.height = N; const x = cv.getContext('2d'); const k = N / 2 / R; x.translate(N / 2, N / 2);
      x.fillStyle = '#0b0b0c'; x.beginPath(); x.arc(0, 0, R * k, 0, 7); x.fill();
      for (let r = hub + 1; r < R - 1.5; r += 0.45) { x.strokeStyle = rnd() < 0.5 ? 'rgba(255,255,255,0.035)' : 'rgba(0,0,0,0.25)'; x.lineWidth = 0.22 * k; x.beginPath(); x.arc(0, 0, r * k, 0, 7); x.stroke(); }
      const g = x.createConicGradient(0.5, 0, 0); for (const [a, v] of [[0, 0.0], [0.1, 0.11], [0.2, 0.0], [0.5, 0.0], [0.6, 0.09], [0.7, 0.0], [1, 0.0]]) g.addColorStop(a, `rgba(200,205,215,${v})`);
      x.fillStyle = g; x.beginPath(); x.arc(0, 0, (R - 1.5) * k, 0, 7); x.arc(0, 0, hub * k, 0, 7, true); x.fill();
      x.strokeStyle = '#3a3c40'; x.lineWidth = 0.6 * k; x.beginPath(); x.arc(0, 0, (R - 0.8) * k, 0, 7); x.stroke();
      for (const ch2 of jo.children) if (ch2.isMesh && ch2.geometry && ch2.geometry.type === 'RingGeometry') { const pr = ch2.geometry.parameters;
        if (Math.abs(pr.outerRadius - pr.innerRadius - 0.3) < 1e-3) ch2.visible = false;
        else if (Math.abs(pr.outerRadius - R) < 1e-3 && Math.abs(pr.innerRadius - hub) < 1e-3) { ch2.material = new THREE.MeshStandardMaterial({ map: canvasTex(cv), roughness: 0.55, metalness: 0.05 }); ch2.material.envMapIntensity = 0.35; } }
        else if (ch2.isMesh && ch2.geometry && ch2.geometry.type === 'CylinderGeometry' && Math.abs(ch2.geometry.parameters.radiusTop - hub) < 1e-3) ch2.material = mat('#060607', 0.25, 0.2); } }

  // ---------- 9. pad light bars ----------
  for (const c of C) if (c.type === 'performance_pad' && c.light_bar) { const lb = c.light_bar;
    const m = new THREE.Mesh(new THREE.BoxGeometry(lb.w, 0.25, Math.max(lb.d, 1.4)), K.lit(c.photo_color || '#ffffff', 1.6)); m.position.set(X(c.x), (c.h || 4) + 0.06, c.y + lb.dy); panel.add(m); }

  // ---------- 10. deck screws ----------
  for (const p of d.top_panel.panels_and_prints) if (p.kind === 'printed_icon' && p.icon === 'screw') { const R = p.rect; const s = screw(1.3); s.position.set(X((R[0] + R[2]) / 2), 0.2, (R[1] + R[3]) / 2); panel.add(s); }
}

if (typeof window !== 'undefined') window.__EXTEND__ = extend;
