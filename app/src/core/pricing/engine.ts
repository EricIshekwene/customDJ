/**
 * PRICING ENGINE — turns a resolved build into an itemised ESTIMATE, a weight and a power draw.
 *
 * Every number comes from COST (core/pricing/costTable.ts); this file only holds the formulas.
 *   parts    = sum of every non-assembly line (bill of materials)
 *   assembly = sum of the assembly lines (labour, test, packaging)
 *   total    = (parts + assembly) × COST.margin.multiplier, rounded to the nearest $10
 *   margin   = total − parts − assembly
 * Pure and total: never throws, never returns NaN, works on an empty build.
 */
import { isControl, screenAreaSqIn, screenDiagonalIn } from '../primitives';
import { bodyShape, defaultChassis, rearSupport, surfaceId, surfaceOf } from '../defaults';
import { batteryPack, deriveConnectors } from '../system';
import type { Connector, PriceBreakdown, PriceLine, Primitive, ResolvedBuild } from '../types';
import { ANCHORS } from './anchors';
import type { AnchorClass } from './anchors';
import { COST } from './costTable';
import { isFreshResolve } from '../resolve';

/** finite number or 0 — keeps bad input (NaN sizes, missing table keys) out of the totals */
const fin = (v: unknown): number => (typeof v === 'number' && Number.isFinite(v) ? v : 0);
const pos = (v: unknown): number => Math.max(0, fin(v));
const cents = (v: number): number => Math.round(fin(v) * 100) / 100;
const round10 = (v: number): number => Math.round(fin(v) / 10) * 10;
/** safe lookup in a cost sub-table by a key that came from user data */
const pick = (table: Record<string, number>, key: string): number => fin(table[key]);

/** LEDs assumed in a knob / encoder light ring, and LED spacing on a touch strip (mm) */
const RING_LEDS = 11;
const STRIP_LED_PITCH = 8;
/** area of the small round display in a jog centre, in² */
const JOG_LCD_SQIN = 2.4;

/* ------------------------------------------------------------------ */
/* Per-primitive cost                                                   */
/* ------------------------------------------------------------------ */

/** the jog's mechanical assembly: straight lines between the points of `COST.jog.assembly`, flat past both ends, so a
 *  bigger wheel never costs less and two different sizes below club size never cost the same (round 10) */
export function jogAssemblyCost(diameter: number): number {
  const pts = COST.jog.assembly;
  if (!pts.length) return 0;
  if (!(diameter > pts[0].diameter)) return fin(pts[0].cost);
  for (let i = 1; i < pts.length; i++) {
    const a = pts[i - 1]; const b = pts[i];
    if (diameter <= b.diameter) return cents(fin(a.cost) + (fin(b.cost) - fin(a.cost)) * (diameter - a.diameter) / (b.diameter - a.diameter));
  }
  return fin(pts[pts.length - 1].cost);
}

/**
 * Round 8: the editable jog. Every option of the wheel that is not in the round 7 formula; 0 for a jog that sets none of them,
 * so older builds, the templates and the library keep their prices to the cent.
 */
function jogExtrasCost(p: Extract<Primitive, { kind: 'jog' }>): number {
  const J = COST.jog;
  let c = 0;
  if (pos(p.sink) > 0) c += fin(J.sink);
  if (p.labelDisc) c += pick(J.labelDisc, p.labelDisc);
  if (p.marker) c += pick(J.marker, p.marker);
  if (p.display) {
    c += pick(J.display, p.display);
    const screen = p.display !== 'logo' && p.display !== 'led-ring';
    if (screen) c += Math.max(0, Math.round(pos(p.displaySize) * 100) - 40) * fin(J.displayPerPoint);
    if (!screen && p.display === 'led-ring' && (p.displayColor === 'rainbow' || p.displayColor === 'deck')) c += fin(J.displayRgb);
    if (p.display === 'split' && (p.displayColor === 'rainbow' || p.displayColor === 'deck')) c += fin(J.displayRgb);
  }
  if (p.rimColor) c += fin(J.rimColor);
  if (p.rimFinish) c += pick(J.rimFinish, p.rimFinish);
  if (!p.record && p.sideDots) c += pos(p.sideDots) * (fin(J.sideDots.perRow) + fin(J.sideDots.perRowPerMm) * pos(p.diameter));
  if (pos(p.sideHeight) > 0) c += fin(J.sideHeight);
  if (p.ringMode) c += pick(J.ringMode, p.ringMode);
  if (p.underglow) c += fin(J.underglow);
  if (p.playhead) c += fin(J.playhead);
  if (p.touch === true) c += fin(J.touchOn);
  if (p.touch === false) c += fin(J.touchOff);
  if (p.torque === 'low' && p.motorized) c += fin(J.torqueLow);
  if (p.weight) c += pick(J.weight, p.weight);
  return c;
}

