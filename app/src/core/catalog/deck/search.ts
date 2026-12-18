import type { Capability, ModuleDef, Primitive } from '../../types';
import { bool, num, opt, range, select, str, toggle } from '../helpers';
import { GAP, LEG, btn, clamp, finish } from './shared';

const LENGTHS: Record<string, number> = { none: 0, short: 80, medium: 120, long: 160 };

export const search: ModuleDef = {
  type: 'search',
  name: 'Track navigation',
  category: 'deck',
  scope: 'deck',
  unique: true,
  blurb: 'Get around inside a track: slide a finger along the needle-search strip or use the search and skip buttons.',
  origin: 'Club media players',
  suggestedFor: ['player', 'controller'],
  params: [
    select('strip', 'Needle-search strip', 'Size', 'medium', [
      opt('none', 'None'),
      opt('short', 'Short 80 mm'),
      opt('medium', 'Medium 120 mm', 'About as wide as a small jog.'),
      opt('long', 'Long 160 mm', 'Finer jumps, like the strip under a club player screen.'),
      opt('custom', 'Custom', 'Set the exact length.'),
    ], { help: 'A touch strip that maps the whole track: touch a spot and playback jumps there.' }),
    range('stripMm', 'Exact strip length', 'Size', 120, 60, 220, 5, 'mm', { visibleIf: { key: 'strip', in: ['custom'] } }),
    // round 13 (LIB12 catalog gap): on controllers without jog wheels (Kontrol S8 and Twitch styles) the strip also nudges
    toggle('stripNudge', 'Strip nudges too', 'Extras', false, {
      help: 'While the track plays, slide a finger along the strip to nudge it a little faster or slower into time, as controllers without jog wheels do. Stopped, it still jumps through the track.',
      visibleIf: { key: 'strip', in: ['short', 'medium', 'long', 'custom'] },
    }),
    toggle('trackButtons', 'Track skip buttons', 'Extras', true, { help: 'Previous / next track, and back to the start of the current one.' }),
    toggle('searchButtons', 'Search buttons', 'Extras', false, { help: 'Hold to fast-rewind or fast-forward through the track.' }),
    toggle('load', 'Load button', 'Extras', false, { help: 'Loads the highlighted track onto this deck.' }),
  ],
  layout(p, ctx) {
    const preset = str(p, 'strip', 'medium');
    const length = preset === 'custom' ? clamp(num(p, 'stripMm', 120), 60, 220) : LENGTHS[preset] ?? 120;
    const hasStrip = length > 0;
    const searchBtns = bool(p, 'searchButtons'); const load = bool(p, 'load');
    // a navigation section with nothing on it would be an empty panel: fall back to the skip buttons
    const track = bool(p, 'trackButtons', true) || (!hasStrip && !searchBtns && !load);
    const BW = 20; const BH = 10; const STRIP_W = 8;
    const prims: Primitive[] = [];
    const order: string[][] = [];

    const nudges = hasStrip && bool(p, 'stripNudge');
    if (hasStrip) prims.push({ id: 'needle', kind: 'touchstrip', x: 0, y: 0, length, w: STRIP_W, orientation: 'horizontal', leds: true, role: 'needle', legend: nudges ? 'NUDGE · SEARCH' : 'NEEDLE SEARCH', legendPos: 'above' });

    // groups in the button row: [search << >>] [track |< >|] [load], each pair under its own title
    const groups: Array<{ title?: string; ids: string[]; make: Array<(x: number, y: number) => Primitive> }> = [];
    if (searchBtns) groups.push({ title: 'SEARCH', ids: ['search-back', 'search-fwd'], make: [
      (x, y) => btn('search-back', x, y, BW, BH, { role: 'search-back', icon: 'left', led: 'none', legendPos: 'none' }),
      (x, y) => btn('search-fwd', x, y, BW, BH, { role: 'search-fwd', icon: 'right', led: 'none', legendPos: 'none' }),
    ] });
    if (track) groups.push({ title: 'TRACK', ids: ['track-prev', 'track-next'], make: [
      (x, y) => btn('track-prev', x, y, BW, BH, { role: 'track-prev', icon: 'left', led: 'none', legendPos: 'none' }),
      (x, y) => btn('track-next', x, y, BW, BH, { role: 'track-next', icon: 'right', led: 'none', legendPos: 'none' }),
    ] });
    if (load) groups.push({ ids: ['load'], make: [(x, y) => btn('load', x, y, BW, BH, { role: 'load', legend: 'LOAD', icon: 'load' })] });

    const GROUP_GAP = 10;
    const total = groups.reduce((a, g) => a + g.make.length * (BW + GAP) - GAP, 0) + Math.max(0, groups.length - 1) * GROUP_GAP;
    const y = hasStrip ? STRIP_W / 2 + GAP + LEG + BH / 2 : 0;
    let x = -total / 2;
    for (const g of groups) {
      const gw = g.make.length * (BW + GAP) - GAP;
      if (g.title) prims.push({ id: `title-${g.ids[0]}`, kind: 'label', x: x + gw / 2, y: y - BH / 2 - LEG / 2, text: g.title, size: 2.4, align: 'center' });
      g.make.forEach((make, i) => prims.push(make(x + i * (BW + GAP) + BW / 2, y)));
      if (g.ids.length > 1) order.push(g.ids);
      x += gw + GROUP_GAP;
    }

    const provides: Capability[] = [];
    if (hasStrip) provides.push('deck.needleSearch', 'deck.search');
    // a strip that nudges bends the pitch like the side of a jog: the deck can be pulled into time by hand
    if (nudges) provides.push('deck.pitchBend');
    if (track || searchBtns) provides.push('deck.search');
    if (load) provides.push('deck.load');
    return finish(prims, provides, ctx, order);
  },
};
