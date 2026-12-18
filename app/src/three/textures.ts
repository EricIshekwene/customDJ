/** Procedural canvas textures: faceplate, module print layers, glyphs, screens, jog tops, sockets. No network. */
import * as THREE from 'three';
import { surfaceOf } from '../core/defaults';
import { isHexColor, sectionsOf } from '../core/defaults';
import { faderEnd, primExtent } from '../core/primitives';
import { socketRows as coreSocketRows } from '../core/system';
import type { PanelConnector, SocketSlot } from '../core/system';
import { artIsClean, artMask, artPlacement, artRect, artworkStatus, getArtwork } from '../core/artwork';
import type { Build, Chassis, Engraving, Look, ResolvedModule } from '../core/types';
import { CONDENSED, D2R, MONO, SANS, SCRIPT, SERIF, cached, cachedBig, cachedIn, canvasTex, luminance, makeCanvas, mix, rng } from './shared';

type Ctx = CanvasRenderingContext2D;

/** draw text char by char with extra spacing (px), honouring ctx.textAlign = left | center | right */
export function spaced(ctx: Ctx, text: string, x: number, y: number, spacing: number, each?: (cx: number, w: number) => void): void {
  const chars = [...text];
  const widths = chars.map((c) => ctx.measureText(c).width);
  const total = widths.reduce((a, b) => a + b, 0) + spacing * Math.max(0, chars.length - 1);
  const align = ctx.textAlign;
  let cx = align === 'center' ? x - total / 2 : align === 'right' ? x - total : x;
  ctx.textAlign = 'left';
  chars.forEach((c, i) => {
    ctx.fillText(c, cx, y);
    each?.(cx + widths[i] / 2, widths[i]);
    cx += widths[i] + spacing;
  });
  ctx.textAlign = align;
}

/** keep only characters a printer / engraver can cut: basic Latin text and punctuation (no emoji, symbols or pictographs) */
export function engravable(text: string): string {
  return text.normalize('NFC').replace(/[^\x20-\x7E\u00A0-\u024F\u2010-\u2027\u2030-\u203A]/g, '').replace(/\s{2,}/g, ' ').trim();
}

function fontOf(font: Engraving['font'], px: number): string {
  switch (font) {
    case 'mono': return `600 ${px}px ${MONO}`;
    case 'serif': return `600 ${px}px ${SERIF}`;
    case 'script': return `500 ${px * 1.25}px ${SCRIPT}`;
    case 'stencil': return `800 ${px}px ${CONDENSED}`;
    default: return `600 ${px}px ${SANS}`;
  }
}

/* ------------------------------------------------------------------ */
/* Faceplate: colour + bump                                             */
/* ------------------------------------------------------------------ */

export interface FaceTextures { map: THREE.CanvasTexture; bump: THREE.CanvasTexture; draw(ch: Chassis, engravings: Engraving[]): void; dispose(): void }

export function createFaceTextures(): FaceTextures {
  const [c, ctx] = makeCanvas(16, 16);
  const [bc, bctx] = makeCanvas(16, 16);
  const map = canvasTex(c);
  const bump = canvasTex(bc, false);
  return {
    map, bump,
    dispose() { map.dispose(); bump.dispose(); },
    draw(ch, engravings) {
      const px = Math.min(4, 4096 / Math.max(ch.width, ch.depth));
      const W = Math.round(ch.width * px), H = Math.round(ch.depth * px);
      if (c.width !== W || c.height !== H) { c.width = W; c.height = H; bc.width = W; bc.height = H; map.dispose(); bump.dispose(); }
      const base = skinBase(ch);
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.globalAlpha = 1;
      ctx.fillStyle = base;
      ctx.fillRect(0, 0, W, H);
      // bump base: mid grey (skins and the brushed finish add their relief on top)
      bctx.setTransform(1, 0, 0, 1, 0, 0);
      bctx.globalAlpha = 1;
      bctx.fillStyle = '#808080';
      bctx.fillRect(0, 0, W, H);
      drawSkin(ctx, bctx, ch, W, H, px);
      if (ch.faceFinish === 'brushed') {
        // round 10: fine brushing. Every row of the plate gets its own faint grain from one tile of short, low-contrast
        // strokes (no gaps and no pile-ups of long lines, which read as heavy streaks once the plate is minified in the
        // top view); the bump carries only a whisper of it, so the anisotropic sheen does the rest
        const lightBase = luminance(base) > 0.4;
        const tile = brushTile();
        ctx.save(); bctx.save();
        const k = px / 4; // the tile is drawn for 4 px per mm
        ctx.scale(k, k); bctx.scale(k, k);
        ctx.globalAlpha = lightBase ? 0.55 : 0.4;
        ctx.fillStyle = ctx.createPattern(tile, 'repeat') ?? 'transparent';
        ctx.fillRect(0, 0, W / k, H / k);
        bctx.globalAlpha = 0.35;
        bctx.fillStyle = bctx.createPattern(tile, 'repeat') ?? 'transparent';
        bctx.fillRect(0, 0, W / k, H / k);
        ctx.restore(); bctx.restore();
        ctx.globalAlpha = 1; bctx.globalAlpha = 1;
      }
      // soft vignette so big plates do not look flat
      const vg = ctx.createRadialGradient(W / 2, H / 2, Math.min(W, H) * 0.3, W / 2, H / 2, Math.hypot(W, H) * 0.56);
      vg.addColorStop(0, 'rgba(0,0,0,0)');
      vg.addColorStop(1, 'rgba(0,0,0,0.16)');
      ctx.fillStyle = vg;
      ctx.fillRect(0, 0, W, H);
      drawSections(ctx, bctx, ch, px, base);
      // round 8: only engravings on the top panel are part of this canvas (walls, sides and part faces draw their own decals)
      for (const e of engravings) if (surfaceOf(e) === 'top') drawEngraving(ctx, bctx, e, px, base);
      map.needsUpdate = true;
      bump.needsUpdate = true;
    },
  };
}

/**
 * Round 10: one tile of fine brushing (1024 x 512 px, 4 px per mm, so 256 x 128 mm before it repeats): every pixel row
 * is a run of short strokes, each a little lighter or darker than the plate, never more than about 6 % either way.
 */
let brushTileCanvas: HTMLCanvasElement | null = null;
export function brushTile(): HTMLCanvasElement {
  if (brushTileCanvas) return brushTileCanvas;
  const [c, ctx] = makeCanvas(1024, 512);
  const r = rng(11);
  for (let y = 0; y < 512; y++) {
    const row = (r() - 0.5) * 0.6; // each row leans a little light or dark, so the lines read as lines up close
    let x = -r() * 120;
    while (x < 1024) {
      const len = 24 + r() * 150, v = row + (r() - 0.5);
      const a = Math.min(0.06, Math.abs(v) * 0.07);
      ctx.fillStyle = v > 0 ? `rgba(255,255,255,${a.toFixed(3)})` : `rgba(0,0,0,${a.toFixed(3)})`;
      // strokes wrap round the tile edge so the repeat has no seam
      ctx.fillRect(x, y, len, 1);
      if (x + len > 1024) ctx.fillRect(x - 1024, y, len, 1);
      if (x < 0) ctx.fillRect(x + 1024, y, len, 1);
      x += len;
    }
  }
  brushTileCanvas = c;
  return c;
}

/** a near-black the studio can still shape: pure black swallows every highlight */
export function neverBlack(hex: string, floor = 0.0052): string {
  const l = luminance(hex);
  return l >= floor ? hex : mix(hex, '#1b1b1e', Math.min(1, (floor - l) / floor) * 0.72);
}

/**
 * Round 7 faceplate panels: each section is painted in its own colour (a section without one is a shade away from the
 * plate, so the panels read) and every section border gets a seam: a dark gap with a lit edge, also pressed into the bump map.
 */
function drawSections(ctx: Ctx, bctx: Ctx, ch: Chassis, px: number, base: string): void {
  const list = sectionsOf(ch);
  if (!list.length) return;
  const light = luminance(base) > 0.45;
  list.forEach((s, i) => {
    const x = s.x * px, y = s.y * px, w = s.w * px, h = s.h * px;
    if (isHexColor(s.color)) { ctx.fillStyle = neverBlack(s.color); ctx.fillRect(x, y, w, h); }
    else { ctx.fillStyle = i % 2 ? (light ? 'rgba(0,0,0,0.035)' : 'rgba(255,255,255,0.022)') : (light ? 'rgba(255,255,255,0.05)' : 'rgba(0,0,0,0.1)'); ctx.fillRect(x, y, w, h); }
    // a faint top-lit gradient per panel, so two panels of one colour still differ at the seam
    const g = ctx.createLinearGradient(0, y, 0, y + h);
    g.addColorStop(0, 'rgba(255,255,255,0.03)'); g.addColorStop(1, 'rgba(0,0,0,0.06)');
    ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  });
  const seam = Math.max(2, 0.9 * px);
  for (const s of list) {
    const x = s.x * px, y = s.y * px, w = s.w * px, h = s.h * px;
    ctx.lineWidth = seam; ctx.strokeStyle = light ? 'rgba(20,20,24,0.78)' : '#020203';
    ctx.strokeRect(x, y, w, h);
    ctx.lineWidth = Math.max(1, 0.3 * px); ctx.strokeStyle = light ? 'rgba(255,255,255,0.7)' : 'rgba(255,255,255,0.1)';
    ctx.strokeRect(x + seam * 0.5 + ctx.lineWidth / 2, y + seam * 0.5 + ctx.lineWidth / 2, w - seam - ctx.lineWidth, h - seam - ctx.lineWidth);
    bctx.lineWidth = seam * 1.2; bctx.strokeStyle = '#161616';
    bctx.strokeRect(x, y, w, h);
  }
}

function drawSkin(ctx: Ctx, bctx: Ctx, ch: Chassis, W: number, H: number, px: number): void {
  const { pattern, colorA, colorB } = ch.skin;
  const sc = Math.max(0.2, ch.skin.scale) * px;
  const r = rng(11);
  switch (pattern) {
    case 'none': return;
    case 'artwork': {
      // round 11 (D9): the person's own picture, a full-colour UV print over Colour A (which fills round a contained
      // or see-through picture). Not loaded yet, or not on this device: the plain skin colour; the stage redraws once
      // the picture arrives (core/artwork subscribeArtwork)
      const art = getArtwork(ch.skin.art);
      // a picture that would taint this shared canvas is never drawn on it (R6-1)
      if (!artIsClean(art)) return;
      const r = artRect(W, H, art.w, art.h, artPlacement(ch.skin));
      ctx.save();
      ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.clip();
      ctx.imageSmoothingEnabled = true;
      ctx.imageSmoothingQuality = 'high';
      ctx.drawImage(art.image, r.x, r.y, r.w, r.h);
      ctx.restore();
      return;
    }
    case 'two-tone': {
      ctx.fillStyle = colorB;
      ctx.beginPath();
      ctx.moveTo(W * 0.62, 0); ctx.lineTo(W, 0); ctx.lineTo(W, H); ctx.lineTo(W * 0.62 - H * 0.35, H);
      ctx.closePath(); ctx.fill();
      break;
    }
    case 'stripe': {
      ctx.fillStyle = colorB;
      const x = W * 0.16, w = 16 * sc;
      ctx.fillRect(x, 0, w, H);
      ctx.fillRect(x + w + 5 * sc, 0, w * 0.3, H);
      break;
    }
    case 'carbon': {
      // 2x2 twill: each tow is a rounded bundle of fibres, lit across its width, with the weave relief in the bump
      const cell = Math.max(6, Math.round(3.4 * sc));
      const [t, tc] = makeCanvas(cell * 2, cell * 2);
      const [bt, btc] = makeCanvas(cell * 2, cell * 2);
      tc.fillStyle = mix(colorA, '#000000', 0.7); tc.fillRect(0, 0, cell * 2, cell * 2);
      btc.fillStyle = '#404040'; btc.fillRect(0, 0, cell * 2, cell * 2);
      const hi = mix(colorA, colorB, 0.5), lo = mix(colorA, '#000000', 0.6);
      for (let i = 0; i < 4; i++) {
        const x = (i % 2) * cell, y = Math.floor(i / 2) * cell;
        const horiz = (i === 0 || i === 3);
        const g = horiz ? tc.createLinearGradient(x, y, x, y + cell) : tc.createLinearGradient(x, y, x + cell, y);
        g.addColorStop(0, lo); g.addColorStop(horiz ? 0.42 : 0.58, horiz ? hi : mix(hi, lo, 0.6)); g.addColorStop(1, lo);
        tc.fillStyle = g; tc.fillRect(x, y, cell, cell);
        const bg = horiz ? btc.createLinearGradient(x, y, x, y + cell) : btc.createLinearGradient(x, y, x + cell, y);
        bg.addColorStop(0, '#3a3a3a'); bg.addColorStop(0.5, '#d0d0d0'); bg.addColorStop(1, '#3a3a3a');
        btc.fillStyle = bg; btc.fillRect(x, y, cell, cell);
        // individual fibres along the tow
        tc.strokeStyle = 'rgba(0,0,0,0.28)'; tc.lineWidth = 1;
        tc.beginPath();
        for (let k = 1; k < 4; k++) { const o = (cell * k) / 4; if (horiz) { tc.moveTo(x, y + o); tc.lineTo(x + cell, y + o); } else { tc.moveTo(x + o, y); tc.lineTo(x + o, y + cell); } }
        tc.stroke();
      }
      ctx.fillStyle = ctx.createPattern(t, 'repeat')!;
      ctx.fillRect(0, 0, W, H);
      bctx.fillStyle = bctx.createPattern(bt, 'repeat')!;
      bctx.fillRect(0, 0, W, H);
      break;
    }
    case 'camo': {
      const tones = [mix(colorA, colorB, 0.35), colorB, mix(colorA, '#000000', 0.35)];
      for (let i = 0; i < 90; i++) {
        ctx.fillStyle = tones[i % 3];
        const x = r() * W, y = r() * H;
        ctx.beginPath();
        for (let k = 0; k < 5; k++) ctx.ellipse(x + (r() - 0.5) * 50 * sc, y + (r() - 0.5) * 36 * sc, (10 + r() * 22) * sc, (7 + r() * 14) * sc, r() * Math.PI, 0, Math.PI * 2);
        ctx.fill();
      }
      break;
    }
    case 'gradient': {
      const g = ctx.createLinearGradient(0, H, W, 0);
      g.addColorStop(0, colorA); g.addColorStop(1, colorB);
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      break;
    }
    case 'speckle': {
      ctx.fillStyle = colorB;
      const n = Math.round((W * H) / (px * px) / (7 * ch.skin.scale));
      for (let i = 0; i < n; i++) {
        ctx.globalAlpha = 0.55 + r() * 0.45;
        const x = r() * W, y = r() * H, rad = (0.35 + r() * r() * r() * 2.6) * sc;
        ctx.beginPath(); ctx.ellipse(x, y, rad, rad * (0.6 + r() * 0.4), r() * Math.PI, 0, Math.PI * 2); ctx.fill();
      }
      ctx.globalAlpha = 1;
      break;
    }
    case 'grid': {
      ctx.strokeStyle = colorB; ctx.globalAlpha = 0.9; ctx.lineWidth = Math.max(1.5, 0.45 * px);
      const step = 10 * sc;
      ctx.beginPath();
      for (let x = step / 2; x < W; x += step) { ctx.moveTo(x, 0); ctx.lineTo(x, H); }
      for (let y = step / 2; y < H; y += step) { ctx.moveTo(0, y); ctx.lineTo(W, y); }
      ctx.stroke();
      // lighter crosses at the intersections, as on a cutting mat
      ctx.globalAlpha = 1; ctx.fillStyle = mix(colorB, '#ffffff', 0.35);
      const dot = Math.max(1.5, 0.6 * px);
      for (let x = step / 2; x < W; x += step) for (let y = step / 2; y < H; y += step) ctx.fillRect(x - dot, y - dot, dot * 2, dot * 2);
      break;
    }
    case 'wood': drawGrain(ctx, W, H, colorA, colorB, sc / 4, bctx); break;
  }
}

