/**
 * Generic control banks: one part, many controls. A 40-pad clip grid, 24 knobs or 9 faders is ONE module, so a
 * MIDI surface is a handful of parts instead of a hundred. Sizes follow the library's component research
 * (knob caps 6 to 55 mm, buttons 6 to 30 mm, pads 10 to 34 mm, fader travel 20 to 125 mm).
 *
 * Round 7: a bank can have a JOB (`role`). A knob bank with role 'eq' is the EQ of several mixer channels at once
 * (one column per channel, starting at `firstChannel`), a fader bank with role 'channel-faders' is their volume
 * faders. The bank then provides the same capabilities as channel strips would (see roleOf).
 */
import type { ButtonPrim, Capability, EncoderPrim, FaderPrim, KnobPrim, LayoutContext, ModuleDef, ModuleLayout, PadPrim, ParamDef, Params, Primitive } from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, text, toggle } from '../helpers';
import { clamp, finish, oneOf } from '../deck/shared';
import { PART_MAX_D, PART_MAX_W } from '../spacing';
import { faderSizeParam, miniOf } from '../mixer/kit';
import { faderBody, faderEnd } from '../../primitives';

export const BANK_MAX_ROWS = 8;
export const BANK_MAX_COLS = 16;
/** mixer channels a role bank can serve (MAX_CHANNELS in core/defaults.ts) */
const ROLE_MAX_CHANNEL = 8;
const LIMIT_HELP = 'A very large bank is trimmed (first the gaps, then the count) so that one part is never bigger than the largest body, 1600 by 700 mm.';

const rowsParam = (def: number): ParamDef => range('rows', 'Rows', 'Layout', def, 1, BANK_MAX_ROWS, 1, '', { level: 'basic', help: `How many rows, front to back. ${LIMIT_HELP}` });
const colsParam = (def: number): ParamDef => range('cols', 'Columns', 'Layout', def, 1, BANK_MAX_COLS, 1, '', { level: 'basic', help: `How many side by side. ${LIMIT_HELP}` });
const gapParam = (def: number, min: number, max: number): ParamDef => range('gap', 'Space between', 'Size', def, min, max, 0.5, 'mm', { help: 'The clear space between neighbours. Wider is easier to hit, tighter saves room.' });
const titleParam = (): ParamDef => ({ key: 'title', label: 'Printed title', type: 'text', level: 'advanced', group: 'Look', default: '', help: 'A short name printed above the bank.' });
const legendsParam = (jobs = false): ParamDef => select('legends', 'Printed labels', 'Look', 'none', [
  opt('none', 'None'), opt('numbers', 'Numbered', '1, 2, 3 and so on, printed by each control.'),
  ...(jobs ? [opt('jobs', 'Job names', 'HIGH, MID, LOW and so on, from the job you gave the bank.')] : []),
  opt('custom', 'Your own', 'Type a label for each control below.'),
], { level: 'advanced' });
const legendTextParam = (): ParamDef => text('legendText', 'Your labels', 'Look', '', {
  visibleIf: { key: 'legends', in: ['custom'] },
  help: 'One short label per control, separated by commas, row by row from the top left. For example: HI, MID, LOW.',
});
/** round 8: a second, smaller line under each label, and its ink colour */
const legend2Params = (): ParamDef[] => [
  text('legendText2', 'Second line of labels', 'Look', '', { help: 'A smaller second word under each label, for example what the control does while you hold SHIFT. Separated by commas, row by row from the top left.' }),
  color('legend2Color', 'Second line colour', 'Look', { help: 'The ink colour of the second line (orange on many decks). Leave empty to use the label colour of the build.' }),
];
const cellsParam = (what: string): ParamDef => text('cells', `Single ${what} that differ`, 'Layout', '', {
  help: `Change single places in the bank. Write row.column=size in millimetres, or row.column=empty to leave a place free, separated by commas. For example 1.1=18, 2.3=empty gives the first ${what.replace(/s$/, '')} an 18 mm cap and leaves the third place in row two free.`,
});
/** `cells` text to a map: "1.1=18, 2.3=empty" -> { '1.1': 18, '2.3': 'empty' } (rows and columns count from 1) */
export function parseCells(textValue: string): Map<string, number | 'empty'> {
  const out = new Map<string, number | 'empty'>();
  for (const part of textValue.split(',')) {
    const m = /^\s*(\d{1,2})\s*[.:x]\s*(\d{1,2})\s*=\s*([a-z]+|\d+(?:\.\d+)?)\s*$/i.exec(part);
    if (!m) continue;
    const v = m[3].toLowerCase();
    if (v === 'empty' || v === 'none' || v === 'off') out.set(`${Number(m[1])}.${Number(m[2])}`, 'empty');
    else if (Number.isFinite(Number(v)) && Number(v) > 0) out.set(`${Number(m[1])}.${Number(m[2])}`, Number(v));
  }
  return out;
}
/** the second legend line of control `n` (1-based), cut and in capitals */
const legend2Of = (p: Params): ((n: number) => string | undefined) => {
  const list = str(p, 'legendText2').split(',').map((t) => t.trim().slice(0, 12).toUpperCase());
  return (n) => list[n - 1] || undefined;
};
function withLegend2<T extends Primitive>(prim: T, second: string | undefined, p: Params): T {
  if (!second) return prim;
  prim.legend2 = second;
  if (colorOr(p, 'legend2Color')) prim.legend2Color = colorOr(p, 'legend2Color');
  return prim;
}
const SLOT_LIGHTS: Record<string, string> = { white: '#f2f4f8', blue: '#3b9dff', red: '#ff3b30', green: '#2bff6a', accent: 'accent' };
const slotLightParam = (): ParamDef => select('slotLight', 'Lit slot', 'Look', 'none', [
  opt('none', 'None'), opt('blue', 'Blue', 'A thin blue line of light along each slot, as on club mixers.'), opt('white', 'White'), opt('red', 'Red'), opt('green', 'Green'),
  opt('accent', 'Accent colour', 'Follows the accent colour of the build.'),
], { help: 'A thin line of light beside each fader slot, so you can find the faders in the dark.' });
const scaleNumbersParam = (): ParamDef => toggle('scaleNumbers', 'Numbers on the scale', 'Look', false, { visibleIf: { key: 'scale', in: [true] }, help: 'Prints small numbers beside the tick marks, so you can read the position.' });

