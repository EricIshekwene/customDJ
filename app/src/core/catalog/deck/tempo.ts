import type { Capability, EncoderPrim, FaderPrim, ModuleDef, Primitive } from '../../types';
import { FADER_BODY, FADER_END } from '../../primitives';
import { bool, color, colorOr, num, opt, range, select, str, toggle } from '../helpers';
import { GAP, LEG, btn, clamp, finish, oneOf } from './shared';

const TRAVEL: Record<string, number> = { short: 45, standard: 60, long: 100 };
const TECH = ['carbon', 'conductive-plastic', 'magnetic'] as const;
const SLOT_LIGHTS: Record<string, string> = { white: '#f2f4f8', blue: '#3b9dff', red: '#ff3b30', green: '#2bff6a', accent: 'accent' };

export const tempo: ModuleDef = {
  type: 'tempo',
  name: 'Tempo fader',
  category: 'deck',
  scope: 'deck',
  unique: true,
  blurb: 'The slider that makes a track faster or slower, so two tracks can run at the same speed. A longer one gives finer steps.',
  origin: 'Club media players and record decks',
  suggestedFor: ['controller', 'player', 'turntable'],
  params: [
    // round 13 (LIB12 catalog gap): controllers without pitch faders (Kontrol S8 and Twitch styles) set the tempo with an endless knob
    select('control', 'Tempo control', 'Layout', 'fader', [
      opt('fader', 'Fader', 'A slider: the usual tempo control.'),
      opt('encoder', 'Encoder knob', 'An endless knob that steps the tempo up or down. Push it to snap back to the track\'s own tempo. Saves a lot of room.'),
    ], { help: 'A slider, or an endless knob that steps the tempo and saves room, as on units built without pitch faders.' }),
    select('travel', 'Fader length', 'Size', 'standard', [
      opt('short', 'Short 45 mm', 'Saves space. Fine with sync, fiddly for manual beatmatching.'),
      opt('standard', 'Standard 60 mm', 'The usual controller length.'),
      opt('long', 'Long 100 mm', 'Club player length: 0.02% steps are easy to hit.'),
      opt('custom', 'Custom', 'Set the exact travel.'),
    ], { help: 'How far the cap slides. Long faders make small tempo changes much easier.', visibleIf: { key: 'control', in: ['fader'] } }),
    range('travelMm', 'Exact travel', 'Size', 60, 20, 130, 1, 'mm', { visibleIf: { key: 'travel', in: ['custom'] } }),
    select('tech', 'Fader type', 'Feel', 'conductive-plastic', [
      opt('carbon', 'Carbon', 'Budget track. Wears faster.'),
      opt('conductive-plastic', 'Conductive plastic', 'Smooth pro fader with a long life.'),
      opt('magnetic', 'Magnetic', 'Contactless: nothing to wear out, the most precise.'),
    ], { visibleIf: { key: 'control', in: ['fader'] } }),
    toggle('detent', 'Centre click', 'Feel', false, { help: 'A click at 0%. Easy to find zero, but many DJs prefer none so small nudges around zero stay smooth.', visibleIf: { key: 'control', in: ['fader'] } }),
    select('orientation', 'Direction', 'Layout', 'vertical', [
      opt('vertical', 'Vertical', 'Pull toward you to speed up, like every club deck.'),
      opt('horizontal', 'Horizontal', 'Lies along the top edge. Saves depth on small builds.'),
    ], { visibleIf: { key: 'control', in: ['fader'] } }),
    toggle('rangeButton', 'Tempo range button', 'Extras', true, { help: 'Switches the fader between ±6, ±10, ±16% and wide.' }),
    toggle('keylock', 'Key lock button', 'Extras', true, { help: 'Master tempo: change speed without changing the musical key.' }),
    toggle('pitchBend', 'Pitch bend − / +', 'Extras', false, { help: 'Hold to briefly slow down or speed up, like touching the side of a record.' }),
    toggle('reset', 'Tempo reset button', 'Extras', false, { help: 'Snaps playback to the original tempo wherever the fader is.' }),
    color('capColor', 'Cap colour', 'Look'),
    select('scale', 'Printed scale', 'Look', 'ticks', [
      opt('ticks', 'Tick marks', 'Small marks beside the slot.'),
      opt('numbers', 'Marks and numbers', 'Marks with 0 in the middle and the percent toward each end.'),
      opt('none', 'None', 'A clean slot.'),
    ], { help: 'What is printed beside the slot, so you can read how far the tempo is from normal.' }),
    select('slotLight', 'Lit slot', 'Look', 'none', [
      opt('none', 'None'), opt('blue', 'Blue', 'A thin blue line of light along the slot.'), opt('white', 'White'), opt('red', 'Red'), opt('green', 'Green'),
      opt('accent', 'Accent colour', 'Follows the accent colour of the build.'),
    ], { help: 'A thin line of light beside the slot, so you can find the fader in the dark.' }),
  ],
  layout(p, ctx) {
    const encoder = str(p, 'control', 'fader') === 'encoder';
    const preset = str(p, 'travel', 'standard');
    const travel = clamp(preset === 'custom' ? num(p, 'travelMm', 60) : TRAVEL[preset] ?? 60, 20, 130);
    const horizontal = str(p, 'orientation', 'vertical') === 'horizontal';
    const len = travel + FADER_END * 2;
    const hasRange = bool(p, 'rangeButton', true); const keylock = bool(p, 'keylock', true);
    const bend = bool(p, 'pitchBend'); const reset = bool(p, 'reset');
    const BW = 22; const BH = 10; const SW = 14;

    const scaleKind = oneOf(str(p, 'scale', 'ticks'), ['ticks', 'numbers', 'none'] as const, 'ticks');
    const slotLight = SLOT_LIGHTS[str(p, 'slotLight', 'none')];
    const fader = (x: number, y: number): FaderPrim => ({
      id: 'tempo', kind: 'fader', x, y, role: 'tempo', legend: ctx.base === 'turntable' ? 'PITCH' : 'TEMPO', legendPos: 'above',
      travel, orientation: horizontal ? 'horizontal' : 'vertical', cap: 'tempo',
      tech: oneOf(str(p, 'tech', 'conductive-plastic'), TECH, 'conductive-plastic'),
      centerDetent: bool(p, 'detent'), value: 0.5, scale: scaleKind !== 'none', capColor: colorOr(p, 'capColor'),
      ...(scaleKind === 'numbers' ? { scaleNumbers: 'tempo' as const } : {}), ...(slotLight ? { slotLight } : {}),
    });
    const mk = {
      range: (x: number, y: number) => btn('tempo-range', x, y, BW, BH, { role: 'tempo-range', legend: 'RANGE' }),
      key: (x: number, y: number) => btn('keylock', x, y, BW, BH, { role: 'keylock', legend: 'KEY LOCK', color: '#ff3b30' }),
      reset: (x: number, y: number) => btn('tempo-reset', x, y, BW, BH, { role: 'custom', legend: 'RESET', color: '#2bff6a' }),
      minus: (x: number, y: number) => btn('bend-minus', x, y, SW, BH, { role: 'pitch-bend-minus', legend: '-', icon: 'minus', led: 'none' }),
      plus: (x: number, y: number) => btn('bend-plus', x, y, SW, BH, { role: 'pitch-bend-plus', legend: '+', icon: 'plus', led: 'none' }),
    };
    const prims: Primitive[] = [];

    if (encoder) {
      // round 13: an endless tempo knob (push = back to the track's own tempo), its helper buttons in a row above it
      // and the bend pair below, as on controllers without pitch faders
      const D = 16;
      const knob: EncoderPrim = { id: 'tempo', kind: 'encoder', x: 0, y: 0, diameter: D, height: 14, push: true, stepped: true, cap: 'soft-touch', role: 'tempo', legend: ctx.base === 'turntable' ? 'PITCH' : 'TEMPO', legendPos: 'above' };
      const row: Array<{ w: number; make: (x: number, y: number) => Primitive }> = [];
      if (hasRange) row.push({ w: BW, make: mk.range });
      if (keylock) row.push({ w: BW, make: mk.key });
      if (reset) row.push({ w: BW, make: mk.reset });
      const total = row.reduce((a, r) => a + r.w, 0) + Math.max(0, row.length - 1) * GAP;
      let x = -total / 2;
      for (const r of row) { prims.push(r.make(x + r.w / 2, BH / 2)); x += r.w + GAP; }
      const ky = (row.length ? BH + GAP : 0) + LEG + D / 2;
      prims.push({ ...knob, y: ky });
      if (bend) prims.push(mk.minus(-(SW + GAP) / 2, ky + D / 2 + GAP + BH / 2), mk.plus((SW + GAP) / 2, ky + D / 2 + GAP + BH / 2));
    } else if (!horizontal) {
      // club player column: range and key lock above the slot, reset and the bend pair below it
      let y = 0;
      if (hasRange) { prims.push(mk.range(0, y + BH / 2)); y += BH + GAP; }
      if (keylock) { prims.push(mk.key(0, y + BH / 2)); y += BH + GAP; }
      y += LEG;
      prims.push(fader(0, y + len / 2));
      y += len + GAP + 1;
      if (reset) { prims.push(mk.reset(0, y + BH / 2)); y += BH + GAP; }
      if (bend) prims.push(mk.minus(-(SW + GAP) / 2, y + BH / 2), mk.plus((SW + GAP) / 2, y + BH / 2));
    } else {
      // lying down: slower to the left, faster to the right, helper buttons in one row above
      prims.push(fader(0, 0));
      const row: Array<{ w: number; make: (x: number, y: number) => Primitive }> = [];
      if (bend) row.push({ w: SW, make: mk.minus });
      if (hasRange) row.push({ w: BW, make: mk.range });
      if (keylock) row.push({ w: BW, make: mk.key });
      if (reset) row.push({ w: BW, make: mk.reset });
      if (bend) row.push({ w: SW, make: mk.plus });
      const total = row.reduce((a, r) => a + r.w, 0) + Math.max(0, row.length - 1) * GAP;
      const y = -(FADER_BODY / 2 + 4 + LEG + GAP + BH / 2);
      let x = -total / 2;
      for (const r of row) { prims.push(r.make(x + r.w / 2, y)); x += r.w + GAP; }
    }

    const provides: Capability[] = ['deck.tempo'];
    if (keylock) provides.push('deck.keylock');
    if (bend) provides.push('deck.pitchBend');
    // symmetric in both directions, and slower/faster must never swap sides: not mirrored
    return finish(prims, provides, { ...ctx, mirrored: false });
  },
};
