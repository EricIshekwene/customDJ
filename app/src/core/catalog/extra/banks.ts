/**
 * Generic control banks: one part, many controls. A 40-pad clip grid, 24 knobs or 9 faders is ONE module, so a
 * MIDI surface is a handful of parts instead of a hundred. Sizes follow the library's component research
 * (knob caps 6 to 55 mm, buttons 6 to 30 mm, pads 10 to 34 mm, fader travel 20 to 125 mm).
 */
import type { ButtonPrim, Capability, EncoderPrim, FaderPrim, KnobPrim, LayoutContext, ModuleDef, ModuleLayout, PadPrim, ParamDef, Params, Primitive } from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, toggle } from '../helpers';
import { clamp, finish, oneOf } from '../deck/shared';

export const BANK_MAX_ROWS = 8;
export const BANK_MAX_COLS = 16;

const rowsParam = (def: number): ParamDef => range('rows', 'Rows', 'Layout', def, 1, BANK_MAX_ROWS, 1, '', { level: 'basic', help: 'How many rows, front to back.' });
const colsParam = (def: number): ParamDef => range('cols', 'Columns', 'Layout', def, 1, BANK_MAX_COLS, 1, '', { level: 'basic', help: 'How many side by side.' });
const gapParam = (def: number, min: number, max: number): ParamDef => range('gap', 'Space between', 'Size', def, min, max, 0.5, 'mm', { help: 'The clear space between neighbours. Wider is easier to hit, tighter saves room.' });
const titleParam = (): ParamDef => ({ key: 'title', label: 'Printed title', type: 'text', level: 'advanced', group: 'Look', default: '', help: 'A short name printed above the bank.' });
const legendsParam = (): ParamDef => select('legends', 'Numbers', 'Look', 'none', [opt('none', 'None'), opt('numbers', 'Numbered', '1, 2, 3 and so on, printed by each control.')], { level: 'advanced' });

const grid = (p: Params, defRows: number, defCols: number): { rows: number; cols: number } => ({
  rows: Math.round(clamp(num(p, 'rows', defRows), 1, BANK_MAX_ROWS)),
  cols: Math.round(clamp(num(p, 'cols', defCols), 1, BANK_MAX_COLS)),
});

/** lay cells out row by row (number 1 is top-left) and close the layout; `title` adds a printed name above */
function close(prims: Primitive[], w: number, title: string, provides: Capability[], ctx: LayoutContext): ModuleLayout {
  const t = title.trim().slice(0, 24);
  if (t) prims.unshift({ id: 'title', kind: 'label', x: w / 2, y: -9, text: t.toUpperCase(), size: 3, align: 'center', weight: 'bold' });
  // banks read left to right on every deck: never mirrored
  return finish(prims, provides, { ...ctx, mirrored: false });
}

/* ------------------------------- knob bank ------------------------------- */

const KNOB_SIZES: Record<string, [number, number]> = { mini: [9, 9], small: [11, 11], standard: [15, 14], large: [20, 16], xl: [28, 20] };
const KNOB_CAPS = ['soft-touch', 'chroma', 'aluminum', 'fat', 'slim', 'pointer'] as const;

