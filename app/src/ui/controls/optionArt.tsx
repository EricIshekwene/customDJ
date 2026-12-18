import type { ReactElement, ReactNode } from 'react';

/**
 * Small drawn previews for the choices of a part option, made from the option's id: a wheel with a round screen for
 * `display: 'screen-round'`, ticks round the edge for `rim: 'ribbed'`, and so on. Unknown ids get a neutral drawing,
 * so every tile has a picture. 64 x 40, drawn in the text colour (they follow the theme).
 */
const S = { fill: 'none', stroke: 'currentColor', strokeWidth: 1.4, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const };
const CX = 32, CY = 20, R = 16;
const Frame = ({ children }: { children: ReactNode }) => (
  <svg viewBox="0 0 64 40" aria-hidden="true" focusable="false">{children}</svg>
);
const wheel = (r = R, extra: Record<string, unknown> = {}) => <circle cx={CX} cy={CY} r={r} {...S} {...extra} />;
const around = (n: number, r: number, each: (x: number, y: number, a: number, i: number) => ReactNode) =>
  Array.from({ length: n }, (_, i) => { const a = (i / n) * Math.PI * 2 - Math.PI / 2; return each(CX + Math.cos(a) * r, CY + Math.sin(a) * r, a, i); });
const soft = { fill: 'currentColor', fillOpacity: 0.14, stroke: 'none' };
const solid = { fill: 'currentColor', stroke: 'none' };
const label = (t: string, size = 9) => <text x={CX} y={CY + size * 0.36} textAnchor="middle" fontSize={size} fontWeight={700} fill="currentColor" stroke="none" style={{ fontFamily: 'inherit' }}>{t}</text>;

function displayArt(v: string): ReactElement | null {
  switch (v) {
    case 'none': case 'plain': return <Frame>{wheel()}<circle cx={CX} cy={CY} r={1.6} {...solid} /></Frame>;
    case 'logo': return <Frame>{wheel()}<circle cx={CX} cy={CY} r={6} {...soft} /><path d="M29 22l3-5 3 5z" {...solid} /></Frame>;
    case 'led-ring': case 'led-marker': return <Frame>{wheel()}{around(12, 8, (x, y, _a, i) => <circle key={i} cx={x} cy={y} r={i === 0 ? 1.7 : 1} {...solid} fillOpacity={i === 0 ? 1 : 0.5} />)}</Frame>;
    case 'screen-small': case 'screen': case 'display': return <Frame>{wheel()}<rect x={26.5} y={16.5} width={11} height={7} rx={1.5} {...S} /><path d="M29 20h6" {...S} strokeWidth={1} /></Frame>;
    case 'screen-round': return <Frame>{wheel()}<circle cx={CX} cy={CY} r={8.5} {...soft} /><circle cx={CX} cy={CY} r={8.5} {...S} /><path d="M27.500 21l2-3 2 4 2-5 2 4" {...S} strokeWidth={1} /></Frame>;
    case 'screen-square': return <Frame>{wheel()}<rect x={25} y={13} width={14} height={14} rx={2} {...soft} /><rect x={25} y={13} width={14} height={14} rx={2} {...S} /></Frame>;
    case 'split': return <Frame>{wheel()}<circle cx={CX} cy={CY} r={8.5} {...S} /><path d="M23.500 20h17" {...S} /><path d="M27 17h10" {...S} strokeWidth={1} strokeOpacity={0.6} /></Frame>;
    default: return null;
  }
}

