import type { Capability, ModuleDef, ScreenPrim } from '../../types';
import { MAX_DECKS } from '../../defaults';
import { bool, num, opt, r05, range, select, toggle } from '../helpers';
import { clamp, finish, hgroup, item, pick, presetOr, vgroup } from './kit';
import type { Item } from './kit';

/* ------------------------------------------------------------------ */
/* browse                                                               */
/* ------------------------------------------------------------------ */

export const browse: ModuleDef = {
  type: 'browse',
  name: 'Browse & load',
  category: 'browse',
  scope: 'global',
  unique: true,
  blurb: 'Scroll your library with one big clicky knob and load the track to a deck without touching the laptop.',
  origin: 'Performance controllers',
  suggestedFor: ['controller', 'mixer', 'player'],
  params: [
    select('size', 'Knob size', 'Size', '24', [
      opt('20', 'Compact (20 mm)'), opt('24', 'Standard (24 mm)'), opt('30', 'Large (30 mm)', 'Easy to find in the dark'), opt('custom', 'Custom'),
    ]),
    range('sizeMm', 'Exact knob size', 'Size', 24, 12, 36, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    select('loads', 'Load buttons', 'Layout', '2', [
      opt('0', 'None', 'Push the knob to load instead'),
      opt('2', '2 decks'),
      opt('4', '4 decks'),
      opt('6', '6 decks'),
    ], { help: 'One button per deck that drops the highlighted track onto it.' }),
    toggle('back', 'Back button', 'Layout', true, { help: 'Steps back out of a folder or playlist.' }),
    toggle('view', 'View button', 'Layout', true, { help: 'Switches the screen between the library and the decks.' }),
    select('cap', 'Knob cap', 'Look', 'knurled', [
      opt('knurled', 'Knurled metal', 'Grippy diamond pattern'), opt('aluminum', 'Smooth aluminium'), opt('soft-touch', 'Soft touch'),
    ]),
    toggle('ledRing', 'Light ring', 'Extras', false, { help: 'A ring of light around the browse knob.' }),
  ],
  layout(p, ctx) {
    const dia = presetOr(p, 'size', 'sizeMm', 24, 12, 36);
    const loads = clamp(Math.round(num(p, 'loads', 2)), 0, MAX_DECKS);
    const provides: Capability[] = ['browse.encoder'];
    const load = (deck: number): Item => item({
      id: `load-${deck}`, kind: 'button', w: 20, h: 12, shape: 'rect', style: 'rubber', led: 'single', icon: 'load',
      role: `load-${deck}`, legend: `LOAD ${deck}`, legendPos: 'on',
    });
    const encoder = item({
      id: 'browse', kind: 'encoder', diameter: dia, height: 18, push: true, stepped: true, ledRing: bool(p, 'ledRing'),
      cap: pick(p, 'cap', ['knurled', 'aluminum', 'soft-touch'] as const, 'knurled'), role: 'browse', legend: 'BROWSE',
    });
    // decks sit where the DJ expects them: 5 3 1 [knob] 2 4 6
    const order = loads >= 6 ? [5, 3, 1, 0, 2, 4, 6] : loads >= 4 ? [3, 1, 0, 2, 4] : loads >= 2 ? [1, 0, 2] : loads === 1 ? [1, 0] : [0];
    if (loads > 0) provides.push('browse.load');
    const top = hgroup(order.map((d) => (d === 0 ? encoder : load(d))), 5);
    const nav: Item[] = [];
    if (bool(p, 'back', true)) {
      nav.push(item({ id: 'back', kind: 'button', w: 20, h: 11, shape: 'rect', style: 'rubber', led: 'none', icon: 'back', role: 'back', legend: 'BACK', legendPos: 'on' }));
    }
    if (bool(p, 'view', true)) {
      provides.push('browse.view');
      nav.push(item({ id: 'view', kind: 'button', w: 20, h: 11, shape: 'rect', style: 'rubber', led: 'single', role: 'view', legend: 'VIEW', legendPos: 'on' }));
    }
    // deck order is absolute (deck 1 is always on the left), so this section is never mirrored
    return finish(vgroup([top, nav.length > 0 && hgroup(nav, 6)], 6), provides, ctx, { mirror: false });
  },
};

/* ------------------------------------------------------------------ */
/* main-display                                                         */
/* ------------------------------------------------------------------ */

/** active area of a 16:10 panel from its diagonal in inches */
export function panelSize(diagonalIn: number): { w: number; h: number } {
  const mm = diagonalIn * 25.4;
  const k = Math.hypot(16, 10);
  return { w: r05((mm * 16) / k), h: r05((mm * 10) / k) };
}

export const mainDisplay: ModuleDef = {
  type: 'main-display',
  engravable: true,
  name: 'Main screen',
  category: 'display',
  scope: 'global',
  unique: false,
  blurb: 'A central screen for your library, waveforms and mixer view, so the laptop can stay closed.',
  origin: 'Standalone all-in-one systems',
  suggestedFor: ['controller', 'player'],
  params: [
    select('size', 'Screen size', 'Size', '7', [
      opt('5', '5 inch', 'Track info and a short waveform'),
      opt('7', '7 inch', 'The all-in-one standard'),
      opt('10.1', '10.1 inch', 'Tablet size: library and waveforms together'),
      opt('12', '12 inch', 'Flagship size'),
      opt('custom', 'Custom'),
    ], { help: 'Measured corner to corner, like a phone or TV.' }),
    range('diagonal', 'Exact diagonal', 'Size', 7, 1.5, 13, 0.1, 'in', { visibleIf: { key: 'size', in: ['custom'] }, help: 'Corner to corner. Pocket units go down to 1.5 inches.' }),
    toggle('touch', 'Touch screen', 'Feel', true, { help: 'Tap and swipe on the screen to search, load and scrub.' }),
    range('tilt', 'Tilt toward you', 'Layout', 0, 0, 30, 1, '°', { level: 'basic', help: 'Angles the screen up so it is easier to read standing behind the decks.' }),
    select('content', 'Shows', 'Look', 'library', [
      opt('library', 'Library', 'Track list and search'),
      opt('waveform', 'Waveforms', 'Scrolling waveforms for every deck'),
      opt('mixer', 'Mixer view', 'Levels, EQ and FX at a glance'),
    ]),
    range('bezel', 'Frame width', 'Look', 6, 1.5, 12, 0.5, 'mm', { help: 'The border around the picture. 1.5 to 2 mm is a thin, modern edge.' }),
  ],
  layout(p, ctx) {
    const { w, h } = panelSize(presetOr(p, 'size', 'diagonal', 7, 1.5, 13));
    const touch = bool(p, 'touch', true);
    const screen = item({
      id: 'screen', kind: 'screen', w, h, touch, tilt: clamp(num(p, 'tilt', 0), 0, 30), bezel: clamp(num(p, 'bezel', 6), 1.5, 12),
      content: pick(p, 'content', ['library', 'waveform', 'mixer'] as const, 'library') as ScreenPrim['content'],
      role: 'display', legendPos: 'none',
    });
    return finish(screen, touch ? ['display.main', 'display.touch'] : ['display.main'], ctx, { mirror: false });
  },
};
