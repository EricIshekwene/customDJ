// Device-only shapes for traktor-kontrol-s3 that the engine does not draw yet. Everything is read from the dossier:
//  - jog wheels: radial brushed metal top (`brushed_top`) and the LED ring with several lit arcs (`led_ring_arcs`)
//  - push encoders with a knurled silver ring around a dark cap (`style` has "metal")
//  - CUE / PLAY: light grey bezel (`bezel`) and a dark cap face with a lit inner frame and a centred legend
//  - small left-aligned key legends as the maker prints them (`cap_align`, `cap_mark`, `cap_text_style`)
//  - the arched cut-out in the lower edge of both end faces (`body.end_arch`), drawn as a dark recess
//  - the two round recessed holes on the rear (`rear_panel.holes`)
// Nothing here draws a logo: the jog centre stays plain metal.
export default function extend(group, d, THREE, { panel, K, X, W, D }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const isHex = (v) => typeof v === 'string' && /^#[0-9a-fA-F]{6}$/.test(v);
  const cnv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  const PW = W || d.top_panel.size_mm[0], PD = D || d.top_panel.size_mm[1];

  // radial brushed metal: bright lobes upper-left / lower-right as on the maker's top render, fine rings
  function brushed(n, lo, hi, ringAlpha = 0.10) {
    const cv = cnv(n, n); const x = cv.getContext('2d'); const c = n / 2;
    const g = x.createConicGradient(0, c, c); const s = (v) => `rgb(${v},${v},${v + 3})`;
    const stops = [[0, (lo + hi) / 2], [0.125, hi], [0.25, (lo + hi) / 2 + 10], [0.375, lo], [0.5, (lo + hi) / 2], [0.625, hi], [0.75, (lo + hi) / 2 + 10], [0.875, lo], [1, (lo + hi) / 2]];
    for (const [t, v] of stops) g.addColorStop(t, s(Math.round(v)));
    x.fillStyle = g; x.fillRect(0, 0, n, n);
    for (let r = 1; r < c; r += 0.9) { const v = rnd() > 0.5 ? 255 : 0; x.strokeStyle = `rgba(${v},${v},${v},${ringAlpha * rnd()})`; x.lineWidth = 0.7; x.beginPath(); x.arc(c, c, r, 0, Math.PI * 2); x.stroke(); }
    return cv;
  }
  const ctrls = d.top_panel.controls;

  // ---------------- jog wheels ----------------
  for (const c of ctrls.filter((q) => q.type === 'jog_wheel')) {
    const h = c.h || 12; const RT = (c.top_dia || 110) / 2;
    const g = new THREE.Group(); g.position.set(X(c.x), 0, c.y); panel.add(g);
    if (c.brushed_top) {
      const t = tex(brushed(1024, 80, 215)); const m = new THREE.Mesh(new THREE.CircleGeometry(RT - 1.4, 160), std({ map: t, color: 0xffffff, metalness: 0.3, roughness: 0.42 }));
      m.rotation.x = -Math.PI / 2; m.position.y = h + 0.06; m.receiveShadow = true; g.add(m);
    }
    if (c.rim_flare) { // ribbed skirt from the top down to the panel
      const F = c.rim_flare; const n = F.ribs || 110; const cv = cnv(n * 8, 16); const x = cv.getContext('2d');
      for (let i = 0; i < n; i++) { x.fillStyle = '#1a1a1c'; x.fillRect(i * 8, 0, 5, 16); x.fillStyle = '#4a4b4f'; x.fillRect(i * 8 + 5, 0, 3, 16); }
      const t = tex(cv); t.wrapS = THREE.RepeatWrapping;
      const sk = new THREE.Mesh(new THREE.CylinderGeometry(F.top_dia / 2, F.bottom_dia / 2, h - 0.4, 220, 1, true), std({ map: t, roughness: 0.6, metalness: 0.2 }));
      sk.position.y = 0.2 + (h - 0.4) / 2; sk.castShadow = true; g.add(sk);
    }
    const L = c.led_ring_arcs;
    if (L) {
      const r0 = L.inner_dia / 2, r1 = L.outer_dia / 2;
      const dim = new THREE.Mesh(new THREE.RingGeometry(r0, r1, 180), std({ color: L.dim_color || '#0c121a', roughness: 0.25, metalness: 0.1 })); dim.rotation.x = -Math.PI / 2; dim.position.y = 0.16; g.add(dim);
      const da = (L.width_deg || 30) * Math.PI / 180;
      for (const cd of (L.centres_deg || [])) {
        const a0 = cd * Math.PI / 180 - da / 2;
        const lit = new THREE.Mesh(new THREE.RingGeometry(r0 + 0.4, r1 - 0.4, 60, 1, a0, da), K.lit(L.color, 1.5)); lit.rotation.x = -Math.PI / 2; lit.position.y = 0.2; g.add(lit);
        const halo = new THREE.Mesh(new THREE.RingGeometry(r0 - 0.8, r1 + 1.0, 60, 1, a0 - 0.04, da + 0.08), new THREE.MeshBasicMaterial({ color: new THREE.Color(L.color), transparent: true, opacity: 0.35, toneMapped: false }));
        halo.rotation.x = -Math.PI / 2; halo.position.y = 0.18; g.add(halo);
      }
    }
  }

  // ---------------- push encoders: knurled silver ring around a dark cap ----------------
  const kn = cnv(512, 32); { const x = kn.getContext('2d'); for (let i = 0; i < 512; i += 4) { x.fillStyle = (i / 4) % 2 ? '#26272a' : '#8d8f94'; x.fillRect(i, 0, 4, 32); } }
  const knT = tex(kn); knT.wrapS = THREE.RepeatWrapping;
  const silver = std({ color: 0xc9cbcf, metalness: 0.55, roughness: 0.35 });
  for (const c of ctrls.filter((q) => q.type === 'encoder' && /metal/.test(q.style || ''))) {
    const R = (c.skirt_dia || 20) / 2, r = (c.dia || 16) / 2, h = c.h || 14;
    const side = new THREE.Mesh(new THREE.CylinderGeometry(R, R + 0.3, h - 3.2, 96, 1, true), std({ map: knT, metalness: 0.5, roughness: 0.38 }));
    side.position.set(X(c.x), 1.6 + (h - 3.2) / 2, c.y); side.castShadow = true; panel.add(side);
    const top = new THREE.Mesh(new THREE.RingGeometry(r - 0.2, R, 96), silver); top.rotation.x = -Math.PI / 2; top.position.set(X(c.x), h - 1.6, c.y); panel.add(top);
  }

  // ---------------- CUE / PLAY: light grey bezel, dark cap face with a lit inner frame and a centred legend ----------------
  const rr = (w, dd, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -dd / 2; s.moveTo(x0 + r, y0); s.lineTo(-x0 - r, y0); s.quadraticCurveTo(-x0, y0, -x0, y0 + r); s.lineTo(-x0, -y0 - r); s.quadraticCurveTo(-x0, -y0, -x0 - r, -y0); s.lineTo(x0 + r, -y0); s.quadraticCurveTo(x0, -y0, x0, -y0 - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  for (const c of ctrls.filter((q) => q.bezel)) {
    const b = c.bezel; const rim = b.rim_mm || 1.0, bh = b.h || 2;
    const sh = rr(b.w, b.d, 1.6); sh.holes.push(rr(b.w - 2 * rim, b.d - 2 * rim, 1.0));
    const geo = new THREE.ExtrudeGeometry(sh, { depth: bh, bevelEnabled: false, curveSegments: 6 }); geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, [std({ color: b.color || '#bfc1c5', roughness: 0.45, metalness: 0.2 }), std({ color: 0x2a2a2c, roughness: 0.6 })]);
    m.position.set(X(c.x), 0, c.y); m.castShadow = true; panel.add(m);
    const n = 512, base = cnv(n, n), glow = cnv(n, n); const bx = base.getContext('2d'), gx = glow.getContext('2d');
    const col = isHex(c.light) ? c.light : '#ffffff';
    bx.fillStyle = c.cap_color || '#1e1e20'; bx.fillRect(0, 0, n, n); gx.fillStyle = '#000'; gx.fillRect(0, 0, n, n);
    for (const [ctx, ink] of [[bx, col], [gx, '#ffffff']]) {
      ctx.strokeStyle = ink; ctx.lineWidth = n * 0.035; ctx.strokeRect(n * 0.03, n * 0.03, n * 0.94, n * 0.94);
      ctx.fillStyle = ink;
      if (c.cap_icon === 'play_pause') { const s = n * 0.12, cx = n / 2, cy = n / 2; ctx.beginPath(); ctx.moveTo(cx - s * 1.5, cy - s * 0.75); ctx.lineTo(cx - s * 0.3, cy); ctx.lineTo(cx - s * 1.5, cy + s * 0.75); ctx.closePath(); ctx.fill();
        ctx.save(); ctx.translate(cx + s * 0.1, cy); ctx.rotate(0.35); ctx.fillRect(-s * 0.06, -s * 0.85, s * 0.12, s * 1.7); ctx.restore();
        ctx.fillRect(cx + s * 0.55, cy - s * 0.75, s * 0.28, s * 1.5); ctx.fillRect(cx + s * 1.05, cy - s * 0.75, s * 0.28, s * 1.5); }
      else if (c.cap_text) { ctx.font = `600 ${Math.round(n * 0.17)}px "Barlow", "Arial", sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(c.cap_text, n / 2, n / 2); }
    }
    const mat = std({ map: tex(base), emissive: new THREE.Color(col), emissiveMap: tex(glow), emissiveIntensity: 1.2, roughness: 0.5 });
    const f = new THREE.Mesh(new THREE.PlaneGeometry(c.w - 0.2, c.d - 0.2), mat); f.rotation.x = -Math.PI / 2; f.position.set(X(c.x), (c.h || 3) + 0.06, c.y); panel.add(f);
  }

  // ---------------- small left-aligned key legends ----------------
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';
  for (const c of ctrls.filter((q) => q.type === 'button' && q.cap_align === 'left' && q.cap_text && q.w && q.d)) {
    const S = 24, w = c.w, dd = c.d, sz = c.cap_text_mm || 1.6; const W2 = Math.round(w * S), D2 = Math.round(dd * S);
    const base = cnv(W2, D2), glow = cnv(W2, D2); const bx = base.getContext('2d'), gx = glow.getContext('2d');
    bx.scale(S, S); gx.scale(S, S); bx.fillStyle = c.cap_color || '#1e1e20'; bx.fillRect(0, 0, w, dd); gx.fillStyle = '#000'; gx.fillRect(0, 0, w, dd);
    const col = isHex(c.light) ? c.light : '#e8e8ea';
    const lines = String(c.cap_text).split('\n'); const x0 = 1.4, y0 = Math.max(0.9, (dd - sz * 1.15) / 2 - 0.6);
    for (const [ctx, ink] of [[bx, col], [gx, '#ffffff']]) {
      ctx.strokeStyle = ink; ctx.lineWidth = 0.55; ctx.strokeRect(0.35, 0.35, w - 0.7, dd - 0.7); // lit frame
      ctx.font = `600 ${sz * 1.38}px ${FONT}`; ctx.textBaseline = 'top'; ctx.textAlign = 'left';
      let xx = x0;
      if (c.cap_mark === 'square') { ctx.fillStyle = ink; ctx.fillRect(xx, y0 + sz * 0.2, sz * 0.8, sz * 0.8); xx += sz * 1.15; }
      if (c.cap_text_style === 'boxed') {
        const tw = ctx.measureText(lines[0]).width; ctx.fillStyle = ink === '#ffffff' ? '#9a9a9a' : '#e4e5e8'; ctx.fillRect(xx - 0.4, y0 - 0.25, tw + 0.8, sz * 1.45);
        ctx.fillStyle = ink === '#ffffff' ? '#000000' : '#1a1a1c'; ctx.fillText(lines[0], xx, y0 + 0.05); continue;
      }
      ctx.fillStyle = ink; lines.forEach((t, i) => ctx.fillText(t, xx, y0 + i * sz * 1.25));
    }
    const mat = std({ map: tex(base), emissive: new THREE.Color(col), emissiveMap: tex(glow), emissiveIntensity: 0.85, roughness: 0.5 });
    const f = new THREE.Mesh(new THREE.PlaneGeometry(w - 0.2, dd - 0.2), mat); f.rotation.x = -Math.PI / 2; f.position.set(X(c.x), (c.h || 2.5) + 0.04, c.y); panel.add(f);
  }

  // ---------------- end faces: arched cut-out in the lower edge (dark recess) ----------------
  const A = d.body && d.body.end_arch;
  if (A) {
    const s = new THREE.Shape(); const N = 48; const y0 = A.y0, y1 = A.y1, hz = A.apex_z;
    s.moveTo(y0, 0);
    for (let i = 0; i <= N; i++) { const t = i / N; const u = Math.abs(2 * t - 1); const z = hz * Math.pow(Math.max(0, 1 - Math.pow(u, 5)), 0.35); s.lineTo(y0 + (y1 - y0) * t, z); }
    s.lineTo(y1, 0); s.lineTo(y0, 0);
    const geo = new THREE.ShapeGeometry(s, 4); const mat = std({ color: 0x050506, roughness: 0.95, side: THREE.DoubleSide });
    for (const sgn of [-1, 1]) { // rotation.y = -90 deg maps shape x to +z (toward the DJ); shape y stays height
      const m = new THREE.Mesh(geo, mat); m.rotation.y = -Math.PI / 2; m.position.set(sgn * (PW / 2 + 0.08), 0, -PD / 2);
      group.add(m);
    }
  }

  // ---------------- rear: round recessed holes ----------------
  for (const hl of ((d.rear_panel && d.rear_panel.holes) || [])) {
    const r = (hl.dia || 8) / 2;
    const ring = new THREE.Mesh(new THREE.RingGeometry(r * 0.55, r, 48), std({ color: 0x0c0c0d, roughness: 0.6 }));
    const core = new THREE.Mesh(new THREE.CircleGeometry(r * 0.55, 32), std({ color: 0x020202, roughness: 0.9 }));
    for (const m of [ring, core]) { m.rotation.y = Math.PI; m.position.set(hl.x - PW / 2, hl.z, -PD / 2 - 0.08); group.add(m); }
  }
}
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
