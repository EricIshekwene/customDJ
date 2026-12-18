// Builds tools/library/flagships/controllers/rane-performer.json from the measured layout
// (session/ref-photos/rane-performer/LAYOUT.md). Every part is placed by ANCHOR: "this primitive's centre sits at
// (x, y) mm" (measured off the photo); the engine tells us where that primitive lies inside the part's footprint.
// Usage: node tools/compare/gen-performer.cjs        (dev server on :5190)
const fs = require('fs');
const path = require('path');
const { open, probe } = require('./engine.cjs');

const W = 783.3, D = 376, DECK2 = 507.5;
// Since round 8 the library checker (app/src/core/library/flagship.ts layoutProblems) tests real control footprints
// (the engine's controlsCollide), so the stop-time knob, the shift key and the fader pills sit on their measured spots
// inside the platter's and the fader bank's rectangles. `--moved` writes the old rectangle-safe positions instead.
const TRUE_POS = !process.argv.includes('--moved');
const PADDLE_GAP = 76;
/** mixer knob caps: the real 15 mm now that the checker tests control footprints, not part rectangles */
const KNOB = 15;
/** the second (shift) legends are printed in orange */
const ORANGE = '#ff9a3c';
const WHITE = '#eef2ff', BLUE = '#5f9bff', BRIGHT = '#1f8fff', GREEN = '#3fe08a', PINK = '#f3dde0';
const key = (w, h, extra = {}) => { const { ledColor, ...rest } = extra; return { size: 'custom', w, h, style: 'backlit', shape: 'rect', led: 'single', glow: ledColor || WHITE, spacing: 'tight', ...rest }; };
/** a block of backlit keys of an exact size at STANDARD spacing (gaps as given, 6 mm of footprint around) */
const grid = (rows, cols, kw, kh, gapX, gapY, extra = {}) => ({ rows, cols, style: 'backlit', size: 'custom', sizeMm: Math.max(6, Math.round(kh)), shape: 'square', keyW: kw, keyH: kh, gap: gapX, rowGap: gapY, led: 'single', color: WHITE, spacing: 'standard', ...extra });
/** the same at COMPACT spacing (2.5 mm of footprint around): compact halves every gap, so the params carry twice the real gap */
const cgrid = (rows, cols, kw, kh, gapX, gapY, extra = {}) => grid(rows, cols, kw, kh, Math.min(20, gapX * 2), Math.min(30, gapY * 2), { spacing: 'compact', ...extra });