/** Estimated parts cost (USD) of one primitive. Labels are print only and cost nothing. */
export function pricePrimitive(p: Primitive): number {
  switch (p.kind) {
    case 'button':
      return cents(pick(COST.button.style, p.style) + pick(COST.button.led, p.led) + (p.size === 'large' ? fin(COST.button.large) : 0) + (p.edgeLit ? fin(COST.extras.edgeLit) : 0));
    case 'pad':
      return cents(fin(COST.pad.base) + pick(COST.pad.led, p.led) + (p.velocity ? fin(COST.pad.velocity) : 0) + pick(COST.pad.material, p.material));
    case 'knob':
      return cents(fin(COST.knob.pot) + (p.detent ? fin(COST.knob.detent) : 0) + (p.ledRing ? fin(COST.knob.ledRing) : 0) + (p.tickRing ? fin(COST.knob.tickRing) : 0) + pick(COST.knob.cap, p.cap));
    case 'encoder':
      // a value ring (ledRing) already lights the base: the base ring is only charged without it
      return cents(fin(COST.encoder.base) + (p.push ? fin(COST.encoder.push) : 0) + (p.ledRing ? fin(COST.encoder.ledRing) : pick(COST.encoder.ring, p.ring ?? 'none')) + pick(COST.encoder.cap, p.cap));
    case 'fader': {
      // round 13: a magnetic crossfader is a contactless cutting fader; a magnetic line or tempo fader costs far less
      const cross = p.cap === 'cross' || p.role === 'xfader';
      const tech = p.tech === 'magnetic' && cross ? COST.fader.magneticCross : (COST.fader.tech as Record<string, { base: number; perMm: number }>)[p.tech];
      return cents(fin(tech?.base) + fin(tech?.perMm) * pos(p.travel) + pick(COST.fader.cap, p.cap) + (p.slotLight ? fin(COST.extras.slotLight) : 0));
    }
    case 'jog':
      return cents(
        jogAssemblyCost(pos(p.diameter)) + pick(COST.jog.top, p.top) + pick(COST.jog.side, p.side) + pick(COST.jog.ring, p.ring)
        + pick(COST.jog.center, p.center) + (p.motorized ? fin(COST.jog.motorized) : 0) + (p.tensionAdjust ? fin(COST.jog.tensionAdjust) : 0)
        + (p.rim ? pick(COST.jog.rim, p.rim) : 0) + (p.slipmat && p.slipmat !== 'none' ? fin(COST.jog.slipmat) : 0)
        + (p.record ? (p.strobeDots ? fin(COST.platter.strobe) + (p.sideDotsColor ? fin(COST.platter.strobeColor) : 0) : 0) + pick(COST.platter.mat, p.platterMat ?? 'none') - (p.drive === 'belt' && p.motorized ? fin(COST.platter.beltDriveSaving) : 0) : 0)
        + jogExtrasCost(p),
      );
    case 'tonearm':
      return cents(pick(COST.tonearm.shape, p.shape) + (p.counterweight ? fin(COST.tonearm.counterweight) : 0) + (p.antiSkate ? fin(COST.tonearm.antiSkate) : 0)
        + (p.heightRing ? fin(COST.tonearm.heightRing) : 0) + (p.cueLever ? fin(COST.tonearm.cueLever) : 0) + pick(COST.tonearm.cartridge, p.cartridge));
    case 'xypad': {
      const area = screenAreaSqIn(pos(p.w), pos(p.h));
      if (p.surface === 'screen') return cents(fin(COST.screen.base) + (fin(COST.screen.perSqIn) + fin(COST.screen.touchPerSqIn)) * area);
      return cents(fin(COST.xypad.base) + fin(COST.xypad.perSqIn) * area + (p.surface === 'grid' ? fin(COST.xypad.perLed) * pos(p.ledCols ?? 0) * pos(p.ledRows ?? 0) : 0));
    }
    case 'screen': {
      const area = screenAreaSqIn(pos(p.w), pos(p.h)) * (p.shape === 'round' ? Math.PI / 4 : 1);
      const round = p.shape === 'round' ? fin(COST.screen.roundAdder) : 0;
      if (p.content === 'text') return cents(fin(COST.screen.textBase) + fin(COST.screen.textPerSqIn) * area + round);
      return cents(fin(COST.screen.base) + fin(COST.screen.perSqIn) * area + (p.touch ? fin(COST.screen.touchPerSqIn) * area : 0) + round);
    }
    case 'meter':
      if (p.style === 'needle') return cents(fin(COST.meter.needle) * (p.stereo ? 2 : 1));
      return cents((fin(COST.meter.perSegment) + (p.color ? fin(COST.meter.oneColourPerSegment) : 0)) * pos(p.segments) * (p.stereo ? fin(COST.meter.stereoMultiplier) : 1));
    case 'touchstrip':
      return cents(fin(COST.touchstrip.base) + fin(COST.touchstrip.perMm) * pos(p.length) + (p.leds ? fin(COST.touchstrip.leds) : 0));
    case 'switch':
      if (p.style === 'slot' && p.media && p.media !== 'sd' && p.media !== 'usb') return cents(pick(COST.socket, p.media));
      return cents(pick(COST.switch, p.style) + (p.style === 'paddle' && p.flat ? fin(COST.paddleFlat) : 0));
    case 'label':
      return 0;
    default:
      return 0;
  }
}

/* ------------------------------------------------------------------ */
/* Line descriptions: identical parts share one line                     */
/* ------------------------------------------------------------------ */

interface PartDesc { group: PriceLine['group']; one: string; many: string }

const cap1 = (s: string): string => s.charAt(0).toUpperCase() + s.slice(1);
const LED_WORD = { none: '', single: 'backlit ', rgb: 'RGB ' } as const;
const mm = (v: number): string => `${Math.round(pos(v))} mm`;

