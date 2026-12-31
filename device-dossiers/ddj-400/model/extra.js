// Device-specific shapes the engine does not draw yet (engine extend hook, see engine/README.md).
// Started from the parent device's extra.js (ddj-flx4) and adapted to this unit. Everything comes from dossier.json;
// nothing is traced from a maker image and no logo is drawn.
//  0. a low fill light from behind (rear panel reads in a straight rear view)
//  1. pads lit at the edge only: a dark top face on each lit pad (performance_pad.top)
//  1b. round key faces: spun CUE / PLAY faces with full-size legends, lit BEAT SYNC face, RELOOP ring-and-dot (button.cap_face)
//  1c. jog rim: oval finger dimples on the slope with a phase, and the small round dimples (jog_wheel.scallop, rim_dots)
//  2. jog centre print: tick ring and silver ring on the glossy centre disc (jog_wheel.centre_print)
//  3. the printed top rolled over the rounded front edge (body.measured.front_edge), and per-block finish
//     (brushed-metal look decks, glossy mixer) through a roughness / metalness map (body.modules)
//  4. base tray under the blocks with chamfered ends (body.base_tray) and the block gaps on the front and rear faces (body.seams)
//  5. 3-position slide switch lever at any stop (switch.lever, position_x)
//  6. rear and front face legends, frames with header bars, icons (body.engine.skip_face_prints is set: the engine's
//     face plane would stand above the rounded front edge)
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
// small face icons, drawn with lines in a box of `s` mm centred at (cx, cy)
function faceIcon(x, name, cx, cy, s, col) {
  x.save(); x.strokeStyle = col; x.fillStyle = col; x.lineWidth = Math.max(0.25, s * 0.08); x.lineJoin = 'round'; x.lineCap = 'round';
  const L = (pts) => { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(cx + a * s, cy + b * s) : x.moveTo(cx + a * s, cy + b * s))); x.stroke(); };
  if (name === 'lock') { rrect(x, cx - 0.3 * s, cy - 0.05 * s, cx + 0.3 * s, cy + 0.42 * s, 0.05 * s); x.stroke(); x.beginPath(); x.arc(cx, cy - 0.05 * s, 0.2 * s, Math.PI, 0); x.stroke();
    L([[-0.08, 0.05], [-0.08, 0.32]]); L([[0.1, 0.05], [-0.06, 0.19], [0.1, 0.32]]); }
  else if (name === 'laptop') { rrect(x, cx - 0.36 * s, cy - 0.32 * s, cx + 0.36 * s, cy + 0.12 * s, 0.03 * s); x.stroke(); L([[-0.5, 0.3], [0.5, 0.3]]); }
  else if (name === 'headphones') { x.beginPath(); x.arc(cx, cy + 0.08 * s, 0.38 * s, Math.PI, 0); x.stroke(); x.fillRect(cx - 0.48 * s, cy + 0.05 * s, 0.2 * s, 0.36 * s); x.fillRect(cx + 0.28 * s, cy + 0.05 * s, 0.2 * s, 0.36 * s); }
  x.restore();
}
function decalMat(THREE, cv) {
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 0.8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
}
function roundedRectGeo(THREE, w, d, r) {
  const s = new THREE.Shape(); const x0 = -w / 2, y0 = -d / 2, x1 = w / 2, y1 = d / 2; r = Math.min(r, w / 2 - 0.01, d / 2 - 0.01);
  s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
  s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, Math.PI * 1.5);
  const g = new THREE.ShapeGeometry(s, 8); g.rotateX(-Math.PI / 2); return g;
}

