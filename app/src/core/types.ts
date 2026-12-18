/**
 * CORE CONTRACT — the single source of truth for the data model.
 *
 * Everything is in MILLIMETRES. Faceplate coordinates: origin = top-left corner of the
 * top faceplate as the DJ sees it, +x to the right, +y toward the DJ (front edge).
 * 3D mapping (three.js, 1 unit = 1 mm): X = x - width/2, Z = y - depth/2, Y = up.
 *
 * Layering:
 *   Build (what the user designed, plain JSON, serialisable)
 *     -> resolveBuild()  (core/resolve.ts) turns each PlacedModule into a ModuleLayout
 *        = a flat list of PRIMITIVES (button, pad, knob, fader, jog, screen ...)
 *     -> validate()      (core/rules)   -> Issue[]
 *     -> priceBuild()    (core/pricing) -> PriceBreakdown
 *     -> 3D scene renders chassis + primitives only. It knows nothing about modules.
 *
 * A "module" is a section taken from real gear (jog section, transport, tempo, pad grid,
 * channel strip, crossfader ...). Modules are device-agnostic: any module can be placed on
 * any base (controller, player, mixer). That is the whole point of the product.
 */

/** turntable = a record deck (platter + tonearm). addon = a pad, effects or MIDI add-on unit that sits beside other gear. */
export type BaseKind = 'controller' | 'player' | 'mixer' | 'turntable' | 'addon';

/* ------------------------------------------------------------------ */
/* Capabilities: what a build can DO. The rules engine reasons on these */
/* ------------------------------------------------------------------ */

export type Capability =
  // per deck
  | 'deck.play' | 'deck.cue' | 'deck.sync' | 'deck.jog' | 'deck.scratch' | 'deck.tempo'
  | 'deck.pitchBend' | 'deck.keylock' | 'deck.loop' | 'deck.beatjump' | 'deck.hotcues'
  | 'deck.pads' | 'deck.stems' | 'deck.sampler' | 'deck.load' | 'deck.display' | 'deck.search'
  | 'deck.slip' | 'deck.censor' | 'deck.shift' | 'deck.deckSelect' | 'deck.needleSearch'
  // per mixer channel
  | 'mix.channelFader' | 'mix.trim' | 'mix.eq' | 'mix.filter' | 'mix.cue' | 'mix.meter'
  | 'mix.fxAssign' | 'mix.crossfaderAssign'
  // global
  | 'mix.crossfader' | 'mix.masterLevel' | 'mix.boothLevel' | 'mix.headphoneLevel'
  | 'mix.headphoneMix' | 'mix.masterMeter' | 'mix.micLevel' | 'mix.micEq'
  | 'fx.unit' | 'fx.beatFx' | 'fx.colorFx' | 'fx.paddle'
  | 'browse.encoder' | 'browse.load' | 'browse.view' | 'display.main' | 'display.touch'
  // turntable (per deck)
  | 'tt.platter' | 'tt.tonearm' | 'tt.startStop' | 'tt.speed'
  // generic control banks and touch surfaces (add-on units, MIDI surfaces)
  | 'ctl.knobs' | 'ctl.faders' | 'ctl.buttons' | 'ctl.encoders' | 'ctl.xy';

export type Scope = 'deck' | 'channel' | 'global';

/* ------------------------------------------------------------------ */
/* Primitives: the atoms the 3D scene renders and the cost table prices */
/* ------------------------------------------------------------------ */

export type LedMode = 'none' | 'single' | 'rgb';

interface PrimitiveBase {
  /** unique within the module layout, stable across param changes where possible (used as React key / animation identity) */
  id: string;
  /** centre of the control, mm, local to the module's top-left corner (before module rotation) */
  x: number;
  y: number;
  /** degrees, clockwise seen from above */
  rot?: number;
  /** functional role, e.g. 'play', 'cue', 'sync', 'hotcue-1', 'eq-hi', 'tempo', 'xfader'. Used for labels, colour defaults and rules. */
  role?: string;
  /** short legend printed next to / on the control (e.g. 'CUE', 'HI', 'SYNC') */
  legend?: string;
  /** legend placement relative to the control. default 'above' */
  legendPos?: 'above' | 'below' | 'on' | 'left' | 'right' | 'none';
  /** R8: a second legend line (the shift job), printed smaller under the first one (or under the control when the first is 'on' the cap), and its ink colour (css hex; omitted = the build's legend colour) */
  legend2?: string;
  legend2Color?: string;
  /** R7: which wall of the body this control sits on. Copied from the placed module by resolveBuild; omitted = 'top'. On 'front' and 'rear' the control pokes out of that wall. */
  face?: 'top' | 'front' | 'rear';
}

export interface ButtonPrim extends PrimitiveBase {
  kind: 'button';
  w: number;
  h: number;
  shape: 'rect' | 'round' | 'pill';
  /** rubber = soft silicone (controller style), hard = hard plastic click cap (club player style), tact = small low-profile, arcade = big concave arcade button */
  /** R7 'backlit' = a translucent hard key lit evenly from behind (white or blue club keys); its light colour is `glow` */
  style: 'rubber' | 'hard' | 'tact' | 'arcade' | 'backlit';
  /** R7: light colour of a 'backlit' key or of a lit frame (css hex). Omitted = `color`, then the build accent */
  glow?: string;
  /** R8: true = edge-lit key: a dark face with a thin lit outline in `glow` (then `color`, then the build accent). The face stays dark when lit; only the outline glows */
  edgeLit?: boolean;
  /** R7: 'large' = a big square key (START/STOP on motorized decks, 30 mm and up) drawn with a lit frame. Omitted = 'normal' */
  size?: 'normal' | 'large';
  led: LedMode;
  /** LED colour when lit (css hex). If omitted the scene uses build.look.accent */
  color?: string;
  /** render lit (true) or idle/dim */
  lit?: boolean;
  icon?: 'play-pause' | 'cue' | 'sync' | 'shift' | 'loop' | 'load' | 'back' | 'headphones' | 'mic' | 'star' | 'left' | 'right' | 'up' | 'down' | 'plus' | 'minus';
}

