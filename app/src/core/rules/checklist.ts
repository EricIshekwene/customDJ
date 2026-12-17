/**
 * CHECKLIST — the guided "what a complete build needs" list, in build order.
 * The list follows the PARTS on the build, not just the base it started from: a mixer that carries decks
 * gets the deck rows too, and a controller with no mixer section is told so.
 * Each item is DONE when its precondition holds and none of its rules reports an error or warning.
 * That keeps the checklist and the issue list telling the same story.
 *
 * Wording rules: every hint names a real place in the app. The steps are Base, Layout, Look, Engrave,
 * Connect and Review. Parts are added in the Layout step; power, sound card and sockets live in the Connect step.
 */
import type { BaseKind, ChecklistItem, Issue, ResolvedBuild } from '../types';
import { STEP_NAME, decksOf, decksOfIssue, isEmpty, listNums, stepOf } from './util';
import type { FixStep } from './util';

/** A checklist row plus the step of the app where it is fixed ('system' is the Connect step). */
export type RichChecklistItem = ChecklistItem;

interface HintContext { r: ResolvedBuild; /** decks named by the issues that keep the item open */ decks: number[] }

interface ItemSpec {
  id: string;
  label: string;
  level: ChecklistItem['level'];
  hint: string | ((c: HintContext) => string);
  step: FixStep;
  /** issues from these rule ids (error or warning) keep the item open */
  rules?: string[];
  /** every ERROR in this category keeps the item open (minus the rules owned by other items) */
  errorCategory?: Issue['category'];
  /** must also hold for the item to be done (e.g. "there is at least one deck") */
  pre?: (r: ResolvedBuild) => boolean;
}

const notEmpty = (r: ResolvedBuild): boolean => !isEmpty(r);
const hasDeck = (r: ResolvedBuild): boolean => decksOf(r).length > 0;
const anyResolved = (r: ResolvedBuild): boolean => r.modules.length > 0;

/** "deck 1" / "decks 1 and 2" / "each deck" */
const toDecks = (decks: number[]): string => (decks.length === 0 ? 'each deck' : `deck${decks.length === 1 ? '' : 's'} ${listNums(decks)}`);

const FIT: ItemSpec = {
  id: 'fit', label: 'Everything fits on the faceplate', level: 'required', errorCategory: 'fit', pre: anyResolved, step: 'layout',
  hint: 'In the Layout step, move parts so none overlap or hang off the edge, or tidy the layout.',
};
const SYSTEM: ItemSpec = {
  id: 'system', label: 'Power and connections add up', level: 'required', errorCategory: 'system', pre: notEmpty, step: 'system',
  hint: 'Open the Connect step and check the power source and the sockets.',
};

/** the three deck rows, shared by every build that carries decks */
function deckRows(pre: (r: ResolvedBuild) => boolean, single: boolean, jogOnly: boolean): ItemSpec[] {
  return [
    {
      id: 'play-cue', label: single ? 'Play and cue buttons' : 'Play and cue on every deck', level: 'required', rules: ['deck.play', 'deck.cue'], pre, step: 'layout',
      hint: ({ decks }) => (single ? 'Add play and cue buttons.' : `Add play and cue buttons to ${toDecks(decks)}.`),
    },
    {
      id: 'jog', label: jogOnly ? (single ? 'A jog wheel' : 'A jog wheel on every deck') : 'Jog or pitch control on every deck', level: 'recommended', rules: ['deck.nudge'], pre, step: 'layout',
      hint: ({ decks }) => (single ? 'Add a jog wheel to nudge, scratch and search.' : jogOnly ? `Add a jog wheel to ${toDecks(decks)}.` : `Add a jog wheel or pitch bend buttons to ${toDecks(decks)}.`),
    },
    {
      id: 'tempo', label: single ? 'Tempo control' : 'Tempo control on every deck', level: 'recommended', rules: ['deck.tempo'], pre, step: 'layout',
      hint: ({ decks }) => (single ? 'Add a tempo fader to match speeds by hand.' : `Add a tempo fader to ${toDecks(decks)}.`),
    },
  ];
}

