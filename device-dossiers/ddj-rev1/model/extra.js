// Device-specific shapes the engine does not draw yet (engine extend hook, see engine/README.md).
// Everything comes from dossier.json; nothing is traced from a maker image and no logo is drawn.
//  0. a low fill light from behind (the rear face reads in a straight rear view)
//  1. body: a loft with the 2.1 mm top-edge chamfer and the end walls that curve in under the unit
//     (body.measured.end_undercut); the top print and the face prints are cut to fit
//  2. top print: brushed upper plate (panels_and_prints kind 'brushed_plate') and its seam, knob dot scales
//     (scale_dots: the engine's scale is fixed at 270 deg), MIN/MAX legends, FILTER arcs, pad and key bezels
//  3. jog wheels (jog_wheel.rev1_jog): silver panel ring, dimpled sloped rim, silver bevel, grooved top, centre disc and line
//  4. pads lit at the edge: a dark top face on each lit pad (performance_pad.top)
//  5. face icons and the MIC LEVEL dots on the rear and front prints (the engine draws text only)
const FONT = '"Barlow Condensed", "Arial Narrow", system-ui, sans-serif';
const DEG = Math.PI / 180;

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
  if (name === 'lock') { rrect(x, cx - 0.3 * s, cy - 0.02 * s, cx + 0.3 * s, cy + 0.45 * s, 0.05 * s); x.stroke(); x.beginPath(); x.arc(cx, cy - 0.02 * s, 0.2 * s, Math.PI, 0); x.stroke(); }
  else if (name === 'laptop') { rrect(x, cx - 0.36 * s, cy - 0.32 * s, cx + 0.36 * s, cy + 0.12 * s, 0.03 * s); x.stroke(); x.beginPath(); x.moveTo(cx - 0.5 * s, cy + 0.3 * s); x.lineTo(cx + 0.5 * s, cy + 0.3 * s); x.stroke(); }
  else if (name === 'headphones') { x.beginPath(); x.arc(cx, cy + 0.08 * s, 0.38 * s, Math.PI, 0); x.stroke(); x.fillRect(cx - 0.48 * s, cy + 0.05 * s, 0.2 * s, 0.36 * s); x.fillRect(cx + 0.28 * s, cy + 0.05 * s, 0.2 * s, 0.36 * s); }
  x.restore();
}
function roundedRectShape(THREE, w, d, r) {
  const s = new THREE.Shape(); const x0 = -w / 2, y0 = -d / 2, x1 = w / 2, y1 = d / 2; r = Math.min(r, w / 2 - 0.01, d / 2 - 0.01);
  s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
  s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, Math.PI * 1.5); return s;
}
const val = (o, d) => (o && typeof o === 'object' && 'v' in o ? o.v : o ?? d);

