// Device-only shapes for traktor-kontrol-s2-mk3 that the engine does not draw yet. Everything is read from the dossier:
//  - jog wheels: radial brushed metal top (`brushed_top`) and slanted knurl on the rubber rim (`knurl`)
//  - CUE / PLAY: frame with a thin bright rim (`bezel`), chamfered cap (`cap_base`), brushed top (`cap_finish: "brushed"`)
//  - small left-aligned key legends as the maker prints them (`cap_align`, `cap_text_style: "boxed"` for SHIFT)
//  - a gloss layer over the black FX band (`panels_and_prints[].gloss`)
//  - end walls that lean in toward the top (`body.measured.end_wall_lean_mm`) with the ribbed grip pocket (`body.end_grip`)
// Adapted (copied, not imported) from the traktor-s4-mk3 extra.js; the end walls and grips are new.
// Nothing here draws a logo: the jog centre and the end faces stay plain.
export default function extend(group, d, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const isHex = (v) => typeof v === 'string' && /^#[0-9a-fA-F]{6}$/.test(v);
  const val = (v, dflt) => (v && typeof v === 'object' && 'v' in v ? v.v : v ?? dflt);
  const cnv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };

  // radial brushed metal: two bright lobes and fine rings (as on the maker renders)
  function brushed(n, lo = 70, hi = 228, ringAlpha = 0.10) {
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
    const h = c.h || 14; const RT = (c.top_dia || 110) / 2;
    const g = new THREE.Group(); g.position.set(X(c.x), 0, c.y); panel.add(g);
    if (c.brushed_top) {
      const t = tex(brushed(1024, 55, 185)); const m = new THREE.Mesh(new THREE.CircleGeometry(RT - 0.05, 160), std({ map: t, color: 0xffffff, metalness: 0.3, roughness: 0.42 }));
      m.rotation.x = -Math.PI / 2; m.position.y = h + 0.06; m.receiveShadow = true; g.add(m);
    }
    if (c.knurl) { // slanted grooves on the rubber rim
      const k = c.knurl; const n = k.count || 140; const len = (k.r1 - k.r0) / Math.cos((k.angle_deg || 30) * Math.PI / 180);
      const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.6, 0.25, len), K.solid(0x060607, 0.8), n); const m4 = new THREE.Matrix4(); const q = new THREE.Quaternion(); const e = new THREE.Euler();
      const rm = (k.r0 + k.r1) / 2; const a0 = (k.angle_deg || 30) * Math.PI / 180;
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; e.set(0, -a + Math.PI / 2 + a0, 0); q.setFromEuler(e); m4.compose(new THREE.Vector3(rm * Math.cos(a), h - 0.05, rm * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4); }
      g.add(im);
    }
  }

  // ---------------- CUE / PLAY: frame with a thin bright rim, chamfered cap, brushed top ----------------
  const chrome = std({ color: 0xd8dade, roughness: 0.35, metalness: 0.2 });
  const frameSide = std({ color: 0x141416, roughness: 0.5, metalness: 0.4 });
  const capSide = std({ color: 0x2c2c30, roughness: 0.35, metalness: 0.8 });
  const rr = (w, dd, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -dd / 2; s.moveTo(x0 + r, y0); s.lineTo(-x0 - r, y0); s.quadraticCurveTo(-x0, y0, -x0, y0 + r); s.lineTo(-x0, -y0 - r); s.quadraticCurveTo(-x0, -y0, -x0 - r, -y0); s.lineTo(x0 + r, -y0); s.quadraticCurveTo(x0, -y0, x0, -y0 - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  for (const c of ctrls.filter((q) => q.bezel)) {
    const b = c.bezel; const ow = b.w, od = b.d, rim = b.rim_mm || 1.0, bh = b.h || 2; const ch = c.h || 3;
    const sh = rr(ow, od, 1.6); sh.holes.push(rr(ow - 2 * rim, od - 2 * rim, 0.9));
    const geo = new THREE.ExtrudeGeometry(sh, { depth: bh, bevelEnabled: false, curveSegments: 6 });
    geo.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(geo, [chrome, frameSide]); m.position.set(X(c.x), 0, c.y); m.castShadow = true; m.receiveShadow = true; panel.add(m);
    if (c.cap_base) {
      const rb = c.cap_base.w / Math.SQRT2, rt = c.w / Math.SQRT2, z0 = Math.min(bh, ch - 0.8);
      const fr = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, ch - z0, 4, 1), capSide); fr.rotation.y = Math.PI / 4;
      fr.position.set(X(c.x), z0 + (ch - z0) / 2 + 0.01, c.y); fr.castShadow = true; panel.add(fr);
      const base = new THREE.Mesh(new THREE.BoxGeometry(c.cap_base.w, z0, c.cap_base.d), frameSide); base.position.set(X(c.x), z0 / 2, c.y); panel.add(base);
    }
    if (c.cap_finish === 'brushed') {
      const n = 512; const base = brushed(n, 16, 62, 0.05); const x = base.getContext('2d'); const glow = cnv(n, n); const gx = glow.getContext('2d'); gx.fillStyle = '#000'; gx.fillRect(0, 0, n, n);
      const col = isHex(c.light) ? c.light : '#ffffff';
      const draw = (ctx, color) => { ctx.fillStyle = color; ctx.strokeStyle = color;
        if (c.cap_icon === 'play_pause') { const s = n * 0.2, cx = n / 2, cy = n / 2; ctx.beginPath(); ctx.moveTo(cx - s * 0.95, cy - s * 0.5); ctx.lineTo(cx - s * 0.1, cy); ctx.lineTo(cx - s * 0.95, cy + s * 0.5); ctx.closePath(); ctx.fill();
          ctx.fillRect(cx + s * 0.15, cy - s * 0.5, s * 0.2, s); ctx.fillRect(cx + s * 0.55, cy - s * 0.5, s * 0.2, s); }
        else if (c.cap_text) { ctx.font = `600 ${Math.round(n * 0.22)}px "Barlow", "Arial", sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(c.cap_text, n / 2, n / 2); } };
      draw(x, col); draw(gx, '#ffffff');
      const w = c.w - 0.3, dd = c.d - 0.3; const mat = std({ map: tex(base), emissive: new THREE.Color(col), emissiveMap: tex(glow), emissiveIntensity: 1.3, metalness: 0.3, roughness: 0.42 });
      const f = new THREE.Mesh(new THREE.PlaneGeometry(w, dd), mat); f.rotation.x = -Math.PI / 2; f.position.set(X(c.x), (c.h || 3) + 0.05, c.y); panel.add(f);
    }
  }

  // ---------------- small left-aligned key legends ----------------
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';
  for (const c of ctrls.filter((q) => q.type === 'button' && q.cap_align === 'left' && q.cap_text && q.w && q.d)) {
    const S = 24, w = c.w, dd = c.d, sz = c.cap_text_mm || 1.5; const W2 = Math.round(w * S), D2 = Math.round(dd * S);
    const base = cnv(W2, D2), glow = cnv(W2, D2); const bx = base.getContext('2d'), gx = glow.getContext('2d');
    bx.scale(S, S); gx.scale(S, S); bx.fillStyle = c.cap_color || '#29292b'; bx.fillRect(0, 0, w, dd); gx.fillStyle = '#000'; gx.fillRect(0, 0, w, dd);
    const col = isHex(c.light) ? c.light : '#e8e8ea';
    const lines = String(c.cap_text).split('\n'); const x0 = 1.3; const y0 = 0.95;
    for (const [ctx, ink] of [[bx, col], [gx, '#ffffff']]) {
      ctx.font = `600 ${sz * 1.38}px ${FONT}`; ctx.textBaseline = 'top'; ctx.textAlign = 'left';
      if (c.cap_text_style === 'boxed') {
        const tw = ctx.measureText(lines[0]).width; ctx.fillStyle = ink === '#ffffff' ? '#9a9a9a' : '#d9dadd'; ctx.fillRect(x0 - 0.4, y0 - 0.25, tw + 0.8, sz * 1.45);
        ctx.fillStyle = ink === '#ffffff' ? '#000000' : '#1a1a1c'; ctx.fillText(lines[0], x0, y0 + 0.05); continue;
      }
      ctx.fillStyle = ink; lines.forEach((t, i) => ctx.fillText(t, x0, y0 + i * sz * 1.25));
    }
    const mat = std({ map: tex(base), emissive: new THREE.Color(col), emissiveMap: tex(glow), emissiveIntensity: 0.85, roughness: 0.5 });
    const f = new THREE.Mesh(new THREE.PlaneGeometry(w - 0.25, dd - 0.25), mat); f.rotation.x = -Math.PI / 2; f.position.set(X(c.x), (c.h || 2.5) + 0.03, c.y); panel.add(f);
  }

  // ---------------- gloss layer over the FX band ----------------
  for (const p of (d.top_panel.panels_and_prints || [])) {
    if (p.gloss && p.rect) {
      const [x0, y0, x1, y1] = p.rect; const m = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, y1 - y0), std({ color: 0x020203, transparent: true, opacity: 0.5, roughness: 0.22, metalness: 0 }));
      m.rotation.x = -Math.PI / 2; m.position.set(X((x0 + x1) / 2), 0.05, (y0 + y1) / 2); m.receiveShadow = true; panel.add(m);
    }
  }

  // ---------------- end walls leaning in toward the top, with the grip pocket ----------------
  const B = d.body || {}; const E = B.engine || {}; const lean = val((B.measured || {}).end_wall_lean_mm, 0);
  if (lean > 0) {
    const bodyMat = std({ color: E.body_color || '#1b1b1d', roughness: E.body_roughness ?? 0.8, metalness: 0.05 });
    const H = TOP - FOOT; const r = 2.0;
    for (const sgn of [-1, 1]) {
      const xe = sgn * W / 2; // end face of the engine box
      const sh = new THREE.Shape([new THREE.Vector2(xe - sgn * 0.02, FOOT), new THREE.Vector2(xe + sgn * lean, FOOT), new THREE.Vector2(xe - sgn * 0.02, TOP - r)]);
      const geo = new THREE.ExtrudeGeometry(sh, { depth: D - 2 * r, bevelEnabled: false }); geo.translate(0, 0, -(D - 2 * r) / 2);
      const m = new THREE.Mesh(geo, bodyMat); m.castShadow = true; m.receiveShadow = true; group.add(m);
      const G = B.end_grip; if (!G || !G.rect_yz) continue;
      // the pocket shows on the lower part of the slanted end face: a dark trapezoid with ribs running front to back
      const [ya, za, yb, zb] = G.rect_yz; const sl = G.slant_mm || 10; const ang = Math.atan2(lean, H);
      const tr = new THREE.Shape([new THREE.Vector2(Z(ya), 0), new THREE.Vector2(Z(yb), 0), new THREE.Vector2(Z(yb) - sl, zb - za), new THREE.Vector2(Z(ya) + sl, zb - za)]);
      const pg = new THREE.ShapeGeometry(tr); const pm = new THREE.Mesh(pg, std({ color: 0x08080a, roughness: 0.9, side: THREE.DoubleSide }));
      const holder = new THREE.Group(); holder.position.set(xe + sgn * (lean + 0.06), FOOT, 0); holder.rotation.z = sgn * ang; group.add(holder);
      pm.rotation.y = sgn * Math.PI / 2; holder.add(pm);
      const n = G.ribs || 7; const ribMat = std({ color: 0x2a2a2d, roughness: 0.7 });
      for (let i = 1; i <= n; i++) { const v = (zb - za) * i / (n + 1); const half = (Z(yb) - Z(ya)) / 2 - sl * v / (zb - za) - 1.5;
        const rb = new THREE.Mesh(new THREE.BoxGeometry(0.25, 0.35, Math.max(2, 2 * half)), ribMat); rb.position.set(sgn * 0.1, v, (Z(ya) + Z(yb)) / 2); holder.add(rb); }
    }
  }
}

if (typeof window !== 'undefined') window.__EXTEND__ = extend;