export interface PadPrim extends PrimitiveBase {
  kind: 'pad';
  /** square size in mm (typ. 22–30) */
  size: number;
  /** R7: non-square pads (wide clip-launch keys). When set, the pad is w x h mm and `size` is the longer side. Omitted = size x size */
  w?: number;
  h?: number;
  led: LedMode;
  /** LED colour of THIS pad (css hex). R7: a 'rainbow' pad grid gives every pad its own colour here; omitted = build accent */
  color?: string;
  velocity: boolean;
  /** rubber = opaque rubber with lit edge, translucent = fully lit silicone, hard = clicky hard cap */
  material: 'rubber' | 'translucent' | 'hard';
}

export interface KnobPrim extends PrimitiveBase {
  kind: 'knob';
  /** cap diameter mm (typ. 11 small, 15 standard EQ, 20 filter, 28 large) */
  diameter: number;
  height: number;
  cap: 'soft-touch' | 'chroma' | 'aluminum' | 'fat' | 'slim' | 'pointer';
  /** centre detent (EQ, filter, pan) */
  detent: boolean;
  /** 0..1 pointer position for rendering */
  value?: number;
  color?: string;
  ledRing?: boolean;
  /** R7: printed ring of tick marks around the knob on the faceplate (11 ticks, 7 o'clock to 5 o'clock) */
  tickRing?: boolean;
  /** R7: colour of the pointer line on the cap (css hex). Omitted = white */
  pointer?: string;
  /** R8: small printed numbers 0 to 10 outside the tick ring (needs `tickRing`) */
  tickNumbers?: boolean;
}

export interface EncoderPrim extends PrimitiveBase {
  kind: 'encoder';
  diameter: number;
  height: number;
  push: boolean;
  /** stepped (clicky browse) or smooth */
  stepped: boolean;
  ledRing?: boolean;
  /** R7: lit ring around the base of the cap. 'rgb' takes `ringColor` (or the build accent). Omitted = 'none' (then `ledRing` decides, as before) */
  ring?: 'none' | 'white' | 'blue' | 'rgb';
  /** R7: colour of an 'rgb' ring (css hex) */
  ringColor?: string;
  cap: 'soft-touch' | 'aluminum' | 'knurled';
}

export interface FaderPrim extends PrimitiveBase {
  kind: 'fader';
  /** usable travel in mm (45 short, 60 standard line fader, 100 long tempo) */
  travel: number;
  orientation: 'vertical' | 'horizontal';
  cap: 'line' | 'tempo' | 'cross' | 'fat' | 'slim';
  /** carbon = budget, conductive-plastic = pro line fader, magnetic = contactless scratch-grade */
  tech: 'carbon' | 'conductive-plastic' | 'magnetic';
  centerDetent?: boolean;
  /** 0..1 cap position for rendering */
  value?: number;
  /** tick marks printed beside the slot */
  scale?: boolean;
  /** R8: printed numbers beside the tick marks ('level' = 10 at the top down to 0, 'tempo' = 0 in the middle with + and - toward the ends). Needs `scale` */
  scaleNumbers?: 'level' | 'tempo';
  /** R8: a lit slot: a thin pill of light running the length of the slot beside the cap (css hex, or 'accent' for the build accent). Omitted = none */
  slotLight?: string;
  capColor?: string;
  /** round 12: a mini fader as pocket mixers use: 10 mm body and a small cap (about 8 x 6 mm), 5 mm slot overhang
   *  at each end (`faderBody` / `faderEnd` in core/primitives). Omitted = the 16 mm club fader */
  mini?: boolean;
}

