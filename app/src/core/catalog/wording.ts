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
};

function fixOf(type: string, key: string): Fix | undefined { return FIXES[`${type}.${key}`] ?? FIXES[`*.${key}`]; }

/** One setting with its wording fixed and a help text for certain. Returns the same object when nothing changes. */
export function wordParam(type: string, p: ParamDef): ParamDef {
  const fix = fixOf(type, p.key);
  let options = p.options;
  if (options?.some((o) => fixOf(type, `${p.key}=${o.value}`))) {
    options = options.map((o) => { const f = fixOf(type, `${p.key}=${o.value}`); return f ? { ...o, label: f.label ?? o.label, hint: f.hint ?? o.hint } : o; });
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
