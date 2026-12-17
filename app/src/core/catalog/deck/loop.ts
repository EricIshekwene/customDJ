import type { Capability, ModuleDef, Primitive } from '../../types';
import { bool, color, colorOr, opt, select, str, toggle } from '../helpers';
import { GAP, LEG, btn, finish } from './shared';

export const loop: ModuleDef = {
  type: 'loop',
  name: 'Loop controls',
  category: 'deck',
  scope: 'deck',
  unique: true,
  blurb: 'Set loops by hand with in/out buttons, dial them in with an auto-loop encoder, or have both.',
  origin: 'Club media players and performance controllers',
  suggestedFor: ['controller', 'player'],
  params: [
    select('variant', 'Loop style', 'Layout', 'buttons', [
      opt('buttons', 'In / Out buttons', 'Mark the start and end yourself, then exit or re-enter. Club player style.'),
      opt('encoder', 'Auto-loop encoder', 'Push for an instant beat loop, turn to halve or double it.'),
      opt('both', 'Both', 'Manual buttons plus the encoder.'),
    ]),
    toggle('halfDouble', 'Half / double buttons', 'Extras', true, { help: 'Cut the loop in half or double it for build-ups.' }),
    toggle('beatJump', 'Beat jump buttons', 'Extras', false, { help: 'Skip back or forward by a set number of beats without losing the grid.' }),
    color('color', 'Loop light', 'Look', { default: '#ff9a1f' }),
  ],
  layout(p, ctx) {
    const variant = str(p, 'variant', 'buttons');
    const hasButtons = variant !== 'encoder';
    const hasEncoder = variant !== 'buttons';
    const half = bool(p, 'halfDouble', true); const jump = bool(p, 'beatJump');
    const c = colorOr(p, 'color');
    const BW = 22; const BH = 11; const SW = 16;
    const prims: Primitive[] = [];
    const order: string[][] = [];
    let y = 0; let blockW = 0;

    if (hasButtons) {
      const px = BW + GAP;
      prims.push(
        btn('loop-in', BW / 2, BH / 2, BW, BH, { role: 'loop-in', legend: 'IN', color: c, lit: true }),
        btn('loop-out', px + BW / 2, BH / 2, BW, BH, { role: 'loop-out', legend: 'OUT', color: c, lit: true }),
        btn('reloop', px * 2 + BW / 2, BH / 2, BW, BH, { role: 'reloop', legend: 'RELOOP', color: '#2bff6a', icon: 'loop' }),
      );
      order.push(['loop-in', 'loop-out', 'reloop']);
      blockW = px * 3 - GAP;
      y = BH + GAP;
    }
    const small: Array<(x: number, y: number) => Primitive> = [];
    const ids: string[] = [];
    if (jump) { small.push((x, yy) => btn('jump-back', x, yy, SW, BH, { role: 'beatjump-back', legend: 'JUMP', icon: 'left', led: 'none' })); ids.push('jump-back'); }
    if (half) {
      small.push((x, yy) => btn('loop-half', x, yy, SW, BH, { role: 'loop-half', legend: '1/2X', led: 'none' }));
      small.push((x, yy) => btn('loop-double', x, yy, SW, BH, { role: 'loop-double', legend: '2X', led: 'none' }));
      ids.push('loop-half', 'loop-double');
    }
    if (jump) { small.push((x, yy) => btn('jump-fwd', x, yy, SW, BH, { role: 'beatjump-fwd', legend: 'JUMP', icon: 'right', led: 'none' })); ids.push('jump-fwd'); }
    if (small.length > 0) {
      const rowW = small.length * (SW + GAP) - GAP;
      const x0 = Math.max(0, (blockW - rowW) / 2);
      small.forEach((make, i) => prims.push(make(x0 + i * (SW + GAP) + SW / 2, y + BH / 2)));
      order.push(ids);
      blockW = Math.max(blockW, rowW);
      y += BH + GAP;
    }
    if (hasEncoder) {
      const D = 18;
      const blockH = Math.max(0, y - GAP);
      const ex = blockW > 0 ? blockW + 8 + D / 2 : D / 2;
      // centred on the button block, but never so high that its legend rises above the block
      const ey = Math.max(blockH / 2, LEG + D / 2 - 0);
      prims.push({ id: 'loop-encoder', kind: 'encoder', x: ex, y: blockH > 0 ? ey : D / 2, diameter: D, height: 14, push: true, stepped: true, ledRing: true, cap: 'soft-touch', role: 'loop-auto', legend: 'AUTO LOOP', legendPos: 'above' });
    }
    const provides: Capability[] = ['deck.loop'];
    if (jump) provides.push('deck.beatjump');
    return finish(prims, provides, ctx, order);
  },
};
