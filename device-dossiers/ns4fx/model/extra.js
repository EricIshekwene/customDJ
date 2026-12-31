// Device-specific shapes for the 4-deck controller (engine extension, our own geometry only).
// The engine draws a plain rounded box. This unit has a full-width upper shell (z 18.2 to the top face) with a rounded top
// edge, and a lower body whose ends sweep in toward the feet (front and rear elevations of the maker drawing), so the
// front and rear face prints must follow that curve. Also: a brushed finish on the plates, a 27-groove tear-drop jog crown,
// pads with a white-lit rim and a dark centre, silver-grey domed LAYER / SHIFT keys and the knurled cable restraint at the rear.
// All sizes come from dossier.json (body.measured, controls, rear_panel); nothing here is traced from a maker image.
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const E = d.body.engine || {}; const meas = d.body.measured || {};
  const SH0 = (meas.upper_shell_mm && meas.upper_shell_mm.z0) || 18.2; const EDGE = 2.5;
  const R = ((d.body.silhouette_top || {}).corner_radius_mm || {}).v || 4.3;
  const bodyMat = std({ color: E.body_color || '#151517', roughness: E.body_roughness ?? 0.78, metalness: 0.05 });
  const shade = (o) => { o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };
  const ctx2 = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
  const tex = (c) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';

  // rounded-rectangle outline (centred), as points
  const rrPts = (w, dd, r, seg = 8) => { const pts = []; r = Math.max(0.3, Math.min(r, w / 2 - 0.01, dd / 2 - 0.01));
    for (const [cx, cz, a0] of [[w / 2 - r, -dd / 2 + r, -Math.PI / 2], [w / 2 - r, dd / 2 - r, 0], [-w / 2 + r, dd / 2 - r, Math.PI / 2], [-w / 2 + r, -dd / 2 + r, Math.PI]])
      for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + r * Math.cos(a), cz + r * Math.sin(a)]); } return pts; };
  const rrShape = (w, dd, r) => new THREE.Shape(rrPts(w, dd, r).map(([x, z]) => new THREE.Vector2(x, z)));
  // a loft through rounded-rect rings: rings = [[y, w, d, r], ...] from top to bottom; closes both ends
  const loft = (rings) => { const R2 = rings.map(([y, w, dd, r]) => rrPts(w, dd, r).map(([x, z]) => [x, y, z])); const n = R2[0].length; const pos = [], idx = [];
    R2.forEach((rg) => rg.forEach((p) => pos.push(...p)));
    for (let k = 0; k < R2.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, c, b, b, c, e); }
    const last = R2.length - 1, ci = pos.length / 3; pos.push(0, R2[last][0][1], 0); for (let i = 0; i < n; i++) idx.push(last * n + i, last * n + (i + 1) % n, ci);
    const ct = pos.length / 3; pos.push(0, R2[0][0][1], 0); for (let i = 0; i < n; i++) idx.push((i + 1) % n, i, ct);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; };

  // end sweep of the lower body: x inset by height (p.7)
  const sweep = ((meas.lower_body_mm || {}).end_sweep_x_by_z || [[18.2, 4.3], [2.1, 45.6]]).slice().sort((a, b) => b[0] - a[0]);
  const xin = (z) => { if (z >= sweep[0][0]) return sweep[0][1]; for (let i = 0; i < sweep.length - 1; i++) { const [z0, x0] = sweep[i], [z1, x1] = sweep[i + 1]; if (z <= z0 && z >= z1) return x0 + (x1 - x0) * (z0 - z) / (z0 - z1); } return sweep[sweep.length - 1][1]; };
  const yin = (z) => (z > 6 ? 0 : 1.2 * Math.pow((6 - z) / (6 - FOOT), 1.5));

  // ---------- 1. body: hide the engine box, add the upper shell and the swept lower body ----------
  const bb = new THREE.Box3(), sz = new THREE.Vector3();
  for (const m of group.children) if (m.isMesh && m.geometry) { bb.setFromObject(m); bb.getSize(sz); if (Math.abs(sz.x - W) < 0.5 && Math.abs(sz.z - D) < 0.5 && sz.y > 10) m.visible = false; }
  const shellH = TOP - EDGE - SH0; const shell = new THREE.Mesh(new THREE.ExtrudeGeometry(rrShape(W, D, R), { depth: shellH, bevelEnabled: false, curveSegments: 10 }), bodyMat);
  shell.geometry.rotateX(Math.PI / 2); shell.position.y = TOP - EDGE; group.add(shade(shell));
  const rings = []; const NZ = 24;
  for (let i = 0; i <= NZ; i++) { const z = SH0 - (SH0 - FOOT) * i / NZ; const xi = xin(z), yi = yin(z); rings.push([z, W - 2 * xi, D - 2 * yi, Math.max(R, Math.min(8, R + (xi - 4.3) * 0.12))]); }
  group.add(shade(new THREE.Mesh(loft(rings), bodyMat)));
  // a thin dark line where the cheeks end over the swept lower body (ends only)
  for (const s of [-1, 1]) { const ln = new THREE.Mesh(new THREE.BoxGeometry(0.4, 0.5, D - 2 * R), std({ color: '#0a0a0b', roughness: 0.9 })); ln.position.set(s * (W / 2 - 0.05), SH0 + 0.1, 0); group.add(ln); }

  // ---------- 2. top face with a rounded edge (replaces the flat print plane, same texture) ----------
  const topM = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.geometry.type === 'ShapeGeometry');
  if (topM) {
    // brushed finish on the plates: fine horizontal streaks drawn into the engine's own top print
    const map = topM.material.map; const cv = map.image;
    if (cv && cv.getContext) { const x = cv.getContext('2d'); const k = cv.width / W; let s = 7;
      const rnd = () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
      for (const m of (d.body.modules || [])) { const [x0, y0, x1, y1] = m.rect; x.save(); x.beginPath(); x.rect(x0 * k, y0 * k, (x1 - x0) * k, (y1 - y0) * k); x.clip();
        for (let y = y0 * k; y < y1 * k; y += 1) { const a = rnd(); if (a < 0.55) continue; x.fillStyle = a > 0.8 ? 'rgba(255,255,255,0.045)' : 'rgba(0,0,0,0.05)';
          const L = (0.2 + rnd() * 0.8) * (x1 - x0) * k; const sx = x0 * k + rnd() * (x1 - x0) * k - L / 2; x.fillRect(sx, y, L, 1); }
        x.restore(); }
      map.needsUpdate = true; }
    const xs = [], ys = []; const edge = [0, 0.15, 0.4, 0.7, 1.0, 1.35, 1.7, 2.0, 2.3, 2.6, 3.1];
    const axis = (L, arr) => { for (const e of edge) arr.push(e); for (let v = 4; v < L - 3.9; v += 2) arr.push(v); for (const e of edge.slice().reverse()) arr.push(L - e); };
    axis(W, xs); axis(D, ys); const nx = xs.length, ny = ys.length; const pos = new Float32Array(nx * ny * 3), uv = new Float32Array(nx * ny * 2); const idx = [];
    const sd = (x, y) => { // inside distance to the rounded-rect outline; also returns the point clamped onto it
      const qx = Math.abs(x - W / 2) - (W / 2 - R), qy = Math.abs(y - D / 2) - (D / 2 - R);
      if (qx > 0 && qy > 0) { const L = Math.hypot(qx, qy); return [R - L, L > R ? [W / 2 + Math.sign(x - W / 2) * (W / 2 - R + qx * R / L), D / 2 + Math.sign(y - D / 2) * (D / 2 - R + qy * R / L)] : null]; }
      return [Math.min(x, W - x, y, D - y), null]; };
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { let x = xs[i], y = ys[j]; let [dist, cl] = sd(x, y); if (dist < 0 && cl) { [x, y] = cl; dist = 0; }
      const t = Math.max(0, EDGE - Math.max(0, dist)); const drop = dist >= EDGE ? 0 : EDGE - Math.sqrt(Math.max(0, EDGE * EDGE - t * t));
      const k = j * nx + i; pos[k * 3] = x - W / 2; pos[k * 3 + 1] = 0.02 - drop; pos[k * 3 + 2] = y; uv[k * 2] = x / W; uv[k * 2 + 1] = 1 - y / D; }
    for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) { const a = j * nx + i, b = a + 1, c = a + nx, e = c + 1; idx.push(a, c, b, b, c, e); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
    const nm = new THREE.Mesh(g, topM.material); nm.receiveShadow = true; panel.add(nm); topM.visible = false;
  }

  // ---------- 3. face print planes: front / rear follow the end sweep, the ends keep the cheek band ----------
  for (const m of group.children.slice()) {
    if (!(m.isMesh && m.geometry && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map && Math.abs(m.position.y - (FOOT + TOP) / 2) < 1)) continue;
    const z0 = FOOT, z1 = TOP; const zt = TOP - EDGE - 0.05; const map = m.material.map; const isEnd = Math.abs(Math.abs(m.position.x) - W / 2) < 1;
    if (isEnd) { const w = m.geometry.parameters.width; const za = SH0 + 0.4, zb = zt; const g = new THREE.PlaneGeometry(w, zb - za); const uv = g.attributes.uv;
      for (let i = 0; i < uv.count; i++) { const v = uv.getY(i); uv.setY(i, ((za + v * (zb - za)) - z0) / (z1 - z0)); } m.geometry = g; m.position.y = (za + zb) / 2; continue; }
    const pts = [[-W / 2 + R, zt], [W / 2 - R, zt]]; const zb = 6.0;
    for (let z = SH0; z >= zb - 1e-6; z -= 0.5) pts.push([W / 2 - Math.max(R, xin(z)) - 0.3, z]);
    for (let z = zb; z <= SH0 + 1e-6; z += 0.5) pts.push([-W / 2 + Math.max(R, xin(z)) + 0.3, z]);
    const zc = m.position.y; const sh = new THREE.Shape(pts.map(([u, z]) => new THREE.Vector2(u, z - zc))); const g = new THREE.ShapeGeometry(sh);
    const p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) + W / 2) / W, (p.getY(i) + zc - z0) / (z1 - z0));
    m.geometry = g; map.repeat.set(1, 1); map.offset.set(0, 0); map.needsUpdate = true;
  }

  // ---------- 4. per-control tweaks ----------
  const byPos = new Map(); for (const c of d.top_panel.controls) byPos.set(`${X(c.x).toFixed(2)}|${c.y.toFixed(2)}`, c);
  const ctlOf = (o) => byPos.get(`${o.position.x.toFixed(2)}|${o.position.z.toFixed(2)}`);
  const rimMat = K.lit('#dfe2e6', 0.55);
  const drawIcon = (x, name, cx, cy, s, col) => { x.fillStyle = col; const tri = (x0, dir) => { x.beginPath(); x.moveTo(x0, cy - s / 2); x.lineTo(x0 + dir * s * 0.8, cy); x.lineTo(x0, cy + s / 2); x.closePath(); x.fill(); };
    if (name === 'search_fwd') { tri(cx - s * 0.8, 1); tri(cx, 1); } else if (name === 'search_back') { tri(cx + s * 0.8, -1); tri(cx, -1); }
    else if (name === 'skip_back') { x.fillRect(cx - s * 1.0, cy - s / 2, s * 0.18, s); tri(cx, -1); tri(cx + s * 0.8, -1); } };
  for (const o of panel.children.slice()) {
    if (!o.isGroup) continue; const c = ctlOf(o); if (!c) continue;
    if (c.type === 'performance_pad') { // translucent rim lit white, dark rubber centre with the legend
      const h = c.h || 2.8, w = c.w, dd = c.d; o.traverse((m) => { if (m.isMesh) m.material = rimMat;});
      const cw = (c.centre && c.centre.w) || w - 2, cd = (c.centre && c.centre.d) || dd - 2;
      const px = 40; const [cv, x] = ctx2(Math.round(cw * px), Math.round(cd * px)); x.fillStyle = c.cap_color || '#1c1c1e'; x.fillRect(0, 0, cv.width, cv.height);
      x.fillStyle = 'rgba(255,255,255,0.03)'; x.fillRect(0, 0, cv.width, cv.height * 0.45);
      const ly = cv.height * 0.8; const lc = '#e9e9ec';
      if (c.cap_text) { x.fillStyle = lc; x.font = `600 ${2.1 * 1.38 * px}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(c.cap_text, cv.width / 2, ly); }
      if (c.cap_icon) drawIcon(x, c.cap_icon, cv.width / 2 - 0.3 * px, ly, 1.6 * px, lc);
      const t = tex(cv);
      const g = new THREE.ShapeGeometry(rrShape(cw, cd, 0.8), 6); const uvA = g.attributes.uv, pA = g.attributes.position;
      for (let i = 0; i < uvA.count; i++) uvA.setXY(i, pA.getX(i) / cw + 0.5, pA.getY(i) / cd + 0.5);
      g.rotateX(-Math.PI / 2); const top = new THREE.Mesh(g, std({ map: t, roughness: 0.85, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.1 })); top.position.y = h + 0.03; o.add(top);
    }
    if (c.type === 'button' && /grey_dome/.test(c.style || '')) { // silver-grey domed LAYER / SHIFT keys in a dark ring
      o.clear(); const r = c.dia / 2, h = c.h || 2.5; const pts = []; for (let i = 0; i <= 12; i++) { const a = i / 12 * Math.PI / 2; pts.push(new THREE.Vector2(r * Math.cos(a), h * 0.45 + (h * 0.55) * Math.sin(a))); }
      pts.unshift(new THREE.Vector2(r, 0)); pts.reverse(); pts.unshift(new THREE.Vector2(0, h));
      const [cv, x] = ctx2(512, 512); const gr = x.createRadialGradient(220, 200, 20, 256, 256, 260); gr.addColorStop(0, '#c9cbce'); gr.addColorStop(1, c.cap_color || '#9a9ca0'); x.fillStyle = gr; x.fillRect(0, 0, 512, 512);
      x.fillStyle = c.light || '#ff3b30'; x.font = `600 ${3.0 * 1.38 * 512 / c.dia}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(c.cap_text || '', 256, 262);
      const t = tex(cv); const dome = new THREE.Mesh(new THREE.LatheGeometry(pts, 64), std({ color: 0xffffff, map: t, roughness: 0.38, metalness: 0.25, side: THREE.DoubleSide }));
      const p = dome.geometry.attributes.position, u = dome.geometry.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, p.getX(i) / c.dia + 0.5, 0.5 - p.getZ(i) / c.dia);
      o.add(shade(dome)); const ring = new THREE.Mesh(new THREE.RingGeometry(r, (c.ring_outer_dia || c.dia + 5) / 2, 64), std({ color: '#0d0d0e', roughness: 0.6 })); ring.rotation.x = -Math.PI / 2; ring.position.y = 0.04; o.add(ring);
      const bez = new THREE.Mesh(new THREE.RingGeometry((c.hole_dia || c.dia + 3) / 2, (c.ring_outer_dia || c.dia + 5) / 2, 64), std({ color: '#2b2c2f', roughness: 0.4, metalness: 0.5 })); bez.rotation.x = -Math.PI / 2; bez.position.y = 0.06; o.add(bez);
    }
    if (c.type === 'jog_wheel') { // crown with 27 tear-drop grooves instead of the engine's dimples
      const Rb = c.dia / 2, Rt = (c.top_dia || c.dia * 0.88) / 2, h = c.h || 14;
      o.traverse((m) => { if (m.isInstancedMesh) m.visible = false; });
      const rim = o.children.find((m) => m.isMesh && m.geometry.type === 'LatheGeometry' && m.geometry.parameters.points.some((p) => Math.abs(p.y - h) < 0.01));
      const prof = [[Rb, 0], [Rb, 0.8], [Rt + 1.0, h - 1.0], [Rt + 0.3, h - 0.15], [Rt, h]].map(([r, y]) => new THREE.Vector2(r, y));
      if (rim) rim.geometry = new THREE.LatheGeometry(prof, 216);
      const n = c.scallops || 27; const slope = Math.atan2(Rb - Rt, h); const gm = std({ color: '#08080a', roughness: 0.5, metalness: 0.25 });
      const geo = new THREE.SphereGeometry(1, 24, 18); const L = Math.hypot(Rb - Rt, h);
      { const gp = geo.attributes.position; for (let i = 0; i < gp.count; i++) { const y = gp.getY(i); const k = y > 0 ? 1 - 0.7 * y : 1 - 0.15 * y * y; gp.setX(i, gp.getX(i) * k); gp.setZ(i, gp.getZ(i) * k); } geo.computeVertexNormals(); }
      const im = new THREE.InstancedMesh(geo, gm, n); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler();
      const a0 = ((c.scallop_first_deg ?? 180) * Math.PI) / 180;
      for (let i = 0; i < n; i++) { const a = a0 + i / n * Math.PI * 2; const yy = h * 0.5; const rr = Rb - (Rb - Rt - 1.0) * (yy - 0.8) / (h - 1.8) - 0.45;
        e.set(0, -a, 0, 'YXZ'); q.setFromEuler(e); const tilt = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), slope); q.multiply(tilt);
        m4.compose(new THREE.Vector3(rr * Math.cos(a), yy, rr * Math.sin(a)), q, new THREE.Vector3(1.2, L * 0.42, (c.scallop_len_mm || 9) / 2)); im.setMatrixAt(i, m4); }
      o.add(im);
      // the record-groove top reads near black on the unit: darken the engine's satin top and its groove rings
      o.traverse((m) => { if (m.isMesh && m.geometry.type === 'RingGeometry' && m.material && m.material.color && m.material.color.getHex() !== 0xc4c6c9 && m.position.y > h - 0.5 && m.position.y < h + 0.05) {
        const inner = m.geometry.parameters.innerRadius; if (inner < 30) { m.material = m.material.clone(); m.material.color.set('#0d0d0f'); m.material.roughness = 0.5; m.material.metalness = 0.1; } } });
    }
  }

  // ---------- 5. rear: grey power key cap, knurled cable restraint ----------
  for (const c of ((d.rear_panel || {}).controls || [])) { if (c.id !== 'rear.power') continue;
    const k = new THREE.Mesh(new THREE.CylinderGeometry(c.dia / 2 - 0.2, c.dia / 2, (c.protrude || 2) + 0.1, 40), std({ color: '#8d8f93', roughness: 0.45, metalness: 0.3 }));
    k.rotation.x = Math.PI / 2; k.position.set(X(c.x), c.z, -D / 2 - ((c.protrude || 2) + 0.1) / 2); group.add(shade(k)); }
  for (const c of ((d.rear_panel || {}).controls || [])) {
    if (c.style !== 'cable_restraint') continue; const r = (c.dia || 8) / 2, L = c.protrude || 9.5; const mat = std({ color: '#c9cacc', roughness: 0.45, metalness: 0.3 });
    const post = new THREE.Group(); const body = new THREE.Mesh(new THREE.CylinderGeometry(r, r, L - 1, 36), mat); body.position.y = (L - 1) / 2; post.add(body);
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(r + 0.6, r + 0.6, 1.2, 36), mat); cap.position.y = L - 0.6; post.add(cap);
    for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; const rib = new THREE.Mesh(new THREE.BoxGeometry(0.5, 1.2, 0.5), std({ color: '#a9abae', roughness: 0.5, metalness: 0.3 })); rib.position.set((r + 0.65) * Math.cos(a), L - 0.6, (r + 0.65) * Math.sin(a)); post.add(rib); }
    post.rotation.x = -Math.PI / 2; post.position.set(X(c.x), c.z, -D / 2); group.add(shade(post));
  }
}

// build.mjs assigns window.__EXTEND__ in its entry shim after its imports have run (ES imports are hoisted), but main.js
// reads it synchronously when it starts, so the hook would be missed. Registering here, at import time, fixes the order.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
