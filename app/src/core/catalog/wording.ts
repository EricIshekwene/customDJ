/**
 * Round 8 wording pass. Two jobs, applied to every part when the catalog loads (`withWording`):
 *  1. every setting gets a one-line help text: a part file may leave `help` out and the plain default for that kind of
 *     setting is used (DEFAULT_HELP), so the editor never shows a bare control;
 *  2. words that only read right on one kind of gear, or that a beginner would not know, are replaced (FIXES). The
 *     catalog is shared by controllers, players, mixers, turntables and add-on units, so no text may say "controller"
 *     unless the part only exists on one.
 * Keys: `type.param` for a setting, `type.param=value` for one of its choices; `*` stands for every part.
 */
import type { ModuleDef, ParamDef } from '../types';

interface Fix { label?: string; help?: string; hint?: string }

/** help for settings whose part file gives none, by param key */
export const DEFAULT_HELP: Record<string, string> = {
  orientation: 'Which way it runs on the panel: up and down, or side to side.',
  size: 'How big it is. Bigger is easier to hit, smaller saves room.',
  legends: 'The small words or numbers printed by each control.',
  travelMm: 'How far the cap slides, in millimetres.',
  shape: 'The outline of the control.',
  layout: 'How the controls of this part are arranged.',
  arrangement: 'How the controls of this part are arranged.',
  rows: 'How the controls of this part are arranged.',
  knobSize: 'How big the knobs are. Smaller knobs save room, bigger ones are easier to grab.',
  width: 'How wide it is.',
  widthMm: 'The exact width in millimetres.',
  tech: 'What is inside the fader. The better kinds feel smoother and last longer.',
  faderTech: 'What is inside the fader. The better kinds feel smoother and last longer.',
  sizeMm: 'The exact size in millimetres.',
  knobMm: 'The exact width of the knob cap in millimetres.',
  diameter: 'The exact width from edge to edge, in millimetres.',
  w: 'The exact width in millimetres.',
  h: 'The exact height in millimetres.',
  stripMm: 'The exact length in millimetres.',
  lengthMm: 'The exact length in millimetres.',
  padMm: 'The exact size of each pad in millimetres.',
  diagonal: 'The exact size of the screen, measured corner to corner in inches.',
  depthMm: 'The exact depth in millimetres.',
  led: 'Whether it lights up, and in one colour or any colour.',
  ledRing: 'A ring of light around the knob that shows where it is set.',
  content: 'What the screen shows in the picture.',
  colours: 'One colour for all the lights, or a colour for each.',
  cap: 'The shape and material of the cap your fingers touch.',
  faderCap: 'The shape of the cap you slide.',
  variant: 'Which version of this part you get.',
  touch: 'A screen you can tap and swipe, like a phone.',
  tilt: 'Leans the screen up toward you, so it is easier to read.',
  surface: 'What the surface is made of and how it looks.',
  style: 'How it looks and how it feels under your finger.',
  feel: 'How the buttons feel when you press them.',
  startShape: 'The shape of the start and stop key.',
  segments: 'How many lights the meter has. More lights show the level in finer steps.',
  meterSegments: 'How many lights the meter has. More lights show the level in finer steps.',
  paddles: 'How many levers you get.',
  count: 'How many you get.',
  padSize: 'How big each pad is.',
  padShape: 'Square pads, or wider ones.',
  modeStyle: 'How the small keys above the pads look.',
  modeRowHeight: 'How tall the small keys above the pads are.',
  mics: 'How many microphones have their own controls here.',
  mat: 'What lies on the platter under the record.',
  material: 'What it is made of. It changes how it feels and how the light shows through.',
  lines: 'How many lines of text fit on the display.',
  level: 'What sets the volume of the channel: a sliding fader or a knob.',
  length: 'How long it is.',
  keyGap: 'The clear space between the keys, in millimetres.',
  bigKeyGap: 'The clear space above the big key, in millimetres.',
  buttonGap: 'The clear space between the fader and its button, in millimetres.',
  buttons: 'Whether each fader gets its own button.',
  grid: 'How many pads, in rows and columns.',
  glow: 'The colour the display lights up in.',
  frame: 'The border around the screen.',
  cueStyle: 'How many headphone listen buttons each channel gets.',
  aspect: 'How wide the screen is compared with its height.',
};