/** one deck, in deck-1 coordinates: [type, params, anchor primitive id, cx, cy, note, extra fields] */
const deck = (n) => [
  ['button-grid', grid(1, 2, 12, 12, 11.5, 0, { legends: 'custom', legendText: ' , ', legendText2: 'BEAT JUMP, ', legend2Color: ORANGE }), 'btn-1', 28.8, 19.8, 'D1 beat jump keys'],
  ['single-encoder', { function: 'beatjump', size: '14', spacing: 'tight' }, 'encoder', 77, 18, 'D2 small knob'],
  ['button-grid', grid(1, 2, 12, 12, 12, 0, { keyColors: `${BLUE},${PINK}`, legends: 'custom', legendText: 'SLIP,CENSOR', legendText2: 'VINYL,REVERSE', legend2Color: ORANGE }), 'btn-1', 168.9, 20, 'D4 slip (blue) and censor'],
  ['single-button', key(13, 6.5, { function: 'back', legend2: 'LOAD PREP', legend2Color: ORANGE }), 'button', 222.3, 22.2, 'D5 back'],
  ['single-encoder', { function: 'browse', size: 'custom', diameter: 17, cap: 'knurled', spacing: 'tight' }, 'encoder', 249, 16.5, 'D6 scroll / load'],
  ['single-knob', { function: 'custom', legend: 'STOP TIME', size: 'custom', diameter: 12, spacing: 'tight' }, 'knob', ...(TRUE_POS ? [21.5, 52.5] : [8.5, 26]), TRUE_POS ? 'D7 stop time' : 'D7 stop time: MOVED 29 mm up-left out of the platter square (real centre 21.5, 52.5)'],
  ['jog', { size: 'custom', diameter: 216, height: 20, motorized: true, rim: 'strobe', side: 'smooth', ring: 'none', display: 'screen-round', displaySize: 42, displayContent: 'bpm', displayColor: 'deck', platterColor: '#0c0c0e', slipmat: 'black', color: '#c9cbd0', spacing: 'tight' }, 'jog', 122, 145.5, 'D8 platter', { deck: n }],
  ['single-button', key(17, 17, { legend: 'DECK', ledColor: BRIGHT }), 'button', 248.6, 49.5, 'D9 deck key (bright blue)'],
  ['button-grid', grid(2, 1, 13, 13, 3, 10.5, { color: GREEN }), 'btn-1', 248.1, 73.5, 'D9 two green keys (one 2 x 1 block: a build holds 80 parts at most)'],
  ['tempo', { travel: 'long', rangeButton: true, keylock: false, pitchBend: false, capColor: '#c8c9ce', spacing: 'tight' }, 'tempo', 248.5, 200, 'D10 pitch fader + range key', { deck: n }],
  ['single-button', key(12.5, 12, { function: 'shift' }), 'button', 28, TRUE_POS ? 248 : 264.5, TRUE_POS ? 'D11 shift' : 'D11 shift: MOVED 16.5 mm toward the DJ out of the platter square (real centre 28, 248)'],
  ['transport', { style: 'square-stack', sync: true, shift: false, keyGap: 21, bigKeyGap: 28.5, playColor: '#2bff6a', cueColor: '#f2f2f2', keyLight: 'edge', spacing: 'compact' }, 'play', 28.5, 342.5, 'D12-14 SYNC, CUE, START/STOP (compact: the gap params are twice the real gaps)', { deck: n }],
  ['pads', { grid: '2x4', padShape: 'wide-4-3', padSize: 'custom', padMm: 21, gap: 5, rowGap: 5, material: 'translucent', led: 'rainbow', modes: 'none', modeRow: '4', modeRowHeight: 10, modeRowGap: 27, displayStrip: true, stripText: 'CUE 1  CUE 2  CUE 3  CUE 4', modeStyle: 'backlit', modeColor: WHITE, spacing: 'standard' }, 'pad-1', 71.4, 323.1, 'D15 + D16 + D17 mode keys, display strip, pads 28 x 21', { deck: n }],
  ['button-grid', cgrid(1, 4, 12.5, 6.5, 7.25, 0), 'btn-1', 199.5, 280.2, 'D18 + D19 four small keys'],
  ['button-grid', cgrid(1, 2, 12.5, 6.5, 6.2, 0, { color: BLUE }), 'btn-1', 239.7, 305.4, 'D20 key adjust (blue)'],
  ['single-button', key(30.5, 9, { function: 'loop', ledColor: PINK }), 'button', 208.6, 325.5, 'D21 loop'],
  ['button-grid', cgrid(1, 2, 12.5, 6.5, 6.3, 0, { color: PINK, legends: 'custom', legendText: '1/2,X2', legendText2: 'IN,OUT', legend2Color: ORANGE }), 'btn-1', 199.5, 348.3, 'D22 loop halve / double'],
  ['button-grid', cgrid(2, 1, 31, 9.5, 6, 13, { color: BLUE, legends: 'custom', legendText: 'ACAPELLA,INSTR' }), 'btn-1', 248.5, 325.7, 'D23 two stem keys (blue)'],
];

