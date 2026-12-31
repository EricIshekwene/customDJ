// Device-only shapes for the 4-channel club mixer model (djm-a9). The engine builds everything else from dossier.json.
// Adds: sliding USB port covers, black screw heads, the gloss panel of the effects section, horizontal / 3-position slide
// switches (the engine's slide lever only moves front-back), lit dots and rings of round keys, raised bezels, gold jack
// bushes, the raised USB-A bezel and the hinged antenna folded back behind the rear edge.
export default function extend(group, d, THREE, { panel, K, X, W, D, TOP }) {
  const { M, lit, solid } = K;
  const C = Object.fromEntries(d.top_panel.controls.map((c) => [c.id, c]));
  const P = Object.fromEntries((d.top_panel.panels_and_prints || []).map((p) => [p.id, p]));
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const shadow = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const box = (w, h, dd, mat) => new THREE.Mesh(new THREE.BoxGeometry(w, h, dd), mat);
  const cyl = (r0, r1, h, mat, seg = 40) => new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), mat);
  const ring = (r0, r1, h, mat, seg = 64) => { const s = new THREE.Shape(); s.absarc(0, 0, r1, 0, Math.PI * 2, false); const hole = new THREE.Path(); hole.absarc(0, 0, r0, 0, Math.PI * 2, true); s.holes.push(hole);
    const g = new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false, curveSegments: seg }); g.rotateX(-Math.PI / 2); return new THREE.Mesh(g, mat); };
  const rbox = (w, h, dd, r, mat) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -dd / 2; r = Math.min(r, w / 2 - 0.01, dd / 2 - 0.01);
    s.moveTo(x0 + r, y0); s.lineTo(x0 + w - r, y0); s.quadraticCurveTo(x0 + w, y0, x0 + w, y0 + r); s.lineTo(x0 + w, y0 + dd - r); s.quadraticCurveTo(x0 + w, y0 + dd, x0 + w - r, y0 + dd);
    s.lineTo(x0 + r, y0 + dd); s.quadraticCurveTo(x0, y0 + dd, x0, y0 + dd - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0);
    const g = new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false, curveSegments: 8 }); g.rotateX(Math.PI / 2); g.translate(0, h, 0); return new THREE.Mesh(g, mat); };
  const put = (m, x, y, h = 0) => { m.position.set(X(x), h, y); panel.add(shadow(m)); return m; };

  const removeAt = (c) => { for (const ch of [...panel.children]) if (Math.abs(ch.position.x - X(c.x)) < 0.01 && Math.abs(ch.position.z - c.y) < 0.01) panel.remove(ch); };
  // USB-B / USB-C ports of the two PC decks sit under closed sliding covers (as in the maker render): keep them in the dossier, hide them here
  for (const id of ['usb.a_usb_b', 'usb.a_usb_c', 'usb.b_usb_b', 'usb.b_usb_c']) if (C[id]) removeAt(C[id]);
  // ---------- slide switches: replace the engine's front-back lever with a lever in the right place ----------
  const swMat = solid('#0a0a0b', 0.8), leverMat = solid('#1e1f22', 0.5), leverTop = solid('#2a2b2f', 0.4);
  const sw = d.top_panel.controls.filter((c) => c.type === 'switch' && c.shape === 'slide');
  for (const c of sw) for (const ch of [...panel.children]) if (Math.abs(ch.position.x - X(c.x)) < 0.01 && Math.abs(ch.position.z - c.y) < 0.01) panel.remove(ch);
  for (const c of sw) {
    const L = c.lever || {}; const vert = c.orientation === 'vertical'; const lw = L.w || 5, ld = L.d || 6, h = c.h || 4;
    put(rbox(c.w, 0.5, c.d, 0.8, swMat), c.x, c.y, -0.2);                          // dark slot plate
    let lx = c.x, ly = c.y;
    if (typeof L.x === 'number') lx = L.x; else if (!vert && typeof c.position === 'number') lx = c.x + (c.position - 0.5) * (c.w - lw);
    if (typeof L.y === 'number') ly = L.y; else if (vert && typeof c.position === 'number') ly = c.y + (c.position - 0.5) * (c.d - ld);
    const lev = new THREE.Group(); const body = rbox(lw, h - 0.8, ld, 0.6, leverMat); lev.add(body);
    const ridges = vert ? 3 : 3; for (let i = 0; i < ridges; i++) { const f = (i - (ridges - 1) / 2) * (vert ? ld : lw) * 0.22; const rr = box(vert ? lw * 0.8 : 0.5, 0.6, vert ? 0.5 : ld * 0.8, leverTop); rr.position.set(vert ? 0 : f, h - 0.6, vert ? f : 0); lev.add(rr); }
    const stripe = box(vert ? lw * 0.7 : 0.7, 0.1, vert ? 0.7 : ld * 0.7, solid('#d8d9dc', 0.5)); stripe.position.y = h - 0.25; lev.add(stripe);
    put(lev, lx, ly, 0.3);
  }

  // ---------- screws: black cross-head screws on the top plate ----------
  const sc = P['top.screws']; if (sc) { const sm = solid(sc.color || '#0d0d0e', 0.45, 0.4), slot = solid('#020203', 0.9);
    for (const [x, y] of sc.centres) { const r = (sc.dia_mm || 6) / 2; const g = new THREE.Group(); const head = cyl(r, r, 0.5, sm, 32); head.position.y = 0.25; g.add(head);
      const dome = new THREE.Mesh(new THREE.SphereGeometry(r, 32, 8, 0, Math.PI * 2, 0, 0.42), sm); dome.scale.y = 0.35; dome.position.y = 0.5 - Math.cos(0.42) * r * 0.35; g.add(dome);
      for (const a of [0, Math.PI / 2]) { const s = box(r * 1.1, 0.25, 0.55, slot); s.rotation.y = a + 0.35; s.position.y = 0.72; g.add(s); } put(g, x, y, 0); } }

  // ---------- USB deck: two sliding covers (closed, as in the maker render) ----------
  const coverMat = solid('#1f2022', 0.5), ridgeMat = solid('#2a2b2e', 0.45);
  for (const [bx] of [[26.88], [72.72]]) {
    const cv = new THREE.Group(); const plate = rbox(31.2, 1.2, 19.2, 1.0, coverMat); cv.add(plate);
    const crease = box(30.2, 0.3, 0.5, ridgeMat); crease.position.set(0, 1.2, -1.5); cv.add(crease);
    const tab = rbox(10, 0.9, 2.2, 0.6, ridgeMat); tab.position.set(0, 1.2, 7.4); cv.add(tab);
    put(cv, bx, 36.8, -0.3);
  }

  // ---------- effects section: black gloss panel (window glass) ----------
  const gp = P['beat_fx.glass_panel']; if (gp) { const [x0, y0, x1, y1] = gp.rect; const glass = rbox(x1 - x0, 0.18, y1 - y0, gp.r || 2, std({ color: 0x020203, roughness: 0.75, metalness: 0, envMapIntensity: 0.0 }));
    put(glass, (x0 + x1) / 2, (y0 + y1) / 2, 0.03); }

  // ---------- X-PAD: a dark textured strip in a bevelled frame with a fine row of blue dots (replaces the engine's lit strip)
  const xp = C['beat_fx.x_pad']; if (xp) { removeAt(xp); const g = new THREE.Group(); const frame = rbox(xp.w + 0.6, 0.5, xp.d + 0.8, 0.8, solid('#2a2b2e', 0.4, 0.3)); g.add(frame);
    const strip = rbox(xp.w - 1.2, 0.08, xp.d - 2.6, 0.5, solid('#111216', 0.85)); strip.position.y = 0.5; g.add(strip);
    const dots = new THREE.InstancedMesh(new THREE.BoxGeometry(0.45, 0.05, 0.3), lit(xp.light || '#2a5cff', 0.9), 110); const m4 = new THREE.Matrix4();
    for (let i = 0; i < 110; i++) { m4.makeTranslation(-(xp.w - 4) / 2 + i * (xp.w - 4) / 109, 0.6, 0.3); dots.setMatrixAt(i, m4); } g.add(dots);
    for (let i = 0; i < 9; i++) { const t = box(0.25, 0.05, 1.4, solid('#5c5f66', 0.5)); t.position.set(-(xp.w - 8) / 2 + i * (xp.w - 8) / 8, 0.6, 2.4); g.add(t); }
    put(g, xp.x, xp.y, 0.05); }

  // ---------- COLOR knobs: brushed metal top
  for (const c of d.top_panel.controls) if (c.cap_metal) { const r = (c.dia || 14) / 2 * 0.66; const cap = cyl(r + 0.6, r + 0.6, 0.5, solid(c.cap_color || '#8d9096', 0.3, 0.85), 48); put(cap, c.x, c.y, (c.h || 18) + 0.05); }

  // ---------- fully lit keys (CUE A): keep the glowing cap bright and print the legend in dark ink (the engine dims the whole cap under its legend plane)
  const inkTex = (txt, w, dd) => { const k = 24, cv = document.createElement('canvas'); cv.width = Math.round(w * k); cv.height = Math.round(dd * k); const x = cv.getContext('2d');
    x.fillStyle = '#2a1404'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = `700 ${Math.round(dd * k * 0.42)}px Barlow, Arial, sans-serif`; x.fillText(txt, cv.width / 2, cv.height / 2 + 1);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
  for (const c of d.top_panel.controls) if (c.type === 'button' && /lit_full/.test(c.style || '') && c.cap_text) {
    for (const ch of panel.children) if (Math.abs(ch.position.x - X(c.x)) < 0.01 && Math.abs(ch.position.z - c.y) < 0.01) {
      const drop = []; ch.traverse((m) => { if (m.isMesh && m.material && m.material.transparent && m.geometry.type === 'PlaneGeometry') drop.push(m); }); drop.forEach((m) => m.parent.remove(m)); }
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(c.w - 0.6, c.d - 0.6), new THREE.MeshBasicMaterial({ map: inkTex(c.cap_text, c.w - 0.6, c.d - 0.6), transparent: true, depthWrite: false }));
    pl.rotation.x = -Math.PI / 2; put(pl, c.x, c.y, (c.h || 2) + 0.04); }

  // ---------- fader caps: a wide white stripe across the top, as on the maker render
  for (const c of d.top_panel.controls) if (c.cap && (c.type === 'channel_fader' || c.type === 'crossfader')) { const cp = c.cap, horiz = c.orientation === 'horizontal';
    const st = box(horiz ? 1.6 : cp.w * 0.92, 0.12, horiz ? cp.d * 0.92 : 1.6, solid('#f2f2f4', 0.35)); put(st, c.x, c.y, cp.h + 0.08); }

  // ---------- round keys: lit dots, lit rings, raised bezels ----------
  for (const c of d.top_panel.controls) {
    if (c.type !== 'button' || !c.dia) continue; const h = c.h || 2;
    if (c.led_dot) put(new THREE.Mesh(new THREE.CircleGeometry(c.led_dot.dia / 2, 32).rotateX(-Math.PI / 2), lit(c.led_dot.color, 1.4)), c.x, c.y, h + 0.04);
    if (c.ring && c.ring.dia) {
      const rd = c.ring.dia / 2; const isBezel = /bezel|#2a2a2c|#3a3a3c/.test((c.ring.note || '') + c.ring.color);
      if (isBezel || c.id === 'beat_fx.tap') put(ring(c.dia / 2 + 0.35, rd, isBezel ? 1.6 : 1.4, solid('#141416', 0.35, 0.2)), c.x, c.y, 0);   // raised black bezel
      if (!isBezel) { const ri = c.id === 'beat_fx.tap' ? [c.dia / 2 + 0.4, c.dia / 2 + 1.2] : [c.dia / 2 + 0.1, rd]; put(ring(ri[0], ri[1], 0.4, lit(c.ring.color, 1.3)), c.x, c.y, c.id === 'beat_fx.tap' ? 1.45 : 0.05); }
    }
  }

  // ---------- jacks: gold bushes on the 1/4 in headphone jacks; raised bezel of the mobile USB-A port ----------
  const gold = M.gold || solid('#d6b45c', 0.3, 1);
  const pa = C['phones_a.jack_quarter']; if (pa) put(ring(3.25, 4.6, 1.0, gold), pa.x, pa.y, 0.2);
  const ua = C['multi_io.usb_a']; if (ua) { const f = ua.frame; const bez = new THREE.Group(); const outer = rbox(f.w, 1.6, f.d, 2.0, solid('#121214', 0.4)); bez.add(outer);
    const inner = rbox(f.w - 4.0, 0.05, f.d - 4.0, 1.2, M.hole); inner.position.y = 1.6; bez.add(inner); put(bez, ua.x, ua.y, 0); }
  // front PHONES B 1/4 in jack bush (front face: x = u, z up)
  const pb = (d.front_panel.controls || []).find((c) => c.id === 'front.phones_b_quarter'); if (pb) { const m = ring(3.25, 4.6, 1.0, gold); m.rotation.x = Math.PI / 2; m.position.set(pb.x - W / 2, pb.z, D / 2 + 0.25); group.add(shadow(m)); }

  // ---------- screws on the front and side faces (photos)
  const faceScrew = (r) => { const g = new THREE.Group(); const sm = solid('#0d0d0e', 0.45, 0.4), sl = solid('#020203', 0.9);
    const head = cyl(r, r, 0.6, sm, 28); head.position.y = 0.3; g.add(head); for (const a of [0, Math.PI / 2]) { const s2 = box(r * 1.1, 0.2, 0.5, sl); s2.rotation.y = a + 0.4; s2.position.y = 0.62; g.add(s2); } return g; };
  for (const p of (d.front_panel.prints || [])) if (p.kind === 'screw_heads') for (const [u, z] of p.centres_uz) { const s2 = faceScrew(p.dia_mm / 2); s2.rotation.x = Math.PI / 2; s2.position.set(u - W / 2, z, D / 2); group.add(shadow(s2)); }
  for (const side of ['left', 'right']) for (const p of ((d[side + '_panel'] || {}).prints || [])) if (p.kind === 'screw_heads') for (const [y, z] of p.centres_yz) {
    const s2 = faceScrew(p.dia_mm / 2); s2.rotation.z = side === 'left' ? Math.PI / 2 : -Math.PI / 2; s2.position.set(side === 'left' ? -W / 2 : W / 2, z, y - D / 2); group.add(shadow(s2)); }

  // ---------- antenna, standing upright on the rear face (front and rear drawings, maker 3/4 render, real photos)
  const A = (d.body.antenna || {}); if (A.x !== undefined) {
    const zr = (A.z_mm && A.z_mm.v) || [53, 140.7], dr = (A.dia_mm && A.dia_mm.v) || [9.35, 7.9]; const yc = (A.y_centre_mm && A.y_centre_mm.v) || -8; const am = solid('#141416', 0.55), am2 = solid('#1c1d20', 0.4);
    const ant = new THREE.Group(); const L = zr[1] - zr[0] - dr[1] / 2;
    const rod = cyl(dr[1] / 2, dr[0] / 2, L * 0.62, am, 32); rod.position.y = zr[0] + L * 0.38 + L * 0.31; ant.add(rod);
    const base = cyl(dr[0] / 2, dr[0] / 2 + 0.3, L * 0.38, am, 32); base.position.y = zr[0] + L * 0.19; ant.add(base);
    for (let i = 0; i < 10; i++) { const rib = box(0.6, L * 0.3, 0.6, am2); const a = i / 10 * Math.PI * 2; rib.position.set(Math.cos(a) * (dr[0] / 2 + 0.05), zr[0] + L * 0.2, Math.sin(a) * (dr[0] / 2 + 0.05)); ant.add(rib); }
    const tip = new THREE.Mesh(new THREE.SphereGeometry(dr[1] / 2, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), am); tip.position.y = zr[1] - dr[1] / 2; ant.add(tip);
    const groove = ring(dr[1] / 2 - 0.2, dr[1] / 2 + 0.05, 0.5, solid('#3a3b3f', 0.4)); groove.position.y = zr[1] - 9.5; ant.add(groove);
    const hy = (A.hinge_y_mm && A.hinge_y_mm.v) || [-3.2, -13.2], az = (A.arm_z_mm && A.arm_z_mm.v) || [53, 62];
    const arm = box(dr[0], az[1] - az[0], Math.abs(yc) - Math.abs(hy[0]), am2); arm.position.set(0, (az[0] + az[1]) / 2, (Math.abs(yc) - Math.abs(hy[0])) / 2); ant.add(arm);
    const hinge = box(10, 16, Math.abs(hy[1] - hy[0]), am2); hinge.position.set(0, (az[0] + az[1]) / 2, Math.abs(yc) - (Math.abs(hy[0]) + Math.abs(hy[1])) / 2); ant.add(hinge);
    ant.position.set(A.x - W / 2, 0, -D / 2 + yc); group.add(shadow(ant));
  }
}
