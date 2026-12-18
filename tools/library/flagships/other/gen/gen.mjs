#!/usr/bin/env node
/**
 * Hand-laid flagship layouts for mixers, players, turntables and pad or add-on units.
 * Every position below is typed by hand in mm from the top-left of the faceplate (x right, y toward the DJ).
 * This script only saves typing (channel pitch loops) and writes one JSON per unit next to this folder:
 *   node tools/library/flagships/other/gen/gen.mjs [id ...]
 * The JSON files are the deliverable; the checker reads them, not this script.
 */
import { writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const OUT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const UNITS = {};
const unit = (id, def) => { UNITS[id] = def; };
/** one part: type, x, y (top-left of its footprint, mm), params, then deck / channel / rot */
/** the app snaps saved positions to a 2 mm grid, so every position is written on that grid already */
const snap = (v) => Math.round(v / 2) * 2;
const P = (type, x, y, params = {}, extra = {}) => ({ type, ...extra, params, x: snap(x), y: snap(y) });
const BLACK = { color: '#151517', faceColor: '#1b1b1e', material: 'steel', finish: 'matte', faceMaterial: 'aluminum', faceFinish: 'matte' };
const DARK_LOOK = { accent: '#ffffff', capColor: '#1c1c1e', buttonColor: '#26262a', padColor: '#2a2a2e', legendColor: '#e8e8e8', legends: true };

/* ------------------------------------------------------------------ */
/* Club media player, 9 inch screen, 206 mm jog                        */
/* ------------------------------------------------------------------ */
unit('pioneer-dj-cdj-3000', {
  base: 'player',
  body: { width: 329, depth: 453, height: 70, corner: 6, ...BLACK, faceFinish: 'brushed', tilt: 0, rearRise: 30, rearRiseDepth: 0.356, rearRiseShape: 'wedge' },
  look: { ...DARK_LOOK, accent: '#f2f2f2' },
  system: { mode: 'standalone', audio: '2-out', power: 'internal-psu', masterOut: ['rca'], boothOut: false, headphones: [], micInputs: 0, lineInputs: 0, phonoInputs: 0, mediaSlots: 2, link: true, usbPorts: 1 },
  parts: [
    // rear hood (y 0 to 0.37): six browse keys over the tilted 9 inch touch screen, media keys left, selector right
    P('button-grid', 79, 1, { rows: 1, cols: 6, style: 'hard', size: 'custom', sizeMm: 13, shape: 'wide', gap: 20, led: 'single', spacing: 'compact' }),
    P('deck-display', 53, 21, { size: '9in', touch: true, tilt: 12, content: 'waveform' }, { deck: 1 }),
    P('single-button', 14, 34, { size: 'small', style: 'hard', legend: 'STOP', led: 'single', ledColor: '#ff3b30', spacing: 'compact' }),
    P('single-button', 14, 110, { size: 'small', style: 'hard', legend: 'TIME', led: 'none', spacing: 'compact' }),
    P('single-button', 14, 134, { size: 'small', style: 'hard', legend: 'Q', led: 'single', ledColor: '#ff3b30', spacing: 'compact' }),
    P('single-button', 291, 40, { function: 'back', size: 'small', style: 'hard', spacing: 'compact' }),
    P('browse', 281, 64, { size: '30', loads: '0', back: false, view: false, cap: 'knurled' }),
    P('single-button', 291, 122, { size: 'small', style: 'hard', legend: 'TAG', spacing: 'compact' }),
    // eight hot cues in one row right under the screen, call key on the left
    P('single-button', 12, 163, { size: 'small', style: 'hard', legend: 'CALL', led: 'none', spacing: 'compact' }),
    P('hotcues', 40, 164, { count: '8', rows: 'row', size: 'standard', feel: 'hard', colours: 'multi', deleteButton: true }, { deck: 1 }),
    // jog: centre (164.5, 313), 206 mm with the display in the middle
    P('jog', 55.5, 204, { size: 'custom', diameter: 206, height: 20, top: 'touch-metal', side: 'finger-grooves', ring: 'led-ring', ringColor: '#ffffff', center: 'lcd', tensionAdjust: true, color: '#2a2a2d' }, { deck: 1 }),
    // left column, back to front: loop in / out / beat loop / jump, direction lever, track search and search, cue, play
    P('loop', 6, 184, { variant: 'buttons', halfDouble: true, beatJump: true, color: '#ff9a1f', spacing: 'compact' }, { deck: 1, rot: 90 }),
    P('single-switch', 18, 266, { function: 'custom', legend: 'DIRECTION', style: 'toggle', positions: '3', spacing: 'compact' }),
    P('button-grid', 10, 297, { rows: 2, cols: 2, style: 'hard', size: 'small', shape: 'round', gap: 10, led: 'none', spacing: 'compact' }),
    P('transport', 2.5, 354, { style: 'club-round', arrangement: 'vertical', sync: false, playColor: '#2bff6a', cueColor: '#ff9a1f' }, { deck: 1 }),
    // right column: vinyl speed knob, jog mode keys, sync keys, then range, master tempo and the 100 mm tempo slider
    P('single-knob', 292, 178, { legend: 'SPEED', size: '15', spacing: 'compact' }),
    P('button-grid', 282, 208, { rows: 1, cols: 2, style: 'hard', size: 'small', shape: 'wide', gap: 2, led: 'single', spacing: 'compact' }),
    P('single-button', 289, 232, { function: 'sync', style: 'hard', ledColor: '#ffffff', spacing: 'compact' }, { deck: 1 }),
    P('single-button', 289, 254, { legend: 'KEY SYNC', style: 'hard', ledColor: '#2f7bff', spacing: 'compact' }),
    P('tempo', 288, 286, { travel: 'long', tech: 'conductive-plastic', rangeButton: true, keylock: true, reset: false }, { deck: 1 }),
  ],
  notes: 'Positions from the reference top view. The media slots, the cue / loop call and memory keys and the tempo reset key by the jog are left out or simplified.',
});

/* ------------------------------------------------------------------ */
/* shared hand blocks for club mixers                                    */
/* ------------------------------------------------------------------ */
const half = (v) => Math.round(v * 2) / 2;
/** place a part by the CENTRE of its footprint (w x d read from the checker table) */
const C = (type, cx, cy, w, d, params = {}, extra = {}) => P(type, half(cx - w / 2), half(cy - d / 2), params, extra);
// note: under 'compact' a gap param is halved, under 'tight' it keeps 30 % (down to the finger minimum)
const CMP = { spacing: 'compact' };
const knob = (cx, cy, fn, legend, size = '15', more = {}) => (size === '22'
  ? C('single-knob', cx, cy, 29, 33, { function: fn, ...(legend ? { legend } : {}), size, ...CMP, ...more })
  : C('single-knob', cx, cy, 22, 26, { function: fn, ...(legend ? { legend } : {}), size, ...CMP, ...more }));
const slide = (cx, cy, legend, positions = '3') => C('single-switch', cx, cy, 18, 16, { function: 'custom', legend, style: 'slide', positions, ...CMP });
const rotarySw = (cx, cy, fn, positions = '12') => C('single-switch', cx, cy, 24, 28, { function: fn, style: 'rotary', positions, ...CMP });
const smallBtn = (cx, cy, legend, ledColor, fn = 'custom') => C('single-button', cx, cy, 17, 13, { function: fn, legend, size: 'small', style: 'hard', led: 'single', ...(ledColor ? { ledColor } : {}), ...CMP });
const btnGrid = (cx, cy, rows, cols, more = {}) => {
  const w = cols * 16.5 + (cols - 1) * 2 + 5; const d = rows * 11 + (rows - 1) * 2 + 5;
  return C('button-grid', cx, cy, w, d, { rows, cols, style: 'hard', size: 'small', shape: 'wide', gap: 2, led: 'single', ...CMP, ...more });
};
/** beat effects column from single parts, every control at its real height. cx = column centre, y = centres in mm */
function fxColumn(cx, y, o = {}) {
  const out = [];
  if (y.screen != null) out.push(C('single-screen', cx, y.screen, o.screenW ?? 55, o.screenD ?? 40, { function: 'fx', size: 'custom', diagonal: o.diag ?? 2, bezel: 3, ...CMP }));
  if (y.pad != null) out.push(C('single-strip', cx, y.pad, (o.padLen ?? 46) + 5, 21, { function: 'fx', length: 'custom', lengthMm: o.padLen ?? 46, width: 16, orientation: 'horizontal', leds: true, ...CMP }));
  if (y.beat != null) out.push(btnGrid(cx, y.beat, 1, 2));
  if (y.tap != null) out.push(C('single-button', cx, y.tap, 21, 21, { function: 'tap', size: 'custom', w: 16, h: 16, shape: 'round', style: 'hard', led: 'single', ledColor: '#2bff6a', ...CMP }));
  if (y.freq != null) out.push(btnGrid(cx, y.freq, 1, 3, { color: '#2f7bff' }));
  if (y.select != null) out.push(rotarySw(cx, y.select, 'fx-select'));
  if (y.chsel != null) out.push(o.chButtons ? btnGrid(cx, y.chsel, 2, 4, { shape: 'square', color: '#2f7bff' }) : rotarySw(cx, y.chsel, 'custom', '6'));
  if (y.time != null) out.push(knob(cx, y.time, 'fx-param', 'TIME', '15'));
  if (y.depth != null) out.push(knob(cx, y.depth, 'fx-depth', '', '22'));
  if (y.on != null) out.push(C('single-button', cx, y.on, 35, 35, { function: 'fx-on', size: 'large', shape: 'round', style: 'hard', led: 'single', ledColor: o.onColor ?? '#2f7bff', ...CMP }));
  return out;
}

/* ------------------------------------------------------------------ */
/* Four channel club mixer, 333 x 414 mm. Positions read from the       */
/* reference top view (reference top view)         */
/* ------------------------------------------------------------------ */
unit('pioneer-dj-djm-900nxs2', (() => {
  const parts = [];
  // channel centres 82.8 / 126.1 / 169.5 / 212.8 mm (pitch 43.3). Roomy strip at 38 = 42 mm wide and 332 mm tall
  [62, 105, 148.5, 192].forEach((x, c) => parts.push(P('channel-strip', x, 20, { width: '38', eq: '3', trim: true, filter: true, cue: true, level: 'fader', travel: '45', meter: '15', inputSelect: true, xfAssign: true, knobCap: 'soft-touch', spacing: 'roomy' }, { channel: c + 1 })));
  parts.push(
    P('crossfader', 92.5, 373, { travel: '45', tech: 'magnetic', cap: 'cross', curve: false }),
    // left column: two mics, six colour effect buttons with their knob, headphone cue, mixing and level
    btnGrid(30.5, 40, 1, 2, { color: '#d7e23a' }),
    C('mic', 30.5, 112, 27, 98, { mics: '2', eq: true, onButton: true, layout: 'column', ...CMP }),
    btnGrid(30.5, 199, 2, 3, { color: '#ffffff' }),
    knob(30.5, 236, 'fx-param', 'PARAMETER'),
    C('single-button', 30.5, 265, 27, 18, { function: 'headphone-cue', style: 'rubber', led: 'single', ledColor: '#ff7a1a', ...CMP }),
    knob(30.5, 308, 'phones-mix', ''),
    knob(30.5, 340, 'phones', ''),
    // master column (centre 253): level, meter, balance, cue, booth, three curve switches
    knob(253, 32, 'master', ''),
    C('master-meter', 253, 117, 17, 84, { segments: '15', orientation: 'vertical', title: false, ...CMP }),
    knob(253, 198, 'custom', 'BALANCE', '15', { detent: true }),
    C('single-button', 253, 228, 27, 18, { function: 'headphone-cue', style: 'rubber', led: 'single', ledColor: '#ff7a1a', ...CMP }),
    knob(253, 268, 'booth', ''),
    slide(253, 302, 'EQ', '2'), slide(253, 328, 'CH'), slide(253, 353, 'XF'),
    // right column: send and return at the top, then the beat effects
    knob(288, 64, 'custom', 'RETURN'),
    C('single-button', 318, 64, 27, 27, { function: 'custom', legend: 'ON', size: 'custom', w: 22, h: 22, shape: 'round', style: 'hard', led: 'single', ledColor: '#2f7bff', ...CMP }),
    ...fxColumn(301, { screen: 111, pad: 155, beat: 181, tap: 201, freq: 226, select: 254, chsel: 282, time: 309, depth: 346, on: 385 }, { diag: 2.2, screenW: 60, screenD: 44 }),
  );
  return {
    base: 'mixer',
    body: { width: 333, depth: 414, height: 84, corner: 3, ...BLACK },
    look: { ...DARK_LOOK, accent: '#ff7a1a' },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 2, lineInputs: 4, phonoInputs: 4, mediaSlots: 0, link: true, usbPorts: 2 },
    parts,
    notes: 'Positions from the reference top view. Channel meters sit beside the fader in our strip (beside the EQ on the real unit).',
  };
})());

