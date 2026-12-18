/**
 * Single controls: the low-level layer. One primitive per module, so a DJ can drop a lone button,
 * knob or fader anywhere on the faceplate and give it a job.
 *
 * The defs are global scope, but a job that belongs to a deck provides the matching `deck.*`
 * capability and a job that belongs to a mixer channel provides the per-channel `mix.*` one.
 * resolveBuild routes each capability by its own level, so the control counts for the deck /
 * channel it is assigned to (placed.deck / placed.channel, default 1).
 */
import type {
  ButtonPrim, Capability, FaderPrim, LayoutContext, ModuleDef, ModuleLayout, ParamDef, ParamOption, Params, ScreenPrim, SwitchPrim,
} from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, text, toggle } from '../helpers';
import { FADER_TECHS, KNOB_CAPS, clamp, faderSizeParam, faderTechParam, finish, item, knobCapParam, meterColourOf, meterColourParam, miniOf, pick, presetOr } from './kit';
import type { Draft } from './kit';
import { panelSize } from './browse';

interface Fn { value: string; label: string; role: string; legend: string; provides?: Capability[]; hint?: string; icon?: ButtonPrim['icon'] }

const fnParams = (fns: Fn[]): ParamDef[] => [
  select('function', 'Job', 'Layout', fns[0].value, fns.map((f): ParamOption => opt(f.value, f.label, f.hint)),
    { help: 'What this control does. Deck and channel jobs count for the deck or channel you assign it to. Pick Custom to map it yourself in your DJ software.' }),
  text('legend', 'Printed label', 'Look', '', { help: 'Leave empty to print the standard label for the chosen job.', level: 'basic' }),
];
const fnOf = (p: Params, fns: Fn[]): Fn => fns.find((f) => f.value === str(p, 'function', fns[0].value)) ?? fns[0];
const legendOf = (p: Params, f: Fn): string | undefined => (str(p, 'legend').trim().slice(0, 14).toUpperCase() || f.legend || undefined);
/** round 8: a second, smaller legend line (the job with SHIFT held) and its ink colour */
const legend2Params = (): ParamDef[] => [
  text('legend2', 'Second label line', 'Look', '', { help: 'A smaller second word under the label, for example what the control does while you hold SHIFT.' }),
  color('legend2Color', 'Second line colour', 'Look', { help: 'The ink colour of the second line (orange on many decks). Leave empty to use the label colour of the build.' }),
];
const legend2Of = (p: Params): { legend2?: string; legend2Color?: string } => {
  const second = str(p, 'legend2').trim().slice(0, 14).toUpperCase();
  return second ? { legend2: second, ...(colorOr(p, 'legend2Color') ? { legend2Color: colorOr(p, 'legend2Color') } : {}) } : {};
};
const SLOT_LIGHTS: Record<string, string> = { white: '#f2f4f8', blue: '#3b9dff', red: '#ff3b30', green: '#2bff6a', accent: 'accent' };

const single = (d: Draft, f: Fn, ctx: LayoutContext): ModuleLayout => finish(item(d), f.provides ?? [], ctx, { mirror: false });

const base = { category: 'single', scope: 'global', unique: false, suggestedFor: ['controller', 'mixer', 'player'] } as const;

/* ---------- button ---------- */
const BUTTON_FNS: Fn[] = [
  { value: 'custom', label: 'Custom', role: 'custom', legend: '' },
  { value: 'play', label: 'Play / Pause', role: 'play', legend: '', icon: 'play-pause', provides: ['deck.play'] },
  { value: 'cue', label: 'Cue', role: 'cue', legend: 'CUE', icon: 'cue', provides: ['deck.cue'] },
  { value: 'sync', label: 'Sync', role: 'sync', legend: 'SYNC', icon: 'sync', provides: ['deck.sync'] },
  { value: 'shift', label: 'Shift', role: 'shift', legend: 'SHIFT', icon: 'shift', provides: ['deck.shift'] },
  { value: 'loop', label: 'Loop', role: 'loop-auto', legend: 'LOOP', icon: 'loop', provides: ['deck.loop'] },
  { value: 'censor', label: 'Censor', role: 'censor', legend: 'CENSOR', provides: ['deck.censor'], hint: 'Plays backwards while held to hide a word' },
  { value: 'slip', label: 'Slip', role: 'slip', legend: 'SLIP', provides: ['deck.slip'], hint: 'The track keeps running underneath while you scratch or loop' },
  { value: 'sampler', label: 'Sampler trigger', role: 'custom', legend: 'SAMPLE', hint: 'Fires a one-shot: horn, drop, jingle' },
  { value: 'load', label: 'Load', role: 'load', legend: 'LOAD', icon: 'load', provides: ['deck.load', 'browse.load'] },
  { value: 'back', label: 'Back', role: 'back', legend: 'BACK', icon: 'back' },
  { value: 'view', label: 'View', role: 'view', legend: 'VIEW', provides: ['browse.view'] },
  { value: 'tap', label: 'Tap tempo', role: 'custom', legend: 'TAP', hint: 'Tap along to set the beat for effects' },
  { value: 'fx-on', label: 'FX on / off', role: 'fx-on', legend: 'FX', provides: ['fx.unit'] },
  { value: 'mic-on', label: 'Mic on / off', role: 'mic-on', legend: 'MIC', icon: 'mic' },
  { value: 'headphone-cue', label: 'Headphone cue', role: 'cue-select', legend: 'CUE', icon: 'headphones', provides: ['mix.cue'] },
];
const BUTTON_SIZES: Record<string, [number, number]> = { mini: [10, 10], small: [12, 8], standard: [22, 13], large: [30, 30], 'big-square': [36, 36] };
/** walls a small single control may sit on: the top plate or the front lip (mic and headphone knobs live there on big controllers) */
const TOP_FRONT: Array<'top' | 'front' | 'rear'> = ['top', 'front'];