const knobRow = (y, color, note) => ['knob-bank', { rows: 1, cols: 4, size: 'custom', knobMm: 11, gap: 25, cap: 'soft-touch', color, spacing: 'standard' }, 'knob-1', 338, y, note];
const mixer = [
  ['mic', { mics: '1', eq: true, onButton: true, layout: 'column', knobColor: '#f2f2f2', spacing: 'standard' }, 'level-1', 302, 39.5, 'M1 + M2 mic key and three knobs'],
  ['single-knob', { function: 'custom', legend: 'ECHO', size: 'custom', diameter: 13, knobColor: BLUE, spacing: 'tight' }, 'knob', 302.6, 118.6, 'M3 mic echo (blue cap)'],
  ['single-switch', { function: 'custom', legend: '', style: 'toggle', positions: '2', scale: 80, spacing: 'tight' }, 'switch', 286.6, 121, 'M4 mic toggle'],
  ['single-switch', { function: 'custom', legend: '', style: 'toggle', positions: '2', scale: 80, spacing: 'tight' }, 'switch', 324.5, 19, 'M5 toggle'],
  ['single-switch', { function: 'input', legend: '', style: 'rotary', positions: '4', scale: 80, spacing: 'tight' }, 'switch', 355.3, 18, 'M6 source selector left'],
  ['single-switch', { function: 'input', legend: '', style: 'rotary', positions: '4', scale: 80, spacing: 'tight' }, 'switch', 428, 18, 'M6 source selector right'],
  ['knob-bank', { rows: 4, cols: 4, role: 'eq', firstChannel: 1, eqRows: 'trim,high,mid,low', size: 'custom', knobMm: KNOB, gap: 36 - KNOB, rowGap: 26 - KNOB, cap: 'soft-touch', tickRing: true, color: '#f2f2f2', rowColors: '#8a8a90,#f2f2f2,#f2f2f2,#f2f2f2', pointer: '#1a1a1c', spacing: 'standard' }, 'knob-1', 338, 40, 'M7 the 4 x 4 knob grid: level, high, mid, low for four channels (one bank; the meters stand between its columns)'],
  ['single-meter', { function: 'channel', legend: '', segments: '10', pitch: 4.5, stereo: false, ledColor: 'white', spacing: 'tight' }, 'meter', 353, 76.5, 'M8 channel 1 level meter', { channel: 1 }],
  ['single-meter', { function: 'channel', legend: '', segments: '10', pitch: 4.5, stereo: false, ledColor: 'white', spacing: 'tight' }, 'meter', 389, 76.5, 'M8 channel 2 level meter', { channel: 2 }],
  ['single-meter', { function: 'channel', legend: '', segments: '10', pitch: 4.5, stereo: false, ledColor: 'white', spacing: 'tight' }, 'meter', 424.7, 76.5, 'M8 channel 3 level meter', { channel: 3 }],
  ['single-meter', { function: 'channel', legend: '', segments: '10', pitch: 4.5, stereo: false, ledColor: 'white', spacing: 'tight' }, 'meter', 460.3, 76.5, 'M8 channel 4 level meter', { channel: 4 }],
  ['master-meter', { segments: '10', pitch: 4.5, title: false, ledColor: 'white', spacing: 'tight' }, 'meter', 481.2, 77.5, 'M9 master meter'],
  ['single-button', key(12, 6, {}), 'button', 481.5, 17.5, 'M10 key'],
  ['single-knob', { function: 'master', legend: 'MAIN', size: '15', tickRing: true, knobColor: '#8a8a90', spacing: 'tight' }, 'knob', 483.4, 39.3, 'M11 main'],
  ['knob-bank', { rows: 2, cols: 1, size: 'custom', knobMm: 15, gap: 10, rowGap: 5.2, cap: 'soft-touch', tickRing: true, color: '#8a8a90', legends: 'custom', legendText: 'BOOTH,SAMPLER', spacing: 'standard' }, 'knob-1', 483.4, 112.3, 'M12 + M13 booth and sampler level'],
  ['single-button', key(12, 6, {}), 'button', 481.8, 161.3, 'M14 key'],
  ['button-grid', cgrid(2, 2, 12.5, 6.5, 6.3, 7.7, { color: BLUE }), 'btn-1', 293.2, 144.4, 'M15 channel effect keys'],
  ['encoder-bank', { rows: 1, cols: 4, role: 'filter', firstChannel: 1, size: 'custom', knobMm: 14, gap: 22, ring: 'blue', spacing: 'standard' }, 'enc-1', 338, 151.6, 'M16 four blue-lit encoders'],
  ['single-encoder', { function: 'fx-select', size: '14', spacing: 'tight' }, 'encoder', 302.6, 182.6, 'M17 effect select'],
  ['button-grid', cgrid(1, 3, 12.5, 6.5, 6.3, 0, { color: BLUE }), 'btn-1', 323.1, 177.3, 'M18 effect keys left'],
  ['button-grid', cgrid(1, 3, 12.5, 6.5, 6.3, 0, { color: BLUE }), 'btn-1', 424.7, 177.3, 'M18 effect keys right'],
  ['text-display', { lines: '2', width: 'custom', widthMm: 40, shows: 'info', text: 'ECHO 1/2', glow: 'white', spacing: 'tight' }, 'screen', 393.2, 180, 'M19 effect display'],
  ['single-switch', { function: 'fx-select', legend: '', style: 'joystick', positions: '4', scale: 80, spacing: 'tight' }, 'switch', 482.1, 182.6, 'M20 joystick'],
  ['button-grid', cgrid(2, 1, 12.5, 6.5, 6, 8, { keyColors: `${WHITE},${BLUE}` }), 'btn-1', 302.9, 203.5, 'M21 effect assign 1 / 3'],
  ['button-grid', cgrid(2, 1, 12.5, 6.5, 6, 8, { keyColors: `${WHITE},${BLUE}` }), 'btn-1', 481.7, 203.5, 'M21 effect assign 2 / 4'],
  ['fx-paddles', { count: '2', size: 'large', gap: PADDLE_GAP, display: false, depth: false, legend: 'FX', look: 'flat', spacing: 'standard' }, 'paddle-1', 345.3, 209.2, 'M22 the two effect paddles (one part; the keys and the depth encoder sit between them)'],
  ['button-grid', cgrid(1, 2, 12.5, 6.3, 10, 0, { keyColors: `${BLUE},${WHITE}` }), 'btn-1', 380.9, 200.2, 'M23 two keys between the paddles'],
  ['single-encoder', { function: 'fx-beats', legend: 'DEPTH', size: '14', ring: 'blue', spacing: 'tight' }, 'encoder', 392.3, 219.5, 'M24 depth encoder (blue lit)'],
  ['fader-bank', { count: 4, role: 'channel-faders', firstChannel: 1, travel: '45', pitch: 46.5, cap: 'line', tech: 'magnetic', scale: true, buttons: 'above', buttonGap: 8, legends: 'numbers', scaleNumbers: true, spacing: 'standard' }, 'fader-1', 322.5, 291.5, 'L1 + L2 cue keys and four channel faders'],
  // L3: the two lit blue pills under the fader pairs lie inside the fader bank's rectangle, so they only go in with --true
  ...(TRUE_POS ? [['single-button', key(22, 6, { shape: 'pill', ledColor: BRIGHT }), 'button', 346, 327, 'L3 lit blue pill under faders 1-2'], ['single-button', key(22, 6, { shape: 'pill', ledColor: BRIGHT }), 'button', 440, 327, 'L3 lit blue pill under faders 3-4']] : []),
  ['crossfader', { travel: '45', cap: 'slim', tech: 'magnetic', curve: false, capColor: '#c8c9ce', spacing: 'tight' }, 'xfader', 391.6, 354.2, 'L4 crossfader'],
];