/* ------------------------------------------------------------------ */
/* Wide four channel club mixer, 407.4 x 458.3 mm                       */
/* (reference top view)                                 */
/* ------------------------------------------------------------------ */
unit('pioneer-dj-djm-a9', (() => {
  const parts = [];
  // channel centres 123.3 / 166.2 / 209.2 / 252.1 mm (pitch 42.9)
  [102.5, 145.5, 188.5, 231.5].forEach((x, c) => parts.push(P('channel-strip', x, 24, { width: '38', eq: '3', trim: true, filter: true, cue: true, level: 'fader', travel: '60', meter: '15', inputSelect: true, xfAssign: true, spacing: 'roomy' }, { channel: c + 1 })));
  parts.push(
    P('crossfader', 131.5, 421, { travel: '45', tech: 'magnetic', cap: 'cross', curve: false }),
    // far left column: two mics, talkover, three mic effect buttons, two big parameter knobs, mic on
    C('mic', 26.5, 118, 27, 98, { mics: '2', eq: true, onButton: false, layout: 'column', ...CMP }),
    smallBtn(26.5, 188, 'TALK', '#ff3b30'),
    C('button-grid', 26.5, 237, 21.5, 58, { rows: 3, cols: 1, style: 'hard', size: 'small', shape: 'wide', gap: 20, led: 'single', color: '#2f7bff', ...CMP }),
    knob(26.5, 289, 'fx-param', '', '22'),
    smallBtn(26.5, 325, 'ON', '#2f7bff'),
    knob(26.5, 353, 'fx-param', '', '22'),
    C('single-button', 26.5, 416, 27, 27, { function: 'mic-on', size: 'custom', w: 20, h: 20, shape: 'round', style: 'hard', led: 'single', ledColor: '#2f7bff', ...CMP }),
    // second column: phantom, pairing, clock buttons, colour effects, headphones A
    C('button-grid', 74.5, 116, 21.5, 79, { rows: 4, cols: 1, style: 'hard', size: 'small', shape: 'wide', gap: 20, led: 'single', color: '#2f7bff', ...CMP }),
    slide(74.5, 192, 'LOCK', '2'),
    C('button-grid', 73, 237, 43, 58, { rows: 3, cols: 2, style: 'hard', size: 'small', shape: 'wide', gap: 20, led: 'single', color: '#ffffff', ...CMP }),
    knob(74.5, 289, 'fx-param', 'PARAMETER'),
    btnGrid(74.5, 326, 1, 2, { color: '#ff7a1a' }),
    knob(74.5, 351, 'phones-mix', ''),
    knob(74.5, 382, 'phones', ''),
    // master column (centre 299): level, meter, booth EQ and level, cue, headphones B, three curve switches
    knob(299, 32, 'master', ''),
    C('master-meter', 299, 118, 17, 84, { segments: '15', orientation: 'vertical', title: false, ...CMP }),
    knob(299, 187, 'custom', 'HI'), knob(299, 213, 'custom', 'LOW'), knob(299, 239, 'booth', ''),
    btnGrid(299, 265, 1, 2, { color: '#ff7a1a' }),
    btnGrid(299, 302, 1, 2, { color: '#ff7a1a' }),
    knob(299, 328, 'phones-mix', ''), knob(299, 354, 'phones', ''),
    slide(299, 380, 'EQ', '2'), slide(299, 400, 'CH'), slide(299, 420, 'XF'),
    // right column: send section, colour screen, touch strip, beat effects
    rotarySw(340, 38, 'custom', '6'),
    knob(340, 68, 'custom', 'SEND'),
    C('single-button', 378, 68, 21, 21, { function: 'custom', legend: 'INSERT', size: 'custom', w: 14, h: 14, shape: 'round', style: 'hard', led: 'single', ledColor: '#2f7bff', ...CMP }),
    ...fxColumn(363, { screen: 121, pad: 169, beat: 192, tap: 213, freq: 239, select: 268, chsel: 308, time: 351, depth: 386, on: 428 }, { diag: 2.8, screenW: 74, screenD: 52, padLen: 62, chButtons: true }),
  );
  return {
    base: 'mixer',
    body: { width: 407.4, depth: 458.3, height: 86, corner: 3, ...BLACK },
    look: { ...DARK_LOOK, accent: '#ff7a1a' },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 2, lineInputs: 4, phonoInputs: 4, mediaSlots: 0, link: true, usbPorts: 2 },
    parts,
    notes: 'Positions from the reference top view. Two headphone sections are single knobs; the wireless aerial at the back is left out.',
  };
})());

