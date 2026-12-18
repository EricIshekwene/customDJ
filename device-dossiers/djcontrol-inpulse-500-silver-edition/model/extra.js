// Device-specific shapes the engine does not draw yet (2-deck DJ controller).
// Everything is read from dossier.json; nothing here is traced from any downloaded file.
//  1. raised silver bevel ring round each jog (141 -> 158.3 mm) and the thin second ring on the jog top
//  2. browse encoder: silver collar and the backlit energy ring (red)
//  3. loop encoders: chrome collar
//  4. light-guide arrows (tempo and phase) as flat triangles, unlit white plastic as in the reference render
//  5. screws on each end face (estimated places), and a darker strip on the end-cap tops
//  6. Silver Edition: metal look for the silver mixer faceplate (metalness / roughness maps on the printed top face, from
//     body.modules marked metal and body.engine.silver_plate), dark screw heads on the plate (body.engine.screw_color)
export default function extend(group, d, THREE, { panel, K, X, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const silver = std({ color: 0xbfc1c5, roughness: 0.28, metalness: 0.85 });
  const chrome = std({ color: 0xd8dadd, roughness: 0.18, metalness: 1.0 });
  const lathe = (pts, mat, seg = 96) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const C = Object.fromEntries(d.top_panel.controls.map((c) => [c.id, c]));
  const onPanel = (m, x, y, h = 0) => { m.position.set(X(x), h, y); m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); panel.add(m); return m; };

  // 1. jog bevel and top ring
  for (const id of ['deck_left.jog', 'deck_right.jog']) {
    const c = C[id]; if (!c) continue; const ro = (c.ring_outer_dia || c.dia + 17) / 2, ri = c.dia / 2;
    onPanel(lathe([[ri + 0.3, 0], [ro, 0], [ro, 0.4], [ro - 1.0, 1.4], [ri + 1.6, 3.0], [ri + 0.3, 3.1]], silver, 180), c.x, c.y);
    const cp = c.centre_print || {}; if (cp.ring_dia) { const r = cp.ring_dia / 2;
      const ring = new THREE.Mesh(new THREE.RingGeometry(r - 0.45, r + 0.45, 128), std({ color: cp.ring_color || '#cfd0d3', roughness: 0.4 }));
      ring.rotation.x = -Math.PI / 2; onPanel(ring, c.x, c.y, c.h + 0.07); }
  }

  // 2. browse encoder collar and energy ring
  const b = C['mixer.browse'];
  if (b) {
    const sr = b.silver_ring || { inner_dia: 16.5, outer_dia: 21 }; const er = b.energy_ring || { inner_dia: 23, outer_dia: 30, color: '#ff2433' };
    onPanel(lathe([[sr.inner_dia / 2, 0], [sr.outer_dia / 2, 0], [sr.outer_dia / 2, 1.2], [sr.outer_dia / 2 - 0.8, 2.0], [sr.inner_dia / 2, 2.2]], silver, 72), b.x, b.y);
    const col = new THREE.Color(er.color);
    const ring = new THREE.Mesh(new THREE.RingGeometry(er.inner_dia / 2, er.outer_dia / 2, 96), std({ color: col.clone().multiplyScalar(0.35), emissive: col, emissiveIntensity: 1.0, roughness: 0.4 }));
    ring.rotation.x = -Math.PI / 2; onPanel(ring, b.x, b.y, 0.12);
    const rim = lathe([[er.outer_dia / 2, 0], [er.outer_dia / 2 + 0.8, 0], [er.outer_dia / 2 + 0.8, 0.6], [er.outer_dia / 2, 0.6]], std({ color: 0x0c0c0d, roughness: 0.5 }), 96);
    onPanel(rim, b.x, b.y);
  }

  // 3. loop encoder collars
  for (const id of ['deck_left.autoloop', 'deck_right.autoloop']) {
    const c = C[id]; if (!c) continue; const ro = (c.ring_dia || 14.5) / 2, ri = c.dia / 2 + 0.2;
    onPanel(lathe([[ri, 0], [ro, 0], [ro, 1.6], [ro - 0.9, 2.6], [ri, 2.8]], chrome, 64), c.x, c.y);
  }

  // 4. light-guide triangles (flat, unlit white plastic)
  const tri = std({ color: 0xe2e2e4, roughness: 0.45, emissive: 0x202022 });
  for (const c of d.top_panel.controls) {
    if (c.style !== 'indicator_triangle') continue; const L = c.leds || {}; const w = L.w || 6, dd = L.d || 4;
    const s = new THREE.Shape(); const p = L.points || 'down';
    if (p === 'up') { s.moveTo(-w / 2, dd / 2); s.lineTo(w / 2, dd / 2); s.lineTo(0, -dd / 2); }
    else if (p === 'down') { s.moveTo(-w / 2, -dd / 2); s.lineTo(w / 2, -dd / 2); s.lineTo(0, dd / 2); }
    else if (p === 'down-right') { s.moveTo(-w / 2, -dd / 2); s.lineTo(w / 2, dd / 2); s.lineTo(w / 2 - w * 0.35, -dd / 2); }
    else { s.moveTo(w / 2, -dd / 2); s.lineTo(-w / 2, dd / 2); s.lineTo(-w / 2 + w * 0.35, -dd / 2); }
    s.closePath();
    const g = new THREE.ExtrudeGeometry(s, { depth: 0.6, bevelEnabled: false }); g.rotateX(Math.PI / 2); // shape y -> panel z (toward the DJ), extrude down
    const m = new THREE.Mesh(g, tri); onPanel(m, c.x, c.y, 0.62);
  }

  // 4b. fader caps: chrome top plate on the black cap; knobs: thin chrome rim at the top edge
  for (const c of d.top_panel.controls) {
    const cp = c.cap || {};
    if (cp.top_plate) { const tp = cp.top_plate; const horiz = c.orientation === 'horizontal'; const w = cp.w, dd = cp.d, h = cp.h || c.h;
      const m = new THREE.Mesh(new THREE.BoxGeometry(w - 0.6, tp.t_mm || 0.8, dd - 0.6), std({ color: tp.color || '#c9cbcf', roughness: 0.22, metalness: 0.9 }));
      onPanel(m, c.x, c.y, h - (tp.t_mm || 0.8) / 2 + 0.02);
      const ln = new THREE.Mesh(new THREE.BoxGeometry(horiz ? 0.9 : w * 0.86, 0.2, horiz ? dd * 0.86 : 0.9), std({ color: cp.line_color || '#f2f2f4', roughness: 0.5 }));
      onPanel(ln, c.x, c.y, h + 0.12); }
    if (c.type === 'knob' && c.top_rim) { const r = c.dia / 2 - 0.6; const t = new THREE.Mesh(new THREE.TorusGeometry(r, 0.45, 8, 48), chrome); t.rotation.x = Math.PI / 2; onPanel(t, c.x, c.y, (c.h || 14) - 0.5); }
  }

  // 5. end-cap screws (front face) and a darker chamfer strip on the cap tops
  const ec = (d.body.end_caps && d.body.end_caps.thickness_mm && d.body.end_caps.thickness_mm.v) || 6.5;
  const screwMat = std({ color: 0x2a2b2e, roughness: 0.45, metalness: 0.6 });
  for (const sx of [-1, 1]) {
    const x = sx * (W / 2 - ec / 2);
    // two screws near the front and two near the rear of each end face (close-up photos show a stacked pair by the front corner)
    for (const yy of [9, D - 9]) for (const z of [FOOT + 12, TOP - 12]) {
      const s = new THREE.Mesh(new THREE.CylinderGeometry(1.7, 1.7, 0.6, 20), screwMat); s.rotation.z = Math.PI / 2; s.position.set(sx * (W / 2 + 0.3), z, yy - D / 2); group.add(s); }
    const ch = new THREE.Mesh(new THREE.BoxGeometry(ec, 0.4, D - 0.6), std({ color: 0x2a2a2d, roughness: 0.55 })); ch.position.set(x, TOP + 0.03, 0); group.add(ch);
  }

  // 6. silver faceplate look and dark screws
  silverPlate(d, THREE, panel, K);
}

