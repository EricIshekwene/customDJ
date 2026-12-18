/**
 * Round 8: the editable jog (every visible piece is a choice, grouped for the editor, priced, old builds still read),
 * the performer gaps (each a setting whose default changes nothing), wording for beginners and for every kind of gear.
 */
import { beforeAll, describe, expect, it } from 'vitest';
import { emptyBuild } from '../defaults';
import { priceBuild, pricePrimitive } from '../pricing/engine';
import { partPrice } from '../pricing/partPrice';
import { allModuleDefs, getModuleDef } from '../registry';
import { fillParams, resolveBuild } from '../resolve';
import { sanitizeBuild } from '../sanitize';
import { TEMPLATES, buildFromTemplate } from '../templates';
import type { Build, ButtonPrim, FaderPrim, JogPrim, KnobPrim, ModuleLayout, Params, Primitive } from '../types';
import { DECK_COLORS, JOG_DISPLAYS, JOG_GROUPS, JOG_GUIDE_CHOICES, deckColor, jogDisplay, upgradeJogParams } from './deck/jog';
import { parseCells } from './extra/banks';
import { loadCatalog } from './index';
import { SPACINGS } from './spacing';
import { checkModuleDef, layoutProblems } from './testkit';
import { DEFAULT_HELP, FIXES } from './wording';

beforeAll(() => loadCatalog());

const lay = (type: string, params: Params = {}, base: Build['base'] = 'controller'): ModuleLayout => {
  const def = getModuleDef(type)!;
  return def.layout(fillParams(def, params), { base, deck: 1, channel: 1 });
};
const wheel = (params: Params = {}): JogPrim => lay('jog', params).primitives.find((p): p is JogPrim => p.kind === 'jog')!;
const disc = (params: Params = {}): JogPrim => lay('platter', params, 'turntable').primitives.find((p): p is JogPrim => p.kind === 'jog')!;
const price = (p: Primitive): number => pricePrimitive(p);
const first = <K extends Primitive['kind']>(l: ModuleLayout, kind: K): Extract<Primitive, { kind: K }> => l.primitives.find((p): p is Extract<Primitive, { kind: K }> => p.kind === kind)!;

/** the fields a round 7 jog had: an untouched round 8 jog must have exactly these */
const R7_KEYS = ['center', 'color', 'diameter', 'engraving', 'height', 'id', 'kind', 'legendPos', 'motorized', 'ring', 'ringColor', 'role', 'side', 'tensionAdjust', 'top', 'x', 'y'];

