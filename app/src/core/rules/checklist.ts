/**
 * CHECKLIST — the guided "what a complete build needs" list, in build order, per base.
 * Each item is DONE when its precondition holds and none of its rules reports an error or warning.
 * That keeps the checklist and the issue list telling the same story.
 */
import type { BaseKind, ChecklistItem, Issue, ResolvedBuild } from '../types';
import { decksOf, isEmpty } from './util';

interface ItemSpec {
  id: string;
  label: string;
  level: ChecklistItem['level'];
  hint: string;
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

const FIT: ItemSpec = {
  id: 'fit', label: 'Everything fits on the faceplate', level: 'required', errorCategory: 'fit', pre: anyResolved,
  hint: 'Move sections so none overlap or hang off the edge, or tidy the layout.',
};
const SYSTEM: ItemSpec = {
  id: 'system', label: 'Power and connections add up', level: 'required', errorCategory: 'system', pre: notEmpty,
  hint: 'Check the power source and the sockets in the system settings.',
};

const SPECS: Record<BaseKind, ItemSpec[]> = {
  controller: [
    { id: 'decks', label: 'At least one deck', level: 'required', rules: ['controller.needs-deck'], pre: hasDeck, hint: 'Add a deck section such as play and cue or a jog wheel.' },
    { id: 'play-cue', label: 'Play and cue on every deck', level: 'required', rules: ['deck.play', 'deck.cue'], pre: hasDeck, hint: 'Add a transport section to each deck.' },
    { id: 'jog', label: 'Jog or pitch control on every deck', level: 'recommended', rules: ['deck.nudge'], pre: hasDeck, hint: 'Add a jog wheel or pitch bend buttons to each deck.' },
    { id: 'tempo', label: 'Tempo control on every deck', level: 'recommended', rules: ['deck.tempo'], pre: hasDeck, hint: 'Add a tempo fader to each deck.' },
    { id: 'blend', label: 'A way to blend decks', level: 'required', rules: ['mix.blend', 'mix.channels-per-deck'], pre: hasDeck, hint: 'Add a crossfader or a channel strip per deck.' },
    { id: 'headphones', label: 'Headphone cue', level: 'recommended', rules: ['mix.headphone-cue', 'system.headphone-socket'], pre: hasDeck, hint: 'Add cue buttons, a headphone level knob and a headphone socket.' },
    { id: 'master', label: 'Master output', level: 'required', rules: ['system.master-out', 'mix.master-level'], pre: notEmpty, hint: 'Add a master level knob and a master output socket.' },
    FIT,
    SYSTEM,
  ],
  player: [
    { id: 'play-cue', label: 'Play and cue buttons', level: 'required', rules: ['deck.play', 'deck.cue'], pre: notEmpty, hint: 'Add a transport section.' },
    { id: 'jog', label: 'A jog wheel', level: 'recommended', rules: ['deck.nudge'], pre: notEmpty, hint: 'Add a jog wheel to nudge, scratch and search.' },
    { id: 'tempo', label: 'Tempo control', level: 'recommended', rules: ['deck.tempo'], pre: notEmpty, hint: 'Add a tempo fader to match speeds by hand.' },
    { id: 'display', label: 'A screen to see your track', level: 'required', rules: ['standalone.display'], pre: notEmpty, hint: 'Add a deck display or a main display.' },
    { id: 'browse', label: 'A way to choose tracks', level: 'required', rules: ['standalone.browse'], pre: notEmpty, hint: 'Add a browse section.' },
    { id: 'media', label: 'Somewhere to plug in your music', level: 'required', rules: ['standalone.media'], pre: notEmpty, hint: 'Add a USB or SD media slot in the system settings.' },
    { id: 'audio', label: 'Audio output', level: 'required', rules: ['standalone.audio', 'system.master-out'], pre: notEmpty, hint: 'Add a sound card and a master output socket.' },
    FIT,
    SYSTEM,
  ],
  mixer: [
    { id: 'channels', label: 'At least two channels', level: 'required', rules: ['mixer.channels'], pre: (r) => r.channels.length >= 2, hint: 'Add a channel strip for each sound source.' },
    { id: 'faders', label: 'A fader on every channel', level: 'required', rules: ['mixer.channel-fader'], pre: (r) => r.channels.length >= 1, hint: 'Turn on the volume fader in each channel strip.' },
    { id: 'eq', label: 'Trim and EQ on every channel', level: 'recommended', rules: ['mixer.trim', 'mixer.eq'], pre: (r) => r.channels.length >= 1, hint: 'Turn on trim and EQ in each channel strip.' },
    { id: 'master', label: 'Master level', level: 'required', rules: ['mix.master-level'], pre: notEmpty, hint: 'Add a master section.' },
    { id: 'headphones', label: 'Headphone cue', level: 'recommended', rules: ['mixer.cue', 'mix.headphone-level', 'system.headphone-socket'], pre: (r) => r.channels.length >= 1, hint: 'Add cue buttons, a headphone level knob and a headphone socket.' },
    { id: 'io', label: 'Inputs and outputs', level: 'required', rules: ['system.master-out', 'system.headphones-no-audio', 'mixer.midi-only', 'system.inputs-no-channels'], pre: notEmpty, hint: 'Add a sound card with a master output in the system settings.' },
    FIT,
    SYSTEM,
  ],
};

/** rule ids owned by a specific item of that base (so the catch-all "system" item does not double count them) */
function ownedRules(base: BaseKind): Set<string> {
  return new Set(SPECS[base].flatMap((s) => s.rules ?? []));
}

export function buildChecklist(r: ResolvedBuild, issues: Issue[]): ChecklistItem[] {
  const base = r.build.base;
  const owned = ownedRules(base);
  return SPECS[base].map((spec): ChecklistItem => {
    const blocking = issues.filter((i) => {
      if (i.severity === 'info') return false;
      if (spec.rules?.includes(i.ruleId)) return true;
      return spec.errorCategory !== undefined && i.category === spec.errorCategory && i.severity === 'error' && !owned.has(i.ruleId);
    });
    const done = (spec.pre ? spec.pre(r) : true) && blocking.length === 0;
    const item: ChecklistItem = { id: spec.id, label: spec.label, done, hint: spec.hint, level: spec.level };
    const fix = done ? undefined : blocking.find((i) => i.fix)?.fix;
    if (fix) item.fix = fix;
    return item;
  });
}

/** 0..100: share of the checklist that is done, required items counting double. */
export function checklistScore(items: ChecklistItem[]): number {
  let total = 0;
  let got = 0;
  for (const it of items) {
    const w = it.level === 'required' ? 2 : 1;
    total += w;
    if (it.done) got += w;
  }
  return total === 0 ? 0 : Math.round((got / total) * 100);
}
