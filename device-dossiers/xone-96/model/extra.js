// Shapes the engine does not draw yet for the 6-channel analogue club mixer. Everything is read from dossier.json.
// - diagonal vent slots on the front and on the right end (body.vents)
// - chicken-head selector knobs with a red stripe (rotary_switch with shape "chicken_head" and a "bar")
// - lit or dark rings round the big round keys (button.ring_light) and printed / lit marks on key caps (button.cap_marks)
// - three-position bat toggles standing upright in the centre position (switch.position "centre")
// - unlit LED segments drawn as dark lenses instead of tinted
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const C = d.top_panel.controls; const B = d.body;
  const findAt = (c) => panel.children.find((o) => Math.abs(o.position.x - X(c.x)) < 1e-3 && Math.abs(o.position.z - c.y) < 1e-3 && Math.abs(o.position.y - (c.base_z || 0)) < 1e-3);
  const shadow = (m) => { m.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  const stadium = (len, w) => { const s = new THREE.Shape(); const r = w / 2, L = Math.max(0, len - w) / 2; s.moveTo(-L, -r); s.lineTo(L, -r); s.absarc(L, 0, r, -Math.PI / 2, Math.PI / 2); s.lineTo(-L, r); s.absarc(-L, 0, r, Math.PI / 2, Math.PI * 1.5); return s; };
  const holeMat = new THREE.MeshStandardMaterial({ color: 0x030304, roughness: 0.95 });

  // ---------- vent slots ----------
  // each slot: two end points of its straight centre line [u0, z0, u1, z1]; the slot adds w/2 round ends
  const slot = (a, w) => { const du = a[2] - a[0], dz = a[3] - a[1]; const len = Math.hypot(du, dz) + w; const g = new THREE.ShapeGeometry(stadium(len, w), 6);
    g.rotateZ(Math.atan2(dz, du)); g.translate((a[0] + a[2]) / 2, (a[1] + a[3]) / 2, 0); return g; };
  const V = B.vents || {};
  if (V.front) for (const a of V.front.slots_xz) { const m = new THREE.Mesh(slot(a, V.front.width_mm || 2.6), holeMat); // u = x, z up
    m.position.set(-W / 2, 0, D / 2 + 0.12); group.add(m); }
  if (V.right) for (const a of V.right.slots_uz_from_front) { const m = new THREE.Mesh(slot(a, V.right.width_mm || 2.6), holeMat); // u from the front edge
    m.rotation.y = Math.PI / 2; m.position.set(W / 2 + 0.12, 0, D / 2); group.add(m); }

  // ---------- chicken-head selectors ----------
  for (const c of C.filter((c) => c.type === 'rotary_switch' && c.shape === 'chicken_head')) {
    const o = findAt(c); if (o) { o.clear(); o.rotation.set(0, 0, 0); } // the engine knob turned the group by angle_deg; the bar below carries the angle
    const host = o || new THREE.Group(); if (!o) { host.position.set(X(c.x), 0, c.y); panel.add(host); }
    const b = c.bar || { len: 16.5, w: 5.6, h: 4.5 }; const h = c.h || 11.7; const r = (c.skirt_dia || c.dia) / 2;
    const body = K.solid('#141416', 0.55);
    const skirt = new THREE.Mesh(new THREE.CylinderGeometry(r - 0.4, r, 3.2, 40), body); skirt.position.y = 1.6; host.add(skirt);
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.62, r * 0.7, h - 3.2, 32), body); hub.position.y = 3.2 + (h - 3.2) / 2; host.add(hub);
    // the bar: a tapered fin, wide at the pointer end, rounded at the tail
    const sh = new THREE.Shape(); const L = b.len, w0 = b.w, w1 = b.w * 0.72;
    sh.moveTo(-L * 0.38, -w1 / 2); sh.lineTo(L * 0.5 - w0 / 2, -w0 / 2); sh.absarc(L * 0.5 - w0 / 2, 0, w0 / 2, -Math.PI / 2, Math.PI / 2); sh.lineTo(-L * 0.38, w1 / 2); sh.absarc(-L * 0.38, 0, w1 / 2, Math.PI / 2, Math.PI * 1.5);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: b.h - 0.8, bevelEnabled: true, bevelThickness: 0.4, bevelSize: 0.5, bevelSegments: 3, curveSegments: 14 });
    geo.rotateX(-Math.PI / 2); const fin = new THREE.Mesh(geo, body); fin.position.y = h - b.h + 0.4; // fin x runs toward the pointer end
    const stripe = new THREE.Mesh(new THREE.BoxGeometry(L * 0.42, 0.25, 1.1), K.lit(b.stripe_color || '#e0281e', 0.8)); stripe.position.set(L * 0.27, h + 0.06, 0);
    const turn = new THREE.Group(); turn.add(fin); turn.add(stripe); turn.rotation.y = Math.PI / 2 - ((c.angle_deg || 0) * Math.PI / 180); host.add(turn);
    shadow(host);
  }

  // ---------- ring lights and cap marks on round keys ----------
  const capCanvas = (txt, col, px = 128) => { const cv = document.createElement('canvas'); cv.width = cv.height = px; const x = cv.getContext('2d');
    x.fillStyle = col; x.font = `700 ${px * 0.72}px Arial, Helvetica, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(txt, px / 2, px * 0.54);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
  for (const c of C.filter((c) => c.type === 'button')) {
    const rl = c.ring_light;
    if (rl) { const m = new THREE.Mesh(new THREE.RingGeometry(rl.inner_dia / 2, rl.outer_dia / 2, 64), rl.lit ? K.lit(rl.color, 1.4) : K.solid(rl.unlit_color || '#141416', 0.4));
      m.rotation.x = -Math.PI / 2; m.position.set(X(c.x), 0.06, c.y); panel.add(m); }
    for (const mk of c.cap_marks || []) { const y = (c.h || 2) + 0.04; let m;
      if (mk.kind === 'ring') m = new THREE.Mesh(new THREE.RingGeometry(mk.dia / 2 - (mk.w || 0.8) / 2, mk.dia / 2 + (mk.w || 0.8) / 2, 48), mk.lit ? K.lit(mk.color, 1.2) : K.solid(mk.color, 0.5));
      else if (mk.kind === 'dot') m = new THREE.Mesh(new THREE.CircleGeometry(mk.dia / 2, 40), mk.lit ? K.lit(mk.color, 1.1) : K.solid(mk.color, 0.5));
      else if (mk.kind === 'text') m = new THREE.Mesh(new THREE.PlaneGeometry(mk.size * 1.4, mk.size * 1.4), new THREE.MeshBasicMaterial({ map: capCanvas(mk.text, mk.color), transparent: true, toneMapped: false }));
      if (!m) continue; m.rotation.x = -Math.PI / 2; m.position.set(X(c.x), y + (mk.kind === 'text' ? 0.02 : 0), c.y); panel.add(m); }
  }

  // ---------- unlit LEDs: dark lenses (maker render and unpowered photos show them black, not tinted) ----------
  const lens = K.solid('#0b0b0c', 0.3);
  for (const c of C.filter((c) => c.type === 'led_meter')) { const o = findAt(c); if (!o) continue;
    o.traverse((m) => { if (m.isMesh && m.material && m.material.emissive && m.material.emissive.getHex() === 0 && !(m.material.emissiveIntensity > 0 && m.material.emissive.getHex())) m.material = lens; }); }

  // ---------- centred bat toggles ----------
  for (const c of C.filter((c) => c.type === 'switch' && c.position === 'centre')) {
    const o = findAt(c); if (!o) continue; o.traverse((g) => { if (g.isGroup && g !== o && Math.abs(Math.abs(g.rotation.x) - 0.32) < 1e-6) g.rotation.x = 0; });
  }
}