describe('the editable jog', () => {
  it('an untouched jog is the round 7 primitive: no new field, same price', () => {
    expect(Object.keys(wheel()).sort()).toEqual(R7_KEYS);
    expect(Object.keys(wheel({ motorized: true, size: '7in', rim: 'strobe', slipmat: 'grey', center: 'screen-round' })).sort())
      .toEqual([...R7_KEYS, 'rim', 'slipmat'].sort());
    // 6 inch touch jog with a light ring: assembly 38 + metal top 5 + dimpled side 1.5 + ring 6
    expect(price(wheel())).toBe(50.5);
  });

  it('every setting has a group from the six sections, a label and a one-line help; choices are explained', () => {
    const def = getModuleDef('jog')!;
    const groups = new Set(def.params.map((p) => p.group));
    for (const g of JOG_GROUPS) expect(groups.has(g), g).toBe(true);
    for (const p of def.params) {
      if (p.key === 'spacing') continue;
      expect(JOG_GROUPS as readonly string[], `${p.key} group`).toContain(p.group);
      expect(p.help, `${p.key} help`).toBeTruthy();
      expect(p.help!.length, `${p.key} help is one line`).toBeLessThanOrEqual(190);
      expect(p.label, `${p.key} label`).toMatch(/^[A-Z][^A-Z]*$|^[A-Z][a-z]+ on\/off key$/); // sentence case, no shouting
    }
    // the sections the editor shows, in order, each with at least three settings
    for (const g of JOG_GROUPS) expect(def.params.filter((p) => p.group === g).length, g).toBeGreaterThanOrEqual(3);
    expect(checkModuleDef(def)).toEqual([]);
    expect(def.engravable).toBe(true);
    // the guided chapter asks the centre display, never the hidden old `center`
    for (const k of JOG_GUIDE_CHOICES) expect(def.params.some((p) => p.key === k), k).toBe(true);
    expect(JOG_GUIDE_CHOICES).toContain('display');
    expect(JOG_GUIDE_CHOICES as readonly string[]).not.toContain('center');
  });

  it('size: free diameter, height and a well', () => {
    expect(wheel({ size: 'custom', diameter: 60 }).diameter).toBe(60);
    expect(wheel({ size: 'custom', diameter: 320 }).diameter).toBe(320);
    expect(wheel({ height: 26 }).height).toBe(26);
    expect(wheel({ sink: 6 }).sink).toBe(6);
    expect(lay('jog', { sink: 6 }).w).toBe(lay('jog').w); // the well lives inside the part's own padding
    expect(price(wheel({ sink: 6 }))).toBeGreaterThan(price(wheel()));
  });

  it('top: six surfaces, top colour, slipmat, label disc and position marker', () => {
    for (const top of ['touch-metal', 'vinyl', 'textured', 'brushed', 'glass', 'acrylic']) expect(wheel({ top }).top).toBe(top);
    expect(price(wheel({ top: 'glass' }))).toBeGreaterThan(price(wheel({ top: 'textured' })));
    expect(wheel({ labelDisc: 'text', labelText: 'my first deck and more', labelColor: '#ff0000' })).toMatchObject({ labelDisc: 'text', labelText: 'my first deck an', labelColor: '#ff0000' });
    expect(wheel({ labelDisc: 'stripes' }).labelDisc).toBe('stripes');
    expect(wheel({ labelDisc: 'plain', labelText: 'x' }).labelText).toBeUndefined();
    expect(wheel({ marker: 'stripe-white', markerColor: '#00ff00' })).toMatchObject({ marker: 'stripe' });
    expect(wheel({ marker: 'stripe-white', markerColor: '#00ff00' }).markerColor).toBeUndefined();
    expect(wheel({ marker: 'stripe-color', markerColor: '#00ff00' })).toMatchObject({ marker: 'stripe', markerColor: '#00ff00' });
    expect(wheel({ marker: 'sticker' }).marker).toBe('sticker');
    for (const p of [{ labelDisc: 'plain' }, { marker: 'sticker' }, { slipmat: 'red' }] as Params[]) expect(price(wheel(p)), JSON.stringify(p)).toBeGreaterThan(price(wheel()));
  });

  it('centre display: seven choices, size, content, colour and brightness reach the primitive', () => {
    expect(wheel({ display: 'none' }).display).toBeUndefined();
    for (const kind of JOG_DISPLAYS) {
      const w = wheel({ display: kind, size: '7in' });
      expect(w.display, kind).toBe(kind);
      expect(w.displaySize).toBe(0.4);
      expect(jogDisplay(w)?.kind).toBe(kind);
    }
    const w = wheel({ display: 'screen-round', displaySize: 55, displayContent: 'text', displayText: 'eric on the decks', displayColor: 'amber', displayBrightness: 60, size: '7in' });
    expect(w).toMatchObject({ display: 'screen-round', displaySize: 0.55, displayContent: 'text', displayText: 'ERIC ON THE ', displayColor: 'amber', displayBrightness: 0.6, center: 'screen-round' });
    expect(w.displayText!.length).toBeLessThanOrEqual(12);
    expect(jogDisplay(w)).toEqual({ kind: 'screen-round', size: 0.55, content: 'text', text: 'ERIC ON THE ', color: 'amber', brightness: 0.6 });
    for (const content of ['bpm', 'waveform', 'time', 'key', 'deck', 'art', 'needle', 'text', 'off']) expect(wheel({ display: 'screen-square', displayContent: content }).displayContent).toBe(content);
    for (const c of ['white', 'blue', 'amber', 'green', 'rainbow', 'deck']) expect(wheel({ display: 'led-ring', displayColor: c }).displayColor).toBe(c);
    // "ring and number" only shows numbers and words
    expect(wheel({ display: 'split', displayContent: 'waveform' }).displayContent).toBe('bpm');
    expect(wheel({ display: 'split', displayContent: 'key' }).displayContent).toBe('key');
    // a screen gives the deck its display; a badge or a ring of lights does not
    expect(lay('jog', { display: 'screen-square' }).provides).toContain('deck.display');
    expect(lay('jog', { display: 'split' }).provides).toContain('deck.display');
    expect(lay('jog', { display: 'led-ring' }).provides).not.toContain('deck.display');
    // too small for a screen: a ring of lights instead
    expect(wheel({ display: 'screen-round', size: 'mini' }).display).toBe('led-ring');
    expect(deckColor(1)).toBe(DECK_COLORS[0]);
    expect(deckColor(6)).toBe(DECK_COLORS[1]);
  });

  it('old saved builds: `center` still draws and prices the same, and equals the new `display`', () => {
    for (const [center, display, size, content] of [['screen-round', 'screen-round', 40, 'needle'], ['lcd', 'screen-small', 36, 'waveform'], ['led-marker', 'led-ring', 36, 'needle'], ['logo', 'logo', 36, 'off']] as Array<[string, string, number, string]>) {
      const old = wheel({ center, size: '7in' });
      const now = wheel({ display, displaySize: size, displayContent: content, size: '7in' });
      expect(old.center).toBe(center);
      expect(old.display).toBeUndefined(); // an old build resolves to the very same primitive as before
      expect(now.center).toBe(center);
      expect(price(now), center).toBe(price(old));
      expect(jogDisplay(old)?.kind).toBe(display);
      expect(jogDisplay(old)?.size).toBe(jogDisplay(now)?.size);
      expect(lay('jog', { center, size: '7in' }).provides).toEqual(lay('jog', { display, size: '7in' }).provides);
      expect(upgradeJogParams({ center, size: '7in' })).toEqual({ size: '7in', display, displaySize: size, displayContent: content });
    }
    expect(jogDisplay(wheel())).toBeNull();
    expect(upgradeJogParams({ size: '6in' })).toEqual({ size: '6in' });
    expect(upgradeJogParams({ center: 'none', size: '6in' })).toEqual({ size: '6in' });
    expect(upgradeJogParams({ center: 'lcd', display: 'split' })).toEqual({ display: 'split' }); // the new setting wins
    expect(getModuleDef('jog')!.upgrade).toBe(upgradeJogParams);
    // the new setting wins over a stale old one in the layout too
    expect(wheel({ center: 'lcd', display: 'logo', size: '7in' })).toMatchObject({ display: 'logo', center: 'logo' });
    // an old build survives sanitize with its centre
    const b: Build = { ...emptyBuild('controller'), modules: [{ id: 'j', type: 'jog', x: 10, y: 10, rot: 0, deck: 1, params: { center: 'screen-round', size: '7in' } }] };
    const clean = sanitizeBuild(JSON.parse(JSON.stringify(b)))!;
    const kept = resolveBuild(clean).primitives.find((p) => p.prim.kind === 'jog')!.prim as JogPrim;
    expect(jogDisplay(kept)?.kind).toBe('screen-round');
    // the hidden old setting is never offered: its visibleIf cannot match
    const centre = getModuleDef('jog')!.params.find((p) => p.key === 'center')!;
    expect(getModuleDef('jog')!.params.find((p) => p.key === 'display')!.options!.map((o) => o.value)).not.toContain(centre.visibleIf!.in[0]);
  });

  it('rim: six styles, colour and finish, lit side dots, side wall height', () => {
    for (const rim of ['plain', 'dimpled', 'ribbed', 'strobe', 'knurled', 'finger-grooves']) expect(wheel({ rim }).rim).toBe(rim);
    expect(wheel({ rimColor: '#c0a060', rimFinish: 'chrome' })).toMatchObject({ rimColor: '#c0a060', rimFinish: 'chrome' });
    expect(wheel({ sideDots: 'single' }).sideDots).toBe(1);
    expect(wheel({ sideDots: 'double', sideDotsColor: '#ff2020' })).toMatchObject({ sideDots: 2, sideDotsColor: '#ff2020' });
    expect(wheel({ sideDotsColor: '#ff2020' }).sideDotsColor).toBeUndefined();
    expect(wheel({ sideHeight: 10 }).sideHeight).toBe(10);
    expect(wheel({ sideHeight: 30 }).sideHeight).toBeUndefined(); // taller than the wheel: a straight wall
    expect(price(wheel({ sideDots: 'double' }))).toBeGreaterThan(price(wheel({ sideDots: 'single' })));
    for (const p of [{ rimColor: '#111111' }, { rimFinish: 'chrome' }, { sideDots: 'single' }, { sideHeight: 8 }, { rim: 'knurled' }] as Params[]) expect(price(wheel(p)), JSON.stringify(p)).toBeGreaterThan(price(wheel()));
  });

  it('lights: ring colours, underglow and the moving position light', () => {
    expect(wheel({ ringMode: 'rainbow' }).ringMode).toBe('rainbow');
    expect(wheel({ ringMode: 'deck' }).ringMode).toBe('deck');
    expect(wheel({ ring: 'none', ringMode: 'rainbow' }).ringMode).toBeUndefined();
    expect(wheel({ underglow: true, underglowColor: '#00ffaa' })).toMatchObject({ underglow: true, underglowColor: '#00ffaa' });
    expect(wheel({ playhead: true }).playhead).toBe(true);
    for (const p of [{ ringMode: 'rainbow' }, { underglow: true }, { playhead: true }] as Params[]) expect(price(wheel(p)), JSON.stringify(p)).toBeGreaterThan(price(wheel()));
  });

  it('feel: touch, motor strength, weight', () => {
    expect(wheel({ touch: 'auto' }).touch).toBeUndefined();
    expect(wheel({ touch: 'off' }).touch).toBe(false);
    expect(lay('jog', { touch: 'off' }).provides).not.toContain('deck.scratch');
    expect(wheel({ top: 'textured', touch: 'on' }).touch).toBe(true);
    expect(lay('jog', { top: 'textured', touch: 'on' }).provides).toContain('deck.scratch');
    expect(price(wheel({ touch: 'off' }))).toBeLessThan(price(wheel()));
    expect(wheel({ motorized: true, torque: 'low' }).torque).toBe('low');
    expect(wheel({ torque: 'low' }).torque).toBeUndefined();
    expect(price(wheel({ motorized: true, torque: 'low' }))).toBeLessThan(price(wheel({ motorized: true })));
    expect(wheel({ weight: 'heavy' }).weight).toBe('heavy');
    expect(price(wheel({ weight: 'heavy' }))).toBeGreaterThan(price(wheel()));
    expect(price(wheel({ weight: 'light' }))).toBeLessThan(price(wheel()));
    expect(lay('jog', { vinylButton: true, tensionAdjust: true }).primitives.map((p) => p.id)).toEqual(expect.arrayContaining(['vinyl', 'jog-adjust']));
  });

  it('everything at once stays a valid layout at every spacing, and the part price follows', () => {
    const all: Params = { size: '8.5in', sink: 4, top: 'glass', labelDisc: 'stripes', marker: 'sticker', display: 'split', displaySize: 60, displayColor: 'deck', rim: 'knurled', rimColor: '#222222', rimFinish: 'brushed', sideDots: 'double', sideHeight: 9, ringMode: 'rainbow', underglow: true, playhead: true, weight: 'heavy', tensionAdjust: true, vinylButton: true, slipButton: true };
    for (const spacing of SPACINGS) expect(layoutProblems(lay('jog', { ...all, spacing }), `jog all ${spacing}`)).toEqual([]);
    expect(partPrice('jog', all)).toBeGreaterThan(partPrice('jog', { size: '8.5in' }));
    expect(Number.isFinite(priceBuild(resolveBuild({ ...emptyBuild('controller'), modules: [{ id: 'j', type: 'jog', x: 10, y: 10, rot: 0, deck: 1, params: all }] })).total)).toBe(true);
  });

  it('the record platter shares label, marker, rim and strobe colour', () => {
    expect(Object.keys(disc()).sort()).not.toContain('marker');
    expect(disc({ marker: 'stripe-white' }).marker).toBe('stripe');
    expect(disc({ record: true, labelDisc: 'stripes' }).labelDisc).toBe('stripes');
    expect(disc({ labelDisc: 'stripes' }).labelDisc).toBeUndefined(); // no record shown, no label
    expect(disc({ rimColor: '#333333', rimFinish: 'gloss', strobeColor: '#3b9dff' })).toMatchObject({ rimColor: '#333333', rimFinish: 'gloss', sideDotsColor: '#3b9dff' });
    expect(price(disc({ marker: 'sticker', strobeColor: '#3b9dff' }))).toBeGreaterThan(price(disc()));
    expect(getModuleDef('platter')!.engravable).toBe(true);
    expect(checkModuleDef(getModuleDef('platter')!)).toEqual([]);
  });
});

