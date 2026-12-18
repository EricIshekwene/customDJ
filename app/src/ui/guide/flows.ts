/**
 * Guided editing, as data: one flow per base, each a list of chapters.
 *
 * A chapter says which parts it covers (catalog module types), the one-line coaching sentence for that kind of
 * gear, the few options that matter most there (keys of the catalog's own ParamDefs, shown as large picture
 * tiles), where the camera should look, and what "done" means. Nothing here is a control: Chapters.tsx renders it.
 *
 * Rules the data follows:
 *  - a flow only asks about things that belong on that kind of gear (a turntable is never asked about decks,
 *    mixers or controllers: it has one implicit deck);
 *  - option keys that a part does not have (or that are hidden by `visibleIf`) are skipped, so the catalog can
 *    change without breaking a flow;
 *  - a build started from a real unit keeps the flow of its base, with the chapters that exist on that unit.
 */
import type { BaseKind, Params } from '../../core/types';
import { JOG_GUIDE_CHOICES } from '../../core/catalog/deck/jog';

export type ChapterWidget = 'decks' | 'channels' | 'sockets' | 'addon-kind' | 'body' | 'finish' | 'engraving';

/** The three parts of the Build step, shown as groups in the chapter rail. */
export type ChapterGroup = 'shape' | 'parts' | 'style';
export const GROUP_LABEL: Record<ChapterGroup, string> = { shape: 'Shape', parts: 'Parts', style: 'Style' };

export interface ChapterAdd {
  /** catalog module type to offer when the chapter has none of it */
  type: string;
  label: string;
  hint: string;
  params?: Params;
  /** one per deck that is on the board (deck parts) */
  perDeck?: boolean;
}

export interface ChapterDef {
  id: string;
  /** plain title, also the label in the chapter nav */
  title: string;
  /** which part of the Build step it belongs to (missing = 'parts') */
  group?: ChapterGroup;
  /** one coaching sentence written for this kind of gear */
  coach: string;
  /** module types the chapter covers: these get the camera and the highlight */
  types: string[];
  /** the few choices that matter most, per module type: keys of that part's ParamDefs, in order */
  choices: Record<string, string[]>;
  /** the camera goes to these types only (default: every type the chapter covers) */
  view?: string[];
  /** camera: `orbit` drifts slowly (choosing looks), `face` looks at a wall, `whole` keeps the whole unit in view */
  focus: { orbit?: boolean; face?: 'top' | 'front' | 'rear'; pad?: number; whole?: boolean };
  /** a tailored block above the options (deck count, channel count, sockets, what an add-on does) */
  widget?: ChapterWidget;
  /** parts to offer when the board has none for this chapter */
  add?: ChapterAdd[];
  /** what "done" means: the parts are on the board, or the person has been through the chapter */
  done: 'has-part' | 'visited';
  /** the same in words, shown under the options */
  doneText: string;
}

export interface FlowDef {
  base: BaseKind;
  /** what the Base step says the guide will walk through */
  promise: string;
  chapters: ChapterDef[];
}