/** replacements: words that read wrong on some kinds of gear, or that a beginner would not know */
export const FIXES: Record<string, Fix> = {
  // tempo / pitch fader: must read right on a controller, a player and a record deck
  'tempo.travel': { label: 'Fader length', help: 'How far the cap slides. A longer fader makes small speed changes much easier.' },
  'tempo.travel=short': { hint: 'Saves space. Fine when the gear matches the speed for you, fiddly when you match it by ear.' },
  'tempo.travel=standard': { hint: 'The length most DJ gear uses.' },
  'tempo.travel=long': { hint: 'The length on club decks and record decks: very small speed steps are easy to hit.' },
  'tempo.travel=custom': { label: 'Any length', hint: 'Set the exact length yourself.' },
  'tempo.travelMm': { label: 'Exact length', help: 'How far the cap slides, in millimetres.' },
  'tempo.tech=carbon': { label: 'Basic', hint: 'The budget kind. It wears out sooner.' },
  'tempo.tech=conductive-plastic': { label: 'Smooth, long life', hint: 'The kind good DJ gear uses. Smooth, and it lasts.' },
  'tempo.tech=magnetic': { label: 'Magnetic', hint: 'Nothing touches inside, so nothing wears out. The most exact.' },
  'tempo.detent': { help: 'A click you can feel at normal speed. Easy to find, but many DJs prefer none, so small moves around the middle stay smooth.' },
  'tempo.orientation=vertical': { label: 'Up and down', hint: 'Pull toward you to speed up, as on every club deck and record deck.' },
  'tempo.orientation=horizontal': { label: 'Side to side', hint: 'Lies along the top edge. Saves depth on a small build.' },
  'tempo.rangeButton': { label: 'Speed range key', help: 'Switches how far the fader can change the speed: 6, 10 or 16 percent, or all the way.' },
  'tempo.keylock': { label: 'Key lock key', help: 'Keeps the song at the same musical pitch when you change its speed, so voices do not sound higher or lower.' },
  'tempo.pitchBend': { label: 'Nudge keys (− and +)', help: 'Hold one to slow down or speed up for a moment, like touching the side of a record.' },
  'tempo.reset': { label: 'Speed reset key', help: 'Jumps back to the normal speed of the track, wherever the fader is.' },
  // record platter and tonearm
  'platter.size=custom': { label: 'Any size', hint: 'Set the exact width yourself.' },
  'platter.buttons=start-33-45': { hint: 'What nearly every record deck has.' },
  'platter.drive=direct': { hint: 'The motor turns the platter itself. Quick to start and strong: what DJs use.' },
  'platter.mat=slipmat': { hint: 'Lets you hold the record still while the platter keeps turning. You need it to scratch and to start a track on the beat.' },
  'tonearm.length': { help: 'How long the arm is, from the point it turns on to the needle.' },
  'tonearm.length=230': { hint: 'The size on nearly every DJ record deck.' },
  'tonearm.antiSkate': { label: 'Side pull dial', help: 'A small dial that stops the arm pulling toward the middle of the record (often called anti-skate).' },
  'tonearm.heightRing': { help: 'A large ring around the base that raises or lowers the arm, so the needle sits flat on the record.' },
  'tonearm.cartridge': { label: 'Needle holder', help: 'The small part at the end of the arm that holds the needle (the cartridge).' },
  'tonearm.cartridge=headshell': { label: 'Removable holder', hint: 'Comes off with a twist, so you can fit any standard needle.' },
  'tonearm.cartridge=integrated': { label: 'One-piece plug-in', hint: 'Holder and needle in one body that plugs straight into the arm. Quick to swap.' },
  'tonearm.cartridge=none': { label: 'Empty holder', hint: 'Bring your own needle.' },
  // words that only fit a controller
  'jog.size=6in': { hint: 'The all-round size.' },
  'pads.grid=2x4': { hint: 'Eight pads in two rows: the most common layout.' },
  'pads.padSize=medium': { hint: 'The usual pad size.' },
  'master.layout=row': { hint: 'Knobs side by side along the top' },
  'mic.layout=row': { hint: 'Side by side. Use this on the front edge' },
  'fx-unit.variant=knobs': { hint: 'Three effect knobs with on buttons and a knob for the beat length' },
  'channel-strip.knobSize=pocket': { hint: '12 mm knobs and a small headphone key, for small gear' },
  'deck-display.size=7in': { hint: 'The size most gear that plays without a laptop uses.' },
  'single-fader.travel=100': { hint: 'A long fader for very fine speed changes' },
  // jargon
  '*.led=rgb': { label: 'Any colour' },
  '*.tech=carbon': { label: 'Basic', hint: 'The budget kind. It wears out sooner.' },
  '*.tech=conductive-plastic': { label: 'Smooth, long life', hint: 'The kind good DJ gear uses. Smooth, and it lasts.' },
  '*.tech=magnetic': { label: 'Magnetic', hint: 'Nothing touches inside, so nothing wears out. Made for scratching.' },
  '*.faderTech=carbon': { label: 'Basic', hint: 'The budget kind. It wears out sooner.' },
  '*.faderTech=conductive-plastic': { label: 'Smooth, long life', hint: 'The kind good DJ gear uses. Smooth, and it lasts.' },
  '*.faderTech=magnetic': { label: 'Magnetic', hint: 'Nothing touches inside, so nothing wears out. Made for scratching.' },
  'crossfader.reverse': { help: 'Swaps left and right, which some scratch DJs prefer.' },
  'channel-strip.eq=isolator': { label: 'Three big cut knobs', hint: 'Bigger knobs that can cut the highs, mids or lows to silence' },
  'channel-strip.trim': { label: 'Input level knob', help: 'Evens out quiet and loud tracks before the volume fader (often marked TRIM or GAIN).' },
  'channel-strip.cue': { label: 'Headphone listen button', help: 'Sends this channel to your headphones, so you can hear the next track before the room does.' },
  'channel-strip.fxAssign': { label: 'Effects button', help: 'Sends this channel to the effects section.' },
  'channel-strip.sends': { label: 'Effect amount knobs', help: 'Small knobs that set how much of this channel goes to an effect.' },
  'master.booth': { label: 'DJ speaker knob', help: 'A separate volume for the speakers beside you in the DJ booth.' },
  'master.masterCue': { label: 'Room listen button', help: 'Lets you hear in your headphones what the room is hearing.' },
  'mic.eq': { label: 'Two tone knobs', help: 'High and low tone knobs that keep a voice clear and free of rumble.' },
  'mic.onButton': { label: 'On and talk-over button', help: 'Turns the microphone on. Talk-over turns the music down while you speak.' },
  'headphones.mix': { label: 'Next track / room mix knob', help: 'Blends the track you are preparing with what the room hears, in your headphones.' },
  'headphones.split': { label: 'One ear each switch', help: 'Puts the next track in one ear and the room in the other.' },
  'hotcues.callButton': { label: 'Next saved spot button', help: 'Steps through the spots you saved in the track.' },
  'transport.sync': { help: 'Matches the speed and the beat to the other deck with one press.' },
  'media-slot.media': { help: 'What you plug in. Remember to count it under media slots in the Connect step.' },
  'socket.kind': { help: 'What plugs in here. Remember to add it in the Connect step too, so the sound card has the matching output or input.' },
  'single-meter.style=needle': { hint: 'A moving needle behind a small window, the classic hi-fi look' },
  // round 8 jargon sweep: LED, EQ and encoder read as plain words (the short form stays in brackets so search finds it)
  'channel-strip.eq': { label: 'Tone knobs (EQ)' },
  'master.meterSegments': { label: 'Meter lights' },
  'master-meter.segments': { label: 'Lights per side' },
  'master-meter.pitch': { label: 'Light spacing' },
  'single-meter.segments': { label: 'Lights' },
  'single-meter.pitch': { label: 'Light spacing' },
};

