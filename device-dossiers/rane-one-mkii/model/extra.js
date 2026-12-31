// Device-specific shapes for the 2-channel motorised-platter controller (engine extend hook).
// Everything is built from dossier fields; nothing is traced from a maker image and no logo is drawn.
//  1. detailed motorised platters (replace the engine's generic platter): chrome base lip, conical strobe band
//     with four rows of dots, slipmat, grooved control disc with a white cue stripe, quick-release puck, spindle
//  2. knob dot scales that sweep 240 degrees (the engine's dot scale always sweeps 270 degrees)
//  3. the pressed horizontal ribs on both end plates
//  4. the small diagonal slot near STOP TIME (axis-aligned prints only in the engine)
//  5. the rear fan grille rings
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const lathe = (pts, mat, seg = 160) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const chrome = std({ color: 0xc9cdd2, roughness: 0.22, metalness: 0.95 });
  // 0. the engine's dark top plate (body.engine.top_plate_mm) has its top face 0.02 mm under the printed top face, which
  //    z-fights in perspective views (grey hatching on the light top). Lower its top by 0.25 mm; its 2 mm edge still shows.
  const tpm = (dossier.body.engine || {}).top_plate_mm;
  if (tpm) for (const ch of panel.children) { if (!ch.isMesh || Math.abs(ch.position.y + tpm / 2) > 1e-6) continue; ch.geometry.computeBoundingBox(); const bb = ch.geometry.boundingBox;
    if (Math.abs(bb.max.y - bb.min.y - tpm) < 0.01 && bb.max.x - bb.min.x > W * 0.9) { ch.scale.y = (tpm - 0.25) / tpm; ch.position.y = -tpm / 2 - 0.125; } }
  const ctrls = dossier.top_panel.controls;

  // ---------- 1. platters ----------
  for (const c of ctrls.filter((q) => q.type === 'jog_wheel' && q.platter)) {
    const P = c.platter; const px = X(c.x), pz = c.y;
    for (const ch of [...panel.children]) if (ch.isGroup && Math.abs(ch.position.x - px) < 0.01 && Math.abs(ch.position.z - pz) < 0.01) panel.remove(ch);
    const o = new THREE.Group(); o.position.set(px, 0, pz); panel.add(o);
    const L = P.lip, B = P.strobe_band, S = P.slipmat, C = P.control_disc, Q = P.puck, SP = P.spindle;
    const R = P.outer_dia / 2;
    o.add(lathe([[0, 0], [R, 0], [R, L.h - 0.8], [R - 0.8, L.h], [L.r0, L.h], [L.r0, L.h + 0.2], [0, L.h + 0.2]], chrome));
    const bandMat = std({ color: B.color, roughness: 0.6, metalness: 0.2 });
    o.add(lathe([[0, B.h0], [B.r_bottom, B.h0], [B.r_top, B.h1], [0, B.h1]], bandMat));
    // thin chrome ring on the flat top of the band, between the band and the slipmat
    const ir = new THREE.Mesh(new THREE.RingGeometry(S.dia / 2 + 0.15, B.r_top, 160), chrome); ir.rotation.x = -Math.PI / 2; ir.position.y = B.h1 + 0.05; o.add(ir);
    // dots on the cone: each a thin disc lying on the slope
    const slope = Math.atan2(B.h1 - B.h0, B.r_bottom - B.r_top);
    const dotMat = std({ color: B.dot_color, roughness: 0.3, metalness: 0.3, emissive: 0x2a2c2e });
    for (const row of B.rows) {
      const t = (B.r_bottom - row.r) / (B.r_bottom - B.r_top); const hy = B.h0 + t * (B.h1 - B.h0);
      const geo = new THREE.CylinderGeometry(row.dot_dia / 2, row.dot_dia / 2, 0.25, 14);
      const im = new THREE.InstancedMesh(geo, dotMat, row.count); const m4 = new THREE.Matrix4(); const q = new THREE.Quaternion(); const e = new THREE.Euler();
      for (let i = 0; i < row.count; i++) {
        const a = (i + (row.phase || 0)) / row.count * Math.PI * 2;
        e.set(0, -a, 0, 'YXZ'); q.setFromEuler(e); const tilt = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), slope); q.multiply(tilt);
        m4.compose(new THREE.Vector3((row.r) * Math.cos(a), hy + 0.06, (row.r) * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4);
      }
      o.add(im);
    }
    // slipmat and control disc
    const sm = new THREE.Mesh(new THREE.CylinderGeometry(S.dia / 2, S.dia / 2, S.h, 160), std({ color: S.color, roughness: 0.95 })); sm.position.y = B.h1 + S.h / 2; o.add(sm);
    const discY = B.h1 + S.h; const discTop = discY + C.thickness;
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(C.dia / 2, C.dia / 2, C.thickness, 160), new THREE.MeshPhysicalMaterial({ color: C.color, roughness: 0.32, specularIntensity: 0.3 }));
    disc.position.y = discY + C.thickness / 2; o.add(disc);
    const gMat = std({ color: 0x1c1d20, roughness: 0.55 }); const n = 34;
    for (let i = 0; i < n; i++) { const rr = C.groove_r0 + (C.groove_r1 - C.groove_r0) * (i + 0.5) / n; const g = new THREE.Mesh(new THREE.RingGeometry(rr, rr + 0.32, 160), gMat); g.rotation.x = -Math.PI / 2; g.position.y = discTop + 0.02; o.add(g); }
    const st = C.cue_stripe; const sl = st.r1 - st.r0; const stripe = new THREE.Mesh(new THREE.PlaneGeometry(sl, st.w), std({ color: st.color, roughness: 0.6 }));
    stripe.rotation.x = -Math.PI / 2; stripe.position.set(Math.cos(st.angle_deg * Math.PI / 180) * (st.r0 + sl / 2), discTop + 0.04, Math.sin(st.angle_deg * Math.PI / 180) * (st.r0 + sl / 2)); stripe.rotation.z = -st.angle_deg * Math.PI / 180; o.add(stripe);
    // quick-release puck with its release button, then the spindle
    const pm = std({ color: Q.color, roughness: 0.5, metalness: 0.2 }); const r0 = Q.dia / 2, r1 = Q.top_dia / 2;
    const puck = lathe([[0, 0], [r0, 0], [r0, Q.h * 0.62], [r1 + 0.6, Q.h - 0.5], [r1, Q.h], [0, Q.h]], pm, 64); puck.position.y = discTop; o.add(puck);
    const btn = new THREE.Mesh(new THREE.BoxGeometry(Q.button.w, 2.0, Q.button.d), std({ color: 0x3a3e42, roughness: 0.5 })); const ba = Q.button.angle_deg * Math.PI / 180;
    btn.position.set(Math.cos(-ba) * (r0 - 1.2), discTop + Q.h * 0.62 - 0.8, Math.sin(-ba) * (r0 - 1.2)); btn.rotation.y = ba; o.add(btn);
    const top = SP.top_above_panel; const spH = top - discTop - Q.h;
    const sp = lathe([[0, 0], [SP.dia / 2, 0], [SP.dia / 2, spH - 1.6], [SP.dia / 2 - 0.8, spH - 0.3], [0.8, spH], [0, spH]], chrome, 32); sp.position.y = discTop + Q.h; o.add(sp);
    o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  }

  // ---------- 2. knob dot scales (240 degrees) ----------
  const dots = new Map();
  for (const c of ctrls.filter((q) => q.scale_print)) {
    const s = c.scale_print; const col = s.color || '#1b1c1f'; if (!dots.has(col)) dots.set(col, []);
    const step = (s.to_deg - s.from_deg) / (s.dots - 1);
    for (let i = 0; i < s.dots; i++) { const a = s.from_deg + i * step; if ((s.skip_deg || []).some((k) => Math.abs(((a % 360) + 360) % 360 - k) < 0.5)) continue;
      const r = a * Math.PI / 180; dots.get(col).push([X(c.x + s.r * Math.cos(r)), c.y + s.r * Math.sin(r), (s.dot_dia || 0.9) / 2]); }
  }
  for (const [col, list] of dots) {
    const im = new THREE.InstancedMesh(new THREE.CircleGeometry(1, 16).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: col, roughness: 0.8 }), list.length); const m4 = new THREE.Matrix4();
    list.forEach(([x, z, r], i) => { m4.makeScale(r, 1, r); m4.setPosition(x, 0.05, z); im.setMatrixAt(i, m4); }); panel.add(im);
  }

  // ---------- 3. end-plate ribs ----------
  const ribMat = std({ color: dossier.body.engine.body_color || '#e7e9ec', roughness: 0.55 });
  for (const s of [-1, 1]) for (const [y0, y1] of [[16, 96], [220, 300]]) for (const z of [45, 58, 71]) {
    const rib = new THREE.Mesh(new THREE.CapsuleGeometry(0.9, y1 - y0, 4, 8), ribMat); rib.rotation.x = Math.PI / 2; rib.scale.set(0.6, 1, 1);
    rib.position.set(s * (W / 2 + 0.05), z, (y0 + y1) / 2 - D / 2); rib.castShadow = true; group.add(rib);
  }

  // ---------- 4. diagonal slot near STOP TIME ----------
  for (const p of dossier.top_panel.panels_and_prints.filter((q) => q.id && q.id.endsWith('marker_diag'))) {
    const cx = (p.rect[0] + p.rect[2]) / 2, cy = (p.rect[1] + p.rect[3]) / 2; const sh = new THREE.Shape(); const L = 6.0, r = 1.5;
    sh.absarc(-L / 2 + r, 0, r, Math.PI / 2, Math.PI * 1.5); sh.absarc(L / 2 - r, 0, r, -Math.PI / 2, Math.PI / 2);
    const m = new THREE.Mesh(new THREE.ShapeGeometry(sh, 12), std({ color: 0x0f1012, roughness: 0.7 })); m.rotation.x = -Math.PI / 2; m.rotation.z = Math.PI / 4;
    m.position.set(X(cx), 0.06, cy); panel.add(m);
  }

  // ---------- 5. rear fan grille ----------
  const fan = (dossier.rear_panel.controls || []).find((c) => c.style === 'fan_grille');
  if (fan) { const g = new THREE.Group(); const R = fan.dia / 2; const gm = std({ color: 0x4a4d52, roughness: 0.5, metalness: 0.3 });
    g.add(new THREE.Mesh(new THREE.RingGeometry(R - 1.6, R + 0.6, 64), gm));
    for (const rr of [R * 0.78, R * 0.56, R * 0.34]) g.add(new THREE.Mesh(new THREE.RingGeometry(rr - 0.7, rr + 0.7, 64), gm));
    g.add(new THREE.Mesh(new THREE.CircleGeometry(R * 0.16, 32), gm));
    for (const [dx, dz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const s = new THREE.Mesh(new THREE.CircleGeometry(1.8, 20), std({ color: 0x9a9da2, roughness: 0.3, metalness: 0.8 })); s.position.set(dx * fan.screw_pitch_mm / 2, dz * fan.screw_pitch_mm / 2, 0.02); g.add(s); }
    g.rotation.y = Math.PI; g.position.set(W / 2 - fan.x_rear_view, fan.z, -D / 2 - 0.7); group.add(g); } // in front of the engine default socket disc (0.6 mm proud)
}

// build.mjs assigns window.__EXTEND__ in its entry shim after the imports have run (ES imports are hoisted), and the
// viewer reads it synchronously at start-up, so the hook would never be called. Register it here, at import time.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