/** the front wall (face: 'front'): x from the body's left edge, y down from the wall's top edge (LAYOUT.md, "Front lip") */
const fknob = (fn, legend, d = 12) => ({ function: fn, legend, size: 'custom', diameter: d, knobCap: 'soft-touch', knobColor: '#2a2a2e', spacing: 'tight' });
const ftoggle = (fn, legend, positions = '3') => ({ function: fn, legend, style: 'toggle', positions, scale: 60, spacing: 'tight' });
const FRONT = { face: 'front' };
const front = [
  ['single-knob', fknob('mic', 'LEVEL'), 'knob', 70, 24, 'F1 mic 2 level', FRONT],
  ['single-knob', fknob('custom', 'TONE'), 'knob', 99, 24, 'F1 mic 2 tone', FRONT],
  ['single-knob', fknob('custom', 'ECHO'), 'knob', 129, 24, 'F1 mic 2 echo', FRONT],
  ['single-switch', ftoggle('xfader-assign', 'CH 3'), 'switch', 300, 42, 'F2 crossfader assign', FRONT],
  ['single-switch', ftoggle('xfader-assign', 'CH 1'), 'switch', 347, 42, 'F2 crossfader assign', FRONT],
  ['single-knob', fknob('custom', 'TENSION', 14), 'knob', 389.5, 12, 'F3 crossfader tension', FRONT],
  ['single-knob', fknob('xfader-curve', 'CONTOUR'), 'knob', 389.5, 36, 'F3 crossfader contour', FRONT],
  ['single-switch', ftoggle('xfader-assign', 'CH 2'), 'switch', 432, 42, 'F2 crossfader assign', FRONT],
  ['single-switch', ftoggle('xfader-assign', 'CH 4'), 'switch', 477, 42, 'F2 crossfader assign', FRONT],
  ['single-knob', fknob('phones-mix', 'MIX'), 'knob', 630, 24, 'F4 headphone mix', FRONT],
  ['single-knob', fknob('phones', 'LEVEL'), 'knob', 661, 24, 'F4 headphone level', FRONT],
  ['single-switch', ftoggle('custom', 'SPLIT', '2'), 'switch', 688, 24, 'F4 split cue', FRONT],
];

