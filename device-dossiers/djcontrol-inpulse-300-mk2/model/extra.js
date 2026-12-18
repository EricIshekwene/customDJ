// Device-specific shapes the engine does not draw yet (2-channel DJ controller).
// Everything is read from dossier.json; nothing here is traced from any downloaded file.
//  1. thin white ring round the jog centre (centre_print.ring_dia)
//  2. browser encoder: backlit ring round its base, chrome ring round its top
//  3. filter knobs: chrome rim round the top edge
//  4. light-guide arrows (tempo and phase) as flat lit triangles
//  5. small cap graphics: list icon on the round assistant key, two wedge arrows on the beatmatch key,
//     the corner triangle on each pad-mode key
//  6. jog skirt: 16 flat facets (the finger notches) round the lower part of each jog
//  7. outward-flared walls: the base is larger than the top face (body.measured.wall_flare_mm); the engine's
//     drafted shell only leans walls inward, so the body box is replaced here and the face prints and sockets
//     are leaned / moved onto the new walls
export default function extend(group, d, THREE, { panel, X, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const chrome = std({ color: 0xd8dadd, roughness: 0.18, metalness: 1.0 });
  const white = std({ color: 0xf2f2f4, roughness: 0.5, emissive: 0x303032 });
  const lathe = (pts, mat, seg = 96) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const C = Object.fromEntries(d.top_panel.controls.map((c) => [c.id, c]));
  const onPanel = (m, x, y, h = 0) => { m.position.set(X(x), h, y); m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); panel.add(m); return m; };
  const litMat = (hex, k = 1.0) => { const col = new THREE.Color(hex); return std({ color: col.clone().multiplyScalar(0.4), emissive: col, emissiveIntensity: k, roughness: 0.4 }); };
  // a flat shape lying on a surface: shape x -> panel x, shape y -> panel y (toward the DJ)
  const flat = (shape, mat, t = 0.3) => { const g = new THREE.ExtrudeGeometry(shape, { depth: t, bevelEnabled: false }); g.rotateX(Math.PI / 2); g.translate(0, t, 0); return new THREE.Mesh(g, mat); };
  const triShape = (pts) => { const s = new THREE.Shape(); s.moveTo(...pts[0]); for (const p of pts.slice(1)) s.lineTo(...p); s.closePath(); return s; };

  // 1. jog centre ring
  for (const id of ['deck_left.jog', 'deck_right.jog']) {
    const c = C[id]; if (!c || !c.centre_print) continue; const r = c.centre_print.ring_dia / 2;
    const ring = new THREE.Mesh(new THREE.RingGeometry(r - 0.4, r + 0.4, 128), std({ color: c.centre_print.ring_color || '#e4e4e6', roughness: 0.45 }));
    ring.rotation.x = -Math.PI / 2; onPanel(ring, c.x, c.y, c.h + 0.08);
  }

  // 2. browser encoder
  const b = C['mixer.browser'];
  if (b) {
    const er = b.energy_ring; const ring = new THREE.Mesh(new THREE.RingGeometry(er.inner_dia / 2, er.outer_dia / 2, 96), litMat(er.color, 1.1));
    ring.rotation.x = -Math.PI / 2; onPanel(ring, b.x, b.y, 0.15);
    onPanel(lathe([[er.outer_dia / 2, 0], [er.outer_dia / 2 + 0.7, 0], [er.outer_dia / 2 + 0.7, 0.7], [er.outer_dia / 2, 0.7]], std({ color: 0x101012, roughness: 0.5 }), 96), b.x, b.y);
    const t = new THREE.Mesh(new THREE.TorusGeometry(b.top_rim.dia / 2 - 0.6, 0.55, 10, 64), chrome); t.rotation.x = Math.PI / 2; onPanel(t, b.x, b.y, b.h - 0.45);
  }

  // 3. filter knob rims
  for (const c of d.top_panel.controls) {
    if (c.type !== 'knob' || c.top_rim !== true) continue;
    const t = new THREE.Mesh(new THREE.TorusGeometry(c.dia / 2 - 0.75, 0.6, 10, 56), chrome); t.rotation.x = Math.PI / 2; onPanel(t, c.x, c.y, c.h - 0.55);
  }

  // 4. light-guide triangles
  for (const c of d.top_panel.controls) {
    if (c.style !== 'indicator_triangle') continue; const L = c.leds || {}; const w = L.w || 6, dd = L.d || 4; const p = L.points || 'down';
    const pts = p === 'up' ? [[-w / 2, dd / 2], [w / 2, dd / 2], [0, -dd / 2]] : p === 'down' ? [[-w / 2, -dd / 2], [w / 2, -dd / 2], [0, dd / 2]]
      : p === 'down-right' ? [[-w / 2, -dd / 2], [w / 2, dd / 2], [w / 2 - w * 0.35, -dd / 2]] : [[w / 2, -dd / 2], [-w / 2, dd / 2], [-w / 2 + w * 0.35, -dd / 2]];
    onPanel(flat(triShape(pts), litMat(L.colors && L.colors[0] || '#ff2a3a', 1.0), 0.6), c.x, c.y, 0.02);
  }

  // 5. cap graphics
  const a = C['mixer.assistant'];
  if (a) { const top = a.h + 0.05;
    for (let i = 0; i < 4; i++) { const yy = a.y - 1.95 + i * 1.3;
      onPanel(new THREE.Mesh(new THREE.CylinderGeometry(0.33, 0.33, 0.1, 12), white), a.x - 1.9, yy, top);
      const bar = new THREE.Mesh(new THREE.BoxGeometry(3.0, 0.1, 0.6), white); onPanel(bar, a.x + 0.5, yy, top); } }
  const g = C['mixer.beatmatch_guide'];
  if (g) { const top = g.h + 0.04, s = 2.2;
    onPanel(flat(triShape([[-5.2, -1.4], [-1.4, -1.4], [-1.9, 1.8]]), white, 0.1), g.x, g.y, top);
    onPanel(flat(triShape([[5.2, -1.4], [1.4, -1.4], [1.9, 1.8]]), white, 0.1), g.x, g.y, top); void s; }
  for (const c of d.top_panel.controls) {
    if (!c.corner_mark || c.type !== 'button') continue; const top = c.h + 0.04; const cw = 3.2;
    onPanel(flat(triShape([[c.w / 2 - 0.5, c.d / 2 - 0.5 - cw], [c.w / 2 - 0.5, c.d / 2 - 0.5], [c.w / 2 - 0.5 - cw, c.d / 2 - 0.5]]), white, 0.1), c.x, c.y, top);
  }
  facetsAndFlare(group, d, THREE, { panel, X, W, D, TOP, FOOT });
}

