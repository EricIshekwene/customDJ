import type { Capability, ModuleDef, Primitive } from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, toggle } from '../helpers';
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
const SIZES: Record<string, number> = { small: 22, medium: 26, large: 30 };
const MODES = ['HOT CUE', 'ROLL', 'SAMPLER', 'STEMS', 'LOOP', 'SLICER', 'BEAT JUMP', 'PAD FX'];
const LEDS = ['rgb', 'single', 'none'] as const;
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
    ]),
    select('padSize', 'Pad size', 'Size', 'medium', [
      opt('small', 'Small 22 mm', 'Compact builds.'),
      opt('medium', 'Medium 26 mm', 'The usual controller pad.'),
      opt('large', 'Large 30 mm', 'Finger-drumming size.'),
      opt('custom', 'Custom', 'Set the exact pad size.'),
    ]),
    range('padMm', 'Exact pad size', 'Size', 26, 10, 40, 1, 'mm', { visibleIf: { key: 'padSize', in: ['custom'] } }),
    range('gap', 'Gap between pads', 'Size', 4, 2, 10, 0.5, 'mm', { help: 'Tighter pads are faster to roll across, wider gaps mean fewer mis-hits.' }),
    select('material', 'Pad material', 'Feel', 'rubber', [
      opt('rubber', 'Rubber', 'Opaque rubber with a lit edge. Soft and quiet.'),
      opt('translucent', 'Translucent', 'The whole pad glows.'),
      opt('hard', 'Hard click', 'Clicky hard caps: the fastest for cue juggling.'),
    ]),
    toggle('velocity', 'Velocity sensitive', 'Feel', false, { help: 'Pads play louder the harder you hit. Useful for samples and finger drumming.' }),
    select('led', 'Pad lights', 'Look', 'rgb', [
      opt('rgb', 'Full colour', 'Each pad shows the colour of its cue or mode.'),
      opt('single', 'Single colour'),
      opt('none', 'No lights'),
    ]),
    color('padColor', 'Pad colour', 'Look'),
    select('modes', 'Mode buttons', 'Extras', '4', [
      opt('none', 'None', 'Pads keep one job, or you switch modes in software.'),
      opt('4', '4 modes', 'Hot cue, roll, sampler and stems above the grid.'),
      opt('8', '8 modes', 'Adds loop, slicer, beat jump and pad FX.'),
    ], { help: 'Small buttons above the grid that change what the pads do.' }),
  ],
  layout(p, ctx) {
    const [rows, cols] = gridOf(str(p, 'grid', '2x4'));
    const preset = str(p, 'padSize', 'medium');
    const size = clamp(preset === 'custom' ? num(p, 'padMm', 26) : SIZES[preset] ?? 26, 10, 40);
    const gap = clamp(num(p, 'gap', 4), 2, 10);
    const pitch = size + gap;
    const gridW = cols * size + (cols - 1) * gap;
    const led = oneOf(str(p, 'led', 'rgb'), LEDS, 'rgb');
    const material = oneOf(str(p, 'material', 'rubber'), MATERIALS, 'rubber');
    const velocity = bool(p, 'velocity');
    const padColor = colorOr(p, 'padColor');
    const prims: Primitive[] = [];

    // pad 1 is top-left, reading order, on every deck (never mirrored)
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const n = r * cols + c + 1;
      prims.push({ id: `pad-${n}`, kind: 'pad', x: c * pitch + size / 2, y: r * pitch + size / 2, size, led, color: padColor, velocity, material, role: `pad-${n}`, legendPos: 'none' });
    }

    const modesRaw = str(p, 'modes', '4');
    const modes = modesRaw === '8' ? 8 : modesRaw === '4' ? 4 : 0;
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
          role: `pad-mode-${i + 1}`, legend: MODES[i], lit: i === 0,
        }));
      }
    }

    const provides: Capability[] = ['deck.pads', 'deck.hotcues'];
    if (modes >= 4) provides.push('deck.sampler');
    return finish(prims, provides, { ...ctx, mirrored: false });
  },
};