/**
 * Round 8 (user test R7-4): every choice has a one-line description. These are the ones a part file leaves out and
 * `defaultHint` cannot write by itself; keys as in FIXES. Short labels that were jargon are renamed in LABELS.
 */
export const HINTS: Record<string, string> = {
  // jog and platter
  'jog.slipmat=none': 'No mat: the top sits right on the wheel.',
  'jog.slipmat=custom': 'Pick any colour for the felt mat below.',
  'jog.weight=standard': 'The weight most wheels have.',
  'jog.rimFinish=auto': 'Silver, the way most wheels come.',
  'platter.rimFinish=auto': 'Silver, the way most platters come.',
  'jog.center=none': 'A plain top (the name older builds used).',
  'jog.center=lcd': 'A small round screen in a wide frame (the name older builds used).',
  'jog.center=led-marker': 'A small ring of lights (the name older builds used).',
  'jog.center=logo': 'A flat round badge (the name older builds used).',
  'jog.center=screen-round': 'A round screen right to its edge (the name older builds used).',
  // deck parts
  'pads.led=single': 'All the pads light up in one colour.',
  'pads.led=none': 'The pads stay dark. The cheapest choice.',
  'hotcues.colours=single': 'Every key lights up in the same colour.',
  'stems.arrangement=row': 'The keys sit side by side.',
  'stems.arrangement=column': 'The keys sit one above the other.',
  'stems.arrangement=2x2': 'Two rows of two keys.',
  'stems.colours=accent': 'Lit in the accent colour of your build.',
  'deck-display.size=5in': 'A small screen: room for the waveform, the time and the tempo.',
  'deck-display.aspect=16:9': 'Wide, like a phone turned on its side.',
  'search.strip=short': 'A short touch strip: slide a finger along it to jump through the track.',
  'deck-select.arrangement=row': 'The keys sit side by side.',
  'deck-select.arrangement=column': 'The keys sit one above the other.',
  // mixer parts
  'channel-strip.sends=0': 'No effect amount knobs.',
  'channel-strip.faderCap=line': 'The usual flat cap with a line across it.',
  'fader-bank.cap=line': 'The usual flat cap with a line across it.',
  'master.knobSize=standard': 'The usual size: 15 mm, and 18 mm for the main volume.',
  'mic.mics=1': 'Controls for one microphone.',
  'fx-unit.padSize=small': 'A 3.5 inch touch pad. Saves room.',
  'fx-unit.padSize=large': 'A 5 inch touch pad: room for big sweeps.',
  'browse.cap=aluminum': 'Cool, solid metal.',
  // single controls: what each job does
  'single-button.function=play': 'Starts and pauses the track.',
  'single-button.function=cue': 'Jumps back to your start point. Hold it to listen from there.',
  'single-button.function=sync': 'Matches the speed and the beat to the other deck with one press.',
  'single-button.function=shift': 'Hold it to give the other controls a second job.',
  'single-button.function=loop': 'Repeats the beat you are on until you press it again.',
  'single-button.function=load': 'Puts the track you picked onto this deck.',
  'single-button.function=back': 'Goes back one step in your music list.',
  'single-button.function=view': 'Switches what the screen shows.',
  'single-button.function=fx-on': 'Turns the effect on and off.',
  'single-button.function=mic-on': 'Turns the microphone on and off.',
  'single-button.function=headphone-cue': 'Sends this channel to your headphones, so you hear the next track before the room does.',
  'single-button.shape=rect': 'A rectangle with softly rounded corners.',
  'single-button.shape=round': 'A round button.',
  'single-button.shape=pill': 'A long button with round ends.',
  'button-grid.shape=square': 'Square keys with softly rounded corners.',
  'button-grid.shape=round': 'Round keys.',
  'single-pad.function=sampler': 'Plays a short sound: a horn, a drop, a jingle.',
  'single-pad.function=roll': 'Repeats a short slice of the beat for as long as you hold it.',
  'single-knob.function=filter': 'Turn one way to cut the lows, the other way to cut the highs. A quick sweep.',
  'single-knob.function=trim': 'Evens out quiet and loud tracks before the volume fader.',
  'single-knob.function=eq-hi': 'Turns the high sounds up or down: hi-hats and the shine on voices.',
  'single-knob.function=eq-mid': 'Turns the middle sounds up or down: voices and most instruments.',
  'single-knob.function=eq-low': 'Turns the bass and the kick drum up or down.',
  'single-knob.function=master': 'The volume of the whole mix going to the room.',
  'single-knob.function=booth': 'The volume of the speakers beside you in the DJ booth.',
  'single-knob.function=phones': 'How loud your headphones are.',
  'single-knob.function=phones-mix': 'Blends the next track with what the room hears, in your headphones.',
  'single-knob.function=mic': 'How loud the microphone is.',
  'single-knob.function=fx-depth': 'How strong the effect is.',
  'single-knob.function=fx-param': 'Changes one setting of the effect, such as its speed.',
  'single-knob.function=xfader-curve': 'How fast the crossfader brings a track in: smooth for mixing, sharp for scratching.',
  'single-encoder.function=browse': 'Turn to scroll through your music, push to pick a track.',
  'single-encoder.function=beatjump': 'Turn to jump forward or back by whole beats.',
  'single-encoder.function=fx-beats': 'Sets how long the effect lasts, in beats.',
  'single-encoder.function=fx-select': 'Turn to choose the effect.',
  'single-fader.function=channel': 'Sets how loud this channel is in the mix.',
  'single-fader.function=xfader': 'Fades from the decks on the left to the decks on the right.',
  'single-fader.function=tempo': 'Speeds the track up or slows it down.',
  'single-fader.function=master': 'The volume of the whole mix going to the room.',
  'single-fader.function=fx-depth': 'How strong the effect is.',
  'single-fader.cap=line': 'The usual flat cap of a channel fader.',
  'single-fader.cap=fat': 'A big cap that is easy to grab.',
  'single-fader.cap=slim': 'A thin cap that saves room.',
  'single-switch.function=input': 'Picks what plays on the channel: the computer, a record deck or another player.',
  'single-switch.function=xfader-assign': 'Puts the channel on the left or right side of the crossfader, or skips it.',
  'single-switch.function=xfader-reverse': 'Swaps the two sides of the crossfader.',
  'single-switch.function=fx-paddle': 'A spring lever: tap it for a quick effect, push it the other way to keep it on.',
  'single-switch.function=fx-select': 'Clicks through the effects.',
  'single-switch.function=tempo-range': 'Sets how far the tempo fader can change the speed.',
  'single-switch.function=vinyl': 'Switches the wheel between scratching and only nudging.',
  'single-strip.function=fx': 'Slide a finger along it to bend the effect.',
  'single-strip.function=pitch-bend': 'Slide to speed the track up or slow it down for a moment.',
  'single-strip.length=60': 'Short. Saves room.',
  'single-strip.length=100': 'The usual length.',
  'single-strip.length=140': 'Long, for finer moves.',
  'single-screen.function=custom': 'The track name, the time and the tempo.',
  'single-screen.function=main': 'The big screen: your music list and the track you are playing.',
  'single-screen.function=waveform': 'The shape of the track as it plays.',
  'single-screen.function=mixer': 'The levels and settings of the mixer.',
  'single-screen.function=fx': 'The effect you picked and its settings.',
  'single-screen.function=stems': 'The voice, drums and bass of the track, each on its own line.',
  'single-screen.size=4.3': 'Small: the tempo, the time and a waveform.',
  'single-screen.size=5': 'Room for the waveform and the track name.',
  'single-screen.size=7': 'The big screen of a player: your music list and the waveform.',
  'single-screen.shape=rect': 'An ordinary flat screen.',
  'single-meter.function=master': 'Shows how loud the whole mix is.',
  'single-meter.function=channel': 'Shows how loud one channel is.',
  'fader-bank.buttons=above': 'A button above each fader.',
  'xy-pad.size=wide': 'A wide pad: room for big sweeps.',
  'text-display.width=50': 'Room for about eight letters.',
  'fx-paddles.count=1': 'One lever for one effect.',
  'media-slot.media=usb': 'Plug in a USB stick with your music on it.',
  'media-slot.media=sd': 'A slot for a small memory card.',
  'media-slot.count=1': 'One slot.',
};