// ---- 6 and 7 (kept apart so the parts above stay simple) ----
export function facetsAndFlare(group, d, THREE, { panel, X, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  // 6. faceted jog skirt, circumscribing the engine's smooth cone so the facets show
  const n = 16, k = 1 / Math.cos(Math.PI / n);
  for (const id of ['deck_left.jog', 'deck_right.jog']) {
    const c = d.top_panel.controls.find((q) => q.id === id); if (!c) continue;
    const R = c.dia / 2, RT = c.top_dia / 2, h = c.h; const yTop = h - 1.5;
    const cone = (y) => y <= h * 0.25 ? R : y <= h * 0.35 ? R - 0.3 * (y - h * 0.25) / (h * 0.1) : (R - 0.3) - ((R - 0.3) - (RT + 0.6)) * (y - h * 0.35) / (h - 0.4 - h * 0.35);
    const prof = [[0, 0], [cone(0) * k + 0.1, 0], [cone(h * 0.25) * k + 0.1, h * 0.25], [cone(h * 0.35) * k + 0.1, h * 0.35], [cone(yTop) * k + 0.1, yTop], [cone(yTop) - 0.3, yTop]];
    const g = new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(r, y)), n, Math.PI / n);
    const m = new THREE.Mesh(g, std({ color: c.skirt_color || '#2b2b2e', roughness: 0.32, metalness: 0.35, flatShading: true }));
    m.position.set(X(c.x), 0, c.y); m.castShadow = true; m.receiveShadow = true; panel.add(m);
  }
  // 7. flared body
  const fl = ((d.body.measured || {}).wall_flare_mm || {}).v; if (!fl) return;
  const fe = fl.ends, ff = fl.front_rear, H = TOP - FOOT, r = ((d.body.silhouette_top || {}).corner_radius_mm || {}).v || 2;
  const body = group.children.find((o) => { if (!o.isMesh || !o.geometry) return false; o.geometry.computeBoundingBox(); const b = o.geometry.boundingBox;
    return Math.abs(b.max.x - b.min.x - W) < 0.5 && Math.abs(b.max.z - b.min.z - D) < 0.5 && Math.abs(b.max.y - b.min.y - H) < 1.0; });
  if (!body) return;
  const ring = (hw, hd, rr, y, seg = 8) => { const pts = [];
    for (const [cx, cz, a0] of [[hw - rr, -hd + rr, -Math.PI / 2], [hw - rr, hd - rr, 0], [-hw + rr, hd - rr, Math.PI / 2], [-hw + rr, -hd + rr, Math.PI]])
      for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + rr * Math.cos(a), y, cz + rr * Math.sin(a)]); }
    return pts; };
  const A = ring(W / 2, D / 2, r, TOP), B = ring(W / 2 + fe, D / 2 + ff, r + Math.min(fe, ff), FOOT); const N = A.length; const pos = [], idx = [];
  for (const p of [...A, ...B]) pos.push(...p);
  for (let i = 0; i < N; i++) { const a = i, b = (i + 1) % N, c2 = N + i, e = N + (i + 1) % N; idx.push(a, b, c2, b, e, c2); }  // outward normals
  // caps get their own vertices (flat normals); the top cap sits 0.3 mm under the printed top so the two never fight
  const capT = pos.length / 3; for (const p of A) pos.push(p[0], TOP - 0.3, p[2]); pos.push(0, TOP - 0.3, 0);
  const capB = pos.length / 3; for (const p of B) pos.push(...p); pos.push(0, FOOT, 0);
  for (let i = 0; i < N; i++) { idx.push(capT + N, capT + (i + 1) % N, capT + i); idx.push(capB + N, capB + i, capB + (i + 1) % N); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setIndex(idx); geo.computeVertexNormals();
  body.geometry = geo; body.position.set(0, 0, 0);
  const off = (side, y) => (side === 'front' || side === 'rear' ? ff : fe) * (TOP - y) / H;
  const sideOf = (p, eps) => Math.abs(p.z - (D / 2 + eps)) < 0.01 ? 'front' : Math.abs(p.z + D / 2 + eps) < 0.01 ? 'rear' : Math.abs(p.x + W / 2 + eps) < 0.01 ? 'left' : Math.abs(p.x - W / 2 - eps) < 0.01 ? 'right' : null;
  for (const o of [...group.children]) {
    if (o.isMesh && o.geometry && o.geometry.type === 'PlaneGeometry' && o.material && o.material.map) { // face print: lean it onto the flared wall
      const side = sideOf(o.position, 0.06); if (!side) continue; const a = Math.atan((side === 'front' || side === 'rear' ? ff : fe) / H);
      const holder = new THREE.Group(); holder.position.copy(o.position); holder.rotation.copy(o.rotation); group.remove(o); holder.add(o);
      o.position.set(0, 0, off(side, holder.position.y) + 0.12); o.rotation.set(-a, 0, 0); o.receiveShadow = false; group.add(holder);
    } else if (!o.isMesh) { // sockets and other face parts: move them out onto the wall
      const side = sideOf(o.position, 0.02); if (!side) continue; const f = off(side, o.position.y);
      if (side === 'front') o.position.z += f; else if (side === 'rear') o.position.z -= f; else if (side === 'left') o.position.x -= f; else o.position.x += f;
    }
  }
}

if (typeof window !== 'undefined') window.__EXTEND__ = extend;