// 6. silver faceplate: the engine has one roughness / metalness for the whole top face, so add maps for the metal plate
export function silverPlate(d, THREE, panel, K) {
  const E = d.body.engine || {}; const sp = E.silver_plate; const W = d.top_panel.size_mm[0], D = d.top_panel.size_mm[1];
  const top = panel.children.find((o) => o.isMesh && o.material && o.material.map && o.geometry && o.geometry.type === 'ShapeGeometry');
  if (sp && top && typeof document !== 'undefined') {
    const S = 2, cv = document.createElement('canvas'); cv.width = W * S; cv.height = D * S; const x = cv.getContext('2d'); x.scale(S, S);
    const base = Math.round((E.top_roughness ?? 0.82) * 255); const fill = (r, g, b, R) => { x.fillStyle = `rgb(0,${g},${b})`; x.fillRect(R[0], R[1], R[2] - R[0], R[3] - R[1]); };
    fill(0, base, 0, [0, 0, W, D]);
    for (const m of (d.body.modules || [])) if (m.metal && m.rect) fill(0, Math.round(sp.roughness * 255), Math.round(sp.metalness * 255), m.rect);
    for (const m of (d.body.modules || [])) if (!m.metal && m.rect && /mixer/.test(m.id)) fill(0, base, 0, m.rect);
    for (const p of (d.top_panel.panels_and_prints || [])) { if (!p.rect || !['printed_box', 'printed_fill'].includes(p.kind) || !p.color) continue;
      const c = new THREE.Color(p.color); if (c.r + c.g + c.b < 0.3) fill(0, Math.round(0.7 * 255), 0, p.rect); }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.NoColorSpace; t.anisotropy = 4;
    top.material.roughnessMap = t; top.material.metalnessMap = t; top.material.roughness = 1.0; top.material.metalness = 1.0; top.material.needsUpdate = true;
  }
  if (E.screw_color && K && K.M && K.M.nickel) { const dark = new THREE.MeshStandardMaterial({ color: E.screw_color, roughness: 0.4, metalness: 0.6 });
    for (const o of panel.children) if (o.isMesh && o.material === K.M.nickel && o.geometry.type === 'CylinderGeometry' && o.geometry.parameters.radiusTop === 1.4 && o.geometry.parameters.height === 0.3) o.material = dark; }
}

// The build shim sets window.__EXTEND__ after its imports run (ES imports are hoisted), so the viewer would start
// before the hook exists. Registering here, while this module is evaluated, makes the hook visible in time.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