/** Choice names that were shorthand or jargon, renamed (keys as in FIXES). */
export const LABELS: Record<string, string> = {
  'single-button.function=fx-on': 'Effect on / off',
  'single-button.function=headphone-cue': 'Headphone listen',
  'single-knob.function=trim': 'Input level (trim)',
  'single-knob.function=booth': 'DJ speaker level',
  'single-knob.function=phones-mix': 'Headphone mix: next track and room',
  'single-knob.function=fx-depth': 'Effect amount',
  'single-knob.function=fx-param': 'Effect setting',
  'single-encoder.function=fx-beats': 'Effect length in beats',
  'single-encoder.function=fx-select': 'Effect choice',
  'single-fader.function=fx-depth': 'Effect amount',
  'single-switch.function=fx-paddle': 'Effect lever',
  'single-switch.function=fx-select': 'Effect choice',
  'single-switch.function=vinyl': 'Scratch mode',
  'single-strip.function=fx': 'Effect control',
  'single-screen.function=fx': 'Effects screen',
  'single-screen.function=stems': 'Track parts screen',
  'single-switch.style=paddle': 'Effect lever',
  'stems.variant=buttons-fx': 'Buttons + stem effect',
  'fx-unit.variant=beat-fx': 'Beat effects column',
  'loop.variant=encoder': 'Auto-loop knob',
  'channel-strip.eq=none': 'No tone knobs',
  'channel-strip.meter=5': '5 lights',
  'channel-strip.meter=10': '10 lights',
  'channel-strip.meter=15': '15 lights',
  'single-knob.function=eq-hi': 'Tone: highs (EQ)',
  'single-knob.function=eq-mid': 'Tone: mids (EQ)',
  'single-knob.function=eq-low': 'Tone: lows (EQ)',
  'single-meter.style=led': 'Row of lights',
  'knob-bank.role=eq': 'Channel tone (EQ)',
  'encoder-bank.role=eq': 'Channel tone (EQ)',
  'xy-pad.surface=grid': 'Grid of lights',
};