/** flat-sawn timber: tonal bands, fine grain lines that follow one shared wave field, cathedral arches and open pores (plus relief when a bump context is given) */
const HSL = { h: 0, s: 0, l: 0 };
const woodC = new THREE.Color();
/**
 * Timber tones for any picked colour: the hue is pulled into the brown range (oak to walnut), the saturation into what
 * wood can have, and the lightness follows the pick (white gives pale oak, black gives dark walnut). `base` is the board
 * colour, `dark` the late-wood grain. The second skin colour is ignored: wood grain is never pink or blue.
 */
export function woodPalette(a: string): { base: string; dark: string } {
  woodC.set(a).getHSL(HSL);
  const brownish = HSL.s > 0.12 && HSL.h > 0.035 && HSL.h < 0.125;
  const h = brownish ? HSL.h : 0.075 + (HSL.l - 0.5) * 0.03;
  const sat = THREE.MathUtils.clamp(brownish ? HSL.s : 0.46 - HSL.l * 0.1, 0.3, 0.6);
  const l = THREE.MathUtils.clamp(0.2 + HSL.l * 0.4, 0.2, 0.6);
  const base = `#${woodC.setHSL(h, sat, l).getHexString()}`;
  const dark = `#${woodC.setHSL(Math.max(0.03, h - 0.02), Math.min(0.7, sat + 0.08), l * 0.36).getHexString()}`;
  return { base, dark };
}
/** the colour the faceplate reads as under its skin (used for legend ink and screw colour) */
export function skinBase(ch: Pick<Chassis, 'faceColor' | 'skin'>): string {
  return ch.skin.pattern === 'none' ? ch.faceColor : ch.skin.pattern === 'wood' ? woodPalette(ch.skin.colorA).base : ch.skin.colorA;
}
/**
 * N16: a skin pattern covers the whole faceplate with its own two colours, so the faceplate colour is hidden while a
 * pattern is on. UI can use this to say so next to the faceplate colour ("covered by the skin pattern").
 */
export function faceColorHiddenBySkin(ch: Pick<Chassis, 'skin'>): boolean {
  return ch.skin.pattern !== 'none';
}

function drawGrain(ctx: Ctx, W: number, H: number, a0: string, _b: string, sc: number, bctx?: Ctx): void {
  const r = rng(23);
  const { base: a, dark: b } = woodPalette(a0);
  const dark = mix(a, b, 0.8), mid = mix(a, b, 0.4), light = mix(a, '#f2d6a2', 0.3);
  void _b;
  ctx.fillStyle = a; ctx.fillRect(0, 0, W, H);
  const p1 = r() * 6, p2 = r() * 6, p3 = r() * 6;
  const f1 = 0.0016 / sc, f2 = 0.0047 / sc;
  // one wave field for every line, so the grain never crosses itself
  const wave = (x: number, y: number): number => (Math.sin(x * f1 + p1 + y * 0.0019 / sc) * 16 + Math.sin(x * f2 + p2 + y * 0.004 / sc) * 5 + Math.sin(x * f2 * 2.7 + p3) * 1.6) * sc;
  const line = (c: Ctx, y0: number): void => {
    c.beginPath();
    for (let x = -8; x <= W + 8; x += 12) { const y = y0 + wave(x, y0); if (x === -8) c.moveTo(x, y); else c.lineTo(x, y); }
    c.stroke();
  };
  // broad early / late wood bands
  for (let y = -40 * sc; y < H + 40 * sc;) {
    const w = (5 + r() * r() * 46) * sc;
    ctx.strokeStyle = r() > 0.45 ? mid : light; ctx.globalAlpha = 0.25 + r() * 0.45; ctx.lineWidth = w;
    line(ctx, y + w / 2);
    y += w * (0.8 + r() * 0.9);
  }
  // fine growth lines
  for (let y = -30 * sc; y < H + 30 * sc;) {
    const w = (0.5 + r() * r() * 2.2) * sc;
    const v = r();
    ctx.strokeStyle = v > 0.2 ? dark : light; ctx.globalAlpha = v > 0.2 ? 0.22 + r() * 0.5 : 0.25; ctx.lineWidth = w;
    line(ctx, y);
    if (bctx && v > 0.55) { bctx.strokeStyle = 'rgba(0,0,0,0.5)'; bctx.lineWidth = Math.max(1, w); line(bctx, y); }
    y += (1.4 + r() * r() * 9) * sc;
  }
  // cathedral arches: nested stretched loops, as on a flat-sawn board
  const arches = Math.max(2, Math.round((W * H) / (700000 * sc * sc)));
  for (let k = 0; k < Math.min(arches, 7); k++) {
    const cx = r() * W, cy = (0.15 + r() * 0.7) * H, n = 5 + Math.floor(r() * 6), stretch = 7 + r() * 7;
    for (let i = 1; i <= n; i++) {
      const ry = i * (3.2 + r() * 1.2) * sc, rx = ry * stretch;
      ctx.strokeStyle = dark; ctx.globalAlpha = 0.5 * (1 - i / (n + 2)) + 0.12; ctx.lineWidth = (0.7 + r() * 1.3) * sc;
      ctx.beginPath(); ctx.ellipse(cx, cy + wave(cx, cy), rx, ry, 0, 0, Math.PI * 2); ctx.stroke();
    }
  }
  // open pores: short dark dashes along the grain
  ctx.strokeStyle = mix(b, '#000000', 0.35); ctx.lineWidth = Math.max(0.6, 0.55 * sc);
  if (bctx) { bctx.strokeStyle = 'rgba(0,0,0,0.6)'; bctx.lineWidth = Math.max(1, 0.7 * sc); }
  const pores = Math.min(9000, Math.round((W * H) / (900 * sc * sc)));
  for (let i = 0; i < pores; i++) {
    const x = r() * W, y0 = r() * H, len = (3 + r() * 14) * sc, y = y0 + wave(x, y0);
    ctx.globalAlpha = 0.18 + r() * 0.4;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + len, y0 + wave(x + len, y0)); ctx.stroke();
    if (bctx && i % 2 === 0) { bctx.beginPath(); bctx.moveTo(x, y); bctx.lineTo(x + len, y0 + wave(x + len, y0)); bctx.stroke(); }
  }
  ctx.globalAlpha = 1;
}

/** side-cheek timber (Stage maps the cheek into the 0..1 range of this board; mirrored wrap keeps any overshoot seamless) */
export function woodTex(a: string, b: string): THREE.CanvasTexture {
  return cached(`wood:${a}:${b}`, () => {
    const [c, ctx] = makeCanvas(1024, 256);
    drawGrain(ctx, 1024, 256, a, b, 0.5);
    const t = canvasTex(c);
    t.wrapS = t.wrapT = THREE.MirroredRepeatWrapping;
    return t;
  });
}

/**
 * Round 11 (D9): a logo engraving. Painted = the picture in full colour; etched and deep cut = a one-colour mark of its
 * shape (core/artwork `artMask`), with the same light and shadow edges as cut text. `size` is the picture's height.
 * Returns false when there is no picture to draw (then the caller draws the text: the picture is not on this device).
 */
function drawArtEngraving(ctx: Ctx, bctx: Ctx, e: Engraving, px: number, base: string): boolean {
  const art = getArtwork(e.art);
  // a picture that would taint the canvas is never drawn (R6-1): the name stands in
  if (!artIsClean(art)) return false;
  const h = e.size * px, w = h * (art.w / Math.max(1, art.h));
  const light = luminance(base) > 0.45;
  const pass = (c: Ctx, img: CanvasImageSource, dx: number, dy: number): void => {
    c.save();
    c.translate(e.x * px, e.y * px);
    c.rotate(e.rot * D2R);
    c.imageSmoothingEnabled = true;
    c.imageSmoothingQuality = 'high';
    c.drawImage(img, -w / 2 + dx, -h / 2 + dy, w, h);
    c.restore();
  };
  if (e.style === 'printed') { pass(ctx, art.image, 0, 0); return true; }
  const edge = 0.035 * e.size * px + 0.6;
  pass(ctx, artMask(art, light ? 'rgba(255,255,255,0.75)' : 'rgba(255,255,255,0.2)'), 0, edge);
  pass(ctx, artMask(art, 'rgba(0,0,0,0.55)'), 0, -edge * 0.5);
  pass(ctx, artMask(art, e.style === 'engraved' ? mix(base, '#000000', light ? 0.38 : 0.62) : e.color), 0, 0);
  pass(bctx, artMask(art, e.style === 'engraved' ? '#161616' : '#4a4a4a'), 0, 0);
  return true;
}

function drawEngraving(ctx: Ctx, bctx: Ctx, e: Engraving, px: number, base: string): void {
  if (e.art) {
    if (drawArtEngraving(ctx, bctx, e, px, base)) return;
    // still loading: nothing yet (no flash of the name); not on this device: the name stands in for the picture
    if (artworkStatus(e.art) !== 'missing') return;
  }
  const text = engravable(e.text ?? '');
  if (!text) return;
  const fpx = (e.size * px) / 0.72;
  const sp = e.letterSpacing * fpx + (e.font === 'stencil' ? fpx * 0.12 : 0);
  const light = luminance(base) > 0.45;
  const pass = (c: Ctx, dx: number, dy: number, fill: string, stencilFill?: string): void => {
    c.save();
    c.translate(e.x * px, e.y * px);
    c.rotate(e.rot * D2R);
    c.font = fontOf(e.font, fpx);
    c.textAlign = 'center';
    c.textBaseline = 'middle';
    c.fillStyle = fill;
    spaced(c, text, dx, dy, sp, e.font === 'stencil' && stencilFill ? (cx, w) => {
      c.fillStyle = stencilFill; c.fillRect(cx - fpx * 0.035, -fpx * 0.6 + dy, fpx * 0.07, fpx * 1.2); c.fillStyle = fill; void w;
    } : undefined);
    c.restore();
  };
  const edge = 0.07 * e.size * px + 0.6;
  if (e.style === 'printed') {
    pass(ctx, 0, 0, e.color, base);
    return;
  }
  if ((e.style as string) === 'etched' || (e.style as string) === 'laser') {
    // laser-etched: the coating is burnt off, so the mark is lighter and matte, with only a hair of depth
    pass(ctx, 0, -edge * 0.3, 'rgba(0,0,0,0.3)');
    pass(ctx, 0, 0, mix(base, '#ffffff', light ? 0.6 : 0.42), base);
    pass(bctx, 0, 0, '#6a6a6a', '#808080');
    return;
  }
  pass(ctx, 0, edge, light ? 'rgba(255,255,255,0.75)' : 'rgba(255,255,255,0.2)');
  pass(ctx, 0, -edge * 0.5, 'rgba(0,0,0,0.55)');
  if (e.style === 'engraved') pass(ctx, 0, 0, mix(base, '#000000', light ? 0.38 : 0.62), base);
  else pass(ctx, 0, 0, e.color, base);
  pass(bctx, 0, 0, e.style === 'engraved' ? '#161616' : '#4a4a4a', '#808080');
}

