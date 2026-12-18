// Builds a procedural three.js model of a device from its dossier.json. Units are mm, y is up, desk at y = 0.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { glowTexture, topTexture, faceTexture, jogTopTextures, jogDisplayTexture, labelTexture } from './textures.js';

const col = (h) => new THREE.Color(h);
const std = (o) => new THREE.MeshStandardMaterial(o);
const phys = (o) => new THREE.MeshPhysicalMaterial(o);

export function buildDevice(d) {
  const g = new THREE.Group(); const [W, D] = d.top_panel.size_mm; const TOP = d.body.measured.top_face_above_desk_mm.v; const FOOT = d.body.feet.height_mm.v;
  const X = (x) => x - W / 2, Z = (y) => y - D / 2;
  const M = {
    body: std({ color: 0x1c1d1f, roughness: 0.8, metalness: 0.1 }), cheek: std({ color: 0x1c1d1f, roughness: 0.6, metalness: 0.1 }),
    rubber: std({ color: 0x141415, roughness: 0.95 }), knob: std({ color: 0x1b1c1f, roughness: 0.85 }), knobRing: std({ color: 0x9a9da3, roughness: 0.45, metalness: 0.6 }),
    white: std({ color: 0xe9e9ec, roughness: 0.5 }), greyCap: std({ color: 0x6b6e74, roughness: 0.55 }), silver: std({ color: 0xc3c6cb, roughness: 0.28, metalness: 0.9 }),
    chrome: std({ color: 0xd8dade, roughness: 0.15, metalness: 1 }), black: std({ color: 0x0b0b0c, roughness: 0.6 }), gloss: std({ color: 0x030304, roughness: 0.6, metalness: 0.0 }),
    faderCap: std({ color: 0x232428, roughness: 0.6 }), alu: std({ color: 0x8d9096, roughness: 0.42, metalness: 0.85 }), gold: std({ color: 0xd9b45a, roughness: 0.3, metalness: 1 }),
  };
  const add = (mesh, sh = true) => { mesh.castShadow = sh; mesh.receiveShadow = true; g.add(mesh); return mesh; };
  const vivid = (hex) => { const c = col(hex), h = {}; c.getHSL(h); if (h.s > 0.12) c.setHSL(h.h, Math.min(1, h.s * 1.3), h.l * 0.9); return c; };
  const lit = (hex, k = 1.0) => std({ color: vivid(hex).multiplyScalar(0.12), emissive: vivid(hex), emissiveIntensity: 0.78 * Math.min(k, 1.6), roughness: 0.5, envMapIntensity: 0.25 });

  // ---------- chassis ----------
  const chassisH = TOP - FOOT;
  const core = add(new THREE.Mesh(new RoundedBoxGeometry(W - 6, chassisH - 0.2, D, 3, 1.2), M.body)); core.position.set(0, FOOT + chassisH / 2 - 0.1, 0);
  const topMat = std({ map: topTexture(d), roughness: 0.86, metalness: 0.0, envMapIntensity: 0.5 });
  const top = add(new THREE.Mesh(new THREE.PlaneGeometry(W, D), topMat), false); top.rotation.x = -Math.PI / 2; top.position.y = TOP + 0.02;
  for (const which of ['front', 'rear']) {
    const m = add(new THREE.Mesh(new THREE.PlaneGeometry(W, chassisH), std({ map: faceTexture(d, which), roughness: 0.86, metalness: 0.0, envMapIntensity: 0.5 })), false);
    m.position.set(0, FOOT + chassisH / 2, which === 'front' ? D / 2 + 0.05 : -D / 2 - 0.05); if (which === 'rear') m.rotation.y = Math.PI;
  }
  // end cheeks with ribs and front bumpers
  for (const s of [-1, 1]) {
    const cheek = add(new THREE.Mesh(new RoundedBoxGeometry(3.4, chassisH, D + 2, 2, 1), M.cheek)); cheek.position.set(s * (W / 2 - 2.3), FOOT + chassisH / 2, 0);
    for (let i = 0; i < 4; i++) { const rib = add(new THREE.Mesh(new RoundedBoxGeometry(2.4, 8.6, D - 20, 2, 0.6), M.cheek)); rib.position.set(s * (W / 2 - 1.25), FOOT + 9 + i * 11.5, -4); }
    const bump = add(new THREE.Mesh(new RoundedBoxGeometry(20, chassisH - 1, 18, 4, 4), M.cheek)); bump.position.set(s * (W / 2 - 10), FOOT + chassisH / 2 - 0.5, D / 2 + 7.5);
  }
  for (const f of d.body.feet.centres_mm) {
    const r = d.body.feet.diameter_mm.v / 2; const pts = [[0, 0], [r - 2, 0], [r, 2], [r, FOOT - 6], [r + 2.5, FOOT - 4], [r + 2.5, FOOT], [0, FOOT]].map(([a, b]) => new THREE.Vector2(a, b));
    const foot = add(new THREE.Mesh(new THREE.LatheGeometry(pts, 48), M.rubber)); foot.position.set(X(f.x), 0, Z(f.y));
  }

  // ---------- shared builders ----------
  const lathe = (pts, mat, seg = 40) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  function knobMesh(c) {
    const k = new THREE.Group(); const r = c.dia / 2, h = c.h; const s = c.style;
    if (s === 'encoder_small' || s === 'mini_joystick') { k.add(lathe([[0, 0], [r, 0], [r, h * 0.55], [r * 0.82, h - 1], [r * 0.6, h], [0, h]], M.knob, 24)); return k; }
    if (s === 'encoder_large') { k.add(lathe([[0, 0], [r + 1.2, 0], [r + 1.2, 1.5], [r, 2.5], [r * 0.9, h - 1.5], [r * 0.8, h], [0, h]], M.knob, 36)); return k; }
    const ring = s.includes('ring'); const rb = ring ? r - 1.4 : r;
    if (ring && s !== 'fx_led_ring') k.add(lathe([[0, 0], [r, 0], [r, 1.6], [rb, 2.2], [0, 2.2]], M.knobRing));
    if (s === 'fx_led_ring') { const lr = lathe([[c.ring_dia / 2 - 2.2, 0], [c.ring_dia / 2, 0], [c.ring_dia / 2, 0.6], [c.ring_dia / 2 - 2.2, 0.6]], lit(c.light, 1.4), 48); k.add(lr); }
    const body = lathe([[0, 0], [rb, 0], [rb, 2.5], [rb * 0.93, h * 0.55], [rb * 0.78, h - 1.2], [rb * 0.7, h], [0, h]], M.knob, 36); k.add(body);
    const capMat = s.includes('white') ? M.white : s.includes('grey') ? M.greyCap : s === 'blue_lit' || s === 'fx_led_ring' ? lit(c.light, 1.3) : M.white;
    if (s === 'fx_led_ring') { const t = lathe([[rb * 0.36, h], [rb * 0.66, h], [rb * 0.66, h + 0.3], [rb * 0.36, h + 0.3]], capMat, 36); k.add(t); }
    else if (s !== 'selector_pointer') { const cap = new THREE.Mesh(new THREE.CylinderGeometry(rb * 0.6, rb * 0.62, 0.8, 32), capMat); cap.position.y = h + 0.3; k.add(cap); }
    const stripe = new THREE.Mesh(new THREE.BoxGeometry(1.3, h - 2, 1.0), s === 'blue_lit' || s === 'fx_led_ring' ? lit(c.light, 1.3) : M.white); stripe.position.set(0, h / 2 + 1.2, -rb * 0.8); stripe.rotation.x = -0.12; k.add(stripe);
    const st2 = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.5, rb * 0.72), stripe.material); st2.position.set(0, h + 0.55, -rb * 0.36); k.add(st2);
    return k;
  }
  function capTextures(c) {
    if (c.style === 'framed') return labelTexture([c.cap_text === '>||' ? '▶ ❙❙' : c.cap_text], c.w, c.d, '#e8e8ea', '#202226', c.cap_text === '>||' ? 5.2 : 3.4, { color: c.light, w: 1.7 });
    if (c.cap_text) return labelTexture([c.cap_text], c.w, c.d, '#0c1630', c.light, 2.6);
    return null;
  }
  function place(obj, c, sh = true) { obj.position.set(X(c.x), TOP, Z(c.y)); obj.traverse((o) => { if (o.isMesh) { o.castShadow = sh; o.receiveShadow = true; } }); g.add(obj); return obj; }

  const padGlow = glowTexture();
  // ---------- top panel controls ----------
  for (const c of d.top_panel.controls) {
    if (c.type === 'button') {
      const tex = capTextures(c); const geo = new RoundedBoxGeometry(c.w, c.h, c.d, 3, Math.min(1.0, c.h / 2.2));
      let mat; if (tex) mat = std({ color: 0x222222, map: tex, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: 0.8, roughness: 0.5, envMapIntensity: 0.25 }); else { mat = lit(c.light, c.light === '#e2e0e0' ? 1.3 : 1.3); mat.emissiveMap = padGlow; }
      const m = new THREE.Mesh(geo, tex ? [M.black, M.black, mat, M.black, M.black, M.black] : mat); const o = new THREE.Group(); m.position.y = c.h / 2; o.add(m); place(o, c);
    } else if (c.type === 'performance_pad') {
      const pm = lit(c.photo_color, 1.55); pm.emissiveMap = padGlow; const m = new THREE.Mesh(new RoundedBoxGeometry(c.w, c.h, c.d, 3, 1.1), pm); m.position.y = c.h / 2; const o = new THREE.Group(); o.add(m); place(o, c);
    } else if (['knob', 'encoder', 'rotary_switch', 'joystick'].includes(c.type)) {
      const k = knobMesh(c); if (c.style === 'selector_pointer') k.rotation.y = c.id.includes('left') ? 0.35 : 0.25; place(k, c);
    } else if (c.type === 'jog_wheel') {
      const o = new THREE.Group(); const r0 = c.dia / 2, r1 = c.top_dia / 2, h = c.h;
      o.add(lathe([[r0 + 1.2, 0], [r0 + 1.2, 1.0], [r0, 1.6], [r0, 2.6], [r1 + 0.6, h - 0.4], [r1, h]], std({ color: 0x232427, roughness: 0.6, metalness: 0.3 }), 96));
      const [tc, tb] = jogTopTextures(c); const disc = new THREE.Mesh(new THREE.RingGeometry(c.hub_dia / 2, r1, 96, 1), std({ map: tc, bumpMap: tb, bumpScale: 0.8, roughness: 0.42, metalness: 0.0, envMapIntensity: 0.5 }));
      disc.rotation.x = -Math.PI / 2; disc.position.y = h; // planar uv for ring
      const uv = disc.geometry.attributes.uv, pos = disc.geometry.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, pos.getX(i) / (2 * r1) + 0.5, pos.getY(i) / (2 * r1) + 0.5); o.add(disc);
      const hub = new THREE.Mesh(new THREE.CylinderGeometry(c.hub_dia / 2, c.hub_dia / 2, 0.8, 64), M.gloss); hub.position.y = h + 0.2; o.add(hub);
      const dt = jogDisplayTexture(c.id.includes('right') ? 1 : 0); const scr = new THREE.Mesh(new THREE.CircleGeometry(c.display_dia / 2, 64), new THREE.MeshBasicMaterial({ map: dt, toneMapped: false })); scr.rotation.x = -Math.PI / 2; scr.position.y = h + 0.62; o.add(scr);
      // raised dots on the sloped ring: 4 rows, clustered in groups like the reference
      const rows = c.dimple_rows, per = 132; const dot = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 10, 8), std({ color: 0x8d9096, roughness: 0.32, metalness: 0.95, envMapIntensity: 1.0 }), rows * per); const mtx = new THREE.Matrix4(); let n = 0;
      for (let r = 0; r < rows; r++) for (let i = 0; i < per; i++) {
        const t = (r + 0.6) / (rows + 0.4); const rad = r0 - (r0 - r1) * t; const y = 2.6 + (h - 3.0) * t; const a = (i + (r % 2) * 0.5) / per * Math.PI * 2; const sz = [1.1, 1.0, 0.88, 0.76][r];
        mtx.compose(new THREE.Vector3(rad * Math.cos(a), y, rad * Math.sin(a)), new THREE.Quaternion(), new THREE.Vector3(sz, sz * 0.6, sz)); dot.setMatrixAt(n++, mtx);
      } o.add(dot); place(o, c);
    } else if (c.slot) {
      const o = new THREE.Group(); const cp = c.cap; let m;
      if (c.type === 'pitch_fader') {
        m = new THREE.Mesh(new RoundedBoxGeometry(cp.w, cp.h, cp.d, 3, 1.4), M.alu); m.position.y = cp.h / 2 + 1; o.add(m);
        const gr = new THREE.Mesh(new THREE.BoxGeometry(cp.w + 0.1, 1.2, 1.2), M.black); gr.position.y = cp.h + 0.6; o.add(gr);
        const st = new THREE.Mesh(new THREE.BoxGeometry(2, 2, 6), M.black); st.position.y = 1; o.add(st);
      } else {
        const horiz = c.orientation === 'horizontal'; m = new THREE.Mesh(new RoundedBoxGeometry(cp.w, cp.h, cp.d, 3, 1.2), M.faderCap); m.position.y = cp.h / 2 + 0.6; o.add(m);
        const ln = new THREE.Mesh(new THREE.BoxGeometry(horiz ? 1.2 : cp.w * 0.78, 0.4, horiz ? cp.d * 0.78 : 1.2), M.white); ln.position.y = cp.h + 0.65; o.add(ln);
      }
      const pos = { ...c }; if (c.type === 'channel_fader') pos.y = /ch[34]$/.test(c.id) ? c.scale.y1 : c.scale.y0; place(o, pos);
    } else if (c.type === 'paddle_lever') {
      const o = new THREE.Group(); const hs = new THREE.Mesh(new RoundedBoxGeometry(24, 5, 25, 3, 1.5), M.black); hs.position.y = 2.5; o.add(hs);
      const lev = new THREE.Mesh(new RoundedBoxGeometry(c.w, 12, c.d, 3, 1.2), M.alu); lev.position.y = 5 + 6; o.add(lev);
      const bar = new THREE.Mesh(new RoundedBoxGeometry(c.w * 0.62, 0.6, 1.6, 2, 0.3), lit('#35e0a0', 1.6)); bar.position.y = 17.1; o.add(bar);
      for (const dz of [-9.5, 9.5]) { const led = new THREE.Mesh(new THREE.CylinderGeometry(dz < 0 ? 0.6 : 0.9, 1, 0.3, 12), lit('#35e0a0', 1.4)); if (dz < 0) led.scale.x = 3.5; led.position.set(0, 5.1, dz); o.add(led); }
      place(o, c);
    } else if (c.type === 'display') {
      const o = new THREE.Group(); const lens = new THREE.Mesh(new THREE.BoxGeometry(c.w, 0.6, c.d), new THREE.MeshBasicMaterial({ color: 0x060607 })); lens.position.y = 0.3; o.add(lens); place(o, c, false);
      c.oleds.forEach((ol, i) => { const lines = c.style === 'oled_single' ? ['124.0   3/4   124.0', 'RESONANCE: MED'] : [['VOCAL', 'MELODY', 'BASS', 'DRUMS'][i], ['FX VOCAL ECHO', 'FX DRUMS ECHO', 'FX INST BRAKER', 'FX DRUMS BRAKER'][i]];
        const t = labelTexture(lines, ol.w, ol.d, '#f4f6ff', '#020203', 2.3); const m = new THREE.Mesh(new THREE.PlaneGeometry(ol.w, ol.d), new THREE.MeshBasicMaterial({ map: t, toneMapped: false })); m.rotation.x = -Math.PI / 2; m.position.set(X(ol.x), TOP + 0.66, Z(ol.y)); g.add(m); });
    } else if (c.type === 'led_meter') {
      const L = c.leds; (L.columns || [c.x]).forEach((cx) => { for (let i = 0; i < L.count; i++) { const m = new THREE.Mesh(new THREE.CylinderGeometry(L.dia / 2, L.dia / 2, 0.5, 14), lit(L.colors[i], 1.5)); m.position.set(X(cx), TOP + 0.2, Z(L.y0 + i * L.pitch)); g.add(m); } });
    } else if (c.type === 'switch') {
      const o = new THREE.Group(); const bat = new THREE.Mesh(new THREE.CapsuleGeometry(1.5, c.h - 1, 6, 12), M.chrome); bat.position.set(0, c.h / 2 + 0.5, -1.8); bat.rotation.x = -0.35; o.add(bat); place(o, c);
    }
  }
  // fader-plate screws
  for (const p of d.top_panel.panels_and_prints) if (p.screws) for (const [sx, sy] of p.screws) { const s = new THREE.Mesh(new THREE.CylinderGeometry(1.9, 1.9, 0.6, 16), std({ color: 0x2a2c30, roughness: 0.4, metalness: 0.8 })); s.position.set(X(sx), TOP + 0.1, Z(sy)); g.add(s); }

  // ---------- front and rear parts ----------
  const face = (which, c) => { const o = new THREE.Group(); o.position.set(X(c.x), c.z, which === 'front' ? D / 2 : -D / 2); o.rotation.x = which === 'front' ? Math.PI / 2 : -Math.PI / 2; g.add(o); return o; };
  const outY = (o, m, y) => { m.position.y = y; m.castShadow = true; o.add(m); };
  for (const which of ['front', 'rear']) for (const c of d[which + '_panel'].controls) {
    const o = face(which, c);
    const st = c.style || '';
    if (c.type === 'knob') { const p = c.protrude; outY(o, lathe([[0, 0], [c.dia / 2 + 1.6, 0], [c.dia / 2 + 1.6, 1.2], [c.dia / 2, 2], [c.dia / 2 * 0.86, p], [0, p]], M.knob, 28), 0); const s = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.5, c.dia * 0.42), M.white); s.position.set(0, p + 0.1, which === 'front' ? -c.dia * 0.2 : c.dia * 0.2); o.add(s); }
    else if (c.type === 'switch') { if (c.shape === 'toggle') { const b = new THREE.Mesh(new THREE.CapsuleGeometry(1.3, 6, 6, 12), M.chrome); b.position.y = 4; b.rotation.x = 0.3; o.add(b); const n = new THREE.Mesh(new THREE.CylinderGeometry(3, 3, 1.5, 6), M.chrome); o.add(n); } else { const w = Math.max(c.w, 6), h = c.hgt; const fr = new THREE.Mesh(new THREE.BoxGeometry(w + 2, 0.8, h + 2), M.black); o.add(fr); const nub = new THREE.Mesh(new THREE.BoxGeometry(2.2, 3.4, h * 0.6), M.white); nub.position.y = 1.2; o.add(nub); } }
    else if (st.startsWith('jack_6_35')) { outY(o, lathe([[4, 0], [c.dia / 2, 0], [c.dia / 2, 2.2], [4, 2.2]], M.chrome, 6), 0); const hole = new THREE.Mesh(new THREE.CylinderGeometry(3.3, 3.3, 2.3, 20), M.black); hole.position.y = 1; o.add(hole); }
    else if (st === 'jack_3_5') { outY(o, lathe([[1.8, 0], [c.dia / 2, 0], [c.dia / 2, 1.4], [1.8, 1.4]], M.chrome, 20), 0); const hole = new THREE.Mesh(new THREE.CylinderGeometry(1.8, 1.8, 1.5, 16), M.black); hole.position.y = 0.6; o.add(hole); }
    else if (st.startsWith('rca')) { outY(o, lathe([[2.2, 0], [c.dia / 2, 0], [c.dia / 2, 1.5], [3.4, 1.5], [3.4, 8], [2.2, 8]], st.includes('red') ? std({ color: 0xd8342c, roughness: 0.5 }) : M.white, 24), 0); const pin = lathe([[2.4, 0], [3.3, 0], [3.3, 9], [2.4, 9]], M.chrome, 20); o.add(pin); const hole = new THREE.Mesh(new THREE.CylinderGeometry(2.3, 2.3, 8, 16), M.black); hole.position.y = 4; o.add(hole); }
    else if (st.startsWith('xlr') || st.startsWith('combo')) { outY(o, lathe([[8.2, 0], [c.dia / 2, 0], [c.dia / 2, 0.9], [9.6, 1.3], [8.2, 1.3]], std({ color: 0x151617, roughness: 0.45, metalness: 0.4 }), 40), 0); const well = new THREE.Mesh(new THREE.CylinderGeometry(8.2, 8.2, 0.6, 32), M.black); well.position.y = 0.2; o.add(well);
      if (st.startsWith('xlr')) for (const [px, pz] of [[-3.4, -1.5], [3.4, -1.5], [0, 3.4]]) { const pin = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.9, 3, 10), M.gold); pin.position.set(px, 1.2, pz); o.add(pin); } else { const j = new THREE.Mesh(new THREE.CylinderGeometry(3.3, 3.3, 0.8, 20), std({ color: 0x000000 })); j.position.y = 0.4; o.add(j); for (const [px, pz] of [[-4.6, -2.2], [4.6, -2.2], [0, 5]]) { const pin = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.0, 0.9, 10), std({ color: 0x000000 })); pin.position.set(px, 0.4, pz); o.add(pin); } }
      for (const [sx, sz] of [[-9.5, -9.5], [9.5, 9.5]]) { const sc = new THREE.Mesh(new THREE.CylinderGeometry(2.2, 2.2, 1.2, 14), std({ color: 0x3a3c40, roughness: 0.35, metalness: 0.9 })); sc.position.set(sx, 0.6, sz); o.add(sc); } }
    else if (st.startsWith('usb')) { const fr = new THREE.Mesh(new THREE.BoxGeometry(c.w, 1.0, c.hgt), M.chrome); o.add(fr); const ins = new THREE.Mesh(new THREE.BoxGeometry(c.w - 3, 1.2, c.hgt - 3.4), std({ color: 0xe8842a, roughness: 0.5 })); ins.position.y = 0.2; o.add(ins); }
    else if (st === 'iec_c14') { const fl = new THREE.Mesh(new RoundedBoxGeometry(c.flange_w, 1.2, c.hgt + 2, 2, 0.5), std({ color: 0x0d0d0e, roughness: 0.45 })); o.add(fl); const well = new THREE.Mesh(new THREE.BoxGeometry(c.w - 4, 1.4, c.hgt - 5), M.black); well.position.y = 0.2; o.add(well); for (const [px, pz] of [[-6.5, 2], [6.5, 2], [0, -3]]) { const pin = new THREE.Mesh(new THREE.BoxGeometry(1, 2, 3.6), M.chrome); pin.position.set(px, 1, pz); o.add(pin); } for (const sx of [-20, 20]) { const sc = new THREE.Mesh(new THREE.CylinderGeometry(2.3, 2.3, 1.6, 14), std({ color: 0x3a3c40, roughness: 0.35, metalness: 0.9 })); sc.position.set(sx, 0.6, 0); o.add(sc); } }
    else if (st.startsWith('round_push')) { outY(o, lathe([[5.2, 0], [c.dia / 2, 0], [c.dia / 2, 1.6], [5.2, 2.2]], M.chrome, 32), 0); const b = new THREE.Mesh(new THREE.CylinderGeometry(5.2, 5.2, 1.6, 24), std({ color: 0x3a3c40, roughness: 0.35, metalness: 0.8 })); b.position.y = 0.8; o.add(b); }
    else if (st.startsWith('ground')) { outY(o, lathe([[0, 0], [c.dia / 2, 0], [c.dia / 2, c.protrude], [0, c.protrude]], M.chrome, 18), 0); }
  }
  g.userData = { W, D, TOP };
  return g;
}
