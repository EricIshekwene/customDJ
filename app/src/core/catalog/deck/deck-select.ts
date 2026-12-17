import type { Capability, ModuleDef, Primitive } from '../../types';
import { bool, color, colorOr, opt, select, str, toggle } from '../helpers';
import { GAP, btn, finish } from './shared';

export const deckSelect: ModuleDef = {
  type: 'deck-select',
  name: 'Deck switch',
  category: 'deck',
  scope: 'deck',
  unique: true,
  blurb: 'Flip this side between two software decks (1/3 or 2/4) so two platters can run a four-deck set.',
  origin: 'Four-deck performance controllers',
  suggestedFor: ['controller'],
  params: [
    select('style', 'Buttons', 'Layout', 'pair', [
      opt('pair', 'Two buttons', 'One button per deck: you always see which one is live.'),
      opt('single', 'One toggle', 'A single button that flips between the two decks.'),
    ]),
    select('arrangement', 'Arrangement', 'Layout', 'row', [
      opt('row', 'Side by side'),
      opt('column', 'Stacked'),
    ]),
    toggle('layer', 'Second-layer button', 'Extras', false, { help: 'Shows the other deck on the pads and screen without switching the platter.' }),
    color('color', 'Deck light', 'Look'),
  ],
  layout(p, ctx) {
    // left-hand sides run decks 1 and 3, right-hand sides 2 and 4; a third pair of platters (decks 5 and 6) flips 5/3 and 6/4
    const deck = ctx?.deck ?? 1;
    const even = deck % 2 === 0;
    const a = deck > 4 ? deck : even ? 2 : 1; const b = deck > 4 ? deck - 2 : a + 2;
    const single = str(p, 'style', 'pair') === 'single';
    const column = str(p, 'arrangement', 'row') === 'column';
    const c = colorOr(p, 'color');
    const BW = 24; const BH = 11;
    const at = (i: number): { x: number; y: number } => (column ? { x: 0, y: i * (BH + GAP) } : { x: i * (BW + GAP), y: 0 });
    const prims: Primitive[] = [];
    let i = 0;
    const first = at(i++);
    prims.push(btn('deck-a', first.x, first.y, BW, BH, { role: 'deck-select', legend: single ? `DECK ${a}/${b}` : `DECK ${a}`, color: c, lit: true }));
    if (!single) {
      const s = at(i++);
      prims.push(btn('deck-b', s.x, s.y, BW, BH, { role: 'deck-select', legend: `DECK ${b}`, color: c }));
    }
    if (bool(p, 'layer')) {
      const s = at(i++);
      prims.push(btn('layer', s.x, s.y, BW, BH, { role: 'custom', legend: 'LAYER' }));
    }
    const provides: Capability[] = ['deck.deckSelect'];
    return finish(prims, provides, ctx, single ? [] : [['deck-a', 'deck-b']]);
  },
};
