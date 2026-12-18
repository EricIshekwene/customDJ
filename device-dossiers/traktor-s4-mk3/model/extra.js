// Device-only shapes for traktor-s4-mk3 that the engine does not draw yet. Everything is read from the dossier:
//  - jog wheels: radial brushed metal top (`brushed_top`), slanted knurl on the rubber rim (`knurl`),
//    and the LED ring in the gap around the jog with a lit arc (`led_ring_arc`)
//  - CUE / PLAY: frame with a thin chrome rim (`bezel`), chamfered cap (`cap_base`), brushed metal top (`cap_finish: "brushed"`)
//  - black Phillips screws (`panels_and_prints[].kind = "screw"`)
//  - a gloss layer over the black glass panels (`panels_and_prints[].gloss`)
//  - small left-aligned key legends as the maker prints them (`cap_align`, `cap_mark`, `cap_text_style`)
// Nothing here draws a logo: the jog centre stays plain metal.
export default function extend(group, d, THREE, { panel, K, X }) {
  const std = (o) => new THREE.MeshStandardMaterial(o);
  const isHex = (v) => typeof v === 'string' && /^#[0-9a-fA-F]{6}$/.test(v);
  const cnv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const tex = (cv) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  let seed = 11; const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };

  // radial brushed metal: two bright lobes (upper-left / lower-right, as on the maker's top render) and fine rings
  function brushed(n, lo = 70, hi = 228, ringAlpha = 0.10) {
    const cv = cnv(n, n); const x = cv.getContext('2d'); const c = n / 2;
    const g = x.createConicGradient(0, c, c); const s = (v) => `rgb(${v},${v},${v + 3})`;
    // canvas angles run clockwise from +x; bright at 225 deg (upper-left) and 45 deg (lower-right)
    const stops = [[0, (lo + hi) / 2], [0.125, hi], [0.25, (lo + hi) / 2 + 10], [0.375, lo], [0.5, (lo + hi) / 2], [0.625, hi], [0.75, (lo + hi) / 2 + 10], [0.875, lo], [1, (lo + hi) / 2]];
    for (const [t, v] of stops) g.addColorStop(t, s(Math.round(v)));
    x.fillStyle = g; x.fillRect(0, 0, n, n);
    for (let r = 1; r < c; r += 0.9) { const v = rnd() > 0.5 ? 255 : 0; x.strokeStyle = `rgba(${v},${v},${v},${ringAlpha * rnd()})`; x.lineWidth = 0.7; x.beginPath(); x.arc(c, c, r, 0, Math.PI * 2); x.stroke(); }
    return cv;
  }

  const ctrls = d.top_panel.controls;
  // ---------------- jog wheels ----------------
  for (const c of ctrls.filter((q) => q.type === 'jog_wheel')) {
    const h = c.h || 14; const RT = (c.top_dia || 110) / 2; const R = (c.dia || 130) / 2;
    const g = new THREE.Group(); g.position.set(X(c.x), 0, c.y); panel.add(g);
    if (c.brushed_top) {
      const t = tex(brushed(1024, 40, 160)); const m = new THREE.Mesh(new THREE.CircleGeometry(RT - 0.05, 160), std({ map: t, color: 0xffffff, metalness: 0.3, roughness: 0.42 }));
      m.rotation.x = -Math.PI / 2; m.position.y = h + 0.06; m.receiveShadow = true; g.add(m);
    }
    if (c.knurl) { // slanted grooves on the top of the rubber rim
      const k = c.knurl; const n = k.count || 150; const len = (k.r1 - k.r0) / Math.cos((k.angle_deg || 30) * Math.PI / 180);
      const im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.55, 0.25, len), K.solid(0x060607, 0.8), n); const m4 = new THREE.Matrix4(); const q = new THREE.Quaternion(); const e = new THREE.Euler();
      const rm = (k.r0 + k.r1) / 2; const a0 = (k.angle_deg || 30) * Math.PI / 180;
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; e.set(0, -a + Math.PI / 2 + a0, 0); q.setFromEuler(e); m4.compose(new THREE.Vector3(rm * Math.cos(a), h - 0.05, rm * Math.sin(a)), q, new THREE.Vector3(1, 1, 1)); im.setMatrixAt(i, m4); }
      g.add(im);
    }
    if (c.led_ring_arc) { // LED ring in the dark gap around the jog, with a lit arc
      const L = c.led_ring_arc; const r0 = L.inner_dia / 2, r1 = L.outer_dia / 2;
      const dim = new THREE.Mesh(new THREE.RingGeometry(r0, r1, 180), std({ color: L.dim_color || '#0c121a', roughness: 0.25, metalness: 0.1 })); dim.rotation.x = -Math.PI / 2; dim.position.y = 0.16; g.add(dim);
      if (isHex(L.color) && L.to_deg > L.from_deg) {
        const a0 = L.from_deg * Math.PI / 180, da = (L.to_deg - L.from_deg) * Math.PI / 180;
        const lit = new THREE.Mesh(new THREE.RingGeometry(r0 + 0.4, r1 - 0.4, 90, 1, a0, da), K.lit(L.color, 1.5)); lit.rotation.x = -Math.PI / 2; lit.position.y = 0.2; g.add(lit);
        const halo = new THREE.Mesh(new THREE.RingGeometry(r0 - 0.6, r1 + 0.8, 90, 1, a0 - 0.03, da + 0.06), new THREE.MeshBasicMaterial({ color: new THREE.Color(L.color), transparent: true, opacity: 0.4, toneMapped: false }));
        halo.rotation.x = -Math.PI / 2; halo.position.y = 0.18; g.add(halo);
      }
    }
  }

  // ---------------- knobs with a brushed chrome top (mixer FX amount)
  const knobTop = tex(brushed(256, 45, 170, 0.08));
  for (const c of ctrls.filter((q) => q.type === 'knob' && /chrome/.test(q.style || ''))) {
    const r0 = (c.dia || 14) / 2, h = c.h || 14; const m = new THREE.Mesh(new THREE.CircleGeometry(r0 - 1.15, 64), std({ map: knobTop, metalness: 0.3, roughness: 0.4 }));
    m.rotation.x = -Math.PI / 2; m.position.set(X(c.x), h + 0.58, c.y); panel.add(m);
    const pt = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.2, r0 - 2.2), K.M.white); pt.position.set(X(c.x), h + 0.68, c.y - (r0 - 1.15) / 2 - 0.2); panel.add(pt);
  }

  // ---------------- CUE / PLAY: frame with a thin chrome rim, chamfered cap, brushed top ----------------
  const chrome = std({ color: 0xe8eaee, roughness: 0.3, metalness: 0.25 }); // reads as the bright polished rim seen in every photo
  const frameSide = std({ color: 0x141416, roughness: 0.5, metalness: 0.4 });
  const capSide = std({ color: 0x2c2c30, roughness: 0.32, metalness: 0.85 });
  const rr = (w, dd, r) => { const s = new THREE.Shape(); const x0 = -w / 2, y0 = -dd / 2; s.moveTo(x0 + r, y0); s.lineTo(-x0 - r, y0); s.quadraticCurveTo(-x0, y0, -x0, y0 + r); s.lineTo(-x0, -y0 - r); s.quadraticCurveTo(-x0, -y0, -x0 - r, -y0); s.lineTo(x0 + r, -y0); s.quadraticCurveTo(x0, -y0, x0, -y0 - r); s.lineTo(x0, y0 + r); s.quadraticCurveTo(x0, y0, x0 + r, y0); return s; };
  for (const c of ctrls.filter((q) => q.bezel)) {
    const b = c.bezel; const ow = b.w, od = b.d, rim = b.rim_mm || 1.0, bh = b.h || 2; const ch = c.h || 3;
    const sh = rr(ow, od, 1.6); sh.holes.push(rr(ow - 2 * rim, od - 2 * rim, 0.9));
    const geo = new THREE.ExtrudeGeometry(sh, { depth: bh, bevelEnabled: false, curveSegments: 6 });
    geo.rotateX(-Math.PI / 2); // group 0 = top and bottom faces (chrome rim), group 1 = sides (dark)
    const m = new THREE.Mesh(geo, [chrome, frameSide]); m.position.set(X(c.x), 0, c.y); m.castShadow = true; m.receiveShadow = true; panel.add(m);
    if (c.cap_base) { // chamfered cap: square frustum from cap_base at the frame top up to the flat top
      const rb = c.cap_base.w / Math.SQRT2, rt = c.w / Math.SQRT2, z0 = Math.min(bh, ch - 0.8);
      const fr = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, ch - z0, 4, 1), capSide); fr.rotation.y = Math.PI / 4;
      fr.position.set(X(c.x), z0 + (ch - z0) / 2 + 0.01, c.y); fr.castShadow = true; panel.add(fr);
      const base = new THREE.Mesh(new THREE.BoxGeometry(c.cap_base.w, z0, c.cap_base.d), frameSide); base.position.set(X(c.x), z0 / 2, c.y); panel.add(base);
    }
    if (c.cap_finish === 'brushed') {
      const n = 512; const base = brushed(n, 22, 120, 0.06); const x = base.getContext('2d'); const glow = cnv(n, n); const gx = glow.getContext('2d'); gx.fillStyle = '#000'; gx.fillRect(0, 0, n, n);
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

  // ---------------- small left-aligned key legends (`cap_align: "left"`, `cap_mark`, `cap_text_style: "boxed"`) ----------------
  // The engine centres a large legend on every key; this face covers it with the maker's layout: small text at the rear-left.
  const FONT = '"Barlow Condensed", "Arial Narrow", sans-serif';
  for (const c of ctrls.filter((q) => q.type === 'button' && q.cap_align === 'left' && q.cap_text && q.w && q.d)) {
    const S = 24, w = c.w, dd = c.d, sz = c.cap_text_mm || 1.5; const W2 = Math.round(w * S), D2 = Math.round(dd * S);
    const base = cnv(W2, D2), glow = cnv(W2, D2); const bx = base.getContext('2d'), gx = glow.getContext('2d');
    bx.scale(S, S); gx.scale(S, S); bx.fillStyle = c.cap_color || '#29292b'; bx.fillRect(0, 0, w, dd); gx.fillStyle = '#000'; gx.fillRect(0, 0, w, dd);
    const col = isHex(c.light) ? c.light : '#e8e8ea';
    const lines = String(c.cap_text).split('\n'); let x0 = 1.3; const y0 = 0.95;
    for (const [ctx, ink] of [[bx, col], [gx, '#ffffff']]) {
      ctx.font = `600 ${sz * 1.38}px ${FONT}`; ctx.textBaseline = 'top'; ctx.textAlign = 'left';
      let xx = x0;
      if (c.cap_mark === 'square') { ctx.fillStyle = ink; ctx.fillRect(xx, y0 + sz * 0.2, sz * 0.75, sz * 0.75); xx += sz * 1.15; }
      if (c.cap_text_style === 'boxed') { // light label box with dark text
        const tw = ctx.measureText(lines[0]).width; ctx.fillStyle = ink === '#ffffff' ? '#9a9a9a' : '#d9dadd'; ctx.fillRect(xx - 0.4, y0 - 0.25, tw + 0.8, sz * 1.45);
        ctx.fillStyle = ink === '#ffffff' ? '#000000' : '#1a1a1c'; ctx.fillText(lines[0], xx, y0 + 0.05); continue;
      }
      ctx.fillStyle = ink; lines.forEach((t, i) => ctx.fillText(t, xx, y0 + i * sz * 1.25));
    }
    const mat = std({ map: tex(base), emissive: new THREE.Color(0xffffff), emissiveMap: tex(glow), emissiveIntensity: 0.85, roughness: 0.5 });
    mat.emissive = new THREE.Color(col);
    const f = new THREE.Mesh(new THREE.PlaneGeometry(w - 0.25, dd - 0.25), mat); f.rotation.x = -Math.PI / 2; f.position.set(X(c.x), (c.h || 2.5) + 0.03, c.y); panel.add(f);
  }

  // ---------------- printed-layer extras ----------------
  for (const p of (d.top_panel.panels_and_prints || [])) {
    if (p.kind === 'screw' && p.centre) { // black Phillips screw head
      const r = (p.dia || 5) / 2; const sg = new THREE.Group(); sg.position.set(X(p.centre[0]), 0, p.centre[1]); panel.add(sg);
      const head = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.92, r, 0.7, 32), K.solid(p.color || '#1b1b1d', 0.45, 0.4)); head.position.y = 0.35; sg.add(head);
      for (const rot of [0, Math.PI / 2]) { const s = new THREE.Mesh(new THREE.BoxGeometry(r * 1.2, 0.2, 0.45), K.solid(0x040405, 0.9)); s.rotation.y = rot; s.position.y = 0.66; sg.add(s); }
    }
    if (p.gloss && p.rect) { // clear gloss over a glass panel; legends show through
      const [x0, y0, x1, y1] = p.rect; const m = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, y1 - y0), new THREE.MeshStandardMaterial({ color: 0x020203, transparent: true, opacity: 0.55, roughness: 0.3, metalness: 0, envMapIntensity: 0.2 }));
      m.rotation.x = -Math.PI / 2; m.position.set(X((x0 + x1) / 2), 0.05, (y0 + y1) / 2); m.receiveShadow = true; panel.add(m);
    }
  }
}

// build.mjs assigns window.__EXTEND__ in its entry shim after its imports have run (ES imports are hoisted), but main.js
// reads it synchronously while it is evaluated, so the hook would never be used. Register it here, at import time.
if (typeof window !== 'undefined') window.__EXTEND__ = extend;
