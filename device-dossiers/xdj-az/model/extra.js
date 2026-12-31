// Device-specific shapes for the 4-channel all-in-one DJ system (xdj-az). Everything here is driven by dossier.json.
// The engine lacks: a slab whose top edge is rounded, a lower box under it with a recessed rear connector plate, compound
// metal feet, a fixed screen housing that leans back and stands out behind the body (keys and the browse encoder on its sloped
// top), per-control tilt, LED dots on round keys, round keys with a lit ring round a dark centre, metal transport caps inside a
// lit ring, a jog rim with a sloped ring of oval finger scallops and a printed legend ring round the jog display, edge-lit pads,
// legends printed on a tilted surface and on the faces when skip_face_prints is set. This module adds them and hides the
// engine parts it replaces. It reads only dossier fields; no maker artwork is used.
export default function extend(g, d, THREE, { panel, K, X, Z, W, D, TOP }) {
  const B = d.body, me = B.measured || {}, R = (B.silhouette_top && B.silhouette_top.corner_radius_mm && B.silhouette_top.corner_radius_mm.v) || 5;
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const shell = std({ color: '#1d1d1f', roughness: 0.5, metalness: 0.2 }); const edge = shell;
  const under = std({ color: '#0f0f10', roughness: 0.7, metalness: 0.05 });
  const plateMat = std({ color: '#1c1c1e', roughness: 0.6, metalness: 0.15 });
  const housingMat = std({ color: '#111113', roughness: 0.62, metalness: 0.05, envMapIntensity: 0.45 });
  const shadowed = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const rad = (a) => a * Math.PI / 180;
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';

  // ---- hide what this module replaces: the extruded profile body and the plain rubber feet
  for (const o of g.children) if (o.isMesh && o.geometry && o.geometry.type === 'ExtrudeGeometry') o.visible = false;
  const footR = ((B.feet && B.feet.diameter_mm && B.feet.diameter_mm.v) || 67) / 2;
  for (const o of g.children) if (o.isMesh && o.geometry && o.geometry.type === 'CylinderGeometry' && Math.abs(o.geometry.parameters.radiusTop - footR) < 0.01) o.visible = false;

  // ---- helpers: plan outlines extruded upward, side profiles extruded across x
  const plan = (pts, z0, z1, mat, bev = 0) => {
    const s = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(X(x), -Z(y))));
    const geo = new THREE.ExtrudeGeometry(s, { depth: z1 - z0 - 2 * bev, bevelEnabled: bev > 0, bevelThickness: bev, bevelSize: bev, bevelSegments: 4, curveSegments: 8 });
    geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, mat); m.position.y = z0 + bev; g.add(shadowed(m)); return m;
  };
  const prof = (pts, x0, x1, mat) => {
    const s = new THREE.Shape(pts.map(([y, z]) => new THREE.Vector2(-Z(y), z)));
    const geo = new THREE.ExtrudeGeometry(s, { depth: x1 - x0, bevelEnabled: false }); geo.rotateY(Math.PI / 2);
    const m = new THREE.Mesh(geo, mat); m.position.x = X(x0); g.add(shadowed(m)); return m;
  };
  const canvasTex = (wmm, hmm, S, bg, draw) => { const cv = document.createElement('canvas'); cv.width = Math.round(wmm * S); cv.height = Math.round(hmm * S); const x = cv.getContext('2d');
    if (bg) { x.fillStyle = bg; x.fillRect(0, 0, cv.width, cv.height); } x.scale(S, S); draw(x); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const label = (wmm, hmm, bg, draw) => canvasTex(wmm, hmm, 8, bg, draw);
  const arc = (cx, cy, r, a0, a1, n = 6) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });
  const rrect = (x0, y0, x1, y1, r) => [...arc(x0 + r, y0 + r, r, Math.PI, 1.5 * Math.PI), ...arc(x1 - r, y0 + r, r, 1.5 * Math.PI, 2 * Math.PI),
    ...arc(x1 - r, y1 - r, r, 0, 0.5 * Math.PI), ...arc(x0 + r, y1 - r, r, 0.5 * Math.PI, Math.PI)];
  const lathe = (pts, mat, seg = 64) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const flat = (geo, mat, y) => { const m = new THREE.Mesh(geo, mat); m.rotation.x = -Math.PI / 2; m.position.y = y; return m; };

  // ---- the slab: one 43 mm slab with a rounded top edge; its rear underside is notched over the connector plate
  const slab = me.slab_mm || { z0: 44.4, z1: TOP }; const bay = me.rear_bay_mm || { x0: 85.5, x1: 809.5, z0: 6, z1: 58.1 };
  const bayD = (bay.depth && bay.depth.v) || 4.7; const BEV = 3.0;
  plan([...arc(R, R, R, Math.PI, 1.5 * Math.PI), [bay.x0, 0], [bay.x0, bayD], [bay.x1, bayD], [bay.x1, 0], ...arc(W - R, R, R, 1.5 * Math.PI, 2 * Math.PI),
    ...arc(W - R, D - R, R, 0, 0.5 * Math.PI), ...arc(R, D - R, R, 0.5 * Math.PI, Math.PI)], slab.z0, bay.z1 + BEV + 0.2, shell);
  plan(rrect(BEV, BEV, W - BEV, D - BEV, Math.max(0.5, R - BEV)), bay.z1, TOP, edge, BEV);
  // the printed top ends where the rounded edge begins (the print keeps its mapping; only its outline shrinks)
  const topM = panel.children.find((o) => o.isMesh && o.geometry && o.geometry.type === 'ShapeGeometry' && o.material && o.material.map);
  if (topM) { const s = new THREE.Shape(); const x0 = -W / 2 + BEV, y0 = -D / 2 + BEV, x1 = W / 2 - BEV, y1 = D / 2 - BEV, r = Math.max(0.5, R - BEV);
    s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
    s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, 1.5 * Math.PI);
    const geo = new THREE.ShapeGeometry(s, 12); const uv = geo.attributes.uv, p = geo.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / W + 0.5, p.getY(i) / D + 0.5);
    geo.rotateX(-Math.PI / 2); topM.geometry.dispose(); topM.geometry = geo; }
  // lower box under the slab and the recessed connector plate (its rear face)
  const lb = me.lower_box_mm || { x0: 79.9, x1: 815.1, z0: 2.7, y0: 4.7, y1: 364.8 };
  plan(rrect(lb.x0, lb.y0 + 0.25, lb.x1, lb.y1 - 3.6, 3), lb.z0, slab.z0 + 0.01, under);
  plan([[bay.x0, bayD], [bay.x1, bayD], [bay.x1, bayD + 30], [bay.x0, bayD + 30]], bay.z0, bay.z1 + 0.5, plateMat);

  // ---- compound feet from body.feet.stack_mm: rubber base, satin metal cylinder, dark neck
  const st = (B.feet && B.feet.stack_mm) || []; const part = (n) => st.find((s) => s.part === n) || {};
  const rb = part('rubber base'), mc = part('metal cylinder'), nk = part('neck');
  const metal = std({ color: mc.color || '#8c8d91', roughness: 0.36, metalness: 0.6 }); const rubber = std({ color: rb.color || '#0e0e0f', roughness: 0.9 }); const neck = std({ color: nk.color || '#1a1a1b', roughness: 0.6 });
  for (const f of (B.feet.centres_mm || [])) {
    const o = new THREE.Group(); o.position.set(X(f.x), 0, Z(f.y));
    o.add(lathe([[0, 0], [(rb.dia0 || 35.6) / 2, 0], [(rb.dia0 || 35.6) / 2 + 0.8, 0.8], [(rb.dia1 || 48) / 2, rb.z1 || 7], [0, rb.z1 || 7]], rubber));
    const r = (mc.dia || 67) / 2; o.add(lathe([[0, mc.z0], [r - 1, mc.z0], [r, mc.z0 + 1], [r, mc.z1 - 1], [r - 1, mc.z1], [0, mc.z1]], metal));
    o.add(lathe([[0, nk.z0], [(nk.dia0 || 57.7) / 2, nk.z0], [(nk.dia1 || 67.2) / 2, nk.z1], [0, nk.z1]], neck)); g.add(shadowed(o));
  }

  // ---- controls by id
  const byId = Object.fromEntries(d.top_panel.controls.map((c) => [c.id, c]));
  const groupOf = (c) => panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);

  // ---- screen housing: a slab leaning back 14 deg, standing out behind the body; the glass sits in its top
  const disp = d.top_panel.controls.find((c) => c.type === 'display'); const hs = me.screen_housing_mm;
  if (disp && hs) {
    const dg = groupOf(disp); if (dg) for (const o of dg.children) if (o.isMesh && o.geometry.type === 'ExtrudeGeometry') o.visible = false;
    const glass = new THREE.MeshPhysicalMaterial({ color: '#030304', roughness: 0.08, metalness: 0.0, clearcoat: 1.0, clearcoatRoughness: 0.05, envMapIntensity: 0.6 });
    if (dg) dg.traverse((o) => { if (o.isMesh && o.material === K.M.lens) o.material = glass; });
    if (dg) dg.traverse((o) => { if (o.isMesh && o.material && o.material.isMeshBasicMaterial && o.material.map) o.position.y += 0.3; });
    const pts = hs.profile_yz.map(([y, z]) => [y, z <= TOP + 0.01 ? TOP - 0.3 : z]);
    prof(pts, hs.x0, hs.x1, housingMat);
    // legends on the sloped top (LOAD above the LOAD keys, INST.DOUBLES under them), on a decal lying on the slope
    const t = Math.tan(rad(disp.tilt_deg)); const gz = (y) => TOP + disp.raise_mm + (disp.plan.y1 - y) * t;
    const l1 = byId['browse.load_1'], l2 = byId['browse.load_2'], l3 = byId['browse.load_3'];
    if (l1 && l2 && l3 && l1.glass_legend) { const xa = 556.5, xb = 593.5, ya = l1.y - 12, yb = l3.y + 9, xm = (l1.x + l2.x) / 2, ys = 1 / Math.cos(Math.atan(t));
      const tex = label(xb - xa, (yb - ya) * ys, null, (x) => { x.fillStyle = '#e6e7ea'; x.textAlign = 'center'; x.textBaseline = 'middle';
        x.font = `600 3.2px ${FONT}`; x.fillText(l1.glass_legend.above, xm - xa, (l1.y - 7.6 - ya) * ys);
        x.font = `600 2.2px ${FONT}`; x.fillText(l1.glass_legend.below, xm - xa, (l3.y + 6.6 - ya) * ys); });
      const pl = new THREE.Mesh(new THREE.PlaneGeometry(xb - xa, (yb - ya) * ys), std({ map: tex, transparent: true, roughness: 0.6 }));
      pl.rotation.x = -Math.PI / 2 + Math.atan(t); pl.position.set(X((xa + xb) / 2), gz((ya + yb) / 2) + 0.08, Z((ya + yb) / 2)); g.add(pl); }
    const enc = byId['browse.rotary_selector'];
    if (enc) { const eg = groupOf(enc); if (eg) { eg.add(flat(new THREE.RingGeometry(enc.dia / 2 + 0.6, enc.ring_dia / 2, 64), std({ color: '#0d0d0e', roughness: 0.35, metalness: 0.2 }), 0.05));
      eg.add(flat(new THREE.RingGeometry(enc.ring_dia / 2 - 0.4, enc.ring_dia / 2, 64), std({ color: '#7d7e82', roughness: 0.3, metalness: 0.8 }), 0.07)); } }
  }

  // ---- per-control tilt (keys and the encoder on the sloped housing top)
  for (const c of d.top_panel.controls) if (c.tilt_deg && c.type !== 'display') { const o = groupOf(c); if (o) o.rotation.x = rad(c.tilt_deg); }

  // ---- LED dots on round keys
  for (const c of d.top_panel.controls) if (c.led_dot) { const o = groupOf(c); if (!o) continue;
    o.add(flat(new THREE.CircleGeometry(c.led_dot.dia / 2, 24), K.lit(c.led_dot.color, 1.6), (c.h || 2) + 0.04)); }

  // ---- symbols the engine's icon set lacks (a gear on MIXER SETTINGS), drawn on a decal on the key top
  for (const c of d.top_panel.controls) if (c.cap_symbol === 'gear') { const o = groupOf(c); if (!o) continue; const s = Math.min(c.w, c.d) * 0.62;
    const tx = canvasTex(s, s, 40, null, (x) => { x.translate(s / 2, s / 2); x.fillStyle = '#e8e8ec'; const n = 8, r1 = s * 0.42, r0 = s * 0.3;
      x.beginPath(); for (let i = 0; i < n * 2; i++) { const a = i / (n * 2) * Math.PI * 2, r = i % 2 ? r0 : r1; x.lineTo(r * Math.cos(a - 0.12), r * Math.sin(a - 0.12)); x.lineTo(r * Math.cos(a + 0.12), r * Math.sin(a + 0.12)); } x.closePath(); x.fill();
      x.globalCompositeOperation = 'destination-out'; x.beginPath(); x.arc(0, 0, s * 0.13, 0, 7); x.fill(); });
    o.add(flat(new THREE.PlaneGeometry(s, s), std({ map: tx, transparent: true, emissive: 0xffffff, emissiveMap: tx, emissiveIntensity: 0.6 }), (c.h || 2) + 0.05)); }

  // ---- round keys with a lit ring round a dark centre (IN/CUE, OUT, MIC ON, TAP, Beat FX ON/OFF); legends lit in the ring colour
  const discTex = (c, txt, fg, bg, metal) => { const cv = document.createElement('canvas'); cv.width = cv.height = 256; const x = cv.getContext('2d');
    if (metal) { const gr = x.createRadialGradient(128, 128, 10, 128, 128, 128); gr.addColorStop(0, '#a3a4a8'); gr.addColorStop(0.75, '#86878b'); gr.addColorStop(1, '#6d6e72'); x.fillStyle = gr; x.fillRect(0, 0, 256, 256);
      x.strokeStyle = 'rgba(255,255,255,0.07)'; for (let r = 6; r < 128; r += 3) { x.beginPath(); x.arc(128, 128, r, 0, 7); x.stroke(); } }
    else { x.fillStyle = bg; x.fillRect(0, 0, 256, 256); }
    x.fillStyle = fg;
    if (c.cap_icon === 'play_pause') { x.beginPath(); x.moveTo(84, 104); x.lineTo(122, 128); x.lineTo(84, 152); x.closePath(); x.fill(); x.fillRect(134, 104, 10, 48); x.fillRect(154, 104, 10, 48); }
    else if (txt) { x.font = `600 ${metal ? 50 : 84}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(txt, 128, 132); }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
  for (const c of d.top_panel.controls) if (c.ring_light && c.dia) { const o = groupOf(c); if (!o) continue; const h = c.h || 3; const rl = c.ring_light; const metal = (c.style || '').includes('metal_cap');
    o.children.forEach((q, i) => { if (i > 0) q.visible = false; });
    o.add(flat(new THREE.RingGeometry(rl.inner_dia / 2, rl.outer_dia / 2, 72), K.lit(rl.color || c.light, 1.45), h + 0.04));
    if (metal) { const cap = new THREE.Mesh(new THREE.CylinderGeometry(rl.inner_dia / 2 - 0.5, rl.inner_dia / 2 - 0.3, 1.4, 72),
        [std({ color: '#6d6e72', roughness: 0.35, metalness: 0.8 }), std({ map: discTex(c, c.cap_text, '#f4f4f6', null, true), roughness: 0.38, metalness: 0.55 }), std({ color: '#6d6e72' })]);
      cap.position.y = h + 0.7; cap.rotation.y = Math.PI / 2; o.add(cap); }
    else { const tx = c.cap_text ? discTex(c, c.cap_text, rl.color || c.light, c.cap_color || '#0b0b0c', false) : null;
      o.add(flat(new THREE.CircleGeometry(rl.inner_dia / 2 - 0.05, 48), tx ? std({ map: tx, emissiveMap: tx, emissive: 0xffffff, emissiveIntensity: 0.55, roughness: 0.45 }) : std({ color: c.cap_color || '#0b0b0c', roughness: 0.45 }), h + 0.05)); } }

  // ---- jog: a vertical wall, a sloped ring carrying oval finger scallops and small dots, a bright edge ring, a legend ring round the display
  for (const c of d.top_panel.controls) if (c.type === 'jog_wheel') { const o = groupOf(c); if (!o) continue; const Rj = c.dia / 2, RT = c.top_dia / 2, h = c.h; const P = c.profile || {};
    for (const m of o.children) { if (m.isInstancedMesh) m.visible = false;
      if (m.isMesh && m.geometry.type === 'LatheGeometry') { const pts = m.geometry.parameters.points; if (Math.abs(Math.max(...pts.map((q) => q.x)) - Rj) < 0.01 && Math.abs(Math.max(...pts.map((q) => q.y)) - h) < 0.01) m.visible = false; } }
    const jtop = std({ color: c.top_color || '#161617', roughness: 0.78, metalness: 0.0, envMapIntensity: 0.15 }), jgr = std({ color: '#050506', roughness: 0.8, envMapIntensity: 0.15 });
    for (const m of o.children) if (m.isMesh && m.geometry.type === 'RingGeometry' && m.geometry.parameters.innerRadius > (c.hub_dia || 0) / 2 - 0.01 && m.geometry.parameters.outerRadius <= RT + 0.01)
      m.material = Math.abs(m.geometry.parameters.outerRadius - RT) < 0.01 && m.geometry.parameters.outerRadius - m.geometry.parameters.innerRadius > 1 ? jtop : jgr;
    const sr = P.scallop_ring || { r0: Rj, z0: 8.5, r1: 88.8, z1: 15 }; const cr = c.chrome_ring || { inner_dia: RT * 2, outer_dia: RT * 2 + 2.3 };
    o.add(shadowed(lathe([[Rj - 0.3, 0], [Rj, 0.4], [Rj, sr.z0 - 0.6], [Rj - 0.6, sr.z0], [sr.r1, sr.z1], [cr.outer_dia / 2 + 0.3, sr.z1]], std({ color: c.rim_color || '#2a2a2c', roughness: 0.42, metalness: 0.35 }), 160)));
    o.add(shadowed(lathe([[cr.outer_dia / 2 + 0.3, sr.z1], [cr.outer_dia / 2, sr.z1 + 0.6], [cr.outer_dia / 2, h - 0.5], [cr.outer_dia / 2 - 0.4, h], [RT, h]], K.M.chrome, 160)));
    const n = c.scallops || 24, th = Math.atan2(sr.z1 - sr.z0, sr.r0 - sr.r1), rs = c.scallop_ring_r || (sr.r0 + sr.r1) / 2, ys = sr.z0 + (sr.r0 - rs) / (sr.r0 - sr.r1) * (sr.z1 - sr.z0);
    const qz = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), th); const m4 = new THREE.Matrix4();
    const im = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 24, 12), std({ color: '#2a2a2c', roughness: 0.45, metalness: 0.2 }), n);
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -a).multiply(qz);
      m4.compose(new THREE.Vector3(rs * Math.cos(a), ys, rs * Math.sin(a)), q, new THREE.Vector3(6.2, 0.9, (c.scallop_len_mm || 12) / 2)); im.setMatrixAt(i, m4); }
    o.add(im);
    const dots = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, 1, 0.5, 16), std({ color: '#0c0c0d', roughness: 0.5 }), n * 3); let k = 0;
    for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2; for (const rr of [rs - 4.2, rs, rs + 4.2]) { const yy = sr.z0 + (sr.r0 - rr) / (sr.r0 - sr.r1) * (sr.z1 - sr.z0);
      const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -a).multiply(qz); m4.compose(new THREE.Vector3(rr * Math.cos(a), yy + 0.1, rr * Math.sin(a)), q, new THREE.Vector3(0.9, 1, 0.9)); dots.setMatrixAt(k++, m4); } }
    o.add(dots);
    const tp = c.top_print; if (tp) { const ro = tp.ring_outer_dia / 2, ri = tp.ring_inner_dia / 2;
      const tex = canvasTex(2 * ro, 2 * ro, 14, null, (x) => { x.translate(ro, ro); x.fillStyle = '#0a0a0b'; x.beginPath(); x.arc(0, 0, ro, 0, 7); x.fill();
        x.strokeStyle = '#d6d7da'; x.lineWidth = 0.3; x.beginPath(); x.arc(0, 0, ri + 4.8, rad(200), rad(340)); x.stroke(); x.beginPath(); x.arc(0, 0, ri + 4.8, rad(20), rad(160)); x.stroke();
        x.fillStyle = '#e6e7ea'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `600 2.3px ${FONT}`;
        const put = (s, deg) => { const a = rad(deg); x.save(); x.translate((ri + 4.8) * Math.cos(a), (ri + 4.8) * Math.sin(a)); x.rotate(a + (Math.sin(a) < 0 ? Math.PI / 2 : -Math.PI / 2)); x.fillStyle = '#0a0a0b'; x.fillRect(-s.length * 0.75, -1.4, s.length * 1.5, 2.8); x.fillStyle = '#e6e7ea'; x.fillText(s, 0, 0); x.restore(); };
        tp.legends_upper.forEach((s, i) => put(s, 240 + i * 30)); tp.legends_lower.forEach((s, i) => put(s, 120 - i * 30)); });
      const ring = flat(new THREE.RingGeometry(ri + 0.6, ro, 96), std({ map: tex, roughness: 0.4 }), h + 0.84); o.add(ring); } }

  // ---- edge-lit pads: dark top, a lit rim and a glow round the foot
  const rrShape = (w, dd, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -dd / 2, x1 = w / 2, y1 = dd / 2;
    s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
    s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, 1.5 * Math.PI); return s; };
  for (const c of d.top_panel.controls) if (c.type === 'performance_pad' && (c.style || '').includes('edge_lit')) { const o = groupOf(c); if (!o) continue;
    while (o.children.length) o.remove(o.children[0]);
    const w = c.w, dd = c.d, h = c.h || 3, cr = c.corner_r || 1.5, rim = c.rim_mm || 1.6, col = c.photo_color;
    const body = new THREE.ExtrudeGeometry(rrShape(w - 1, dd - 1, cr), { depth: h - 1, bevelEnabled: true, bevelThickness: 0.5, bevelSize: 0.5, bevelSegments: 2 }); body.rotateX(-Math.PI / 2);
    const bm = new THREE.Mesh(body, [std({ color: c.top_color || '#1a1a1b', roughness: 0.85 }), K.lit(col, 0.55)]); bm.position.y = 0.5; o.add(bm);
    const rs = rrShape(w, dd, cr); rs.holes.push(rrShape(w - 2 * rim, dd - 2 * rim, Math.max(0.4, cr - rim * 0.6)));
    o.add(flat(new THREE.ShapeGeometry(rs, 8), K.lit(col, 1.35), h + 0.03));
    const hole = c.hole || { w: w + 1.6, d: dd + 1.6 }; const gs = rrShape(hole.w, hole.d, cr + 0.4); gs.holes.push(rrShape(w - 0.2, dd - 0.2, cr));
    o.add(flat(new THREE.ShapeGeometry(gs, 8), K.lit(col, 0.7), 0.06));
    shadowed(o); }

  // ---- rear: move the bay sockets onto the recessed plate and print its legends and section boxes
  const RP = d.rear_panel || {};
  for (const c of (RP.controls || [])) if (c.in_bay) { const xr = c.x_rear_view ?? W - c.x;
    const o = g.children.find((q) => q.isGroup && Math.abs(q.position.x - (W / 2 - xr)) < 1e-3 && Math.abs(q.position.y - c.z) < 1e-3 && q.position.z < -D / 2 + 0.5); if (o) o.position.z += bayD; }
  const bayP = (RP.prints || []).find((p) => p.id === 'rear.connector_bay'); const boxes = (RP.prints || []).find((p) => p.id === 'rear.section_boxes');
  if (bayP) { const [x0, z0, x1, z1] = bayP.rect_xz; const pw = x1 - x0, ph = z1 - z0; const u0 = W - x1; // rear view: viewer's left is the unit's right
    const tex = label(pw, ph, '#1c1c1e', (x) => { x.textAlign = 'center'; x.textBaseline = 'middle';
      if (boxes) { for (const [a, b] of boxes.boxes_x) { const ua = W - b, ub = W - a; x.fillStyle = '#0d0d0e'; x.fillRect(ua - u0, z1 - boxes.z[1], ub - ua, 4.2); x.strokeStyle = '#6c6d71'; x.lineWidth = 0.3; x.strokeRect(ua - u0, z1 - boxes.z[1], ub - ua, boxes.z[1] - boxes.z[0]); } }
      x.fillStyle = '#d9dadd';
      for (const p of RP.prints) if (p.kind === 'printed_text') { x.font = `600 ${(p.size || 1.9) * 1.3}px ${FONT}`; x.fillText(p.text, p.x_rear_view - u0, z1 - p.z); }
      const sc = (RP.prints || []).find((p) => p.kind === 'screws'); if (sc) for (const xs of sc.x) { const u = W - xs; x.fillStyle = '#6f7075'; x.beginPath(); x.arc(u - u0, z1 - sc.z, sc.dia / 2 * 0.6, 0, 7); x.fill(); } });
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(pw, ph), std({ map: tex, roughness: 0.7 })); pl.rotation.y = Math.PI; pl.position.set(X((x0 + x1) / 2), (z0 + z1) / 2, -D / 2 + bayD - 0.05); g.add(pl); }
  // front: PHONES legend and line, PAIRING legend (decal on the slab front face)
  const FP = d.front_panel || {};
  if ((FP.prints || []).length) { const x0 = 170, x1 = 295, z0 = 46, z1 = 84; const fpr = FP.prints;
    const tex = label(x1 - x0, z1 - z0, null, (x) => { x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#e6e7ea';
      for (const p of fpr) { if (p.kind === 'printed_text') { x.font = `600 ${p.size * 1.38}px ${FONT}`; x.fillText(p.text, p.x - x0, z1 - p.z); }
        if (p.kind === 'printed_line') { const [a, b, c2, e] = p.rect_xz; x.fillRect(a - x0, z1 - e, c2 - a, e - b); } } });
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), std({ map: tex, transparent: true, roughness: 0.7 })); pl.position.set(X((x0 + x1) / 2), (z0 + z1) / 2, D / 2 + 0.05); g.add(pl); }
}
// build.mjs sets window.__EXTEND__ after its imports run (ES imports are hoisted), so main.js would start without the hook.
// Registering it here, while this module is evaluated (before main.js), makes the hook take effect.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