const turntable: FlowDef = {
  base: 'turntable',
  promise: 'We walk you through the platter, the tonearm, speed and pitch, the start button and the sockets.',
  chapters: [
    {
      id: 'platter', title: 'Platter', coach: 'The plate your record spins on. Pick its size and how the motor turns it.',
      types: ['platter'], choices: { platter: ['size', 'drive', 'mat', 'strobe'] },
      focus: { orbit: true, pad: 30 }, done: 'has-part', doneText: 'Done when the platter is the size and drive you want.',
      add: [{ type: 'platter', label: 'Add a record platter', hint: 'The spinning plate a record sits on.' }],
    },
    {
      id: 'tonearm', title: 'Tonearm', coach: 'The arm that carries the needle. Its shape changes how it tracks and how well it holds a scratch.',
      types: ['tonearm'], choices: { tonearm: ['shape', 'cartridge', 'length', 'cueLever'] },
      focus: { orbit: true, pad: 30 }, done: 'has-part', doneText: 'Done when the arm and the cartridge suit how you play.',
      add: [{ type: 'tonearm', label: 'Add a tonearm', hint: 'The arm that carries the needle across the record.' }],
    },
    {
      id: 'speed', title: 'Speed and pitch', coach: 'Choose the record speeds, and how far the pitch fader can bend them to match another record.',
      types: ['tempo', 'platter'], view: ['tempo'], choices: { platter: ['buttons'], tempo: ['travel', 'detent', 'rangeButton', 'reset'] },
      focus: { pad: 60 }, done: 'has-part', doneText: 'Done when the speeds you play are there and the pitch fader feels right.',
      add: [{ type: 'tempo', label: 'Add a pitch fader', hint: 'Slides the speed up or down to match another record.' }],
    },
    {
      id: 'start', title: 'Start, stop and extras', coach: 'The button under your left hand, and the small things that make a turntable easy to live with.',
      types: ['platter', 'tonearm'],
      choices: { platter: ['startShape', 'targetLight', 'adaptor', 'record'], tonearm: ['counterweight', 'antiSkate', 'heightRing'] },
      focus: { pad: 20 }, done: 'visited', doneText: 'Done when you have looked through the extras.',
    },
    {
      id: 'sockets', title: 'Sockets', coach: 'What is on the back: how the sound gets out and how it gets power.',
      types: [], choices: {}, widget: 'sockets', focus: { face: 'rear' }, done: 'visited',
      doneText: 'Done when the back has the sockets your setup needs.',
    },
  ],
};

const controller: FlowDef = {
  base: 'controller',
  promise: 'We walk you through the decks, the jog wheels, transport, pads, loops, the mixer, effects and browsing.',
  chapters: [
    {
      id: 'decks', title: 'Decks', coach: 'How many tracks do you want to play at once, and should the right side mirror the left?',
      types: [], choices: {}, widget: 'decks', focus: { whole: true }, done: 'has-part',
      doneText: 'Done when the board has the number of decks you play.',
    },
    {
      id: 'jogs', title: 'Platters and jogs', coach: 'The wheel under your hand. Bigger feels closer to vinyl, smaller leaves room for everything else.',
      types: ['jog', 'platter'], choices: { jog: [...JOG_GUIDE_CHOICES], platter: ['size', 'drive', 'mat'] },
      focus: { orbit: true }, done: 'has-part', doneText: 'Done when each deck has the wheel you want.',
      add: [{ type: 'jog', label: 'Add a jog wheel', hint: 'One on every deck: nudge, scratch and spin back.', perDeck: true }],
    },
    {
      id: 'transport', title: 'Transport', coach: 'Play, cue and the tempo fader: the controls you hit without looking.',
      types: ['transport', 'tempo'], choices: { transport: ['style', 'arrangement', 'sync', 'shift'], tempo: ['travel', 'orientation', 'keylock'] },
      focus: {}, done: 'has-part', doneText: 'Done when play and cue sit where your thumb expects them.',
      add: [{ type: 'transport', label: 'Add play and cue', hint: 'The two buttons every deck needs.', perDeck: true }],
    },
    {
      id: 'pads', title: 'Pads', coach: 'Pads fire hot cues, loops and samples. Choose how many and how they light up.',
      types: ['pads'], choices: { pads: ['grid', 'padSize', 'led', 'material', 'modes'] },
      focus: { orbit: true }, done: 'has-part', doneText: 'Done when the pad grid fits how you perform.',
      add: [{ type: 'pads', label: 'Add performance pads', hint: 'A pad grid on every deck.', perDeck: true }],
    },
    {
      id: 'loops', title: 'Loops and cues', coach: 'Catch a loop, jump back to a cue point. Keep these close to the pads.',
      types: ['loop', 'hotcues', 'stems'], choices: { loop: ['variant', 'halfDouble', 'beatJump'], hotcues: ['count', 'rows', 'colours'], stems: ['variant', 'arrangement'] },
      focus: {}, done: 'has-part', doneText: 'Done when looping feels quick.',
      add: [
        { type: 'loop', label: 'Add loop controls', hint: 'Set a loop, then halve or double it.', perDeck: true },
        { type: 'hotcues', label: 'Add hot cue buttons', hint: 'Jump straight to a marked point.', perDeck: true },
      ],
    },
    {
      id: 'mixer', title: 'Mixer', coach: 'The middle of the board: one strip per channel, with EQ on top and the fader at the bottom.',
      types: ['channel-strip', 'crossfader', 'knob-bank', 'fader-bank', 'encoder-bank', 'master', 'headphones', 'master-meter'],
      choices: {
        'channel-strip': ['eq', 'level', 'travel', 'filter', 'meter'], 'knob-bank': ['size', 'cap', 'ledRing'], 'encoder-bank': ['size', 'cap', 'ledRing'],
        'fader-bank': ['travel', 'cap', 'scale'], crossfader: ['travel', 'cap', 'curve'], master: ['booth', 'phonesMix', 'meter'], headphones: ['mix', 'split'],
      },
      widget: 'channels', focus: { orbit: true }, done: 'has-part', doneText: 'Done when every channel has the EQ and fader you want.',
    },
    {
      id: 'fx', title: 'Effects', coach: 'Echo, reverb and filters to colour the mix. Pick the style you can play without thinking.',
      types: ['fx-unit', 'fx-paddles', 'xy-pad'],
      choices: { 'fx-unit': ['variant', 'screen', 'paddles', 'padSize', 'knobCap'], 'fx-paddles': ['count', 'size', 'display', 'depth'], 'xy-pad': ['size', 'surface', 'hold'] },
      focus: { orbit: true }, done: 'visited', doneText: 'Done when you have effects, or decided to leave them to the software.',
      add: [{ type: 'fx-unit', label: 'Add an effects unit', hint: 'Knobs, paddles or a touch pad for effects.' }],
    },
    {
      id: 'browse', title: 'Browse and screens', coach: 'Find the next track without touching the laptop, and see what is playing.',
      types: ['browse', 'main-display', 'deck-display', 'text-display', 'search'],
      choices: {
        browse: ['loads', 'size', 'back', 'ledRing'], 'main-display': ['size', 'touch', 'content'], 'deck-display': ['size', 'touch', 'content'],
        'text-display': ['lines', 'width', 'shows', 'glow'], search: ['strip', 'trackButtons'],
      },
      focus: {}, done: 'visited', doneText: 'Done when you can load a track from the board.',
      add: [
        { type: 'browse', label: 'Add browse and load', hint: 'A knob to scroll your library and buttons to load.' },
        { type: 'main-display', label: 'Add a main screen', hint: 'Shows your library and the waveforms.' },
      ],
    },
  ],
};