describe('performer gaps: each a setting whose default changes nothing', () => {
  it('effect paddles can lie flat in a square well', () => {
    expect(first(lay('fx-paddles'), 'switch').flat).toBeUndefined();
    const flat = first(lay('fx-paddles', { look: 'flat', size: 'large' }), 'switch');
    expect(flat).toMatchObject({ style: 'paddle', flat: true, w: 34, h: 34 });
    expect(price(flat)).toBeGreaterThan(price(first(lay('fx-paddles', { size: 'large' }), 'switch')));
    expect(layoutProblems(lay('fx-paddles', { look: 'flat', size: 'large', display: true }), 'flat paddles')).toEqual([]);
  });

  it('edge-lit keys (lit outline, dark face) and all-white backlit keys', () => {
    const stack = lay('transport', { style: 'square-stack', keyLight: 'edge' }).primitives.filter((p): p is ButtonPrim => p.kind === 'button');
    expect(stack.length).toBeGreaterThanOrEqual(3);
    for (const b of stack) { expect(b.edgeLit).toBe(true); expect(b.glow ?? b.color).toBeTruthy(); }
    expect(stack.find((b) => b.role === 'sync')!.glow).toBe('#3b9dff');
    expect(lay('transport', { style: 'square-stack' }).primitives.some((p) => p.kind === 'button' && p.edgeLit)).toBe(false);
    for (const b of lay('transport', { keyLight: 'white' }).primitives.filter((p): p is ButtonPrim => p.kind === 'button')) expect(b).toMatchObject({ style: 'backlit', glow: '#f2f4f8', lit: true });
    expect(first(lay('single-button', { style: 'edge-lit', glow: '#2bff6a' }), 'button')).toMatchObject({ edgeLit: true, style: 'hard', glow: '#2bff6a', lit: true });
    expect(first(lay('button-grid', { style: 'edge-lit' }), 'button')).toMatchObject({ edgeLit: true, glow: '#f2f4f8' });
    expect(price(first(lay('single-button', { style: 'edge-lit' }), 'button'))).toBeGreaterThan(price(first(lay('single-button', { style: 'hard' }), 'button')));
  });

  it('level meters in white, blue or green', () => {
    expect(first(lay('single-meter'), 'meter').color).toBeUndefined();
    expect(first(lay('single-meter', { ledColor: 'white' }), 'meter').color).toBe('#f2f4f8');
    expect(first(lay('master-meter', { ledColor: 'blue' }), 'meter').color).toBe('#3b9dff');
    expect(first(lay('single-meter', { ledColor: 'green' }), 'meter').color).toBe('#2bff6a');
    expect(price(first(lay('single-meter', { ledColor: 'white' }), 'meter'))).toBeGreaterThan(price(first(lay('single-meter'), 'meter')));
  });

  it('a second legend line and its colour on keys and knob cells, with room for it', () => {
    const key = first(lay('single-button', { legend: 'sync', legend2: 'beat sync', legend2Color: '#ff8a1f' }), 'button');
    expect(key).toMatchObject({ legend: 'SYNC', legend2: 'BEAT SYNC', legend2Color: '#ff8a1f' });
    expect(lay('single-button', { legend2: 'x' }).d).toBeGreaterThan(lay('single-button').d);
    expect(first(lay('single-button'), 'button').legend2).toBeUndefined();
    const bank = lay('knob-bank', { rows: 2, cols: 2, legends: 'custom', legendText: 'a,b,c,d', legendText2: 'one,,three', legend2Color: '#ff8a1f' });
    const knobs = bank.primitives.filter((p): p is KnobPrim => p.kind === 'knob');
    expect(knobs.map((k) => k.legend2)).toEqual(['ONE', undefined, 'THREE', undefined]);
    expect(knobs[0].legend2Color).toBe('#ff8a1f');
    expect(bank.d).toBeGreaterThan(lay('knob-bank', { rows: 2, cols: 2, legends: 'custom', legendText: 'a,b,c,d' }).d);
    expect(layoutProblems(bank, 'two-line bank')).toEqual([]);
    expect(first(lay('button-grid', { style: 'hard', legendText2: 'shift' }), 'button').legend2).toBe('SHIFT');
    expect(first(lay('single-knob', { legend: 'filter', legend2: 'res' }), 'knob').legend2).toBe('RES');
  });

  it('tick scales beside faders and round knobs, with numbers', () => {
    expect(first(lay('tempo'), 'fader')).toMatchObject({ scale: true });
    expect(first(lay('tempo'), 'fader').scaleNumbers).toBeUndefined();
    expect(first(lay('tempo', { scale: 'numbers' }), 'fader')).toMatchObject({ scale: true, scaleNumbers: 'tempo' });
    expect(first(lay('tempo', { scale: 'none' }), 'fader').scale).toBe(false);
    expect(first(lay('fader-bank', { scale: true, scaleNumbers: true }), 'fader').scaleNumbers).toBe('level');
    expect(first(lay('single-fader', { scaleNumbers: true }), 'fader').scaleNumbers).toBe('level');
    expect(first(lay('knob-bank', { tickRing: true, tickNumbers: true }), 'knob')).toMatchObject({ tickRing: true, tickNumbers: true });
    expect(first(lay('knob-bank', { tickNumbers: true }), 'knob').tickNumbers).toBeUndefined();
    expect(first(lay('single-knob', { tickRing: true, tickNumbers: true }), 'knob').tickNumbers).toBe(true);
  });

  it('mixed knob sizes and empty cells in one bank, and 18 mm caps', () => {
    expect(parseCells('1.1=18, 2.3=empty, nonsense, 9.9=0')).toEqual(new Map<string, number | 'empty'>([['1.1', 18], ['2.3', 'empty']]));
    const plain = lay('knob-bank', { rows: 2, cols: 4, size: 'small', gap: 12 });
    const mixed = lay('knob-bank', { rows: 2, cols: 4, size: 'small', gap: 12, cells: '1.1=18, 2.3=empty' });
    const knobs = mixed.primitives.filter((p): p is KnobPrim => p.kind === 'knob');
    expect(knobs).toHaveLength(7);
    expect(knobs.map((k) => k.id)).not.toContain('knob-7');
    expect(knobs.find((k) => k.id === 'knob-1')!.diameter).toBe(18);
    expect(knobs.find((k) => k.id === 'knob-2')!.diameter).toBe(11);
    // the grid does not move: every knob keeps its cell centre
    const at = (l: ModuleLayout, id: string): number[] => { const k = l.primitives.find((p) => p.id === id)!; return [k.x, k.y]; };
    expect(at(mixed, 'knob-8')[0] - at(mixed, 'knob-5')[0]).toBe(at(plain, 'knob-8')[0] - at(plain, 'knob-5')[0]);
    expect(layoutProblems(mixed, 'mixed bank')).toEqual([]);
    // a cap never outgrows its cell
    expect(lay('knob-bank', { size: 'small', gap: 4, cells: '1.1=40' }).primitives.filter((p): p is KnobPrim => p.kind === 'knob')[0].diameter).toBeLessThanOrEqual(13);
    expect(first(lay('knob-bank', { size: 'medium' }), 'knob').diameter).toBe(18);
    expect(lay('encoder-bank', { cols: 4, cells: '1.2=empty' }).primitives.filter((p) => p.kind === 'encoder')).toHaveLength(3);
    expect(lay('knob-bank').primitives).toHaveLength(8);
  });

  it('lit fader slots', () => {
    const f = (l: ModuleLayout): FaderPrim => first(l, 'fader');
    expect(f(lay('fader-bank')).slotLight).toBeUndefined();
    expect(f(lay('fader-bank', { slotLight: 'blue' })).slotLight).toBe('#3b9dff');
    expect(f(lay('single-fader', { slotLight: 'accent' })).slotLight).toBe('accent');
    expect(f(lay('tempo', { slotLight: 'white' })).slotLight).toBe('#f2f4f8');
    expect(price(f(lay('fader-bank', { slotLight: 'blue' })))).toBeGreaterThan(price(f(lay('fader-bank'))));
  });

  it('headphone and microphone sockets are parts for the top or the front wall', () => {
    const def = getModuleDef('socket')!;
    expect(def.faces).toEqual(['top', 'front']);
    expect(lay('socket').primitives.map((p) => p.kind === 'switch' && p.media)).toEqual(['jack-6.35', 'jack-3.5']);
    expect(lay('socket', { kind: 'mic' }).primitives.map((p) => p.kind === 'switch' && p.media)).toEqual(['combo']);
    expect(lay('socket', { kind: 'mic', micPlug: 'xlr' }).primitives.map((p) => p.kind === 'switch' && p.media)).toEqual(['xlr']);
    expect(lay('socket', { phonesPlug: '3.5', spacing: 'tight' }).d).toBeLessThanOrEqual(36); // fits a low front lip
    expect(price(lay('socket', { kind: 'mic', micPlug: 'xlr' }).primitives[0])).toBe(2.8);
    expect(partPrice('socket')).toBeGreaterThanOrEqual(5);
    // on the front wall of a real build: no errors from the part itself
    const b: Build = { ...emptyBuild('controller'), modules: [{ id: 's', type: 'socket', x: 20, y: 4, rot: 0, face: 'front', params: {} }] };
    const clean = sanitizeBuild(JSON.parse(JSON.stringify(b)))!;
    expect(clean.modules[0].face).toBe('front');
    expect(resolveBuild(clean).modules[0].face).toBe('front');
  });

  it('the pad display strip shows your words', () => {
    const strip = (params: Params): Primitive => lay('pads', { modeRow: '4', displayStrip: true, ...params }).primitives.find((p) => p.id === 'mode-display')!;
    expect(strip({})).not.toHaveProperty('text');
    expect(strip({ stripText: 'hot cue  roll  slicer  sampler' })).toMatchObject({ kind: 'screen', content: 'text', text: 'HOT CUE  ROLL  SLICER  SAMPLER' });
  });

  it('parts with a large flat face say so; small controls never do', () => {
    const yes = allModuleDefs().filter((d) => d.engravable).map((d) => d.type).sort();
    expect(yes).toEqual(['deck-display', 'jog', 'main-display', 'platter']);
  });
});

