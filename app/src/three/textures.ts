/** Procedural canvas textures: faceplate, module print layers, glyphs, screens, jog tops, sockets. No network. */
import * as THREE from 'three';
import { FADER_END, primExtent } from '../core/primitives';
import type { PanelConnector } from '../core/system';
import type { Chassis, Engraving, Look, ResolvedModule } from '../core/types';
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
      const base = ch.skin.pattern === 'none' ? ch.faceColor : ch.skin.colorA;
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.globalAlpha = 1;
      ctx.fillStyle = base;
      ctx.fillRect(0, 0, W, H);
      drawSkin(ctx, ch, W, H, px);
      // bump base: mid grey + brushed streaks
      bctx.setTransform(1, 0, 0, 1, 0, 0);
      bctx.fillStyle = '#808080';
      bctx.fillRect(0, 0, W, H);
      if (ch.faceFinish === 'brushed') {
        const r = rng(7);
        for (let i = 0; i < 2600; i++) {
          const y = r() * H, x = r() * W, len = (40 + r() * 260) * (px / 4);
          const v = r();
          bctx.fillStyle = v > 0.5 ? `rgba(255,255,255,${0.05 + r() * 0.1})` : `rgba(0,0,0,${0.05 + r() * 0.1})`;
          bctx.fillRect(x, y, len, 1);
          if (i % 3 === 0) { ctx.fillStyle = v > 0.5 ? 'rgba(255,255,255,0.025)' : 'rgba(0,0,0,0.05)'; ctx.fillRect(x, y, len, 1); }
        }
      }
      // soft vignette so big plates do not look flat
      const vg = ctx.createRadialGradient(W / 2, H / 2, Math.min(W, H) * 0.3, W / 2, H / 2, Math.hypot(W, H) * 0.56);
      vg.addColorStop(0, 'rgba(0,0,0,0)');
      vg.addColorStop(1, 'rgba(0,0,0,0.16)');
      ctx.fillStyle = vg;
      ctx.fillRect(0, 0, W, H);
      for (const e of engravings) drawEngraving(ctx, bctx, e, px, base);
      map.needsUpdate = true;
      bump.needsUpdate = true;
    },
  };
}

function drawSkin(ctx: Ctx, ch: Chassis, W: number, H: number, px: number): void {
  const { pattern, colorA, colorB } = ch.skin;
  const sc = Math.max(0.2, ch.skin.scale) * px;
  const r = rng(11);
  switch (pattern) {
    case 'none': return;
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
      const cell = Math.max(4, Math.round(2.2 * sc));
      const [t, tc] = makeCanvas(cell * 2, cell * 2);
      tc.fillStyle = colorA; tc.fillRect(0, 0, cell * 2, cell * 2);
      for (let i = 0; i < 4; i++) {
        const x = (i % 2) * cell, y = Math.floor(i / 2) * cell;
        const horiz = (i === 0 || i === 3);
        const g = horiz ? tc.createLinearGradient(x, y, x, y + cell) : tc.createLinearGradient(x, y, x + cell, y);
        g.addColorStop(0, mix(colorA, '#000000', 0.55)); g.addColorStop(0.5, mix(colorA, colorB, 0.55)); g.addColorStop(1, mix(colorA, '#000000', 0.55));
        tc.fillStyle = g; tc.fillRect(x, y, cell, cell);
      }
      ctx.fillStyle = ctx.createPattern(t, 'repeat')!;
      ctx.fillRect(0, 0, W, H);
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
      const n = Math.round((W * H) / (px * px) / (14 * ch.skin.scale));
      for (let i = 0; i < n; i++) {
        ctx.globalAlpha = 0.35 + r() * 0.65;
        ctx.beginPath(); ctx.arc(r() * W, r() * H, (0.25 + r() * r() * 1.1) * sc, 0, Math.PI * 2); ctx.fill();
      }
      ctx.globalAlpha = 1;
      break;
    }
    case 'grid': {
      ctx.strokeStyle = colorB; ctx.globalAlpha = 0.5; ctx.lineWidth = Math.max(1, 0.25 * px);
      const step = 10 * sc;
      ctx.beginPath();
      for (let x = step / 2; x < W; x += step) { ctx.moveTo(x, 0); ctx.lineTo(x, H); }
      for (let y = step / 2; y < H; y += step) { ctx.moveTo(0, y); ctx.lineTo(W, y); }
      ctx.stroke(); ctx.globalAlpha = 1;
      break;
    }
    case 'wood': drawGrain(ctx, W, H, colorA, colorB, sc / 4); break;
  }
}

