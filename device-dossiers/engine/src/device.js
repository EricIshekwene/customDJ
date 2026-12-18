// Device engine: builds a three.js model of any DJ device from its dossier.json (schema v1.1+).
// Units are mm, y is up, the desk is y = 0. Panel x runs right and panel y runs toward the DJ (+z here).
// The engine reads only geometry and look fields. Optional hints live in dossier.body.engine (see ../README.md).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { topPrint, facePrint } from './textures.js';
import { makeKit, partFor, faceKnob, socket, toggle, button } from './parts.js';

const std = (o) => new THREE.MeshStandardMaterial(o);
const isHex = (v) => typeof v === 'string' && /^#[0-9a-fA-F]{6}$/.test(v);
const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);

function roundedRectShape(w, d, r) {
  const s = new THREE.Shape(); const x0 = -w / 2, y0 = -d / 2, x1 = w / 2, y1 = d / 2; r = Math.min(r, w / 2 - 0.01, d / 2 - 0.01);
  s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
  s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, Math.PI * 1.5); return s;
}
// a rounded-rectangle tube whose inset changes with height (drafted walls), closed at the bottom
function loftShell(W, D, r, profile, seg = 8) {
  const ring = (inset) => { const w = W - 2 * inset, d = D - 2 * inset, rr = Math.max(0.4, r - inset * 0.5); const pts = [];
    for (const [cx, cz, a0] of [[w / 2 - rr, -d / 2 + rr, -Math.PI / 2], [w / 2 - rr, d / 2 - rr, 0], [-w / 2 + rr, d / 2 - rr, Math.PI / 2], [-w / 2 + rr, -d / 2 + rr, Math.PI]])
      for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + rr * Math.cos(a), cz + rr * Math.sin(a)]); } return pts; };
  const rings = profile.map(([y, inset]) => ring(inset).map(([x, z]) => [x, y, z])); const n = rings[0].length; const pos = [], idx = [];
  rings.forEach((rg) => rg.forEach((p) => pos.push(...p)));
  for (let k = 0; k < rings.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, b, c, b, e, c); }
  const last = rings.length - 1, cIdx = pos.length / 3; pos.push(0, rings[last][0][1], 0); for (let i = 0; i < n; i++) idx.push(last * n + i, cIdx, last * n + (i + 1) % n);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
}