export interface JogPrim extends PrimitiveBase {
  kind: 'jog';
  /** outer diameter mm (typ. 100 compact, 127 = 5in, 152 = 6in, 178 = 7in, 206 = club full size, 305 = 12in turntable-style) */
  diameter: number;
  /** height above faceplate mm */
  height: number;
  /** R8 adds 'brushed' (straight brushed aluminium) and 'glass' (black gloss glass) */
  top: 'touch-metal' | 'vinyl' | 'textured' | 'acrylic' | 'brushed' | 'glass';
  /** the grip pattern on the outer side wall */
  side: 'dimpled' | 'ribbed' | 'smooth' | 'knurled' | 'finger-grooves';
  ring: 'none' | 'led-ring' | 'halo';
  /** R7 'screen-round' = a round colour screen in the middle of the platter (about 40% of the diameter) */
  center: 'none' | 'lcd' | 'led-marker' | 'logo' | 'screen-round';
  /** R7: the silver band around the edge of the top. 'strobe' = rows of strobe dots, 'ribbed' = fine radial ribs, 'dimpled' = finger dimples, 'plain' = smooth. Omitted = today's look (from `side`) */
  rim?: 'plain' | 'dimpled' | 'ribbed' | 'strobe' | 'knurled' | 'finger-grooves';
  /** R7: colour of the platter top / record surface (css hex). Omitted = from `top` (vinyl = near black) */
  platterColor?: string;
  /** R7: a felt slipmat ring showing under the record on a motorized jog: its colour (css hex), or 'none'. Omitted = 'none' */
  slipmat?: string;
  /* ---- R8: the editable jog (all optional; omitted = the round 7 look). Documented in catalog/extra/READY.md "New in round 8" ---- */
  /** the wheel sits in a round well this deep (mm): a dark ring-shaped recess 3 mm wider than the wheel. `height` stays the height above the panel */
  sink?: number;
  /** a paper label disc in the middle like on a record (33 % of the diameter). 'text' prints `labelText` in an arc, 'stripes' = six pie stripes of `labelColor` and white */
  labelDisc?: 'plain' | 'text' | 'stripes';
  labelText?: string;
  /** a position marker that turns with the wheel: 'stripe' = a 3 mm radial line out to the rim at 12 o'clock, 'sticker' = an 8 mm dot at 85 % radius. `markerColor` omitted = white */
  marker?: 'stripe' | 'sticker';
  markerColor?: string;
  /** what sits in the middle. When set it replaces `center` (which still holds the nearest round 7 value). Use `jogDisplay(prim)` from catalog/deck/jog.ts to read it for old and new builds alike */
  display?: 'logo' | 'led-ring' | 'screen-small' | 'screen-round' | 'screen-square' | 'split';
  /** outer size of the centre display as a share of `diameter`, 0.2 to 0.7 (for 'screen-square': its diagonal) */
  displaySize?: number;
  /** what a centre screen shows */
  displayContent?: 'bpm' | 'waveform' | 'time' | 'key' | 'deck' | 'art' | 'needle' | 'text' | 'off';
  /** the words shown with displayContent 'text' (12 characters at most) */
  displayText?: string;
  /** colour theme of the centre display; 'deck' = the colour of the deck this jog belongs to */
  displayColor?: 'white' | 'blue' | 'amber' | 'green' | 'rainbow' | 'deck';
  /** emissive strength of the centre display, 0.2 to 1 */
  displayBrightness?: number;
  /** colour (css hex) and surface of the rim band and side wall. Omitted = silver, as before */
  rimColor?: string;
  rimFinish?: 'matte' | 'gloss' | 'brushed' | 'chrome';
  /** rows of small LIT dots round the side wall (1 or 2), one dot every 6 mm, and their colour (css hex; omitted = white). On a record platter `sideDotsColor` is the strobe light colour */
  sideDots?: 1 | 2;
  sideDotsColor?: string;
  /** height (mm from the panel) of the straight grip wall; above it the wheel slopes in to the top. Omitted = straight all the way up */
  sideHeight?: number;
  /** base light ring: 'rainbow' = the hue runs once round the ring, 'deck' = the deck's colour. Omitted = one colour (`ringColor` or the accent) */
  ringMode?: 'rainbow' | 'deck';
  /** a soft pool of light on the panel under the wheel, and its colour (css hex; omitted = the ring colour) */
  underglow?: boolean;
  underglowColor?: string;
  /** one bright white light on the base ring that travels round with the track in Play mode */
  playhead?: boolean;
  /** touch-sensitive top. Omitted = decided by `top` (metal and vinyl tops sense touch). Nothing to draw */
  touch?: boolean;
  /** motor strength of a motorized platter. Omitted = 'high'. Nothing to draw */
  torque?: 'low' | 'high';
  /** flywheel weight of the wheel. Omitted = standard. Nothing to draw */
  weight?: 'light' | 'heavy';
  motorized: boolean;
  /** has a mechanical tension / feel adjust */
  tensionAdjust: boolean;
  color?: string;
  ringColor?: string;
  /** text engraved around / on the platter (custom engraving hook) */
  engraving?: string;
  /* ---- record platter extras (all optional; set by the `platter` module, see core/PRIMS-READY.md) ---- */
  /** true = draw as a turntable record platter (heavy metal platter with a mat and spindle), not a controller jog */
  record?: boolean;
  /** rows of strobe dots cast into the platter rim (0 or undefined = none; real decks have 4) */
  strobeDots?: number;
  /** the mat on top of the platter: felt slipmat (DJ), rubber mat (hi-fi), cork, or none (bare metal) */
  platterMat?: 'slipmat' | 'rubber' | 'cork' | 'none';
  /** slipmat / mat colour (css hex). Omitted = near black */
  slipmatColor?: string;
  /** centre spindle diameter mm (7.2 on every record deck). 0 or undefined = no spindle */
  spindle?: number;
  /** show a record (vinyl disc with a label) lying on the mat */
  recordOn?: boolean;
  /** record label colour (css hex) when recordOn */
  labelColor?: string;
  /** direct = motor under the platter (DJ decks), belt = belt driven (hi-fi decks; drawn the same, thinner rim) */
  drive?: 'direct' | 'belt';
}

export interface ScreenPrim extends PrimitiveBase {
  kind: 'screen';
  w: number;
  h: number;
  touch: boolean;
  /** what the fake UI on the screen shows */
  /** R7 'text' = a small monochrome text display (one or two lines, see `lines`) */
  content: 'waveform' | 'deck-info' | 'library' | 'mixer' | 'fx' | 'stems' | 'text';
  /** degrees tilted up toward the DJ (0 = flat in faceplate) */
  tilt: number;
  /** frame around the glass, mm. R7: 1 to 2 = thin bezel */
  bezel: number;
  /** R7: 'round' = a round screen (w = h = diameter). Omitted = 'rect' */
  shape?: 'rect' | 'round';
  /** R7: text lines on a 'text' display (1 or 2) and what they say (short, e.g. 'ECHO 1/2') */
  lines?: 1 | 2;
  text?: string;
  /** R7: display colour of a 'text' display (css hex). Omitted = white on black */
  color?: string;
}

export interface MeterPrim extends PrimitiveBase {
  kind: 'meter';
  segments: number;
  w: number;
  h: number;
  orientation: 'vertical' | 'horizontal';
  stereo: boolean;
  /** R7: 'needle' = a moving-needle VU window (w x h is the window; `segments` is ignored). Omitted = 'led' */
  style?: 'led' | 'needle';
  /** R8: one colour for every segment of an LED meter (css hex; white, blue or green on some club gear). Omitted = the classic green, amber, red */
  color?: string;
}

export interface TouchStripPrim extends PrimitiveBase {
  kind: 'touchstrip';
  length: number;
  w: number;
  orientation: 'vertical' | 'horizontal';
  leds: boolean;
}

export interface SwitchPrim extends PrimitiveBase {
  kind: 'switch';
  /** toggle = metal bat lever, slide = small slide switch, rotary = chunky rotary selector, paddle = spring-loaded FX paddle */
  /** R7 'joystick' = a small thumb stick (w = h = cap diameter), 'lever' = a long throw lever in a slot (w x h is the slot), 'slot' = a media slot in the panel (SD card or USB, w x h is the opening; see `media`) */
  style: 'toggle' | 'slide' | 'rotary' | 'paddle' | 'joystick' | 'lever' | 'slot';
  /** R7: what a 'slot' takes. R8: also audio sockets set into the panel or the front wall: 'jack-6.35' and 'jack-3.5' (headphones), 'xlr', 'combo' (XLR and jack in one) for a microphone; w x h is then the socket's round flange */
  media?: 'sd' | 'usb' | 'jack-6.35' | 'jack-3.5' | 'xlr' | 'combo';
  /** R8: a 'paddle' that lies flat across a square gloss well (w x h is the well) instead of standing upright */
  flat?: boolean;
  positions: number;
  w: number;
  h: number;
}

