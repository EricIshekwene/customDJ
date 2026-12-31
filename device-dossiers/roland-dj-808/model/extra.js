// Device-specific shapes for the 4-deck controller with a drum machine (roland-dj-808).
// The engine draws everything else from dossier.json. This file adds what the engine has no part for yet:
//  1. the jog: slanted knurl ribs on the sloped rim, the translucent lit ring and the raised silver bezel at the
//     panel, and the centre target rings on the dark centre disc (sizes from the jog control: lit_ring, bezel);
//  2. the end walls' lower chamfer (vertical to z 28, then in by 12.4 mm) with the front / rear prints clipped to it
//     (body.measured.end_chamfer);
//  3. the front slide switches with the lever where the maker render shows it (front_panel controls: lever_x);
//  4. the two rear cord hooks (rear_panel controls with style cord_hook).
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const B = d.body;
  const lathe = (pts, mat, seg = 200) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const black = std({ color: 0x141416, roughness: 0.55, metalness: 0.1 });

  // ---------------------------------------------------------------- 1. jogs
  const silver = std({ color: 0xc9cbcf, roughness: 0.35, metalness: 0.75 });
  const ribMat = std({ color: 0x232426, roughness: 0.5, metalness: 0.15 });
  const lineMat = std({ color: 0x3a3c40, roughness: 0.5 });
  for (const c of d.top_panel.controls.filter((c) => c.type === 'jog_wheel')) {
    const g = new THREE.Group(); g.position.set(X(c.x), 0, c.y); panel.add(g);
    const R = c.dia / 2, RT = c.top_dia / 2, h = c.h;
    // knurl ribs on the cone between (R - 0.3, 0.35 h) and (RT + 0.6, h - 0.4), as in the engine's rim profile
    const p0 = [R - 0.3, h * 0.35], p1 = [RT + 0.6, h - 0.4]; const dr = p1[0] - p0[0], dy = p1[1] - p0[1];
    const L = Math.hypot(dr, dy) - 0.6, th = Math.atan2(-dr, dy); const n = 132;
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.7, L, 1.05), ribMat, n); const o = new THREE.Object3D();
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; const rm = (p0[0] + p1[0]) / 2 + Math.cos(th) * 0.3, ym = (p0[1] + p1[1]) / 2 + Math.sin(th) * 0.3;
      o.position.set(rm * Math.cos(a), ym, rm * Math.sin(a)); o.rotation.set(0, -a, 0); o.rotateZ(th); o.rotateX(0.22); o.updateMatrix(); im.setMatrixAt(i, o.matrix); }
    g.add(im);
    // translucent lit ring and silver bezel at the panel
    if (c.lit_ring) { const lr = c.lit_ring; const m = new THREE.Mesh(new THREE.RingGeometry(lr.inner_dia / 2, lr.outer_dia / 2, 200), std({ color: 0x1d5f33, emissive: new THREE.Color(lr.color), emissiveIntensity: 0.55, roughness: 0.3 }));
      m.rotation.x = -Math.PI / 2; m.position.y = 0.35; g.add(m);
      g.add(lathe([[lr.inner_dia / 2 - 0.05, 0], [lr.inner_dia / 2 - 0.05, 0.34], [lr.outer_dia / 2, 0.34], [lr.outer_dia / 2, 0]], std({ color: 0x173d24, roughness: 0.3 }))); }
    if (c.bezel) { const bz = c.bezel; const r0 = bz.inner_dia / 2, r1 = bz.outer_dia / 2; g.add(lathe([[r0, 0], [r0, 1.0], [r0 + 0.5, 1.35], [r1 - 0.4, 1.35], [r1, 0.9], [r1, 0]], silver)); }
    // centre disc: target rings and a small cap
    const yTop = h + 0.82;
    for (const [a0, a1] of [[6.6, 7.1], [12.6, 13.1], [30.4, 31.0]]) { const m = new THREE.Mesh(new THREE.RingGeometry(a0, a1, 96), lineMat); m.rotation.x = -Math.PI / 2; m.position.y = yTop; g.add(m); }
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(5.8, 5.8, 0.4, 48), std({ color: 0x1c1d20, roughness: 0.4 })); cap.position.y = yTop + 0.1; g.add(cap);
    for (let i = 0; i < 4; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.05, 4.2), lineMat); const a = i * Math.PI / 2 + Math.PI / 4; b.position.set(9.8 * Math.cos(a), yTop, 9.8 * Math.sin(a)); b.rotation.y = -a; g.add(b); }
  }

  // ---------------------------------------------------------------- 2. end chamfer on the body and clipped face prints
  const ch = (B.measured || {}).end_chamfer;
  if (ch) {
    const zc = ch.vertical_to_z, inset = ch.bottom_inset_mm, zb = ch.at_z; const rt = (B.measured.top_edge_round_mm || {}).v || 3;
    const xAt = (z) => W / 2 - inset + inset * (z - zb) / (zc - zb);
    const body = group.children.find((m) => { if (!m.isMesh || m.geometry.type === 'PlaneGeometry') return false; m.geometry.computeBoundingBox(); const s = new THREE.Vector3(); m.geometry.boundingBox.getSize(s);
      return Math.abs(s.x - W) < 0.5 && Math.abs(s.z - D) < 0.5 && s.y > 20; });
    if (body) {
      const sh = new THREE.Shape(); sh.moveTo(-(W / 2 - inset), zb); sh.lineTo(W / 2 - inset, zb); sh.lineTo(W / 2, zc); sh.lineTo(W / 2, TOP - rt);
      sh.quadraticCurveTo(W / 2, TOP, W / 2 - rt, TOP); sh.lineTo(-W / 2 + rt, TOP); sh.quadraticCurveTo(-W / 2, TOP, -W / 2, TOP - rt); sh.lineTo(-W / 2, zc); sh.closePath();
      const bev = 1.2; const geo = new THREE.ExtrudeGeometry(sh, { depth: D - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelOffset: -bev, bevelSegments: 3, curveSegments: 8 });
      geo.translate(0, 0, -(D - 2 * bev) / 2); body.geometry.dispose(); body.geometry = geo; body.position.set(0, 0, 0); body.scale.set(1, 1, 1);
    }
    const rc = ((B.silhouette_top || {}).corner_radius_mm || {}).v || 3;
    for (const m of group.children) {
      if (!(m.isMesh && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map)) continue;
      const pw = m.geometry.parameters.width, ph = m.geometry.parameters.height; const zmid = m.position.y; const zlo = zmid - ph / 2, zhi = zmid + ph / 2;
      if (Math.abs(pw - (W - 2 * rc)) > 0.5) continue;
      const xl = pw / 2; const zStar = zb + (xl - (W / 2 - inset)) * (zc - zb) / inset; const xbot = xAt(zlo) - 0.4;
      const pts = [[-xl, zhi], [xl, zhi], [xl, zStar], [xbot, zlo], [-xbot, zlo], [-xl, zStar]];
      const shp = new THREE.Shape(pts.map(([a, b]) => new THREE.Vector2(a, b - zmid))); const g2 = new THREE.ShapeGeometry(shp);
      const uv = g2.attributes.uv, P = g2.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (P.getX(i) + pw / 2) / pw, (P.getY(i) + ph / 2) / ph);
      m.geometry.dispose(); m.geometry = g2;
    }
  }

  // ---------------------------------------------------------------- 3. front slide switches (lever at lever_x)
  const near = (a, b) => Math.abs(a - b) < 0.05;
  const leverMat = std({ color: 0x2a2b2e, roughness: 0.45 }); const white = std({ color: 0xe8e8ea, roughness: 0.5 });
  for (const c of (d.front_panel || {}).controls || []) {
    if (c.type !== 'switch' || !/horizontal/.test(c.style || '')) continue;
    const px = -W / 2 + c.x, pz = D / 2 + 0.02;
    for (const o of [...group.children]) if (o.isGroup && near(o.position.x, px) && near(o.position.y, c.z) && near(o.position.z, pz)) group.remove(o);
    const slot = new THREE.Mesh(new THREE.BoxGeometry(c.w - 3.0, c.hgt - 4.6, 0.5), std({ color: 0x050506, roughness: 0.9 })); slot.position.set(px, c.z, D / 2 + 0.2); group.add(slot);
    const lx = -W / 2 + (c.lever_x ?? c.x); const lev = new THREE.Mesh(new THREE.BoxGeometry(2.6, c.hgt - 3.4, c.protrude || 3.5), leverMat); lev.position.set(lx, c.z, D / 2 + (c.protrude || 3.5) / 2); group.add(lev);
    const ln = new THREE.Mesh(new THREE.BoxGeometry(0.7, c.hgt - 5.0, 0.1), white); ln.position.set(lx, c.z, D / 2 + (c.protrude || 3.5) + 0.06); group.add(ln);
  }

  // ---------------------------------------------------------------- 4. rear cord hooks
  for (const c of (d.rear_panel || {}).controls || []) {
    if (!/cord_hook/.test(c.style || '')) continue;
    const u = c.x_rear_view ?? W - c.x; const px = W / 2 - u; const down = /points down/.test(c.note || '');
    const post = new THREE.Mesh(new THREE.CylinderGeometry(2.6, 2.6, c.protrude || 6, 24), black); post.rotation.x = Math.PI / 2; post.position.set(px, c.z, -D / 2 - (c.protrude || 6) / 2); group.add(post);
    const lip = new THREE.Mesh(new THREE.BoxGeometry(5.2, 5.0, 1.6), black); lip.position.set(px, c.z + (down ? -2.0 : 2.0), -D / 2 - (c.protrude || 6) + 0.8); group.add(lip);
  }
}

if (typeof window !== 'undefined') window.__EXTEND__ = extend;
