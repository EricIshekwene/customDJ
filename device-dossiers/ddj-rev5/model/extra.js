// Device-specific shapes for the battle-style 2-channel controller.
// The engine draws everything else from dossier.json. This file adds what the engine has no part for yet:
//  1. the body: a lofted shell with chamfered plan corners, an end-wall bottom chamfer and a top chamfer down from the
//     720 x 352 mm top plate (body.measured.end_profile_uz, front_profile_yz, plan_corner_chamfer_mm), with the top print
//     and the face prints clipped to it;
//  2. the mixer upper plate raised 1.5 mm (body.mixer_upper_outline), brushed grain on the upper plates;
//  3. the jog wheels: lathe rim from profile_rz, 24 oval dimples and 24 dots on the slope, a gloss grooved top, the fixed
//     silver ring around it and our own centre display (deck number, tick ring, playhead marker).
// All sizes come from the dossier.
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const B = d.body; const meas = B.measured || {}; const E = B.engine || {};
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const lerpProfile = (pts, z) => { // pts: [[inset, z], ...] sorted by z
    if (z <= pts[0][1]) return pts[0][0]; for (let i = 0; i < pts.length - 1; i++) { const [a, za] = pts[i], [b, zb] = pts[i + 1]; if (z >= za && z <= zb) return zb === za ? b : a + (b - a) * (z - za) / (zb - za); }
    return pts[pts.length - 1][0]; };

  // ---------------------------------------------------------------- 1. body shell
  const endP = (meas.end_profile_uz || {}).points || [[0, FOOT], [0, TOP]];
  const frP = (meas.front_profile_yz || {}).points || [[0, FOOT], [0, TOP]];
  const pc = (meas.plan_corner_chamfer_mm || {}).v || [19, 17];
  const zs = [...new Set([...endP.map((p) => p[1]), ...frP.map((p) => p[1])])].sort((a, b) => a - b);
  const octo = (e, f) => { const g = (e + f) * 0.423; const cx = Math.max(1, pc[0] + g - e - f), cy = Math.max(1, pc[1] + g - e - f);
    return [[e + cx, f], [W - e - cx, f], [W - e, f + cy], [W - e, D - f - cy], [W - e - cx, D - f], [e + cx, D - f], [e, D - f - cy], [e, f + cy]]; };
  const rings = zs.map((z) => ({ z, pts: octo(lerpProfile(endP, z), lerpProfile(frP, z)) }));
  const pos = []; const P3 = (p, z) => [X(p[0]), z, Z(p[1])];
  const tri = (a, b, c) => pos.push(...a, ...b, ...c);
  for (let k = 0; k < rings.length - 1; k++) { const A = rings[k], Bq = rings[k + 1];
    for (let i = 0; i < 8; i++) { const j = (i + 1) % 8; const a = P3(A.pts[i], A.z), b = P3(A.pts[j], A.z), c = P3(Bq.pts[j], Bq.z), e = P3(Bq.pts[i], Bq.z); tri(a, e, c); tri(a, c, b); } }
  const cap = (R, up) => { const cx = X(W / 2), cz = Z(D / 2); for (let i = 0; i < 8; i++) { const j = (i + 1) % 8; const a = P3(R.pts[i], R.z), b = P3(R.pts[j], R.z), m = [cx, R.z, cz]; if (up) tri(m, b, a); else tri(m, a, b); } };
  cap(rings[0], false); cap(rings[rings.length - 1], true);
  const shellGeo = new THREE.BufferGeometry(); shellGeo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); shellGeo.computeVertexNormals();
  const body = group.children.find((m) => { if (!m.isMesh || !m.geometry) return false; m.geometry.computeBoundingBox(); const s = new THREE.Vector3(); m.geometry.boundingBox.getSize(s);
    return Math.abs(s.x - W) < 0.5 && Math.abs(s.z - D) < 0.5 && s.y > 20; });
  const bodyMat = body ? body.material : std({ color: E.body_color || '#1b1b1c', roughness: 0.85 });
  if (body) { body.geometry.dispose(); body.geometry = shellGeo; body.position.set(0, 0, 0); body.rotation.set(0, 0, 0); body.scale.set(1, 1, 1); }
  else { const m = new THREE.Mesh(shellGeo, bodyMat); m.castShadow = true; m.receiveShadow = true; group.add(m); }

  // top print: clip to the top plate (inset 8 / 5 mm, corner chamfer 10.5 mm)
  const tf = (meas.top_face_mm || {}).v || [W, D]; const ti = [(W - tf[0]) / 2, (D - tf[1]) / 2]; const tc = (meas.top_face_corner_chamfer_mm || {}).v || 10;
  const topPoly = [[ti[0] + tc, ti[1]], [W - ti[0] - tc, ti[1]], [W - ti[0], ti[1] + tc], [W - ti[0], D - ti[1] - tc], [W - ti[0] - tc, D - ti[1]], [ti[0] + tc, D - ti[1]], [ti[0], D - ti[1] - tc], [ti[0], ti[1] + tc]];
  const shapeOf = (pts) => new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x - W / 2, D / 2 - y)));
  const mapUV = (g) => { const uv = g.attributes.uv, p = g.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / W + 0.5, p.getY(i) / D + 0.5); };
  const topMesh = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.material.map.image && m.material.map.image.width >= W * 4 && m.geometry.type === 'ShapeGeometry');
  if (topMesh) { const g = new THREE.ShapeGeometry(shapeOf(topPoly)); mapUV(g); g.rotateX(-Math.PI / 2); topMesh.geometry.dispose(); topMesh.geometry = g; }

  // ---------------------------------------------------------------- 2. top print edits: brushed grain, raised mixer plate
  const outline = (B.mixer_upper_outline || {}).points;
  if (topMesh) {
    const cv = topMesh.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0);
    const path = (pts) => { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.closePath(); };
    const upperCol = (B.modules || []).find((m) => m.id === 'mixer_upper')?.color || '#1f1f21';
    if (outline) { // the tongue round SHIFT belongs to the dark upper plate: recolour lower-plate pixels inside it, keep the prints
      const lowerCol = (B.modules || []).find((m) => m.id === 'mixer_lower')?.color || '#1a1a1c';
      const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)); const lc = hex(lowerCol), uc = hex(upperCol);
      const inPoly = (px, py) => { let c = false; for (let i = 0, j = outline.length - 1; i < outline.length; j = i++) { const [xi, yi] = outline[i], [xj, yj] = outline[j]; if ((yi > py) !== (yj > py) && px < ((xj - xi) * (py - yi)) / (yj - yi) + xi) c = !c; } return c; };
      const xs = outline.map((p) => p[0]), ys = outline.map((p) => p[1]); const bx0 = Math.floor(Math.min(...xs) * S), bx1 = Math.ceil(Math.max(...xs) * S), by0 = Math.floor(Math.min(...ys) * S), by1 = Math.ceil(Math.max(...ys) * S);
      const id = x.getImageData(bx0, by0, bx1 - bx0, by1 - by0), a = id.data;
      for (let j = 0; j < by1 - by0; j++) for (let i = 0; i < bx1 - bx0; i++) {
        const k = 4 * (j * (bx1 - bx0) + i); if (Math.abs(a[k] - lc[0]) > 10 || Math.abs(a[k + 1] - lc[1]) > 10 || Math.abs(a[k + 2] - lc[2]) > 10) continue;
        if (!inPoly((bx0 + i + 0.5) / S, (by0 + j + 0.5) / S)) continue; a[k] = uc[0]; a[k + 1] = uc[1]; a[k + 2] = uc[2];
      }
      x.putImageData(id, bx0, by0);
    }
    const uppers = (B.modules || []).filter((m) => /upper/.test(m.id)).map((m) => m.rect);
    let s = 11; const rnd = () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
    x.save(); x.beginPath(); for (const r of uppers) x.rect(r[0], r[1], r[2] - r[0], r[3] - r[1]); if (outline) { outline.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.closePath(); } x.clip('nonzero');
    x.globalCompositeOperation = 'lighten';
    for (let i = 0; i < 3000; i++) { const yy = 6 + rnd() * 143, x0 = rnd() * W, len = 20 + rnd() * 140, g = 40 + Math.floor(rnd() * 16); x.globalAlpha = 0.3 + rnd() * 0.5; x.fillStyle = `rgb(${g},${g},${g + 2})`; x.fillRect(x0, yy, len, 0.12 + rnd() * 0.18); }
    x.restore(); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over';
    // put back the dark recesses and slots the grain lightened
    for (const p of d.top_panel.panels_and_prints || []) if (p.kind === 'recess' && p.rect) { const R = p.rect, r = p.r || 0; x.fillStyle = p.color; x.beginPath(); x.roundRect(R[0], R[1], R[2] - R[0], R[3] - R[1], r); x.fill(); }
    for (const p of d.top_panel.panels_and_prints || []) if (p.kind === 'printed_text' && /\.bpm_/.test(p.id)) { const R = p.rect; x.fillStyle = p.color; x.font = `600 ${p.text_size || 2.6}px sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(p.text, (R[0] + R[2]) / 2, (R[1] + R[3]) / 2); }
    for (const p of d.top_panel.panels_and_prints || []) if (p.kind === 'printed_box' && /\.bar$/.test(p.id)) { const R = p.rect; x.fillStyle = p.color; x.fillRect(R[0], R[1], R[2] - R[0], R[3] - R[1]); x.fillStyle = '#141416'; x.font = '600 1.7px sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(p.text, (R[0] + R[2]) / 2, (R[1] + R[3]) / 2 + 0.1); }
    for (const c of d.top_panel.controls) if (c.type === 'pitch_fader' && c.slot && 'x0' in c.slot) { const sl = c.slot; x.fillStyle = '#030304'; x.beginPath(); x.roundRect(sl.x0, sl.y - sl.w / 2, sl.x1 - sl.x0, sl.w, sl.w / 2); x.fill(); }
    // plate seams (the engine draws straight seams; the mixer upper edge follows the tongue)
    if (outline) { x.strokeStyle = '#060607'; x.lineWidth = 1.0; x.beginPath(); outline.slice(1, -1).forEach(([a, b], i) => (i ? x.lineTo(a, b + 0.5) : x.moveTo(a, b + 0.5))); x.stroke(); }
    x.restore(); topMesh.material.map.needsUpdate = true;
  }
  const up = ((meas.mixer_upper_plate_above_desk_mm || {}).v || TOP) - TOP;
  if (outline && topMesh && up > 0) { // raised plate carrying the same print
    const g = new THREE.ExtrudeGeometry(shapeOf(outline), { depth: up, bevelEnabled: false, curveSegments: 4 }); mapUV(g); g.rotateX(-Math.PI / 2);
    const capMat = topMesh.material; const sideMat = std({ color: 0x0e0e0f, roughness: 0.5, metalness: 0.4 });
    const m = new THREE.Mesh(g, [capMat, sideMat]); m.position.set(0, 0.02, D / 2); m.receiveShadow = true; m.castShadow = true; panel.add(m);
  }

  // ---------------------------------------------------------------- 3. jog wheels
  const lathe = (pts, mat, seg = 192) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const silver = std({ color: 0xcfd0d3, roughness: 0.3, metalness: 0.9, side: THREE.DoubleSide });
  const rimMat = std({ color: 0x2c2c2e, roughness: 0.55, metalness: 0.25, side: THREE.DoubleSide });
  const dimpleRim = std({ color: 0x3b3b3e, roughness: 0.45, metalness: 0.3 });
  const dimpleIn = std({ color: 0x121213, roughness: 0.7, metalness: 0.1 });
  const grooveTex = (rTop, g0, g1, ringsR) => { const n = 2048, cv = canvas(n, n), x = cv.getContext('2d'), s = n / (2 * rTop);
    x.fillStyle = '#08080a'; x.fillRect(0, 0, n, n);
    for (let r = g0; r <= g1 + 0.01; r += 0.5) { const major = Math.abs((r - g0) - Math.round(r - g0)) < 0.01;
      x.strokeStyle = major ? 'rgba(52,52,56,0.95)' : 'rgba(20,20,23,0.8)'; x.lineWidth = (major ? 0.22 : 0.15) * s; x.beginPath(); x.arc(n / 2, n / 2, r * s, 0, 7); x.stroke(); }
    for (const r of ringsR) { x.strokeStyle = 'rgba(70,70,74,0.9)'; x.lineWidth = 0.25 * s; x.beginPath(); x.arc(n / 2, n / 2, r * s, 0, 7); x.stroke(); }
    return tex(cv); };
  const centreTex = (rr, cen) => { const n = 1024, cv = canvas(n, n), x = cv.getContext('2d'), s = n / (2 * rr), c0 = n / 2;
    x.fillStyle = '#0b0b0d'; x.fillRect(0, 0, n, n);
    // knurled outer ring
    for (let a = 0; a < 360; a += 1.5) { const t = a * Math.PI / 180; x.strokeStyle = 'rgba(70,70,76,0.8)'; x.lineWidth = 0.18 * s; x.beginPath(); x.moveTo(c0 + Math.cos(t) * 29.6 * s, c0 + Math.sin(t) * 29.6 * s); x.lineTo(c0 + Math.cos(t) * (rr - 0.4) * s, c0 + Math.sin(t) * (rr - 0.4) * s); x.stroke(); }
    x.fillStyle = '#060608'; x.beginPath(); x.arc(c0, c0, 29.2 * s, 0, 7); x.fill();
    const [t0, t1] = cen.ticks_r || [12.8, 28.6];
    for (let a = 0; a < 360; a += 3) { const t = a * Math.PI / 180; x.strokeStyle = 'rgba(150,150,158,0.75)'; x.lineWidth = 0.22 * s; x.beginPath(); x.moveTo(c0 + Math.cos(t) * (t0 + 3) * s, c0 + Math.sin(t) * (t0 + 3) * s); x.lineTo(c0 + Math.cos(t) * t1 * s, c0 + Math.sin(t) * t1 * s); x.stroke(); }
    const mk = cen.marker || { angle_deg: 140, color: '#ff3b30' }; // playhead marker: a short red wedge (screen angle, 0 = right, counter-clockwise seen from above)
    for (let i = -2; i <= 2; i++) { const t = -(mk.angle_deg + i * 2.2) * Math.PI / 180; x.strokeStyle = mk.color; x.lineWidth = 0.7 * s; x.beginPath(); x.moveTo(c0 + Math.cos(t) * (t0 + 4) * s, c0 + Math.sin(t) * (t0 + 4) * s); x.lineTo(c0 + Math.cos(t) * (t1 - 0.5) * s, c0 + Math.sin(t) * (t1 - 0.5) * s); x.stroke(); }
    x.fillStyle = '#050506'; x.beginPath(); x.arc(c0, c0, (t0 + 1.2) * s, 0, 7); x.fill();
    x.strokeStyle = '#e8e8ec'; x.lineWidth = 0.5 * s; const rr2 = (cen.ring_dia || 28) / 2;
    for (let q = 0; q < 4; q++) { const a0 = (q * 90 + 12) * Math.PI / 180, a1 = (q * 90 + 78) * Math.PI / 180; x.beginPath(); x.arc(c0, c0, rr2 * s, a0, a1); x.stroke(); }
    const T = cen.text || ['1', 'DECK', '3']; x.textAlign = 'center'; x.textBaseline = 'middle';
    x.fillStyle = '#f2f2f4'; x.font = `600 ${5.2 * s}px sans-serif`; x.fillText(T[0], c0, c0 - 6.2 * s);
    x.font = `600 ${2.2 * s}px sans-serif`; x.fillText(T[1], c0, c0 + 0.2 * s);
    x.fillStyle = '#ff3b30'; x.font = `600 ${5.2 * s}px sans-serif`; x.fillText(T[2], c0, c0 + 6.4 * s);
    return tex(cv); };
  for (const c of d.top_panel.controls) {
    if (c.type !== 'jog_wheel' || !c.profile_rz) continue;
    const host = panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01);
    if (host) while (host.children.length) host.remove(host.children[0]);
    const o = host || new THREE.Group(); if (!host) { o.position.set(X(c.x), 0, c.y); panel.add(o); }
    const prof = c.profile_rz; const rTop = prof[prof.length - 1][0]; const h = c.h || prof[prof.length - 1][1];
    // rim: foot, 45-degree slope, step, then the top plate edge
    const slope = prof.filter(([r]) => r >= 86.9 - 0.01); const step = prof.filter(([r]) => r <= 86.9 + 0.01);
    o.add(lathe([[prof[0][0] - 2, 0], ...slope], rimMat));
    o.add(lathe(step, std({ color: 0x1a1a1c, roughness: 0.35, metalness: 0.3, side: THREE.DoubleSide })));
    const zAt = (r) => { for (let i = 0; i < prof.length - 1; i++) { const [ra, za] = prof[i], [rb, zb] = prof[i + 1]; if (r <= ra && r >= rb) return ra === rb ? zb : za + (zb - za) * (ra - r) / (ra - rb); } return h; };
    // dimples: oval scoops on the slope (outer rim lighter, inner dark), and small dots between them
    const dm = c.dimples || { count: 24, r: 94.8, outer_mm: [17.96, 12.73], inner_mm: [11.99, 8.48] };
    const ang = Math.atan2(zAt(dm.r - 3) - zAt(dm.r + 3), 6); // slope angle
    const q = new THREE.Quaternion(), m4 = new THREE.Matrix4(); const disc = new THREE.CircleGeometry(0.5, 32);
    const place = (im, n, r, off, sx, sy, lift) => { for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2 + off;
        const nrm = new THREE.Vector3(Math.cos(a) * Math.sin(ang), Math.cos(ang), Math.sin(a) * Math.sin(ang)).normalize();
        const tang = new THREE.Vector3(-Math.sin(a), 0, Math.cos(a)); const bit = new THREE.Vector3().crossVectors(nrm, tang).normalize();
        const basis = new THREE.Matrix4().makeBasis(tang, bit, nrm); q.setFromRotationMatrix(basis);
        m4.compose(new THREE.Vector3(r * Math.cos(a), zAt(r), r * Math.sin(a)).addScaledVector(nrm, lift), q, new THREE.Vector3(sx, sy, 1)); im.setMatrixAt(i, m4); } o.add(im); };
    // disc axes: x along the rim (tangential size as drawn), y up the slope (plan radial size / cos(slope))
    place(new THREE.InstancedMesh(disc, dimpleRim, dm.count), dm.count, dm.r, 0, dm.outer_mm[0] * 0.98, dm.outer_mm[1] * 0.98 / Math.cos(ang), 0.05);
    place(new THREE.InstancedMesh(disc, dimpleIn, dm.count), dm.count, dm.r - 0.4, 0, dm.inner_mm[0] * 1.15, dm.inner_mm[1] * 1.15 / Math.cos(ang), 0.09);
    const dt = dm.dots || { count: 24, r: 90.0, offset_deg: 7.5 };
    place(new THREE.InstancedMesh(new THREE.CircleGeometry(0.5, 16), std({ color: 0x0e0e10, roughness: 0.6 }), dt.count), dt.count, dt.r, dt.offset_deg * Math.PI / 180, 2.6, 2.6 / Math.cos(ang), 0.05);
    // gloss grooved top
    const gr = c.grooves || { dia0: 96.13, dia1: 162.13 };
    const topMat = new THREE.MeshPhysicalMaterial({ color: 0x7a7a7a, map: grooveTex(rTop, gr.dia0 / 2, gr.dia1 / 2, (c.rings_dia || []).map((v) => v / 2)), roughness: 0.55, metalness: 0.0, clearcoat: 0.25, clearcoatRoughness: 0.4 });
    const top = new THREE.Mesh(new THREE.CircleGeometry(rTop, 192), topMat); top.rotation.x = -Math.PI / 2; top.position.y = h + 0.01; o.add(top);
    const gUV = top.geometry.attributes.uv, gP = top.geometry.attributes.position; for (let i = 0; i < gUV.count; i++) gUV.setXY(i, 0.5 + gP.getX(i) / (2 * rTop), 0.5 + gP.getY(i) / (2 * rTop));
    // centre display (fixed): our own content
    const cen = c.centre || {}; const rc = (cen.dia || 73.6) / 2;
    const cd = new THREE.Mesh(new THREE.CircleGeometry(rc, 128), new THREE.MeshBasicMaterial({ map: centreTex(rc, cen), toneMapped: false })); cd.rotation.x = -Math.PI / 2; cd.position.y = h + 0.06; o.add(cd);
    o.add(lathe([[rc, h + 0.02], [rc + 0.6, h + 0.02], [rc + 0.6, h + 0.3], [rc, h + 0.3]], std({ color: 0x2a2a2d, roughness: 0.4, metalness: 0.5 }), 128));
    // fixed silver ring on the plate (raised), with the JOG SKIP label
    const fr = c.fixed_ring; if (fr) { const r0 = fr.inner_dia / 2, r1 = fr.outer_dia / 2, zr = fr.z_above_plate || 1.5;
      const ring = lathe([[r0 - 0.3, 0], [r0, zr], [r1, zr], [r1 + 0.6, 0]], silver, 240); o.add(ring);
      const sk = (d.top_panel.panels_and_prints || []).find((p) => p.kind === 'printed_arc' && Math.abs(p.centre[0] - c.x) < 0.5 && Math.abs(p.centre[1] - c.y) < 0.5);
      if (sk) { const n0 = 512, n1 = 64, cv = canvas(n0, n1), x = cv.getContext('2d'); x.fillStyle = '#26262a'; x.fillRect(0, 0, n0, n1);
        x.fillStyle = '#d6d7da'; x.font = '600 40px sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('<  ' + (sk.text || '') + '  >', n0 / 2, n1 / 2 + 2);
        const a0 = sk.from_deg * Math.PI / 180, a1 = sk.to_deg * Math.PI / 180; const rm = sk.r, wv = (sk.line_mm || 2.6) / 2;
        const lab = new THREE.Mesh(new THREE.RingGeometry(rm - wv, rm + wv, 24, 1, -a1, a1 - a0), new THREE.MeshStandardMaterial({ map: tex(cv), roughness: 0.6 }));
        const lu = lab.geometry.attributes.uv, lp = lab.geometry.attributes.position; for (let i = 0; i < lu.count; i++) { const px = lp.getX(i), py = lp.getY(i); const t = (Math.atan2(py, px) + a1) / (a1 - a0); const rr = Math.hypot(px, py); lu.setXY(i, 1 - t, (rr - (rm - wv)) / (2 * wv)); }
        lab.rotation.x = -Math.PI / 2; lab.position.y = zr + 0.03; o.add(lab); } }
    o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  }

  // PLAY/PAUSE: wide chrome bezel (rings.bezel) and a small lit icon on the dark cap (c.icon)
  for (const c of d.top_panel.controls) {
    if (!(c.type === 'button' && c.icon && c.rings)) continue;
    const host = panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01); if (!host) continue;
    const h = c.h || 1.5; const rb = c.rings.bezel / 2, ro = c.rings.opening / 2;
    host.add(lathe([[ro, 0], [rb, 0], [rb, 0.9], [rb - 0.8, 1.6], [ro + 0.3, 1.8], [ro, 1.4]], std({ color: 0xd6d7da, roughness: 0.22, metalness: 0.95 }), 96));
    const n = 256, cv = canvas(n, n), x = cv.getContext('2d'); x.fillStyle = '#000'; x.fillRect(0, 0, n, n); const s = n / c.dia * (c.icon.size_mm || 8) / 2;
    x.fillStyle = c.icon.color || '#3ce07a'; const cx = n / 2, cy = n / 2;
    x.beginPath(); x.moveTo(cx - s * 0.95, cy - s * 0.55); x.lineTo(cx - s * 0.05, cy); x.lineTo(cx - s * 0.95, cy + s * 0.55); x.closePath(); x.fill();
    x.fillRect(cx + s * 0.2, cy - s * 0.55, s * 0.22, s * 1.1); x.fillRect(cx + s * 0.6, cy - s * 0.55, s * 0.22, s * 1.1);
    const t = tex(cv); const f = new THREE.Mesh(new THREE.CircleGeometry(c.dia / 2 - 0.6, 64), new THREE.MeshStandardMaterial({ color: 0xffffff, map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: 0.9, roughness: 0.5, transparent: true, alphaMap: null }));
    f.material.blending = THREE.AdditiveBlending; f.rotation.x = -Math.PI / 2; f.position.y = h + 0.03; host.add(f);
  }

  // ---------------------------------------------------------------- 4. clip the face prints to the flat walls
  const r = (B.silhouette_top || {}).corner_radius_mm?.v ?? 2;
  const zWallLo = (fr) => fr ? (frP.find((p) => p[0] === 0) || [0, FOOT])[1] : (endP.find((p) => p[0] === 0) || [0, 10.19])[1];
  const zWallHi = (fr) => { const pts = (fr ? frP : endP).filter((p) => p[0] === 0); return pts.length ? pts[pts.length - 1][1] : TOP; };
  for (const m of group.children) {
    if (!(m.isMesh && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map)) continue;
    const pw = m.geometry.parameters.width, ph = m.geometry.parameters.height; const zmid = m.position.y;
    const isFR = Math.abs(pw - (W - 2 * r)) < 0.5; const span = isFR ? W : D; const cut = isFR ? pc[0] : pc[1];
    const u0 = -pw / 2 + Math.max(0, cut + 0.5 - r), u1 = pw / 2 - Math.max(0, cut + 0.5 - r);
    const z0 = Math.max(zmid - ph / 2, zWallLo(isFR) + 0.2) - zmid, z1 = Math.min(zmid + ph / 2, zWallHi(isFR) - 0.2) - zmid;
    const g2 = new THREE.ShapeGeometry(new THREE.Shape([new THREE.Vector2(u0, z0), new THREE.Vector2(u1, z0), new THREE.Vector2(u1, z1), new THREE.Vector2(u0, z1)]));
    const uv = g2.attributes.uv, P = g2.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (P.getX(i) + pw / 2) / pw, (P.getY(i) + ph / 2) / ph);
    m.geometry.dispose(); m.geometry = g2; void span;
  }
  // face icons (power, lock) that the engine's face print does not draw: paint them on the rear face texture
  const rearIcons = ((d.rear_panel || {}).prints || []).filter((p) => p.kind === 'printed_icon');
  const rearPlane = group.children.find((m) => m.isMesh && m.material && m.material.map && m.material.map.image && m.position.z < -D / 2 + 0.5 && Math.abs(m.rotation.y) > 3);
  if (rearIcons.length && rearPlane) { const cv = rearPlane.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; const zTop = TOP;
    x.save(); x.setTransform(S, 0, 0, S, 0, 0); x.strokeStyle = (E.legend_color || '#e4e5e8'); x.lineWidth = 0.45; x.lineCap = 'round';
    for (const p of rearIcons) { const u = p.x_rear_view, yy = zTop - p.z, rr = (p.size || 3.5) / 2;
      if (p.icon === 'power') { x.beginPath(); x.arc(u, yy, rr, -Math.PI / 2 + 0.6, -Math.PI / 2 - 0.6 + 2 * Math.PI); x.stroke(); x.beginPath(); x.moveTo(u, yy - rr - 0.3); x.lineTo(u, yy - 0.2); x.stroke(); }
      if (p.icon === 'lock') { x.strokeRect(u - rr * 0.7, yy - rr * 0.1, rr * 1.4, rr * 1.0); x.beginPath(); x.arc(u, yy - rr * 0.1, rr * 0.5, Math.PI, 0); x.stroke(); } }
    x.restore(); rearPlane.material.map.needsUpdate = true; }

  // grip recess: a shadow line under the top of each end-wall recess
  for (const si of B.side_insets || []) { const s = si.face === 'left' ? -1 : 1;
    const lip = new THREE.Mesh(new THREE.BoxGeometry(0.4, 0.8, si.y1 - si.y0), std({ color: 0x050506, roughness: 0.9 })); lip.position.set(s * (W / 2 + 0.12), si.z1 - 0.4, Z((si.y0 + si.y1) / 2)); group.add(lip); }
}

if (typeof window !== 'undefined') window.__EXTEND__ = extend;