const firstChannelParam = (roles: string[]): ParamDef => range('firstChannel', 'First channel', 'Layout', 1, 1, ROLE_MAX_CHANNEL, 1, '', {
  visibleIf: { key: 'role', in: roles },
  help: 'The mixer channel the left-hand column belongs to. The next column is the next channel, and so on.',
});

const grid = (p: Params, defRows: number, defCols: number): { rows: number; cols: number } => ({
  rows: Math.round(clamp(num(p, 'rows', defRows), 1, BANK_MAX_ROWS)),
  cols: Math.round(clamp(num(p, 'cols', defCols), 1, BANK_MAX_COLS)),
});

/**
 * R4-11: keep `n` cells of `size` mm with `gap` between them inside `limit` mm (less `reserve` for padding, legends
 * and a title). The gap gives way first (down to `minGap`), then the count. Returns what fits.
 */
export function fitCells(n: number, size: number, gap: number, limit: number, minGap: number, reserve = 36): { n: number; gap: number } {
  const room = limit - reserve;
  if (n * size + (n - 1) * gap <= room) return { n, gap };
  const g = n > 1 ? Math.max(minGap, Math.floor(((room - n * size) / (n - 1)) * 2) / 2) : gap;
  if (n * size + (n - 1) * g <= room) return { n, gap: g };
  return { n: Math.max(1, Math.floor((room + minGap) / (size + minGap))), gap: minGap };
}

/** lay cells out row by row (number 1 is top-left) and close the layout; `title` adds a printed name above */
function close(prims: Primitive[], w: number, title: string, provides: Capability[], ctx: LayoutContext, job?: Job): ModuleLayout {
  const t = title.trim().slice(0, 24);
  if (t) prims.unshift({ id: 'title', kind: 'label', x: w / 2, y: -9, text: t.toUpperCase(), size: 3, align: 'center', weight: 'bold' });
  // banks read left to right on every deck: never mirrored
  const layout = finish(prims, [...provides, ...(job?.provides ?? [])], { ...ctx, mirrored: false });
  if (job && job.providesFor.length > 0) layout.providesFor = job.providesFor;
  return layout;
}

/* ---------------------------------- jobs ---------------------------------- */

export const BANK_ROLES = ['generic', 'eq', 'filter', 'fx', 'channel-faders'] as const;
export type BankRole = (typeof BANK_ROLES)[number];

interface RowJob { role: string; legend: string; cap?: Capability; detent?: boolean }
/** the names understood in `eqRows`, top row first */
export const ROW_JOBS: Record<string, RowJob> = {
  trim: { role: 'trim', legend: 'TRIM', cap: 'mix.trim' },
  gain: { role: 'trim', legend: 'GAIN', cap: 'mix.trim' },
  high: { role: 'eq-hi', legend: 'HIGH', cap: 'mix.eq', detent: true },
  hi: { role: 'eq-hi', legend: 'HI', cap: 'mix.eq', detent: true },
  himid: { role: 'eq-himid', legend: 'HI MID', cap: 'mix.eq', detent: true },
  mid: { role: 'eq-mid', legend: 'MID', cap: 'mix.eq', detent: true },
  lowmid: { role: 'eq-lowmid', legend: 'LOW MID', cap: 'mix.eq', detent: true },
  low: { role: 'eq-low', legend: 'LOW', cap: 'mix.eq', detent: true },
  filter: { role: 'filter', legend: 'FILTER', cap: 'mix.filter', detent: true },
  send: { role: 'fx-depth', legend: 'SEND', cap: 'mix.fxAssign' },
  fx: { role: 'fx-depth', legend: 'FX', cap: 'mix.fxAssign' },
  level: { role: 'channel-fader', legend: 'LEVEL', cap: 'mix.channelFader' },
  pan: { role: 'custom', legend: 'PAN', detent: true },
};