export default function extend(group, d, THREE, { panel, K, X, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const B = d.body; const E = B.engine || {}; const meas = B.measured || {}; const legend = E.legend_color || '#e4e5e8'; const dim = E.legend_dim_color || '#a2a3a7';
  const ctrls = d.top_panel.controls; const P = d.top_panel.panels_and_prints || [];
  const r = val((B.silhouette_top || {}).corner_radius_mm, 7.6);
  const partsAt = (c) => panel.children.filter((o) => o.type === 'Group' && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01);

  // ---------------------------------------------------------------- 0. rear fill
  const rearFill = new THREE.DirectionalLight(0xffffff, 1.6); rearFill.position.set(0, 0.12 * D * 4, -D * 4); group.add(rearFill);

  // ---------------------------------------------------------------- 1. body loft
  const ch = val(meas.top_edge_chamfer_mm, 2.1); const uc = (meas.end_undercut || {}).points_inset_z || [];
  const levels = []; // [z, inset x, inset y]
  uc.slice().sort((a, b) => a[1] - b[1]).forEach(([ix, z], i) => levels.push([z, ix, [1.2, 0.6, 0.3, 0.1][i] ?? 0]));
  levels.push([TOP - ch, 0, 0], [TOP - ch * 0.35, ch * 0.45, ch * 0.45], [TOP, ch, ch]);
  const ring = (ix, iy, seg = 10) => { const w = W - 2 * ix, dd = D - 2 * iy, rr = Math.max(1.0, r - 0.5 * Math.min(ix, iy)); const pts = [];
    for (const [cx, cz, a0] of [[w / 2 - rr, -dd / 2 + rr, -Math.PI / 2], [w / 2 - rr, dd / 2 - rr, 0], [-w / 2 + rr, dd / 2 - rr, Math.PI / 2], [-w / 2 + rr, -dd / 2 + rr, Math.PI]])
      for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + rr * Math.cos(a), cz + rr * Math.sin(a)]); } return pts; };
  const rings = levels.map(([z, ix, iy]) => ring(ix, iy).map(([x, zz]) => [x, z, zz])); const n = rings[0].length; const pos = [], idx = [];
  rings.forEach((rg) => rg.forEach((p) => pos.push(...p)));
  for (let k = 0; k < rings.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, c, b, b, c, e); }
  const cIdx = pos.length / 3; pos.push(0, levels[0][0], 0); for (let i = 0; i < n; i++) idx.push(i, (i + 1) % n, cIdx);
  const top0 = pos.length / 3; pos.push(0, TOP - 0.05, 0); const L = rings.length - 1; for (let i = 0; i < n; i++) idx.push(L * n + i, top0, L * n + (i + 1) % n);
  const bg = new THREE.BufferGeometry(); bg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); bg.setIndex(idx); bg.computeVertexNormals();
  const oldBody = group.children.find((m) => m.isMesh && (() => { m.geometry.computeBoundingBox(); const s = new THREE.Vector3(); m.geometry.boundingBox.getSize(s); s.multiply(m.scale); return Math.abs(s.x - W) < 0.5 && Math.abs(s.z - D) < 0.5; })());
  const bodyMat = (oldBody ? oldBody.material : std({ color: E.body_color || '#1c1c1e', roughness: 0.8 })).clone(); bodyMat.side = THREE.DoubleSide;
  if (oldBody) oldBody.visible = false;
  const body = new THREE.Mesh(bg, bodyMat); body.castShadow = true; body.receiveShadow = true; body.name = 'rev1_body'; group.add(body);
  // top print: cut to the chamfer (texture cropped, not squeezed)
  const topMesh = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.material.map.image && m.material.map.image.width >= W * 4 && m.geometry.type === 'ShapeGeometry');
  if (topMesh) { const g2 = new THREE.ShapeGeometry(roundedRectShape(THREE, W - 2 * ch, D - 2 * ch, Math.max(0.5, r - ch * 0.5)), 12); const uv = g2.attributes.uv, p2 = g2.attributes.position;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, p2.getX(i) / W + 0.5, p2.getY(i) / D + 0.5); g2.rotateX(-Math.PI / 2); topMesh.geometry.dispose(); topMesh.geometry = g2; }
  // face prints: follow the vertical part of the front and rear walls
  const ixAt = (z) => { if (z <= levels[0][0]) return levels[0][1]; for (let i = 0; i < levels.length - 1; i++) { const [z0, a0] = levels[i], [z1, a1] = levels[i + 1]; if (z <= z1) return a0 + (a1 - a0) * (z - z0) / (z1 - z0); } return 0; };
  const faceCanvases = {};
  for (const m of group.children) {
    if (!(m.isMesh && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map)) continue;
    const pw = m.geometry.parameters.width, ph = m.geometry.parameters.height; const zmid = m.position.y; const zlo = zmid - ph / 2, zhi = zmid + ph / 2;
    const side = m.position.z > 0 ? 'front' : 'rear'; faceCanvases[side] = m.material.map;
    const z0 = Math.max(zlo, 3.9), z1 = Math.min(zhi, TOP - ch - 0.05); const pts = [];
    const half = (z) => Math.min(pw / 2, W / 2 - ixAt(z) - r + 0.3);
    pts.push([-pw / 2, z1], [pw / 2, z1]); for (let z = 12; z >= z0; z -= 0.5) pts.push([half(z), z]); pts.push([half(z0), z0], [-half(z0), z0]);
    for (let z = z0 + 0.5; z <= 12; z += 0.5) pts.push([-half(z), z]);
    const shp = new THREE.Shape(pts.map(([a, b]) => new THREE.Vector2(a, b - zmid))); const g2 = new THREE.ShapeGeometry(shp);
    const uv = g2.attributes.uv, P2 = g2.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (P2.getX(i) + pw / 2) / pw, (P2.getY(i) + ph / 2) / ph);
    m.geometry.dispose(); m.geometry = g2;
  }

  // ---------------------------------------------------------------- 2. top print additions
  if (topMesh) {
    const cv = topMesh.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0);
    const plate = P.find((p) => p.kind === 'brushed_plate'); const upperCol = ((B.modules || []).find((m) => m.id === 'upper_plate') || {}).color || '#242426';
    const recs = P.filter((p) => p.kind === 'recess' && /tempo/.test(p.id));
    const path = (pts) => { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.closePath(); };
    if (plate) {
      x.save(); path(plate.points); for (const p of recs) { const R = p.rect; x.rect(R[0], R[1], R[2] - R[0], R[3] - R[1]); } x.clip('evenodd');
      x.globalCompositeOperation = 'lighten'; x.fillStyle = upperCol; x.fillRect(0, 0, W, 100);
      let s = 11; const rnd = () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
      for (let i = 0; i < 2400; i++) { const yy = rnd() * 93, x0 = rnd() * W, len = 15 + rnd() * 110, g = 40 + Math.floor(rnd() * 16); x.globalAlpha = 0.3 + rnd() * 0.5; x.fillStyle = `rgb(${g},${g},${g + 2})`; x.fillRect(x0, yy, len, 0.1 + rnd() * 0.16); }
      x.restore(); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over';
      // seam groove along the lower edge of the plate
      x.strokeStyle = '#060607'; x.lineWidth = 0.8; x.beginPath(); plate.points.filter(([, b]) => b > 50).forEach(([a, b], i) => (i ? x.lineTo(a, b + 0.4) : x.moveTo(a, b + 0.4))); x.stroke();
      // put back the dark openings round keys and pads inside the plate (the lighten fill greyed them)
      for (const c of ctrls) if ((c.type === 'button' || c.type === 'performance_pad') && c.y < 95) { x.fillStyle = '#070708';
        if (c.dia) { x.beginPath(); x.arc(c.x, c.y, (c.hole_dia || c.dia + 0.8) / 2, 0, 7); x.fill(); }
        else { const hw = c.hole ? c.hole.w : c.w + 0.8, hd = c.hole ? c.hole.d : c.d + 0.8; rrect(x, c.x - hw / 2, c.y - hd / 2, c.x + hw / 2, c.y + hd / 2, (c.corner_r || 1) + 0.3); x.fill(); } }
    }
    // key and pad bezels: a thin light frame round each opening (renders)
    for (const c of ctrls) if ((c.type === 'performance_pad' || (c.type === 'button' && c.hole && c.w)) ) { const hw = c.hole.w, hd = c.hole.d; x.strokeStyle = c.type === 'performance_pad' ? '#8f9094' : '#5e5f63'; x.lineWidth = 0.4;
      rrect(x, c.x - hw / 2 - 0.2, c.y - hd / 2 - 0.2, c.x + hw / 2 + 0.2, c.y + hd / 2 + 0.2, (c.corner_r || 1) + 0.5); x.stroke(); }
    for (const c of ctrls) if (c.type === 'button' && c.dia && c.ring_dia && !/transport/.test(c.style || '')) { x.strokeStyle = '#8f9094'; x.lineWidth = 0.45; x.beginPath(); x.arc(c.x, c.y, c.hole_dia / 2 + 0.1, 0, 7); x.stroke(); }
    // knob dot scales, MIN/MAX and FILTER arcs
    for (const c of ctrls) {
      const sd = c.scale_dots; if (sd) { x.fillStyle = dim; for (let i = 0; i < sd.count; i++) { const a = (sd.from_deg + (sd.to_deg - sd.from_deg) * i / (sd.count - 1)) * DEG; x.beginPath(); x.arc(c.x + sd.r_mm * Math.cos(a), c.y + sd.r_mm * Math.sin(a), sd.dot_mm / 2, 0, 7); x.fill(); } }
      const mm = c.minmax_print; if (mm) { txt(x, mm.text[0], c.x - mm.dx_mm, c.y + mm.dy_mm, 1.9, legend); txt(x, mm.text[1], c.x + mm.dx_mm, c.y + mm.dy_mm, 1.9, legend);
        x.strokeStyle = dim; x.lineWidth = 0.35; for (const a of [125, 55]) { x.beginPath(); x.moveTo(c.x + 8.8 * Math.cos(a * DEG), c.y + 8.8 * Math.sin(a * DEG)); x.lineTo(c.x + 10.6 * Math.cos(a * DEG), c.y + 10.6 * Math.sin(a * DEG)); x.stroke(); } }
      const fa = c.filter_arcs; if (fa) { x.strokeStyle = '#9fa0a4'; x.lineWidth = fa.line_mm; x.lineCap = 'butt';
        for (const k of ['lpf_deg', 'hpf_deg']) { x.beginPath(); x.arc(c.x, c.y, fa.r_mm, fa[k][0] * DEG, fa[k][1] * DEG); x.stroke(); }
        for (const [t, [dx, dy]] of Object.entries(fa.labels)) txt(x, t, c.x + dx, c.y + dy, 1.9, legend); }
    }
    x.restore(); topMesh.material.map.needsUpdate = true;
  }

  // ---------------------------------------------------------------- 3. jog wheels
  const silver = std({ color: 0xa9abaf, roughness: 0.36, metalness: 0.8 }); const silverDim = std({ color: 0x8a8c90, roughness: 0.4, metalness: 0.8 });
  const rimMat = std({ color: 0x19191b, roughness: 0.5, metalness: 0.1 }); const topMat = new THREE.MeshPhongMaterial({ color: 0x050506, specular: 0x1c1c1e, shininess: 40 });
  const groove = std({ color: 0x2a2b2d, roughness: 0.4, metalness: 0.3 }); const discMat = new THREE.MeshPhongMaterial({ color: 0x030304, specular: 0x2a2a2c, shininess: 80 });
  const lathe = (pts, mat, seg = 160) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([a, b]) => new THREE.Vector2(a, b)), seg), mat);
  const flatRing = (r0, r1, y, mat) => { const m = new THREE.Mesh(new THREE.RingGeometry(r0, r1, 180), mat); m.rotation.x = -Math.PI / 2; m.position.y = y; return m; };
  for (const c of ctrls) if (c.type === 'jog_wheel' && c.rev1_jog) {
    for (const o of partsAt(c)) o.visible = false;
    const J = c.rev1_jog; const h = c.h || 15.6; const g = new THREE.Group(); g.position.set(X(c.x), 0, c.y); panel.add(g);
    const pr = J.panel_ring; g.add(flatRing(pr.inner_dia / 2 - 0.2, pr.outer_dia / 2, 0.06, silver));
    const R0 = c.dia / 2, R1 = J.skirt_dia / 2, R2 = J.slope_top_dia / 2, Rb = J.bevel.inner_dia / 2;
    const z1 = 3.2, z2 = h - 1.1; // slope from (R1, z1) up to (R2, z2), slightly convex
    const slope = []; for (let i = 0; i <= 12; i++) { const t = i / 12; slope.push([R1 + (R2 - R1) * t, z1 + (z2 - z1) * (Math.sin(t * Math.PI / 2) * 0.35 + t * 0.65)]); }
    g.add(lathe([[R0 - 0.4, 0], [R0, 0.4], [R0, 2.4], [R1 + 0.4, z1 - 0.2], ...slope], rimMat));
    g.add(lathe([[R2, z2], [R2 - 0.5, z2 + 0.6], [Rb + 0.4, h], [Rb, h]], silver));
    g.add(flatRing(0, Rb, h, topMat));
    const gr = J.grooves; for (let i = 0; i < gr.count; i++) { const rr = gr.from_dia / 2 - i * gr.pitch_mm / 2; g.add(flatRing(rr - 0.14, rr + 0.14, h + 0.02, groove)); }
    g.add(flatRing(J.top_ring_dia / 2 - 0.2, J.top_ring_dia / 2 + 0.2, h + 0.02, silverDim));
    g.add(flatRing(0, J.centre_disc_dia / 2, h + 0.03, discMat)); g.add(flatRing(J.centre_disc_dia / 2 - 0.25, J.centre_disc_dia / 2 + 0.1, h + 0.04, groove));
    const dot = new THREE.Mesh(new THREE.CylinderGeometry(J.centre_dot_dia / 2, J.centre_dot_dia / 2, 0.5, 32), silver); dot.position.y = h + 0.25; g.add(dot);
    const ind = J.indicator; const bar = new THREE.Mesh(new THREE.BoxGeometry(ind.x1 - ind.x0, 0.1, ind.w), std({ color: ind.color, roughness: 0.5, emissive: ind.color, emissiveIntensity: 0.25 }));
    bar.position.set((ind.x0 + ind.x1) / 2, h + 0.08, 0); g.add(bar);
    // dimples: dished ovals that follow the slope
    const zAt = (rr) => { for (let i = 0; i < slope.length - 1; i++) { const [a0, b0] = slope[i], [a1, b1] = slope[i + 1]; if (rr <= a0 && rr >= a1) return b0 + (b1 - b0) * (rr - a0) / (a1 - a0); } return rr > R1 ? z1 : z2; };
    const mkTex = (light) => { const cv = document.createElement('canvas'); cv.width = 256; cv.height = 128; const x = cv.getContext('2d');
      const gr2 = x.createRadialGradient(128, 72, 6, 128, 64, 128); gr2.addColorStop(0, '#040405'); gr2.addColorStop(0.55, '#0b0b0c'); gr2.addColorStop(0.85, light); gr2.addColorStop(1, '#3c3d41');
      x.fillStyle = gr2; x.beginPath(); x.ellipse(128, 64, 126, 62, 0, 0, 7); x.fill(); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
    const dMat = new THREE.MeshLambertMaterial({ map: mkTex('#1d1e21'), transparent: true, alphaTest: 0.5, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
    for (const [dm, nu, nv] of [[J.dimples, 16, 8], [J.small_dimples, 8, 4]]) {
      const rIn = dm.r_mm - dm.d_mm / 2, rOut = dm.r_mm + dm.d_mm / 2; const dth = (dm.w_mm / 2) / dm.r_mm;
      for (let k = 0; k < dm.count; k++) { const a0 = (-90 + dm.start_deg + k * 360 / dm.count) * DEG; const P3 = [], uv = [], ix = [];
        for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const rr = rOut - (rOut - rIn) * j / nv, th = a0 - dth + 2 * dth * i / nu; P3.push(rr * Math.cos(th), zAt(rr) + 0.15, rr * Math.sin(th)); uv.push(i / nu, j / nv); }
        for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * (nu + 1) + i, b = a + 1, cc = a + nu + 1, e = cc + 1; ix.push(a, cc, b, b, cc, e); }
        const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(P3, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(ix); geo.computeVertexNormals();
        g.add(new THREE.Mesh(geo, dMat)); }
    }
  }

  // ---------------------------------------------------------------- 4. pads: dark top face on the lit pad
  for (const c of ctrls) if (c.type === 'performance_pad' && c.top && c.top.w) {
    const h = c.h || 2; const m = new THREE.Mesh(new THREE.ShapeGeometry(roundedRectShape(THREE, c.top.w, c.top.d, 1.0), 6), std({ color: c.top.color || '#1a1a1c', roughness: 0.55 }));
    m.rotation.x = -Math.PI / 2; m.position.set(X(c.x), h + 0.03, c.y); m.receiveShadow = true; panel.add(m);
  }

  // ---------------------------------------------------------------- 5. face icons and knob dots
  for (const side of ['rear', 'front']) {
    const tex = faceCanvases[side]; const Pf = (d[side + '_panel'] || {}).prints || []; if (!tex) continue;
    const cv = tex.image; const x = cv.getContext('2d'); const FS = cv.width / W; x.save(); x.setTransform(FS, 0, 0, FS, 0, 0);
    const U = (p) => (side === 'rear' ? (p.x_rear_view ?? W - p.x) : p.x); const Zc = (z) => TOP - z;
    for (const p of Pf) { if (p.kind === 'printed_icon') faceIcon(x, p.icon, U(p), Zc(p.z), p.size || 3, p.color || legend);
      if (p.kind === 'knob_dots') { x.fillStyle = legend; for (let i = 0; i < p.count; i++) { const a = (150 + 240 * i / (p.count - 1)) * DEG; x.beginPath(); x.arc(U(p) + p.r_mm * Math.cos(a), Zc(p.z) + p.r_mm * Math.sin(a), p.dot_mm / 2, 0, 7); x.fill(); } } }
    x.restore(); tex.needsUpdate = true;
  }
  // gold ring on the MIC jack (rear render)
  for (const c of (d.rear_panel || {}).controls || []) if (c.ring_color) {
    const u = c.x_rear_view ?? W - c.x; const m = new THREE.Mesh(new THREE.RingGeometry(3.4, (c.hole_dia || c.dia) / 2, 40), std({ color: c.ring_color, roughness: 0.35, metalness: 0.8 }));
    m.position.set(W / 2 - u, c.z, -D / 2 - 1.3); m.rotation.y = Math.PI; group.add(m);
  }

  // ---------------------------------------------------------------- 6. lit keys: dark legend on the orange cap (the engine darkens the whole cap)
  for (const c of ctrls) if (c.type === 'button' && /lit_full/.test(c.style || '') && c.w) {
    for (const o of partsAt(c)) o.traverse((m) => { if (!(m.isMesh && m.geometry.type === 'PlaneGeometry')) return;
      const S2 = 32, cv = document.createElement('canvas'); cv.width = Math.round(c.w * S2); cv.height = Math.round(c.d * S2); const x = cv.getContext('2d'); x.scale(S2, S2);
      const t = String(c.cap_text || ''); x.fillStyle = '#1d1306';
      if (c.lit_bar) x.fillRect((c.w - c.lit_bar.w) / 2, (c.d - c.lit_bar.d) / 2, c.lit_bar.w, c.lit_bar.d);
      else { const sz = t.length > 2 ? 2.0 : 3.0; x.save(); x.font = `700 ${sz * 1.38}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; const tw = x.measureText(t).width; const k = Math.min(1, (c.w - 1.6) / tw);
        x.translate(c.w / 2, c.d / 2 + 0.1); x.scale(k, 1); x.fillText(t, 0, 0); x.restore(); }
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; m.material = new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false }); m.scale.set((c.w) / (c.w - 0.4), (c.d) / (c.d - 0.4), 1); });
  }
  // effect paddles: light metal plate on the paddle top (renders)
  for (const c of ctrls) if (c.type === 'paddle_lever' && c.cap && c.cap.inner) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(c.cap.inner.w, 0.4, c.cap.inner.d), silver); m.position.set(X(c.x), (c.h || 14) + 0.2, c.y); m.castShadow = true; panel.add(m);
  }

  // play/pause: dark cap with a small green icon, no lit ring (renders); the engine draws a large icon and a lit ring
  for (const c of ctrls) if (c.type === 'button' && c.dia && /transport/.test(c.style || '') && c.cap_icon === 'play_pause') {
    for (const o of partsAt(c)) o.traverse((m) => { if (!m.isMesh) return;
      if (m.geometry.type === 'LatheGeometry' && m.material.emissive && m.material.emissive.getHex() !== 0 && !m.material.emissiveMap) m.visible = false;
      if (m.geometry.type === 'CircleGeometry') { const R = m.geometry.parameters.radius; const S2 = 32, n2 = Math.round(2 * R * S2); const mk = () => { const cv = document.createElement('canvas'); cv.width = cv.height = n2; const x = cv.getContext('2d'); x.scale(S2, S2); return [cv, x]; };
        const [cv, x] = mk(), [ce, xe] = mk(); x.fillStyle = '#121214'; x.fillRect(0, 0, 2 * R, 2 * R); xe.fillStyle = '#000'; xe.fillRect(0, 0, 2 * R, 2 * R);
        if (x.createConicGradient) { const g = x.createConicGradient(0.6, R, R); for (const [t, cc] of [[0, '#0d0d0e'], [0.12, '#2f3033'], [0.25, '#0f0f11'], [0.5, '#0d0d0e'], [0.62, '#2d2e31'], [0.75, '#0f0f11'], [1, '#0d0d0e']]) g.addColorStop(t, cc); x.fillStyle = g; x.beginPath(); x.arc(R, R, R, 0, 7); x.fill(); }
        const s2 = 3.2; for (const ctx of [x, xe]) { ctx.fillStyle = c.light || '#62d321'; ctx.beginPath(); ctx.moveTo(R - s2 * 0.95, R - s2 * 0.42); ctx.lineTo(R - s2 * 0.1, R); ctx.lineTo(R - s2 * 0.95, R + s2 * 0.42); ctx.closePath(); ctx.fill();
          ctx.fillRect(R + s2 * 0.12, R - s2 * 0.4, s2 * 0.18, s2 * 0.8); ctx.fillRect(R + s2 * 0.46, R - s2 * 0.4, s2 * 0.18, s2 * 0.8); }
        const t1 = new THREE.CanvasTexture(cv); t1.colorSpace = THREE.SRGBColorSpace; const t2 = new THREE.CanvasTexture(ce); t2.colorSpace = THREE.SRGBColorSpace;
        m.material = std({ map: t1, emissiveMap: t2, emissive: '#ffffff', emissiveIntensity: 0.9, roughness: 0.35, metalness: 0.3 }); } });
  }
}
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
