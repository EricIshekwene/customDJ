/**
 * COST TABLE — estimated per-part costs in USD at small-batch (~100 unit) volumes.
 * Shape is a CONTRACT consumed by core/pricing/engine.ts: do not rename or remove keys.
 * v0.2.0: numbers researched 2026-12-17. Every value, its source and the calibration arithmetic are in
 * knowledge/07-pricing-and-costs.md. "est." in a source comment = reasoned estimate, no price found.
 * Excluded by design: certification, tooling/moulds, shipping, tax/duty, software licences.
 */
export const COST = {
  version: '0.2.0',
  asOf: '2026-12-17',
  currency: 'USD',

  // source: silicone keymats at qty 100 = $0.25–0.30 per key (Adafruit #1611 $3.96, SparkFun 4x4 pad $4.73, 16 keys each)
  // plus contact PCB share; hard cap / tact / arcade and LED adders are est. (commodity parts).
  button: {
    /** cap + switch, by style */
    /** backlit (round 7) = translucent hard cap + light guide + its own white or blue LED, est. */
    style: { rubber: 0.55, hard: 1.0, tact: 0.3, arcade: 2.6, backlit: 1.45 },
    led: { none: 0, single: 0.12, rgb: 0.4 },
    /** a big square key (30 mm and up): larger cap, second LED and a lit frame, est. */
    large: 1.1,
  },
  // source: same keymat data scaled to 28–30 mm performance pads; cross-check: 8-pad spare board for a flagship
  // controller retails $109–146 (AVLGear) = $14–18/pad at spare-part markup. Velocity (force sensor) is est.
  pad: {
    base: 1.2,
    led: { none: 0, single: 0.12, rgb: 0.5 },
    /** force / velocity sensing per pad */
    velocity: 1.4,
    material: { rubber: 0, translucent: 0.2, hard: 0.5 },
  },
  // source: 9 mm rotary pot class, est. $1.0–1.4 at qty 100 (no page fetched); caps est. (moulded vs turned aluminium).
  knob: {
    pot: 1.2,
    detent: 0.2,
    ledRing: 2.2,
    /** printed tick ring and a coloured pointer line are print only (round 7): no part cost */
    tickRing: 0,
    cap: { 'soft-touch': 0.5, chroma: 0.8, aluminum: 2.4, fat: 0.9, slim: 0.4, pointer: 0.6 },
  },
  // source: Mouser (CA) Alps EC12 detented encoder CAD 2.42–2.71 at qty 100 = about USD 1.75–1.95.
  encoder: {
    base: 1.75,
    push: 0.3,
    ledRing: 2.2,
    /** lit base ring (round 7): light pipe + LEDs; rgb needs three-colour LEDs and a driver channel each, est. */
    ring: { none: 0, white: 1.1, blue: 1.1, rgb: 1.9 },
    cap: { 'soft-touch': 0.5, aluminum: 2.4, knurled: 2.8 },
  },
  // source: Mouser (CA) qty 100, converted at ~0.72 USD/CAD: carbon 45 mm $2.03, 60 mm $2.2–2.7 (TT PS60, Bourns PTL60,
  // Alps RS6011); long-life 100 mm Alps RSA0N $9.94. Magnetic crossfaders: contactless crossfaders retail $89.99–169.99
  // (Mini Innofader / Innofader Pro2), OEM spare $197–236; table uses ~55–60 % of the cheapest retail unit.
  // Round 13 (LIB12): a magnetic LINE or tempo fader is a long-life slide (the conductive-plastic class, $7.25 at 45 mm)
  // with a magnet and a linear hall sensor (Allegro A1324, LCSC from $0.72) on a small board in place of the track,
  // est. $15–20 in parts at 45–60 mm (knowledge/07 §3.3). It was priced as a crossfader ($58 at 45 mm).
  fader: {
    /** cost = base + perMm * travel. `magnetic` is a line or tempo fader; a magnetic crossfader is `magneticCross` */
    tech: {
      carbon: { base: 1.2, perMm: 0.022 },
      'conductive-plastic': { base: 5, perMm: 0.05 },
      magnetic: { base: 12, perMm: 0.12 },
    },
    /** round 13: a contactless crossfader (built for cutting: low friction, sharp cut-in), as `magnetic` was before */
    magneticCross: { base: 50, perMm: 0.18 },
    cap: { line: 0.6, tempo: 0.7, cross: 0.9, fat: 1.0, slim: 0.5 },
  },
  // source: est. bottom-up (platter, bearing, encoder, touch electrode, sub-PCB) bounded by spare-part retail:
  // complete jog assemblies $207.70 (mid controller) and $534.60 (large controller) at AVLGear, i.e. 3–6x factory cost.
  // Motorized adder (round 13): the same media player sold with a static jog and with a motorized platter, $1,599 vs
  // $1,799 retail: $200 at a 2.5x retail multiple = $80 a deck (doc §3.5). The platter itself is in `assembly`.
  jog: {
    /** mechanical assembly (platter, bearing, encoder, touch sense) by outer diameter: straight lines between these
     *  points, flat past the ends. Round 10: was a step table (every wheel up to 110 mm cost the same, so a 60 mm thumb
     *  wheel and a 100 mm wheel read the same price on the size tiles); the points keep the old price at each named
     *  size up to club size (100, 127, 152, 178, 206 mm) and rise gently from 8.5 inch to 12 inch instead of one step */
    assembly: [
      { diameter: 30, cost: 6 },
      { diameter: 60, cost: 9 },
      { diameter: 100, cost: 14 },
      { diameter: 127, cost: 20 },
      { diameter: 152, cost: 38 },
      { diameter: 178, cost: 62 },
      { diameter: 206, cost: 95 },
      { diameter: 216, cost: 150 },
      { diameter: 254, cost: 158 },
      { diameter: 305, cost: 165 },
    ],
    /** round 8: brushed = brushed and anodised aluminium plate, glass = printed and tempered cover glass, est. */
    top: { 'touch-metal': 5, vinyl: 10, textured: 0, acrylic: 5, brushed: 6, glass: 9 },
    side: { dimpled: 1.5, ribbed: 1, smooth: 0, knurled: 4, 'finger-grooves': 2 },
    ring: { none: 0, 'led-ring': 6, halo: 9 },
    /** screen-round (round 7): 2.1 inch round IPS module, retail $18 to $25 in single units, est. $13 at 100 + bridge, slip ring and lens */
    center: { none: 0, lcd: 16, 'led-marker': 2, logo: 1, 'screen-round': 27 },
    /** round 7: the band around the top edge. Machined ribs and cast strobe dots cost more than a plain turned edge, est. */
    rim: { plain: 0.5, dimpled: 1.5, ribbed: 2.5, strobe: 3.5, knurled: 4, 'finger-grooves': 2 },
    /** felt slipmat ring */
    slipmat: 2,
    motorized: 80,
    tensionAdjust: 8,
    // ---- round 8: the editable jog. All est. (no price found): small mechanical and lighting options on top of the assembly ----
    /** a round well in the panel that the wheel sits down into (extra moulding or machining of the faceplate) */
    sink: 3,
    /** printed paper or film label disc in the middle of the top */
    labelDisc: { plain: 0.4, text: 0.8, stripes: 0.6 },
    /** printed position stripe / sticker dot */
    marker: { stripe: 0.3, sticker: 0.1 },
    /** adder on top of `center` for the round 8 displays: square glass in a round surround costs a little more than the small round
     *  module; "ring and number" is a segment display with an LED ring, far cheaper than the round colour screen it is counted as */
    display: { logo: 0, 'led-ring': 0, 'screen-small': 0, 'screen-round': 0, 'screen-square': 3, split: -13 },
    /** a screen bigger than 40 % of the wheel: per percentage point of the diameter above 40 */
    displayPerPoint: 0.3,
    /** colour display themes: rainbow and match-the-deck need RGB LEDs on the ring displays (colour screens show them for free) */
    displayRgb: 1.2,
    /** painted or anodised rim band, and its surface */
    rimColor: 1.5,
    rimFinish: { matte: 0.5, gloss: 1, brushed: 1.5, chrome: 4 },
    /** lit dots round the side wall: a light pipe ring with LEDs behind it, per row = perRow + perRowPerMm * diameter */
    sideDots: { perRow: 3.5, perRowPerMm: 0.02 },
    /** a bevelled upper wall (second turning operation) */
    sideHeight: 1.5,
    /** base ring colours: rainbow = addressable RGB LEDs, deck = two-colour LEDs */
    ringMode: { rainbow: 3, deck: 1.5 },
    /** LEDs under the wheel shining on the panel */
    underglow: 4,
    /** one extra bright LED channel that travels round the ring */
    playhead: 1.2,
    /** touch sensing added to a top that has none (electrode and sensing chip), and the saving when a touch top goes without */
    touchOn: 4,
    touchOff: -3,
    /** a low torque motor instead of the high torque one */
    torqueLow: -20,
    /** light = thinner moulded wheel, heavy = a cast metal weight inside */
    weight: { light: -2, heavy: 6 },
  },
  // source: est. (no price found). Tonearm assemblies are sold to makers as complete units; spare complete arms for
  // DJ decks retail $90-180, so factory cost is taken as about a third. Cartridge: entry DJ cartridges retail $40-70.
  tonearm: {
    shape: { s: 38, straight: 30, j: 36 },
    counterweight: 4,
    antiSkate: 3,
    heightRing: 9,
    cueLever: 4,
    cartridge: { headshell: 22, integrated: 28, none: 4 },
  },
  // source: est. (resistive / capacitive touch panel by area, LED matrix per dot, or a touch display priced like `screen`).
  xypad: { base: 6, perSqIn: 0.5, perLed: 0.1 },
  // source: est. Record platter extras on top of the jog assembly and motor: slipmat, strobe ring casting, belt drive saving.
  /** strobeColor (round 8): a white or coloured strobe LED instead of the usual red one */
  platter: { strobe: 3, strobeColor: 0.4, mat: { slipmat: 2, rubber: 4, cork: 5, none: 0 }, beltDriveSaving: 110 },
  // source: buydisplay.com qty 100: 4.3" IPS 800x480 $11.95, 7" 1024x600 $14.77 (bare panels), 10.1" capacitive
  // touch panel $16.16 (= $0.35/in²). Table adds driver/bridge, backlight drive, cover lens and bonding (est.).
  screen: {
    /** cost = base + perSqIn * area(in²); touch adds touchPerSqIn * area */
    base: 10,
    perSqIn: 1.0,
    touchPerSqIn: 0.4,
    /** round 7: small monochrome OLED text display (0.9 to 2.2 inch modules are $2.5 to $6 at 100), cost = textBase + textPerSqIn * area */
    textBase: 2.2,
    textPerSqIn: 2.0,
    /** round glass costs more than a rectangle of the same area (custom cut panel), est. */
    roundAdder: 6,
  },
  // source: est. (LED + driver share + light pipe per segment).
  /** needle (round 7): one moving-coil VU movement with lamp per channel, $6 to $12 in small lots, est. */
  /** oneColourPerSegment (round 8): white and blue LEDs cost a little more than the green, amber and red of a classic meter */
  meter: { perSegment: 0.12, stereoMultiplier: 2, needle: 8.5, oneColourPerSegment: 0.02 },
  // source: est. (capacitive strip is PCB copper + one touch IC; LEDs optional).
  touchstrip: { base: 2.5, perMm: 0.03, leds: 2 },
  // source: est. (commodity toggle/slide/rotary switches; paddle = spring-return FX lever, a DJ-specific part).
  /** round 7: joystick = 2-axis thumb stick module, lever = long-throw lever on a slide pot, slot = panel cut-out, guide and reader socket (est.) */
  switch: { toggle: 2.2, slide: 0.5, rotary: 3, paddle: 6.5, joystick: 3.8, lever: 5.5, slot: 1.6 },
  /** round 8: a paddle lying flat in a gloss well (wider lever, well insert), est. */
  paddleFlat: 1.5,
  /** round 8: audio sockets set into the panel or the front wall (panel-mount jack, XLR or combo socket with nut and wiring), est. from
   *  catalogue prices of $0.6 to $4 at 100. The sound card behind them is priced from `system` as before */
  socket: { 'jack-6.35': 1.1, 'jack-3.5': 0.6, xlr: 2.8, combo: 3.6 },
  /** round 8 key and fader extras, est.: edgeLit = a light guide frame round a dark key; slotLight = light pipe and two LEDs beside a fader slot.
   *  A second legend line, printed scales and tick numbers are print only: no cost */
  extras: { edgeLit: 0.6, slotLight: 1.4, legend2: 0, scaleNumbers: 0, tickNumbers: 0 },
  // source: SendCutSend published examples at qty 100: anodized 5052 aluminium, 6.5x7.5 in $18.97, 4x3.25 in $11.36
  // (fit: ~$8.6 + $0.033/cm² incl. anodize); powder coat +$16 on a $27 part. Plastic bodies are est. for fabricated /
  // thermoformed sheet at 100 units (no injection mould; moulds only pay above ~1,000 units — Eric's Dec 2026 research).
  chassis: {
    /** body shell: cost = base + perCm2 * (width*depth in cm²) */
    body: {
      abs: { base: 16, perCm2: 0.022 },
      polycarbonate: { base: 20, perCm2: 0.028 },
      aluminum: { base: 35, perCm2: 0.04 },
      steel: { base: 24, perCm2: 0.026 },
    },
    faceplate: {
      abs: { base: 5, perCm2: 0.006 },
      polycarbonate: { base: 7, perCm2: 0.009 },
      aluminum: { base: 10, perCm2: 0.028 },
      steel: { base: 9, perCm2: 0.018 },
    },
    finish: { matte: 0, satin: 3, gloss: 5, brushed: 8, anodized: 18 },
    cheeks: { none: 0, wood: 28, aluminum: 36, color: 9 },
    /** full-colour UV-printed skin on the faceplate */
    skin: 16,
    // source: est. (round 11, D9): the person's own picture as a full-colour UV print (white underbase + CMYK) on the
    // whole top panel: a colour-managed file set-up and proof, then ink and flatbed time by area. Bounded by the
    // stock-pattern skin above (16 on a mid controller) and short-run UV flatbed rates of about $10 to $15 per sq ft
    // ($0.011 to $0.016 per cm²) at retail, a third to half of that at cost. See knowledge/07 §3.7.
    artworkSkin: { setup: 7, perCm2: 0.006 },
    /** extraSurface (round 8): every surface after the first that carries text (a wall, a side, a platter) is a second set-up in the engraver */
    engraving: {
      setup: 6, perChar: 0.35, extraSurface: 4,
      // source: est. (round 11, D9): a picture engraving (the person's logo), per picture, on top of the engraver's
      // set-up. 'engraved' = one laser raster pass (about 3 to 5 min of laser time at about $1 per min), 'inlay' = the
      // same cut filled with paint and wiped, 'printed' = a full-colour UV print of the picture on that part. See knowledge/07 §3.7.
      picture: { engraved: 4, inlay: 5.5, printed: 6 },
    },
    feetAndHardware: 4,
    // ---- round 8 body options, est. (no price found): small moulded or machined parts on top of the standard four round feet ----
    /** foot style: wedge feet are a bigger moulding, tall feet are turned legs with rubber tips */
    feet: { round: 0, wedge: 1.5, tall: 4 },
    /** what holds the rear up on a tilted unit: two fold-out legs with hinges, or one full-width wedge moulding */
    rearLegs: { none: 0, legs: 6, wedge: 4 },
    /** a chamfer along the top edges of the shell (an extra machining pass or a more complex mould) */
    bevel: 3,
    // ---- round 12 (R10-7): body choices priced from the sheet-metal evidence in knowledge/07 §2.5 (SendCutSend fit:
    // about $8.6 per part + $0.033 per cm² of anodized aluminium sheet at quantity 100) ----
    // a body taller than its base's usual height pays for the extra side wall (perimeter × extra height) at the body
    // material's own per-cm² rate (`body.*.perCm2`), so a 100 mm "chunky" controller pays for its walls (engine.ts)
    /** a separate faceplate panel is a separate cut plate (its area is already in the faceplate line): one part's
     *  set-up; a recessed or raised panel also needs a bent tray or standoffs */
    section: { each: 8.6, dropped: 5 },
    /** end rails: two bent aluminium end pieces, each (depth × (height + 30 mm)) of sheet; handles: two bent grab
     *  handles, a small part each */
    endCaps: { base: 8.6, perCm2: 0.033, handlesEach: 11 },
    /** a raised rear section: a separate bent riser (its front wall, width × rise, and two side walls) */
    rearRise: { base: 8.6, perCm2: 0.033 },
    // ---- round 15 (C1-7): the likeness body features the 3D draws (three/Likeness.tsx, three/Stage.tsx) ----
    // source: est. (no price read). A lit strip along the front edge: single-colour LED tape about $3–5 per metre at
    // quantity plus an aluminium diffuser channel about $4–6 per metre, and a small constant-current driver, cable and
    // connector about $3.5. Length = the body width (it runs between the end caps).
    ledStrip: { base: 3.5, perMm: 0.009 },
    // source: est. A ribbed front wall is a more complex extrusion or mould face: a fixed tooling share plus a little
    // per mm of width.
    frontRibs: { base: 4, perMm: 0.012 },
    // source: knowledge/07 §2.5 (SendCutSend fit, one cut and finished part about $8.6): one framed plate per group
    // of front-wall parts, as `section.each`.
    frontPlate: 8.6,
    // source: est. Turned rubber or elastomer puck feet replace the four standard round feet (in `feetAndHardware`):
    // the extra rubber, per foot, by diameter (a 70 mm puck about $2.1 more than a stock foot).
    puckFootPerMm: 0.03,
    // source: est. End caps that carry on to the desk: a longer bend and a rubber pad on each cap.
    capFootEach: 2.5,
    // source: est. Wide block feet (`feetWidth`): a bigger moulding than a stock foot, per foot per mm of width.
    wideFootPerMm: 0.025,
    // source: knowledge/07 §2.5 (as `rearRise`): a mixer nose (`sections[].frontExtend`) is a separate bent piece,
    // its top (panel width × nose) and its front wall (panel width × shell height).
    nose: { base: 8.6, perCm2: 0.033 },
  },
  // source: JLCPCB PCBA price list (standard: setup $25.56, stencil $8.21, SMT $0.0016/joint — negligible per unit at 100)
  // + est. board/MCU/passives. Compute: Raspberry Pi CM5 "from $67.50" (official page) and 16 GB variants $375–415
  // after the Nov 2026 memory-driven rise; 120 = est. 4 GB/32 GB-class module + carrier parts. Audio blocks are est.
  electronics: {
    mainBoard: 24,
    /** scan matrix / ADC channel / LED driver cost per control */
    perControl: 0.15,
    audio: { none: 0, '2-out': 12, '4-out': 20, '4-in-4-out': 38 },
    /** compute module + storage + OS licence-free stack for standalone playback */
    standaloneCompute: 120,
    /** battery (round 7) = charger, protection and boost board (est.); the cells are priced per cell below */
    power: { 'usb-bus': 0, 'dc-adapter': 8, 'internal-psu': 20, battery: 14 },
    /** one 18650-class lithium cell, about $4 to $5 at 100 units; the count comes from batteryPack(powerW) in core/system */
    batteryCell: 4.5,
    link: 6,
  },
  // source: Redco chassis RCA $1.99 each at 100+ (panel-mount, gold; PCB dual RCA is cheaper), Full Compass
  // XLR/TRS combo jack $2.40; other connectors est. from the same class of parts.
  io: {
    'xlr-pair': 5, 'rca-pair': 1.6, 'trs-pair': 2.2, 'phones-6.35': 1.2, 'phones-3.5': 0.5,
    'mic-combo': 2.4, 'rca-in-pair': 1.6, 'usb-c': 0.8, 'usb-b': 0.7, 'usb-a': 0.7, sd: 1.0,
    ethernet: 1.6, 'dc-in': 0.5, iec: 1.4, 'ground-post': 0.6, 'midi-din': 1.2,
    /** phono preamp stage per stereo input */
    phonoPreamp: 4,
    micPreamp: 3.5,
  },
  // source: est. bench labour at ~$27/h loaded: base 45 min, ~40 s per control, 11 min per jog, 30 min test.
  assembly: {
    base: 20,
    perControl: 0.3,
    perJog: 5,
    testAndQa: 14,
    packaging: 10,
  },
  // source: Eric's Dec 2026 research (unit cost $300–450 -> retail $599–799 = 1.78–2.0x) and the 2–4x COGS rule for
  // channel retail (Predictable Designs); sold direct, so the low end applies. Calibrated in doc §5.
  margin: {
    /** made-to-order small batch: retail = (parts + assembly) * multiplier */
    multiplier: 1.85,
    lowBand: 0.88,
    highBand: 1.18,
  },
  /** watts, for the power-budget rule (USB 2.0 bus = 2.5 W, USB-C 3 A = 15 W) */
  power: {
    base: 0.5,
    perLedSingle: 0.008,
    perLedRgb: 0.018,
    perScreenSqIn: 0.14,
    audio: { none: 0, '2-out': 0.5, '4-out': 0.7, '4-in-4-out': 1.3 },
    standaloneCompute: 7,
    motorizedJog: 12,
    /** a belt-drive record platter uses a small DC motor */
    beltPlatter: 2,
    jogRing: 0.25,
    /** round 15 (C1-7): a lit front-edge LED strip at its everyday brightness, watts per mm of strip (est. 1.5 W/m) */
    ledStripPerMm: 0.0015,
    /** round 7: a lit encoder base ring (4 LEDs) and a needle meter lamp */
    encoderRing: 0.04,
    needleMeter: 0.06,
    usb2BusLimit: 2.5,
    usbCLimit: 15,
  },
  /** kg, for the weight estimate */
  weight: {
    /** kg per cm² of footprint for the shell+faceplate */
    bodyPerCm2: { abs: 0.00088, polycarbonate: 0.0007, aluminum: 0.00135, steel: 0.0013 },
    electronicsBase: 0.25,
    perControl: 0.007,
    perJogByDiameterMm: 0.0028,
    motorizedJog: 0.9,
    perScreenSqIn: 0.02,
    standaloneCompute: 0.6,
    /** kg per cm² of side wall (perimeter × body height), by body material */
    wallPerCm2: { abs: 0.0004, polycarbonate: 0.0004, aluminum: 0.0012, steel: 0.0023 },
    /** round 15 (C1-7): body features, est.: LED strip and diffuser per mm, ribs per mm of width, one front plate,
     *  one puck foot per mm of diameter, one cap foot */
    ledStripPerMm: 0.00005, frontRibsPerMm: 0.0002, frontPlate: 0.04, puckFootPerMm: 0.0004, capFoot: 0.03,
    /** kg for a power supply inside the body (an external adapter is not part of the unit) */
    powerSupply: { 'usb-bus': 0, 'dc-adapter': 0, 'internal-psu': 0.45, battery: 0.05 },
  },
} as const;

export type CostTable = typeof COST;