const roleParam = (roles: BankRole[]): ParamDef => select('role', 'Job', 'Layout', 'generic', roles.map((r) => ({
  generic: opt('generic', 'Anything (map it yourself)', 'No fixed job. You map each control in your DJ software.'),
  eq: opt('eq', 'Channel EQ', 'One column per mixer channel: trim, high, mid and low from top to bottom. Counts as the EQ of those channels.'),
  filter: opt('filter', 'Channel filters', 'One filter per mixer channel, left to right.'),
  fx: opt('fx', 'Effects', 'The controls of an effects section.'),
  'channel-faders': opt('channel-faders', 'Channel volumes', 'One per mixer channel, left to right. Counts as the volume control of those channels.'),
}[r])), { help: 'What this bank does. With a mixer job, each column belongs to one channel, so the bank does the work of several channel strips.' });
const eqRowsParam = (): ParamDef => text('eqRows', 'Rows, top to bottom', 'Layout', 'trim,high,mid,low', {
  visibleIf: { key: 'role', in: ['eq'] },
  help: 'What each row does, top row first, separated by commas. Use: trim, high, himid, mid, lowmid, low, filter, send, level, pan.',
});

interface Cell { role: string; legend?: string; detent?: boolean }
interface Job { cell(r: number, c: number, n: number): Cell; provides: Capability[]; providesFor: NonNullable<ModuleLayout['providesFor']> }

/**
 * What every cell of a bank does, and which capabilities the bank gives to which mixer channel.
 * `byColumn` false = a single line of controls where every control is one channel (fader bank).
 */
function roleOf(p: Params, ctx: LayoutContext, rows: number, cols: number, allowed: readonly BankRole[]): Job {
  const role = oneOf(str(p, 'role', 'generic'), allowed, 'generic');
  const legends = str(p, 'legends', 'none');
  const custom = legends === 'custom' ? str(p, 'legendText').split(',').map((t) => t.trim().slice(0, 12).toUpperCase()) : [];
  const first = Math.round(clamp(num(p, 'firstChannel', 1), 1, ROLE_MAX_CHANNEL));
  const channelOf = (c: number): number | null => (first + c <= ROLE_MAX_CHANNEL ? first + c : null);
  const rowJobs: Array<RowJob | undefined> = role === 'eq'
    ? str(p, 'eqRows', 'trim,high,mid,low').split(',').map((t) => ROW_JOBS[t.trim().toLowerCase()])
    : [];
  const base = (r: number, c: number, n: number): Cell => {
    if (role === 'eq') { const j = rowJobs[r]; return j ? { role: j.role, legend: j.legend, detent: j.detent } : { role: `bank-${n}` }; }
    if (role === 'filter') return { role: 'filter', legend: 'FILTER', detent: true };
    if (role === 'fx') return { role: `fx-param-${n}`, legend: `FX ${n}` };
    if (role === 'channel-faders') return { role: 'channel-fader', legend: channelOf(c) ? `CH ${channelOf(c)}` : undefined };
    return { role: `bank-${n}` };
  };
  const cell = (r: number, c: number, n: number): Cell => {
    const b = base(r, c, n);
    const legend = legends === 'numbers' ? String(n) : legends === 'custom' ? custom[n - 1] || undefined : legends === 'jobs' ? b.legend : undefined;
    return { ...b, legend };
  };
  // capabilities per channel
  let caps: Capability[] = [];
  const global: Capability[] = [];
  if (role === 'eq') caps = [...new Set(rowJobs.slice(0, rows).map((j) => j?.cap).filter((c): c is Capability => Boolean(c)))];
  else if (role === 'filter') { caps = ['mix.filter']; global.push('fx.colorFx'); }
  else if (role === 'channel-faders') caps = ['mix.channelFader'];
  else if (role === 'fx') global.push('fx.unit');
  const providesFor: Job['providesFor'] = [];
  if (caps.length > 0) for (let c = 0; c < cols; c++) { const ch = channelOf(c); if (ch) providesFor.push({ channel: ch, caps }); }
  // the column on the channel this part is assigned to (channel 1 when it has none) also goes through the plain list
  const own = ctx.channel ?? 1;
  const provides = [...global, ...(providesFor.some((e) => e.channel === own) ? caps : [])];
  return { cell, provides, providesFor };
}

/**
 * The mixer channel one control of a role bank belongs to (Play mode uses it so the third EQ column moves channel 3).
 * null for a generic bank, a control without a channel job, or a column past the last channel.
 */