export const knobBank: ModuleDef = {
  type: 'knob-bank',
  name: 'Knob bank',
  category: 'single',
  scope: 'global',
  unique: false,
  blurb: 'A block of knobs in rows and columns, for effects, EQ or anything you map them to.',
  origin: 'MIDI control surfaces and effects units',
  suggestedFor: ['addon', 'controller', 'mixer'],
  params: [
    rowsParam(2), colsParam(4),
    select('size', 'Knob size', 'Size', 'standard', [
      opt('mini', 'Mini (9 mm)', 'Trim pots on very small units.'),
      opt('small', 'Small (11 mm)', 'Tight banks with many knobs.'),
      opt('standard', 'Standard (15 mm)', 'The usual EQ knob.'),
      opt('large', 'Large (20 mm)', 'Filter size: easy to grab.'),
      opt('xl', 'Extra large (28 mm)', 'A big knob for one main job.'),
      opt('custom', 'Custom', 'Set the exact cap size.'),
    ]),
    range('knobMm', 'Exact knob size', 'Size', 15, 6, 55, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    gapParam(10, 3, 40),
    select('cap', 'Knob caps', 'Look', 'soft-touch', [
      opt('soft-touch', 'Soft touch', 'Rubberised grip.'), opt('chroma', 'Chrome ring', 'Soft cap with a metal collar.'),
      opt('aluminum', 'Solid aluminium', 'Cool and heavy.'), opt('fat', 'Fat', 'Chunky and easy to grab.'),
      opt('slim', 'Slim', 'Narrow, more finger room.'), opt('pointer', 'Pointer', 'Shows its position at a glance.'),
    ]),
    toggle('detent', 'Centre click', 'Feel', false, { help: 'A click in the middle, as on EQ and pan knobs.' }),
    toggle('ledRing', 'Light rings', 'Extras', false, { help: 'A ring of light around each knob that shows its value.' }),
    legendsParam(), titleParam(), color('color', 'Knob colour'),
  ],
  layout(p, ctx) {
    const { rows, cols } = grid(p, 2, 4);
    const preset = str(p, 'size', 'standard');
    const dia = clamp(preset === 'custom' ? num(p, 'knobMm', 15) : KNOB_SIZES[preset]?.[0] ?? 15, 6, 55);
    const height = preset === 'custom' ? clamp(Math.round(dia * 0.8), 6, 24) : KNOB_SIZES[preset]?.[1] ?? 14;
    const numbered = str(p, 'legends', 'none') === 'numbers';
    const pitchX = dia + clamp(num(p, 'gap', 10), 2, 60);
    const pitchY = pitchX + (numbered ? 5 : 0);
    const cap = oneOf(str(p, 'cap', 'soft-touch'), KNOB_CAPS, 'soft-touch');
    const prims: Primitive[] = [];
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const n = r * cols + c + 1;
      const k: KnobPrim = {
        id: `knob-${n}`, kind: 'knob', x: c * pitchX + dia / 2, y: r * pitchY + dia / 2, diameter: dia, height, cap,
        detent: bool(p, 'detent'), value: 0.5, color: colorOr(p, 'color'), ledRing: bool(p, 'ledRing') || undefined,
        role: `bank-${n}`, legend: numbered ? String(n) : undefined, legendPos: numbered ? 'above' : 'none',
      };
      prims.push(k);
    }
    return close(prims, (cols - 1) * pitchX + dia, str(p, 'title'), ['ctl.knobs'], ctx);
  },
};

/* ------------------------------ encoder bank ------------------------------ */

const ENC_SIZES: Record<string, [number, number]> = { small: [12, 12], standard: [16, 14], large: [22, 16], xl: [34, 20] };
const ENC_CAPS = ['soft-touch', 'aluminum', 'knurled'] as const;