function describe(p: Primitive): PartDesc | null {
  switch (p.kind) {
    case 'button': {
      if (p.style === 'backlit') {
        const key = p.size === 'large' ? 'Large backlit key' : 'Backlit key';
        return { group: 'controls', one: key, many: `${key}s` };
      }
      const style = ({ rubber: 'rubber button', hard: 'hard-cap button', tact: 'mini button', arcade: 'arcade button' } as Record<string, string>)[p.style] ?? 'button';
      const one = cap1(`${p.size === 'large' ? 'large ' : ''}${LED_WORD[p.led] ?? ''}${style}`);
      return { group: 'controls', one, many: `${one}s` };
    }
    case 'pad': {
      const mat = p.material === 'translucent' ? 'translucent ' : p.material === 'hard' ? 'hard-cap ' : '';
      const one = cap1(`${LED_WORD[p.led] ?? ''}${mat}${p.velocity ? 'velocity ' : ''}performance pad`);
      return { group: 'controls', one, many: `${one}s` };
    }
    case 'knob': {
      const capName = { 'soft-touch': 'soft-touch', chroma: 'chrome-cap', aluminum: 'aluminum', fat: 'large', slim: 'slim', pointer: 'pointer' }[p.cap] ?? '';
      const tail = p.ledRing ? ' with light ring' : '';
      return { group: 'controls', one: cap1(`${capName} knob${tail}`.trim()), many: cap1(`${capName} knobs${tail}`.trim()) };
    }
    case 'encoder': {
      const capName = { 'soft-touch': 'soft-touch', aluminum: 'aluminum', knurled: 'knurled metal' }[p.cap] ?? '';
      const kind = p.push ? 'push encoder' : 'encoder';
      const tail = p.ledRing ? ' with light ring' : p.ring && p.ring !== 'none' ? ` with ${p.ring === 'rgb' ? 'colour' : p.ring} base ring` : '';
      return { group: 'controls', one: cap1(`${capName} ${kind}${tail}`.trim()), many: cap1(`${capName} ${kind}s${tail}`.trim()) };
    }
    case 'fader': {
      const tech = { carbon: 'standard', 'conductive-plastic': 'pro', magnetic: 'magnetic' }[p.tech] ?? '';
      const what = p.cap === 'cross' || p.role === 'xfader' ? 'crossfader' : p.cap === 'tempo' || p.role === 'tempo' ? 'tempo fader' : 'line fader';
      return { group: 'controls', one: cap1(`${tech} ${what}, ${mm(p.travel)}`.trim()), many: cap1(`${tech} ${what}s, ${mm(p.travel)}`.trim()) };
    }
    case 'tonearm': {
      const shape = { s: 'S-shaped', straight: 'Straight', j: 'J-shaped' }[p.shape] ?? '';
      const tail = p.cartridge === 'none' ? '' : ' with cartridge';
      return { group: 'jogs', one: `${shape} tonearm${tail}`.trim(), many: `${shape} tonearms${tail}`.trim() };
    }
    case 'xypad': {
      const what = p.surface === 'screen' ? 'XY touch screen pad' : p.surface === 'grid' ? 'XY touch pad with lights' : 'XY touch pad';
      return { group: 'controls', one: what, many: `${what}s` };
    }
    case 'jog': {
      if (p.record) {
        const what = `${p.drive === 'belt' ? 'belt-drive' : 'direct-drive'} record platter`;
        return { group: 'jogs', one: `${mm(p.diameter)} ${what}`, many: `${mm(p.diameter)} ${what}s` };
      }
      const what = p.motorized ? 'motorized platter' : 'jog wheel';
      const centre = p.display
        ? ({ logo: '', 'led-ring': 'centre light ring', 'screen-small': 'centre display', 'screen-round': 'round centre screen', 'screen-square': 'square centre screen', split: 'ring and number display' } as Record<string, string>)[p.display] ?? ''
        : p.center === 'lcd' ? 'centre display' : p.center === 'screen-round' ? 'round centre screen' : '';
      const extras = [p.top === 'vinyl' ? 'vinyl top' : p.top === 'acrylic' ? 'acrylic top' : p.top === 'touch-metal' ? 'metal touch top' : p.top === 'brushed' ? 'brushed metal top' : p.top === 'glass' ? 'glass top' : '',
        centre, p.ring !== 'none' ? 'light ring' : '',
        p.rim === 'strobe' ? 'strobe rim' : p.rim === 'ribbed' ? 'ribbed rim' : '', p.slipmat && p.slipmat !== 'none' ? 'slipmat' : '',
        p.sideDots && !p.record ? 'lit side dots' : '', p.underglow ? 'underglow' : '', p.weight === 'heavy' ? 'weighted' : ''].filter(Boolean);
      const tail = extras.length ? ` (${extras.join(', ')})` : '';
      return { group: 'jogs', one: `${mm(p.diameter)} ${what}${tail}`, many: `${mm(p.diameter)} ${what}s${tail}` };
    }
    case 'screen': {
      if (p.content === 'text') {
        const what = `${p.lines === 2 ? 'Two-line' : 'One-line'} text display, ${mm(p.w)}`;
        return { group: 'screens', one: what, many: `${p.lines === 2 ? 'Two-line' : 'One-line'} text displays, ${mm(p.w)}` };
      }
      if (p.shape === 'round') {
        const what = `${mm(p.w)} round ${p.touch ? 'touchscreen' : 'display'}`;
        return { group: 'screens', one: what, many: `${what}s` };
      }
      const diag = screenDiagonalIn(pos(p.w), pos(p.h)).toFixed(1);
      const what = p.touch ? 'touchscreen' : 'display';
      return { group: 'screens', one: `${diag}-inch ${what}`, many: `${diag}-inch ${what}s` };
    }
    case 'meter':
      if (p.style === 'needle') return { group: 'controls', one: p.stereo ? 'Stereo needle level meter' : 'Needle level meter', many: p.stereo ? 'Stereo needle level meters' : 'Needle level meters' };
      return { group: 'controls', one: `${pos(p.segments)}-segment ${p.stereo ? 'stereo ' : ''}level meter`, many: `${pos(p.segments)}-segment ${p.stereo ? 'stereo ' : ''}level meters` };
    case 'touchstrip':
      return { group: 'controls', one: p.leds ? 'Lit touch strip' : 'Touch strip', many: p.leds ? 'Lit touch strips' : 'Touch strips' };
    case 'switch': {
      if (p.style === 'slot') return p.media === 'sd' ? { group: 'controls', one: 'SD card slot on the panel', many: 'SD card slots on the panel' } : { group: 'controls', one: 'USB media slot on the panel', many: 'USB media slots on the panel' };
      const names: Record<string, readonly [string, string]> = {
        toggle: ['Toggle switch', 'Toggle switches'], slide: ['Slide switch', 'Slide switches'], rotary: ['Rotary selector', 'Rotary selectors'], paddle: ['Effect paddle', 'Effect paddles'],
        joystick: ['Thumb stick', 'Thumb sticks'], lever: ['Long-throw lever', 'Long-throw levers'],
      };
      const n = names[p.style] ?? ['Switch', 'Switches'];
      return { group: 'controls', one: n[0], many: n[1] };
    }
    default:
      return null;
  }
}

