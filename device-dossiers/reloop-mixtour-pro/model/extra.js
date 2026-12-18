// Device-specific shapes for the compact 4-channel controller (reloop-mixtour-pro).
// The engine draws everything else from dossier.json. This file adds what the engine has no part for yet:
//  1. the lower shell: end and front walls lean in 4.3 mm (as the engine's drafted shell) but the rear wall is vertical,
//     so the rear face print and the rear sockets are moved out onto that vertical wall;
//  2. the high-gloss acrylic FX inlay: the engine's own top print re-used on a clear-coated patch;
//  3. the two FX rocker paddles (flat cap with a lit strip, curved faces falling front and back to the footprint);
//  4. the electroplated filter and dry/wet knobs: chrome ribbed body on a flared skirt, black or brushed top, blue pointer;
//  5. chrome rings and bezels round MODE, SPLIT and the headphone-cue keys;
//  6. wedge-shaped line-fader caps; fader caps moved to where the maker's top render shows them (cap_y_photo, cap_x_photo).
// All sizes come from dossier.json (body.measured, control fields).
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const B = d.body; const meas = B.measured || {}; const ctrls = d.top_panel.controls; const byId = (id) => ctrls.find((c) => c.id === id);
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const shade = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const findAt = (c, dx = 0, dy = 0) => panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x + dx)) < 0.02 && Math.abs(o.position.z - (c.y + dy)) < 0.02);
  const blackChrome = std({ color: 0x3a3c41, metalness: 1.0, roughness: 0.22 });
  const plated = std({ color: 0xb9bcc2, metalness: 1.0, roughness: 0.2 });
  const brushed = std({ color: 0xc4c7cc, metalness: 1.0, roughness: 0.38 });
  const chrome = std({ color: 0xd8dadd, metalness: 1.0, roughness: 0.18 });
  const black = std({ color: 0x0d0d0f, roughness: 0.45 });

  // ---------------------------------------------------------------- 1. shell with a vertical rear wall
  const loft = group.children.find((o) => o.isMesh && o.geometry && o.geometry.type === 'BufferGeometry');
  const lip = meas.top_plate_lip_mm, dr = meas.wall_draft_mm; const r = (B.silhouette_top.corner_radius_mm || {}).v || 4;
  if (loft && lip && dr) {
    loft.visible = false;
    // [z, inset left, right, rear, front]
    const prof = [[lip.z0, 0.25, 0.25, 0.0, 0.25], [dr.at_z[1], dr.inset[1], dr.inset[1], 0.0, dr.inset[1]],
      [dr.at_z[2] + 0.35, dr.inset[1] + 0.6, dr.inset[1] + 0.6, 0.3, dr.inset[1] + 0.6], [dr.at_z[2], dr.inset[2], dr.inset[2], 0.9, dr.inset[2]]];
    const seg = 8; const ring = ([, iL, iR, iB, iF]) => { const rr = Math.max(0.4, r - (iL + iR + iB + iF) / 8); const x0 = -W / 2 + iL, x1 = W / 2 - iR, z0 = -D / 2 + iB, z1 = D / 2 - iF; const pts = [];
      for (const [cx, cz, a0] of [[x1 - rr, z0 + rr, -Math.PI / 2], [x1 - rr, z1 - rr, 0], [x0 + rr, z1 - rr, Math.PI / 2], [x0 + rr, z0 + rr, Math.PI]])
        for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + rr * Math.cos(a), cz + rr * Math.sin(a)]); } return pts; };
    const rings = prof.map((p) => ring(p).map(([x, z]) => [x, p[0], z])); const n = rings[0].length; const pos = [], idx = [];
    rings.forEach((rg) => rg.forEach((p) => pos.push(...p)));
    for (let k = 0; k < rings.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, b, c, b, e, c); }
    const last = rings.length - 1, ci = pos.length / 3; pos.push(0, prof[last][0], 0); for (let i = 0; i < n; i++) idx.push(last * n + i, ci, last * n + (i + 1) % n);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
    const shell = new THREE.Mesh(g, loft.material); shell.name = 'shell_vertical_rear'; group.add(shade(shell));
    // rear face print: stand it upright on the vertical wall; rear sockets: move them out to the wall
    for (const o of group.children) {
      if (!o.isGroup || Math.abs(Math.abs(o.rotation.y) - Math.PI) > 1e-3) continue;
      if (Math.abs(o.rotation.x + Math.PI / 2) < 1e-3) { o.position.z = -D / 2 + 0.9; continue; } // sockets sit in the wall; RCA rings flush
      const pl = o.children[0]; if (pl && pl.isMesh && pl.geometry.type === 'PlaneGeometry' && o.position.z < -D / 2 + 1) { pl.position.set(0, 0, 0); pl.rotation.set(0, 0, 0); }
    }
  }

  // ---------------------------------------------------------------- 2. brushed grain on the plate, gloss acrylic inlay
  const topMesh = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.geometry.type === 'ShapeGeometry');
  if (topMesh && topMesh.material.map.image && topMesh.material.map.image.getContext) { // horizontal streaks on pixels that still show the plate colour
    const cv = topMesh.material.map.image; const x = cv.getContext('2d'); const img = x.getImageData(0, 0, cv.width, cv.height); const px = img.data;
    const hx = (B.engine && B.engine.top_color) || '#17181a'; const base = [1, 3, 5].map((i) => parseInt(hx.slice(i, i + 2), 16));
    let seed = 7; const rnd = () => { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; };
    const S = cv.width / W; const iy0 = Math.round(144.0 * S), iy1 = Math.round(182.3 * S), ix0 = Math.round(6.4 * S), ix1 = Math.round(122.6 * S);
    let row = 0;
    for (let yy = 0; yy < cv.height; yy++) { row = row * 0.55 + (rnd() - 0.5) * 9; const off = Math.round(row);
      for (let xx = 0; xx < cv.width; xx++) { if (yy >= iy0 && yy <= iy1 && xx >= ix0 && xx <= ix1) continue; const i = (yy * cv.width + xx) * 4;
        if (Math.abs(px[i] - base[0]) < 10 && Math.abs(px[i + 1] - base[1]) < 10 && Math.abs(px[i + 2] - base[2]) < 10) { px[i] += off; px[i + 1] += off; px[i + 2] += off; } } }
    x.putImageData(img, 0, 0); topMesh.material.map.needsUpdate = true;
  }
  const inlay = (d.top_panel.panels_and_prints || []).find((p) => p.id === 'fx.inlay');
  if (topMesh && inlay) {
    const [x0, y0, x1, y1] = inlay.rect; const w = x1 - x0, h = y1 - y0, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, rr = inlay.r || 1;
    const s = new THREE.Shape(); s.moveTo(-w / 2 + rr, -h / 2); s.lineTo(w / 2 - rr, -h / 2); s.absarc(w / 2 - rr, -h / 2 + rr, rr, -Math.PI / 2, 0); s.lineTo(w / 2, h / 2 - rr); s.absarc(w / 2 - rr, h / 2 - rr, rr, 0, Math.PI / 2);
    s.lineTo(-w / 2 + rr, h / 2); s.absarc(-w / 2 + rr, h / 2 - rr, rr, Math.PI / 2, Math.PI); s.lineTo(-w / 2, -h / 2 + rr); s.absarc(-w / 2 + rr, -h / 2 + rr, rr, Math.PI, Math.PI * 1.5);
    const geo = new THREE.ShapeGeometry(s, 8); const uv = geo.attributes.uv, p = geo.attributes.position;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, (cx + p.getX(i)) / W, 1 - (cy - p.getY(i)) / D);
    geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, std({ map: topMesh.material.map, roughness: 0.2, metalness: 0.85 })); // dark glossy: reflections tinted by the black print
    m.position.set(X(cx), 0.05, cy); m.receiveShadow = true; m.name = 'acrylic_inlay'; panel.add(m);
  }

  // ---------------------------------------------------------------- 3. FX rocker paddles
  for (const id of ['fx_left.paddle', 'fx_right.paddle']) {
    const c = byId(id); if (!c) continue; const old = findAt(c); if (old) old.visible = false;
    const o = new THREE.Group(); const t = c.top || {}; const yc = (t.y0 + t.y1) / 2 - c.y; const half = c.d / 2; const capD = t.y1 - t.y0; const zc = c.h - 2.3;
    const prof = new THREE.Shape(); // (u = along y relative to the cap centre, v = height)
    prof.moveTo(-half, 0); prof.quadraticCurveTo(-capD / 2 - 0.6, 1.8, -capD / 2 + 0.2, zc); prof.lineTo(capD / 2 - 0.2, zc); prof.quadraticCurveTo(capD / 2 + 0.6, 1.8, half, 0); prof.closePath();
    const bw = c.w - 0.6; const body = new THREE.ExtrudeGeometry(prof, { depth: bw, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2, curveSegments: 16 });
    body.translate(0, 0, -bw / 2); body.rotateY(Math.PI / 2); const bm = new THREE.Mesh(body, blackChrome); bm.position.z = yc; o.add(bm);
    const cap = new THREE.Mesh(new THREE.BoxGeometry(c.w, 2.3, capD), blackChrome); cap.position.set(0, zc + 1.15, yc); o.add(cap);
    const strip = new THREE.Mesh(new THREE.BoxGeometry(c.w * 0.78, 0.25, 0.9), K.lit(c.light || '#2f9bff', 1.4)); strip.position.set(0, c.h + 0.13, (t.strip_y || c.y) - c.y); o.add(strip);
    const well = new THREE.Mesh(new THREE.BoxGeometry(c.well.rect[2] - c.well.rect[0], 0.3, c.well.rect[3] - c.well.rect[1]), std({ color: 0x030304, roughness: 0.85 }));
    well.position.set(0, 0.06, (c.well.rect[1] + c.well.rect[3]) / 2 - c.y); o.add(well);
    o.position.set(X(c.x), 0, c.y); o.name = id; panel.add(shade(o));
  }

  // ---------------------------------------------------------------- 4. electroplated knobs (filter x2, dry/wet)
  const ribs = (rad, y0, y1, n, mat) => { const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.7, y1 - y0, 0.6), mat, n); const m4 = new THREE.Matrix4();
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; m4.makeRotationY(-a); m4.setPosition(rad * Math.cos(a), (y0 + y1) / 2, rad * Math.sin(a)); im.setMatrixAt(i, m4); } return im; };
  for (const id of ['channel_left.filter', 'channel_right.filter', 'fx.dry_wet']) {
    const c = byId(id); if (!c) continue; const old = findAt(c); if (old) old.visible = false;
    const o = new THREE.Group(); const R = c.dia / 2, S = (c.skirt_dia || c.dia + 2) / 2, h = c.h; const silverTop = id === 'fx.dry_wet';
    o.add(new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [S, 0], [S, 0.5], [S - 0.4, 1.2], [R + 0.5, 2.1], [R, 2.6], [R, h - 1.3], [R - 0.4, h - 0.35], [R - 1.0, h], [0, h]].map(([a, b]) => new THREE.Vector2(a, b)), 64), plated));
    o.add(ribs(R - 0.05, 3.0, h - 1.6, Math.round(R * 4.4), plated));
    const top = new THREE.Mesh(new THREE.CircleGeometry(R - 1.0, 48), silverTop ? brushed : black); top.rotation.x = -Math.PI / 2; top.position.y = h + 0.02; o.add(top);
    const pm = K.lit(c.light || '#2f9bff', 1.3);
    const p1 = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.2, R * 0.55), pm); p1.position.set(0, h + 0.1, -(R - 1.0 - R * 0.275)); o.add(p1);
    const p2 = new THREE.Mesh(new THREE.BoxGeometry(0.9, h * 0.35, 0.3), pm); p2.position.set(0, h - h * 0.2, -R - 0.32); o.add(p2);
    o.position.set(X(c.x), 0, c.y); o.name = id; panel.add(shade(o));
  }

  // ---------------------------------------------------------------- 5. rings and bezels
  for (const id of ['channel_left.mode', 'channel_right.mode']) {
    const c = byId(id); if (!c) continue; const t = new THREE.Mesh(new THREE.TorusGeometry(c.dia / 2 + 0.1, 0.45, 12, 48), chrome); t.rotation.x = Math.PI / 2; t.position.set(X(c.x), 0.45, c.y); panel.add(shade(t));
  }
  const frame = (c, gap, wd, h, mat) => { const ow = c.w + 2 * (gap + wd), od = c.d + 2 * (gap + wd); const s = new THREE.Shape(); s.moveTo(-ow / 2, -od / 2); s.lineTo(ow / 2, -od / 2); s.lineTo(ow / 2, od / 2); s.lineTo(-ow / 2, od / 2); s.closePath();
    const hole = new THREE.Path(); const iw = c.w + 2 * gap, id2 = c.d + 2 * gap; hole.moveTo(-iw / 2, -id2 / 2); hole.lineTo(-iw / 2, id2 / 2); hole.lineTo(iw / 2, id2 / 2); hole.lineTo(iw / 2, -id2 / 2); hole.closePath(); s.holes.push(hole);
    const g = new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: true, bevelThickness: 0.2, bevelSize: 0.2, bevelSegments: 2 }); g.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g, mat); m.position.set(X(c.x), 0, c.y); panel.add(shade(m)); };
  for (const id of ['mixer.split', 'fx_left.cfx', 'fx_right.cfx']) { const c = byId(id); if (c) frame(c, 0.25, 0.7, 1.4, chrome); }

  // the Kensington slot is horizontal: the engine runs a face socket's w vertically on the end faces, so turn it a quarter
  for (const c of (d.left_panel || {}).controls || []) if (/kensington/.test(c.style || '')) {
    const o = group.children.find((g) => g.isGroup && Math.abs(g.rotation.z - Math.PI / 2) < 1e-3 && Math.abs(g.position.y - c.z) < 0.02 && Math.abs(g.position.z - (-D / 2 + c.y)) < 0.02);
    if (o && o.children[0]) { o.children[0].rotation.y = Math.PI / 2; o.children[0].position.y = -0.3; }
  }

  // ---------------------------------------------------------------- 6. fader caps where the maker render shows them
  // line-fader caps: a wedge (vertical rear face, short flat top with the white index line, long sloped front face)
  const faderMat = std({ color: 0x1d1e21, roughness: 0.5 }); const lineMat = std({ color: 0xececee, roughness: 0.45 });
  for (const c of ctrls) if (c.type === 'channel_fader' && c.cap) {
    const o = findAt(c); if (!o) continue; o.visible = false; const cp = c.cap; const L = cp.d, Hh = cp.h; const g = new THREE.Group();
    const sh = new THREE.Shape(); sh.moveTo(-L / 2, 3); sh.lineTo(-L / 2, Hh - 0.6); sh.quadraticCurveTo(-L / 2, Hh, -L / 2 + 0.6, Hh); sh.lineTo(-L / 2 + 3.2, Hh);
    sh.lineTo(L / 2 - 0.3, 6.2); sh.quadraticCurveTo(L / 2, 5.6, L / 2, 5.0); sh.lineTo(L / 2, 3); sh.closePath();
    const geo = new THREE.ExtrudeGeometry(sh, { depth: cp.w - 1.0, bevelEnabled: true, bevelThickness: 0.5, bevelSize: 0.5, bevelSegments: 2, curveSegments: 6 });
    geo.translate(0, 0, -(cp.w - 1.0) / 2); geo.rotateY(Math.PI / 2); g.add(new THREE.Mesh(geo, faderMat));
    const stem = new THREE.Mesh(new THREE.BoxGeometry(2.2, 4, 6), black); stem.position.y = 2; g.add(stem);
    const ln = new THREE.Mesh(new THREE.BoxGeometry(cp.w * 0.92, 0.25, 0.9), lineMat); ln.position.set(0, Hh + 0.1, -L / 2 + 1.6); g.add(ln);
    g.position.set(X(c.x), 0, typeof c.cap_y_photo === 'number' ? c.cap_y_photo : c.y); g.name = c.id + '.cap'; panel.add(shade(g));
  }
  for (const c of ctrls) {
    if (typeof c.cap_y_photo === 'number' && c.type !== 'channel_fader') { const o = findAt(c); if (o) o.position.z = c.cap_y_photo; }
    if (typeof c.cap_x_photo === 'number') { const o = findAt(c); if (o) o.position.x = X(c.cap_x_photo); }
  }
}