export function bankChannel(layout: ModuleLayout, prim: Primitive): number | null {
  const first = layout.providesFor?.[0]?.channel;
  if (first === undefined) return null;
  const n = Number(/^(?:knob|enc|fader|btn)-(\d+)$/.exec(prim.id)?.[1] ?? 0);
  if (n < 1) return null;
  // faders (and their buttons) stand in one line; knobs and encoders run row by row
  const cols = prim.kind === 'knob' || prim.kind === 'encoder'
    ? new Set(layout.primitives.filter((p) => p.kind === prim.kind).map((p) => p.x)).size
    : Number.POSITIVE_INFINITY;
  const col = Number.isFinite(cols) ? (n - 1) % cols : n - 1;
  return layout.providesFor?.some((e) => e.channel === first + col) ? first + col : null;
}

/* ------------------------------- knob bank ------------------------------- */

const KNOB_SIZES: Record<string, [number, number]> = { mini: [9, 9], small: [11, 11], standard: [15, 14], medium: [18, 15], large: [20, 16], xl: [28, 20] };
const KNOB_CAPS = ['soft-touch', 'chroma', 'aluminum', 'fat', 'slim', 'pointer'] as const;
const KNOB_ROLES: BankRole[] = ['generic', 'eq', 'filter', 'fx', 'channel-faders'];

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
    roleParam(KNOB_ROLES), firstChannelParam(['eq', 'filter', 'channel-faders']), eqRowsParam(),
    select('size', 'Knob size', 'Size', 'standard', [
      opt('mini', 'Mini (9 mm)', 'Trim pots on very small units.'),
      opt('small', 'Small (11 mm)', 'Tight banks with many knobs.'),
      opt('standard', 'Standard (15 mm)', 'The usual EQ knob.'),
      opt('medium', 'Medium (18 mm)', 'The chunky mixer knob of big performance controllers.'),
      opt('large', 'Large (20 mm)', 'Filter size: easy to grab.'),
      opt('xl', 'Extra large (28 mm)', 'A big knob for one main job.'),
      opt('custom', 'Custom', 'Set the exact cap size.'),
    ]),
    range('knobMm', 'Exact knob size', 'Size', 15, 6, 55, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    cellsParam('knobs'),
    gapParam(10, 3, 40),
    range('rowGap', 'Space between rows', 'Size', 0, 0, 40, 0.5, 'mm', { help: 'Leave at 0 to use the same space as between columns.' }),
    select('cap', 'Knob caps', 'Look', 'soft-touch', [
      opt('soft-touch', 'Soft touch', 'Rubberised grip.'), opt('chroma', 'Chrome ring', 'Soft cap with a metal collar.'),
      opt('aluminum', 'Solid aluminium', 'Cool and heavy.'), opt('fat', 'Fat', 'Chunky and easy to grab.'),
      opt('slim', 'Slim', 'Narrow, more finger room.'), opt('pointer', 'Pointer', 'Shows its position at a glance.'),
    ]),
    toggle('detent', 'Centre click', 'Feel', false, { help: 'A click in the middle, as on EQ and pan knobs.' }),
    toggle('ledRing', 'Light rings', 'Extras', false, { help: 'A ring of light around each knob that shows its value.' }),
    toggle('tickRing', 'Printed tick marks', 'Look', false, { help: 'A ring of small printed marks around each knob, so you can read its position.' }),
    toggle('tickNumbers', 'Numbers round the marks', 'Look', false, { visibleIf: { key: 'tickRing', in: [true] }, help: 'Prints 0 to 10 round the tick marks.' }),
    color('pointer', 'Pointer line colour', 'Look', { help: 'The line on each cap that shows where the knob points. Leave empty for white.' }),
    legendsParam(true), legendTextParam(), ...legend2Params(), titleParam(), color('color', 'Knob colour'),
    text('rowColors', 'Knob colour per row', 'Look', '', { help: 'A colour for each row, top row first, separated by commas (for example #8a8a90,#f2f2f2). Rows without one use the knob colour.' }),
  ],
  layout(p, ctx) {
    const g0 = grid(p, 2, 4);
    const preset = str(p, 'size', 'standard');
    const dia = clamp(preset === 'custom' ? num(p, 'knobMm', 15) : KNOB_SIZES[preset]?.[0] ?? 15, 6, 55);
    const height = preset === 'custom' ? clamp(Math.round(dia * 0.8), 6, 24) : KNOB_SIZES[preset]?.[1] ?? 14;
    const labelled = str(p, 'legends', 'none') !== 'none';
    const gapX0 = clamp(num(p, 'gap', 10), 2, 60);
    const rowGapRaw = clamp(num(p, 'rowGap', 0), 0, 60);
    const fx = fitCells(g0.cols, dia, gapX0, PART_MAX_W, 2);
    const second = legend2Of(p); const twoLines = str(p, 'legendText2').trim() !== '';
    const fy = fitCells(g0.rows, dia, (rowGapRaw > 0 ? Math.max(2, rowGapRaw) : gapX0) + (labelled ? 5 : 0) + (twoLines ? 3.5 : 0), PART_MAX_D, labelled ? 7 : 2);
    const rows = fy.n; const cols = fx.n;
    const pitchX = dia + fx.gap;
    const pitchY = dia + fy.gap;
    // round 8: single cells may be another size or left empty. A bigger cap never grows past its cell (2 mm stays clear)
    const overrides = parseCells(str(p, 'cells'));
    const maxCell = Math.max(6, Math.min(cols > 1 ? pitchX : 55, rows > 1 ? pitchY - (labelled ? 5 : 0) - (twoLines ? 3.5 : 0) : 55) - 2);
    const cap = oneOf(str(p, 'cap', 'soft-touch'), KNOB_CAPS, 'soft-touch');
    const job = roleOf(p, ctx, rows, cols, KNOB_ROLES);
    const rowColors = str(p, 'rowColors').split(',').map((t) => t.trim()).map((t) => (/^#[0-9a-fA-F]{3,8}$/.test(t) ? t : undefined));
    const prims: Primitive[] = [];
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const n = r * cols + c + 1;
      const cell = job.cell(r, c, n);
      const over = overrides.get(`${r + 1}.${c + 1}`);
      if (over === 'empty') continue;
      const d1 = over === undefined ? dia : clamp(over, 6, Math.max(dia, maxCell));
      const k: KnobPrim = {
        id: `knob-${n}`, kind: 'knob', x: c * pitchX + dia / 2, y: r * pitchY + dia / 2, diameter: d1, height: d1 === dia ? height : clamp(Math.round(d1 * 0.8), 6, 24), cap,
        detent: bool(p, 'detent') || Boolean(cell.detent), value: 0.5, color: rowColors[r] ?? colorOr(p, 'color'), ledRing: bool(p, 'ledRing') || undefined,
        role: cell.role, legend: cell.legend, legendPos: cell.legend ? 'above' : 'none',
      };
      if (bool(p, 'tickRing')) { k.tickRing = true; if (bool(p, 'tickNumbers')) k.tickNumbers = true; }
      if (colorOr(p, 'pointer')) k.pointer = colorOr(p, 'pointer');
      prims.push(withLegend2(k, second(n), p));
    }
    return close(prims, (cols - 1) * pitchX + dia, str(p, 'title'), ['ctl.knobs'], ctx, job);
  },
};