function controllerSpecs(r: ResolvedBuild): ItemSpec[] {
  const noMixer = r.channels.length === 0 && !r.globalCaps.has('mix.crossfader');
  return [
    { id: 'decks', label: 'At least one deck', level: 'recommended', rules: ['controller.needs-deck'], pre: hasDeck, step: 'layout', hint: 'Add a deck part such as play and cue buttons or a jog wheel.' },
    ...deckRows(hasDeck, false, false),
    {
      id: 'blend', label: 'A way to blend decks', level: 'recommended', rules: ['mix.blend'], pre: hasDeck, step: 'layout',
      hint: noMixer ? 'This controller has no mixer section yet. Add a crossfader or a channel strip for each deck.' : 'Add a crossfader or a channel strip for each deck.',
    },
    { id: 'headphones', label: 'Headphone cue', level: 'recommended', rules: ['mix.headphone-cue', 'system.headphone-socket'], pre: hasDeck, step: 'layout', hint: 'Add cue buttons and a headphone level knob in the Layout step, and a headphone socket in the Connect step.' },
    { id: 'master', label: 'Master output', level: 'required', rules: ['system.master-out', 'mix.master-level'], pre: notEmpty, step: 'system', hint: 'Add a master level knob in the Layout step and a master output socket in the Connect step.' },
    FIT,
    SYSTEM,
  ];
}

function playerSpecs(r: ResolvedBuild): ItemSpec[] {
  const single = decksOf(r).length <= 1;
  return [
    ...deckRows(notEmpty, single, true),
    { id: 'display', label: 'A screen to see your track', level: 'required', rules: ['standalone.display'], pre: notEmpty, step: 'layout', hint: 'Add a deck screen or a main screen.' },
    { id: 'browse', label: 'A way to choose tracks', level: 'required', rules: ['standalone.browse'], pre: notEmpty, step: 'layout', hint: 'Add a browse knob, or make a screen a touch screen.' },
    { id: 'media', label: 'Somewhere to plug in your music', level: 'required', rules: ['standalone.media'], pre: notEmpty, step: 'system', hint: 'Add a USB or SD media slot in the Connect step.' },
    { id: 'audio', label: 'Audio output', level: 'required', rules: ['standalone.audio', 'system.master-out'], pre: notEmpty, step: 'system', hint: 'Add a sound card and a master output socket in the Connect step.' },
    FIT,
    SYSTEM,
  ];
}

function mixerSpecs(r: ResolvedBuild): ItemSpec[] {
  // a mixer that carries decks is an all-in-one: it has to pass the same deck rows as a controller
  const decks = r.decks.length > 0 ? deckRows(hasDeck, false, false) : [];
  return [
    { id: 'channels', label: 'At least one channel', level: 'required', rules: ['mixer.channels'], pre: (b) => b.channels.length >= 1, step: 'layout', hint: 'Add a channel strip for each sound source.' },
    { id: 'trim', label: 'Gain trim on every channel', level: 'recommended', rules: ['mixer.trim'], pre: (b) => b.channels.length >= 1, step: 'layout', hint: 'Turn on the trim knob in each channel strip.' },
    ...decks,
    { id: 'master', label: 'Master level', level: 'required', rules: ['mix.master-level'], pre: notEmpty, step: 'layout', hint: 'Add a master level knob.' },
    { id: 'headphones', label: 'Headphone cue', level: 'recommended', rules: ['mixer.cue', 'mix.headphone-level', 'system.headphone-socket'], pre: (b) => b.channels.length >= 1, step: 'layout', hint: 'Add cue buttons and a headphone level knob in the Layout step, and a headphone socket in the Connect step.' },
    { id: 'io', label: 'Inputs and outputs', level: 'required', rules: ['system.master-out', 'system.inputs-no-audio-in', 'system.inputs-no-channels'], pre: notEmpty, step: 'system', hint: 'Open the Connect step and check the sound card, the master output and the inputs.' },
    FIT,
    SYSTEM,
  ];
}

