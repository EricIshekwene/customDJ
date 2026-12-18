/**
 * Round 11 likeness: the lit colour screen in the centre of a jog (the Performer's platter screens, the Four's small
 * jog displays, every library unit with a screen centre). Dark glass, an artwork tile, a coloured gauge arc round the
 * edge (or a waveform ring) and the deck's tempo in large figures, all in the jog's display colour.
 *
 * The picture is mostly dark glass; the brightest marks are thin (the arc, the figures), and the figures are a soft
 * white (never pure #fff). It is drawn the same in light and dark mode (round 12: dark mode is the app's theme only).
 * No words or marks of any maker: the art tile is an abstract two-colour picture.
 */
import { MONO, SANS, rng } from './shared';

export interface LitScreenSpec {
  /** 'round' (glass to the edge), 'small' (glass inside a bezel), 'square' */
  shape: 'round' | 'small' | 'square';
  /** what the person chose: 'bpm', 'waveform' or 'art' get this picture (see `litScreenFor`) */
  content: string;
  /** the jog's display colour (css) */
  color: string;
  rainbow: boolean;
  /** the live tempo, one decimal ('128.0') */
  bpm: string;
  deck: number;
}

/** contents drawn as the lit colour screen; the others (time, key, deck, text, needle, off) keep their own pictures */
export const LIT_CONTENTS = new Set(['bpm', 'waveform', 'art']);
/** true when a jog's centre display should be drawn as the lit colour screen */
export function litScreenFor(kind: string, content: string | undefined): boolean {
  return (kind === 'screen-small' || kind === 'screen-round' || kind === 'screen-square') && LIT_CONTENTS.has(content ?? 'bpm');
}

type Ctx = CanvasRenderingContext2D;

/** a second colour for the art tile and the gauge's far end: the display colour turned round the colour wheel */
function partner(color: string, ctx: Ctx): string {
  ctx.fillStyle = color;
  const hex = String(ctx.fillStyle);
  const m = /^#([0-9a-f]{6})$/i.exec(hex);
  if (!m) return '#ff4fa3';
  const n = parseInt(m[1], 16);
  const r = (n >> 16) / 255, g = ((n >> 8) & 255) / 255, b = (n & 255) / 255;
  const mx = Math.max(r, g, b), mn = Math.min(r, g, b);
  let h = 0;
  if (mx !== mn) { const d = mx - mn; h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; }
  const s = mx === mn ? 0 : 80;
  return s === 0 ? '#ff7a3d' : `hsl(${Math.round((h + 150) % 360)}, ${s}%, 58%)`;
}