/* ------------------------------------------------------------------ */
/* Battle mixers, 267 mm wide: pads and effect levers each side         */
/* ------------------------------------------------------------------ */
function battle267(screen) {
  const W = 267; const up = screen ? 0 : 40; const parts = [];
  const mir = (x, w) => W - x - w;
  if (screen) parts.push(P('main-display', 75, 6, { size: 'custom', diagonal: 4.3, touch: true, content: 'waveform', bezel: 6 }));
  else parts.push(P('single-button', 121.5, 4, { legend: 'PAIR', size: 'small', style: 'hard', ledColor: '#2f7bff' }));
  // browse knobs either side of the top
  parts.push(
    P('browse', 34, 10, { size: '20', loads: '0', back: false, view: false, cap: 'soft-touch' }),
    P('single-encoder', 197, 14, { function: 'browse', size: '20', push: true }),
    P('mic', 1, 6, { mics: '1', eq: false, onButton: false, spacing: 'compact' }),
    P('single-knob', 240, 6, { function: 'booth', size: '15', spacing: 'compact' }),
  );
  // effect select buttons with the depth knob between them
  parts.push(
    P('button-grid', 58, 92 - up, { rows: 2, cols: 3, style: 'hard', size: 'small', shape: 'wide', gap: 2, led: 'rgb', spacing: 'compact' }),
    P('button-grid', 149, 92 - up, { rows: 2, cols: 3, style: 'hard', size: 'small', shape: 'wide', gap: 2, led: 'rgb', spacing: 'compact' }),
    P('single-knob', 119, 90 - up, { function: 'fx-depth', size: '22', spacing: 'compact' }),
  );
  // two channel strips in the middle: trim, three band EQ, cue and a 45 mm fader, meters between
  for (let c = 0; c < 2; c++) {
    parts.push(P('channel-strip', c === 0 ? 95.5 : 133.5, 146, { width: '38', eq: '3', trim: true, filter: false, cue: true, level: 'fader', travel: '45', meter: '10', faderTech: 'magnetic' }, { channel: c + 1 }));
  }
  // per side: pad modes and 2 x 4 pads, loop buttons, effect lever on the outer edge, big filter knob
  for (const d of [1, 2]) {
    const X = (x, w) => (d === 1 ? x : mir(x, w));
    parts.push(
      P('pads', X(0, 93), 122 - up, { grid: '2x4', padSize: 'custom', padMm: 21, gap: 2, material: 'translucent', led: 'rgb', modes: '4', spacing: 'tight' }, { deck: d }),
      P('button-grid', X(14, 60), 186 - up, { rows: 1, cols: 3, style: 'hard', size: 'small', shape: 'wide', gap: 2, led: 'single', spacing: 'compact' }),
      P('single-switch', X(8, 30), 208 - up * 0.5, { function: 'fx-paddle', style: 'paddle', positions: '3', scale: 150 }),
      P('single-knob', X(48, 38), 242, { function: 'filter', size: 'custom', diameter: 26, knobCap: 'soft-touch' }, { channel: d }),
    );
  }
  parts.push(
    P('master', 229, 280, { layout: 'column', booth: false, phonesMix: true, masterCue: false, meter: false, spacing: 'compact' }),
    P('crossfader', 78, 388, { travel: '45', tech: 'magnetic', cap: 'cross', curve: true, reverse: true, tension: true, cutIn: true }),
  );
  return {
    base: 'mixer',
    body: { width: 267, depth: 452.2, height: 84, corner: 3, ...BLACK },
    look: { ...DARK_LOOK, accent: '#ffffff', padColor: '#3a3a40' },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 1, lineInputs: 2, phonoInputs: 2, mediaSlots: 0, link: false, usbPorts: 2 },
    parts,
  };
}
unit('pioneer-dj-djm-s11', battle267(true));
unit('pioneer-dj-djm-s7', battle267(false));

/* ------------------------------------------------------------------ */
/* Compact two channel club mixer, 230 mm                               */
/* ------------------------------------------------------------------ */
unit('pioneer-dj-djm-450', {
  base: 'mixer',
  body: { width: 230, depth: 320.4, height: 84, corner: 3, ...BLACK },
  look: { ...DARK_LOOK, accent: '#ff9a1f' },
  system: { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 1, lineInputs: 2, phonoInputs: 2, mediaSlots: 0, link: false, usbPorts: 1 },
  parts: [
    // strips at the real 44 mm pitch (centres 74.5 and 118.5), knobs at the closer gap so the 45 mm fader lands at y 0.72
    P('channel-strip', 52.5, 14, { width: '44', knobGap: 'compact', eq: '3', trim: true, filter: true, cue: true, level: 'fader', travel: '45', meter: '10', inputSelect: true, xfAssign: true }, { channel: 1 }),
    P('channel-strip', 96.5, 14, { width: '44', knobGap: 'compact', eq: '3', trim: true, filter: true, cue: true, level: 'fader', travel: '45', meter: '10', inputSelect: true, xfAssign: true }, { channel: 2 }),
    P('crossfader', 62, 292, { travel: '45', tech: 'magnetic', cap: 'cross', curve: false, spacing: 'compact' }),
    C('mic', 26, 78, 27, 78, { mics: '1', eq: true, onButton: true, layout: 'column', ...CMP }),
    btnGrid(26, 166, 2, 2, { color: '#ffffff' }),
    knob(26, 198, 'fx-param', 'PARAMETER'),
    knob(26, 244, 'phones-mix', ''),
    knob(26, 274, 'phones', ''),
    // master level, meter and booth between strip 2 and the effects column
    knob(159, 28, 'master', ''),
    C('master-meter', 159, 92, 17, 69, { segments: '12', orientation: 'vertical', title: false, ...CMP }),
    knob(159, 150, 'booth', ''),
    ...fxColumn(203, { screen: 36, beat: 78, tap: 104, select: 140, time: 186, depth: 226, on: 280 }, { diag: 1.7, screenW: 50, screenD: 36 }),
  ],
  notes: 'Laid out from the library record and the bigger sister model. Channel meters sit beside the fader.',
});