export const encoderBank: ModuleDef = {
  type: 'encoder-bank',
  name: 'Encoder bank',
  category: 'single',
  scope: 'global',
  unique: false,
  blurb: 'A block of endless knobs that turn forever and can be pushed, for browsing, loops and software controls.',
  origin: 'MIDI control surfaces',
  suggestedFor: ['addon', 'controller'],
  params: [
    rowsParam(1), colsParam(4),
    select('size', 'Knob size', 'Size', 'standard', [
      opt('small', 'Small (12 mm)'), opt('standard', 'Standard (16 mm)'), opt('large', 'Large (22 mm)', 'Browse knob size.'),
      opt('xl', 'Extra large (34 mm)', 'One big dial.'), opt('custom', 'Custom', 'Set the exact cap size.'),
    ]),
    range('knobMm', 'Exact knob size', 'Size', 16, 10, 60, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    gapParam(12, 3, 40),
    toggle('push', 'Push to click', 'Feel', true, { help: 'Each knob is also a button.' }),
    toggle('stepped', 'Clicky steps', 'Feel', true, { help: 'Clicks as it turns, good for lists. Off is smooth, good for effects.' }),
    select('cap', 'Knob caps', 'Look', 'soft-touch', [opt('soft-touch', 'Soft touch'), opt('aluminum', 'Solid aluminium'), opt('knurled', 'Knurled metal', 'Fine diamond grip.')]),
    toggle('ledRing', 'Light rings', 'Extras', false, { help: 'A ring of light around each knob that shows its value.' }),
    legendsParam(), titleParam(),
  ],
  layout(p, ctx) {
    const { rows, cols } = grid(p, 1, 4);
    const preset = str(p, 'size', 'standard');
    const dia = clamp(preset === 'custom' ? num(p, 'knobMm', 16) : ENC_SIZES[preset]?.[0] ?? 16, 10, 60);
    const height = preset === 'custom' ? clamp(Math.round(dia * 0.8), 6, 22) : ENC_SIZES[preset]?.[1] ?? 14;
    const numbered = str(p, 'legends', 'none') === 'numbers';
    const pitchX = dia + clamp(num(p, 'gap', 12), 2, 60);
    const pitchY = pitchX + (numbered ? 5 : 0);
    const prims: Primitive[] = [];
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const n = r * cols + c + 1;
      const e: EncoderPrim = {
        id: `enc-${n}`, kind: 'encoder', x: c * pitchX + dia / 2, y: r * pitchY + dia / 2, diameter: dia, height,
        push: bool(p, 'push', true), stepped: bool(p, 'stepped', true), ledRing: bool(p, 'ledRing') || undefined,
        cap: oneOf(str(p, 'cap', 'soft-touch'), ENC_CAPS, 'soft-touch'),
        role: `bank-${n}`, legend: numbered ? String(n) : undefined, legendPos: numbered ? 'above' : 'none',
      };
      prims.push(e);
    }
    return close(prims, (cols - 1) * pitchX + dia, str(p, 'title'), ['ctl.encoders'], ctx);
  },
};

/* ------------------------------- fader bank ------------------------------- */

const FADER_CAPS = ['line', 'fat', 'slim'] as const;
const FADER_TECHS = ['carbon', 'conductive-plastic', 'magnetic'] as const;