const slug = (s: string): string => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

const CONNECTOR_LABEL: Record<Connector, [string, string]> = {
  'usb-c': ['USB-C port', 'USB-C ports'],
  'usb-b': ['USB-B port', 'USB-B ports'],
  'usb-a': ['USB media port', 'USB media ports'],
  sd: ['SD card slot', 'SD card slots'],
  'xlr-pair': ['Balanced XLR output pair', 'Balanced XLR output pairs'],
  'rca-pair': ['RCA output pair', 'RCA output pairs'],
  'trs-pair': ['Balanced jack output pair', 'Balanced jack output pairs'],
  'phones-6.35': ['6.35 mm headphone socket', '6.35 mm headphone sockets'],
  'phones-3.5': ['3.5 mm headphone socket', '3.5 mm headphone sockets'],
  'mic-combo': ['Microphone combo socket', 'Microphone combo sockets'],
  'rca-in-pair': ['RCA input pair', 'RCA input pairs'],
  ethernet: ['Network link port', 'Network link ports'],
  'dc-in': ['DC power socket', 'DC power sockets'],
  iec: ['Mains power inlet', 'Mains power inlets'],
  'ground-post': ['Turntable ground post', 'Turntable ground posts'],
  'midi-din': ['MIDI socket', 'MIDI sockets'],
};

const MATERIAL_NAME = { abs: 'ABS', polycarbonate: 'Polycarbonate', aluminum: 'Aluminium', steel: 'Steel' } as const;

/* ------------------------------------------------------------------ */
/* Power and weight                                                     */
/* ------------------------------------------------------------------ */

const standaloneLike = (r: ResolvedBuild): boolean => r.build.system.mode === 'standalone' || r.build.system.mode === 'hybrid';

function areaCm2(r: ResolvedBuild): number {
  return (pos(r.build.chassis.width) * pos(r.build.chassis.depth)) / 100;
}

/**
 * Round 15 (C1-7): the likeness body features the 3D draws, measured the way three/Likeness.tsx draws them, so the
 * estimate, the weight and the power count what the person sees: the LED strip along the front edge (its length),
 * the ribbed front (the body width), framed front plates (one per group of front-wall parts), puck feet (diameter),
 * end caps that stand on the desk, wide block feet (`feetWidth`) and mixer noses (`sections[].frontExtend`).
 */
export interface BodyFeatures { stripMm: number; ribsMm: number; plates: number; puckMm: number; capFeet: boolean; feetWidth: number; noses: Array<{ w: number; extend: number }> }
export function bodyFeatures(r: ResolvedBuild): BodyFeatures {
  const out: BodyFeatures = { stripMm: 0, ribsMm: 0, plates: 0, puckMm: 0, capFeet: false, feetWidth: 0, noses: [] };
  const c = r.build.chassis;
  let shape: ReturnType<typeof bodyShape>;
  try { shape = bodyShape(c); } catch { return out; }
  const width = pos(c.width);
  const edge = Math.max(3, Math.min(pos(c.corner), 30)) + (shape.endCaps === 'rails' ? 7.5 : shape.endCaps === 'handles' ? 2 : 0) + (shape.capFeet ? 13 : 0);
  if (shape.ledStrip) out.stripMm = Math.max(0, width - 2 * edge - 4);
  if (shape.frontRibs) out.ribsMm = width;
  const depth = pos(c.depth);
  if (shape.frontPlates) {
    // as the 3D: front-wall parts less than 18 mm apart share a plate; on a body with deck panels only the plates on them are drawn
    const decks = shape.sections.filter((q) => /deck/i.test(q.id) && q.y + q.h >= depth - 1);
    const onDeck = (x: number): boolean => !decks.length || decks.some((q) => x >= q.x && x <= q.x + q.w);
    const spans = r.modules.filter((m) => m.face === 'front').map((m) => [pos(m.bounds.x), pos(m.bounds.x) + pos(m.bounds.w)] as [number, number]).sort((a, b) => a[0] - b[0]);
    const groups: Array<[number, number]> = [];
    for (const [x0, x1] of spans) {
      const cur = groups[groups.length - 1];
      if (cur && x0 - cur[1] < 18) cur[1] = Math.max(cur[1], x1); else groups.push([x0, x1]);
    }
    for (const [x0, x1] of groups) {
      const a = Math.max(edge, x0 - 12), b = Math.min(width - edge, x1 + 12);
      if (b - a > 8 && onDeck((a + b) / 2)) out.plates += 1;
    }
  }
  const round = shape.feet === 'round';
  if (round && shape.puckFeet > 0 && shape.feetHeight > 0.5) out.puckMm = shape.puckFeet;
  else if (round && shape.capFeet) out.capFeet = true;
  else out.feetWidth = Math.min(70, pos((c as { feetWidth?: unknown }).feetWidth));
  for (const sec of shape.sections) {
    // as the 3D (three/shared noseOf): only a panel that reaches the front edge stands proud of it
    const ext = Math.min(20, pos(sec.frontExtend));
    if (ext >= 0.5 && sec.y + sec.h >= depth - 1) out.noses.push({ w: pos(sec.w), extend: ext });
  }
  return out;
}