const mixer: FlowDef = {
  base: 'mixer',
  promise: 'We walk you through the channels, EQ and filters, the faders, effects, the master section and the microphone.',
  chapters: [
    {
      id: 'channels', title: 'Channels', coach: 'One channel for every player or turntable you plug in. Two for a battle setup, four for a club booth.',
      types: ['channel-strip'], choices: { 'channel-strip': ['width', 'inputSelect'] }, widget: 'channels',
      focus: {}, done: 'has-part', doneText: 'Done when there is a channel for everything you plug in.',
    },
    {
      id: 'eq', title: 'EQ and filters', coach: 'The knobs at the top of each channel. They shape the sound and carve room for the next track.',
      types: ['channel-strip', 'knob-bank'], choices: { 'channel-strip': ['eq', 'trim', 'filter', 'filterRing', 'knobCap'], 'knob-bank': ['size', 'cap', 'ledRing'] },
      focus: { orbit: true }, done: 'has-part', doneText: 'Done when each channel has the EQ you mix with.',
    },
    {
      id: 'faders', title: 'Faders and crossfader', coach: 'Channel faders set the level. The crossfader cuts between two sides: scratch DJs want it short and light.',
      types: ['channel-strip', 'crossfader', 'fader-bank'],
      choices: { 'channel-strip': ['level', 'travel', 'faderTech', 'meter', 'xfAssign'], crossfader: ['travel', 'tech', 'cap', 'curve', 'reverse'], 'fader-bank': ['travel', 'cap'] },
      focus: {}, done: 'has-part', doneText: 'Done when the faders are the length and feel you like.',
      add: [{ type: 'crossfader', label: 'Add a crossfader', hint: 'Cuts between the left and right side.' }],
    },
    {
      id: 'fx', title: 'Effects', coach: 'Built-in effects save you carrying a second box. Choose how you want to trigger them.',
      types: ['fx-unit', 'fx-paddles', 'xy-pad'],
      choices: { 'fx-unit': ['variant', 'screen', 'paddles', 'padSize'], 'fx-paddles': ['count', 'size', 'display', 'depth'], 'channel-strip': ['fxAssign'], 'xy-pad': ['size', 'surface', 'hold'] },
      focus: { orbit: true }, done: 'visited', doneText: 'Done when you have effects, or decided to mix without them.',
      add: [{ type: 'fx-unit', label: 'Add an effects unit', hint: 'Knobs, paddles or a touch pad for effects.' }],
    },
    {
      id: 'master', title: 'Master, booth and headphones', coach: 'The room level, the booth speakers beside you, and what you hear in your headphones.',
      types: ['master', 'headphones', 'master-meter'],
      choices: { master: ['layout', 'booth', 'phonesMix', 'masterCue', 'meter'], headphones: ['mix', 'split', 'layout', 'knobSize'], 'master-meter': ['segments', 'orientation'] },
      focus: { orbit: true }, done: 'has-part', doneText: 'Done when you can set the room, the booth and your headphones.',
      add: [{ type: 'master', label: 'Add master and headphones', hint: 'Master level, booth level and headphone controls.' }],
    },
    {
      id: 'mic', title: 'Microphone', coach: 'For the MC, or for you. One knob is enough for announcements.',
      types: ['mic'], choices: { mic: ['mics', 'eq', 'onButton', 'layout'] },
      focus: { orbit: true }, done: 'visited', doneText: 'Done when the microphone has what your night needs, or none at all.',
      add: [{ type: 'mic', label: 'Add a microphone section', hint: 'Level, tone and an on button.' }],
    },
  ],
};

