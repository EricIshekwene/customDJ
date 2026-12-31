// Device-specific shapes for the 2-channel battle mixer with a screen (djm-s7).
// The engine draws everything else from dossier.json. This file adds what the engine has no part for yet:
//  1. the flush gloss upper panel (a polygon with a tongue around LEVEL/DEPTH and TAP): a gloss tint and a seam on the engine's
//     own top print, and a glossier material for that area; the raised centre pod (rounded box, 2.3 mm) carrying the top print;
//  2. chrome frames around the two effect levers;
//  3. a small landscape OLED picture (our own generic drawing: effect name, beat value, tempo);
//  4. the body: end walls 1.0 mm inside the top plate edge, vertical to z 16.99, then chamfered in to 9.1 mm at z 5.13 and onto the
//     underside at 3.85, with the face prints clipped to it; the two front guards; dark feet; dark panel screws;
//  5. the slide switches (input selectors on top, MIC switch on the front): the engine's lever moved along x to the drawn slider;
//  6. the vertical USB-A ports on the rear (turned 90 degrees).
// All sizes come from the dossier (body.upper_panel_outline, body.modules, body.measured.end_chamfer, body.front_guards and the control fields).
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const B = d.body; const meas = B.measured || {};
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const mod = (id) => (B.modules || []).find((m) => m.id === id) || {};
  const shade = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];

  // ---------------------------------------------------------------- 1. gloss upper panel (flush) and the raised pod
  const topMesh = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.material.map.image && m.material.map.image.width >= W * 4 && m.geometry.type === 'ShapeGeometry');
  const UPO = B.upper_panel_outline || {}; const poly = UPO.points || [];
  const topMap = topMesh ? topMesh.material.map : null;
  if (topMesh && poly.length) {
    const cv = topMap.image; const x = cv.getContext('2d'); const S = cv.width / W;
    const mk = canvas(cv.width, cv.height); const mx = mk.getContext('2d'); mx.setTransform(S, 0, 0, S, 0, 0); mx.fillStyle = '#fff';
    const path = (c, off = 0) => { c.beginPath(); poly.forEach(([a, b], i) => (i ? c.lineTo(a, b + (b > 100 ? off : 0)) : c.moveTo(a, b))); c.closePath(); };
    path(mx); mx.fill();
    const y1 = Math.ceil(Math.max(...poly.map((p) => p[1])) * S) + 2; const img = x.getImageData(0, 0, cv.width, y1); const msk = mx.getImageData(0, 0, cv.width, y1).data;
    const base = hex(B.engine.top_color || '#0f0f12'), gl = hex(UPO.color || '#141214'); const dl = gl.map((v, i) => v - base[i]); const px = img.data;
    for (let i = 0; i < px.length; i += 4) { if (msk[i] < 128) continue; if (Math.abs(px[i] - base[0]) < 12 && Math.abs(px[i + 1] - base[1]) < 12 && Math.abs(px[i + 2] - base[2]) < 12) { px[i] += dl[0]; px[i + 1] += dl[1]; px[i + 2] += dl[2]; } }
    x.putImageData(img, 0, 0);
    // the seam: two fine lines 0.5 mm apart along the lower edge of the gloss panel
    x.save(); x.setTransform(S, 0, 0, S, 0, 0); x.lineWidth = 0.25; x.strokeStyle = 'rgba(120,120,126,0.85)'; path(x); x.stroke();
    x.strokeStyle = 'rgba(0,0,0,0.9)'; x.lineWidth = 0.3; path(x, UPO.seam_offset_mm || 0.5); x.stroke(); x.restore();
    topMap.needsUpdate = true;
    // a glossier copy of the top face clipped to the panel polygon (mirror finish), sitting 0.01 mm above the print
    const sh = new THREE.Shape(poly.map(([a, b]) => new THREE.Vector2(X(a), -b)));
    const g = new THREE.ShapeGeometry(sh, 8); const P = g.attributes.position, uv = g.attributes.uv;
    for (let i = 0; i < P.count; i++) uv.setXY(i, (P.getX(i) + W / 2) / W, 1 + P.getY(i) / D);
    g.rotateX(-Math.PI / 2); const gm = new THREE.Mesh(g, std({ map: topMap, roughness: 0.4, metalness: 0.3 }));
    gm.position.y = 0.03; gm.receiveShadow = true; panel.add(gm);
  }
  const slab = (shape, height, bev, sideMat, topMat) => {
    const geo = new THREE.ExtrudeGeometry(shape, { depth: Math.max(0.05, height - 2 * bev.t), bevelEnabled: true, bevelThickness: bev.t, bevelSize: bev.s, bevelOffset: -bev.s, bevelSegments: bev.n || 3, curveSegments: 16 });
    geo.translate(0, 0, bev.t); geo.rotateX(Math.PI / 2); geo.translate(0, height, 0); // shape y -> panel z (plan y); extrusion -> up
    const P = geo.attributes.position, uv = geo.attributes.uv; for (let i = 0; i < P.count; i++) uv.setXY(i, (P.getX(i) + W / 2) / W, 1 - P.getZ(i) / D);
    return shade(new THREE.Mesh(geo, [topMat, sideMat]));
  };
  const pod = mod('centre_pod');
  if (pod.rect && topMap) {
    const [x0, y0, x1, y1] = pod.rect, r = pod.r || 3; const sh = new THREE.Shape();
    sh.moveTo(X(x0 + r), y0); sh.lineTo(X(x1 - r), y0); sh.quadraticCurveTo(X(x1), y0, X(x1), y0 + r); sh.lineTo(X(x1), y1 - r); sh.quadraticCurveTo(X(x1), y1, X(x1 - r), y1);
    sh.lineTo(X(x0 + r), y1); sh.quadraticCurveTo(X(x0), y1, X(x0), y1 - r); sh.lineTo(X(x0), y0 + r); sh.quadraticCurveTo(X(x0), y0, X(x0 + r), y0);
    const podTop = std({ map: topMap, roughness: 0.4, metalness: 0.3 });
    const edge = std({ color: pod.edge_color || '#3a3a3c', roughness: 0.35, metalness: 0.6 });
    const m = slab(sh, pod.raise_mm || 2.3, { t: 0.5, s: pod.edge_chamfer_mm || 0.35, n: 2 }, edge, podTop); m.position.y = 0.03; panel.add(m);
  }

  // ---------------------------------------------------------------- 2. effect lever frames (raised chrome-look)
  const chrome = std({ color: 0x8c8d92, roughness: 0.28, metalness: 0.85 });
  for (const c of d.top_panel.controls) {
    if (c.type !== 'paddle_lever' || !c.housing) continue;
    const [x0, y0, x1, y1] = c.housing.rect, r = c.housing.r || 4, t = 1.6;
    const rr = (s, a0, b0, a1, b1, rad, hole) => { const p = hole ? new THREE.Path() : s; p.moveTo(X(a0 + rad), b0); p.lineTo(X(a1 - rad), b0); p.quadraticCurveTo(X(a1), b0, X(a1), b0 + rad); p.lineTo(X(a1), b1 - rad);
      p.quadraticCurveTo(X(a1), b1, X(a1 - rad), b1); p.lineTo(X(a0 + rad), b1); p.quadraticCurveTo(X(a0), b1, X(a0), b1 - rad); p.lineTo(X(a0), b0 + rad); p.quadraticCurveTo(X(a0), b0, X(a0 + rad), b0); return p; };
    const sh = rr(new THREE.Shape(), x0, y0, x1, y1, r); sh.holes.push(rr(null, x0 + t, y0 + t, x1 - t, y1 - t, Math.max(0.8, r - t), true));
    const hb = c.housing.bezel_h || 2.0; const geo = new THREE.ExtrudeGeometry(sh, { depth: hb - 0.8, bevelEnabled: true, bevelThickness: 0.4, bevelSize: 0.5, bevelOffset: -0.5, bevelSegments: 3, curveSegments: 12 });
    geo.translate(0, 0, 0.4); geo.rotateX(Math.PI / 2); geo.translate(0, hb, 0); const m = shade(new THREE.Mesh(geo, chrome)); m.position.y = (c.base_z || 0) + 0.02; panel.add(m);
    const well = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0 - 2 * t, y1 - y0 - 2 * t), std({ color: 0x060607, roughness: 0.6 })); well.rotation.x = -Math.PI / 2;
    well.position.set(X((x0 + x1) / 2), (c.base_z || 0) + 0.05, (y0 + y1) / 2); panel.add(well);
  }

  // effect lever: a tall dark block from the slot (boot) up to the drawn paddle top, with the lit bar (replaces the engine's T-shaped lever)
  for (const c of d.top_panel.controls) {
    if (c.type !== 'paddle_lever' || !c.boot) continue;
    const host = panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01);
    if (host) host.children.forEach((m) => { m.visible = false; });
    const bw = c.boot.w - 1.2, bd = c.boot.d - 1.2, tw = c.w, td = c.d, h = c.h, dy = c.y - c.boot.y;
    const geo = new THREE.BoxGeometry(1, 1, 1); const P = geo.attributes.position;
    for (let i = 0; i < P.count; i++) { const up = P.getY(i) > 0; const sx = Math.sign(P.getX(i)), sz = Math.sign(P.getZ(i));
      P.setXYZ(i, sx * (up ? tw : bw) / 2, up ? h : 0, sz * (up ? td : bd) / 2 + (up ? dy : 0)); }
    geo.computeVertexNormals();
    const blk = shade(new THREE.Mesh(geo, [1, 2, 3, 4, 5, 6].map((i) => std({ color: i === 3 ? 0x2a2a2d : 0x161618, roughness: i === 3 ? 0.35 : 0.5, metalness: 0.15 }))));
    blk.position.set(X(c.x), (c.base_z || 0) + 0.05, c.boot.y); panel.add(blk);
    if (c.light) { const bar = new THREE.Mesh(new THREE.PlaneGeometry(17.59, 2.48), K.lit ? K.lit(c.light, 1.3) : std({ color: c.light, emissive: c.light }));
      bar.rotation.x = -Math.PI / 2; bar.position.set(X(c.x), (c.base_z || 0) + h + 0.08, c.y); panel.add(bar); }
  }

  // ---------------------------------------------------------------- 3. OLED picture (our own generic drawing)
  for (const c of d.top_panel.controls) {
    if (c.type !== 'display' || !c.screen) continue;
    const host = panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01); if (!host) continue;
    const scr = host.children.find((m) => m.isMesh && m.geometry.type === 'PlaneGeometry'); if (!scr) continue;
    const w = c.screen.w, h = c.screen.d, S2 = 40, cv = canvas(Math.round(w * S2), Math.round(h * S2)), x = cv.getContext('2d'); x.scale(S2, S2);
    x.fillStyle = '#020203'; x.fillRect(0, 0, w, h); x.fillStyle = '#f2f2f4'; x.textAlign = 'center'; x.textBaseline = 'middle';
    x.font = `500 ${h * 0.3}px "DejaVu Sans Condensed", sans-serif`; x.fillText('ECHO', w * 0.5, h * 0.24);
    x.font = `500 ${h * 0.4}px "DejaVu Sans Condensed", sans-serif`; x.fillText('1/2', w * 0.52, h * 0.68);
    x.textAlign = 'left'; x.font = `500 ${h * 0.14}px "DejaVu Sans", sans-serif`; x.fillText('AUTO', w * 0.03, h * 0.6); x.font = `500 ${h * 0.2}px "DejaVu Sans", sans-serif`; x.fillText('120', w * 0.03, h * 0.8);
    x.strokeStyle = '#f2f2f4'; x.lineWidth = 0.12; x.strokeRect(w * 0.85, h * 0.7, w * 0.09, h * 0.18); x.font = `500 ${h * 0.13}px sans-serif`; x.textAlign = 'center'; x.fillText('A', w * 0.895, h * 0.795);
    scr.material.map = tex(cv); scr.material.needsUpdate = true;
  }

  // ---------------------------------------------------------------- 4. body: end chamfer and wall inset, clipped face prints, guards, feet, screws
  const ch = meas.end_chamfer;
  if (ch) {
    const zc = ch.vertical_to_z, inset = ch.bottom_inset_mm, zb = ch.at_z, wi = ch.wall_inset_mm || 0, zt = ch.wall_top_z || TOP;
    const sizeOf = (m) => { m.geometry.computeBoundingBox(); const b = m.geometry.boundingBox; return [b.max.x - b.min.x, b.max.y - b.min.y, b.max.z - b.min.z]; };
    const body = group.children.find((m) => m.isMesh && !m.material.map && (([sx, , sz]) => Math.abs(sx - W) < 0.05 && Math.abs(sz - D) < 0.05)(sizeOf(m)));
    const xb = W / 2 - inset - 1.6; // where the rounded corner meets the underside
    if (body) {
      const sh = new THREE.Shape([new THREE.Vector2(-xb, FOOT), new THREE.Vector2(xb, FOOT), new THREE.Vector2(W / 2 - inset, zb), new THREE.Vector2(W / 2 - wi, zc), new THREE.Vector2(W / 2 - wi, zt + 0.3),
        new THREE.Vector2(-(W / 2 - wi), zt + 0.3), new THREE.Vector2(-(W / 2 - wi), zc), new THREE.Vector2(-(W / 2 - inset), zb)]);
      const bev = 1.0; const geo = new THREE.ExtrudeGeometry(sh, { depth: D - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelOffset: -bev, bevelSegments: 3 });
      geo.translate(0, 0, -(D - 2 * bev) / 2); body.geometry.dispose(); body.geometry = geo; body.position.set(0, 0, 0);
    }
    const xAt = (z) => (z <= zb ? xb + (W / 2 - inset - xb) * (z - FOOT) / (zb - FOOT) : W / 2 - inset + (inset - wi) * Math.min(1, (z - zb) / (zc - zb)));
    for (const m of group.children) { // clip the front / rear print planes to the chamfered outline
      if (!(m.isMesh && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map)) continue;
      const pw = m.geometry.parameters.width, ph = m.geometry.parameters.height; const zmid = m.position.y; const zlo = zmid - ph / 2, zhi = zmid + ph / 2;
      if (Math.abs(pw - (W - 2 * ((B.silhouette_top || {}).corner_radius_mm?.v || 3))) > 0.5) continue;
      const xl = pw / 2; const zStar = xl >= W / 2 - inset ? zb + (xl - (W / 2 - inset)) * (zc - zb) / (inset - wi) : zlo; const xmid = Math.min(xl, W / 2 - inset - 0.3), xbot = Math.min(xl, xAt(zlo) - 0.4);
      const pts = [[-xl, zhi], [xl, zhi], [xl, zStar], [xmid, zb], [xbot, zlo], [-xbot, zlo], [-xmid, zb], [-xl, zStar]];
      const g2 = new THREE.ShapeGeometry(new THREE.Shape(pts.map(([a, b]) => new THREE.Vector2(a, b - zmid))));
      const uv = g2.attributes.uv, P = g2.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (P.getX(i) + pw / 2) / pw, (P.getY(i) + ph / 2) / ph);
      m.geometry.dispose(); m.geometry = g2;
    }
  }
  // end walls: racetrack grooves (body.side_grooves), drawn as a texture on a plane just outside the wall
  if (ch) {
    const zc = ch.vertical_to_z, wi = ch.wall_inset_mm || 0, zt = ch.wall_top_z || TOP;
    for (const side of ['left', 'right']) {
      const gr = (B.side_grooves || []).filter((g) => g.face === side); if (!gr.length) continue;
      const z0 = zc + 0.5, z1 = zt - 0.2, S3 = 6, cv = canvas(Math.round(D * S3), Math.round((z1 - z0) * S3)), x = cv.getContext('2d'); x.scale(S3, S3);
      x.fillStyle = B.engine.body_color || '#141415'; x.fillRect(0, 0, D, z1 - z0);
      for (const g of gr) { const yA = g.y0, yB = g.y1, top = z1 - g.z1, bot = z1 - g.z0, rad = (bot - top) / 2;
        const path = () => { x.beginPath(); x.moveTo(yA + rad, top); x.lineTo(yB - rad, top); x.arc(yB - rad, top + rad, rad, -Math.PI / 2, Math.PI / 2); x.lineTo(yA + rad, bot); x.arc(yA + rad, top + rad, rad, Math.PI / 2, Math.PI * 1.5); x.closePath(); };
        path(); x.fillStyle = '#070708'; x.fill(); x.lineWidth = 0.6; x.strokeStyle = '#020202'; x.stroke(); x.save(); x.translate(0, 0.45); path(); x.strokeStyle = 'rgba(110,110,116,0.7)'; x.lineWidth = 0.3; x.stroke(); x.restore(); }
      const t = tex(cv); const pl = new THREE.Mesh(new THREE.PlaneGeometry(D - 2, z1 - z0), std({ map: t, roughness: 0.8 })); t.repeat.set((D - 2) / D, 1); t.offset.set(1 / D, 0);
      const sx = side === 'left' ? -1 : 1; pl.rotation.y = sx * Math.PI / 2; pl.position.set(sx * (W / 2 - wi + 0.03), (z0 + z1) / 2, 0); if (side === 'right') { t.repeat.x *= -1; t.offset.x = 1 - 1 / D; } group.add(pl);
    }
  }
  // front guards: trapezoids in plan (front face width -> tip width), rounded, from z0 to z1
  const guardMat = std({ color: 0x141415, roughness: 0.55, metalness: 0.05 });
  for (const g of B.front_guards || []) {
    const wf = g.x1 - g.x0, cx = (g.x0 + g.x1) / 2, tw = g.tip_w || wf * 0.6, p = g.protrude, tc = g.tip_x0 !== undefined ? g.tip_x0 + tw / 2 - cx : 0;
    const sh = new THREE.Shape([new THREE.Vector2(-wf / 2, 0.5), new THREE.Vector2(wf / 2, 0.5), new THREE.Vector2(tc + tw / 2, -p), new THREE.Vector2(tc - tw / 2, -p)]);
    const bev = 1.5; const geo = new THREE.ExtrudeGeometry(sh, { depth: g.z1 - g.z0 - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelOffset: -bev, bevelSegments: 4 });
    geo.translate(0, 0, bev); geo.rotateX(-Math.PI / 2); const m = shade(new THREE.Mesh(geo, guardMat)); m.position.set(X(cx), g.z0, D / 2); group.add(m);
  }
  // feet: dark rubber (the engine's rubber reads light grey from below the body)
  for (const f of (B.feet || {}).centres_mm || []) { const m = group.children.find((o) => o.isMesh && Math.abs(o.position.x - X(f.x)) < 0.05 && Math.abs(o.position.z - Z(f.y)) < 0.05 && o.position.y < FOOT);
    if (m) m.material = std({ color: 0x0f0f10, roughness: 0.9 }); }
  // panel screws: dark domed heads (the engine draws small nickel discs)
  const scr = (d.top_panel.panels_and_prints || []).find((p) => p.kind === 'screws');
  if (scr) for (const s of scr.screws) {
    const old = panel.children.find((m) => m.isMesh && m.geometry.type === 'CylinderGeometry' && Math.abs(m.position.x - X(s[0])) < 0.05 && Math.abs(m.position.z - s[1]) < 0.05); if (old) panel.remove(old);
    const r = (scr.dia || 4.6) / 2; const head = new THREE.Mesh(new THREE.SphereGeometry(r, 24, 8, 0, Math.PI * 2, 0, Math.PI / 2), std({ color: 0x232325, roughness: 0.35, metalness: 0.6 }));
    head.scale.y = 0.25; head.position.set(X(s[0]), 0.03, s[1]); panel.add(shade(head));
    const slot = new THREE.Mesh(new THREE.BoxGeometry(r * 1.1, 0.2, 0.35), std({ color: 0x050505 })); slot.position.set(X(s[0]), 0.55, s[1]); panel.add(slot);
    const slot2 = slot.clone(); slot2.rotation.y = Math.PI / 2; panel.add(slot2);
  }

  // ---------------------------------------------------------------- 5. slide switches: move the engine's lever to the drawn slider
  const slideFix = (host, c, horizontalOnFace) => {
    const part = horizontalOnFace ? host.children[0] : host; if (!part || part.children.length < 2) return;
    const lev = part.children[1]; const sl = c.slider || {};
    lev.position.x = (sl.x ?? c.x) - c.x; lev.position.z = 0;
    const sw = sl.w || 4, sd = sl.d || sl.hgt || 4; lev.scale.set(sw / 3, horizontalOnFace ? 1 : 0.7, sd / Math.min(3, (horizontalOnFace ? (c.hgt || c.d) : c.d) * 0.4)); lev.position.y *= horizontalOnFace ? 1 : 0.7;
    lev.material = std({ color: 0x2a2a2c, roughness: 0.5, metalness: 0.2 });
  };
  for (const c of d.top_panel.controls) if (c.type === 'switch' && /slide/.test(c.style || '') && c.slider) {
    const host = panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01); if (host) slideFix(host, c, false);
  }
  for (const c of d.front_panel.controls) if (c.type === 'switch' && /horizontal/.test(c.style || '') && c.slider) {
    const host = group.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.05 && Math.abs(o.position.y - c.z) < 0.05 && o.position.z > 0); if (host) slideFix(host, c, true);
  }

  // ---------------------------------------------------------------- 6. vertical USB-A ports on the rear
  for (const c of d.rear_panel.controls) {
    if (!/usb_a/.test(c.style || '') || !/vertical/.test(c.style || '')) continue;
    const u = c.x_rear_view ?? W - c.x;
    const o = group.children.find((g) => g.isGroup && Math.abs(g.position.x - (W / 2 - u)) < 0.05 && Math.abs(g.position.y - c.z) < 0.05 && g.position.z < 0);
    if (o && o.children[0]) o.children[0].rotation.y = Math.PI / 2;
  }
}