/* ------------------------------------------------------------------ */
/* Two channel battle mixer with touch screen and big pads, 285 mm      */
/* ------------------------------------------------------------------ */
unit('rane-seventy-two-mkii', (() => {
  const W = 285; const parts = []; const mir = (x, w) => W - x - w;
  parts.push(
    P('browse', 126.5, 2, { size: '20', loads: '0', back: false, view: false, cap: 'aluminum' }),
    P('main-display', 84, 44, { size: 'custom', diagonal: 4.3, touch: true, content: 'waveform', bezel: 6 }),
  );
  for (const d of [1, 2]) {
    const X = (x, w) => (d === 1 ? x : mir(x, w));
    parts.push(
      P('single-encoder', X(44, 27), 8, { function: 'loop', size: '20', cap: 'aluminum', spacing: 'compact' }),
      P('single-switch', X(8, 30), 62, { function: 'fx-paddle', style: 'paddle', positions: '3', scale: 150 }),
      P('button-grid', X(50, 22), 62, { rows: 3, cols: 1, style: 'hard', size: 'small', shape: 'wide', gap: 2, led: 'rgb', spacing: 'compact' }),
      P('pads', X(2, 98.5), 206, { grid: '2x4', padSize: 'custom', padMm: 22, gap: 2.5, material: 'translucent', velocity: true, led: 'rgb', modes: '4', spacing: 'tight' }, { deck: d }),
      P('channel-strip', d === 1 ? 104.5 : 142.5, 130, { width: '38', eq: '3', trim: true, filter: true, cue: true, level: 'fader', travel: '45', meter: '10', faderTech: 'magnetic', knobCap: 'soft-touch' }, { channel: d }),
    );
  }
  parts.push(
    P('mic', 8, 290, { mics: '1', eq: false, onButton: true, spacing: 'compact' }),
    P('master', 250, 286, { layout: 'column', booth: true, phonesMix: false, masterCue: false, meter: false, spacing: 'compact' }),
    P('crossfader', 87, 388, { travel: '45', tech: 'magnetic', cap: 'cross', curve: true, reverse: true, tension: true, cutIn: true }),
  );
  return {
    base: 'mixer',
    body: { width: 285, depth: 445, height: 82, corner: 2, ...BLACK, faceMaterial: 'steel' },
    look: { ...DARK_LOOK, accent: '#ffffff', padColor: '#3a3a40' },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 2, lineInputs: 2, phonoInputs: 2, mediaSlots: 0, link: false, usbPorts: 2 },
    parts,
  };
})());

/* ------------------------------------------------------------------ */
/* Direct drive DJ turntables, 453 mm class. Platter, S arm and pitch   */
/* fader touch side by side (reference top view)    */
/* ------------------------------------------------------------------ */
function turntable(o) {
  const T = { spacing: 'tight' };
  const px = o.platterX ?? 8; const py = half((o.depth - 338) / 2);
  const parts = [
    P('platter', px, py, { size: '12in', height: 18, drive: 'direct', buttons: o.buttons ?? 'start-33-45', startShape: o.startShape ?? 'rect', strobe: true, targetLight: true, adaptor: o.adaptor ?? true, mat: 'slipmat', matColor: o.mat ?? '#101012', record: false, color: o.platter, ...T }, { deck: 1 }),
    P('tonearm', px + 338, o.armY ?? 20, { shape: 's', length: '230', counterweight: true, antiSkate: true, heightRing: true, cueLever: true, cartridge: 'headshell', color: o.arm }, { deck: 1 }),
    P('tempo', px + 338 + 66, o.tempoY, { travel: 'long', tech: 'conductive-plastic', detent: o.detent ?? false, rangeButton: o.range ?? false, keylock: false, reset: o.reset ?? false, capColor: o.cap ?? '#1c1c1e', ...T }, { deck: 1 }),
    ...(o.extra ?? []),
  ];
  return {
    base: 'turntable',
    body: { width: o.width, depth: o.depth, height: o.shell, corner: o.corner ?? 8, color: o.color, faceColor: o.face, material: 'aluminum', finish: o.finish ?? 'satin', faceMaterial: 'aluminum', faceFinish: o.faceFinish ?? 'satin', trayColor: o.tray ?? '#111113', feetHeight: 14 },
    look: { accent: o.accent ?? '#ff3b30', capColor: o.cap ?? '#1c1c1e', buttonColor: o.button ?? '#c9ccd0', padColor: '#2a2a2e', legendColor: o.legend ?? '#e8e8e8', legends: true },
    system: { mode: 'controller', audio: '2-out', power: 'internal-psu', masterOut: ['rca'], boothOut: false, headphones: [], micInputs: 0, lineInputs: 0, phonoInputs: 0, mediaSlots: 0, link: false, usbPorts: o.usb ?? 0 },
    parts,
    notes: o.notes,
  };
}
const TT_NOTE = 'Platter centre 0.39 x 0.5, arm pivot 0.84 x 0.3, pitch slot 0.93 x 0.73 as on the reference top view. The hinged dust cover, the pop-up lamp housing and the round power dial are not separate parts.';
unit('technics-sl-1200mk2', turntable({ width: 453, depth: 360, shell: 98, color: '#b4b7bc', face: '#c2c5c9', tray: '#141416', faceFinish: 'brushed', platter: '#c9cbcf', arm: '#d0d2d6', button: '#d4d6da', legend: '#1a1a1c', cap: '#c8cacd', accent: '#ff3b30', detent: true, tempoY: 205, notes: `Silver finish. ${TT_NOTE}` }));
unit('technics-sl-1200mk7', turntable({ width: 453, depth: 353, shell: 100, color: '#18181a', face: '#1d1d20', finish: 'matte', faceFinish: 'matte', platter: '#1c1c1f', arm: '#c9ccd0', button: '#2a2a2e', cap: '#1c1c1e', accent: '#2f7bff', range: true, reset: true, tempoY: 186, notes: `Matte black finish with blue lights. ${TT_NOTE}` }));
unit('pioneer-dj-plx-1000', turntable({ width: 453, depth: 353, shell: 96, color: '#161618', face: '#1b1b1e', finish: 'matte', faceFinish: 'matte', platter: '#c4c6ca', arm: '#c9ccd0', button: '#232326', cap: '#1c1c1e', accent: '#2f7bff', range: true, reset: true, tempoY: 186, startShape: 'round', notes: `Black body, silver platter rim, round start key. ${TT_NOTE}` }));
unit('reloop-rp-8000-mk2', turntable({
  width: 458, depth: 354, shell: 92, color: '#141416', face: '#19191c', finish: 'satin', faceFinish: 'satin', platter: '#1a1a1d', arm: '#2a2a2e', button: '#232326', cap: '#1c1c1e', accent: '#2f7bff',
  platterX: 28, range: true, reset: true, tempoY: 190, adaptor: false,
  extra: [
    // pad strip down the left edge with four mode keys and the browse encoder above it
    P('button-grid', 0, 8, { rows: 2, cols: 2, style: 'hard', size: 'small', shape: 'square', gap: 2, led: 'rgb', spacing: 'tight' }),
    P('single-encoder', 4, 44, { function: 'browse', size: '14', push: true, spacing: 'tight' }),
    P('button-grid', 2, 76, { rows: 8, cols: 1, style: 'pad', size: 'custom', sizeMm: 21, gap: 10, led: 'rgb', spacing: 'tight' }),
  ],
  usb: 1,
  notes: 'Positions from the reference top view: platter centre 0.44 x 0.52, eight pads in a column on the left edge. The pitch display, the torque and brake knobs and the second start key are left out (no room beside the arm footprint).',
}));

