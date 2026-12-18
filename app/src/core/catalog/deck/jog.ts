import type { Capability, JogPrim, ModuleDef, Params, Primitive } from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, text, toggle } from '../helpers';
import { GAP, btn, clamp, finish, oneOf } from './shared';

const SIZES: Record<string, number> = { mini: 60, compact: 100, '5in': 127, '6in': 152, '7in': 178, club: 206, '8.5in': 216, '10in': 254, '12in': 305 };
const TOPS = ['touch-metal', 'vinyl', 'textured', 'acrylic', 'brushed', 'glass'] as const;
const SIDES = ['dimpled', 'ribbed', 'smooth', 'knurled', 'finger-grooves'] as const;
const RINGS = ['none', 'led-ring', 'halo'] as const;
const CENTRES = ['none', 'lcd', 'led-marker', 'logo', 'screen-round'] as const;
const RIMS = ['plain', 'dimpled', 'ribbed', 'strobe', 'knurled', 'finger-grooves'] as const;
/** slipmat colours by name; 'custom' takes `slipmatColor` */
const SLIPMATS: Record<string, string> = { black: '#16161a', grey: '#8a8d93', white: '#ecebe6', red: '#c8312b', blue: '#2b62c8' };
/** round away from the platter to the next 0.5 mm, so clearance never drops below GAP */
const out05 = (v: number): number => Math.ceil(v * 2) / 2;

/* ---------------------------------- round 8: the editable jog ---------------------------------- */

/** the six sections of the jog editor, in order (`ParamDef.group` of every jog setting is one of these) */
export const JOG_GROUPS = ['Size', 'Top', 'Centre display', 'Rim', 'Lights', 'Feel'] as const;
/** the jog settings a guided chapter should ask first, in order (the rest stay in the grouped editor) */
export const JOG_GUIDE_CHOICES = ['size', 'motorized', 'top', 'display', 'displayContent', 'displayColor', 'rim', 'ring', 'ringMode'] as const;
export const JOG_DISPLAYS = ['logo', 'led-ring', 'screen-small', 'screen-round', 'screen-square', 'split'] as const;
export type JogDisplayKind = (typeof JOG_DISPLAYS)[number];
export const JOG_CONTENTS = ['bpm', 'waveform', 'time', 'key', 'deck', 'art', 'needle', 'text', 'off'] as const;
export type JogDisplayContent = (typeof JOG_CONTENTS)[number];
export const JOG_DISPLAY_THEMES = ['white', 'blue', 'amber', 'green', 'rainbow', 'deck'] as const;
export type JogDisplayTheme = (typeof JOG_DISPLAY_THEMES)[number];
/** hex of each display theme ('rainbow' and 'deck' are drawn by the scene: this is their fallback) */
export const JOG_DISPLAY_COLORS: Record<JogDisplayTheme, string> = { white: '#f4f6fa', blue: '#3b9dff', amber: '#ffb02e', green: '#2bff6a', rainbow: '#ff4fd8', deck: '#3b9dff' };
/** the colour of a deck (1 blue, 2 orange, 3 green, 4 pink, then repeating), for `displayColor: 'deck'` and `ringMode: 'deck'` */
export const DECK_COLORS = ['#3b9dff', '#ff8a1f', '#2bff6a', '#ff4fd8'] as const;
export const deckColor = (deck: number | undefined): string => DECK_COLORS[(Math.max(1, Math.round(deck ?? 1)) - 1) % DECK_COLORS.length];
/** displays that are screens (they give the deck a display and need room) */
const SCREENS: readonly string[] = ['screen-small', 'screen-round', 'screen-square', 'split'];
/** the round 7 `center` value nearest to each display, so a renderer or price table that only knows `center` still works */
const CENTER_OF: Record<JogDisplayKind, JogPrim['center']> = { logo: 'logo', 'led-ring': 'led-marker', 'screen-small': 'lcd', 'screen-round': 'screen-round', 'screen-square': 'lcd', split: 'screen-round' };
/** the display each round 7 `center` value stands for, with the size and content that keep its old look */
const FROM_CENTER: Record<string, { kind: JogDisplayKind; size: number; content: JogDisplayContent }> = {
  lcd: { kind: 'screen-small', size: 0.36, content: 'waveform' },
  'led-marker': { kind: 'led-ring', size: 0.36, content: 'needle' },
  logo: { kind: 'logo', size: 0.36, content: 'off' },
  'screen-round': { kind: 'screen-round', size: 0.4, content: 'needle' },
};
/** numbers a 'split' display can show */
const SPLIT_CONTENT: readonly string[] = ['bpm', 'time', 'key', 'deck', 'text'];