function rimArt(v: string, side = false): ReactElement | null {
  const inner = side ? null : wheel(11, { strokeOpacity: 0.45 });
  switch (v) {
    case 'auto': return <Frame>{wheel()}{inner}{label('Auto', 7)}</Frame>;
    case 'plain': case 'smooth': return <Frame>{wheel()}{inner}</Frame>;
    case 'dimpled': return <Frame>{wheel()}{inner}{around(14, 13.500, (x, y, _a, i) => <circle key={i} cx={x} cy={y} r={1} {...solid} />)}</Frame>;
    case 'ribbed': return <Frame>{wheel()}{inner}{around(26, 13.500, (x, y, a, i) => <path key={i} d={`M${x - Math.cos(a) * 1.8} ${y - Math.sin(a) * 1.8}L${x + Math.cos(a) * 1.8} ${y + Math.sin(a) * 1.8}`} {...S} strokeWidth={1} />)}</Frame>;
    case 'strobe': return <Frame>{wheel()}{inner}{around(20, 14.200, (x, y, _a, i) => <rect key={i} x={x - 0.8} y={y - 0.8} width={1.6} height={1.6} {...solid} />)}{around(20, 12, (x, y, _a, i) => <rect key={`b${i}`} x={x - 0.6} y={y - 0.6} width={1.2} height={1.2} {...solid} fillOpacity={0.55} />)}</Frame>;
    case 'knurled': return <Frame>{wheel()}{inner}{around(22, 13.500, (x, y, a, i) => <path key={i} d={`M${x - Math.cos(a + 0.7) * 1.7} ${y - Math.sin(a + 0.7) * 1.7}L${x + Math.cos(a + 0.7) * 1.7} ${y + Math.sin(a + 0.7) * 1.7}M${x - Math.cos(a - 0.7) * 1.7} ${y - Math.sin(a - 0.7) * 1.7}L${x + Math.cos(a - 0.7) * 1.7} ${y + Math.sin(a - 0.7) * 1.7}`} {...S} strokeWidth={0.8} />)}</Frame>;
    case 'finger-grooves': return <Frame>{inner}{around(8, R, (x, y, _a, i) => <circle key={i} cx={x} cy={y} r={3.2} {...soft} fillOpacity={0.3} />)}{wheel()}</Frame>;
    default: return null;
  }
}

function topArt(v: string): ReactElement | null {
  switch (v) {
    case 'touch-metal': return <Frame>{wheel()}{wheel(11, { strokeOpacity: 0.5, strokeWidth: 0.8 })}{wheel(6, { strokeOpacity: 0.5, strokeWidth: 0.8 })}<path d="M22 12a14 14 0 0 1 8-6" {...S} strokeOpacity={0.6} /></Frame>;
    case 'vinyl': return <Frame><circle cx={CX} cy={CY} r={R} {...soft} fillOpacity={0.75} />{[13, 11, 9].map((r) => <circle key={r} cx={CX} cy={CY} r={r} fill="none" stroke="var(--card, #fff)" strokeOpacity={0.4} strokeWidth={0.6} />)}<circle cx={CX} cy={CY} r={5} fill="var(--card, #fff)" /><circle cx={CX} cy={CY} r={1} {...solid} /></Frame>;
    case 'textured': return <Frame>{wheel()}{[0, 1, 2, 3, 4].flatMap((row) => [0, 1, 2, 3, 4].map((col) => { const x = 24 + col * 4 + (row % 2) * 2, y = 12 + row * 4; return Math.hypot(x - CX, y - CY) < 12 ? <circle key={`${row}-${col}`} cx={x} cy={y} r={0.9} {...solid} /> : null; }))}</Frame>;
    case 'brushed': return <Frame>{wheel()}{[-9, -5, -1, 3, 7, 11].map((d) => { const half = Math.sqrt(Math.max(0, 14 * 14 - d * d)); return <path key={d} d={`M${CX - half} ${CY + d}h${half * 2}`} {...S} strokeWidth={0.7} strokeOpacity={0.55} />; })}</Frame>;
    case 'glass': return <Frame><circle cx={CX} cy={CY} r={R} {...soft} fillOpacity={0.8} /><path d="M22 14a12 12 0 0 1 9-7" fill="none" stroke="var(--card, #fff)" strokeWidth={2} strokeLinecap="round" strokeOpacity={0.7} /></Frame>;
    case 'acrylic': return <Frame>{wheel(R, { strokeDasharray: '2.5 2.5' })}<circle cx={CX} cy={CY} r={10} {...soft} /></Frame>;
    default: return null;
  }
}

