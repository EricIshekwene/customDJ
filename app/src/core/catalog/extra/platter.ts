/**
 * Record platter for a turntable. Emits one `jog` primitive with the record-platter fields set (see
 * core/PRIMS-READY.md) plus the small things that live around a platter on a real deck: start/stop, speed
 * buttons, strobe lamp, target light and the 45 adaptor. Sizes from the library's component research:
 * 12 inch decks carry a 332 mm platter, platters run from 175 mm (portable) to 332 mm, 8 to 22 mm high.
 */
import type { Capability, JogPrim, ModuleDef, Primitive } from '../../types';
import { bool, color, colorOr, num, opt, range, select, str, text, toggle } from '../helpers';
import { GAP, btn, clamp, finish, oneOf } from '../deck/shared';

export const PLATTER_SIZES: Record<string, number> = { '12in': 332, '10in': 280, '7in': 200 };
const MATS = ['slipmat', 'rubber', 'cork', 'none'] as const;
const DRIVES = ['direct', 'belt'] as const;
const up05 = (v: number): number => Math.ceil(v * 2) / 2;

export const platter: ModuleDef = {
  type: 'platter',
  name: 'Record platter',
  category: 'deck',
  scope: 'deck',
  unique: true,
  engravable: true,
  blurb: 'The spinning plate a record sits on, with start and stop, speed buttons and a strobe to check the speed.',
  origin: 'DJ turntables and hi-fi record decks',
  suggestedFor: ['turntable'],
  params: [
    select('size', 'Platter size', 'Size', '12in', [
      opt('12in', '12 inch (332 mm)', 'Full size: plays albums and 12 inch singles. The DJ standard.'),
      opt('10in', '10 inch (280 mm)', 'A little smaller, for compact decks.'),
      opt('7in', '7 inch (200 mm)', 'Portable scratch decks. Larger records hang over the edge.'),
      opt('custom', 'Custom', 'Set the exact diameter.'),
    ], { help: 'How wide the platter is. A record can be bigger than the platter, but a full size platter is steadier.' }),
    range('diameter', 'Exact width', 'Size', 332, 170, 340, 1, 'mm', { visibleIf: { key: 'size', in: ['custom'] }, help: 'The width of the platter from edge to edge.' }),
    range('height', 'Platter height', 'Size', 18, 8, 24, 1, 'mm', { help: 'How far the platter stands above the top plate.' }),
    select('drive', 'Motor', 'Feel', 'direct', [
      opt('direct', 'Direct drive', 'The motor turns the platter itself. Fast start and strong pull: what DJs use.'),
      opt('belt', 'Belt drive', 'A rubber belt turns the platter. Quieter and cheaper, slower to start. For listening.'),
    ], { help: 'What turns the platter.' }),
    select('buttons', 'Buttons', 'Layout', 'start-33-45', [
      opt('start-33-45', 'Start and stop, 33, 45', 'The usual set.'),
      opt('start-33-45-78', 'Start and stop, 33, 45, 78', 'Adds a button for old 78 records.'),
      opt('start', 'Start and stop only', 'Speed is set somewhere else.'),
      opt('none', 'None', 'Add your own buttons as separate parts.'),
    ], { help: 'The buttons at the front left of the platter.' }),
    select('startShape', 'Start button', 'Layout', 'rect', [
      opt('rect', 'Large rectangle', 'The classic wide start and stop key.'),
      opt('round', 'Round', 'A round key, as on club players.'),
    ], { visibleIf: { key: 'buttons', in: ['start-33-45', 'start-33-45-78', 'start'] } }),
    toggle('strobe', 'Strobe dots and lamp', 'Rim', true, { help: 'Rows of dots on the rim and a small lamp. When the dots look still, the speed is exact.' }),
    color('strobeColor', 'Strobe light colour', 'Rim', { visibleIf: { key: 'strobe', in: [true] }, help: 'The colour of the lamp that lights the dots. Leave empty for the classic red.' }),
    color('rimColor', 'Rim colour', 'Rim', { help: 'The colour of the edge of the platter. Leave empty for silver.' }),
    select('rimFinish', 'Rim finish', 'Rim', 'auto', [
      opt('auto', 'As it comes'), opt('matte', 'Matte', 'Soft and non-reflective.'), opt('gloss', 'Gloss', 'Shiny lacquer.'),
      opt('brushed', 'Brushed', 'Fine brush lines in the metal.'), opt('chrome', 'Chrome', 'A mirror finish.'),
    ], { level: 'advanced', help: 'How the edge of the platter catches the light.' }),
    toggle('targetLight', 'Needle light', 'Lights', true, { help: 'A small pop-up light that shines on the needle, so you can find the start of a track in the dark.' }),
    toggle('adaptor', 'Adaptor for singles', 'Extras', true, { help: 'The puck that fits 7 inch singles with a big hole. It rests in a dimple at the back left.' }),
    select('mat', 'Mat', 'Top', 'slipmat', [
      opt('slipmat', 'Felt slipmat', 'Lets the record slip while the platter keeps turning: needed for scratching and cueing.'),
      opt('rubber', 'Rubber mat', 'Grips the record. For listening.'),
      opt('cork', 'Cork mat', 'A softer grip with less static.'),
      opt('none', 'Bare platter', 'No mat.'),
    ]),
    color('matColor', 'Mat colour', 'Top', { visibleIf: { key: 'mat', in: ['slipmat', 'rubber', 'cork'] }, help: 'Leave empty for black.' }),
    toggle('record', 'Show a record', 'Top', false, { help: 'Puts a record on the platter in the picture.' }),
    select('labelDisc', 'Record label', 'Top', 'plain', [
      opt('plain', 'Plain colour', 'A round paper label in one colour.'),
      opt('text', 'With your words', 'A label with a few words printed round it.'),
      opt('stripes', 'Stripes', 'A striped label, so you can see the record turn.'),
    ], { visibleIf: { key: 'record', in: [true] }, help: 'The round label in the middle of the record.' }),
    color('labelColor', 'Record label colour', 'Top', { visibleIf: { key: 'record', in: [true] }, help: 'Leave empty to use your accent colour.' }),
    text('labelText', 'Words on the label', 'Top', '', { visibleIf: { key: 'labelDisc', in: ['text'] }, help: 'Up to 16 letters, printed round the label.' }),
    select('marker', 'Position marker', 'Top', 'none', [
      opt('none', 'None'),
      opt('stripe-white', 'White stripe', 'A white line from the label to the edge.'),
      opt('stripe-color', 'Coloured stripe', 'The same line in a colour you pick.'),
      opt('sticker', 'Sticker dot', 'A small round dot near the edge, like the sticker DJs put on a record.'),
    ], { help: 'A mark that turns with the record, so you can see where the track is and how fast it spins.' }),
    color('markerColor', 'Marker colour', 'Top', { visibleIf: { key: 'marker', in: ['stripe-color', 'sticker'] }, help: 'Leave empty for white.' }),
    color('color', 'Platter colour', 'Rim'),
  ],
  layout(p, ctx) {
    const preset = str(p, 'size', '12in');
    const dia = clamp(preset === 'custom' ? num(p, 'diameter', 332) : PLATTER_SIZES[preset] ?? 332, 170, 340);
    const R = dia / 2;
    const clear = R + GAP;
    const drive = oneOf(str(p, 'drive', 'direct'), DRIVES, 'direct');
    const strobe = bool(p, 'strobe', true);
    const mat = oneOf(str(p, 'mat', 'slipmat'), MATS, 'slipmat');
    const disc: JogPrim = {
      id: 'platter', kind: 'jog', x: 0, y: 0, role: 'tt-platter', legendPos: 'none',
      diameter: dia, height: clamp(num(p, 'height', 18), 6, 26), top: 'vinyl', side: 'smooth', ring: 'none', center: 'none',
      motorized: true, tensionAdjust: false, color: colorOr(p, 'color'),
      record: true, strobeDots: strobe ? 4 : 0, platterMat: mat, slipmatColor: mat === 'none' ? undefined : colorOr(p, 'matColor'),
      spindle: 7.2, recordOn: bool(p, 'record'), labelColor: colorOr(p, 'labelColor'), drive,
    };
    // round 8 (shared with the jog): left out at their defaults, so an untouched platter is the round 7 object
    const labelDisc = str(p, 'labelDisc', 'plain');
    if (disc.recordOn && (labelDisc === 'text' || labelDisc === 'stripes')) {
      disc.labelDisc = labelDisc;
      const words = str(p, 'labelText').trim().slice(0, 16);
      if (labelDisc === 'text' && words) disc.labelText = words;
    }
    const marker = str(p, 'marker', 'none');
    if (marker === 'stripe-white' || marker === 'stripe-color') disc.marker = 'stripe';
    else if (marker === 'sticker') disc.marker = 'sticker';
    if (disc.marker && marker !== 'stripe-white' && colorOr(p, 'markerColor')) disc.markerColor = colorOr(p, 'markerColor');
    if (colorOr(p, 'rimColor')) disc.rimColor = colorOr(p, 'rimColor');
    const rimFinish = str(p, 'rimFinish', 'auto');
    if (rimFinish === 'matte' || rimFinish === 'gloss' || rimFinish === 'brushed' || rimFinish === 'chrome') disc.rimFinish = rimFinish;
    if (strobe && colorOr(p, 'strobeColor')) disc.sideDotsColor = colorOr(p, 'strobeColor');
    const prims: Primitive[] = [disc];
    const provides: Capability[] = ['tt.platter', 'deck.jog', 'deck.scratch', 'deck.pitchBend'];

    /** lowest y (toward the DJ) at which a box between x0 and x1 clears the platter by GAP */
    const below = (x0: number, x1: number): number => {
      const nearest = x0 <= 0 && x1 >= 0 ? 0 : Math.min(Math.abs(x0), Math.abs(x1));
      return nearest >= clear ? 0 : Math.sqrt(clear * clear - nearest * nearest);
    };

    // front left: start/stop, then the speed buttons, bottoms on one line, tucked into the corner the platter leaves free
    const which = oneOf(str(p, 'buttons', 'start-33-45'), ['start-33-45', 'start-33-45-78', 'start', 'none'] as const, 'start-33-45');
    const row: Array<{ id: string; w: number; h: number; make: (x: number, y: number) => Primitive }> = [];
    if (which !== 'none') {
      const round = str(p, 'startShape', 'rect') === 'round';
      const [w, h] = round ? [30, 30] : [38, 26];
      row.push({ id: 'start', w, h, make: (x, y) => btn('start', x, y, w, h, { role: 'play', shape: round ? 'round' : 'rect', style: 'hard', icon: 'play-pause', legend: 'START·STOP', lit: true }) });
      provides.push('tt.startStop', 'deck.play');
    }
    if (which === 'start-33-45' || which === 'start-33-45-78') {
      for (const s of which === 'start-33-45-78' ? ['33', '45', '78'] : ['33', '45']) {
        row.push({ id: `speed-${s}`, w: 18, h: 12, make: (x, y) => btn(`speed-${s}`, x, y, 18, 12, { role: `tt-${s}`, style: 'hard', legend: s, lit: s === '33' }) });
      }
      provides.push('tt.speed');
    }
    let startTop = R;
    if (row.length) {
      let x = -R;
      const spots = row.map((b) => { const x0 = x; x += b.w + 3; return { b, x0, x1: x0 + b.w }; });
      const bottom = up05(Math.max(...spots.map((s) => below(s.x0, s.x1) + s.b.h)));
      for (const s of spots) prims.push(s.b.make(s.x0 + s.b.w / 2, bottom - s.b.h / 2));
      startTop = bottom - row[0].h;
    }
    if (strobe) {
      // the strobe lamp sits at the left edge above the start button, where the platter rim passes it
      const y = Math.min(up05(below(-R, -R + 16) + 8), startTop - GAP - 8);
      prims.push(btn('strobe', -R + 8, y, 16, 16, { role: 'tt-strobe', shape: 'round', style: 'hard', lit: true, legendPos: 'none' }));
    }
    if (bool(p, 'targetLight', true)) {
      const y = up05(below(R - 14, R) + 7);
      prims.push(btn('target-light', R - 7, y, 14, 14, { role: 'tt-target-light', shape: 'round', style: 'hard', legendPos: 'none' }));
    }
    if (bool(p, 'adaptor', true)) {
      const y = -up05(below(-R, -R + 38) + 19);
      prims.push(btn('adaptor', -R + 19, y, 38, 38, { role: 'tt-adaptor', shape: 'round', style: 'hard', led: 'none', legendPos: 'none' }));
    }
    return finish(prims, provides, ctx);
  },
};
