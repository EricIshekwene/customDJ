// Shapes the engine does not draw yet, for this device dossier (all sizes come from dossier.json):
//  1. jog wheels: a 45-degree cone rim with 24 raised finger pads and a bevel ring at the platter edge (bright upper band, dark gloss below)
//     (replaces the engine's straight rim and flat top disc; the engine keeps the recess, hub and centre screen)
//  2. performance pads: dark rubber tops (control.top) over the engine's lit pad, so only the edge glows
//  3. FX part select keys: ring-sector caps (control.sector) instead of rectangles
//  4. rear cord hook (rear_panel control type cord_hook)
//  5. base chamfer (body.measured.base_chamfer_mm): the engine's drafted shell would drop every face print
export default function extend(group, dossier, THREE, { panel, K, X, W, D, TOP }) {
  const std = (o) => new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, ...o });
  const findPart = (c) => panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01);
  const rrShape = (w, d, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -d / 2; r = Math.min(r, w / 2, d / 2);
    s.moveTo(x0 + r, y0); s.lineTo(x0 + w - r, y0); s.quadraticCurveTo(x0 + w, y0, x0 + w, y0 + r); s.lineTo(x0 + w, y0 + d - r); s.quadraticCurveTo(x0 + w, y0 + d, x0 + w - r, y0 + d);
    s.lineTo(x0 + r, y0 + d); s.quadraticCurveTo(x0, y0 + d, x0, y0 + d - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  const slab = (w, d, t, r, mat, bev = 0.5) => { const g = new THREE.ExtrudeGeometry(rrShape(w - 2 * bev, d - 2 * bev, Math.max(0.2, r - bev)), { depth: Math.max(0.05, t - 2 * bev), bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 3, curveSegments: 6 });
    g.translate(0, 0, bev); g.rotateX(-Math.PI / 2); return new THREE.Mesh(g, mat); }; // y from 0 to t, centred on x/z
  const lathe = (pts, mat, seg = 160) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg), mat);
  const shadow = (o) => { o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };

  for (const c of dossier.top_panel.controls) {
    // ---- 1. jog wheels
    if (c.type === 'jog_wheel' && c.profile_rh) {
      const g = findPart(c); if (!g) continue;
      for (const m of [...g.children]) { const gt = m.geometry && m.geometry.type; if (gt === 'LatheGeometry') { m.geometry.computeBoundingBox(); if (m.geometry.boundingBox.max.y > 1) g.remove(m); }
        if (gt === 'RingGeometry' && m.position.y > c.h - 0.2 && m.position.y < c.h + 0.2) g.remove(m); }
      const h = c.h, rTop = c.top_dia / 2, rEdge = (c.platter_edge_dia || c.top_dia + 7) / 2, R = c.dia / 2;
      const prof = c.profile_rh; const at = (r) => { for (let i = 1; i < prof.length; i++) if (r <= prof[i][0]) { const [r0, y0] = prof[i - 1], [r1, y1] = prof[i]; return y0 + (y1 - y0) * (r - r0) / Math.max(1e-6, r1 - r0); } return 0; };
      const topMat = std({ color: c.top_color || '#161618', roughness: 0.5, metalness: 0.05 });
      const rimMat = std({ color: c.rim_color || '#2b2b2d', roughness: 0.55, metalness: 0.1 });
      const er = c.edge_ring || {}; const ringMat = er.lit ? std({ color: '#0b2424', emissive: er.color || '#38e1e6', emissiveIntensity: 0.8, roughness: 0.4 }) : std({ color: er.color || '#d9dde2', roughness: 0.22, metalness: 0.9 });
      const darkMat = std({ color: '#0a0a0b', roughness: 0.25, metalness: 0.3 }); // lower part of the bevel: dark gloss
      const rBright = Math.min(rEdge, (er.bright_outer_dia || 2 * rEdge) / 2);
      const yTopEdge = at(rTop) + 0.02;
      g.add(shadow(lathe([[0, h + 0.01], [rTop, h + 0.01], [rTop, yTopEdge]], topMat)));
      g.add(shadow(lathe([[rTop, yTopEdge], [rBright, at(rBright)]], ringMat)));
      if (rBright < rEdge - 0.05) g.add(shadow(lathe([[rBright, at(rBright)], [rEdge, at(rEdge)]], darkMat)));
      const cone = prof.filter(([r]) => r >= rEdge); g.add(shadow(lathe([[rEdge, at(rEdge)], ...cone], rimMat)));
      // finger pads: rounded slabs lying on the cone
      const gp = c.grips || {}; const n = gp.count || 24; const padMat = std({ color: gp.color || '#38383b', roughness: 0.6, metalness: 0.05 });
      const r0 = rEdge + 1.0, r1 = Math.min(R - 3.0, (gp.radius_mm || 94.6) + (gp.radial_mm || 13.5) / 2 - 2.5);
      const y0 = at(r0), y1 = at(r1); const len = Math.hypot(r1 - r0, y0 - y1), tilt = Math.atan2(y0 - y1, r1 - r0); const rm = (r0 + r1) / 2, ym = (y0 + y1) / 2;
      for (let i = 0; i < n; i++) {
        const a = (i + 0.5) / n * Math.PI * 2; const wTan = Math.min(gp.tangential_mm || 21, 2 * Math.PI * rm / n - 3.0);
        const p = slab(len, wTan, gp.raise_mm || 1.6, 3.2, padMat, 0.6); // x along the slope, z tangential, y up (thickness)
        const holder = new THREE.Group(); p.position.y = -0.4; p.rotation.z = -tilt; holder.add(p);
        holder.position.set(rm * Math.cos(a), ym, rm * Math.sin(a)); holder.rotation.y = -a; g.add(shadow(holder));
      }
    }
    // ---- 2. pads with a dark rubber top
    if (c.type === 'performance_pad' && c.top) {
      const g = findPart(c); if (!g) continue; const t = c.top; const h = c.h || 2.5;
      const geo = new THREE.ShapeGeometry(rrShape(t.w, t.d, 1.2), 6); geo.rotateX(-Math.PI / 2);
      const m = new THREE.Mesh(geo, std({ color: t.color || '#0c0c0d', roughness: 0.75 })); m.position.y = h + 0.03; m.receiveShadow = true; g.add(m);
    }
    // ---- 3. ring-sector keys
    if (c.sector) {
      const g = findPart(c); if (!g) continue; while (g.children.length) g.remove(g.children[0]);
      const s = c.sector; const a0 = (s.mid_deg - s.span_deg / 2) * Math.PI / 180, a1 = (s.mid_deg + s.span_deg / 2) * Math.PI / 180;
      const cx = s.cx - c.x, cz = s.cy - c.y; const sh = new THREE.Shape(); const N = 24;
      // shape coordinates (x, -z): see the rotation below
      for (let i = 0; i <= N; i++) { const a = a1 - (a1 - a0) * i / N; const p = [cx + s.r1 * Math.cos(a), -(cz + s.r1 * Math.sin(a))]; i ? sh.lineTo(...p) : sh.moveTo(...p); }
      for (let i = 0; i <= N; i++) { const a = a0 + (a1 - a0) * i / N; sh.lineTo(cx + s.r0 * Math.cos(a), -(cz + s.r0 * Math.sin(a))); }
      sh.closePath();
      const geo = new THREE.ExtrudeGeometry(sh, { depth: (c.h || 1.6) - 0.4, bevelEnabled: true, bevelThickness: 0.2, bevelSize: 0.3, bevelSegments: 2, curveSegments: 8 }); geo.rotateX(-Math.PI / 2);
      const m = new THREE.Mesh(geo, K.lit(c.light || '#2f7dff', 1.05, K.glow)); m.position.y = 0.2; g.add(shadow(m));
    }
  }
  // ---- 5. base chamfer: straight walls down to profile[0].z, then a sloped base to the feet (body.measured.base_chamfer_mm)
  const bc = ((dossier.body || {}).measured || {}).base_chamfer_mm;
  if (bc && bc.profile_z_inset) {
    const prof = bc.profile_z_inset; const zTop = prof[0][0]; const FOOT = ((dossier.body.feet || {}).height_mm || {}).v || 2;
    const r = (((dossier.body.silhouette_top || {}).corner_radius_mm) || {}).v || 2;
    const body = group.children.find((m) => { if (!m.isMesh || !m.geometry) return false; m.geometry.computeBoundingBox(); const b = m.geometry.boundingBox;
      return Math.abs(b.max.x - b.min.x - W) < 1 && Math.abs(b.max.z - b.min.z - D) < 1 && (b.max.y - b.min.y) > TOP * 0.6; });
    if (body) {
      const mat = body.material; group.remove(body);
      const bev = 0.9; const ext = new THREE.ExtrudeGeometry(rrShape(W - 2 * bev, D - 2 * bev, r - bev), { depth: TOP - zTop - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 4, curveSegments: 12 });
      ext.rotateX(-Math.PI / 2); const top = new THREE.Mesh(ext, mat); top.position.y = zTop + bev; group.add(shadow(top));
      // loft of rounded-rectangle rings, closed at the bottom
      const seg = 8; const ring = (inset) => { const w = W - 2 * inset, d = D - 2 * inset, rr = Math.max(0.4, r - inset * 0.5); const pts = [];
        for (const [cx, cz, a0] of [[w / 2 - rr, -d / 2 + rr, -Math.PI / 2], [w / 2 - rr, d / 2 - rr, 0], [-w / 2 + rr, d / 2 - rr, Math.PI / 2], [-w / 2 + rr, -d / 2 + rr, Math.PI]])
          for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + rr * Math.cos(a), cz + rr * Math.sin(a)]); } return pts; };
      const rings = [[zTop + 0.6, 0.0], ...prof].map(([z, inset]) => ring(inset).map(([x, zz]) => [x, z, zz])); const n = rings[0].length; const pos = [], idx = [];
      rings.forEach((rg) => rg.forEach((pt) => pos.push(...pt)));
      for (let k = 0; k < rings.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, b, c, b, e, c); }
      const last = rings.length - 1, ci = pos.length / 3; pos.push(0, rings[last][0][1], 0); for (let i = 0; i < n; i++) idx.push(last * n + i, ci, last * n + (i + 1) % n);
      const lg = new THREE.BufferGeometry(); lg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); lg.setIndex(idx); lg.computeVertexNormals();
      group.add(shadow(new THREE.Mesh(lg, std({ color: mat.color, roughness: mat.roughness, metalness: mat.metalness }))));
      // trim the printed face planes so they stop where the base starts to slope (they span the feet to the top in the engine)
      const zLo = Math.min(zTop, 10.0), zHi = TOP - 0.2, span = TOP - FOOT;
      for (const m of group.children) {
        if (!m.isMesh || !m.geometry || m.geometry.type !== 'PlaneGeometry' || !m.material.map) continue;
        const onFace = Math.abs(Math.abs(m.position.z) - D / 2) < 0.5 || Math.abs(Math.abs(m.position.x) - W / 2) < 0.5; if (!onFace) continue;
        const pw = m.geometry.parameters.width; m.geometry.dispose(); m.geometry = new THREE.PlaneGeometry(pw, zHi - zLo); m.position.y = (zLo + zHi) / 2;
        const t = m.material.map; t.offset.y = (zLo - FOOT) / span; t.repeat.y = (zHi - zLo) / span; t.needsUpdate = true;
      }
    }
  }
  // ---- 4. rear cord hook
  for (const c of ((dossier.rear_panel || {}).controls || [])) {
    if (c.type !== 'cord_hook') continue;
    const w = c.w || 17, hh = c.hgt || 18, p = c.protrude || 9; const mat = std({ color: '#141415', roughness: 0.55 });
    const hook = new THREE.Group();
    const sh = new THREE.Shape([new THREE.Vector2(-w / 2, -hh / 2), new THREE.Vector2(w / 2, -hh / 2), new THREE.Vector2(w / 2 - 2.5, hh / 2), new THREE.Vector2(-w / 2 + 2.5, hh / 2)]);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: p - 0.8, bevelEnabled: true, bevelThickness: 0.4, bevelSize: 0.6, bevelSegments: 2 });
    const body = new THREE.Mesh(geo, mat); hook.add(body);
    const slot = new THREE.Mesh(new THREE.BoxGeometry(w - 7, 2.2, p * 0.55), std({ color: '#050506', roughness: 0.9 })); slot.position.set(0, -hh / 2 + 4.5, p * 0.55); hook.add(slot);
    const screw = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 1.5, 0.6, 20), std({ color: '#2a2a2c', roughness: 0.4, metalness: 0.6 })); screw.rotation.x = Math.PI / 2; screw.position.set(0, -2.0, p + 0.1); hook.add(screw);
    hook.rotation.y = Math.PI; hook.position.set(X(c.x), c.z, -D / 2 - 0.05); group.add(shadow(hook));
  }
}

// Workaround for the engine's build shim: it sets window.__EXTEND__ only after main.js has run (ES imports are hoisted),
// and main.js reads it synchronously at start. This module is imported first, so register the hook here.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