/** one engraving as its own small canvas (walls, sides and part faces), `w` x `h` mm with the text centred and upright */
export function engravingDecalTex(e: Engraving, base: string, w: number, h: number): THREE.CanvasTexture {
  // a logo engraving is keyed by its picture and whether that has arrived, so the decal is drawn again once it loads
  const art = e.art ? `${e.art}:${artworkStatus(e.art)}` : '';
  const key = `${e.text}|${e.size}|${e.font}|${e.style}|${e.color}|${e.letterSpacing}|${base}|${Math.round(w)}|${Math.round(h)}|${art}`;
  return cachedIn('engrave-decal', 24, key, () => {
    const px = Math.max(2, Math.min(8, 2048 / Math.max(w, h)));
    const [c, ctx] = makeCanvas(w * px, h * px);
    const [, bctx] = makeCanvas(2, 2);
    drawEngraving(ctx, bctx, { ...e, x: w / 2, y: h / 2, rot: 0 }, px, base);
    return canvasTex(c);
  });
}

/* ------------------------------------------------------------------ */
/* Per-module print layer: legends, labels, fader slots + ticks, soft contact shadows */
/* ------------------------------------------------------------------ */

export const PRINT_MARGIN = 10;
/** kinds that get a contact shadow / cut-out in the print layer (anything else, including kinds from newer data, is left alone) */
const PRINT_KINDS = new Set(['button', 'pad', 'knob', 'encoder', 'fader', 'jog', 'screen', 'meter', 'touchstrip', 'switch', 'tonearm', 'xypad']);

/**
 * C1-8: what a part's print depends on besides its own primitives (which the caller keys by its layout signature): the
 * legend ink and switch from the look, and the plate under it, only through its lightness and through which own-coloured
 * labels stay readable on it. Accent, cap, button and pad colours and the glow do not change the print, so a colour
 * scrub or the glow slider never redraws it. Same key, same picture.
 */
export function printKey(rm: Pick<ResolvedModule, 'primitives'>, look: Pick<Look, 'legendColor' | 'legends'>, face = '#151517'): string {
  const faceLum = luminance(face);
  let labels = '';
  if (look.legends) for (const rp of rm.primitives) {
    const p = rp.prim as { kind?: string; color?: unknown };
    if (p?.kind === 'label' && isHexColor(p.color)) labels += Math.abs(luminance(p.color as string) - faceLum) > 0.12 ? '1' : '0';
  }
  return `${look.legendColor}|${look.legends ? 1 : 0}|${faceLum > 0.5 ? 1 : 0}|${labels}`;
}