/**
 * Turntable tonearm. x/y = the PIVOT (the round bearing base). At rot 0 the arm tube points toward -y (away from
 * the DJ) when parked; the 3D scene swings it. `length` is pivot to stylus. See core/PRIMS-READY.md.
 */
export interface TonearmPrim extends PrimitiveBase {
  kind: 'tonearm';
  /** s = S-shaped tube (DJ classic), straight = short straight arm (scratch decks), j = J-shaped */
  shape: 's' | 'straight' | 'j';
  /** effective length pivot to stylus, mm (typ. 230; 9 inch arms. 200 short straight, 250 long) */
  length: number;
  /** diameter of the round pivot base / height ring, mm (typ. 60 with height ring, 44 without) */
  baseDiameter: number;
  /** round counterweight at the back of the arm */
  counterweight: boolean;
  /** small anti-skate dial beside the pivot */
  antiSkate: boolean;
  /** big knurled height (VTA) ring around the base */
  heightRing: boolean;
  /** cue lever beside the base that lifts the arm */
  cueLever: boolean;
  /** headshell = removable headshell with a standard cartridge, integrated = one-piece plug-in cartridge, none = bare headshell */
  cartridge: 'headshell' | 'integrated' | 'none';
  /** where the arm sits when parked on its rest: degrees swung from the parked line toward the platter, 0 = on the rest. For rendering only. */
  swing?: number;
  /** arm tube colour (css hex). Omitted = silver */
  color?: string;
}

/** XY touch pad for effects (two parameters at once under one finger). x/y = centre. */
export interface XYPadPrim extends PrimitiveBase {
  kind: 'xypad';
  w: number;
  h: number;
  /** none = plain touch surface, grid = LED dots under the surface, screen = the pad is a colour touch screen */
  surface: 'none' | 'grid' | 'screen';
  /** LED dots across / down when surface is 'grid' (typ. 8 x 8) */
  ledCols?: number;
  ledRows?: number;
  /** LED / glow colour (css hex). Omitted = build accent */
  color?: string;
  /** printed crosshair lines on the surface */
  crosshair?: boolean;
}

/** Text printed on the faceplate by a module (section titles etc.). Custom user engravings are Build.engravings. */
export interface LabelPrim extends PrimitiveBase {
  kind: 'label';
  text: string;
  size: number;
  align: 'left' | 'center' | 'right';
  weight?: 'regular' | 'bold';
  /** R7 printed legends: ink colour (css hex; omitted = the build's legend colour), the widest the text may run in mm (the scene shrinks it to fit), and 'title' = a section title with a thin underline */
  color?: string;
  maxWidth?: number;
  variant?: 'text' | 'title';
}

export type Primitive =
  | ButtonPrim | PadPrim | KnobPrim | EncoderPrim | FaderPrim | JogPrim
  | ScreenPrim | MeterPrim | TouchStripPrim | SwitchPrim | LabelPrim | TonearmPrim | XYPadPrim;

export type PrimitiveKind = Primitive['kind'];

/* ------------------------------------------------------------------ */
/* Module definitions (the catalog)                                     */
/* ------------------------------------------------------------------ */

export type ParamValue = string | number | boolean;
export type Params = Record<string, ParamValue>;

export interface ParamOption {
  value: string;
  label: string;
  /** one-line explanation shown under the option */
  hint?: string;
}

export interface ParamDef {
  key: string;
  label: string;
  type: 'select' | 'range' | 'toggle' | 'color' | 'text';
  /** basic = shown in Simple mode. advanced = only in Advanced mode. */
  level: 'basic' | 'advanced';
  /** UI grouping inside the module inspector, e.g. 'Size', 'Feel', 'Look', 'Layout' */
  group: string;
  default: ParamValue;
  options?: ParamOption[];
  min?: number;
  max?: number;
  step?: number;
  unit?: string;
  /** plain-language help: what this changes for the DJ */
  help?: string;
  /** hide this param unless another param has one of these values */
  visibleIf?: { key: string; in: ParamValue[] };
}

export type ModuleCategory = 'deck' | 'mixer' | 'fx' | 'browse' | 'display' | 'single';

export interface ModuleLayout {
  /** footprint on the faceplate, mm, before rotation. Includes the module's own padding. */
  w: number;
  d: number;
  primitives: Primitive[];
  provides: Capability[];
  /**
   * R7 (role banks): capabilities this part gives to decks or channels OTHER than the one it is assigned to. A 4-column
   * knob bank with role 'eq' lists mix.eq and mix.trim for channels 1 to 4 here. resolveBuild adds each entry's caps to
   * that channel's / deck's set, exactly as if a part assigned to that channel provided them.
   */
  providesFor?: Array<{ channel?: number; deck?: number; caps: Capability[] }>;
}

export interface LayoutContext {
  base: BaseKind;
  /** deck number 1..MAX_DECKS (6) this module is assigned to (deck scope) */
  deck?: number;
  /** mixer channel 1..6 this module is assigned to (channel scope) */
  channel?: number;
  /** mirror the layout left<->right (right-hand decks on some controllers are mirrored) */
  mirrored?: boolean;
}

export interface ModuleDef {
  /** stable id, kebab-case, e.g. 'jog', 'transport', 'tempo', 'pads' */
  type: string;
  name: string;
  category: ModuleCategory;
  scope: Scope;
  /** one sentence: what it is, in DJ language */
  blurb: string;
  /** which kind of real gear this section comes from, generic wording, NO brand names (e.g. 'Club media players', 'Battle mixers') */
  origin: string;
  /** bases where this is suggested first. It can still be added to any base. */
  suggestedFor: BaseKind[];
  /** at most one per deck/channel/build (depending on scope) */
  unique: boolean;
  params: ParamDef[];
  /** R7: which walls of the body this part may be placed on. Omitted = ['top'] only. 'front' = the front lip (mic and headphone knobs), 'rear' = the back wall */
  faces?: Array<'top' | 'front' | 'rear'>;
  /** R8: the part has a large flat face that can carry an engraving (jog or platter top, a screen surround, a big plate). Small keys, pads, knobs and fader caps never do */
  engravable?: boolean;
  /** R8: rewrite params saved by an older version into today's keys (pure; returns the same object when nothing changes). Example: jog `center: 'lcd'` becomes `display: 'screen-small'` */
  upgrade?(params: Params): Params;
  /** PURE function. Must be fast and deterministic: called on every param change. */
  layout(params: Params, ctx: LayoutContext): ModuleLayout;
}

