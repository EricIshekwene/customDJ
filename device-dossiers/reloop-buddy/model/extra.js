// Shapes the engine lacks, for the compact 2-channel controller with a tablet slot.
// 1. The docking slot across the rear: a real trough cut through the top plate and the printed top face.
// 2. The two FX paddle wells (20 x 30 mm) cut through the top, with a glossy curved rocker and a light-blue stripe.
// 3. A light-blue pointer on the FX knob, and lit rings on the two headphone-cue keys (maker render look).
// All sizes in mm, from dossier.json (body.docking_slot, the paddle controls' well rects).
export default function extend(group, d, THREE, { panel, K, X, W, D, TOP }) {
  const B = d.body, meas = B.measured || {}; const lip = meas.top_plate_lip_mm || { z0: TOP - 3.5, z1: TOP };
  const r = (B.silhouette_top.corner_radius_mm || {}).v || 3; const bev = 0.9;
  const C = Object.fromEntries(d.top_panel.controls.map((c) => [c.id, c]));
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const val = (o) => (o && typeof o === 'object' && 'v' in o ? o.v : o);

  // --- outlines: s(x, y) maps panel mm to the engine's centred shape coordinates (shape y = D/2 - panel y)
  const rr = (path, x0, y0, x1, y1, rad) => { // rounded rectangle in panel mm, drawn as a shape path
    const P = (x, y) => [x - W / 2, D / 2 - y]; rad = Math.min(rad, (x1 - x0) / 2 - 0.01, (y1 - y0) / 2 - 0.01);
    path.moveTo(...P(x0 + rad, y0)); path.lineTo(...P(x1 - rad, y0)); path.quadraticCurveTo(...P(x1, y0), ...P(x1, y0 + rad));
    path.lineTo(...P(x1, y1 - rad)); path.quadraticCurveTo(...P(x1, y1), ...P(x1 - rad, y1)); path.lineTo(...P(x0 + rad, y1));
    path.quadraticCurveTo(...P(x0, y1), ...P(x0, y1 - rad)); path.lineTo(...P(x0, y0 + rad)); path.quadraticCurveTo(...P(x0, y0), ...P(x0 + rad, y0)); return path; };
  const slot = val(B.docking_slot.opening_rect_mm); const prof = val(B.docking_slot.profile_yz_mm);
  const paddles = d.top_panel.controls.filter((c) => c.type === 'paddle_lever');
  const holes = [{ rect: slot, r: 2.0 }, ...paddles.map((c) => ({ rect: c.well.rect, r: 1.0 }))];
  const outer = (w, dd, rad) => { const s = new THREE.Shape(); rr(s, W / 2 - w / 2, D / 2 - dd / 2, W / 2 + w / 2, D / 2 + dd / 2, rad); return s; };

  // --- 1a. printed top face with holes (same uv rule as the engine: u = x/W + 0.5, v = y/D + 0.5 in shape space)
  const topM = panel.children.find((m) => m.isMesh && m.geometry.type === 'ShapeGeometry' && m.material.map);
  if (topM) {
    const s = outer(W - 0.2, D - 0.2, Math.max(0.3, r - 0.1)); for (const h of holes) s.holes.push(rr(new THREE.Path(), ...h.rect, h.r));
    const g = new THREE.ShapeGeometry(s, 12); const uv = g.attributes.uv, p = g.attributes.position;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / W + 0.5, p.getY(i) / D + 0.5);
    g.rotateX(-Math.PI / 2); topM.geometry.dispose(); topM.geometry = g;
  }
  // --- 1b. top plate (lipped extrusion) with the same holes, widened by the bevel so the cut edge lands on the outline
  const plate = group.children.find((m) => m.isMesh && m.geometry.type === 'ExtrudeGeometry' && Math.abs(m.position.y - (lip.z0 + bev)) < 0.01);
  if (plate) {
    const s = outer(W - 2 * bev, D - 2 * bev, r - bev);
    for (const h of holes) { const [x0, y0, x1, y1] = h.rect; s.holes.push(rr(new THREE.Path(), x0 - bev, y0 - bev, x1 + bev, y1 + bev, h.r + bev)); }
    const g = new THREE.ExtrudeGeometry(s, { depth: lip.z1 - lip.z0 - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 4, curveSegments: 12 });
    g.rotateX(-Math.PI / 2); plate.geometry.dispose(); plate.geometry = g;
  }

  // --- 1c. the trough: the slot profile (panel y, height above the desk) swept across the opening, with end walls
  const troughMat = std({ color: 0x151517, roughness: 0.62, metalness: 0.05, side: THREE.DoubleSide });
  const [sx0, , sx1] = slot; const pos = [], idx = []; const hz = (z) => z - TOP; // panel-local height
  prof.forEach(([y, z]) => { pos.push(X(sx0), hz(z), y, X(sx1), hz(z), y); });
  for (let i = 0; i < prof.length - 1; i++) { const a = 2 * i; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
  const tg = new THREE.BufferGeometry(); tg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); tg.setIndex(idx); tg.computeVertexNormals();
  const trough = new THREE.Mesh(tg, troughMat); trough.receiveShadow = true; panel.add(trough);
  const endShape = new THREE.Shape(prof.map(([y, z]) => new THREE.Vector2(y, hz(z))));
  for (const xe of [sx0, sx1]) { const eg = new THREE.ShapeGeometry(endShape); const p = eg.attributes.position;
    for (let i = 0; i < p.count; i++) { const u = p.getX(i), v = p.getY(i); p.setXYZ(i, X(xe), v, u); } eg.computeVertexNormals();
    const m = new THREE.Mesh(eg, troughMat); m.receiveShadow = true; panel.add(m); }
  // four small stops on the slot lip (drawing: marks at x 67.5 / 127.5 / 187.5 / 247.5, y 15.8-17.8)
  for (const xs of (B.docking_slot.stops_x_mm || [])) { const m = new THREE.Mesh(new THREE.BoxGeometry(2.2, 1.5, 2.0), K.M.rubber); m.position.set(X(xs), hz(22.0) + 0.75, 16.8); panel.add(m); }

  // --- 2. FX paddle wells and rockers
  const wellMat = std({ color: 0x0a0a0b, roughness: 0.5, side: THREE.DoubleSide });
  for (const c of paddles) {
    // remove the engine's box paddle at this position
    for (const o of [...panel.children]) if (o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01) panel.remove(o);
    const [x0, y0, x1, y1] = c.well.rect; const depth = c.well_depth_mm || 8.0; const t = 0.9; // bezel wall thickness
    // walls (an open box), a floor, and a glossy bezel lip standing 0.5 mm proud
    const box = (w, h, dd, mat, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, dd), mat); m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; panel.add(m); return m; };
    const cx = X((x0 + x1) / 2), cz = (y0 + y1) / 2, ww = x1 - x0, dd = y1 - y0;
    box(ww, depth + 0.5, t, K.M.gloss, cx, 0.25 - depth / 2, y0 + t / 2); box(ww, depth + 0.5, t, K.M.gloss, cx, 0.25 - depth / 2, y1 - t / 2);
    box(t, depth + 0.5, dd - 2 * t, K.M.gloss, X(x0) + t / 2, 0.25 - depth / 2, cz); box(t, depth + 0.5, dd - 2 * t, K.M.gloss, X(x1) - t / 2, 0.25 - depth / 2, cz);
    box(ww - 2 * t, 0.4, dd - 2 * t, wellMat, cx, -depth, cz);
    // rocker: a curved profile (panel y, height above the top) swept across 16.4 mm
    const hT = c.h || 9.7; const k = hT / 9.7; const yc = c.y; const L = (dy, h) => new THREE.Vector2(-(yc + dy), h * k);
    const pts = [[-12.6, -depth + 1], [-12.6, 3.0], [-11.4, 6.5], [-9.0, 8.6], [-5.5, 9.5], [-2.0, 9.7], [1.0, 9.6], [3.0, 9.0], [6.0, 7.2], [9.5, 4.8], [12.6, 2.6], [12.6, -depth + 1]];
    const rs = new THREE.Shape(pts.map(([dy, h]) => L(dy, h))); const wid = ww - 2 * t - 1.0; const bv = 0.5;
    const rg = new THREE.ExtrudeGeometry(rs, { depth: wid - 2 * bv, bevelEnabled: true, bevelThickness: bv, bevelSize: bv, bevelSegments: 3, curveSegments: 12 });
    rg.translate(0, 0, -(wid - 2 * bv) / 2); rg.rotateY(Math.PI / 2);
    const rock = new THREE.Mesh(rg, std({ color: 0x08080a, roughness: 0.38, metalness: 0.0 })); rock.position.x = X(c.x); rock.castShadow = true; rock.receiveShadow = true; panel.add(rock);
    if (c.light) { const s2 = new THREE.Mesh(new THREE.BoxGeometry(wid * 0.82, 0.3, 1.7), std({ color: c.light, emissive: c.light, emissiveIntensity: 0.35, roughness: 0.4 }));
      s2.position.set(X(c.x), hT + 0.62, yc - 0.5); panel.add(s2); }
  }

  // --- jog centre: two rings of 64 white dashes around the (blank) logo
  for (const c of d.top_panel.controls.filter((c) => c.type === 'jog_wheel' && c.centre_print && c.centre_print.dash_rings)) {
    const mat = std({ color: c.centre_print.dash_color || '#e6e7ea', roughness: 0.5 });
    for (const ring of c.centre_print.dash_rings) { const L = ring.r1 - ring.r0, rm = (ring.r0 + ring.r1) / 2;
      const im = new THREE.InstancedMesh(new THREE.BoxGeometry(L, 0.05, ring.w || 0.9), mat, ring.count); const m4 = new THREE.Matrix4();
      for (let i = 0; i < ring.count; i++) { const a = (i + 0.5) / ring.count * Math.PI * 2; m4.makeRotationY(-a); m4.setPosition(X(c.x) + rm * Math.cos(a), c.h + 0.05, c.y + rm * Math.sin(a)); im.setMatrixAt(i, m4); }
      panel.add(im); } }
  // --- 3a. light-blue pointer line on the FX knob (top and down the side, like the engine's white pointer)
  const fk = C['mixer.fx_param'];
  if (fk && fk.pointer_color) { const pm = std({ color: fk.pointer_color, roughness: 0.45, emissive: fk.pointer_color, emissiveIntensity: 0.15 });
    const r0 = fk.dia / 2, h = fk.h, len = Math.max(1.5, r0 - 1.1 - 0.5);
    const a = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.35, len), pm); a.position.set(X(fk.x), h + 0.08, fk.y - (r0 - len / 2 - 0.9)); panel.add(a);
    const b = new THREE.Mesh(new THREE.BoxGeometry(0.9, h * 0.42, 0.35), pm); b.position.set(X(fk.x), h - h * 0.25, fk.y - (r0 - 0.02)); panel.add(b); }
  // --- 3b. lit rings on the round headphone-cue keys (the engine lights rings only on large round keys)
  for (const id of ['mixer.cue_1', 'mixer.cue_2']) { const c = C[id]; if (!c || !c.ring) continue;
    const m = new THREE.Mesh(new THREE.RingGeometry(c.ring.inner_dia / 2, c.ring.outer_dia / 2, 48), K.lit(c.light, 1.0)); m.rotation.x = -Math.PI / 2; m.position.set(X(c.x), (c.h || 2) + 0.04, c.y); panel.add(m); }
}
