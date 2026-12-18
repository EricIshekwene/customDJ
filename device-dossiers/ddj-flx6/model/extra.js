// Device-specific shapes the engine does not draw yet (engine extend hook, see engine/README.md).
// Everything comes from dossier.json; nothing is traced from a maker image and no logo is drawn.
//  0. a low fill light from behind, so the rear face reads in a straight rear view
//  1. chamfered base (body.measured.base_chamfer_mm.profile_z_inset_xy): separate insets for the ends (x) and the
//     front / rear (y); replaces the engine's rounded box
//  2. jog wheels (jog_wheel.profile_rh): glossy platter, light bevel ring, 45-degree cone with 24 recessed finger
//     pockets (jog_wheel.pockets) and our own idle graphic on the centre display (jog_wheel.centre_print)
//  3. pads lit at the edge only: a dark top on each lit pad (performance_pad.top)
//  4. round key faces: spun dark face with a coloured legend (button.cap_face) and a metal ring (button.bezel_ring)
//  5. fader caps: a silver-grey top band under the index line
//  6. glossy panels (FX column and merge FX pods): the printed top re-used with a glossy finish; gold-ringed jacks
//  7. front and rear face legends, rules, icons, dots and arcs (body.engine.skip_face_prints is set)
const FONT = '"Barlow Condensed", "Arial Narrow", system-ui, sans-serif';

function canvasOf(wmm, hmm, S) {
  const c = document.createElement('canvas'); c.width = Math.max(2, Math.round(wmm * S)); c.height = Math.max(2, Math.round(hmm * S));
  const x = c.getContext('2d'); x.scale(S, S); return [c, x];
}
function txt(x, s, cx, cy, size, color, align = 'center') {
  x.save(); x.fillStyle = color; x.textAlign = align; x.textBaseline = 'middle'; x.font = `600 ${size * 1.38}px ${FONT}`;
  if ('letterSpacing' in x) x.letterSpacing = `${size * 0.06}px`; x.fillText(s, cx, cy); x.restore();
}
function rrect(x, x0, y0, x1, y1, r) {
  r = Math.max(0, Math.min(r, (x1 - x0) / 2, (y1 - y0) / 2)); x.beginPath(); x.moveTo(x0 + r, y0); x.lineTo(x1 - r, y0); x.arcTo(x1, y0, x1, y0 + r, r);
  x.lineTo(x1, y1 - r); x.arcTo(x1, y1, x1 - r, y1, r); x.lineTo(x0 + r, y1); x.arcTo(x0, y1, x0, y1 - r, r); x.lineTo(x0, y0 + r); x.arcTo(x0, y0, x0 + r, y0, r); x.closePath();
}
function faceIcon(x, name, cx, cy, s, col) {
  x.save(); x.strokeStyle = col; x.fillStyle = col; x.lineWidth = Math.max(0.25, s * 0.08); x.lineJoin = 'round'; x.lineCap = 'round';
  const L = (pts) => { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(cx + a * s, cy + b * s) : x.moveTo(cx + a * s, cy + b * s))); x.stroke(); };
  if (name === 'lock') { rrect(x, cx - 0.3 * s, cy - 0.05 * s, cx + 0.3 * s, cy + 0.42 * s, 0.05 * s); x.stroke(); x.beginPath(); x.arc(cx, cy - 0.05 * s, 0.2 * s, Math.PI, 0); x.stroke(); }
  else if (name === 'laptop') { rrect(x, cx - 0.36 * s, cy - 0.32 * s, cx + 0.36 * s, cy + 0.12 * s, 0.03 * s); x.stroke(); L([[-0.5, 0.3], [0.5, 0.3]]); }
  else if (name === 'headphones') { x.beginPath(); x.arc(cx, cy + 0.08 * s, 0.38 * s, Math.PI, 0); x.stroke(); x.fillRect(cx - 0.48 * s, cy + 0.05 * s, 0.2 * s, 0.36 * s); x.fillRect(cx + 0.28 * s, cy + 0.05 * s, 0.2 * s, 0.36 * s); }
  x.restore();
}
function decalMat(THREE, cv, extra = {}) {
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 0.8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, ...extra });
}
function rrShape(THREE, w, d, r) {
  const s = new THREE.Shape(); const x0 = -w / 2, y0 = -d / 2, x1 = w / 2, y1 = d / 2; r = Math.max(0.05, Math.min(r, w / 2 - 0.01, d / 2 - 0.01));
  s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
  s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, Math.PI * 1.5); return s;
}

