/**
 * CHECKLIST — the guided "what a complete build needs" list, in build order.
 * The list follows the PARTS on the build, not just the base it started from: a mixer that carries decks
 * gets the deck rows too, and a controller with no mixer section is told so.
 * A row is ticked only when it is true (see ChecklistState). An error or warning from one of its rules means it is
 * missing; a suggestion from them means "optional, not fitted". Rows that do not apply to the parts on the build are
 * left out, so the checklist and the issue list always tell the same story.
 *
 * Wording rules: every hint names a real place in the app. The steps are Base, Layout, Look, Engrave,
 * Connect and Review. Parts are added in the Layout step; power, sound card and sockets live in the Connect step.
 */
import type { BaseKind, ChecklistItem, Issue, ResolvedBuild } from '../types';
import { deckDuties, strictness } from './policy';
import { STEP_NAME, decksOf, decksOfIssue, isEmpty, listNums, stepOf } from './util';
import type { FixStep } from './util';

/**
 * The three honest states of a row (user test N19):
 *   'done'     the thing the label says is TRUE of this build. Only these rows are ticked and counted.
 *   'missing'  an error or a warning says it is not there. The build never reads "Complete" while a row is missing.
 *   'optional' it is not fitted, and on this build that is allowed (a suggestion says so). Shown grey with `note`
 *              ("Optional, not fitted"), never ticked, never counted: the count reads "7 of 9".
 * `done` is kept for old readers and is exactly `state === 'done'`.
 */
export type ChecklistState = 'done' | 'missing' | 'optional';
export const OPTIONAL_NOTE = 'Optional, not fitted';

/** A checklist row plus its state and the step of the app where it is fixed ('system' is the Connect step). */
export interface RichChecklistItem extends ChecklistItem {
  state: ChecklistState;
  /** only on an optional row: the words to show beside the label */
  note?: string;
}

interface HintContext { r: ResolvedBuild; /** decks named by the issues that keep the item open */ decks: number[] }

interface ItemSpec {
  id: string;
  label: string;
  level: ChecklistItem['level'];
  hint: string | ((c: HintContext) => string);
  step: FixStep;
  /** an error or warning from these rules means the row is missing; a suggestion from them means optional, not fitted */
  rules?: string[];
  /** rules of this row whose suggestion says nothing about the row (one channel is still "at least one channel") */
  notesOnly?: string[];
  /** every error or warning in this category keeps the item open (minus the rules owned by other items) */
  errorCategory?: Issue['category'];
  /** must also hold for the item to be done (e.g. "there is at least one deck") */
  pre?: (r: ResolvedBuild) => boolean;
  /** the part type this row is about: of the fixes on the open items, the one that adds this part is the row's fix */
  part?: string;
}

const notEmpty = (r: ResolvedBuild): boolean => !isEmpty(r);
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

/**
 * The deck rows. They are in the list only when the build has decks the deck rules look at (`deckDuties`), so a row
 * is never ticked for a deck that is not there. The jog and tempo rows need a deck that can play.
 */
function deckRows(r: ResolvedBuild, single: boolean, jogOnly: boolean, guide = false): ItemSpec[] {
  const duties = deckDuties(r);
  const any = duties.start.length + duties.soft.length + duties.steer.length > 0;
  // `guide`: the build has no deck yet and that is already an issue (an empty build, a beginner's controller with no
  // deck), so the rows are shown as the to-do list they are: missing, never ticked
  if (!any && !guide) return [];
  const pre = any ? undefined : () => false;
  const rows: ItemSpec[] = [
    {
      id: 'play-cue', label: single ? 'Play and cue buttons' : 'Play and cue on every deck', level: 'required', rules: ['deck.play', 'deck.cue'], pre, step: 'layout',
      hint: ({ decks }) => (single ? 'Add play and cue buttons.' : `Add play and cue buttons to ${toDecks(decks)}.`),
    },
  ];
  if (any && duties.steer.length === 0 && duties.start.length === 0) return rows;
  rows.push(
    {
      id: 'jog', label: jogOnly ? (single ? 'A jog wheel' : 'A jog wheel on every deck') : 'Jog or pitch bend on every deck', level: 'recommended', rules: ['deck.nudge'], part: 'jog', pre, step: 'layout',
      hint: ({ decks }) => (single ? 'Add a jog wheel to nudge, scratch and search.' : jogOnly ? `Add a jog wheel to ${toDecks(decks)}.` : `Add a jog wheel or pitch bend buttons to ${toDecks(decks)}.`),
    },
    {
      id: 'tempo', label: single ? 'Tempo control' : 'Tempo control on every deck', level: 'recommended', rules: ['deck.tempo'], part: 'tempo', pre, step: 'layout',
      hint: ({ decks }) => (single ? 'Add a tempo fader to match speeds by hand.' : `Add a tempo fader to ${toDecks(decks)}.`),
    },
  );
  return rows;
}

