import type { Capability, ModuleDef, Primitive } from '../../types';
import { opt, select, str } from '../helpers';
import { GAP, LEG, btn, finish } from './shared';

const NAMES = ['DRUMS', 'BASS', 'MELODY', 'VOCAL'];
const PALETTE = ['#3b9dff', '#ff3ea5', '#ff9a1f', '#2bff6a'];

export const stems: ModuleDef = {
  type: 'stems',
  name: 'Stem controls',
  category: 'deck',
  scope: 'deck',
  unique: false,
  blurb: 'Mute or blend the drums, bass, melody and vocal of a playing track for live mashups.',
  origin: 'Performance controllers',
  suggestedFor: ['controller', 'mixer'],
  params: [
    select('variant', 'Control type', 'Layout', 'buttons', [
      opt('buttons', '4 mute buttons', 'One tap drops a part in or out.'),
      opt('pads', '4 pads', 'Bigger targets for fast hits.'),
      opt('knobs', '4 volume knobs', 'Blend each part instead of just muting it.'),
      opt('buttons-fx', 'Buttons + stem FX', 'Mute buttons plus a button that adds an echo-out to the part you drop.'),
    ]),
    select('arrangement', 'Arrangement', 'Layout', 'row', [
      opt('row', 'Row'),
      opt('column', 'Column'),
      opt('2x2', '2 × 2'),
    ]),
    select('colours', 'Lights', 'Look', 'multi', [
      opt('multi', 'One colour per stem', 'Drums blue, bass pink, melody orange, vocal green.'),
      opt('accent', 'Build colour'),
    ]),
  ],
  layout(p, ctx) {
    const variant = str(p, 'variant', 'buttons');
    const arr = str(p, 'arrangement', 'row');
    const multi = str(p, 'colours', 'multi') !== 'accent';
    const cols = arr === 'column' ? 1 : arr === '2x2' ? 2 : 4;
    const rows = 4 / cols;
    const knobs = variant === 'knobs'; const padsV = variant === 'pads';
    const w = knobs ? 12 : padsV ? 24 : 22;
    const h = knobs ? 12 : padsV ? 24 : 11;
    // knobs keep the 26 mm pitch fingers need; knobs and pads carry their legend above
    const legendRoom = knobs || padsV ? LEG : 0;
    const px = knobs ? 26 : w + GAP;
    const py = knobs ? 26 : h + GAP + legendRoom;
    const prims: Primitive[] = [];
    const order: string[][] = Array.from({ length: rows }, () => []);
    for (let i = 0; i < 4; i++) {
      const r = Math.floor(i / cols); const c = i % cols;
      const x = c * px + w / 2; const y = r * py + h / 2;
      const id = `stem-${i + 1}`;
      const col = multi ? PALETTE[i] : undefined;
      order[r].push(id);
      if (knobs) prims.push({ id, kind: 'knob', x, y, diameter: 12, height: 12, cap: 'slim', detent: false, value: 1, color: col, role: id, legend: NAMES[i], legendPos: 'above' });
      else if (padsV) prims.push({ id, kind: 'pad', x, y, size: 24, led: 'rgb', color: col, velocity: false, material: 'rubber', role: id, legend: NAMES[i], legendPos: 'above' });
      else prims.push(btn(id, x, y, w, h, { led: 'rgb', color: col, role: id, legend: NAMES[i], lit: true }));
    }
    if (variant === 'buttons-fx') {
      // row: fifth button on the outside; column / 2x2: centred underneath
      const gridW = (cols - 1) * px + w;
      const fx = cols === 4 ? { x: 4 * px + GAP + w / 2, y: h / 2 } : { x: gridW / 2, y: rows * py + GAP / 2 + h / 2 };
      prims.push(btn('stem-fx', fx.x, fx.y, w, h, { role: 'stem-fx', legend: 'STEM FX' }));
    }
    const provides: Capability[] = ['deck.stems'];
    return finish(prims, provides, ctx, order);
  },
};
