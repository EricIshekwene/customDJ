// Device-specific shapes for this club media player. Everything here is driven by dossier.json.
// The engine lacks: a slab with end blocks and a recessed rear plate, a front chamfer that is deeper in the middle,
// compound metal feet, a screen hood that stands out behind the body with a leaning rear face, a tilted browse wing
// with a ring bulge, per-control tilt, chrome domed keys in black collars, lit domed keys, metal transport caps in
// wide lit rings, hot cue keys with a lit letter and bar, a lit frame round the top USB port, lit indicator words,
// a lever in a slot, and a jog with a silver bevel ring, a scalloped cone (oval scallops and small bumps), a metal
// edge band, a glossy grooved platter and a centre display window (round part plus a band). This module adds them
// and hides the engine parts it replaces.
export default function extend(g, d, THREE, { panel, K, X, Z, W, D, TOP }) {
  const B = d.body, me = B.measured || {};
  const std = (o) => { const m = new THREE.MeshStandardMaterial(o); if (o && o.envMapIntensity !== undefined) m.userData.envK = o.envMapIntensity; return m; };
  const shadowed = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const rad = (a) => a * Math.PI / 180;
  const shell = std({ color: '#121213', roughness: 0.55, metalness: 0.12 });
  const edge = std({ color: '#1f1f21', roughness: 0.5, metalness: 0.15, envMapIntensity: 0.35 });
  const plateMat = std({ color: '#151516', roughness: 0.6, metalness: 0.1 });
  const under = std({ color: '#0d0d0e', roughness: 0.75, metalness: 0.05 });
  const gloss = std({ color: '#060607', roughness: 0.16, metalness: 0.05, envMapIntensity: 0.15 });
  const chrome = std({ color: '#c9cacd', roughness: 0.24, metalness: 1.0, envMapIntensity: 1.0 });
  const silver = std({ color: '#a2a3a7', roughness: 0.3, metalness: 1.0, envMapIntensity: 0.9 });
  const collarMat = std({ color: '#0a0a0b', roughness: 0.35, metalness: 0.2 });
  const darkKey = std({ color: '#131314', roughness: 0.3, metalness: 0.15 });
  const lathe = (pts, mat, seg = 64) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(Math.max(0, r), y)), seg), mat);
  const canvasTex = (wmm, hmm, S, draw, srgb = true) => { const cv = document.createElement('canvas'); cv.width = Math.round(wmm * S); cv.height = Math.round(hmm * S);
    const x = cv.getContext('2d'); x.scale(S, S); draw(x); const t = new THREE.CanvasTexture(cv); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';
  // conic brushed metal: brightness varies round the axis (lathe u), two light lobes opposite each other
  const conic = (lo, hi, n = 2) => { const cv = document.createElement('canvas'); cv.width = 256; cv.height = 4; const x = cv.getContext('2d');
    for (let i = 0; i < 256; i++) { const a = i / 256 * Math.PI * 2 * n; const k = Math.pow(0.5 + 0.5 * Math.cos(a + 0.9), 2.2); const c = Math.round(lo + (hi - lo) * k); x.fillStyle = `rgb(${c},${c},${c + 3})`; x.fillRect(i, 0, 1, 4); }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const bchrome = std({ map: conic(34, 170), roughness: 0.26, metalness: 1.0, envMapIntensity: 0.55 });
  // the engine's own chrome (knob tops, the top USB port) reads as dark polished metal on this unit
  if (K.M && K.M.chrome) { K.M.chrome.color.set('#6a6b70'); K.M.chrome.userData.envK = 0.6; }

  // ---- hide what this module replaces: the extruded profile body and the plain feet
  for (const o of g.children) if (o.isMesh && o.geometry && o.geometry.type === 'ExtrudeGeometry') o.visible = false;
  const footR = ((B.feet && B.feet.diameter_mm && B.feet.diameter_mm.v) || 67.4) / 2;
  for (const o of g.children) if (o.isMesh && o.geometry && o.geometry.type === 'CylinderGeometry' && Math.abs(o.geometry.parameters.radiusTop - footR) < 0.01) o.visible = false;

  // ---- helpers: plan outlines extruded upward, side profiles extruded across x
  const plan = (pts, z0, z1, mat) => {
    const s = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(X(x), -Z(y))));
    const geo = new THREE.ExtrudeGeometry(s, { depth: z1 - z0, bevelEnabled: false, curveSegments: 8 });
    geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, mat); m.position.y = z0; g.add(shadowed(m)); m.receiveShadow = false; return m; // no shadow acne on grazing walls
  };
  const prof = (pts, x0, x1, mat) => {
    const s = new THREE.Shape(pts.map(([y, z]) => new THREE.Vector2(-Z(y), z)));
    const geo = new THREE.ExtrudeGeometry(s, { depth: x1 - x0, bevelEnabled: false }); geo.rotateY(Math.PI / 2);
    const m = new THREE.Mesh(geo, mat); m.position.x = X(x0); g.add(shadowed(m)); m.receiveShadow = false; return m;
  };
  const arc = (cx, cy, r, a0, a1, n = 6) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });
  const rrect = (x0, y0, x1, y1, r) => [...arc(x0 + r, y0 + r, r, Math.PI, 1.5 * Math.PI), ...arc(x1 - r, y0 + r, r, 1.5 * Math.PI, 2 * Math.PI),
    ...arc(x1 - r, y1 - r, r, 0, 0.5 * Math.PI), ...arc(x0 + r, y1 - r, r, 0.5 * Math.PI, Math.PI)];
  const rrShape = (w, dd, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -dd / 2, x1 = w / 2, y1 = dd / 2; r = Math.min(r, w / 2 - 0.01, dd / 2 - 0.01);
    s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
    s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, 1.5 * Math.PI); return s; };
  const flat = (geo, mat, y) => { const m = new THREE.Mesh(geo, mat); m.rotation.x = -Math.PI / 2; m.position.y = y; return m; };

  // ---- the slab: end blocks full depth, a connector plate set in at the rear, a front chamfer deeper in the middle
  const slab = me.slab_mm || { z0: 40, z1: TOP }; const rp = me.rear_plate_mm || {}; const rec = (rp.recess && rp.recess.v) || 3.0;
  const eb = me.end_blocks_mm || { notch_z1: 66, notch_inner_x_rear_view: [17, 312] }; const nz = eb.notch_z1 || 66;
  const pxr = rp.x_rear_view || [49.3, 279.6]; const px0 = W - pxr[1], px1 = W - pxr[0];            // plate in unit x
  const nxr = eb.notch_inner_x_rear_view || [17, 312]; const nx0 = W - nxr[1], nx1 = W - nxr[0];     // notches in unit x
  const zHoodUnder = (me.screen_hood_mm && me.screen_hood_mm.underside_z_behind_top) || 78.3;
  const fc = me.front_chamfer_mm || { ends: { y0: 418.39, dz: 4.7 }, middle: { x0: 78.45, x1: 250.56, y0: 414.36, dz: 6.6 } };
  const zBand = TOP - fc.middle.dz - 0.01;
  const R = 1.2;
  plan([...arc(R, R, R, Math.PI, 1.5 * Math.PI), [nx0, 0], [nx0, rec], [nx1, rec], [nx1, 0], ...arc(W - R, R, R, 1.5 * Math.PI, 2 * Math.PI),
    ...arc(W - R, D - R, R, 0, 0.5 * Math.PI), ...arc(R, D - R, R, 0.5 * Math.PI, Math.PI)], slab.z0, nz, shell);
  plan([...arc(R, R, R, Math.PI, 1.5 * Math.PI), [px0, 0], [px0, rec], [px1, rec], [px1, 0], ...arc(W - R, R, R, 1.5 * Math.PI, 2 * Math.PI),
    ...arc(W - R, D - R, R, 0, 0.5 * Math.PI), ...arc(R, D - R, R, 0.5 * Math.PI, Math.PI)], nz - 0.3, zHoodUnder, shell); // layers overlap 0.3 mm: no seam lines on the walls
  plan(rrect(0, 0, W, D, R), zHoodUnder - 0.3, zBand, shell);
  // the band above zBand carries the chamfer: ends (5.7 mm in plan, 4.7 high), middle (9.7 in plan, 6.6 high), tapered between
  const e = fc.ends, m = fc.middle;
  const P_end = [[0, zBand - 0.3], [0, TOP], [e.y0, TOP], [D, TOP - e.dz], [D, zBand - 0.3]];
  const P_mid = [[0, zBand - 0.3], [0, TOP], [m.y0, TOP], [D, TOP - m.dz], [D, zBand - 0.3]];
  const P_mix = [[0, zBand - 0.3], [0, TOP], [(e.y0 + m.y0) / 2, TOP], [D, TOP - (e.dz + m.dz) / 2], [D, zBand - 0.3]];
  const tr = fc.transition_x || [[64.28, 74.47], [254.54, 264.73]];
  prof(P_end, 0.0, tr[0][0], shell); prof(P_mix, tr[0][0], tr[0][1], shell); prof(P_mid, tr[0][1], tr[1][0], shell); prof(P_mix, tr[1][0], tr[1][1], shell); prof(P_end, tr[1][1], W, shell);
  // a slightly brighter strip on the chamfer itself (brushed edge in the renders)
  for (const [x0, x1, P] of [[0, tr[0][0], e], [tr[0][1], tr[1][0], m], [tr[1][1], W, e]]) {
    const len = Math.hypot(D - P.y0, P.dz); const pl = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, len), edge);
    pl.rotation.x = -Math.PI / 2 + Math.atan2(P.dz, D - P.y0); pl.position.set(X((x0 + x1) / 2), TOP - P.dz / 2 + 0.03, Z((P.y0 + D) / 2) + 0.02); g.add(pl); }
  // the printed top stops where the chamfer starts
  const topM = panel.children.find((o) => o.isMesh && o.geometry && o.geometry.type === 'ShapeGeometry' && o.material && o.material.map && Math.abs(o.position.y - 0.02) < 1e-6);
  if (topM) {
    const out = [[0, 0], [W, 0], [W, e.y0], [tr[1][1], e.y0], [tr[1][0], m.y0], [tr[0][1], m.y0], [tr[0][0], e.y0], [0, e.y0]];
    const geo = new THREE.ShapeGeometry(new THREE.Shape(out.map(([x, y]) => new THREE.Vector2(X(x), D / 2 - y))));
    const uv = geo.attributes.uv, p = geo.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / W + 0.5, p.getY(i) / D + 0.5);
    geo.rotateX(-Math.PI / 2); topM.geometry.dispose(); topM.geometry = geo; topM.material.userData.envK = 0.3;
    // hairline brushing along the depth, as on the real top plate
    const hl = canvasTex(64, 64, 8, (x) => { x.fillStyle = '#808080'; x.fillRect(0, 0, 64, 64); for (let i = 0; i < 900; i++) { const u = Math.random() * 64, v = Math.random() * 64, l = 6 + Math.random() * 40, c = 100 + Math.random() * 60;
      x.strokeStyle = `rgba(${c},${c},${c},0.5)`; x.lineWidth = 0.05 + Math.random() * 0.08; x.beginPath(); x.moveTo(u, v); x.lineTo(u, v + l); x.stroke(); } }, false);
    hl.wrapS = hl.wrapT = THREE.RepeatWrapping; hl.repeat.set(W / 64, D / 64); topM.material.bumpMap = hl; topM.material.bumpScale = 0.6; topM.material.needsUpdate = true;
  }
  // lower box under the slab between the feet (its rear face carries AC IN, the vent and the lock slot)
  const lb = me.lower_box_mm || { x0: 70.2, x1: 258.8, z0: 3.1 }; const ly0 = (lb.y0 && lb.y0.v) || rec, ly1 = (lb.y1 && lb.y1.v) || 405;
  plan([[lb.x0, ly0], [lb.x1, ly0], [lb.x1, ly1 - 8], [lb.x1 - 8, ly1], [lb.x0 + 8, ly1], [lb.x0, ly1 - 8]], lb.z0, slab.z0 + 0.01, under);

  // ---- compound feet: rubber base, brushed metal cylinder, dark neck
  const fmetal = std({ color: '#9fa0a4', roughness: 0.3, metalness: 1.0, envMapIntensity: 0.8 }); const rubber = std({ color: '#0e0e0f', roughness: 0.9 }); const neck = std({ color: '#141415', roughness: 0.5, metalness: 0.2 });
  const st = (B.feet.stack_mm || []); const sb = st[0] || { z1: 2.7, dia0: 62 }, sm = st[1] || { z0: 2.7, z1: 30.7, dia: 67.4 }, sn = st[2] || { z0: 30.7, z1: 40, dia0: 60, dia1: 64 };
  for (const f of (B.feet.centres_mm || [])) {
    const o = new THREE.Group(); o.position.set(X(f.x), 0, Z(f.y)); const rm = sm.dia / 2;
    o.add(lathe([[0, 0], [sb.dia0 / 2 - 1, 0], [sb.dia0 / 2, 0.6], [sb.dia0 / 2, sb.z1], [0, sb.z1]], rubber));
    o.add(lathe([[0, sm.z0], [rm - 1.2, sm.z0], [rm, sm.z0 + 1.2], [rm, sm.z1 - 1.0], [rm - 0.8, sm.z1], [0, sm.z1]], fmetal, 96));
    o.add(lathe([[0, sn.z0], [sn.dia0 / 2, sn.z0], [sn.dia1 / 2, sn.z1 - 0.5], [sn.dia1 / 2 - 0.5, sn.z1], [0, sn.z1]], neck));
    g.add(shadowed(o));
  }

  // ---- controls by id, and the group the engine built for each
  const C = d.top_panel.controls; const byId = Object.fromEntries(C.map((c) => [c.id, c]));
  const groupOf = (c) => panel.children.find((o) => o.isGroup && Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);
  const clear = (o) => { while (o.children.length) o.remove(o.children[0]); };

  // ---- screen hood: a tilted glossy wedge standing out behind the body, with a leaning rear face
  const disp = C.find((c) => c.type === 'display'); const hood = me.screen_hood_mm;
  if (disp && hood) {
    const dg = groupOf(disp);
    if (dg) { dg.traverse((o) => { if (o.isMesh && o.geometry.type === 'ExtrudeGeometry') o.visible = false; });
      const glass = new THREE.MeshPhysicalMaterial({ color: '#030304', roughness: 0.1, metalness: 0.0, clearcoat: 0.6, clearcoatRoughness: 0.08, envMapIntensity: 0.06 }); glass.userData.envK = 0.06;
      dg.traverse((o) => { if (o.isMesh && o.material === K.M.lens) o.material = glass; });
      dg.traverse((o) => { if (o.isMesh && o.material && o.material.isMeshBasicMaterial && o.material.map) o.position.y += 0.3; }); }
    const t = Math.tan(rad(disp.tilt_deg)); const gz = (y) => hood.glass_z.rear_edge - (y - hood.glass.y0) * t;
    const hp = hood.plan, rf = hood.rear_face, lip = hood.front_lip;
    prof([[hp.y_front, TOP - 0.2], [hp.y_front, lip.z - 0.6], [hp.y_front - 1.2, lip.z], [hood.glass.y1, gz(hood.glass.y1) - 0.02], [hood.glass.y0, gz(hood.glass.y0) - 0.02],
      [rf.y0, rf.z0], [rf.y0 + 0.4, zHoodUnder], [rec, zHoodUnder], [rec, TOP - 0.2]], hp.x0, hp.x1, gloss);
    // a thin grey frame line round the screen (bezel edge seen in the maker render)
    const sc = disp.screen; const fr = new THREE.Group(); fr.position.set(X(disp.x), gz(disp.plan.y1) - TOP + 0.62, disp.plan.y1); fr.rotation.x = rad(disp.tilt_deg); panel.add(fr);
    const sy0 = -((disp.plan.y1 - sc.plan_y1) / Math.cos(rad(disp.tilt_deg))) - sc.d - 0.8;
    const ring = rrShape(sc.w + 3.0, sc.d + 3.0, 1.5); ring.holes.push(rrShape(sc.w + 1.6, sc.d + 1.6, 1.0));
    const fm = flat(new THREE.ShapeGeometry(ring, 6), std({ color: '#3b3b3e', roughness: 0.4, metalness: 0.5 }), 0.01); fm.position.z = sy0 + (sc.d + 1.6) / 2; fr.add(fm);
    // legend printed on the key strip: "- UTILITY"
    const ut = d.top_panel.panels_and_prints.find((p) => p.id === 'hood.utility_text');
    if (ut) { const [x0, y0, x1, y1] = ut.rect; const tex = canvasTex(x1 - x0, y1 - y0, 24, (x) => { x.fillStyle = '#e6e7ea'; x.font = `600 ${(y1 - y0) * 0.95}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(ut.text, (x1 - x0) / 2, (y1 - y0) / 2); });
      const gp = new THREE.Group(); gp.position.set(X((x0 + x1) / 2), gz((y0 + y1) / 2) - TOP + 0.64, (y0 + y1) / 2); gp.rotation.x = rad(disp.tilt_deg); panel.add(gp);
      gp.add(flat(new THREE.PlaneGeometry(x1 - x0, y1 - y0), std({ map: tex, transparent: true, roughness: 0.5 }), 0)); }
  }

  // ---- browse wing: a tilted block right of the hood, with a round bulge for the dished selector ring
  const wing = me.browse_wing_mm; const enc = byId['wing.rotary_selector'];
  if (wing && enc) {
    const wt = Math.tan(rad(wing.tilt_deg)); const wz = (y) => wing.z_at_y11 - (y - 11) * wt; const wp = wing.plan;
    prof([[wp.y1, TOP - 0.2], [wp.y1, wz(wp.y1)], [wp.y0, wz(wp.y0)], [wp.y0, TOP - 0.2]], wp.x0 - 0.5, wp.x1, gloss);
    const rb = wing.ring_bulge; const cyl = new THREE.Mesh(new THREE.CylinderGeometry(rb.dia / 2, rb.dia / 2, 34, 96), gloss);
    const holder = new THREE.Group(); holder.position.set(X(rb.x), wz(rb.y), Z(rb.y)); holder.rotation.x = rad(wing.tilt_deg); cyl.position.y = -17.02; holder.add(cyl); g.add(shadowed(holder));
    const eg = groupOf(enc); if (eg) { clear(eg); const r0 = enc.dia / 2, h = enc.h, rg = enc.ring;
      eg.add(lathe([[rg.collar_dia / 2, 0.06], [rg.inner_dia / 2, 0.1], [rg.inner_dia / 2 + 0.6, 0.7], [rg.dia / 2 - 0.3, 0.7], [rg.dia / 2, 0.03]], std({ color: '#0d0d0e', roughness: 0.25, metalness: 0.25 }), 96));
      eg.add(lathe([[rg.collar_inner_dia / 2, 0.05], [rg.collar_dia / 2, 0.05], [rg.collar_dia / 2, 0.9], [rg.collar_dia / 2 - 0.8, 1.4], [rg.collar_inner_dia / 2, 1.4]], silver, 96));
      eg.add(lathe([[0, 0.3], [rg.collar_inner_dia / 2, 0.3]], std({ color: '#050506', roughness: 0.6 }), 64));
      const kb = lathe([[0, 0], [r0, 0], [r0, h - 2.6], [r0 - 0.6, h - 1.8], [r0 - 1.4, h - 1.6], [0, h - 1.6]], std({ color: '#141415', roughness: 0.45, metalness: 0.2 }), 96); eg.add(kb);
      const nr = 60; const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.7, h - 4.4, 0.7), std({ color: '#2a2a2c', roughness: 0.4, metalness: 0.4 }), nr); const m4 = new THREE.Matrix4();
      for (let i = 0; i < nr; i++) { const a = i / nr * Math.PI * 2; m4.makeRotationY(-a); m4.setPosition((r0 - 0.05) * Math.cos(a), 0.6 + (h - 4.4) / 2, (r0 - 0.05) * Math.sin(a)); im.setMatrixAt(i, m4); } eg.add(im);
      eg.add(lathe([[enc.knob_top_dia / 2 - 1.4, h - 1.6], [enc.knob_top_dia / 2, h - 1.6], [enc.knob_top_dia / 2, h - 0.4], [enc.knob_top_dia / 2 - 0.5, h], [enc.knob_top_dia / 2 - 1.4, h]], chrome, 96));
      eg.add(lathe([[0, h - 0.3], [enc.knob_top_dia / 2 - 1.3, h - 0.3]], std({ color: '#1a1a1c', roughness: 0.5, metalness: 0.2 }), 64)); }
  }

  // ---- per-control tilt (keys on the glass and on the wing)
  for (const c of C) if (c.tilt_deg && c.type !== 'display') { const o = groupOf(c); if (o) o.rotation.x = rad(c.tilt_deg); }

  // ---- small round keys: chrome domes in black collars, lit domes, dark domes
  const iconDraw = (x, name, s, col) => { x.fillStyle = col; const tri = (cx, dir) => { x.beginPath(); x.moveTo(cx - dir * s * 0.14, -s * 0.2); x.lineTo(cx + dir * s * 0.14, 0); x.lineTo(cx - dir * s * 0.14, s * 0.2); x.closePath(); x.fill(); };
    if (name === 'prev') { tri(-0.1 * s, -1); tri(0.17 * s, -1); x.fillRect(-0.3 * s, -s * 0.2, s * 0.06, s * 0.4); }
    else if (name === 'next') { tri(0.1 * s, 1); tri(-0.17 * s, 1); x.fillRect(0.24 * s, -s * 0.2, s * 0.06, s * 0.4); }
    else if (name === 'rew') { tri(-0.13 * s, -1); tri(0.13 * s, -1); } else if (name === 'ffw') { tri(-0.13 * s, 1); tri(0.13 * s, 1); }
    else if (name === 'arrow_left') tri(0, -1); else if (name === 'arrow_right') tri(0, 1); };
  const collar = (o, c) => { const kr = c.dia / 2, br = (c.bezel_dia || c.dia + 2) / 2; o.add(lathe([[kr + 0.15, 0], [br, 0], [br, 0.7], [br - 0.5, 1.15], [kr + 0.3, 1.15], [kr + 0.15, 0.6]], collarMat, 64)); };
  for (const c of C) {
    const s = c.style || ''; if (!c.dia || c.type !== 'button') continue; const o = groupOf(c); if (!o) continue; const kr = c.dia / 2, h = c.h || 2;
    if (s.includes('chrome_cap')) { clear(o); collar(o, c);
      o.add(lathe([[0, 0], [kr, 0], [kr, h * 0.55], [kr * 0.86, h * 0.95], [kr * 0.5, h + 0.45], [0, h + 0.55]], bchrome, 64));
      if (c.cap_icon) { const S = 40; const tex = canvasTex(c.dia, c.dia, S, (x) => { x.translate(kr, kr); iconDraw(x, c.cap_icon, c.dia * 0.9, c.icon_color || '#f5a300'); });
        const dm = new THREE.Mesh(new THREE.CircleGeometry(kr * 0.82, 48), std({ map: tex, transparent: true, emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: 0.55, roughness: 0.4 }));
        dm.rotation.x = -Math.PI / 2; dm.position.y = h + 0.6; o.add(dm); }
      if (c.led_dot) { const dm = new THREE.Mesh(new THREE.CircleGeometry(c.led_dot.dia / 2, 32), K.lit(c.led_dot.color, 1.6)); dm.rotation.x = -Math.PI / 2; dm.position.y = h + 0.6; o.add(dm); }
    } else if (s.includes('lit_dome')) { clear(o); collar(o, c);
      o.add(lathe([[0, 0], [kr, 0], [kr, 1.0], [kr * 0.92, h * 0.75], [kr * 0.6, h + 0.25], [0, h + 0.45]], K.lit(c.light, 1.05), 64));
    } else if (s.includes('dark_dome')) { clear(o); collar(o, c);
      o.add(lathe([[0, 0], [kr, 0], [kr, 0.9], [kr * 0.9, h * 0.8], [kr * 0.55, h + 0.25], [0, h + 0.35]], darkKey, 64));
      if (c.led_dot) { const dm = new THREE.Mesh(new THREE.CircleGeometry(c.led_dot.dia / 2, 32), K.lit(c.led_dot.color, 1.5)); dm.rotation.x = -Math.PI / 2; dm.position.y = h + 0.4; o.add(dm); }
    } else if (s.includes('round_text')) collar(o, { ...c, dia: c.dia, bezel_dia: c.bezel_dia || c.dia + 1.2 });
  }

  // ---- metal transport caps inside a wide lit ring (CUE, PLAY / PAUSE)
  const capTex = (c) => canvasTex(c.cap_dia, c.cap_dia, 16, (x) => { const r = c.cap_dia / 2; const gr = x.createConicGradient(-0.6, r, r); for (let i = 0; i <= 8; i++) gr.addColorStop(i / 8, ['#5a5b5f', '#9fa0a4', '#c4c5c9', '#7a7b7f', '#46474b', '#8e8f93', '#b9babe', '#6c6d71', '#5a5b5f'][i]);
    x.fillStyle = gr; x.fillRect(0, 0, c.cap_dia, c.cap_dia); x.lineWidth = 0.08; for (let rr = 0.6; rr < r; rr += 0.35) { x.strokeStyle = `rgba(255,255,255,${0.04 + 0.05 * Math.random()})`; x.beginPath(); x.arc(r, r, rr, 0, 7); x.stroke(); }
    x.fillStyle = '#f4f4f6'; x.textAlign = 'center'; x.textBaseline = 'middle';
    if (c.cap_icon === 'play_pause') { const a = 2.0; x.beginPath(); x.moveTo(r - 3.6, r - a); x.lineTo(r - 0.6, r); x.lineTo(r - 3.6, r + a); x.closePath(); x.fill(); x.fillRect(r + 0.6, r - a, 0.8, 2 * a); x.fillRect(r + 2.0, r - a, 0.8, 2 * a); }
    else if (c.cap_text) { x.font = `600 3.6px ${FONT}`; x.fillText(c.cap_text, r, r + 0.2); } });
  for (const c of C) if ((c.style || '').includes('metal_cap')) { const o = groupOf(c); if (!o) continue; clear(o);
    const R0 = c.ring_dia / 2, Ri = c.hole_dia / 2, Rc = c.cap_dia / 2, h = c.h || 2;
    o.add(lathe([[Ri, 0], [R0, 0], [R0, 1.0], [R0 - 0.5, 1.5], [Ri + 0.3, 1.5], [Ri, 1.1]], K.lit(c.light, 1.25), 96));
    o.add(lathe([[Rc - 0.2, 0], [Ri, 0], [Ri, 1.0], [Rc - 0.2, 1.0]], collarMat, 96));
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(Rc, Rc + 0.15, h + 0.6, 96), [std({ color: '#5c5d61', roughness: 0.3, metalness: 0.85, envMapIntensity: 0.6 }), std({ map: capTex(c), roughness: 0.4, metalness: 0.5, envMapIntensity: 0.45 }), std({ color: '#555' })]);
    cap.position.y = (h + 0.6) / 2; cap.rotation.y = Math.PI / 2; o.add(shadowed(cap)); }

  // ---- hot cue keys: lit letter at the top left, lit colour bar near the front edge
  for (const c of C) if ((c.style || '').includes('hot_cue')) { const o = groupOf(c); if (!o) continue; const w = c.face.w, dd = c.face.d;
    const tex = canvasTex(w, dd, 24, (x) => { x.fillStyle = c.light; x.font = `600 ${c.letter.h * 1.3}px ${FONT}`; x.textBaseline = 'middle'; x.textAlign = 'center';
      x.fillText(c.letter.text, c.letter.x - c.x + w / 2, c.letter.y - c.y + dd / 2); const b = c.bar; x.fillRect(b.x0 - c.x + w / 2, b.y0 - c.y + dd / 2, b.x1 - b.x0, b.y1 - b.y0); });
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(w, dd), std({ map: tex, transparent: true, emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: 1.1, roughness: 0.5 }));
    pl.rotation.x = -Math.PI / 2; pl.position.y = (c.h || 2.5) + 0.03; o.add(pl); }

  // ---- CALL / DELETE: a chrome square in the key
  const cd = byId['hotcue.call_delete']; if (cd && cd.inset) { const o = groupOf(cd); if (o) { const geo = new THREE.BoxGeometry(cd.inset.w, 0.8, cd.inset.d); const mm = new THREE.Mesh(geo, std({ color: '#3e3f43', roughness: 0.25, metalness: 1.0, envMapIntensity: 0.5 })); mm.position.y = (cd.h || 2.5) + 0.2; o.add(mm); } }

  // ---- lit frame round the top USB port; VINYL / CDJ words; the lever
  for (const c of C) {
    const s = c.style || ''; const o = groupOf(c); if (!o) continue;
    if (s === 'indicator_frame') { clear(o); const ring = rrShape(c.w, c.d, 1.6); const iw = c.w - 2 * c.frame_mm, idd = c.d - 2 * c.frame_mm - 2.2;
      ring.holes.push(new THREE.Path(rrShape(iw, idd, 1.0).getPoints().map((p) => new THREE.Vector2(p.x, p.y + 1.1))));
      o.add(flat(new THREE.ShapeGeometry(ring, 8), K.lit(c.light, 1.3), 0.35));
      const inner = flat(new THREE.ShapeGeometry(rrShape(iw, idd, 1.0), 8), std({ color: '#0b0b0c', roughness: 0.6 }), 0.05); inner.position.z = -1.1; o.add(inner); }
    if (s === 'indicator_words') { clear(o); const w = c.w, dd = c.d;
      o.add(flat(new THREE.ShapeGeometry(rrShape(w, dd, 1.2), 8), std({ color: '#050506', roughness: 0.55, metalness: 0.0 }), 0.4));
      const tex = canvasTex(w, dd, 24, (x) => { x.font = `600 3.6px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; for (const wd of c.words) { x.fillStyle = wd.color; x.fillText(wd.text, w / 2, wd.y - c.y + dd / 2); } });
      o.add(flat(new THREE.PlaneGeometry(w, dd), std({ map: tex, transparent: true, emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: 1.8 }), 0.45)); }
    if (s === 'direction_lever') { clear(o); const hz = c.housing; const hw = hz.x1 - hz.x0, hd = hz.y1 - hz.y0;
      const slot = new THREE.Mesh(new THREE.BoxGeometry(hw, 0.8, hd), std({ color: '#0a0a0b', roughness: 0.4 })); slot.position.set((hz.x0 + hz.x1) / 2 - c.x, 0.4, (hz.y0 + hz.y1) / 2 - c.y); o.add(slot);
      const lev = new THREE.Group(); lev.position.y = 0.8; lev.rotation.x = -0.12; o.add(lev);
      const stem = new THREE.Mesh(new THREE.BoxGeometry(6, c.h - 6, 4), std({ color: '#0e0e0f', roughness: 0.5 })); stem.position.y = (c.h - 6) / 2; lev.add(stem);
      const RB = new THREE.Mesh(new THREE.BoxGeometry(c.w, 6.0, 11.0), std({ color: c.cap.color, roughness: 0.42, metalness: 0.25 })); RB.position.y = c.h - 0.8 - 3.0; lev.add(shadowed(RB));
      const top = new THREE.Mesh(new THREE.BoxGeometry(c.w - 1.6, 0.3, 9.4), std({ color: '#3a3a3d', roughness: 0.3, metalness: 0.5 })); top.position.y = c.h - 0.8 + 0.15; lev.add(top); }
  }

  // ---- jog: silver bevel ring, scalloped cone with small bumps, metal edge band, glossy grooved platter, centre display
  const jc = C.find((c) => c.type === 'jog_wheel'); const jg = jc && groupOf(jc);
  if (jg) { clear(jg); const rm = jc.rim, sc = jc.scallop, bu = jc.bumps, dw = jc.display_window; const RT = jc.top_dia / 2, h = jc.h;
    jg.add(lathe([[jc.bevel_ring.outer_dia / 2, 0.03], [jc.bevel_ring.outer_dia / 2 - 0.6, 0.55], [rm.cone_r0 + 1.4, 0.4], [rm.cone_r0 + 0.2, 0.05]], silver, 180));
    jg.add(lathe([[rm.cone_r0 + 0.2, 0.04], [rm.cone_r0 + 0.2, 0.06], [rm.cone_r0, 0.06]], std({ color: '#050506' }), 180));
    const cone = std({ color: '#18181a', roughness: 0.42, metalness: 0.3, envMapIntensity: 0.6 });
    jg.add(shadowed(lathe([[rm.cone_r0, 0], [rm.cone_r1 + 0.4, rm.cone_h - 0.3], [rm.cone_r1, rm.cone_h]], cone, 180)));
    jg.add(lathe([[rm.cone_r1, rm.band_h0 - 0.2], [rm.cone_r1 + 0.05, rm.band_h0], [rm.cone_r1 + 0.05, rm.band_h1 - 0.3], [rm.cone_r1 - 0.25, rm.band_h1]], std({ color: '#8c8d91', roughness: 0.35, metalness: 0.85, envMapIntensity: 0.6 }), 180));
    const hc = (r) => (rm.cone_r0 - r) / (rm.cone_r0 - rm.cone_r1) * rm.cone_h; const th = Math.atan2(rm.cone_h, rm.cone_r0 - rm.cone_r1);
    const m4 = new THREE.Matrix4(); const qz = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), -th);
    const dimTex = canvasTex(32, 32, 8, (x) => { const gr = x.createRadialGradient(18.5, 16, 2, 16, 16, 16); gr.addColorStop(0, '#0e0e0f'); gr.addColorStop(0.6, '#17171a'); gr.addColorStop(0.86, '#303033'); gr.addColorStop(0.95, '#47474b'); gr.addColorStop(1, '#1e1e20');
      x.fillStyle = gr; x.beginPath(); x.arc(16, 16, 16, 0, 7); x.fill(); });
    const dg2 = new THREE.CircleGeometry(1, 40); dg2.rotateX(-Math.PI / 2);
    const im = new THREE.InstancedMesh(dg2, std({ map: dimTex, roughness: 0.5, metalness: 0.15, envMapIntensity: 0.15 }), sc.count);
    for (let i = 0; i < sc.count; i++) { const a = rad(sc.first_deg + i * sc.step_deg); const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -a).multiply(qz);
      const nrm = new THREE.Vector3(Math.sin(th) * Math.cos(a), Math.cos(th), Math.sin(th) * Math.sin(a));
      const p = new THREE.Vector3(sc.r_mm * Math.cos(a), hc(sc.r_mm), sc.r_mm * Math.sin(a)).addScaledVector(nrm, 0.06);
      m4.compose(p, q, new THREE.Vector3(sc.wid_mm / 2 / Math.cos(0), 1, sc.len_mm / 2)); im.setMatrixAt(i, m4); }
    jg.add(im);
    const nb = bu.count; const bm = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 16, 10), std({ color: '#5d5e62', roughness: 0.35, metalness: 0.7, envMapIntensity: 0.6 }), nb); let k = 0;
    for (let i = 0; i < nb / bu.rings.length; i++) for (const ring of bu.rings) { const a = rad(bu.first_deg + i * bu.step_deg + ring.da); const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -a).multiply(qz);
      m4.compose(new THREE.Vector3(ring.r * Math.cos(a), hc(ring.r) + 0.1, ring.r * Math.sin(a)), q, new THREE.Vector3(bu.d_mm / 2, 0.8, bu.w_mm / 2)); bm.setMatrixAt(k++, m4); }
    jg.add(bm);
    // platter top: glossy acrylic with fine grooves, a dark centre disc and the printed legend ring
    const cp = jc.centre_print; const S = 6; const Dp = jc.top_dia;
    const ptex = canvasTex(Dp, Dp, S, (x) => { const r = Dp / 2; const gr = x.createRadialGradient(r, r, 2, r, r, r); gr.addColorStop(0, '#0e0e10'); gr.addColorStop(1, '#09090a'); x.fillStyle = gr; x.fillRect(0, 0, Dp, Dp);
      x.lineWidth = 0.12; for (let rr = dw.dark_disc_dia / 2 + 1; rr < r - 0.4; rr += 0.9) { x.strokeStyle = 'rgba(48,48,52,0.5)'; x.beginPath(); x.arc(r, r, rr, 0, 7); x.stroke(); }
      x.fillStyle = '#09090a'; x.beginPath(); x.arc(r, r, dw.dark_disc_dia / 2, 0, 7); x.fill();
      x.strokeStyle = '#6d6d72'; x.lineWidth = 0.3; for (const [a0, a1] of [[-128, -103], [-77, -52], [52, 77], [103, 128]]) { x.beginPath(); x.arc(r, r, cp.r, rad(a0), rad(a1)); x.stroke(); }
      x.font = `700 3.0px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle';
      for (const L of cp.legends) { const a = rad(L.deg); x.save(); x.translate(r + cp.r * Math.cos(a), r + cp.r * Math.sin(a)); let rot = a + Math.PI / 2; if (L.deg > 0 && L.deg < 180) rot -= Math.PI; x.rotate(rot); x.fillStyle = L.color; x.fillText(L.text, 0, 0); x.restore(); } });
    const pm = std({ map: ptex, roughness: 0.25, metalness: 0.0, envMapIntensity: 0.4 });
    jg.add(flat(new THREE.CircleGeometry(RT - 0.2, 160), pm, h));
    // centre display: our own generic content (a blue position band and a round playhead screen)
    const Wd = dw.band_w; const dtex = canvasTex(Wd, Wd, 16, (x) => { const c0 = Wd / 2;
      const bg = x.createLinearGradient(0, c0 - dw.band_d / 2, 0, c0 + dw.band_d / 2); bg.addColorStop(0, '#2aa6f0'); bg.addColorStop(0.5, '#1c86d6'); bg.addColorStop(1, '#1466b0'); x.fillStyle = bg;
      x.beginPath(); x.rect(0, c0 - dw.band_d / 2, Wd, dw.band_d); x.fill();
      const R1 = dw.round_dia / 2; x.fillStyle = '#e9e9ec'; x.beginPath(); x.arc(c0, c0, R1, 0, 7); x.fill();
      x.fillStyle = '#121215'; x.beginPath(); x.arc(c0, c0, R1 - 3.4, 0, 7); x.fill();
      x.strokeStyle = '#e8303a'; x.lineWidth = 1.6; x.beginPath(); x.arc(c0, c0, R1 - 5.6, 0, 7); x.stroke();
      x.strokeStyle = '#2f2f35'; x.lineWidth = 0.5; for (let rr = 4; rr < R1 - 7.5; rr += 2.2) { x.beginPath(); x.arc(c0, c0, rr, 0, 7); x.stroke(); }
      x.fillStyle = '#111'; x.save(); x.translate(c0, c0); x.rotate(rad(-58)); x.fillRect(R1 - 4.4, -1.3, 4.6, 2.6); x.restore(); });
    const dm = new THREE.Mesh(new THREE.PlaneGeometry(Wd, Wd), new THREE.MeshBasicMaterial({ map: dtex, transparent: true, toneMapped: false }));
    const mask = canvasTex(Wd, Wd, 8, (x) => { const c0 = Wd / 2; x.fillStyle = '#000'; x.fillRect(0, 0, Wd, Wd); x.fillStyle = '#fff'; x.fillRect(0, c0 - dw.band_d / 2, Wd, dw.band_d); x.beginPath(); x.arc(c0, c0, dw.round_dia / 2, 0, 7); x.fill(); }, false);
    dm.material.alphaMap = mask; dm.rotation.x = -Math.PI / 2; dm.position.y = h + 0.06; jg.add(dm);
  }

  // ---- rear: the connector plate print (frames, labels, vent, texts) and sockets moved onto the set-in plate
  const RP = d.rear_panel || {};
  for (const c of (RP.controls || [])) if (c.in_bay || c.in_notch) { const xr = c.x_rear_view ?? W - c.x;
    const o = g.children.find((q) => q.isGroup && Math.abs(q.position.x - (W / 2 - xr)) < 1e-3 && Math.abs(q.position.y - c.z) < 1e-3 && q.position.z < -D / 2 + 0.5); if (o) o.position.z += rec; }
  const rearGroup = (c) => { const xr = c.x_rear_view ?? W - c.x; return g.children.find((q) => q.isGroup && Math.abs(q.position.x - (W / 2 - xr)) < 1e-3 && Math.abs(q.position.y - c.z) < 1e-3); };
  for (const c of (RP.controls || [])) { const o = rearGroup(c); if (!o) continue; const s0 = c.style || '';
    const p0 = o.children[0] && o.children[0].children && o.children[0].children[0]; if (!p0) continue; // placed group > socket group > first mesh
    if (s0.includes('rca_orange')) p0.material = std({ color: '#e0661c', roughness: 0.45 });
    if (s0.includes('blue_vlock')) { const bl = std({ color: '#2346c8', roughness: 0.45, metalness: 0.1 }); p0.material = bl;
      // the locking inlet: a blue body round the C14 opening, with three pins
      const body = new THREE.Mesh(new THREE.BoxGeometry(27, 2.6, 19), bl); body.position.y = 1.3; o.children[0].add(body);
      const hole = o.children[0].children[1]; if (hole) hole.position.y = 2.0;
      for (const [px, pz, rw, rd] of [[-4.6, -2.2, 0.9, 3.2], [4.6, -2.2, 0.9, 3.2], [0, 3.0, 0.9, 3.2]]) { const pin = new THREE.Mesh(new THREE.BoxGeometry(rw, 2.2, rd), K.M.nickel); pin.position.set(px, 2.4, pz); o.children[0].add(pin); } } }
  const z0 = (me.lower_box_mm && me.lower_box_mm.z0) || 3.1, z1 = zHoodUnder; const S2 = 10;
  const rtex = canvasTex(W, z1 - z0, S2, (x) => { const Zc = (z) => z1 - z;
    x.fillStyle = '#18181a'; x.fillRect(pxr[0], Zc(z1), pxr[1] - pxr[0], z1 - slab.z0); x.fillRect(nxr[0], Zc(nz), nxr[1] - nxr[0], nz - slab.z0);
    x.fillRect(W - lb.x1, Zc(slab.z0), lb.x1 - lb.x0, slab.z0 - z0);
    for (const p of (RP.prints || [])) { const col = p.color || '#d6d6d8'; const R4 = p.rect_xz_rear_view;
      if (p.kind === 'recess' && R4) { x.fillStyle = p.color || '#0b0b0c'; x.fillRect(R4[0], Zc(R4[3]), R4[2] - R4[0], R4[3] - R4[1]);
        if (p.pattern) { x.strokeStyle = '#2a2a2d'; x.lineWidth = 0.7; const s = 5.2; for (let yy = Zc(R4[3]) + 2; yy < Zc(R4[1]); yy += s * 0.87) for (let xx = R4[0] + 2 + ((Math.round((yy - Zc(R4[3])) / (s * 0.87)) % 2) * s / 2); xx < R4[2] - 2; xx += s) {
          x.beginPath(); for (let i = 0; i < 6; i++) { const a = Math.PI / 6 + i * Math.PI / 3; const px = xx + 2.6 * Math.cos(a), py = yy + 2.6 * Math.sin(a); if (i) x.lineTo(px, py); else x.moveTo(px, py); } x.closePath(); x.stroke(); } } }
      if (p.kind === 'printed_frame' && R4) { x.strokeStyle = col; x.lineWidth = 0.45; x.strokeRect(R4[0], Zc(R4[3]), R4[2] - R4[0], R4[3] - R4[1]); }
      if (p.kind === 'printed_box' && R4) { x.fillStyle = col; x.fillRect(R4[0], Zc(R4[3]), R4[2] - R4[0], R4[3] - R4[1]); x.fillStyle = p.text_color || '#111'; x.font = `700 ${(R4[3] - R4[1]) * 0.8}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(p.text, (R4[0] + R4[2]) / 2, Zc((R4[1] + R4[3]) / 2) + 0.15); }
      if (p.kind === 'printed_text') { x.fillStyle = '#e6e7ea'; x.font = `600 ${(p.size || 2) * 1.3}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(p.text, p.x_rear_view, Zc(p.z)); } }
    // screw heads on the plate (positions read off the rear render)
    x.fillStyle = '#0c0c0d'; x.strokeStyle = '#3a3a3d'; x.lineWidth = 0.25; for (const [u, z] of [[67.1, 73.4], [131.9, 73.4], [197.0, 73.4], [262.1, 73.4], [53.0, 48.2], [124.3, 48.2], [142.1, 48.2], [218.2, 65.9], [248.2, 65.9], [218.2, 48.2], [218.2, 39.6], [248.2, 39.6]]) { x.beginPath(); x.arc(u, Zc(z), 2.6, 0, 7); x.fill(); x.stroke(); } });
  const rpl = new THREE.Mesh(new THREE.PlaneGeometry(W, z1 - z0), std({ map: rtex, transparent: true, alphaTest: 0.02, roughness: 0.7 }));
  rpl.rotation.y = Math.PI; rpl.position.set(0, (z0 + z1) / 2, Z(rec) - 0.05); g.add(rpl);

  // ---- tempo scale lines inside the well (both sides of the slot, every 5th long)
  const tf = C.find((c) => c.type === 'pitch_fader'); if (tf && tf.scale && tf.well) { const sc = tf.scale, wr = tf.well.rect; const ww = wr[2] - wr[0], wd = wr[3] - wr[1];
    const tt = canvasTex(ww, wd, 12, (x) => { x.fillStyle = '#c9c9cd'; for (let i = 0; i < sc.ticks; i++) { const y = sc.y0 + i * sc.pitch_mm - wr[1]; const maj = i % sc.major_every === 0; const g0 = tf.slot.w / 2 + 1.3;
      const xa = maj ? sc.x0 : sc.x0 + 1.2, xb = maj ? sc.x1 : sc.x1 - 1.2; const th = maj ? 0.42 : 0.3;
      x.fillRect(xa - wr[0], y - th / 2, tf.slot.x - g0 - xa, th); x.fillRect(tf.slot.x + g0 - wr[0], y - th / 2, xb - tf.slot.x - g0, th); } });
    const tm = flat(new THREE.PlaneGeometry(ww, wd), std({ map: tt, transparent: true, roughness: 0.6 }), 0.05); tm.position.x = X((wr[0] + wr[2]) / 2); tm.position.z = (wr[1] + wr[3]) / 2; panel.add(tm); }

  // Per-material reflection strength: three.js ignores envMapIntensity unless the material has its own envMap, so the
  // scene environment is attached to the marked materials on their first draw (envK scales the scene's intensity).
  g.traverse((o) => { if (!o.isMesh) return; const ms = [].concat(o.material).filter((m) => m && m.userData && m.userData.envK !== undefined);
    if (!ms.length) return; const prev = o.onBeforeRender;
    o.onBeforeRender = function (r, scene, ...rest) { for (const m of ms) if (!m.envMap && scene.environment) { m.envMap = scene.environment; m.envMapIntensity = m.userData.envK * (scene.environmentIntensity ?? 1); m.needsUpdate = true; } return prev.call(this, r, scene, ...rest); }; });
}