/* ------------------------------ encoder bank ------------------------------ */

const ENC_SIZES: Record<string, [number, number]> = { small: [12, 12], standard: [16, 14], large: [22, 16], xl: [34, 20] };
const ENC_CAPS = ['soft-touch', 'aluminum', 'knurled'] as const;
const ENC_RINGS = ['none', 'white', 'blue', 'rgb'] as const;
const ENC_ROLES: BankRole[] = ['generic', 'eq', 'filter', 'fx'];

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
    roleParam(ENC_ROLES), firstChannelParam(['eq', 'filter']), eqRowsParam(),
    select('size', 'Knob size', 'Size', 'standard', [
      opt('small', 'Small (12 mm)'), opt('standard', 'Standard (16 mm)'), opt('large', 'Large (22 mm)', 'Browse knob size.'),
      opt('xl', 'Extra large (34 mm)', 'One big dial.'), opt('custom', 'Custom', 'Set the exact cap size.'),
    ]),
    range('knobMm', 'Exact knob size', 'Size', 16, 10, 60, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] } }),
    cellsParam('knobs'),
    gapParam(12, 3, 40),
    range('rowGap', 'Space between rows', 'Size', 0, 0, 40, 0.5, 'mm', { help: 'Leave at 0 to use the same space as between columns.' }),
    toggle('push', 'Push to click', 'Feel', true, { help: 'Each knob is also a button.' }),
    toggle('stepped', 'Clicky steps', 'Feel', true, { help: 'Clicks as it turns, good for lists. Off is smooth, good for effects.' }),
    select('cap', 'Knob caps', 'Look', 'soft-touch', [opt('soft-touch', 'Soft touch'), opt('aluminum', 'Solid aluminium'), opt('knurled', 'Knurled metal', 'Fine diamond grip.')]),
    toggle('ledRing', 'Light rings', 'Extras', false, { help: 'A ring of light around each knob that shows its value.' }),
    select('ring', 'Lit base ring', 'Look', 'none', [
      opt('none', 'None'), opt('white', 'White', 'A steady white ring under each cap.'), opt('blue', 'Blue', 'The blue glow of club effect knobs.'),
      opt('rgb', 'Any colour', 'Pick the colour below, or leave it to follow the build accent.'),
    ], { help: 'A ring of light around the foot of each knob. It makes a row of encoders easy to find in the dark.' }),
    color('ringColor', 'Ring colour', 'Look', { visibleIf: { key: 'ring', in: ['rgb'] } }),
    legendsParam(true), legendTextParam(), ...legend2Params(), titleParam(),
  ],
  layout(p, ctx) {
    const g0 = grid(p, 1, 4);
    const preset = str(p, 'size', 'standard');
    const dia = clamp(preset === 'custom' ? num(p, 'knobMm', 16) : ENC_SIZES[preset]?.[0] ?? 16, 10, 60);
    const height = preset === 'custom' ? clamp(Math.round(dia * 0.8), 6, 22) : ENC_SIZES[preset]?.[1] ?? 14;
    const labelled = str(p, 'legends', 'none') !== 'none';
    const gap0 = clamp(num(p, 'gap', 12), 2, 60);
    const fx = fitCells(g0.cols, dia, gap0, PART_MAX_W, 2);
    const encRowGap = clamp(num(p, 'rowGap', 0), 0, 60);
    const second = legend2Of(p); const twoLines = str(p, 'legendText2').trim() !== '';
    const fy = fitCells(g0.rows, dia, (encRowGap > 0 ? Math.max(2, encRowGap) : gap0) + (labelled ? 5 : 0) + (twoLines ? 3.5 : 0), PART_MAX_D, labelled ? 7 : 2);
    const rows = fy.n; const cols = fx.n;
    const pitchX = dia + fx.gap;
    const pitchY = dia + fy.gap;
    const overrides = parseCells(str(p, 'cells'));
    const maxCell = Math.max(10, Math.min(cols > 1 ? pitchX : 60, rows > 1 ? pitchY - (labelled ? 5 : 0) - (twoLines ? 3.5 : 0) : 60) - 2);
    const ring = oneOf(str(p, 'ring', 'none'), ENC_RINGS, 'none');
    const job = roleOf(p, ctx, rows, cols, ENC_ROLES);
    const prims: Primitive[] = [];
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const n = r * cols + c + 1;
      const cell = job.cell(r, c, n);
      const over = overrides.get(`${r + 1}.${c + 1}`);
      if (over === 'empty') continue;
      const d1 = over === undefined ? dia : clamp(over, 10, Math.max(dia, maxCell));
      const e: EncoderPrim = {
        id: `enc-${n}`, kind: 'encoder', x: c * pitchX + dia / 2, y: r * pitchY + dia / 2, diameter: d1, height: d1 === dia ? height : clamp(Math.round(d1 * 0.8), 6, 22),
        push: bool(p, 'push', true), stepped: bool(p, 'stepped', true), ledRing: bool(p, 'ledRing') || undefined,
        cap: oneOf(str(p, 'cap', 'soft-touch'), ENC_CAPS, 'soft-touch'),
        role: cell.role, legend: cell.legend, legendPos: cell.legend ? 'above' : 'none',
      };
      if (ring !== 'none') { e.ring = ring; if (ring === 'rgb' && colorOr(p, 'ringColor')) e.ringColor = colorOr(p, 'ringColor'); }
      prims.push(withLegend2(e, second(n), p));
    }
    return close(prims, (cols - 1) * pitchX + dia, str(p, 'title'), ['ctl.encoders'], ctx, job);
  },
};

