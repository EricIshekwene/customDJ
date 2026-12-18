/**
 * Round 7 parts: the small things that make a real unit recognisable and that were locked inside bigger parts or
 * missing: a thin text display, effect paddles on their own, a media slot on the panel and a headphone section
 * (level, mix, split) that can sit on the front lip like the microphone section.
 */
import type { Capability, ModuleDef, ScreenPrim } from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, text, toggle } from '../helpers';
import { KNOB_CAPS, clamp, finish, hgroup, item, knobCapParam, knobColorParam, pick, presetOr, vgroup, widen } from '../mixer/kit';
import type { Item } from '../mixer/kit';

const DISPLAY_COLOURS: Record<string, string | undefined> = { white: undefined, blue: '#6fb6ff', amber: '#ffb347', green: '#7dff9a' };

/** the screen primitive of a thin text display: `lines` 1 or 2, `w` mm wide */
function textScreen(id: string, w: number, lines: 1 | 2, textValue: string, glow: string | undefined): Omit<ScreenPrim, 'x' | 'y'> {
  return {
    id, kind: 'screen', w, h: lines === 2 ? 15 : 8, touch: false, content: 'text', tilt: 0, bezel: 1.5, lines,
    ...(textValue ? { text: textValue } : {}), ...(glow ? { color: glow } : {}), role: 'display', legendPos: 'none',
  };
}

export const textDisplay: ModuleDef = {
  type: 'text-display',
  name: 'Text display',
  category: 'single',
  scope: 'global',
  unique: false,
  blurb: 'A thin one-line or two-line screen for an effect name, the tempo or a track title.',
  origin: 'Effects sections of battle mixers and compact players',
  suggestedFor: ['controller', 'mixer', 'addon', 'player'],
  faces: ['top', 'front'],
  params: [
    select('lines', 'Lines of text', 'Size', '1', [opt('1', 'One line', 'A strip about 8 mm tall.'), opt('2', 'Two lines', 'About 15 mm tall: a name above, numbers below.')]),
    select('width', 'Width', 'Size', '50', [opt('30', '30 mm', 'A few characters: a tempo or a beat count.'), opt('50', '50 mm'), opt('80', '80 mm', 'Room for a track title.'), opt('custom', 'Custom')]),
    range('widthMm', 'Exact width', 'Size', 50, 16, 160, 1, 'mm', { visibleIf: { key: 'width', in: ['custom'] } }),
    select('shows', 'Shows', 'Layout', 'info', [
      opt('info', 'Anything', 'You decide in your DJ software.'),
      opt('fx', 'Effect name', 'The chosen effect and its beat length.'),
      opt('deck', 'Track and tempo', 'Counts as the display of the deck you assign it to.'),
    ], { help: 'What the display is for.' }),
    text('text', 'Sample text', 'Look', '', { help: 'What the display shows in the picture, for example ECHO 1/2. Leave empty for a standard example.' }),
    select('glow', 'Display colour', 'Look', 'white', [opt('white', 'White'), opt('blue', 'Blue'), opt('amber', 'Amber'), opt('green', 'Green')]),
  ],
  layout(p, ctx) {
    const lines = str(p, 'lines', '1') === '2' ? 2 : 1;
    const shows = pick(p, 'shows', ['info', 'fx', 'deck'] as const, 'info');
    const sample = str(p, 'text').trim().slice(0, 32) || (shows === 'fx' ? 'ECHO 1/2' : shows === 'deck' ? '124.0 BPM' : '');
    const screen = textScreen('screen', presetOr(p, 'width', 'widthMm', 50, 16, 160), lines, sample, DISPLAY_COLOURS[str(p, 'glow', 'white')]);
    return finish(item(screen), shows === 'deck' ? ['deck.display'] : [], ctx, { mirror: false });
  },
};

