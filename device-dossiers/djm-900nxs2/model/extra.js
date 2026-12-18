// Device-specific shapes for the 4-channel club mixer (djm-900nxs2). Everything here is driven by dossier.json.
// The engine lacks: black cross-head screws on the top face, left-right slide-switch levers placed at a measured x,
// a coloured knob skirt, text printed on indicator LEDs (CLIP, BEAT FX), a touch strip with beat-value cells (X-PAD),
// an LED dot on a round key, raised housings round top-mounted USB ports, a gold ring on a top jack, and plugs
// sitting in rear jacks. This module adds them and hides the engine parts it replaces.
export default function extend(g, d, THREE, { panel, K, X, Z, W, D, TOP }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const shadowed = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const C = d.top_panel.controls, P = d.top_panel.panels_and_prints || [];
  const groupOf = (c) => panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3);
  const canvasTex = (wmm, hmm, S, draw) => { const cv = document.createElement('canvas'); cv.width = Math.round(wmm * S); cv.height = Math.round(hmm * S); const x = cv.getContext('2d'); x.scale(S, S); draw(x);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';
  const txt = (x, s, cx, cy, size, col, weight = 600) => { x.save(); x.fillStyle = col; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `${weight} ${size * 1.38}px ${FONT}`; x.fillText(s, cx, cy); x.restore(); };
  const flat = (geo, mat, x, y, z) => { const m = new THREE.Mesh(geo, mat); m.rotation.x = -Math.PI / 2; m.position.set(x, y, z); return m; };

  // ---- screws: black pan heads with a cross recess
  const sp = P.find((p) => p.kind === 'screw_heads');
  if (sp) { const r = sp.dia / 2; const headM = std({ color: sp.color || '#0a0a0b', roughness: 0.45, metalness: 0.5 }); const slotM = std({ color: '#000000', roughness: 0.9 });
    for (const [sx, sy] of sp.centres) { const o = new THREE.Group(); o.position.set(X(sx), 0, sy);
      o.add(new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [r, 0], [r, 0.25], [r * 0.85, 0.75], [0, 0.95]].map(([a, b]) => new THREE.Vector2(a, b)), 32), headM));
      for (const rot of [0, Math.PI / 2]) { const s = new THREE.Mesh(new THREE.BoxGeometry(r * 1.1, 0.12, 0.42), slotM); s.position.y = 0.93; s.rotation.y = rot; o.add(s); }
      panel.add(shadowed(o)); } }

  // ---- filled polygon prints (fader-curve icons): the engine has no polygon print kind; a clear decal per icon
  for (const p of P) if (p.kind === 'printed_polygon' && p.polygons) { const [x0, y0, x1, y1] = p.rect, pad = 0.3, w = x1 - x0 + 2 * pad, h = y1 - y0 + 2 * pad;
    const t = canvasTex(w, h, 60, (x) => { x.fillStyle = p.color || '#e6e7ea'; x.beginPath();
      for (const poly of p.polygons) poly.forEach(([u, v], i) => (i ? x.lineTo(u - x0 + pad, v - y0 + pad) : x.moveTo(u - x0 + pad, v - y0 + pad)));
      x.fill(p.even_odd ? 'evenodd' : 'nonzero'); });
    const m = flat(new THREE.PlaneGeometry(w, h), std({ map: t, transparent: true, depthWrite: false, roughness: 0.6, polygonOffset: true, polygonOffsetFactor: -2 }), X((x0 + x1) / 2), 0.03, (y0 + y1) / 2);
    panel.add(m); }

  // ---- horizontal slide switches: dark frame, lever at the measured x with a light stripe or grip lines
  const levM = std({ color: '#2a2a2d', roughness: 0.5, metalness: 0.1 }), frameM = std({ color: '#0d0d0e', roughness: 0.6 });
  for (const c of C) if (c.type === 'switch' && c.lever && c.orientation === 'horizontal') { const o = groupOf(c); if (!o) continue;
    o.children.forEach((q) => { q.visible = false; });
    const L = c.lever; const lx = (L.x ?? c.x) - c.x;
    const fr = new THREE.Mesh(new THREE.BoxGeometry(c.w, 0.8, c.d), frameM); fr.position.y = 0.4; o.add(fr);
    const lev = new THREE.Mesh(new THREE.BoxGeometry(L.w, L.h, L.d), levM); lev.position.set(lx, L.h / 2 + 0.6, 0); o.add(lev);
    if (L.stripe) o.add(flat(new THREE.PlaneGeometry(0.9, L.d * 0.62), K.lit(L.stripe, 0.5), lx, L.h + 0.62, 0));
    else for (const sx of [-1, 1]) o.add(flat(new THREE.PlaneGeometry(0.45, L.d * 0.62), std({ color: '#55565a', roughness: 0.5 }), lx + sx * 0.9, L.h + 0.62, 0));
    shadowed(o); }

  // ---- knob skirts in another colour (silver ring under the channel EQ knobs)
  for (const c of C) if (c.skirt_color && c.skirt_dia) { const o = groupOf(c); if (!o) continue; const R = c.skirt_dia / 2;
    for (const m of o.children) if (m.isMesh && m.geometry.type === 'LatheGeometry') { const pts = m.geometry.parameters.points; if (Math.abs(Math.max(...pts.map((q) => q.x)) - R) < 1e-3) m.material = std({ color: c.skirt_color, roughness: 0.3, metalness: 0.85 }); } }

  // ---- indicator LEDs carrying text (CLIP: red letters on a dark lens; BEAT FX: dark letters on a lit blue lens)
  for (const c of C) if (c.type === 'led_meter' && c.cap_text) { const o = groupOf(c); if (!o) continue; o.children.forEach((q) => { q.visible = false; });
    const red = c.cap_text === 'CLIP'; const S = 40;
    const t = canvasTex(c.w, c.d, S, (x) => { x.fillStyle = red ? '#1a0607' : c.light; x.fillRect(0, 0, c.w, c.d);
      if (red) { x.strokeStyle = '#5a1416'; x.lineWidth = 0.35; x.strokeRect(0.2, 0.2, c.w - 0.4, c.d - 0.4); }
      txt(x, c.cap_text, c.w / 2, c.d / 2 + 0.1, c.d * 0.5, red ? c.light : '#0c1630', 700); });
    const m = new THREE.Mesh(new THREE.BoxGeometry(c.w, 0.5, c.d), [K.M.black, K.M.black, std({ map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: red ? 0.9 : 0.75, roughness: 0.35 }), K.M.black, K.M.black, K.M.black]);
    m.position.y = 0.25; o.add(m); }

  // ---- X-PAD: dark glass with eight dotted beat-value cells and a slider bar across the middle
  for (const c of C) if (c.type === 'touch_strip' && c.legends) { const o = groupOf(c); if (!o) continue; o.children.forEach((q) => { q.visible = false; });
    const S = 24; const t = canvasTex(c.w, c.d, S, (x) => { x.fillStyle = '#0a0b0c'; x.fillRect(0, 0, c.w, c.d);
      const x0 = c.x - c.w / 2, y0 = c.y - c.d / 2;
      for (const L of c.legends) { const cx = L.x - x0, cy = L.y - y0; const cw = 9.6, ch = 8.2;
        x.fillStyle = '#7d8086'; for (let u = -cw / 2; u <= cw / 2 + 0.01; u += 0.55) { x.fillRect(cx + u - 0.12, cy - ch / 2 - 0.12, 0.24, 0.24); x.fillRect(cx + u - 0.12, cy + ch / 2 - 0.12, 0.24, 0.24); }
        for (let v = -ch / 2; v <= ch / 2 + 0.01; v += 0.55) { x.fillRect(cx - cw / 2 - 0.12, cy + v - 0.12, 0.24, 0.24); x.fillRect(cx + cw / 2 - 0.12, cy + v - 0.12, 0.24, 0.24); }
        txt(x, L.text, cx, cy + 0.1, L.size * 1.05, '#e9ecef'); }
      const ym = c.d / 2; x.fillStyle = '#d9dce0'; x.fillRect(2.4, ym - 0.45, c.w - 4.8, 0.9);
      x.beginPath(); x.moveTo(1.2, ym); x.lineTo(2.8, ym - 1.1); x.lineTo(2.8, ym + 1.1); x.closePath(); x.fill();
      x.beginPath(); x.moveTo(c.w - 1.2, ym); x.lineTo(c.w - 2.8, ym - 1.1); x.lineTo(c.w - 2.8, ym + 1.1); x.closePath(); x.fill(); });
    o.add(flat(new THREE.PlaneGeometry(c.w, c.d), std({ map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: 0.35, roughness: 0.6, metalness: 0.0, envMapIntensity: 0.2 }), 0, 0.35, 0)); }

  // ---- LED dot on a round key (QUANTIZE)
  for (const c of C) if (c.led_dot) { const o = groupOf(c); if (!o) continue;
    o.add(flat(new THREE.CircleGeometry(c.led_dot.dia / 2, 24), K.lit(c.led_dot.color, 1.6), 0, (c.h || 2) + 0.04, 0)); }

  // ---- raised housings round the top USB ports (a frame standing 2 mm proud, dark well inside)
  for (const c of C) if (c.housing && c.housing.outer) { const hx = X(c.housing.x), hy = c.housing.y; const [ow, od] = c.housing.outer; const [iw, idd] = c.housing.inner || [ow - 2.4, od - 3.2];
    const s = new THREE.Shape(); s.moveTo(-ow / 2, -od / 2); s.lineTo(ow / 2, -od / 2); s.lineTo(ow / 2, od / 2); s.lineTo(-ow / 2, od / 2); s.closePath();
    const hole = new THREE.Path(); hole.moveTo(-iw / 2, -idd / 2); hole.lineTo(-iw / 2, idd / 2); hole.lineTo(iw / 2, idd / 2); hole.lineTo(iw / 2, -idd / 2); hole.closePath(); s.holes.push(hole);
    const geo = new THREE.ExtrudeGeometry(s, { depth: 2.0, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2 }); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, std({ color: '#0e0e0f', roughness: 0.45, metalness: 0.2 })); m.position.set(hx, 0, hy); panel.add(shadowed(m)); }

  // ---- top USB sockets: dark insert (the engine's white tongue reads as a lit square from above)
  for (const c of C) if (c.type === 'socket' && (c.style || '').startsWith('usb')) { const o = groupOf(c); if (!o) continue;
    o.traverse((m) => { if (m.isMesh && m.material.color && m.material.color.getHex() === 0xf2f2f2) m.material = std({ color: '#2b2b2e', roughness: 0.5 }); }); }

  // ---- gold ring on the 1/4 in PHONES jack
  for (const c of C) if (c.type === 'socket' && c.ring_color) { const o = groupOf(c); if (!o) continue;
    o.traverse((m) => { if (m.isMesh && m.material === K.M.nickel) m.material = std({ color: c.ring_color, roughness: 0.3, metalness: 0.9 }); }); }

  // ---- rear: short-circuit pin plugs in the PHONO jacks (black caps)
  for (const c of (d.rear_panel.controls || [])) if (c.pin_plug) { const u = c.x_rear_view ?? W - c.x; const pp = c.pin_plug;
    const m = new THREE.Mesh(new THREE.CylinderGeometry(pp.dia / 2, pp.dia / 2, pp.protrude - 4.0, 28), std({ color: pp.color, roughness: 0.55, metalness: 0.1 }));
    m.rotation.x = Math.PI / 2; m.position.set(W / 2 - u, c.z, -D / 2 - 4.0 - (pp.protrude - 4.0) / 2); g.add(shadowed(m)); }
  // ---- rear RCA: gold-plated barrels, orange insulators on the coaxial digital jacks
  const rearOf = (c) => { const u = c.x_rear_view ?? W - c.x; let f = null; g.traverse((o) => { if (!f && o.isGroup && o !== g && Math.abs(o.position.x - (W / 2 - u)) < 1e-3 && Math.abs(o.position.y - c.z) < 1e-3 && o.position.z < -D / 2 + 20) f = o; }); return f; };
  for (const c of (d.rear_panel.controls || [])) if (c.ring_color || c.insulator_color) { const o = rearOf(c); if (!o) continue;
    if (c.ring_color) { const gm = std({ color: c.ring_color, roughness: 0.3, metalness: 0.9 }); o.traverse((m) => { if (m.isMesh && m.material === K.M.nickel) m.material = gm; }); }
    if (c.insulator_color) { let first = null; o.traverse((m) => { if (!first && m.isMesh) first = m; }); if (first) first.material = std({ color: c.insulator_color, roughness: 0.45 }); } }
  // ---- lit keys with dark letters (CUE): the engine lays a black-backed legend over the lit cap; use clear-backed dark letters
  for (const c of C) if (c.type === 'button' && (c.style || '').includes('lit_full') && c.cap_text) { const o = groupOf(c); if (!o) continue;
    for (const m of o.children) if (m.isMesh && m.geometry.type === 'PlaneGeometry') { const w = c.w - 0.4, dd = c.d - 0.4;
      const t = canvasTex(w, dd, 30, (x) => { txt(x, c.cap_text, w / 2, dd / 2 + 0.1, dd * 0.42, '#2a1206', 700); });
      m.material = std({ map: t, transparent: true, roughness: 0.5 }); } }

  // ---- knurled metal knobs (COLOR): tapered, fluted chrome body with a silver top and a white pointer (engine draws a plain cylinder)
  const knurl = std({ color: '#8d9096', roughness: 0.2, metalness: 1.0 });
  const knTop = std({ color: '#c9ccd1', roughness: 0.3, metalness: 0.9 });
  const knBase = std({ color: '#2a2b2e', roughness: 0.4, metalness: 0.6 });
  for (const c of C) if ((c.style || '').includes('knurled')) { const o = groupOf(c); if (!o) continue;
    const kn = o.children.find((q) => q.isGroup) || o; kn.children.forEach((q) => { q.visible = false; });
    const R = c.dia / 2, h = c.h, N = 24, sh = new THREE.Shape();
    for (let i = 0; i <= N * 8; i++) { const a = i / (N * 8) * Math.PI * 2; const r = R * (1 - 0.09 * Math.pow(0.5 + 0.5 * Math.cos(N * a), 3)); const px = r * Math.cos(a), py = r * Math.sin(a); i ? sh.lineTo(px, py) : sh.moveTo(px, py); }
    const geo = new THREE.ExtrudeGeometry(sh, { depth: h - 2.6, bevelEnabled: false, curveSegments: 4 }); geo.rotateX(-Math.PI / 2); geo.translate(0, 1.6, 0);
    const pos = geo.attributes.position; for (let i = 0; i < pos.count; i++) { const y = pos.getY(i); const s = 1 - 0.24 * Math.max(0, (y - 1.6) / (h - 2.6)); pos.setX(i, pos.getX(i) * s); pos.setZ(i, pos.getZ(i) * s); }
    geo.computeVertexNormals(); kn.add(new THREE.Mesh(geo, knurl));
    const base = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.97, R, 1.6, 48), knBase); base.position.y = 0.8; kn.add(base);
    const rt = R * 0.76 * 0.97; const top = new THREE.Mesh(new THREE.CylinderGeometry(rt * 0.9, rt, 1.0, 48), knTop); top.position.y = h - 0.5; kn.add(top);
    const ptr = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.3, rt * 0.8), K.M.white); ptr.position.set(0, h + 0.05, -rt * 0.5); kn.add(ptr); }

  // ---- display: black cover glass (the generic lens reads light grey from straight above)
  const glass = std({ color: '#030304', roughness: 0.55, metalness: 0.0, envMapIntensity: 0.2 });
  for (const c of C) if (c.type === 'display') { const o = groupOf(c); if (!o) continue; o.traverse((m) => { if (m.isMesh && !m.material.isMeshBasicMaterial) m.material = glass; }); }
}