export interface JogDisplay {
  kind: JogDisplayKind;
  /** outer size as a share of the jog diameter, 0.2 to 0.7 */
  size: number;
  content: JogDisplayContent;
  /** the words for content 'text' ('' otherwise) */
  text: string;
  color: JogDisplayTheme;
  /** 0.2 to 1 */
  brightness: number;
}

/** What sits in the middle of a jog, for builds old and new: reads `display` when set, the round 7 `center` otherwise. null = nothing there. */
export function jogDisplay(p: JogPrim): JogDisplay | null {
  if (p.display) {
    const wanted = p.displayContent ?? 'bpm';
    return {
      kind: p.display, size: clamp(p.displaySize ?? 0.4, 0.2, 0.7),
      content: p.display === 'split' && !SPLIT_CONTENT.includes(wanted) ? 'bpm' : wanted,
      text: p.displayText ?? '', color: p.displayColor ?? 'white', brightness: clamp(p.displayBrightness ?? 0.8, 0.2, 1),
    };
  }
  const old = FROM_CENTER[p.center];
  return old ? { ...old, text: '', color: 'white', brightness: 0.8 } : null;
}

/** Old saved settings to today's: `center` becomes `display` (with the size and content that keep the old look). Pure. */
export function upgradeJogParams(params: Params): Params {
  const old = params.center === undefined ? undefined : FROM_CENTER[String(params.center)];
  if (params.center === undefined) return params;
  const { center: _dropped, ...rest } = params;
  if (!old || (params.display !== undefined && params.display !== 'none')) return rest; // nothing to carry over, or the new setting already decides
  return { ...rest, display: old.kind, displaySize: Math.round(old.size * 100), displayContent: old.content };
}

const SCREEN_KINDS = ['screen-small', 'screen-round', 'screen-square', 'split'];
const LIT_KINDS = ['led-ring', ...SCREEN_KINDS];