function controllerSpecs(r: ResolvedBuild): ItemSpec[] {
  const noMixer = r.channels.length === 0 && !r.globalCaps.has('mix.crossfader');
  const decks = r.decks.length;
  const audio = r.build.system.audio !== 'none';
  // no deck yet on a build held to the beginner standard (or an empty one): that is an issue already, so the whole
  // list is shown as the guide to a complete controller. A real unit with no decks (a mixer-style controller) only
  // gets the rows that apply to it.
  const guide = decks === 0 && (isEmpty(r) || strictness(r.build) === 'beginner');
  const hasDeck = guide ? () => false : undefined;
  const rows: ItemSpec[] = [
    { id: 'decks', label: 'At least one deck', level: 'recommended', rules: ['controller.needs-deck'], pre: (b) => !isEmpty(b), step: 'layout', hint: 'Add a deck part such as play and cue buttons or a jog wheel.' },
    ...deckRows(r, false, false, guide),
  ];
  // the mixing rows are there only when the build has what they are about: two decks to blend, a sound card to hear
  if (decks >= 2 || guide) {
    rows.push({
      id: 'blend', label: 'A way to blend decks', level: 'recommended', rules: ['mix.blend'], pre: hasDeck, step: 'layout',
      hint: noMixer ? 'This controller has no mixer section yet. Add a crossfader or a channel strip for each deck.' : 'Add a crossfader or a channel strip for each deck.',
    });
  }
  if ((decks >= 2 || guide) && audio) {
    rows.push({ id: 'headphones', label: 'Headphone cue', level: 'recommended', rules: ['mix.headphone-cue', 'system.headphone-socket'], pre: hasDeck, step: 'layout', hint: 'Add cue buttons and a headphone level knob in the Layout step, and a headphone socket in the Connect step.' });
  }
  if ((decks >= 1 || guide) && audio) {
    rows.push({ id: 'master', label: 'Master output', level: 'required', rules: ['system.master-out', 'mix.master-level'], pre: hasDeck, step: 'system', hint: 'Add a master level knob in the Layout step and a master output socket in the Connect step.' });
  }
  return [...rows, FIT, SYSTEM];
}

function playerSpecs(r: ResolvedBuild): ItemSpec[] {
  const single = decksOf(r).length <= 1;
  const standalone = r.build.system.mode === 'standalone' || r.build.system.mode === 'hybrid';
  return [
    ...deckRows(r, single, true, isEmpty(r)),
    // without standalone playback the screen, browse and media rules do not run, so their rows are not shown as ticked
    ...(standalone ? [
      { id: 'display', label: 'A screen to see your track', level: 'required', rules: ['standalone.display'], pre: notEmpty, step: 'layout', hint: 'Add a deck screen or a main screen.' },
      { id: 'browse', label: 'A way to choose tracks', level: 'required', rules: ['standalone.browse'], pre: notEmpty, step: 'layout', hint: 'Add a browse knob, or make a screen a touch screen.' },
      { id: 'media', label: 'Somewhere to plug in your music', level: 'required', rules: ['standalone.media'], pre: notEmpty, step: 'system', hint: 'Add a USB or SD media slot in the Connect step.' },
      { id: 'audio', label: 'Audio output', level: 'required', rules: ['standalone.audio', 'system.master-out'], pre: notEmpty, step: 'system', hint: 'Add a sound card and a master output socket in the Connect step.' },
    ] satisfies ItemSpec[] : []),
    FIT,
    SYSTEM,
  ];
}

function mixerSpecs(r: ResolvedBuild): ItemSpec[] {
  // a mixer that carries real decks is an all-in-one: it has to pass the same deck rows as a controller
  return [
    { id: 'channels', label: 'At least one channel', level: 'required', rules: ['mixer.channels'], notesOnly: ['mixer.channels'], pre: (b) => b.channels.length >= 1, step: 'layout', hint: 'Add a channel strip for each sound source.' },
    { id: 'trim', label: 'Gain trim on every channel', level: 'recommended', rules: ['mixer.trim'], pre: (b) => b.channels.length >= 1, step: 'layout', hint: 'Turn on the trim knob in each channel strip.' },
    ...deckRows(r, false, false),
    { id: 'master', label: 'Master level', level: 'required', rules: ['mix.master-level'], pre: notEmpty, step: 'layout', hint: 'Add a master level knob.' },
    { id: 'headphones', label: 'Headphone cue', level: 'recommended', rules: ['mixer.cue', 'mix.headphone-level', 'system.headphone-socket'], pre: (b) => b.channels.length >= 1, step: 'layout', hint: 'Add cue buttons and a headphone level knob in the Layout step, and a headphone socket in the Connect step.' },
    { id: 'io', label: 'Inputs and outputs', level: 'required', rules: ['system.master-out', 'system.inputs-no-audio-in', 'system.inputs-no-channels'], notesOnly: ['system.inputs-no-audio-in'], pre: notEmpty, step: 'system', hint: 'Open the Connect step and check the sound card, the master output and the inputs.' },
    FIT,
    SYSTEM,
  ];
}