function contentArt(v: string): ReactElement | null {
  const screen = <rect x={14} y={8} width={36} height={24} rx={5} {...S} />;
  switch (v) {
    case 'bpm': return <Frame>{screen}{label('128', 11)}</Frame>;
    case 'waveform': return <Frame>{screen}{[3, 7, 5, 9, 4, 8, 6, 3].map((h, i) => <path key={i} d={`M${20 + i * 3.500} ${CY - h / 1.4}v${h * 1.4}`} {...S} />)}</Frame>;
    case 'time': return <Frame>{screen}{label('3:42', 10)}</Frame>;
    case 'key': return <Frame>{screen}{label('8A', 11)}</Frame>;
    case 'deck': return <Frame>{screen}{label('1', 13)}</Frame>;
    case 'art': return <Frame>{screen}<path d="M19 28l7-9 5 6 4-4 7 7z" {...soft} fillOpacity={0.5} /><circle cx={41} cy={15} r={2.2} {...solid} /></Frame>;
    case 'needle': return <Frame>{wheel(12)}<path d={`M${CX} ${CY}V9`} {...S} strokeWidth={2} /><circle cx={CX} cy={CY} r={1.6} {...solid} /></Frame>;
    case 'text': return <Frame>{screen}{label('Aa', 12)}</Frame>;
    case 'off': return <Frame>{screen}<rect x={17} y={11} width={30} height={18} rx={3} {...soft} fillOpacity={0.5} /></Frame>;
    default: return null;
  }
}

const NAMED: Record<string, string> = { white: '#f5f5f7', blue: '#2f7bff', amber: '#ffb020', green: '#30d158', red: '#ff453a', black: '#1d1d1f', grey: '#8e8e93', gray: '#8e8e93', silver: '#c7c7cc', gold: '#d4af37', pink: '#ff2d55', purple: '#af52de', orange: '#ff9500', yellow: '#ffd60a', cyan: '#32ade6' };
function colourArt(v: string): ReactElement | null {
  if (v === 'rainbow' || v === 'rgb') return <Frame><circle cx={CX} cy={CY} r={11} fill="none" strokeWidth={6} stroke="url(#oa-rainbow)" /><defs><linearGradient id="oa-rainbow" x1="0" x2="1"><stop offset="0" stopColor="#ff453a" /><stop offset="0.35" stopColor="#ffd60a" /><stop offset="0.65" stopColor="#30d158" /><stop offset="1" stopColor="#2f7bff" /></linearGradient></defs></Frame>;
  if (v === 'deck') return <Frame><circle cx={25} cy={CY} r={8} fill="#2f7bff" /><circle cx={39} cy={CY} r={8} fill="#ff9500" /></Frame>;
  const hex = NAMED[v];
  if (!hex) return null;
  return <Frame><circle cx={CX} cy={CY} r={11} fill={hex} stroke="currentColor" strokeOpacity={0.25} strokeWidth={1} /></Frame>;
}

function ringArt(v: string): ReactElement | null {
  switch (v) {
    case 'none': return <Frame>{wheel(13)}</Frame>;
    case 'led-ring': return <Frame>{wheel(12)}<circle cx={CX} cy={CY} r={16} fill="none" stroke="var(--accent)" strokeWidth={2.5} /></Frame>;
    case 'halo': return <Frame><circle cx={CX} cy={CY} r={17} fill="var(--accent)" fillOpacity={0.28} />{wheel(12, { fill: 'var(--card, #fff)' })}</Frame>;
    case 'single': return <Frame>{wheel(12)}<circle cx={CX} cy={CY} r={16} fill="none" stroke="var(--accent)" strokeWidth={2.5} /></Frame>;
    default: return null;
  }
}

function sideDotsArt(v: string): ReactElement | null {
  const wall = <><path d="M12 12h40v16H12z" {...S} /><path d="M12 12c8-4 32-4 40 0" {...S} strokeOpacity={0.5} /></>;
  const row = (y: number) => [0, 1, 2, 3, 4, 5, 6, 7].map((i) => <circle key={`${y}-${i}`} cx={16 + i * 4.600} cy={y} r={1.1} {...solid} />);
  if (v === 'none') return <Frame>{wall}</Frame>;
  if (v === 'single') return <Frame>{wall}{row(20)}</Frame>;
  if (v === 'double') return <Frame>{wall}{row(17.500)}{row(22.500)}</Frame>;
  return null;
}

