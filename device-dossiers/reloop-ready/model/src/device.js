// Builds a procedural three.js model of a compact two-deck controller from its dossier.json.
// Units are mm, y is up, the desk is y = 0. Panel x runs right, panel y runs toward the DJ (+z here).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const std = (o) => new THREE.MeshStandardMaterial(o);
const tex = (url, srgb = true) => { const t = new THREE.TextureLoader().load(url); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };

function roundedRectShape(w, d, r) { // centred, in the xy plane
  const s = new THREE.Shape(); const x0 = -w / 2, y0 = -d / 2, x1 = w / 2, y1 = d / 2;
  s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0); s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2);
  s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI); s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, Math.PI * 1.5); return s;
}
// a rounded-rectangle tube that changes inset with height (the shell's draft), closed at the bottom
function loftShell(W, D, r, profile, seg = 8) {
  const ring = (inset) => { const w = W - 2 * inset, d = D - 2 * inset, rr = Math.max(0.4, r - inset * 0.5); const pts = [];
    const corners = [[w / 2 - rr, -d / 2 + rr, -Math.PI / 2], [w / 2 - rr, d / 2 - rr, 0], [-w / 2 + rr, d / 2 - rr, Math.PI / 2], [-w / 2 + rr, -d / 2 + rr, Math.PI]];
    for (const [cx, cz, a0] of corners) for (let i = 0; i <= seg; i++) { const a = a0 + (i / seg) * Math.PI / 2; pts.push([cx + rr * Math.cos(a), cz + rr * Math.sin(a)]); }
    return pts; };
  const rings = profile.map(([y, inset]) => ring(inset).map(([x, z]) => [x, y, z])); const n = rings[0].length; const pos = [], idx = [];
  rings.forEach((rg) => rg.forEach((p) => pos.push(...p)));
  for (let k = 0; k < rings.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = (k + 1) * n + i, e = (k + 1) * n + (i + 1) % n; idx.push(a, b, c, b, e, c); }
  const last = rings.length - 1, cIdx = pos.length / 3; const by = rings[last][0][1]; pos.push(0, by, 0);
  for (let i = 0; i < n; i++) idx.push(last * n + i, cIdx, last * n + (i + 1) % n);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
}