export default function extend(group, d, THREE, { panel, K, X, W, D, TOP }) {
  const E = d.body.engine || {}; const legend = E.legend_color || '#e4e5e8';
  const ctrls = d.top_panel.controls; const val = (o, dflt) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? dflt);
  const std = (o) => new THREE.MeshStandardMaterial(o);
  // near-black parts: the room environment adds a grey specular floor to every dielectric, so these use a weaker specular
  const lowSpec = (o, si) => new THREE.MeshPhysicalMaterial({ ...o, specularIntensity: si });
  const shadow = (o) => { o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };
  const partsAt = (c) => panel.children.filter((o) => o.type === 'Group' && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01);
  // profiles are given from the axis outward; three's lathe faces the normal (dy, -dr), so reverse them to face up and out
  const lathe = (pts, mat, seg = 192) => new THREE.Mesh(new THREE.LatheGeometry(pts.slice().reverse().map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg), mat);

  // ---- 0. rear fill light
  const rearFill = new THREE.DirectionalLight(0xffffff, 1.6); rearFill.position.set(0, 0.1 * D * 4, -D * 4); group.add(rearFill);

  // ---- 1. chamfered base
  const bc = ((d.body.measured || {}).base_chamfer_mm || {}).profile_z_inset_xy;
  if (bc) {
    const r = val((d.body.silhouette_top || {}).corner_radius_mm, 4);
    const body = group.children.find((m) => { if (!m.isMesh || !m.geometry) return false; m.geometry.computeBoundingBox(); const b = m.geometry.boundingBox;
      const sx = (b.max.x - b.min.x) * m.scale.x, sz = (b.max.z - b.min.z) * m.scale.z, sy = (b.max.y - b.min.y) * m.scale.y;
      return Math.abs(sx - W) < 1.5 && Math.abs(sz - D) < 1.5 && sy > TOP * 0.5; });
    const bodyMat = body ? body.material : std({ color: E.body_color || '#2e2e33', roughness: 0.75 });
    if (body) group.remove(body);
    const zWall = bc[0][0];
    // top slab: vertical walls from the end-wall bottom to the top face, softly rounded top edge
    const bev = 0.9; const ext = new THREE.ExtrudeGeometry(rrShape(THREE, W - 2 * bev, D - 2 * bev, r - bev), { depth: TOP - zWall - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 4, curveSegments: 10 });
    ext.rotateX(-Math.PI / 2); const slab = new THREE.Mesh(ext, bodyMat); slab.position.y = zWall + bev; group.add(shadow(slab));
    const seg = 8; const ring = (ix, iy) => { const w = W - 2 * ix, dd = D - 2 * iy, rr = Math.max(0.4, r - Math.min(ix, iy) * 0.5); const pts = [];
      for (const [cx, cz, a0] of [[w / 2 - rr, -dd / 2 + rr, -Math.PI / 2], [w / 2 - rr, dd / 2 - rr, 0], [-w / 2 + rr, dd / 2 - rr, Math.PI / 2], [-w / 2 + rr, -dd / 2 + rr, Math.PI]])
        for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + rr * Math.cos(a), cz + rr * Math.sin(a)]); } return pts; };
    const loft = (prof, mat, closeBottom) => { const rings = prof.map(([z, ix, iy]) => ring(ix, iy).map(([x, zz]) => [x, z, zz])); const n = rings[0].length; const pos = [], idx = [];
      rings.forEach((rg) => rg.forEach((pt) => pos.push(...pt)));
      for (let k = 0; k < rings.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, b, c, b, e, c); }
      if (closeBottom) { const last = rings.length - 1, ci = pos.length / 3; pos.push(0, rings[last][0][1], 0); for (let i = 0; i < n; i++) idx.push(last * n + i, ci, last * n + (i + 1) % n); }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
      return shadow(new THREE.Mesh(g, std({ color: mat.color, roughness: mat.roughness ?? 0.75, metalness: mat.metalness ?? 0.05, side: THREE.DoubleSide }))); };
    // ends chamfer while the front and rear walls stay vertical down to the dark band
    const iBand = bc.findIndex(([, , iy], i) => i > 0 && iy > 0) - 1; const upper = [[zWall + 0.6, 0, 0], ...bc.slice(0, iBand + 1)]; const lower = bc.slice(iBand);
    group.add(loft(upper, bodyMat, false));
    group.add(loft(lower, std({ color: E.base_band_color || '#0a0a0b', roughness: 0.6 }), true));
  }

  // ---- 2. jog wheels
  for (const c of ctrls) if (c.type === 'jog_wheel' && c.profile_rh) {
    const g = partsAt(c)[0]; if (!g) continue;
    for (const m of [...g.children]) { const gt = m.geometry && m.geometry.type;
      if (gt === 'LatheGeometry') { m.geometry.computeBoundingBox(); if (m.geometry.boundingBox.max.y > 1) g.remove(m); }
      if (gt === 'RingGeometry' && m.position.y > c.h - 0.3) g.remove(m);
      if (m.isInstancedMesh) g.remove(m); }
    const h = c.h, prof = c.profile_rh; const at = (rr) => { for (let i = 1; i < prof.length; i++) if (rr <= prof[i][0]) { const [r0, y0] = prof[i - 1], [r1, y1] = prof[i]; return y0 + (y1 - y0) * (rr - r0) / Math.max(1e-6, r1 - r0); } return 0; };
    const rTop = c.top_dia / 2, rEdge = c.platter_edge_dia / 2; const er = c.edge_ring || {}; const rBright = (er.bright_outer_dia || c.top_dia + 2) / 2;
    const glossBlack = lowSpec({ color: c.top_color || '#121214', roughness: 0.34, metalness: 0.0 }, 0.12);
    const rimMat = lowSpec({ color: c.rim_color || '#141416', roughness: 0.55, metalness: 0.0 }, 0.2);
    const brightMat = std({ color: er.color || '#8d9096', roughness: 0.25, metalness: 0.85 });
    // platter top (flat to the profile's first break), slight dome to the bevel
    const topPts = prof.filter(([rr]) => rr <= rTop); topPts.push([rTop, at(rTop)]);
    g.add(shadow(lathe(topPts, glossBlack)));
    g.add(shadow(lathe([[rTop, at(rTop)], [rBright, at(rBright)]], brightMat)));
    g.add(shadow(lathe([[rBright, at(rBright)], [rEdge, at(rEdge)]], glossBlack)));
    g.add(shadow(lathe([[rEdge, at(rEdge)], ...prof.filter(([rr]) => rr > rEdge)], rimMat)));
    // recessed finger pockets: a dark cavity patch on the cone with a lit upper wall
    const pk = c.pockets; if (pk) {
      const n = pk.count || 24; const r0 = pk.r_mm - pk.radial_mm / 2, r1 = pk.r_mm + pk.radial_mm / 2; const dth = (pk.tangential_mm / 2) / pk.r_mm;
      const cv = document.createElement('canvas'); cv.width = 256; cv.height = 160; const x = cv.getContext('2d');
      const ks = val(pk.cavity_scale, 1); const m0 = 128 * (1 - ks) + 4; x.fillStyle = c.rim_color || '#141416'; x.fillRect(0, 0, 256, 160);
      x.fillStyle = '#040405'; rrect(x, m0, 10, 256 - m0, 150, 26); x.fill();
      const gr = x.createLinearGradient(0, 10, 0, 52); gr.addColorStop(0, '#7a7d83'); gr.addColorStop(0.5, '#2e3034'); gr.addColorStop(1, 'rgba(8,8,9,0)');
      x.fillStyle = gr; rrect(x, m0 + 10, 12, 246 - m0, 54, 18); x.fill();
      x.strokeStyle = '#2a2b2e'; x.lineWidth = 4; rrect(x, m0, 10, 256 - m0, 150, 26); x.stroke();
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
      const mat = std({ map: tex, roughness: 0.3, metalness: 0.2, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, side: THREE.DoubleSide });
      const NU = 12, NV = 6;
      for (let k = 0; k < n; k++) { const a0 = ((pk.first_deg || 0) + k * (pk.pitch_deg || 360 / n)) * Math.PI / 180; const pos = [], uv = [], idx = [];
        for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) { const rr = r0 + (r1 - r0) * j / NV, th = a0 - dth + 2 * dth * i / NU;
          pos.push(rr * Math.cos(th), at(rr) + 0.06, rr * Math.sin(th)); uv.push(i / NU, 1 - j / NV); }
        for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) { const a = j * (NU + 1) + i, b = a + 1, cc = a + NU + 1, d2 = cc + 1; idx.push(a, cc, b, b, cc, d2); }
        const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(idx); geo.computeVertexNormals();
        g.add(new THREE.Mesh(geo, mat)); }
    }
    // centre display: our own idle graphic (tick ring, dashed rings, red marker)
    const cp = c.centre_print; if (cp) {
      const Rd = cp.disc_dia / 2; const S = 16; const [cv, x] = canvasOf(cp.disc_dia, cp.disc_dia, S); const C = Rd;
      x.fillStyle = '#1b1c1e'; x.beginPath(); x.arc(C, C, Rd, 0, 7); x.fill();
      x.strokeStyle = '#3a3b3e'; x.lineWidth = 0.5; x.beginPath(); x.arc(C, C, Rd - 0.3, 0, 7); x.stroke();
      const t = cp.tick_ring; x.lineWidth = 0.55; const tc = new THREE.Color(t.color); const aTop = (t.bright_deg ?? -110) * Math.PI / 180;
      for (let i = 0; i < t.count; i++) { const a = i / t.count * Math.PI * 2; const k = 0.18 + 0.82 * Math.pow(0.5 + 0.5 * Math.cos(a - aTop), 1.5); x.strokeStyle = '#' + tc.clone().multiplyScalar(k).getHexString(); x.beginPath(); x.moveTo(C + t.r0 * Math.cos(a), C + t.r0 * Math.sin(a)); x.lineTo(C + t.r1 * Math.cos(a), C + t.r1 * Math.sin(a)); x.stroke(); }
      if (cp.marker) { x.strokeStyle = cp.marker.color; x.lineWidth = 0.8; for (const da of [-1.5, 0, 1.5]) { const a = (cp.marker.deg + da) * Math.PI / 180; x.beginPath(); x.moveTo(C + t.r0 * Math.cos(a), C + t.r0 * Math.sin(a)); x.lineTo(C + t.r1 * Math.cos(a), C + t.r1 * Math.sin(a)); x.stroke(); } }
      for (const dr of (cp.dash_rings || [])) { x.strokeStyle = dr.color; x.lineWidth = dr.w; const gapA = 0.22; const n = dr.gaps || 4;
        for (let i = 0; i < n; i++) { const a0 = i / n * Math.PI * 2 + gapA / 2 + Math.PI / 4, a1 = (i + 1) / n * Math.PI * 2 - gapA / 2 + Math.PI / 4; x.beginPath(); x.arc(C, C, dr.r, a0, a1); x.stroke(); } }
      x.fillStyle = '#0b0b0c'; x.beginPath(); x.arc(C, C, (cp.hub_dia || 17) / 2, 0, 7); x.fill();
      x.strokeStyle = '#55575b'; x.lineWidth = 0.4; x.beginPath(); x.arc(C, C, (cp.hub_dia || 17) / 2, 0, 7); x.stroke();
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
      const disc = new THREE.Mesh(new THREE.CircleGeometry(Rd, 96), lowSpec({ map: tex, emissiveMap: tex, emissive: '#ffffff', emissiveIntensity: 0.05, roughness: 0.5, metalness: 0.0 }, 0.25));
      disc.rotation.x = -Math.PI / 2; disc.position.y = at(0) + 0.03; g.add(disc);
    }
  }

  // ---- 3. pads: dark top over the engine's lit pad, so only the edge glows
  for (const c of ctrls) if (c.type === 'performance_pad' && c.top) {
    const g = partsAt(c)[0]; if (!g) continue; const t = c.top; const h = c.h || 2;
    const geo = new THREE.ShapeGeometry(rrShape(THREE, t.w, t.d, 1.0), 6); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, lowSpec({ color: t.color || '#0f0f10', roughness: 0.6 }, 0.15)); m.position.y = h + 0.03; m.receiveShadow = true; g.add(m);
  }

  // ---- 4. round key faces and metal rings
  for (const c of ctrls) if (c.type === 'button' && c.dia && (c.cap_face || c.bezel_ring)) {
    const h = c.h || 2;
    if (c.bezel_ring) { const b = c.bezel_ring; const m = new THREE.Mesh(new THREE.RingGeometry(b.inner_dia / 2, b.outer_dia / 2, 96), std({ color: b.color || '#7d8086', roughness: 0.45, metalness: 0.6 }));
      m.rotation.x = -Math.PI / 2; m.position.set(X(c.x), h + 0.06, c.y); panel.add(m); }
    if (c.cap_face) { const f = c.cap_face; const dia = f.dia || c.dia; const S = 32; const R = dia / 2;
      const mk = () => { const cv = document.createElement('canvas'); cv.width = cv.height = Math.round(dia * S); const x = cv.getContext('2d'); x.scale(S, S); return [cv, x]; };
      const [cv, x] = mk(); const [ce, xe] = mk();
      x.fillStyle = '#121214'; x.beginPath(); x.arc(R, R, R, 0, 7); x.fill(); xe.fillStyle = '#000'; xe.fillRect(0, 0, dia, dia);
      if (f.finish === 'spun_black' && x.createConicGradient) { const gg = x.createConicGradient(0.6, R, R);
        for (const [tt, cc] of [[0, '#0c0c0d'], [0.1, '#3a3b3e'], [0.2, '#0e0e10'], [0.5, '#0c0c0d'], [0.6, '#38393c'], [0.7, '#0e0e10'], [1, '#0c0c0d']]) gg.addColorStop(tt, cc);
        x.fillStyle = gg; x.beginPath(); x.arc(R, R, R * 0.98, 0, 7); x.fill(); }
      for (const ctx of [x, xe]) {
        if (f.text) txt(ctx, f.text, R, R, f.text_mm, f.text_color || '#e8e8ea');
        if (f.icon === 'play_pause') { const s2 = f.icon_mm || 5; ctx.fillStyle = f.icon_color || '#e8e8ea';
          ctx.beginPath(); ctx.moveTo(R - s2 * 0.85, R - s2 * 0.4); ctx.lineTo(R - s2 * 0.05, R); ctx.lineTo(R - s2 * 0.85, R + s2 * 0.4); ctx.closePath(); ctx.fill();
          ctx.fillRect(R + s2 * 0.12, R - s2 * 0.38, s2 * 0.17, s2 * 0.76); ctx.fillRect(R + s2 * 0.45, R - s2 * 0.38, s2 * 0.17, s2 * 0.76);
          ctx.save(); ctx.strokeStyle = ctx.fillStyle; ctx.lineWidth = s2 * 0.08; ctx.beginPath(); ctx.moveTo(R + s2 * 0.02, R + s2 * 0.42); ctx.lineTo(R + s2 * 0.1, R - s2 * 0.42); ctx.stroke(); ctx.restore(); } }
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; const emt = new THREE.CanvasTexture(ce); emt.colorSpace = THREE.SRGBColorSpace;
      const disc = new THREE.Mesh(new THREE.CircleGeometry(R, 64), std({ map: tex, emissiveMap: emt, emissive: '#ffffff', emissiveIntensity: 0.9, roughness: 0.32, metalness: 0.35 }));
      disc.rotation.x = -Math.PI / 2; disc.position.set(X(c.x), h + 0.08, c.y); panel.add(disc); }
  }

  // ---- 5. fader caps: silver-grey top band
  const band = std({ color: '#8e9197', roughness: 0.35, metalness: 0.7 });
  for (const c of ctrls) if (/fader|crossfader/.test(c.type) && c.cap) {
    const cp = c.cap; const horiz = c.orientation === 'horizontal'; const h = cp.h || c.h || 12;
    const bw = horiz ? cp.w * 0.42 : cp.w - 1.4, bd = horiz ? cp.d - 1.4 : cp.d * 0.42;
    const m = new THREE.Mesh(new THREE.BoxGeometry(bw, 0.3, bd), band); m.position.set(X(c.x), h - 0.12, c.y); panel.add(m);
  }

  // ---- 6. glossy panels: the printed top re-used with a glossy finish
  const topM = panel.children.find((m) => m.isMesh && m.geometry && m.geometry.type === 'ShapeGeometry' && m.material && m.material.map && Math.abs(m.position.y - 0.02) < 1e-3);
  if (topM) {
    const glossMat = lowSpec({ map: topM.material.map, roughness: 0.4, metalness: 0.0 }, 0.2);
    for (const p of (d.top_panel.panels_and_prints || [])) if (p.kind === 'printed_fill' && p.rect) {
      const [x0, y0, x1, y1] = p.rect; const w = x1 - x0, dd = y1 - y0; const geo = new THREE.ShapeGeometry(rrShape(THREE, w, dd, p.r || 1), 8);
      const pos = geo.attributes.position, uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) { const px = (x0 + x1) / 2 + pos.getX(i), py = (y0 + y1) / 2 - pos.getY(i); uv.setXY(i, px / W, 1 - py / D); }
      geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, glossMat); m.position.set(X((x0 + x1) / 2), 0.035, (y0 + y1) / 2); m.receiveShadow = true; panel.add(m);
    }
  }

  // ---- 6b. gold-ringed jacks (face socket style containing 'gold'): the engine draws them nickel
  for (const side of ['front', 'rear']) for (const c of ((d[side + '_panel'] || {}).controls || [])) if (/gold/.test(c.style || '')) {
    const px = X(c.x), pz = side === 'front' ? D / 2 : -D / 2;
    for (const o of group.children) if (o.type === 'Group' && Math.abs(o.position.x - px) < 0.6 && Math.abs(o.position.y - c.z) < 0.6 && Math.abs(o.position.z - pz) < 2)
      o.traverse((m) => { if (m.isMesh && m.material === K.M.nickel) m.material = K.M.gold; });
  }

  // ---- 7. front and rear face prints (z above the desk; x in the unit frame, the rear canvas is mirrored)
  const bcz = ((d.body.measured || {}).base_chamfer_mm || {}).front_rear_wall_bottom_z || 4; const z0 = bcz + 0.4, z1 = TOP - 0.6;
  for (const side of ['rear', 'front']) {
    const P = (d[side + '_panel'] || {}).prints || []; if (!P.length) continue;
    const S = 12; const [cv, x] = canvasOf(W, z1 - z0, S); const Zc = (z) => z1 - z; const U = (xx) => (side === 'rear' ? W - xx : xx); const col = legend;
    for (const p of P) {
      if (p.kind === 'brand_mark') continue;
      if (p.kind === 'printed_text') txt(x, p.text, U(p.x), Zc(p.z), p.size || 1.8, p.color || col);
      else if (p.kind === 'printed_icon') faceIcon(x, p.icon, U(p.x), Zc(p.z), p.size || 3, p.color || col);
      else if (p.kind === 'printed_arc') { x.save(); x.strokeStyle = p.color || col; x.lineWidth = p.line_mm || 0.3; x.beginPath(); x.arc(U(p.x), Zc(p.z), p.r, p.from_deg * Math.PI / 180, p.to_deg * Math.PI / 180); x.stroke(); x.restore(); }
      else if (p.kind === 'printed_dots') { x.fillStyle = p.color || col; const n = p.count || 11; for (let i = 0; i < n; i++) { const a = (p.from_deg + (p.to_deg - p.from_deg) * i / (n - 1)) * Math.PI / 180; x.beginPath(); x.arc(U(p.x) + p.r * Math.cos(a), Zc(p.z) + p.r * Math.sin(a), (p.dot_mm || 0.7) / 2, 0, 7); x.fill(); } }
      else if (p.kind === 'recess_circle') { x.fillStyle = p.color || '#0d0d0f'; x.beginPath(); x.arc(U(p.x), Zc(p.z), p.r, 0, 7); x.fill();
        x.strokeStyle = '#3c3d41'; x.lineWidth = 0.25; x.beginPath(); x.moveTo(U(p.x) - p.r * 0.6, Zc(p.z)); x.lineTo(U(p.x) + p.r * 0.6, Zc(p.z)); x.moveTo(U(p.x), Zc(p.z) - p.r * 0.6); x.lineTo(U(p.x), Zc(p.z) + p.r * 0.6); x.stroke(); }
      else if (p.rect_xz) { const [a, zb, b, zt] = p.rect_xz; const u0 = Math.min(U(a), U(b)), u1 = Math.max(U(a), U(b));
        if (p.kind === 'printed_line') { x.fillStyle = p.color || col; x.fillRect(u0, Zc(zt), u1 - u0, zt - zb); }
        else { rrect(x, u0, Zc(zt), u1, Zc(zb), p.r || 0.8); if (p.kind === 'recess') { x.fillStyle = p.color || '#111113'; x.fill(); } else { x.strokeStyle = p.color || col; x.lineWidth = p.line_mm || 0.3; x.stroke(); } } }
    }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(W, z1 - z0), decalMat(THREE, cv)); m.position.set(0, (z0 + z1) / 2, side === 'rear' ? -D / 2 - 0.06 : D / 2 + 0.06);
    if (side === 'rear') m.rotation.y = Math.PI; group.add(m);
  }
}

// Harmless with the current build shim (the extend hook is passed in); kept for older shims that read window.__EXTEND__.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