const COLOURS: Record<string, string> = { white: 'white', blue: 'blue', amber: 'amber', green: 'green', red: 'red', black: 'black', grey: 'grey' };

/** A plain hint for the choices every part shares (none, custom, colours, counts, directions, sizes, lights, caps). */
export function defaultHint(key: string, value: string, label: string): string | undefined {
  const c = COLOURS[value];
  if (c) {
    if (key === 'slipmat') return `A ${c} felt mat.`;
    if (key === 'slotLight') return `A thin ${c} line of light along the slot.`;
    if (key === 'ledColor') return `All the lights are ${c}.`;
    return `Glows ${c}.`;
  }
  const n = Number(value);
  if (value !== '' && Number.isFinite(n) && n > 0) {
    if (key === 'modeRow') return `${n} small keys above the pads that change what the pads do.`;
    if (key === 'segments' || key === 'meter') return `${n} lights show the level.`;
    if (key === 'meterSegments') return `${n} lights on each side show the level.`;
    if (key === 'positions') return `It clicks into ${n} positions.`;
    if (key === 'loads') return `Load keys for ${n} decks.`;
  }
  if (value === 'none') {
    if (key === 'legends') return 'No printed words.';
    if (key === 'buttons') return 'No buttons.';
    if (key === 'led' || key === 'ring' || key === 'slotLight') return 'No light.';
    if (key === 'meter') return 'No level lights.';
    return 'Leave it off.';
  }
  if (value === 'custom') return key === 'function' ? 'A job of your own: set it up in your DJ software and type its label below.' : 'Set the exact measurement yourself.';
  if (key === 'orientation') {
    if (value === 'vertical') return 'Runs toward you and away from you.';
    if (value === 'horizontal') return 'Runs from left to right.';
  }
  if (key === 'led' || key === 'colours') {
    if (value === 'single') return 'Lights up in one colour.';
    if (value === 'rgb') return 'Lights up in any colour you pick.';
  }
  if (key === 'cap') {
    if (value === 'soft-touch') return 'A soft, slightly rubbery coating that grips.';
    if (value === 'aluminum') return 'Cool, solid metal.';
  }
  if (/^(Standard|Normal)\b/.test(label) || value === 'standard') return 'The usual size.';
  if (/^(Small|Compact|Mini)\b/.test(label)) return 'Smaller. Saves room.';
  if (/^(Large|Big|Wide|Extra large)\b/.test(label)) return 'Bigger. Easier to use, takes more room.';
  return undefined;
}

