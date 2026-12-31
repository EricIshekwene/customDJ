// Device-specific shapes for the 4-channel controller (engine extension, our own geometry only).
// The engine draws a plain box; this unit is a slab whose front and rear outlines have chamfered lower corners, a raised
// middle and a base tray under it (body.measured.front_outline_xz, plinth_outline_xz). Also: flared jog rims with 18 oval
// dimples, a brushed metal platter and a round display hub; smoked keys with light grey frames and white legends (unpowered
// look); dark brushed transport keys; the angled deck-select keys; horizontal slide switches; black hex screws; a metal
// browse ring. All sizes come from dossier.json; nothing here is traced from a maker image, no logo is drawn.
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const val = (o) => (o && typeof o === 'object' && 'v' in o ? o.v : o);
  const E = d.body.engine || {}; const meas = d.body.measured || {};
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';
  const shade = (o) => { o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };
  const ctx2 = (w, h) => { const c = document.createElement('canvas'); c.width = Math.max(2, Math.round(w)); c.height = Math.max(2, Math.round(h)); return [c, c.getContext('2d')]; };
  const tex = (c) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const rrPath = (x, x0, y0, x1, y1, r) => { r = Math.max(0, Math.min(r, (x1 - x0) / 2, (y1 - y0) / 2)); x.beginPath(); x.moveTo(x0 + r, y0); x.arcTo(x1, y0, x1, y1, r); x.arcTo(x1, y1, x0, y1, r); x.arcTo(x0, y1, x0, y0, r); x.arcTo(x0, y0, x1, y0, r); x.closePath(); };
  const textAt = (x, s, cx, cy, size, col, align = 'center', weight = 600, maxW = 0) => { x.save(); x.fillStyle = col; x.textAlign = align; x.textBaseline = 'middle'; x.font = `${weight} ${size * 1.38}px ${FONT}`;
    const w = x.measureText(s).width; if (maxW && w > maxW) { x.translate(cx, cy); x.scale(maxW / w, 1); x.fillText(s, 0, 0); } else x.fillText(s, cx, cy); x.restore(); };
  const bodyMat = std({ color: E.body_color || '#121213', roughness: E.body_roughness ?? 0.7, metalness: 0.05 });
  const plinthMat = std({ color: '#0b0b0c', roughness: 0.8, metalness: 0.02 });

  // ---------- 1. body: hide the engine box; extrude the measured front outline through the depth; base tray below ----------
  const bb = new THREE.Box3(), sz = new THREE.Vector3();
  for (const m of group.children) if (m.isMesh && m.geometry) { bb.setFromObject(m); bb.getSize(sz); if (Math.abs(sz.x - W) < 0.5 && Math.abs(sz.z - D) < 0.5 && sz.y > 10) m.visible = false; }
  const outline = val(meas.front_outline_xz) || [[0, TOP], [0, FOOT], [W, FOOT], [W, TOP]];
  const extrudeXZ = (pts, depth, mat) => { const sh = new THREE.Shape(pts.map(([x, z]) => new THREE.Vector2(x - W / 2, z)));
    const g = new THREE.ExtrudeGeometry(sh, { depth, bevelEnabled: false, curveSegments: 4 }); g.translate(0, 0, -depth / 2); return new THREE.Mesh(g, mat); };
  group.add(shade(extrudeXZ(outline, D, bodyMat)));
  const pl = meas.plinth_outline_xz; if (pl) { const ins = pl.inset_y_mm || 4; group.add(shade(extrudeXZ(val(pl), D - 2 * ins, plinthMat))); }
  // top-plate band: a thin dark groove all round at its lower edge
  const band = (meas.top_plate_band_mm || {}).z0 || 42.5;
  for (const s of [1, -1]) { const g = new THREE.Mesh(new THREE.BoxGeometry(W - 0.4, 0.35, 0.3), std({ color: '#050506', roughness: 0.9 })); g.position.set(0, band, s * (D / 2 + 0.05)); group.add(g); }
  for (const s of [1, -1]) { const g = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.35, D - 0.4), std({ color: '#050506', roughness: 0.9 })); g.position.set(s * (W / 2 + 0.05), band, 0); group.add(g); }

  // ---------- 2. front and rear print planes: cut to the outline (the engine plane is a full rectangle) ----------
  const r0 = val((d.body.silhouette_top || {}).corner_radius_mm) || 2;
  for (const m of group.children.slice()) {
    if (!(m.isMesh && m.geometry && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map)) continue;
    if (Math.abs(Math.abs(m.position.z) - D / 2) > 1) continue; // front / rear only
    const map = m.material.map; map.repeat.set(1, 1); map.offset.set(0, 0);
    const pts = outline.map(([x, z]) => [Math.min(W - 0.3, Math.max(0.3, x)), Math.max(FOOT, z - 0.25)]);
    const sh = new THREE.Shape(pts.map(([x, z]) => new THREE.Vector2(x - W / 2, z)));
    const g = new THREE.ShapeGeometry(sh, 2); const p = g.attributes.position, uv = g.attributes.uv;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) + W / 2) / W, (p.getY(i) - FOOT) / (TOP - FOOT));
    m.geometry = g; m.position.y = 0; void r0;
  }

  // ---------- 3. black hex screws on the top plates, front-face screws, the rear cable hook ----------
  const screwMat = std({ color: '#0d0d0e', roughness: 0.45, metalness: 0.5 }); const sockMat = std({ color: '#020203', roughness: 0.9 });
  for (const p of (d.top_panel.panels_and_prints || [])) if (p.screw_centres) {
    const r = (p.dia || 5.3) / 2; const head = new THREE.LatheGeometry([[0, 0], [r, 0], [r, 0.35], [r * 0.85, 0.75], [r * 0.5, 0.95], [0, 0.98]].map(([a, b]) => new THREE.Vector2(a, b)), 32);
    const hex = new THREE.CylinderGeometry(r * 0.36, r * 0.36, 0.1, 6);
    const ih = new THREE.InstancedMesh(head, screwMat, p.screw_centres.length), ix = new THREE.InstancedMesh(hex, sockMat, p.screw_centres.length); const m4 = new THREE.Matrix4();
    p.screw_centres.forEach(([x, y], i) => { m4.makeTranslation(X(x), 0.01, y); ih.setMatrixAt(i, m4); m4.makeTranslation(X(x), 1.0, y); ix.setMatrixAt(i, m4); });
    ih.castShadow = true; panel.add(ih); panel.add(ix);
  }
  for (const s of ((d.front_panel || {}).extras || [])) { const m = new THREE.Mesh(new THREE.CylinderGeometry(s.dia / 2, s.dia / 2, 0.8, 24), screwMat); m.rotation.x = Math.PI / 2; m.position.set(X(s.x), s.z, D / 2 + 0.4); group.add(m); }
  for (const s of ((d.rear_panel || {}).extras || [])) if (s.kind === 'cable_hook') {
    const hk = new THREE.Group(); const a = new THREE.Mesh(new THREE.BoxGeometry(s.w, s.hgt, 2.0), bodyMat); a.position.set(0, 0, -1.0); hk.add(a);
    const b = new THREE.Mesh(new THREE.BoxGeometry(s.w, 2.0, s.protrude), bodyMat); b.position.set(0, s.hgt / 2 - 1, -s.protrude / 2); hk.add(b);
    hk.position.set(X(s.x), s.z, -D / 2); group.add(shade(hk)); }

  // ---------- 4. per-control parts ----------
  const byPos = new Map(); for (const c of d.top_panel.controls) byPos.set(`${X(c.x).toFixed(2)}|${c.y.toFixed(2)}`, c);
  const ctlOf = (o) => byPos.get(`${o.position.x.toFixed(2)}|${o.position.z.toFixed(2)}`);
  const frameSide = std({ color: '#8d8f93', roughness: 0.45, metalness: 0.1 });
  const icon = (x, name, cx, cy, s, col) => { x.save(); x.fillStyle = col; x.strokeStyle = col; x.lineWidth = s * 0.13; x.lineJoin = 'round'; x.lineCap = 'round';
    if (name === 'play_pause') { const a = s * 0.42; x.beginPath(); x.moveTo(cx - s * 0.75, cy - a); x.lineTo(cx - s * 0.05, cy); x.lineTo(cx - s * 0.75, cy + a); x.closePath(); x.fill(); x.fillRect(cx + s * 0.15, cy - a, s * 0.17, 2 * a); x.fillRect(cx + s * 0.47, cy - a, s * 0.17, 2 * a); }
    else if (name === 'headphones') { x.beginPath(); x.arc(cx, cy + s * 0.08, s * 0.36, Math.PI, 0); x.stroke(); x.fillRect(cx - s * 0.47, cy + s * 0.02, s * 0.2, s * 0.36); x.fillRect(cx + s * 0.27, cy + s * 0.02, s * 0.2, s * 0.36); }
    else if (name === 'clock') { x.beginPath(); x.arc(cx, cy, s * 0.4, 0, 7); x.stroke(); x.beginPath(); x.moveTo(cx, cy - s * 0.25); x.lineTo(cx, cy); x.lineTo(cx + s * 0.18, cy + s * 0.1); x.stroke(); }
    else if (name === 'slip') { x.beginPath(); x.moveTo(cx - s * 0.4, cy - s * 0.3); x.lineTo(cx + s * 0.4, cy - s * 0.3); x.lineTo(cx, cy + s * 0.38); x.closePath(); x.stroke(); x.beginPath(); x.moveTo(cx - s * 0.1, cy - s * 0.05); x.lineTo(cx + s * 0.25, cy - s * 0.05); x.stroke(); }
    else if (name === 'back_arrow') { x.beginPath(); x.moveTo(cx + s * 0.35, cy + s * 0.3); x.lineTo(cx + s * 0.35, cy - s * 0.05); x.lineTo(cx - s * 0.25, cy - s * 0.05); x.stroke(); x.beginPath(); x.moveTo(cx - s * 0.45, cy - s * 0.05); x.lineTo(cx - s * 0.18, cy - s * 0.27); x.lineTo(cx - s * 0.18, cy + s * 0.17); x.closePath(); x.fill(); }
    x.restore(); };
  // key cap face: frame colour round the edge, smoked face, white legend (top-left on most keys, centred on load / shift / view)
  const capFace = (c, w, dd, opt = {}) => { const px = 28; const [cv, x] = ctx2(w * px, dd * px); x.scale(px, px);
    const fw = opt.frame ?? 0.55; x.fillStyle = c.frame_color || '#a7a9ac'; x.fillRect(0, 0, w, dd);
    x.fillStyle = c.cap_color || '#232426'; rrPath(x, fw, fw, w - fw, dd - fw, 0.5); x.fill();
    if (opt.brushed) { x.save(); rrPath(x, fw, fw, w - fw, dd - fw, 0.5); x.clip(); const cx = w / 2, cy = dd / 2;
      for (let r = 0.3; r < Math.hypot(w, dd) / 2; r += 0.09) { const g = 34 + Math.round(18 * Math.random()); x.strokeStyle = `rgba(${g + 8},${g + 9},${g + 11},0.55)`; x.lineWidth = 0.06; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.stroke(); }
      const gr = x.createLinearGradient(0, 0, w, dd); gr.addColorStop(0, 'rgba(255,255,255,0.10)'); gr.addColorStop(0.5, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(255,255,255,0.07)'); x.fillStyle = gr; x.fillRect(0, 0, w, dd); x.restore(); }
    const col = c.cap_text_color || '#e6e7ea';
    if (c.cap_icon) icon(x, c.cap_icon, w / 2, dd / 2, Math.min(w, dd) * (opt.big ? 0.42 : 0.6), col);
    else if (c.cap_text) { const lines = String(c.cap_text).split('\n'); const centred = opt.centred; const s = opt.size || Math.min(1.9, (dd - 2 * fw) * 0.3);
      if (opt.rot) { x.save(); x.translate(w / 2, dd / 2); x.rotate(opt.rot); lines.forEach((t, i) => textAt(x, t, 0, (i - (lines.length - 1) / 2) * s * 1.35, s, col, 'center', 600)); x.restore(); }
      else lines.forEach((t, i) => centred ? textAt(x, t, w / 2, dd / 2 + (i - (lines.length - 1) / 2) * s * 1.35, s, col, 'center', 600, w - 2 * fw - 0.8)
        : textAt(x, t, fw + 0.9, fw + 0.5 + s * 0.75 + i * s * 1.3, s, col, 'left', 600, w - 2 * fw - 1.6)); }
    return tex(cv); };
  const keyMesh = (c, w, dd, h, faceTex, rough = 0.35) => { const top = std({ map: faceTex, roughness: rough, metalness: 0.05 });
    const m = new THREE.Mesh(new (THREE.BoxGeometry)(w, h, dd), [frameSide, frameSide, top, frameSide, frameSide, frameSide]); m.position.y = h / 2; return m; };

  // the angled deck-select openings are painted onto the printed top (the engine draws only rectangular openings)
  const topM = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.geometry.type === 'ShapeGeometry');
  const topCanvas = topM && topM.material.map.image; const S = topCanvas ? topCanvas.width / W : 0;

  for (const o of panel.children.slice()) {
    if (!o.isGroup) continue; const c = ctlOf(o); if (!c) continue; const st = c.style || '';
    if (c.type === 'button' && /framed_smoke/.test(st) && !c.outline_mm) { // smoked keys with a light grey frame
      o.clear(); const h = c.h || 2.5; const centred = /load_|shift|\.view/.test(c.id);
      o.add(shade(keyMesh(c, c.w, c.d, h, capFace(c, c.w, c.d, { centred, size: /load_|mic/.test(c.id) ? 1.55 : (c.d < 9 ? 1.6 : 1.85) }))));
    }
    if (c.type === 'button' && /framed_metal_transport/.test(st)) { // CUE / PLAY: dark brushed metal face in a light grey frame
      o.clear(); const h = c.h || 3; const fw = (c.w - (c.face ? c.face.w : c.w - 3)) / 2;
      o.add(shade(keyMesh(c, c.w, c.d, h, capFace(c, c.w, c.d, { frame: fw, brushed: true, centred: true, big: true, size: 4.2 }), 0.3)));
    }
    if (c.type === 'button' && c.outline_mm) { // angled deck-select key
      o.clear(); o.rotation.y = 0; const cx = c.x, cy = c.y; const pts = c.outline_mm.map(([x, y]) => [x - cx, y - cy]);
      if (topCanvas) { const x = topCanvas.getContext('2d'); x.save(); x.setTransform(S, 0, 0, S, 0, 0); x.fillStyle = '#070708'; x.beginPath(); c.outline_mm.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.closePath(); x.fill(); x.restore(); topM.material.map.needsUpdate = true; }
      // cap: the outline pulled in by 0.5 mm toward its centroid
      const mx = pts.reduce((s, p) => s + p[0], 0) / pts.length, my = pts.reduce((s, p) => s + p[1], 0) / pts.length;
      const cap = pts.map(([x, y]) => { const dx = x - mx, dy = y - my, L = Math.hypot(dx, dy) || 1; return [x - 0.55 * dx / L, y - 0.55 * dy / L]; });
      const shp = new THREE.Shape(cap.map(([x, y]) => new THREE.Vector2(x, y))); const h = c.h || 2.5;
      const g = new THREE.ExtrudeGeometry(shp, { depth: h, bevelEnabled: false }); g.rotateX(Math.PI / 2); g.translate(0, h, 0);
      const xs = cap.map((p) => p[0]), ys = cap.map((p) => p[1]); const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
      const p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) - x0) / (x1 - x0), 1 - (p.getZ(i) - y0) / (y1 - y0));
      const px = 24; const [cv, x] = ctx2((x1 - x0) * px, (y1 - y0) * px); x.scale(px, px); x.translate(-x0, -y0);
      x.fillStyle = c.cap_color || '#232426'; x.fillRect(x0, y0, x1 - x0, y1 - y0);
      x.strokeStyle = c.frame_color || '#a7a9ac'; x.lineWidth = 1.1; x.lineJoin = 'round'; x.beginPath(); cap.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.closePath(); x.stroke();
      x.save(); x.translate(mx, my); x.rotate((c.cap_text_rot_deg || 0) * Math.PI / 180); textAt(x, c.cap_text || '', 0, 0, 2.1, c.cap_text_color || '#e6e7ea'); x.restore();
      const top = std({ map: tex(cv), roughness: 0.35 }); o.add(shade(new THREE.Mesh(g, [top, frameSide])));
    }
    if (c.type === 'button' && /round_icon/.test(st)) { // small round keys: smoked cap, grey ring, white icon
      o.clear(); const r = c.dia / 2, h = c.h || 2; const px = 64; const [cv, x] = ctx2(c.dia * px, c.dia * px); x.scale(px, px);
      x.fillStyle = '#a7a9ac'; x.beginPath(); x.arc(r, r, r, 0, 7); x.fill(); x.fillStyle = '#232426'; x.beginPath(); x.arc(r, r, r - 0.5, 0, 7); x.fill();
      icon(x, c.cap_icon, r, r, c.dia * 0.62, '#e6e7ea');
      const cg = new THREE.CylinderGeometry(r, r, h, 40); const cp = cg.attributes.position, cu = cg.attributes.uv; // planar UVs on the top cap (canvas top = rear)
      for (let i = 0; i < cu.count; i++) if (cp.getY(i) > h / 2 - 1e-4) cu.setXY(i, cp.getX(i) / (2 * r) + 0.5, 0.5 - cp.getZ(i) / (2 * r));
      const m = new THREE.Mesh(cg, [frameSide, std({ map: tex(cv), roughness: 0.35 }), frameSide]); m.position.y = h / 2; o.add(shade(m));
    }
    if (c.type === 'switch' && c.orientation === 'horizontal') { // slide switches moving along x
      o.clear(); const w = c.w, dd = c.d, h = c.h || 4; const n = c.positions || 2; const pos = c.position ?? 0;
      const base = new THREE.Mesh(new THREE.BoxGeometry(w, 0.8, dd), std({ color: '#1b1b1d', roughness: 0.6 })); base.position.y = 0.4; o.add(base);
      const slot = new THREE.Mesh(new THREE.BoxGeometry(w - 1.6, 0.05, Math.max(1.2, dd * 0.45)), std({ color: '#030304', roughness: 0.9 })); slot.position.y = 0.83; o.add(slot);
      const lw = Math.max(3, Math.min(6.5, (w - 1.6) / n * 0.95)), ld = Math.min(dd - 1.2, Math.max(3, dd * 0.7));
      const lev = new THREE.Mesh(new THREE.BoxGeometry(lw, h - 0.8, ld), std({ color: '#c3c5c9', roughness: 0.45 })); const step = n > 1 ? (w - 1.6 - lw) / (n - 1) : 0;
      lev.position.set(-(w - 1.6 - lw) / 2 + step * pos, 0.8 + (h - 0.8) / 2, 0); o.add(shade(lev));
      for (let i = -1; i <= 1; i++) { const rib = new THREE.Mesh(new THREE.BoxGeometry(0.35, 0.25, ld * 0.8), std({ color: '#8d9096', roughness: 0.6 })); rib.position.set(lev.position.x + i * lw * 0.25, h + 0.05, 0); o.add(rib); }
    }
    if (c.type === 'jog_wheel') buildJog(o, c);
    if (c.type === 'led_meter') { const off = std({ color: '#4d5055', roughness: 0.38, metalness: 0.05 }); o.traverse((m) => { if (m.isMesh) m.material = off; }); } // unpowered: grey diffusers
    if (c.type === 'paddle_lever') { // unpowered: the paddle's light strip dark, plus the small round LED in the well toward the DJ (photos)
      o.traverse((m) => { if (m.isMesh && m.material && m.material.emissive && m.material.emissiveIntensity > 0.5) m.material = std({ color: '#2b3038', roughness: 0.3 }); });
      const dot = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, 0.4, 24), std({ color: '#2b2e33', roughness: 0.3 })); dot.position.set(0, 0.2, 8.6); o.add(dot); }
    if (c.type === 'encoder' && c.bezel) { // metal ring round the browse encoder, with the printed ENTER / BROWSE
      const ri = c.bezel.inner_dia / 2, ro = c.bezel.outer_dia / 2; const px = 40; const [cv, x] = ctx2(2 * ro * px, 2 * ro * px); x.scale(px, px);
      const gr = x.createLinearGradient(0, 0, 2 * ro, 2 * ro); gr.addColorStop(0, '#e6e7ea'); gr.addColorStop(0.5, '#9fa2a7'); gr.addColorStop(1, '#d2d4d8'); x.fillStyle = gr; x.beginPath(); x.arc(ro, ro, ro, 0, 7); x.fill();
      const arcText = (s, top) => { x.save(); x.translate(ro, ro); x.font = `700 ${2.9 * 1.3}px ${FONT}`; x.fillStyle = '#111113'; x.textAlign = 'center'; x.textBaseline = 'middle';
        const rr = (ri + ro) / 2; const chars = s.split(''); const ws = chars.map((ch) => x.measureText(ch).width); const tot = ws.reduce((a, b) => a + b, 0) / rr; let a = (top ? -Math.PI / 2 : Math.PI / 2) + (top ? -tot / 2 : tot / 2);
        chars.forEach((ch, i) => { const da = ws[i] / rr; a += top ? da / 2 : -da / 2; x.save(); x.rotate(a); x.translate(rr, 0); x.rotate(top ? Math.PI / 2 : -Math.PI / 2); x.fillText(ch, 0, 0); x.restore(); a += top ? da / 2 : -da / 2; }); x.restore(); };
      arcText('ENTER', true); arcText('BROWSE', false);
      const g = new THREE.RingGeometry(ri, ro, 96, 1); const p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) + ro) / (2 * ro), (p.getY(i) + ro) / (2 * ro));
      g.rotateX(-Math.PI / 2); const ring = new THREE.Mesh(g, std({ map: tex(cv), roughness: 0.28, metalness: 0.65 })); ring.position.y = 1.0; o.add(ring);
      const wall = new THREE.Mesh(new THREE.CylinderGeometry(ro, ro, 1.0, 96, 1, true), std({ color: '#b9bcc1', roughness: 0.3, metalness: 0.8 })); wall.position.y = 0.5; o.add(wall);
      const inner = new THREE.Mesh(new THREE.CylinderGeometry(ri, ri, 1.0, 96, 1, true), std({ color: '#2a2b2d', roughness: 0.4, metalness: 0.6, side: THREE.BackSide })); inner.position.y = 0.5; o.add(inner);
    }
  }

  // ---------- jog: flared black rim with 18 oval dimples and 18 slots, brushed metal platter, display hub ----------
  function buildJog(o, c) {
    o.clear(); const Rb = c.dia / 2, Rt = c.top_dia / 2, Rp = (c.platter_dia || c.top_dia * 0.95) / 2, Rh = (c.hub_dia || 68) / 2, Rd = (c.display_dia || 55) / 2, h = c.h || 13.85, hh = c.hub_h || h + 0.6;
    const rim = std({ color: c.rim_color || '#0e0e0f', roughness: 0.32, metalness: 0.15 });
    const prof = [[Rp - 0.2, h - 0.6], [Rp - 0.2, h], [Rt, h], [Rt + 0.45, h - 0.15], [Rt + 1.0, h - 0.7], [Rt + 3.2, h - 4.0], [Rt + 6.4, h - 8.6], [Rb - 0.4, 1.2], [Rb, 0.6], [Rb, 0]].map(([r, y]) => new THREE.Vector2(r, y));
    o.add(shade(new THREE.Mesh(new THREE.LatheGeometry(prof, 200), rim)));
    // dimples and slots sit on the slope
    const slope = Math.atan2(Rb - Rt, h); const dm = c.dimples || { count: 18, r_mm: 71.1, size_mm: [13.4, 8.4], first_deg: -175 };
    const n = dm.count; const geo = new THREE.SphereGeometry(1, 28, 16); const dmat = std({ color: '#151517', roughness: 0.22, metalness: 0.15 });
    const yOf = (r) => (Rb - r) / (Rb - Rt) * h; const im = new THREE.InstancedMesh(geo, dmat, n); const m4 = new THREE.Matrix4();
    const tilt = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), slope);
    for (let i = 0; i < n; i++) { const a = ((dm.first_deg ?? -175) + i * 360 / n) * Math.PI / 180; const rr = dm.r_mm - 0.55; const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -a).multiply(tilt);
      const nrm = new THREE.Vector3(Math.cos(slope), Math.sin(slope), 0).applyAxisAngle(new THREE.Vector3(0, 1, 0), -a).multiplyScalar(0.45); // sink along the surface normal
      m4.compose(new THREE.Vector3(rr * Math.cos(a), yOf(dm.r_mm) - 0.1, rr * Math.sin(a)).sub(nrm), q, new THREE.Vector3(0.75, dm.size_mm[1] / 2 / Math.cos(slope) * 0.95, dm.size_mm[0] / 2)); im.setMatrixAt(i, m4); }
    o.add(im);
    const sl = c.slots || { count: 18, size_mm: [8.7, 1.7] }; const sm = new THREE.InstancedMesh(new THREE.BoxGeometry(0.8, 1, 1), std({ color: '#040405', roughness: 0.8 }), sl.count);
    for (let i = 0; i < sl.count; i++) { const a = ((dm.first_deg ?? -175) + (i + 0.5) * 360 / n) * Math.PI / 180; const rr = dm.r_mm - 0.2;
      const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -a).multiply(tilt).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), 0.55));
      m4.compose(new THREE.Vector3(rr * Math.cos(a), yOf(dm.r_mm), rr * Math.sin(a)), q, new THREE.Vector3(0.8, sl.size_mm[0] / Math.cos(slope) * 0.9, sl.size_mm[1])); sm.setMatrixAt(i, m4); }
    o.add(sm);
    // brushed platter (concentric fine brushing; our own procedural texture)
    const px = 8; const N = Math.round(2 * Rp * px); const [cv, x] = ctx2(N, N); const cx = N / 2; x.fillStyle = c.top_color || '#6d6e70'; x.fillRect(0, 0, N, N);
    for (let r = 2; r < N / 2; r += 0.7) { const g = 70 + Math.round(34 * Math.random()); x.strokeStyle = `rgba(${g},${g + 1},${g + 3},0.45)`; x.lineWidth = 0.5; x.beginPath(); x.arc(cx, cx, r, 0, 7); x.stroke(); }
    const pg = new THREE.CircleGeometry(Rp, 160); const pp = pg.attributes.position, pu = pg.attributes.uv; for (let i = 0; i < pu.count; i++) pu.setXY(i, pp.getX(i) / (2 * Rp) + 0.5, pp.getY(i) / (2 * Rp) + 0.5);
    pg.rotateX(-Math.PI / 2); const plat = new THREE.Mesh(pg, std({ map: tex(cv), color: 0x9a9a9a, roughness: 0.32, metalness: 0.85 })); plat.position.y = h - 0.05; o.add(plat);
    const lip = new THREE.Mesh(new THREE.CylinderGeometry(Rp, Rp, 0.6, 160, 1, true), std({ color: '#3a3b3d', roughness: 0.4, metalness: 0.7 })); lip.position.y = h - 0.35; o.add(lip);
    // display hub: black glossy ring, round glass screen shown unpowered (blank dark glass)
    const hub = new THREE.Mesh(new THREE.LatheGeometry([[0, h], [Rh, h], [Rh, hh - 0.4], [Rh - 0.4, hh], [0, hh]].map(([r, y]) => new THREE.Vector2(r, y)), 120), std({ color: '#0a0a0b', roughness: 0.25, metalness: 0.2 }));
    o.add(shade(hub));
    const sp = 16; const SN = Math.round(2 * Rd * sp); const [sc, s] = ctx2(SN, SN); s.scale(sp, sp); // unpowered: dark grey glass, no content (photos of the real unit)
    const gr = s.createRadialGradient(Rd * 0.8, Rd * 0.7, 1, Rd, Rd, Rd); gr.addColorStop(0, '#3e4146'); gr.addColorStop(0.75, '#2c2e32'); gr.addColorStop(1, '#16171a'); s.fillStyle = gr; s.fillRect(0, 0, 2 * Rd, 2 * Rd);
    const sg = new THREE.CircleGeometry(Rd, 96); const spp = sg.attributes.position, su = sg.attributes.uv; for (let i = 0; i < su.count; i++) su.setXY(i, spp.getX(i) / (2 * Rd) + 0.5, spp.getY(i) / (2 * Rd) + 0.5);
    sg.rotateX(-Math.PI / 2); const t = tex(sc); const scr = new THREE.Mesh(sg, std({ map: t, roughness: 0.5, metalness: 0.0 })); scr.position.y = hh + 0.02; o.add(scr);
  }
}

if (typeof window !== 'undefined') window.__EXTEND__ = extend;
