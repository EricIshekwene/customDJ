// Device-specific shapes for the 2-channel battle mixer (reloop-elite).
// The engine draws everything else from dossier.json. This file adds what the engine cannot draw yet:
//  1. slide switches with the lever where the drawing has it: the engine's slide toggle moves the lever only to
//     +-d/4 along the panel's y, so 4-position (SOURCE), 3-position (talkover) and horizontal slides on the faces
//     (REVERSE x3, headphone SPLIT, rear mic LEVEL) are rebuilt here from `frame` / `lever` in the dossier;
//  2. panel screws: the engine draws 2.8 mm nickel discs; these are 6.4 mm black cross-head screws (dia_mm in the print);
//  3. the plate overhang: the walls stand body.measured.plate_overhang_mm inside the 290 x 400 plate, so the body box
//     is narrowed and the front / rear face prints and parts move in with it.
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const near = (a, b, e = 0.05) => Math.abs(a - b) < e;
  const shade = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const rbox = (w, h, dd, mat, r = 0.4) => new THREE.Mesh(new THREE.BoxGeometry(w, h, dd), mat);
  const slotMat = std({ color: 0x060607, roughness: 0.9 });
  const frameMat = std({ color: 0x0c0c0d, roughness: 0.7 });
  const leverMat = std({ color: 0x1b1b1d, roughness: 0.45, metalness: 0.2 });
  const leverTop = std({ color: 0xd8d8da, roughness: 0.5 });

  // ---------------------------------------------------------------- 3. plate overhang (do this first: it moves the face groups)
  const ov = d.body.measured && d.body.measured.plate_overhang_mm ? d.body.measured.plate_overhang_mm.v : 0;
  if (ov > 0) {
    const bb = new THREE.Box3(), sz = new THREE.Vector3();
    for (const m of group.children) {
      if (!m.isMesh) continue; bb.setFromObject(m); bb.getSize(sz);
      if (near(sz.x, W, 0.5) && near(sz.z, D, 0.5) && sz.y > 40) { m.scale.x = (W - 2 * ov) / W; m.scale.z = (D - 2 * ov) / D; }
    }
    for (const o of group.children) { // face prints and face parts sit on the old wall planes
      if (o === panel) continue; const p = o.position;
      if (p.y <= FOOT || p.y >= TOP) continue;
      if (p.z > D / 2 - 0.5) p.z -= ov; else if (p.z < -D / 2 + 0.5) p.z += ov;
    }
  }

  // ---------------------------------------------------------------- 1. slide switches
  const findTop = (c) => panel.children.find((o) => o.isGroup && near(o.position.x, X(c.x)) && near(o.position.z, c.y));
  for (const c of d.top_panel.controls) {
    if (c.type !== 'switch' || !c.lever) continue; const o = findTop(c); if (!o) continue;
    while (o.children.length) o.remove(o.children[0]); o.rotation.set(0, 0, 0);
    const L = c.lever; const h = c.h || 4;
    if (c.slot) { // vertical 4-position slot
      const s = c.slot; o.add(rbox(s.w, 0.6, s.y1 - s.y0, slotMat)).position.set(0, 0.0, (s.y0 + s.y1) / 2 - c.y);
      const lv = rbox(L.w, h, L.d, leverMat); lv.position.set(0, h / 2, L.y - c.y); o.add(lv);
      const tp = rbox(L.w * 0.9, 0.15, 0.7, leverTop); tp.position.set(0, h + 0.08, L.y - c.y); o.add(tp);
    } else { // horizontal slide (lever.x); the frame is the 11.3 x 7.0 opening
      const fw = (c.d || 10.3) + 1, fd = (c.w || 6) + 1; o.add(rbox(fw, 0.6, fd, slotMat)).position.set(0, 0, 0);
      const lv = rbox(L.d, h, L.w, leverMat); lv.position.set(L.x - c.x, h / 2, 0); o.add(lv);
      const tp = rbox(0.7, 0.15, L.w * 0.9, leverTop); tp.position.set(L.x - c.x, h + 0.08, 0); o.add(tp);
    }
    shade(o);
  }
  // faces: o-local x = along the face to the viewer's right, y = out of the face, z = down
  const faceGroup = (side, u, z) => group.children.find((o) => o.isGroup && near(o.position.y, z) &&
    (side === 'front' ? near(o.position.x, -W / 2 + u) && o.position.z > 0 : near(o.position.x, W / 2 - u) && o.position.z < 0));
  for (const side of ['front', 'rear']) {
    const P = d[side + '_panel']; if (!P) continue;
    for (const c of P.controls) {
      if (c.type !== 'switch' || !c.lever || !c.frame) continue;
      const u = side === 'rear' ? c.x_rear_view : c.x; const o = faceGroup(side, u, c.z); if (!o) continue;
      while (o.children.length) o.remove(o.children[0]);
      const fr = c.frame, L = c.lever, pro = c.protrude || 3;
      const lu = (side === 'rear' ? (L.x_rear_view ?? u) : (L.x ?? u)) - u;
      const f = rbox(fr.w, 0.8, fr.hgt, frameMat); f.position.set(0, 0.4, 0); o.add(f);
      const sl = rbox(fr.w - 1.2, 0.85, Math.max(1.2, fr.hgt - 2.4), slotMat); sl.position.set(0, 0.45, 0); o.add(sl);
      if (L.dia) { const k = new THREE.Mesh(new THREE.CylinderGeometry(L.dia / 2, L.dia / 2, pro, 32), leverMat); k.position.set(lu, pro / 2, 0); o.add(k);
        const t = new THREE.Mesh(new THREE.CylinderGeometry(L.dia / 2 - 0.6, L.dia / 2 - 0.6, 0.1, 32), std({ color: 0x2a2a2c, roughness: 0.4 })); t.position.set(lu, pro + 0.05, 0); o.add(t); }
      else { const k = rbox(L.w, pro, L.hgt, leverMat); k.position.set(lu, pro / 2, 0); o.add(k);
        const t = rbox(0.6, 0.1, L.hgt * 0.8, leverTop); t.position.set(lu, pro + 0.05, 0); o.add(t); }
      shade(o);
    }
  }

  // ---------------------------------------------------------------- 2. panel screws
  const sp = (d.top_panel.panels_and_prints || []).find((p) => p.kind === 'screws');
  const dia = sp && sp.dia_mm ? sp.dia_mm : 6.4;
  const headMat = std({ color: 0x18181a, roughness: 0.45, metalness: 0.6 });
  const slotDark = std({ color: 0x050506, roughness: 0.9 });
  for (const m of [...panel.children]) {
    const g = m.isMesh && m.geometry && m.geometry.parameters; if (!g || m.geometry.type !== 'CylinderGeometry' || !near(g.radiusTop, 1.4, 0.01) || !near(g.height, 0.3, 0.01)) continue;
    const s = new THREE.Group(); s.position.copy(m.position); s.position.y = 0;
    const head = new THREE.Mesh(new THREE.CylinderGeometry(dia / 2, dia / 2 + 0.1, 0.5, 32), headMat); head.position.y = 0.25; s.add(head);
    for (const a of [0, Math.PI / 2]) { const sl = rbox(dia * 0.62, 0.12, 0.55, slotDark); sl.rotation.y = a + Math.PI / 4; sl.position.y = 0.5; s.add(sl); }
    panel.remove(m); panel.add(shade(s));
  }
}
