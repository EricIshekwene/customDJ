// Device-specific shapes for the 2-channel motorised-platter controller (engine extend hook).
// Everything is built from dossier fields; nothing is traced from a maker image and no logo is drawn.
//  1. two-tier body: black shell band over a narrower grey base (the overhang is the carry handle); front and rear
//     face prints clipped to that outline; four fold-out angled legs instead of the engine's feet; end-face screws
//  2. detailed motorised platters (adapted from the rane-one-mkii hook): conical band with three rows of strobe
//     triangles, flat top ring, slipmat, grooved 7-inch record with a plain label, a ring of label marks and a cue line,
//     chrome spindle (no puck)
//  3. knob dot scales from scale_print (the engine's dot scale always sweeps 270 degrees and needs `scale`)
//  4. raised octagonal plates, the browse encoders' lit rings and metal caps, the autoloop knob's dark cap
//  5. key details: Shift corner triangles, lit bars on the FX keys, pad numbers, ridges on the FX paddles
//  6. horizontal brushing on the plates, drawn into the engine's top-print canvas
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const lathe = (pts, mat, seg = 160) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const chrome = std({ color: 0xc9cdd2, roughness: 0.22, metalness: 0.95 });
  const E = dossier.body.engine || {}; const ctrls = dossier.top_panel.controls; const P = dossier.top_panel.panels_and_prints || [];
  const shadow = (o) => { o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };
  const bandH = E.band_h || 27, baseH = E.base_h || 33, bx0 = E.base_x0 || 16, bx1 = E.base_x1 || W - 16; const bandZ = TOP - bandH;

  // ---------- 1. body ----------
  for (const ch of [...group.children]) {
    if (!ch.isMesh || !ch.geometry) continue; ch.geometry.computeBoundingBox(); const bb = ch.geometry.boundingBox; const sx = bb.max.x - bb.min.x, sy = bb.max.y - bb.min.y;
    // the engine body: a rounded box W wide from the feet to the top face
    if (Math.abs(sx - W) < 0.5 && Math.abs(sy - (TOP - FOOT)) < 1.0 && ch.geometry.type !== 'PlaneGeometry') {
      const RB = ch.geometry.constructor; ch.geometry.dispose(); ch.geometry = new RB(W, bandH, D, 4, 2.0); ch.position.y = TOP - bandH / 2;
    }
    // the engine feet (rubber blocks under the body)
    else if (ch.material === K.M.rubber && ch.position.y < FOOT) { group.remove(ch); }
  }
  const baseMat = std({ color: E.base_color || '#232323', roughness: 0.6, metalness: 0.05 });
  const base = new THREE.Mesh(new THREE.BoxGeometry(bx1 - bx0, baseH, D - 1.0), baseMat); base.position.set((bx0 + bx1) / 2 - W / 2, FOOT + baseH / 2, 0); group.add(shadow(base));
  // front and rear face prints: clip the engine's full-width plane to the band + base outline
  const zc = (FOOT + TOP) / 2, fh = TOP - FOOT;
  for (const ch of [...group.children]) {
    if (!ch.isMesh || !ch.geometry || ch.geometry.type !== 'PlaneGeometry') continue;
    const front = Math.abs(ch.position.z - (D / 2 + 0.06)) < 0.01, rear = Math.abs(ch.position.z + (D / 2 + 0.06)) < 0.01;
    const ends = Math.abs(Math.abs(ch.position.x) - (W / 2 + 0.06)) < 0.01;
    if (ends) { group.remove(ch); continue; }
    if (!front && !rear) continue;
    const r = 2.0, bb = bandZ - zc, top = TOP - zc - 0.2, bot = FOOT - zc + 0.2; const s = new THREE.Shape();
    s.moveTo(-W / 2 + r, top); s.lineTo(W / 2 - r, top); s.lineTo(W / 2 - r, bb); s.lineTo(bx1 - W / 2 - 0.3, bb); s.lineTo(bx1 - W / 2 - 0.3, bot);
    s.lineTo(bx0 - W / 2 + 0.3, bot); s.lineTo(bx0 - W / 2 + 0.3, bb); s.lineTo(-W / 2 + r, bb); s.closePath();
    const g = new THREE.ShapeGeometry(s); const pos = g.attributes.position, uv = g.attributes.uv;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, (pos.getX(i) + W / 2) / W, (pos.getY(i) + fh / 2) / fh);
    ch.geometry.dispose(); ch.geometry = g; const map = ch.material.map; if (map) { map.repeat.set(1, 1); map.offset.set(0, 0); map.needsUpdate = true; }
    if (front) ch.position.z = D / 2 + 0.06; // the base face sits 0.5 mm behind the band face
  }
  // fold-out legs: the dossier's front-view profile, extruded front to back
  const F = dossier.body.feet || {}; const prof = F.leg_profile_xz || []; const legMat = std({ color: '#101010', roughness: 0.55 });
  const depth = (F.size_mm || [18, 40])[1];
  if (prof.length) for (const c of F.centres_mm || []) {
    const right = c.x > W / 2; const sh = new THREE.Shape();
    prof.forEach(([x, z], i) => { const px = right ? W / 2 - x : -W / 2 + x; const py = FOOT - z; if (i === 0) sh.moveTo(px, py); else sh.lineTo(px, py); }); sh.closePath();
    const geo = new THREE.ExtrudeGeometry(sh, { depth: depth - 1.6, bevelEnabled: true, bevelThickness: 0.8, bevelSize: 0.8, bevelSegments: 2 });
    geo.translate(0, 0, -(depth - 1.6) / 2); const leg = new THREE.Mesh(geo, legMat); leg.position.z = Z(c.y); group.add(shadow(leg));
    // three ribs down the outer slope of the strut
    const [p0, p6] = [prof[0], prof[prof.length - 1]]; const ax = right ? W / 2 - p0[0] : -W / 2 + p0[0], bx = right ? W / 2 - p6[0] : -W / 2 + p6[0];
    const len = Math.hypot(bx - ax, p6[1] - p0[1]); const ang = Math.atan2((FOOT - p6[1]) - (FOOT - p0[1]), bx - ax);
    for (let k = 0; k < 3; k++) { const rib = new THREE.Mesh(new THREE.BoxGeometry(len * 0.8, 0.9, depth * 0.7), legMat); rib.position.set((ax + bx) / 2 + (right ? 1 : -1) * (0.5 + k * 1.6) * Math.sin(ang), FOOT - (p0[1] + p6[1]) / 2 + (0.5 + k * 1.6) * 0.2, Z(c.y)); rib.rotation.z = ang; group.add(rib); }
  }
  // screws on the end faces of the shell band
  const screwMat = std({ color: 0x1a1a1a, roughness: 0.4, metalness: 0.6 });
  for (const s of [-1, 1]) for (const [y, z] of ((dossier.body.end_caps || {}).screws_yz || [])) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(1.8, 1.8, 0.4, 20), screwMat); m.rotation.z = Math.PI / 2; m.position.set(s * (W / 2 + 0.1), z, Z(y)); group.add(m);
  }

  // ---------- 2. platters ----------
  const triGeo = (s) => { const t = new THREE.Shape(); t.moveTo(-s * 0.5, 0); t.lineTo(s * 0.5, 0); t.lineTo(0, -s * 0.9); t.closePath(); return new THREE.ShapeGeometry(t); };
  for (const c of ctrls.filter((q) => q.type === 'jog_wheel' && q.platter)) {
    const PL = c.platter; const px = X(c.x), pz = c.y; const val = (o) => (o && typeof o === 'object' && 'v' in o ? o.v : o);
    for (const ch of [...panel.children]) if (ch.isGroup && Math.abs(ch.position.x - px) < 0.01 && Math.abs(ch.position.z - pz) < 0.01) panel.remove(ch);
    const o = new THREE.Group(); o.position.set(px, 0, pz); panel.add(o);
    const B = PL.strobe_band, S = PL.slipmat, R = PL.record, SP = PL.spindle, TR = PL.top_ring;
    o.add(lathe([[0, B.h0], [B.r_bottom + 0.4, B.h0], [B.r_bottom, B.h0 + 0.6], [B.r_top, B.h1], [0, B.h1]], std({ color: B.color, roughness: 0.38, metalness: 0.65 })));
    o.add(lathe([[B.r_bottom + 0.4, 0], [B.r_bottom + 0.4, B.h0], [0, B.h0], [0, 0]], std({ color: 0x0b0b0b, roughness: 0.8 }), 96));
    if (TR) { const tr = new THREE.Mesh(new THREE.RingGeometry(TR.r0, TR.r1, 160), std({ color: TR.color, roughness: 0.35, metalness: 0.6 })); tr.rotation.x = -Math.PI / 2; tr.position.y = B.h1 + 0.03; o.add(tr); }
    // strobe triangles lying on the cone, apex toward the centre
    const slope = Math.atan2(B.h1 - B.h0, B.r_bottom - B.r_top);
    const dotMat = std({ color: B.dot_color, roughness: 0.35, metalness: 0.2, emissive: 0x6a6a6a, side: THREE.DoubleSide });
    for (const row of B.rows) {
      const t = (B.r_bottom - row.r) / (B.r_bottom - B.r_top); const hy = B.h0 + 0.6 + t * (B.h1 - B.h0 - 0.6);
      const im = new THREE.InstancedMesh(triGeo(row.tri_mm || 2.4), dotMat, row.count); const m4 = new THREE.Matrix4(); const q = new THREE.Quaternion();
      for (let i = 0; i < row.count; i++) {
        const a = (i + (row.phase || 0)) / row.count * Math.PI * 2;
        // local triangle in the xy plane pointing -y; lay it flat (-x rotation), tilt it up the slope, turn it to angle a
        const e = new THREE.Euler(0, -a - Math.PI / 2, 0, 'YXZ'); q.setFromEuler(e); // local +z now points at the centre
        const flat = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -Math.PI / 2 - slope); q.multiply(flat); // apex inward and up the slope
        m4.compose(new THREE.Vector3(row.r * Math.cos(a), hy + 0.08, row.r * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4);
      }
      o.add(im);
    }
    const sm = new THREE.Mesh(new THREE.CylinderGeometry(S.dia / 2, S.dia / 2, S.h, 160), std({ color: S.color, roughness: 0.95 })); sm.position.y = B.h1 + S.h / 2; o.add(sm);
    const rr = val(R.dia) / 2, rb = B.h1 + S.h, rt = rb + R.thickness;
    const rec = new THREE.Mesh(new THREE.CylinderGeometry(rr, rr, R.thickness, 180), new THREE.MeshPhysicalMaterial({ color: R.color, roughness: 0.45, specularIntensity: 0.25, clearcoat: 0.25, clearcoatRoughness: 0.35 }));
    rec.position.y = rb + R.thickness / 2; o.add(rec);
    const gA = new THREE.MeshPhysicalMaterial({ color: 0x121214, roughness: 0.5, specularIntensity: 0.3 }), gB = new THREE.MeshPhysicalMaterial({ color: 0x000000, roughness: 0.35, specularIntensity: 0.3 }); const ng = 40;
    for (let i = 0; i < ng; i++) { const r0 = R.groove_r0 + (R.groove_r1 - R.groove_r0) * i / ng; const g = new THREE.Mesh(new THREE.RingGeometry(r0, r0 + 0.35 + (i % 5 === 0 ? 0.3 : 0), 180), i % 7 === 3 ? gB : gA); g.rotation.x = -Math.PI / 2; g.position.y = rt + 0.02; o.add(g); }
    const edge = new THREE.Mesh(new THREE.RingGeometry(R.groove_r1 + 0.6, R.smooth_edge_r, 180), new THREE.MeshPhysicalMaterial({ color: 0x0a0a0a, roughness: 0.35, specularIntensity: 0.35 })); edge.rotation.x = -Math.PI / 2; edge.position.y = rt + 0.02; o.add(edge);
    const L = R.label; const lab = new THREE.Mesh(new THREE.CircleGeometry(L.dia / 2, 96), new THREE.MeshPhysicalMaterial({ color: L.color, roughness: 0.7, specularIntensity: 0.3 })); lab.rotation.x = -Math.PI / 2; lab.position.y = rt + 0.03; o.add(lab);
    if (L.dot_ring) { const dr = L.dot_ring; const im = new THREE.InstancedMesh(new THREE.CircleGeometry(dr.dot_mm / 2, 3).rotateX(-Math.PI / 2), std({ color: dr.color, roughness: 0.6 }), dr.count); const m4 = new THREE.Matrix4();
      for (let i = 0; i < dr.count; i++) { const a = i / dr.count * Math.PI * 2; m4.makeRotationY(-a); m4.setPosition(dr.r * Math.cos(a), rt + 0.05, dr.r * Math.sin(a)); im.setMatrixAt(i, m4); } o.add(im); }
    const CL = R.cue_line; const cl = CL.r1 - CL.r0; const stripe = new THREE.Mesh(new THREE.PlaneGeometry(cl, CL.w), std({ color: CL.color, roughness: 0.6, emissive: 0x333333 }));
    const ca = CL.angle_deg * Math.PI / 180; stripe.rotation.x = -Math.PI / 2; stripe.rotation.z = -ca; stripe.position.set(Math.cos(ca) * (CL.r0 + cl / 2), rt + 0.06, Math.sin(ca) * (CL.r0 + cl / 2)); o.add(stripe);
    const top = SP.top_above_panel, sd = val(SP.dia) / 2; const spH = top - rt;
    const sp = lathe([[0, 0], [sd + 1.6, 0], [sd + 1.6, 1.2], [sd, 1.6], [sd, spH - 1.8], [sd - 0.9, spH - 0.4], [1.0, spH], [0, spH]], chrome, 40); sp.position.y = rt; o.add(sp);
    shadow(o);
  }

  // ---------- 3. knob dot scales ----------
  const dots = new Map(); const marks = [];
  for (const c of ctrls.filter((q) => q.scale_print)) {
    const s = c.scale_print; const col = s.color || '#e0e0e0'; if (!dots.has(col)) dots.set(col, []);
    const step = (s.to_deg - s.from_deg) / (s.dots - 1);
    for (let i = 0; i < s.dots; i++) { const a = s.from_deg + i * step; const a360 = ((a % 360) + 360) % 360;
      if ((s.skip_deg || []).some((k) => Math.abs(a360 - k) < 0.5)) { if (s.centre_mark) marks.push([c, s, a]); continue; }
      const r = a * Math.PI / 180; dots.get(col).push([X(c.x + s.r * Math.cos(r)), c.y + s.r * Math.sin(r), (s.dot_dia || 0.9) / 2]); }
  }
  for (const [col, list] of dots) {
    const im = new THREE.InstancedMesh(new THREE.CircleGeometry(1, 12).rotateX(-Math.PI / 2), std({ color: col, roughness: 0.7 }), list.length); const m4 = new THREE.Matrix4();
    list.forEach(([x, z, r], i) => { m4.makeScale(r, 1, r); m4.setPosition(x, 0.05, z); im.setMatrixAt(i, m4); }); panel.add(im);
  }
  for (const [c, s, a] of marks) { const r = a * Math.PI / 180; const m = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 1.8).rotateX(-Math.PI / 2), std({ color: s.color || '#e0e0e0', roughness: 0.7 }));
    m.position.set(X(c.x + (s.r + 0.3) * Math.cos(r)), 0.05, c.y + (s.r + 0.3) * Math.sin(r)); m.rotation.y = -r + Math.PI / 2; panel.add(m); }

  // ---------- 4. octagons, lit rings, caps ----------
  const octBrush = (() => { const cv = document.createElement('canvas'); cv.width = 256; cv.height = 256; const x = cv.getContext('2d'); x.fillStyle = '#ffffff'; x.fillRect(0, 0, 256, 256);
    let sd = 7; const rnd = () => { sd = (sd * 16807) % 2147483647; return sd / 2147483647; };
    for (let py = 0; py < 256; py++) { const a = rnd(); x.fillStyle = a > 0.6 ? `rgba(255,255,255,${0.2 * rnd()})` : `rgba(0,0,0,${0.06 + 0.12 * rnd()})`; x.fillRect(0, py, 256, 1); }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; })();
  for (const p of P.filter((q) => q.kind === 'raised_inset' && q.shape === 'octagon')) {
    const [x0, y0, x1, y1] = p.rect; const c = p.chamfer_mm || 10;
    const oct = (g) => { const sh = new THREE.Shape(); const k = c + g * 0.414;
      const pts = [[x0 - g + k, y0 - g], [x1 + g - k, y0 - g], [x1 + g, y0 - g + k], [x1 + g, y1 + g - k], [x1 + g - k, y1 + g], [x0 - g + k, y1 + g], [x0 - g, y1 + g - k], [x0 - g, y0 - g + k]];
      pts.forEach(([x, y], i) => (i ? sh.lineTo(X(x), -y) : sh.moveTo(X(x), -y))); sh.closePath(); return sh; };
    // dark groove round the plate (photo: a thin black outline)
    const groove = new THREE.Mesh(new THREE.ShapeGeometry(oct(1.0)).rotateX(-Math.PI / 2), std({ color: 0x050505, roughness: 0.9 })); groove.position.y = 0.03; panel.add(groove);
    const geo = new THREE.ExtrudeGeometry(oct(-0.6), { depth: (p.h || 1.2) - 0.4, bevelEnabled: true, bevelThickness: 0.4, bevelSize: 0.6, bevelSegments: 2 }); geo.rotateX(-Math.PI / 2);
    const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) / 60, uv.getY(i) / 60);
    const cap = new THREE.MeshPhysicalMaterial({ color: p.top_color || '#2e2e2e', map: octBrush, roughness: 0.5, metalness: 0.2, specularIntensity: 0.4 });
    const rim = std({ color: new THREE.Color(p.top_color || '#2e2e2e').multiplyScalar(1.5), roughness: 0.35, metalness: 0.6 });
    panel.add(shadow(new THREE.Mesh(geo, [cap, rim])));
  }
  const litMat = (hex, k = 1.2) => std({ color: new THREE.Color(hex).multiplyScalar(0.25), emissive: new THREE.Color(hex), emissiveIntensity: k, roughness: 0.4 });
  for (const c of ctrls) {
    if (c.light_ring) { const lr = c.light_ring; const m = lathe([[lr.inner_dia / 2, 0], [lr.outer_dia / 2, 0], [lr.outer_dia / 2, lr.h * 0.6], [lr.outer_dia / 2 - 0.6, lr.h], [lr.inner_dia / 2, lr.h]], lr.lit ? litMat(lr.color, 1.1) : std({ color: 0x5a5a5a }), 96);
      m.position.set(X(c.x), 0, c.y); panel.add(m); }
    if (c.cap && c.type === 'encoder') { const cd = c.cap.dia / 2; const m = lathe([[0, 0], [cd, 0], [cd, 0.6], [cd - 0.5, 1.0], [0, 1.1]], std({ color: c.cap.color, roughness: 0.32, metalness: 0.75 }), 64);
      m.position.set(X(c.x), (c.h || 12) - 0.05, c.y); panel.add(m); }
  }

  // ---------- 5. key details ----------
  const white = std({ color: 0xececec, roughness: 0.6, emissive: 0x404040 });
  const tri = (s) => { const t = new THREE.Shape(); t.moveTo(0, 0); t.lineTo(-s, 0); t.lineTo(0, s); t.closePath(); return new THREE.ShapeGeometry(t).rotateX(-Math.PI / 2); };
  for (const c of ctrls) {
    if (c.corner_mark && c.w) { const m = new THREE.Mesh(tri(c.corner_mark.size_mm || 2.2), white); m.position.set(X(c.x + c.w / 2 - 0.5), (c.h || 3) + 0.04, c.y + c.d / 2 - 0.5); panel.add(m); }
    if (c.lit_bar) { const b = c.lit_bar; const m = new THREE.Mesh(new THREE.PlaneGeometry(b.w, b.d).rotateX(-Math.PI / 2), litMat(b.color, 0.9)); m.position.set(X(c.x), (c.h || 3) + 0.04, c.y + b.dy); panel.add(m); }
    if (c.corner_number && c.w) { const cv = document.createElement('canvas'); cv.width = cv.height = 64; const x = cv.getContext('2d'); x.fillStyle = 'rgba(20,20,24,0.75)'; x.font = '600 44px "Barlow Condensed", "Arial Narrow", sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(c.corner_number, 32, 34);
      const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(3, 3).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false }));
      m.position.set(X(c.x + c.w / 2 - 2.2), (c.h || 3) + 0.05, c.y + c.d / 2 - 2.2); panel.add(m); }
    if (c.type === 'paddle_lever' && c.cap && c.cap.ridges) { const rm = std({ color: new THREE.Color(c.cap.color).multiplyScalar(1.35), roughness: 0.4, metalness: 0.5 });
      for (let k = 0; k < c.cap.ridges; k++) { const m = new THREE.Mesh(new THREE.BoxGeometry(c.w - 3, 0.7, 1.1), rm); m.position.set(X(c.x), (c.h || 8) + 0.3, c.y - c.d * 0.25 + k * c.d * 0.25); panel.add(m); } }
  }

  // ---------- 6. brushing on the plates ----------
  const topM = panel.children.find((ch) => ch.isMesh && ch.geometry && ch.geometry.type === 'ShapeGeometry' && ch.material && ch.material.map && ch.material.map.image && ch.material.map.image.getContext);
  if (topM) { const cv = topM.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; let seed = 11; const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
    const areas = (dossier.body.modules || []).filter((m) => /deck|mixer_upper/.test(m.id)).map((m) => (m.id.startsWith('deck') ? [m.rect[0], m.rect[1], m.rect[2], 221.2] : m.rect));
    x.save(); x.setTransform(1, 0, 0, 1, 0, 0);
    for (const [x0, y0, x1, y1] of areas) for (let py = Math.round(y0 * S); py < y1 * S; py += 1) { const a = rnd(); if (a < 0.45) continue;
      x.fillStyle = a > 0.8 ? `rgba(255,255,255,${0.025 + 0.03 * rnd()})` : `rgba(0,0,0,${0.03 + 0.03 * rnd()})`; const s0 = x0 * S + rnd() * 40, s1 = x1 * S - rnd() * 40; x.fillRect(s0, py, s1 - s0, 1); }
    x.restore(); topM.material.map.needsUpdate = true;
    // the plates are dark satin: a weaker specular keeps the blacks black under the viewer's bright room environment
    const old = topM.material; topM.material = new THREE.MeshPhysicalMaterial({ map: old.map, roughness: 0.55, metalness: 0.0, specularIntensity: 0.18 }); old.dispose(); }
}