function fixOf(type: string, key: string): Fix | undefined { return FIXES[`${type}.${key}`] ?? FIXES[`*.${key}`]; }
const hintOf = (type: string, key: string): string | undefined => HINTS[`${type}.${key}`] ?? HINTS[`*.${key}`];
const labelOf = (type: string, key: string): string | undefined => LABELS[`${type}.${key}`] ?? LABELS[`*.${key}`];

/** One setting with its wording fixed, a help text and a one-line description on every choice. Returns the same object when nothing changes. */
export function wordParam(type: string, p: ParamDef): ParamDef {
  const fix = fixOf(type, p.key);
  let options = p.options;
  if (options) {
    const next = options.map((o) => {
      const k = `${p.key}=${o.value}`;
      const f = fixOf(type, k);
      const label = f?.label ?? labelOf(type, k) ?? o.label;
      const hint = f?.hint ?? o.hint ?? hintOf(type, k) ?? defaultHint(p.key, String(o.value), label);
      return label === o.label && hint === o.hint ? o : { ...o, label, ...(hint ? { hint } : {}) };
    });
    if (next.some((o, i) => o !== options![i])) options = next;
  }
  const help = fix?.help ?? p.help ?? DEFAULT_HELP[p.key] ?? `Sets the ${p.label.charAt(0).toLowerCase()}${p.label.slice(1)}.`;
  const label = fix?.label ?? p.label;
  if (options === p.options && help === p.help && label === p.label) return p;
  return { ...p, label, help, ...(options ? { options } : {}) };
}

/** A part with every setting worded for beginners and for every kind of gear. Layout, defaults and keys are untouched. */
export function withWording(def: ModuleDef): ModuleDef {
  const params = def.params.map((p) => wordParam(def.type, p));
  return params.every((p, i) => p === def.params[i]) ? def : { ...def, params };
}
