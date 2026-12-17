import type { Capability, JogPrim, ModuleDef, Primitive } from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, text, toggle } from '../helpers';
import { GAP, btn, clamp, finish, oneOf } from './shared';

const SIZES: Record<string, number> = { mini: 60, compact: 100, '5in': 127, '6in': 152, '7in': 178, club: 206, '8.5in': 216, '10in': 254, '12in': 305 };
const TOPS = ['touch-metal', 'vinyl', 'textured', 'acrylic'] as const;
const SIDES = ['dimpled', 'ribbed', 'smooth', 'knurled', 'finger-grooves'] as const;
const RINGS = ['none', 'led-ring', 'halo'] as const;
const CENTRES = ['none', 'lcd', 'led-marker', 'logo'] as const;
/** round away from the platter to the next 0.5 mm, so clearance never drops below GAP */
const out05 = (v: number): number => Math.ceil(v * 2) / 2;

export const jog: ModuleDef = {
  type: 'jog',
  name: 'Jog wheel',
  category: 'deck',
  scope: 'deck',
  unique: true,
  blurb: 'The platter you nudge, scratch and spin back: from a compact touch wheel to a full 12-inch motorized deck.',
  origin: 'Club media players, performance controllers and motorized battle decks',
  suggestedFor: ['controller', 'player'],
  params: [
    select('size', 'Platter size', 'Size', '6in', [
      opt('mini', 'Mini 60 mm', 'Pocket controllers: a thumb wheel for nudging and seeking.'),
      opt('compact', 'Compact 100 mm', 'Travel controllers. Fine for nudging, tight for scratching.'),
      opt('5in', '5 inch (127 mm)', 'Entry controllers.'),
      opt('6in', '6 inch (152 mm)', 'The all-round controller size.'),
      opt('7in', '7 inch (178 mm)', 'Battle size, like a 7-inch record.'),
      opt('club', 'Club full size (206 mm)', 'The size you find in a club booth.'),
      opt('8.5in', '8.5 inch (216 mm)', 'The largest jog on a flagship controller.'),
      opt('10in', '10 inch (254 mm)', 'A large motorized platter.'),
      opt('12in', '12 inch (305 mm)', 'Turntable-style platter.'),
      opt('custom', 'Custom', 'Set the exact diameter.'),
    ], { help: 'Bigger platters give finer control and feel closer to vinyl, but take a lot of room.' }),
    range('diameter', 'Exact diameter', 'Size', 152, 30, 340, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] }, help: 'Outer diameter of the platter.' }),
    range('height', 'Platter height', 'Size', 18, 2, 32, 1, 'mm', { help: 'How far the platter stands above the faceplate. Taller is easier to grab from the side.' }),
    select('top', 'Top surface', 'Feel', 'touch-metal', [
      opt('touch-metal', 'Touch metal', 'Capacitive metal plate: touch the top to scratch, the edge to nudge.'),
      opt('vinyl', 'Vinyl', 'Grooved record-style top with real slip feel.'),
      opt('textured', 'Textured plastic', 'Grippy moulded top, nudge and search only.'),
      opt('acrylic', 'Acrylic', 'Clear smooth disc that lets the lights shine through.'),
    ], { help: 'What your hand rests on.', visibleIf: { key: 'motorized', in: [false] } }),
    select('side', 'Side grip', 'Feel', 'dimpled', [
      opt('dimpled', 'Dimpled', 'Rows of finger dots around the edge.'),
      opt('ribbed', 'Ribbed', 'Vertical ribs all the way round.'),
      opt('smooth', 'Smooth', 'Plain polished edge.'),
      opt('knurled', 'Knurled', 'Fine diamond-cut metal grip.'),
      opt('finger-grooves', 'Finger grooves', 'Wide scoops for your fingertips.'),
    ], { help: 'The pattern on the side wall of the wheel, where you push and pull to bend the pitch.' }),
    toggle('motorized', 'Motorized platter', 'Feel', false, { help: 'A motor spins the platter like a turntable, so you can scratch it like a record. It always has a vinyl top, and it needs a platter of 7 inches or more to feel right.' }),
    toggle('tensionAdjust', 'Tension adjust knob', 'Feel', false, { help: 'A small knob beside the wheel that makes it spin lighter or heavier.' }),
    select('ring', 'Light ring', 'Look', 'led-ring', [
      opt('none', 'None'),
      opt('led-ring', 'LED ring', 'A lit ring around the platter that shows playback position.'),
      opt('halo', 'Halo', 'A soft glow under the edge of the platter.'),
    ]),
    color('ringColor', 'Ring colour', 'Look', { visibleIf: { key: 'ring', in: ['led-ring', 'halo'] } }),
    select('center', 'Centre', 'Look', 'none', [
      opt('none', 'Plain'),
      opt('lcd', 'Display', 'A round screen in the middle: artwork, waveform, needle position. Needs 5 inches or more.'),
      opt('led-marker', 'LED marker', 'A rotating light that shows where the needle is.'),
      opt('logo', 'Logo plate', 'A badge in the middle.'),
    ]),
    color('color', 'Platter colour', 'Look'),
    text('engraving', 'Platter engraving', 'Look', '', { help: 'Text engraved around the platter.' }),
    toggle('vinylButton', 'Vinyl mode button', 'Extras', false, { help: 'Switches the top between scratch and nudge-only.' }),
    toggle('slipButton', 'Slip button', 'Extras', false, { help: 'The track keeps running underneath while you scratch or loop.' }),
  ],
  layout(p, ctx) {
    const preset = str(p, 'size', '6in');
    const motorized = bool(p, 'motorized');
    // the diameter always follows the size choice: a motorized platter under 7 inch is flagged by the rules, never resized here
    const dia = clamp(preset === 'custom' ? num(p, 'diameter', 152) : SIZES[preset] ?? 152, 30, 340);
    const R = dia / 2;
    const top = motorized ? 'vinyl' : oneOf(str(p, 'top', 'touch-metal'), TOPS, 'touch-metal');
    let center = oneOf(str(p, 'center', 'none'), CENTRES, 'none');
    if (center === 'lcd' && dia < 127) center = 'led-marker';
    const tension = bool(p, 'tensionAdjust');
    const slip = bool(p, 'slipButton');
    const engraving = str(p, 'engraving').trim().slice(0, 48);

    const wheel: JogPrim = {
      id: 'jog', kind: 'jog', x: 0, y: 0, role: 'jog', legendPos: 'none',
      diameter: dia, height: clamp(num(p, 'height', 18), 2, 40), top,
      side: oneOf(str(p, 'side', 'dimpled'), SIDES, 'dimpled'),
      ring: oneOf(str(p, 'ring', 'led-ring'), RINGS, 'led-ring'),
      center, motorized, tensionAdjust: tension,
      color: colorOr(p, 'color'), ringColor: colorOr(p, 'ringColor'),
      engraving: engraving || undefined,
    };
    const prims: Primitive[] = [wheel];

    // Small controls tuck into the corners of the platter's bounding square, the way club players use
    // that otherwise dead space. The inner corner of each button sits GAP clear of the platter edge.
    const cornerBtn = (sx: number, sy: number, w: number, h: number): { x: number; y: number } => ({
      x: sx * out05(0.643 * (R + GAP) + w / 2),
      y: sy * out05(0.766 * (R + GAP) + h / 2),
    });
    if (slip) {
      const c = cornerBtn(-1, -1, 20, 10);
      prims.push(btn('slip', c.x, c.y, 20, 10, { role: 'slip', legend: 'SLIP' }));
    }
    if (bool(p, 'vinylButton')) {
      const c = cornerBtn(1, -1, 20, 10);
      prims.push(btn('vinyl', c.x, c.y, 20, 10, { role: 'vinyl', legend: 'VINYL', lit: true }));
    }
    if (tension) {
      const k = out05(0.7071 * (R + GAP + 6));
      prims.push({ id: 'jog-adjust', kind: 'knob', x: k, y: k, diameter: 12, height: 10, cap: 'slim', detent: false, value: 0.5, role: 'custom', legend: 'JOG ADJUST', legendPos: 'below' });
    }

    const provides: Capability[] = ['deck.jog', 'deck.pitchBend'];
    if (motorized || ((top === 'vinyl' || top === 'touch-metal') && dia >= 127)) provides.push('deck.scratch');
    if (center === 'lcd') provides.push('deck.display');
    if (slip) provides.push('deck.slip');
    return finish(prims, provides, ctx);
  },
};