describe('wording', () => {
  it('every setting of every part has a label, a help line and no controller-only wording', () => {
    for (const def of allModuleDefs()) {
      for (const p of def.params) {
        expect(p.help, `${def.type}.${p.key} help`).toBeTruthy();
        const texts = [p.label, p.help ?? '', ...(p.options ?? []).flatMap((o) => [o.label, o.hint ?? ''])];
        for (const t of texts) {
          expect(t, `${def.type}.${p.key}`).not.toMatch(/usual controller|controller (length|size|style|standard|pad)|System step|RGB|capacitive|\bVTA\b|[Cc]ontactless|beatmatch/);
        }
      }
    }
  });

  it('R7-4: every choice of every part has a one-line description, in plain words', () => {
    /** shorthand a beginner would not know; allowed only in brackets after the plain words, so search still finds it */
    const JARGON = /\b(FX|LEDs?|EQ|encoder)\b/;
    const bare = (label: string): string => label.replace(/\([^)]*\)/g, '');
    const missing: string[] = [];
    for (const def of allModuleDefs()) {
      for (const p of def.params) {
        for (const o of p.options ?? []) {
          const where = `${def.type}.${p.key}=${o.value}`;
          if (!o.hint) { missing.push(where); continue; }
          expect(o.hint.length, where).toBeLessThanOrEqual(130);
          expect(o.hint, where).toMatch(/^[A-Z0-9]/);
          expect(bare(o.label), where).not.toMatch(JARGON);
        }
      }
      for (const p of def.params) expect(bare(p.label), `${def.type}.${p.key}`).not.toMatch(JARGON);
    }
    expect(missing).toEqual([]);
    // the one the user test named, and the shared fallbacks
    const tonearm = getModuleDef('tonearm')!.params.find((p) => p.key === 'shape')!;
    expect(tonearm.options!.find((o) => o.value === 'j')!.hint).toMatch(/bend/);
    const hint = (type: string, key: string, value: string): string | undefined => getModuleDef(type)!.params.find((p) => p.key === key)!.options!.find((o) => o.value === value)!.hint;
    expect(hint('jog', 'slipmat', 'red')).toBe('A red felt mat.');
    expect(hint('pads', 'modeRow', '4')).toMatch(/^4 small keys/);
    expect(hint('single-knob', 'function', 'eq-low')).toMatch(/bass/);
    expect(getModuleDef('single-knob')!.params[0].options!.find((o) => o.value === 'fx-depth')!.label).toBe('Effect amount');
    expect(getModuleDef('channel-strip')!.params.find((p) => p.key === 'eq')!.label).toBe('Tone knobs (EQ)');
    // values and defaults are untouched by the wording
    expect(getModuleDef('single-knob')!.params[0].options!.map((o) => o.value)).toContain('fx-depth');
  });

  it('tempo, platter and tonearm read right on a turntable, a player and a mixer', () => {
    const tempo = getModuleDef('tempo')!;
    const travel = tempo.params.find((p) => p.key === 'travel')!;
    expect(travel.options!.find((o) => o.value === 'standard')!.hint).toBe('The length most DJ gear uses.');
    expect(JSON.stringify([tempo.blurb, tempo.params])).not.toMatch(/controller/i);
    expect(tempo.suggestedFor).toContain('turntable');
    // on a record deck the fader is printed PITCH; everywhere else TEMPO
    expect(first(lay('tempo', {}, 'turntable'), 'fader').legend).toBe('PITCH');
    expect(first(lay('tempo', {}, 'controller'), 'fader').legend).toBe('TEMPO');
    expect(first(lay('tempo', {}, 'player'), 'fader').legend).toBe('TEMPO');
    expect(lay('tempo', {}, 'turntable').w).toBe(lay('tempo').w);
    for (const type of ['platter', 'tonearm']) expect(JSON.stringify(getModuleDef(type)!.params), type).not.toMatch(/controller/i);
    // every fix and default points at something real
    for (const key of Object.keys(FIXES)) {
      const [type, rest] = [key.slice(0, key.indexOf('.')), key.slice(key.indexOf('.') + 1)];
      const [param, value] = rest.split('=');
      const defs = type === '*' ? allModuleDefs() : [getModuleDef(type)!];
      expect(defs.every(Boolean), key).toBe(true);
      const hits = defs.flatMap((d) => d.params.filter((p) => p.key === param && (value === undefined || p.options?.some((o) => o.value === value))));
      expect(hits.length, key).toBeGreaterThan(0);
    }
    expect(Object.keys(DEFAULT_HELP).length).toBeGreaterThan(40);
  });
});

