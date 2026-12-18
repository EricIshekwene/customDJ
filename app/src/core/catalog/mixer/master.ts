import type { Capability, ModuleDef } from '../../types';
import { bool, colorOr, num, opt, range, select, str, toggle } from '../helpers';
import { KNOB_CAPS, clamp, finish, hgroup, item, knobCapParam, knobColorParam, labelItem, meterColourOf, meterColourParam, pick, vgroup, widen } from './kit';
import type { Item } from './kit';

/* ------------------------------------------------------------------ */
/* master: the output section                                           */
/* ------------------------------------------------------------------ */

export const master: ModuleDef = {
  type: 'master',
  name: 'Master & headphones',
  category: 'mixer',
  scope: 'global',
  unique: true,
  blurb: 'The output section: how loud the room, the booth monitors and your headphones are.',
  origin: '4-channel club mixers',
  suggestedFor: ['mixer', 'controller'],
  params: [
    select('layout', 'Layout', 'Layout', 'column', [
      opt('column', 'Column', 'Knobs stacked down the side, club mixer style'),
      opt('row', 'Row', 'Knobs side by side along the top, controller style'),
    ]),
    toggle('booth', 'Booth level knob', 'Layout', true, { help: 'A separate volume for the monitor speakers next to you.' }),
    toggle('phonesMix', 'Headphone mix knob', 'Layout', true, { help: 'Blends the cued track with the master in your headphones.' }),
    toggle('masterCue', 'Master cue button', 'Layout', true, { help: 'Lets you hear the main output in your headphones.' }),
    toggle('meter', 'Master level meter', 'Extras', true, { help: 'Stereo LED meter for the main output, so you can stay out of the red.' }),
    select('meterSegments', 'Meter LEDs', 'Extras', '12', [opt('10', '10 per side'), opt('12', '12 per side'), opt('15', '15 per side')],
      { level: 'advanced', visibleIf: { key: 'meter', in: [true] } }),
    select('knobSize', 'Knob size', 'Size', 'standard', [opt('standard', 'Standard (15 mm, 18 mm master)'), opt('pocket', 'Pocket (10 mm, 12 mm master)', 'Small knobs for pocket mixers and small controllers')]),
    knobCapParam(),
    knobColorParam(),
  ],
  layout(p, ctx) {
    const cap = pick(p, 'knobCap', KNOB_CAPS, 'soft-touch');
    const knobColor = colorOr(p, 'knobColor');
    const pocket = str(p, 'knobSize', 'standard') === 'pocket';
    const kd = pocket ? 10 : 15; const kh = pocket ? 9 : 14;
    const row = str(p, 'layout', 'column') === 'row';
    const provides: Capability[] = ['mix.masterLevel', 'mix.headphoneLevel'];
    const controls: Item[] = [
      item({ id: 'master', kind: 'knob', diameter: pocket ? 12 : 18, height: pocket ? 10 : 15, cap, detent: false, value: 0.7, color: knobColor, role: 'master-level', legend: 'MASTER' }),
    ];
    if (bool(p, 'booth', true)) {
      provides.push('mix.boothLevel');
      controls.push(item({ id: 'booth', kind: 'knob', diameter: kd, height: kh, cap, detent: false, value: 0.6, color: knobColor, role: 'booth-level', legend: 'BOOTH' }));
    }
    if (bool(p, 'masterCue', true)) {
      controls.push(item({
        id: 'master-cue', kind: 'button', w: pocket ? 14 : 22, h: pocket ? 9 : 13, shape: 'rect', style: 'rubber', led: 'single', icon: 'headphones',
        role: 'cue-select', legend: 'CUE', legendPos: 'on',
      }));
    }
    if (bool(p, 'phonesMix', true)) {
      provides.push('mix.headphoneMix');
      controls.push(item({ id: 'phones-mix', kind: 'knob', diameter: kd, height: kh, cap, detent: true, value: 0.5, color: knobColor, role: 'phones-mix', legend: 'MIX' }));
    }
    controls.push(item({ id: 'phones', kind: 'knob', diameter: kd, height: kh, cap, detent: false, value: 0.55, color: knobColor, role: 'phones-level', legend: 'PHONES' }));

    const hasMeter = bool(p, 'meter', true);
    const segs = clamp(num(p, 'meterSegments', 12), 5, 30);
    if (hasMeter) provides.push('mix.masterMeter');
    if (row) {
      const knobs = hgroup(controls, pocket ? 4 : 6, pocket ? 16 : 24);
      const meter = hasMeter && item({
        id: 'meter', kind: 'meter', segments: segs, w: Math.max(knobs.w, segs * 5), h: 10, orientation: 'horizontal', stereo: true,
        role: 'meter-master', legendPos: 'none',
      });
      return finish(vgroup([meter, knobs], 8), provides, ctx);
    }
    const column = widen(vgroup(controls, pocket ? 4 : 8), pocket ? 16 : 24);
    const meter = hasMeter && item({
      id: 'meter', kind: 'meter', segments: segs, w: 12, h: Math.max(column.h, segs * 4), orientation: 'vertical', stereo: true,
      role: 'meter-master', legendPos: 'none',
    });
    return finish(hgroup([column, meter], 6), provides, ctx);
  },
};

/* ------------------------------------------------------------------ */
/* mic                                                                  */
/* ------------------------------------------------------------------ */

