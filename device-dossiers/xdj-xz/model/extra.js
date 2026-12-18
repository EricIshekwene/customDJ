// Device-specific shapes for the 4-channel all-in-one DJ system (xdj-xz). Everything here is driven by dossier.json.
// The engine lacks: a stepped underside with a recessed rear connector bay and a lower front facet, compound metal feet,
// a tilted screen housing that stands out behind the body (with its own printed legends), per-control tilt for keys on a
// sloped surface, LED dots on round keys, thin lit rings on small round keys, edge-lit pads, metal transport caps inside a lit
// ring, left-right slide-switch levers, a sloped scalloped jog rim with dots, the X-PAD grid and a textured front lip.
// This module adds them and hides the engine parts it replaces.
export default function extend(g, d, THREE, { panel, K, X, Z, W, D, TOP }) {
  const B = d.body, me = B.measured || {}, R = (B.silhouette_top && B.silhouette_top.corner_radius_mm && B.silhouette_top.corner_radius_mm.v) || 3;
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const shell = std({ color: '#141415', roughness: 0.55, metalness: 0.1 });
  const under = std({ color: '#0e0e0f', roughness: 0.7, metalness: 0.05 });
  const plateMat = std({ color: '#1a1a1c', roughness: 0.6, metalness: 0.15 });
  const gloss = new THREE.MeshPhysicalMaterial({ color: '#050506', roughness: 0.3, metalness: 0.0, specularIntensity: 0.22, envMapIntensity: 0.25 }); // gloss black, weak specular so the key light does not grey the tilted top
  const shadowed = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const rad = (a) => a * Math.PI / 180;
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';

  // ---- hide what this module replaces: the extruded profile body and the plain feet
  for (const o of g.children) if (o.isMesh && o.geometry && o.geometry.type === 'ExtrudeGeometry') o.visible = false;
  const footR = ((B.feet && B.feet.diameter_mm && B.feet.diameter_mm.v) || 60.8) / 2;
  for (const o of g.children) if (o.isMesh && o.geometry && o.geometry.type === 'CylinderGeometry' && Math.abs(o.geometry.parameters.radiusTop - footR) < 0.01) o.visible = false;

  // ---- helpers: plan outlines extruded upward, side profiles extruded across x, front shapes extruded along y
  const plan = (pts, z0, z1, mat) => {
    const s = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(X(x), -Z(y))));
    const geo = new THREE.ExtrudeGeometry(s, { depth: z1 - z0, bevelEnabled: false, curveSegments: 8 });
    geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, mat); m.position.y = z0; g.add(shadowed(m)); return m;
  };
  const prof = (pts, x0, x1, mat) => {
    const s = new THREE.Shape(pts.map(([y, z]) => new THREE.Vector2(-Z(y), z)));
    const geo = new THREE.ExtrudeGeometry(s, { depth: x1 - x0, bevelEnabled: false }); geo.rotateY(Math.PI / 2);
    const m = new THREE.Mesh(geo, mat); m.position.x = X(x0); g.add(shadowed(m)); return m;
  };
  const front = (pts, y0, y1, mat) => { // shape in (x, z), extruded from y0 (rear) to y1 (front)
    const s = new THREE.Shape(pts.map(([x, z]) => new THREE.Vector2(X(x), z)));
    const geo = new THREE.ExtrudeGeometry(s, { depth: y1 - y0, bevelEnabled: false }); const m = new THREE.Mesh(geo, mat); m.position.z = Z(y0); g.add(shadowed(m)); return m;
  };
  const label = (wmm, hmm, bg, draw, S = 8) => { const cv = document.createElement('canvas'); cv.width = Math.round(wmm * S); cv.height = Math.round(hmm * S); const x = cv.getContext('2d');
    if (bg) { x.fillStyle = bg; x.fillRect(0, 0, cv.width, cv.height); } x.scale(S, S); draw(x); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const arc = (cx, cy, r, a0, a1, n = 6) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });
  const rrect = (x0, y0, x1, y1, r) => [...arc(x0 + r, y0 + r, r, Math.PI, 1.5 * Math.PI), ...arc(x1 - r, y0 + r, r, 1.5 * Math.PI, 2 * Math.PI),
    ...arc(x1 - r, y1 - r, r, 0, 0.5 * Math.PI), ...arc(x0 + r, y1 - r, r, 0.5 * Math.PI, Math.PI)];
  const lines = (x, s, cx, cy, size, col, align = 'center') => { const L = String(s).split('\n'); x.fillStyle = col; x.textAlign = align; x.textBaseline = 'middle';
    x.font = `600 ${size}px ${FONT}`; L.forEach((t, i) => x.fillText(t, cx, cy + (i - (L.length - 1) / 2) * size * 1.12)); };

  // ---- the slab (z 36.7..86.7) notched at the rear bay, the strip above the bay, the lower box, the connector plate, the mixer front facet
  const slab = me.slab_mm || { z0: 36.7, z1: TOP }; const bay = me.rear_bay_mm || { x0: 85, x1: 793, z0: 3.5, z1: 57.5, ceiling_z: 57.5 };
  const bayD = (bay.depth && bay.depth.v) || 16; const ceil = bay.ceiling_z || 57.5;
  plan([...arc(R, R, R, Math.PI, 1.5 * Math.PI), [bay.x0, 0], [bay.x0, bayD], [bay.x1, bayD], [bay.x1, 0], ...arc(W - R, R, R, 1.5 * Math.PI, 2 * Math.PI),
    ...arc(W - R, D - R, R, 0, 0.5 * Math.PI), ...arc(R, D - R, R, 0.5 * Math.PI, Math.PI)], slab.z0, TOP - 0.01, shell);
  plan([[bay.x0 - 0.01, 0], [bay.x1 + 0.01, 0], [bay.x1 + 0.01, bayD + 0.01], [bay.x0 - 0.01, bayD + 0.01]], ceil, TOP - 0.01, shell);
  const lb = me.lower_box_mm || { x0: 59.8, x1: 818.2, z0: 2.0, y1: { v: 395 } }; const ly1 = (lb.y1 && lb.y1.v) || 395;
  plan(rrect(lb.x0, bayD + 20, lb.x1, ly1, 4), lb.z0, slab.z0 + 0.01, under);
  plan([[bay.x0, bayD], [bay.x1, bayD], [bay.x1, bayD + 22], [bay.x0, bayD + 22]], Math.max(lb.z0, bay.z0 - 1.5), ceil + 0.01, plateMat);
  const mf = me.mixer_front_facet_mm; if (mf) { const yf = (mf.y_front && mf.y_front.v) || 432, ins = 3.0;
    front([[mf.x0 + 0.4, mf.z1 + 1.2], [mf.x1 - 0.4, mf.z1 + 1.2], [mf.x1 - ins, mf.z0], [mf.x0 + ins, mf.z0]], ly1 - 30, yf, under); }

  // ---- the textured front lip (z 82.7..86.7) across the front face
  { const lipT = label(W, 4, '#2c2c2e', (x) => { x.fillStyle = '#3d3d40'; for (let yy = 0.3; yy < 4; yy += 0.6) for (let xx = 0.3; xx < W; xx += 0.6) x.fillRect(xx - 0.15, yy - 0.15, 0.3, 0.3); }, 6);
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(W - 2 * R, 4), std({ map: lipT, roughness: 0.75, metalness: 0.2 })); pl.position.set(0, TOP - 2.0, D / 2 + 0.03); g.add(pl); }

  // ---- compound feet: rubber cone, satin metal cylinder, dark neck (stack from the rear view)
  const metal = std({ color: '#a4a5a9', roughness: 0.35, metalness: 0.6 }); const rubber = std({ color: '#0e0e0f', roughness: 0.9 }); const neck = std({ color: '#1a1a1b', roughness: 0.6 });
  const lathe = (pts, mat) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), 64), mat);
  const st = (B.feet && B.feet.stack_mm) || []; const sb = st[0] || { z1: 6.2, dia0: 29.4, dia1: 41.8 }, sm = st[1] || { z0: 6.2, z1: 30.2, dia: 60.8 }, sn = st[2] || { z0: 30.2, z1: 36.7, dia0: 51.2, dia1: 58.8 };
  for (const f of (B.feet.centres_mm || [])) {
    const o = new THREE.Group(); o.position.set(X(f.x), 0, Z(f.y));
    o.add(lathe([[0, 0], [sb.dia0 / 2, 0], [sb.dia1 / 2, sb.z1], [0, sb.z1]], rubber));
    o.add(lathe([[0, sm.z0], [sm.dia / 2 - 1, sm.z0], [sm.dia / 2, sm.z0 + 1], [sm.dia / 2, sm.z1 - 1], [sm.dia / 2 - 1, sm.z1], [0, sm.z1]], metal));
    o.add(lathe([[0, sn.z0], [sn.dia0 / 2, sn.z0], [sn.dia1 / 2, sn.z1 - 0.05], [0, sn.z1 - 0.05]], neck)); g.add(shadowed(o));
  }

  // ---- controls by id
  const byId = Object.fromEntries(d.top_panel.controls.map((c) => [c.id, c]));
  const groupOf = (c) => panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);

  // ---- screen housing: one tilted block across x0..x1, standing out behind the rear edge
  const SH = me.screen_housing; const disp = d.top_panel.controls.find((c) => c.type === 'display');
  if (SH) {
    const p = SH.plan, zr = SH.z.rear_top.v, zf = SH.z.front.v, zb = SH.z.rear_face_foot.v; const t = Math.tan(rad(SH.tilt_deg.v));
    const hz = (y) => zf + (p.y_front - y) * t; const yF = p.front_face_y1 || p.y_front + 1;
    const cr = 1.6; // rounded rear top edge
    prof([[yF, TOP - 0.01], [yF, hz(yF)], [p.y_rear_top + cr, hz(p.y_rear_top + cr)], [p.y_rear_top - 0.4, zr - cr * 0.55], [p.y_rear_top - 1.2, zr - cr * 1.6], [p.y_rear_foot, zb], [0, zb], [0, TOP - 0.01]], p.x0, p.x1, gloss);
    if (disp) { const dg = groupOf(disp);
      if (dg) { for (const o of dg.children) if (o.isMesh && o.geometry.type === 'ExtrudeGeometry') o.visible = false;
        const glass = new THREE.MeshPhysicalMaterial({ color: '#020203', roughness: 0.14, metalness: 0.0, specularIntensity: 0.18, envMapIntensity: 0.12 });
        dg.traverse((o) => { if (o.isMesh && o.material === K.M.lens) o.material = glass; if (o.isMesh && o.material && o.material.isMeshBasicMaterial && o.material.map) o.position.y += 0.3; }); } }
    // legends printed on the housing top: a decal lying on the tilted plane
    const xa = p.x0 + 1, xb = p.x1 - 1, ya = p.y_rear_top + 1.5, yb = p.y_front - 0.5; const ct = Math.cos(Math.atan(t));
    const tex = label(xb - xa, (yb - ya) / ct, null, (x) => { const yy = (y) => (y - ya) / ct;
      for (const q of (SH.prints || [])) lines(x, q.text, q.x - xa, yy(q.y), q.size || 1.8, q.color || '#e6e7ea');
      const enc = byId['screen.encoder']; if (enc && enc.ring) { const [ex, ey] = enc.ring.centre; x.strokeStyle = '#1b1b1d'; x.lineWidth = 0.6; x.beginPath(); x.arc(ex - xa, yy(ey), enc.ring.dia / 2 + 0.3, 0, 7); x.stroke(); }
      for (const c of d.top_panel.controls) if (c.on_housing && c.hole) { x.fillStyle = '#020203'; const hw = c.hole.w, hd = c.hole.d / ct; x.beginPath(); x.roundRect(c.x - xa - hw / 2, yy(c.y) - hd / 2, hw, hd, 1.4); x.fill(); }
      for (const c of d.top_panel.controls) if (c.on_housing && c.hole_dia) { x.fillStyle = '#020203'; x.beginPath(); x.ellipse(c.x - xa, yy(c.y), c.hole_dia / 2, c.hole_dia / 2 / ct, 0, 0, 7); x.fill(); } });
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(xb - xa, (yb - ya) / ct), std({ map: tex, transparent: true, roughness: 0.4 }));
    pl.rotation.x = -Math.PI / 2 + Math.atan(t); pl.position.set(X((xa + xb) / 2), hz((ya + yb) / 2) + 0.05, Z((ya + yb) / 2)); g.add(pl);
    // the browse encoder: dished black ring with a white collar, lying on the housing plane
    const enc = byId['screen.encoder']; if (enc && enc.ring) { const [ex, ey] = enc.ring.centre; const o = new THREE.Group(); o.position.set(X(ex), hz(ey), Z(ey)); o.rotation.x = Math.atan(t);
      const ring = lathe([[enc.ring.collar_dia / 2, 0.6], [enc.ring.inner_dia / 2, 1.4], [enc.ring.dia / 2 - 0.8, 1.2], [enc.ring.dia / 2, 0.2], [enc.ring.dia / 2, 0], [enc.ring.collar_dia / 2, 0]], std({ color: '#0c0c0d', roughness: 0.3, metalness: 0.2 }));
      o.add(ring); const col = new THREE.Mesh(new THREE.RingGeometry(enc.dia / 2 + 0.3, enc.ring.collar_dia / 2, 64), std({ color: '#e4e4e6', roughness: 0.35 })); col.rotation.x = -Math.PI / 2; col.position.y = 0.65; o.add(col); g.add(shadowed(o)); }
  }

  // ---- per-control tilt (keys on the housing)
  for (const c of d.top_panel.controls) if (c.tilt_deg && c.type !== 'display') { const o = groupOf(c); if (o) o.rotation.x = rad(c.tilt_deg); }

  // ---- horizontal slide switches: a framed slot and a lever that slides left to right
  for (const c of d.top_panel.controls) if (c.type === 'switch' && c.lever && c.orientation === 'horizontal') { const o = groupOf(c); if (!o) continue;
    o.children.forEach((q) => { q.visible = false; });
    const F = c.frame || { w: c.w + 4, d: c.d + 4 };
    const fr = new THREE.Mesh(new THREE.BoxGeometry(F.w, 1.2, F.d), std({ color: '#0b0b0c', roughness: 0.5 })); fr.position.y = 0.6; o.add(fr);
    const rim = new THREE.Mesh(new THREE.RingGeometry(0, 1, 4), std({ color: '#55565a' })); rim.visible = false; o.add(rim);
    const slot = new THREE.Mesh(new THREE.BoxGeometry(c.w - 3, 0.2, Math.min(c.d, F.d - 3)), std({ color: '#020203', roughness: 0.9 })); slot.position.y = 1.25; o.add(slot);
    const L = c.lever, n = (c.positions || [0, 1]).length, travel = c.w - 3 - L.w, lx = -travel / 2 + (n > 1 ? (L.position || 0) * travel / (n - 1) : 0);
    const lev = new THREE.Mesh(new THREE.BoxGeometry(L.w, L.h, Math.min(L.d, F.d - 4)), std({ color: '#2a2a2d', roughness: 0.5, metalness: 0.15 })); lev.position.set(lx, 1.2 + L.h / 2, 0); o.add(shadowed(lev));
    const grip = new THREE.Mesh(new THREE.PlaneGeometry(L.w * 0.3, Math.min(L.d, F.d - 4) * 0.8), std({ color: '#0a0a0b', roughness: 0.8 })); grip.rotation.x = -Math.PI / 2; grip.position.set(lx, 1.22 + L.h, 0); o.add(grip);
    for (const sx of [-1, 1]) { const r2 = new THREE.Mesh(new THREE.PlaneGeometry(0.45, Math.min(L.d, F.d - 4) * 0.8), std({ color: '#6a6b6f', roughness: 0.5 })); r2.rotation.x = -Math.PI / 2; r2.position.set(lx + sx * L.w * 0.2, 1.23 + L.h, 0); o.add(r2); } }

  // ---- LED dots on round keys; thin lit rings with lit legends on small round keys (SYNC, MASTER, TAP)
  for (const c of d.top_panel.controls) if (c.led_dot) { const o = groupOf(c); if (!o) continue;
    const m = new THREE.Mesh(new THREE.CircleGeometry(c.led_dot.dia / 2, 24), K.lit(c.led_dot.color, 1.6)); m.rotation.x = -Math.PI / 2; m.position.y = (c.h || 2) + 0.05; o.add(m); }
  // ---- fully lit keys: dark legend straight on the lit cap (the engine lays a 75 % black legend plate over the whole cap)
  for (const c of d.top_panel.controls) if ((c.style || '').includes('lit_full') && c.cap_text && c.w && c.d) { const o = groupOf(c); if (!o) continue;
    o.traverse((m) => { if (m.isMesh && m.geometry.type === 'PlaneGeometry' && m.material.transparent && m.material.opacity === 0.75) {
      const tw = c.w - 0.4, td = c.d - 0.4, sz = Math.min(td * 0.5, tw / Math.max(2, String(c.cap_text).length * 0.62));
      m.material = std({ map: label(tw, td, null, (x) => lines(x, c.cap_text, tw / 2, td / 2 + 0.1, sz, 'rgba(12,8,2,0.92)'), 12), transparent: true, roughness: 0.5 }); } }); }
  for (const c of d.top_panel.controls) if ((c.style || '').includes('round_lit_ring') && c.dia) { const o = groupOf(c); if (!o) continue; const r = c.dia / 2, h = c.h || 2.5;
    o.children.forEach((q) => { if (q.isMesh && q.geometry.type === 'CircleGeometry') q.visible = false; });
    const tex = label(c.dia, c.dia, '#161618', (x) => { x.strokeStyle = c.light; x.lineWidth = Math.max(0.7, c.dia * 0.06); x.beginPath(); x.arc(r, r, r * 0.86, 0, 7); x.stroke();
      lines(x, c.cap_text || '', r, r + 0.1, Math.min(2.4, c.dia * 0.19), c.light); }, 24);
    const f = new THREE.Mesh(new THREE.CircleGeometry(r - 0.2, 48), std({ map: tex, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: 0.85, roughness: 0.45 })); f.rotation.x = -Math.PI / 2; f.position.y = h + 0.03; o.add(f); }

  // ---- metal transport caps inside a wide lit ring (CUE, PLAY)
  const capTex = (c) => { const cv = document.createElement('canvas'); cv.width = cv.height = 256; const x = cv.getContext('2d');
    const gr = x.createRadialGradient(128, 128, 6, 128, 128, 128); gr.addColorStop(0, '#5a5a5d'); gr.addColorStop(0.7, '#3a3a3c'); gr.addColorStop(1, '#2b2b2d'); x.fillStyle = gr; x.fillRect(0, 0, 256, 256);
    for (let a = 0; a < 360; a += 3) { x.strokeStyle = a % 6 ? 'rgba(255,255,255,0.05)' : 'rgba(0,0,0,0.12)'; x.beginPath(); x.moveTo(128, 128); x.lineTo(128 + 128 * Math.cos(rad(a)), 128 + 128 * Math.sin(rad(a))); x.stroke(); }
    x.fillStyle = '#eeeef0';
    if (c.cap_icon === 'play_pause') { x.beginPath(); x.moveTo(84, 106); x.lineTo(122, 128); x.lineTo(84, 150); x.closePath(); x.fill(); x.fillRect(132, 106, 9, 44); x.fillRect(150, 106, 9, 44); }
    else if (c.cap_text) { x.font = `600 40px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(c.cap_text, 128, 130); }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
  for (const c of d.top_panel.controls) if ((c.style || '').includes('metal_cap')) { const o = groupOf(c); if (!o) continue; const r = c.dia / 2, rw = c.ring_width_mm || 3.6, h = c.h || 4;
    const ring = new THREE.Mesh(new THREE.RingGeometry(r - rw, r - 0.25, 72), K.lit(c.light, 1.4)); ring.rotation.x = -Math.PI / 2; ring.position.y = h + 0.05; o.add(ring);
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(r - rw - 0.3, r - rw - 0.1, 1.2, 64), [std({ color: '#2b2b2d', roughness: 0.35, metalness: 0.8 }), std({ map: capTex(c), roughness: 0.35, metalness: 0.6 }), std({ color: '#2b2b2d' })]);
    cap.position.y = h + 0.6; cap.rotation.y = Math.PI / 2; o.add(cap); }

  // ---- jog: vertical wall, sloped ring with oval finger scallops and small dots between them, thin silver ring at the top edge
  for (const c of d.top_panel.controls) if (c.type === 'jog_wheel') { const o = groupOf(c); if (!o) continue; const Rj = c.dia / 2, RT = c.top_dia / 2, h = c.h;
    for (const m of o.children) { if (m.isInstancedMesh) m.visible = false;
      if (m.isMesh && m.geometry.type === 'LatheGeometry') { const pts = m.geometry.parameters.points; if (Math.abs(Math.max(...pts.map((q) => q.x)) - Rj) < 0.01 && Math.abs(Math.max(...pts.map((q) => q.y)) - h) < 0.01) m.visible = false; } }
    const zw = 6.0, rw0 = Rj - 0.5, rw1 = RT + 1.2, zt = h - 0.3;
    o.add(shadowed(lathe([[Rj - 0.3, 0], [Rj, 0.4], [Rj, zw - 0.6], [rw0, zw], [rw1, zt], [RT + 0.6, h], [RT, h]], std({ color: c.rim_color || '#2b2b2d', roughness: 0.38, metalness: 0.45 }))));
    const n = c.scallops || 24, th = Math.atan2(zt - zw, rw0 - rw1), rs = rw0 - (rw0 - rw1) * 0.46, ys = zw + (rw0 - rs) / (rw0 - rw1) * (zt - zw);
    const im = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 20, 12), std({ color: '#0b0b0c', roughness: 0.3, metalness: 0.5 }), n); const m4 = new THREE.Matrix4();
    const qz = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), -th);
    for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2; const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -a).multiply(qz);
      m4.compose(new THREE.Vector3(rs * Math.cos(a), ys, rs * Math.sin(a)), q, new THREE.Vector3((c.scallop_w_mm || 8.5) / 2 * 1.25, 1.2, (c.scallop_len_mm || 14) / 2 * 0.85)); im.setMatrixAt(i, m4); }
    o.add(im);
    { const rIn = (c.display_dia || 66) / 2, rB = rIn + 5.5, P = 2 * RT;
      const tex = label(P, P, null, (x) => { x.translate(RT, RT); x.fillStyle = '#0d0d0e'; x.beginPath(); x.arc(0, 0, RT, 0, 7); x.arc(0, 0, rB, 0, 7, true); x.fill();
        for (let r = rB + 0.6; r < RT - 0.4; r += 0.55) { x.strokeStyle = (Math.round(r / 0.55) % 3) ? 'rgba(60,60,64,0.35)' : 'rgba(5,5,6,0.6)'; x.lineWidth = 0.18; x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke(); }
        x.fillStyle = '#020203'; x.beginPath(); x.arc(0, 0, rB, 0, 7); x.arc(0, 0, rIn, 0, 7, true); x.fill();
        x.strokeStyle = '#3a3a3e'; x.lineWidth = 0.35; x.beginPath(); x.arc(0, 0, rB, 0, 7); x.stroke(); }, 6);
      const pd = new THREE.Mesh(new THREE.RingGeometry(rIn, RT, 128, 1), std({ map: tex, transparent: true, roughness: 0.5, metalness: 0.2, envMapIntensity: 0.6 }));
      pd.rotation.x = -Math.PI / 2; pd.position.y = h + 0.05; pd.receiveShadow = true; o.add(pd);
      const tr = c.top_ring; if (tr) { const rg = new THREE.Mesh(new THREE.RingGeometry(tr.inner_dia / 2 - 0.2, tr.outer_dia / 2 + 0.3, 160, 1), std({ color: '#f2f2f4', roughness: 0.18, metalness: 0.2, emissive: '#2a2a2c' }));
        rg.rotation.x = -Math.PI / 2; rg.position.y = h + 0.08; o.add(rg); } }
    if (c.rim_dots) { const nd = c.rim_dots.count || n; const rd = rw0 - (rw0 - rw1) * 0.2, yd = zw + 0.2 * (zt - zw) + 0.1;
      const id = new THREE.InstancedMesh(new THREE.SphereGeometry((c.rim_dots.dia || 2.2) / 2, 10, 6), std({ color: '#5a5a5e', roughness: 0.35, metalness: 0.6 }), nd * 2);
      for (let i = 0; i < nd; i++) for (const k of [0, 1]) { const a = (i + (k ? 0.0 : 0.0)) / nd * Math.PI * 2; const rr = k ? rd : rw0 - (rw0 - rw1) * 0.75, yy = k ? yd : zw + 0.75 * (zt - zw);
        m4.makeScale(1, 0.4, 1); m4.setPosition(rr * Math.cos(a), yy, rr * Math.sin(a)); id.setMatrixAt(i * 2 + k, m4); } o.add(id); }
  }

  // ---- edge-lit pads: dark top, a lit rim and a glow round the foot
  const rrShape = (w, dd, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -dd / 2, x1 = w / 2, y1 = dd / 2;
    s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
    s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, 1.5 * Math.PI); return s; };
  for (const c of d.top_panel.controls) if (c.type === 'performance_pad' && (c.style || '').includes('edge_lit')) { const o = groupOf(c); if (!o) continue;
    while (o.children.length) o.remove(o.children[0]);
    const w = c.w, dd = c.d, h = c.h || 3, cr = c.corner_r || 1.4, rim = c.rim_mm || 1.4, col = c.photo_color;
    const body = new THREE.ExtrudeGeometry(rrShape(w - 1, dd - 1, cr), { depth: h - 1, bevelEnabled: true, bevelThickness: 0.5, bevelSize: 0.5, bevelSegments: 2 }); body.rotateX(-Math.PI / 2);
    const bm = new THREE.Mesh(body, [std({ color: c.top_color || '#1a1a1b', roughness: 0.85 }), K.lit(col, 0.55)]); bm.position.y = 0.5; o.add(bm);
    const rs = rrShape(w, dd, cr); rs.holes.push(rrShape(w - 2 * rim, dd - 2 * rim, Math.max(0.4, cr - rim * 0.6)));
    const rm = new THREE.Mesh(new THREE.ShapeGeometry(rs, 8), K.lit(col, 1.35)); rm.rotation.x = -Math.PI / 2; rm.position.y = h + 0.03; o.add(rm);
    const hole = c.hole || { w: w + 1.0, d: dd + 1.0 }; const gs = rrShape(hole.w, hole.d, cr + 0.3); gs.holes.push(rrShape(w - 0.2, dd - 0.2, cr));
    const gm = new THREE.Mesh(new THREE.ShapeGeometry(gs, 8), K.lit(col, 0.7)); gm.rotation.x = -Math.PI / 2; gm.position.y = 0.06; o.add(gm);
    shadowed(o); }

  // ---- X-PAD: a dark glass strip with the 8 beat fields
  for (const c of d.top_panel.controls) if (c.type === 'touch_strip' && c.segments) { const o = groupOf(c); if (!o) continue;
    o.children.forEach((q, i) => { if (i > 0) q.visible = false; });
    const tex = label(c.w, c.d, '#0b0b0c', (x) => { const cols = c.segment_cols.map((v) => v - (c.x - c.w / 2)), rows = c.segment_rows.map((v) => v - (c.y - c.d / 2)), cw = 10.6, ch = 9.4;
      c.segments.forEach((s, i) => { const cx = cols[i % 4], cy = rows[Math.floor(i / 4)]; x.strokeStyle = '#8e8f93'; x.lineWidth = 0.35; x.beginPath(); x.roundRect(cx - cw / 2, cy - ch / 2, cw, ch, 0.8); x.stroke();
        lines(x, s, cx, cy, 2.2, '#e6e7ea'); });
      x.fillStyle = '#e6e7ea'; x.fillRect(4, c.d / 2 - 0.25, c.w - 8, 0.5); }, 16);
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(c.w - 0.6, c.d - 0.6), std({ map: tex, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: 0.35, roughness: 0.15 }));
    pl.rotation.x = -Math.PI / 2; pl.position.y = 0.66; o.add(pl); }

  // ---- rear: move the bay sockets onto the recessed plate, print its legends and screws
  const RP = d.rear_panel || {};
  for (const c of (RP.controls || [])) if (c.in_bay) { const xr = c.x_rear_view ?? W - c.x;
    const o = g.children.find((q) => q.isGroup && Math.abs(q.position.x - (W / 2 - xr)) < 1e-3 && Math.abs(q.position.y - c.z) < 1e-3 && q.position.z < -D / 2 + 0.5); if (o) o.position.z += bayD; }
  const bayP = (RP.prints || []).find((p) => p.id === 'rear.connector_bay');
  if (bayP) { const [u0, z0, u1, z1] = bayP.rect_xz; const pw = u1 - u0, ph = z1 - z0;
    const tex = label(pw, ph, '#1a1a1c', (x) => {
      for (const p of RP.prints) if (p.kind === 'printed_text') lines(x, p.text, p.x_rear_view - u0, z1 - p.z, p.size || 1.8, '#d9dadd');
      x.fillStyle = '#060607'; for (const [a, b] of [[124, 204], [249, 269], [300, 345], [347, 399], [401, 427], [427, 461], [504, 536], [542, 574], [576, 602], [632, 671], [671, 709]]) x.fillRect(a - u0, z1 - 12.4, b - a, 4.2);
      x.strokeStyle = '#6c6d71'; x.lineWidth = 0.3; for (const [a, b] of [[124, 204], [249, 269], [300, 345], [347, 399], [401, 427], [427, 461], [504, 536], [542, 574], [576, 602], [632, 671], [671, 709]]) x.strokeRect(a - u0, z1 - 50.0, b - a, 41.8);
      const sc = (RP.prints || []).find((q) => q.kind === 'screws'); if (sc) for (const xs of sc.x_rear_view) { x.fillStyle = '#4a4b4f'; x.beginPath(); x.arc(xs - u0, z1 - sc.z, sc.dia / 2, 0, 7); x.fill();
        x.fillStyle = '#18181a'; x.fillRect(xs - u0 - 2.4, z1 - sc.z - 0.35, 4.8, 0.7); x.fillRect(xs - u0 - 0.35, z1 - sc.z - 2.4, 0.7, 4.8); } });
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(pw, ph), std({ map: tex, roughness: 0.7 })); pl.rotation.y = Math.PI; pl.position.set(W / 2 - (u0 + u1) / 2, (z0 + z1) / 2, -D / 2 + bayD - 0.04); g.add(pl); }
  // front: the PHONES legend and link line on the mixer front
  const FP = d.front_panel || {};
  for (const p of (FP.prints || [])) {
    if (p.kind === 'printed_text') { const tw = 24, th = 4; const tex = label(tw, th, null, (x) => lines(x, p.text, tw / 2, th / 2, p.size || 2.4, '#d9dadd'));
      const pl = new THREE.Mesh(new THREE.PlaneGeometry(tw, th), std({ map: tex, transparent: true, roughness: 0.6 })); pl.position.set(X(p.x), p.z, D / 2 + 0.03); g.add(pl); }
    if (p.kind === 'printed_line') { const [x0, z0, x1, z1] = p.rect_xz; const pl = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, Math.max(0.4, z1 - z0)), std({ color: '#d9dadd' })); pl.position.set(X((x0 + x1) / 2), (z0 + z1) / 2, D / 2 + 0.03); g.add(pl); }
  }
}
// build.mjs sets window.__EXTEND__ after its imports run (ES imports are hoisted), so main.js would start without the hook.
// Registering it here, while this module is evaluated (before main.js), makes the hook take effect.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