function labelArt(v: string): ReactElement | null {
  switch (v) {
    case 'none': return <Frame>{wheel()}</Frame>;
    case 'plain': return <Frame>{wheel()}<circle cx={CX} cy={CY} r={6} {...soft} fillOpacity={0.4} /></Frame>;
    case 'text': return <Frame>{wheel()}<circle cx={CX} cy={CY} r={7} {...soft} />{label('Aa', 7)}</Frame>;
    case 'stripes': return <Frame>{wheel()}{[0, 2, 4].map((i) => { const a0 = (i / 6) * Math.PI * 2, a1 = ((i + 1) / 6) * Math.PI * 2; return <path key={i} d={`M${CX} ${CY}L${CX + Math.cos(a0) * 7} ${CY + Math.sin(a0) * 7}A7 7 0 0 1 ${CX + Math.cos(a1) * 7} ${CY + Math.sin(a1) * 7}Z`} {...solid} fillOpacity={0.7} />; })}<circle cx={CX} cy={CY} r={7} {...S} strokeWidth={1} /></Frame>;
    default: return null;
  }
}
function markerArt(v: string): ReactElement | null {
  if (v === 'none') return <Frame>{wheel()}</Frame>;
  if (v.startsWith('stripe')) return <Frame>{wheel()}<path d={`M${CX} ${CY - 4}V${CY - R + 1}`} stroke={v === 'stripe-color' ? 'var(--accent)' : 'currentColor'} strokeWidth={2.4} strokeLinecap="round" /></Frame>;
  if (v === 'sticker') return <Frame>{wheel()}<circle cx={CX} cy={CY - 12} r={2.4} fill="var(--accent)" /></Frame>;
  return null;
}

/** Wheel sizes: a circle that grows with the option's place in the list. */
function sizeArt(index: number, count: number, v: string): ReactElement {
  if (v === 'custom') return <Frame>{wheel(12, { strokeDasharray: '3 3' })}<path d="M24 20h16M24 20l3-3M24 20l3 3M40 20l-3-3M40 20l-3 3" {...S} strokeWidth={1.1} /></Frame>;
  const r = 5 + (count > 1 ? (index / (count - 1)) * 12 : 8);
  return <Frame><path d="M10 37h44" {...S} strokeOpacity={0.3} />{wheel(r, { cy: 37 - r - 1 })}</Frame>;
}

/** A neutral drawing for ids we do not know: bars that count up with the option's place. */
function genericArt(index: number): ReactElement {
  const n = (index % 4) + 1;
  return <Frame><rect x={14} y={8} width={36} height={24} rx={6} {...S} strokeOpacity={0.5} />{Array.from({ length: n }, (_, i) => <rect key={i} x={32 - n * 3.500 + i * 7 + 1} y={15} width={5} height={10} rx={1.5} {...solid} fillOpacity={0.75} />)}</Frame>;
}

/** The preview for one choice of a select option. `key` is the ParamDef key, `value` the option id. */
export function optionArt(key: string, value: string, index: number, count: number): ReactElement {
  const k = key.toLowerCase();
  let art: ReactElement | null = null;
  if (k === 'display' || k === 'center' || k === 'centre') art = displayArt(value);
  else if (k === 'rim') art = rimArt(value);
  else if (k === 'side' || k === 'grip') art = rimArt(value, true);
  else if (k === 'top' || k === 'surface') art = topArt(value);
  else if (k === 'displaycontent' || k === 'content' || k === 'shows') art = contentArt(value);
  else if (k === 'ring') art = ringArt(value);
  else if (k === 'ringmode') art = value === 'single' ? ringArt('single') : colourArt(value);
  else if (k === 'sidedots') art = sideDotsArt(value);
  else if (k === 'labeldisc') art = labelArt(value);
  else if (k === 'marker') art = markerArt(value);
  else if (k === 'size' || k === 'diameter') art = sizeArt(index, count, value);
  if (!art && (/color|colour|slipmat|led|finish/.test(k))) art = value === 'none' ? <Frame>{wheel(11, { strokeDasharray: '3 3' })}</Frame> : colourArt(value);
  // a known shape under another key still gets its drawing (a platter's rim, a deck screen's content)
  return art ?? displayArt(value) ?? rimArt(value) ?? topArt(value) ?? contentArt(value) ?? colourArt(value) ?? genericArt(index);
}