/* ------------------------------- fader bank ------------------------------- */

const FADER_CAPS = ['line', 'fat', 'slim'] as const;
const FADER_TECHS = ['carbon', 'conductive-plastic', 'magnetic'] as const;
const FADER_ROLES: BankRole[] = ['generic', 'channel-faders', 'fx'];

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
    range('count', 'Faders', 'Layout', 8, 1, 16, 1, '', { level: 'basic', help: `How many faders side by side. ${LIMIT_HELP}` }),
    roleParam(FADER_ROLES), firstChannelParam(['channel-faders']),
    select('travel', 'Fader length', 'Size', '60', [
      opt('30', '30 mm', 'Very short: pocket units.'), opt('45', '45 mm', 'Short and quick.'),
      opt('60', '60 mm', 'The usual length.'), opt('100', '100 mm', 'Long throw for fine moves.'), opt('custom', 'Custom'),
    ], { help: 'How far each fader slides.' }),
    range('travelMm', 'Exact fader travel', 'Size', 60, 20, 125, 1, 'mm', { visibleIf: { key: 'travel', in: ['custom'] } }),
    range('pitch', 'Distance between faders', 'Size', 26, 12, 60, 1, 'mm', { help: 'Centre to centre. 26 mm leaves a finger of room each side.' }),
    faderSizeParam(),
    select('orientation', 'Direction', 'Layout', 'vertical', [opt('vertical', 'Up and down'), opt('horizontal', 'Side to side', 'Faders stacked front to back.')], { level: 'advanced' }),
    select('cap', 'Fader caps', 'Look', 'line', [opt('line', 'Standard'), opt('fat', 'Fat', 'Wide and easy to grab.'), opt('slim', 'Slim', 'Narrow, for fingertip moves.')]),
    select('tech', 'Fader type', 'Feel', 'carbon', [
      opt('carbon', 'Carbon track', 'Budget fader.'), opt('conductive-plastic', 'Conductive plastic', 'Smooth and long lasting.'),
      opt('magnetic', 'Magnetic (contactless)', 'Nothing touches, so nothing wears out.'),
    ], { level: 'advanced' }),
    toggle('scale', 'Printed scale', 'Look', false, { help: 'Tick marks beside each fader.' }),
    scaleNumbersParam(), slotLightParam(),
    select('buttons', 'Button with each fader', 'Extras', 'none', [
      opt('none', 'None'), opt('below', 'One below', 'A lit button under each fader, for mute, solo or select. With the channel volumes job it is the headphone cue button.'), opt('above', 'One above'),
    ]),
    range('buttonGap', 'Space between fader and button', 'Size', 4, 2, 30, 0.5, 'mm', { visibleIf: { key: 'buttons', in: ['below', 'above'] } }),
    legendsParam(true), legendTextParam(), ...legend2Params(), titleParam(), color('capColor', 'Fader cap colour'),
  ],
  layout(p, ctx) {
    const preset = str(p, 'travel', '60');
    const travel = clamp(preset === 'custom' ? num(p, 'travelMm', 60) : num(p, 'travel', 60), 20, 125);
    const horizontal = str(p, 'orientation', 'vertical') === 'horizontal';
    const scale = bool(p, 'scale');
    // `spacing` used to be this number (round 5 builds): a numeric value there still sets the pitch
    // round 12: a mini fader (10 mm body) lets pocket units pack their faders closer
    const mini = miniOf(p); const body = faderBody(mini);
    const spacing0 = clamp(typeof p.spacing === 'number' ? p.spacing : num(p, 'pitch', 26), (scale ? 10 : 2) + body, 80);
    // R4-11: sixteen faders stacked front to back would be deeper than the largest body
    const fit = fitCells(Math.round(clamp(num(p, 'count', 8), 1, 16)), body, spacing0 - body, horizontal ? PART_MAX_D : PART_MAX_W, scale ? 10 : 2);
    const count = fit.n; const spacing = body + fit.gap;
    const buttons = oneOf(str(p, 'buttons', 'none'), ['none', 'below', 'above'] as const, 'none');
    const job = roleOf(p, ctx, 1, count, FADER_ROLES);
    const channelFaders = str(p, 'role', 'generic') === 'channel-faders';
    const len = travel + faderEnd(mini) * 2;
    const prims: Primitive[] = [];
    const cells = Array.from({ length: count }, (_, i) => job.cell(0, i, i + 1));
    const anyLegendAbove = !horizontal && cells.some((c) => Boolean(c.legend));
    const second = legend2Of(p);
    const slotLight = SLOT_LIGHTS[str(p, 'slotLight', 'none')];
    for (let i = 0; i < count; i++) {
      const n = i + 1;
      const along = i * spacing + body / 2;
      const cell = cells[i];
      const f: FaderPrim = {
        id: `fader-${n}`, kind: 'fader', x: horizontal ? len / 2 : along, y: horizontal ? along : len / 2, travel,
        orientation: horizontal ? 'horizontal' : 'vertical', cap: oneOf(str(p, 'cap', 'line'), FADER_CAPS, 'line'),
        tech: oneOf(str(p, 'tech', 'carbon'), FADER_TECHS, 'carbon'), value: 0.7, scale, capColor: colorOr(p, 'capColor'),
        role: cell.role, legend: cell.legend, legendPos: cell.legend ? (horizontal ? 'left' : 'above') : 'none', ...mini,
      };
      if (scale && bool(p, 'scaleNumbers')) f.scaleNumbers = 'level';
      if (slotLight) f.slotLight = slotLight;
      prims.push(withLegend2(f, cell.legend ? second(n) : undefined, p));
      if (buttons === 'none') continue;
      const bg = clamp(num(p, 'buttonGap', 4), 2, 30);
      const off = buttons === 'below' ? len + bg + 5 : -(bg + 5 + (anyLegendAbove ? 5 : 0));
      const b: ButtonPrim = {
        id: `btn-${n}`, kind: 'button', x: horizontal ? off : along, y: horizontal ? along : off, w: horizontal ? 10 : 14, h: horizontal ? 14 : 10,
        shape: 'rect', style: 'rubber', led: 'single', role: channelFaders ? 'cue-select' : `bank-btn-${n}`, legendPos: 'none',
      };
      if (channelFaders) b.icon = 'headphones';
      prims.push(b);
    }
    // a cue button per channel fader counts as that channel's headphone cue
    if (channelFaders && buttons !== 'none') {
      for (const e of job.providesFor) e.caps = [...e.caps, 'mix.cue'];
      if (job.provides.includes('mix.channelFader')) job.provides.push('mix.cue');
    }
    return close(prims, horizontal ? len : (count - 1) * spacing + body, str(p, 'title'), ['ctl.faders'], ctx, job);
  },
};