const player: FlowDef = {
  base: 'player',
  promise: 'We walk you through the screen, the jog wheel, transport, cues and loops, tempo, and media and browsing.',
  chapters: [
    {
      id: 'screen', title: 'Screen', coach: 'A player lives by its screen: waveform, track list and time left.',
      types: ['deck-display', 'main-display'], choices: { 'deck-display': ['size', 'touch', 'content'], 'main-display': ['size', 'touch', 'content'] },
      focus: { orbit: true }, done: 'has-part', doneText: 'Done when you can read the screen from where you stand.',
      add: [{ type: 'deck-display', label: 'Add a screen', hint: 'Shows the waveform and the track.' }],
    },
    {
      id: 'jog', title: 'Jog', coach: 'The big wheel in the middle. Club players use a wide one you can nudge with a fingertip.',
      types: ['jog'], choices: { jog: [...JOG_GUIDE_CHOICES] },
      focus: { orbit: true }, done: 'has-part', doneText: 'Done when the wheel is the size and feel you want.',
      add: [{ type: 'jog', label: 'Add a jog wheel', hint: 'Nudge, scratch and spin back.' }],
    },
    {
      id: 'transport', title: 'Transport', coach: 'Play and cue, bottom left, where every club player has them.',
      types: ['transport'], choices: { transport: ['style', 'arrangement', 'sync', 'shift'] },
      focus: {}, done: 'has-part', doneText: 'Done when play and cue feel right under your thumb.',
      add: [{ type: 'transport', label: 'Add play and cue', hint: 'The two buttons every player needs.' }],
    },
    {
      id: 'cues', title: 'Cues and loops', coach: 'Hot cues jump to a marked point. Loops hold a phrase while you mix out.',
      types: ['hotcues', 'loop', 'pads'], choices: { hotcues: ['count', 'rows', 'colours', 'callButton'], loop: ['variant', 'halfDouble', 'beatJump'], pads: ['grid', 'padSize', 'led'] },
      focus: { orbit: true }, done: 'visited', doneText: 'Done when your cues and loops are one press away.',
      add: [
        { type: 'hotcues', label: 'Add hot cue buttons', hint: 'Jump straight to a marked point.' },
        { type: 'loop', label: 'Add loop controls', hint: 'Set a loop, then halve or double it.' },
      ],
    },
    {
      id: 'tempo', title: 'Tempo', coach: 'A long fader makes small speed changes easy when you beatmatch by ear.',
      types: ['tempo'], choices: { tempo: ['travel', 'tech', 'rangeButton', 'keylock', 'reset'] },
      focus: {}, done: 'has-part', doneText: 'Done when the fader is long enough for how you beatmatch.',
      add: [{ type: 'tempo', label: 'Add a tempo fader', hint: 'Speeds the track up or slows it down.' }],
    },
    {
      id: 'media', title: 'Media and browse', coach: 'Scroll your music, load a track and skip through it.',
      types: ['browse', 'search', 'media-slot'],
      choices: { browse: ['loads', 'size', 'back', 'view'], search: ['strip', 'trackButtons', 'searchButtons', 'load'], 'media-slot': ['media', 'count', 'light'] },
      focus: {}, done: 'visited', doneText: 'Done when you can find and load a track on the player itself.',
      add: [
        { type: 'browse', label: 'Add browse and load', hint: 'A knob to scroll your library.' },
        { type: 'search', label: 'Add track navigation', hint: 'Skip tracks and search through one.' },
      ],
    },
  ],
};