export const fxPaddles: ModuleDef = {
  type: 'fx-paddles',
  name: 'Effect paddles',
  category: 'fx',
  scope: 'global',
  unique: false,
  blurb: 'Spring-loaded levers for instant effects: flick one toward you to hold the effect, push it away to lock it on.',
  origin: 'Battle mixers and motorized performance controllers',
  suggestedFor: ['mixer', 'controller'],
  params: [
    select('count', 'Paddles', 'Layout', '2', [opt('1', 'One'), opt('2', 'Two', 'One for each side of the mixer.')]),
    select('size', 'Paddle size', 'Size', 'standard', [
      opt('small', 'Small (9 × 20 mm)', 'Pocket mixers.'), opt('standard', 'Standard (12 × 26 mm)'), opt('large', 'Large (18 × 34 mm)', 'A wide paddle that is easy to find without looking.'),
    ]),
    select('look', 'How the paddle sits', 'Look', 'upright', [
      opt('upright', 'Standing up', 'A lever that stands up from the panel.'),
      opt('flat', 'Lying flat in a well', 'A wide flat lever lying across a square glossy well, as on the big motorized decks.'),
    ], { help: 'Whether the paddle stands up or lies flat in a shallow well.' }),
    range('gap', 'Space between paddles', 'Size', 24, 6, 120, 1, 'mm', { visibleIf: { key: 'count', in: ['2'] }, help: 'How far apart the two paddles sit.' }),
    toggle('display', 'Small display', 'Extras', false, { help: 'A thin text display between the paddles that shows the effect name and beat length.' }),
    toggle('depth', 'Depth knob', 'Extras', false, { help: 'A knob that sets how strong the effect is.' }),
    text('legend', 'Printed label', 'Look', 'FX', { help: 'The word printed by each paddle.', level: 'basic' }),
    knobCapParam(),
    knobColorParam(),
  ],
  layout(p, ctx) {
    const two = str(p, 'count', '2') !== '1';
    const [pw, ph] = ({ small: [9, 20], standard: [12, 26], large: [18, 34] } as Record<string, [number, number]>)[str(p, 'size', 'standard')] ?? [12, 26];
    const legend = str(p, 'legend', 'FX').trim().slice(0, 10).toUpperCase() || undefined;
    // lying flat: the well is square, as wide as the paddle is long
    const flat = str(p, 'look', 'upright') === 'flat';
    const paddle = (n: number): Item => widen(item({
      id: `paddle-${n}`, kind: 'switch', style: 'paddle', positions: 3, w: flat ? ph : pw, h: ph, role: 'fx-paddle', legend: legend && two ? `${legend} ${n}` : legend,
      ...(flat ? { flat: true } : {}),
    }), 18);
    const middle: Item[] = [];
    if (bool(p, 'display')) middle.push(item(textScreen('screen', 30, 2, 'ECHO 1/2', undefined)));
    if (bool(p, 'depth')) {
      middle.push(item({
        id: 'depth', kind: 'knob', diameter: 15, height: 14, cap: pick(p, 'knobCap', KNOB_CAPS, 'soft-touch'), detent: false, value: 0.6,
        color: colorOr(p, 'knobColor'), role: 'fx-depth', legend: 'DEPTH',
      }));
    }
    const centre = middle.length > 0 ? vgroup(middle, 6) : null;
    const gap = clamp(num(p, 'gap', 24), 6, 120);
    const root = two
      ? (centre ? hgroup([paddle(1), centre, paddle(2)], Math.max(6, (gap - centre.w) / 2)) : hgroup([paddle(1), paddle(2)], gap))
      : hgroup([paddle(1), centre], 6);
    return finish(root, ['fx.unit', 'fx.paddle'], ctx, { mirror: false });
  },
};