export function buildDevice(d, A) {
  const g = new THREE.Group(); const [W, D] = d.top_panel.size_mm; const TOP = d.body.measured.top_face_above_desk_mm.v;
  const X = (x) => x - W / 2, Z = (y) => y - D / 2;
  const BODY = 0x161618;
  const M = {
    body: std({ color: BODY, roughness: 0.82, metalness: 0.05 }), lip: std({ color: 0x18181a, roughness: 0.7, metalness: 0.05 }),
    rubber: std({ color: 0x0e0e0f, roughness: 0.95 }), knob: std({ color: 0x18191b, roughness: 0.62 }), knobTop: std({ color: 0x1d1e21, roughness: 0.48 }),
    white: std({ color: 0xeeeef0, roughness: 0.5 }), black: std({ color: 0x060607, roughness: 0.7 }), hole: std({ color: 0x050506, roughness: 0.9 }),
    chrome: std({ color: 0xc9ccd1, roughness: 0.25, metalness: 0.95 }), nickel: std({ color: 0xb4b7bc, roughness: 0.35, metalness: 0.9 }),
    faderCap: std({ color: 0x1b1c1f, roughness: 0.55 }), jog: std({ color: 0x141416, roughness: 0.5, metalness: 0.15 }), keyCap: std({ color: 0x111113, roughness: 0.55 }),
  };
  const add = (m, sh = true) => { m.castShadow = sh; m.receiveShadow = true; g.add(m); return m; };
  const lathe = (pts, mat, seg = 48) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const vivid = (hex) => { const c = new THREE.Color(hex), h = {}; c.getHSL(h); if (h.s > 0.12) c.setHSL(h.h, Math.min(1, h.s * 1.25), h.l * 0.92); return c; };
  const glow = (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 128; const x = cv.getContext('2d'); const gr = x.createRadialGradient(64, 64, 8, 64, 64, 96);
    gr.addColorStop(0, '#ffffff'); gr.addColorStop(0.6, '#dcdcdc'); gr.addColorStop(1, '#8c8c8c'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; })();

  // ---------- body: top plate with a rounded lip over a drafted lower shell ----------
  const prof = d.body.measured.wall_draft_mm; const lip = d.body.measured.top_plate_lip_mm; const r = d.body.silhouette_top.corner_radius_mm.v;
  const shellProfile = [[lip.z0, 0.25], [prof.at_z[1], prof.inset[1]], [prof.at_z[2] + 0.35, prof.inset[1] + 0.6], [prof.at_z[2], prof.inset[2]]];
  add(new THREE.Mesh(loftShell(W, D, r, shellProfile), M.body));
  const bev = 0.9; const lipGeo = new THREE.ExtrudeGeometry(roundedRectShape(W - 2 * bev, D - 2 * bev, r - bev), { depth: lip.z1 - lip.z0 - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 4, curveSegments: 12 });
  lipGeo.rotateX(-Math.PI / 2); const lipM = add(new THREE.Mesh(lipGeo, M.lip)); lipM.position.y = lip.z0 + bev;
  // printed top face (rounded outline, UVs from position)
  const topGeo = new THREE.ShapeGeometry(roundedRectShape(W - 2 * bev, D - 2 * bev, r - bev), 12); const uv = topGeo.attributes.uv, tp = topGeo.attributes.position;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, tp.getX(i) / W + 0.5, tp.getY(i) / D + 0.5);
  topGeo.rotateX(-Math.PI / 2); const topM = add(new THREE.Mesh(topGeo, std({ map: tex(A.top), roughness: 0.84, metalness: 0.0 })), false); topM.position.y = TOP + 0.01;
  // end faces with their printed legends and I/O wells, leaning with the wall draft
  const tilt = Math.atan2(prof.inset[1] - 0.25, lip.z0 - prof.at_z[1]);
  for (const side of [-1, 1]) { // the face texture spans z 1.0 to 25.5; the flat wall runs from z 1.9 up to the lip
    const h = lip.z0 - prof.at_z[1], full = lip.z0 - prof.at_z[2]; const t = tex(side < 0 ? A.left : A.right);
    t.repeat.set((D - 2 * r) / D, h / full); t.offset.set(r / D, (prof.at_z[1] - prof.at_z[2]) / full);
    const pl = add(new THREE.Mesh(new THREE.PlaneGeometry(D - 2 * r, h / Math.cos(tilt)), std({ map: t, roughness: 0.82 })), false);
    pl.rotation.order = 'YXZ'; pl.rotation.y = side * Math.PI / 2; pl.rotation.x = tilt;
    const midInset = 0.25 + Math.tan(tilt) * h / 2; pl.position.set(side * (W / 2 - midInset + 0.08), prof.at_z[1] + h / 2, 0);
  }
  // feet
  const F = d.body.feet; for (const f of F.centres_mm) { const m = add(new THREE.Mesh(new RoundedBoxGeometry(F.size_mm.v[0], F.height_mm.v + 0.4, F.size_mm.v[1], 2, 0.4), M.rubber)); m.position.set(X(f.x), (F.height_mm.v - 0.4) / 2, Z(f.y)); }

  // ---------- shared parts ----------
  const place = (o, x, y, sh = true) => { o.position.set(X(x), TOP, Z(y)); o.traverse((m) => { if (m.isMesh) { m.castShadow = sh; m.receiveShadow = true; } }); g.add(o); return o; };
  const holeUnder = (c) => { // the dark gap around a key in its panel hole
    const hw = (c.hole ? c.hole.w : (c.hole_dia || c.w + 0.8)), hd = (c.hole ? c.hole.d : (c.hole_dia || c.d + 0.8));
    const geo = c.dia ? new THREE.CircleGeometry(c.hole_dia / 2, 40) : new THREE.ShapeGeometry(roundedRectShape(hw, hd, 1.2)); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, M.hole); m.position.set(X(c.x), TOP + 0.02, Z(c.y)); m.receiveShadow = true; g.add(m); };
  const capMat = (key) => { const t = tex(A.caps[key]); return std({ color: 0x1a1a1c, map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: 0.85, roughness: 0.5 }); };
  const ribs = (rad, y0, y1, n, mat, w = 0.55) => { const geo = new THREE.BoxGeometry(w, y1 - y0, 0.55); const im = new THREE.InstancedMesh(geo, mat, n); const m4 = new THREE.Matrix4();
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; m4.makeRotationY(-a); m4.setPosition(rad * Math.cos(a), (y0 + y1) / 2, rad * Math.sin(a)); im.setMatrixAt(i, m4); } return im; };

  function knob(c) { // ribbed black knob with a skirt and a white pointer line on the top
    const o = new THREE.Group(); const r0 = c.dia / 2, h = c.h, sk = (c.skirt_dia || c.dia + 1.2) / 2; const wide = c.style === 'knob_pointer_skirt';
    o.add(lathe(wide ? [[0, 0], [sk, 0], [sk, 1.1], [sk - 0.6, 1.9], [r0, 2.4], [0, 2.4]] : [[0, 0], [sk, 0], [sk, 1.4], [r0 + 0.1, 2.0], [0, 2.0]], M.knob, 56));
    o.add(lathe([[0, 1.9], [r0 - 0.15, 1.9], [r0 - 0.15, h - 1.6], [r0 - 0.7, h - 0.35], [r0 - 1.3, h], [0, h]], M.knob, 56));
    o.add(ribs(r0 - 0.2, 2.6, h - 1.8, 30, M.knob));
    const top = new THREE.Mesh(new THREE.CylinderGeometry(r0 - 1.3, r0 - 1.3, 0.05, 40), M.knobTop); top.position.y = h + 0.01; o.add(top);
    const ln = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.3, r0 - 0.6), M.white); ln.position.set(0, h + 0.05, -(r0 - 0.6) / 2 - 0.3); o.add(ln);
    const ln2 = new THREE.Mesh(new THREE.BoxGeometry(0.9, h * 0.45, 0.3), M.white); ln2.position.set(0, h - h * 0.24, -(r0 - 0.05)); o.add(ln2);
    return o;
  }
  function encoder(c) { // knurled push encoder, no pointer
    const o = new THREE.Group(); const r0 = c.dia / 2, h = c.h; const big = c.style === 'encoder_large';
    if (!big) o.add(lathe([[0, 0], [c.skirt_dia / 2, 0], [c.skirt_dia / 2, 1.4], [r0, 2.0], [0, 2.0]], M.knob, 48));
    else o.add(lathe([[0, 0], [c.ring_dia / 2, 0], [c.ring_dia / 2, 1.0], [r0, 1.6], [0, 1.6]], M.knob, 64));
    o.add(lathe([[0, 1.5], [r0 - 0.2, 1.5], [r0 - 0.2, h - 1.4], [r0 - 0.8, h - 0.3], [r0 - 1.4, h], [0, h]], M.knob, 64));
    o.add(ribs(r0 - 0.25, 2.2, h - 1.5, big ? 48 : 30, M.knob, big ? 0.6 : 0.55));
    const top = new THREE.Mesh(new THREE.CylinderGeometry(r0 - 1.4, r0 - 1.4, 0.05, 48), std({ color: big ? 0x101012 : 0x1d1e21, roughness: 0.4 })); top.position.y = h + 0.01; o.add(top);
    return o;
  }
  function scallopBump() { // bump map for the jog's sloped wall: 15 oval finger scallops
    const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 128; const x = cv.getContext('2d'); x.fillStyle = '#ffffff'; x.fillRect(0, 0, 1024, 128);
    for (let i = 0; i < 15; i++) { const cx = (i + 0.5) / 15 * 1024; for (const dx of [-1024, 0, 1024]) { const gr = x.createRadialGradient(cx + dx, 64, 2, cx + dx, 64, 30); gr.addColorStop(0, '#202020'); gr.addColorStop(0.8, '#bdbdbd'); gr.addColorStop(1, '#ffffff');
      x.save(); x.translate(cx + dx, 64); x.scale(1, 1.55); x.translate(-(cx + dx), -64); x.fillStyle = gr; x.beginPath(); x.arc(cx + dx, 64, 30, 0, 7); x.fill(); x.restore(); } }
    const t = new THREE.CanvasTexture(cv); return t; }
  const scallops = scallopBump();
  function jog(c) {
    const o = new THREE.Group(); const R0 = c.ring_outer_dia / 2, R1 = c.dia / 2, RT = c.top_dia / 2, h = c.h;
    // fixed ring in the panel recess, then the platter: sloped scalloped wall up to a flat top
    o.add(lathe([[c.recess_dia / 2, 0.0], [c.recess_dia / 2, 0.15], [R0 + 0.3, 0.15], [R0, 0.6], [R0 - 0.3, 0.6], [R0 - 0.3, 0.05]], M.black, 120));
    const wallPts = [[R1, 0.6], [R1 - 0.2, 1.4], [RT + 1.4, h - 1.0], [RT + 0.5, h - 0.25], [RT, h]];
    const wall = lathe(wallPts, std({ color: 0x18181a, roughness: 0.45, metalness: 0.1, bumpMap: scallops, bumpScale: 1.6 }), 180); wall.rotation.y = c.x > 150 ? 0.2 : 0; o.add(wall);
    const top = new THREE.Mesh(new THREE.CircleGeometry(RT, 120), std({ map: tex(A.jog), roughness: 0.42, metalness: 0.0, transparent: true }));
    top.rotation.x = -Math.PI / 2; top.position.y = h + 0.02; o.add(top);
    return o;
  }
  function finCap(cp, horizontal) { // tall fin cap: wide at the stem, narrowing to a ridge with a white index line
    const o = new THREE.Group(); const L = horizontal ? cp.d : cp.w, T = horizontal ? cp.w : cp.d; const sh = new THREE.Shape();
    sh.moveTo(-T / 2, 4.5); sh.lineTo(T / 2, 4.5); sh.lineTo(T / 2 - 0.6, cp.h - 3.5); sh.quadraticCurveTo(T / 2 - 1.2, cp.h, T / 2 - 2.6, cp.h);
    sh.lineTo(-T / 2 + 2.6, cp.h); sh.quadraticCurveTo(-T / 2 + 1.2, cp.h, -T / 2 + 0.6, cp.h - 3.5); sh.closePath();
    const geo = new THREE.ExtrudeGeometry(sh, { depth: L - 1.2, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.5, bevelSegments: 3, curveSegments: 8 }); geo.translate(0, 0, -(L - 1.2) / 2);
    const m = new THREE.Mesh(geo, M.faderCap); m.rotation.y = horizontal ? 0 : Math.PI / 2; o.add(m);
    const ln = new THREE.Mesh(new THREE.BoxGeometry(horizontal ? 1.0 : L * 0.86, 0.3, horizontal ? L * 0.86 : 1.0), M.white); ln.position.y = cp.h + 0.56; o.add(ln);
    const stem = new THREE.Mesh(new THREE.BoxGeometry(horizontal ? 6 : 2.2, 4.6, horizontal ? 2.2 : 6), M.black); stem.position.y = 2.3; o.add(stem);
    return o;
  }
  function pitchCap(cp) { // long flat cap with a stepped top and a white centre line
    const o = new THREE.Group(); const b = new THREE.Mesh(new RoundedBoxGeometry(cp.w, cp.h - 3.5, cp.d, 3, 1.2), M.faderCap); b.position.y = 3.5 + (cp.h - 3.5) / 2; o.add(b);
    const st = new THREE.Mesh(new RoundedBoxGeometry(cp.w - 1.6, 1.4, cp.d * 0.42, 2, 0.5), M.faderCap); st.position.set(0, cp.h + 0.4, 0); o.add(st);
    const ln = new THREE.Mesh(new THREE.BoxGeometry(cp.w + 0.05, 0.6, 1.0), M.white); ln.position.y = cp.h - 1.6; ln.position.z = 0; o.add(ln);
    const ln2 = new THREE.Mesh(new THREE.BoxGeometry(cp.w - 1.7, 0.2, 0.9), M.white); ln2.position.y = cp.h + 1.12; o.add(ln2);
    const stem = new THREE.Mesh(new THREE.BoxGeometry(2.2, 3.6, 6), M.black); stem.position.y = 1.8; o.add(stem);
    return o;
  }
  const slotMesh = (s) => { const vert = 'x' in s; const len = vert ? s.y1 - s.y0 : s.x1 - s.x0; const geo = new THREE.ShapeGeometry(roundedRectShape(vert ? s.w : len, vert ? len : s.w, s.w / 2 - 0.05)); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, M.hole); m.position.set(X(vert ? s.x : (s.x0 + s.x1) / 2), TOP + 0.03, Z(vert ? (s.y0 + s.y1) / 2 : s.y)); g.add(m); };

  // ---------- top panel ----------
  for (const p of d.top_panel.panels_and_prints) if (p.kind === 'recess_ring') { const m = new THREE.Mesh(new THREE.RingGeometry(p.r0, p.r1, 120), M.hole); m.rotation.x = -Math.PI / 2; m.position.set(X(p.centre[0]), TOP + 0.02, Z(p.centre[1])); g.add(m); }
  for (const c of d.top_panel.controls) {
    const key = c.id.split('.')[1];
    if (c.type === 'button' && c.w) {
      holeUnder(c); const mat = capMat(A.caps[key] ? key : key.replace(/_\d$/, ''));
      const m = new THREE.Mesh(new RoundedBoxGeometry(c.w, c.h, c.d, 3, 0.55), [M.keyCap, M.keyCap, mat, M.keyCap, M.keyCap, M.keyCap]); m.position.y = c.h / 2; const o = new THREE.Group(); o.add(m); place(o, c.x, c.y);
    } else if (c.type === 'button') { // round lit cue key
      holeUnder(c); const mat = capMat(A.caps[key] ? key : 'cue_1'); const m = new THREE.Mesh(new THREE.CylinderGeometry(c.dia / 2, c.dia / 2, c.h, 40), M.keyCap);
      m.position.y = c.h / 2; const o = new THREE.Group(); o.add(m);
      const face = new THREE.Mesh(new THREE.CircleGeometry(c.dia / 2, 40), mat); face.rotation.x = -Math.PI / 2; face.position.y = c.h + 0.01; o.add(face); place(o, c.x, c.y);
    } else if (c.type === 'performance_pad') {
      holeUnder(c); const col = vivid(c.photo_color); const pm = std({ color: col.clone().multiplyScalar(0.25), emissive: col, emissiveIntensity: 1.05, emissiveMap: glow, roughness: 0.55 });
      const m = new THREE.Mesh(new RoundedBoxGeometry(c.w, c.h, c.d, 3, c.corner_r * 0.8), pm); m.position.y = c.h / 2; const o = new THREE.Group(); o.add(m); place(o, c.x, c.y);
    } else if (c.type === 'knob') place(knob(c), c.x, c.y);
    else if (c.type === 'encoder') place(encoder(c), c.x, c.y);
    else if (c.type === 'jog_wheel') place(jog(c), c.x, c.y);
    else if (c.slot) {
      slotMesh(c.slot); const o = c.type === 'pitch_fader' ? pitchCap(c.cap) : finCap(c.cap, c.orientation === 'horizontal'); place(o, c.x, c.y);
    }
  }

  // ---------- end faces: I/O ----------
  const wallAt = (z) => Math.tan(tilt) * (lip.z0 - z) + 0.25 - 0.08; // inset of the wall surface at height z
  for (const side of ['left', 'right']) for (const c of d[side + '_panel'].controls) {
    const s = side === 'left' ? -1 : 1; const o = new THREE.Group(); const st = c.style; const base = W / 2 - wallAt(c.z) + 0.02; // wells are drawn on the face texture
    o.position.set(s * base, c.z, Z(c.y)); o.rotation.z = -s * Math.PI / 2; g.add(o); // local +y points out of the face
    const out = (m, y) => { m.position.y = y; m.castShadow = true; o.add(m); return m; };
    if (st === 'side_knob_pointer') { const p = c.protrude + (W / 2 - base); out(lathe([[0, 0], [c.dia / 2 + 0.6, 0], [c.dia / 2 + 0.6, 1.4], [c.dia / 2, 2.0], [c.dia / 2, p - 1.0], [c.dia / 2 - 0.8, p], [0, p]], M.knob, 40), 0);
      o.add(Object.assign(ribs(c.dia / 2 - 0.1, 2.6, p - 1.2, 24, M.knob, 0.5), {})); const ln = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.3, c.dia / 2 - 0.8), M.white); ln.position.set(-(c.dia / 2 - 0.8) / 2 - 0.4, p + 0.02, 0); ln.rotation.y = Math.PI / 2; o.add(ln); }
    else if (st.startsWith('rca')) { const ring = st.includes('red') ? std({ color: 0xc8302a, roughness: 0.45 }) : std({ color: 0xe4e4e6, roughness: 0.45 });
      out(lathe([[3.0, 0], [c.dia / 2, 0], [c.dia / 2, 1.2], [3.0, 1.2]], ring, 40), 0.0); out(lathe([[2.4, 0], [c.sleeve_dia / 2 - 0.6, 0], [c.sleeve_dia / 2 - 0.6, c.protrude + 1.4], [2.4, c.protrude + 1.4]], M.nickel, 32), 0);
      out(new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.4, 0.2, 20), M.black), c.protrude + 1.3); out(new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.7, 0.3, 10), M.nickel), c.protrude + 1.4); }
    else if (st === 'jack_3_5') { out(lathe([[1.75, 0], [c.dia / 2, 0], [c.dia / 2, 1.0], [1.75, 1.0]], std({ color: 0x1a1a1c, roughness: 0.4 }), 32), 0.4); out(new THREE.Mesh(new THREE.CylinderGeometry(1.75, 1.75, 0.2, 20), M.black), 1.3); }
    else if (st === 'usb_b') { const bz = new THREE.Mesh(new RoundedBoxGeometry(c.hgt, 1.2, c.w, 2, 0.6), std({ color: 0x1a1a1c, roughness: 0.6 })); out(bz, 0.6);
      const sh = new THREE.Mesh(new THREE.BoxGeometry(c.opening.hgt + 0.8, 1.4, c.opening.w + 0.8), M.chrome); out(sh, 0.9); const ins = new THREE.Mesh(new THREE.BoxGeometry(c.opening.hgt - 3.2, 1.5, c.opening.w - 3.0), std({ color: 0xf2f2f2, roughness: 0.6 })); out(ins, 1.0); }
    else if (st === 'usb_a') { const sh = new THREE.Mesh(new THREE.BoxGeometry(c.opening.hgt + 0.6, 1.4, c.opening.w + 0.6), M.chrome); out(sh, 0.8); const hole = new THREE.Mesh(new THREE.BoxGeometry(c.opening.hgt - 0.4, 1.45, c.opening.w - 0.4), M.black); out(hole, 0.85);
      const tng = new THREE.Mesh(new THREE.BoxGeometry(1.8, 1.5, c.opening.w - 1.6), std({ color: 0xf2f2f2, roughness: 0.6 })); tng.position.x = s < 0 ? 0.9 : -0.9; out(tng, 0.9); }
    else if (st === 'slide_2pos') { const fr = new THREE.Mesh(new THREE.BoxGeometry(c.hgt, 0.8, c.w), M.black); out(fr, 0.4); const lever = new THREE.Mesh(new RoundedBoxGeometry(2.6, c.protrude + 0.8, 2.0, 2, 0.4), M.black); lever.position.z = -c.w * 0.25 * s; out(lever, 0.8 + c.protrude / 2); }
  }
  g.userData = { W, D, TOP };
  return g;
}
