import type { ButtonPrim, Capability, ModuleDef, PadPrim, Primitive } from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, text, toggle } from '../helpers';
import { GAP, btn, clamp, finish, oneOf } from './shared';

/** rows, columns */
const GRIDS: Record<string, [number, number]> = {
  '2x4': [2, 4], '1x8': [1, 8], '4x4': [4, 4], '2x2': [2, 2], '1x4': [1, 4],
  '2x8': [2, 8], '4x8': [4, 8], '8x8': [8, 8], '1x2': [1, 2], '1x5': [1, 5], '1x6': [1, 6], '2x3': [2, 3], '2x5': [2, 5], '3x3': [3, 3],
};
/** any "rows x columns" up to 8 x 16 is understood (library layouts), even when it is not in the menu */
function gridOf(v: string): [number, number] {
  if (GRIDS[v]) return GRIDS[v];
  const m = /^(\d{1,2})x(\d{1,2})$/.exec(v);
  if (!m) return GRIDS['2x4'];
  return [Math.min(8, Math.max(1, Number(m[1]))), Math.min(16, Math.max(1, Number(m[2])))];
}
const SIZES: Record<string, number> = { mini: 15, small: 22, medium: 26, large: 30 };
/** `led: 'rainbow'`: every pad its own colour, repeating every eight pads */
export const RAINBOW = ['#ff5a3c', '#ffb02e', '#3b9dff', '#ffe14a', '#2bff6a', '#c77dff', '#35e0e0', '#ff5ac8'];
const MODES = ['HOT CUE', 'ROLL', 'SAMPLER', 'STEMS', 'LOOP', 'SLICER', 'BEAT JUMP', 'PAD FX'];
const LEDS = ['rgb', 'single', 'none', 'rainbow'] as const;
const MATERIALS = ['rubber', 'translucent', 'hard'] as const;

