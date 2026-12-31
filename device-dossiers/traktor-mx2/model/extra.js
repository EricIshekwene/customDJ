// Device-specific shapes for the 2-channel controller with a backlit bottom shell (this device folder).
// Everything here is read from dossier.json; nothing is traced from a maker image. What it adds to the engine:
//  - the two-tone shell: the engine's lower box is replaced by the inset translucent bottom shell (blue glow at the
//    ends, smoky in the middle), the black rear I/O block flush with the upper shell, and the rear legends
//  - front headphone jacks moved back onto the inset bottom shell (inset_mm)
//  - knobs: knurl on the upper part only and the pointer fin (pointer_fin); encoder top discs (top_disc_dia)
//  - jog: the shaped profile (shaped_profile.rz), the slanted ridges on its wall (knurl) and the white marker line
//  - key legends at the printed size, the thin lit rings inside the round keys (ring_light), the pad-mode icons
//    (icon_print) and the lit rounded-rect rings on the pads (pads.ring_light)
//  - the tempo fader saddle cap (cap.shape = saddle)
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const B = dossier.body, SH = B.shell, E = B.engine || {};
  const PX = 16; // canvas px per mm for decals
  const TUNE = 0.4, TUNE_ROUND = 0.68; // cap colours are drawn at 0.4x (round keys 0.68x) so the engine lighting gives back the colours sampled in the maker render
  const FONT = '"Barlow Condensed", "DejaVu Sans", sans-serif';
  const val = (o) => (o && typeof o === 'object' && 'v' in o ? o.v : o);

  // ---------------------------------------------------------------- shell
  const zSplit = SH.upper.z[0];
  for (const o of [...group.children]) if (o.isMesh && o.geometry && /Box/.test(o.geometry.type) && Math.abs(o.position.y - (FOOT + (zSplit - FOOT) / 2)) < 0.05) o.visible = false;
  const insE = val(SH.lower.inset_ends_mm), insF = val(SH.lower.inset_front_rear_mm); const lh = zSplit - FOOT;
  const lw = W - 2 * insE, ld = D - 2 * insF;
  // emissive map for the long faces: bright blue near the ends (LEDs), smoky in the middle
  const grad = document.createElement('canvas'); grad.width = 512; grad.height = 8; { const x = grad.getContext('2d'); const g = x.createLinearGradient(0, 0, 512, 0);
    g.addColorStop(0, '#2433ff'); g.addColorStop(0.03, '#1e2be0'); g.addColorStop(0.07, '#101664'); g.addColorStop(0.13, '#0b0f34'); g.addColorStop(0.87, '#0b0f34'); g.addColorStop(0.93, '#101664'); g.addColorStop(0.97, '#1e2be0'); g.addColorStop(1, '#2433ff');
    x.fillStyle = g; x.fillRect(0, 0, 512, 8); }
  const gradTex = new THREE.CanvasTexture(grad); gradTex.colorSpace = THREE.SRGBColorSpace;
  const shellBase = { color: 0x08090f, roughness: 0.55, metalness: 0.0 }; // opaque: the translucency is suggested by the emissive gradient
  const longFace = std({ ...shellBase, emissive: 0xffffff, emissiveMap: gradTex, emissiveIntensity: 0.75 });
  const endFace = std({ ...shellBase, emissive: 0x2030ff, emissiveIntensity: 0.62 });
  const flatFace = std({ ...shellBase, emissive: 0x141a70, emissiveIntensity: 0.5 });
  const lower = new THREE.Mesh(new THREE.BoxGeometry(lw, lh, ld), [endFace, endFace, flatFace, flatFace, longFace, longFace]);
  lower.position.set(0, FOOT + lh / 2, 0); group.add(lower);
  // dark jack board seen through the front wall, and the rear I/O block (flush with the upper shell)
  const board = new THREE.Mesh(new THREE.BoxGeometry(63, lh - 6, 6), std({ color: 0x08080c, roughness: 0.8 })); board.position.set(X(326.2), FOOT + lh / 2, D / 2 - insF - 4); group.add(board);
  const io = SH.rear_io_block; const iw = io.x_rear_view[1] - io.x_rear_view[0]; const ioDepth = 42;
  const ioMat = std({ color: E.body_color || '#1d1d1f', roughness: 0.7 });
  const ioBlock = new THREE.Mesh(new THREE.BoxGeometry(iw, lh, ioDepth), ioMat); ioBlock.position.set(X(W - (io.x_rear_view[0] + io.x_rear_view[1]) / 2), FOOT + lh / 2, -D / 2 + ioDepth / 2); group.add(ioBlock);
  // rear legends and rings, printed on the I/O block (seen from behind: canvas u = x_rear_view - block start)
  { const cw = iw, chh = lh; const cv = document.createElement('canvas'); cv.width = Math.round(cw * PX); cv.height = Math.round(chh * PX); const x = cv.getContext('2d'); x.scale(PX, PX);
    x.fillStyle = E.body_color || '#1d1d1f'; x.fillRect(0, 0, cw, chh); const Zc = (z) => zSplit - z;
    for (const c of dossier.rear_panel.controls) { const u = c.x_rear_view - io.x_rear_view[0]; const rr = (c.recess_dia || c.ring_dia || c.bezel_dia || 0) / 2;
      if (rr) { x.fillStyle = '#0d0d0f'; x.beginPath(); x.arc(u, Zc(c.z), rr, 0, 7); x.fill(); } }
    for (const p of dossier.rear_panel.prints) if (p.text) { x.fillStyle = p.color || '#4a4a4d'; x.font = `600 ${(p.size || 1.8) * 1.38}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle';
      x.fillText(p.text, p.x_rear_view - io.x_rear_view[0], Zc(p.z)); }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(cw, chh), std({ map: t, roughness: 0.75 })); pl.rotation.y = Math.PI; pl.position.set(ioBlock.position.x, FOOT + lh / 2, -D / 2 - 0.03); group.add(pl); }
  // front jacks sit on the inset bottom shell
  for (const c of dossier.front_panel.controls) if (c.inset_mm) for (const o of group.children)
    if (o.isGroup && o !== panel && Math.abs(o.position.z - (D / 2 + 0.02)) < 0.01 && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.y - c.z) < 0.01) o.position.z -= c.inset_mm;

  // ---------------------------------------------------------------- helpers
  const cache = new Map();
  function decalMats(key, w, d, draw) { // draw(ctx, lit): lit=false paints the colour map, lit=true the emissive map
    if (cache.has(key)) return cache.get(key);
    const mk = (lit) => { const cv = document.createElement('canvas'); cv.width = Math.max(8, Math.round(w * PX)); cv.height = Math.max(8, Math.round(d * PX)); const x = cv.getContext('2d'); x.scale(PX, PX); draw(x, lit);
      const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
    const m = std({ map: mk(false), emissiveMap: mk(true), emissive: 0xffffff, emissiveIntensity: 1.0, roughness: 0.82 }); cache.set(key, m); return m;
  }
  const rr = (x, x0, y0, x1, y1, r) => { r = Math.min(r, (x1 - x0) / 2, (y1 - y0) / 2); x.beginPath(); x.moveTo(x0 + r, y0); x.arcTo(x1, y0, x1, y1, r); x.arcTo(x1, y1, x0, y1, r); x.arcTo(x0, y1, x0, y0, r); x.arcTo(x0, y0, x1, y0, r); x.closePath(); };
  const txt = (x, s, cx, cy, size, col, wide = 1.22, maxW = 0) => { x.save(); x.fillStyle = col; x.font = `600 ${size * 1.38}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.translate(cx, cy); let k = wide; if (maxW) { const tw = x.measureText(s).width * wide; if (tw > maxW) k = wide * maxW / tw; } x.scale(k, 1); x.fillText(s, 0, size * 0.04); x.restore(); };
  const dim = (hex, k) => { const c = new THREE.Color(hex).multiplyScalar(k); return '#' + c.getHexString(); };
  function icon(x, name, cx, cy, s, col) { // s = icon height in mm
    x.save(); x.fillStyle = col; x.strokeStyle = col; x.lineWidth = s * 0.14; x.lineCap = 'round'; x.lineJoin = 'round';
    const L = (pts) => { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(cx + a * s, cy + b * s) : x.moveTo(cx + a * s, cy + b * s))); x.stroke(); };
    if (name === 'play') { x.beginPath(); x.moveTo(cx - 0.32 * s, cy - 0.42 * s); x.lineTo(cx + 0.42 * s, cy); x.lineTo(cx - 0.32 * s, cy + 0.42 * s); x.closePath(); x.fill(); }
    else if (name === 'star') { x.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = (i % 2 ? 0.22 : 0.52) * s; x.lineTo(cx + r * Math.cos(a), cy + r * Math.sin(a)); } x.closePath(); x.fill(); }
    else if (name === 'arrow_left' || name === 'arrow_right') { const k = name === 'arrow_left' ? -1 : 1; L([[-0.5 * k, 0], [0.5 * k, 0]]); L([[0.15 * k, -0.32], [0.5 * k, 0], [0.15 * k, 0.32]]); }
    else if (name === 'headphones') { x.lineWidth = s * 0.13; x.beginPath(); x.arc(cx, cy + 0.05 * s, 0.4 * s, Math.PI, 0); x.stroke(); x.fillRect(cx - 0.5 * s, cy + 0.02 * s, 0.2 * s, 0.42 * s); x.fillRect(cx + 0.3 * s, cy + 0.02 * s, 0.2 * s, 0.42 * s); }
    else if (name === 'two_notes') { for (const dx of [-0.28, 0.22]) { x.beginPath(); x.ellipse(cx + (dx - 0.1) * s, cy + 0.32 * s, 0.13 * s, 0.1 * s, -0.4, 0, 7); x.fill(); x.fillRect(cx + dx * s, cy - 0.42 * s, 0.07 * s, 0.75 * s); } }
    else if (name === 'hotcue') { x.lineWidth = s * 0.11; L([[0, -0.45], [0, 0.48]]); x.beginPath(); x.moveTo(cx - 0.3 * s, cy - 0.48 * s); x.lineTo(cx + 0.3 * s, cy - 0.48 * s); x.lineTo(cx, cy - 0.12 * s); x.closePath(); x.fill(); }
    else if (name === 'stems') { for (const dy of [-0.25, 0.25]) for (const dx of [-0.22, 0.12]) { x.beginPath(); x.moveTo(cx + (dx - 0.17) * s, cy + (dy - 0.2) * s); x.lineTo(cx + (dx + 0.2) * s, cy + dy * s); x.lineTo(cx + (dx - 0.17) * s, cy + (dy + 0.2) * s); x.closePath(); x.fill(); } }
    else if (name === 'pattern') { const q = 0.27 * s; const on = [1, 0, 1, 0, 1, 1]; for (let i = 0; i < 6; i++) { const gx = cx + ((i % 3) - 1) * q * 1.25, gy = cy + (Math.floor(i / 3) - 0.5) * q * 1.25;
        if (on[i]) x.fillRect(gx - q / 2, gy - q / 2, q, q); else { x.lineWidth = s * 0.06; x.strokeRect(gx - q / 2 + 0.03 * s, gy - q / 2 + 0.03 * s, q - 0.06 * s, q - 0.06 * s); } } }
    else if (name === 'flux_loop') { x.lineWidth = s * 0.12; rr(x, cx - 0.62 * s, cy - 0.3 * s, cx + 0.62 * s, cy + 0.3 * s, 0.3 * s); x.stroke(); x.beginPath(); x.moveTo(cx - 0.05 * s, cy + 0.3 * s); x.lineTo(cx + 0.22 * s, cy + 0.1 * s); x.lineTo(cx + 0.22 * s, cy + 0.5 * s); x.closePath(); x.fill(); }
    x.restore();
  }
  const at = (m, c, y) => { m.position.set(X(c.x), y, c.y); panel.add(m); return m; };
  const flat = (geo) => { geo.rotateX(-Math.PI / 2); return geo; };
  const dark = std({ color: 0x151517, roughness: 0.55 }), darker = std({ color: 0x0b0b0d, roughness: 0.6 }), white = std({ color: 0xe8e8ea, roughness: 0.4 });

  for (const c of dossier.top_panel.controls) {
    const h = c.h || 2; const st = c.style || '';
    // ---------- knobs: knurl on the upper part, pointer fin
    if (c.type === 'knob' && c.knurl) { const r0 = c.dia / 2, n = c.knurl.count || 60; const kz0 = c.knurl.z0, kz1 = Math.min(c.knurl.z1, h - 0.6);
      const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.42, kz1 - kz0, 0.42), dark, n); const m4 = new THREE.Matrix4();
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; m4.makeRotationY(-a + Math.PI / 4); m4.setPosition((r0 + 0.02) * Math.cos(a), (kz0 + kz1) / 2, (r0 + 0.02) * Math.sin(a)); im.setMatrixAt(i, m4); }
      at(im, c, 0); }
    if (c.type === 'knob' && c.pointer_fin) { const r0 = c.dia / 2, f = c.pointer_fin; const g = new THREE.Group(); const top = h + f.h_mm, len = r0 + 0.3 - 0.6;
      const fin = new THREE.Mesh(new THREE.BoxGeometry(f.w_mm, top - 2.3, len), dark); fin.position.set(0, 2.3 + (top - 2.3) / 2, -(0.6 + len / 2)); g.add(fin);
      const edge = new THREE.Mesh(new THREE.BoxGeometry(f.w_mm + 0.02, 0.25, len), white); edge.position.set(0, top + 0.12, -(0.6 + len / 2)); g.add(edge);
      g.rotation.y = -(c.angle_deg || 0) * Math.PI / 180; at(g, c, 0); }
    // ---------- encoders: smooth top disc
    if (c.type === 'encoder' && c.top_disc_dia) at(new THREE.Mesh(new THREE.CylinderGeometry(c.top_disc_dia / 2, c.top_disc_dia / 2, 0.3, 48), std({ color: 0x1f1f21, roughness: 0.45 })), c, h + 0.12);
    // ---------- jog wheel
    if (c.type === 'jog_wheel' && c.shaped_profile) { const pts = c.shaped_profile.rz.map(([r, z]) => new THREE.Vector2(r, z)); // bottom-outside to top-inside: outward normals
      for (const o of panel.children) if (o.isGroup && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01)
        for (const m of o.children) if (m.isMesh && m.geometry.type === 'LatheGeometry' && Math.max(...m.geometry.parameters.points.map((p) => p.y)) > 1) m.visible = false; // the engine's own rim
      const wall = new THREE.Mesh(new THREE.LatheGeometry(pts, 200), std({ color: 0x101012, roughness: 0.5 })); at(wall, c, 0);
      const inner = c.shaped_profile.rz.filter(([r]) => r <= 69.6 && r >= 64.3); // dark sloping band, darker than the wall
      if (inner.length > 1) { const m = new THREE.Mesh(new THREE.LatheGeometry(inner.map(([r, z]) => new THREE.Vector2(r, z + 0.02)), 200), std({ color: 0x0a0a0b, roughness: 0.65 })); at(m, c, 0); }
      const edgeR = c.shaped_profile.rz.filter(([r]) => r <= 64.3); if (edgeR.length > 1) { const m = new THREE.Mesh(new THREE.LatheGeometry(edgeR.map(([r, z]) => new THREE.Vector2(r, z + 0.02)), 200), std({ color: 0x333336, roughness: 0.45 })); at(m, c, 0); }
      const k = c.knurl; if (k) { const n = k.count; const len = Math.hypot(k.r0 - k.r1, k.z1); const tilt = Math.atan2(k.r0 - k.r1, k.z1); const tw = (k.twist_deg || 0) * Math.PI / 180;
        const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.55, len, 0.5), std({ color: 0x2e2e31, roughness: 0.38 }), n); const m4 = new THREE.Matrix4(); const q = new THREE.Quaternion(); const e = new THREE.Euler();
        const rm = (k.r0 + k.r1) / 2 + 0.05;
        for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; e.set(0, -a, 0, 'YXZ'); q.setFromEuler(e);
          const local = new THREE.Quaternion().setFromEuler(new THREE.Euler(tw, 0, tilt, 'ZXY')); // lean inward with the wall, slant about the radius
          const qq = q.clone().multiply(local); m4.compose(new THREE.Vector3(rm * Math.cos(a), k.z1 / 2, rm * Math.sin(a)), qq, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4); }
        at(im, c, 0); }
      const mk = c.marker; if (mk) { const g = new THREE.Group(); const m = new THREE.Mesh(new THREE.BoxGeometry(mk.w_mm, 0.06, mk.r1 - mk.r0), std({ color: 0xe8e8ea, roughness: 0.5, emissive: 0x444444 }));
        m.position.set(0, h + 0.05, -(mk.r0 + mk.r1) / 2); g.add(m); g.rotation.y = -(mk.angle_deg || 0) * Math.PI / 180; at(g, c, 0); } }
    // ---------- keys: legends at the printed size, lit rings
    if (c.type === 'button') {
      const lit = /^#[0-9a-f]{6}$/i.test(c.light) ? c.light : '#ffffff'; const k = c.dim ? 0.55 : 1;
      if (c.dia) { const r = c.dia / 2; const key = `r${c.dia}|${lit}|${c.cap_text || ''}|${!!c.ring_light}|${k}`;
        const mat = decalMats(key, c.dia, c.dia, (x, L) => { x.fillStyle = L ? '#000' : dim(c.cap_color || '#202022', TUNE_ROUND); x.fillRect(0, 0, c.dia, c.dia);
          const col = L ? dim(lit, k) : dim(lit, 0.75 * k);
          if (c.ring_light) { x.strokeStyle = col; x.lineWidth = c.ring_light.line_mm; x.beginPath(); x.arc(r, r, c.ring_light.dia / 2, 0, 7); x.stroke(); }
          if (c.cap_text) txt(x, c.cap_text, r, r, c.ring_light ? (c.cap_text.length > 2 ? 1.7 : 2.0) : 4.1, col, c.ring_light ? 1.2 : 1.3, c.ring_light ? c.ring_light.dia * 0.78 : c.dia * 0.72); });
        const m = new THREE.Mesh(flat(new THREE.CircleGeometry(r - 0.1, 48)), mat); at(m, c, h + 0.06); }
      else { const w = c.w - 0.5, d = c.d - 0.5; const ic = c.icon_print || (c.cap_icon === 'play' ? 'play' : c.cap_icon === 'headphones' ? 'headphones' : c.cap_text === '\u2605' ? 'star' : c.cap_text === '\u2190' ? 'arrow_left' : c.cap_text === '\u2192' ? 'arrow_right' : null);
        const key = `k${w}x${d}|${lit}|${c.cap_text || ''}|${ic || ''}`;
        const mat = decalMats(key, w, d, (x, L) => { x.fillStyle = L ? '#000' : dim(c.cap_color || '#2a2a2c', TUNE); x.fillRect(0, 0, w, d); const col = L ? lit : dim(lit, 0.75);
          const grey = /^#(8a8b8f|bfc0c4)$/i.test(lit); const cc = grey ? (L ? dim(lit, 0.25) : lit) : col;
          if (ic) icon(x, ic, w / 2, d / 2, ic === 'stems' || ic === 'pattern' ? 4.2 : ic === 'flux_loop' ? 3.5 : ic === 'two_notes' ? 4.0 : ic === 'hotcue' ? 4.4 : 3.4, cc);
          else if (c.cap_text) txt(x, c.cap_text, w / 2, d / 2, c.cap_text.length > 4 ? 2.6 : 3.0, cc, 1.3, w * 0.8); });
        const m = new THREE.Mesh(flat(new THREE.PlaneGeometry(w, d)), mat); at(m, c, h + 0.03); }
    }
    // ---------- pads: lit rounded-rect ring on a dark pad
    if (c.type === 'performance_pad' && c.ring_light) { const w = c.w - 0.5, d = c.d - 0.5, rl = c.ring_light; const col = c.photo_color || '#2a5ae0';
      const mat = decalMats(`p${w}x${d}|${col}`, w, d, (x, L) => { x.fillStyle = L ? '#000' : dim(c.cap_color || '#2c2c2e', TUNE); x.fillRect(0, 0, w, d);
        x.strokeStyle = L ? col : dim(col, 0.75); x.lineWidth = rl.line_mm; rr(x, (w - rl.w) / 2, (d - rl.d) / 2, (w + rl.w) / 2, (d + rl.d) / 2, rl.r); x.stroke(); });
      const m = new THREE.Mesh(flat(new THREE.PlaneGeometry(w, d)), mat); at(m, c, h + 0.03); }
    // ---------- tempo fader: saddle cap (raised front and rear ends)
    if (c.type === 'pitch_fader' && c.cap && c.cap.shape === 'saddle') { const cp = c.cap; const ed = cp.d * 0.29, eh = 2.4;
      for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(cp.w, eh, ed), std({ color: cp.color || '#1d1d1f', roughness: 0.5 })); m.position.set(X(c.x), cp.h + eh / 2 - 0.2, c.y + s * (cp.d / 2 - ed / 2)); panel.add(m); } }
  }
}