function turntableSpecs(): ItemSpec[] {
  return [
    { id: 'platter', label: 'A platter to spin the record', level: 'required', rules: ['tt.platter'], pre: notEmpty, step: 'layout', hint: 'Add a record platter in the Layout step.' },
    { id: 'tonearm', label: 'A tonearm to read the record', level: 'required', rules: ['tt.tonearm'], pre: notEmpty, step: 'layout', hint: 'Add a tonearm in the Layout step.' },
    { id: 'start', label: 'A start and stop button', level: 'required', rules: ['tt.start'], pre: notEmpty, step: 'layout', hint: 'Turn on the buttons of the platter, or add a start and stop button.' },
    { id: 'speed', label: 'Speed or pitch control', level: 'recommended', rules: ['tt.speed'], pre: notEmpty, step: 'layout', hint: 'Add 33 and 45 buttons to the platter, or a pitch fader.' },
    { id: 'audio', label: 'Sound output', level: 'required', rules: ['tt.output', 'system.master-out'], pre: notEmpty, step: 'system', hint: 'Add a phono and line output in the Connect step.' },
    FIT,
    SYSTEM,
  ];
}

function addonSpecs(): ItemSpec[] {
  return [
    { id: 'controls', label: 'At least one control', level: 'required', rules: ['addon.control'], pre: notEmpty, step: 'layout', hint: 'Add a button grid, a bank of knobs or a row of faders in the Layout step.' },
    { id: 'connection', label: 'A way to connect', level: 'required', rules: ['addon.connection'], pre: notEmpty, step: 'system', hint: 'Add a USB port in the Connect step.' },
    FIT,
    SYSTEM,
  ];
}

const SPECS: Record<BaseKind, (r: ResolvedBuild) => ItemSpec[]> = {
  controller: controllerSpecs, player: playerSpecs, mixer: mixerSpecs, turntable: turntableSpecs, addon: addonSpecs,
};

export function buildChecklist(r: ResolvedBuild, issues: Issue[]): RichChecklistItem[] {
  const specs = (SPECS[r.build.base] ?? controllerSpecs)(r);
  // rule ids owned by a specific item (so the catch-all "fit" and "system" items do not double count them)
  const owned = new Set(specs.flatMap((s) => s.rules ?? []));
  return specs.map((spec): RichChecklistItem => {
    const blocking = issues.filter((i) => {
      if (i.severity === 'info') return false;
      // a required row is only held open by something that stops the build working (an error): a warning never marks
      // an essential as missing while the headline says the build is playable
      if (spec.rules?.includes(i.ruleId)) return spec.level === 'recommended' || i.severity === 'error';
      return spec.errorCategory !== undefined && i.category === spec.errorCategory && i.severity === 'error' && !owned.has(i.ruleId);
    });
    const done = (spec.pre ? spec.pre(r) : true) && blocking.length === 0;
    const decks = [...new Set(blocking.flatMap((i) => decksOfIssue(i)))].sort((a, b) => a - b);
    let hint = typeof spec.hint === 'string' ? spec.hint : spec.hint({ r, decks });
    let step = spec.step;
    // the catch-all rows say what is actually wrong and where to fix it, not "check everything"
    if (spec.errorCategory !== undefined && blocking.length > 0) {
      step = stepOf(blocking[0]);
      const more = blocking.length - 1;
      hint = `${blocking[0].title}${more > 0 ? `, and ${more} more` : ''}. Fix ${more > 0 ? 'them' : 'it'} in the ${STEP_NAME[step]} step.`;
    }
    const item: RichChecklistItem = { id: spec.id, label: spec.label, done, hint, level: spec.level, step };
    const fix = done ? undefined : blocking.find((i) => i.fix)?.fix;
    if (fix) item.fix = fix;
    return item;
  });
}

/** How far along the checklist is: the ONE measure of completeness. Show it as "8 of 9". */
export function checklistProgress(items: ChecklistItem[]): { done: number; total: number } {
  return { done: items.filter((i) => i.done).length, total: items.length };
}

/**
 * 0..100 for the progress ring: the share of checklist rows that are done, every row counting the same.
 * "8 of 9" is always 89, so the ring and the checklist can never disagree.
 */
export function checklistScore(items: ChecklistItem[]): number {
  const { done, total } = checklistProgress(items);
  return total === 0 ? 0 : Math.round((done / total) * 100);
}
