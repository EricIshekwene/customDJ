import type { Capability, FaderPrim, ModuleDef } from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, toggle } from '../helpers';
import {
  FADER_TECHS, KNOB_CAPS, clamp, faderSizeParam, faderTechParam, finish, miniOf, hgroup, item, knobCapParam, knobColorParam, labelItem, pick, presetOr, vgroup,
} from './kit';
import type { Item } from './kit';

const EQ_BANDS: Record<string, Array<{ id: string; legend: string }>> = {
  '2': [{ id: 'eq-hi', legend: 'HI' }, { id: 'eq-low', legend: 'LOW' }],
  '3': [{ id: 'eq-hi', legend: 'HI' }, { id: 'eq-mid', legend: 'MID' }, { id: 'eq-low', legend: 'LOW' }],
  '4': [{ id: 'eq-hi', legend: 'HI' }, { id: 'eq-himid', legend: 'HI MID' }, { id: 'eq-lowmid', legend: 'LOW MID' }, { id: 'eq-low', legend: 'LOW' }],
  none: [],
  isolator: [{ id: 'eq-hi', legend: 'HI' }, { id: 'eq-mid', legend: 'MID' }, { id: 'eq-low', legend: 'LOW' }],
};

export const channelStrip: ModuleDef = {
  type: 'channel-strip',
  name: 'Channel strip',
  category: 'mixer',
  scope: 'channel',
  unique: true,
  blurb: 'One mixer channel from top to bottom: trim, EQ, filter, headphone cue and the volume fader.',
  origin: '4-channel club mixers',
  suggestedFor: ['mixer', 'controller'],
  params: [
    select('width', 'Strip width', 'Size', '44', [
      opt('28', 'Pocket (28 mm)', 'Pocket mixers and small controllers. Pair it with pocket knobs'),
      opt('38', 'Narrow (38 mm)', 'Fits four channels in a compact controller'),
      opt('44', 'Standard (44 mm)', 'Club mixer spacing'),
      opt('50', 'Wide (50 mm)', 'Extra finger room between channels'),
      opt('custom', 'Custom'),
    ], { help: 'How far apart neighbouring channels sit.' }),
    select('knobGap', 'Knob spacing', 'Size', 'normal', [
      opt('normal', 'Normal', 'Club mixer spacing: room for fingers between the knobs'),
      opt('compact', 'Compact', 'Knobs closer together, for small controllers. The strip gets about 30 mm shorter'),
    ], { level: 'advanced', help: 'How much room is left between the controls of the strip, front to back.' }),
    range('widthMm', 'Exact strip width', 'Size', 44, 18, 70, 1, 'mm', { visibleIf: { key: 'width', in: ['custom'] } }),
    select('knobSize', 'Knob size', 'Size', 'standard', [
      opt('standard', 'Standard', '15 mm EQ knobs, the club mixer size'),
      opt('pocket', 'Pocket', '12 mm knobs and a small cue key, for small controllers and pocket mixers'),
      opt('large', 'Large', 'Bigger knobs all round, for rotary mixers'),
    ], { help: 'How big the knobs of the strip are.' }),
    select('eq', 'EQ', 'Layout', '3', [
      opt('none', 'No EQ', 'Level only: tone is shaped somewhere else, as on some rotary and scratch mixers'),
      opt('2', '2-band', 'High and low only'),
      opt('3', '3-band', 'High, mid, low: the standard'),
      opt('4', '4-band', 'Two mids for surgical mixing'),
      opt('isolator', '3-band isolator', 'Bigger knobs that cut each band to silence'),
    ], { help: 'How many tone knobs each channel gets.' }),
    toggle('trim', 'Trim knob', 'Layout', true, { help: 'Matches the loudness of quiet and loud tracks before the fader.' }),
    toggle('filter', 'Filter knob', 'Layout', true, { help: 'One big knob: left cuts the highs, right cuts the lows.' }),
    select('secondKnob', 'Second large knob', 'Layout', 'none', [
      opt('none', 'None'),
      opt('colour', 'Colour effect', 'A second big knob under the filter for a one-knob effect such as echo or noise'),
      opt('fx', 'Effect amount', 'A big knob that sets how much of the effect this channel gets'),
    ], { help: 'Some mixers give every channel two big knobs: one filter and one effect.' }),
    select('sends', 'Send knobs', 'Layout', '0', [
      opt('0', 'None'), opt('1', 'One', 'How much of this channel goes to the effects'), opt('2', 'Two', 'Two effect sends, as on rotary and studio-style mixers'),
    ], { help: 'Small knobs that send part of the channel to an effect.' }),
    toggle('filterRing', 'Filter light ring', 'Extras', false, { help: 'A ring of light around the filter knob that shows when it is off centre.', visibleIf: { key: 'filter', in: [true] } }),
    toggle('cue', 'Headphone cue button', 'Layout', true, { help: 'Sends this channel to your headphones.' }),
    select('cueStyle', 'Cue buttons', 'Layout', 'single', [
      opt('single', 'One', 'One cue button per channel'),
      opt('ab', 'A and B', 'Two cue buttons, for mixers with two headphone mixes (two DJs)'),
    ], { level: 'advanced', visibleIf: { key: 'cue', in: [true] } }),
    select('level', 'Volume control', 'Layout', 'fader', [
      opt('fader', 'Line fader', 'Slide up and down, the standard'),
      opt('rotary', 'Rotary knob', 'A big volume knob for long, smooth blends'),
      opt('none', 'None (knobs only)', 'No volume control here: the faders sit on another panel, in a fader bank with the channel volumes job'),
    ]),
    select('travel', 'Fader length', 'Size', '60', [
      opt('30', '30 mm', 'Very short, pocket units'),
      opt('45', '45 mm', 'Short, quick cuts'),
      opt('60', '60 mm', 'Club standard'),
      opt('100', '100 mm', 'Long throw, studio style'),
      opt('custom', 'Custom'),
    ], { help: 'How far the volume fader travels.', visibleIf: { key: 'level', in: ['fader'] } }),
    range('travelMm', 'Exact fader travel', 'Size', 60, 20, 100, 1, 'mm', { visibleIf: { key: 'travel', in: ['custom'] } }),
    { ...faderSizeParam(), visibleIf: { key: 'level', in: ['fader'] } },
    select('meter', 'Level meter', 'Extras', '10', [
      opt('none', 'None'),
      opt('5', '5 LEDs'),
      opt('10', '10 LEDs'),
      opt('15', '15 LEDs', 'Fine resolution for precise gain staging'),
    ], { help: 'A column of LEDs that shows how loud this channel is.' }),
    toggle('inputSelect', 'Input switch', 'Extras', false, { help: 'Switches the channel between sources, for example deck or turntable.' }),
    toggle('xfAssign', 'Crossfader assign switch', 'Extras', false, { help: 'Puts the channel on side A or B of the crossfader, or bypasses it.' }),
    toggle('fxAssign', 'FX assign button', 'Extras', false, { help: 'Sends this channel to the effects section.' }),
    select('faderCap', 'Fader cap', 'Feel', 'line', [
      opt('line', 'Standard'), opt('fat', 'Fat', 'Wide cap, easy to grab'), opt('slim', 'Slim', 'Narrow cap for fingertip moves'),
    ], { level: 'advanced' }),
    faderTechParam('faderTech', 'Fader type', 'conductive-plastic'),
    knobCapParam(),
    knobColorParam(),
    toggle('tickRing', 'Printed tick marks', 'Look', false, { help: 'A ring of small printed marks around each knob.' }),
    color('pointer', 'Pointer line colour', 'Look', { help: 'The line on each cap that shows where the knob points. Leave empty for white.' }),
    color('faderCapColor', 'Fader cap colour'),
  ],
  layout(p, ctx) {
    const width = presetOr(p, 'width', 'widthMm', 44, 18, 70);
    const ks = pick(p, 'knobSize', ['standard', 'pocket', 'large'] as const, 'standard');
    const pocket = ks === 'pocket'; const big = ks === 'large';
    // [diameter, height] of each knob class at this knob size
    const K = pocket
      ? { trim: [10, 9], eq: [12, 10], iso: [14, 11], filter: [14, 11], send: [10, 9] }
      : big ? { trim: [15, 14], eq: [18, 15], iso: [26, 18], filter: [26, 18], send: [13, 13] }
        : { trim: [13, 13], eq: [15, 14], iso: [20, 16], filter: [22, 16], send: [11, 11] };
    const look = { ...(bool(p, 'tickRing') ? { tickRing: true } : {}), ...(colorOr(p, 'pointer') ? { pointer: colorOr(p, 'pointer') } : {}) };
    const eq = pick(p, 'eq', ['none', '2', '3', '4', 'isolator'] as const, '3');
    const cap = pick(p, 'knobCap', KNOB_CAPS, 'soft-touch');
    const knobColor = colorOr(p, 'knobColor');
    const level = pick(p, 'level', ['fader', 'rotary', 'none'] as const, 'fader');
    const rotary = level === 'rotary';
    const travel = presetOr(p, 'travel', 'travelMm', 60, 20, 100);
    const segs = str(p, 'meter', '10') === 'none' ? 0 : clamp(num(p, 'meter', 10), 3, 30);
    const provides: Capability[] = level === 'none' ? [] : ['mix.channelFader'];
    const rows: Item[] = [labelItem('title', ctx.channel ? `CH ${ctx.channel}` : 'CH')];

    if (bool(p, 'inputSelect')) {
      rows.push(item({ id: 'input', kind: 'switch', style: 'toggle', positions: 2, w: 8, h: 14, role: 'input-select', legend: 'INPUT' }));
    }
    if (bool(p, 'trim', true)) {
      provides.push('mix.trim');
      rows.push(item({ id: 'trim', kind: 'knob', diameter: K.trim[0], height: K.trim[1], cap, detent: false, value: 0.55, color: knobColor, role: 'trim', legend: 'TRIM', ...look }));
    }
    if (eq !== 'none') provides.push('mix.eq');
    const iso = eq === 'isolator';
    for (const band of EQ_BANDS[eq]) {
      rows.push(item({
        id: band.id, kind: 'knob', diameter: iso ? K.iso[0] : K.eq[0], height: iso ? K.iso[1] : K.eq[1], cap, detent: true, value: 0.5,
        color: knobColor, role: band.id, legend: band.legend, ...look,
      }));
    }
    const sends = Math.round(clamp(num(p, 'sends', 0), 0, 2));
    for (let i = 1; i <= sends; i++) {
      rows.push(item({ id: `send-${i}`, kind: 'knob', diameter: K.send[0], height: K.send[1], cap, detent: false, value: 0.2, color: knobColor, role: 'fx-depth', legend: sends > 1 ? `SEND ${i}` : 'SEND', ...look }));
    }
    if (sends > 0) provides.push('mix.fxAssign');
    if (bool(p, 'filter', true)) {
      provides.push('mix.filter');
      rows.push(item({
        id: 'filter', kind: 'knob', diameter: K.filter[0], height: K.filter[1], cap: cap === 'soft-touch' || cap === 'slim' ? 'fat' : cap, detent: true, value: 0.5,
        color: knobColor, ledRing: bool(p, 'filterRing'), role: 'filter', legend: 'FILTER', ...look,
      }));
    }
    const second = pick(p, 'secondKnob', ['none', 'colour', 'fx'] as const, 'none');
    if (second !== 'none') {
      provides.push(second === 'colour' ? 'fx.colorFx' : 'mix.fxAssign');
      rows.push(item({
        id: 'second', kind: 'knob', diameter: K.filter[0], height: K.filter[1], cap: cap === 'soft-touch' || cap === 'slim' ? 'fat' : cap, detent: second === 'colour', value: second === 'colour' ? 0.5 : 0.3,
        color: knobColor, role: second === 'colour' ? 'fx-param-1' : 'fx-depth', legend: second === 'colour' ? 'COLOR' : 'FX', ...look,
      }));
    }
    if (bool(p, 'cue', true)) {
      provides.push('mix.cue');
      const cw = pocket ? 14 : 22; const ch = pocket ? 9 : 13;
      if (str(p, 'cueStyle', 'single') === 'ab') {
        const half = Math.max(8, Math.min(cw, (width - 12 - 3) / 2));
        rows.push(hgroup(['A', 'B'].map((side, i) => item({
          id: i === 0 ? 'cue' : 'cue-b', kind: 'button', w: half, h: ch, shape: 'rect', style: 'rubber', led: 'single', lit: i === 0 && ctx.channel === 1,
          role: 'cue-select', legend: `CUE ${side}`, legendPos: 'on',
        })), 3));
      } else {
        rows.push(item({
          id: 'cue', kind: 'button', w: cw, h: ch, shape: 'rect', style: 'rubber', led: 'single', lit: ctx.channel === 1,
          icon: 'headphones', role: 'cue-select', legend: 'CUE', legendPos: 'on',
        }));
      }
    }
    if (bool(p, 'fxAssign')) {
      provides.push('mix.fxAssign');
      rows.push(item({ id: 'fx-assign', kind: 'button', w: 18, h: 10, shape: 'rect', style: 'rubber', led: 'single', role: 'fx-assign', legend: 'FX', legendPos: 'on' }));
    }
    if (bool(p, 'xfAssign')) {
      provides.push('mix.crossfaderAssign');
      rows.push(item({ id: 'xf-assign', kind: 'switch', style: 'slide', positions: 3, w: 14, h: 6, role: 'xfader-assign', legend: 'A THRU B' }));
    }

    if (segs > 0 && level !== 'none') provides.push('mix.meter');
    if (level === 'none') {
      // knobs only: the volume fader lives elsewhere (a fader bank with the channel volumes job)
    } else if (rotary) {
      const inner = width - 12;
      if (segs > 0) {
        rows.push(item({ id: 'meter', kind: 'meter', segments: segs, w: inner, h: 5, orientation: 'horizontal', stereo: false, role: 'meter-channel', legendPos: 'none' }));
      }
      rows.push(item({
        id: 'volume', kind: 'knob', diameter: Math.min(34, inner), height: 20, cap: cap === 'pointer' ? 'pointer' : cap === 'aluminum' ? 'aluminum' : 'fat',
        detent: false, value: 0.7, color: knobColor, role: 'channel-fader', legend: 'LEVEL',
      }));
    } else {
      const fader = item({
        id: 'fader', kind: 'fader', travel, orientation: 'vertical', cap: pick(p, 'faderCap', ['line', 'fat', 'slim'] as const, 'line') as FaderPrim['cap'],
        tech: pick(p, 'faderTech', FADER_TECHS, 'conductive-plastic'), value: 0.75, scale: true, capColor: colorOr(p, 'faderCapColor'),
        role: 'channel-fader', legendPos: 'none', ...miniOf(p),
      });
      // a pocket strip is too narrow for a meter beside the fader: it lies across the strip above the fader instead
      const across = pocket && width < 36;
      if (across && segs > 0) {
        rows.push(item({ id: 'meter', kind: 'meter', segments: segs, w: Math.max(12, width - 12), h: 4, orientation: 'horizontal', stereo: false, role: 'meter-channel', legendPos: 'none' }));
      }
      const meter = segs > 0 && !across && item({
        id: 'meter', kind: 'meter', segments: segs, w: width < 40 ? 4 : 5, h: travel + 10, orientation: 'vertical', stereo: false,
        role: 'meter-channel', legendPos: 'none',
      });
      rows.push(hgroup([fader, meter], fader.w < 16 ? 3 : 4));
    }
    return finish(vgroup(rows, pocket ? 3 : str(p, 'knobGap', 'normal') === 'compact' ? 4 : 8), provides, ctx, { minW: width });
  },
};