export const faderBank: ModuleDef = {
  type: 'fader-bank',
  name: 'Fader bank',
  category: 'single',
  scope: 'global',
  unique: false,
  blurb: 'A row of sliding faders, for track volumes, stems or anything you map them to.',
  origin: 'Clip launchers and MIDI mixers',
  suggestedFor: ['addon', 'controller'],
  params: [
    range('count', 'Faders', 'Layout', 8, 1, 16, 1, '', { level: 'basic', help: 'How many faders side by side.' }),
    select('travel', 'Fader length', 'Size', '60', [
      opt('30', '30 mm', 'Very short: pocket units.'), opt('45', '45 mm', 'Short and quick.'),
      opt('60', '60 mm', 'The usual length.'), opt('100', '100 mm', 'Long throw for fine moves.'), opt('custom', 'Custom'),
    ], { help: 'How far each fader slides.' }),
    range('travelMm', 'Exact fader travel', 'Size', 60, 20, 125, 1, 'mm', { visibleIf: { key: 'travel', in: ['custom'] } }),
    range('pitch', 'Distance between faders', 'Size', 26, 18, 60, 1, 'mm', { help: 'Centre to centre. 26 mm leaves a finger of room each side.' }),
    select('orientation', 'Direction', 'Layout', 'vertical', [opt('vertical', 'Up and down'), opt('horizontal', 'Side to side', 'Faders stacked front to back.')], { level: 'advanced' }),
    select('cap', 'Fader caps', 'Look', 'line', [opt('line', 'Standard'), opt('fat', 'Fat', 'Wide and easy to grab.'), opt('slim', 'Slim', 'Narrow, for fingertip moves.')]),
    select('tech', 'Fader type', 'Feel', 'carbon', [
      opt('carbon', 'Carbon track', 'Budget fader.'), opt('conductive-plastic', 'Conductive plastic', 'Smooth and long lasting.'),
      opt('magnetic', 'Magnetic (contactless)', 'Nothing touches, so nothing wears out.'),
    ], { level: 'advanced' }),
    toggle('scale', 'Printed scale', 'Look', false, { help: 'Tick marks beside each fader.' }),
    select('buttons', 'Button with each fader', 'Extras', 'none', [
      opt('none', 'None'), opt('below', 'One below', 'A lit button under each fader, for mute, solo or select.'), opt('above', 'One above'),
    ]),
    legendsParam(), titleParam(), color('capColor', 'Fader cap colour'),
  ],
  layout(p, ctx) {
    const count = Math.round(clamp(num(p, 'count', 8), 1, 16));
    const preset = str(p, 'travel', '60');
    const travel = clamp(preset === 'custom' ? num(p, 'travelMm', 60) : num(p, 'travel', 60), 20, 125);
    const horizontal = str(p, 'orientation', 'vertical') === 'horizontal';
    const scale = bool(p, 'scale');
    // `spacing` used to be this number (round 5 builds): a numeric value there still sets the pitch
    const spacing = clamp(typeof p.spacing === 'number' ? p.spacing : num(p, 'pitch', 26), scale ? 26 : 18, 80);
    const numbered = str(p, 'legends', 'none') === 'numbers';
    const buttons = oneOf(str(p, 'buttons', 'none'), ['none', 'below', 'above'] as const, 'none');
    const len = travel + 18;
    const prims: Primitive[] = [];
    for (let i = 0; i < count; i++) {
      const n = i + 1;
      const along = i * spacing + 8;
      const f: FaderPrim = {
        id: `fader-${n}`, kind: 'fader', x: horizontal ? len / 2 : along, y: horizontal ? along : len / 2, travel,
        orientation: horizontal ? 'horizontal' : 'vertical', cap: oneOf(str(p, 'cap', 'line'), FADER_CAPS, 'line'),
        tech: oneOf(str(p, 'tech', 'carbon'), FADER_TECHS, 'carbon'), value: 0.7, scale, capColor: colorOr(p, 'capColor'),
        role: `bank-${n}`, legend: numbered ? String(n) : undefined, legendPos: numbered ? (horizontal ? 'left' : 'above') : 'none',
      };
      prims.push(f);
      if (buttons !== 'none') {
        const off = buttons === 'below' ? len + 4 + 5 : -(4 + 5 + (numbered && !horizontal ? 5 : 0));
        const b: ButtonPrim = {
          id: `btn-${n}`, kind: 'button', x: horizontal ? off : along, y: horizontal ? along : off, w: horizontal ? 10 : 14, h: horizontal ? 14 : 10,
          shape: 'rect', style: 'rubber', led: 'single', role: `bank-btn-${n}`, legendPos: 'none',
        };
        prims.push(b);
      }
    }
    return close(prims, horizontal ? len : (count - 1) * spacing + 16, str(p, 'title'), ['ctl.faders'], ctx);
  },
};

/* ------------------------------- button grid ------------------------------ */

const BTN_SIZES: Record<string, number> = { mini: 8, small: 11, medium: 15, large: 22, pad: 28, 'big-pad': 34 };
const BTN_STYLES = ['rubber', 'hard', 'tact', 'arcade', 'pad'] as const;
const LEDS = ['rgb', 'single', 'none'] as const;

