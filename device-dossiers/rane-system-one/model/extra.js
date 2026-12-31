// Device-specific shapes for the standalone DJ system with motorised platters (engine extend hook).
// Everything is built from dossier.json fields; nothing is traced from a maker image and no logo is drawn.
//  1. detailed motorised platters (replace the engine's generic platter): chrome base lip, conical strobe band with four
//     rows of dots, slipmat, grooved control disc with a cue stripe, puck, spindle (adapted from the batch 1 platter code, re-measured)
//  2. knob dot scales that sweep 240 / 270 degrees from a given start angle (the engine's dot scale is fixed)
//  3. pressed horizontal grooves on both end plates (body.end_caps / left_panel.grooves)
//  4. the diagonal slot beside each platter (the engine prints are axis-aligned)
//  5. the rear fan grille
//  6. the mixer-plate lip over the front tension tray (top-view outline with 45-degree corners) and the tray opening
//  7. the U-shaped corner bumpers in front of the face (body.end_caps.bumper)
//  8. dark screw heads (deck, mixer plate, rear) with a cross recess
//  9. black glass on the screens, and a portrait screen image of our own (two vertical waveforms)
// 10. a rear fill light so the connector face does not render black
// 11. FX toggles as solid black blocks under an aluminium top (the engine's paddle is a plate on a thin stem)
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const shade = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const lathe = (pts, mat, seg = 160) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg), mat);
  const chrome = std({ color: 0xc9cdd2, roughness: 0.22, metalness: 0.95 });
  const E = dossier.body.engine || {};
  const bodyCol = E.body_color || '#1c1d20';

  // 0. the engine's top plate (body.engine.top_plate_mm) has its top face 0.02 mm under the printed top face, which
  //    z-fights in perspective views. Lower its top by 0.25 mm; its edge still shows.
  const tpm = E.top_plate_mm;
  if (tpm) for (const ch of panel.children) { if (!ch.isMesh || Math.abs(ch.position.y + tpm / 2) > 1e-6) continue; ch.geometry.computeBoundingBox(); const bb = ch.geometry.boundingBox;
    if (Math.abs(bb.max.y - bb.min.y - tpm) < 0.01 && bb.max.x - bb.min.x > W * 0.9) { ch.scale.y = (tpm - 0.25) / tpm; ch.position.y = -tpm / 2 - 0.125; } }
  const ctrls = dossier.top_panel.controls;
  const prints = dossier.top_panel.panels_and_prints || [];

  // ---------- 1. platters ----------
  for (const c of ctrls.filter((q) => q.type === 'jog_wheel' && q.platter)) {
    const P = c.platter; const px = X(c.x), pz = c.y;
    for (const ch of [...panel.children]) if (ch.isGroup && Math.abs(ch.position.x - px) < 0.01 && Math.abs(ch.position.z - pz) < 0.01) panel.remove(ch);
    const o = new THREE.Group(); o.position.set(px, 0, pz); panel.add(o);
    const L = P.lip, B = P.strobe_band, S = P.slipmat, C = P.control_disc, Q = P.puck, SP = P.spindle;
    const R = P.outer_dia / 2;
    o.add(lathe([[0, 0], [R, 0], [R, L.h - 0.8], [R - 0.8, L.h], [L.r0, L.h], [L.r0, L.h + 0.2], [0, L.h + 0.2]], chrome));
    const bandMat = std({ color: B.color, roughness: 0.55, metalness: 0.25 });
    o.add(lathe([[0, B.h0], [B.r_bottom, B.h0], [B.r_top, B.h1], [0, B.h1]], bandMat));
    const ir = new THREE.Mesh(new THREE.RingGeometry(S.dia / 2 + 0.15, B.r_top, 160), chrome); ir.rotation.x = -Math.PI / 2; ir.position.y = B.h1 + 0.05; o.add(ir);
    const slope = Math.atan2(B.h1 - B.h0, B.r_bottom - B.r_top);
    const dotMat = std({ color: B.dot_color, roughness: 0.35, metalness: 0.2, emissive: 0x3a3c3e });
    for (const row of B.rows) {
      const t = (B.r_bottom - row.r) / (B.r_bottom - B.r_top); const hy = B.h0 + t * (B.h1 - B.h0);
      const geo = new THREE.CylinderGeometry(row.dot_dia / 2, row.dot_dia / 2, 0.25, 14);
      const im = new THREE.InstancedMesh(geo, dotMat, row.count); const m4 = new THREE.Matrix4(); const q = new THREE.Quaternion(); const e = new THREE.Euler();
      for (let i = 0; i < row.count; i++) {
        const a = (i + (row.phase || 0)) / row.count * Math.PI * 2;
        e.set(0, -a, 0, 'YXZ'); q.setFromEuler(e); const tilt = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), -slope); // normal leans outward, as the cone does q.multiply(tilt);
        m4.compose(new THREE.Vector3(row.r * Math.cos(a), hy + 0.06, row.r * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4);
      }
      o.add(im);
    }
    const sm = new THREE.Mesh(new THREE.CylinderGeometry(S.dia / 2, S.dia / 2, S.h, 160), std({ color: S.color, roughness: 0.95 })); sm.position.y = B.h1 + S.h / 2; o.add(sm);
    const discY = B.h1 + S.h; const discTop = discY + C.thickness;
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(C.dia / 2, C.dia / 2, C.thickness, 160), new THREE.MeshPhysicalMaterial({ color: C.color, roughness: 0.4, specularIntensity: 0.3 }));
    disc.position.y = discY + C.thickness / 2; o.add(disc);
    const gMat = std({ color: 0x2a2b2f, roughness: 0.55 }); const n = 40;
    for (let i = 0; i < n; i++) { const rr = C.groove_r0 + (C.groove_r1 - C.groove_r0) * (i + 0.5) / n; const g = new THREE.Mesh(new THREE.RingGeometry(rr, rr + 0.3, 160), gMat); g.rotation.x = -Math.PI / 2; g.position.y = discTop + 0.02; o.add(g); }
    const st = C.cue_stripe; const sl = st.r1 - st.r0; const stripe = new THREE.Mesh(new THREE.PlaneGeometry(sl, st.w), std({ color: st.color, roughness: 0.6 }));
    stripe.rotation.x = -Math.PI / 2; stripe.rotation.z = -st.angle_deg * Math.PI / 180;
    stripe.position.set(Math.cos(st.angle_deg * Math.PI / 180) * (st.r0 + sl / 2), discTop + 0.04, Math.sin(st.angle_deg * Math.PI / 180) * (st.r0 + sl / 2)); o.add(stripe);
    // two-tier puck, then the chrome spindle
    const pm = std({ color: Q.color, roughness: 0.45, metalness: 0.2 }); const r0 = Q.dia / 2, r1 = Q.top_dia / 2;
    const puck = lathe([[0, 0], [r0, 0], [r0, Q.h * 0.45], [r1 + 0.4, Q.h * 0.5], [r1, Q.h * 0.55], [r1, Q.h - 0.5], [r1 - 0.5, Q.h], [0, Q.h]], pm, 64); puck.position.y = discTop; o.add(puck);
    const top = SP.top_above_panel; const spH = top - discTop - Q.h;
    const sp = lathe([[0, 0], [SP.dia / 2, 0], [SP.dia / 2, spH - 2.4], [SP.dia / 2 - 0.6, spH - 0.8], [1.2, spH], [0, spH]], chrome, 32); sp.position.y = discTop + Q.h; o.add(sp);
    shade(o);
  }

  // ---------- 2. knob dot scales ----------
  const dots = new Map();
  for (const c of ctrls.filter((q) => q.scale_print)) {
    const s = c.scale_print; const col = s.color || '#e8e9eb'; if (!dots.has(col)) dots.set(col, []);
    const step = (s.to_deg - s.from_deg) / (s.dots - 1);
    for (let i = 0; i < s.dots; i++) { const a = s.from_deg + i * step; if ((s.skip_deg || []).some((k) => Math.abs(((a % 360) + 360) % 360 - k) < 0.5)) continue;
      const r = a * Math.PI / 180; dots.get(col).push([X(c.x + s.r * Math.cos(r)), c.y + s.r * Math.sin(r), (s.dot_dia || 0.9) / 2]); }
  }
  for (const [col, list] of dots) {
    const im = new THREE.InstancedMesh(new THREE.CircleGeometry(1, 16).rotateX(-Math.PI / 2), std({ color: col, roughness: 0.8 }), list.length); const m4 = new THREE.Matrix4();
    list.forEach(([x, z, r], i) => { m4.makeScale(r, 1, r); m4.setPosition(x, 0.05, z); im.setMatrixAt(i, m4); }); panel.add(im);
  }

  // ---------- 3. end-plate grooves (pressed, so drawn dark and flush) ----------
  const G = (dossier.left_panel || {}).grooves;
  if (G) { const gm = std({ color: 0x08080a, roughness: 0.8 }); const hl = std({ color: 0x3a3b40, roughness: 0.5, metalness: 0.2 });
    for (const s of [-1, 1]) for (const [y0, y1] of G.y_ranges) for (const z of G.z) {
      const len = y1 - y0 - G.width_mm; const cap = new THREE.Mesh(new THREE.CapsuleGeometry(G.width_mm / 2, len, 4, 10), gm); cap.rotation.x = Math.PI / 2; cap.scale.set(0.35, 1, 1);
      cap.position.set(s * (W / 2 + 0.02), z, (y0 + y1) / 2 - D / 2); group.add(cap);
      const lip = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.35, len), hl); lip.position.set(s * (W / 2 + 0.12), z - G.width_mm / 2 - 0.2, (y0 + y1) / 2 - D / 2); group.add(lip); } }

  // ---------- 4. diagonal slot beside each platter ----------
  for (const p of prints.filter((q) => q.id && q.id.endsWith('marker_diag'))) {
    const cx = (p.rect[0] + p.rect[2]) / 2, cy = (p.rect[1] + p.rect[3]) / 2; const sh = new THREE.Shape(); const L = 8.6, r = 1.5;
    sh.absarc(-L / 2 + r, 0, r, Math.PI / 2, Math.PI * 1.5); sh.absarc(L / 2 - r, 0, r, -Math.PI / 2, Math.PI / 2);
    const m = new THREE.Mesh(new THREE.ShapeGeometry(sh, 12), std({ color: 0x0b0b0c, roughness: 0.7 })); m.rotation.x = -Math.PI / 2; m.rotation.z = Math.PI / 4;
    m.position.set(X(cx), 0.06, cy); panel.add(m);
  }

  // ---------- 5. rear fan grille ----------
  const fan = (dossier.rear_panel.controls || []).find((c) => c.style === 'fan_grille');
  if (fan) { const g = new THREE.Group(); const R = fan.dia / 2; const gm = std({ color: 0x2c2d31, roughness: 0.5, metalness: 0.3 });
    g.add(new THREE.Mesh(new THREE.CircleGeometry(R + 0.6, 64), std({ color: 0x050506, roughness: 0.9 })));
    for (const rr of [R - 0.8, R * 0.8, R * 0.6, R * 0.4]) { const ring = new THREE.Mesh(new THREE.RingGeometry(rr - 0.8, rr + 0.8, 64), gm); ring.position.z = 0.01; g.add(ring); }
    for (let i = 0; i < 4; i++) { const sp = new THREE.Mesh(new THREE.PlaneGeometry(fan.dia - 2, 1.2), gm); sp.rotation.z = i * Math.PI / 4 + Math.PI / 8; sp.position.z = 0.012; g.add(sp); }
    const hub = new THREE.Mesh(new THREE.CircleGeometry(R * 0.22, 32), gm); hub.position.z = 0.015; g.add(hub);
    for (const [dx, dz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const s = new THREE.Mesh(new THREE.CircleGeometry(2.0, 20), std({ color: 0x18181a, roughness: 0.4, metalness: 0.6 })); s.position.set(dx * fan.screw_pitch_mm / 2, dz * fan.screw_pitch_mm / 2, 0.02); g.add(s); }
    g.rotation.y = Math.PI; g.position.set(W / 2 - fan.x_rear_view, fan.z, -D / 2 - 0.7); group.add(g); }

  // ---------- 6. mixer-plate lip over the front tension tray ----------
  const mp = (dossier.body.modules || []).find((m) => m.id === 'mixer_plate'); const tray = (dossier.front_panel.prints || []).find((p) => p.id === 'front.tension_tray');
  if (mp && tray) {
    const y0 = D - 0.4, y1 = mp.rect[3]; const xa = 291.8, xb = 299.0, xc = 437.0, xd = 444.8; // drawing p.11 outline
    const zBot = 66.7, [tx0, tz0, tx1, tz1] = tray.rect_xz; const zLipBot = tz1 - 1.6;
    const plateMat = std({ color: '#36363b', roughness: 0.75, metalness: 0.1 }); const boxMat = std({ color: '#141416', roughness: 0.6, metalness: 0.1 });
    const poly = (xs0, xs1) => { // the outline clipped to x in [xs0, xs1], as a THREE.Shape in (x, -y) so that rotateX(-90deg) lands on +z = toward the DJ
      const pts = [[xa, y0], [xb, y1], [xc, y1], [xd, y0]]; const out = [];
      const clip = (x0) => Math.max(xs0, Math.min(xs1, x0));
      const yAt = (x) => x < xb ? y0 + (y1 - y0) * (x - xa) / (xb - xa) : x > xc ? y1 - (y1 - y0) * (x - xc) / (xd - xc) : y1;
      const xl = clip(xa), xr = clip(xd); out.push([xl, y0]); for (const [x, y] of pts) if (x > xl && x < xr) out.push([x, y]);
      out.splice(1, 0, [xl, yAt(xl)]); out.push([xr, yAt(xr)]); out.push([xr, y0]);
      const pp = out.filter((q, i) => i === 0 || Math.abs(q[0] - out[i - 1][0]) > 1e-6 || Math.abs(q[1] - out[i - 1][1]) > 1e-6);
      const sh = new THREE.Shape(); pp.forEach(([x, y], i) => (i ? sh.lineTo(X(x), -(y - D / 2)) : sh.moveTo(X(x), -(y - D / 2)))); sh.closePath(); return sh; };
    const slab = (sh, z0, z1, mat) => { const geo = new THREE.ExtrudeGeometry(sh, { depth: z1 - z0, bevelEnabled: false }); geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, mat); m.position.y = z0; group.add(shade(m)); return m; };
    slab(poly(0, W), TOP - 2.5, TOP - 0.05, plateMat);           // the plate lip itself
    slab(poly(0, W), zLipBot, TOP - 2.5, boxMat);                 // the box face above the tray opening
    slab(poly(0, W), zBot, tz0, boxMat);                          // below the opening
    slab(poly(0, tx0), tz0, zLipBot, boxMat); slab(poly(tx1, W), tz0, zLipBot, boxMat); // sides of the opening
  }

  // ---------- 7. U-shaped corner bumpers ----------
  const bp = ((dossier.body.end_caps || {}).bumper);
  if (bp) { const bm = std({ color: bodyCol, roughness: 0.55, metalness: 0.15 }); const [bz0, bz1] = bp.z;
    for (const s of [-1, 1]) {
      const pts = [[1.5, D - 1], [1.6, 392.0], [2.6, 394.6], [5.0, 396.1], [9.0, 396.1], [10.9, 395.1], [11.8, 393.4], [19.5, D - 1]];
      const sh = new THREE.Shape(); pts.forEach(([x, y], i) => { const xx = s < 0 ? X(x) : X(W - x); const yy = -(y - D / 2); i ? sh.lineTo(xx, yy) : sh.moveTo(xx, yy); }); sh.closePath();
      const geo = new THREE.ExtrudeGeometry(sh, { depth: bz1 - bz0 - 1.6, bevelEnabled: true, bevelThickness: 0.8, bevelSize: 0.6, bevelSegments: 3, curveSegments: 8 }); geo.rotateX(-Math.PI / 2);
      const m = new THREE.Mesh(geo, bm); m.position.y = bz0 + 0.8; group.add(shade(m)); } }

  // ---------- 8. dark screw heads with a cross recess ----------
  const scrMat = std({ color: 0x1a1a1d, roughness: 0.4, metalness: 0.7 }); const slotMat = std({ color: 0x050505, roughness: 0.9 });
  const screw = (dia) => { const g = new THREE.Group(); g.add(lathe([[0, 0], [dia / 2, 0], [dia / 2, 0.3], [dia / 2 - 0.5, 0.7], [0, 0.8]], scrMat, 28));
    for (const r of [0, Math.PI / 2]) { const sl = new THREE.Mesh(new THREE.BoxGeometry(dia * 0.5, 0.12, dia * 0.11), slotMat); sl.rotation.y = r; sl.position.y = 0.78; g.add(sl); } return g; };
  for (const p of prints) for (const q of (p.screw_positions || [])) { const s = screw(p.screw_dia || 6.4); s.position.set(X(q[0]), 0.0, q[1]); panel.add(s); }
  for (const p of (dossier.rear_panel.prints || [])) for (const q of (p.screw_positions_rear_view || [])) { const s = screw(4.2); s.rotation.x = -Math.PI / 2; s.position.set(W / 2 - q[0], q[1], -D / 2 - 0.05); group.add(s); }

  // ---------- 9. screens: black glass, and our own portrait screen image ----------
  const glass = std({ color: 0x050506, roughness: 0.25, metalness: 0, envMapIntensity: 0.1 });
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (c) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  function screenTex(wmm, dmm) { // two decks side by side: header with tempo, then two vertical scrolling waveforms; made up, not copied
    const S = 10, c = canvas(Math.round(wmm * S), Math.round(dmm * S)); const x = c.getContext('2d'); x.scale(S, S);
    x.fillStyle = '#06080c'; x.fillRect(0, 0, wmm, dmm);
    const txt = (t, cx, cy, size, col, align = 'center') => { x.fillStyle = col; x.font = `700 ${size}px "Helvetica Neue", Arial, sans-serif`; x.textAlign = align; x.textBaseline = 'middle'; x.fillText(t, cx, cy); };
    for (const [i, acc] of [[0, '#2fd17a'], [1, '#2fd17a']]) { const x0 = 1.5 + i * wmm / 2; x.fillStyle = '#141a24'; x.fillRect(x0, 2, wmm / 2 - 3, 18);
      txt(i ? '-4:16' : '-0:37', x0 + 2, 9, 3.2, '#e8ecf2', 'left'); txt('100.0', x0 + wmm / 4 - 1.5, 9, 4.6, acc); txt(i ? '9A' : '8A', x0 + wmm / 2 - 5, 9, 3.0, '#c58cff', 'right');
      x.fillStyle = '#2b3442'; x.fillRect(x0 + 1, 15, wmm / 2 - 5, 0.4); }
    const wave = (cx, w, y0, y1, seed) => { let v = seed; const cols = ['#ff6a3d', '#ffb340', '#4fd6ff', '#9b7bff', '#6dff8f', '#ff5fa8'];
      for (let y = y0; y < y1; y += 0.7) { v = (v * 9301 + 49297) % 233280; const a = 0.2 + 0.8 * (v / 233280) * (0.55 + 0.45 * Math.sin(y * 0.21 + seed));
        x.fillStyle = cols[Math.floor((v / 233280) * cols.length)]; x.fillRect(cx - w * a / 2, y, w * a, 0.55); } };
    wave(wmm * 0.3, wmm * 0.34, 24, dmm - 20, 17); wave(wmm * 0.7, wmm * 0.34, 24, dmm - 20, 59);
    x.fillStyle = '#e8ecf2'; x.fillRect(4, (dmm + 4) / 2, wmm - 8, 0.35);
    x.fillStyle = '#10151d'; x.fillRect(1.5, dmm - 17, wmm - 3, 15); txt('ECHO', 4, dmm - 12, 2.6, '#c8d0dc', 'left'); txt('3/4', wmm - 4, dmm - 6, 2.6, '#c8d0dc', 'right');
    x.fillStyle = '#2fd17a'; x.fillRect(16, dmm - 13, 22, 0.8); x.fillStyle = '#5a6576'; x.fillRect(48, dmm - 6.5, 30, 0.8);
    return tex(c);
  }
  for (const c of ctrls.filter((q) => q.type === 'display'))
    for (const o of panel.children) if (Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01) {
      o.traverse((m) => { if (m.isMesh && m.material && m.material.isMeshPhysicalMaterial) m.material = glass; });
      if (c.style === 'lcd' && c.screen) o.traverse((m) => { if (m.isMesh && m.material && m.material.isMeshBasicMaterial && m.geometry.type === 'PlaneGeometry') { m.material.map = screenTex(c.screen.w, c.screen.d); m.material.needsUpdate = true; } });
    }

  // ---------- 11. FX toggles: a solid black block under the paddle top ----------
  const blk = std({ color: 0x111113, roughness: 0.45, metalness: 0.3 });
  for (const c of ctrls.filter((q) => q.type === 'paddle_lever'))
    for (const o of panel.children) if (Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01) {
      const w = c.w || 20, d = c.d || 7, h = c.h || 14; const b = new THREE.Mesh(new THREE.BoxGeometry(w * 0.95, h - 3.5, d * 0.9), blk);
      b.position.y = (h - 3.5) / 2; b.castShadow = true; b.receiveShadow = true; o.add(b); break; }

  // ---------- 10. rear fill light ----------
  const rl = new THREE.DirectionalLight(0xffffff, 1.6); rl.position.set(0, 1200, -5200); group.add(rl);
}

// build.mjs assigns window.__EXTEND__ in its entry shim after the imports have run (ES imports are hoisted), and the
// viewer reads it synchronously at start-up, so the hook would never be called. Register it here, at import time.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