const body = {
  width: W, depth: D, height: 67, corner: 2, material: 'steel', finish: 'matte', color: '#121214', faceColor: '#1a1a1c',
  faceMaterial: 'aluminum', faceFinish: 'matte', sideCheeks: 'none', tilt: 0,
  endCaps: 'rails', feet: 'round', feetHeight: 22,
  // round 11 likeness: anthracite ribbed front on the deck panels, framed mic and headphone plates, end caps as feet
  frontRibs: true, frontPlates: true, capFeet: true,
  sections: [
    { id: 'deck-l', x: 0, y: 0, w: 278.5, h: D },
    // the mixer's nose: 7 mm proud of the front wall, chamfered corners (NOTES-performer.md; ChassisSection.frontExtend)
    { id: 'mixer', x: 278.5, y: 0, w: 226.5, h: D, frontExtend: 7 },
    { id: 'deck-r', x: 505, y: 0, w: Math.round((W - 505) * 100) / 100, h: D },
    { id: 'faders', x: 278.5, y: 232, w: 226.5, h: D - 232, drop: 2, color: '#1f1f22', finish: 'matte' },
  ],
};
const look = { accent: BLUE, capColor: '#161618', buttonColor: '#222225', padColor: '#3a3a3e', legendColor: '#e6e6ea', legends: true, glow: 0.85 };
const system = { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 2, lineInputs: 2, phonoInputs: 2, mediaSlots: 0, link: false, usbPorts: 2, software: ['Laptop DJ software (MIDI)', 'Stems-capable software'] };

(async () => {
  const rows = [];
  for (const n of [1, 2]) for (const r of deck(n)) rows.push({ r, dx: n === 2 ? DECK2 : 0 });
  for (const r of mixer) rows.push({ r, dx: 0 });
  for (const r of front) rows.push({ r, dx: 0 });
  const { browser, page } = await open();
  const probes = await probe(page, rows.map(({ r }) => ({ type: r[0], params: r[1], ...(r[6] || {}) })));
  await browser.close();
  const half = (v) => Math.round(v * 2) / 2;
  const parts = [];
  rows.forEach(({ r, dx }, i) => {
    const [type, params, anchor, cx, cy, note, extra] = r;
    const pr = probes[i];
    if (pr.problems.length) console.log(`! ${type} (${note}): ${pr.problems.join(' | ')}`);
    if (!pr.bounds) { console.log(`! ${type} (${note}) did not resolve, skipped`); return; }
    const a = pr.prims.find((p) => p.id === anchor);
    if (!a) { console.log(`! ${type} (${note}): no primitive "${anchor}" (has ${pr.prims.map((p) => p.id).join(', ')})`); return; }
    parts.push({ type, ...(extra || {}), params, x: half(cx + dx - a.x), y: half(cy - a.y), note });
  });
  const file = {
    id: 'rane-performer', base: 'controller', body, look, system, parts,
    notes: 'Measured off a straight top photo (see session/ref-photos/rane-performer/LAYOUT.md). Faceplate 783 x 376 mm: the published 402 mm depth includes rear sockets, the mixer nose and the front knobs. Same-way decks: deck 2 = deck 1 + 507.5 mm. Written by tools/compare/gen-performer.cjs; edit the table there, not this file.',
  };
  const out = path.resolve(__dirname, '../library/flagships/controllers/rane-performer.json');
  fs.writeFileSync(out, JSON.stringify(file, null, 1) + '\n');
  console.log(`${parts.length} parts written to ${out}`);
})();