/* ------------------------------------------------------------------ */
/* Analogue club mixers with four band EQ, two sends and filter blocks  */
/* either side of the crossfader. No reference picture: laid out from   */
/* the library record and the well known panel order.                   */
/* ------------------------------------------------------------------ */
function analogueClub(o) {
  const { W, D } = o; const parts = []; const mid = W / 2; const pitch = 44;
  const knobTop = o.knobTop; const bankD = 7 * 11 + 6 * o.knobGap + 7;
  for (let c = 0; c < 4; c++) {
    const cx = mid + (c - 1.5) * pitch;
    // gain, HF, MF1, MF2, LF, aux 1, aux 2 in one column, then cue and the 60 mm fader with its meter
    parts.push(C('knob-bank', cx, knobTop + bankD / 2, 18, bankD, { rows: 7, cols: 1, size: 'small', gap: o.knobGap * 2, cap: 'slim', detent: true, color: o.knob, ...CMP }));
    parts.push(P('channel-strip', half(cx - 22), knobTop + bankD + 1, { width: '44', eq: 'none', trim: false, filter: false, cue: true, level: 'fader', travel: '60', meter: '10', faderCap: 'slim', faderTech: 'conductive-plastic' }, { channel: c + 1 }));
  }
  const by = o.bottomY; // top of the bottom strip
  for (const side of [0, 1]) {
    const X = (cx) => (side === 0 ? cx : W - cx);
    parts.push(
      btnGrid(X(38), by + 9, 1, 3, { color: side === 0 ? '#2f7bff' : '#ff3b30' }),
      C('single-knob', X(24), by + 39, 37, 41, { function: 'filter', legend: 'FREQ', size: '30', knobCap: 'fat', knobColor: o.knob, ...CMP }),
      knob(X(58), by + 34, 'custom', 'RES', '15', { knobColor: o.knob }),
    );
  }
  parts.push(C('crossfader', mid, by + 36, 111, 28, { travel: '45', tech: 'conductive-plastic', cap: 'cross', curve: false }));
  if (o.lfo) parts.push(knob(mid - 78, by + 20, 'custom', 'LFO', '15', { knobColor: o.knob }), smallBtn(mid + 78, by + 16, 'TAP', '#2f7bff'));
  // left column: mic and the two return channels (level, three tone knobs each)
  parts.push(
    C('mic', 20, o.knobTop + 44, 27, 78, { mics: '1', eq: true, onButton: true, layout: 'column', knobColor: o.knob, ...CMP }),
    C('knob-bank', 52, o.knobTop + 44, 18, 79, { rows: 4, cols: 1, size: 'small', gap: 7, cap: 'slim', color: o.knob, ...CMP }),
    C('knob-bank', 34, o.knobTop + 140, 40, 79, { rows: 4, cols: 2, size: 'small', gap: 7, cap: 'slim', color: o.knob, title: '', ...CMP }),
  );
  // right column: stereo main meter, master and booth, two headphone systems
  const rx = W - 36;
  parts.push(
    C('single-meter', rx, o.knobTop + 44, 17, 84, { function: 'master', segments: '15', orientation: 'vertical', stereo: true, ...CMP }),
    C('master', rx, o.knobTop + 148, 25, 110, { layout: 'column', booth: true, phonesMix: true, masterCue: true, meter: false, knobColor: o.knob, ...CMP }),
  );
  if (o.phones2) parts.push(C('knob-bank', rx, o.knobTop + 236, 18, 43, { rows: 2, cols: 1, size: 'small', gap: 7, cap: 'slim', color: o.knob, ...CMP }));
  return {
    base: 'mixer',
    body: { width: W, depth: D, height: o.shell, corner: 2, color: o.color, faceColor: o.face, material: 'steel', finish: 'matte', faceMaterial: 'steel', faceFinish: 'matte' },
    look: { accent: o.accent, capColor: o.knob, buttonColor: '#2a2a2e', padColor: '#2a2a2e', legendColor: o.legend ?? '#f0f0f0', legends: true },
    system: { mode: 'controller', audio: o.usb ? '4-in-4-out' : '4-in-4-out', power: 'internal-psu', masterOut: ['xlr'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 1, lineInputs: 4, phonoInputs: 4, mediaSlots: 0, link: false, usbPorts: o.usb ?? 0, ...(o.midi ? { midiPorts: 1 } : {}) },
    parts,
    notes: o.notes,
  };
}
unit('allen-heath-xone-96', analogueClub({ W: 336, D: 410, shell: 86, knobTop: 40, knobGap: 13, bottomY: 344, color: '#1c1d20', face: '#232428', knob: '#1a1a1c', accent: '#2f7bff', phones2: true, usb: 2,
  notes: 'Laid out from the library record (no reference picture). EQ and send knobs are a knob bank above a fader-only channel strip, because a channel strip cannot carry send knobs. Filter blocks are single parts.' }));
unit('allen-heath-xone-92', analogueClub({ W: 320, D: 358, shell: 68, knobTop: 26, knobGap: 9, bottomY: 296, color: '#3a4250', face: '#454e5c', knob: '#1a1a1c', accent: '#2f7bff', lfo: true, midi: true, legend: '#f4f4f4',
  notes: 'Laid out from the library record (no reference picture). Blue grey panel. EQ and send knobs are a knob bank above a fader-only channel strip. Filter blocks and the LFO are single parts.' }));

/* ------------------------------------------------------------------ */
/* Dual layer club media player: 10.1 inch screen, 8.5 inch jog, eight  */
/* pads in a row along the front (library record, no picture)           */
/* ------------------------------------------------------------------ */
unit('denon-dj-sc6000-prime', {
  base: 'player',
  body: { width: 320, depth: 463, height: 72, corner: 5, ...BLACK, rearRise: 34, rearRiseDepth: 0.3348, rearRiseShape: 'wedge' },
  look: { ...DARK_LOOK, accent: '#19e0ff', padColor: '#3a3a40' },
  system: { mode: 'standalone', audio: '4-out', power: 'internal-psu', masterOut: ['rca'], boothOut: false, headphones: [], micInputs: 0, lineInputs: 0, phonoInputs: 0, mediaSlots: 4, link: true, usbPorts: 1 },
  parts: [
    P('deck-display', 36, 2, { size: '10.1in', touch: true, tilt: 16, content: 'waveform' }, { deck: 1 }),
    // row under the screen: navigation keys, auto loop knob, select knob with back and view
    P('button-grid', 4, 164, { rows: 2, cols: 3, style: 'hard', size: 'small', shape: 'wide', gap: 2, led: 'single', spacing: 'compact' }),
    P('search', 70, 166, { strip: 'none', trackButtons: true, searchButtons: false, spacing: 'compact' }, { deck: 1 }),
    P('loop', 196, 162, { variant: 'encoder', halfDouble: false, beatJump: false, spacing: 'compact' }, { deck: 1 }),
    P('browse', 266, 158, { size: '24', loads: '0', back: true, view: true, cap: 'aluminum', spacing: 'tight' }),
    // jog centre (153, 313): 216 mm with a display in the middle and a lit ring
    P('jog', 42, 202, { size: '8.5in', height: 20, top: 'touch-metal', side: 'ribbed', ring: 'halo', ringColor: '#19e0ff', center: 'lcd', spacing: 'tight' }, { deck: 1 }),
    // left column: deck keys, sync, then cue and play
    P('button-grid', 9, 206, { rows: 5, cols: 1, style: 'hard', size: 'small', shape: 'wide', gap: 4, led: 'single', spacing: 'compact' }),
    P('single-button', 7, 292, { function: 'sync', style: 'hard', spacing: 'compact' }, { deck: 1 }),
    P('single-button', 7, 314, { function: 'shift', style: 'hard', spacing: 'compact' }, { deck: 1 }),
    P('transport', 0.5, 340, { style: 'controller-rect', arrangement: 'vertical', sync: false, playColor: '#2bff6a', cueColor: '#ff9a1f', spacing: 'tight' }, { deck: 1 }),
    // right column: range and key lock, 100 mm pitch fader, bend keys
    P('tempo', 274, 214, { travel: 'long', rangeButton: true, keylock: true, reset: false, pitchBend: true }, { deck: 1 }),
    // eight pads in one row along the front edge
    P('pads', 34, 428, { grid: '1x8', padSize: 'custom', padMm: 25, gap: 4, material: 'rubber', led: 'rgb', modes: 'none', spacing: 'tight' }, { deck: 1 }),
  ],
  notes: 'Laid out from the library record (no reference picture). Body depth and width are the record values; shell height is an estimate. Pad mode keys under the jog are left out.',
});

/* ------------------------------------------------------------------ */
/* Club players with a 7 inch screen and the same 206 mm jog            */
/* (library records; proportions follow the 9 inch player's picture)    */
/* ------------------------------------------------------------------ */
function player7(o) {
  const { W, D } = o; const jx = o.jogX; const jy = o.jogY; const jw = o.jogBox;
  const parts = [
    P('button-grid', half(o.screenX + 20), 2, { rows: 1, cols: 5, style: 'hard', size: 'custom', sizeMm: 12, shape: 'wide', gap: 10, led: 'single', spacing: 'compact' }),
    P('deck-display', o.screenX, o.screenY, { size: '7in', touch: true, tilt: 14, content: 'waveform' }, { deck: 1 }),
    P('single-button', 12, 26, { size: 'small', style: 'hard', legend: 'STOP', led: 'single', ledColor: '#ff3b30', spacing: 'compact' }),
    P('single-button', W - 38, o.screenY + 8, { function: 'back', size: 'small', style: 'hard', spacing: 'compact' }),
    P('browse', W - 49, o.screenY + 28, { size: 'custom', sizeMm: 26, loads: '0', back: false, view: false, cap: 'knurled' }),
    P('single-button', W - 38, o.screenY + 76, { size: 'small', style: 'hard', legend: 'TAG', spacing: 'compact' }),
    P('jog', jx, jy, { size: 'custom', diameter: 206, height: 20, top: 'touch-metal', side: 'finger-grooves', ring: 'led-ring', ringColor: o.ring ?? '#ffffff', center: o.jogCenter ?? 'lcd', tensionAdjust: true, color: '#2a2a2d', spacing: o.jogSpacing ?? 'standard' }, { deck: 1 }),
    // left column: loop, direction lever, search keys, cue and play
    P('loop', 5, jy - 6, { variant: 'buttons', halfDouble: true, beatJump: false, color: '#ff9a1f', spacing: 'compact' }, { deck: 1, rot: 90 }),
    P('single-switch', 14, jy + 74, { function: 'custom', legend: 'DIRECTION', style: 'toggle', positions: '3', spacing: 'compact' }),
    P('button-grid', 5, jy + 99, { rows: 2, cols: 2, style: 'hard', size: 'small', shape: 'round', gap: 6, led: 'none', spacing: 'tight' }),
    P('transport', 0.5, D - 90, { style: 'club-round', arrangement: 'vertical', sync: false, scale: o.playScale ?? 100, playColor: '#2bff6a', cueColor: '#ff9a1f', spacing: 'tight' }, { deck: 1 }),
    // right column: speed knob, sync keys, then range, master tempo and the 100 mm slider
    P('single-knob', W - 40, jy - 8, { legend: 'SPEED', size: '15', spacing: 'compact' }),
    P('single-button', W - 43, jy + 22, { function: 'sync', style: 'hard', ledColor: '#ffffff', spacing: 'compact' }, { deck: 1 }),
    P('tempo', W - 44, D - 168, { travel: 'long', tech: 'conductive-plastic', rangeButton: true, keylock: true, reset: false }, { deck: 1 }),
    ...(o.extra ?? []),
  ];
  return {
    base: 'player',
    body: { width: W, depth: D, height: o.shell, corner: 5, ...BLACK, faceMaterial: 'abs', rearRise: 28, rearRiseDepth: o.band ?? 0.36, rearRiseShape: 'wedge' },
    look: { ...DARK_LOOK, accent: o.accent ?? '#f2f2f2' },
    system: { mode: 'standalone', audio: '2-out', power: 'internal-psu', masterOut: ['rca'], boothOut: false, headphones: [], micInputs: 0, lineInputs: 0, phonoInputs: 0, mediaSlots: o.slots ?? 2, link: true, usbPorts: 1 },
    parts,
    notes: o.notes,
  };
}
unit('pioneer-dj-cdj-2000nxs2', player7({ W: 320, D: 414.2, shell: 70, screenX: 62, screenY: 24, jogX: 48, jogY: 190, band: 0.4116, jogBox: 218,
  extra: [
    // four hot cue keys stacked left of the screen, needle search strip under it
    P('hotcues', 12, 52, { count: '4', rows: 'row', size: 'standard', feel: 'hard', colours: 'multi', deleteButton: false, spacing: 'compact' }, { deck: 1, rot: 90 }),
    P('search', 70, 142, { strip: 'long', trackButtons: false, searchButtons: false, spacing: 'compact' }, { deck: 1 }),
  ],
  notes: 'Laid out from the library record (no reference picture of this model). The disc slot in the front face and the media slots are not parts.' }));
unit('pioneer-dj-xdj-1000mk2', player7({ W: 305, D: 382.7, shell: 68, screenX: 54, screenY: 22, jogX: 43, jogY: 164, jogBox: 212, jogSpacing: 'tight', jogCenter: 'none', ring: '#ff3b30', playScale: 90, slots: 1,
  notes: 'Laid out from the library record (no reference picture). Hot cues live on the touch screen, so there is no hot cue part.' }));

/* ------------------------------------------------------------------ */
/* Pad and add-on units                                                 */
/* ------------------------------------------------------------------ */
// Standalone pad sampler, 272 mm square (reference top view)
unit('akai-mpc-one', {
  base: 'addon',
  body: { width: 272, depth: 272, height: 32, corner: 8, color: '#18181a', faceColor: '#1c1c1f', material: 'abs', finish: 'matte', faceMaterial: 'abs', faceFinish: 'matte', tilt: 3 },
  look: { ...DARK_LOOK, accent: '#ff3b30', buttonColor: '#c9cacd', padColor: '#141416' },
  system: { mode: 'standalone', audio: '4-in-4-out', power: 'dc-adapter', masterOut: ['trs'], boothOut: false, headphones: ['3.5'], micInputs: 0, lineInputs: 2, phonoInputs: 0, mediaSlots: 2, link: true, usbPorts: 1, midiPorts: 2 },
  parts: [
    // 7 inch touch screen back left (x 0.02 to 0.67, y 0.07 to 0.48), four knobs in a column on its right
    P('main-display', 6, 17, { size: '7', touch: true, tilt: 0, content: 'waveform', bezel: 8, spacing: 'compact' }),
    C('knob-bank', 203, 74, 27, 117, { rows: 4, cols: 1, size: 'large', gap: 20, cap: 'soft-touch', color: '#111113', ...CMP }),
    smallBtn(246, 62, 'Q', ''),
    C('button-grid', 246, 111, 43, 32, { rows: 2, cols: 2, style: 'hard', size: 'small', shape: 'wide', gap: 10, led: 'single', ...CMP }),
    // 4 x 4 pads front left (26 mm at a 30 mm pitch), a column of five keys on their left
    C('button-grid', 15, 198, 28.5, 123, { rows: 5, cols: 1, style: 'hard', size: 'small', shape: 'wide', gap: 14, led: 'single' }),
    C('button-grid', 93.5, 198.5, 122.5, 122.5, { rows: 4, cols: 4, style: 'pad', size: 'custom', sizeMm: 26, gap: 9, led: 'rgb', velocity: true, ...CMP }),
    // front right: five mode keys, menu and shift, the data dial with minus and plus, two more key rows, transport
    C('button-grid', 214, 144, 107.5, 16, { rows: 1, cols: 5, style: 'hard', size: 'small', shape: 'wide', gap: 10, led: 'single', ...CMP }),
    C('button-grid', 171, 178, 28.5, 45, { rows: 2, cols: 1, style: 'hard', size: 'small', shape: 'wide', gap: 11, led: 'single' }),
    C('single-encoder', 216, 176, 40, 40, { function: 'browse', size: 'custom', diameter: 33, push: true, stepped: true, cap: 'soft-touch', ...CMP }),
    C('button-grid', 257, 178, 29, 45, { rows: 2, cols: 1, style: 'hard', size: 'small', shape: 'wide', gap: 11, led: 'single' }),
    C('button-grid', 216, 208, 43, 16, { rows: 1, cols: 2, style: 'hard', size: 'small', shape: 'wide', gap: 10, led: 'none', ...CMP }),
    C('button-grid', 214, 229, 107.5, 16, { rows: 1, cols: 5, style: 'hard', size: 'small', shape: 'wide', gap: 10, led: 'single', ...CMP }),
    C('button-grid', 214, 253, 107.5, 16, { rows: 1, cols: 5, style: 'rubber', size: 'small', shape: 'wide', gap: 10, led: 'single', color: '#ff3b30', ...CMP }),
  ],
  notes: 'Positions from the reference top view (the picture is the red edition; this file is the black one). Key rows are button grids, so single keys cannot carry their own colours.',
});

// 8 x 8 clip launcher tile, 180 mm square
unit('novation-launchpad-mini-mk3', {
  base: 'addon',
  body: { width: 180, depth: 180, height: 10, corner: 9, color: '#161618', faceColor: '#19191b', material: 'abs', finish: 'matte', faceMaterial: 'abs', faceFinish: 'matte', feetHeight: 2 },
  look: { ...DARK_LOOK, accent: '#19e0ff', padColor: '#d8d8dc' },
  system: { mode: 'controller', audio: 'none', power: 'usb-bus', masterOut: [], boothOut: false, headphones: [], micInputs: 0, lineInputs: 0, phonoInputs: 0, mediaSlots: 0, link: false, usbPorts: 1 },
  parts: [
    // 17 mm pads at a 19.5 mm pitch: top row of eight function pads, 8 x 8 grid, right column of eight scene pads
    P('button-grid', 2, 2, { rows: 1, cols: 8, style: 'pad', size: 'custom', sizeMm: 17, gap: 2.5, led: 'rgb', spacing: 'tight' }),
    P('button-grid', 2, 22, { rows: 8, cols: 8, style: 'pad', size: 'custom', sizeMm: 17, gap: 2.5, led: 'rgb', spacing: 'tight' }),
    P('button-grid', 160, 22, { rows: 8, cols: 1, style: 'pad', size: 'custom', sizeMm: 17, gap: 2.5, led: 'rgb', spacing: 'tight' }),
  ],
  notes: 'From the library record and the square clip launcher reference (reference top view). The 9 x 9 arrangement is three button grids because one grid has at most 8 rows.',
});

// Clip launch controller, 424 x 254 mm: eight strips, 5 x 8 clip grid over short faders
unit('akai-apc40-mkii', (() => {
  const parts = []; const T = { spacing: 'tight' };
  parts.push(C('encoder-bank', 153, 24, 272.5, 31, { rows: 1, cols: 8, size: 'custom', knobMm: 19, gap: 15.5, push: false, stepped: false, cap: 'soft-touch', ledRing: true }));
  // per track (34.5 mm pitch): five 18 x 12 mm clip keys, then stop, select, activator and arm keys
  for (let c = 0; c < 8; c++) {
    const cx = 32.5 + c * 34.5;
    parts.push(
      C('button-grid', cx, 83, 21, 77, { rows: 5, cols: 1, style: 'rubber', size: 'custom', sizeMm: 12, shape: 'wide', gap: 11.5, led: 'rgb', ...T }),
      C('button-grid', cx, 150, 14, 56, { rows: 4, cols: 1, style: 'hard', size: 'small', shape: 'square', gap: 10, led: 'single', ...T }),
    );
  }
  parts.push(
    C('button-grid', 300, 83, 21, 77, { rows: 5, cols: 1, style: 'rubber', size: 'custom', sizeMm: 12, shape: 'wide', gap: 11.5, led: 'rgb', color: '#2bff6a', ...T }),
    P('fader-bank', 18, 178, { count: 8, travel: '45', pitch: 34.5, orientation: 'vertical', cap: 'slim', tech: 'carbon', scale: true }),
    P('single-fader', 297, 178, { function: 'master', travel: '45', cap: 'slim', tech: 'carbon', spacing: 'compact' }),
    // right block: mode and transport keys, tempo and cue level, 2 x 4 device knobs, device and bank keys, crossfader
    btnGrid(352, 16, 1, 3), btnGrid(352, 38, 1, 3, { color: '#2bff6a' }),
    C('single-encoder', 402, 20, 27, 27, { function: 'custom', legend: 'TEMPO', size: '14', ...CMP }),
    knob(402, 54, 'phones', ''),
    C('encoder-bank', 371, 105, 101, 51, { rows: 2, cols: 4, size: 'custom', knobMm: 19, gap: 6, push: false, stepped: false, ledRing: true, ...CMP }),
    C('button-grid', 371, 152, 76, 29, { rows: 2, cols: 4, style: 'hard', size: 'small', shape: 'wide', gap: 2, led: 'single', ...CMP }),
    C('button-grid', 371, 186, 57.5, 29, { rows: 2, cols: 3, style: 'hard', size: 'small', shape: 'wide', gap: 2, led: 'single', ...CMP }),
    C('crossfader', 371, 232, 69, 26, { travel: '45', tech: 'carbon', cap: 'slim', curve: false, ...CMP }),
  );
  return {
    base: 'addon',
    body: { width: 424, depth: 254, height: 28, corner: 6, color: '#17171a', faceColor: '#1b1b1e', material: 'abs', finish: 'matte', faceMaterial: 'abs', faceFinish: 'matte', sideCheeks: 'color', cheekColor: '#5b5e64' },
    look: { ...DARK_LOOK, accent: '#ff9a1f', padColor: '#d8d8dc' },
    system: { mode: 'controller', audio: 'none', power: 'usb-bus', masterOut: [], boothOut: false, headphones: [], micInputs: 0, lineInputs: 0, phonoInputs: 0, mediaSlots: 0, link: false, usbPorts: 1 },
    parts,
    notes: 'Laid out from the library record (no reference picture). Clip keys are 18 x 12 mm (real 27 x 12): a grid has one gap for both directions, so every track column is its own grid.',
  };
})());

// Sub controller with two 4 x 4 pad blocks, 333 x 156 mm
unit('pioneer-dj-ddj-xp2', (() => {
  const W = 333; const parts = [];
  for (const d of [1, 2]) {
    const cx = d === 1 ? 66.5 : W - 66.5;
    parts.push(
      C('single-strip', cx, 20, 115, 18, { function: 'fx', length: 'custom', lengthMm: 110, width: 9, orientation: 'horizontal', leds: true, ...CMP }),
      C('pads', cx, 95, 96.5, 108.5, { grid: '4x4', padSize: 'custom', padMm: 21.5, gap: 2.5, material: 'rubber', led: 'rgb', modes: '4', spacing: 'tight' }, { deck: d }),
    );
  }
  parts.push(
    C('browse', 166.5, 24, 77, 44, { size: '20', loads: '2', back: true, view: false, cap: 'soft-touch', spacing: 'tight' }),
    C('button-grid', 166.5, 99, 80, 86, { rows: 6, cols: 4, style: 'hard', size: 'small', shape: 'wide', gap: 3, led: 'single', ...CMP }),
  );
  return {
    base: 'addon',
    body: { width: 333, depth: 156.2, height: 34, corner: 5, color: '#17171a', faceColor: '#1b1b1e', material: 'abs', finish: 'matte', faceMaterial: 'abs', faceFinish: 'matte' },
    look: { ...DARK_LOOK, accent: '#ffffff', padColor: '#3a3a40' },
    system: { mode: 'controller', audio: 'none', power: 'usb-bus', masterOut: [], boothOut: false, headphones: [], micInputs: 0, lineInputs: 0, phonoInputs: 0, mediaSlots: 0, link: false, usbPorts: 1 },
    parts,
    notes: 'Laid out from the library record (no reference picture). Real pads are 27 x 22 mm; ours are square 21.5 mm so four rows fit the 156 mm depth.',
  };
})());

// Remix effects box, 334 x 157 mm
unit('pioneer-rmx-1000', {
  base: 'addon',
  body: { width: 334, depth: 157, height: 30, corner: 6, color: '#161618', faceColor: '#1b1b1e', material: 'abs', finish: 'matte', faceMaterial: 'aluminum', faceFinish: 'brushed', tilt: 4 },
  look: { ...DARK_LOOK, accent: '#ff9a1f' },
  system: { mode: 'controller', audio: '4-in-4-out', power: 'dc-adapter', masterOut: ['rca', 'trs'], boothOut: false, headphones: [], micInputs: 0, lineInputs: 2, phonoInputs: 0, mediaSlots: 1, link: false, usbPorts: 1 },
  parts: [
    C('knob-bank', 27, 22, 40, 22, { rows: 1, cols: 2, size: 'small', gap: 7, ...CMP }),
    btnGrid(100, 18, 2, 5, { color: '#ff9a1f' }),
    C('single-knob', 100, 68, 57, 61, { function: 'fx-param', legend: 'SCENE FX', size: 'custom', diameter: 50, knobCap: 'fat', ledRing: true, ...CMP }),
    C('single-screen', 177, 22, 48, 36, { function: 'fx', size: 'custom', diagonal: 1.6, bezel: 3, ...CMP }),
    C('knob-bank', 258, 62, 131, 43, { rows: 1, cols: 3, size: 'custom', knobMm: 32, gap: 28, cap: 'fat', detent: true, title: 'ISOLATE FX', ...CMP }),
    slide(306, 18, 'TYPE', '3'),
    P('single-switch', 18, 96, { function: 'fx-paddle', legend: 'RELEASE', style: 'paddle', positions: '3', scale: 120 }),
    btnGrid(180, 106, 1, 4, { color: '#ff3b30' }),
    C('single-strip', 180, 134, 115, 21, { function: 'fx', length: 'custom', lengthMm: 110, width: 16, orientation: 'horizontal', leds: true, ...CMP }),
  ],
  notes: 'Laid out from the library record (no reference picture). The ten scene keys sit in two rows above the big knob (an arc on the real unit).',
});

/* ------------------------------------------------------------------ */
/* Four channel valve rotary mixer, 350 x 282 mm (library record)       */
/* ------------------------------------------------------------------ */
unit('mastersounds-radius-4v', (() => {
  const parts = [];
  [66.5, 115.5, 164.5, 213.5].forEach((cx, c) => parts.push(P('channel-strip', cx - 22, 4, { width: '44', eq: '3', trim: true, filter: false, cue: true, level: 'rotary', meter: '10', inputSelect: true, xfAssign: true, knobCap: 'pointer' }, { channel: c + 1 })));
  parts.push(
    C('crossfader', 140, 268, 69, 22, { travel: '45', tech: 'conductive-plastic', cap: 'slim', curve: false, ...CMP }),
    // master section: two meters, three band isolator, output knobs
    C('single-meter', 265, 40, 55, 14, { function: 'master', segments: '10', orientation: 'horizontal', stereo: true, ...CMP }),
    C('knob-bank', 290, 122, 91, 37, { rows: 1, cols: 3, size: 'custom', knobMm: 22, gap: 18, cap: 'pointer', detent: true, title: 'ISOLATOR', ...CMP }),
    C('master', 290, 190, 100, 36, { layout: 'row', booth: true, phonesMix: true, masterCue: false, meter: false, knobCap: 'pointer', ...CMP }),
    knob(290, 240, 'xfader-curve', '', '15', { knobCap: 'pointer' }),
  );
  return {
    base: 'mixer',
    body: { width: 350, depth: 282, height: 58, corner: 2, color: '#151517', faceColor: '#1a1a1c', material: 'steel', finish: 'matte', faceMaterial: 'aluminum', faceFinish: 'anodized' },
    look: { accent: '#ff3b30', capColor: '#111113', buttonColor: '#26262a', padColor: '#2a2a2e', legendColor: '#f0f0f0', legends: true },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'dc-adapter', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35'], micInputs: 0, lineInputs: 4, phonoInputs: 2, mediaSlots: 0, link: false, usbPorts: 0 },
    parts,
    notes: 'Laid out from the library record (no reference picture). Valve windows, needle VU meters and per channel aux knobs cannot be expressed: an LED meter stands in for the two needle meters.',
  };
})());

/* ------------------------------------------------------------------ */
/* Four channel club mixer with a filter knob per channel and an effects */
/* column with a small screen, 320 mm wide (library record; the depth is */
/* not in the record, 437 mm is from memory)                             */
/* ------------------------------------------------------------------ */
unit('denon-dj-x1850-prime', (() => {
  const parts = [];
  [48.5, 91.5, 134.5, 177.5].forEach((x, c) => parts.push(P('channel-strip', x, 30, { width: '38', eq: '3', trim: true, filter: true, filterRing: true, cue: true, level: 'fader', travel: '60', meter: '15', inputSelect: true, xfAssign: false, knobCap: 'pointer', spacing: 'roomy' }, { channel: c + 1 })));
  parts.push(
    P('crossfader', 78.5, 398, { travel: '45', tech: 'conductive-plastic', cap: 'cross', curve: false, tension: false }),
    C('mic', 24, 96, 27, 98, { mics: '2', eq: true, onButton: true, layout: 'column', knobCap: 'pointer', ...CMP }),
    smallBtn(24, 266, 'SPLIT', ''),
    knob(24, 296, 'phones-mix', '', '15', { knobCap: 'pointer' }),
    knob(24, 328, 'phones', '', '15', { knobCap: 'pointer' }),
    // right block: master and booth with booth tone at the top, meter, then the effects column
    knob(262, 38, 'master', '', '15', { knobCap: 'pointer' }), knob(298, 38, 'booth', '', '15', { knobCap: 'pointer' }),
    knob(262, 72, 'custom', 'HI', '15', { knobCap: 'pointer' }), knob(298, 72, 'custom', 'LOW', '15', { knobCap: 'pointer' }),
    C('master-meter', 236, 150, 17, 84, { segments: '15', orientation: 'vertical', title: false, ...CMP }),
    ...fxColumn(284, { screen: 120, pad: 162, beat: 190, select: 222, time: 262, depth: 302, on: 356 }, { diag: 2, screenW: 55, screenD: 40, padLen: 46, onColor: '#ffffff' }),
  );
  return {
    base: 'mixer',
    body: { width: 320, depth: 437, height: 84, corner: 3, ...BLACK },
    look: { ...DARK_LOOK, accent: '#2bff6a' },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 2, lineInputs: 4, phonoInputs: 4, mediaSlots: 0, link: true, usbPorts: 2, midiPorts: 1 },
    parts,
    notes: 'Laid out from the library record (no reference picture). Depth 437 mm is from memory: the record has none. The second big knob per channel (sweep effect) cannot sit inside a channel strip and is left out.',
  };
})());

/* ------------------------------------------------------------------ */
const want = process.argv.slice(2);
for (const [id, def] of Object.entries(UNITS)) {
  if (want.length && !want.includes(id)) continue;
  writeFileSync(resolve(OUT, `${id}.json`), `${JSON.stringify({ id, ...def }, null, 1)}\n`);
  console.log('wrote', id, def.parts.length, 'parts');
}