/* ------------------------------------------------------------------ */
/* The Build: what the user designed                                    */
/* ------------------------------------------------------------------ */

/** Which surface of the body a part sits on. See core/BODY.md. */
export type ModuleFace = 'top' | 'front' | 'rear';

export interface PlacedModule {
  id: string;
  type: string;
  /** top-left of the module footprint on the faceplate, mm (on a wall: see `face`) */
  x: number;
  y: number;
  rot: 0 | 90 | 180 | 270;
  /**
   * The surface the part sits on (missing = 'top'). On 'front' and 'rear', x is mm from the body's LEFT edge as the DJ
   * sees it (also on the rear wall: x never flips) and y is mm DOWN from the top edge of that wall; rot is 0. Only
   * parts whose ModuleDef `faces` includes the face may go there. Walls are their own surfaces: a front part never
   * collides with a top part. See core/BODY.md.
   */
  face?: ModuleFace;
  deck?: number;
  channel?: number;
  mirrored?: boolean;
  /** only overrides; missing keys fall back to ParamDef.default */
  params: Params;
}

export type ChassisMaterial = 'abs' | 'polycarbonate' | 'aluminum' | 'steel';
export type ChassisFinish = 'matte' | 'satin' | 'gloss' | 'brushed' | 'anodized';
export type SkinPattern = 'none' | 'two-tone' | 'stripe' | 'carbon' | 'camo' | 'gradient' | 'speckle' | 'grid' | 'wood'
  /** round 11 (D9): the person's own picture, `skin.art` names it (core/artwork.ts). No picture = reads as 'none' */
  | 'artwork';

/**
 * One faceplate panel (round 7, core/BODY.md). Rectangle in mm from the faceplate's top-left. A visible seam runs
 * along its borders. Sections never affect rules or price.
 */
export interface ChassisSection {
  id: string;
  x: number;
  y: number;
  w: number;
  h: number;
  /** mm: positive = recessed below the main plate, negative = raised above it (-20..20; missing = 0, a flush panel with a seam) */
  drop?: number;
  /** panel colour (css hex). Missing = the faceplate colour */
  color?: string;
  /** panel finish. Missing = the faceplate finish */
  finish?: ChassisFinish;
  /**
   * round 10: the mixer "nose", mm (0..20, `FRONT_EXTEND_LIMITS`; missing = 0 = flush): how far this panel stands proud
   * of the front wall. Only drawn on a panel that reaches the front edge; it does not change `depth`.
   */
  frontExtend?: number;
}

export interface Chassis {
  width: number;
  depth: number;
  /**
   * body SHELL height at the front edge, mm: tray plus faceplate only. Feet, knobs, jog wheels, a raised rear
   * section (`rearRise`) and tilted screens are NOT part of it. A published "height" of real gear includes all of
   * those: use shellHeightFrom() in core/defaults to convert.
   */
  height: number;
  /** corner radius seen from above, mm */
  corner: number;
  material: ChassisMaterial;
  finish: ChassisFinish;
  /** body colour (css hex) */
  color: string;
  /** faceplate colour (css hex). The faceplate is a separate panel on top of the body. */
  faceColor: string;
  faceMaterial: ChassisMaterial;
  faceFinish: ChassisFinish;
  /** `art`: id of the person's own picture when `pattern` is 'artwork' (round 11, D9; the pixels live on this device, core/artwork.ts) */
  skin: {
    pattern: SkinPattern; colorA: string; colorB: string; scale: number;
    /** round 11 (D9), only with pattern 'artwork': the picture's id, how it fills the top panel and where it sits (0..1 each way) */
    art?: string; fit?: 'cover' | 'contain'; posX?: number; posY?: number;
  };
  sideCheeks: 'none' | 'wood' | 'aluminum' | 'color';
  cheekColor: string;
  /** degrees the WHOLE unit slopes (0 flat, at most 15): the front edge stays on the desk, the rear edge is lifted by depth x tan(tilt) = `tiltRise(chassis)` */
  tilt: number;
  /* ---- one-to-one body fields (round 6). All optional, all default to "off"; read them with bodyShape() from core/defaults. ---- */
  /**
   * Raised rear section, mm above the main faceplate (0 or missing = none). Players and all-in-ones carry their screen
   * on a hump at the back: the rear `rearRiseDepth` share of the body is this much taller than the front.
   * Parts placed on that band sit on the raised surface. Not part of `height`.
   */
  rearRise?: number;
  /** share of the body depth, measured from the back edge, that is raised (0..0.6; 0 or missing = no raised section) */
  rearRiseDepth?: number;
  /** how the raised section meets the main plate: step = vertical wall, wedge = a ramp over `rearRiseDepth` (default 'wedge') */
  rearRiseShape?: 'wedge' | 'step';
  /** colour of the bottom tray (the lower shell). '' or missing = same as `color` (a one-colour body) */
  trayColor?: string;
  /** mm the bottom tray is set in from the top shell all round (0 or missing = flush) */
  trayInset?: number;
  /** share of `height` taken by the bottom tray when it has its own colour or inset (0..1; missing = 0.4) */
  trayHeight?: number;
  /** feet height under the body, mm (missing = the stage default, 4). Not part of `height`. */
  feetHeight?: number;
  /* ---- likeness fields (round 7). All optional; read them with bodyShape(), sectionAt(), dropAt(), wallSize() from core/defaults. See core/BODY.md. ---- */
  /** faceplate panels (at most 12). A part whose centre lies in a section sits at that section's height. Missing or empty = one plain plate. */
  sections?: ChassisSection[];
  /** black rails or grab handles on the left and right ends (missing = 'none'). Separate from `sideCheeks`. */
  endCaps?: 'none' | 'rails' | 'handles';
  /** the shape of the four feet (missing = 'round'); their height is `feetHeight` */
  feet?: 'round' | 'wedge' | 'tall';
  /**
   * round 10: width of each foot, mm (0..70, `FEET_WIDTH_LIMITS`; missing or 0 = automatic: the round foot, or wide
   * blocks on big bodies on tall feet). Big controllers stand on wide block feet (about 68 mm on a 780 mm unit).
   */
  feetWidth?: number;
  /* ---- round 11 likeness (core/BODY.md section 21): drawn by three/Likeness.tsx; never affect rules or price ---- */
  /** horizontal ribs across the front wall, outside the mixer nose and the front plates (missing = plain) */
  frontRibs?: boolean;
  /** a framed plate behind each group of front-wall parts (mic, headphones; missing = none) */
  frontPlates?: boolean;
  /** the end caps carry on below the body at the four corners and stand on the desk as bracket feet (missing = no) */
  capFeet?: boolean;
  /** round puck feet under the decks, diameter in mm (30..100; missing or 0 = the usual feet) */
  puckFeet?: number;
  /** a lit strip along the front edge of the top, css hex colour (missing = none); glows in dark mode */
  ledStrip?: string;
  /* ---- round 8 (core/BODY.md "Tilt and rear legs", "Body like a product") ---- */
  /**
   * What holds the rear up when `tilt` is above 0 (missing = 'auto'). auto = two fold-out legs appear whenever the
   * unit is tilted; legs = the same, said explicitly; wedge = one full-width wedge under the body; none = nothing is
   * drawn (the rules then say the tilt has no support). Their height is derived: `rearSupport(chassis).height`.
   */
  rearLegs?: 'auto' | 'legs' | 'wedge' | 'none';
  /** chamfer along the top edges of the shell, mm (0 to 12; missing = 0, a square edge). Slim bodies use a small one. */
  bevel?: number;
}