export const jog: ModuleDef = {
  type: 'jog',
  name: 'Jog wheel',
  category: 'deck',
  scope: 'deck',
  unique: true,
  engravable: true,
  blurb: 'The wheel you nudge, scratch and spin back: from a small touch wheel to a full 12-inch motorized platter. Every piece of it is yours to choose.',
  origin: 'Club media players, performance controllers and motorized battle decks',
  suggestedFor: ['controller', 'player'],
  upgrade: upgradeJogParams,
  params: [
    /* ---- Size ---- */
    select('size', 'Wheel size', 'Size', '6in', [
      opt('mini', 'Mini 60 mm', 'Pocket controllers: a thumb wheel for nudging and seeking.'),
      opt('compact', 'Compact 100 mm', 'Travel controllers. Fine for nudging, tight for scratching.'),
      opt('5in', '5 inch (127 mm)', 'Entry controllers.'),
      opt('6in', '6 inch (152 mm)', 'The all-round controller size.'),
      opt('7in', '7 inch (178 mm)', 'Battle size, like a 7-inch record.'),
      opt('club', 'Club full size (206 mm)', 'The size you find in a club booth.'),
      opt('8.5in', '8.5 inch (216 mm)', 'The largest jog on a flagship controller.'),
      opt('10in', '10 inch (254 mm)', 'A large motorized platter.'),
      opt('12in', '12 inch (305 mm)', 'As big as a full record.'),
      opt('custom', 'Any size', 'Set the exact width yourself.'),
    ], { help: 'How wide the wheel is. Bigger wheels give finer control and feel closer to a record, but take a lot of room.' }),
    range('diameter', 'Exact width', 'Size', 152, 30, 340, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] }, help: 'The width of the wheel from edge to edge. Most wheels are between 60 and 320 mm.' }),
    range('height', 'Height above the panel', 'Size', 18, 2, 32, 1, 'mm', { help: 'How far the wheel stands up. Taller is easier to grab from the side.' }),
    range('sink', 'Sunk into the panel', 'Size', 0, 0, 12, 1, 'mm', { help: 'Sets the wheel down into a round well, so it sits lower without being thinner. 0 = it stands on the panel.' }),
    /* ---- Top ---- */
    select('top', 'Top surface', 'Top', 'touch-metal', [
      opt('touch-metal', 'Touch metal', 'A metal plate that feels your hand: touch the top to scratch, the edge to nudge.'),
      opt('vinyl', 'Vinyl record', 'A record-style top with fine grooves and real slip feel.'),
      opt('textured', 'Textured rubber', 'A grippy moulded top for nudging and searching.'),
      opt('brushed', 'Brushed metal', 'Aluminium with fine straight brush lines.'),
      opt('glass', 'Glass', 'Smooth black glass that mirrors the room.'),
      opt('acrylic', 'Clear acrylic over light', 'A clear disc that lets the lights underneath shine through.'),
    ], { help: 'What your hand rests on.', visibleIf: { key: 'motorized', in: [false] } }),
    color('platterColor', 'Top colour', 'Top', { help: 'The colour of the top you touch (the record on a motorized platter). Leave empty for the usual look.' }),
    select('slipmat', 'Slipmat', 'Top', 'none', [
      opt('none', 'None'), opt('black', 'Black'), opt('grey', 'Grey'), opt('white', 'White'), opt('red', 'Red'), opt('blue', 'Blue'), opt('custom', 'Your colour'),
    ], { help: 'A felt mat under the top. It shows as a ring between the top and the rim.' }),
    color('slipmatColor', 'Slipmat colour', 'Top', { visibleIf: { key: 'slipmat', in: ['custom'] }, help: 'Any colour for the felt mat.' }),
    select('labelDisc', 'Label in the middle', 'Top', 'none', [
      opt('none', 'None'),
      opt('plain', 'Plain colour', 'A round paper label like the one on a record.'),
      opt('text', 'With your words', 'A label with a few words printed round it.'),
      opt('stripes', 'Stripes', 'A striped label, so you can see the wheel turn from across the room.'),
    ], { help: 'A round label in the middle of the top, like on a record.' }),
    color('labelColor', 'Label colour', 'Top', { visibleIf: { key: 'labelDisc', in: ['plain', 'text', 'stripes'] }, help: 'Leave empty to use your accent colour.' }),
    text('labelText', 'Words on the label', 'Top', '', { visibleIf: { key: 'labelDisc', in: ['text'] }, help: 'Up to 16 letters, printed round the label.' }),
    select('marker', 'Position marker', 'Top', 'none', [
      opt('none', 'None'),
      opt('stripe-white', 'White stripe', 'A white line from the middle to the edge.'),
      opt('stripe-color', 'Coloured stripe', 'The same line in a colour you pick.'),
      opt('sticker', 'Sticker dot', 'A small round dot near the edge, like the sticker DJs put on a record.'),
    ], { help: 'A mark that turns with the wheel, so you can see where the track is and how fast it spins.' }),
    color('markerColor', 'Marker colour', 'Top', { visibleIf: { key: 'marker', in: ['stripe-color', 'sticker'] }, help: 'Leave empty for white.' }),
    text('engraving', 'Words round the top', 'Top', '', { help: 'A short line engraved round the top of the wheel.' }),
    /* ---- Centre display ---- */
    select('display', 'In the middle', 'Centre display', 'none', [
      opt('none', 'Nothing', 'A plain top.'),
      opt('logo', 'Badge', 'A flat round badge.'),
      opt('led-ring', 'Ring of lights', 'A small ring of lights. One bright light shows where the track is.'),
      opt('screen-small', 'Small round screen', 'A round screen inside a wide frame. Needs a wheel of 5 inches or more.'),
      opt('screen-round', 'Large round screen', 'A round colour screen right to its edge. Needs 100 mm or more. Works on a motorized platter too.'),
      opt('screen-square', 'Square screen', 'A square screen in a round dark frame. Needs 100 mm or more.'),
      opt('split', 'Ring and number', 'A ring of light around one big number, for example the tempo. Needs 100 mm or more.'),
    ], { help: 'What sits in the middle of the wheel. A screen here puts the tempo or the track right under your hand.' }),
    range('displaySize', 'Display size', 'Centre display', 40, 20, 70, 1, '%', { level: 'basic', visibleIf: { key: 'display', in: ['logo', ...LIT_KINDS] }, help: 'How much of the wheel the display covers, as a share of its width.' }),
    select('displayContent', 'What it shows', 'Centre display', 'bpm', [
      opt('bpm', 'Tempo (BPM)', 'The speed of the track in beats per minute. It follows the tempo fader.'),
      opt('waveform', 'Waveform ring', 'The shape of the track, bent into a ring.'),
      opt('time', 'Time left', 'Minutes and seconds to the end of the track.'),
      opt('key', 'Musical key', 'The key of the track, so you can pick one that fits.'),
      opt('deck', 'Deck number', 'A big 1, 2, 3 or 4.'),
      opt('art', 'Album art', 'A picture frame for the cover of the track (a placeholder here).'),
      opt('needle', 'Needle position', 'A line that turns with the track, like a mark on a record.'),
      opt('text', 'Your words', 'A short word of your own.'),
      opt('off', 'Off', 'A dark screen.'),
    ], { visibleIf: { key: 'display', in: SCREEN_KINDS }, help: 'What the screen in the middle shows. "Ring and number" shows the tempo, time, key, deck number or your words.' }),
    text('displayText', 'Your words', 'Centre display', '', { level: 'basic', visibleIf: { key: 'displayContent', in: ['text'] }, help: 'Up to 12 letters, shown in capitals.' }),
    select('displayColor', 'Display colour', 'Centre display', 'white', [
      opt('white', 'White'), opt('blue', 'Blue'), opt('amber', 'Amber'), opt('green', 'Green'),
      opt('rainbow', 'Rainbow', 'Every colour, running round the display.'),
      opt('deck', 'Match the deck', 'Deck 1 blue, deck 2 orange, deck 3 green, deck 4 pink.'),
    ], { visibleIf: { key: 'display', in: LIT_KINDS }, help: 'The colour theme of the display.' }),
    range('displayBrightness', 'Brightness', 'Centre display', 80, 20, 100, 5, '%', { visibleIf: { key: 'display', in: LIT_KINDS }, help: 'How strongly the display glows. You see it best in dark mode.' }),
    // round 7 and older: kept so old saved builds and the real-gear library still load; never shown (display 'none' + this = the old centre)
    select('center', 'Centre (older builds)', 'Centre display', 'none', [
      opt('none', 'Plain'),
      opt('lcd', 'Small round screen'),
      opt('led-marker', 'Ring of lights'),
      opt('logo', 'Badge'),
      opt('screen-round', 'Large round screen'),
    ], { level: 'advanced', visibleIf: { key: 'display', in: ['older-builds-only'] }, help: 'How older saved builds named the middle of the wheel. Use "In the middle" instead.' }),
    /* ---- Rim ---- */
    select('rim', 'Edge of the top', 'Rim', 'auto', [
      opt('auto', 'Match the side grip', 'The edge of the top looks like the side wall.'),
      opt('plain', 'Plain', 'A smooth band.'),
      opt('dimpled', 'Dimpled', 'Finger dots around the top edge.'),
      opt('ribbed', 'Ribbed', 'Fine ribs all the way round, like a record deck.'),
      opt('strobe', 'Strobe dots', 'Rows of dots like the edge of a record deck platter.'),
      opt('knurled', 'Knurled', 'A fine diamond-cut metal grip.'),
      opt('finger-grooves', 'Finger grooves', 'Wide scoops for your fingertips.'),
    ], { help: 'The band around the edge of the top. It is the part of the wheel people recognise first.' }),
    select('side', 'Side grip', 'Rim', 'dimpled', [
      opt('dimpled', 'Dimpled', 'Rows of finger dots around the side.'),
      opt('ribbed', 'Ribbed', 'Upright ribs all the way round.'),
      opt('smooth', 'Smooth', 'A plain polished side.'),
      opt('knurled', 'Knurled', 'A fine diamond-cut metal grip.'),
      opt('finger-grooves', 'Finger grooves', 'Wide scoops for your fingertips.'),
    ], { help: 'The pattern on the side wall of the wheel, where you push and pull to speed the track up or slow it down for a moment.' }),
    color('color', 'Wheel colour', 'Rim', { help: 'The colour of the wheel body and its side wall. Leave empty to follow the build colours.' }),
    color('rimColor', 'Rim colour', 'Rim', { help: 'The colour of the band around the top edge. Leave empty for silver.' }),
    select('rimFinish', 'Rim finish', 'Rim', 'auto', [
      opt('auto', 'As it comes'), opt('matte', 'Matte', 'Soft and non-reflective.'), opt('gloss', 'Gloss', 'Shiny lacquer.'),
      opt('brushed', 'Brushed', 'Fine brush lines in the metal.'), opt('chrome', 'Chrome', 'A mirror finish.'),
    ], { level: 'advanced', help: 'How the rim and side wall catch the light.' }),
    select('sideDots', 'Lit dots on the side', 'Rim', 'none', [
      opt('none', 'None'),
      opt('single', 'One row', 'A row of small lights all the way round the side wall.'),
      opt('double', 'Two rows', 'Two rows, as on the big motorized decks.'),
    ], { help: 'Small lights round the side wall of the wheel. They glow in dark mode and make the spin easy to see.' }),
    color('sideDotsColor', 'Dot colour', 'Rim', { visibleIf: { key: 'sideDots', in: ['single', 'double'] }, help: 'Leave empty for white.' }),
    range('sideHeight', 'Side wall height', 'Rim', 0, 0, 32, 1, 'mm', { help: 'How tall the straight side wall is before the wheel slopes in toward the top. 0 = straight all the way up.' }),
    /* ---- Lights ---- */
    select('ring', 'Light around the base', 'Lights', 'led-ring', [
      opt('none', 'None'),
      opt('led-ring', 'Light ring', 'A lit ring around the wheel that shows where the track is.'),
      opt('halo', 'Halo', 'A soft glow under the edge of the wheel.'),
    ], { help: 'The light around the foot of the wheel.' }),
    select('ringMode', 'Ring colours', 'Lights', 'single', [
      opt('single', 'One colour', 'Your ring colour, or the accent colour of the build.'),
      opt('rainbow', 'Rainbow', 'Every colour once round the ring.'),
      opt('deck', 'Follows the deck', 'Deck 1 blue, deck 2 orange, deck 3 green, deck 4 pink.'),
    ], { visibleIf: { key: 'ring', in: ['led-ring', 'halo'] }, help: 'One colour, a rainbow, or the colour of the deck.' }),
    color('ringColor', 'Ring colour', 'Lights', { visibleIf: { key: 'ring', in: ['led-ring', 'halo'] } }),
    toggle('underglow', 'Glow under the wheel', 'Lights', false, { help: 'A soft pool of light on the panel under the wheel.' }),
    color('underglowColor', 'Glow colour', 'Lights', { visibleIf: { key: 'underglow', in: [true] }, help: 'Leave empty to match the ring.' }),
    toggle('playhead', 'Moving position light', 'Lights', false, { help: 'One bright light that travels round the base of the wheel as the track plays.' }),
    /* ---- Feel ---- */
    select('touch', 'Touch-sensitive top', 'Feel', 'auto', [
      opt('auto', 'Decided by the top surface', 'Metal and record tops feel your hand, rubber ones do not.'),
      opt('on', 'Yes', 'The top knows when your hand is on it, so you can scratch and stop the track.'),
      opt('off', 'No', 'The wheel only nudges and searches. Cheaper.'),
    ], { visibleIf: { key: 'motorized', in: [false] }, help: 'Whether the top feels your hand. You need it to scratch.' }),
    toggle('motorized', 'Motorized platter', 'Feel', false, { help: 'A motor spins the wheel like a record deck, so you can scratch it like a record. It always has a record top, and it needs 7 inches or more to feel right.' }),
    select('torque', 'Motor strength', 'Feel', 'high', [
      opt('high', 'Strong', 'Gets back to speed at once when you let go. For scratching.'),
      opt('low', 'Gentle', 'Softer pull, easier on the hand. For mixing.'),
    ], { visibleIf: { key: 'motorized', in: [true] }, help: 'How hard the motor pulls the platter.' }),
    toggle('tensionAdjust', 'Feel adjust knob', 'Feel', false, { help: 'A small knob beside the wheel that makes it spin lighter or heavier.' }),
    select('weight', 'Wheel weight', 'Feel', 'standard', [
      opt('standard', 'Standard'),
      opt('light', 'Light', 'Quick to start and stop. Good for fast cuts.'),
      opt('heavy', 'Heavy', 'A weighted wheel that keeps spinning after a flick. Good for long, smooth moves.'),
    ], { help: 'How heavy the wheel feels when you spin it.' }),
    toggle('vinylButton', 'Scratch on/off key', 'Feel', false, { help: 'A small key that switches the top between scratching and only nudging.' }),
    toggle('slipButton', 'Slip key', 'Feel', false, { help: 'The track keeps running underneath while you scratch or loop, and comes back in time when you let go.' }),
  ],
  layout(p, ctx) {
    const preset = str(p, 'size', '6in');
    const motorized = bool(p, 'motorized');
    // the diameter always follows the size choice: a motorized platter under 7 inch is flagged by the rules, never resized here
    const dia = clamp(preset === 'custom' ? num(p, 'diameter', 152) : SIZES[preset] ?? 152, 30, 340);
    const R = dia / 2;
    const top = motorized ? 'vinyl' : oneOf(str(p, 'top', 'touch-metal'), TOPS, 'touch-metal');
    // the centre: `display` (round 8) decides when it is set, the round 7 `center` otherwise
    const wanted = str(p, 'display', 'none');
    let display: JogDisplayKind | null = (JOG_DISPLAYS as readonly string[]).includes(wanted) ? (wanted as JogDisplayKind) : null;
    if (display && SCREENS.includes(display) && dia < (display === 'screen-small' ? 127 : 100)) display = 'led-ring';
    let center = oneOf(str(p, 'center', 'none'), CENTRES, 'none');
    if (center === 'lcd' && dia < 127) center = 'led-marker';
    if (center === 'screen-round' && dia < 100) center = 'led-marker';
    if (display) center = CENTER_OF[display];
    const rim = str(p, 'rim', 'auto');
    const mat = str(p, 'slipmat', 'none');
    const slipmat = mat === 'custom' ? colorOr(p, 'slipmatColor') ?? SLIPMATS.black : SLIPMATS[mat];
    const tension = bool(p, 'tensionAdjust');
    const slip = bool(p, 'slipButton');
    const engraving = str(p, 'engraving').trim().slice(0, 48);
    const height = clamp(num(p, 'height', 18), 2, 40);

    const wheel: JogPrim = {
      id: 'jog', kind: 'jog', x: 0, y: 0, role: 'jog', legendPos: 'none',
      diameter: dia, height, top,
      side: oneOf(str(p, 'side', 'dimpled'), SIDES, 'dimpled'),
      ring: oneOf(str(p, 'ring', 'led-ring'), RINGS, 'led-ring'),
      center, motorized, tensionAdjust: tension,
      color: colorOr(p, 'color'), ringColor: colorOr(p, 'ringColor'),
      engraving: engraving || undefined,
    };
    // round 7 looks: only set when chosen, so a jog with default options is the same object as before
    if (rim !== 'auto') wheel.rim = oneOf(rim, RIMS, 'plain');
    if (colorOr(p, 'platterColor')) wheel.platterColor = colorOr(p, 'platterColor');
    if (slipmat) wheel.slipmat = slipmat;
    // round 8: every field below is left out at its default, so an untouched jog is still the round 7 object
    const sink = clamp(num(p, 'sink', 0), 0, 12);
    if (sink > 0) wheel.sink = sink;
    const labelDisc = str(p, 'labelDisc', 'none');
    if (labelDisc === 'plain' || labelDisc === 'text' || labelDisc === 'stripes') {
      wheel.labelDisc = labelDisc;
      if (colorOr(p, 'labelColor')) wheel.labelColor = colorOr(p, 'labelColor');
      const words = str(p, 'labelText').trim().slice(0, 16);
      if (labelDisc === 'text' && words) wheel.labelText = words;
    }
    const marker = str(p, 'marker', 'none');
    if (marker === 'stripe-white' || marker === 'stripe-color') wheel.marker = 'stripe';
    else if (marker === 'sticker') wheel.marker = 'sticker';
    if (wheel.marker && marker !== 'stripe-white' && colorOr(p, 'markerColor')) wheel.markerColor = colorOr(p, 'markerColor');
    if (display) {
      wheel.display = display;
      wheel.displaySize = clamp(num(p, 'displaySize', 40), 20, 70) / 100;
      if (display !== 'logo') {
        wheel.displayColor = oneOf(str(p, 'displayColor', 'white'), JOG_DISPLAY_THEMES, 'white');
        wheel.displayBrightness = clamp(num(p, 'displayBrightness', 80), 20, 100) / 100;
      }
      if (SCREENS.includes(display)) {
        let content = oneOf(str(p, 'displayContent', 'bpm'), JOG_CONTENTS, 'bpm');
        if (display === 'split' && !SPLIT_CONTENT.includes(content)) content = 'bpm';
        wheel.displayContent = content;
        const words = str(p, 'displayText').trim().slice(0, 12).toUpperCase();
        if (content === 'text') wheel.displayText = words;
      }
    }
    if (colorOr(p, 'rimColor')) wheel.rimColor = colorOr(p, 'rimColor');
    const rimFinish = str(p, 'rimFinish', 'auto');
    if (rimFinish === 'matte' || rimFinish === 'gloss' || rimFinish === 'brushed' || rimFinish === 'chrome') wheel.rimFinish = rimFinish;
    const dots = str(p, 'sideDots', 'none');
    if (dots === 'single' || dots === 'double') {
      wheel.sideDots = dots === 'double' ? 2 : 1;
      if (colorOr(p, 'sideDotsColor')) wheel.sideDotsColor = colorOr(p, 'sideDotsColor');
    }
    const sideHeight = clamp(num(p, 'sideHeight', 0), 0, 32);
    if (sideHeight > 0 && sideHeight < height) wheel.sideHeight = sideHeight;
    const ringMode = str(p, 'ringMode', 'single');
    if (wheel.ring !== 'none' && (ringMode === 'rainbow' || ringMode === 'deck')) wheel.ringMode = ringMode;
    if (bool(p, 'underglow')) {
      wheel.underglow = true;
      if (colorOr(p, 'underglowColor')) wheel.underglowColor = colorOr(p, 'underglowColor');
    }
    if (bool(p, 'playhead')) wheel.playhead = true;
    const touchWanted = str(p, 'touch', 'auto');
    const touchByTop = top === 'vinyl' || top === 'touch-metal';
    const touch = motorized || touchWanted === 'auto' ? touchByTop : touchWanted === 'on';
    if (touch !== touchByTop) wheel.touch = touch;
    if (motorized && str(p, 'torque', 'high') === 'low') wheel.torque = 'low';
    const weight = str(p, 'weight', 'standard');
    if (weight === 'light' || weight === 'heavy') wheel.weight = weight;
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
    if (motorized || (touch && dia >= 127)) provides.push('deck.scratch');
    if (center === 'lcd' || center === 'screen-round') provides.push('deck.display');
    if (slip) provides.push('deck.slip');
    return finish(prims, provides, ctx);
  },
};