function turntableSpecs(r: ResolvedBuild): ItemSpec[] {
  return [
    { id: 'platter', label: 'A platter to spin the record', level: 'required', rules: ['tt.platter'], pre: notEmpty, step: 'layout', hint: 'Add a record platter in the Layout step.' },
    { id: 'tonearm', label: 'A tonearm to read the record', level: 'required', rules: ['tt.tonearm'], pre: notEmpty, step: 'layout', hint: 'Add a tonearm in the Layout step.' },
    { id: 'start', label: 'A start and stop button', level: 'required', rules: ['tt.start'], pre: notEmpty, step: 'layout', hint: 'Turn on the buttons of the platter, or add a start and stop button.' },
    { id: 'speed', label: 'Speed or pitch control', level: 'recommended', rules: ['tt.speed'], pre: notEmpty, step: 'layout', hint: 'Add 33 and 45 buttons to the platter, or a pitch fader.' },
    // deck parts that are not a record deck (a jog, pads): the deck rows follow them
    ...deckRows(r, false, false),
    { id: 'audio', label: 'Sound output', level: 'required', rules: ['tt.output', 'system.master-out'], pre: notEmpty, step: 'system', hint: 'Add a phono and line output in the Connect step.' },
    FIT,
    SYSTEM,
  ];
}

function addonSpecs(r: ResolvedBuild): ItemSpec[] {
  return [
    { id: 'controls', label: 'At least one control', level: 'required', rules: ['addon.control'], pre: notEmpty, step: 'layout', hint: 'Add a button grid, a bank of knobs or a row of faders in the Layout step.' },
    // an add-on is free of deck requirements until deck parts are added
    ...deckRows(r, false, false),
    { id: 'connection', label: 'A way to connect', level: 'required', rules: ['addon.connection'], pre: notEmpty, step: 'system', hint: 'Add a USB port in the Connect step.' },
    FIT,
    SYSTEM,
  ];
}

const SPECS: Record<BaseKind, (r: ResolvedBuild) => ItemSpec[]> = {
  controller: controllerSpecs, player: playerSpecs, mixer: mixerSpecs, turntable: turntableSpecs, addon: addonSpecs,
};

/** The rule ids each checklist row of this build answers for (used by the "rows and issues agree" test). */
export function checklistRules(r: ResolvedBuild): Record<string, string[]> {
  const out: Record<string, string[]> = {};
  for (const s of (SPECS[r.build.base] ?? controllerSpecs)(r)) out[s.id] = s.rules ?? [];
  return out;
}

/** extra checklist rows an issue holds open besides the rows that own its rule (one item that names two needs) */
export const rowsOf = (i: Issue): string[] => (i as { rows?: string[] }).rows ?? [];

export function buildChecklist(r: ResolvedBuild, issues: Issue[]): RichChecklistItem[] {
  const specs = (SPECS[r.build.base] ?? controllerSpecs)(r);
  // rule ids owned by a specific item (so the catch-all "fit" and "system" items do not double count them)
  const owned = new Set(specs.flatMap((s) => s.rules ?? []));
  return specs.map((spec): RichChecklistItem => {
    // an error or a warning holds a row open, whatever the row's level: the rows and the issue list always agree (R4-3)
    const blocking = issues.filter((i) => {
      if (i.severity === 'info') return false;
      if (spec.rules?.includes(i.ruleId) || rowsOf(i).includes(spec.id)) return true;
      return spec.errorCategory !== undefined && i.category === spec.errorCategory && !owned.has(i.ruleId);
    });
    // a suggestion from one of the row's rules: the thing is not there, and on this build that is allowed
    const notFitted = issues.filter((i) => i.severity === 'info' && ((spec.rules?.includes(i.ruleId) ?? false) || rowsOf(i).includes(spec.id)) && !(spec.notesOnly?.includes(i.ruleId) ?? false));
    const pre = spec.pre ? spec.pre(r) : true;
    const state: ChecklistState = blocking.length > 0 || !pre ? 'missing' : notFitted.length > 0 ? 'optional' : 'done';
    const open = blocking.length > 0 ? blocking : notFitted;
    const decks = [...new Set(open.flatMap((i) => decksOfIssue(i)))].sort((a, b) => a - b);
    let hint = typeof spec.hint === 'string' ? spec.hint : spec.hint({ r, decks });
    let step = spec.step;
    // the catch-all rows say what is actually wrong and where to fix it, not "check everything"
    if (spec.errorCategory !== undefined && blocking.length > 0) {
      step = stepOf(blocking[0]);
      const more = blocking.length - 1;
      hint = `${blocking[0].title}${more > 0 ? `, and ${more} more` : ''}. Fix ${more > 0 ? 'them' : 'it'} in the ${STEP_NAME[step]} step.`;
    }
    const item: RichChecklistItem = { id: spec.id, label: spec.label, done: state === 'done', state, hint, level: state === 'optional' ? 'recommended' : spec.level, step };
    if (state === 'optional') item.note = OPTIONAL_NOTE;
    const offered = open.flatMap((i) => i.fixes ?? (i.fix ? [i.fix] : []));
    const fix = state === 'done' ? undefined : (spec.part ? offered.find((f) => f.kind === 'addModule' && f.type === spec.part) : undefined) ?? open.find((i) => i.fix)?.fix;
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