export interface Look {
  /** default LED / accent colour */
  accent: string;
  /** knob & fader cap colour */
  capColor: string;
  /** button cap colour */
  buttonColor: string;
  padColor: string;
  /** printed legend colour */
  legendColor: string;
  /** print the control legends on the faceplate */
  legends: boolean;
  /** 0 = LEDs off (studio shot), 1 = full club glow */
  glow: number;
}

/**
 * Round 8: the surface an engraving sits on. 'top' = the faceplate, 'front' / 'rear' = the long walls, 'left' / 'right'
 * = the side walls (or cheeks), `{ part }` = the large face of one part (a jog or platter top, a deck or mixer plate).
 * Frames, sizes and which parts qualify: core/BODY.md "Engraving surfaces"; `surfacesOf(build)` lists them.
 */
export type EngravingSurface = 'top' | 'front' | 'rear' | 'left' | 'right' | { part: string };

export interface Engraving {
  id: string;
  text: string;
  /** the surface the text is on (missing = 'top'; old engravings have none). Read it with `surfaceOf(e)` from core/defaults */
  surface?: EngravingSurface;
  /** centre of the text, mm, in the surface's own frame (top-left origin as seen facing that surface; on 'top': faceplate mm) */
  x: number;
  y: number;
  /** cap height mm */
  size: number;
  rot: number;
  font: 'sans' | 'mono' | 'serif' | 'script' | 'stencil';
  /** engraved = cut into the surface, printed = silk-screen ink, inlay = colour-filled engraving */
  style: 'engraved' | 'printed' | 'inlay';
  color: string;
  letterSpacing: number;
  /**
   * Round 11 (D9): id of the person's own picture (a logo). When set, the engraving shows the picture instead of the
   * text (`text` stays as its name), `size` is the picture's height in mm. The pixels live on this device (core/artwork.ts).
   */
  art?: string;
  /** round 12: the picture's width / height (0.1..10), saved when it is picked, so the rules know a logo's real width */
  artAspect?: number;
}

export type Connector =
  | 'usb-c' | 'usb-b' | 'usb-a' | 'sd' | 'xlr-pair' | 'rca-pair' | 'trs-pair' | 'phones-6.35'
  | 'phones-3.5' | 'mic-combo' | 'rca-in-pair' | 'ethernet' | 'dc-in' | 'iec' | 'ground-post'
  /** 5-pin DIN MIDI socket (one per `system.midiPorts`) */
  | 'midi-din';

export interface SystemSpec {
  /** controller = needs a laptop/phone (USB-MIDI). standalone = plays from USB/SD on its own. hybrid = both. */
  mode: 'controller' | 'standalone' | 'hybrid';
  /** built-in sound card. none = pure MIDI surface (audio comes from the computer / external interface) */
  audio: 'none' | '2-out' | '4-out' | '4-in-4-out';
  /** battery = a built-in rechargeable battery, charged over USB (a USB socket is still needed to charge it) */
  power: 'usb-bus' | 'dc-adapter' | 'internal-psu' | 'battery';
  masterOut: Array<'xlr' | 'rca' | 'trs'>;
  boothOut: boolean;
  headphones: Array<'6.35' | '3.5'>;
  micInputs: number;
  /** external line/phono inputs (turntables, media players) */
  lineInputs: number;
  phonoInputs: number;
  /** USB-A/SD media slots for standalone playback */
  mediaSlots: number;
  /** network link for multi-player sync */
  link: boolean;
  /** USB host ports for a second laptop (DJ changeover) */
  usbPorts: number;
  /** 5-pin MIDI sockets (in / out), for add-on units that connect without USB. Optional: missing means none */
  midiPorts?: number;
  /** software the DJ wants to use it with. Purely informational + drives compatibility notes. */
  software: string[];
}

export interface Build {
  schema: 1;
  id: string;
  name: string;
  base: BaseKind;
  templateId?: string;
  chassis: Chassis;
  look: Look;
  system: SystemSpec;
  modules: PlacedModule[];
  engravings: Engraving[];
  /** set when the build started from a real unit in the reference library. Shown only as "In the style of {brand} {model}". */
  inspiredBy?: { id: string; brand: string; model: string; approximate: boolean };
  /**
   * R5-1: true once a person placed parts by hand (a drag, a nudge, a move from the menu). Such a layout, like a real
   * unit (`inspiredBy`), is never re-laid by an add: a new part takes a free spot, or the body grows at one edge, or
   * the add is refused ("No room here: ..."). Auto arrange is the one action that re-lays it (and clears this).
   */
  handArranged?: boolean;
  /**
   * PINS14 (round 14): values the person set themselves, oldest first ('body.size', 'body.band', 'body.feet',
   * 'body.height', 'body.tilt', 'part:<id>.<param>', 'part:<id>.place'). Template values are not pins. Missing = none
   * (old builds behave as before). A later edit never breaks a pin without a visible yes (core/links/pins.ts).
   */
  pins?: PinTarget[];
  /** PINS14: links the person forced in Advanced mode; settle leaves their breaches alone until "Put it back in line" */
  overrides?: Override[];
}