const addon: FlowDef = {
  base: 'addon',
  promise: 'We ask what it should do, then walk you through the grid size and the extras.',
  chapters: [
    {
      id: 'kind', title: 'What it does', coach: 'An add-on does one job well. Pick what yours carries: pads, faders, knobs or effects.',
      types: [], choices: {}, widget: 'addon-kind', focus: { whole: true }, done: 'has-part',
      doneText: 'Done when the board carries the kind of control you are missing.',
    },
    {
      id: 'grid', title: 'Grid size', coach: 'How many of each, in rows and columns. More controls means a bigger box.',
      types: ['button-grid', 'knob-bank', 'fader-bank', 'encoder-bank', 'pads'],
      choices: { 'button-grid': ['rows', 'cols', 'size'], 'knob-bank': ['rows', 'cols', 'size'], 'fader-bank': ['count', 'travel'], 'encoder-bank': ['rows', 'cols', 'size'], pads: ['grid', 'padSize'] },
      focus: {}, done: 'has-part', doneText: 'Done when there are enough controls for the job.',
    },
    {
      id: 'extras', title: 'Extras', coach: 'Feel, lights and the small touches.',
      types: ['button-grid', 'knob-bank', 'fader-bank', 'encoder-bank', 'xy-pad', 'fx-unit', 'pads'],
      choices: {
        'button-grid': ['style', 'led', 'velocity'], 'knob-bank': ['cap', 'ledRing', 'detent'], 'fader-bank': ['cap', 'buttons', 'scale'],
        'encoder-bank': ['cap', 'push', 'ledRing'], 'xy-pad': ['size', 'surface', 'hold'], 'fx-unit': ['variant', 'screen'], pads: ['led', 'material'],
      },
      focus: { orbit: true }, done: 'visited', doneText: 'Done when it feels and lights up the way you like.',
    },
  ],
};

/* ------------------------------------------------------------------ */
/* Round 8: one Build step. Body first, Finish and Engraving last.      */
/* ------------------------------------------------------------------ */

/** ids of the chapters every flow has */
export const BODY = 'body';
export const FINISH = 'finish';
export const ENGRAVING = 'engraving';

/** The groups of the Body chapter. Their order and their words change with the kind of gear. */
export type BodyGroup = 'size' | 'slim' | 'tilt' | 'feet' | 'rear' | 'ends' | 'corners' | 'panels';

