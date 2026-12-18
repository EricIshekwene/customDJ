// Device-specific shapes for the battle-style controller with motorised platters (ddj-rev7).
// The engine draws everything else from dossier.json. This file adds what the engine has no part for yet:
//  1. the platter: sloped die-cast rim (silver bevel, dark band of oval strobe-style dots, silver inner lip),
//     a gloss black grooved top plate and a fixed portrait screen window inside a knurled ring;
//  2. the mixer's upper plate outline (a tongue that steps down around SHIFT), plate seams and a brushed grain;
//  3. the end walls' bottom chamfer (vertical to z 13, then in by 11.6 mm), with the face prints clipped to it.
// All sizes come from the dossier (platter control fields, body.mixer_upper_outline, body.measured.end_chamfer).
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const B = d.body; const E = B.engine || {};
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };

  // ---------------------------------------------------------------- 1. platters
  const silver = std({ color: 0xd4d5d8, roughness: 0.28, metalness: 0.9, side: THREE.DoubleSide });
  const silverInner = std({ color: 0xb6b7bb, roughness: 0.3, metalness: 0.9, side: THREE.DoubleSide });
  const band = std({ color: 0x1e1e20, roughness: 0.45, metalness: 0.5, side: THREE.DoubleSide });
  const dotMat = std({ color: 0xeeeeef, roughness: 0.25, metalness: 0.8 });
  const lathe = (pts, mat, seg = 200) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg), mat);
  const grooveTex = (() => { // concentric grooves of the acrylic top plate, 2 mm pitch from r 47 to 84 (drawing)
    const n = 2048, cv = canvas(n, n), x = cv.getContext('2d'), R = 88.1, s = n / (2 * R);
    x.fillStyle = '#060607'; x.fillRect(0, 0, n, n);
    for (let r = 47.07; r <= 84.1; r += 0.5) { const major = Math.abs(((r - 47.07) / 2) - Math.round((r - 47.07) / 2)) < 0.01;
      x.strokeStyle = major ? 'rgba(46,46,50,0.9)' : 'rgba(17,17,19,0.8)'; x.lineWidth = (major ? 0.32 : 0.18) * s; x.beginPath(); x.arc(n / 2, n / 2, r * s, 0, 7); x.stroke(); }
    x.strokeStyle = 'rgba(55,55,58,0.9)'; x.lineWidth = 0.4 * s; x.beginPath(); x.arc(n / 2, n / 2, 86.5 * s, 0, 7); x.stroke();
    return tex(cv); })();
  const knurlTex = (() => { const n = 1024, cv = canvas(n, n), x = cv.getContext('2d'), R = 37.1, s = n / (2 * R);
    x.fillStyle = '#141416'; x.fillRect(0, 0, n, n);
    for (let r = 27; r < 37; r += 0.45) { x.strokeStyle = 'rgba(90,90,96,0.55)'; x.lineWidth = 0.12 * s; x.beginPath(); x.arc(n / 2, n / 2, r * s, 0, 7); x.stroke(); }
    x.strokeStyle = 'rgba(120,120,126,0.8)'; x.lineWidth = 0.4 * s; x.beginPath(); x.arc(n / 2, n / 2, 36.8 * s, 0, 7); x.stroke();
    return tex(cv); })();
  const screenTex = (w, h, seed) => { // our own generic portrait screen: a vertical waveform lane, two side lanes, a few numbers
    const S = 16, cv = canvas(Math.round(w * S), Math.round(h * S)), x = cv.getContext('2d'); x.scale(S, S); let s = seed * 9301;
    const rnd = () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
    x.fillStyle = '#040507'; x.fillRect(0, 0, w, h);
    const lane = (cx, half, y0, y1, cols) => { for (let y = y0; y < y1; y += 0.45) { const a = half * (0.25 + 0.75 * Math.abs(Math.sin(y * 0.41 + seed) * Math.sin(y * 0.093 + 1)));
      x.fillStyle = cols[Math.floor(rnd() * cols.length)]; x.fillRect(cx - a, y, 2 * a, 0.3); } };
    lane(w / 2, w * 0.17, h * 0.2, h * 0.82, ['#ff5a2a', '#ff9a2a', '#ff3d8b', '#c84dff']);
    lane(w * 0.13, w * 0.07, h * 0.24, h * 0.8, ['#c0552a', '#a8442a']); lane(w * 0.87, w * 0.07, h * 0.24, h * 0.8, ['#c0552a', '#a8442a']);
    x.fillStyle = '#e8ecf2'; x.fillRect(w * 0.06, h * 0.5 - 0.15, w * 0.88, 0.3);
    x.font = `600 ${h * 0.08}px sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('120.0', w / 2, h * 0.13);
    x.font = `500 ${h * 0.075}px sans-serif`; x.fillText('-01:58.7', w / 2, h * 0.9);
    return tex(cv); };
  for (const c of d.top_panel.controls) {
    if (c.type !== 'jog_wheel' || !String(c.style).includes('platter')) continue;
    const host = panel.children.find((o) => Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01 && o.isGroup);
    if (host) while (host.children.length) host.remove(host.children[0]);
    const o = host || new THREE.Group(); if (!host) { o.position.set(X(c.x), 0, c.y); panel.add(o); }
    const rg = c.rings || {}; const ob = rg.outer_bevel || { r0: 101.8, r1: 103.5 }, db = rg.dot_band || {}, ir = rg.inner_ring || { r0: 88.1, r1: 90.7 };
    const R = c.dia / 2, rTop = (c.top_plate || {}).dia / 2 || 88.1, h = c.h || 16.5;
    // rim profile from the front elevation: vertical foot, ~43 degree slope, lip, plate on top
    const zAt = (r) => { const P = [[R, 1.6], [ob.r0, 3.0], [db.r0, 13.2], [ir.r0 + 0.5, 14.8]]; for (let i = 0; i < P.length - 1; i++) { const [ra, za] = P[i], [rb, zb] = P[i + 1]; if (r <= ra && r >= rb) return za + (zb - za) * (ra - r) / (ra - rb); } return 14.8; };
    o.add(lathe([[R - 2, 0], [R, 0], [R, 1.6], [ob.r0, zAt(ob.r0)]], silver));
    o.add(lathe([[ob.r0, zAt(ob.r0)], [db.r0, zAt(db.r0)]], band));
    o.add(lathe([[db.r0, zAt(db.r0)], [ir.r0 + 0.5, 14.8], [ir.r0, 14.9], [rTop - 1, 14.9]], silverInner));
    // strobe-style dots on the slope: one InstancedMesh per row, discs laid on the cone
    const slope = Math.atan2(zAt(db.r0) - zAt(ob.r0), ob.r0 - db.r0); const dm = db.dot_mm || [2.77, 1.96];
    const rows = db.rows_r || [92, 95, 97.5, 100], counts = db.rows_count || [100, 103, 106, 110];
    const disc = new THREE.CircleGeometry(0.5, 14); const q = new THREE.Quaternion(), m4 = new THREE.Matrix4();
    rows.forEach((rr, k) => { const n = counts[k]; const im = new THREE.InstancedMesh(disc, dotMat, n); const sz = 0.85 + 0.15 * k / (rows.length - 1);
      for (let i = 0; i < n; i++) { const a = (i + (k % 2) * 0.5) / n * Math.PI * 2;
        const nrm = new THREE.Vector3(Math.cos(a) * Math.sin(slope), Math.cos(slope), Math.sin(a) * Math.sin(slope)).normalize();
        q.setFromUnitVectors(new THREE.Vector3(0, 0, 1), nrm); const ds = dm[0] * sz;
        m4.compose(new THREE.Vector3(rr * Math.cos(a), zAt(rr), rr * Math.sin(a)).addScaledVector(nrm, 0.06), q, new THREE.Vector3(ds, ds, 1)); im.setMatrixAt(i, m4); }
      o.add(im); });
    // acrylic top plate: gloss black with grooves, a slight bevel at the edge
    const plateMat = new THREE.MeshPhysicalMaterial({ color: 0xffffff, map: grooveTex, roughness: 0.5, metalness: 0.0, clearcoat: 0.25, clearcoatRoughness: 0.35, envMapIntensity: 0.08 });
    o.add(lathe([[rTop, 14.9], [rTop, h - 0.6], [rTop - 1.6, h], [rTop - 2, h]], std({ color: 0x0c0c0d, roughness: 0.3 })));
    const top = new THREE.Mesh(new THREE.CircleGeometry(rTop - 1.6, 200), plateMat); top.rotation.x = -Math.PI / 2; top.position.y = h; o.add(top);
    const gUV = top.geometry.attributes.uv, gP = top.geometry.attributes.position; for (let i = 0; i < gUV.count; i++) gUV.setXY(i, 0.5 + gP.getX(i) / (2 * rTop), 0.5 + gP.getY(i) / (2 * rTop));
    // fixed centre: knurled window base ring and the portrait screen (circle r 37.1 cut by |x| <= half window width)
    const cen = c.centre || {}; const rk = (cen.knurl_ring_dia || 74) / 2; const win = cen.window || { w: 52.96, d: 74.2 };
    const kn = new THREE.Mesh(new THREE.CircleGeometry(rk, 120), std({ map: knurlTex, roughness: 0.4, metalness: 0.3 })); kn.rotation.x = -Math.PI / 2; kn.position.y = h + 0.05; o.add(kn);
    const hw = win.w / 2 - 1.2, rs = rk - 1.2; const sh = new THREE.Shape(); const a0 = Math.asin(hw / rs);
    sh.moveTo(hw, -Math.sqrt(rs * rs - hw * hw)); sh.lineTo(hw, Math.sqrt(rs * rs - hw * hw)); sh.absarc(0, 0, rs, Math.PI / 2 - a0, Math.PI / 2 + a0, false);
    sh.lineTo(-hw, -Math.sqrt(rs * rs - hw * hw)); sh.absarc(0, 0, rs, -Math.PI / 2 - a0, -Math.PI / 2 + a0, false);
    const bezel = new THREE.Mesh(new THREE.ShapeGeometry(sh, 48), std({ color: 0x050506, roughness: 0.2 })); bezel.rotation.x = -Math.PI / 2; bezel.position.y = h + 0.08; bezel.scale.set(1.04, 1.02, 1); o.add(bezel);
    const sg = new THREE.ShapeGeometry(sh, 48); const sU = sg.attributes.uv, sP = sg.attributes.position; for (let i = 0; i < sU.count; i++) sU.setXY(i, 0.5 + sP.getX(i) / (2 * hw), 0.5 + sP.getY(i) / (2 * rs));
    const scr = new THREE.Mesh(sg, new THREE.MeshBasicMaterial({ map: screenTex(2 * hw, 2 * rs, Math.round(c.x)), toneMapped: false })); scr.rotation.x = -Math.PI / 2; scr.position.y = h + 0.12; o.add(scr);
    // white notch on the plate edge at 12 o'clock (platter top plate marker)
    const mk = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.3, 4.0), std({ color: 0xf2f2f2, roughness: 0.4 })); mk.position.set(0, h + 0.06, -(rTop - 3.2)); o.add(mk);
    o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  }

  // START/STOP: brushed-metal centre with dark legend inside the engine's lit ring (rings.centre in the dossier)
  for (const c of d.top_panel.controls) {
    if (!(c.rings && c.rings.centre && c.type === 'button')) continue;
    const host = panel.children.find((o) => Math.abs(o.position.x - X(c.x)) < 0.01 && Math.abs(o.position.z - c.y) < 0.01 && o.isGroup); if (!host) continue;
    const n = 512, cv = canvas(n, n), x = cv.getContext('2d'); const g = x.createRadialGradient(n / 2, n / 2, 4, n / 2, n / 2, n / 2);
    g.addColorStop(0, '#9b9da2'); g.addColorStop(1, '#55575c'); x.fillStyle = g; x.fillRect(0, 0, n, n);
    for (let i = 0; i < 900; i++) { const a = Math.random() * Math.PI * 2; x.strokeStyle = `rgba(${Math.random() < 0.5 ? '255,255,255' : '0,0,0'},0.08)`; x.lineWidth = 1; x.beginPath(); x.moveTo(n / 2, n / 2); x.lineTo(n / 2 + Math.cos(a) * n, n / 2 + Math.sin(a) * n); x.stroke(); }
    x.fillStyle = '#16171a'; x.font = `600 ${n * 0.1}px sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(c.cap_text || '', n / 2, n / 2);
    const r = c.rings.centre / 2; const dome = new THREE.Mesh(new THREE.SphereGeometry(r * 3.2, 64, 16, 0, Math.PI * 2, 0, Math.asin(1 / 3.2)), std({ map: tex(cv), roughness: 0.35, metalness: 0.85 }));
    const dg = dome.geometry, uv = dg.attributes.uv, P = dg.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, 0.5 + P.getX(i) / (2 * r), 0.5 - P.getZ(i) / (2 * r));
    dome.position.y = (c.h || 2) - r * 3.2 * Math.cos(Math.asin(1 / 3.2)) + 0.05; host.add(dome);
  }

  // ---------------------------------------------------------------- 2. top print: mixer upper plate outline, seams, brushed grain
  const topMesh = panel.children.find((m) => m.isMesh && m.material && m.material.map && m.material.map.image && m.material.map.image.width >= W * 4 && m.geometry.type === 'ShapeGeometry');
  if (topMesh) {
    const cv = topMesh.material.map.image; const x = cv.getContext('2d'); const S = cv.width / W; x.save(); x.setTransform(S, 0, 0, S, 0, 0);
    const outline = (B.mixer_upper_outline || {}).points;
    const upperCol = (B.modules || []).find((m) => m.id === 'mixer_upper')?.color || '#333335';
    const path = (pts) => { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.closePath(); };
    if (outline) { // the tongue below y 116.1: lighten so legends stay
      x.globalCompositeOperation = 'lighten'; x.fillStyle = upperCol; path([[283.9, 116.0], ...outline.filter(([, b]) => b > 116.05), [448.1, 116.0]]); x.fill();
      x.globalCompositeOperation = 'source-over'; x.strokeStyle = '#070708'; x.lineWidth = 0.9; x.beginPath();
      const seam = [[237.8, 116.6], [283.9, 116.6], ...outline.filter(([, b]) => b > 116.05).map(([a, b]) => [a, b + 0.5]), [448.1, 116.6], [494.2, 116.6]];
      seam.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.stroke(); }
    // brushed grain on the upper plates (lighten only, so legends and lit colours are untouched)
    const uppers = (B.modules || []).filter((m) => /upper/.test(m.id)).map((m) => m.rect);
    let s = 7; const rnd = () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
    x.save(); x.beginPath(); for (const r of uppers) x.rect(r[0], r[1], r[2] - r[0], r[3] - r[1]); if (outline) { outline.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.closePath(); } x.clip('nonzero');
    x.globalCompositeOperation = 'lighten';
    for (let i = 0; i < 2600; i++) { const yy = 3 + rnd() * 145, x0 = rnd() * W, len = 20 + rnd() * 140, g = 36 + Math.floor(rnd() * 14); x.globalAlpha = 0.35 + rnd() * 0.5; x.fillStyle = `rgb(${g},${g},${g + 2})`; x.fillRect(x0, yy, len, 0.12 + rnd() * 0.18); }
    x.restore(); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over';
    // restore the dark tempo recesses and slots that the grain lightened
    for (const p of d.top_panel.panels_and_prints || []) if (/tempo_frame/.test(p.id)) { const R = p.rect, r = p.r || 0; x.fillStyle = p.color; x.beginPath(); x.roundRect(R[0], R[1], R[2] - R[0], R[3] - R[1], r); x.fill(); }
    for (const c of d.top_panel.controls) if (c.type === 'pitch_fader' && c.slot && 'x0' in c.slot) { const sl = c.slot; x.fillStyle = '#050506'; x.beginPath(); x.roundRect(sl.x0, sl.y - sl.w / 2, sl.x1 - sl.x0, sl.w, sl.w / 2); x.fill(); }
    x.restore(); topMesh.material.map.needsUpdate = true;
  }

  // ---------------------------------------------------------------- 3. end chamfer on the body and clipped face prints
  const ch = (B.measured || {}).end_chamfer;
  if (ch) {
    const zc = ch.vertical_to_z, inset = ch.bottom_inset_mm, zb = ch.at_z; const xAt = (z) => W / 2 - inset + inset * (z - zb) / (zc - zb); // half-width of the chamfer line at height z
    const body = group.children.find((m) => m.isMesh && m.geometry.parameters && Math.abs((m.geometry.parameters.width || 0) - W) < 0.01 && Math.abs((m.geometry.parameters.depth || 0) - D) < 0.01);
    if (body) {
      const sh = new THREE.Shape([new THREE.Vector2(-(W / 2 - inset), zb), new THREE.Vector2(W / 2 - inset, zb), new THREE.Vector2(W / 2, zc), new THREE.Vector2(W / 2, TOP), new THREE.Vector2(-W / 2, TOP), new THREE.Vector2(-W / 2, zc)]);
      const bev = 1.2; const geo = new THREE.ExtrudeGeometry(sh, { depth: D - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelOffset: -bev, bevelSegments: 3 });
      geo.translate(0, 0, -(D - 2 * bev) / 2); body.geometry.dispose(); body.geometry = geo; body.position.set(0, 0, 0);
      // grip recesses in the end walls (body.side_insets): a dark inset panel just inside the wall
      for (const si of B.side_insets || []) { const s = si.face === 'left' ? -1 : 1; const z0 = Math.max(si.z0, zc + 0.5);
        const m = new THREE.Mesh(new THREE.BoxGeometry(0.6, si.z1 - z0, si.y1 - si.y0), std({ color: 0x0c0c0d, roughness: 0.9 })); m.position.set(s * (W / 2 + 0.05), (si.z1 + z0) / 2, Z((si.y0 + si.y1) / 2)); group.add(m);
        const lip = new THREE.Mesh(new THREE.BoxGeometry(0.8, 1.0, si.y1 - si.y0), std({ color: 0x2a2a2c, roughness: 0.6 })); lip.position.set(s * (W / 2 + 0.25), si.z1 + 0.5, Z((si.y0 + si.y1) / 2)); group.add(lip); }
    }
    for (const m of group.children) {
      if (!(m.isMesh && m.geometry.type === 'PlaneGeometry' && m.material && m.material.map)) continue;
      const pw = m.geometry.parameters.width, ph = m.geometry.parameters.height; const zmid = m.position.y; const zlo = zmid - ph / 2, zhi = zmid + ph / 2;
      const isFR = Math.abs(pw - (W - 2 * ((B.silhouette_top || {}).corner_radius_mm?.v || 5))) < 0.5;
      const pts = [];
      if (isFR) { const xl = pw / 2; const zStar = zb + (xl - (W / 2 - inset)) * (zc - zb) / inset; const xbot = xAt(zlo) - 0.4;
        pts.push([-xl, zhi], [xl, zhi], [xl, zStar], [xbot, zlo], [-xbot, zlo], [-xl, zStar]); }
      else { const xl = pw / 2; const z0 = Math.max(zlo, zc + 0.2); pts.push([-xl, zhi], [xl, zhi], [xl, z0], [-xl, z0]); }
      const shp = new THREE.Shape(pts.map(([a, b]) => new THREE.Vector2(a, b - zmid))); const g2 = new THREE.ShapeGeometry(shp);
      const uv = g2.attributes.uv, P = g2.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (P.getX(i) + pw / 2) / pw, (P.getY(i) + ph / 2) / ph);
      m.geometry.dispose(); m.geometry = g2;
    }
  }
}

// The build shim sets window.__EXTEND__ only after main.js has run (ES imports are hoisted), and main.js reads it
// synchronously when the dossier is inlined, so register the hook here, while this module is evaluated first.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
