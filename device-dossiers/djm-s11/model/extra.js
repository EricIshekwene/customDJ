// Device-specific shapes for the 2-channel battle mixer (djm-s11).
// The engine draws everything else from dossier.json. This file adds what the engine has no part for yet:
//  1. the raised gloss upper panel (a polygon with a tongue around SHIFT, 2.3 mm) and the screen pod (rounded box, 3.0 mm,
//     grey chamfered edge), both carrying the engine's own top print re-mapped onto their tops;
//  2. chrome bezels around the two effect levers;
//  3. a portrait screen picture (our own generic drawing: two vertical waveform lanes, numbers, a menu strip);
//  4. the body: end walls 1.04 mm inside the top plate, vertical to z 13.9, then chamfered in to 9.6 mm at the underside,
//     with the face prints clipped to it; two racetrack grooves and three screws on each end; the front guards;
//  5. the vertical USB-A ports on the rear (turned 90 degrees).
// All sizes come from the dossier (body.upper_panel_outline, body.modules, body.measured.end_chamfer, body.front_guards,
// body.side_grooves, body.side_screws and the control fields).
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const B = d.body; const meas = B.measured || {};
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const mod = (id) => (B.modules || []).find((m) => m.id === id) || {};
  const shade = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };

  // ---------------------------------------------------------------- 1. top print: gloss colour inside the upper panel outline
  const topMesh = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.material.map.image && m.material.map.image.width >= W * 4 && m.geometry.type === 'ShapeGeometry');
  const UPO = B.upper_panel_outline || {}; const poly = UPO.points || [];
  const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
  if (topMesh && poly.length) {
    const cv = topMesh.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W;
    const mk = canvas(cv.width, cv.height); const mx = mk.getContext('2d'); mx.setTransform(S, 0, 0, S, 0, 0); mx.fillStyle = '#fff';
    mx.beginPath(); poly.forEach(([a, b], i) => (i ? mx.lineTo(a, b) : mx.moveTo(a, b))); mx.closePath(); mx.fill();
    const y1 = Math.ceil(Math.max(...poly.map((p) => p[1])) * S) + 2; const img = x.getImageData(0, 0, cv.width, y1); const msk = mx.getImageData(0, 0, cv.width, y1).data;
    const base = hex(B.engine.top_color || '#121213'), gl = hex(UPO.color || '#09090a'); const dl = gl.map((v, i) => v - base[i]); const px = img.data;
    for (let i = 0; i < px.length; i += 4) { if (msk[i] < 128) continue; if (Math.abs(px[i] - base[0]) < 12 && Math.abs(px[i + 1] - base[1]) < 12 && Math.abs(px[i + 2] - base[2]) < 12) { px[i] += dl[0]; px[i + 1] += dl[1]; px[i + 2] += dl[2]; } }
    x.putImageData(img, 0, 0); topMesh.material.map.needsUpdate = true;
  }
  const topMap = topMesh ? topMesh.material.map : null;
  // a raised slab whose top shows the top print (uv from plan position), sides in their own material
  const slab = (shape, height, bev, sideMat, topMat) => {
    const geo = new THREE.ExtrudeGeometry(shape, { depth: Math.max(0.05, height - 2 * bev.t), bevelEnabled: true, bevelThickness: bev.t, bevelSize: bev.s, bevelOffset: -bev.s, bevelSegments: bev.n || 3, curveSegments: 16 });
    geo.translate(0, 0, bev.t); geo.rotateX(Math.PI / 2); geo.translate(0, height, 0); // shape y -> panel z (plan y); extrusion -> up
    const P = geo.attributes.position, uv = geo.attributes.uv; for (let i = 0; i < P.count; i++) uv.setXY(i, (P.getX(i) + W / 2) / W, 1 - P.getZ(i) / D);
    return shade(new THREE.Mesh(geo, [topMat, sideMat]));
  };
  const glossTop = new THREE.MeshStandardMaterial({ map: topMap, roughness: 0.45, metalness: 0.0, envMapIntensity: 0.35 });
  const glossSide = new THREE.MeshPhysicalMaterial({ color: 0x0b0b0c, roughness: 0.3, clearcoat: 0.5, clearcoatRoughness: 0.15, envMapIntensity: 0.4 });
  if (poly.length) {
    const sh = new THREE.Shape(poly.map(([a, b]) => new THREE.Vector2(X(a), b)));
    const up = mod('upper_panel').raise_mm || 2.3; const m = slab(sh, up, { t: 0.9, s: 1.6, n: 3 }, glossSide, glossTop); m.position.y = 0.02; panel.add(m);
  }
  const pod = mod('screen_pod');
  if (pod.rect) {
    const [x0, y0, x1, y1] = pod.rect, r = pod.r || 4; const sh = new THREE.Shape();
    sh.moveTo(X(x0 + r), y0); sh.lineTo(X(x1 - r), y0); sh.quadraticCurveTo(X(x1), y0, X(x1), y0 + r); sh.lineTo(X(x1), y1 - r); sh.quadraticCurveTo(X(x1), y1, X(x1 - r), y1);
    sh.lineTo(X(x0 + r), y1); sh.quadraticCurveTo(X(x0), y1, X(x0), y1 - r); sh.lineTo(X(x0), y0 + r); sh.quadraticCurveTo(X(x0), y0, X(x0 + r), y0);
    const edge = std({ color: pod.edge_color || '#8c8c8f', roughness: 0.3, metalness: 0.75 });
    const m = slab(sh, pod.raise_mm || 3.0, { t: 0.7, s: pod.edge_chamfer_mm || 0.8, n: 1 }, edge, glossTop); m.position.y = 0.03; panel.add(m);
  }

  // ---------------------------------------------------------------- 2. effect lever bezels (raised chrome frames)
  const chrome = std({ color: 0xe2e2e4, roughness: 0.18, metalness: 0.95 });
  for (const c of d.top_panel.controls) {
    if (c.type !== 'paddle_lever' || !c.housing) continue;
    const [x0, y0, x1, y1] = c.housing.rect, r = c.housing.r || 4, t = 2.6;
    const rr = (s, a0, b0, a1, b1, rad, hole) => { const p = hole ? new THREE.Path() : s; p.moveTo(X(a0 + rad), b0); p.lineTo(X(a1 - rad), b0); p.quadraticCurveTo(X(a1), b0, X(a1), b0 + rad); p.lineTo(X(a1), b1 - rad);
      p.quadraticCurveTo(X(a1), b1, X(a1 - rad), b1); p.lineTo(X(a0 + rad), b1); p.quadraticCurveTo(X(a0), b1, X(a0), b1 - rad); p.lineTo(X(a0), b0 + rad); p.quadraticCurveTo(X(a0), b0, X(a0 + rad), b0); return p; };
    const sh = rr(new THREE.Shape(), x0, y0, x1, y1, r); sh.holes.push(rr(null, x0 + t, y0 + t, x1 - t, y1 - t, Math.max(0.8, r - t), true));
    const hb = c.housing.bezel_h || 2.0; const geo = new THREE.ExtrudeGeometry(sh, { depth: hb - 0.8, bevelEnabled: true, bevelThickness: 0.4, bevelSize: 0.5, bevelOffset: -0.5, bevelSegments: 3, curveSegments: 12 });
    geo.translate(0, 0, 0.4); geo.rotateX(Math.PI / 2); geo.translate(0, hb, 0); const m = shade(new THREE.Mesh(geo, chrome)); m.position.y = (c.base_z || 0) + 0.02; panel.add(m);
    const well = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0 - 2 * t, y1 - y0 - 2 * t), std({ color: 0x060607, roughness: 0.6 })); well.rotation.x = -Math.PI / 2;
    well.position.set(X((x0 + x1) / 2), (c.base_z || 0) + 0.05, (y0 + y1) / 2); panel.add(well);
  }

  // ---------------------------------------------------------------- 3. portrait screen picture (our own generic drawing)
  for (const c of d.top_panel.controls) {
    if (c.type !== 'display' || !c.screen) continue;
    const host = panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01); if (!host) continue;
    const scr = host.children.find((m) => m.isMesh && m.geometry.type === 'PlaneGeometry'); if (!scr) continue;
    const w = c.screen.w, h = c.screen.d, S2 = 16, cv = canvas(Math.round(w * S2), Math.round(h * S2)), x = cv.getContext('2d'); x.scale(S2, S2);
    let s = 17; const rnd = () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
    x.fillStyle = '#040507'; x.fillRect(0, 0, w, h);
    x.fillStyle = '#e9edf2'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `600 ${h * 0.045}px sans-serif`;
    x.fillText('124.0', w * 0.27, h * 0.05); x.fillText('124.0', w * 0.73, h * 0.05);
    for (const [cx, col] of [[0.13, '#2a6fdb'], [0.38, '#2a6fdb'], [0.62, '#2a6fdb'], [0.87, '#4a4c52']]) { x.fillStyle = col; x.fillRect(w * cx - w * 0.1, h * 0.085, w * 0.2, h * 0.06); }
    const lane = (cx, half, y0, y1, cols) => { for (let y = y0; y < y1; y += 0.4) { const a = half * (0.2 + 0.8 * Math.abs(Math.sin(y * 0.37 + cx) * Math.sin(y * 0.071 + 2)));
      x.fillStyle = cols[Math.floor(rnd() * cols.length)]; x.fillRect(w * cx - a, y, 2 * a, 0.28); } };
    lane(0.3, w * 0.13, h * 0.17, h * 0.84, ['#3ccf6a', '#2fb5e8', '#e8e04a', '#e8823a']); lane(0.7, w * 0.13, h * 0.17, h * 0.84, ['#e8823a', '#d64a8a', '#9a5ae8', '#2f8ce8']);
    lane(0.06, w * 0.035, h * 0.17, h * 0.84, ['#c86a4a', '#a8583a']); lane(0.94, w * 0.035, h * 0.17, h * 0.84, ['#c86a4a', '#a8583a']);
    x.fillStyle = '#f2f2f2'; x.fillRect(w * 0.12, h * 0.5 - 0.12, w * 0.76, 0.24); x.fillStyle = '#2a2c30'; x.fillRect(w * 0.5 - 0.15, h * 0.17, 0.3, h * 0.67);
    x.fillStyle = '#16181c'; x.fillRect(0, h * 0.86, w, h * 0.14); x.fillStyle = '#e9edf2'; x.font = `600 ${h * 0.04}px sans-serif`; x.fillText('FX', w * 0.5, h * 0.895);
    x.font = `500 ${h * 0.034}px sans-serif`; x.fillText('124.0      1      LPF', w * 0.48, h * 0.95);
    scr.material.map = tex(cv); scr.material.needsUpdate = true;
  }

  // ---------------------------------------------------------------- 4. body: end chamfer and wall inset, clipped face prints
  const ch = meas.end_chamfer;
  if (ch) {
    const zc = ch.vertical_to_z, inset = ch.bottom_inset_mm, zb = ch.at_z, wi = ch.wall_inset_mm || 0, zt = ch.wall_top_z || TOP;
    const xAt = (z) => W / 2 - inset + (inset - wi) * (z - zb) / (zc - zb); // half-width of the chamfer at height z
    const sizeOf = (m) => { m.geometry.computeBoundingBox(); const b = m.geometry.boundingBox; return [b.max.x - b.min.x, b.max.y - b.min.y, b.max.z - b.min.z]; };
    const body = group.children.find((m) => m.isMesh && !m.material.map && (([sx, , sz]) => Math.abs(sx - W) < 0.05 && Math.abs(sz - D) < 0.05)(sizeOf(m)));
    if (body) {
      const sh = new THREE.Shape([new THREE.Vector2(-(W / 2 - inset), zb), new THREE.Vector2(W / 2 - inset, zb), new THREE.Vector2(W / 2 - wi, zc), new THREE.Vector2(W / 2 - wi, zt + 0.3),
        new THREE.Vector2(-(W / 2 - wi), zt + 0.3), new THREE.Vector2(-(W / 2 - wi), zc)]);
      const bev = 1.0; const geo = new THREE.ExtrudeGeometry(sh, { depth: D - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelOffset: -bev, bevelSegments: 3 });
      geo.translate(0, 0, -(D - 2 * bev) / 2); body.geometry.dispose(); body.geometry = geo; body.position.set(0, 0, 0);
    }
    for (const m of group.children) { // clip the front / rear print planes to the chamfered outline
      if (!(m.isMesh && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map)) continue;
      const pw = m.geometry.parameters.width, ph = m.geometry.parameters.height; const zmid = m.position.y; const zlo = zmid - ph / 2, zhi = zmid + ph / 2;
      if (Math.abs(pw - (W - 2 * ((B.silhouette_top || {}).corner_radius_mm?.v || 3))) > 0.5) continue;
      const xl = pw / 2; const zStar = xl >= W / 2 - inset ? zb + (xl - (W / 2 - inset)) * (zc - zb) / (inset - wi) : zlo; const xbot = Math.min(xl, xAt(zlo) - 0.4);
      const pts = [[-xl, zhi], [xl, zhi], [xl, zStar], [xbot, zlo], [-xbot, zlo], [-xl, zStar]];
      const g2 = new THREE.ShapeGeometry(new THREE.Shape(pts.map(([a, b]) => new THREE.Vector2(a, b - zmid))));
      const uv = g2.attributes.uv, P = g2.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (P.getX(i) + pw / 2) / pw, (P.getY(i) + ph / 2) / ph);
      m.geometry.dispose(); m.geometry = g2;
    }
    // end walls: racetrack grooves and screws (body.side_grooves, body.side_screws)
    for (const side of ['left', 'right']) {
      const gr = (B.side_grooves || []).filter((g) => g.face === side); const sc = (B.side_screws || []).filter((s) => s.face === side); if (!gr.length && !sc.length) continue;
      const z0 = zc + 0.5, z1 = zt - 0.2, S3 = 6, cv = canvas(Math.round(D * S3), Math.round((z1 - z0) * S3)), x = cv.getContext('2d'); x.scale(S3, S3);
      x.fillStyle = B.engine.body_color || '#151516'; x.fillRect(0, 0, D, z1 - z0);
      for (const g of gr) { const yA = g.y0, yB = g.y1, top = z1 - g.z1, bot = z1 - g.z0, rad = (bot - top) / 2;
        const path = () => { x.beginPath(); x.moveTo(yA + rad, top); x.lineTo(yB - rad, top); x.arc(yB - rad, top + rad, rad, -Math.PI / 2, Math.PI / 2); x.lineTo(yA + rad, bot); x.arc(yA + rad, top + rad, rad, Math.PI / 2, Math.PI * 1.5); x.closePath(); };
        path(); x.fillStyle = '#0d0d0e'; x.fill(); x.lineWidth = 0.6; x.strokeStyle = '#030303'; x.stroke(); x.save(); x.translate(0, 0.45); path(); x.strokeStyle = 'rgba(120,120,126,0.7)'; x.lineWidth = 0.3; x.stroke(); x.restore(); }
      const t = tex(cv); const pl = new THREE.Mesh(new THREE.PlaneGeometry(D - 2, z1 - z0), std({ map: t, roughness: 0.8 })); t.repeat.set((D - 2) / D, 1); t.offset.set(1 / D, 0);
      const sx = side === 'left' ? -1 : 1; pl.rotation.y = sx * Math.PI / 2; pl.position.set(sx * (W / 2 - wi + 0.03), (z0 + z1) / 2, 0); if (side === 'right') { t.repeat.x *= -1; t.offset.x = 1 - 1 / D; } group.add(pl);
      for (const s of sc) { const m = new THREE.Mesh(new THREE.CylinderGeometry(s.dia / 2, s.dia / 2, 0.6, 24), std({ color: 0x3a3a3d, roughness: 0.35, metalness: 0.7 })); m.rotation.z = Math.PI / 2;
        m.position.set(sx * (W / 2 - wi + 0.3), s.z, Z(s.y)); group.add(shade(m));
        const slot = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.5, s.dia * 0.6), std({ color: 0x050505 })); slot.position.set(sx * (W / 2 - wi + 0.62), s.z, Z(s.y)); group.add(slot);
        const slot2 = slot.clone(); slot2.rotation.x = Math.PI / 2; group.add(slot2); }
    }
  }
  // front guards: trapezoids in plan, from z0 to z1
  const guardMat = std({ color: 0x19191a, roughness: 0.85, metalness: 0.05 });
  for (const g of B.front_guards || []) {
    const wf = g.x1 - g.x0, cx = (g.x0 + g.x1) / 2, tw = g.tip_w || wf * 0.6, p = g.protrude;
    const sh = new THREE.Shape([new THREE.Vector2(-wf / 2, 0.5), new THREE.Vector2(wf / 2, 0.5), new THREE.Vector2(tw / 2, -p), new THREE.Vector2(-tw / 2, -p)]);
    const bev = 1.2; const geo = new THREE.ExtrudeGeometry(sh, { depth: g.z1 - g.z0 - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelOffset: -bev, bevelSegments: 4 });
    geo.translate(0, 0, bev); geo.rotateX(-Math.PI / 2); const m = shade(new THREE.Mesh(geo, guardMat)); m.position.set(X(cx), g.z0, D / 2); group.add(m);
    const face = new THREE.Mesh(new THREE.PlaneGeometry(Math.max(1, tw - 3.2), g.z1 - g.z0 - 8), std({ color: 0x0e0e0f, roughness: 0.9 })); face.position.set(X(cx), (g.z0 + g.z1) / 2, D / 2 + p + 0.05); group.add(face);
  }

  // feet: dark rubber (the engine's rubber reads light grey from below the body)
  for (const f of (B.feet || {}).centres_mm || []) { const m = group.children.find((o) => o.isMesh && Math.abs(o.position.x - X(f.x)) < 0.05 && Math.abs(o.position.z - Z(f.y)) < 0.05 && o.position.y < FOOT);
    if (m) m.material = std({ color: 0x0f0f10, roughness: 0.9 }); }

  // ---------------------------------------------------------------- 5. vertical USB-A ports on the rear
  for (const c of d.rear_panel.controls) {
    if (!/usb_a/.test(c.style || '') || !/vertical/.test(c.style || '')) continue;
    const u = c.x_rear_view ?? W - c.x;
    const o = group.children.find((g) => g.isGroup && Math.abs(g.position.x - (W / 2 - u)) < 0.05 && Math.abs(g.position.y - c.z) < 0.05 && g.position.z < 0);
    if (o && o.children[0]) o.children[0].rotation.y = Math.PI / 2;
  }
}