describe('prices: the templates did not move', () => {
  /** rounded total, parts and assembly of every template, measured before round 8 (the same numbers round 7 pinned) */
  const BEFORE: Record<string, [number, number, number]> = {
    'ctl-essentials': [960, 444.02, 75.9], 'ctl-performance': [1760, 855.74, 96.6], 'ctl-battle': [1710, 850, 76.2], // round 12: taller bodies, end caps and panels are priced; round 13: motorized platters +$80 a deck (was 150)
    'ctl-pocket': [570, 244.88, 63.9], 'ply-club': [1110, 540.88, 59.2], 'ply-compact': [810, 380.17, 55],
    // R5-7 (round 9): mix-battle 10 mm wider so its back sockets fit (was 890, 428.87)
    'mix-club': [900, 427.85, 60.5], 'mix-battle': [750, 352.59, 54.5] /* round 13: magnetic line faders priced as line faders */, 'mix-rotary': [710, 329.72, 52.7],
    'tt-direct': [1350, 679.7, 52] /* round 13: motor adder 80 */, 'add-pads': [360, 141.6, 52.4],
  };
  it('to the cent', () => {
    for (const t of TEMPLATES) {
      const p = priceBuild(resolveBuild(buildFromTemplate(t.base, t.id)));
      if (BEFORE[t.id]) expect([t.id, p.total, p.parts, p.assembly]).toEqual([t.id, ...BEFORE[t.id]]);
    }
    expect(TEMPLATES.filter((t) => BEFORE[t.id]).length).toBe(11);
  });

  it('turning old `center` settings into `display` (ModuleDef.upgrade) keeps every template price and every drawn centre', () => {
    const upgraded = (b: Build): Build => ({ ...b, modules: b.modules.map((m) => ({ ...m, params: getModuleDef(m.type)?.upgrade?.(m.params) ?? m.params })) });
    let jogs = 0;
    for (const t of TEMPLATES) {
      const before = buildFromTemplate(t.base, t.id);
      const after = upgraded(before);
      const p0 = priceBuild(resolveBuild(before));
      const p1 = priceBuild(resolveBuild(after));
      expect([t.id, p1.total, p1.parts, p1.assembly]).toEqual([t.id, p0.total, p0.parts, p0.assembly]);
      const centres = (b: Build): unknown[] => resolveBuild(b).primitives.filter((r) => r.prim.kind === 'jog').map((r) => { const d = jogDisplay(r.prim as JogPrim); return d && [d.kind, d.size]; });
      expect(centres(after), t.id).toEqual(centres(before));
      for (const m of after.modules) if (m.type === 'jog') { jogs++; expect(m.params.center, t.id).toBeUndefined(); }
    }
    expect(jogs).toBeGreaterThan(4);
  });

  it('body options cost something only when chosen: feet style, rear legs or wedge, bevel, a second engraving surface', () => {
    const base = buildFromTemplate('controller');
    const cost = (b: Build): number => { const p = priceBuild(resolveBuild(b)); return Math.round((p.parts + p.assembly) * 100) / 100; };
    const c0 = cost(base);
    const withChassis = (patch: Partial<Build['chassis']>): Build => ({ ...base, chassis: { ...base.chassis, ...patch } });
    expect(cost(withChassis({ feet: 'round' }))).toBe(c0);
    expect(cost(withChassis({ feet: 'tall' }))).toBeCloseTo(c0 + 4, 2);
    expect(cost(withChassis({ feet: 'wedge' }))).toBeCloseTo(c0 + 1.5, 2);
    expect(cost(withChassis({ tilt: 6 }))).toBeCloseTo(c0 + 6, 2); // rear legs appear by themselves when tilted
    expect(cost(withChassis({ tilt: 6, rearLegs: 'wedge' } as Partial<Build['chassis']>))).toBeCloseTo(c0 + 4, 2);
    expect(cost(withChassis({ tilt: 6, rearLegs: 'none' } as Partial<Build['chassis']>))).toBe(c0);
    expect(cost(withChassis({ bevel: 4 } as Partial<Build['chassis']>))).toBeCloseTo(c0 + 3, 2);
    const text = (surface?: unknown): Build['engravings'][number] => ({ ...({ id: `e${String(surface)}`, text: 'AB', x: 20, y: 20, size: 6, font: 'sans', style: 'engraved', rot: 0, letterSpacing: 0 } as unknown as Build['engravings'][number]), ...(surface ? { surface } : {}) } as Build['engravings'][number]);
    const one = cost({ ...base, engravings: [text()] });
    expect(cost({ ...base, engravings: [text(), text('top')] })).toBeCloseTo(one + 0.7, 2); // same surface: only the letters
    expect(cost({ ...base, engravings: [text(), text('front')] })).toBeCloseTo(one + 0.7 + 4, 2); // a second surface: another set-up
  });
});