/** PINS14: what a pin (or a protect) names: 'body.size', 'body.band', 'part:<id>.<param>', ... (core/links/pins.ts) */
export type PinTarget = string;

/** PINS14: a link the person forced in Advanced mode, on these parts (kept until "Put it back in line" or they change) */
export interface Override { link: string; ids: string[] }

/* ------------------------------------------------------------------ */
/* Resolved build (derived, never stored)                               */
/* ------------------------------------------------------------------ */

export interface Rect { x: number; y: number; w: number; h: number }

export interface ResolvedPrimitive {
  /** globally unique: `${moduleId}:${primitive.id}` */
  key: string;
  moduleId: string;
  prim: Primitive;
  /** centre on the faceplate, mm, after module placement + rotation */
  fx: number;
  fy: number;
  /** total rotation in degrees (module rot + primitive rot) */
  frot: number;
}

export interface ResolvedModule {
  placed: PlacedModule;
  def: ModuleDef;
  /** params with defaults filled in */
  params: Params;
  layout: ModuleLayout;
  /** axis-aligned footprint on the faceplate after rotation (on a wall: in that wall's own x / y, see PlacedModule.face) */
  bounds: Rect;
  primitives: ResolvedPrimitive[];
  /** the surface the part sits on (always set; 'top' when the placed part has no `face`) */
  face: ModuleFace;
  /** mm the part's surface lies below (+) or above (-) the main plate: the `drop` of the section under its centre. 0 on a wall or outside every section. */
  drop: number;
  /** id of the section under the part's centre (top face only), when there is one */
  sectionId?: string;
  /**
   * LINK13: true when the part lies wholly on the raised band at the back (top face only; `core/links/edge`).
   * A part the band's edge runs through is NOT on the band (`fit.band-cuts` names it).
   */
  onBand?: boolean;
  /**
   * LINK13: mm the part's base sits above the main plate, as the 3D view draws it: on the band, the band's height under
   * the part's back edge (`bandLiftAt`); otherwise `-drop` (a recessed panel lowers it), except in a panel the band
   * reaches over (drawn flush: 0); on the rear wall, the band's rise; on the front wall 0. Always set by `resolveModule`.
   */
  lift?: number;
}

export interface ResolvedBuild {
  build: Build;
  modules: ResolvedModule[];
  /** modules whose type is not in the registry (kept so nothing is silently lost) */
  unknown: PlacedModule[];
  primitives: ResolvedPrimitive[];
  /** distinct deck numbers that have at least one deck-scoped module, sorted */
  decks: number[];
  /** distinct channel numbers that have at least one channel-scoped module, sorted */
  channels: number[];
  /** capability lookups */
  deckCaps: Record<number, Set<Capability>>;
  channelCaps: Record<number, Set<Capability>>;
  globalCaps: Set<Capability>;
}

/* ------------------------------------------------------------------ */
/* Linked parts (LINK13, session/LINKED-PARTS.md; code in core/links)   */
/* ------------------------------------------------------------------ */

/** what kind of edit a store action made; the settle pass runs the links that watch it (round 14) */
export type EditKind =
  | 'chassis' | 'band' | 'size' | 'height' | 'tilt' | 'sections' | 'param' | 'move' | 'rotate' | 'assign' | 'add' | 'remove'
  | 'decks' | 'symmetry' | 'arrange' | 'engraving' | 'look' | 'system' | 'load' | 'other';

/** the edit that `commit` is settling: the current selection, which wins over everything but buildable (LINKED-PARTS 4.2) */
export interface Edit {
  kind: EditKind;
  /** the parts or engravings the edit touched */
  ids?: string[];
  /** the field it changed, e.g. 'rearRiseDepth' or a ParamDef key */
  field?: string;
  /** a slider scrub between beginGesture() and endGesture() (commit's `transient`): only cheap links run */
  scrub?: boolean;
  /** Advanced mode and a direct action: kept as an override (round 14) */
  forced?: boolean;
}

/** a link that does not hold: "The band edge cuts the deck screen" */
export interface Breach { link: string; ids: string[]; says: string }

/** what the settle pass did after one edit: one toast line, the parts to highlight, one undo step (commit's) */
export interface SettleReport {
  /** the links (today: the steps commit always ran) that changed the build, in the order they ran */
  changed: string[];
  /** parts a link moved or resized, to highlight (none yet in round 13) */
  ids: string[];
  /** one sentence for the toast, '' when there is nothing to say */
  said: string;
  /** breaches left in place (forced, loaded, or no repair); none are collected yet in round 13 */
  left: Breach[];
}

/* ------------------------------------------------------------------ */
/* Rules engine                                                         */
/* ------------------------------------------------------------------ */

export type Severity = 'error' | 'warning' | 'info';

/** A fix is DATA (not a function) so issues stay serialisable; the store applies it. */
export type Fix =
  | { kind: 'addModule'; type: string; deck?: number; channel?: number; params?: Params }
  | { kind: 'removeModule'; moduleId: string }
  | { kind: 'moveModule'; moduleId: string; x: number; y: number }
  | { kind: 'setParam'; moduleId: string; key: string; value: ParamValue }
  | { kind: 'setSystem'; patch: Partial<SystemSpec> }
  | { kind: 'setChassis'; patch: Partial<Chassis> }
  | { kind: 'autoArrange' }
  | { kind: 'fitChassis' }
  /** move a part to another deck or channel */
  | { kind: 'assign'; moduleId: string; deck?: number; channel?: number }
  /** change an engraving (position, size, colour, style) */
  | { kind: 'updateEngraving'; engravingId: string; patch: Partial<Engraving> };

