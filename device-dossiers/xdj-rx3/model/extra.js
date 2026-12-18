// Device-specific shapes for the 2-channel all-in-one DJ system (xdj-rx3). Everything here is driven by dossier.json.
// The engine lacks: a stepped underside with a recessed rear connector bay, compound metal feet, a screen housing that
// stands out behind the body (with a side wing), per-control tilt for keys on a sloped surface, LED dots on round keys,
// edge-lit pads, metal transport caps inside a lit ring, left-right slide-switch levers, legends printed on a raised tilted surface
// (the wing) and a cover glass without the bright grazing rim. This module adds them and hides the engine parts it replaces.
export default function extend(g, d, THREE, { panel, K, X, Z, W, D, TOP }) {
  const B = d.body, me = B.measured || {}, R = (B.silhouette_top && B.silhouette_top.corner_radius_mm && B.silhouette_top.corner_radius_mm.v) || 5;
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const shell = std({ color: '#151516', roughness: 0.55, metalness: 0.1 });
  const under = std({ color: '#0f0f10', roughness: 0.7, metalness: 0.05 });
  const plateMat = std({ color: '#1c1c1e', roughness: 0.6, metalness: 0.15 });
  const gloss = std({ color: '#060607', roughness: 0.34, metalness: 0.1, envMapIntensity: 0.55 });
  const shadowed = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const rad = (a) => a * Math.PI / 180;

  // ---- hide what this module replaces: the extruded profile body and the plain rubber feet
  for (const o of g.children) if (o.isMesh && o.geometry && o.geometry.type === 'ExtrudeGeometry') o.visible = false;
  const footR = ((B.feet && B.feet.diameter_mm && B.feet.diameter_mm.v) || 67) / 2;
  for (const o of g.children) if (o.isMesh && o.geometry && o.geometry.type === 'CylinderGeometry' && Math.abs(o.geometry.parameters.radiusTop - footR) < 0.01) o.visible = false;

  // ---- helpers: plan outlines extruded upward, side profiles extruded across x
  const plan = (pts, z0, z1, mat, bev = 0) => {
    const s = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(X(x), -Z(y))));
    const geo = new THREE.ExtrudeGeometry(s, { depth: z1 - z0 - 2 * bev, bevelEnabled: bev > 0, bevelThickness: bev, bevelSize: bev, bevelSegments: 3, curveSegments: 8 });
    geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, mat); m.position.y = z0 + bev; g.add(shadowed(m)); return m;
  };
  const prof = (pts, x0, x1, mat) => {
    const s = new THREE.Shape(pts.map(([y, z]) => new THREE.Vector2(-Z(y), z)));
    const geo = new THREE.ExtrudeGeometry(s, { depth: x1 - x0, bevelEnabled: false }); geo.rotateY(Math.PI / 2);
    const m = new THREE.Mesh(geo, mat); m.position.x = X(x0); g.add(shadowed(m)); return m;
  };
  const label = (wmm, hmm, bg, draw) => { const S = 6; const cv = document.createElement('canvas'); cv.width = Math.round(wmm * S); cv.height = Math.round(hmm * S); const x = cv.getContext('2d');
    x.fillStyle = bg; x.fillRect(0, 0, cv.width, cv.height); x.scale(S, S); draw(x); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
  const arc = (cx, cy, r, a0, a1, n = 6) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });
  const rrect = (x0, y0, x1, y1, r) => [...arc(x0 + r, y0 + r, r, Math.PI, 1.5 * Math.PI), ...arc(x1 - r, y0 + r, r, 1.5 * Math.PI, 2 * Math.PI),
    ...arc(x1 - r, y1 - r, r, 0, 0.5 * Math.PI), ...arc(x0 + r, y1 - r, r, 0.5 * Math.PI, Math.PI)];

  // ---- the slab: upper part full plan (z 51..77.5), lower part with the rear bay cut out (z 38..51)
  const slab = me.slab_mm || { z0: 38, z1: TOP }; const bay = me.rear_bay_mm || { x0: 84.4, x1: 645.4, z0: 6.8, z1: 50, ceiling_z: 51 };
  const bayD = (bay.depth && bay.depth.v) || 16; const ceil = bay.ceiling_z || 51;
  // one notched slab from the slab underside to the top face, plus the strip above the bay (no seam on the end and front faces)
  plan([...arc(R, R, R, Math.PI, 1.5 * Math.PI), [bay.x0, 0], [bay.x0, bayD], [bay.x1, bayD], [bay.x1, 0], ...arc(W - R, R, R, 1.5 * Math.PI, 2 * Math.PI),
    ...arc(W - R, D - R, R, 0, 0.5 * Math.PI), ...arc(R, D - R, R, 0.5 * Math.PI, Math.PI)], slab.z0, TOP, shell);
  plan([[bay.x0 - 0.01, 0], [bay.x1 + 0.01, 0], [bay.x1 + 0.01, bayD + 0.01], [bay.x0 - 0.01, bayD + 0.01]], ceil, TOP, shell);
  // lower box under the slab and the recessed connector plate (its rear face)
  const lb = me.lower_box_mm || { x0: 59.7, x1: 668.4, z0: 2.8, y1: { v: 350 } }; const ly1 = (lb.y1 && lb.y1.v) || 350;
  plan(rrect(lb.x0, bayD + 24, lb.x1, ly1, 3), lb.z0, slab.z0 + 0.01, under);
  plan([[bay.x0, bayD], [bay.x1, bayD], [bay.x1, bayD + 26], [bay.x0, bayD + 26]], lb.z0, ceil + 0.01, plateMat);

  // ---- compound feet: rubber base, satin metal cylinder, dark neck
  const metal = std({ color: '#a4a5a9', roughness: 0.38, metalness: 0.55 }); const rubber = std({ color: '#0e0e0f', roughness: 0.9 }); const neck = std({ color: '#1a1a1b', roughness: 0.6 });
  const lathe = (pts, mat) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), 64), mat);
  for (const f of (B.feet.centres_mm || [])) {
    const o = new THREE.Group(); o.position.set(X(f.x), 0, Z(f.y));
    o.add(lathe([[0, 0], [24, 0], [24, 1.2], [17, 7], [0, 7]], rubber));
    o.add(lathe([[0, 7], [footR - 1, 7], [footR, 8], [footR, 30], [footR - 1, 31], [0, 31]], metal));
    o.add(lathe([[0, 31], [29, 31], [33, 37.9], [0, 37.9]], neck)); g.add(shadowed(o));
  }

  // ---- controls by id
  const byId = Object.fromEntries(d.top_panel.controls.map((c) => [c.id, c]));
  const groupOf = (c) => panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);

  // ---- screen housing: tilted glass block standing out behind the body, the browse wing, and the ledge behind the wing
  const disp = d.top_panel.controls.find((c) => c.type === 'display');
  if (disp) {
    const dg = groupOf(disp); if (dg) for (const o of dg.children) if (o.isMesh && o.geometry.type === 'ExtrudeGeometry') o.visible = false;
    // the cover glass: black and glossy, but without the bright mirror rim the generic lens material gives at grazing angles
    const glass = std({ color: '#040405', roughness: 0.12, metalness: 0.0, envMapIntensity: 0.3 });
    if (dg) dg.traverse((o) => { if (o.isMesh && o.material === K.M.lens) o.material = glass; });
    // lift the picture 0.3 mm off the glass: at 0.02 mm it flickers against the glass top at hero distances
    if (dg) dg.traverse((o) => { if (o.isMesh && o.material && o.material.isMeshBasicMaterial && o.material.map) o.position.y += 0.3; });
    const t = Math.tan(rad(disp.tilt_deg)); const yF = disp.plan.y1, yR = disp.plan.y0; const zF = TOP + disp.raise_mm; const zR = zF + (yF - yR) * t;
    const hx0 = disp.housing.plan_x0, hx1 = disp.housing.plan_x1; const zb = ceil + 0.5;
    prof([[yF, TOP], [yF, zF], [yR, zR], [yR - 3.5, zb], [0, zb], [0, TOP]], hx0, hx1, gloss);
    // wing (browse controls), its top tilted like its controls
    const enc = byId['browse.encoder']; const wt = Math.tan(rad(enc ? enc.tilt_deg : 13)); const wz = (y) => 84.5 + (48.18 - y) * wt;
    const wx1 = 528.27; const wf = 64.5, wr = -45.4, wb = -51.9;
    prof([[wf, TOP], [wf, wz(wf)], [wr, wz(wr)], [wb, 86.0], [wb, TOP]], hx1 - 0.01, wx1, gloss);
    prof([[0, zb], [0, 86.0], [yR, 86.0], [yR - 2.0, zb]], hx1 - 0.01, wx1, gloss);
    // the dished ring round the browse encoder
    // legends printed on the wing (LOAD above the two LOAD keys, INST.DOUBLES below), drawn on a decal lying on the wing top
    const l1 = byId['browse.load_1'], l2 = byId['browse.load_2'];
    if (l1 && l2) { const xa = hx1, xb = wx1, ya = l1.y - 13, yb = l1.y + 13, xm = (l1.x + l2.x) / 2;
      const tex = label(xb - xa, yb - ya, 'rgba(0,0,0,0)', (x) => { x.fillStyle = '#e6e7ea'; x.textAlign = 'center'; x.textBaseline = 'middle';
        x.font = '600 2.6px "Barlow Condensed", sans-serif'; if (l1.label) x.fillText(l1.label, xm - xa, l1.y - l1.d / 2 - 2.4 - ya);
        x.font = '600 1.8px "Barlow Condensed", sans-serif'; if (l1.sublabel) x.fillText('\u2022\u2022 ' + l1.sublabel, xm - xa, l1.y + l1.d / 2 + 2.0 - ya); });
      const pl = new THREE.Mesh(new THREE.PlaneGeometry(xb - xa, (yb - ya) / Math.cos(Math.atan(wt))), std({ map: tex, transparent: true, roughness: 0.6 }));
      pl.rotation.x = -Math.PI / 2 + Math.atan(wt); pl.position.set(X((xa + xb) / 2), wz((ya + yb) / 2) + 0.06, Z((ya + yb) / 2)); g.add(pl); }
    if (enc) { const eg = groupOf(enc); if (eg) { const ring = new THREE.Mesh(new THREE.RingGeometry(enc.dia / 2 + 1.6, enc.dia / 2 + 3.4, 64), std({ color: '#c9cacd', roughness: 0.3, metalness: 0.9 })); ring.rotation.x = -Math.PI / 2; ring.position.y = 1.65; eg.add(ring); } }
  }

  // ---- per-control tilt (keys on the glass and on the wing)
  for (const c of d.top_panel.controls) if (c.tilt_deg && c.type !== 'display') { const o = groupOf(c); if (o) o.rotation.x = rad(c.tilt_deg); }

  // ---- horizontal slide switches: the engine draws a small lever that slides front to back; these slide left to right with a wide grip
  for (const c of d.top_panel.controls) if (c.type === 'switch' && c.lever && c.orientation === 'horizontal') { const o = groupOf(c); if (!o) continue;
    o.children.forEach((q, i) => { if (i > 0 && q.isMesh) q.visible = false; });
    const L = c.lever, n = (c.positions || [0, 1, 2]).length, lx = -(c.w - L.w) / 2 + (n > 1 ? (L.position || 0) * (c.w - L.w) / (n - 1) : 0);
    const lev = new THREE.Mesh(new THREE.BoxGeometry(L.w, L.h, L.d), std({ color: '#2b2b2e', roughness: 0.55, metalness: 0.1 })); lev.position.set(lx, L.h / 2 + 0.6, 0); o.add(shadowed(lev));
    const gw = L.stripe ? L.w * 0.22 : L.w * 0.34, gd = L.d * 0.72;
    const grip = new THREE.Mesh(new THREE.PlaneGeometry(gw, gd), L.stripe ? K.lit(L.stripe, 0.6) : std({ color: '#0d0d0e', roughness: 0.8 })); grip.rotation.x = -Math.PI / 2; grip.position.set(lx, L.h + 0.62, 0); o.add(grip);
    if (!L.stripe) for (const sx of [-1, 1]) { const r = new THREE.Mesh(new THREE.PlaneGeometry(0.5, gd), std({ color: '#55565a', roughness: 0.5 })); r.rotation.x = -Math.PI / 2; r.position.set(lx + sx * (gw / 2 + 0.25), L.h + 0.63, 0); o.add(r); } }

  // ---- LED dots on round keys
  for (const c of d.top_panel.controls) if (c.led_dot) { const o = groupOf(c); if (!o) continue;
    const m = new THREE.Mesh(new THREE.CircleGeometry(c.led_dot.dia / 2, 24), K.lit(c.led_dot.color, 1.6)); m.rotation.x = -Math.PI / 2; m.position.y = (c.h || 2) + 0.04; o.add(m); }

  // ---- metal transport caps inside a wide lit ring (CUE, PLAY)
  const capTex = (c) => { const cv = document.createElement('canvas'); cv.width = cv.height = 256; const x = cv.getContext('2d');
    const gr = x.createRadialGradient(128, 128, 10, 128, 128, 128); gr.addColorStop(0, '#9a9b9e'); gr.addColorStop(0.75, '#76777a'); gr.addColorStop(1, '#5d5e61'); x.fillStyle = gr; x.fillRect(0, 0, 256, 256);
    x.strokeStyle = 'rgba(255,255,255,0.06)'; for (let r = 8; r < 128; r += 3) { x.beginPath(); x.arc(128, 128, r, 0, 7); x.stroke(); }
    x.fillStyle = '#f2f2f4';
    if (c.cap_icon === 'play_pause') { x.beginPath(); x.moveTo(78, 100); x.lineTo(124, 128); x.lineTo(78, 156); x.closePath(); x.fill(); x.fillRect(134, 100, 12, 56); x.fillRect(156, 100, 12, 56); }
    else if (c.cap_text) { x.font = '600 52px "Barlow Condensed", sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(c.cap_text, 128, 130); }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
  for (const c of d.top_panel.controls) if ((c.style || '').includes('metal_cap')) { const o = groupOf(c); if (!o) continue; const r = c.dia / 2, rw = c.ring_width_mm || 3.4, h = c.h || 4;
    const ring = new THREE.Mesh(new THREE.RingGeometry(r - rw, r - 0.25, 72), K.lit(c.light, 1.4)); ring.rotation.x = -Math.PI / 2; ring.position.y = h + 0.05; o.add(ring);
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(r - rw - 0.3, r - rw - 0.1, 1.2, 64), [std({ color: '#5d5e61', roughness: 0.35, metalness: 0.8 }), std({ map: capTex(c), roughness: 0.4, metalness: 0.55 }), std({ color: '#5d5e61' })]);
    cap.position.y = h + 0.6; cap.rotation.y = Math.PI / 2; o.add(cap); }

  // ---- jog rim: a vertical wall, then a sloped ring carrying the oval finger scallops (the engine's rim hides them)
  for (const c of d.top_panel.controls) if (c.type === 'jog_wheel') { const o = groupOf(c); if (!o) continue; const Rj = c.dia / 2, RT = c.top_dia / 2, h = c.h;
    for (const m of o.children) { if (m.isInstancedMesh) m.visible = false;
      if (m.isMesh && m.geometry.type === 'LatheGeometry') { const pts = m.geometry.parameters.points; if (Math.abs(Math.max(...pts.map((q) => q.x)) - Rj) < 0.01 && Math.abs(Math.max(...pts.map((q) => q.y)) - h) < 0.01) m.visible = false; } }
    const zw = 9.3, rw0 = Rj - 0.5, rw1 = RT + 0.8, zt = h - 0.4; o.add(shadowed(lathe([[Rj - 0.3, 0], [Rj, 0.4], [Rj, zw - 0.7], [rw0, zw], [rw1, zt], [RT, h]], std({ color: c.rim_color || '#2e2e30', roughness: 0.42, metalness: 0.35 }))));
    const n = c.scallops || 20, th = Math.atan2(zt - zw, rw0 - rw1), rs = (rw0 + rw1) / 2, ys = zw + (rw0 - rs) / (rw0 - rw1) * (zt - zw);
    const im = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 20, 12), std({ color: '#0c0c0d', roughness: 0.5 }), n); const m4 = new THREE.Matrix4();
    const qz = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), -th);
    for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2; const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -a).multiply(qz);
      m4.compose(new THREE.Vector3(rs * Math.cos(a), ys, rs * Math.sin(a)), q, new THREE.Vector3(2.5, 0.7, (c.scallop_len_mm || 12) / 2)); im.setMatrixAt(i, m4); }
    o.add(im);
  }

  // ---- edge-lit pads: dark top, a lit rim and a glow round the foot
  const rrShape = (w, dd, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -dd / 2, x1 = w / 2, y1 = dd / 2;
    s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
    s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, 1.5 * Math.PI); return s; };
  for (const c of d.top_panel.controls) if (c.type === 'performance_pad' && (c.style || '').includes('edge_lit')) { const o = groupOf(c); if (!o) continue;
    while (o.children.length) o.remove(o.children[0]);
    const w = c.w, dd = c.d, h = c.h || 3, cr = c.corner_r || 1.5, rim = c.rim_mm || 1.6, col = c.photo_color;
    const body = new THREE.ExtrudeGeometry(rrShape(w - 1, dd - 1, cr), { depth: h - 1, bevelEnabled: true, bevelThickness: 0.5, bevelSize: 0.5, bevelSegments: 2 }); body.rotateX(-Math.PI / 2);
    const bm = new THREE.Mesh(body, [std({ color: c.top_color || '#1a1a1b', roughness: 0.85 }), K.lit(col, 0.55)]); bm.position.y = 0.5; o.add(bm);
    const rs = rrShape(w, dd, cr); rs.holes.push(rrShape(w - 2 * rim, dd - 2 * rim, Math.max(0.4, cr - rim * 0.6)));
    const rm = new THREE.Mesh(new THREE.ShapeGeometry(rs, 8), K.lit(col, 1.35)); rm.rotation.x = -Math.PI / 2; rm.position.y = h + 0.03; o.add(rm);
    const hole = c.hole || { w: w + 1.6, d: dd + 1.6 }; const gs = rrShape(hole.w, hole.d, cr + 0.4); gs.holes.push(rrShape(w - 0.2, dd - 0.2, cr));
    const gm = new THREE.Mesh(new THREE.ShapeGeometry(gs, 8), K.lit(col, 0.7)); gm.rotation.x = -Math.PI / 2; gm.position.y = 0.06; o.add(gm);
    shadowed(o); }


  // ---- rear: move the bay sockets onto the recessed plate and print its legends
  const RP = d.rear_panel || {};
  for (const c of (RP.controls || [])) if (c.in_bay) { const xr = c.x_rear_view ?? W - c.x;
    const o = g.children.find((q) => q.isGroup && Math.abs(q.position.x - (W / 2 - xr)) < 1e-3 && Math.abs(q.position.y - c.z) < 1e-3 && q.position.z < -D / 2 + 0.5); if (o) o.position.z += bayD; }
  const bayP = (RP.prints || []).find((p) => p.id === 'rear.connector_bay');
  if (bayP) { const [u0, z0, u1, z1] = bayP.rect_xz; const pw = u1 - u0, ph = z1 - z0;
    const tex = label(pw, ph, '#1c1c1e', (x) => { x.fillStyle = '#d9dadd'; x.textAlign = 'center'; x.textBaseline = 'middle';
      for (const p of RP.prints) if (p.kind === 'printed_text') { x.font = `600 ${p.size || 1.9}px "Barlow Condensed", sans-serif`; x.fillText(p.text, p.x_rear_view - u0, z1 - p.z); }
      x.strokeStyle = '#6c6d71'; x.lineWidth = 0.3; for (const [a, b] of [[96, 142], [152, 208], [276, 308], [330, 362], [366, 400], [466, 526], [598, 628]]) { x.strokeRect(a - u0, z1 - 48.2, b - a, 44); } });
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(pw, ph), std({ map: tex, roughness: 0.7 })); pl.rotation.y = Math.PI; pl.position.set(W / 2 - (u0 + u1) / 2, (z0 + z1) / 2, -D / 2 + bayD - 0.04); g.add(pl); }
  // front: the PHONES recess
  const FP = d.front_panel || {}; const rec = (FP.prints || []).find((p) => p.id === 'front.phones_recess');
  if (rec) { const [x0, z0, x1, z1] = rec.rect_xz; const pl = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), std({ color: '#0b0b0c', roughness: 0.8 }));
    pl.position.set(X((x0 + x1) / 2), (z0 + z1) / 2, D / 2 + 0.01); g.add(pl);
    const ln = new THREE.Mesh(new THREE.PlaneGeometry(13.6, 0.4), std({ color: '#d9dadd' })); ln.position.set(X(60.2), 51.5, D / 2 + 0.03); g.add(ln); }
}
// build.mjs sets window.__EXTEND__ after its imports run (ES imports are hoisted), so main.js would start without the hook.
// Registering it here, while this module is evaluated (before main.js), makes the hook take effect.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