export const pads: ModuleDef = {
  type: 'pads',
  name: 'Performance pads',
  category: 'deck',
  scope: 'deck',
  unique: false,
  blurb: 'A grid of pads for hot cues, loop rolls, samples and stems, with mode buttons to switch what they do.',
  origin: 'Performance controllers and battle mixers',
  suggestedFor: ['controller', 'mixer'],
  params: [
    select('grid', 'Pad grid', 'Layout', '2x4', [
      opt('2x4', '2 × 4', 'Eight pads in two rows: the controller standard.'),
      opt('1x8', '1 × 8', 'One long row of eight under the jog.'),
      opt('4x4', '4 × 4', 'Sixteen pads for finger drumming.'),
      opt('2x2', '2 × 2', 'Four pads, battle mixer style.'),
      opt('1x4', '1 × 4', 'A single row of four.'),
      opt('2x8', '2 × 8', 'Sixteen pads in two long rows.'),
      opt('4x8', '4 × 8', 'Thirty-two pads: a small clip grid.'),
      opt('8x8', '8 × 8', 'Sixty-four pads: a full clip launcher grid.'),
      opt('1x5', '1 × 5', 'Five pads in a row.'),
      opt('1x6', '1 × 6', 'Six pads in a row.'),
      opt('2x3', '2 × 3', 'Six pads in two rows.'),
      opt('2x5', '2 × 5', 'Ten pads in two rows.'),
      opt('3x3', '3 × 3', 'Nine pads.'),
      opt('1x2', '1 × 2', 'Two pads.'),
      opt('custom', 'Custom', 'Set the rows and columns yourself, up to 8 by 16 for a clip grid.'),
    ]),
    range('rows', 'Rows', 'Layout', 2, 1, 8, 1, '', { visibleIf: { key: 'grid', in: ['custom'] }, help: 'Rows of pads, front to back. Up to 8.' }),
    range('cols', 'Columns', 'Layout', 4, 1, 16, 1, '', { visibleIf: { key: 'grid', in: ['custom'] }, help: 'Pads side by side. Up to 16.' }),
    select('padShape', 'Pad shape', 'Size', 'square', [
      opt('square', 'Square', 'The usual performance pad.'),
      opt('wide', 'Wide', 'One and a half times as wide as tall, like the keys of a clip launcher.'),
      opt('wide-4-3', 'Slightly wide', 'A third wider than tall, as on some flagship controllers.'),
    ]),
    select('padSize', 'Pad size', 'Size', 'medium', [
      opt('mini', 'Mini 15 mm', 'Pocket units: fingertip size.'),
      opt('small', 'Small 22 mm', 'Compact builds.'),
      opt('medium', 'Medium 26 mm', 'The usual controller pad.'),
      opt('large', 'Large 30 mm', 'Finger-drumming size.'),
      opt('custom', 'Custom', 'Set the exact pad size.'),
    ]),
    range('padMm', 'Exact pad size', 'Size', 26, 10, 40, 1, 'mm', { visibleIf: { key: 'padSize', in: ['custom'] } }),
    range('gap', 'Gap between pads', 'Size', 4, 2, 10, 0.5, 'mm', { help: 'Tighter pads are faster to roll across, wider gaps mean fewer mis-hits.' }),
    range('rowGap', 'Gap between rows', 'Size', 0, 0, 24, 0.5, 'mm', { help: 'Leave at 0 to use the same gap as between pads. Set it when the rows sit further apart than the columns.' }),
    select('material', 'Pad material', 'Feel', 'rubber', [
      opt('rubber', 'Rubber', 'Opaque rubber with a lit edge. Soft and quiet.'),
      opt('translucent', 'Translucent', 'The whole pad glows.'),
      opt('hard', 'Hard click', 'Clicky hard caps: the fastest for cue juggling.'),
    ]),
    toggle('velocity', 'Velocity sensitive', 'Feel', false, { help: 'Pads play louder the harder you hit. Useful for samples and finger drumming.' }),
    select('led', 'Pad lights', 'Look', 'rgb', [
      opt('rgb', 'Full colour', 'Each pad shows the colour of its cue or mode.'),
      opt('rainbow', 'Rainbow', 'Every pad lit in its own colour, the way a flagship controller looks when it is switched on.'),
      opt('single', 'Single colour'),
      opt('none', 'No lights'),
    ]),
    color('padColor', 'Pad colour', 'Look'),
    select('modes', 'Mode buttons', 'Extras', '4', [
      opt('none', 'None', 'Pads keep one job, or you switch modes in software.'),
      opt('4', '4 modes', 'Hot cue, roll, sampler and stems above the grid.'),
      opt('8', '8 modes', 'Adds loop, slicer, beat jump and pad FX.'),
    ], { help: 'Small buttons above the grid that change what the pads do.' }),
    select('modeRow', 'Mode key row', 'Extras', 'auto', [
      opt('auto', 'As above', 'Use the mode buttons chosen above.'),
      opt('2', '2 keys'), opt('3', '3 keys'), opt('4', '4 keys'), opt('5', '5 keys'), opt('6', '6 keys'), opt('7', '7 keys'), opt('8', '8 keys'),
    ], { help: 'One row of small keys above the pads, as wide as the grid. It replaces the mode buttons above.' }),
    range('modeRowHeight', 'Mode key height', 'Size', 8, 6, 14, 0.5, 'mm', { visibleIf: { key: 'modeRow', in: ['2', '3', '4', '5', '6', '7', '8'] } }),
    range('modeRowGap', 'Space under the mode keys', 'Size', 5, 3, 40, 0.5, 'mm', { visibleIf: { key: 'modeRow', in: ['2', '3', '4', '5', '6', '7', '8'] }, help: 'The clear space between the mode keys and the first row of pads.' }),
    toggle('displayStrip', 'Display strip', 'Extras', false, { visibleIf: { key: 'modeRow', in: ['2', '3', '4', '5', '6', '7', '8'] }, help: 'A thin black display between the mode keys and the pads that names what each pad column does.' }),
    text('stripText', 'Words on the display strip', 'Extras', '', { visibleIf: { key: 'displayStrip', in: [true] }, help: 'What the strip shows in the picture, for example HOT CUE  ROLL  SLICER  SAMPLER. Leave empty for a standard example.' }),
    select('modeStyle', 'Mode key style', 'Look', 'rubber', [
      opt('rubber', 'Rubber', 'Soft keys with a small light.'),
      opt('backlit', 'Backlit', 'Hard keys that glow evenly, white unless you pick a colour.'),
    ], { level: 'advanced' }),
    color('modeColor', 'Mode key light', 'Look'),
  ],
  layout(p, ctx) {
    const gridRaw = str(p, 'grid', '2x4');
    const [rows, cols] = gridRaw === 'custom'
      ? [Math.round(clamp(num(p, 'rows', 2), 1, 8)), Math.round(clamp(num(p, 'cols', 4), 1, 16))]
      : gridOf(gridRaw);
    const preset = str(p, 'padSize', 'medium');
    const size = clamp(preset === 'custom' ? num(p, 'padMm', 26) : SIZES[preset] ?? 26, 10, 40);
    const shape = str(p, 'padShape', 'square');
    const wide = shape === 'wide' || shape === 'wide-4-3';
    const padW = shape === 'wide' ? Math.round(size * 1.5) : shape === 'wide-4-3' ? Math.round((size * 4) / 3) : size;
    const gap = clamp(num(p, 'gap', 4), 2, 10);
    const rowGapRaw = clamp(num(p, 'rowGap', 0), 0, 24);
    const rowGap = rowGapRaw > 0 ? Math.max(2, rowGapRaw) : gap;
    const pitchX = padW + gap;
    const pitchY = size + rowGap;
    const gridW = cols * padW + (cols - 1) * gap;
    const ledRaw = oneOf(str(p, 'led', 'rgb'), LEDS, 'rgb');
    const rainbow = ledRaw === 'rainbow';
    const led = rainbow ? 'rgb' : ledRaw;
    const material = oneOf(str(p, 'material', 'rubber'), MATERIALS, 'rubber');
    const velocity = bool(p, 'velocity');
    const padColor = colorOr(p, 'padColor');
    const prims: Primitive[] = [];

    // pad 1 is top-left, reading order, on every deck (never mirrored)
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const n = r * cols + c + 1;
      const pad: PadPrim = {
        id: `pad-${n}`, kind: 'pad', x: c * pitchX + padW / 2, y: r * pitchY + size / 2, size: padW, led,
        color: rainbow ? RAINBOW[(n - 1) % RAINBOW.length] : padColor, velocity, material, role: `pad-${n}`, legendPos: 'none',
      };
      if (wide) { pad.w = padW; pad.h = size; }
      prims.push(pad);
    }

    const backlit = str(p, 'modeStyle', 'rubber') === 'backlit';
    const modeColor = colorOr(p, 'modeColor');
    const modeLook: Partial<ButtonPrim> = backlit ? { style: 'backlit', glow: modeColor ?? '#f2f4f8', color: modeColor, lit: true } : { color: modeColor };
    const rowKeys = Math.round(num(p, 'modeRow', 0));
    const modesRaw = str(p, 'modes', '4');
    const modes = rowKeys >= 2 ? 0 : modesRaw === '8' ? 8 : modesRaw === '4' ? 4 : 0;
    if (rowKeys >= 2) {
      // one row of small keys as wide as the grid; on a very narrow grid the keys keep a 8 mm minimum and the row overhangs evenly
      const n = Math.min(8, rowKeys);
      const mg = 3;
      const bw = Math.min(30, Math.max(8, (gridW + mg) / n - mg));
      const rowW = n * bw + (n - 1) * mg;
      const bh = clamp(num(p, 'modeRowHeight', 8), 6, 14);
      // the display strip (11 mm glass in a 1.5 mm frame) needs 4 mm of air on both sides
      const strip = bool(p, 'displayStrip');
      const under = Math.max(clamp(num(p, 'modeRowGap', GAP + 1), 3, 40), strip ? 14 + 2 * GAP : 0);
      const stripText = str(p, 'stripText').trim().slice(0, 48).toUpperCase();
      if (strip) prims.push({ id: 'mode-display', kind: 'screen', x: gridW / 2, y: -under / 2, w: Math.max(20, gridW - 3), h: 11, touch: false, content: 'text', lines: 1, tilt: 0, bezel: 1.5, ...(stripText ? { text: stripText } : {}), role: 'display', legendPos: 'none' });
      for (let i = 0; i < n; i++) {
        prims.push(btn(`pad-mode-${i + 1}`, (gridW - rowW) / 2 + i * (bw + mg) + bw / 2, -(under + bh / 2), bw, bh, {
          role: `pad-mode-${i + 1}`, legend: MODES[i], lit: i === 0, ...modeLook,
        }));
      }
    }
    if (modes > 0) {
      // mode buttons share the grid width so they line up with the pad columns
      const perRow = cols >= 8 ? Math.min(modes, 8) : cols >= 4 ? 4 : 2;
      const modeRows = Math.ceil(modes / perRow);
      const cell = (gridW + gap) / perRow;
      const bw = Math.min(26, cell - Math.max(gap, 3));
      const bh = 9;
      for (let i = 0; i < modes; i++) {
        const r = Math.floor(i / perRow); const c = i % perRow;
        prims.push(btn(`pad-mode-${i + 1}`, (c + 0.5) * cell - gap / 2, -(GAP + 1 + bh / 2) - (modeRows - 1 - r) * (bh + GAP), bw, bh, {
          role: `pad-mode-${i + 1}`, legend: MODES[i], lit: i === 0, ...modeLook,
        }));
      }
    }

    const provides: Capability[] = ['deck.pads', 'deck.hotcues'];
    if (modes >= 4 || rowKeys >= 4) provides.push('deck.sampler');
    return finish(prims, provides, { ...ctx, mirrored: false });
  },
};
