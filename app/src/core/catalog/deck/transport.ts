import type { ButtonPrim, Capability, ModuleDef, Primitive } from '../../types';
import { bool, color, colorOr, num, opt, r05, range, select, str, toggle } from '../helpers';
import { btn, clamp, finish } from './shared';

interface Style { w: number; h: number; shape: ButtonPrim['shape']; style: ButtonPrim['style']; gap: number }
const STYLES: Record<string, Style> = {
  'club-round': { w: 38, h: 38, shape: 'round', style: 'hard', gap: 8 },
  'controller-rect': { w: 34, h: 24, shape: 'rect', style: 'rubber', gap: 5 },
  arcade: { w: 30, h: 30, shape: 'round', style: 'arcade', gap: 8 },
  compact: { w: 22, h: 22, shape: 'rect', style: 'rubber', gap: 5 },
  // round 7: SYNC and CUE as wide backlit keys over one big square START/STOP (motorized decks), and that big key on its own
  'square-stack': { w: 34, h: 34, shape: 'rect', style: 'backlit', gap: 6 },
  'single-start': { w: 34, h: 34, shape: 'rect', style: 'backlit', gap: 6 },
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
      opt('square-stack', 'Square stack', 'SYNC and CUE keys above one big square START/STOP, the way motorized decks do it.'),
      opt('single-start', 'One big START/STOP', 'A single big square key, like the start button of a turntable. No cue button.'),
    ]),
    select('arrangement', 'Arrangement', 'Layout', 'vertical', [
      opt('vertical', 'Stacked', 'Cue above play, the club player way.'),
      opt('horizontal', 'Side by side', 'Cue and play in a row along the front edge.'),
    ], { visibleIf: { key: 'style', in: ['club-round', 'controller-rect', 'arcade', 'compact'] } }),
    range('scale', 'Button size', 'Size', 100, 45, 130, 5, '%', { help: 'Scales the play and cue buttons. 100% is the real-gear size for the chosen style. Pocket units go down to about 10 mm keys.' }),
    range('keyGap', 'Space between the small keys', 'Size', 6, 3, 30, 0.5, 'mm', { visibleIf: { key: 'style', in: ['square-stack'] } }),
    range('bigKeyGap', 'Space above the big key', 'Size', 6, 3, 30, 0.5, 'mm', { visibleIf: { key: 'style', in: ['square-stack'] } }),
    toggle('sync', 'Sync button', 'Extras', true, { help: 'Matches tempo and beat to the other deck with one press.', visibleIf: { key: 'style', in: ['club-round', 'controller-rect', 'arcade', 'compact', 'square-stack'] } }),
    toggle('shift', 'Shift button', 'Extras', false, { help: 'Hold it to reach the second function of other controls.', visibleIf: { key: 'style', in: ['club-round', 'controller-rect', 'arcade', 'compact', 'square-stack'] } }),
    color('playColor', 'Play light', 'Look', { default: '#2bff6a' }),
    color('cueColor', 'Cue light', 'Look', { default: '#ff9a1f' }),
    select('keyLight', 'How the keys light up', 'Look', 'filled', [
      opt('filled', 'Whole key', 'The key glows in its colour.'),
      opt('edge', 'Edge only', 'A dark key with a thin line of light round its edge, as on the big motorized decks.'),
      opt('white', 'White', 'Every key glows white from behind.'),
    ], { help: 'Whether the whole key glows, or only a thin line round its edge.' }),
  ],
  layout(p, ctx) {
    const styleKey = str(p, 'style', 'club-round');
    const s = STYLES[styleKey] ?? STYLES['club-round'];
    const stack = styleKey === 'square-stack'; const lone = styleKey === 'single-start';
    const k = clamp(num(p, 'scale', 100), 45, 150) / 100;
    const w = r05(s.w * k); const h = r05(s.h * k);
    const horizontal = !stack && !lone && str(p, 'arrangement', 'vertical') === 'horizontal';
    const sync = !lone && bool(p, 'sync', true); const shift = !lone && bool(p, 'shift');
    // helper keys never wider than the main keys on a pocket build; in the square stack they are as wide as the big key
    const pocket = k < 0.75;
    const sw = stack ? w : pocket ? Math.max(8, Math.min(24, w)) : Math.min(24, Math.max(18, w));
    const sh = stack ? r05(Math.max(8, 13 * k)) : pocket ? Math.max(6, r05(Math.min(11, w * 0.6))) : 11;

    // reading order: shift, sync, cue, play (top to bottom, or left to right). Play always ends up
    // nearest the DJ / on the outside, where the thumb lands.
    const items: Array<{ w: number; h: number; make: (x: number, y: number) => Primitive }> = [];
    if (shift) items.push({ w: sw, h: sh, make: (x, y) => btn('shift', x, y, sw, sh, { role: 'shift', legend: 'SHIFT', led: 'none', icon: 'shift' }) });
    if (sync) items.push({ w: sw, h: sh, make: (x, y) => btn('sync', x, y, sw, sh, { role: 'sync', legend: 'SYNC', color: '#3b9dff', icon: 'sync' }) });
    if (stack || lone) {
      const white = '#f2f4f8';
      if (stack && sync) items[items.length - 1] = { w: sw, h: sh, make: (x, y) => btn('sync', x, y, sw, sh, { style: 'backlit', glow: '#3b9dff', role: 'sync', legend: 'SYNC', color: '#3b9dff' }) };
      if (stack) items.push({ w: sw, h: sh, make: (x, y) => btn('cue', x, y, sw, sh, { style: 'backlit', glow: colorOr(p, 'cueColor') === '#ff9a1f' ? white : colorOr(p, 'cueColor') ?? white, role: 'cue', legend: 'CUE', color: colorOr(p, 'cueColor'), lit: true }) });
      items.push({ w, h, make: (x, y) => btn('play', x, y, w, h, { style: 'backlit', size: 'large', glow: colorOr(p, 'playColor') ?? '#2bff6a', role: 'play', legend: 'START STOP', icon: 'play-pause', color: colorOr(p, 'playColor'), lit: true }) });
    } else {
      items.push({ w, h, make: (x, y) => btn('cue', x, y, w, h, { shape: s.shape, style: s.style, role: 'cue', legend: 'CUE', icon: 'cue', color: colorOr(p, 'cueColor'), lit: true }) });
      items.push({ w, h, make: (x, y) => btn('play', x, y, w, h, { shape: s.shape, style: s.style, role: 'play', legend: 'PLAY', icon: 'play-pause', color: colorOr(p, 'playColor'), lit: true }) });
    }

    const prims: Primitive[] = [];
    let cur = 0;
    items.forEach((it, i) => {
      const len = horizontal ? it.w : it.h;
      const c = cur + len / 2;
      prims.push(horizontal ? it.make(c, 0) : it.make(0, c));
      const next = items[i + 1];
      // big buttons get the wide gap between them, small helpers sit a little closer
      cur += len + (stack ? (next && next.h === h && next.w === w && i === items.length - 2 ? clamp(num(p, 'bigKeyGap', 6), 3, 30) : clamp(num(p, 'keyGap', 6), 3, 30)) : next && next.h === h && it.h === h ? s.gap : 6);
    });

    const provides: Capability[] = lone ? ['deck.play'] : ['deck.play', 'deck.cue'];
    if (sync) provides.push('deck.sync');
    if (shift) provides.push('deck.shift');
    // round 8: edge-lit keys (lit outline, dark face) or all white backlit keys
    const keyLight = str(p, 'keyLight', 'filled');
    if (keyLight === 'edge' || keyLight === 'white') {
      for (const b of prims) {
        if (b.kind !== 'button') continue;
        if (keyLight === 'edge') { b.edgeLit = true; b.glow = b.glow ?? b.color; }
        else { b.style = 'backlit'; b.glow = '#f2f4f8'; b.color = '#f2f4f8'; b.lit = true; }
      }
    }
    return finish(prims, provides, ctx);
  },
};