export const mediaSlot: ModuleDef = {
  type: 'media-slot',
  name: 'Media slot',
  category: 'single',
  scope: 'global',
  unique: false,
  blurb: 'A slot for an SD card or a USB stick right on the panel, where you can reach your music.',
  origin: 'Standalone players and all-in-one systems',
  suggestedFor: ['player', 'controller', 'addon'],
  faces: ['top', 'front', 'rear'],
  params: [
    select('media', 'Takes', 'Layout', 'usb', [opt('usb', 'USB stick'), opt('sd', 'SD card')], { help: 'What you plug in. Remember to count it under Media slots in the System step.' }),
    select('count', 'Slots', 'Layout', '1', [opt('1', 'One'), opt('2', 'Two', 'Side by side, so two DJs can change over.')]),
    toggle('light', 'Activity light', 'Extras', true, { help: 'A small light that tells you when it is safe to pull the stick out.' }),
    color('ledColor', 'Light colour'),
  ],
  layout(p, ctx) {
    const sd = str(p, 'media', 'usb') === 'sd';
    const n = str(p, 'count', '1') === '2' ? 2 : 1;
    const slots: Item[] = [];
    for (let i = 1; i <= n; i++) {
      const slot = item({
        id: `slot-${i}`, kind: 'switch', style: 'slot', media: sd ? 'sd' : 'usb', positions: 2, w: sd ? 26 : 14, h: sd ? 4 : 6.5,
        role: 'custom', legend: n > 1 ? `${sd ? 'SD' : 'USB'} ${i}` : sd ? 'SD' : 'USB',
      });
      const light = bool(p, 'light', true) && item({
        id: `light-${i}`, kind: 'button', w: 6, h: 6, shape: 'round', style: 'tact', led: 'single', color: colorOr(p, 'ledColor'), lit: i === 1,
        role: 'custom', legendPos: 'none',
      });
      slots.push(hgroup([slot, light], 4));
    }
    return finish(hgroup(slots, 10), [], ctx, { mirror: false });
  },
};

export const headphones: ModuleDef = {
  type: 'headphones',
  name: 'Headphone section',
  category: 'mixer',
  scope: 'global',
  unique: false,
  blurb: 'Your headphone controls on their own: how loud, and how much of the next track against the room.',
  origin: 'Performance controllers with the headphone controls on the front lip',
  suggestedFor: ['controller', 'mixer'],
  faces: ['top', 'front'],
  params: [
    toggle('mix', 'Cue / master mix knob', 'Layout', true, { help: 'Blends the track you are preparing with what the room hears.' }),
    toggle('split', 'Split cue switch', 'Extras', false, { help: 'Puts the next track in one ear and the room in the other.' }),
    select('layout', 'Layout', 'Layout', 'row', [
      opt('row', 'Row', 'Side by side. Use this on the front lip'),
      opt('column', 'Column', 'Stacked, club mixer style'),
    ]),
    select('knobSize', 'Knob size', 'Size', 'standard', [opt('standard', 'Standard (15 mm)'), opt('pocket', 'Pocket (10 mm)', 'Small knobs for pocket gear and a low front lip')]),
    knobCapParam(),
    knobColorParam(),
  ],
  layout(p, ctx) {
    const cap = pick(p, 'knobCap', KNOB_CAPS, 'soft-touch');
    const knobColor = colorOr(p, 'knobColor');
    const pocket = str(p, 'knobSize', 'standard') === 'pocket';
    const d = pocket ? 10 : 15; const h = pocket ? 9 : 14;
    const provides: Capability[] = ['mix.headphoneLevel'];
    const controls: Item[] = [];
    if (bool(p, 'mix', true)) {
      provides.push('mix.headphoneMix');
      controls.push(item({ id: 'phones-mix', kind: 'knob', diameter: d, height: h, cap, detent: true, value: 0.5, color: knobColor, role: 'phones-mix', legend: 'MIX' }));
    }
    controls.push(item({ id: 'phones', kind: 'knob', diameter: d, height: h, cap, detent: false, value: 0.55, color: knobColor, role: 'phones-level', legend: 'LEVEL' }));
    if (bool(p, 'split')) controls.push(item({ id: 'split', kind: 'switch', style: 'slide', positions: 2, w: 12, h: 6, role: 'custom', legend: 'SPLIT' }));
    const cell = pocket ? 16 : 24;
    const root = str(p, 'layout', 'row') === 'row' ? hgroup(controls, pocket ? 4 : 6, cell) : widen(vgroup(controls, pocket ? 5 : 8), cell);
    return finish(root, provides, ctx, { mirror: false });
  },
};