/* ------------------------------- button grid ------------------------------ */

const BTN_SIZES: Record<string, number> = { mini: 8, small: 11, medium: 15, large: 22, pad: 28, 'big-pad': 34 };
const BTN_STYLES = ['rubber', 'hard', 'tact', 'arcade', 'backlit', 'edge-lit', 'pad'] as const;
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
      opt('backlit', 'Backlit key', 'Hard keys that glow evenly from behind, in the colour you pick (white when empty).'),
      opt('edge-lit', 'Edge-lit key', 'Dark keys with a thin line of light round the edge, in the colour you pick (white when empty).'),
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
    ], { visibleIf: { key: 'style', in: ['rubber', 'hard', 'tact', 'arcade', 'backlit', 'edge-lit'] } }),
    range('keyW', 'Exact key width', 'Size', 0, 0, 60, 0.5, 'mm', { help: 'Leave at 0 to take the width from the size and shape. Set it with the key height for keys of an exact size, for example 28 by 10 mm.' }),
    range('keyH', 'Exact key height', 'Size', 0, 0, 40, 0.5, 'mm', { help: 'Leave at 0 to take the height from the size.' }),
    gapParam(3, 1.5, 20),
    range('rowGap', 'Space between rows', 'Size', 0, 0, 30, 0.5, 'mm', { help: 'Leave at 0 to use the same space as between columns.' }),
    select('led', 'Lights', 'Look', 'rgb', [opt('rgb', 'Full colour'), opt('single', 'Single colour'), opt('none', 'No lights')]),
    toggle('velocity', 'Velocity sensitive', 'Feel', false, { help: 'Plays louder the harder you hit. Pads only.', visibleIf: { key: 'style', in: ['pad'] } }),
    legendsParam(), legendTextParam(), ...legend2Params(), titleParam(), color('color', 'Colour'),
    text('keyColors', 'Colour per key', 'Look', '', { help: 'A light colour for each key, row by row from the top left, separated by commas (for example #3b9dff,#2bff6a). Keys without one use the colour above. Up to 80 characters.' }),
  ],
  layout(p, ctx) {
    const { rows, cols } = grid(p, 4, 4);
    const style = oneOf(str(p, 'style', 'pad'), BTN_STYLES, 'pad');
    const preset = str(p, 'size', 'pad');
    const size0 = clamp(preset === 'custom' ? num(p, 'sizeMm', 28) : BTN_SIZES[preset] ?? 28, 6, 40);
    const shape = style === 'pad' ? 'square' : oneOf(str(p, 'shape', 'square'), ['square', 'wide', 'round', 'pill'] as const, 'square');
    // exact key size (buttons only, never round ones): keyW x keyH replace the size and shape guess
    const exact = style !== 'pad' && shape !== 'round';
    const keyH = exact ? clamp(num(p, 'keyH', 0), 0, 40) : 0; const keyW = exact ? clamp(num(p, 'keyW', 0), 0, 60) : 0;
    const size = keyH >= 5 ? keyH : size0;
    const w = keyW >= 5 ? keyW : shape === 'wide' || shape === 'pill' ? Math.round(size * 1.5) : size;
    const gap = clamp(num(p, 'gap', 3), 1.5, 30);
    const rowGapRaw = clamp(num(p, 'rowGap', 0), 0, 30);
    const gapY = rowGapRaw > 0 ? Math.max(1.5, rowGapRaw) : gap;
    const led = oneOf(str(p, 'led', 'rgb'), LEDS, 'rgb');
    const legendMode = str(p, 'legends', 'none');
    const custom = legendMode === 'custom' ? str(p, 'legendText').split(',').map((t) => t.trim().slice(0, 8).toUpperCase()) : [];
    const legendOf = (n: number): string | undefined => (legendMode === 'numbers' ? String(n) : legendMode === 'custom' ? custom[n - 1] || undefined : undefined);
    const baseTint = colorOr(p, 'color');
    const keyColors = str(p, 'keyColors').split(',').map((t) => t.trim()).map((t) => (/^#[0-9a-fA-F]{3,8}$/.test(t) ? t : undefined));
    const prims: Primitive[] = [];
    const second = legend2Of(p); const twoLines = str(p, 'legendText2').trim() !== '';
    const gapY2 = gapY + (twoLines ? 3.5 : 0);
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const n = r * cols + c + 1;
      const tint = keyColors[n - 1] ?? baseTint;
      const x = c * (w + gap) + w / 2; const y = r * (size + gapY2) + size / 2;
      if (style === 'pad') {
        const pad: PadPrim = { id: `pad-${n}`, kind: 'pad', x, y, size, led, color: tint, velocity: bool(p, 'velocity'), material: 'rubber', role: `bank-${n}`, legend: legendOf(n), legendPos: legendOf(n) ? 'on' : 'none' };
        prims.push(withLegend2(pad, second(n), p));
      } else {
        const b: ButtonPrim = {
          id: `btn-${n}`, kind: 'button', x, y, w, h: size, shape: shape === 'round' ? 'round' : shape === 'pill' ? 'pill' : 'rect', style: style === 'edge-lit' ? 'hard' : style, led, color: tint,
          ...(style === 'backlit' ? { glow: tint ?? '#f2f4f8', lit: true } : {}),
          ...(style === 'edge-lit' ? { edgeLit: true, glow: tint ?? '#f2f4f8', lit: true } : {}),
          role: `bank-${n}`, legend: legendOf(n), legendPos: legendOf(n) ? 'on' : 'none',
        };
        prims.push(withLegend2(b, second(n), p));
      }
    }
    return close(prims, (cols - 1) * (w + gap) + w, str(p, 'title'), ['ctl.buttons'], ctx);
  },
};