const singleButton: ModuleDef = {
  ...base, type: 'single-button', name: 'Single button', suggestedFor: [...base.suggestedFor], faces: TOP_FRONT,
  blurb: 'One button you can put anywhere and give any job, from play to a sampler shot.',
  origin: 'Performance controllers',
  params: [
    ...fnParams(BUTTON_FNS),
    select('size', 'Size', 'Size', 'standard', [
      opt('mini', 'Mini (10 × 10 mm)', 'Pocket gear: a fingertip key'), opt('small', 'Small (12 × 8 mm)', 'Low-profile helper button'), opt('standard', 'Standard (22 × 13 mm)'),
      opt('large', 'Large (30 × 30 mm)', 'Transport size, hard to miss'), opt('big-square', 'Big square (36 × 36 mm)', 'The START/STOP key of a motorized deck, with a lit frame'), opt('custom', 'Custom'),
    ]),
    range('w', 'Exact width', 'Size', 22, 6, 60, 0.5, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    range('h', 'Exact height', 'Size', 13, 6, 60, 0.5, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    select('shape', 'Shape', 'Look', 'rect', [opt('rect', 'Rectangle'), opt('round', 'Round'), opt('pill', 'Pill')]),
    select('style', 'Feel', 'Feel', 'rubber', [
      opt('rubber', 'Soft rubber', 'Quiet and cushioned'), opt('hard', 'Hard click', 'Firm click you can feel, club player style'),
      opt('tact', 'Low-profile', 'Small and flat'), opt('arcade', 'Arcade', 'Big concave button built for hammering'),
      opt('backlit', 'Backlit key', 'A hard key that glows evenly from behind, white or blue like club gear'),
      opt('edge-lit', 'Edge-lit key', 'A dark key with a thin line of light round its edge'),
    ]),
    select('led', 'Light', 'Look', 'single', [opt('none', 'None'), opt('single', 'One colour'), opt('rgb', 'Full colour')]),
    color('ledColor', 'Light colour'),
    color('glow', 'Backlight colour', 'Look', { visibleIf: { key: 'style', in: ['backlit', 'edge-lit'] }, help: 'The glow of a backlit or edge-lit key. Leave empty for white.' }),
    ...legend2Params(),
  ],
  layout(p, ctx) {
    const f = fnOf(p, BUTTON_FNS);
    const size = str(p, 'size', 'standard');
    const [pw, ph] = BUTTON_SIZES[size] ?? [clamp(num(p, 'w', 22), 6, 60), clamp(num(p, 'h', 13), 6, 60)];
    const shape = pick(p, 'shape', ['rect', 'round', 'pill'] as const, 'rect');
    const side = Math.min(pw, ph);
    const w = shape === 'round' ? side : pw;
    const h = shape === 'round' ? side : ph;
    const legend = legendOf(p, f);
    const style0 = pick(p, 'style', ['rubber', 'hard', 'tact', 'arcade', 'backlit', 'edge-lit'] as const, 'rubber');
    const edge = style0 === 'edge-lit';
    const style = edge ? 'hard' : style0;
    const second = legend2Of(p);
    const key = item({
      id: 'button', kind: 'button', w, h, shape, style,
      ...(style === 'backlit' || edge ? { glow: colorOr(p, 'glow') ?? colorOr(p, 'ledColor') ?? '#f2f4f8' } : {}), ...(size === 'big-square' ? { size: 'large' as const } : {}),
      ...(edge ? { edgeLit: true } : {}),
      // a backlit or edge-lit key always glows: that is what it is
      led: pick(p, 'led', ['none', 'single', 'rgb'] as const, 'single'), color: colorOr(p, 'ledColor'), lit: f.value === 'play' || style === 'backlit' || edge,
      icon: f.icon, role: f.role, legend, legendPos: w >= 16 && h >= 9 ? 'on' : 'above', ...second,
    });
    // a second line under a key whose first legend is on the cap needs its own room below
    const below = second.legend2 && w >= 16 && h >= 9;
    return finish(below ? { ...key, h: key.h + 7, make: (x, y) => key.make(x, y - 3.5) } : key, f.provides ?? [], ctx, { mirror: false });
  },
};

/* ---------- pad ---------- */
const PAD_FNS: Fn[] = [
  { value: 'custom', label: 'Custom', role: 'custom', legend: '' },
  { value: 'hotcue', label: 'Hot cue', role: 'hotcue-1', legend: 'HOT CUE', provides: ['deck.hotcues', 'deck.pads'], hint: 'Jumps to a saved spot in the track' },
  { value: 'sampler', label: 'Sampler', role: 'pad-1', legend: 'SAMPLE', provides: ['deck.sampler'] },
  { value: 'stem', label: 'Stem mute', role: 'stem-1', legend: 'STEM', provides: ['deck.stems'], hint: 'Drops the vocals, drums or bass in and out' },
  { value: 'roll', label: 'Loop roll', role: 'loop-auto', legend: 'ROLL', provides: ['deck.loop'] },
];
const singlePad: ModuleDef = {
  ...base, type: 'single-pad', name: 'Single pad', suggestedFor: [...base.suggestedFor],
  blurb: 'One performance pad for a favourite hot cue, sample or stem.',
  origin: 'Performance controllers',
  params: [
    ...fnParams(PAD_FNS),
    select('size', 'Size', 'Size', '26', [opt('22', 'Compact (22 mm)'), opt('26', 'Standard (26 mm)'), opt('30', 'Large (30 mm)', 'Drum-machine size'), opt('custom', 'Custom')]),
    range('sizeMm', 'Exact size', 'Size', 26, 10, 44, 0.5, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    select('material', 'Material', 'Feel', 'rubber', [
      opt('rubber', 'Rubber', 'Dark pad with a lit edge'), opt('translucent', 'Translucent', 'The whole pad glows'), opt('hard', 'Hard click', 'Clicky cap for precise cue juggling'),
    ]),
    toggle('velocity', 'Velocity sensitive', 'Feel', false, { help: 'Hit harder, play louder: for finger drumming.' }),
    select('led', 'Light', 'Look', 'rgb', [opt('none', 'None'), opt('single', 'One colour'), opt('rgb', 'Full colour (RGB)')]),
    color('ledColor', 'Light colour'),
  ],
  layout(p, ctx) {
    const f = fnOf(p, PAD_FNS);
    return single({
      id: 'pad', kind: 'pad', size: presetOr(p, 'size', 'sizeMm', 26, 10, 44), led: pick(p, 'led', ['none', 'single', 'rgb'] as const, 'rgb'),
      color: colorOr(p, 'ledColor'), velocity: bool(p, 'velocity'), material: pick(p, 'material', ['rubber', 'translucent', 'hard'] as const, 'rubber'),
      role: f.role, legend: legendOf(p, f),
    }, f, ctx);
  },
};

/* ---------- knob ---------- */
const KNOB_FNS: Array<Fn & { centre?: boolean }> = [
  { value: 'custom', label: 'Custom', role: 'custom', legend: '' },
  { value: 'filter', label: 'Filter', role: 'filter', legend: 'FILTER', centre: true, provides: ['mix.filter', 'fx.colorFx'] },
  { value: 'trim', label: 'Trim', role: 'trim', legend: 'TRIM', provides: ['mix.trim'] },
  { value: 'eq-hi', label: 'EQ high', role: 'eq-hi', legend: 'HI', centre: true, provides: ['mix.eq'] },
  { value: 'eq-mid', label: 'EQ mid', role: 'eq-mid', legend: 'MID', centre: true, provides: ['mix.eq'] },
  { value: 'eq-low', label: 'EQ low', role: 'eq-low', legend: 'LOW', centre: true, provides: ['mix.eq'] },
  { value: 'master', label: 'Master level', role: 'master-level', legend: 'MASTER', provides: ['mix.masterLevel'] },
  { value: 'booth', label: 'Booth level', role: 'booth-level', legend: 'BOOTH', provides: ['mix.boothLevel'] },
  { value: 'phones', label: 'Headphone level', role: 'phones-level', legend: 'PHONES', provides: ['mix.headphoneLevel'] },
  { value: 'phones-mix', label: 'Headphone cue / master mix', role: 'phones-mix', legend: 'MIX', centre: true, provides: ['mix.headphoneMix'] },
  { value: 'mic', label: 'Mic level', role: 'mic-level', legend: 'MIC', provides: ['mix.micLevel'] },
  { value: 'fx-depth', label: 'FX depth', role: 'fx-depth', legend: 'DEPTH', provides: ['fx.unit'] },
  { value: 'fx-param', label: 'FX parameter', role: 'fx-param-1', legend: 'FX', provides: ['fx.unit'] },
  { value: 'xfader-curve', label: 'Crossfader curve', role: 'xfader-curve', legend: 'CURVE' },
];
const singleKnob: ModuleDef = {
  ...base, type: 'single-knob', name: 'Single knob', suggestedFor: [...base.suggestedFor], faces: TOP_FRONT,
  blurb: 'One knob for whatever you reach for most: a filter, a level or an effect.',
  origin: '4-channel club mixers',
  params: [
    ...fnParams(KNOB_FNS),
    select('size', 'Size', 'Size', '15', [
      opt('11', 'Small (11 mm)', 'Pocket gear and trim knobs'), opt('15', 'Standard (15 mm)', 'EQ knob size'), opt('22', 'Large (22 mm)', 'Filter knob size'),
      opt('30', 'Extra large (30 mm)', 'Rotary mixer volume size'), opt('custom', 'Custom'),
    ]),
    range('diameter', 'Exact diameter', 'Size', 15, 6, 55, 0.5, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    knobCapParam(),
    toggle('detent', 'Centre click', 'Feel', false, { help: 'A notch you can feel at 12 o\'clock. EQ, filter and mix knobs always have one.' }),
    toggle('ledRing', 'Light ring', 'Extras', false),
    toggle('tickRing', 'Printed tick marks', 'Look', false, { help: 'A ring of small printed marks around the knob, so you can read its position.' }),
    toggle('tickNumbers', 'Numbers round the marks', 'Look', false, { visibleIf: { key: 'tickRing', in: [true] }, help: 'Prints 0 to 10 round the tick marks.' }),
    ...legend2Params(),
    color('pointer', 'Pointer line colour', 'Look', { help: 'The line on the cap that shows where the knob points. Leave empty for white.' }),
    color('knobColor', 'Knob colour'),
  ],
  layout(p, ctx) {
    const f = fnOf(p, KNOB_FNS) as Fn & { centre?: boolean };
    const d = presetOr(p, 'size', 'diameter', 15, 6, 55);
    return single({
      id: 'knob', kind: 'knob', diameter: d, height: Math.round(clamp(8 + d * 0.4, 11, 22)), cap: pick(p, 'knobCap', KNOB_CAPS, 'soft-touch'),
      detent: bool(p, 'detent') || Boolean(f.centre), value: f.centre ? 0.5 : 0.65, color: colorOr(p, 'knobColor'), ledRing: bool(p, 'ledRing'),
      ...(bool(p, 'tickRing') ? { tickRing: true, ...(bool(p, 'tickNumbers') ? { tickNumbers: true } : {}) } : {}), ...(colorOr(p, 'pointer') ? { pointer: colorOr(p, 'pointer') } : {}),
      role: f.role, legend: legendOf(p, f), ...(legendOf(p, f) ? legend2Of(p) : {}),
    }, f, ctx);
  },
};

/* ---------- encoder ---------- */
const ENCODER_FNS: Fn[] = [
  { value: 'custom', label: 'Custom', role: 'custom', legend: '' },
  { value: 'browse', label: 'Browse', role: 'browse', legend: 'BROWSE', provides: ['browse.encoder'] },
  { value: 'loop', label: 'Loop size', role: 'loop-auto', legend: 'LOOP', provides: ['deck.loop'], hint: 'Turn to resize, push to loop' },
  { value: 'beatjump', label: 'Beat jump', role: 'beatjump-fwd', legend: 'JUMP', provides: ['deck.beatjump'] },
  { value: 'fx-beats', label: 'FX beats', role: 'fx-beats', legend: 'BEATS', provides: ['fx.beatFx'] },
  { value: 'fx-select', label: 'FX select', role: 'fx-select', legend: 'FX SELECT', provides: ['fx.unit'] },
];
const singleEncoder: ModuleDef = {
  ...base, type: 'single-encoder', name: 'Single encoder', suggestedFor: [...base.suggestedFor],
  blurb: 'An endless knob that turns forever and can be pushed: ideal for browsing, loops and menus.',
  origin: 'Performance controllers',
  params: [
    ...fnParams(ENCODER_FNS),
    select('size', 'Size', 'Size', '20', [opt('14', 'Small (14 mm)'), opt('20', 'Standard (20 mm)'), opt('28', 'Large (28 mm)'), opt('custom', 'Custom')]),
    range('diameter', 'Exact diameter', 'Size', 20, 10, 60, 0.5, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    toggle('push', 'Push to click', 'Feel', true, { help: 'Press the knob down like a button.' }),
    toggle('stepped', 'Clicky steps', 'Feel', true, { help: 'You feel each step. Turn it off for a smooth, free spin.' }),
    select('cap', 'Cap', 'Look', 'soft-touch', [opt('soft-touch', 'Soft touch'), opt('aluminum', 'Aluminium'), opt('knurled', 'Knurled metal', 'Grippy diamond pattern')]),
    toggle('ledRing', 'Light ring', 'Extras', false),
    select('ring', 'Lit base ring', 'Look', 'none', [
      opt('none', 'None'), opt('white', 'White'), opt('blue', 'Blue', 'The blue glow of club effect knobs'), opt('rgb', 'Any colour', 'Pick the colour below, or leave it to follow the build accent'),
    ], { help: 'A ring of light around the foot of the knob.' }),
    color('ringColor', 'Ring colour', 'Look', { visibleIf: { key: 'ring', in: ['rgb'] } }),
  ],
  layout(p, ctx) {
    const f = fnOf(p, ENCODER_FNS);
    const ring = pick(p, 'ring', ['none', 'white', 'blue', 'rgb'] as const, 'none');
    const d = presetOr(p, 'size', 'diameter', 20, 10, 60);
    return single({
      id: 'encoder', kind: 'encoder', diameter: d, height: Math.round(clamp(8 + d * 0.4, 12, 20)), push: bool(p, 'push', true), stepped: bool(p, 'stepped', true),
      ledRing: bool(p, 'ledRing'), cap: pick(p, 'cap', ['soft-touch', 'aluminum', 'knurled'] as const, 'soft-touch'), role: f.role, legend: legendOf(p, f),
      ...(ring !== 'none' ? { ring } : {}), ...(ring === 'rgb' && colorOr(p, 'ringColor') ? { ringColor: colorOr(p, 'ringColor') } : {}),
    }, f, ctx);
  },
};

/* ---------- fader ---------- */
const FADER_FNS: Array<Fn & { centre?: boolean }> = [
  { value: 'custom', label: 'Custom', role: 'custom', legend: '' },
  { value: 'channel', label: 'Channel volume', role: 'channel-fader', legend: '', provides: ['mix.channelFader'] },
  { value: 'xfader', label: 'Crossfader', role: 'xfader', legend: '', centre: true, provides: ['mix.crossfader'] },
  { value: 'tempo', label: 'Tempo (pitch)', role: 'tempo', legend: 'TEMPO', centre: true, provides: ['deck.tempo'] },
  { value: 'master', label: 'Master level', role: 'master-level', legend: 'MASTER', provides: ['mix.masterLevel'] },
  { value: 'fx-depth', label: 'FX depth', role: 'fx-depth', legend: 'FX', provides: ['fx.unit'] },
];
const singleFader: ModuleDef = {
  ...base, type: 'single-fader', name: 'Single fader', suggestedFor: [...base.suggestedFor],
  blurb: 'One fader of any length, upright or sideways, for volume, tempo or effects.',
  origin: '4-channel club mixers',
  params: [
    ...fnParams(FADER_FNS),
    select('travel', 'Length', 'Size', '60', [
      opt('30', '30 mm', 'Mini'), opt('45', '45 mm', 'Crossfader length'), opt('60', '60 mm', 'Line fader length'),
      opt('100', '100 mm', 'Long tempo fader for fine beatmatching'), opt('custom', 'Custom'),
    ], { help: 'How far the cap travels.' }),
    range('travelMm', 'Exact travel', 'Size', 60, 20, 125, 1, 'mm', { visibleIf: { key: 'travel', in: ['custom'] } }),
    select('orientation', 'Direction', 'Layout', 'vertical', [opt('vertical', 'Up and down'), opt('horizontal', 'Side to side')]),
    select('cap', 'Cap', 'Look', 'line', [
      opt('line', 'Line fader'), opt('tempo', 'Tempo', 'Low cap with a centre line'), opt('cross', 'Crossfader', 'Low and wide for fast cuts'),
      opt('fat', 'Fat'), opt('slim', 'Slim'),
    ]),
    faderSizeParam(),
    faderTechParam('tech', 'Fader type', 'conductive-plastic'),
    toggle('scale', 'Printed scale', 'Look', true, { help: 'Tick marks beside the slot.' }),
    toggle('scaleNumbers', 'Numbers on the scale', 'Look', false, { visibleIf: { key: 'scale', in: [true] }, help: 'Prints small numbers beside the tick marks, so you can read the position.' }),
    select('slotLight', 'Lit slot', 'Look', 'none', [
      opt('none', 'None'), opt('blue', 'Blue', 'A thin blue line of light along the slot, as on club mixers.'), opt('white', 'White'), opt('red', 'Red'), opt('green', 'Green'),
      opt('accent', 'Accent colour', 'Follows the accent colour of the build.'),
    ], { help: 'A thin line of light beside the fader slot, so you can find the fader in the dark.' }),
    toggle('centerDetent', 'Centre click', 'Feel', false, { help: 'A notch you can feel in the middle, handy for tempo at 0%.' }),
    color('capColor', 'Cap colour'),
  ],
  layout(p, ctx) {
    const f = fnOf(p, FADER_FNS) as Fn & { centre?: boolean };
    return single({
      id: 'fader', kind: 'fader', travel: presetOr(p, 'travel', 'travelMm', 60, 20, 125),
      orientation: pick(p, 'orientation', ['vertical', 'horizontal'] as const, 'vertical'),
      cap: pick(p, 'cap', ['line', 'tempo', 'cross', 'fat', 'slim'] as const, 'line') as FaderPrim['cap'],
      tech: pick(p, 'tech', FADER_TECHS, 'conductive-plastic'), centerDetent: bool(p, 'centerDetent'), value: f.centre ? 0.5 : 0.75,
      scale: bool(p, 'scale', true), capColor: colorOr(p, 'capColor'), role: f.role, legend: legendOf(p, f), ...miniOf(p),
      ...(bool(p, 'scale', true) && bool(p, 'scaleNumbers') ? { scaleNumbers: f.value === 'tempo' ? 'tempo' as const : 'level' as const } : {}),
      ...(SLOT_LIGHTS[str(p, 'slotLight', 'none')] ? { slotLight: SLOT_LIGHTS[str(p, 'slotLight', 'none')] } : {}),
    }, f, ctx);
  },
};

/* ---------- switch ---------- */
const SWITCH_FNS: Fn[] = [
  { value: 'custom', label: 'Custom', role: 'custom', legend: '' },
  { value: 'input', label: 'Input select', role: 'input-select', legend: 'INPUT' },
  { value: 'xfader-assign', label: 'Crossfader assign', role: 'xfader-assign', legend: 'A THRU B', provides: ['mix.crossfaderAssign'] },
  { value: 'xfader-reverse', label: 'Crossfader reverse', role: 'xfader-reverse', legend: 'REVERSE' },
  { value: 'fx-paddle', label: 'FX paddle', role: 'fx-paddle', legend: 'FX', provides: ['fx.unit', 'fx.paddle'] },
  { value: 'fx-select', label: 'FX select', role: 'fx-select', legend: 'EFFECT', provides: ['fx.unit'] },
  { value: 'tempo-range', label: 'Tempo range', role: 'tempo-range', legend: 'RANGE' },
  { value: 'vinyl', label: 'Vinyl mode', role: 'vinyl', legend: 'VINYL' },
];
const SWITCH_SIZES: Record<SwitchPrim['style'], [number, number]> = { toggle: [8, 14], slide: [12, 6], rotary: [18, 18], paddle: [12, 26], joystick: [16, 16], lever: [10, 40], slot: [26, 4] };
const singleSwitch: ModuleDef = {
  ...base, type: 'single-switch', name: 'Single switch', suggestedFor: [...base.suggestedFor], faces: TOP_FRONT,
  blurb: 'One switch that stays where you put it: a metal lever, a slider, a chunky selector or an FX paddle.',
  origin: 'Battle mixers',
  params: [
    ...fnParams(SWITCH_FNS),
    select('style', 'Type', 'Feel', 'toggle', [
      opt('toggle', 'Metal lever', 'Classic bat toggle'), opt('slide', 'Slide switch', 'Small and flat'),
      opt('rotary', 'Rotary selector', 'Chunky knob that clicks between positions'), opt('paddle', 'FX paddle', 'Spring-loaded lever: hold it or lock it'),
      opt('joystick', 'Thumb stick', 'A small joystick: push it any way to bend an effect or move through a list'),
      opt('lever', 'Long lever', 'A lever in a slot with a long throw, like a pitch or brake lever'),
    ]),
    select('positions', 'Positions', 'Feel', '3', [opt('2', '2'), opt('3', '3'), opt('4', '4'), opt('6', '6'), opt('12', '12')],
      { help: 'How many places the switch can rest in.' }),
    range('scale', 'Size', 'Size', 100, 60, 150, 5, '%', { help: 'Scales the switch up or down from its standard size.' }),
  ],
  layout(p, ctx) {
    const f = fnOf(p, SWITCH_FNS);
    const style = pick(p, 'style', ['toggle', 'slide', 'rotary', 'paddle', 'joystick', 'lever'] as const, 'toggle');
    const k = clamp(num(p, 'scale', 100), 60, 150) / 100;
    const [w, h] = SWITCH_SIZES[style];
    const max = style === 'rotary' ? 12 : 3;
    return single({
      id: 'switch', kind: 'switch', style, positions: clamp(Math.round(num(p, 'positions', 3)), 2, max),
      w: Math.round(w * k * 2) / 2, h: Math.round(h * k * 2) / 2, role: f.role, legend: legendOf(p, f),
    }, f, ctx);
  },
};

/* ---------- touch strip ---------- */
const STRIP_FNS: Fn[] = [
  { value: 'custom', label: 'Custom', role: 'custom', legend: '' },
  { value: 'needle', label: 'Needle search', role: 'needle', legend: 'SEARCH', provides: ['deck.needleSearch'], hint: 'Touch anywhere to jump to that point in the track' },
  { value: 'fx', label: 'FX control', role: 'fx-param-1', legend: 'FX', provides: ['fx.unit'] },
  { value: 'pitch-bend', label: 'Pitch bend', role: 'pitch-bend-plus', legend: 'BEND', provides: ['deck.pitchBend'] },
];
const singleStrip: ModuleDef = {
  ...base, type: 'single-strip', name: 'Touch strip', suggestedFor: [...base.suggestedFor],
  blurb: 'A touch-sensitive strip: slide a finger to skip through a track or sweep an effect.',
  origin: 'Performance controllers',
  params: [
    ...fnParams(STRIP_FNS),
    select('length', 'Length', 'Size', '100', [opt('60', '60 mm'), opt('100', '100 mm'), opt('140', '140 mm'), opt('custom', 'Custom')]),
    range('lengthMm', 'Exact length', 'Size', 100, 40, 220, 1, 'mm', { visibleIf: { key: 'length', in: ['custom'] } }),
    range('width', 'Width', 'Size', 9, 6, 16, 0.5, 'mm'),
    select('orientation', 'Direction', 'Layout', 'horizontal', [opt('horizontal', 'Side to side'), opt('vertical', 'Up and down')]),
    toggle('leds', 'Position lights', 'Extras', true, { help: 'A row of LEDs under the strip that follows your finger.' }),
  ],
  layout(p, ctx) {
    const f = fnOf(p, STRIP_FNS);
    return single({
      id: 'strip', kind: 'touchstrip', length: presetOr(p, 'length', 'lengthMm', 100, 40, 220), w: clamp(num(p, 'width', 9), 6, 16),
      orientation: pick(p, 'orientation', ['horizontal', 'vertical'] as const, 'horizontal'), leds: bool(p, 'leds', true),
      role: f.role, legend: legendOf(p, f),
    }, f, ctx);
  },
};

/* ---------- screen ---------- */
const SCREEN_FNS: Array<Fn & { content: ScreenPrim['content'] }> = [
  { value: 'custom', label: 'Info display', role: 'display', legend: '', content: 'deck-info' },
  { value: 'main', label: 'Main screen', role: 'display', legend: '', content: 'library', provides: ['display.main'] },
  { value: 'waveform', label: 'Waveform', role: 'display', legend: '', content: 'waveform' },
  { value: 'mixer', label: 'Mixer view', role: 'display', legend: '', content: 'mixer' },
  { value: 'fx', label: 'FX display', role: 'display', legend: '', content: 'fx' },
  { value: 'stems', label: 'Stems display', role: 'display', legend: '', content: 'stems' },
];
const singleScreen: ModuleDef = {
  ...base, type: 'single-screen', name: 'Single screen', suggestedFor: [...base.suggestedFor],
  blurb: 'An extra screen of any size, for waveforms, track info or effect settings.',
  origin: 'Standalone all-in-one systems',
  params: [
    ...fnParams(SCREEN_FNS),
    select('size', 'Screen size', 'Size', '4.3', [
      opt('2', '2 inch', 'BPM and time'), opt('4.3', '4.3 inch'), opt('5', '5 inch'), opt('7', '7 inch'), opt('custom', 'Custom'),
    ], { help: 'Measured corner to corner.' }),
    range('diagonal', 'Exact diagonal', 'Size', 4.3, 1.5, 13, 0.1, 'in', { visibleIf: { key: 'size', in: ['custom'] } }),
    toggle('touch', 'Touch screen', 'Feel', false),
    range('tilt', 'Tilt toward you', 'Layout', 0, 0, 30, 1, '°'),
    range('bezel', 'Frame width', 'Look', 4, 1, 12, 0.5, 'mm', { help: 'How wide the frame around the glass is. 1 to 2 mm is a thin, modern edge.' }),
    select('frame', 'Frame', 'Look', 'standard', [
      opt('standard', 'Standard', 'The frame width set above'),
      opt('thin', 'Thin bezel', 'A 1.5 mm edge: the picture runs almost to the rim'),
    ]),
    select('shape', 'Shape', 'Look', 'rect', [opt('rect', 'Rectangle'), opt('round', 'Round', 'A round screen, as in the middle of a platter')]),
  ],
  layout(p, ctx) {
    const f = fnOf(p, SCREEN_FNS) as Fn & { content: ScreenPrim['content'] };
    const rect = panelSize(presetOr(p, 'size', 'diagonal', 4.3, 1.5, 13));
    const round = str(p, 'shape', 'rect') === 'round';
    // a round screen is as wide as the rectangle is tall
    const w = round ? rect.h : rect.w; const h = rect.h;
    const touch = bool(p, 'touch');
    const provides: Capability[] = [...(f.provides ?? []), ...(touch ? ['display.touch' as const] : [])];
    return single({
      id: 'screen', kind: 'screen', w, h, touch, content: f.content, tilt: clamp(num(p, 'tilt', 0), 0, 30),
      bezel: str(p, 'frame', 'standard') === 'thin' ? 1.5 : clamp(num(p, 'bezel', 4), 1, 12), ...(round ? { shape: 'round' as const } : {}),
      role: f.role, legend: legendOf(p, f),
    }, { ...f, provides }, ctx);
  },
};

/* ---------- meter ---------- */
const METER_FNS: Fn[] = [
  { value: 'master', label: 'Master level', role: 'meter-master', legend: 'MASTER', provides: ['mix.masterMeter'] },
  { value: 'channel', label: 'Channel level', role: 'meter-channel', legend: '', provides: ['mix.meter'] },
  { value: 'custom', label: 'Custom', role: 'custom', legend: '' },
];
const singleMeter: ModuleDef = {
  ...base, type: 'single-meter', name: 'Single meter', suggestedFor: [...base.suggestedFor],
  blurb: 'A row of LEDs that shows a level, wherever you want to see it.',
  origin: '4-channel club mixers',
  params: [
    ...fnParams(METER_FNS),
    select('segments', 'LEDs', 'Size', '10', [opt('5', '5'), opt('10', '10'), opt('12', '12'), opt('15', '15'), opt('24', '24')]),
    select('orientation', 'Direction', 'Layout', 'vertical', [opt('vertical', 'Vertical'), opt('horizontal', 'Horizontal')]),
    toggle('stereo', 'Stereo (two rows)', 'Layout', false, { help: 'Separate left and right rows.' }),
    range('pitch', 'LED spacing', 'Size', 5, 3, 7, 0.5, 'mm', { help: 'Distance from one LED to the next.' }),
    select('style', 'Kind', 'Look', 'led', [
      opt('led', 'LED row', 'A row of lights'),
      opt('needle', 'Needle', 'A moving needle behind a small window, the classic hi-fi and rotary mixer look'),
    ]),
    { ...meterColourParam(), visibleIf: { key: 'style', in: ['led'] } },
  ],
  layout(p, ctx) {
    const f = fnOf(p, METER_FNS);
    if (str(p, 'style', 'led') === 'needle') {
      // one window per channel: 34 x 22 mm, two side by side for stereo
      const stereoVu = bool(p, 'stereo');
      return single({
        id: 'meter', kind: 'meter', segments: 1, w: stereoVu ? 72 : 34, h: 22, orientation: 'horizontal', stereo: stereoVu, style: 'needle',
        role: f.role, legend: legendOf(p, f),
      }, f, ctx);
    }
    const segs = clamp(Math.round(num(p, 'segments', 10)), 3, 40);
    const len = segs * clamp(num(p, 'pitch', 5), 3, 7);
    const stereo = bool(p, 'stereo');
    const thick = stereo ? 12 : 5;
    const vertical = str(p, 'orientation', 'vertical') !== 'horizontal';
    return single({
      id: 'meter', kind: 'meter', segments: segs, w: vertical ? thick : len, h: vertical ? len : thick,
      orientation: vertical ? 'vertical' : 'horizontal', stereo, role: f.role, legend: legendOf(p, f), ...meterColourOf(p),
    }, f, ctx);
  },
};

export const singleModules: ModuleDef[] = [
  singleButton, singlePad, singleKnob, singleEncoder, singleFader, singleSwitch, singleStrip, singleScreen, singleMeter,
];