/** Estimated worst-case power draw in watts (everything lit). Drives the USB bus-power rules. */
export function estimatePowerW(r: ResolvedBuild): number {
  const P = COST.power;
  const led = (mode: string): number => (mode === 'rgb' ? fin(P.perLedRgb) : mode === 'single' ? fin(P.perLedSingle) : 0);
  let w = fin(P.base);
  for (const { prim: p } of r.primitives) {
    switch (p.kind) {
      case 'button':
      case 'pad': w += led(p.led); break;
      case 'knob':
      case 'encoder':
        if (p.ledRing) w += RING_LEDS * fin(P.perLedSingle);
        else if (p.kind === 'encoder' && p.ring && p.ring !== 'none') w += fin(P.encoderRing);
        break;
      case 'meter': w += p.style === 'needle' ? fin(P.needleMeter) * (p.stereo ? 2 : 1) : pos(p.segments) * (p.stereo ? 2 : 1) * fin(P.perLedSingle); break;
      case 'touchstrip': if (p.leds) w += Math.round(pos(p.length) / STRIP_LED_PITCH) * fin(P.perLedSingle); break;
      case 'screen': w += screenAreaSqIn(pos(p.w), pos(p.h)) * fin(P.perScreenSqIn); break;
      case 'xypad':
        if (p.surface === 'screen') w += screenAreaSqIn(pos(p.w), pos(p.h)) * fin(P.perScreenSqIn);
        else if (p.surface === 'grid') w += pos(p.ledCols ?? 0) * pos(p.ledRows ?? 0) * fin(P.perLedSingle);
        break;
      case 'jog':
        if (p.ring !== 'none') w += fin(P.jogRing);
        if (p.center === 'lcd') w += JOG_LCD_SQIN * fin(P.perScreenSqIn);
        if (p.center === 'screen-round') w += screenAreaSqIn(pos(p.diameter) * 0.4, pos(p.diameter) * 0.4) * (Math.PI / 4) * fin(P.perScreenSqIn);
        if (p.motorized) w += p.record && p.drive === 'belt' ? fin(P.beltPlatter) : fin(P.motorizedJog) * (p.torque === 'low' ? 0.6 : 1);
        // round 8 lights: side dots per row, underglow and a moving position light each draw about as much as a base ring
        if (p.sideDots && !p.record) w += pos(p.sideDots) * fin(P.jogRing);
        if (p.underglow) w += fin(P.jogRing);
        if (p.playhead) w += fin(P.jogRing) * 0.2;
        break;
      default: break;
    }
  }
  w += pick(P.audio, r.build.system.audio);
  if (standaloneLike(r)) w += fin(P.standaloneCompute);
  // round 15 (C1-7): the lit strip along the front edge
  w += bodyFeatures(r).stripMm * fin(P.ledStripPerMm);
  return Math.round(fin(w) * 100) / 100;
}

/** Estimated weight in kg: shell + faceplate by footprint and material, side walls by height, power supply, electronics, controls, jogs, screens. */
export function estimateWeightKg(r: ResolvedBuild): number {
  const W = COST.weight;
  const c = r.build.chassis;
  const area = areaCm2(r);
  // the shell is roughly 70 % of the enclosure mass, the faceplate panel the rest
  let kg = area * (0.7 * pick(W.bodyPerCm2, c.material) + 0.3 * pick(W.bodyPerCm2, c.faceMaterial));
  kg += fin(W.electronicsBase);
  for (const { prim: p } of r.primitives) {
    if (isControl(p)) kg += fin(W.perControl);
    if (p.kind === 'jog') kg += pos(p.diameter) * fin(W.perJogByDiameterMm) * (p.weight === 'heavy' ? 2 : p.weight === 'light' ? 0.7 : 1) + (p.motorized ? fin(W.motorizedJog) : 0);
    if (p.kind === 'screen') kg += screenAreaSqIn(pos(p.w), pos(p.h)) * fin(W.perScreenSqIn);
  }
  if (standaloneLike(r)) kg += fin(W.standaloneCompute);
  // side walls: perimeter × body height, so a tall mixer body weighs more than a slim controller
  const wallCm2 = (2 * (pos(c.width) + pos(c.depth)) * pos(c.height)) / 100;
  kg += wallCm2 * pick(W.wallPerCm2, c.material);
  kg += pick(W.powerSupply, r.build.system.power);
  // round 15 (C1-7): body features the 3D draws
  const f = bodyFeatures(r);
  kg += f.stripMm * fin(W.ledStripPerMm) + f.ribsMm * fin(W.frontRibsPerMm) + f.plates * fin(W.frontPlate) + 4 * f.puckMm * fin(W.puckFootPerMm) + (f.capFeet ? 4 * fin(W.capFoot) : 0);
  for (const n of f.noses) kg += ((n.w * (n.extend + pos(c.height))) / 100) * pick(W.wallPerCm2, c.material);
  // a battery build carries its cells: the pack is sized for the build's own power draw
  if (r.build.system.power === 'battery') kg += fin(batteryPack(estimatePowerW(r)).weightKg);
  return Math.round(fin(kg) * 100) / 100;
}

/* ------------------------------------------------------------------ */
/* The estimate                                                         */
/* ------------------------------------------------------------------ */

/**
 * The class of retail gear a build belongs to, read from what is on it (not from the base it started as),
 * so the Compare list only shows like for like: an entry two-deck controller is never set beside a flagship standalone system.
 */
export function anchorClass(r: ResolvedBuild): AnchorClass {
  const decks = r.decks.length;
  const channels = r.channels.length;
  const mode = r.build.system?.mode;
  const playsAlone = mode === 'standalone' || mode === 'hybrid';
  if (r.build.base === 'turntable') return 'turntable';
  if (r.build.base === 'addon') return 'addon';
  const big = decks > 2 || channels > 2;
  if (decks === 0) {
    if (r.build.base === 'player') return 'player';
    if (r.build.base === 'controller') return channels > 2 ? 'ctl-4' : 'ctl-2';
    if (channels <= 2) return 'mixer-2';
    // round 15 (UC6): a four-channel mixer with line faders is a club mixer; one that mixes on knobs is a rotary mixer
    const lineFaders = r.primitives.some(({ prim: p }) => p.kind === 'fader' && p.cap !== 'cross' && p.role !== 'xfader' && p.cap !== 'tempo' && p.role !== 'tempo');
    return lineFaders ? 'mixer-4' : 'mixer-rotary';
  }
  if (playsAlone) {
    if (channels === 0) return 'player';
    return big ? 'aio-4' : 'aio-2';
  }
  if (r.build.base === 'player' && channels === 0) return 'player';
  if (r.primitives.some((p) => p.prim.kind === 'jog' && p.prim.motorized)) return 'ctl-motor';
  return big ? 'ctl-4' : 'ctl-2';
}

