// Device-specific shapes the engine does not draw yet (compact 2-deck DJ controller).
// Everything is read from dossier.json; nothing here is traced from any downloaded file.
//  1. shell: walls that lean out toward the desk (more at the front) and a chamfered top edge; the engine box is hidden
//  2. face prints on the leaning walls (headphone icon, panel joints, rear well and legends), RCA colour rings, the
//     post between the RCA jacks, the USB strain-relief boot and a short braided cable
//  3. jogs: twisted faceted cone, light top ring, groove band, centre ring marker
//  4. browse encoder: sloped chrome collar and the lit ring; grooved tops on the browse and filter knobs
//  5. assist key list icon, LOOP lit ring, corner triangles on keys with a Shift function, Beatmatch Guide key arrows
//  6. light-guide arrows (tempo and beat align) as flat lit triangles; pad numbers
export default function extend(group, d, THREE, { panel, X, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const C = Object.fromEntries(d.top_panel.controls.map((c) => [c.id, c]));
  const E = d.body.engine || {}; const M = d.body.measured || {};
  const shadow = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const onPanel = (m, x, y, h = 0) => { m.position.set(X(x), h, y); panel.add(shadow(m)); return m; };
  const lathe = (pts, mat, seg = 96) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const flatRing = (r0, r1, mat, seg = 128, t0 = 0, tl = Math.PI * 2) => { const m = new THREE.Mesh(new THREE.RingGeometry(r0, r1, seg, 1, t0, tl), mat); m.rotation.x = -Math.PI / 2; return m; };
  const litMat = (hex, k = 1.0) => { const c = new THREE.Color(hex); return std({ color: c.clone().multiplyScalar(0.45), emissive: c, emissiveIntensity: k, roughness: 0.4 }); };
  const tex = (wpx, hpx, draw) => { const cv = document.createElement('canvas'); cv.width = wpx; cv.height = hpx; const x = cv.getContext('2d'); draw(x, wpx, hpx); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';
  const chrome = std({ color: 0xd6d8dc, roughness: 0.16, metalness: 1.0 });
  const bodyMat = std({ color: E.body_color || '#1b1b1d', roughness: E.body_roughness ?? 0.7, metalness: 0.05 });

  // ---------------------------------------------------------------- 1. shell
  const lean = (M.wall_lean_mm && M.wall_lean_mm.v) || { sides: 1.26, rear: 1.26, front: 2.87 };
  const chf = (M.top_chamfer_mm && M.top_chamfer_mm.v) || { front: 1.2, rear: 1.6, sides: 1.77, height_front: 1.1, height_rear: 1.8 };
  const chH = (z) => chf.height_rear + (chf.height_front - chf.height_rear) * (z + D / 2) / D; // z in group coords (rear -D/2)
  const box = group.children.find((o) => o.isMesh); if (box) box.visible = false;
  const SEG = 8;
  const ring = (x0, x1, z0, z1, r, yOf) => { const pts = [];
    for (const [cx, cz, a0] of [[x1 - r, z0 + r, -Math.PI / 2], [x1 - r, z1 - r, 0], [x0 + r, z1 - r, Math.PI / 2], [x0 + r, z0 + r, Math.PI]])
      for (let i = 0; i <= SEG; i++) { const a = a0 + (i / SEG) * Math.PI / 2; const x = cx + r * Math.cos(a), z = cz + r * Math.sin(a); pts.push([x, yOf(x, z), z]); }
    return pts; };
  const BASE = FOOT + 0.8;
  const rings = [
    ring(-W / 2, W / 2, -D / 2, D / 2, 2.0, (x, z) => TOP - chH(z)),
    ring(-W / 2 - lean.sides, W / 2 + lean.sides, -D / 2 - lean.rear, D / 2 + lean.front, 2.6, () => BASE),
    ring(-W / 2 - lean.sides + 0.7, W / 2 + lean.sides - 0.7, -D / 2 - lean.rear + 0.7, D / 2 + lean.front - 0.7, 2.0, () => FOOT),
  ];
  { const pos = [], idx = []; const n = rings[0].length; rings.forEach((rg) => rg.forEach((p) => pos.push(...p)));
    for (let k = 0; k < rings.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, c, b, b, c, e); }
    const cI = pos.length / 3; pos.push(0, FOOT, (lean.front - lean.rear) / 2); for (let i = 0; i < n; i++) idx.push(2 * n + i, cI, 2 * n + (i + 1) % n);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
    const shell = new THREE.Mesh(g, bodyMat); bodyMat.side = THREE.DoubleSide; shell.castShadow = true; shell.receiveShadow = true; group.add(shell); }
  // chamfered top: replace the engine's flat top sheet by a flat centre plus a sloping band, keeping its texture mapping
  const top = panel.children.find((o) => o.isMesh && o.material && o.material.map && o.geometry && o.geometry.type === 'ShapeGeometry');
  if (top) {
    const inner = ring(-W / 2 + chf.sides, W / 2 - chf.sides, -D / 2 + chf.rear, D / 2 - chf.front, 1.0, () => 0);
    const outer = ring(-W / 2 + 0.02, W / 2 - 0.02, -D / 2 + 0.02, D / 2 - 0.02, 2.0, (x, z) => -chH(z) - 0.02 + 0.03);
    const pos = [], uv = [], idx = []; const n = inner.length;
    for (const p of [...inner, ...outer]) { pos.push(...p); uv.push(p[0] / W + 0.5, -p[2] / D + 0.5); }
    for (let i = 0; i < n; i++) { const a = i, b = (i + 1) % n, c = n + i, e = n + (i + 1) % n; idx.push(a, b, c, b, e, c); }
    const cI = pos.length / 3; pos.push(0, 0, (chf.rear - chf.front) / 2); uv.push(0.5, 0.5 - (chf.rear - chf.front) / 2 / D);
    for (let i = 0; i < n; i++) idx.push(i, cI, (i + 1) % n);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
    top.geometry.dispose(); top.geometry = g; top.material.side = THREE.DoubleSide;
  }

  // ---------------------------------------------------------------- 2. faces on the leaning walls
  const TOPf = TOP - chf.height_front, TOPr = TOP - chf.height_rear;
  const aF = Math.atan(lean.front / (TOPf - BASE)), aR = Math.atan(lean.rear / (TOPr - BASE));
  const outF = (z) => lean.front * (TOPf - z) / (TOPf - BASE), outR = (z) => lean.rear * (TOPr - z) / (TOPr - BASE);
  // a flat item on a wall: u along the face from the viewer's left, z height; obj built facing +z
  const onWall = (side, u, z, obj, lift = 0.06) => { const h = new THREE.Group(); const inner = new THREE.Group(); inner.add(obj); h.add(inner);
    if (side === 'front') { h.position.set(-W / 2 + u, z, D / 2 + outF(z) + lift); inner.rotation.x = aF; }
    else { h.position.set(W / 2 - u, z, -D / 2 - outR(z) - lift); h.rotation.y = Math.PI; inner.rotation.x = aR; }
    group.add(shadow(h)); return h; };
  const label = (text, size, color, wmm) => { const S = 40; const w = wmm || size * text.length * 0.75 + 1; const hm = size * 1.6;
    const t = tex(Math.round(w * S), Math.round(hm * S), (x, a, b) => { x.fillStyle = color; x.font = `600 ${size * 1.38 * S}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(text, a / 2, b / 2); });
    return new THREE.Mesh(new THREE.PlaneGeometry(w, hm), std({ map: t, transparent: true, roughness: 0.6, depthWrite: false })); };
  const F = d.front_panel || {}, R = d.rear_panel || {};
  for (const p of (F.prints || [])) {
    if (p.kind === 'printed_icon' && p.icon === 'headphones') { const s = p.size || 3.4;
      const t = tex(256, 256, (x) => { x.strokeStyle = p.color || '#d6d7da'; x.fillStyle = p.color || '#d6d7da'; x.lineWidth = 22; x.beginPath(); x.arc(128, 140, 84, Math.PI, 0); x.stroke(); x.fillRect(34, 132, 40, 74); x.fillRect(182, 132, 40, 74); });
      onWall('front', p.x, p.z, new THREE.Mesh(new THREE.PlaneGeometry(s, s), std({ map: t, transparent: true, roughness: 0.6, depthWrite: false }))); }
    if (p.kind === 'printed_line' && p.rect_xz) { const [x0, z0, x1, z1] = p.rect_xz;
      onWall('front', (x0 + x1) / 2, (z0 + z1) / 2, new THREE.Mesh(new THREE.PlaneGeometry(Math.max(0.4, x1 - x0), (z1 - z0) / Math.cos(aF)), std({ color: p.color || '#0c0c0d', roughness: 0.9 }))); }
  }
  for (const p of (R.prints || [])) {
    if (p.kind === 'recess' && p.rect_xz_rear_view) { const [u0, z0, u1, z1] = p.rect_xz_rear_view;
      onWall('rear', (u0 + u1) / 2, (z0 + z1) / 2, new THREE.Mesh(new THREE.PlaneGeometry(u1 - u0, (z1 - z0) / Math.cos(aR)), std({ color: p.color || '#0d0d0e', roughness: 0.85 }))); }
    if (p.kind === 'printed_text') onWall('rear', W - p.x, p.z, label(p.text, p.size || 1.7, p.color || '#d6d7da'));
  }
  for (const c of (R.controls || [])) {
    const u = c.x_rear_view ?? W - c.x;
    if (/^rca/.test(c.style)) { const col = c.style.includes('red') ? 0xc8302a : 0xe8e8ea; const m = new THREE.Mesh(new THREE.RingGeometry(2.4, (c.dia || 8.4) / 2, 48), std({ color: col, roughness: 0.4 }));
      onWall('rear', u, c.z, m, 0.9); }
    if (c.style === 'post') { const m = new THREE.Mesh(new THREE.CylinderGeometry(c.dia / 2, c.dia / 2, 3.2, 24), std({ color: 0x111113, roughness: 0.5 })); m.rotation.x = Math.PI / 2; m.position.z = 1.2; onWall('rear', u, c.z, m, 0); }
    if (c.style === 'cable_boot') { const b = c.boot || {}; const L = b.length_mm || 11, r = (b.dia || 9) / 2;
      const boot = lathe([[0, 0], [r, 0], [r, L * 0.35], [r * 0.62, L * 0.8], [r * 0.5, L], [0, L]], std({ color: b.color || 0x141416, roughness: 0.6 }), 32);
      boot.rotation.x = Math.PI / 2; onWall('rear', u, c.z, boot, 0);
      // braided cable: a short run back from the boot, then away to the left past the rear (as in the maker 3/4 and top renders; path estimated)
      const gx = -W / 2 + (W - u); const z0 = -D / 2 - outR(c.z) - L;
      const curve = new THREE.CatmullRomCurve3([[gx, c.z, z0 + 0.5], [gx - 0.5, c.z + 0.3, z0 - 8], [gx - 5, c.z + 1.0, z0 - 20], [gx - 18, c.z + 2.0, z0 - 40], [gx - 42, c.z + 2.5, z0 - 72], [gx - 72, c.z + 2.5, z0 - 108], [gx - 105, c.z + 2.5, z0 - 150]].map((p) => new THREE.Vector3(...p)));
      const bt = tex(256, 64, (x) => { x.fillStyle = '#b0282d'; x.fillRect(0, 0, 256, 64); x.strokeStyle = '#1c0d0e'; x.lineWidth = 10; for (let i = -8; i < 16; i++) { x.beginPath(); x.moveTo(i * 32, 0); x.lineTo(i * 32 + 40, 64); x.stroke(); } });
      bt.wrapS = bt.wrapT = THREE.RepeatWrapping; bt.repeat.set(90, 1);
      group.add(shadow(new THREE.Mesh(new THREE.TubeGeometry(curve, 160, 2.0, 12, false), std({ map: bt, roughness: 0.9, metalness: 0.0 }))));
      const t = 0.3, fp = curve.getPointAt(t), ft = curve.getTangentAt(t); // ferrite bead on the cable
      const fb = new THREE.Mesh(new THREE.CylinderGeometry(4.2, 4.2, 20, 24), std({ color: 0x151517, roughness: 0.5 })); fb.position.copy(fp); fb.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), ft); group.add(shadow(fb)); }
  }

  // ---------------------------------------------------------------- 3. jogs
  const facetMat = std({ color: 0x313236, roughness: 0.3, metalness: 0.5, flatShading: true });
  const grooveTex = (r0, r1, pitch) => tex(1024, 1024, (x, a) => { const k = a / 2 / r1; x.strokeStyle = 'rgba(92,94,100,0.95)'; x.lineWidth = Math.max(1, pitch * k * 0.35);
    for (let r = r0; r <= r1; r += pitch) { x.beginPath(); x.arc(a / 2, a / 2, r * k, 0, Math.PI * 2); x.stroke(); } });
  for (const id of ['deck_left.jog', 'deck_right.jog']) {
    const c = C[id]; if (!c) continue; const h = c.h || 11; const n = (c.facets && c.facets.count) || 24;
    const Rb = c.dia / 2 + 0.45, Rt = (c.top_dia || c.dia * 0.88) / 2 + 0.95, y0 = h * 0.24, y1 = h - 0.45, tw = (Math.PI * 2 / n) * 1.0; const pos = [];
    for (let i = 0; i < n; i++) { const a0 = i / n * Math.PI * 2, a1 = (i + 1) / n * Math.PI * 2;
      const b0 = [Rb * Math.cos(a0), y0, Rb * Math.sin(a0)], b1 = [Rb * Math.cos(a1), y0, Rb * Math.sin(a1)];
      const t0 = [Rt * Math.cos(a0 + tw), y1, Rt * Math.sin(a0 + tw)], t1 = [Rt * Math.cos(a1 + tw), y1, Rt * Math.sin(a1 + tw)];
      pos.push(...b0, ...t0, ...b1, ...b1, ...t0, ...t1); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals();
    const fm = new THREE.Mesh(g, facetMat); facetMat.side = THREE.DoubleSide; onPanel(fm, c.x, c.y);
    const lr = c.light_ring; if (lr) onPanel(flatRing(lr.inner_dia / 2, lr.outer_dia / 2, std({ color: lr.color || '#b9bbbf', roughness: 0.35, metalness: 0.3 })), c.x, c.y, h + 0.05);
    const gr = c.grooves; if (gr) { const r1 = gr.outer_dia / 2; onPanel(flatRing(gr.inner_dia / 2, r1, std({ map: grooveTex(gr.inner_dia / 2, r1, gr.pitch_mm || 0.6), transparent: true, roughness: 0.4, depthWrite: false })), c.x, c.y, h + 0.04); }
    const cm = c.centre_marker; if (cm) { onPanel(flatRing(cm.inner_dia / 2, cm.outer_dia / 2, std({ color: cm.color || '#e8e8ea', roughness: 0.4, emissive: 0x222222 }), 64, Math.PI * 0.62, Math.PI * 1.76), c.x, c.y, h + 0.06);
      const tip = new THREE.Mesh(new THREE.CircleGeometry(0.75, 3), std({ color: cm.color || '#e8e8ea', roughness: 0.4 })); tip.rotation.x = -Math.PI / 2; tip.rotation.z = Math.PI / 6;
      onPanel(tip, c.x + cm.outer_dia * 0.24, c.y - cm.outer_dia * 0.42, h + 0.06); }
  }

  // ---------------------------------------------------------------- 4. browse and filter details
  const b = C['mixer.browse'];
  if (b) { const co = b.chrome_collar || { inner_dia: 16.5, outer_dia: 24.1 }; const lr = b.lit_ring || { inner_dia: 24.1, outer_dia: 30.3, color: '#d9d2ff' };
    onPanel(lathe([[co.inner_dia / 2 - 0.2, 0], [co.outer_dia / 2, 0], [co.outer_dia / 2, 0.5], [co.inner_dia / 2 + 0.6, 2.8], [co.inner_dia / 2 - 0.2, 2.9]], chrome, 72), b.x, b.y);
    onPanel(flatRing(lr.inner_dia / 2, lr.outer_dia / 2, litMat(lr.color, 0.95)), b.x, b.y, 0.15);
    onPanel(lathe([[lr.outer_dia / 2, 0], [lr.outer_dia / 2 + 0.7, 0], [lr.outer_dia / 2 + 0.7, 0.5], [lr.outer_dia / 2, 0.5]], std({ color: 0x0c0c0d, roughness: 0.5 }), 72), b.x, b.y); }
  for (const c of d.top_panel.controls) {
    if (c.chrome_top_ring) { const ct = c.chrome_top_ring, h = c.h || 14, ri = ct.inner_dia / 2, ro = ct.outer_dia / 2;
      onPanel(lathe([[ri, h + 0.06], [ro - 0.5, h + 0.06], [ro + 0.03, h - 0.6], [ro + 0.03, h - 1.7], [ro - 0.25, h - 1.9]], chrome, 64), c.x, c.y); }
    if (!(c.top_finish && /groove/.test(c.top_finish))) continue; const r = c.chrome_top_ring ? c.chrome_top_ring.inner_dia / 2 : c.dia / 2 - (c.type === 'encoder' ? 1.4 : 1.1);
    onPanel(flatRing(0.4, r, std({ map: grooveTex(0.6, r, 0.45), transparent: true, roughness: 0.4, depthWrite: false }), 64), c.x, c.y, (c.h || 14) + 0.07);
  }

  // ---------------------------------------------------------------- 5. key details
  const a = C['mixer.assist'];
  if (a) { const r = a.dia / 2 - 0.4; const t = tex(256, 256, (x) => { x.fillStyle = '#ececee'; for (let i = 0; i < 4; i++) { const y = 70 + i * 38; x.beginPath(); x.arc(74, y, 9, 0, 7); x.fill(); x.fillRect(96, y - 6, 92, 12); } });
    const m = new THREE.Mesh(new THREE.CircleGeometry(r, 48), std({ map: t, transparent: true, roughness: 0.5, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.4, depthWrite: false }));
    m.rotation.x = -Math.PI / 2; onPanel(m, a.x, a.y, a.h + 0.05); }
  for (const c of d.top_panel.controls) {
    if (c.lit_ring && c.type === 'button') onPanel(flatRing(c.lit_ring.inner_dia / 2, c.lit_ring.outer_dia / 2, litMat(c.light || '#ff3346', 1.1), 64), c.x, c.y, c.h + 0.04);
    if (c.cap_mark && /triangle in the lower-right/.test(c.cap_mark)) { const s = new THREE.Shape(); const xr = c.w / 2 - 0.7, yb = c.d / 2 - 0.7, tw = Math.min(2.8, c.w * 0.18), th = Math.min(2.0, c.d * 0.36);
      s.moveTo(xr, -yb); s.lineTo(xr, -yb + th); s.lineTo(xr - tw, -yb); s.closePath(); // shape y up = toward the rear after the turn below
      const m = new THREE.Mesh(new THREE.ShapeGeometry(s), /lit/.test(c.cap_mark) ? litMat(c.light, 1.0) : std({ color: 0xeeeef0, roughness: 0.5, emissive: 0x555555 })); m.rotation.x = -Math.PI / 2; onPanel(m, c.x, c.y, c.h + 0.05); }
  }
  const bm = C['mixer.beatmatch_guide'];
  if (bm) { const wm = std({ color: 0xf0f0f2, roughness: 0.5, emissive: 0x777777, side: THREE.DoubleSide });
    for (const sx of [-1, 1]) { const s = new THREE.Shape(); s.moveTo(sx * 6.4, 1.3); s.lineTo(sx * 1.6, 0.4); s.lineTo(sx * 1.3, -1.4); s.closePath(); // wedges like the beat-align arrows
      const m = new THREE.Mesh(new THREE.ShapeGeometry(s), wm); m.rotation.x = -Math.PI / 2; onPanel(m, bm.x, bm.y, bm.h + 0.05); } }

  // ---------------------------------------------------------------- 6. light-guide triangles and pad numbers
  for (const c of d.top_panel.controls) {
    if (!c.triangle_mm) continue; const p = c.triangle_mm; const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(p.flatMap(([x, y]) => [X(x), 0.32, y]), 3)); g.computeVertexNormals();
    const m = new THREE.Mesh(g, litMat(c.light || '#ff2a2a', 1.15)); m.material.side = THREE.DoubleSide; panel.add(m);
  }
  for (const c of d.top_panel.controls) {
    if (c.type !== 'performance_pad' || !c.pad_number) continue; const np = c.number_print || {};
    const t = tex(256, 256, (x) => { x.fillStyle = np.color || '#2a1012'; x.font = `500 46px ${FONT}`; x.textAlign = 'right'; x.textBaseline = 'alphabetic'; x.fillText(String(c.pad_number), 238, 238); });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(c.w - 0.3, c.d - 0.3), std({ map: t, transparent: true, roughness: 0.6, depthWrite: false })); m.rotation.x = -Math.PI / 2; onPanel(m, c.x, c.y, c.h + 0.04);
  }
}

// The build shim sets window.__EXTEND__ after its imports run; registering here keeps older builds working too.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