export interface BodyCopy {
  /** the coaching sentence of the Body chapter */
  coach: string;
  /** which group comes first for this kind of gear */
  order: BodyGroup[];
  /** title and one line per group, where the usual words do not fit this kind of gear */
  words: Partial<Record<BodyGroup, { title: string; hint: string }>>;
  /** the two ends of the thickness slider */
  slimEnds: [string, string];
}

const BODY_WORDS: Record<BodyGroup, { title: string; hint: string }> = {
  size: { title: 'Size', hint: 'How wide and how deep. The parts have to fit inside.' },
  slim: { title: 'How slim', hint: 'A slim body looks sharp and travels light. A chunky one has room for bigger sockets.' },
  tilt: { title: 'Tilt', hint: 'Slopes the whole unit: the back edge rises, the front edge stays on the table.' },
  feet: { title: 'Feet and legs', hint: 'What it stands on, and how far it sits off the table.' },
  rear: { title: 'Raised rear', hint: 'A taller band along the back, for a screen you can read from where you stand.' },
  ends: { title: 'Ends', hint: 'What finishes the left and right end of the body.' },
  corners: { title: 'Corners', hint: 'Seen from above: sharp like a rack unit, or soft like a toy.' },
  panels: { title: 'Panels', hint: 'The top can be one plate, or split into panels with seams, recessed or raised.' },
};

const BODY_COPY: Record<BaseKind, BodyCopy> = {
  controller: {
    coach: 'The shell everything sits in. Set how big it is, how slim, and how it stands on the table.',
    order: ['size', 'slim', 'tilt', 'feet', 'panels', 'ends', 'rear', 'corners'],
    words: { panels: { title: 'Panels', hint: 'Deck, mixer, deck: split the top into panels, sink the mixer or lift the decks.' } },
    slimEnds: ['Slim', 'Chunky'],
  },
  player: {
    coach: 'A player is a box with a screen you read from above. Start with its footprint and the raised screen band.',
    order: ['size', 'rear', 'tilt', 'slim', 'feet', 'ends', 'corners', 'panels'],
    words: {
      rear: { title: 'Raised screen band', hint: 'Club players carry the screen on a raised band at the back.' },
      feet: { title: 'Feet', hint: 'Tall feet clear the cables that run under a player in a booth.' },
    },
    slimEnds: ['Slim', 'Chunky'],
  },
  mixer: {
    coach: 'A mixer sits between two players, so its width is set by the channels. Choose the slant of the top and what is on its ends.',
    order: ['size', 'tilt', 'ends', 'slim', 'feet', 'panels', 'rear', 'corners'],
    words: {
      tilt: { title: 'Slanted top', hint: 'A few degrees toward you makes the far knobs easier to reach and read.' },
      ends: { title: 'Ends and rack ears', hint: 'Rails read as rack ears for a flight case. Handles make it easy to lift out.' },
      slim: { title: 'How deep the box is', hint: 'A battle mixer is tall and solid. A slim one drops into a bag.' },
    },
    slimEnds: ['Slim', 'Tall'],
  },
  turntable: {
    coach: 'The plinth is what keeps the needle steady. A thick, heavy one on soft feet shrugs off footsteps and bass.',
    order: ['slim', 'feet', 'size', 'corners', 'ends', 'tilt', 'panels', 'rear'],
    words: {
      slim: { title: 'Plinth thickness', hint: 'Thicker is heavier and steadier. Thin looks light but passes more rumble.' },
      feet: { title: 'Isolation feet', hint: 'Tall soft feet keep the bass in the room out of the needle.' },
      tilt: { title: 'Tilt', hint: 'A turntable plays level. Leave this flat unless it sits on a slanted stand.' },
      ends: { title: 'Ends', hint: 'Wood cheeks are the classic hi-fi look.' },
    },
    slimEnds: ['Thin plinth', 'Thick plinth'],
  },
  addon: {
    coach: 'A small box that lives beside your main gear. Set the angle it stands at first, then make it as small as the controls allow.',
    order: ['tilt', 'feet', 'size', 'slim', 'corners', 'ends', 'panels', 'rear'],
    words: {
      tilt: { title: 'Stand angle', hint: 'How far it leans toward you, like a small desk stand.' },
      feet: { title: 'Feet and stand legs', hint: 'Rear legs prop it up at the angle you set.' },
      size: { title: 'Size', hint: 'Small enough to sit above a deck. The controls have to fit inside.' },
    },
    slimEnds: ['Slim', 'Chunky'],
  },
};