/** C1-8: how many part prints were drawn (dev and tests: a colour scrub must not add any) */
export const printStats = { draws: 0 };
export function drawModulePrint(rm: ResolvedModule, look: Look, face = '#151517'): { tex: THREE.CanvasTexture; w: number; h: number } {
  printStats.draws++;
  const b = rm.bounds;
  const w = b.w + PRINT_MARGIN * 2, h = b.h + PRINT_MARGIN * 2;
  const px = Math.min(6, 2560 / Math.max(w, h));
  const [c, ctx] = makeCanvas(w * px, h * px);
  ctx.scale(px, px);
  ctx.translate(PRINT_MARGIN - b.x, PRINT_MARGIN - b.y);
  // legends must stay readable whatever the plate colour: flip an ink that would vanish, print heavier and darker on light plates
  const lightFace = luminance(face) > 0.5;
  const inkLum = luminance(look.legendColor);
  const ink = lightFace ? (inkLum > 0.4 ? '#232327' : mix(look.legendColor, '#000000', 0.4)) : inkLum < 0.25 ? '#e9e9ee' : look.legendColor;
  const legendWeight = 700;
  // 1. contact shadows
  for (const rp of rm.primitives) {
    const p = rp.prim;
    if (p.kind === 'label' || !PRINT_KINDS.has(p.kind)) continue;
    const e = primExtent(p);
    ctx.save();
    ctx.translate(rp.fx, rp.fy);
    ctx.rotate(rp.frot * D2R);
    const tall = p.kind === 'jog' ? 9 : p.kind === 'knob' || p.kind === 'encoder' ? 5 : p.kind === 'fader' ? 0 : 2.6;
    if (tall) {
      ctx.shadowColor = 'rgba(0,0,0,0.6)';
      ctx.shadowBlur = tall * px;
      ctx.shadowOffsetY = tall * 0.3 * px;
      ctx.fillStyle = 'rgba(0,0,0,0.5)';
      ctx.beginPath();
      if (p.kind === 'jog' || p.kind === 'knob' || p.kind === 'encoder' || p.kind === 'tonearm' || (p.kind === 'button' && p.shape === 'round')) ctx.ellipse(0, 0, e.w / 2 - 0.4, e.h / 2 - 0.4, 0, 0, Math.PI * 2);
      else ctx.roundRect(-e.w / 2 + 0.4, -e.h / 2 + 0.4, e.w - 0.8, e.h - 0.8, 1.5);
      ctx.fill();
    }
    ctx.shadowColor = 'transparent';
    if (p.kind === 'button' || p.kind === 'pad' || p.kind === 'knob' || p.kind === 'encoder') {
      // the cut-out each cap sits in: a chamfer that catches the light, then the dark shadowed gap of the well
      const g = p.kind === 'pad' ? 1.2 : p.kind === 'button' ? 0.9 : 0.7;
      const well = (grow: number): void => {
        ctx.beginPath();
        if (p.kind !== 'pad' && (p.kind !== 'button' || p.shape === 'round')) ctx.ellipse(0, 0, e.w / 2 + grow, e.h / 2 + grow, 0, 0, Math.PI * 2);
        else ctx.roundRect(-e.w / 2 - grow, -e.h / 2 - grow, e.w + grow * 2, e.h + grow * 2, p.kind === 'button' && p.shape === 'pill' ? Math.min(e.w, e.h) / 2 + grow : 2.6 + grow);
      };
      ctx.fillStyle = lightFace ? 'rgba(255,255,255,0.7)' : 'rgba(255,255,255,0.13)';
      well(g + 0.32); ctx.fill();
      ctx.fillStyle = lightFace ? 'rgba(20,20,26,0.62)' : 'rgba(0,0,0,0.92)';
      well(g); ctx.fill();
    }
    if (p.kind === 'fader') {
      // round 13: a mini fader's slot is shorter and slimmer (the same length three/Prims.tsx faderSlotLen draws)
      const len = p.travel + faderEnd(p) * 2 - (p.mini ? 3 : 6);
      const vert = p.orientation === 'vertical';
      const sw = p.mini ? 0.75 : 1;
      ctx.fillStyle = 'rgba(0,0,0,0.35)';
      ctx.beginPath(); ctx.roundRect(vert ? -3 * sw : -len / 2 - 1.2, vert ? -len / 2 - 1.2 : -3 * sw, vert ? 6 * sw : len + 2.4, vert ? len + 2.4 : 6 * sw, 2.4); ctx.fill();
      // chamfered lip (lit side), the dark slot, a faint dust-brush line deep inside, and the end-stop screws
      ctx.fillStyle = lightFace ? 'rgba(255,255,255,0.8)' : 'rgba(255,255,255,0.16)';
      ctx.beginPath(); ctx.roundRect(vert ? -2.1 * sw : -len / 2 - 0.5, vert ? -len / 2 - 0.5 : -2.1 * sw, vert ? 4.2 * sw : len + 1, vert ? len + 1 : 4.2 * sw, 1.9); ctx.fill();
      ctx.fillStyle = '#020203';
      ctx.beginPath(); ctx.roundRect(vert ? -1.7 * sw : -len / 2, vert ? -len / 2 : -1.7 * sw, vert ? 3.4 * sw : len, vert ? len : 3.4 * sw, 1.5); ctx.fill();
      ctx.fillStyle = 'rgba(255,255,255,0.09)';
      ctx.beginPath(); ctx.roundRect(vert ? -0.25 : -len / 2 + 1.5, vert ? -len / 2 + 1.5 : -0.25, vert ? 0.5 : len - 3, vert ? len - 3 : 0.5, 0.25); ctx.fill();
      for (const s of [-1, 1]) {
        const t = s * (len / 2 + 1.75);
        const cx = vert ? 0 : t, cy = vert ? t : 0;
        ctx.fillStyle = lightFace ? '#8f939b' : '#3b3d43'; ctx.beginPath(); ctx.arc(cx, cy, 1.1, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = lightFace ? '#c9ccd3' : '#5a5d65'; ctx.beginPath(); ctx.arc(cx - 0.12, cy - 0.16, 0.85, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = '#0a0a0c'; ctx.lineWidth = 0.3; ctx.beginPath(); ctx.moveTo(cx - 0.5, cy - 0.5); ctx.lineTo(cx + 0.5, cy + 0.5); ctx.moveTo(cx + 0.5, cy - 0.5); ctx.lineTo(cx - 0.5, cy + 0.5); ctx.stroke();
      }
      if (p.scale !== false && look.legends) {
        ctx.strokeStyle = ink; ctx.lineCap = 'butt';
        for (let i = 0; i <= 10; i++) {
          const t = -p.travel / 2 + (p.travel * i) / 10;
          const major = i % 5 === 0;
          ctx.globalAlpha = major ? 1 : 0.7; ctx.lineWidth = major ? 0.6 : 0.4;
          const a = 9.5, l = major ? 4 : 2.4;
          ctx.beginPath();
          for (const s of [-1, 1]) {
            if (vert) { ctx.moveTo(s * a, t); ctx.lineTo(s * (a + l), t); } else { ctx.moveTo(t, s * a); ctx.lineTo(t, s * (a + l)); }
          }
          ctx.stroke();
        }
        ctx.globalAlpha = 1;
        // round 8 printed numbers beside the ticks: level 10 at the top down to 0, or tempo 0 in the middle and the range toward each end
        if (p.scaleNumbers) {
          ctx.fillStyle = ink; ctx.font = `600 ${1.7 / 0.72}px ${SANS}`; ctx.textBaseline = 'middle';
          const nums = p.scaleNumbers === 'tempo' ? ['-8', '-4', '0', '+4', '+8'] : ['10', '', '5', '', '0'];
          nums.forEach((n, i) => {
            if (!n) return;
            const t = -p.travel / 2 + (p.travel * i) / 4;
            if (vert) { ctx.textAlign = 'left'; ctx.fillText(n, 14.6, t); } else { ctx.save(); ctx.translate(t, 14.6); ctx.textAlign = 'center'; ctx.fillText(n, 0, 0.6); ctx.restore(); }
          });
        }
      }
    }
    if (look.legends && (p.kind === 'knob' || (p.kind === 'switch' && p.style === 'rotary'))) {
      const R = (p.kind === 'knob' ? p.diameter : Math.min(p.w, p.h)) / 2 + 2.2;
      const n = p.kind === 'knob' ? (p.detent ? 3 : 2) : Math.max(2, p.positions);
      ctx.fillStyle = ink; ctx.strokeStyle = ink; ctx.lineCap = 'round';
      if (p.kind === 'knob' && p.tickRing) {
        // round 7 printed tick ring: 11 marks from 7 o'clock to 5 o'clock on a ring about 1.5 x the cap, long ones at the ends and the centre
        const Rt = Math.max(R + 1.2, (p.diameter / 2) * 1.42);
        for (let i = 0; i < 11; i++) {
          const a = (-150 + 30 * i) * D2R - Math.PI / 2;
          const major = i === 0 || i === 10 || i === 5;
          ctx.globalAlpha = major ? 1 : 0.85; ctx.lineWidth = major ? 0.62 : 0.46; ctx.lineCap = 'butt';
          const r0 = Rt - (major ? 1.7 : 1.1), r1 = Rt + 0.3;
          ctx.beginPath(); ctx.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); ctx.lineTo(Math.cos(a) * r1, Math.sin(a) * r1); ctx.stroke();
          // round 8: 0 to 10 printed just outside the tick ring (upright whatever the part's turn)
          if (p.tickNumbers && i % 2 === 0) {
            const rn = Rt + 1.9;
            ctx.save(); ctx.globalAlpha = 1; ctx.translate(Math.cos(a) * rn, Math.sin(a) * rn); ctx.rotate(-rp.frot * D2R);
            ctx.font = `600 ${1.45 / 0.72}px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(String(i), 0, 0); ctx.restore();
          }
        }
      } else if (p.kind === 'knob') {
        const ticks = p.diameter < 13 ? 7 : 11;
        for (let i = 0; i < ticks; i++) {
          const a = (-135 + (270 * i) / (ticks - 1)) * D2R - Math.PI / 2;
          const major = i === 0 || i === ticks - 1 || (p.detent && i === (ticks - 1) / 2);
          ctx.globalAlpha = major ? 1 : 0.6; ctx.lineWidth = major ? 0.5 : 0.32;
          const r0 = R - 0.9, r1 = R + (major ? 0.5 : 0);
          ctx.beginPath(); ctx.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); ctx.lineTo(Math.cos(a) * r1, Math.sin(a) * r1); ctx.stroke();
        }
      } else {
        for (let i = 0; i < n; i++) {
          const a = (-135 + (270 * i) / (n - 1)) * D2R - Math.PI / 2;
          ctx.globalAlpha = 0.9;
          ctx.beginPath(); ctx.arc(Math.cos(a) * R, Math.sin(a) * R, 0.5, 0, Math.PI * 2); ctx.fill();
        }
      }
      ctx.globalAlpha = 1;
    }
    ctx.restore();
  }
  // 2. legends + labels (kept upright on the faceplate whatever the module rotation)
  if (look.legends) {
    ctx.fillStyle = ink;
    for (const rp of rm.primitives) {
      const p = rp.prim;
      if (p.kind === 'label') {
        const txt = engravable(String(p.text ?? ''));
        if (!txt) continue;
        const title = p.variant === 'title';
        let fpx = (Number(p.size) || 2.6) / 0.72, sp = fpx * 0.72 * 0.16;
        const weight = p.weight === 'bold' || title ? 700 : 600;
        ctx.font = `${weight} ${fpx}px ${SANS}`;
        const align = p.align === 'left' || p.align === 'right' ? p.align : 'center';
        // the widest the text may run: shrink to fit (never below 60 %, so it stays legible)
        let tw = ctx.measureText(txt).width + sp * Math.max(0, txt.length - 1);
        if (typeof p.maxWidth === 'number' && p.maxWidth > 2 && tw > p.maxWidth) {
          const k = Math.max(0.6, p.maxWidth / tw);
          fpx *= k; sp *= k; tw *= k;
          ctx.font = `${weight} ${fpx}px ${SANS}`;
        }
        // an own ink colour is kept unless it would vanish on this plate
        const own = isHexColor(p.color) && Math.abs(luminance(p.color) - luminance(face)) > 0.12 ? p.color : ink;
        ctx.fillStyle = own;
        ctx.textAlign = align; ctx.textBaseline = 'middle';
        spaced(ctx, txt, rp.fx, rp.fy, sp);
        if (title) {
          const x0 = align === 'center' ? rp.fx - tw / 2 : align === 'left' ? rp.fx : rp.fx - tw;
          const lw = Math.max(tw, typeof p.maxWidth === 'number' ? p.maxWidth : 0);
          const lx = align === 'center' ? rp.fx - lw / 2 : align === 'left' ? x0 : rp.fx - lw;
          ctx.globalAlpha = 0.75; ctx.fillRect(lx, rp.fy + fpx * 0.62, lw, 0.28); ctx.globalAlpha = 1;
        }
        ctx.fillStyle = ink;
        continue;
      }
      const pos = p.legendPos ?? 'above';
      let e = primExtent(p);
      if (rp.frot % 180 !== 0) e = { w: e.h, h: e.w };
      // round 8 second legend line (about 70 % size, its own colour): under the first legend, or under the control when the first sits on the cap
      const l2 = p.legend2 ? engravable(String(p.legend2)) : '';
      if (l2) {
        const pad2 = p.kind === 'knob' ? 4.4 : p.kind === 'fader' ? 3 : 2.4;
        const under = !p.legend || pos === 'on' || pos === 'none' || pos === 'below';
        const y2 = under ? rp.fy + e.h / 2 + pad2 + (pos === 'below' && p.legend ? 3.2 : 0) : pos === 'above' ? rp.fy - e.h / 2 - pad2 + 2.9 : rp.fy + 2.9;
        const x2 = pos === 'left' && !under ? rp.fx - e.w / 2 - pad2 * 0.7 : pos === 'right' && !under ? rp.fx + e.w / 2 + pad2 * 0.7 : rp.fx;
        ctx.save();
        ctx.fillStyle = isHexColor(p.legend2Color) && Math.abs(luminance(p.legend2Color) - luminance(face)) > 0.12 ? p.legend2Color : ink;
        ctx.font = `${legendWeight} ${(2.75 * 0.7) / 0.72}px ${SANS}`; ctx.textBaseline = 'middle';
        ctx.textAlign = pos === 'left' && !under ? 'right' : pos === 'right' && !under ? 'left' : 'center';
        spaced(ctx, l2, x2, y2, 0.22);
        ctx.restore();
      }
      if (!p.legend || pos === 'none' || pos === 'on') continue;
      const pad = p.kind === 'knob' ? 4.4 : p.kind === 'fader' ? 3 : 2.4;
      ctx.font = `${legendWeight} ${2.75 / 0.72}px ${SANS}`;
      ctx.textBaseline = 'middle';
      let x = rp.fx, y = rp.fy;
      ctx.textAlign = 'center';
      if (pos === 'above') y -= e.h / 2 + pad;
      else if (pos === 'below') y += e.h / 2 + pad;
      else if (pos === 'left') { x -= e.w / 2 + pad * 0.7; ctx.textAlign = 'right'; }
      else { x += e.w / 2 + pad * 0.7; ctx.textAlign = 'left'; }
      spaced(ctx, engravable(p.legend), x, y, 0.3);
    }
  }
  return { tex: canvasTex(c), w, h };
}

/* ------------------------------------------------------------------ */
/* Glyphs on caps                                                       */
/* ------------------------------------------------------------------ */

export function glyphTex(icon: string | undefined, text: string | undefined, w: number, h: number, color: string): THREE.CanvasTexture {
  return cached(`glyph:${icon}:${text}:${w}:${h}:${color}`, () => {
    const px = Math.min(32, 512 / Math.max(w, h));
    const [c, ctx] = makeCanvas(w * px, h * px);
    const W = c.width, H = c.height, s = Math.min(W, H) * 0.3;
    ctx.translate(W / 2, H / 2);
    ctx.fillStyle = color; ctx.strokeStyle = color; ctx.lineWidth = s * 0.22; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const tri = (dir: number, ox = 0, k = 1): void => { // dir 0 right, 1 down, 2 left, 3 up
      ctx.save(); ctx.translate(ox, 0); ctx.rotate((dir * Math.PI) / 2);
      ctx.beginPath(); ctx.moveTo(-s * 0.55 * k, -s * 0.7 * k); ctx.lineTo(s * 0.7 * k, 0); ctx.lineTo(-s * 0.55 * k, s * 0.7 * k); ctx.closePath(); ctx.fill(); ctx.restore();
    };
    const label = (t: string): void => {
      let f = Math.min(H * 0.42, (W * 0.8) / (t.length * 0.68));
      ctx.font = `700 ${f}px ${SANS}`;
      const m = ctx.measureText(t).width + f * 0.08 * t.length;
      if (m > W * 0.84) { f *= (W * 0.84) / m; ctx.font = `700 ${f}px ${SANS}`; }
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      spaced(ctx, t, 0, f * 0.04, f * 0.08);
    };
    switch (icon) {
      case 'play-pause': tri(0, -s * 0.55, 0.85); ctx.fillRect(s * 0.3, -s * 0.6, s * 0.26, s * 1.2); ctx.fillRect(s * 0.74, -s * 0.6, s * 0.26, s * 1.2); break;
      case 'cue': label('CUE'); break;
      case 'sync': label('SYNC'); break;
      case 'shift': ctx.beginPath(); ctx.moveTo(0, -s * 0.8); ctx.lineTo(s * 0.8, 0); ctx.lineTo(s * 0.35, 0); ctx.lineTo(s * 0.35, s * 0.7); ctx.lineTo(-s * 0.35, s * 0.7); ctx.lineTo(-s * 0.35, 0); ctx.lineTo(-s * 0.8, 0); ctx.closePath(); ctx.stroke(); break;
      case 'loop': ctx.beginPath(); ctx.roundRect(-s * 0.9, -s * 0.5, s * 1.8, s, s * 0.5); ctx.stroke(); tri(0, s * 0.05, 0.42); break;
      case 'load': ctx.beginPath(); ctx.moveTo(0, -s * 0.8); ctx.lineTo(0, s * 0.2); ctx.moveTo(-s * 0.45, -s * 0.2); ctx.lineTo(0, s * 0.3); ctx.lineTo(s * 0.45, -s * 0.2); ctx.moveTo(-s * 0.8, s * 0.75); ctx.lineTo(s * 0.8, s * 0.75); ctx.stroke(); break;
      case 'back': ctx.beginPath(); ctx.moveTo(-s * 0.2, -s * 0.7); ctx.lineTo(-s * 0.8, -s * 0.15); ctx.lineTo(-s * 0.2, s * 0.4); ctx.moveTo(-s * 0.8, -s * 0.15); ctx.lineTo(s * 0.3, -s * 0.15); ctx.arc(s * 0.3, s * 0.3, s * 0.45, -Math.PI / 2, Math.PI / 2); ctx.lineTo(-s * 0.3, s * 0.75); ctx.stroke(); break;
      case 'headphones': ctx.beginPath(); ctx.arc(0, s * 0.1, s * 0.75, Math.PI, 0); ctx.stroke(); ctx.beginPath(); ctx.roundRect(-s * 0.98, s * 0.05, s * 0.42, s * 0.75, s * 0.14); ctx.roundRect(s * 0.56, s * 0.05, s * 0.42, s * 0.75, s * 0.14); ctx.fill(); break;
      case 'mic': ctx.beginPath(); ctx.roundRect(-s * 0.28, -s * 0.9, s * 0.56, s * 1.1, s * 0.28); ctx.fill(); ctx.beginPath(); ctx.arc(0, -s * 0.05, s * 0.6, 0, Math.PI); ctx.moveTo(0, s * 0.55); ctx.lineTo(0, s * 0.95); ctx.stroke(); break;
      case 'star': ctx.beginPath(); for (let i = 0; i < 10; i++) { const a = (i * Math.PI) / 5 - Math.PI / 2, r = i % 2 ? s * 0.4 : s * 0.95; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); } ctx.closePath(); ctx.fill(); break;
      case 'right': tri(0); break;
      case 'down': tri(1); break;
      case 'left': tri(2); break;
      case 'up': tri(3); break;
      case 'plus': ctx.beginPath(); ctx.moveTo(-s * 0.7, 0); ctx.lineTo(s * 0.7, 0); ctx.moveTo(0, -s * 0.7); ctx.lineTo(0, s * 0.7); ctx.stroke(); break;
      case 'minus': ctx.beginPath(); ctx.moveTo(-s * 0.7, 0); ctx.lineTo(s * 0.7, 0); ctx.stroke(); break;
      default: if (text) label(engravable(text));
    }
    return canvasTex(c);
  });
}

/* ------------------------------------------------------------------ */
/* Screens                                                              */
/* ------------------------------------------------------------------ */

const BAND = ['#2d7dff', '#ff9a1f', '#f4f4f6'];

function waveform(ctx: Ctx, x: number, y: number, w: number, h: number, seed: number, step = 3, played = -1): void {
  const r = rng(seed);
  let env = 0.5;
  for (let i = 0; i < w; i += step) {
    env = Math.max(0.12, Math.min(1, env + (r() - 0.5) * 0.35));
    const beat = (i / step) % 16 < 2 ? 1 : 0.62;
    const a = env * beat * h * 0.5;
    const dim = played >= 0 && i / w < played;
    [1, 0.62, 0.3].forEach((k, bi) => {
      ctx.fillStyle = BAND[bi]; ctx.globalAlpha = dim ? 0.35 : 1;
      const hh = a * k * (0.75 + r() * 0.25);
      ctx.fillRect(x + i, y + h / 2 - hh, step - 1, hh * 2);
    });
  }
  ctx.globalAlpha = 1;
}

/** `bpm`: the tempo to print (Play mode passes the live value; omitted = the demo number, as before round 8) */
export function screenTex(content: string, w: number, h: number, accent: string, bpm?: string): THREE.CanvasTexture {
  const tempo = bpm && screenShowsBpm(content) ? bpm : '';
  return cachedIn(tempo ? 'screen-live' : 'screen-static', tempo ? 6 : 24, `screen2:${content}:${Math.round(w)}:${Math.round(h)}:${accent}:${tempo}`, () => {
    const [W, H] = screenCanvasSize(w, h);
    const [c, ctx] = makeCanvas(W, H);
    drawScreen(ctx, W, H, content, accent, tempo);
    return canvasTex(c);
  });
}
/** screens whose picture carries the deck's tempo (round 8: the live BPM in Play mode) */
export const screenShowsBpm = (content: string): boolean => content === 'waveform' || content === 'deck-info';
/** canvas size of a deck or mixer screen of w x h mm */
export const screenCanvasSize = (w: number, h: number): [number, number] => [768, Math.max(96, Math.round((768 * h) / Math.max(1, w)))];
/** draws a deck or mixer screen into a W x H canvas (in place: a live screen redraws the same canvas when the tempo changes) */
export function drawScreen(ctx: CanvasRenderingContext2D, W: number, H: number, content: string, accent: string, tempo = ''): void {
  {
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.clearRect(0, 0, W, H);
    const u = H / 100;
    const g = ctx.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, '#0b0d12'); g.addColorStop(1, '#050608');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    const text = (t: string, x: number, y: number, size: number, color = '#e8e8ee', align: CanvasTextAlign = 'left', font = SANS, weight = 600): void => {
      ctx.font = `${weight} ${size * u}px ${font}`; ctx.fillStyle = color; ctx.textAlign = align; ctx.textBaseline = 'middle'; ctx.fillText(t, x, y);
    };
    const r = rng(content.length * 31 + 5);
    if (content === 'waveform') {
      text('01', 3 * u, 9 * u, 9, accent, 'left', SANS, 800);
      text('Midnight Circuit', 18 * u, 9 * u, 7.5);
      text(tempo || '128.00', W - 3 * u, 9 * u, 10, '#ffffff', 'right', MONO, 700);
      text('8A', W - 52 * u, 9 * u, 7.5, '#2bff6a', 'right');
      ctx.fillStyle = 'rgba(255,255,255,0.05)'; ctx.fillRect(0, 18 * u, W, 54 * u);
      waveform(ctx, 0, 18 * u, W, 54 * u, 3, 3);
      for (let i = 0; i < 9; i++) { ctx.fillStyle = i % 4 === 0 ? 'rgba(255,255,255,0.55)' : 'rgba(255,255,255,0.18)'; ctx.fillRect((W / 8) * i + 20, 18 * u, 1, 54 * u); }
      ctx.fillStyle = '#ff2d3c'; ctx.fillRect(W / 2 - 1.5, 16 * u, 3, 58 * u);
      waveform(ctx, 3 * u, 78 * u, W - 6 * u, 16 * u, 9, 2, 0.38);
      ctx.fillStyle = '#ffffff'; ctx.fillRect(3 * u + (W - 6 * u) * 0.38, 76 * u, 2, 20 * u);
    } else if (content === 'deck-info') {
      text('DECK 1', 4 * u, 12 * u, 8, accent, 'left', SANS, 800);
      text('Midnight Circuit', 4 * u, 32 * u, 13, '#ffffff');
      text('Original Mix · 8A', 4 * u, 50 * u, 8, '#9a9aa6');
      text(tempo || '128.00', W - 4 * u, 30 * u, 24, '#ffffff', 'right', MONO, 700);
      text('BPM', W - 4 * u, 52 * u, 7, '#9a9aa6', 'right');
      text('-03:41.2', W - 4 * u, 70 * u, 12, accent, 'right', MONO, 700);
      ctx.fillStyle = 'rgba(255,255,255,0.12)'; ctx.fillRect(4 * u, 86 * u, W - 8 * u, 5 * u);
      ctx.fillStyle = accent; ctx.fillRect(4 * u, 86 * u, (W - 8 * u) * 0.42, 5 * u);
    } else if (content === 'library') {
      text('LIBRARY', 4 * u, 8 * u, 7, accent, 'left', SANS, 800);
      const rows = Math.floor((H - 16 * u) / (11 * u));
      const titles = ['Midnight Circuit', 'Glass Arcade', 'Low Tide', 'Paper Suns', 'Neon Harbor', 'Static Bloom', 'Night Bus', 'Echo Park', 'Violet Hour', 'Ferric'];
      for (let i = 0; i < rows; i++) {
        const y = 16 * u + i * 11 * u;
        if (i === 2) { ctx.fillStyle = accent; ctx.globalAlpha = 0.9; ctx.fillRect(0, y, W, 10.5 * u); ctx.globalAlpha = 1; }
        text(titles[i % titles.length], 6 * u, y + 5.5 * u, 6.5, i === 2 ? '#ffffff' : '#d6d6de');
        text(`${118 + Math.floor(r() * 14)}`, W - 30 * u, y + 5.5 * u, 6.5, '#d6d6de', 'right', MONO);
        text(`${1 + Math.floor(r() * 12)}A`, W - 6 * u, y + 5.5 * u, 6.5, '#2bff6a', 'right', MONO);
      }
    } else if (content === 'mixer') {
      const n = 4;
      for (let i = 0; i < n; i++) {
        const x = (W / n) * (i + 0.5);
        text(`CH ${i + 1}`, x, 9 * u, 7, '#9a9aa6', 'center');
        for (let s = 0; s < 14; s++) {
          const lit = s < 4 + r() * 9;
          ctx.fillStyle = s > 11 ? '#ff3b30' : s > 8 ? '#ffb020' : '#2bff6a'; ctx.globalAlpha = lit ? 1 : 0.14;
          ctx.fillRect(x - 6 * u, H - 8 * u - s * 5.4 * u, 12 * u, 4 * u);
        }
        ctx.globalAlpha = 1;
      }
    } else if (content === 'fx') {
      text('FX 1', 4 * u, 10 * u, 8, accent, 'left', SANS, 800);
      text('ECHO', 4 * u, 38 * u, 22, '#ffffff', 'left', SANS, 800);
      text('1/2 BEAT', 4 * u, 62 * u, 9, '#9a9aa6');
      ctx.lineWidth = 6 * u; ctx.lineCap = 'round';
      ctx.strokeStyle = 'rgba(255,255,255,0.12)'; ctx.beginPath(); ctx.arc(W - 34 * u, 52 * u, 26 * u, Math.PI * 0.75, Math.PI * 2.25); ctx.stroke();
      ctx.strokeStyle = accent; ctx.beginPath(); ctx.arc(W - 34 * u, 52 * u, 26 * u, Math.PI * 0.75, Math.PI * 1.7); ctx.stroke();
      text('62%', W - 34 * u, 52 * u, 10, '#ffffff', 'center', MONO, 700);
    } else {
      const names = ['DRUMS', 'BASS', 'MELODY', 'VOCAL'], cols = ['#ff3b6b', '#2d7dff', '#2bff6a', '#ffb020'];
      const lane = (H - 8 * u) / 4;
      names.forEach((nm, i) => {
        const y = 4 * u + lane * i;
        ctx.fillStyle = cols[i]; ctx.globalAlpha = 0.16; ctx.fillRect(0, y, W, lane - 2 * u); ctx.globalAlpha = 1;
        const rr = rng(i + 40);
        ctx.fillStyle = cols[i];
        for (let x = 40 * u; x < W; x += 3) { const a = (0.2 + rr() * 0.8) * (lane * 0.4); ctx.fillRect(x, y + lane / 2 - u - a, 2, a * 2); }
        text(nm, 3 * u, y + lane / 2 - u, 6.5, '#ffffff', 'left', SANS, 700);
      });
      ctx.fillStyle = '#ffffff'; ctx.fillRect(W * 0.45, 2 * u, 2, H - 4 * u);
    }
  }
}

/* ------------------------------------------------------------------ */
/* Jog textures                                                         */
/* ------------------------------------------------------------------ */

/** colour-neutral platter top: the platter colour is applied through material.color, so one canvas serves every colour */
export function jogTopTex(top: string, diameter: number, hasCenter: boolean): { map: THREE.CanvasTexture; bump: THREE.CanvasTexture } {
  return cachedBig(`jogtop5:${top}:${Math.round(diameter / 10)}:${hasCenter}`, () => {
    const S = 1024, C = S / 2;
    const [c, ctx] = makeCanvas(S, S);
    const [bc, bctx] = makeCanvas(S, S);
    bctx.fillStyle = '#808080'; bctx.fillRect(0, 0, S, S);
    const fixed = top === 'touch-metal' ? '#c9ccd2' : top === 'brushed' ? '#c4c7cd' : top === 'acrylic' ? '#dfe6ee' : null;
    ctx.fillStyle = fixed ?? '#ffffff'; ctx.fillRect(0, 0, S, S);
    if (top === 'touch-metal' || top === 'vinyl') {
      // spun highlights (vinyl: darkening only, the material colour carries the sheen tone)
      if (top === 'vinyl') {
        const cg = ctx.createConicGradient(0.6, C, C);
        for (let i = 0; i <= 8; i++) cg.addColorStop(i / 8, i % 2 ? 'rgba(0,0,0,0)' : 'rgba(0,0,0,0.7)');
        ctx.fillStyle = cg; ctx.fillRect(0, 0, S, S);
      } else {
        // turned aluminium: two broad, soft light lobes computed per pixel (a canvas conic gradient leaves a hairline seam that reads as a stray radial glint)
        const img = ctx.getImageData(0, 0, S, S), d = img.data;
        for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
          const a = Math.atan2(y - C, x - C);
          // spun finish: two bright bow-tie wedges with darker quarters between them, as on a real turned platter
          const cc = Math.cos(2 * (a - 0.6));
          const f = 0.97 + 0.27 * Math.pow(Math.max(0, cc), 2.4) - 0.2 * Math.pow(Math.max(0, -cc), 1.6) + 0.04 * Math.cos(4 * a + 1);
          const i = (y * S + x) * 4;
          d[i] = 182 * f; d[i + 1] = 185 * f; d[i + 2] = 191 * f; d[i + 3] = 255;
        }
        ctx.putImageData(img, 0, 0);
      }
      const r = rng(5);
      if (top === 'vinyl') {
        for (let rad = 30; rad < C; rad += 2) {
          const v = r();
          bctx.strokeStyle = v > 0.5 ? `rgba(255,255,255,${0.15 + v * 0.3})` : `rgba(0,0,0,${0.3 + v * 0.3})`;
          bctx.lineWidth = 1; bctx.beginPath(); bctx.arc(C, C, rad, 0, Math.PI * 2); bctx.stroke();
          if (r() > 0.9) { ctx.strokeStyle = 'rgba(0,0,0,0.22)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(C, C, rad, 0, Math.PI * 2); ctx.stroke(); }
        }
        bctx.fillStyle = '#909090'; bctx.beginPath(); bctx.arc(C, C, S * 0.17, 0, Math.PI * 2); bctx.fill();
      } else {
        // lathe tool marks: wide, low-contrast rings (wide enough to survive minification without moire)
        for (let rad = 24; rad < C;) {
          const w = 5 + r() * 9, v = r();
          bctx.strokeStyle = v > 0.5 ? `rgba(255,255,255,${0.05 + v * 0.1})` : `rgba(0,0,0,${0.08 + v * 0.12})`;
          bctx.lineWidth = w; bctx.beginPath(); bctx.arc(C, C, rad + w / 2, 0, Math.PI * 2); bctx.stroke();
          ctx.strokeStyle = v > 0.5 ? `rgba(255,255,255,${0.03 + v * 0.05})` : `rgba(0,0,0,${0.03 + v * 0.05})`;
          ctx.lineWidth = w; ctx.beginPath(); ctx.arc(C, C, rad + w / 2, 0, Math.PI * 2); ctx.stroke();
          rad += w;
        }
      }
    } else if (top === 'brushed') {
      // straight brushed aluminium: fine lines across the disc (not spun), low contrast so they survive minification
      const r = rng(31);
      for (let y = 0; y < S; y += 2) {
        const v = r(), a = 0.03 + v * 0.07;
        ctx.fillStyle = v > 0.5 ? `rgba(255,255,255,${a})` : `rgba(0,0,0,${a})`; ctx.fillRect(0, y, S, 2);
        bctx.fillStyle = v > 0.5 ? `rgba(255,255,255,${a * 2})` : `rgba(0,0,0,${a * 2})`; bctx.fillRect(0, y, S, 2);
      }
    } else if (top === 'textured') {
      // moulded touch surface: fine stipple, raised concentric grip rings, a band of finger dimples and a recessed centre
      const r = rng(9);
      for (let i = 0; i < 16000; i++) { const v = r() > 0.5 ? 255 : 0; bctx.fillStyle = `rgba(${v},${v},${v},0.16)`; bctx.fillRect(r() * S, r() * S, 3, 3); }
      const rg = ctx.createRadialGradient(C, C, C * 0.2, C, C, C);
      rg.addColorStop(0, 'rgba(0,0,0,0)'); rg.addColorStop(1, 'rgba(0,0,0,0.22)');
      ctx.fillStyle = rg; ctx.fillRect(0, 0, S, S);
      for (let rad = C * 0.3; rad < C * 0.72; rad += 16) {
        bctx.strokeStyle = 'rgba(255,255,255,0.55)'; bctx.lineWidth = 6; bctx.beginPath(); bctx.arc(C, C, rad, 0, Math.PI * 2); bctx.stroke();
        bctx.strokeStyle = 'rgba(0,0,0,0.45)'; bctx.lineWidth = 4; bctx.beginPath(); bctx.arc(C, C, rad + 6, 0, Math.PI * 2); bctx.stroke();
        ctx.strokeStyle = 'rgba(0,0,0,0.3)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(C, C, rad + 6, 0, Math.PI * 2); ctx.stroke();
      }
      const nd = 36, dr = C * 0.83, rad = C * 0.045;
      for (let i = 0; i < nd; i++) {
        const a = (i / nd) * Math.PI * 2, x = C + Math.cos(a) * dr, y = C + Math.sin(a) * dr;
        const g = bctx.createRadialGradient(x, y, 0, x, y, rad);
        g.addColorStop(0, 'rgba(0,0,0,0.85)'); g.addColorStop(0.75, 'rgba(0,0,0,0.5)'); g.addColorStop(1, 'rgba(0,0,0,0)');
        bctx.fillStyle = g; bctx.beginPath(); bctx.arc(x, y, rad, 0, Math.PI * 2); bctx.fill();
        const cgd = ctx.createRadialGradient(x, y - rad * 0.25, 0, x, y, rad);
        cgd.addColorStop(0, 'rgba(0,0,0,0.5)'); cgd.addColorStop(0.8, 'rgba(0,0,0,0.3)'); cgd.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = cgd; ctx.beginPath(); ctx.arc(x, y, rad, 0, Math.PI * 2); ctx.fill();
      }
      if (!hasCenter) {
        ctx.fillStyle = 'rgba(0,0,0,0.3)'; ctx.beginPath(); ctx.arc(C, C, C * 0.27, 0, Math.PI * 2); ctx.fill();
        bctx.fillStyle = '#585858'; bctx.beginPath(); bctx.arc(C, C, C * 0.27, 0, Math.PI * 2); bctx.fill();
      }
    } else if (fixed) {
      const rg = ctx.createRadialGradient(C, C, 0, C, C, C);
      rg.addColorStop(0, 'rgba(255,255,255,0.5)'); rg.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = rg; ctx.fillRect(0, 0, S, S);
    } else {
      const rg = ctx.createRadialGradient(C, C, 0, C, C, C);
      rg.addColorStop(0, 'rgba(0,0,0,0)'); rg.addColorStop(1, 'rgba(0,0,0,0.42)');
      ctx.fillStyle = rg; ctx.fillRect(0, 0, S, S);
    }
    // rim line + centre well
    ctx.strokeStyle = 'rgba(0,0,0,0.4)'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.arc(C, C, C * 0.94, 0, Math.PI * 2); ctx.stroke();
    if (hasCenter) { ctx.fillStyle = '#060607'; ctx.beginPath(); ctx.arc(C, C, C * 0.4, 0, Math.PI * 2); ctx.fill(); }
    return { map: canvasTex(c), bump: canvasTex(bc, false) };
  });
}

/** platter engraving as a transparent overlay; content-keyed, so it lives in a small LRU */
export function jogEngraveTex(engraving: string, dark: boolean): THREE.CanvasTexture {
  return cachedIn('jogEngrave', 24, `${dark}:${engraving}`, () => {
    const S = 1024, C = S / 2;
    const [c, ctx] = makeCanvas(S, S);
    const fpx = S * 0.05, rad = C * 0.8;
    for (const [col, dy] of [[dark ? 'rgba(0,0,0,0.6)' : 'rgba(255,255,255,0.6)', dark ? -2 : 2], [dark ? '#d9d9de' : 'rgba(0,0,0,0.72)', 0]] as Array<[string, number]>) {
      ctx.font = `700 ${fpx}px ${SANS}`; ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      const chars = [...engravable(engraving).toUpperCase()];
      const ws = chars.map((ch) => ctx.measureText(ch).width + fpx * 0.22);
      const total = ws.reduce((a, b) => a + b, 0);
      let a = -total / 2 / rad;
      chars.forEach((ch, i) => {
        a += ws[i] / 2 / rad;
        ctx.save(); ctx.translate(C, C + dy); ctx.rotate(a); ctx.fillText(ch, 0, -rad); ctx.restore();
        a += ws[i] / 2 / rad;
      });
    }
    return canvasTex(c);
  });
}

export function vinylLabelTex(): THREE.CanvasTexture {
  return cached('vinyllabel', () => {
    const S = 256, C = S / 2;
    const [c, ctx] = makeCanvas(S, S);
    ctx.fillStyle = '#d8d3c6'; ctx.fillRect(0, 0, S, S);
    ctx.fillStyle = '#17171a'; ctx.beginPath(); ctx.arc(C, C, C * 0.97, 0, Math.PI); ctx.fill();
    return canvasTex(c);
  });
}

/** 12 inch record surface on polar UVs (u = label edge to rim): groove bands, the shiny gaps between tracks, lead-in and run-out */
export function recordGrooveTex(): { map: THREE.CanvasTexture; bump: THREE.CanvasTexture } {
  return cached('recgroove', () => {
    const [c, ctx] = makeCanvas(1024, 4);
    const [bc, bctx] = makeCanvas(1024, 4);
    const r = rng(41);
    const gaps = [0.3, 0.47, 0.63, 0.8];
    for (let x = 0; x < 1024; x++) {
      const u = x / 1023;
      const smooth = u < 0.1 || u > 0.972 || gaps.some((g) => Math.abs(u - g) < 0.006);
      const v = smooth ? 150 : 64 + Math.floor(r() * 46 + 20 * Math.sin(u * 37) + 14 * Math.sin(u * 131));
      ctx.fillStyle = `rgb(${v},${v},${v + 4})`; ctx.fillRect(x, 0, 1, 4);
      const b = smooth ? 128 : 90 + Math.floor(r() * 90);
      bctx.fillStyle = `rgb(${b},${b},${b})`; bctx.fillRect(x, 0, 1, 4);
    }
    return { map: canvasTex(c), bump: canvasTex(bc, false) };
  });
}
/** a blank record label (no text, no brand): paper in the given colour, a pale band, a pressing ring and the spindle hole. The band is off-centre so a turning record reads as turning. */
export function recordLabelTex(color: string): THREE.CanvasTexture {
  return cachedBig(`reclabel:${color}`, () => {
    const S = 256, C = S / 2;
    const [c, ctx] = makeCanvas(S, S);
    ctx.fillStyle = '#060607'; ctx.fillRect(0, 0, S, S);
    ctx.fillStyle = color; ctx.beginPath(); ctx.arc(C, C, C * 0.97, 0, Math.PI * 2); ctx.fill();
    ctx.save(); ctx.beginPath(); ctx.arc(C, C, C * 0.97, 0, Math.PI * 2); ctx.clip();
    ctx.fillStyle = luminance(color) > 0.6 ? 'rgba(0,0,0,0.14)' : 'rgba(255,255,255,0.2)';
    ctx.fillRect(0, C * 1.18, S, C * 0.34);
    ctx.fillRect(0, C * 1.58, S, C * 0.05);
    ctx.restore();
    ctx.strokeStyle = 'rgba(0,0,0,0.28)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(C, C, C * 0.36, 0, Math.PI * 2); ctx.stroke();
    ctx.strokeStyle = 'rgba(255,255,255,0.22)'; ctx.lineWidth = 1; ctx.beginPath(); ctx.arc(C, C, C * 0.9, 0, Math.PI * 2); ctx.stroke();
    return canvasTex(c);
  });
}

export function jogCenterTex(kind: string, accent: string, bpm = ''): THREE.CanvasTexture {
  return cachedIn(bpm ? 'jogc-live' : 'jogc-static', bpm ? 6 : 16, `jogc:${kind}:${accent}:${bpm}`, () => {
    const [c, ctx] = makeCanvas(512, 512);
    drawJogCenter(ctx, kind, accent, bpm);
    return canvasTex(c);
  });
}
/** the round 7 centre of a jog ('lcd', 'screen-round', 'led-marker', 'logo') into a 512 px square canvas, in place */
export function drawJogCenter(ctx: CanvasRenderingContext2D, kind: string, accent: string, bpm = ''): void {
  {
    const S = 512, C = 256;
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.lineCap = 'butt';
    ctx.fillStyle = '#04050a'; ctx.fillRect(0, 0, S, S);
    if (kind === 'lcd') {
      const r = rng(77);
      for (let i = 0; i < 120; i++) {
        const a = (i / 120) * Math.PI * 2 - Math.PI / 2, len = 14 + r() * 44;
        ctx.strokeStyle = i < 46 ? BAND[i % 3] : 'rgba(255,255,255,0.22)'; ctx.lineWidth = 5;
        ctx.beginPath(); ctx.moveTo(C + Math.cos(a) * 180, C + Math.sin(a) * 180); ctx.lineTo(C + Math.cos(a) * (180 + len), C + Math.sin(a) * (180 + len)); ctx.stroke();
      }
      ctx.strokeStyle = accent; ctx.lineWidth = 10; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.arc(C, C, 160, -Math.PI / 2, -Math.PI / 2 + Math.PI * 0.77); ctx.stroke();
      const a = -Math.PI / 2 + Math.PI * 0.77;
      ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.arc(C + Math.cos(a) * 160, C + Math.sin(a) * 160, 13, 0, Math.PI * 2); ctx.fill();
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillStyle = '#ffffff'; ctx.font = `700 92px ${MONO}`; ctx.fillText(bpm || '128.0', C, C - 6);
      ctx.fillStyle = '#8d8d99'; ctx.font = `600 34px ${SANS}`; ctx.fillText('BPM', C, C + 62);
      ctx.fillStyle = accent; ctx.font = `700 36px ${SANS}`; ctx.fillText('DECK', C, C - 86);
    } else if (kind === 'screen-round') {
      // a round deck display (no brand): waveform ring with a played part and a play head, big BPM, time, key, two level columns
      const bg = ctx.createRadialGradient(C, C, 20, C, C, 256);
      bg.addColorStop(0, '#0b0e16'); bg.addColorStop(1, '#030408');
      ctx.fillStyle = bg; ctx.fillRect(0, 0, S, S);
      const r = rng(1207);
      const N = 150, played = 0.36;
      for (let i = 0; i < N; i++) {
        const a = (i / N) * Math.PI * 2 - Math.PI / 2;
        const env = 0.35 + 0.65 * Math.abs(Math.sin(i * 0.21) * Math.cos(i * 0.057 + 1));
        const len = 10 + r() * 46 * env;
        const band = r();
        ctx.strokeStyle = i / N < played ? (band > 0.66 ? '#ff5a36' : band > 0.33 ? '#ffb23a' : '#3d8bff') : 'rgba(150,160,185,0.42)';
        ctx.lineWidth = 6;
        ctx.beginPath(); ctx.moveTo(C + Math.cos(a) * 192, C + Math.sin(a) * 192); ctx.lineTo(C + Math.cos(a) * (192 + len), C + Math.sin(a) * (192 + len)); ctx.stroke();
      }
      ctx.strokeStyle = 'rgba(255,255,255,0.14)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(C, C, 186, 0, Math.PI * 2); ctx.stroke();
      const ha = played * Math.PI * 2 - Math.PI / 2;
      ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 7; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(C + Math.cos(ha) * 150, C + Math.sin(ha) * 150); ctx.lineTo(C + Math.cos(ha) * 250, C + Math.sin(ha) * 250); ctx.stroke();
      // level columns left and right of the number
      for (const side of [-1, 1]) for (let i = 0; i < 9; i++) {
        const on = i < (side < 0 ? 6 : 7);
        ctx.fillStyle = !on ? 'rgba(255,255,255,0.09)' : i > 6 ? '#ff4b3a' : i > 4 ? '#ffb23a' : side < 0 ? '#3d8bff' : '#35d07f';
        ctx.fillRect(C + side * 150 - 13, C + 78 - i * 19, 26, 13);
      }
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillStyle = accent; ctx.font = `700 30px ${SANS}`; ctx.fillText('DECK', C, C - 104);
      ctx.fillStyle = '#ffffff'; ctx.font = `700 96px ${SANS}`; ctx.fillText(bpm || '128.0', C, C - 30);
      ctx.fillStyle = '#9aa0b0'; ctx.font = `600 28px ${SANS}`; ctx.fillText('BPM', C, C + 34);
      ctx.fillStyle = '#e8eaf2'; ctx.font = `600 36px ${MONO}`; ctx.fillText('-02:41', C, C + 84);
      ctx.fillStyle = '#35d07f'; ctx.font = `700 28px ${SANS}`; ctx.fillText('8A', C, C + 128);
    } else if (kind === 'led-marker') {
      ctx.fillStyle = '#0d0d10'; ctx.beginPath(); ctx.arc(C, C, 250, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = accent; ctx.lineWidth = 26; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(C, C - 70); ctx.lineTo(C, C - 215); ctx.stroke();
    } else {
      ctx.fillStyle = '#101013'; ctx.beginPath(); ctx.arc(C, C, 250, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = accent; ctx.lineWidth = 16;
      ctx.beginPath(); ctx.arc(C, C, 120, Math.PI * 0.2, Math.PI * 1.8); ctx.stroke();
      ctx.beginPath(); ctx.arc(C, C, 60, Math.PI * 1.2, Math.PI * 2.8); ctx.stroke();
    }
  }
}

/** one tile of a platter rim band (u around, v across the band): rows of strobe dots or fine ribs. Colour + bump, repeat it around the platter. */
export function rimTex(kind: 'strobe' | 'ribbed'): { map: THREE.CanvasTexture; bump: THREE.CanvasTexture } {
  return cached(`rimtex:${kind}`, () => {
    const [c, ctx] = makeCanvas(64, 128);
    const [bc, bctx] = makeCanvas(64, 128);
    ctx.fillStyle = '#8b8e96'; ctx.fillRect(0, 0, 64, 128);
    bctx.fillStyle = '#606060'; bctx.fillRect(0, 0, 64, 128);
    if (kind === 'strobe') {
      // four staggered rows of raised, polished dots on a darker bead-blasted band
      for (let row = 0; row < 4; row++) {
        const y = 18 + row * 31;
        for (const x of row % 2 ? [0, 64] : [32]) {
          ctx.fillStyle = '#f4f5f8'; ctx.beginPath(); ctx.ellipse(x, y, 17, 10.5, 0, 0, Math.PI * 2); ctx.fill();
          bctx.fillStyle = '#ffffff'; bctx.beginPath(); bctx.ellipse(x, y, 17, 10.5, 0, 0, Math.PI * 2); bctx.fill();
        }
      }
    } else {
      ctx.fillStyle = '#eceef2'; ctx.fillRect(10, 0, 30, 128);
      ctx.fillStyle = '#3c3e44'; ctx.fillRect(48, 0, 16, 128);
      bctx.fillStyle = '#ffffff'; bctx.fillRect(8, 0, 34, 128);
      bctx.fillStyle = '#101010'; bctx.fillRect(48, 0, 16, 128);
    }
    const map = canvasTex(c, true, true), bump = canvasTex(bc, false, true);
    return { map, bump };
  });
}

/** a small monochrome text display: one or two lines in the display colour on black, dot-matrix feel */
export function textScreenTex(text: string, lines: number, color: string, w: number, h: number): THREE.CanvasTexture {
  return cachedIn('textScreen', 16, `${text}:${lines}:${color}:${Math.round(w)}:${Math.round(h)}`, () => {
    const W = 512, H = Math.max(48, Math.round((512 * h) / Math.max(1, w)));
    const [c, ctx] = makeCanvas(W, H);
    ctx.fillStyle = '#030305'; ctx.fillRect(0, 0, W, H);
    const rows = (text || 'ECHO 1/2').split(/\n|\s{2,}|\|/).slice(0, Math.max(1, lines));
    if (lines >= 2 && rows.length < 2) { const parts = rows[0].split(' '); if (parts.length > 1) { rows[0] = parts.slice(0, Math.ceil(parts.length / 2)).join(' '); rows[1] = parts.slice(Math.ceil(parts.length / 2)).join(' '); } }
    ctx.fillStyle = color; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    rows.forEach((row, i) => {
      let size = (H / rows.length) * 0.62;
      ctx.font = `700 ${size}px ${MONO}`;
      const tw = ctx.measureText(row).width;
      if (tw > W * 0.9) { size *= (W * 0.9) / tw; ctx.font = `700 ${size}px ${MONO}`; }
      ctx.fillText(engravable(row).toUpperCase(), W / 2, (H / rows.length) * (i + 0.5));
    });
    // pixel grid
    ctx.fillStyle = 'rgba(0,0,0,0.28)';
    for (let y = 0; y < H; y += 4) ctx.fillRect(0, y, W, 1);
    return canvasTex(c);
  });
}

export function knurlTex(ru: number, rv: number): THREE.CanvasTexture {
  return cached(`knurl:${Math.round(ru)}:${Math.round(rv)}`, () => {
    const [c, ctx] = makeCanvas(64, 64);
    ctx.fillStyle = '#909090'; ctx.fillRect(0, 0, 64, 64);
    ctx.strokeStyle = '#101010'; ctx.lineWidth = 9;
    ctx.beginPath();
    for (let i = -64; i <= 128; i += 32) { ctx.moveTo(i, 0); ctx.lineTo(i + 64, 64); ctx.moveTo(i + 64, 0); ctx.lineTo(i, 64); }
    ctx.stroke();
    const t = canvasTex(c, false, true);
    t.repeat.set(Math.round(ru), Math.max(1, Math.round(rv)));
    return t;
  });
}

/** fine isotropic grain (bump): moulded plastic, soft-touch rubber, powder coat. `rep` = tiles per UV unit (lathe UVs run 0..1, extruded parts use mm). */
export function grainTex(rep: number, repV = rep): THREE.CanvasTexture {
  return cached(`grain:${rep}:${repV}`, () => {
    const [c, ctx] = makeCanvas(256, 256);
    const img = ctx.createImageData(256, 256);
    const r = rng(11);
    for (let i = 0; i < img.data.length; i += 4) {
      const v = 120 + Math.floor((r() + r()) * 60);
      img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255;
    }
    ctx.putImageData(img, 0, 0);
    const t = canvasTex(c, false, true);
    t.repeat.set(rep, repV);
    return t;
  });
}
/** lathe-turned / brushed metal: fine lines that run around the part (constant along U), for roughness + bump on lathe geometry */
export function brushedTex(repV = 2): THREE.CanvasTexture {
  return cached(`brushed:${repV}`, () => {
    const [c, ctx] = makeCanvas(4, 512);
    const r = rng(23);
    for (let y = 0; y < 512; y++) {
      const v = 150 + Math.floor((r() * 0.7 + r() * 0.3) * 100);
      ctx.fillStyle = `rgb(${v},${v},${v})`; ctx.fillRect(0, y, 4, 1);
    }
    const t = canvasTex(c, false, true);
    t.repeat.set(1, repV);
    return t;
  });
}

/* ------------------------------------------------------------------ */
/* Ground shadow + sockets                                              */
/* ------------------------------------------------------------------ */

/** soft round pool of light for the club floor (additive) */
/** a soft fade (opaque at v = 1, clear at v = 0) for the faint reflection of the front wall on the studio floor */
export function floorReflectionTex(): THREE.CanvasTexture {
  return cached('floorrefl', () => {
    const [c, ctx] = makeCanvas(64, 64);
    const g = ctx.createLinearGradient(0, 0, 0, 64);
    g.addColorStop(0, 'rgba(255,255,255,0.95)'); g.addColorStop(0.25, 'rgba(255,255,255,0.5)'); g.addColorStop(0.6, 'rgba(255,255,255,0.14)'); g.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, 64, 64);
    // fade the two ends as well, so the reflection has no hard corners
    ctx.globalCompositeOperation = 'destination-in';
    const e = ctx.createLinearGradient(0, 0, 64, 0);
    e.addColorStop(0, 'rgba(0,0,0,0)'); e.addColorStop(0.08, 'rgba(0,0,0,1)'); e.addColorStop(0.92, 'rgba(0,0,0,1)'); e.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = e; ctx.fillRect(0, 0, 64, 64);
    return canvasTex(c);
  });
}

/** moving-needle VU window: warm backlit scale with a red zone and a needle */
export function needleMeterTex(w: number, h: number): THREE.CanvasTexture {
  return cachedBig(`needle:${Math.round(w)}:${Math.round(h)}`, () => {
    const W = 256, H = Math.max(96, Math.round((256 * h) / Math.max(1, w)));
    const [c, ctx] = makeCanvas(W, H);
    const g = ctx.createRadialGradient(W / 2, H * 0.9, 10, W / 2, H * 0.9, W * 0.8);
    g.addColorStop(0, '#fff1c9'); g.addColorStop(1, '#d9b56a');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    const cx = W / 2, cy = H * 1.05, R = H * 0.82;
    ctx.lineCap = 'butt';
    for (let i = 0; i <= 20; i++) {
      const a = -Math.PI / 2 + ((i - 10) / 10) * 0.82;
      ctx.strokeStyle = i > 14 ? '#c2241c' : '#1b1b1f'; ctx.lineWidth = i % 5 === 0 ? 4 : 2;
      const r0 = R - (i % 5 === 0 ? 16 : 9);
      ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); ctx.lineTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R); ctx.stroke();
    }
    ctx.strokeStyle = '#c2241c'; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.arc(cx, cy, R + 5, -Math.PI / 2 + 0.38, -Math.PI / 2 + 0.82); ctx.stroke();
    ctx.fillStyle = '#1b1b1f'; ctx.font = `700 ${H * 0.16}px ${SANS}`; ctx.textAlign = 'center'; ctx.fillText('VU', cx, H * 0.62);
    const na = -Math.PI / 2 + 0.18;
    ctx.strokeStyle = '#111114'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(na) * (R + 2), cy + Math.sin(na) * (R + 2)); ctx.stroke();
    return canvasTex(c);
  });
}

export function floorGlowTex(): THREE.CanvasTexture {
  return cached('floorglow', () => {
    const [c, ctx] = makeCanvas(256, 256);
    const g = ctx.createRadialGradient(128, 128, 0, 128, 128, 128);
    g.addColorStop(0, 'rgba(255,255,255,0.85)'); g.addColorStop(0.45, 'rgba(255,255,255,0.5)'); g.addColorStop(0.75, 'rgba(255,255,255,0.14)'); g.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, 256, 256);
    return canvasTex(c);
  });
}
export function groundShadowTex(): THREE.CanvasTexture {
  return cached('groundshadow', () => {
    const [c, ctx] = makeCanvas(512, 512);
    ctx.shadowColor = 'rgba(0,0,0,1)'; ctx.shadowBlur = 60; ctx.shadowOffsetX = 1000;
    ctx.fillStyle = '#000';
    ctx.beginPath(); ctx.roundRect(110 - 1000, 110, 292, 292, 26); ctx.fill();
    return canvasTex(c);
  });
}

const SOCKET_W: Record<string, number> = {
  'xlr-pair': 52, 'mic-combo': 27, 'rca-pair': 27, 'rca-in-pair': 27, 'trs-pair': 31, 'phones-6.35': 17, 'phones-3.5': 14, 'usb-c': 16, 'usb-b': 16,
  'usb-a': 19, sd: 30, ethernet: 21, iec: 34, 'dc-in': 14, 'ground-post': 13, 'midi-din': 19,
};
/** width one socket needs on the panel, mm: the connector itself or its label, whichever is wider */
export function socketWidth(s: PanelConnector): number {
  return Math.max(SOCKET_W[s.connector] ?? 20, s.label.length * 2.75 + 5);
}
/**
 * R7-15 (round 15): the sockets of one wall in rows exactly as core lays them (`socketRows(build, face)` in
 * core/system: the split `socketsFit` checks), each row left to right. Empty rows are dropped, so a wall core packs in
 * two rows with nothing short enough to stack draws as one. Sockets core has no cut-out size for are not drawn.
 */
export function wallSocketRows(build: Pick<Build, 'chassis' | 'system' | 'base'>, face: 'front' | 'rear'): PanelConnector[][] {
  let slots: SocketSlot[] = [];
  try { slots = coreSocketRows(build, face).slots; } catch { slots = []; }
  const rows: PanelConnector[][] = [];
  for (const s of [...slots].sort((a, b) => a.row - b.row || a.x - b.x)) (rows[s.row] ??= []).push(s.connector);
  return rows.filter((r) => r && r.length > 0);
}

/** how wide the widest row is drawn (each socket `socketWidth`: the connector as drawn or its label, whichever is wider), mm */
function widestRow(rows: PanelConnector[][]): number {
  return Math.max(0, ...rows.map((r) => r.reduce((a, s) => a + socketWidth(s), 0)));
}

/**
 * Panel strip width that shows these rows without crowding: the widest row plus 25 % slack, at least 80 mm, capped by
 * the caller to the body. The same measure core/spots `socketStrip` gives engravings (its `twoRowWidth` reads the same
 * core rows), so text on the back wall keeps clear of what is drawn.
 */
export function socketsStripWidth(rows: PanelConnector[][], maxWidth: number): number {
  return Math.min(maxWidth, Math.max(80, widestRow(rows) * 1.25));
}

/**
 * The strip for ONE row of these sockets (kept for core/round11.test.ts, which compares the one-row case with
 * core/spots `socketStrip`). Two rows are sized from core's rows: `socketsStripWidth(wallSocketRows(build, face), max)`.
 */
export function socketsNaturalWidth(list: PanelConnector[], maxWidth: number, rows = 1): number {
  if (rows !== 1) throw new Error('socketsNaturalWidth sizes one row: use socketsStripWidth(wallSocketRows(build, face), max)');
  return socketsStripWidth([list], maxWidth);
}

/** how much a row must shrink to fit the strip: 1 = drawn at full size */
export function rowsSqueeze(rows: PanelConnector[][], widthMm: number): number {
  const w = widestRow(rows);
  return w > 0 ? Math.min(1, widthMm / w) : 1;
}

/** all sockets of one panel face drawn into one strip. heightMm is the panel height. */
export function socketsTex(rows: PanelConnector[][], widthMm: number, heightMm: number, light: boolean, labelsOnly = false): THREE.CanvasTexture {
  return cachedBig(`sockets:${JSON.stringify(rows)}:${widthMm}:${heightMm}:${light}:${labelsOnly}`, () => {
    const px = Math.min(8, 4096 / widthMm);
    const [c, ctx] = makeCanvas(widthMm * px, heightMm * px);
    ctx.scale(px, px);
    const ink = light ? 'rgba(0,0,0,0.78)' : 'rgba(255,255,255,0.82)';
    const hole = (x: number, y: number, r: number, ring = '#b8bcc4', core = '#050506'): void => {
      ctx.fillStyle = ring; ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = core; ctx.beginPath(); ctx.arc(x, y, r * 0.62, 0, Math.PI * 2); ctx.fill();
    };
    const slot = (x: number, y: number, w: number, h: number, r: number, inner = '#050506'): void => {
      ctx.fillStyle = '#9da1aa'; ctx.beginPath(); ctx.roundRect(x - w / 2 - 0.6, y - h / 2 - 0.6, w + 1.2, h + 1.2, r + 0.5); ctx.fill();
      ctx.fillStyle = inner; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, r); ctx.fill();
    };
    const squeeze = rowsSqueeze(rows, widthMm);
    const rowH = heightMm / Math.max(1, rows.length);
    rows.forEach((row, ri) => {
      const used = row.reduce((a, s) => a + socketWidth(s), 0) * squeeze;
      const gap = (widthMm - used) / row.length; // spare width shared out evenly, so a row always spans the strip tidily
      let left = 0;
      const labelY = ri * rowH + Math.max(3, rowH * 0.15);
      const cyRow = ri * rowH + rowH * 0.6;
      // connectors shrink with a squeezed row or a shallow panel; never below what stays recognisable
      const k = Math.max(0.5, Math.min(1, squeeze, (rowH * 0.62) / 24));
      for (const s of row) {
        const wS = socketWidth(s) * squeeze + gap;
        const cx = left + wS / 2;
        left += wS;
        ctx.save();
        ctx.translate(cx, cyRow);
        ctx.scale(k, k);
        const x = 0, cy = 0;
        if (!labelsOnly) switch (s.connector) {
          case 'xlr-pair': case 'mic-combo': {
            const xs = s.connector === 'xlr-pair' ? [-13, 13] : [0];
            for (const dx of xs) {
              hole(x + dx, cy, 10.5, '#2a2b2f', '#0a0a0c');
              ctx.strokeStyle = '#b8bcc4'; ctx.lineWidth = 0.9; ctx.beginPath(); ctx.arc(x + dx, cy, 10, 0, Math.PI * 2); ctx.stroke();
              ctx.fillStyle = '#d7dae0';
              for (const a of [210, 330, 90]) { ctx.beginPath(); ctx.arc(x + dx + Math.cos(a * D2R) * 4, cy + Math.sin(a * D2R) * 4, 1.2, 0, Math.PI * 2); ctx.fill(); }
            }
            break;
          }
          case 'rca-pair': case 'rca-in-pair': hole(x - 7, cy, 4.2, '#e9e9ee', '#c8c8cf'); hole(x - 7, cy, 2.6, '#f2f2f5', '#1a1a1c'); hole(x + 7, cy, 4.2, '#e23b33', '#c22a24'); hole(x + 7, cy, 2.6, '#f2f2f5', '#1a1a1c'); break;
          case 'trs-pair': hole(x - 8, cy, 5.4); hole(x + 8, cy, 5.4); break;
          case 'phones-6.35': hole(x, cy, 5.6); break;
          case 'phones-3.5': hole(x, cy, 3.4); break;
          case 'usb-c': slot(x, cy, 8.6, 2.8, 1.4); break;
          case 'usb-b': slot(x, cy, 8.5, 7.8, 1.2); break;
          case 'usb-a': slot(x, cy, 12.4, 4.8, 0.5); ctx.fillStyle = '#e8e8ee'; ctx.fillRect(x - 5, cy - 0.2, 10, 1.4); break;
          case 'sd': slot(x, cy, 24, 2.2, 0.4); break;
          case 'ethernet': slot(x, cy, 15, 12, 0.8); ctx.fillStyle = '#050506'; ctx.fillRect(x - 3, cy + 5, 6, 3); ctx.fillStyle = '#2bff6a'; ctx.fillRect(x - 6.5, cy - 5.4, 2, 1.2); break;
          case 'iec': slot(x, cy, 27, 19, 3, '#0c0c0e'); ctx.fillStyle = '#c9ccd2'; for (const dx of [-7, 0, 7]) ctx.fillRect(x + dx - 1, cy - (dx === 0 ? 6 : 2), 2, 6); break;
          case 'dc-in': hole(x, cy, 4.2, '#1c1c1f', '#050506'); ctx.fillStyle = '#d7dae0'; ctx.beginPath(); ctx.arc(x, cy, 0.9, 0, Math.PI * 2); ctx.fill(); break;
          case 'ground-post': hole(x, cy, 3.6, '#c9ccd2', '#8d9099'); break;
        }
        ctx.restore();
        // label: shrink to its slot if needed so neighbours never touch
        let fs = Math.min(3.2, rowH * 0.09) / 0.72;
        ctx.fillStyle = ink; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.font = `600 ${fs}px ${SANS}`;
        const tw = ctx.measureText(s.label).width + s.label.length * 0.3;
        if (tw > wS - 2) { fs *= Math.max(0.6, (wS - 2) / tw); ctx.font = `600 ${fs}px ${SANS}`; }
        if (labelsOnly) { ctx.fillStyle = light ? 'rgba(255,255,255,0.5)' : 'rgba(0,0,0,0.6)'; spaced(ctx, s.label, cx, labelY + 0.16, 0.3); ctx.fillStyle = ink; }
        spaced(ctx, s.label, cx, labelY, 0.3);
      }
    });
    return canvasTex(c);
  });
}

/* ------------------------------------------------------------------ */
/* Round 8: the editable jog (centre display, label disc, light maps)   */
/* ------------------------------------------------------------------ */

export interface JogDisplaySpec { kind: string; content: string; color: string; rainbow: boolean; text: string; bpm: string; deck: number }
/** draws the centre display of a jog into a square canvas of side S (redrawn in place when the tempo changes) */
export function drawJogDisplay(ctx: Ctx, S: number, d: JogDisplaySpec): void {
  const C = S / 2, k = S / 512;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.lineCap = 'butt';
  ctx.clearRect(0, 0, S, S);
  const hue = (t: number): string => (d.rainbow ? `hsl(${Math.round(t * 360)}, 95%, 60%)` : d.color);
  if (d.kind === 'logo') {
    // a flat badge disc: brushed metal with a turned ring (no words, no marks)
    const g = ctx.createLinearGradient(0, 0, S, S);
    g.addColorStop(0, '#d9dce2'); g.addColorStop(0.5, '#8f939b'); g.addColorStop(1, '#c9ccd3');
    ctx.fillStyle = g; ctx.fillRect(0, 0, S, S);
    ctx.strokeStyle = 'rgba(0,0,0,0.35)'; ctx.lineWidth = 6 * k; ctx.beginPath(); ctx.arc(C, C, C * 0.72, 0, Math.PI * 2); ctx.stroke();
    ctx.strokeStyle = 'rgba(255,255,255,0.5)'; ctx.lineWidth = 3 * k; ctx.beginPath(); ctx.arc(C, C, C * 0.68, 0, Math.PI * 2); ctx.stroke();
    ctx.fillStyle = 'rgba(0,0,0,0.5)'; ctx.beginPath(); ctx.arc(C, C, C * 0.16, 0, Math.PI * 2); ctx.fill();
    return;
  }
  const bg = ctx.createRadialGradient(C, C, 10 * k, C, C, C * 1.4);
  bg.addColorStop(0, '#0b0e16'); bg.addColorStop(1, '#020306');
  ctx.fillStyle = bg; ctx.fillRect(0, 0, S, S);
  if (d.kind === 'led-ring') {
    // a ring of small lights; the bright one marks the needle position (the disc turns with the wheel in Play)
    const N = 24;
    for (let i = 0; i < N; i++) {
      const a = (i / N) * Math.PI * 2 - Math.PI / 2;
      ctx.fillStyle = i === 0 ? '#ffffff' : hue(i / N); ctx.globalAlpha = i === 0 ? 1 : 0.55;
      ctx.beginPath(); ctx.arc(C + Math.cos(a) * C * 0.78, C + Math.sin(a) * C * 0.78, (i === 0 ? 22 : 15) * k, 0, Math.PI * 2); ctx.fill();
    }
    ctx.globalAlpha = 1;
    return;
  }
  const label = (t: string, y: number, size: number, color: string, font = SANS, weight = 700): void => {
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = color;
    let px = size * k;
    ctx.font = `${weight} ${px}px ${font}`;
    const max = S * 0.74, w = ctx.measureText(t).width;
    if (w > max) { px *= max / w; ctx.font = `${weight} ${px}px ${font}`; }
    ctx.fillText(t, C, y);
  };
  const split = d.kind === 'split';
  let content = d.content;
  if (split && !['bpm', 'time', 'key', 'deck', 'text'].includes(content)) content = 'bpm';
  if (split) {
    // a lit ring (the outer quarter) around a round window with one big number
    const N = 90;
    for (let i = 0; i < N; i++) {
      const a0 = (i / N) * Math.PI * 2 - Math.PI / 2, a1 = ((i + 1.08) / N) * Math.PI * 2 - Math.PI / 2;
      ctx.strokeStyle = hue(i / N); ctx.lineWidth = C * 0.2;
      ctx.beginPath(); ctx.arc(C, C, C * 0.86, a0, a1); ctx.stroke();
    }
    ctx.fillStyle = '#04050a'; ctx.beginPath(); ctx.arc(C, C, C * 0.72, 0, Math.PI * 2); ctx.fill();
  } else if (content !== 'off' && content !== 'art') {
    ctx.strokeStyle = hue(0.6); ctx.globalAlpha = 0.9; ctx.lineWidth = 5 * k;
    ctx.beginPath(); ctx.arc(C, C, C * 0.93, 0, Math.PI * 2); ctx.stroke(); ctx.globalAlpha = 1;
  }
  const big = split ? 150 : 132;
  switch (content) {
    case 'bpm':
      label(d.bpm || '128.0', C - 8 * k, big, '#ffffff', MONO);
      label('BPM', C + 84 * k, 40, hue(0.55));
      if (!split) label(`DECK ${d.deck}`, C - 112 * k, 34, hue(0.1));
      break;
    case 'time': label('-02:41', C - 6 * k, big * 0.86, '#ffffff', MONO); label('TIME LEFT', C + 80 * k, 34, hue(0.55)); break;
    case 'key': label('8A', C - 6 * k, big * 1.25, hue(0.35)); label('KEY', C + 96 * k, 38, '#9aa0b0'); break;
    case 'deck': label(String(d.deck), C - 4 * k, big * 1.7, hue(0.1)); label('DECK', C + 122 * k, 36, '#9aa0b0'); break;
    case 'text': label((d.text || 'TEXT').toUpperCase(), C, big * 0.8, '#ffffff'); break;
    case 'waveform': {
      const r = rng(1207 + d.deck * 7), N = 132, played = 0.36;
      for (let i = 0; i < N; i++) {
        const a = (i / N) * Math.PI * 2 - Math.PI / 2;
        const env = 0.35 + 0.65 * Math.abs(Math.sin(i * 0.21) * Math.cos(i * 0.057 + 1));
        const len = (12 + r() * 58 * env) * k;
        ctx.strokeStyle = i / N < played ? hue(i / N) : 'rgba(150,160,185,0.4)'; ctx.lineWidth = 7 * k;
        ctx.beginPath(); ctx.moveTo(C + Math.cos(a) * C * 0.62, C + Math.sin(a) * C * 0.62); ctx.lineTo(C + Math.cos(a) * (C * 0.62 + len), C + Math.sin(a) * (C * 0.62 + len)); ctx.stroke();
      }
      label(d.bpm || '128.0', C - 4 * k, 74, '#ffffff', MONO); label('BPM', C + 48 * k, 26, '#9aa0b0');
      break;
    }
    case 'art': {
      // album art placeholder: a soft two-colour square with a note (never a real picture)
      const q = C * 1.02, x = C - q / 2, g = ctx.createLinearGradient(x, x, x + q, x + q);
      g.addColorStop(0, d.rainbow ? '#ff4fd8' : d.color); g.addColorStop(1, d.rainbow ? '#3b9dff' : '#1b2240');
      ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(x, x, q, q, q * 0.12); ctx.fill();
      ctx.fillStyle = 'rgba(255,255,255,0.92)';
      ctx.beginPath(); ctx.ellipse(C - 30 * k, C + 52 * k, 34 * k, 26 * k, -0.3, 0, Math.PI * 2); ctx.fill();
      ctx.fillRect(C - 2 * k, C - 82 * k, 14 * k, 136 * k);
      ctx.beginPath(); ctx.moveTo(C + 12 * k, C - 82 * k); ctx.quadraticCurveTo(C + 78 * k, C - 62 * k, C + 62 * k, C - 4 * k); ctx.quadraticCurveTo(C + 52 * k, C - 40 * k, C + 12 * k, C - 46 * k); ctx.fill();
      break;
    }
    case 'needle': {
      ctx.strokeStyle = 'rgba(255,255,255,0.16)'; ctx.lineWidth = 3 * k;
      for (const rr of [0.3, 0.55, 0.78]) { ctx.beginPath(); ctx.arc(C, C, C * rr, 0, Math.PI * 2); ctx.stroke(); }
      ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 12 * k; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(C, C); ctx.lineTo(C, C * 0.14); ctx.stroke();
      ctx.fillStyle = hue(0.1); ctx.beginPath(); ctx.arc(C, C, 20 * k, 0, Math.PI * 2); ctx.fill();
      break;
    }
    default: {
      // off: dark glass with a faint sheen
      const g = ctx.createLinearGradient(0, 0, S, S);
      g.addColorStop(0, 'rgba(255,255,255,0.05)'); g.addColorStop(0.5, 'rgba(255,255,255,0)');
      ctx.fillStyle = g; ctx.fillRect(0, 0, S, S);
    }
  }
}
/** paper label disc in the middle of a jog: plain, six stripes (they make spin visible), or words in an arc */
export function jogLabelTex(kind: string, color: string, text: string): THREE.CanvasTexture {
  return cachedIn('joglabel', 12, `${kind}:${color}:${text}`, () => {
    const S = 256, C = S / 2;
    const [c, ctx] = makeCanvas(S, S);
    ctx.fillStyle = color; ctx.fillRect(0, 0, S, S);
    const ink = luminance(color) > 0.55 ? '#141416' : '#ffffff';
    if (kind === 'stripes') {
      ctx.fillStyle = '#f4f4f6';
      for (let i = 0; i < 6; i += 2) { ctx.beginPath(); ctx.moveTo(C, C); ctx.arc(C, C, S, (i / 6) * Math.PI * 2, ((i + 1) / 6) * Math.PI * 2); ctx.closePath(); ctx.fill(); }
    } else if (kind === 'text' && text) {
      const t = engravable(text).toUpperCase().slice(0, 16);
      ctx.fillStyle = ink; ctx.font = `700 26px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      const step = Math.min(0.26, (Math.PI * 1.2) / Math.max(1, t.length));
      [...t].forEach((ch, i) => {
        const a = (i - (t.length - 1) / 2) * step;
        ctx.save(); ctx.translate(C + Math.sin(a) * 86, C - Math.cos(a) * 86); ctx.rotate(a); ctx.fillText(ch, 0, 0); ctx.restore();
      });
    }
    ctx.strokeStyle = luminance(color) > 0.55 ? 'rgba(0,0,0,0.25)' : 'rgba(255,255,255,0.25)'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.arc(C, C, C * 0.93, 0, Math.PI * 2); ctx.stroke();
    ctx.fillStyle = '#0a0a0c'; ctx.beginPath(); ctx.arc(C, C, 7, 0, Math.PI * 2); ctx.fill();
    return canvasTex(c);
  });
}
/** hue wheel for a rainbow light ring (planar UVs of a flat ring) */
export function rainbowRingTex(): THREE.CanvasTexture {
  return cached('tex:rainbowring', () => {
    const S = 256, C = S / 2;
    const [c, ctx] = makeCanvas(S, S);
    for (let i = 0; i < 180; i++) {
      ctx.fillStyle = `hsl(${i * 2}, 100%, 58%)`;
      ctx.beginPath(); ctx.moveTo(C, C); ctx.arc(C, C, S, (i / 180) * Math.PI * 2, ((i + 1.4) / 180) * Math.PI * 2); ctx.closePath(); ctx.fill();
    }
    return canvasTex(c);
  });
}
/** one round dot per tile (repeats round the side wall of a jog): white = lit */
export function dotTex(): THREE.CanvasTexture {
  return cached('tex:sidedot', () => {
    const [c, ctx] = makeCanvas(32, 32);
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, 32, 32);
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(16, 16, 8.6, 0, Math.PI * 2); ctx.fill();
    return canvasTex(c, true, true);
  });
}
