import type { Capability, ModuleDef } from '../../types';
import { bool, color, colorOr, opt, select, str, toggle } from '../helpers';
import { KNOB_CAPS, finish, hgroup, item, knobCapParam, knobColorParam, labelItem, pick, spacer, vgroup, widen } from './kit';
import type { Item } from './kit';

export const fxUnit: ModuleDef = {
  type: 'fx-unit',
  name: 'Effects unit',
  category: 'fx',
  scope: 'global',
  unique: false,
  blurb: 'Echo, reverb, flanger and friends: pick an effect, lock it to the beat and throw it on a track.',
  origin: '4-channel club mixers, battle mixers and performance controllers',
  suggestedFor: ['mixer', 'controller'],
  params: [
    select('variant', 'Style', 'Layout', 'beat-fx', [
      opt('beat-fx', 'Beat FX column', 'Club mixer style: effect selector, beat buttons and one big on/off button'),
      opt('knobs', 'Three knobs', 'Controller style: three effect knobs with on buttons and a beats knob'),
      opt('paddles', 'Paddles', 'Battle style: flick a spring-loaded lever for instant effects'),
      opt('touch', 'Touch pad', 'An XY touch screen: slide a finger to bend the effect'),
    ], { help: 'How you like to play effects.' }),
    toggle('screen', 'Status screen', 'Extras', true, { help: 'A small display that shows the effect name and beat length.', visibleIf: { key: 'variant', in: ['beat-fx'] } }),
    select('paddles', 'Paddles', 'Layout', '1', [opt('1', 'One', 'Add a second unit for the other side of the mixer'), opt('2', 'Two', 'A pair in one section with a shared depth knob')],
      { visibleIf: { key: 'variant', in: ['paddles'] } }),
    select('padSize', 'Touch pad size', 'Size', 'small', [opt('small', 'Small (3.5 inch)'), opt('large', 'Large (5 inch)')],
      { visibleIf: { key: 'variant', in: ['touch'] } }),
    knobCapParam(),
    knobColorParam(),
    color('ledColor', 'Button light colour'),
  ],
  layout(p, ctx) {
    const variant = pick(p, 'variant', ['beat-fx', 'knobs', 'paddles', 'touch'] as const, 'beat-fx');
    const cap = pick(p, 'knobCap', KNOB_CAPS, 'soft-touch');
    const knobColor = colorOr(p, 'knobColor');
    const led = colorOr(p, 'ledColor');
    const provides: Capability[] = ['fx.unit'];

    if (variant === 'knobs') {
      provides.push('fx.beatFx');
      const knobs: Item[] = [1, 2, 3].map((n) => item({
        id: `param-${n}`, kind: 'knob', diameter: 15, height: 14, cap, detent: false, value: [0.5, 0.3, 0.65][n - 1], color: knobColor,
        role: `fx-param-${n}`, legend: `FX ${n}`,
      }));
      knobs.push(item({ id: 'beats', kind: 'encoder', diameter: 15, height: 14, push: true, stepped: true, cap: 'soft-touch', role: 'fx-beats', legend: 'BEATS' }));
      const buttons: Item[] = [1, 2, 3].map((n) => item({
        id: `on-${n}`, kind: 'button', w: 20, h: 11, shape: 'rect', style: 'rubber', led: 'single', color: led, lit: n === 1,
        role: 'fx-on', legend: 'ON', legendPos: 'on',
      }));
      buttons.push(spacer(20, 11));
      return finish(vgroup([hgroup(knobs, 6, 24), hgroup(buttons, 6, 24)], 6), provides, ctx);
    }

    if (variant === 'paddles') {
      provides.push('fx.paddle');
      const count = str(p, 'paddles', '1') === '2' ? 2 : 1;
      const column = (n: number): Item => vgroup([
        hgroup([0, 1, 2].map((i) => {
          const k = (n - 1) * 3 + i + 1;
          return item({
            id: `select-${k}`, kind: 'button', w: 14, h: 10, shape: 'rect', style: 'rubber', led: 'rgb', color: led, lit: i === 0,
            role: 'fx-select', legend: `FX ${k}`, legendPos: 'on',
          });
        }), 4),
        item({ id: `paddle-${n}`, kind: 'switch', style: 'paddle', positions: 3, w: 12, h: 26, role: 'fx-paddle', legend: 'HOLD / ON', legendPos: 'below' }),
        spacer(12, 4),
      ], 6);
      const depth = widen(item({ id: 'depth', kind: 'knob', diameter: 15, height: 14, cap, detent: false, value: 0.6, color: knobColor, role: 'fx-depth', legend: 'DEPTH' }), 22);
      return finish(hgroup([column(1), depth, count === 2 && column(2)], 6), provides, ctx);
    }

    if (variant === 'touch') {
      provides.push('display.touch');
      const large = str(p, 'padSize', 'small') === 'large';
      const pad = item({
        id: 'pad', kind: 'screen', w: large ? 108 : 75, h: large ? 67.5 : 47, touch: true, content: 'fx', tilt: 0, bezel: 3,
        role: 'fx-param-1', legendPos: 'none',
      });
      const buttons = hgroup([
        ...[1, 2, 3].map((n) => item({
          id: `select-${n}`, kind: 'button', w: 16, h: 10, shape: 'rect', style: 'rubber', led: 'rgb', color: led, lit: n === 1,
          role: 'fx-select', legend: `FX ${n}`, legendPos: 'on',
        })),
        item({ id: 'on', kind: 'button', w: 16, h: 10, shape: 'rect', style: 'rubber', led: 'single', color: led, role: 'fx-on', legend: 'HOLD', legendPos: 'on' }),
      ], 4);
      return finish(vgroup([pad, buttons], 6), provides, ctx);
    }

    // beat-fx column, top to bottom the way it sits on the right side of a club mixer
    provides.push('fx.beatFx');
    const rows: Item[] = [];
    if (bool(p, 'screen', true)) {
      rows.push(item({ id: 'screen', kind: 'screen', w: 34, h: 20, touch: false, content: 'fx', tilt: 0, bezel: 2, role: 'display', legendPos: 'none' }));
    }
    rows.push(vgroup([
      labelItem('beat-title', 'BEAT', 2.5, 'regular'),
      hgroup([
        item({ id: 'beat-minus', kind: 'button', w: 15, h: 10, shape: 'rect', style: 'rubber', led: 'none', icon: 'left', role: 'fx-beats', legendPos: 'none' }),
        item({ id: 'beat-plus', kind: 'button', w: 15, h: 10, shape: 'rect', style: 'rubber', led: 'none', icon: 'right', role: 'fx-beats', legendPos: 'none' }),
      ], 5),
    ], 1));
    rows.push(
      item({ id: 'select', kind: 'switch', style: 'rotary', positions: 12, w: 18, h: 18, role: 'fx-select', legend: 'EFFECT' }),
      item({ id: 'assign', kind: 'switch', style: 'rotary', positions: 6, w: 18, h: 18, role: 'fx-assign', legend: 'CHANNEL' }),
      item({ id: 'time', kind: 'encoder', diameter: 15, height: 14, push: true, stepped: false, cap: 'soft-touch', role: 'fx-param-1', legend: 'TIME' }),
      item({ id: 'depth', kind: 'knob', diameter: 15, height: 14, cap, detent: false, value: 0.5, color: knobColor, role: 'fx-depth', legend: 'LEVEL / DEPTH' }),
      item({ id: 'on', kind: 'button', w: 24, h: 24, shape: 'round', style: 'hard', led: 'single', color: led, lit: true, role: 'fx-on', legend: 'ON / OFF' }),
    );
    return finish(widen(vgroup(rows, 8), 32), provides, ctx);
  },
};
