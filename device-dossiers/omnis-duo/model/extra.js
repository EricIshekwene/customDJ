// Device-specific shapes for the portable 2-channel all-in-one DJ system (omnis-duo). Everything here is driven by dossier.json.
// The engine lacks: a shell whose ends round into the bottom with a bigger radius than the front and rear walls, navy key caps
// sunk in a dark ring with their own legends and icons (Bluetooth rune, skip, headphones), keys with one fully round end,
// pill keys with an inner frame, letters on unlit pads, a jog with a diamond-knurled convex shoulder and a lit ring on a flat
// touch top, a dot pointer on knob tops, and legends on a face without an opaque plate. This module adds them and hides the
// engine parts it replaces. Our own drawing throughout; no maker logo is drawn.
export default function extend(g, d, THREE, { panel, K, X, Z, W, D, TOP }) {
  const B = d.body, E = B.engine || {}, me = B.measured || {};
  const R = (B.silhouette_top && B.silhouette_top.corner_radius_mm && B.silhouette_top.corner_radius_mm.v) || 10;
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const bodyMat = std({ color: E.body_color || '#1a2d44', roughness: E.body_roughness ?? 0.7, metalness: E.body_metalness ?? 0.05 });
  const capMat = std({ color: '#1b3048', roughness: 0.55, metalness: 0.02 });
  const knobMat = std({ color: '#14273d', roughness: 0.5, metalness: 0.05 });
  const shadowed = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const rad = (a) => a * Math.PI / 180;
  const C = d.top_panel.controls;

  // ---------------------------------------------------------------- shell: ends round into the bottom (R 12), front / rear only a little (R 3)
  for (const o of g.children) if (o.isMesh && o.geometry && o.geometry.type === 'BufferGeometry') o.visible = false; // engine loft (one inset for all sides)
  {
    const lip = me.top_plate_lip_mm || { z0: 53.7 }; const zb = (me.bottom_z_mm && me.bottom_z_mm.v) || 2.0;
    const Re = (me.end_bottom_radius_mm && me.end_bottom_radius_mm.v) || 12, Rf = 3.0, w0 = 1.0;
    const inset = (z, r) => (z >= zb + r ? w0 : w0 + r - Math.sqrt(Math.max(0, r * r - (zb + r - z) ** 2)));
    const zs = [lip.z0 + 0.05]; for (let i = 0; i <= 16; i++) zs.push(zb + Re - Re * Math.sin(rad(90 * i / 16)));
    for (let i = 1; i <= 6; i++) zs.push(zb + Rf - Rf * Math.sin(rad(90 * i / 6)) + 0.001);
    const Zs = [...new Set(zs.map((z) => +z.toFixed(3)))].sort((a, b) => b - a);
    const seg = 10; const ring = (ix, iy) => { const w = W - 2 * ix, dd = D - 2 * iy, rr = Math.max(0.8, R - (ix + iy) / 2); const pts = [];
      for (const [cx, cz, a0] of [[w / 2 - rr, -dd / 2 + rr, -Math.PI / 2], [w / 2 - rr, dd / 2 - rr, 0], [-w / 2 + rr, dd / 2 - rr, Math.PI / 2], [-w / 2 + rr, -dd / 2 + rr, Math.PI]])
        for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + rr * Math.cos(a), cz + rr * Math.sin(a)]); } return pts; };
    const rings = Zs.map((z) => ring(inset(z, Re), inset(z, Rf)).map(([x, zz]) => [x, z, zz])); const n = rings[0].length; const pos = [], idx = [];
    rings.forEach((rg) => rg.forEach((p) => pos.push(...p)));
    for (let k = 0; k < rings.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, b, c, b, e, c); }
    const last = rings.length - 1, ci = pos.length / 3; pos.push(0, Zs[last], 0); for (let i = 0; i < n; i++) idx.push(last * n + i, ci, last * n + (i + 1) % n);
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setIndex(idx); geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, bodyMat); m.name = 'omnis_shell'; g.add(shadowed(m));
  }

  // ---------------------------------------------------------------- find the engine's group for each top control (placed at X(x), y)
  const kp = (x, z) => `${x.toFixed(1)}|${z.toFixed(1)}`; const byPos = new Map(C.map((c) => [kp(X(c.x), c.y), c])); const grp = new Map();
  for (const o of panel.children) if (o.isGroup) { const c = byPos.get(kp(o.position.x, o.position.z)); if (c && !grp.has(c.id)) grp.set(c.id, o); }
  const at = (m, c, y = 0) => { m.position.set(X(c.x), y, c.y); panel.add(shadowed(m)); return m; };

  // ---------------------------------------------------------------- top print additions: D-shaped and pill openings
  const topMesh = panel.children.find((o) => o.isMesh && o.material && o.material.map && o.material.map.image && o.material.map.image.width >= W * 2);
  const cv = topMesh && topMesh.material.map.image; const cx2 = cv && cv.getContext ? cv.getContext('2d') : null; const S = cv ? cv.width / W : 1;
  const dPath = (x, cx, cy, w, dd, end, r = 0.5) => { const hw = w / 2, hd = dd / 2; x.beginPath();
    if (end === 'left') { x.moveTo(cx - hw + hd, cy - hd); x.lineTo(cx + hw - r, cy - hd); x.arcTo(cx + hw, cy - hd, cx + hw, cy - hd + r, r); x.lineTo(cx + hw, cy + hd - r); x.arcTo(cx + hw, cy + hd, cx + hw - r, cy + hd, r); x.lineTo(cx - hw + hd, cy + hd); x.arc(cx - hw + hd, cy, hd, Math.PI / 2, Math.PI * 1.5); }
    else if (end === 'right') { x.moveTo(cx + hw - hd, cy - hd); x.lineTo(cx - hw + r, cy - hd); x.arcTo(cx - hw, cy - hd, cx - hw, cy - hd + r, r); x.lineTo(cx - hw, cy + hd - r); x.arcTo(cx - hw, cy + hd, cx - hw + r, cy + hd, r); x.lineTo(cx + hw - hd, cy + hd); x.arc(cx + hw - hd, cy, hd, Math.PI / 2, -Math.PI / 2, true); }
    else { x.moveTo(cx - hw + hd, cy - hd); x.lineTo(cx + hw - hd, cy - hd); x.arc(cx + hw - hd, cy, hd, -Math.PI / 2, Math.PI / 2); x.lineTo(cx - hw + hd, cy + hd); x.arc(cx - hw + hd, cy, hd, Math.PI / 2, Math.PI * 1.5); }
    x.closePath(); };
  if (cx2) { cx2.save(); cx2.setTransform(S, 0, 0, S, 0, 0);
    for (const c of C) { const shaped = c.shape === 'd_key' || c.shape === 'pill'; if (!shaped || !c.hole) continue;
      cx2.fillStyle = E.top_color || '#203651'; cx2.fillRect(c.x - c.hole.w / 2 - 0.5, c.y - c.hole.d / 2 - 0.5, c.hole.w + 1, c.hole.d + 1); // undo the engine's square opening
      cx2.fillStyle = '#070b12'; dPath(cx2, c.x, c.y, c.hole.w, c.hole.d, c.shape === 'pill' ? 'both' : c.round_end); cx2.fill(); }
    // legends: the engine prints a condensed face; the unit uses a wide grotesque, so each legend is erased and printed again in place
    const LF = 'Helvetica, Arial, FreeSans, "Liberation Sans", sans-serif', EF = '"Barlow Condensed", "Arial Narrow", system-ui, sans-serif';
    const legend = E.legend_color || '#e6e7ea', topCol = E.top_color || '#203651';
    const relabel = (str, cx, cy, size, col, tw) => { if (!str) return; str = String(str);
      cx2.font = `600 ${size * 1.38}px ${EF}`; const we = cx2.measureText(str).width + str.length * size * 0.06; cx2.font = `700 ${size * 1.38}px ${LF}`; const wn = cx2.measureText(str).width;
      const sx = tw ? tw / wn : 1; const ew = Math.max(we, wn * sx) + 0.6, eh = size * 1.3; cx2.fillStyle = topCol; cx2.fillRect(cx - ew / 2, cy - eh / 2, ew, eh);
      cx2.save(); cx2.translate(cx, cy + size * 0.04); cx2.scale(sx, 1); cx2.fillStyle = col; cx2.textAlign = 'center'; cx2.textBaseline = 'middle'; cx2.fillText(str, 0, 0); cx2.restore(); };
    for (const c of C) if (c.label && c.type !== 'display') { const round = !!c.dia; const halfD = round ? (c.skirt_dia || c.ring_outer_dia || c.dia) / 2 : (c.d || 0) / 2; const halfW = round ? halfD : (c.w || 0) / 2;
      relabel(c.label, c.x, c.y - halfD - (c.label_gap_mm || 2.4), c.legend_mm || (halfW > 18 ? 2.4 : 2.0), c.label_color || c.legend_color || legend, c.label_w_mm); }
    for (const p of (d.top_panel.panels_and_prints || [])) if (p.kind === 'printed_text' && p.rect && !p.rot_deg) { const R0 = p.rect; const lines = Array.isArray(p.text) ? p.text : [p.text]; const hh = (R0[3] - R0[1]) / lines.length;
      lines.forEach((t, i) => relabel(t, (R0[0] + R0[2]) / 2, R0[1] + hh * (i + 0.5), p.text_size || Math.min(2.4, hh * 0.7), p.color || legend, lines.length === 1 ? p.text_w_mm : null)); }
    cx2.restore(); topMesh.material.map.needsUpdate = true; }

  // ---------------------------------------------------------------- legends and icons on caps (our own drawing)
  const tex = (sizeW, sizeD, draw, px = 40) => { const c = document.createElement('canvas'); c.width = Math.round(sizeW * px); c.height = Math.round(sizeD * px);
    const x = c.getContext('2d'); x.scale(px, px); draw(x, sizeW, sizeD); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
  const txt = (x, s, cx, cy, size, col = '#e9edf2', weight = 700) => { x.save(); x.fillStyle = col; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `${weight} ${size * 1.38}px Helvetica, Arial, FreeSans, "Liberation Sans", sans-serif`; x.fillText(s, cx, cy); x.restore(); };
  const tri = (x, cx, cy, s, dir) => { x.beginPath(); if (dir > 0) { x.moveTo(cx - s * 0.45, cy - s * 0.55); x.lineTo(cx + s * 0.55, cy); x.lineTo(cx - s * 0.45, cy + s * 0.55); } else { x.moveTo(cx + s * 0.45, cy - s * 0.55); x.lineTo(cx - s * 0.55, cy); x.lineTo(cx + s * 0.45, cy + s * 0.55); } x.closePath(); x.fill(); };
  const drawIcon = (x, name, cx, cy, s, col) => { x.save(); x.fillStyle = col; x.strokeStyle = col; x.lineWidth = s * 0.11; x.lineCap = 'round'; x.lineJoin = 'round';
    switch (name) {
      case 'bluetooth': { const h = s * 0.55, a = s * 0.24; x.beginPath(); x.moveTo(cx - a, cy - h * 0.45); x.lineTo(cx + a, cy + h * 0.45); x.lineTo(cx, cy + h); x.lineTo(cx, cy - h); x.lineTo(cx + a, cy - h * 0.45); x.lineTo(cx - a, cy + h * 0.45); x.stroke(); break; }
      case 'headphones': { const r = s * 0.42; x.beginPath(); x.arc(cx, cy + s * 0.08, r, Math.PI * 1.05, Math.PI * 1.95); x.stroke(); x.fillRect(cx - r - s * 0.05, cy + s * 0.02, s * 0.2, s * 0.34); x.fillRect(cx + r - s * 0.15, cy + s * 0.02, s * 0.2, s * 0.34); break; }
      case 'skip_back': x.fillRect(cx - s * 0.55, cy - s * 0.3, s * 0.09, s * 0.6); tri(x, cx - s * 0.17, cy, s * 0.55, -1); tri(x, cx + s * 0.3, cy, s * 0.55, -1); break;
      case 'skip_fwd': x.fillRect(cx + s * 0.46, cy - s * 0.3, s * 0.09, s * 0.6); tri(x, cx + s * 0.17, cy, s * 0.55, 1); tri(x, cx - s * 0.3, cy, s * 0.55, 1); break;
      case 'play_pause': tri(x, cx - s * 0.42, cy, s * 0.62, 1); x.lineWidth = s * 0.07; x.beginPath(); x.moveTo(cx - s * 0.02, cy + s * 0.34); x.lineTo(cx + s * 0.12, cy - s * 0.34); x.stroke();
        x.fillRect(cx + s * 0.2, cy - s * 0.3, s * 0.11, s * 0.6); x.fillRect(cx + s * 0.4, cy - s * 0.3, s * 0.11, s * 0.6); break;
      case 'arrow_left': tri(x, cx, cy, s * 0.6, -1); break;
      case 'arrow_right': tri(x, cx, cy, s * 0.6, 1); break;
      case 'power': { const r = s * 0.36; x.beginPath(); x.arc(cx, cy + s * 0.04, r, -Math.PI / 2 + 0.75, -Math.PI / 2 - 0.75 + Math.PI * 2); x.stroke(); x.beginPath(); x.moveTo(cx, cy - s * 0.42); x.lineTo(cx, cy - s * 0.02); x.stroke(); break; }
      case 'dot': x.beginPath(); x.arc(cx, cy, s * 0.2, 0, 7); x.fill(); break;
      case 'cue_return': { const w = s * 0.7, h = s * 0.34; x.lineWidth = s * 0.05; x.beginPath(); x.roundRect(cx - w / 2, cy - h / 2, w, h, h / 2); x.stroke();
        x.fillRect(cx - w * 0.2, cy - h * 0.28, s * 0.04, h * 0.56); tri(x, cx + w * 0.05, cy, h * 0.55, -1); break; }
      default: txt(x, name, cx, cy, s * 0.4, col);
    } x.restore(); };
  const legendFor = (c) => (x, w, dd) => { const s = Math.min(w, dd); const col = c.cap_icon === 'bluetooth' ? '#3d8bff' : '#e9edf2';
    if (c.cap_text && c.cap_icon === 'cue_return') { txt(x, c.cap_text, w / 2, dd * 0.47, 3.1); drawIcon(x, 'cue_return', w / 2, dd * 0.66, s * 0.26, col); }
    else if (c.cap_icon) drawIcon(x, c.cap_icon, w / 2, dd / 2, c.dia > 18 ? s * 0.32 : s * 0.5, col);
    else if (c.cap_text) txt(x, c.cap_text, w / 2, dd / 2, c.cap_text.length > 2 ? Math.min(2.1, s * 0.24) : Math.min(2.6, s * 0.3)); };
  const legendMat = (t, lit) => std({ map: t, transparent: true, roughness: 0.6, emissive: lit ? 0x3d8bff : 0x000000, emissiveMap: lit ? t : null, emissiveIntensity: lit ? 0.6 : 0, depthWrite: false });

  // ---------------------------------------------------------------- round keys: navy cap sunk in its opening, legend on top
  for (const c of C) if (c.type === 'button' && c.dia) { const o = grp.get(c.id); if (o) o.visible = false;
    const r = c.dia / 2, rt = (c.top_dia || c.dia) / 2, h = c.h || 0.5;
    const cap = new THREE.Mesh(new THREE.LatheGeometry([[0, -1.6], [r, -1.6], [r, h - 0.4], [rt + 0.08, h - 0.05], [rt - 0.1, h], [0, h]].map(([a, b]) => new THREE.Vector2(a, b)), 56), capMat);
    at(cap, c);
    if (c.cap_text || c.cap_icon) { const t = tex(rt * 2, rt * 2, legendFor({ ...c, w: rt * 2, d: rt * 2 })); const f = new THREE.Mesh(new THREE.CircleGeometry(rt - 0.15, 48), legendMat(t, c.cap_icon === 'bluetooth'));
      f.rotation.x = -Math.PI / 2; at(f, c, h + 0.02); } }

  // ---------------------------------------------------------------- D keys (BEAT JUMP) and pill keys (SHIFT)
  const shapeOf = (w, dd, end, r = 0.5) => { const s = new THREE.Shape(); const hw = w / 2, hd = dd / 2;
    if (end === 'both') { s.moveTo(-hw + hd, -hd); s.lineTo(hw - hd, -hd); s.absarc(hw - hd, 0, hd, -Math.PI / 2, Math.PI / 2, false); s.lineTo(-hw + hd, hd); s.absarc(-hw + hd, 0, hd, Math.PI / 2, Math.PI * 1.5, false); }
    else { s.moveTo(-hw + hd, -hd); s.lineTo(hw - r, -hd); s.quadraticCurveTo(hw, -hd, hw, -hd + r); s.lineTo(hw, hd - r); s.quadraticCurveTo(hw, hd, hw - r, hd); s.lineTo(-hw + hd, hd); s.absarc(-hw + hd, 0, hd, Math.PI / 2, Math.PI * 1.5, false); }
    return s; };
  for (const c of C) if (c.shape === 'd_key' || c.shape === 'pill') { const o = grp.get(c.id); if (o) o.visible = false;
    const end = c.shape === 'pill' ? 'both' : 'left'; const h = c.h || 0.5; const bev = 0.35;
    const geo = new THREE.ExtrudeGeometry(shapeOf(c.w - 2 * bev, c.d - 2 * bev, end, 0.3), { depth: h + 1.6 - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 3, curveSegments: 24 });
    geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, capMat); if (c.round_end === 'right') m.scale.x = -1; at(m, c, -1.6);
    const t = tex(c.w, c.d, (x, w, dd) => { if (c.inner_frame) { const f = c.inner_frame; x.strokeStyle = f.color || '#aeb8c6'; x.lineWidth = 0.3; dPath(x, w / 2, dd / 2, f.w, f.d, 'both'); x.stroke(); }
      if (c.cap_text) txt(x, c.cap_text, w / 2, dd / 2, 2.2); if (c.cap_icon) drawIcon(x, c.cap_icon, w / 2 + (c.round_end === 'left' ? 0.6 : c.round_end === 'right' ? -0.6 : 0), dd / 2, dd * 0.55, '#e9edf2'); });
    const f = new THREE.Mesh(new THREE.PlaneGeometry(c.w, c.d), legendMat(t, false)); f.rotation.x = -Math.PI / 2; at(f, c, h + 0.03); }

  // ---------------------------------------------------------------- pad letters (unlit pads, letter at the top-left)
  for (const c of C) if (c.type === 'performance_pad' && c.pad_letter) { const L = c.pad_letter; const h = c.h || 2;
    const t = tex(c.w, c.d, (x, w) => { x.fillStyle = L.color || '#e9edf2'; x.font = `700 ${L.size_mm * 1.38}px Helvetica, Arial, FreeSans, "Liberation Sans", sans-serif`; x.textBaseline = 'top'; x.fillText(L.text, ...(L.offset_mm || [2.7, 2.5])); });
    const f = new THREE.Mesh(new THREE.PlaneGeometry(c.w - 0.2, c.d - 0.2), std({ map: t, transparent: true, opacity: 0.85, roughness: 0.7, depthWrite: false }));
    f.rotation.x = -Math.PI / 2; at(f, c, h + 0.03); }

  // ---------------------------------------------------------------- knob dot pointers; encoders and knobs in navy
  for (const c of C) if ((c.type === 'knob' || c.type === 'encoder') && grp.get(c.id)) { const o = grp.get(c.id);
    o.traverse((m) => { if (m.isMesh && (m.material === K.M.knob || m.material === K.M.knobTop || m.material === K.M.white && c.type === 'encoder')) m.material = knobMat; });
    if (c.pointer && c.pointer.kind === 'dot') { const p = c.pointer; const dm = new THREE.Mesh(new THREE.CylinderGeometry(p.dia / 2, p.dia / 2, 0.12, 20), std({ color: p.color || '#f2f4f7', roughness: 0.4 }));
      const a = rad(c.angle_deg || 0); dm.position.set(p.r_mm * Math.sin(a), (c.h || 14) + 0.04, -p.r_mm * Math.cos(a)); o.add(dm); } }

  // ---------------------------------------------------------------- screen: black glass without the bright clear-coat sheen
  const glass = std({ color: '#06080b', roughness: 0.22, metalness: 0.0, envMapIntensity: 0.25 });
  for (const c of C) if (c.type === 'display' && grp.get(c.id)) grp.get(c.id).traverse((m) => { if (m.isMesh && m.material === K.M.lens) m.material = glass; });

  // ---------------------------------------------------------------- jog wheels: base ring, convex diamond-knurled shoulder, flat touch top, lit ring
  const knurl = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); x.fillStyle = '#9a9a9a'; x.fillRect(0, 0, 64, 64);
    const gr = x.createLinearGradient(0, 0, 64, 64); gr.addColorStop(0, '#ffffff'); gr.addColorStop(0.5, '#c8c8c8'); gr.addColorStop(1, '#7a7a7a');
    x.fillStyle = gr; x.beginPath(); x.moveTo(32, 3); x.lineTo(61, 32); x.lineTo(32, 61); x.lineTo(3, 32); x.closePath(); x.fill();
    x.strokeStyle = '#5a5a5a'; x.lineWidth = 3; x.stroke(); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; })();
  const resample = (pts, step) => { const out = [pts[0]]; for (let k = 1; k < pts.length; k++) { const [a, b] = [pts[k - 1], pts[k]]; const L = Math.hypot(b[0] - a[0], b[1] - a[1]); const n = Math.max(1, Math.round(L / step));
    for (let i = 1; i <= n; i++) out.push([a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n]); } return out; };
  const V = (pts) => pts.map(([a, b]) => new THREE.Vector2(a, b));
  for (const c of C) if (c.type === 'jog') { const o = grp.get(c.id); if (o) o.visible = false;
    const Rb = (c.base_ring_dia || c.dia + 2) / 2, Ro = c.dia / 2, Rt = (c.top_dia || c.dia * 0.85) / 2, h = c.h || 14;
    const rim = std({ color: c.rim_color || '#162a41', roughness: 0.55 });
    at(new THREE.Mesh(new THREE.LatheGeometry(V([[Rb - 3, -0.6], [Rb, -0.6], [Rb, 0.4], [Rb - 0.6, 0.6], [Rb - 3, 0.6]]), 160), rim), c);
    // knurled band: a slightly convex cone from the base (134.5) up to the smooth top disc (113.6), as in the photos and maker renders
    const cone = []; for (let i = 0; i <= 24; i++) { const t = i / 24; cone.push([Ro - 0.15 - (Ro - 0.15 - (Rt + 0.35)) * t ** 1.3, 0.6 + (h - 0.15 - 0.6) * t]); }
    const band = resample([[Ro - 0.15, 0.4], ...cone], 0.5); band.push([Rt + 0.2, h - 0.6], [Rt + 0.2, 0.6]);
    const kt = knurl.clone(); kt.needsUpdate = true; kt.repeat.set(160, 6);
    const bm = std({ color: c.rim_color || '#162a41', roughness: 0.5, bumpMap: kt, bumpScale: 2.0, map: kt });
    at(new THREE.Mesh(new THREE.LatheGeometry(V(band), 220), bm), c);
    at(new THREE.Mesh(new THREE.LatheGeometry(V([[0, h - 0.8], [Rt, h - 0.8], [Rt, h - 0.15], [Rt - 0.35, h + 0.1], [0, h + 0.1]]), 160),
      std({ color: c.top_color || '#1d3249', roughness: 0.42, metalness: 0.05 })), c);
    if (c.led_ring) { const lr = c.led_ring; const m = new THREE.Mesh(new THREE.RingGeometry(lr.inner_dia / 2, lr.outer_dia / 2, 160),
      new THREE.MeshBasicMaterial({ color: lr.color, toneMapped: false })); m.rotation.x = -Math.PI / 2; at(m, c, h + 0.13); } }

  // ---------------------------------------------------------------- rear legends on a transparent layer over the rear wall (no opaque plate)
  {
    const P = (d.rear_panel && d.rear_panel.prints) || []; const u0 = 30, u1 = 490, z0 = 8, z1 = 53; const w = u1 - u0, hh = z1 - z0; const legend = E.legend_color || '#d9dee6';
    const t = tex(w, hh, (x) => { for (const p of P) {
      if (p.kind === 'printed_text' && p.text) { x.save(); x.fillStyle = legend; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `700 ${(p.size || 1.8) * 1.3}px Helvetica, Arial, FreeSans, "Liberation Sans", sans-serif`; x.fillText(p.text, (p.x_rear_view ?? W - p.x) - u0, z1 - p.z); x.restore(); }
      else if (p.kind === 'printed_line' && p.rect_xz_rear_view) { const r = p.rect_xz_rear_view; x.fillStyle = legend; x.fillRect(r[0] - u0, z1 - r[3], r[2] - r[0], Math.max(0.3, r[3] - r[1])); } } }, 12);
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(w, hh), std({ map: t, transparent: true, roughness: 0.8, depthWrite: false }));
    pl.position.set(W / 2 - (u0 + u1) / 2, (z0 + z1) / 2, -D / 2 + 0.96); pl.rotation.y = Math.PI; g.add(pl);
  }
}
// build.mjs sets window.__EXTEND__ after its imports run.
