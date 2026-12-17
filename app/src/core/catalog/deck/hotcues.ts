import type { Capability, ModuleDef, Primitive } from '../../types';
import { bool, color, colorOr, opt, select, str, toggle } from '../helpers';
import { GAP, btn, finish } from './shared';

const SIZES: Record<string, [number, number]> = { mini: [12, 8], small: [18, 9], standard: [22, 11], large: [26, 12] };
const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'];
const PALETTE = ['#2bff6a', '#19d3ff', '#3b6bff', '#a855ff', '#ff3ea5', '#ff375f', '#ff9a1f', '#ffd60a'];

export const hotcues: ModuleDef = {
  type: 'hotcues',
  name: 'Hot cue buttons',
  category: 'deck',
  scope: 'deck',
  unique: false,
  blurb: 'A row of lettered buttons that jump straight to your saved cue points, the way club players do it.',
  origin: 'Club media players',
  suggestedFor: ['player', 'controller'],
  params: [
    select('count', 'Hot cues', 'Layout', '8', [
      opt('4', '4 (A–D)', 'Enough for intro, drop, break and outro.'),
      opt('8', '8 (A–H)', 'The current club standard.'),
    ]),
    select('rows', 'Arrangement', 'Layout', 'row', [
      opt('row', 'One row', 'A single line above the jog.'),
      opt('two-rows', 'Two rows', 'Half the width: A–D over E–H.'),
    ]),
    select('size', 'Button size', 'Size', 'standard', [
      opt('mini', 'Mini 12 × 8 mm', 'Pocket gear.'),
      opt('small', 'Small 18 × 9 mm'),
      opt('standard', 'Standard 22 × 11 mm'),
      opt('large', 'Large 26 × 12 mm'),
    ]),
    select('feel', 'Button feel', 'Feel', 'rubber', [
      opt('rubber', 'Rubber', 'Soft and quiet.'),
      opt('hard', 'Hard click', 'A firm click you can feel in a loud booth.'),
    ]),
    select('colours', 'Lights', 'Look', 'multi', [
      opt('multi', 'Multi-colour', 'Every cue gets its own colour, matching your library.'),
      opt('single', 'One colour'),
    ]),
    color('color', 'Cue colour', 'Look', { visibleIf: { key: 'colours', in: ['single'] } }),
    toggle('deleteButton', 'Delete button', 'Extras', true, { help: 'Hold it and tap a cue to clear it.' }),
    toggle('callButton', 'Cue call button', 'Extras', false, { help: 'Steps through cue points saved in the track.' }),
  ],
  layout(p, ctx) {
    const count = str(p, 'count', '8') === '4' ? 4 : 8;
    const twoRows = str(p, 'rows', 'row') === 'two-rows';
    const [w, h] = SIZES[str(p, 'size', 'standard')] ?? SIZES.standard;
    const style = str(p, 'feel', 'rubber') === 'hard' ? 'hard' : 'rubber';
    const multi = str(p, 'colours', 'multi') !== 'single';
    const single = colorOr(p, 'color');
    const perRow = twoRows ? count / 2 : count;
    const px = w + GAP; const py = h + GAP;
    const prims: Primitive[] = [];
    const order: string[][] = twoRows ? [[], []] : [[]];
    for (let i = 0; i < count; i++) {
      const r = Math.floor(i / perRow); const c = i % perRow;
      const id = `hotcue-${i + 1}`;
      order[r].push(id);
      prims.push(btn(id, c * px + w / 2, r * py + h / 2, w, h, { style, led: multi ? 'rgb' : 'single', color: multi ? PALETTE[i] : single, role: id, legend: LETTERS[i], lit: i < 3 }));
    }
    // delete / call sit at the outer end of the row, set apart by a wider gap
    const ex = perRow * px + GAP + w / 2;
    const del = bool(p, 'deleteButton', true); const call = bool(p, 'callButton');
    if (del) prims.push(btn('delete', ex, h / 2, w, h, { style, role: 'custom', legend: 'DELETE', color: '#ff375f' }));
    if (call) {
      const stacked = twoRows || !del;
      prims.push(btn('call', stacked ? ex : ex + px, twoRows && del ? py + h / 2 : h / 2, w, h, { style, role: 'custom', legend: 'CALL' }));
    }
    const provides: Capability[] = ['deck.hotcues'];
    return finish(prims, provides, ctx, order);
  },
};