export function buildDevice(d, A = {}) {
  const g = new THREE.Group(); const K = makeKit(); const { M } = K;
  const [W, D] = d.top_panel.size_mm; const B = d.body; const E = B.engine || {}; const meas = B.measured || {};
  const TOP = val(meas.top_face_above_desk_mm, 40); const FOOT = val((B.feet || {}).height_mm, val(meas.foot_height_mm, 2));
  const X = (x) => x - W / 2, Z = (y) => y - D / 2;
  const bodyHex = E.body_color || (d.materials || []).map((m) => val(m.color_hex) || m.color).find(isHex) || '#1a1a1c';
  const bodyMat = std({ color: bodyHex, roughness: E.body_roughness ?? 0.8, metalness: E.body_metalness ?? 0.05 });
  const add = (m, sh = true) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = sh; o.receiveShadow = true; } }); g.add(m); return m; };
  const S = Math.min(8, 7800 / Math.max(W, D)); // px per mm of the printed top

  // ---------- top surface: flat, or tilted (front lower than rear) ----------
  const tilt = E.top_tilt || null; const rearZ = tilt ? tilt.rear_z : TOP; const frontZ = tilt ? tilt.front_z : TOP;
  const theta = Math.asin(Math.max(-0.5, Math.min(0.5, (rearZ - frontZ) / D)));
  const panel = new THREE.Group(); panel.position.set(0, rearZ, -D / 2); panel.rotation.x = theta; g.add(panel);
  const topAt = (y) => rearZ - (rearZ - frontZ) * y / D;

  // ---------- body ----------
  const r = val((B.silhouette_top || {}).corner_radius_mm, 2);
  if (meas.wall_draft_mm && meas.top_plate_lip_mm) { // drafted shell under a lipped top plate
    const prof = meas.wall_draft_mm, lip = meas.top_plate_lip_mm;
    add(new THREE.Mesh(loftShell(W, D, r, [[lip.z0, 0.25], [prof.at_z[1], prof.inset[1]], [prof.at_z[2] + 0.35, prof.inset[1] + 0.6], [prof.at_z[2], prof.inset[2]]]), bodyMat));
    const bev = 0.9; const geo = new THREE.ExtrudeGeometry(roundedRectShape(W - 2 * bev, D - 2 * bev, r - bev), { depth: lip.z1 - lip.z0 - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 4, curveSegments: 12 });
    geo.rotateX(-Math.PI / 2); add(new THREE.Mesh(geo, bodyMat)).position.y = lip.z0 + bev;
  } else if (E.profile_yz) { // side profile (rear edge at y = 0) extruded across the width
    const sh = new THREE.Shape(E.profile_yz.map(([y, z]) => new THREE.Vector2(D / 2 - y, z))); const bev = E.edge_round_mm ?? 1.2;
    const geo = new THREE.ExtrudeGeometry(sh, { depth: W - 2 * bev, bevelEnabled: bev > 0, bevelThickness: bev, bevelSize: bev * 0.5, bevelSegments: 3, curveSegments: 16 });
    geo.rotateY(Math.PI / 2); geo.translate(-(W - 2 * bev) / 2, 0, 0); add(new THREE.Mesh(geo, bodyMat));
  } else { // rounded box from the feet to the top face
    const h = Math.min(rearZ, frontZ) - FOOT - (E.top_plate_mm || 0); const geo = new RoundedBoxGeometry(W, h, D, 4, Math.min(r, h / 2 - 0.1, 6)); add(new THREE.Mesh(geo, bodyMat)).position.y = FOOT + h / 2;
    if (tilt) { const wedge = new THREE.Shape([new THREE.Vector2(D / 2, 0), new THREE.Vector2(-D / 2, 0), new THREE.Vector2(-D / 2, frontZ - Math.min(rearZ, frontZ)), new THREE.Vector2(D / 2, rearZ - Math.min(rearZ, frontZ))]);
      const wg = new THREE.ExtrudeGeometry(wedge, { depth: W, bevelEnabled: false }); wg.rotateY(Math.PI / 2); wg.translate(-W / 2, Math.min(rearZ, frontZ) - 0.01, 0); add(new THREE.Mesh(wg, bodyMat)); }
    if (E.top_plate_mm) { const tp = new RoundedBoxGeometry(W - (E.top_plate_inset_mm || 0) * 2, E.top_plate_mm, D - (E.top_plate_inset_mm || 0) * 2, 3, Math.min(1, E.top_plate_mm / 2 - 0.05));
      const pm = std({ color: E.top_plate_color || bodyHex, roughness: 0.6, metalness: E.top_plate_metal ? 0.7 : 0.05 }); const m = new THREE.Mesh(tp, pm); m.position.set(0, -E.top_plate_mm / 2, D / 2); panel.add(m); }
  }
  // printed top face
  const topMap = A.top ? new THREE.TextureLoader().load(A.top, (t) => { t.colorSpace = THREE.SRGBColorSpace; }) : topPrint(d, S);
  const topGeo = new THREE.ShapeGeometry(roundedRectShape(W - 0.2, D - 0.2, Math.max(0.3, r - 0.1)), 12); const uv = topGeo.attributes.uv, tp = topGeo.attributes.position;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, tp.getX(i) / W + 0.5, tp.getY(i) / D + 0.5);
  topGeo.rotateX(-Math.PI / 2); const topM = new THREE.Mesh(topGeo, std({ map: topMap, roughness: E.top_roughness ?? 0.82, metalness: E.top_metalness ?? 0.0 })); topM.position.set(0, 0.02, D / 2); topM.receiveShadow = true; panel.add(topM);

  // end cheeks with ribs and front bumpers (large controllers)
  if (E.cheeks) { const ch = E.cheeks; const t = ch.thickness_mm || 4; const hh = TOP - FOOT; const cm = std({ color: ch.color || bodyHex, roughness: 0.6, metalness: 0.1 });
    for (const s of [-1, 1]) { const m = add(new THREE.Mesh(new RoundedBoxGeometry(t, hh, D + (ch.front_projection_mm || 0), 2, 1), cm)); m.position.set(s * (W / 2 + t / 2 - (ch.overlap_mm ?? t)), FOOT + hh / 2, (ch.front_projection_mm || 0) / 2);
      for (let i = 0; i < (ch.ribs || 0); i++) { const rb = add(new THREE.Mesh(new RoundedBoxGeometry(2.2, ch.rib_h_mm || 8, D - 20, 2, 0.6), cm)); rb.position.set(s * (W / 2 + t - (ch.overlap_mm ?? t) + 1.0), FOOT + (ch.rib_z0_mm || 9) + i * (ch.rib_pitch_mm || 11.5), -4); }
      if (ch.front_bumper) { const fb = ch.front_bumper; const m2 = add(new THREE.Mesh(new RoundedBoxGeometry(fb.width_mm || 20, hh - 1, fb.depth_mm || 18, 4, 4), cm)); m2.position.set(s * (W / 2 - (fb.width_mm || 20) / 2 + t - (ch.overlap_mm ?? t)), FOOT + hh / 2 - 0.5, D / 2 + (fb.depth_mm || 18) / 2 - 2); } } }

  // feet
  const F = B.feet || {};
  for (const f of (F.centres_mm || [])) { const h = val(F.height_mm, 2) + 0.3;
    const sz = val(F.size_mm); const dia = val(F.diameter_mm); const m = Array.isArray(sz) ? new THREE.Mesh(new RoundedBoxGeometry(sz[0], h, sz[1], 2, Math.min(0.5, h / 2 - 0.01)), M.rubber) : new THREE.Mesh(new THREE.CylinderGeometry((dia || 12) / 2, (dia || 12) / 2 * 0.92, h, 40), M.rubber);
    m.position.set(X(f.x), h / 2 - 0.3, Z(f.y)); add(m); }

  // ---------- top controls ----------
  const place = (o, c) => { o.position.set(X(c.x), (c.base_z || 0), c.y); if (c.rotation_deg) o.rotation.y = -c.rotation_deg * Math.PI / 180; o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); panel.add(o); return o; };
  for (const c of d.top_panel.controls) { const o = partFor(c, K); if (o) place(o, c); }
  for (const p of (d.top_panel.panels_and_prints || [])) for (const s of (p.screws || [])) { const m = new THREE.Mesh(new THREE.CylinderGeometry(1.4, 1.4, 0.3, 16), M.nickel); m.position.set(X(s[0]), 0.1, s[1]); panel.add(m); }
  for (const w of (d.top_panel.wells || [])) { const geo = new THREE.ShapeGeometry(roundedRectShape(w.rect[2] - w.rect[0], w.rect[3] - w.rect[1], w.r || 2)); geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, M.hole); m.position.set(X((w.rect[0] + w.rect[2]) / 2), 0.03, (w.rect[1] + w.rect[3]) / 2); panel.add(m); }

  // ---------- faces: front, rear, left, right ----------
  const legend = E.legend_color || '#e6e7ea'; const FS = 10;
  let wallInset = () => 0;
  if (meas.wall_draft_mm && meas.top_plate_lip_mm) { const pr = meas.wall_draft_mm, lip = meas.top_plate_lip_mm; const k = (pr.inset[1] - 0.25) / (lip.z0 - pr.at_z[1]); wallInset = (z) => Math.max(0, 0.25 + k * (lip.z0 - z) - 0.08); }
  const faceSpec = {
    front: { width: W, uOf: (c) => c.x, place: (o, u, z) => { o.position.set(-W / 2 + u, z, D / 2 - wallInset(z) + 0.02); o.rotation.x = Math.PI / 2; } },
    rear: { width: W, uOf: (c) => (c.x_rear_view ?? W - c.x), place: (o, u, z) => { o.position.set(W / 2 - u, z, -D / 2 + wallInset(z) - 0.02); o.rotation.x = -Math.PI / 2; o.rotation.y = Math.PI; } },
    left: { width: D, uOf: (c) => c.y, place: (o, u, z) => { o.position.set(-W / 2 + wallInset(z) - 0.02, z, -D / 2 + u); o.rotation.z = Math.PI / 2; } },
    right: { width: D, uOf: (c) => D - c.y, place: (o, u, z) => { o.position.set(W / 2 - wallInset(z) + 0.02, z, D / 2 - u); o.rotation.z = -Math.PI / 2; } },
  };
  for (const side of ['front', 'rear', 'left', 'right']) {
    const P = d[side + '_panel']; if (!P) continue; const spec = faceSpec[side]; const ctrls = (P.controls || []).map((c) => ({ ...c, u: spec.uOf(c) }));
    const z1 = side === 'front' ? frontZ : side === 'rear' ? rearZ : Math.min(frontZ, rearZ); const z0 = FOOT;
    const prints = (P.prints || []).map((p) => { const q = { ...p };
      if (p.rect_xz) q.rect_u = side === 'rear' ? [W - p.rect_xz[2], p.rect_xz[1], W - p.rect_xz[0], p.rect_xz[3]] : p.rect_xz;
      if (p.rect_xz_rear_view) q.rect_u = p.rect_xz_rear_view; if (p.rect_yz) q.rect_u = side === 'right' ? [D - p.rect_yz[2], p.rect_yz[1], D - p.rect_yz[0], p.rect_yz[3]] : p.rect_yz;
      if (p.x !== undefined && p.text) q.u = side === 'rear' ? (p.x_rear_view ?? W - p.x) : p.x; if (p.y !== undefined && p.text && (side === 'left' || side === 'right')) q.u = side === 'right' ? D - p.y : p.y;
      if (p.x_rear_view && Array.isArray(p.x_rear_view)) q.lines_u = p.x_rear_view; return q; });
    for (const si of (B.side_insets || [])) if (si.face === side) prints.unshift({ kind: 'well', rect_u: side === 'right' ? [D - si.y1, si.z0, D - si.y0, si.z1] : [si.y0, si.z0, si.y1, si.z1], r: si.r_top || 1.5 });
    if (!E.skip_face_prints && (ctrls.length || prints.length)) {
      const tex = facePrint({ width: spec.width, z0, z1 }, ctrls, prints, FS, E.face_color || bodyHex, legend);
      const pl = new THREE.Mesh(new THREE.PlaneGeometry(spec.width - 2 * r, z1 - z0 - 0.4), std({ map: tex, roughness: 0.8 })); tex.repeat.set((spec.width - 2 * r) / spec.width, 1); tex.offset.set(r / spec.width, 0);
      const zc = (z0 + z1) / 2; const eps = 0.06;
      if (side === 'front') pl.position.set(0, zc, D / 2 + eps); if (side === 'rear') { pl.position.set(0, zc, -D / 2 - eps); pl.rotation.y = Math.PI; }
      if (side === 'left') { pl.position.set(-W / 2 - eps, zc, 0); pl.rotation.y = -Math.PI / 2; } if (side === 'right') { pl.position.set(W / 2 + eps, zc, 0); pl.rotation.y = Math.PI / 2; }
      const drafted = meas.wall_draft_mm && meas.top_plate_lip_mm;
      if (!drafted) add(pl, false);
      else { // follow the drafted wall: lean the print back by the draft angle and sit it on the wall at mid height
        const pr = meas.wall_draft_mm, lip = meas.top_plate_lip_mm; const a = Math.atan((pr.inset[1] - 0.25) / (lip.z0 - pr.at_z[1])); const off = wallInset(zc) - eps * 2;
        const holder = new THREE.Group(); holder.position.copy(pl.position); holder.rotation.copy(pl.rotation); pl.position.set(0, 0, -off); pl.rotation.set(a, 0, 0); holder.add(pl); add(holder, false); }
    }
    for (const c of ctrls) {
      let part = null; const t = c.type;
      if (t === 'knob' || t === 'encoder' || t === 'rotary_switch') { part = faceKnob(c, K); const inner = new THREE.Group(); inner.add(part); part.rotation.y = side === 'left' ? -Math.PI / 2 : side === 'right' ? Math.PI / 2 : 0; part = inner; }
      else if (t === 'switch') part = toggle({ ...c, d: c.hgt || c.d, h: c.protrude || c.h }, K);
      else if (t === 'button') part = button({ ...c, h: c.protrude || c.h || 2 }, K);
      else part = socket(c, K);
      if (!part) continue; const o = new THREE.Group(); o.add(part); spec.place(o, c.u, c.z); add(o);
    }
  }
  if (A.extend) A.extend(g, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT });
  g.userData = { W, D, TOP: Math.max(rearZ, frontZ), FOOT, maxH: Math.max(rearZ, frontZ) + Math.max(0, ...d.top_panel.controls.map((c) => c.h || (c.cap && c.cap.h) || 0)) };
  return g;
}
