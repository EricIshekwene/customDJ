// Device-specific shapes for the 2-channel controller (engine extension, our own geometry only).
// Started from ../mixtrack-platinum-fx/model/extra.js (copied, not imported): the two units share the chassis.
// The engine draws a plain rounded box; this unit has an upper shell (z 13.2 to the top face) with a rounded top edge and a
// lower body whose ends sweep up (front and rear renders), so only the shell reaches the end faces. Also: a 27-groove jog
// crown, pads with a lit rim and a dark centre, light grey transport keys, a grey domed SHIFT key, the rear I/O plate screw,
// and (new for this unit) the printed jog centre: two thin rings with 114 radial ticks and a white double-bar needle marker.
// The maker logo inside the tick ring is a brand mark and is left blank. All sizes come from dossier.json; nothing here is
// traced from a maker image.
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const E = d.body.engine || {}; const meas = d.body.measured || {};
  const SH0 = (meas.upper_shell_mm && meas.upper_shell_mm.z0) || 13.2; const EDGE = 2.0; const R = 4.2;
  const bodyMat = std({ color: E.body_color || '#1b1b1d', roughness: E.body_roughness ?? 0.78, metalness: 0.05 });
  const lowMat = std({ color: '#151517', roughness: 0.7, metalness: 0.05, side: THREE.DoubleSide });
  const shade = (o) => { o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };
  const ctx2 = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
  const tex = (c) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';

  // rounded-rectangle outline (centred), as points
  const rrPts = (w, dd, r, seg = 8) => { const pts = []; r = Math.max(0.3, Math.min(r, w / 2 - 0.01, dd / 2 - 0.01));
    for (const [cx, cz, a0] of [[w / 2 - r, -dd / 2 + r, -Math.PI / 2], [w / 2 - r, dd / 2 - r, 0], [-w / 2 + r, dd / 2 - r, Math.PI / 2], [-w / 2 + r, -dd / 2 + r, Math.PI]])
      for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + r * Math.cos(a), cz + r * Math.sin(a)]); } return pts; };
  const rrShape = (w, dd, r) => new THREE.Shape(rrPts(w, dd, r).map(([x, z]) => new THREE.Vector2(x, z)));
  // a loft through rounded-rect rings: rings = [[y, w, d, r], ...] from top to bottom; closes the bottom
  const loft = (rings) => { const R2 = rings.map(([y, w, dd, r]) => rrPts(w, dd, r).map(([x, z]) => [x, y, z])); const n = R2[0].length; const pos = [], idx = [];
    R2.forEach((rg) => rg.forEach((p) => pos.push(...p)));
    for (let k = 0; k < R2.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, c, b, b, c, e); }
    const last = R2.length - 1, ci = pos.length / 3; pos.push(0, R2[last][0][1], 0); for (let i = 0; i < n; i++) idx.push(last * n + i, last * n + (i + 1) % n, ci);
    const top0 = 0, ct = pos.length / 3; pos.push(0, R2[0][0][1], 0); for (let i = 0; i < n; i++) idx.push(top0 + (i + 1) % n, top0 + i, ct);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; };

  // ---------- 1. body: hide the engine box, add the upper shell and the swept lower body ----------
  const bb = new THREE.Box3(), sz = new THREE.Vector3();
  for (const m of group.children) if (m.isMesh && m.geometry) { bb.setFromObject(m); bb.getSize(sz); if (Math.abs(sz.x - W) < 0.5 && Math.abs(sz.z - D) < 0.5 && sz.y > 10) m.visible = false; }
  const shellH = TOP - EDGE - SH0; const shell = new THREE.Mesh(new THREE.ExtrudeGeometry(rrShape(W, D, R), { depth: shellH, bevelEnabled: false, curveSegments: 10 }), bodyMat);
  shell.geometry.rotateX(Math.PI / 2); shell.position.y = TOP - EDGE; group.add(shade(shell));
  // the joint line under the shell: a thin dark lip
  const lip = new THREE.Mesh(new THREE.ExtrudeGeometry(rrShape(W - 0.6, D - 0.6, R - 0.3), { depth: 0.6, bevelEnabled: false }), std({ color: '#0b0b0c', roughness: 0.9 }));
  lip.geometry.rotateX(Math.PI / 2); lip.position.y = SH0 + 0.05; group.add(lip);
  // lower body: x inset by height from the measured end sweep, small front/rear chamfer
  const sweep = ((meas.lower_body_mm || {}).end_sweep_x_by_z || [[13.8, 2], [13.4, 6], [12.4, 10], [10.4, 15], [8.6, 18], [6.5, 21], [3.9, 24], [0, 27]]).slice().sort((a, b) => b[0] - a[0]);
  const xin = (z) => { for (let i = 0; i < sweep.length - 1; i++) { const [z0, x0] = sweep[i], [z1, x1] = sweep[i + 1]; if (z <= z0 && z >= z1) return x0 + (x1 - x0) * (z0 - z) / (z0 - z1); } return z > sweep[0][0] ? sweep[0][1] : sweep[sweep.length - 1][1]; };
  const rings = []; const NZ = 14;
  for (let i = 0; i <= NZ; i++) { const z = SH0 - (SH0 - FOOT) * i / NZ; const yi = 0.3 + 2.3 * Math.pow(i / NZ, 1.6); const xi = xin(z);
    rings.push([z, W - 2 * xi, D - 2 * yi, Math.min(6, 2 + xi * 0.15)]); }
  group.add(shade(new THREE.Mesh(loft(rings), lowMat)));

  // ---------- 2. top face with a rounded edge (replaces the flat print plane, same texture) ----------
  const topM = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.geometry.type === 'ShapeGeometry');
  if (topM) {
    const xs = [], ys = []; const edge = [0, 0.15, 0.4, 0.7, 1.0, 1.35, 1.7, 2.0, 2.4, 2.9];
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

  // ---------- 3. face print planes: keep only the upper shell band ----------
  for (const m of group.children) if (m.isMesh && m.geometry && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map && Math.abs(m.position.y - (FOOT + TOP) / 2) < 1) {
    const p = m.geometry.parameters; const w = p.width; const z0 = FOOT, z1 = TOP; const za = SH0 + 0.4, zb = TOP - EDGE - 0.05;
    const g = new THREE.PlaneGeometry(w, zb - za); const uv = g.attributes.uv;
    for (let i = 0; i < uv.count; i++) { const v = uv.getY(i); uv.setY(i, ((za + v * (zb - za)) - z0) / (z1 - z0)); }
    m.geometry = g; m.position.y = (za + zb) / 2;
  }

  // ---------- 4. per-control tweaks ----------
  const byPos = new Map(); for (const c of d.top_panel.controls) byPos.set(`${X(c.x).toFixed(2)}|${c.y.toFixed(2)}`, c);
  const ctlOf = (o) => byPos.get(`${o.position.x.toFixed(2)}|${o.position.z.toFixed(2)}`);
  const red = '#ff2a2a'; const litRed = K.lit(red, 1.25);
  const drawIcon = (x, name, cx, cy, s, col) => { x.fillStyle = col; const tri = (x0, dir) => { x.beginPath(); x.moveTo(x0, cy - s / 2); x.lineTo(x0 + dir * s * 0.8, cy); x.lineTo(x0, cy + s / 2); x.closePath(); x.fill(); };
    if (name === 'search_fwd') { tri(cx - s * 0.8, 1); tri(cx, 1); } else if (name === 'search_back') { tri(cx + s * 0.8, -1); tri(cx, -1); }
    else if (name === 'skip_back') { x.fillRect(cx - s * 1.0, cy - s / 2, s * 0.18, s); tri(cx, -1); tri(cx + s * 0.8, -1); } };
  for (const o of panel.children.slice()) {
    if (!o.isGroup) continue; const c = ctlOf(o); if (!c) continue;
    if (c.type === 'performance_pad') { // lit rubber walls and rim, dark centre with the legend
      const h = c.h || 2.8, w = c.w, dd = c.d; o.traverse((m) => { if (m.isMesh) m.material = litRed; });
      const px = 40; const [cv, x] = ctx2(Math.round(w * px), Math.round(dd * px)); x.fillStyle = c.cap_color || '#2f3032'; x.fillRect(0, 0, cv.width, cv.height);
      x.fillStyle = 'rgba(255,255,255,0.035)'; x.fillRect(0, 0, cv.width, cv.height * 0.45);
      const ly = cv.height * 0.8; if (c.cap_text) { x.fillStyle = red; x.font = `600 ${2.2 * 1.38 * px}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(c.cap_text, cv.width / 2, ly); }
      if (c.cap_icon) drawIcon(x, c.cap_icon, cv.width / 2 - 0.3 * px, ly, 1.7 * px, red);
      const t = tex(cv); const inset = 1.15;
      const g = new THREE.ShapeGeometry(rrShape(w - 2 * inset, dd - 2 * inset, 0.8), 6); const uvA = g.attributes.uv, pA = g.attributes.position;
      for (let i = 0; i < uvA.count; i++) uvA.setXY(i, pA.getX(i) / (w - 2 * inset) + 0.5, pA.getY(i) / (dd - 2 * inset) + 0.5);
      g.rotateX(-Math.PI / 2); const top = new THREE.Mesh(g, std({ map: t, roughness: 0.85, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.12 })); top.position.y = h + 0.03; o.add(top);
    }
    if (c.type === 'button' && /silver_cap/.test(c.style || '')) { // light grey rubber keys with coloured legends
      const silver = std({ color: c.cap_color || '#cfd0d2', roughness: 0.42, metalness: 0.35 });
      o.traverse((m) => { if (m.isMesh && Array.isArray(m.material)) { m.material = m.material.map((mm, i) => { if (i === 2) { const f = mm.clone(); f.emissiveIntensity = 0.3; f.roughness = 0.42; return f; } return silver; }); } });
    }
    if (c.type === 'button' && /grey_dome/.test(c.style || '')) { // grey domed SHIFT key
      o.clear(); const r = c.dia / 2, h = c.h || 2.5; const pts = []; for (let i = 0; i <= 12; i++) { const a = i / 12 * Math.PI / 2; pts.push(new THREE.Vector2(r * Math.cos(a) * (i === 0 ? 1 : 1), h * 0.45 + (h * 0.55) * Math.sin(a) * 1.0)); }
      pts.unshift(new THREE.Vector2(r, 0)); pts.reverse(); pts.unshift(new THREE.Vector2(0, h));
      const [cv, x] = ctx2(512, 512); const gr = x.createRadialGradient(220, 200, 20, 256, 256, 260); gr.addColorStop(0, '#b4b6ba'); gr.addColorStop(1, c.cap_color || '#8d8f93'); x.fillStyle = gr; x.fillRect(0, 0, 512, 512);
      x.fillStyle = c.light || '#ff3b30'; x.font = `600 ${3.4 * 1.38 * 512 / c.dia}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(c.cap_text || '', 256, 262);
      const t = tex(cv); const dome = new THREE.Mesh(new THREE.LatheGeometry(pts, 64), std({ color: 0xffffff, map: t, roughness: 0.4, metalness: 0.2, side: THREE.DoubleSide }));
      // planar UVs from above so the legend reads on the dome
      const p = dome.geometry.attributes.position, u = dome.geometry.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, p.getX(i) / c.dia + 0.5, 0.5 - p.getZ(i) / c.dia);
      o.add(shade(dome)); const ring = new THREE.Mesh(new THREE.RingGeometry(r, (c.ring_outer_dia || c.dia + 5) / 2, 64), std({ color: '#0d0d0e', roughness: 0.6 })); ring.rotation.x = -Math.PI / 2; ring.position.y = 0.04; o.add(ring);
    }
    if (c.type === 'jog_wheel' && c.centre_print) { // printed centre: rings, radial ticks and the needle marker (our own drawing)
      const cp = c.centre_print; const h = c.h || 14; const Rm = (cp.needle && cp.needle.to_r) || 63; const N = 2048; const S = N / (2 * Rm);
      const [cv, x] = ctx2(N, N); x.clearRect(0, 0, N, N); const cx = N / 2, cy = N / 2; const col = cp.color || '#d9dadc';
      const ring = (r, w) => { x.beginPath(); x.arc(cx, cy, r * S, 0, Math.PI * 2); x.lineWidth = w * S; x.strokeStyle = col; x.stroke(); };
      ring(cp.inner_line_dia / 2, cp.line_mm || 0.6); ring(cp.outer_line_dia / 2 - (cp.line_mm || 0.6) / 2, cp.line_mm || 0.6);
      x.strokeStyle = col; x.lineWidth = 0.45 * S;
      for (let i = 0; i < (cp.ticks || 114); i++) { const a = i / (cp.ticks || 114) * Math.PI * 2; x.beginPath();
        x.moveTo(cx + Math.cos(a) * cp.tick_r0 * S, cy + Math.sin(a) * cp.tick_r0 * S); x.lineTo(cx + Math.cos(a) * cp.tick_r1 * S, cy + Math.sin(a) * cp.tick_r1 * S); x.stroke(); }
      if (cp.needle) { const nd = cp.needle; const bw = nd.bar_mm || 1.6, gw = nd.gap_mm || 0.8; x.save(); x.translate(cx, cy); x.rotate((nd.angle_deg || 0) * Math.PI / 180);
        const y0 = -nd.to_r * S, y1 = -nd.from_r * S; x.fillStyle = '#050505'; x.fillRect(-(gw / 2 + bw + 0.25) * S, y0, (gw + 2 * bw + 0.5) * S, y1 - y0);
        x.fillStyle = nd.color || '#f2f2f2'; x.fillRect(-(gw / 2 + bw) * S, y0, bw * S, y1 - y0); x.fillRect((gw / 2) * S, y0, bw * S, y1 - y0);
        x.fillStyle = nd.gap_color || '#3a3b3d'; x.fillRect(-(gw / 2) * S, y0, gw * S, y1 - y0); x.restore(); }
      const t = tex(cv); const disc = new THREE.Mesh(new THREE.CircleGeometry(Rm, 128), std({ map: t, transparent: true, alphaTest: 0.05, roughness: 0.35, metalness: 0.4, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.18 }));
      disc.rotation.x = -Math.PI / 2; disc.position.y = h + 0.06; o.add(disc);
      const RT = (c.top_dia || c.dia * 0.88) / 2; // glossy black platter top (the engine's gloss preset reads grey under the studio light)
      for (const m of o.children) if (m.isMesh && m.geometry.type === 'RingGeometry' && m.geometry.parameters.innerRadius < 0.5 && Math.abs(m.geometry.parameters.outerRadius - RT) < 0.05)
        m.material = std({ color: c.top_color || '#0b0b0c', roughness: 0.32, metalness: 0.05 });
    }
    if (c.type === 'jog_wheel') { // crown with 27 tear-drop grooves instead of the engine's dimples
      const Rb = c.dia / 2, Rt = (c.top_dia || c.dia * 0.88) / 2, h = c.h || 14;
      o.traverse((m) => { if (m.isInstancedMesh) m.visible = false; });
      const rim = o.children.find((m) => m.isMesh && m.geometry.type === 'LatheGeometry' && m.geometry.parameters.points.some((p) => Math.abs(p.y - h) < 0.01));
      const prof = [[Rb, 0], [Rb, 0.8], [Rt + 0.9, h - 0.9], [Rt + 0.3, h - 0.15], [Rt, h]].map(([r, y]) => new THREE.Vector2(r, y));
      if (rim) rim.geometry = new THREE.LatheGeometry(prof, 216);
      const n = c.scallops || 27; const slope = Math.atan2(Rb - Rt, h); const gm = std({ color: '#09090a', roughness: 0.5, metalness: 0.25 });
      const geo = new THREE.SphereGeometry(1, 24, 18); const L = Math.hypot(Rb - Rt, h);
      { const gp = geo.attributes.position; for (let i = 0; i < gp.count; i++) { const y = gp.getY(i); const k = y > 0 ? 1 - 0.7 * y : 1 - 0.15 * y * y; gp.setX(i, gp.getX(i) * k); gp.setZ(i, gp.getZ(i) * k); } geo.computeVertexNormals(); } // tear-drop: narrow at the top
      const im = new THREE.InstancedMesh(geo, gm, n); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler();
      const a0 = ((c.scallop_first_deg ?? 180) * Math.PI) / 180;
      for (let i = 0; i < n; i++) { const a = a0 + i / n * Math.PI * 2; const yy = h * 0.5; const rr = Rb - (Rb - Rt - 0.9) * (yy - 0.8) / (h - 1.7) - 0.45;
        e.set(0, -a, 0, 'YXZ'); q.setFromEuler(e); const tilt = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), slope); q.multiply(tilt);
        m4.compose(new THREE.Vector3(rr * Math.cos(a), yy, rr * Math.sin(a)), q, new THREE.Vector3(1.2, L * 0.42, (c.scallop_len_mm || 8) / 2)); im.setMatrixAt(i, m4); }
      o.add(im);
    }
  }

  // ---------- 5. rear I/O plate screw ----------
  for (const s of ((d.rear_panel || {}).extras || [])) { const m = new THREE.Mesh(new THREE.CylinderGeometry(s.dia / 2, s.dia / 2, 0.8, 20), std({ color: '#202022', roughness: 0.5, metalness: 0.6 }));
    m.rotation.x = Math.PI / 2; m.position.set(X(s.x), s.z, -D / 2 - 0.3); group.add(m); }
}

// build.mjs assigns window.__EXTEND__ in its entry shim after its imports have run (ES imports are hoisted), but main.js
// reads it synchronously when it starts, so the hook would be missed. Registering here, at import time, fixes the order.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