export interface Issue {
  /** stable id: `${ruleId}` or `${ruleId}:${subject}` */
  id: string;
  ruleId: string;
  severity: Severity;
  /** short headline in plain DJ language, e.g. "Deck 2 has no play button" */
  title: string;
  /** one or two sentences: why it matters and what to do */
  detail: string;
  category: 'completeness' | 'fit' | 'ergonomics' | 'system' | 'workflow';
  moduleIds?: string[];
  deck?: number;
  channel?: number;
  /** the first (recommended) one-tap fix; `fixes` lists every one */
  fix?: LabelledFix;
  /** every one-tap fix for this issue (a merged per-deck issue has one per deck). Render one button per entry of `fixes ?? [fix]`. */
  fixes?: LabelledFix[];
  /** every deck a merged per-deck issue is about */
  decks?: number[];
  /** the engraving an engraving issue is about */
  engravingId?: string;
  /** for wording: errors and warnings are an 'issue', info is a 'suggestion' (always set on verdict issues) */
  level?: IssueLevel;
  /** the step of the app where it is fixed (always set on verdict issues) */
  step?: FixStep;
  /** the checklist rows a merged issue keeps open beyond its own rule's (e.g. 'tempo' on a deck.nudge issue that also lacks a tempo fader) */
  rows?: string[];
  /** round 12 (R10-7): set on a suggestion that is one of the build's limits (verdict `limits`): the limit in words.
   *  A verdict that reads "Playable, with limits" always has at least one such item, so the list can show it as a limit */
  limit?: string;
}

export type LabelledFix = Fix & { label: string };
/** For the UI there are two words: errors and warnings are issues, info is a suggestion. */
export type IssueLevel = 'issue' | 'suggestion';
/** The step of the app where an issue or checklist row is fixed. */
export type FixStep = 'layout' | 'look' | 'engrave' | 'system';
/** An issue as the verdict carries it: `level` and `step` are always there. */
export interface VerdictIssue extends Issue {
  level: IssueLevel;
  step: FixStep;
}

export interface Rule {
  id: string;
  /** which bases the rule applies to */
  bases: BaseKind[];
  check(r: ResolvedBuild): Issue[];
}

/** How the whole verdict should feel: one source for the colour of the pill, the ring and the banner. bad = cannot work yet, warn = worth a look, limits = works with limits, ok = works as is. */
export type VerdictTone = 'bad' | 'warn' | 'limits' | 'ok';
/** done = true of this build (ticked, counted); missing = an issue says it is not there; optional = not fitted and that is allowed (grey, not counted) */
export type ChecklistState = 'done' | 'missing' | 'optional';

export interface Verdict {
  issues: VerdictIssue[];
  errors: number;
  warnings: number;
  /** true when there are no errors: the build would work as an instrument */
  buildable: boolean;
  /** 0..100 completeness score for the progress ring */
  score: number;
  /** the guided "what a complete build needs" list for this base, in build order */
  checklist: ChecklistItem[];
  /** errors + warnings: things that need attention. Never word these as "issues" (round 8, B10): errors are "to fix", warnings are "worth a look" (`status` has both). */
  issueCount: number;
  /** info items: the build is fine without them. Word these as "suggestions". */
  suggestions: number;
  /** checklist rows done and in total. `score` is exactly done / total, so show "8 of 9" wherever a number is needed. */
  done: number;
  total: number;
  /**
   * ready-made one-liner for the pill, to show verbatim, in the same words as `summary` (round 8, R7-5 / B10):
   * "Nothing here yet, 1 to fix", "2 to fix, 1 worth a look", "1 worth a look", "With limits, 4 suggestions",
   * "Complete, 1 suggestion", "Complete". The part before the first ", " is the main word, the rest is set quieter
   * (`statusLine(v)` in core/rules splits it). Never the word "issue". "Complete" exactly when `tone` is 'ok';
   * "With limits" exactly when `tone` is 'limits' (the headline then says "Playable, with limits").
   */
  status: string;
  /** colour and mood of the pill, the ring and the banner. Use this instead of deriving a tone from the counts. */
  tone: VerdictTone;
  /** the headline of the build check, to show verbatim ("Playable as is", "Not playable yet" ...) */
  headline: string;
  /** the line under the headline, verbatim: "Not playable yet · 1 to fix · 2 worth a look · 1 suggestion" */
  summary: string;
  /** what this build cannot do, in plain words ("Deck 2 cannot be beat-matched by hand"). Empty when tone is 'ok'. */
  limits: string[];
  /** checklist rows that are optional and not fitted (shown grey, not counted in `done`) */
  optional: number;
}

export interface ChecklistItem {
  id: string;
  /** e.g. "Play and cue on every deck" */
  label: string;
  /** exactly `state === 'done'` (kept for old readers) */
  done: boolean;
  state: ChecklistState;
  /** only on an optional row: the words to show beside the label ("Optional, not fitted") */
  note?: string;
  /** round 12: only on an optional row: the ids of the suggestions that leave it not fitted */
  because?: string[];
  /** what to do when not done, one short sentence */
  hint: string;
  /** required = missing it is an error; recommended = warning */
  level: 'required' | 'recommended';
  fix?: LabelledFix;
  /** the step of the app where this row is completed */
  step: FixStep;
}

/* ------------------------------------------------------------------ */
/* Pricing                                                              */
/* ------------------------------------------------------------------ */

export interface PriceLine {
  id: string;
  label: string;
  group: 'controls' | 'jogs' | 'screens' | 'chassis' | 'electronics' | 'io' | 'finish' | 'assembly';
  qty: number;
  /** estimated parts cost for this line, USD */
  cost: number;
  moduleId?: string;
}

export interface PriceBreakdown {
  lines: PriceLine[];
  /** parts (bill of materials) subtotal */
  parts: number;
  /** assembly + test labour */
  assembly: number;
  /** made-to-order overhead + margin */
  margin: number;
  /** the headline estimate, rounded to a friendly number */
  total: number;
  low: number;
  high: number;
  /** estimated weight in kg */
  weightKg: number;
  /** estimated power draw in watts (drives USB-bus-power rules) */
  powerW: number;
  /** nearest real-market reference points, generic wording */
  anchors: Array<{ label: string; price: number }>;
}