export default function extend(group, d, THREE, { panel, K, X, W, D, TOP }) {
  const E = d.body.engine || {}; const legend = E.legend_color || '#e3e4e6'; const meas = d.body.measured || {};
  const ctrls = d.top_panel.controls;
  // engine objects of a top control (placed by the engine at its x, y)
  const partsAt = (c) => panel.children.filter((o) => o.type === 'Group' && Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01);

  // 0. low fill from behind, mirroring the engine's low front fill
  const rearFill = new THREE.DirectionalLight(0xffffff, 1.9); rearFill.position.set(0, 0.1 * D * 4, -D * 4); group.add(rearFill);

  // 1. pads: grey translucent body, a lit ring at the top edge and a dark top (the engine lights the whole pad)
  const padGrey = new THREE.MeshStandardMaterial({ color: '#5a3a3a', roughness: 0.6 });
  for (const c of ctrls) if (c.type === 'performance_pad' && c.top && c.top.w) {
    for (const o of partsAt(c)) o.traverse((m) => { if (m.isMesh) m.material = padGrey; });
    const h = (c.h || 2); const col = c.photo_color || c.light || '#ff3434';
    const ring = new THREE.Shape(); const w = c.w, dd = c.d, r = Math.min(c.corner_r || 1.4, w / 2 - 0.1);
    ring.moveTo(-w / 2 + r, -dd / 2); ring.lineTo(w / 2 - r, -dd / 2); ring.absarc(w / 2 - r, -dd / 2 + r, r, -Math.PI / 2, 0); ring.lineTo(w / 2, dd / 2 - r); ring.absarc(w / 2 - r, dd / 2 - r, r, 0, Math.PI / 2);
    ring.lineTo(-w / 2 + r, dd / 2); ring.absarc(-w / 2 + r, dd / 2 - r, r, Math.PI / 2, Math.PI); ring.lineTo(-w / 2, -dd / 2 + r); ring.absarc(-w / 2 + r, -dd / 2 + r, r, Math.PI, Math.PI * 1.5);
    const iw = c.top.w - 0.6, id = c.top.d - 0.6, ir = 0.9; const hole = new THREE.Path();
    hole.moveTo(-iw / 2 + ir, -id / 2); hole.lineTo(iw / 2 - ir, -id / 2); hole.absarc(iw / 2 - ir, -id / 2 + ir, ir, -Math.PI / 2, 0); hole.lineTo(iw / 2, id / 2 - ir); hole.absarc(iw / 2 - ir, id / 2 - ir, ir, 0, Math.PI / 2);
    hole.lineTo(-iw / 2 + ir, id / 2); hole.absarc(-iw / 2 + ir, id / 2 - ir, ir, Math.PI / 2, Math.PI); hole.lineTo(-iw / 2, -id / 2 + ir); hole.absarc(-iw / 2 + ir, -id / 2 + ir, ir, Math.PI, Math.PI * 1.5);
    ring.holes.push(hole); const rg = new THREE.ShapeGeometry(ring, 8); rg.rotateX(-Math.PI / 2);
    const lit = K && K.lit ? K.lit(col, 1.1) : new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: 0.9 });
    const rm = new THREE.Mesh(rg, lit); rm.position.set(X(c.x), h + 0.02, c.y); panel.add(rm);
    const m = new THREE.Mesh(roundedRectGeo(THREE, iw - 0.1, id - 0.1, 0.9), new THREE.MeshStandardMaterial({ color: c.top.color || '#0d0d0e', roughness: 0.5 }));
    m.position.set(X(c.x), h + 0.03, c.y); m.receiveShadow = true; panel.add(m);
  }

  // 1b. round key faces
  for (const c of ctrls) if (c.type === 'button' && c.cap_face && c.dia) {
    const f = c.cap_face; const dia = f.dia || c.dia; const S = 32; const n = Math.round(dia * S);
    const mk = () => { const cv = document.createElement('canvas'); cv.width = cv.height = n; const x = cv.getContext('2d'); x.scale(S, S); return [cv, x]; };
    const [cv, x] = mk(); const [ce, xe] = mk(); const R = dia / 2;
    x.fillStyle = f.bg || '#121214'; x.beginPath(); x.arc(R, R, R, 0, 7); x.fill(); xe.fillStyle = '#000'; xe.fillRect(0, 0, dia, dia);
    if (f.finish === 'spun_black' && x.createConicGradient) { const g = x.createConicGradient(0.6, R, R);
      for (const [t, cc] of [[0, '#0c0c0d'], [0.1, '#3a3b3e'], [0.2, '#0e0e10'], [0.5, '#0c0c0d'], [0.6, '#38393c'], [0.7, '#0e0e10'], [1, '#0c0c0d']]) g.addColorStop(t, cc);
      x.fillStyle = g; x.beginPath(); x.arc(R, R, R * 0.98, 0, 7); x.fill(); }
    if (f.lit && f.bg) { xe.fillStyle = f.bg; xe.beginPath(); xe.arc(R, R, R, 0, 7); xe.fill(); }
    for (const [ctx, emi] of [[x, false], [xe, true]]) {
      const tc = emi && f.lit && f.bg ? '#000' : (f.text_color || '#e8e8ea'); const ic = emi && f.lit && f.bg ? '#000' : (f.icon_color || '#e8e8ea');
      if (f.text) { const L = String(f.text).split('\n'); L.forEach((t, i) => txt(ctx, t, R, R + (i - (L.length - 1) / 2) * f.text_mm * 1.25, f.text_mm, tc)); }
      ctx.fillStyle = ic; ctx.strokeStyle = ic;
      if (f.icon === 'play_pause') { const s2 = f.icon_mm || 5;
        ctx.beginPath(); ctx.moveTo(R - s2 * 0.85, R - s2 * 0.4); ctx.lineTo(R - s2 * 0.05, R); ctx.lineTo(R - s2 * 0.85, R + s2 * 0.4); ctx.closePath(); ctx.fill();
        ctx.save(); ctx.lineWidth = s2 * 0.08; ctx.beginPath(); ctx.moveTo(R + s2 * 0.02, R + s2 * 0.42); ctx.lineTo(R + s2 * 0.1, R - s2 * 0.42); ctx.stroke(); ctx.restore();
        ctx.fillRect(R + s2 * 0.2, R - s2 * 0.38, s2 * 0.17, s2 * 0.76); ctx.fillRect(R + s2 * 0.5, R - s2 * 0.38, s2 * 0.17, s2 * 0.76); }
      else if (f.icon === 'cue_return') { const s2 = f.icon_mm || 2.6; const cy = R + 5.8; // small framed |< under the CUE legend
        ctx.save(); ctx.lineWidth = 0.22; rrect(ctx, R - s2 * 0.75, cy - s2 * 0.42, R + s2 * 0.75, cy + s2 * 0.42, 0.2); ctx.stroke();
        ctx.fillRect(R - s2 * 0.42, cy - s2 * 0.25, s2 * 0.1, s2 * 0.5); ctx.beginPath(); ctx.moveTo(R - s2 * 0.3, cy); ctx.lineTo(R + s2 * 0.35, cy - s2 * 0.25); ctx.lineTo(R + s2 * 0.35, cy + s2 * 0.25); ctx.closePath(); ctx.fill(); ctx.restore(); }
      else if (f.icon === 'ring_dot') { const lit = !emi || !f.lit; if (lit) { ctx.save(); ctx.lineWidth = 0.85; ctx.beginPath(); ctx.arc(R, R, (f.ring_dia || 6.5) / 2 - 0.4, 0, 7); ctx.stroke();
        ctx.beginPath(); ctx.arc(R, R, (f.dot_dia || 2.6) / 2, 0, 7); ctx.fill(); ctx.restore(); } }
    }
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; const emt = new THREE.CanvasTexture(ce); emt.colorSpace = THREE.SRGBColorSpace;
    if (f.icon === 'ring_dot') { const [c3, x3] = mk(); x3.fillStyle = '#000'; x3.fillRect(0, 0, dia, dia); x3.strokeStyle = f.icon_color; x3.fillStyle = f.icon_color; x3.lineWidth = 0.85;
      x3.beginPath(); x3.arc(R, R, (f.ring_dia || 6.5) / 2 - 0.4, 0, 7); x3.stroke(); x3.beginPath(); x3.arc(R, R, (f.dot_dia || 2.6) / 2, 0, 7); x3.fill(); emt.image = c3; emt.needsUpdate = true; }
    const mat = new THREE.MeshStandardMaterial({ map: tex, emissiveMap: emt, emissive: '#ffffff', emissiveIntensity: f.lit && f.bg ? 0.45 : 0.9, roughness: f.finish === 'spun_black' ? 0.32 : 0.5, metalness: f.finish === 'spun_black' ? 0.35 : 0 });
    const disc = new THREE.Mesh(new THREE.CircleGeometry(R, 64), mat); disc.rotation.x = -Math.PI / 2; disc.position.set(X(c.x), (c.h || 2) + 0.07, c.y); panel.add(disc);
  }

  // 1c. jog rim dimples: dished ovals that follow the slope, with a start angle; small round dimples
  for (const c of ctrls) if (c.type === 'jog_wheel' && c.scallop) {
    for (const o of partsAt(c)) o.traverse((m) => { if (m.isInstancedMesh && m.geometry.type === 'SphereGeometry') m.visible = false; });
    const sc = c.scallop; const R = c.dia / 2, RT = (c.top_dia || c.dia * 0.88) / 2, h = c.h || 10;
    const P0 = [R - 0.3, h * 0.35], P1 = [RT + 1.4, h - 1.0]; const dr = P1[0] - P0[0], dz = P1[1] - P0[1]; const len = Math.hypot(dr, dz); const nr = dz / len, nz = -dr / len;
    const sAt = (r) => (P0[0] - r) / (P0[0] - P1[0]);
    const sc0 = sAt(sc.r_mm); const cosA = Math.abs(dr) / len; const halfS = Math.min(0.48, (sc.d_mm / cosA) / 2 / len);
    const s0 = Math.max(0.02, sc0 - halfS), s1 = Math.min(0.98, sc0 + halfS); const dth = (sc.w_mm / 2) / sc.r_mm; const ph = (sc.phase_deg || 0) * Math.PI / 180;
    const cv = document.createElement('canvas'); cv.width = 256; cv.height = 128; const x = cv.getContext('2d');
    const g = x.createRadialGradient(128, 70, 8, 128, 64, 128); g.addColorStop(0, '#0b0b0c'); g.addColorStop(0.55, '#18181a'); g.addColorStop(0.85, '#3c3d41'); g.addColorStop(1, '#5c5d62');
    x.fillStyle = g; x.beginPath(); x.ellipse(128, 64, 126, 62, 0, 0, 7); x.fill();
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    const mat = new THREE.MeshStandardMaterial({ map: tex, transparent: true, alphaTest: 0.5, roughness: 0.42, metalness: 0.1, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
    const NU = 16, NV = 8; const grp = new THREE.Group(); grp.position.set(X(c.x), 0, c.y); panel.add(grp);
    for (let k = 0; k < sc.count; k++) { const a0 = ph + k / sc.count * Math.PI * 2; const pos = [], uv = [], idx = [];
      for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) { const s = s0 + (s1 - s0) * j / NV, th = a0 - dth + 2 * dth * i / NU;
        const rr = P0[0] + dr * s + nr * 0.12, zz = P0[1] + dz * s + nz * 0.12; pos.push(rr * Math.cos(th), zz, rr * Math.sin(th)); uv.push(i / NU, j / NV); }
      for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) { const a = j * (NU + 1) + i, b = a + 1, cc = a + NU + 1, d2 = cc + 1; idx.push(a, cc, b, b, cc, d2); }
      const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(idx); geo.computeVertexNormals();
      grp.add(new THREE.Mesh(geo, mat)); }
    if (c.rim_dots) { const rd = c.rim_dots; const dm = new THREE.MeshStandardMaterial({ color: '#0e0e10', roughness: 0.5 });
      for (const ring of rd.rings) { const s = sAt(ring.r_mm); const rr = P0[0] + dr * s + nr * 0.05, zz = P0[1] + dz * s + nz * 0.05;
        const im = new THREE.InstancedMesh(new THREE.SphereGeometry(rd.dia_mm / 2, 10, 6), dm, ring.count); const m4 = new THREE.Matrix4();
        for (let i = 0; i < ring.count; i++) { const a = ((ring.phase_deg || 0) * Math.PI / 180) + i / ring.count * Math.PI * 2;
          m4.compose(new THREE.Vector3(rr * Math.cos(a), zz, rr * Math.sin(a)), new THREE.Quaternion(), new THREE.Vector3(1, 0.35, 1)); im.setMatrixAt(i, m4); }
        grp.add(im); } }
  }

  // 2. jog centre print on the hub
  for (const c of ctrls) if (c.type === 'jog_wheel' && c.centre_print) {
    const cp = c.centre_print; const y = (c.h || 10) + (c.hub_dia ? 0.8 : 0) + 0.03;
    const g = new THREE.Group(); g.position.set(X(c.x), y, c.y); panel.add(g);
    if (cp.silver_ring) { const s = cp.silver_ring; const m = new THREE.Mesh(new THREE.RingGeometry(s.inner_dia / 2, s.outer_dia / 2, 160),
      new THREE.MeshStandardMaterial({ color: s.color || '#c2c4c7', roughness: 0.35, metalness: 0.45, emissive: s.color || '#c2c4c7', emissiveIntensity: 0.08 }));
      m.rotation.x = -Math.PI / 2; m.position.y = 0.02; g.add(m); }
    if (cp.tick_ring) { const t = cp.tick_ring; const n = t.count || 120; const len = t.r1 - t.r0; const rm = (t.r0 + t.r1) / 2;
      const im = new THREE.InstancedMesh(new THREE.BoxGeometry(len, 0.04, t.tick_w_mm || 0.4),
        new THREE.MeshStandardMaterial({ color: t.color || '#b9babc', roughness: 0.5, emissive: t.color || '#b9babc', emissiveIntensity: 0.15 }), n);
      const m4 = new THREE.Matrix4(); const q = new THREE.Quaternion(); const ax = new THREE.Vector3(0, 1, 0);
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; q.setFromAxisAngle(ax, -a); m4.compose(new THREE.Vector3(rm * Math.cos(a), 0.02, rm * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4); }
      g.add(im); }
  }

  // 3. top print: follow the rounded front edge; finish per block through a roughness / metalness map
  const fe = meas.front_edge; const topM = panel.children.find((o) => o.isMesh && o.material && o.material.map && o.geometry.type === 'ShapeGeometry' && Math.abs(o.position.z - D / 2) < 0.01);
  if (topM) {
    const y0 = fe ? D - fe.rounded_depth_mm : D; const drop = fe ? fe.drop_mm : 0;
    const prof = [[0, 0], [y0, 0], [264.7, -0.25], [266.0, -0.95], [266.55, -1.7], [D - 0.15, -drop]]; // plan y -> drop (body.engine.profile_yz)
    const dz = (y) => { if (y <= y0) return 0; for (let i = 1; i < prof.length; i++) if (y <= prof[i][0]) { const [a, za] = prof[i - 1], [b, zb] = prof[i]; return za + (zb - za) * (y - a) / (b - a); } return -drop; };
    const ys = []; for (let y = 0.1; y < y0; y += 2) ys.push(y); for (let y = y0; y < D - 0.15; y += 0.2) ys.push(y); ys.push(D - 0.15);
    const pos = [], uv = [], idx = []; const xs = [-W / 2 + 0.6, W / 2 - 0.6];
    ys.forEach((y) => xs.forEach((xx) => { pos.push(xx, dz(y) + 0.02, y); uv.push(xx / W + 0.5, 1 - y / D); }));
    for (let j = 0; j < ys.length - 1; j++) { const a = j * 2, b = a + 1, c2 = a + 2, d2 = a + 3; idx.push(a, c2, b, b, c2, d2); }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(idx); geo.computeVertexNormals();
    // per-block finish: G = roughness, B = metalness; brushed hairlines on the deck plates
    const S = 2; const [cv, x] = canvasOf(W, D, S); x.fillStyle = 'rgb(0,150,0)'; x.fillRect(0, 0, W, D);
    for (const m of (d.body.modules || [])) { const [a, b, c2, d2] = m.rect;
      if (/deck/.test(m.id)) { x.fillStyle = 'rgb(0,120,110)'; x.fillRect(a, b, c2 - a, d2 - b); for (let yy = b; yy < d2; yy += 0.5) { const v = 95 + Math.floor(Math.random() * 60); x.fillStyle = `rgb(0,${v},110)`; x.fillRect(a, yy, c2 - a, 0.25); } }
      else { x.fillStyle = 'rgb(0,125,0)'; x.fillRect(a, b, c2 - a, d2 - b); } }
    const rmap = new THREE.CanvasTexture(cv); rmap.anisotropy = 8;
    const mat = topM.material.clone(); mat.roughness = 1; mat.metalness = 1; mat.roughnessMap = rmap; mat.metalnessMap = rmap;
    const m = new THREE.Mesh(geo, mat); m.position.set(0, 0, 0); m.receiveShadow = true; panel.add(m); topM.visible = false;
  }

  // 4. base tray with chamfered ends, and block gaps / seams on the front and rear faces
  const bt = d.body.base_tray;
  if (bt) { const [xa, xb] = bt.x; const [za, zb] = bt.z; const ch = (bt.end_chamfer_mm && bt.end_chamfer_mm.v) || 2.5; const inset = (bt.inset_y_mm && bt.inset_y_mm.v) || 3;
    const sh = new THREE.Shape([new THREE.Vector2(X(xa) + ch, za), new THREE.Vector2(X(xb) - ch, za), new THREE.Vector2(X(xb), zb + 0.3), new THREE.Vector2(X(xa), zb + 0.3)]);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: D - 2 * inset, bevelEnabled: false }); geo.translate(0, 0, -(D - 2 * inset) / 2);
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: '#0d0d0e', roughness: 0.85 })); m.castShadow = true; m.receiveShadow = true; group.add(m); }

  // 5. slide switch: lever at its stop, real lever size, the engine's small window and lever hidden
  for (const c of ctrls) if (c.type === 'switch' && c.lever && c.position_x) {
    for (const o of partsAt(c)) o.traverse((m) => { if (m.isMesh) m.visible = false; });
    const lx = c.position_x[Math.max(0, Math.min(c.position_x.length - 1, (c.position || 1) - 1))]; const L = c.lever;
    const lm = new THREE.MeshStandardMaterial({ color: '#4a4b4f', roughness: 0.55 });
    const b = new THREE.Mesh(new THREE.BoxGeometry(L.w, 1.6, L.d), lm); b.position.set(X(lx), 0.8, c.y); panel.add(b);
    const r = new THREE.Mesh(new THREE.BoxGeometry(L.ridge_mm || 1.0, 1.0, L.d - 1.2), new THREE.MeshStandardMaterial({ color: '#2a2b2e', roughness: 0.5 })); r.position.set(X(lx), 2.0, c.y); panel.add(r);
  }

  // 6. rear and front face prints (z above the desk; x in the unit frame, the rear canvas is mirrored)
  const seams = (d.body.seams || []).filter((s) => typeof s.x === 'number');
  const edgeDrop = fe ? fe.drop_mm : 0;
  for (const side of ['rear', 'front']) {
    const P = (d[side + '_panel'] || {}).prints || [];
    const z0 = 4.45, z1 = side === 'front' ? TOP - edgeDrop - 0.1 : TOP - 0.75;
    const S = 12; const [cv, x] = canvasOf(W, z1 - z0, S); const Zc = (z) => z1 - z; const U = (xx) => (side === 'rear' ? W - xx : xx); const col = legend;
    for (const s of seams) { x.fillStyle = '#050506'; x.fillRect(U(s.x) - (s.width_mm || 0.8) / 2, 0, s.width_mm || 0.8, z1 - z0); }
    for (const p of P) {
      if (p.kind === 'brand_mark') continue;
      const pc = p.color || col;
      if (p.kind === 'printed_text') txt(x, p.text, U(p.x), Zc(p.z), p.size || 1.8, pc);
      else if (p.kind === 'printed_icon') faceIcon(x, p.icon, U(p.x), Zc(p.z), p.size || 3, pc);
      else if (p.kind === 'printed_arc') { x.save(); x.strokeStyle = pc; x.lineWidth = p.line_mm || 0.3; if (p.dotted) x.setLineDash([0.35, 0.9]); x.beginPath(); x.arc(U(p.x), Zc(p.z), p.r, p.from_deg * Math.PI / 180, p.to_deg * Math.PI / 180); x.stroke(); x.restore(); }
      else if (p.kind === 'recess_circle') { x.fillStyle = p.color || '#0d0d0f'; x.beginPath(); x.arc(U(p.x), Zc(p.z), p.r, 0, 7); x.fill(); }
      else if (p.kind === 'printed_ring') { x.save(); x.fillStyle = '#0c0c0d'; x.strokeStyle = pc; x.lineWidth = 0.3; const cx = U(p.x), cy = Zc(p.z); x.beginPath(); x.arc(cx, cy, p.r + 1.4, 0, 7); x.fill(); x.stroke();
        const k = p.r * 0.75; x.lineWidth = 0.5; x.beginPath(); x.moveTo(cx - k, cy); x.lineTo(cx + k, cy); x.moveTo(cx, cy - k); x.lineTo(cx, cy + k); x.stroke(); x.restore(); }
      else if (p.rect_xz && (p.kind === 'printed_frame' || p.kind === 'recess')) { const [a, zb, b, zt] = p.rect_xz; const u0 = Math.min(U(a), U(b)), u1 = Math.max(U(a), U(b));
        rrect(x, u0, Zc(zt), u1, Zc(zb), p.r || 0.8);
        if (p.kind === 'recess') { x.fillStyle = p.color || '#111113'; x.fill(); }
        else { x.strokeStyle = pc; x.lineWidth = p.line_mm || 0.3; x.stroke();
          if (p.header_mm) { x.save(); rrect(x, u0, Zc(zt), u1, Zc(zt) + p.header_mm, Math.min(p.r || 0.8, p.header_mm / 2)); x.fillStyle = pc; x.fill(); x.restore();
            if (p.header_text) txt(x, p.header_text, (u0 + u1) / 2, Zc(zt) + p.header_mm / 2 + 0.05, p.header_mm * 0.78, '#141416'); } } }
    }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(W - 1.4, z1 - z0), decalMat(THREE, cv)); m.material.map.repeat.set((W - 1.4) / W, 1); m.material.map.offset.set(0.7 / W, 0);
    m.position.set(0, (z0 + z1) / 2, side === 'rear' ? -D / 2 - 0.06 : D / 2 + 0.06);
    if (side === 'rear') m.rotation.y = Math.PI; group.add(m);
  }
}

// Workaround for the engine's build shim: it assigns window.__EXTEND__ only after main.js has run (ES imports are
// evaluated before the shim's own body), so main.js never sees the hook. This module is imported first, so register here.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
