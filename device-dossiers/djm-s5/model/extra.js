// Device-specific shapes for the 2-channel battle mixer (djm-s5).
// The engine draws everything else from dossier.json. This file adds what the engine has no part for yet:
//  1. top print: polygon prints (red stripes in the black area, the black band and stripes at the front edge), red rings
//     under the screws on the black area; the eight dark panel screws;
//  2. the effect lever housings (black raised frames with a dark well), the solid black paddle block and the wider white
//     bar on the paddles; the split line on the FX/CUT keys and the grey legend box on SHIFT;
//     a glossy lens over the red meter window;
//  3. the body: end walls 1.0 mm inside the top plate, vertical to z 16.94, chamfered in toward the underside; the
//     underside cut up between four corner blocks (ribbed chamfer bands) and a centre belly with a strip;
//     the front and rear face prints clipped to that outline and kept off the red plate edge;
//  4. the front window: chamfered lower corners, a hint of the feeling-adjust gears behind the smoked panel, a gloss cover;
//  5. rear icons (plug, laptop with its line, lock); dark feet.
// All sizes come from the dossier (top_panel prints and controls, body.measured.end_chamfer, body.base_blocks, body.front_window).
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const B = d.body; const meas = B.measured || {}; const E = B.engine || {};
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const shade = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const prints = d.top_panel.panels_and_prints || [];
  const ctrl = (id) => d.top_panel.controls.find((c) => c.id === id);
  const bodyMat = std({ color: E.body_color || '#1e1e20', roughness: E.body_roughness ?? 0.82, metalness: 0.05 });

  // ---------------------------------------------------------------- 1. top print additions
  const topMesh = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.material.map.image && m.material.map.image.width >= W * 4 && m.geometry.type === 'ShapeGeometry');
  if (topMesh) {
    const cv = topMesh.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0);
    for (const p of prints) {
      if (p.kind === 'printed_polygon' && p.points) { x.fillStyle = p.color || '#000'; x.beginPath(); p.points.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.closePath(); x.fill(); }
      if (p.kind === 'panel_screws') for (const [sx, sy] of p.screw_list || []) {
        if (sy < 197) { x.fillStyle = '#d0121b'; x.beginPath(); x.arc(sx, sy, (p.dia || 5) / 2 + 0.75, 0, 7); x.fill(); }
        x.fillStyle = '#060606'; x.beginPath(); x.arc(sx, sy, (p.dia || 5) / 2 + 0.1, 0, 7); x.fill();
      }
    }
    x.restore(); topMesh.material.map.needsUpdate = true;
  }
  const screwMat = std({ color: 0x1b1b1c, roughness: 0.35, metalness: 0.6 }); const slotMat = std({ color: 0x040404, roughness: 0.8 });
  for (const p of prints) if (p.kind === 'panel_screws') for (const [sx, sy] of p.screw_list || []) {
    const r = (p.dia || 5) / 2; const h = new THREE.Mesh(new THREE.SphereGeometry(r, 28, 10, 0, Math.PI * 2, 0, Math.PI / 2), screwMat); h.scale.y = 0.28; h.position.set(X(sx), 0.03, sy); panel.add(shade(h));
    for (const a of [0, Math.PI / 2]) { const s = new THREE.Mesh(new THREE.BoxGeometry(r * 1.2, 0.3, 0.45), slotMat); s.rotation.y = a + 0.5; s.position.set(X(sx), r * 0.28 - 0.05, sy); panel.add(s); }
  }

  // ---------------------------------------------------------------- 2. levers, keys, knobs, meter lens
  const housingMat = new THREE.MeshPhysicalMaterial({ color: 0x0f0f10, roughness: 0.35, clearcoat: 0.6, clearcoatRoughness: 0.2 });
  const rr = (s, a0, b0, a1, b1, rad) => { s.moveTo(X(a0 + rad), b0); s.lineTo(X(a1 - rad), b0); s.quadraticCurveTo(X(a1), b0, X(a1), b0 + rad); s.lineTo(X(a1), b1 - rad);
    s.quadraticCurveTo(X(a1), b1, X(a1 - rad), b1); s.lineTo(X(a0 + rad), b1); s.quadraticCurveTo(X(a0), b1, X(a0), b1 - rad); s.lineTo(X(a0), b0 + rad); s.quadraticCurveTo(X(a0), b0, X(a0 + rad), b0); return s; };
  for (const c of d.top_panel.controls) {
    if (c.type === 'paddle_lever' && c.housing) {
      const [x0, y0, x1, y1] = c.housing.rect, r = c.housing.r || 3.5; const wl = c.housing.well || [x0 + 2.2, y0 + 2.8, x1 - 2.2, y1 - 2.7];
      const sh = rr(new THREE.Shape(), x0, y0, x1, y1, r); sh.holes.push(rr(new THREE.Path(), wl[0], wl[1], wl[2], wl[3], Math.max(0.8, r - 2)));
      const hb = c.housing.bezel_h || 1.2; const geo = new THREE.ExtrudeGeometry(sh, { depth: Math.max(0.1, hb - 0.6), bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.5, bevelOffset: -0.5, bevelSegments: 3, curveSegments: 12 });
      geo.translate(0, 0, 0.3); geo.rotateX(Math.PI / 2); geo.translate(0, hb, 0); const m = shade(new THREE.Mesh(geo, housingMat)); m.position.y = 0.02; panel.add(m);
      const well = new THREE.Mesh(new THREE.PlaneGeometry(wl[2] - wl[0], wl[3] - wl[1]), std({ color: 0x070708, roughness: 0.7 })); well.rotation.x = -Math.PI / 2;
      well.position.set(X((wl[0] + wl[2]) / 2), 0.05, (wl[1] + wl[3]) / 2); panel.add(well);
      const slot = new THREE.Mesh(new THREE.PlaneGeometry(4.2, (wl[3] - wl[1]) * 0.8), std({ color: 0x000000, roughness: 1 })); slot.rotation.x = -Math.PI / 2; slot.position.set(X(c.x), 0.07, c.y); panel.add(slot);
      if (c.bar) { const b = new THREE.Mesh(new THREE.BoxGeometry(c.bar.w, 0.3, c.bar.d), std({ color: 0xf4f4f4, emissive: 0xffffff, emissiveIntensity: 0.25, roughness: 0.4 }));
        b.position.set(X(c.x), (c.h || 15) + 0.08, c.y); panel.add(b); }
      // the paddle is a solid black block in photos, not a plate on a stem: fill under the cap, tapering toward the well
      const ph = (c.h || 15.5) - 3.5, pw = (c.w || 25) - 1.2, pd = (c.d || 9) - 1.2;
      const pg = new THREE.CylinderGeometry(1, 1, ph, 4, 1); pg.rotateY(Math.PI / 4);
      const pp = pg.attributes.position; for (let i = 0; i < pp.count; i++) { const top = pp.getY(i) > 0; const sx = top ? pw / 2 : pw * 0.42, sz = top ? pd / 2 : pd * 0.36;
        pp.setX(i, Math.sign(pp.getX(i)) * sx); pp.setZ(i, Math.sign(pp.getZ(i)) * sz); }
      const pgf = pg.toNonIndexed(); pgf.computeVertexNormals(); const pb = shade(new THREE.Mesh(pgf, std({ color: 0x111113, roughness: 0.45 }))); pb.position.set(X(c.x), ph / 2 + 0.1, c.y); panel.add(pb);
    }
    if (/^fx\.fx_cut/.test(c.id)) { // white split line between the FX and CUT halves
      const l = new THREE.Mesh(new THREE.PlaneGeometry((c.face ? c.face.w : c.w - 1.6), 0.32), std({ color: 0xffffff, emissive: 0xffffff, emissiveIntensity: 0.6 }));
      l.rotation.x = -Math.PI / 2; l.position.set(X(c.x), (c.h || 2) + 0.04, c.y); panel.add(l);
    }
  }
  const sh = ctrl('pads.shift');
  if (sh) { const cv = canvas(442, 160), x = cv.getContext('2d'); x.fillStyle = '#a8a8ac'; x.fillRect(0, 0, 442, 160); x.fillStyle = '#121214'; x.font = '600 110px "Barlow Condensed", sans-serif';
    x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('SHIFT', 221, 86);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(11.05, 4.0), std({ map: tex(cv), roughness: 0.5 })); m.rotation.x = -Math.PI / 2; m.position.set(X(sh.x), (sh.h || 2) + 0.05, sh.y); panel.add(m); }
  const meter = ctrl('mixer.level_meter');
  if (meter && meter.window) { const [x0, y0, x1, y1] = meter.window.rect;
    const lens = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0 - 0.4, y1 - y0 - 0.4), new THREE.MeshPhysicalMaterial({ color: 0x6a0a0e, transparent: true, opacity: 0.12, roughness: 0.15, clearcoat: 0.6, clearcoatRoughness: 0.1 }));
    lens.rotation.x = -Math.PI / 2; lens.position.set(X((x0 + x1) / 2), 0.7, (y0 + y1) / 2); panel.add(lens); }

  // ---------------------------------------------------------------- 3. body: end chamfer, base blocks, clipped face prints
  const ch = meas.end_chamfer; const BB = B.base_blocks || {};
  const zc = ch ? ch.vertical_to_z : 16.94, inset = ch ? ch.bottom_inset_mm : 10.6, zb = ch ? ch.at_z : FOOT, wi = ch ? ch.wall_inset_mm || 0 : 1.0, zt = ch ? ch.wall_top_z || TOP : TOP - 2.3;
  const cutZ = BB.cut_z || 13.5;
  const insetAt = (z) => wi + (inset - wi) * (zc - z) / (zc - zb); // inset from the end at height z on the chamfer
  const sizeOf = (m) => { m.geometry.computeBoundingBox(); const b = m.geometry.boundingBox; return [b.max.x - b.min.x, b.max.y - b.min.y, b.max.z - b.min.z]; };
  const body = group.children.find((m) => m.isMesh && !m.material.map && (([sx, , sz]) => Math.abs(sx - W) < 0.05 && Math.abs(sz - D) < 0.05)(sizeOf(m)));
  if (body) {
    const ib = insetAt(cutZ);
    const prof = new THREE.Shape([new THREE.Vector2(-(W / 2 - ib), cutZ), new THREE.Vector2(W / 2 - ib, cutZ), new THREE.Vector2(W / 2 - wi, zc), new THREE.Vector2(W / 2 - wi, zt + 0.2),
      new THREE.Vector2(-(W / 2 - wi), zt + 0.2), new THREE.Vector2(-(W / 2 - wi), zc)]);
    const bev = 0.8; const geo = new THREE.ExtrudeGeometry(prof, { depth: D - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev * 0.6, bevelOffset: -bev * 0.6, bevelSegments: 3 });
    geo.translate(0, 0, -(D - 2 * bev) / 2); body.geometry.dispose(); body.geometry = geo; body.position.set(0, 0, 0); body.scale.set(1, 1, 1); body.material = bodyMat;
  }
  // a block with a flat bottom rectangle and a larger top rectangle (8 corners, flat shaded)
  const frustum = (b0, b1, z0, z1, mat) => { // b0, b1: [x0, y0, x1, y1] in panel mm at z0 (bottom) and z1 (top)
    const v = (r, z) => [[r[0], z, r[1]], [r[2], z, r[1]], [r[2], z, r[3]], [r[0], z, r[3]]].map(([a, h, c]) => new THREE.Vector3(X(a), h, Z(c)));
    const lo = v(b0, z0), hi = v(b1, z1); const quads = [[lo[0], lo[3], lo[2], lo[1]], [hi[0], hi[1], hi[2], hi[3]], [lo[0], lo[1], hi[1], hi[0]], [lo[1], lo[2], hi[2], hi[1]], [lo[2], lo[3], hi[3], hi[2]], [lo[3], lo[0], hi[0], hi[3]]];
    const pos = []; for (const [a, b, c, e] of quads) for (const p of [a, c, b, a, e, c]) pos.push(p.x, p.y, p.z); // outward winding
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals(); return shade(new THREE.Mesh(g, mat)); };
  const ribMat = std({ color: 0x0e0e0f, roughness: 0.9 });
  const slopeX = BB.block_inner_slope_mm ?? 7, slopeY = BB.block_y_slope_mm ?? 10, zTop = cutZ + 0.6;
  for (const k of BB.corner_blocks || []) {
    const left = k.x0 < W / 2, rear = k.y0 < D / 2;
    const xo = left ? 0 : W, xi = left ? k.x1 : k.x0, yo = rear ? 0.4 : D - 0.4, yi = rear ? k.y1 : k.y0, sx = left ? 1 : -1, sy = rear ? 1 : -1;
    const bot = [xo + sx * inset, yo, xi - sx * slopeX, yi - sy * slopeY], top = [xo + sx * insetAt(zTop), yo, xi, yi];
    const n = (r) => [Math.min(r[0], r[2]), Math.min(r[1], r[3]), Math.max(r[0], r[2]), Math.max(r[1], r[3])];
    group.add(frustum(n(bot), n(top), zb, zTop, bodyMat));
    // ribbed chamfer band on the end face of the block
    const ang = Math.atan2(inset - wi, zc - zb); const L = Math.abs(yi - yo) - slopeY * 0.6;
    for (let i = 1; i <= (BB.rib_count || 5); i++) { const z = zb + (cutZ - zb) * (i / ((BB.rib_count || 5) + 1)); const xs = xo + sx * (insetAt(z) - 0.12);
      const r = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.42, L), ribMat); r.rotation.z = sx * ang; r.position.set(X(xs), z, Z((yo + yi) / 2 - sy * slopeY * 0.3)); group.add(r); }
  }
  const belly = BB.centre_belly;
  if (belly) { group.add(frustum([belly.x0 + 3, belly.y0 + 3, belly.x1 - 3, belly.y1 - 3], [belly.x0, belly.y0, belly.x1, belly.y1], zb, zTop, bodyMat));
    const zs = belly.z_strip || [2.85, 3.85]; const s = new THREE.Mesh(new THREE.BoxGeometry(belly.x1 - belly.x0 - 6, zs[1] - zs[0], belly.y1 - belly.y0 - 10), K.M.rubber); s.position.set(X((belly.x0 + belly.x1) / 2), (zs[0] + zs[1]) / 2, Z((belly.y0 + belly.y1) / 2)); group.add(s); }
  // face print planes: front (z > 0) and rear (z < 0); outline = body front view with the underside cut, top kept below the plate
  const bx0 = (BB.corner_blocks || [{ x1: 50 }])[0].x1;
  const outline = () => { const h = W / 2; const pts = [[-(h - wi), zt], [h - wi, zt], [h - wi, zc], [h - inset, zb], [h - bx0 + slopeX, zb], [h - bx0, cutZ], [-(h - bx0), cutZ], [-(h - bx0 + slopeX), zb], [-(h - inset), zb], [-(h - wi), zc]];
    return pts; };
  const faces = {};
  for (const m of group.children) {
    if (!(m.isMesh && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map && Math.abs(Math.abs(m.position.z) - D / 2) < 0.2)) continue;
    const zmid = m.position.y, z0 = FOOT, z1 = TOP; const t = m.material.map; t.repeat.set(1, 1); t.offset.set(0, 0);
    const g2 = new THREE.ShapeGeometry(new THREE.Shape(outline().map(([a, b]) => new THREE.Vector2(a, b - zmid))));
    const uv = g2.attributes.uv, P = g2.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (P.getX(i) + W / 2) / W, (P.getY(i) + zmid - z0) / (z1 - z0));
    m.geometry.dispose(); m.geometry = g2; faces[m.position.z > 0 ? 'front' : 'rear'] = m;
  }

  // ---------------------------------------------------------------- 4. front window
  const FWIN = B.front_window; const front = faces.front;
  if (FWIN && front) {
    const cv = front.material.map.image, x = cv.getContext('2d'), S = cv.width / W, Zc = (z) => (TOP - z) * S; x.save(); x.setTransform(1, 0, 0, 1, 0, 0);
    const fp = (d.front_panel.prints || []).filter((p) => p.kind === 'recess' && p.chamfer_bottom_mm);
    const fill = [E.face_color || '#212123', ...fp.map((p) => p.color)];
    fp.forEach((p, i) => { const [u0, a, u1] = p.rect_xz, c = p.chamfer_bottom_mm; x.fillStyle = fill[i];
      for (const s of [[u0, u0 + c], [u1, u1 - c]]) { x.beginPath(); x.moveTo(s[0] * S, Zc(a + c)); x.lineTo(s[0] * S, Zc(a) + 1); x.lineTo(s[1] * S, Zc(a) + 1); x.closePath(); x.fill(); } });
    // the feeling-adjust gears and the fader rail seen through the smoked panel (our own simple drawing)
    const [u0, a0, u1, a1] = FWIN.inner; x.globalAlpha = 0.5; x.strokeStyle = '#8a8e96'; x.fillStyle = '#5a5e66'; x.lineWidth = 0.35 * S;
    for (const [gx, gz, gr] of [[(u0 + u1) / 2 - 11, a1 - 6.5, 5.2], [(u0 + u1) / 2 + 11, a1 - 6.5, 5.2]]) {
      x.beginPath(); for (let i = 0; i <= 48; i++) { const t = i / 48 * Math.PI * 2, rr2 = gr + (i % 2 ? 0.7 : 0); x.lineTo((gx + rr2 * Math.cos(t)) * S, Zc(gz + rr2 * Math.sin(t))); } x.closePath(); x.fill(); x.stroke();
      x.beginPath(); x.arc(gx * S, Zc(gz), 1.6 * S, 0, 7); x.fillStyle = '#2a2c30'; x.fill(); x.fillStyle = '#5a5e66'; }
    x.fillStyle = '#6a6e76'; x.fillRect((u0 + 6) * S, Zc(a0 + 5.5), (u1 - u0 - 12) * S, 1.4 * S); x.fillRect((u0 + 8) * S, Zc(a0 + 3.4), (u1 - u0 - 16) * S, 0.6 * S);
    x.globalAlpha = 1; x.restore(); front.material.map.needsUpdate = true;
    const [o0, b0, o1, b1] = FWIN.outer, c = 7.0; const gsh = new THREE.Shape([new THREE.Vector2(X(o0), b1), new THREE.Vector2(X(o1), b1), new THREE.Vector2(X(o1), b0 + c), new THREE.Vector2(X(o1 - c), b0), new THREE.Vector2(X(o0 + c), b0), new THREE.Vector2(X(o0), b0 + c)]);
    const glass = new THREE.Mesh(new THREE.ShapeGeometry(gsh), new THREE.MeshPhysicalMaterial({ color: 0x30333a, transparent: true, opacity: 0.16, roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.03 }));
    glass.position.set(0, 0, D / 2 + 0.14); group.add(glass);
  }

  // ---------------------------------------------------------------- 5. rear icons and dark feet
  const rearF = faces.rear;
  if (rearF) {
    const cv = rearF.material.map.image, x = cv.getContext('2d'), S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0); const Zc = (z) => TOP - z;
    x.strokeStyle = '#d8d8dc'; x.fillStyle = '#d8d8dc'; x.lineWidth = 0.35;
    for (const p of d.rear_panel.prints || []) {
      if (p.kind !== 'printed_icon_face') continue; const u = p.x_rear_view, v = Zc(p.z), s = p.size || 3;
      if (p.icon === 'power_plug') { x.fillRect(u - s * 0.25, v - s * 0.1, s * 0.5, s * 0.4); x.fillRect(u - s * 0.2, v - s * 0.45, 0.35, s * 0.35); x.fillRect(u + s * 0.2 - 0.35, v - s * 0.45, 0.35, s * 0.35);
        x.beginPath(); x.moveTo(u, v + s * 0.3); x.lineTo(u, v + s * 0.55); x.lineTo(u + s * 0.9, v + s * 0.55); x.stroke(); }
      if (p.icon === 'laptop') { x.strokeRect(u - s * 0.35, v - s * 0.5, s * 0.7, s * 0.45); x.fillRect(u - s * 0.55, v - 0.05, s * 1.1, 0.5);
        x.beginPath(); x.moveTo(u, v + 0.5); x.lineTo(u, Zc(22.4)); x.lineTo(36.6, Zc(22.4)); x.lineTo(36.6, Zc(20.8)); x.stroke(); }
      if (p.icon === 'lock') { x.strokeRect(u - s * 0.3, v - s * 0.05, s * 0.6, s * 0.5); x.beginPath(); x.arc(u, v - s * 0.05, s * 0.2, Math.PI, 0); x.stroke(); }
    }
    x.restore(); rearF.material.map.needsUpdate = true;
  }
  for (const f of (B.feet || {}).centres_mm || []) { const m = group.children.find((o) => o.isMesh && Math.abs(o.position.x - X(f.x)) < 0.05 && Math.abs(o.position.z - Z(f.y)) < 0.05 && o.position.y < FOOT);
    if (m) m.material = std({ color: 0x0f0f10, roughness: 0.9 }); }
}
