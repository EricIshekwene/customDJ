// Device-specific shapes for the motorised 12-inch turntable controller (engine extend hook).
// Everything is built from dossier fields; nothing is traced from a maker image and no logo is drawn.
//  1. detailed 12-inch platter (replaces the engine's generic platter): chrome base lip, conical strobe band with four
//     rows of dots (186 / 180 / 174 / 168 per turn), inner deck, slipmat, grooved control disc with a cue stripe,
//     quick-release puck with its side button, chrome spindle (adapted from rane-one-mkii/model/extra.js)
//  2. motor dial: chrome strobe-light housing with a lamp window facing the platter, knurled black knob, printed top
//  3. horizontal pitch fader: chrome twin-lobe cap (engine fader cap replaced)
//  4. raised black bezels round the touch strip and the pitch fader (panels_and_prints kind raised_frame)
//  5. touch strip: eight coloured LED bars and the grey section dividers (engine strip replaced)
//  6. takeover LEDs: outline triangles (engine LED dots replaced)
//  7. ten dark cross-head screws on the top plate (panels_and_prints screw_positions)
//  8. feet: glossy upper cylinder, thin chrome line, knurled lower ring (engine feet replaced)
//  9. the bottom I/O recess, drawn as an outline on the underside only
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const lathe = (pts, mat, seg = 160) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const chrome = std({ color: 0xc9cdd2, roughness: 0.2, metalness: 0.95 });
  const ctrls = dossier.top_panel.controls; const prints = dossier.top_panel.panels_and_prints;
  const removeAt = (x, z) => { for (const ch of [...panel.children]) if (ch.isGroup && Math.abs(ch.position.x - x) < 0.01 && Math.abs(ch.position.z - z) < 0.01) panel.remove(ch); };
  const shade = (o) => o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  const rrShape = (w, d, r, cx = 0, cy = 0) => { const s = new THREE.Shape(); const x0 = cx - w / 2, y0 = cy - d / 2, x1 = cx + w / 2, y1 = cy + d / 2; r = Math.min(r, w / 2 - 0.01, d / 2 - 0.01);
    s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
    s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, Math.PI * 1.5); return s; };
  const flat = (geo, mat, x, y, z) => { geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); return m; };

  // 0. the engine's top plate (body.engine.top_plate_mm) has its top face 0.02 mm under the printed top: lower it 0.25 mm (z-fighting)
  const tpm = (dossier.body.engine || {}).top_plate_mm;
  if (tpm) for (const ch of panel.children) { if (!ch.isMesh || Math.abs(ch.position.y + tpm / 2) > 1e-6) continue; ch.geometry.computeBoundingBox(); const bb = ch.geometry.boundingBox;
    if (Math.abs(bb.max.y - bb.min.y - tpm) < 0.01 && bb.max.x - bb.min.x > W * 0.9) { ch.scale.y = (tpm - 0.25) / tpm; ch.position.y = -tpm / 2 - 0.125; } }

  // ---------- 1. platter ----------
  for (const c of ctrls.filter((q) => q.type === 'jog_wheel' && q.platter)) {
    const P = c.platter; const px = X(c.x), pz = c.y; removeAt(px, pz);
    const o = new THREE.Group(); o.position.set(px, 0, pz); panel.add(o);
    const L = P.lip, B = P.strobe_band, S = P.slipmat, C = P.control_disc, Q = P.puck, SP = P.spindle; const R = P.outer_dia / 2; const deck = P.deck_h ?? B.h1;
    o.add(lathe([[0, 0], [R, 0], [R, L.h - 0.6], [R - 0.6, L.h], [L.r0, L.h], [L.r0, L.h + 0.1], [0, L.h + 0.1]], chrome));
    const bandMat = std({ color: B.color, roughness: 0.55, metalness: 0.25 });
    o.add(lathe([[0, B.h0], [B.r_bottom, B.h0], [B.r_top, B.h1], [B.r_top - 0.9, B.h1], [B.r_top - 1.2, deck], [0, deck]], bandMat));
    const ir = new THREE.Mesh(new THREE.RingGeometry(B.r_top - 0.9, B.r_top + 0.25, 180), chrome); ir.rotation.x = -Math.PI / 2; ir.position.y = B.h1 + 0.04; o.add(ir);
    const slope = Math.atan2(B.h1 - B.h0, B.r_bottom - B.r_top);
    const dotMat = std({ color: B.dot_color, roughness: 0.28, metalness: 0.55, emissive: 0x26282a });
    for (const row of B.rows) {
      const t = (B.r_bottom - row.r) / (B.r_bottom - B.r_top); const hy = B.h0 + t * (B.h1 - B.h0);
      const geo = new THREE.CylinderGeometry(row.dot_dia / 2, row.dot_dia / 2, 0.25, 14);
      const im = new THREE.InstancedMesh(geo, dotMat, row.count); const m4 = new THREE.Matrix4(); const q = new THREE.Quaternion(); const e = new THREE.Euler();
      const tilt = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), -slope); // lie on the cone: normal tilted outward
      for (let i = 0; i < row.count; i++) {
        const a = (i + (row.phase || 0)) / row.count * Math.PI * 2;
        e.set(0, -a, 0, 'YXZ'); q.setFromEuler(e); q.multiply(tilt);
        m4.compose(new THREE.Vector3(row.r * Math.cos(a), hy + 0.06, row.r * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4);
      }
      o.add(im);
    }
    const sm = new THREE.Mesh(new THREE.CylinderGeometry(S.dia / 2, S.dia / 2, S.h, 180), std({ color: S.color, roughness: 0.95 })); sm.position.y = deck + S.h / 2; o.add(sm);
    const discY = deck + S.h; const discTop = discY + C.thickness;
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(C.dia / 2, C.dia / 2, C.thickness, 180), std({ color: C.color, roughness: 0.5, metalness: 0.0, envMapIntensity: 0.12 }));
    disc.position.y = discY + C.thickness / 2; o.add(disc);
    const gMat = std({ color: 0x24262a, roughness: 0.5 }); const n = Math.round((C.groove_r1 - C.groove_r0) / (C.groove_pitch || 2.8)) + 1;
    for (let i = 0; i < n; i++) { const rr = C.groove_r0 + (C.groove_r1 - C.groove_r0) * i / (n - 1); const g = new THREE.Mesh(new THREE.RingGeometry(rr, rr + 0.3, 180), gMat); g.rotation.x = -Math.PI / 2; g.position.y = discTop + 0.02; o.add(g); }
    const st = C.cue_stripe; const sl = st.r1 - st.r0 - st.w / 2; const smat = std({ color: st.color, roughness: 0.6 }); const sa = st.angle_deg * Math.PI / 180;
    const stripe = new THREE.Mesh(new THREE.PlaneGeometry(sl, st.w), smat); stripe.rotation.x = -Math.PI / 2; stripe.rotation.z = -sa;
    const mid = st.r0 + st.w / 2 + sl / 2; stripe.position.set(Math.cos(sa) * mid, discTop + 0.04, Math.sin(sa) * mid); o.add(stripe);
    const capEnd = new THREE.Mesh(new THREE.CircleGeometry(st.w / 2, 24), smat); capEnd.rotation.x = -Math.PI / 2; capEnd.position.set(Math.cos(sa) * (st.r0 + st.w / 2), discTop + 0.04, Math.sin(sa) * (st.r0 + st.w / 2)); o.add(capEnd);
    const pm = std({ color: Q.color, roughness: 0.45, metalness: 0.2 }); const r0 = Q.dia / 2, r1 = Q.top_dia / 2;
    const puck = lathe([[0, 0], [r0, 0], [r0, Q.h - 1.4], [r0 - 0.5, Q.h - 0.5], [r1 + 0.7, Q.h], [0, Q.h]], pm, 72); puck.position.y = discTop; o.add(puck);
    const ba = Q.button.angle_deg * Math.PI / 180; const btn = new THREE.Mesh(new THREE.BoxGeometry(1.6, 2.2, Q.button.w), std({ color: 0x2c2f33, roughness: 0.5 }));
    btn.position.set(Math.cos(ba) * (r0 + 0.3), discTop + Q.h * 0.45, Math.sin(ba) * (r0 + 0.3)); btn.rotation.y = -ba; o.add(btn);
    const spH = SP.top_above_panel - discTop - Q.h;
    const sp = lathe([[0, 0], [SP.dia / 2, 0], [SP.dia / 2, spH - 1.4], [SP.dia / 2 - 0.9, spH - 0.2], [0.9, spH], [0, spH]], chrome, 40); sp.position.y = discTop + Q.h; o.add(sp);
    shade(o);
  }

  // ---------- 1b. OLED housing: black gloss block under the engine's screen ----------
  for (const c of ctrls.filter((q) => q.type === 'display' && q.housing)) {
    const H = c.housing; const hx = X(c.x), hz = c.y; const blk = std({ color: H.color || '#0a0a0b', roughness: 0.25, metalness: 0.1, envMapIntensity: 0.3 });
    for (const ch of panel.children) if (ch.isGroup && Math.abs(ch.position.x - hx) < 0.01 && Math.abs(ch.position.z - hz) < 0.01) {
      ch.position.y = c.h; ch.traverse((m) => { if (m.isMesh && m.material === K.M.lens) m.material = blk; }); }
    const geo = new THREE.ExtrudeGeometry(rrShape(H.w, H.d, 1.2), { depth: c.h - 0.2, bevelEnabled: true, bevelThickness: 0.2, bevelSize: 0.2, bevelSegments: 2 });
    geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, blk); m.position.set(hx, 0, hz); shade(m); panel.add(m);
  }

  // ---------- 2. motor dial with strobe light ----------
  for (const c of ctrls.filter((q) => q.style === 'knob_motor_strobe')) {
    removeAt(X(c.x), c.y); const o = new THREE.Group(); o.position.set(X(c.x), 0, c.y); panel.add(o);
    const LC = c.light_cap, KN = c.knob; const rc = LC.dia / 2;
    o.add(lathe([[0, 0], [rc, 0], [rc, LC.h - 0.6], [rc - 0.6, LC.h], [0, LC.h]], chrome, 72));
    const wdw = LC.window; const a = wdw.facing_deg * Math.PI / 180; const win = new THREE.Group();
    win.add(new THREE.Mesh(new THREE.BoxGeometry(wdw.w, wdw.h, 3.2), std({ color: 0x0b0b0c, roughness: 0.35, metalness: 0.2 })));
    const lamp = new THREE.Mesh(new THREE.PlaneGeometry(wdw.w - 2.4, wdw.h - 3.0), std({ color: 0x2a0c0c, emissive: 0x3a0806, roughness: 0.4 })); lamp.position.z = 1.62; win.add(lamp);
    win.position.set(Math.cos(a) * (rc - 1.3), wdw.z0 + wdw.h / 2, Math.sin(a) * (rc - 1.3)); win.rotation.y = Math.PI / 2 - a; o.add(win);
    const kr = KN.dia / 2, kt = KN.top_dia / 2; const km = std({ color: KN.color, roughness: 0.4, metalness: 0.3 });
    const kn = lathe([[0, 0], [kr, 0], [kr, KN.h - 0.7], [kr - 0.7, KN.h], [0, KN.h]], km, 72); kn.position.y = KN.z0; o.add(kn);
    const nr = 96; const rib = new THREE.InstancedMesh(new THREE.BoxGeometry(0.55, KN.h - 1.2, 0.5), km, nr); const m4 = new THREE.Matrix4();
    for (let i = 0; i < nr; i++) { const t = i / nr * Math.PI * 2; m4.makeRotationY(-t); m4.setPosition(Math.cos(t) * (kr + 0.12), KN.z0 + (KN.h - 1.2) / 2 + 0.2, Math.sin(t) * (kr + 0.12)); rib.setMatrixAt(i, m4); } o.add(rib);
    if (typeof document !== 'undefined') { // printed top: OFF at 10 o'clock, ON at 2 o'clock, MOTOR at 6 (our own drawing)
      const cv = document.createElement('canvas'); cv.width = cv.height = 512; const x = cv.getContext('2d'); x.fillStyle = '#141416'; x.fillRect(0, 0, 512, 512);
      x.fillStyle = '#e2e4e6'; x.font = '600 44px Arial, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle';
      for (const [txt, deg, rot] of [['• OFF', 200, -80], ['ON •', -20, 80], ['MOTOR', 90, 0]]) { const r = 186; const t = deg * Math.PI / 180;
        x.save(); x.translate(256 + r * Math.cos(t), 256 + r * Math.sin(t)); x.rotate(rot * Math.PI / 180); x.fillText(txt, 0, 0); x.restore(); }
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
      const top = new THREE.Mesh(new THREE.CircleGeometry(kt, 64), std({ map: tex, roughness: 0.4 })); top.rotation.x = -Math.PI / 2; top.position.y = KN.z0 + KN.h + 0.02; o.add(top);
    }
    shade(o);
  }

  // ---------- 3. pitch fader cap ----------
  for (const c of ctrls.filter((q) => q.type === 'pitch_fader')) {
    removeAt(X(c.x), c.y); const o = new THREE.Group(); o.position.set(X(c.x), 0, c.y); panel.add(o);
    const cp = c.cap; const h = cp.h; const L = cp.d; const lobe = 3.2; const lx = cp.w / 2 - lobe;
    const stem = new THREE.Mesh(new THREE.BoxGeometry(2.0, 3.6, 6.0), K.M.black || std({ color: 0x050505 })); stem.position.y = 1.8; o.add(stem);
    const base = new THREE.Mesh(new THREE.BoxGeometry(cp.w - 0.4, h - 3.0 - lobe, L), chrome); base.position.y = 3.0 + (h - 3.0 - lobe) / 2; o.add(base);
    for (const s of [-1, 1]) { const cyl = new THREE.Mesh(new THREE.CylinderGeometry(lobe, lobe, L, 32), chrome); cyl.rotation.x = Math.PI / 2; cyl.position.set(s * lx, h - lobe, 0); o.add(cyl); }
    const mid = new THREE.Mesh(new THREE.BoxGeometry(2 * lx - 2 * lobe + 1.0, 1.6, L - 0.2), std({ color: 0x8c9096, roughness: 0.3, metalness: 0.9 })); mid.position.y = h - lobe - 0.2; o.add(mid);
    const fin = new THREE.Mesh(new THREE.BoxGeometry(0.9, 2.6, L - 0.4), chrome); fin.position.y = h - lobe + 0.6; o.add(fin);
    shade(o);
  }

  // ---------- 4. raised bezels ----------
  for (const p of prints.filter((q) => q.kind === 'raised_frame')) {
    const [x0, y0, x1, y1] = p.rect; const [i0, j0, i1, j1] = p.inner; const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
    const sh = rrShape(x1 - x0, y1 - y0, p.r); sh.holes.push(rrShape(i1 - i0, j1 - j0, Math.max(0.8, p.r - 1.9), (i0 + i1) / 2 - cx, -((j0 + j1) / 2 - cy)));
    const geo = new THREE.ExtrudeGeometry(sh, { depth: p.h - 0.3, bevelEnabled: true, bevelThickness: 0.3, bevelSize: 0.3, bevelSegments: 2, curveSegments: 10 });
    geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, std({ color: p.color, roughness: 0.45, metalness: 0.2 })); m.position.set(X(cx), 0, cy); shade(m); panel.add(m);
  }

  // ---------- 5. touch strip LEDs and dividers ----------
  for (const c of ctrls.filter((q) => q.type === 'touch_strip')) {
    removeAt(X(c.x), c.y); const Ld = c.leds, T = c.ticks;
    Ld.colors.forEach((col, i) => { const m = new THREE.Mesh(new THREE.BoxGeometry(Ld.w, 0.25, Ld.d), K.lit(col, 1.25)); m.position.set(X(Ld.x0 + i * Ld.pitch), 0.13, Ld.y); panel.add(m); });
    const tm = std({ color: T.color, roughness: 0.5 }); const om = std({ color: 0x18191b, roughness: 0.6 });
    for (let i = 0; i < T.count; i++) for (const y of T.rows_y) {
      const xx = X(T.x0 + i * T.pitch);
      panel.add(flat(new THREE.ShapeGeometry(rrShape(T.outer.w, T.outer.d, T.outer.w / 2), 8), om, xx, 0.05, y));
      panel.add(flat(new THREE.ShapeGeometry(rrShape(T.w, T.d, T.w / 2), 8), tm, xx, 0.09, y));
    }
  }

  // ---------- 6. takeover arrows ----------
  for (const c of ctrls.filter((q) => q.style === 'led_triangle_outline')) {
    removeAt(X(c.x), c.y); const s = c.arrow === 'left' ? -1 : 1; const hw = c.w / 2, hd = c.d / 2;
    const tri = (k) => { const sh = new THREE.Shape(); sh.moveTo(s * hw * k, 0); sh.lineTo(-s * hw * k, -hd * k); sh.lineTo(-s * hw * k, hd * k); sh.closePath(); return sh; };
    const outer = tri(1); const inner = tri(0.66); outer.holes.push(new THREE.Path(inner.getPoints().reverse()));
    panel.add(flat(new THREE.ShapeGeometry(outer), std({ color: 0xc4c7cb, roughness: 0.5 }), X(c.x) - s * hw * 0.17, 0.06, c.y));
    panel.add(flat(new THREE.ShapeGeometry(tri(0.66)), std({ color: 0x1f2124, roughness: 0.5 }), X(c.x) - s * hw * 0.17, 0.05, c.y));
  }

  // ---------- 7. top plate screws ----------
  for (const p of prints.filter((q) => q.screw_positions)) {
    const head = std({ color: 0x1c1c1e, roughness: 0.4, metalness: 0.6 }); const slot = std({ color: 0x050506, roughness: 0.8 }); const ring = std({ color: 0x0e0e0f, roughness: 0.7 });
    for (const [sx, sy] of p.screw_positions) {
      panel.add(flat(new THREE.RingGeometry(p.head_dia / 2, p.ring_dia / 2, 32), ring, X(sx), 0.04, sy));
      const hd = new THREE.Mesh(new THREE.SphereGeometry(p.head_dia / 2, 24, 8, 0, Math.PI * 2, 0, Math.PI / 2), head); hd.scale.y = 0.22; hd.position.set(X(sx), 0, sy); panel.add(hd);
      for (const r of [0, Math.PI / 2]) { const b = new THREE.Mesh(new THREE.BoxGeometry(p.head_dia * 0.62, 0.3, 0.7), slot); b.rotation.y = r; b.position.set(X(sx), 0.5, sy); panel.add(b); }
    }
  }

  // ---------- 8. feet ----------
  const F = dossier.body.feet; const fdia = F.diameter_mm.v ?? F.diameter_mm; const fh = F.height_mm.v ?? F.height_mm;
  for (const f of F.centres_mm) for (const ch of [...group.children]) if (ch.isMesh && ch.geometry.type === 'CylinderGeometry' && Math.abs(ch.position.x - X(f.x)) < 0.01 && Math.abs(ch.position.z - Z(f.y)) < 0.01) group.remove(ch);
  const gloss = std({ color: 0x0b0b0c, roughness: 0.18, metalness: 0.3 }); const knurl = std({ color: 0x131315, roughness: 0.75, metalness: 0.4 });
  for (const f of F.centres_mm) {
    const o = new THREE.Group(); o.position.set(X(f.x), 0, Z(f.y)); const R = fdia / 2; const split = fh * 0.46;
    o.add(lathe([[0, 0], [R - 0.6, 0], [R, 0.6], [R, split], [0, split]], knurl, 96));
    const nr = 160; const rb = new THREE.InstancedMesh(new THREE.BoxGeometry(0.5, split - 1.0, 0.55), knurl, nr); const m4 = new THREE.Matrix4();
    for (let i = 0; i < nr; i++) { const t = i / nr * Math.PI * 2; m4.makeRotationY(-t); m4.setPosition(Math.cos(t) * (R + 0.1), split / 2 + 0.3, Math.sin(t) * (R + 0.1)); rb.setMatrixAt(i, m4); } o.add(rb);
    o.add(lathe([[0, split], [R - 0.1, split], [R - 0.1, split + 0.6], [0, split + 0.6]], chrome, 96));
    o.add(lathe([[0, split + 0.6], [R * 0.975, split + 0.6], [R * 0.975, fh + 0.3], [0, fh + 0.3]], gloss, 96));
    shade(o); group.add(o);
  }

  // ---------- 9. underside I/O recess (outline only) ----------
  const U = (dossier.body.underside || {}).recess;
  if (U) { const [x0, y0, x1, y1] = U.rect; const m = new THREE.Mesh(new THREE.ShapeGeometry(rrShape(x1 - x0, y1 - y0, 2)), std({ color: 0x030304, roughness: 0.9, side: THREE.DoubleSide }));
    m.rotation.x = Math.PI / 2; m.position.set(X((x0 + x1) / 2), FOOT - 0.05, Z((y0 + y1) / 2)); group.add(m); }
}

// build.mjs assigns window.__EXTEND__ in its entry shim after the imports have run (ES imports are hoisted), and the
// viewer reads it synchronously at start-up, so the hook would never be called. Register it here, at import time.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