const PRICED = new WeakMap<ResolvedBuild, PriceBreakdown>();
/** The estimate of a resolved build. Round 15 (C1-9): computed once per resolved build (resolveBuild caches by build). */
export function priceBuild(r: ResolvedBuild): PriceBreakdown {
  if (!isFreshResolve(r)) return priceBuildFresh(r);
  const hit = PRICED.get(r);
  if (hit) return hit;
  const p = priceBuildFresh(r);
  PRICED.set(r, p);
  return p;
}

function priceBuildFresh(r: ResolvedBuild): PriceBreakdown {
  const { chassis, system, engravings, base } = r.build;
  const lines: PriceLine[] = [];
  const add = (group: PriceLine['group'], id: string, label: string, qty: number, cost: number): void => {
    lines.push({ id: `${group}:${id}`, label, group, qty, cost: cents(cost) });
  };

  /* controls, jogs, screens — identical parts merged into one line */
  const merged = new Map<string, { desc: PartDesc; qty: number; cost: number }>();
  let controls = 0;
  let jogs = 0;
  const jogTexts: string[] = [];
  for (const { prim } of r.primitives) {
    // a jog has its own fitting line, so it is not also counted as a per-control item
    if (isControl(prim) && prim.kind !== 'jog') controls += 1;
    if (prim.kind === 'jog') {
      jogs += 1;
      if (prim.engraving && prim.engraving.trim()) jogTexts.push(prim.engraving);
    }
    const desc = describe(prim);
    if (!desc) continue;
    const key = `${desc.group}:${slug(desc.one)}`;
    const cur = merged.get(key);
    if (cur) { cur.qty += 1; cur.cost += pricePrimitive(prim); } else merged.set(key, { desc, qty: 1, cost: pricePrimitive(prim) });
  }
  const groupOrder: Array<PriceLine['group']> = ['jogs', 'screens', 'controls'];
  for (const g of groupOrder) {
    const rows = [...merged.entries()].filter(([, v]) => v.desc.group === g).sort((a, b) => b[1].cost - a[1].cost);
    for (const [key, v] of rows) add(g, key.slice(g.length + 1), v.qty > 1 ? v.desc.many : v.desc.one, v.qty, v.cost);
  }

  /* chassis */
  const area = areaCm2(r);
  const bodyT = (COST.chassis.body as Record<string, { base: number; perCm2: number }>)[chassis.material];
  const faceT = (COST.chassis.faceplate as Record<string, { base: number; perCm2: number }>)[chassis.faceMaterial];
  add('chassis', 'body', `${MATERIAL_NAME[chassis.material] ?? 'Custom'} body shell`, 1, fin(bodyT?.base) + fin(bodyT?.perCm2) * area);
  add('chassis', 'faceplate', `${MATERIAL_NAME[chassis.faceMaterial] ?? 'Custom'} faceplate`, 1, fin(faceT?.base) + fin(faceT?.perCm2) * area);
  add('chassis', 'hardware', 'Feet, screws and hardware', 1, fin(COST.chassis.feetAndHardware));
  // round 8 body options: each is its own line and costs nothing at its default (round feet, flat, square edges)
  const feetCost = pick(COST.chassis.feet, chassis.feet ?? 'round');
  if (feetCost > 0) add('chassis', 'feet', chassis.feet === 'tall' ? 'Tall feet' : 'Wedge feet', 4, feetCost);
  let support = 'none';
  let bevelled = false;
  try { support = rearSupport(chassis).kind; bevelled = pos(bodyShape(chassis).bevel) > 0; } catch { /* a half-made body: no extras */ }
  const supportCost = pick(COST.chassis.rearLegs, support);
  if (supportCost > 0) add('chassis', 'rear-legs', support === 'wedge' ? 'Tilt wedge' : 'Fold-out rear legs', support === 'wedge' ? 1 : 2, supportCost);
  if (bevelled) add('chassis', 'bevel', 'Bevelled top edges', 1, fin(COST.chassis.bevel));
  // round 12 (R10-7): body choices cost what their extra metal or plastic costs (knowledge/07 §3.7)
  try {
    const shape = bodyShape(chassis);
    const cm = (mm: number): number => pos(mm) / 10;
    const usual = defaultChassis(base).height;
    const extraH = pos(chassis.height) - usual;
    if (extraH > 0.5) {
      const wall = 2 * (cm(chassis.width) + cm(chassis.depth)) * cm(extraH);
      add('chassis', 'tall-body', `Taller body (${Math.round(pos(chassis.height))} mm)`, 1, wall * fin(bodyT?.perCm2));
    }
    const sections = shape.sections;
    if (sections.length > 0) {
      const dropped = sections.filter((x) => Math.abs(x.drop ?? 0) > 0.01).length;
      add('chassis', 'panels', sections.length === 1 ? 'Separate top panel' : 'Separate top panels', sections.length,
        sections.length * fin(COST.chassis.section.each) + dropped * fin(COST.chassis.section.dropped));
    }
    if (shape.endCaps === 'rails') {
      const each = fin(COST.chassis.endCaps.base) + fin(COST.chassis.endCaps.perCm2) * cm(chassis.depth) * (cm(chassis.height) + 3);
      add('chassis', 'end-caps', 'End rails', 2, 2 * each);
    } else if (shape.endCaps === 'handles') add('chassis', 'end-caps', 'End handles', 2, 2 * fin(COST.chassis.endCaps.handlesEach));
    if (shape.raised) {
      const riser = cm(chassis.width) * cm(shape.rearRise) + 2 * cm(chassis.depth) * shape.rearRiseDepth * cm(shape.rearRise);
      add('chassis', 'rear-rise', 'Raised rear section', 1, fin(COST.chassis.rearRise.base) + fin(COST.chassis.rearRise.perCm2) * riser);
    }
  } catch { /* a half-made body: no extras */ }
  // round 15 (C1-7): the likeness body features the 3D draws, each its own line
  {
    const C = COST.chassis;
    const f = bodyFeatures(r);
    if (f.stripMm > 0) add('chassis', 'led-strip', `Lit LED strip along the front edge (${Math.round(f.stripMm)} mm)`, 1, fin(C.ledStrip.base) + fin(C.ledStrip.perMm) * f.stripMm);
    if (f.ribsMm > 0) add('chassis', 'front-ribs', 'Ribbed front wall', 1, fin(C.frontRibs.base) + fin(C.frontRibs.perMm) * f.ribsMm);
    if (f.plates > 0) add('chassis', 'front-plates', f.plates > 1 ? 'Framed front plates' : 'Framed front plate', f.plates, f.plates * fin(C.frontPlate));
    if (f.puckMm > 0) add('chassis', 'puck-feet', `Puck feet (${Math.round(f.puckMm)} mm)`, 4, 4 * fin(C.puckFootPerMm) * f.puckMm);
    if (f.capFeet) add('chassis', 'cap-feet', 'End caps that stand on the desk', 2, 2 * fin(C.capFootEach));
    if (f.feetWidth > 0) add('chassis', 'wide-feet', `Wide block feet (${Math.round(f.feetWidth)} mm)`, 4, 4 * fin(C.wideFootPerMm) * f.feetWidth);
    if (f.noses.length > 0) {
      const cost = f.noses.reduce((n, x) => n + fin(C.nose.base) + fin(C.nose.perCm2) * (x.w / 10) * ((x.extend + pos(chassis.height)) / 10), 0);
      add('chassis', 'nose', f.noses.length > 1 ? 'Panels standing proud of the front' : 'Mixer panel standing proud of the front', f.noses.length, cost);
    }
  }

  /* finish: surface finishes, side cheeks, skin, engraving */
  const bodyFinish = pick(COST.chassis.finish, chassis.finish);
  const faceFinish = pick(COST.chassis.finish, chassis.faceFinish);
  if (bodyFinish > 0) add('finish', 'body-finish', `${cap1(chassis.finish)} body finish`, 1, bodyFinish);
  if (faceFinish > 0) add('finish', 'face-finish', `${cap1(chassis.faceFinish)} faceplate finish`, 1, faceFinish);
  if (chassis.sideCheeks !== 'none') {
    const name = { wood: 'Wood side cheeks', aluminum: 'Aluminium side cheeks', color: 'Colour side cheeks' }[chassis.sideCheeks] ?? 'Side cheeks';
    add('finish', 'cheeks', name, 2, pick(COST.chassis.cheeks, chassis.sideCheeks));
  }
  const skin = chassis.skin;
  if (skin && skin.pattern === 'artwork') {
    // round 11 (D9): the person's own picture, a full-colour UV print over the whole top panel (no picture = no skin)
    const art = COST.chassis.artworkSkin;
    if (skin.art) add('finish', 'artwork-skin', 'Your picture, UV printed on the top panel', 1, fin(art?.setup) + fin(art?.perCm2) * area);
  } else if (skin && skin.pattern !== 'none') add('finish', 'skin', 'Printed faceplate skin', 1, fin(COST.chassis.skin));
  // round 11: a picture engraving keeps its name in `text`; it is priced as a picture, never by its letters
  const textOnes = (engravings ?? []).filter((e) => !e.art && (e.text ?? '').trim().length > 0);
  const pictures = (engravings ?? []).filter((e) => Boolean(e.art));
  const texts = [...textOnes.map((e) => e.text), ...jogTexts];
  const textSurfaces = new Set(textOnes.map((e) => surfaceId(surfaceOf(e))));
  if (texts.length > 0) {
    const chars = texts.reduce((n, t) => n + t.replace(/\s/g, '').length, 0);
    // round 8: text on a wall, a side or a part face is another set-up for every surface after the first
    add('finish', 'engraving', texts.length > 1 ? 'Custom engravings' : 'Custom engraving', texts.length,
      fin(COST.chassis.engraving.setup) + fin(COST.chassis.engraving.perChar) * chars + Math.max(0, textSurfaces.size - 1) * fin(COST.chassis.engraving.extraSurface));
  }
  if (pictures.length > 0) {
    // round 11 (D9): laser-cut ('engraved', 'inlay') or UV printed ('printed') by style, one price per picture; the
    // engraver's set-up once for the whole build, and each surface the text does not already use is another set-up
    const P = COST.chassis.engraving.picture as Record<string, number> | undefined;
    const each = pictures.reduce((n, e) => n + fin(P?.[e.style]), 0);
    const fresh = new Set(pictures.map((e) => surfaceId(surfaceOf(e))).filter((s) => !textSurfaces.has(s)));
    const setups = texts.length > 0 ? fresh.size : Math.max(0, fresh.size - 1);
    const printed = pictures.every((e) => e.style === 'printed'); const cut = pictures.every((e) => e.style !== 'printed');
    const how = printed ? 'UV printed' : cut ? 'laser-cut' : 'laser-cut and printed';
    add('finish', 'engraving-art', `${pictures.length > 1 ? 'Your pictures' : 'Your picture'}, ${how}`, pictures.length,
      (texts.length > 0 ? 0 : fin(COST.chassis.engraving.setup)) + each + setups * fin(COST.chassis.engraving.extraSurface));
  }

  /* electronics */
  const E = COST.electronics;
  add('electronics', 'main-board', 'Main control board', 1, fin(E.mainBoard));
  if (controls > 0) add('electronics', 'control-scan', 'Control scanning and LED drivers', controls, fin(E.perControl) * controls);
  if (system.audio !== 'none') {
    const name = { '2-out': 'Built-in sound card (2 out)', '4-out': 'Built-in sound card (4 out)', '4-in-4-out': 'Built-in sound card (4 in / 4 out)' }[system.audio] ?? 'Built-in sound card';
    add('electronics', 'audio', name, 1, pick(E.audio, system.audio));
  }
  if (standaloneLike(r)) add('electronics', 'compute', 'Standalone player computer', 1, fin(E.standaloneCompute));
  const cells = system.power === 'battery' ? pos(batteryPack(estimatePowerW(r)).cells) : 0;
  const psu = pick(E.power, system.power) + cells * fin(E.batteryCell);
  if (psu > 0) add('electronics', 'power', system.power === 'internal-psu' ? 'Internal power supply' : system.power === 'battery' ? 'Rechargeable battery' : 'External power adapter', 1, psu);
  if (system.link) add('electronics', 'link', 'Network link interface', 1, fin(E.link));

  /* I/O sockets and input stages */
  const sockets = new Map<Connector, number>();
  for (const c of deriveConnectors(system, base)) sockets.set(c.connector, (sockets.get(c.connector) ?? 0) + 1);
  for (const [connector, qty] of sockets) {
    const names = CONNECTOR_LABEL[connector] ?? ['Socket', 'Sockets'];
    add('io', connector, qty > 1 ? names[1] : names[0], qty, pick(COST.io, connector) * qty);
  }
  if (system.audio !== 'none') {
    const phono = Math.round(pos(system.phonoInputs));
    const mic = Math.round(pos(system.micInputs));
    if (phono > 0) add('io', 'phono-preamp', phono > 1 ? 'Turntable (phono) preamps' : 'Turntable (phono) preamp', phono, fin(COST.io.phonoPreamp) * phono);
    if (mic > 0) add('io', 'mic-preamp', mic > 1 ? 'Microphone preamps' : 'Microphone preamp', mic, fin(COST.io.micPreamp) * mic);
  }

  /* assembly */
  const A = COST.assembly;
  add('assembly', 'base', 'Hand assembly', 1, fin(A.base));
  if (controls > 0) add('assembly', 'controls', 'Fitting and wiring controls', controls, fin(A.perControl) * controls);
  if (jogs > 0) add('assembly', 'jogs', 'Jog wheel fitting and calibration', jogs, fin(A.perJog) * jogs);
  add('assembly', 'qa', 'Testing and quality check', 1, fin(A.testAndQa));
  add('assembly', 'packaging', 'Packaging', 1, fin(A.packaging));

  /* totals */
  let parts = 0;
  let assembly = 0;
  for (const l of lines) {
    if (l.group === 'assembly') assembly += l.cost; else parts += l.cost;
  }
  parts = cents(parts);
  assembly = cents(assembly);
  const multiplier = fin(COST.margin.multiplier) || 1;
  const total = round10((parts + assembly) * multiplier);
  const margin = cents(total - parts - assembly);
  const low = Math.min(total, round10(total * fin(COST.margin.lowBand)));
  const high = Math.max(total, round10(total * fin(COST.margin.highBand)));

  // an empty canvas has nothing to compare with real gear yet
  const empty = r.build.modules.length === 0;
  const cls = anchorClass(r);
  const anchors = empty ? [] : ANCHORS
    .filter((a) => a.cls === cls && Number.isFinite(a.price))
    .sort((a, b) => Math.abs(a.price - total) - Math.abs(b.price - total))
    .slice(0, 3)
    .sort((a, b) => a.price - b.price)
    .map((a) => ({ label: a.label, price: a.price }));

  return { lines, parts, assembly, margin, total, low, high, weightKg: estimateWeightKg(r), powerW: estimatePowerW(r), anchors };
}

