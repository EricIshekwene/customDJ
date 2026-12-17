/**
 * COST TABLE — estimated per-part costs in USD at small-batch (~100 unit) volumes.
 * Shape is a CONTRACT consumed by core/pricing/engine.ts: do not rename or remove keys.
 * Numbers are first-pass engineering estimates; the pricing research task replaces them with sourced values
 * (see knowledge/07-pricing-and-costs.md for where each number comes from).
 */
export const COST = {
  version: '0.1.0',
  asOf: '2026-12-17',
  currency: 'USD',

  button: {
    /** cap + switch, by style */
    style: { rubber: 0.6, hard: 1.2, tact: 0.35, arcade: 2.6 },
    led: { none: 0, single: 0.15, rgb: 0.45 },
  },
  pad: {
    base: 1.1,
    led: { none: 0, single: 0.15, rgb: 0.5 },
    /** force / velocity sensing per pad */
    velocity: 1.4,
    material: { rubber: 0, translucent: 0.2, hard: 0.5 },
  },
  knob: {
    pot: 1.1,
    detent: 0.2,
    ledRing: 2.2,
    cap: { 'soft-touch': 0.5, chroma: 0.8, aluminum: 2.6, fat: 0.9, slim: 0.4, pointer: 0.6 },
  },
  encoder: {
    base: 1.6,
    push: 0.3,
    ledRing: 2.2,
    cap: { 'soft-touch': 0.5, aluminum: 2.6, knurled: 3.0 },
  },
  fader: {
    /** cost = base + perMm * travel */
    tech: {
      carbon: { base: 1.4, perMm: 0.02 },
      'conductive-plastic': { base: 8, perMm: 0.08 },
      magnetic: { base: 55, perMm: 0.15 },
    },
    cap: { line: 0.6, tempo: 0.7, cross: 0.9, fat: 1.0, slim: 0.5 },
  },
  jog: {
    /** mechanical assembly (platter, bearing, encoder, touch sense) by outer diameter; first entry whose maxDiameter >= diameter wins */
    assembly: [
      { maxDiameter: 110, cost: 14 },
      { maxDiameter: 135, cost: 22 },
      { maxDiameter: 160, cost: 38 },
      { maxDiameter: 185, cost: 60 },
      { maxDiameter: 215, cost: 95 },
      { maxDiameter: 400, cost: 160 },
    ],
    top: { 'touch-metal': 8, vinyl: 12, textured: 0, acrylic: 6 },
    side: { dimpled: 1.5, ribbed: 1, smooth: 0, knurled: 4, 'finger-grooves': 2 },
    ring: { none: 0, 'led-ring': 6, halo: 9 },
    center: { none: 0, lcd: 18, 'led-marker': 2, logo: 1 },
    motorized: 140,
    tensionAdjust: 9,
  },
  screen: {
    /** cost = base + perSqIn * area(in²); touch adds touchPerSqIn * area */
    base: 9,
    perSqIn: 1.9,
    touchPerSqIn: 0.9,
  },
  meter: { perSegment: 0.12, stereoMultiplier: 2 },
  touchstrip: { base: 2.5, perMm: 0.05, leds: 2 },
  switch: { toggle: 2.2, slide: 0.5, rotary: 3, paddle: 6.5 },
  chassis: {
    /** body shell: cost = base + perCm2 * (width*depth in cm²) */
    body: {
      abs: { base: 18, perCm2: 0.012 },
      polycarbonate: { base: 22, perCm2: 0.016 },
      aluminum: { base: 45, perCm2: 0.045 },
      steel: { base: 30, perCm2: 0.028 },
    },
    faceplate: {
      abs: { base: 6, perCm2: 0.006 },
      polycarbonate: { base: 8, perCm2: 0.008 },
      aluminum: { base: 18, perCm2: 0.022 },
      steel: { base: 14, perCm2: 0.016 },
    },
    finish: { matte: 0, satin: 3, gloss: 5, brushed: 8, anodized: 14 },
    cheeks: { none: 0, wood: 28, aluminum: 34, color: 9 },
    /** full-colour UV-printed skin on the faceplate */
    skin: 16,
    engraving: { setup: 6, perChar: 0.35 },
    feetAndHardware: 5,
  },
  electronics: {
    mainBoard: 28,
    /** scan matrix / ADC channel / LED driver cost per control */
    perControl: 0.18,
    audio: { none: 0, '2-out': 14, '4-out': 26, '4-in-4-out': 46 },
    /** compute module + storage + OS licence-free stack for standalone playback */
    standaloneCompute: 85,
    power: { 'usb-bus': 0, 'dc-adapter': 9, 'internal-psu': 22 },
    link: 6,
  },
  io: {
    'xlr-pair': 5.5, 'rca-pair': 1.2, 'trs-pair': 2.4, 'phones-6.35': 1.4, 'phones-3.5': 0.6,
    'mic-combo': 3.2, 'rca-in-pair': 1.2, 'usb-c': 0.9, 'usb-b': 0.7, 'usb-a': 0.8, sd: 1.1,
    ethernet: 1.8, 'dc-in': 0.6, iec: 1.6, 'ground-post': 0.7,
    /** phono preamp stage per stereo input */
    phonoPreamp: 4.5,
    micPreamp: 3.5,
  },
  assembly: {
    base: 35,
    perControl: 0.45,
    perJog: 6,
    testAndQa: 20,
    packaging: 12,
  },
  margin: {
    /** made-to-order small batch: retail = (parts + assembly) * multiplier */
    multiplier: 2.4,
    lowBand: 0.88,
    highBand: 1.18,
  },
  /** watts, for the power-budget rule (USB 2.0 bus = 2.5 W, USB-C 3 A = 15 W) */
  power: {
    base: 0.6,
    perLedSingle: 0.02,
    perLedRgb: 0.05,
    perScreenSqIn: 0.14,
    audio: { none: 0, '2-out': 0.6, '4-out': 0.9, '4-in-4-out': 1.3 },
    standaloneCompute: 7,
    motorizedJog: 12,
    jogRing: 0.25,
    usb2BusLimit: 2.5,
    usbCLimit: 15,
  },
  /** kg, for the weight estimate */
  weight: {
    /** kg per cm² of footprint for the shell+faceplate */
    bodyPerCm2: { abs: 0.0011, polycarbonate: 0.0012, aluminum: 0.0019, steel: 0.0027 },
    electronicsBase: 0.25,
    perControl: 0.006,
    perJogByDiameterMm: 0.0028,
    motorizedJog: 0.9,
    perScreenSqIn: 0.012,
    standaloneCompute: 0.15,
  },
} as const;

export type CostTable = typeof COST;