export const buttonGrid: ModuleDef = {
  type: 'button-grid',
  name: 'Button grid',
  category: 'single',
  scope: 'global',
  unique: false,
  blurb: 'A grid of buttons or pads in rows and columns: a clip launcher, a step sequencer or a row of function keys.',
  origin: 'Clip launchers, grid controllers and pad units',
  suggestedFor: ['addon', 'controller'],
  params: [
    rowsParam(4), colsParam(4),
    select('style', 'Kind', 'Feel', 'pad', [
      opt('pad', 'Soft pad', 'A rubber pad you tap or drum on.'),
      opt('rubber', 'Rubber button', 'Soft and quiet.'),
      opt('hard', 'Hard click button', 'A firm click, as on club gear.'),
      opt('tact', 'Mini button', 'Small low keys for many functions in little room.'),
      opt('arcade', 'Arcade button', 'Big round buttons built to be hit hard.'),
    ]),
    select('size', 'Size', 'Size', 'pad', [
      opt('mini', 'Mini (8 mm)'), opt('small', 'Small (11 mm)'), opt('medium', 'Medium (15 mm)', 'Function key size.'),
      opt('large', 'Large (22 mm)', 'Small pads and clip buttons.'), opt('pad', 'Pad (28 mm)', 'The usual drum pad.'),
      opt('big-pad', 'Big pad (34 mm)', 'Finger drumming size.'), opt('custom', 'Custom', 'Set the exact size.'),
    ]),
    range('sizeMm', 'Exact size', 'Size', 28, 6, 40, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    select('shape', 'Shape', 'Look', 'square', [
      opt('square', 'Square'), opt('wide', 'Wide', 'One and a half times as wide as tall, like clip buttons.'),
      opt('round', 'Round'), opt('pill', 'Pill', 'Wide with round ends.'),
    ], { visibleIf: { key: 'style', in: ['rubber', 'hard', 'tact', 'arcade'] } }),
    gapParam(3, 1.5, 20),
    select('led', 'Lights', 'Look', 'rgb', [opt('rgb', 'Full colour'), opt('single', 'Single colour'), opt('none', 'No lights')]),
    toggle('velocity', 'Velocity sensitive', 'Feel', false, { help: 'Plays louder the harder you hit. Pads only.', visibleIf: { key: 'style', in: ['pad'] } }),
    legendsParam(), titleParam(), color('color', 'Colour'),
  ],
  layout(p, ctx) {
    const { rows, cols } = grid(p, 4, 4);
    const style = oneOf(str(p, 'style', 'pad'), BTN_STYLES, 'pad');
    const preset = str(p, 'size', 'pad');
    const size = clamp(preset === 'custom' ? num(p, 'sizeMm', 28) : BTN_SIZES[preset] ?? 28, 6, 40);
    const shape = style === 'pad' ? 'square' : oneOf(str(p, 'shape', 'square'), ['square', 'wide', 'round', 'pill'] as const, 'square');
    const w = shape === 'wide' || shape === 'pill' ? Math.round(size * 1.5) : size;
    const gap = clamp(num(p, 'gap', 3), 1.5, 30);
    const led = oneOf(str(p, 'led', 'rgb'), LEDS, 'rgb');
    const numbered = str(p, 'legends', 'none') === 'numbers';
    const tint = colorOr(p, 'color');
    const prims: Primitive[] = [];
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const n = r * cols + c + 1;
      const x = c * (w + gap) + w / 2; const y = r * (size + gap) + size / 2;
      if (style === 'pad') {
        const pad: PadPrim = { id: `pad-${n}`, kind: 'pad', x, y, size, led, color: tint, velocity: bool(p, 'velocity'), material: 'rubber', role: `bank-${n}`, legend: numbered ? String(n) : undefined, legendPos: numbered ? 'on' : 'none' };
        prims.push(pad);
      } else {
        const b: ButtonPrim = {
          id: `btn-${n}`, kind: 'button', x, y, w, h: size, shape: shape === 'round' ? 'round' : shape === 'pill' ? 'pill' : 'rect', style, led, color: tint,
          role: `bank-${n}`, legend: numbered ? String(n) : undefined, legendPos: numbered ? 'on' : 'none',
        };
        prims.push(b);
      }
    }
    return close(prims, (cols - 1) * (w + gap) + w, str(p, 'title'), ['ctl.buttons'], ctx);
  },
};