/* ------------------------------------------------------------------ */
/* Round 15: words that agree with the numbers                          */
/* ------------------------------------------------------------------ */

/**
 * UC6: the sentence under the Compare list. It says why a custom build costs more only when the estimate is above
 * every retail row, and says so plainly when it is below or among them, so the copy never contradicts its own numbers.
 * `null` when there is nothing to compare with.
 */
export function compareWords(price: Pick<PriceBreakdown, 'total' | 'anchors'>): { costs: 'more' | 'less' | 'within'; text: string } | null {
  const prices = price.anchors.map((a) => a.price).filter((p) => Number.isFinite(p));
  if (!prices.length) return null;
  const lo = Math.min(...prices), hi = Math.max(...prices);
  if (price.total > hi) return { costs: 'more', text: 'Why a custom build costs more: it is made one at a time in a small batch, with a faceplate cut just for your layout. Retail gear is made by the thousand.' };
  if (price.total < lo) return { costs: 'less', text: 'This estimate is below these: it counts the parts and the work in this build. A retail price also pays for the maker\'s software, years of support and the shop.' };
  return { costs: 'within', text: 'This estimate sits among retail gear of its class. It is made one at a time, with a faceplate cut just for your layout.' };
}

/**
 * D-11: the totals the breakdown shows, in plain words. The made-to-order margin is never its own line: it is folded
 * into "Build, test and support" with the labour, so Parts + that line = the estimate, to the dollar.
 */
export function priceTotalsRows(price: Pick<PriceBreakdown, 'parts' | 'assembly' | 'margin' | 'total'>): Array<{ id: 'parts' | 'build'; label: string; amount: number }> {
  return [
    { id: 'parts', label: 'Parts', amount: price.parts },
    { id: 'build', label: 'Build, test and support', amount: cents(price.total - price.parts) },
  ];
}