/** draws the lit screen into a square canvas of side S, in place (called again when the tempo changes) */
export function drawLitJogScreen(ctx: Ctx, S: number, d: LitScreenSpec): void {
  const C = S / 2, k = S / 512;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.lineCap = 'butt'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.clearRect(0, 0, S, S);
  const main = d.rainbow ? '#3b9dff' : d.color;
  const other = d.rainbow ? '#ff4fd8' : partner(d.color, ctx);
  const hue = (t: number): string => (d.rainbow ? `hsl(${Math.round(t * 360)}, 92%, 60%)` : main);
  const square = d.shape === 'square';
  // dark glass, a little lighter in the middle, with a faint cool sheen
  const bg = ctx.createRadialGradient(C, C * 0.86, 12 * k, C, C, C * 1.35);
  bg.addColorStop(0, '#0d1220'); bg.addColorStop(0.7, '#05070d'); bg.addColorStop(1, '#010204');
  ctx.fillStyle = bg; ctx.fillRect(0, 0, S, S);

  // the gauge: a dim full track and a lit arc (the track played so far), with a soft white head
  const R = square ? C * 0.84 : C * 0.85, lw = (square ? 20 : 26) * k, played = 0.64;
  if (d.content === 'waveform') {
    const r = rng(4211 + d.deck * 13), N = 120;
    for (let i = 0; i < N; i++) {
      const a = (i / N) * Math.PI * 2 - Math.PI / 2;
      const env = 0.35 + 0.65 * Math.abs(Math.sin(i * 0.23) * Math.cos(i * 0.061 + 1));
      const len = (10 + r() * 34 * env) * k;
      ctx.strokeStyle = i / N < played ? hue(i / N) : 'rgba(150,160,185,0.32)'; ctx.lineWidth = 6.5 * k;
      ctx.beginPath(); ctx.moveTo(C + Math.cos(a) * (R - len / 2), C + Math.sin(a) * (R - len / 2)); ctx.lineTo(C + Math.cos(a) * (R + len / 2), C + Math.sin(a) * (R + len / 2)); ctx.stroke();
    }
  } else {
    ctx.strokeStyle = 'rgba(160,170,195,0.16)'; ctx.lineWidth = lw;
    ctx.beginPath(); ctx.arc(C, C, R, 0, Math.PI * 2); ctx.stroke();
    const a0 = -Math.PI / 2, a1 = a0 + played * Math.PI * 2, N = 72;
    for (let i = 0; i < N; i++) {
      const t0 = i / N, t1 = (i + 1.06) / N;
      ctx.strokeStyle = d.rainbow ? hue(t0 * played) : t0 > 0.8 ? other : main;
      ctx.globalAlpha = d.rainbow ? 1 : 0.55 + 0.45 * t0;
      ctx.lineWidth = lw;
      ctx.beginPath(); ctx.arc(C, C, R, a0 + (a1 - a0) * t0, a0 + (a1 - a0) * Math.min(1, t1)); ctx.stroke();
    }
    ctx.globalAlpha = 1;
    // a ring of fine ticks inside the gauge (the platter position marks)
    ctx.strokeStyle = 'rgba(200,210,230,0.22)'; ctx.lineWidth = 2.2 * k;
    for (let i = 0; i < 48; i++) {
      const a = (i / 48) * Math.PI * 2, r0 = R - lw * 0.5 - 10 * k, r1 = r0 - (i % 4 === 0 ? 12 : 6) * k;
      ctx.beginPath(); ctx.moveTo(C + Math.cos(a) * r0, C + Math.sin(a) * r0); ctx.lineTo(C + Math.cos(a) * r1, C + Math.sin(a) * r1); ctx.stroke();
    }
  }
  const ha = -Math.PI / 2 + played * Math.PI * 2;
  ctx.strokeStyle = '#e9edf5'; ctx.lineWidth = 7 * k; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(C + Math.cos(ha) * (R - lw * 0.75), C + Math.sin(ha) * (R - lw * 0.75)); ctx.lineTo(C + Math.cos(ha) * (R + lw * 0.75), C + Math.sin(ha) * (R + lw * 0.75)); ctx.stroke();
  ctx.lineCap = 'butt';

  // the artwork tile: an abstract cover (two colours, a sun, diagonal bands), no words
  const big = d.content === 'art';
  const q = (big ? 0.82 : 0.6) * C, ax = C - q / 2, ay = big ? C - q * 0.62 : C - q * 0.98;
  ctx.save();
  ctx.beginPath(); ctx.roundRect(ax, ay, q, q, q * 0.1); ctx.clip();
  const g = ctx.createLinearGradient(ax, ay, ax + q, ay + q);
  g.addColorStop(0, other); g.addColorStop(1, '#141a33');
  ctx.fillStyle = g; ctx.fillRect(ax, ay, q, q);
  ctx.globalAlpha = 0.85; ctx.fillStyle = main;
  ctx.beginPath(); ctx.arc(ax + q * 0.66, ay + q * 0.38, q * 0.22, 0, Math.PI * 2); ctx.fill();
  ctx.globalAlpha = 0.5; ctx.strokeStyle = '#0b0e18'; ctx.lineWidth = q * 0.06;
  for (let i = -2; i < 4; i++) { ctx.beginPath(); ctx.moveTo(ax + i * q * 0.3, ay + q); ctx.lineTo(ax + i * q * 0.3 + q * 0.7, ay + q * 0.45); ctx.stroke(); }
  ctx.globalAlpha = 1;
  ctx.restore();
  ctx.strokeStyle = 'rgba(255,255,255,0.18)'; ctx.lineWidth = 2 * k;
  ctx.beginPath(); ctx.roundRect(ax, ay, q, q, q * 0.1); ctx.stroke();

  // the tempo in large figures, a small coloured unit and the deck number
  const fit = (t: string, px: number, max: number, font: string, weight: number): void => {
    ctx.font = `${weight} ${px}px ${font}`;
    const w = ctx.measureText(t).width;
    if (w > max) ctx.font = `${weight} ${px * (max / w)}px ${font}`;
  };
  const bpm = d.bpm || '128.0';
  const ty = big ? ay + q + 46 * k : C + 58 * k;
  ctx.fillStyle = '#e6e9f0';
  fit(bpm, (big ? 66 : 104) * k, S * (square ? 0.62 : 0.56), MONO, 700);
  ctx.fillText(bpm, C, ty);
  ctx.fillStyle = main;
  fit('BPM', (big ? 24 : 32) * k, S * 0.3, SANS, 700);
  ctx.fillText('BPM', C, ty + (big ? 38 : 62) * k);
  if (!big) {
    ctx.fillStyle = 'rgba(205,212,228,0.75)';
    fit(`DECK ${d.deck}`, 22 * k, S * 0.3, SANS, 700);
    ctx.fillText(`DECK ${d.deck}`, C, ty + 98 * k);
  }
}
