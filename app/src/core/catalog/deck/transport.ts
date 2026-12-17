import type { ButtonPrim, Capability, ModuleDef, Primitive } from '../../types';
import { bool, color, colorOr, num, opt, r05, range, select, str, toggle } from '../helpers';
import { btn, clamp, finish } from './shared';

interface Style { w: number; h: number; shape: ButtonPrim['shape']; style: ButtonPrim['style']; gap: number }
const STYLES: Record<string, Style> = {
  'club-round': { w: 38, h: 38, shape: 'round', style: 'hard', gap: 8 },
  'controller-rect': { w: 34, h: 24, shape: 'rect', style: 'rubber', gap: 5 },
  arcade: { w: 30, h: 30, shape: 'round', style: 'arcade', gap: 8 },
  compact: { w: 22, h: 22, shape: 'rect', style: 'rubber', gap: 5 },
};

export const transport: ModuleDef = {
  type: 'transport',
  name: 'Play & Cue',
  category: 'deck',
  scope: 'deck',
  unique: true,
  blurb: 'The two buttons every deck needs: play/pause and cue, with optional sync and shift.',
  origin: 'Club media players and performance controllers',
  suggestedFor: ['controller', 'player'],
  params: [
    select('style', 'Button style', 'Feel', 'club-round', [
      opt('club-round', 'Club round', 'Two big hard-click round buttons, the booth standard.'),
      opt('controller-rect', 'Controller rubber', 'Wide soft rubber rectangles with a lit edge.'),
      opt('arcade', 'Arcade', 'Big concave arcade buttons: fast and very durable.'),
      opt('compact', 'Compact', 'Small rubber squares for travel builds.'),
    ]),
    select('arrangement', 'Arrangement', 'Layout', 'vertical', [
      opt('vertical', 'Stacked', 'Cue above play, the club player way.'),
      opt('horizontal', 'Side by side', 'Cue and play in a row along the front edge.'),
    ]),
    range('scale', 'Button size', 'Size', 100, 75, 130, 5, '%', { help: 'Scales the play and cue buttons. 100% is the real-gear size for the chosen style.' }),
    toggle('sync', 'Sync button', 'Extras', true, { help: 'Matches tempo and beat to the other deck with one press.' }),
    toggle('shift', 'Shift button', 'Extras', false, { help: 'Hold it to reach the second function of other controls.' }),
    color('playColor', 'Play light', 'Look', { default: '#2bff6a' }),
    color('cueColor', 'Cue light', 'Look', { default: '#ff9a1f' }),
  ],
  layout(p, ctx) {
    const s = STYLES[str(p, 'style', 'club-round')] ?? STYLES['club-round'];
    const k = clamp(num(p, 'scale', 100), 60, 150) / 100;
    const w = r05(s.w * k); const h = r05(s.h * k);
    const horizontal = str(p, 'arrangement', 'vertical') === 'horizontal';
    const sync = bool(p, 'sync', true); const shift = bool(p, 'shift');
    const sw = Math.min(24, Math.max(18, w)); const sh = 11;

    // reading order: shift, sync, cue, play (top to bottom, or left to right). Play always ends up
    // nearest the DJ / on the outside, where the thumb lands.
    const items: Array<{ w: number; h: number; make: (x: number, y: number) => Primitive }> = [];
    if (shift) items.push({ w: sw, h: sh, make: (x, y) => btn('shift', x, y, sw, sh, { role: 'shift', legend: 'SHIFT', led: 'none', icon: 'shift' }) });
    if (sync) items.push({ w: sw, h: sh, make: (x, y) => btn('sync', x, y, sw, sh, { role: 'sync', legend: 'SYNC', color: '#3b9dff', icon: 'sync' }) });
    items.push({ w, h, make: (x, y) => btn('cue', x, y, w, h, { shape: s.shape, style: s.style, role: 'cue', legend: 'CUE', icon: 'cue', color: colorOr(p, 'cueColor'), lit: true }) });
    items.push({ w, h, make: (x, y) => btn('play', x, y, w, h, { shape: s.shape, style: s.style, role: 'play', legend: 'PLAY', icon: 'play-pause', color: colorOr(p, 'playColor'), lit: true }) });

    const prims: Primitive[] = [];
    let cur = 0;
    items.forEach((it, i) => {
      const len = horizontal ? it.w : it.h;
      const c = cur + len / 2;
      prims.push(horizontal ? it.make(c, 0) : it.make(0, c));
      const next = items[i + 1];
      // big buttons get the wide gap between them, small helpers sit a little closer
      cur += len + (next && next.h === h && it.h === h ? s.gap : 6);
    });

    const provides: Capability[] = ['deck.play', 'deck.cue'];
    if (sync) provides.push('deck.sync');
    if (shift) provides.push('deck.shift');
    return finish(prims, provides, ctx);
  },
};