/** The Body chapter's words and order for a kind of gear, every group filled in. */
export function bodyCopy(base: BaseKind): BodyCopy & { words: Record<BodyGroup, { title: string; hint: string }> } {
  const c = BODY_COPY[base] ?? BODY_COPY.controller;
  return { ...c, words: { ...BODY_WORDS, ...c.words } };
}

/** Settings that live in the Body chapter and in the Finish chapter (for goTo and the search palette). */
export const BODY_PARAMS: ReadonlySet<string> = new Set([
  'width', 'depth', 'size', 'height', 'slim', 'slimness', 'thickness', 'tilt', 'feet', 'feetHeight', 'legs', 'rearLegs',
  'rearRise', 'rearRiseDepth', 'rearRiseShape', 'endCaps', 'ends', 'sideCheeks', 'corner', 'corners', 'sections', 'panels',
]);
export const FINISH_PARAMS: ReadonlySet<string> = new Set([
  'material', 'finish', 'color', 'colour', 'faceMaterial', 'faceFinish', 'faceColor', 'skin', 'pattern', 'colorA', 'colorB', 'scale',
  'cheekColor', 'cheeks', 'capColor', 'buttonColor', 'padColor', 'legends', 'legendColor', 'accent', 'glow', 'dark', 'lighting',
]);

function bodyChapter(base: BaseKind): ChapterDef {
  return {
    id: BODY, title: 'Body', group: 'shape', coach: bodyCopy(base).coach, types: [], choices: {}, widget: 'body',
    focus: { whole: true }, done: 'visited', doneText: 'Done when the body is the size and shape you want.',
  };
}
const FINISH_CHAPTER: ChapterDef = {
  id: FINISH, title: 'Finish', group: 'style', coach: 'Materials, colours and light. Everything updates on the model as you choose.',
  types: [], choices: {}, widget: 'finish', focus: { whole: true }, done: 'visited', doneText: 'Done when it looks like yours.',
};
const ENGRAVING_CHAPTER: ChapterDef = {
  id: ENGRAVING, title: 'Engraving', group: 'style', coach: 'Sign your work. Pick a surface first, then type.',
  types: [], choices: {}, widget: 'engraving', focus: { whole: true }, done: 'visited', doneText: 'Done when it carries your name, or stays clean.',
};

/** A flow with the chapters every kind of gear shares: Body first, then its own part chapters, then Finish and Engraving. */
function withEnds(flow: FlowDef): FlowDef {
  return { ...flow, chapters: [bodyChapter(flow.base), ...flow.chapters.map((c) => ({ ...c, group: 'parts' as const })), FINISH_CHAPTER, ENGRAVING_CHAPTER] };
}

export const FLOWS: Record<BaseKind, FlowDef> = {
  controller: withEnds(controller), player: withEnds(player), mixer: withEnds(mixer), turntable: withEnds(turntable), addon: withEnds(addon),
};

/** The flow for a base. An unknown base (a future kind of gear) gets the controller flow rather than nothing. */
export function flowFor(base: BaseKind): FlowDef {
  return FLOWS[base] ?? controller;
}

/** What a catalog part is called on a kind of gear when its catalog name is written for another one. */
const PART_NAMES: Partial<Record<BaseKind, Record<string, string>>> = {
  turntable: { tempo: 'Pitch fader', platter: 'Platter' },
};
export function partName(base: BaseKind, type: string, fallback: string): string {
  return PART_NAMES[base]?.[type] ?? fallback;
}

/** id of the free-form list at the end of every flow */
export const ALL_PARTS = 'all';

/** Bases with one implicit deck: nothing keyed to decks is ever asked or shown there. */
export function singleDeck(base: BaseKind, deckCount: number): boolean {
  return base === 'turntable' || base === 'addon' || (base === 'player' && deckCount <= 1);
}
