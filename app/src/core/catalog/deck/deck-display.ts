import type { Capability, ModuleDef, Primitive } from '../../types';
import { bool, num, opt, range, select, str, toggle } from '../helpers';
import { clamp, finish, oneOf } from './shared';

const DIAGONALS: Record<string, number> = { '2in': 2, '4.3in': 4.3, '5in': 5, '7in': 7, '9in': 9, '10.1in': 10.1 };
const CONTENT = ['waveform', 'deck-info', 'library'] as const;

export const deckDisplay: ModuleDef = {
  type: 'deck-display',
  engravable: true,
  name: 'Deck screen',
  category: 'deck',
  scope: 'deck',
  unique: false,
  blurb: 'A screen for this deck: waveform, BPM, key and time, so you can keep your eyes off the laptop.',
  origin: 'Club media players and standalone controllers',
  suggestedFor: ['player', 'controller'],
  params: [
    select('size', 'Screen size', 'Size', '7in', [
      opt('2in', '2 inch status', 'BPM, time and key at a glance.'),
      opt('4.3in', '4.3 inch', 'A full waveform on a compact deck.'),
      opt('5in', '5 inch'),
      opt('7in', '7 inch', 'The standalone controller standard.'),
      opt('9in', '9 inch', 'Club player size: browse and play on one screen.'),
      opt('10.1in', '10.1 inch', 'Tablet-sized centrepiece.'),
    ], { help: 'Measured corner to corner, like a phone.' }),
    select('aspect', 'Shape', 'Size', '16:9', [
      opt('16:9', 'Wide 16:9'),
      opt('16:10', 'Taller 16:10', 'A little more height for track lists.'),
    ], { level: 'advanced' }),
    toggle('touch', 'Touch screen', 'Feel', false, { help: 'Tap and swipe on the screen to browse, search and jump around the waveform.' }),
    range('tilt', 'Tilt toward you', 'Layout', 0, 0, 25, 1, '°', { help: 'Angles the screen up so it is easier to read when the gear sits low.' }),
    select('content', 'Shows', 'Look', 'waveform', [
      opt('waveform', 'Waveform', 'Scrolling coloured waveform with beat grid.'),
      opt('deck-info', 'Deck info', 'Big BPM, time, key and artwork.'),
      opt('library', 'Library', 'Track list for browsing.'),
    ]),
  ],
  layout(p, ctx) {
    const diag = (DIAGONALS[str(p, 'size', '7in')] ?? 7) * 25.4;
    const [aw, ah] = str(p, 'aspect', '16:9') === '16:10' ? [16, 10] : [16, 9];
    const k = diag / Math.hypot(aw, ah);
    const w = Math.round(aw * k * 10) / 10; const h = Math.round(ah * k * 10) / 10;
    const touch = bool(p, 'touch');
    const bezel = diag < 80 ? 2.5 : diag < 150 ? 4 : 6;
    const prims: Primitive[] = [{
      id: 'screen', kind: 'screen', x: 0, y: 0, w, h, touch, bezel, role: 'display', legendPos: 'none',
      content: oneOf(str(p, 'content', 'waveform'), CONTENT, 'waveform'), tilt: clamp(num(p, 'tilt', 0), 0, 25),
    }];
    const provides: Capability[] = ['deck.display'];
    if (touch) provides.push('display.touch');
    return finish(prims, provides, { ...ctx, mirrored: false });
  },
};