export const mic: ModuleDef = {
  type: 'mic',
  name: 'Microphone',
  category: 'mixer',
  scope: 'global',
  unique: false,
  blurb: 'Mic controls for MCs and announcements: level, tone and an on/off button.',
  origin: '4-channel club mixers',
  suggestedFor: ['mixer', 'controller'],
  faces: ['top', 'front'],
  params: [
    select('mics', 'Microphones', 'Layout', '1', [opt('1', 'One mic'), opt('2', 'Two mics', 'A level knob for each, shared tone knobs')]),
    toggle('eq', '2-band EQ', 'Layout', true, { help: 'High and low tone knobs to keep a voice clear and free of rumble.' }),
    toggle('onButton', 'On / talkover button', 'Layout', true, { help: 'Turns the mic on; talkover dips the music while you speak.' }),
    select('layout', 'Layout', 'Layout', 'column', [
      opt('column', 'Column', 'Stacked down the side, club mixer style'),
      opt('row', 'Row', 'Side by side, controller style. Use this on the front lip'),
    ]),
    select('knobSize', 'Knob size', 'Size', 'standard', [opt('standard', 'Standard (13 mm)'), opt('pocket', 'Pocket (10 mm)', 'Small knobs for pocket gear and a low front lip')]),
    knobCapParam(),
    knobColorParam(),
  ],
  layout(p, ctx) {
    const cap = pick(p, 'knobCap', KNOB_CAPS, 'soft-touch');
    const knobColor = colorOr(p, 'knobColor');
    const pocket = str(p, 'knobSize', 'standard') === 'pocket';
    const kd = pocket ? 10 : 13; const kh = pocket ? 9 : 13;
    const two = str(p, 'mics', '1') === '2';
    const provides: Capability[] = ['mix.micLevel'];
    const controls: Item[] = [];
    if (bool(p, 'onButton', true)) {
      controls.push(item({
        id: 'on', kind: 'button', w: pocket ? 14 : 22, h: pocket ? 9 : 12, shape: 'rect', style: 'rubber', led: 'single', icon: 'mic',
        role: 'mic-on', legend: 'MIC', legendPos: 'on',
      }));
    }
    controls.push(item({ id: 'level-1', kind: 'knob', diameter: kd, height: kh, cap, detent: false, value: 0.45, color: knobColor, role: 'mic-level', legend: two ? 'MIC 1' : 'LEVEL' }));
    if (two) {
      controls.push(item({ id: 'level-2', kind: 'knob', diameter: kd, height: kh, cap, detent: false, value: 0.3, color: knobColor, role: 'mic-level', legend: 'MIC 2' }));
    }
    if (bool(p, 'eq', true)) {
      provides.push('mix.micEq');
      controls.push(
        item({ id: 'eq-hi', kind: 'knob', diameter: kd, height: kh, cap, detent: true, value: 0.5, color: knobColor, role: 'mic-eq-hi', legend: 'HI' }),
        item({ id: 'eq-low', kind: 'knob', diameter: kd, height: kh, cap, detent: true, value: 0.5, color: knobColor, role: 'mic-eq-low', legend: 'LOW' }),
      );
    }
    const root = str(p, 'layout', 'column') === 'row' ? hgroup(controls, pocket ? 4 : 6, pocket ? 16 : 22) : widen(vgroup(controls, pocket ? 5 : 8), pocket ? 16 : 22);
    return finish(root, provides, ctx);
  },
};

/* ------------------------------------------------------------------ */
/* master-meter: standalone stereo LED meter                            */
/* ------------------------------------------------------------------ */

export const masterMeter: ModuleDef = {
  type: 'master-meter',
  name: 'Master level meter',
  category: 'mixer',
  scope: 'global',
  unique: false,
  blurb: 'A stereo LED meter that shows how hot the main output is.',
  origin: '4-channel club mixers',
  suggestedFor: ['mixer', 'controller'],
  params: [
    select('segments', 'LEDs per side', 'Size', '12', [
      opt('10', '10'), opt('12', '12'), opt('15', '15'), opt('24', '24', 'Studio-grade resolution'),
    ], { help: 'More LEDs show the level in finer steps.' }),
    select('orientation', 'Direction', 'Layout', 'vertical', [opt('vertical', 'Vertical'), opt('horizontal', 'Horizontal')]),
    toggle('title', 'Printed title', 'Look', true, { help: 'Prints MASTER next to the meter.' }),
    range('pitch', 'LED spacing', 'Size', 5, 3, 7, 0.5, 'mm', { help: 'Distance from one LED to the next. It sets the length of the meter.' }),
    meterColourParam(),
  ],
  layout(p, ctx) {
    const segs = clamp(num(p, 'segments', 12), 3, 40);
    const len = segs * clamp(num(p, 'pitch', 5), 3, 7);
    const vertical = str(p, 'orientation', 'vertical') !== 'horizontal';
    const meter = item({
      id: 'meter', kind: 'meter', segments: segs, w: vertical ? 12 : len, h: vertical ? len : 12,
      orientation: vertical ? 'vertical' : 'horizontal', stereo: true, role: 'meter-master', legendPos: 'none', ...meterColourOf(p),
    });
    const root = vgroup([bool(p, 'title', true) && labelItem('title', 'MASTER', 2.5), meter], 2);
    return finish(root, ['mix.masterMeter'], ctx, { minW: bool(p, 'title', true) ? 30 : 0 });
  },
};