function drawGrain(ctx: Ctx, W: number, H: number, a: string, b: string, sc: number): void {
  const r = rng(23);
  ctx.fillStyle = a; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 260; i++) {
    const y0 = r() * H, amp = (2 + r() * 10) * sc, f = (0.002 + r() * 0.006) / sc, ph = r() * 6;
    ctx.strokeStyle = mix(a, b, r()); ctx.globalAlpha = 0.12 + r() * 0.3; ctx.lineWidth = (0.6 + r() * 2.4) * sc;
    ctx.beginPath();
    for (let x = 0; x <= W; x += 24) { const y = y0 + Math.sin(x * f + ph) * amp + Math.sin(x * f * 3.1 + ph) * amp * 0.3; if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y); }
    ctx.stroke();
  }
  ctx.globalAlpha = 1;
}

export function woodTex(a: string, b: string): THREE.CanvasTexture {
  return cached(`wood:${a}:${b}`, () => {
    const [c, ctx] = makeCanvas(1024, 256);
    drawGrain(ctx, 1024, 256, a, b, 1);
    return canvasTex(c);
  });
}

function drawEngraving(ctx: Ctx, bctx: Ctx, e: Engraving, px: number, base: string): void {
  if (!e.text) return;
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
    spaced(c, e.text, dx, dy, sp, e.font === 'stencil' && stencilFill ? (cx, w) => {
      c.fillStyle = stencilFill; c.fillRect(cx - fpx * 0.035, -fpx * 0.6 + dy, fpx * 0.07, fpx * 1.2); c.fillStyle = fill; void w;
    } : undefined);
    c.restore();
  };
  const edge = 0.07 * e.size * px + 0.6;
  if (e.style === 'printed') {
    pass(ctx, 0, 0, e.color, base);
    return;
  }
  pass(ctx, 0, edge, light ? 'rgba(255,255,255,0.75)' : 'rgba(255,255,255,0.2)');
  pass(ctx, 0, -edge * 0.5, 'rgba(0,0,0,0.55)');
  if (e.style === 'engraved') pass(ctx, 0, 0, mix(base, '#000000', light ? 0.38 : 0.62), base);
  else pass(ctx, 0, 0, e.color, base);
  pass(bctx, 0, 0, e.style === 'engraved' ? '#161616' : '#4a4a4a', '#808080');
}

/* ------------------------------------------------------------------ */
/* Per-module print layer: legends, labels, fader slots + ticks, soft contact shadows */
/* ------------------------------------------------------------------ */

export const PRINT_MARGIN = 10;

