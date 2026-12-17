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
}

export interface ButtonPrim extends PrimitiveBase {
  kind: 'button';
  w: number;
  h: number;
  shape: 'rect' | 'round' | 'pill';
  /** rubber = soft silicone (controller style), hard = hard plastic click cap (club player style), tact = small low-profile, arcade = big concave arcade button */
  style: 'rubber' | 'hard' | 'tact' | 'arcade';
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
  led: LedMode;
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
}

export interface EncoderPrim extends PrimitiveBase {
  kind: 'encoder';
  diameter: number;
  height: number;
  push: boolean;
  /** stepped (clicky browse) or smooth */
  stepped: boolean;
  ledRing?: boolean;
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
  capColor?: string;
}

export interface JogPrim extends PrimitiveBase {
  kind: 'jog';
  /** outer diameter mm (typ. 100 compact, 127 = 5in, 152 = 6in, 178 = 7in, 206 = club full size, 305 = 12in turntable-style) */
  diameter: number;
  /** height above faceplate mm */
  height: number;
  top: 'touch-metal' | 'vinyl' | 'textured' | 'acrylic';
  /** the grip pattern on the outer side wall */
  side: 'dimpled' | 'ribbed' | 'smooth' | 'knurled' | 'finger-grooves';
  ring: 'none' | 'led-ring' | 'halo';
  center: 'none' | 'lcd' | 'led-marker' | 'logo';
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
  content: 'waveform' | 'deck-info' | 'library' | 'mixer' | 'fx' | 'stems';
  /** degrees tilted up toward the DJ (0 = flat in faceplate) */
  tilt: number;
  bezel: number;
}

export interface MeterPrim extends PrimitiveBase {
  kind: 'meter';
  segments: number;
  w: number;
  h: number;
  orientation: 'vertical' | 'horizontal';
  stereo: boolean;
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
  style: 'toggle' | 'slide' | 'rotary' | 'paddle';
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
  /** PURE function. Must be fast and deterministic: called on every param change. */
  layout(params: Params, ctx: LayoutContext): ModuleLayout;
}

/* ------------------------------------------------------------------ */
/* The Build: what the user designed                                    */
/* ------------------------------------------------------------------ */

export interface PlacedModule {
  id: string;
  type: string;
  /** top-left of the module footprint on the faceplate, mm */
  x: number;
  y: number;
  rot: 0 | 90 | 180 | 270;
  deck?: number;
  channel?: number;
  mirrored?: boolean;
  /** only overrides; missing keys fall back to ParamDef.default */
  params: Params;
}

export type ChassisMaterial = 'abs' | 'polycarbonate' | 'aluminum' | 'steel';
export type ChassisFinish = 'matte' | 'satin' | 'gloss' | 'brushed' | 'anodized';
export type SkinPattern = 'none' | 'two-tone' | 'stripe' | 'carbon' | 'camo' | 'gradient' | 'speckle' | 'grid' | 'wood';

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
  skin: { pattern: SkinPattern; colorA: string; colorB: string; scale: number };
  sideCheeks: 'none' | 'wood' | 'aluminum' | 'color';
  cheekColor: string;
  /** degrees the top slopes up toward the back (0 flat) */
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

export interface Engraving {
  id: string;
  text: string;
  /** centre, faceplate mm */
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
}

export type Connector =
  | 'usb-c' | 'usb-b' | 'usb-a' | 'sd' | 'xlr-pair' | 'rca-pair' | 'trs-pair' | 'phones-6.35'
  | 'phones-3.5' | 'mic-combo' | 'rca-in-pair' | 'ethernet' | 'dc-in' | 'iec' | 'ground-post';

export interface SystemSpec {
  /** controller = needs a laptop/phone (USB-MIDI). standalone = plays from USB/SD on its own. hybrid = both. */
  mode: 'controller' | 'standalone' | 'hybrid';
  /** built-in sound card. none = pure MIDI surface (audio comes from the computer / external interface) */
  audio: 'none' | '2-out' | '4-out' | '4-in-4-out';
  power: 'usb-bus' | 'dc-adapter' | 'internal-psu';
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
}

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
  /** axis-aligned footprint on the faceplate after rotation */
  bounds: Rect;
  primitives: ResolvedPrimitive[];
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
  /** errors + warnings: things that need attention. Word these as "issues". */
  issueCount: number;
  /** info items: the build is fine without them. Word these as "suggestions". */
  suggestions: number;
  /** checklist rows done and in total. `score` is exactly done / total, so show "8 of 9" wherever a number is needed. */
  done: number;
  total: number;
  /** ready-made one-liner for the pill, to show verbatim: "Nothing here yet, 1 issue", "2 issues", "Complete, 1 suggestion", "Complete". Has the word "issue" whenever issueCount > 0, and "Complete" (never "issue") when it is 0. */
  status: string;
}

export interface ChecklistItem {
  id: string;
  /** e.g. "Play and cue on every deck" */
  label: string;
  done: boolean;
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