export function drawModulePrint(rm: ResolvedModule, look: Look, face = '#151517'): { tex: THREE.CanvasTexture; w: number; h: number } {
  const b = rm.bounds;
  const w = b.w + PRINT_MARGIN * 2, h = b.h + PRINT_MARGIN * 2;
  const px = Math.min(4, 2048 / Math.max(w, h));
  const [c, ctx] = makeCanvas(w * px, h * px);
  ctx.scale(px, px);
  ctx.translate(PRINT_MARGIN - b.x, PRINT_MARGIN - b.y);
  // legends must stay readable whatever the plate colour: flip an ink that would vanish, print heavier and darker on light plates
  const lightFace = luminance(face) > 0.5;
  const inkLum = luminance(look.legendColor);
  const ink = lightFace ? (inkLum > 0.4 ? '#232327' : mix(look.legendColor, '#000000', 0.4)) : inkLum < 0.25 ? '#e9e9ee' : look.legendColor;
  const legendWeight = lightFace ? 700 : 600;
  // 1. contact shadows
  for (const rp of rm.primitives) {
    const p = rp.prim;
    if (p.kind === 'label') continue;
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
      if (p.kind === 'jog' || p.kind === 'knob' || p.kind === 'encoder' || (p.kind === 'button' && p.shape === 'round')) ctx.ellipse(0, 0, e.w / 2 - 0.4, e.h / 2 - 0.4, 0, 0, Math.PI * 2);
      else ctx.roundRect(-e.w / 2 + 0.4, -e.h / 2 + 0.4, e.w - 0.8, e.h - 0.8, 1.5);
      ctx.fill();
    }
    ctx.shadowColor = 'transparent';
    if (lightFace && (p.kind === 'button' || p.kind === 'pad' || p.kind === 'knob' || p.kind === 'encoder')) {
      // the dark gap of the cut-out each cap sits in: gives light caps a crisp edge on a light plate
      const g = p.kind === 'pad' ? 1.1 : 0.7;
      ctx.fillStyle = 'rgba(24,24,30,0.42)';
      ctx.beginPath();
      if (p.kind !== 'pad' && (p.kind !== 'button' || p.shape === 'round')) ctx.ellipse(0, 0, e.w / 2 + g, e.h / 2 + g, 0, 0, Math.PI * 2);
      else ctx.roundRect(-e.w / 2 - g, -e.h / 2 - g, e.w + g * 2, e.h + g * 2, p.kind === 'button' && p.shape === 'pill' ? Math.min(e.w, e.h) / 2 + g : 2.6 + g);
      ctx.fill();
    }
    if (p.kind === 'fader') {
      const len = p.travel + FADER_END * 2 - 6;
      const vert = p.orientation === 'vertical';
      ctx.fillStyle = 'rgba(0,0,0,0.35)';
      ctx.beginPath(); ctx.roundRect(vert ? -3 : -len / 2 - 1.2, vert ? -len / 2 - 1.2 : -3, vert ? 6 : len + 2.4, vert ? len + 2.4 : 6, 2.4); ctx.fill();
      ctx.fillStyle = '#030304';
      ctx.beginPath(); ctx.roundRect(vert ? -1.6 : -len / 2, vert ? -len / 2 : -1.6, vert ? 3.2 : len, vert ? len : 3.2, 1.4); ctx.fill();
      if (p.scale !== false && look.legends) {
        ctx.strokeStyle = ink; ctx.lineCap = 'butt';
        for (let i = 0; i <= 10; i++) {
          const t = -p.travel / 2 + (p.travel * i) / 10;
          const major = i % 5 === 0;
          ctx.globalAlpha = major ? 0.95 : 0.55; ctx.lineWidth = major ? 0.45 : 0.3;
          const a = 9.5, l = major ? 4 : 2.4;
          ctx.beginPath();
          for (const s of [-1, 1]) {
            if (vert) { ctx.moveTo(s * a, t); ctx.lineTo(s * (a + l), t); } else { ctx.moveTo(t, s * a); ctx.lineTo(t, s * (a + l)); }
          }
          ctx.stroke();
        }
        ctx.globalAlpha = 1;
      }
    }
    if (look.legends && (p.kind === 'knob' || (p.kind === 'switch' && p.style === 'rotary'))) {
      const R = (p.kind === 'knob' ? p.diameter : Math.min(p.w, p.h)) / 2 + 2.2;
      const n = p.kind === 'knob' ? (p.detent ? 3 : 2) : Math.max(2, p.positions);
      ctx.fillStyle = ink;
      for (let i = 0; i < n; i++) {
        const a = (-135 + (270 * i) / (n - 1)) * D2R - Math.PI / 2;
        ctx.globalAlpha = 0.85;
        ctx.beginPath(); ctx.arc(Math.cos(a) * R, Math.sin(a) * R, p.kind === 'knob' && p.detent && i === 1 ? 0.55 : 0.42, 0, Math.PI * 2); ctx.fill();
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
        ctx.font = `${p.weight === 'bold' ? 700 : 500} ${p.size / 0.72}px ${SANS}`;
        ctx.textAlign = p.align; ctx.textBaseline = 'middle';
        spaced(ctx, p.text, rp.fx, rp.fy, p.size * 0.16);
        continue;
      }
      const pos = p.legendPos ?? 'above';
      if (!p.legend || pos === 'none' || pos === 'on') continue;
      let e = primExtent(p);
      if (rp.frot % 180 !== 0) e = { w: e.h, h: e.w };
      const pad = p.kind === 'knob' ? 4.4 : p.kind === 'fader' ? 3 : 2.4;
      ctx.font = `${legendWeight} ${2.5 / 0.72}px ${SANS}`;
      ctx.textBaseline = 'middle';
      let x = rp.fx, y = rp.fy;
      ctx.textAlign = 'center';
      if (pos === 'above') y -= e.h / 2 + pad;
      else if (pos === 'below') y += e.h / 2 + pad;
      else if (pos === 'left') { x -= e.w / 2 + pad * 0.7; ctx.textAlign = 'right'; }
      else { x += e.w / 2 + pad * 0.7; ctx.textAlign = 'left'; }
      spaced(ctx, p.legend, x, y, 0.28);
    }
  }
  return { tex: canvasTex(c), w, h };
}

/* ------------------------------------------------------------------ */
/* Glyphs on caps                                                       */
/* ------------------------------------------------------------------ */

export function glyphTex(icon: string | undefined, text: string | undefined, w: number, h: number, color: string): THREE.CanvasTexture {
  return cached(`glyph:${icon}:${text}:${w}:${h}:${color}`, () => {
    const px = Math.min(16, 256 / Math.max(w, h));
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
      default: if (text) label(text);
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

export function screenTex(content: string, w: number, h: number, accent: string): THREE.CanvasTexture {
  return cachedBig(`screen:${content}:${Math.round(w)}:${Math.round(h)}:${accent}`, () => {
    const W = 768, H = Math.max(96, Math.round((768 * h) / w));
    const [c, ctx] = makeCanvas(W, H);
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
      text('Midnight Circuit — Original Mix', 18 * u, 9 * u, 7.5);
      text('128.00', W - 3 * u, 9 * u, 10, '#ffffff', 'right', MONO, 700);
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
      text('128.00', W - 4 * u, 30 * u, 24, '#ffffff', 'right', MONO, 700);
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
    return canvasTex(c);
  });
}

/* ------------------------------------------------------------------ */
/* Jog textures                                                         */
/* ------------------------------------------------------------------ */

/** colour-neutral platter top: the platter colour is applied through material.color, so one canvas serves every colour */
export function jogTopTex(top: string, diameter: number, hasCenter: boolean): { map: THREE.CanvasTexture; bump: THREE.CanvasTexture } {
  return cachedBig(`jogtop:${top}:${Math.round(diameter / 10)}:${hasCenter}`, () => {
    const S = 1024, C = S / 2;
    const [c, ctx] = makeCanvas(S, S);
    const [bc, bctx] = makeCanvas(S, S);
    bctx.fillStyle = '#808080'; bctx.fillRect(0, 0, S, S);
    const fixed = top === 'touch-metal' ? '#c9ccd2' : top === 'acrylic' ? '#dfe6ee' : null;
    ctx.fillStyle = fixed ?? '#ffffff'; ctx.fillRect(0, 0, S, S);
    if (top === 'touch-metal' || top === 'vinyl') {
      // spun highlights (vinyl: darkening only, the material colour carries the sheen tone)
      const cg = ctx.createConicGradient(0.6, C, C);
      for (let i = 0; i <= 8; i++) {
        cg.addColorStop(i / 8, top === 'vinyl' ? (i % 2 ? 'rgba(0,0,0,0)' : 'rgba(0,0,0,0.7)') : i % 2 ? 'rgba(255,255,255,0.5)' : 'rgba(0,0,0,0.28)');
      }
      ctx.fillStyle = cg; ctx.fillRect(0, 0, S, S);
      // concentric grooves
      const r = rng(5);
      const step = top === 'vinyl' ? 2 : 3;
      for (let rad = 30; rad < C; rad += step) {
        const v = r();
        bctx.strokeStyle = v > 0.5 ? `rgba(255,255,255,${0.15 + v * 0.3})` : `rgba(0,0,0,${0.3 + v * 0.3})`;
        bctx.lineWidth = 1; bctx.beginPath(); bctx.arc(C, C, rad, 0, Math.PI * 2); bctx.stroke();
        if (top === 'vinyl' && r() > 0.9) { ctx.strokeStyle = 'rgba(0,0,0,0.22)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(C, C, rad, 0, Math.PI * 2); ctx.stroke(); }
      }
      if (top === 'vinyl') { bctx.fillStyle = '#909090'; bctx.beginPath(); bctx.arc(C, C, S * 0.17, 0, Math.PI * 2); bctx.fill(); }
    } else if (top === 'textured') {
      const r = rng(9);
      for (let i = 0; i < 26000; i++) { const v = r() > 0.5 ? 255 : 0; bctx.fillStyle = `rgba(${v},${v},${v},0.35)`; bctx.fillRect(r() * S, r() * S, 3, 3); }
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
      const chars = [...engraving.toUpperCase()];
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

export function jogCenterTex(kind: string, accent: string): THREE.CanvasTexture {
  return cachedBig(`jogc:${kind}:${accent}`, () => {
    const S = 512, C = 256;
    const [c, ctx] = makeCanvas(S, S);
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
      ctx.fillStyle = '#ffffff'; ctx.font = `700 92px ${MONO}`; ctx.fillText('128.0', C, C - 6);
      ctx.fillStyle = '#8d8d99'; ctx.font = `600 34px ${SANS}`; ctx.fillText('BPM', C, C + 62);
      ctx.fillStyle = accent; ctx.font = `700 36px ${SANS}`; ctx.fillText('DECK', C, C - 86);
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
  'usb-a': 19, sd: 30, ethernet: 21, iec: 34, 'dc-in': 14, 'ground-post': 13,
};
/** width one socket needs on the panel, mm: the connector itself or its label, whichever is wider */
function socketWidth(s: PanelConnector): number {
  return Math.max(SOCKET_W[s.connector] ?? 20, s.label.length * 2.75 + 5);
}
/** rows of sockets that fit a panel of this size: one row when they fit, two when the panel is tall enough, else squeezed */
function socketRows(list: PanelConnector[], widthMm: number, heightMm: number): { rows: PanelConnector[][]; squeeze: number } {
  const total = list.reduce((a, s) => a + socketWidth(s), 0);
  if (total <= widthMm || heightMm < 44 || list.length < 4) return { rows: [list], squeeze: Math.min(1, widthMm / total) };
  const first: PanelConnector[] = [];
  let acc = 0;
  for (const s of list) { if (acc + socketWidth(s) / 2 > total / 2) break; first.push(s); acc += socketWidth(s); }
  const rows = [first, list.slice(first.length)];
  const widest = Math.max(...rows.map((r) => r.reduce((a, s) => a + socketWidth(s), 0)));
  return { rows, squeeze: Math.min(1, widthMm / widest) };
}
/** panel strip width that shows these sockets without crowding (capped by the caller to the body width) */
export function socketsNaturalWidth(list: PanelConnector[], maxWidth: number): number {
  const total = list.reduce((a, s) => a + socketWidth(s), 0);
  return Math.min(maxWidth, Math.max(80, total * 1.25));
}

/** all sockets of one panel face drawn into one strip. heightMm is the panel height. */
export function socketsTex(list: PanelConnector[], widthMm: number, heightMm: number, light: boolean): THREE.CanvasTexture {
  return cachedBig(`sockets:${JSON.stringify(list)}:${widthMm}:${heightMm}:${light}`, () => {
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
    const { rows, squeeze } = socketRows(list, widthMm, heightMm);
    const rowH = heightMm / rows.length;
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
        switch (s.connector) {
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
        spaced(ctx, s.label, cx, labelY, 0.3);
      }
    });
    return canvasTex(c);
  });
}
