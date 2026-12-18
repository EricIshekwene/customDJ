/**
 * COMPLETENESS — does this build have what it needs to work as an instrument?
 * Errors only for builds that cannot work; warnings for things a DJ will regret; info for valid but unusual choices.
 */
import { BASE_WORD, MAX_CHANNELS } from '../defaults';
import { isControl } from '../primitives';
import type { Issue, Rule } from '../types';
import { deckDuties, deckProvides, recordDecks, severityFor, strictness } from './policy';
import {
  ALL_BASES, addFix, anyChannelHas, channelHas, count, deckHas, firstFree, firstFreeUpTo, hasAudio, isEmpty, isStandalone, issue, listNums, masterFix, rule, subjectHave, withFixes,
} from './util';
import type { LabelledFix } from './util';

const NOUN = BASE_WORD;

const empty: Rule = rule('build.empty', ALL_BASES, (r) => {
  if (!isEmpty(r)) return [];
  const base = r.build.base;
  const first = base === 'mixer' ? 'a channel strip' : base === 'player' ? 'a jog wheel or play and cue buttons'
    : base === 'turntable' ? 'a record platter' : base === 'addon' ? 'a button grid or a bank of knobs' : 'a deck section';
  return [issue('build.empty', {
    severity: 'error', category: 'completeness',
    title: `Your ${NOUN[base]} is a blank canvas`,
    detail: `Nothing is on the faceplate yet. Pick a starting layout or add ${first} to begin, and the checklist will guide you from there.`,
  })];
});

const needsDeck: Rule = rule('controller.needs-deck', ['controller'], (r) => {
  if (isEmpty(r) || r.decks.length > 0) return [];
  // mixer-style and button-only controllers ship without deck controls, so this is a nudge, not a blocker
  return [issue('controller.needs-deck', {
    severity: severityFor(r, 'warning', 'info'), category: 'completeness',
    title: 'Your controller has no deck',
    detail: 'Most controllers have at least one deck: the controls that start, stop and steer a track. Add play and cue buttons to create deck 1, or leave it if this unit only mixes or triggers.',
    fix: addFix(r, 'transport', 'Add play and cue buttons to deck 1', { deck: 1 }),
  })];
});

/**
 * One issue for every deck that misses the same thing, with the decks named ("Decks 3 and 4 have no play button")
 * and one fix per deck, instead of one identical row per deck.
 */
function perDeck(
  ruleId: string, r: Parameters<Rule['check']>[0], decks: number[],
  init: { severity: Issue['severity']; missing: string; detail: string; fix: (deck: number) => ReturnType<typeof addFix> | Array<ReturnType<typeof addFix>>; /** extra checklist rows this item holds open */ rows?: string[] },
): Issue[] {
  if (decks.length === 0) return [];
  const one = decks.length === 1;
  const base = issue(ruleId, {
    subject: decks.join('+'), deck: one ? decks[0] : undefined, severity: init.severity, category: 'completeness',
    moduleIds: r.modules.filter((m) => m.def.scope === 'deck' && decks.includes(m.placed.deck ?? 1)).map((m) => m.placed.id),
    title: `${subjectHave('Deck', decks)} ${init.missing}`,
    detail: one ? init.detail : init.detail.replace(/\bthis deck\b/g, 'those decks'),
  });
  return [{ ...withFixes(base, decks.flatMap((d) => [init.fix(d)].flat())), decks, ...(init.rows ? { rows: init.rows } : {}) }];
}

/**
 * A deck with neither play nor cue gets ONE row ("no play or cue buttons"): both come from the same part and
 * the same fix, so two rows with the same button would read like a repeat. deck.cue covers decks that can play.
 * Which decks are looked at is decided in one place: `deckDuties` (policy.ts). It follows the parts, on every base.
 */
/**
 * Round 15 (SF-1): a deck that holds one stray part (pads dragged onto a two-deck board and given a deck of their
 * own) is first offered "Move the performance pads to deck 1 / 2": the decks that can already play, nearest first.
 * Growing a whole new deck comes after.
 */
export function moveToDeckFixes(r: Parameters<Rule['check']>[0], d: number): LabelledFix[] {
  const mine = r.modules.filter((m) => m.def.scope === 'deck' && (m.placed.deck ?? 1) === d && (m.face ?? 'top') === 'top');
  if (mine.length !== 1) return [];
  const part = mine[0];
  const cx = part.bounds.x + part.bounds.w / 2, cy = part.bounds.y + part.bounds.h / 2;
  const targets = r.decks.filter((t) => t !== d && deckHas(r, t, 'deck.play'))
    .filter((t) => !(part.def.unique && r.modules.some((m) => m.placed.type === part.placed.type && (m.placed.deck ?? 1) === t)))
    .map((t) => {
      const own = r.modules.filter((m) => m.def.scope === 'deck' && (m.placed.deck ?? 1) === t);
      const gx = own.reduce((n, m) => n + m.bounds.x + m.bounds.w / 2, 0) / Math.max(1, own.length);
      const gy = own.reduce((n, m) => n + m.bounds.y + m.bounds.h / 2, 0) / Math.max(1, own.length);
      return { t, dist: Math.hypot(gx - cx, (gy - cy) * 0.5) };
    })
    .sort((a, b) => a.dist - b.dist || a.t - b.t);
  const name = part.def.name.toLowerCase();
  return targets.slice(0, 2).map(({ t }) => ({ kind: 'assign', moduleId: part.placed.id, deck: t, label: `Move the ${name} to deck ${t}` }));
}

const deckPlay: Rule = rule('deck.play', ALL_BASES, (r) => {
  const duties = deckDuties(r);
  const noPlay = duties.start.filter((d) => !deckHas(r, d, 'deck.play'));
  const neither = noPlay.filter((d) => !deckHas(r, d, 'deck.cue'));
  const playOnly = noPlay.filter((d) => deckHas(r, d, 'deck.cue'));
  const fix = (d: number): Array<LabelledFix | undefined> => [...moveToDeckFixes(r, d), addFix(r, 'transport', `Add play and cue buttons to deck ${d}`, { deck: d })];
  return [
    ...perDeck('deck.play', r, neither, {
      severity: 'error', missing: 'no play or cue buttons',
      detail: 'Without a play button you cannot start or stop the track on this deck, and without cue you cannot line up the next mix. Put them anywhere you like, but they have to be there.',
      fix,
    }),
    ...perDeck('deck.play', r, playOnly, {
      severity: 'error', missing: 'no play button',
      detail: 'Without a play button you cannot start or stop the track on this deck. Put it anywhere you like, but it has to be there.',
      fix,
    }),
    // pads, loop or hot cue controls on a turntable or add-on with nothing to start the deck they belong to
    ...perDeck('deck.play', r, duties.soft, {
      severity: severityFor(r, 'warning', 'info'), missing: 'controls but no play button',
      detail: 'The pads and loop controls of this deck steer a track, but nothing on this unit starts or stops it. That is fine when the deck lives in other gear or in software. Add play and cue buttons if this unit should run the deck itself.',
      // a deck that may live in software: adding its own play and cue comes first, moving the part to a deck second
      fix: (d) => [addFix(r, 'transport', `Add play and cue buttons to deck ${d}`, { deck: d }), ...moveToDeckFixes(r, d)],
    }),
  ];
});

const deckCue: Rule = rule('deck.cue', ALL_BASES, (r) => {
  // a record deck is cued by hand on the platter: a turntable's platter deck needs no cue button
  const record = (d: number): boolean => r.build.base === 'turntable' && deckProvides(r, d, 'tt.platter');
  const duties = deckDuties(r);
  const decks = [...new Set([...duties.start, ...duties.steer])].sort((a, b) => a - b);
  return perDeck('deck.cue', r, decks.filter((d) => deckHas(r, d, 'deck.play') && !deckHas(r, d, 'deck.cue') && !record(d)), {
    severity: r.build.base === 'player' ? 'error' : 'warning', missing: 'no cue button',
    detail: r.build.base === 'player'
      ? 'A player needs a cue button to set and jump back to the start point of a track. It is how you line up the next mix.'
      : 'The cue button sets and jumps back to the start point of a track. Without it, lining up the next mix is slow and fiddly.',
    fix: (d) => addFix(r, 'transport', `Add play and cue buttons to deck ${d}`, { deck: d }),
  });
});

/** decks a "what is missing" rule looks at (policy.ts): on a mixer, turntable or add-on only the decks that can play */
const ownDecks = (r: Parameters<Rule['check']>[0]): number[] => deckDuties(r).steer;

/**
 * A deck with no jog, no tempo fader, no pitch bend and no sync button has no way at all to bring a track into time.
 * That is "Worth a look" on every build, real unit or not.
 */
const noPitchAtAll = (r: Parameters<Rule['check']>[0], d: number): boolean =>
  r.build.base !== 'player' && !deckHas(r, d, 'deck.jog') && !deckHas(r, d, 'deck.tempo') && !deckHas(r, d, 'deck.pitchBend') && !deckHas(r, d, 'deck.sync');
/** the two parts a deck needs to be beat-matched by hand (a player is asked for a real jog: pitch bend does not count) */
const lacksJog = (r: Parameters<Rule['check']>[0], d: number): boolean => !deckHas(r, d, 'deck.jog') && (r.build.base === 'player' || !deckHas(r, d, 'deck.pitchBend'));
const lacksTempo = (r: Parameters<Rule['check']>[0], d: number): boolean => !deckHas(r, d, 'deck.tempo');
/** on a player the jog and the tempo fader are two separate items, as before; elsewhere deck.nudge speaks for both */
const combined = (r: Parameters<Rule['check']>[0]): boolean => r.build.base !== 'player' && ownDecks(r).some((d) => lacksJog(r, d));

// Beginner standard: every deck has a tempo fader. Pocket and button-only real units ship without one and rely on
// sync, so on a build that follows a real unit it is a suggestion. On a player it is "Worth a look" either way.
// While any deck also lacks a jog, deck.nudge names the missing tempo faders too (ONE item for "beat-match by hand"),
// so a one-tap fix that adds one of the parts never splits one row into two.
const deckTempo: Rule = rule('deck.tempo', ALL_BASES, (r) => perDeck('deck.tempo', r, combined(r) ? [] : ownDecks(r).filter((d) => lacksTempo(r, d)), {
  severity: r.build.base === 'player' ? 'warning' : severityFor(r, 'warning', 'info'), missing: 'no tempo control',
  detail: 'Without a tempo fader you cannot match speeds by hand. You would rely on the sync button for every mix.',
  fix: (d) => addFix(r, 'tempo', `Add a tempo fader to deck ${d}`, { deck: d }),
}));

const deckNudge: Rule = rule('deck.nudge', ALL_BASES, (r) => {
  const noJog = ownDecks(r).filter((d) => lacksJog(r, d));
  if (noJog.length === 0) return [];
  if (r.build.base === 'player') {
    return perDeck('deck.nudge', r, noJog, {
      severity: 'warning', missing: 'no jog wheel',
      detail: 'The jog wheel is how you nudge a track into time, scratch and find a spot quickly. A player without one is hard to mix on.',
      fix: (d) => addFix(r, 'jog', `Add a jog wheel to deck ${d}`, { deck: d }),
    });
  }
  // every deck that misses a jog, a tempo fader or both, in ONE item that holds the jog row (and the tempo row) open
  const noTempo = ownDecks(r).filter((d) => lacksTempo(r, d));
  const decks = [...new Set([...noJog, ...noTempo])].sort((a, b) => a - b);
  const stuck = decks.filter((d) => noPitchAtAll(r, d));
  const allBoth = decks.every((d) => noJog.includes(d) && noTempo.includes(d));
  const missing = stuck.length === decks.length ? 'no jog and no pitch control'
    : allBoth ? 'no jog and no tempo fader'
      : noTempo.length === 0 ? 'no jog or pitch bend' : 'no jog or no tempo fader';
  return perDeck('deck.nudge', r, decks, {
    rows: noTempo.length > 0 ? ['jog', 'tempo'] : ['jog'],
    // no pitch control of any kind and no sync button is "Worth a look" on every build, real unit or not
    severity: stuck.length > 0 ? 'warning' : severityFor(r, 'warning', 'info'), missing,
    detail: stuck.length === decks.length
      ? 'There is no jog wheel, no tempo fader and no pitch bend on this deck, and no sync button to do the work for you. You could start a track but never bring it into time with another one. Add a jog wheel, or a sync button if you want a button-only unit.'
      : noTempo.length === 0
        ? 'You have no way to nudge a track forward or back to keep two beats together, or to scratch. Add a jog wheel or pitch bend buttons.'
        : 'There is no way to beat-match this deck by hand: a jog wheel nudges a track into time and a tempo fader matches the speeds. Without them you rely on the sync button for every mix. Add what is missing.',
    fix: (d) => [
      noJog.includes(d) ? addFix(r, 'jog', `Add a jog wheel to deck ${d}`, { deck: d }) : undefined,
      noTempo.includes(d) ? addFix(r, 'tempo', `Add a tempo fader to deck ${d}`, { deck: d }) : undefined,
    ],
  });
});

/** fewest controls a build of each base has before it stops being "nearly empty" (a turntable has its own rules) */
const SPARSE_BELOW: Partial<Record<string, number>> = { controller: 6, player: 4, mixer: 4, addon: 2 };
/** what to add next on a nearly empty build, in order: the first one the build does not have is offered */
const SPARSE_NEXT: Record<string, Array<[string, string]>> = {
  controller: [['transport', 'Add play and cue buttons'], ['jog', 'Add a jog wheel'], ['channel-strip', 'Add a channel strip'], ['crossfader', 'Add a crossfader']],
  player: [['transport', 'Add play and cue buttons'], ['jog', 'Add a jog wheel'], ['tempo', 'Add a tempo fader']],
  mixer: [['channel-strip', 'Add a channel strip'], ['crossfader', 'Add a crossfader'], ['master', 'Add master controls']],
  addon: [['button-grid', 'Add a button grid'], ['knob-bank', 'Add a bank of knobs'], ['fader-bank', 'Add a row of faders']],
};

/**
 * A build with only one or two controls on it is a start, not a finished unit: it must never read "Complete".
 * Only when nothing else is already an issue (an empty deck, a missing play button and so on say it better).
 */
const sparse: Rule = rule('build.sparse', ['controller', 'player', 'mixer', 'addon'], (r) => {
  const min = SPARSE_BELOW[r.build.base];
  if (isEmpty(r) || min === undefined) return [];
  // a real unit can be one fader or one switch: a build that still follows a real unit is not told it has barely started
  if (strictness(r.build) === 'reference') return [];
  const controls = r.primitives.filter((p) => isControl(p.prim) && p.prim.kind !== 'tonearm').length;
  if (controls >= min) return [];
  const next = (SPARSE_NEXT[r.build.base] ?? []).map(([type, label]) => {
    const def = r.modules.find((m) => m.def.type === type);
    if (def) return undefined;
    return addFix(r, type, label, type === 'channel-strip' ? { channel: firstFree(r.channels) } : ['transport', 'jog', 'tempo'].includes(type) ? { deck: 1 } : {});
  }).find((f) => f !== undefined);
  return [issue('build.sparse', {
    severity: 'warning', category: 'completeness',
    title: controls === 0 ? 'Nothing to press, turn or slide yet' : `Only ${controls === 1 ? 'one control' : `${controls} controls`} so far`,
    detail: `This ${NOUN[r.build.base]} has barely started: there is not enough on it to play a set. Keep adding parts, or pick a starting layout and change it.`,
    fix: next,
  })];
});

const deckHotcues: Rule = rule('deck.hotcues', ['controller'], (r) => perDeck('deck.hotcues', r, r.decks.filter((d) => !deckHas(r, d, 'deck.hotcues') && !deckHas(r, d, 'deck.pads')), {
  severity: 'info', missing: 'no hot cues or pads',
  detail: 'That is a valid, minimal layout. Pads let you jump to saved points in a track and trigger loops or samples, if you want them later.',
  fix: (d) => addFix(r, 'pads', `Add performance pads to deck ${d}`, { deck: d }),
}));

/** "Add a channel strip" on the next free channel, or nothing when every channel up to the limit is taken */
function stripFix(r: Parameters<Rule['check']>[0], label: string): ReturnType<typeof addFix> {
  const ch = firstFreeUpTo(r.channels, MAX_CHANNELS);
  return ch === undefined ? undefined : addFix(r, 'channel-strip', label, { channel: ch });
}

/** number of mixer channels that actually have a volume fader */
const fadedChannels = (r: Parameters<Rule['check']>[0]): number[] => r.channels.filter((c) => channelHas(r, c, 'mix.channelFader'));

const blend: Rule = rule('mix.blend', ['controller'], (r) => {
  if (r.decks.length < 2) return [];
  if (r.globalCaps.has('mix.crossfader') || fadedChannels(r).length >= 2) return [];
  // deck-only controllers that play through an outside mixer or blend in software are real products (finding B10):
  // a suggestion on a build that follows a real unit, "Worth a look" with a fix on our own bases and templates
  return [issue('mix.blend', {
    severity: severityFor(r, 'warning', 'info'), category: 'completeness',
    title: 'No way to blend between your decks',
    detail: 'With two or more decks you need a crossfader or a volume fader per channel to move from one track to the next. Right now there is neither, so you would need a separate mixer.',
    fix: addFix(r, 'crossfader', 'Add a crossfader') ?? stripFix(r, 'Add a channel strip'),
  })];
});

/**
 * Fewer channel strips than decks. The strip we offer follows the deck that needs it:
 * deck 4 without a strip gets channel 4, not "the next free number".
 */
const channelsPerDeck: Rule = rule('mix.channels-per-deck', ['controller'], (r) => {
  const decks = r.decks.length;
  const strips = r.channels.length;
  if (decks < 2 || strips >= decks) return [];
  const missing = r.decks.filter((d) => !r.channels.includes(d));
  const ch = missing.find((d) => d <= MAX_CHANNELS) ?? firstFreeUpTo(r.channels, MAX_CHANNELS);
  const forDeck = ch !== undefined && missing.includes(ch);
  const sharing = decks >= 4 && strips > 0 && strips * 2 <= decks;
  const title = sharing ? `${decks} decks share only ${count(strips, 'channel strip')}`
    : strips === 0 ? 'Your decks have no channel strips'
      : missing.length > 0 && missing.length <= decks - strips ? `${subjectHave('Deck', missing)} no channel strip`
        : `${decks} decks but only ${count(strips, 'channel strip')}`;
  // four decks on two strips with a deck switch is a common real layout: worth knowing, never an issue
  return [issue('mix.channels-per-deck', {
    severity: 'info', category: 'workflow', deck: forDeck ? ch : undefined,
    title,
    detail: sharing
      ? `${decks} decks on ${count(strips, 'channel strip')} means switching layers mid-mix, so you cannot set the level and EQ of every deck at once. Add a strip for each deck.`
      : 'Each deck normally gets its own channel strip (level, EQ, headphone cue) with the same number, so you can shape every track separately. Add one per deck.',
    fix: ch === undefined ? undefined : addFix(r, 'channel-strip', forDeck ? `Add a channel strip for deck ${ch}` : `Add a channel strip for channel ${ch}`, { channel: ch }),
  })];
});

const masterLevel: Rule = rule('mix.master-level', ['controller', 'mixer'], (r) => {
  if (isEmpty(r) || r.globalCaps.has('mix.masterLevel')) return [];
  const mixer = r.build.base === 'mixer';
  if (!mixer && (r.decks.length < 1 || !hasAudio(r))) return [];
  return [issue('mix.master-level', {
    severity: mixer ? 'warning' : severityFor(r, 'warning', 'info'), category: 'completeness',
    title: 'No master volume control',
    detail: mixer
      ? 'A mixer normally has a master level knob to set how loud the main output is. Without it you can only change the room volume on the amplifier.'
      : 'Your build has its own sound card but no master level knob, so you could only change the main volume in software or on the speakers.',
    fix: masterFix(r, 'Add a master level knob'),
  })];
});

const headphoneCue: Rule = rule('mix.headphone-cue', ['controller'], (r) => {
  if (r.decks.length < 2 || !hasAudio(r)) return [];
  const cueButtons = anyChannelHas(r, 'mix.cue');
  const level = r.globalCaps.has('mix.headphoneLevel');
  if (cueButtons && level) return [];
  // one button per missing half, each of which works on its own: the level knob (a master section without a booth
  // knob when there is no booth output) and a channel strip with a cue button
  const fixes = [
    level ? undefined : masterFix(r, 'Add master and headphone level knobs'),
    cueButtons ? undefined : stripFix(r, 'Add a channel strip with a cue button'),
  ];
  return [withFixes(issue('mix.headphone-cue', {
    severity: severityFor(r, 'warning', 'info'), category: 'completeness',
    title: "You can't pre-listen in headphones",
    detail: !cueButtons && !level
      ? 'There are no headphone cue buttons and no headphone level knob, so you cannot hear the next track before the crowd does.'
      : !cueButtons
        ? 'No channel has a headphone cue button, so you cannot choose which track to hear in your headphones before you bring it in.'
        : 'There is no headphone level knob, so you cannot set how loud the next track is in your headphones.',
  }), fixes)];
});

const browseLaptop: Rule = rule('browse.laptop', ['controller'], (r) => {
  if (isEmpty(r) || isStandalone(r) || r.globalCaps.has('browse.encoder')) return [];
  return [issue('browse.laptop', {
    severity: 'info', category: 'workflow',
    title: 'No browse knob: you will pick tracks on the laptop',
    detail: 'That works fine. A browse knob with load buttons just lets you scroll your library and load tracks without touching the computer.',
    fix: addFix(r, 'browse', 'Add a browse section'),
  })];
});

const playerMultiDeck: Rule = rule('player.multi-deck', ['player'], (r) => {
  if (r.decks.length < 2) return [];
  return [issue('player.multi-deck', {
    severity: 'info', category: 'workflow',
    title: 'This player is becoming an all-in-one',
    detail: `You have controls for ${r.decks.length} decks on one player. That is allowed. To blend them on this unit, add a crossfader or a channel strip for each deck.`,
  })];
});

/* ---------------------------------- mixer ---------------------------------- */

const mixerChannels: Rule = rule('mixer.channels', ['mixer'], (r) => {
  if (isEmpty(r) || r.channels.length >= 2) return [];
  const ch = firstFree(r.channels);
  const none = r.channels.length === 0;
  // one-channel units exist (preamps, single-channel add-on strips): no channel at all cannot mix, one is only a note
  return [issue('mixer.channels', {
    severity: none ? 'error' : 'info', category: 'completeness',
    title: none ? 'Your mixer has no channels' : 'Your mixer has only one channel',
    detail: none ? 'A mixer needs at least one channel strip to take a sound source in. Add one for each source you want to blend.'
      : 'That works for a single source. Mixing means blending two sound sources or more, so add a second channel strip if you want to blend.',
    fix: { kind: 'addModule', type: 'channel-strip', channel: ch, label: `Add a channel strip for channel ${ch}` },
  })];
});

function perChannel(
  ruleId: string, cap: Parameters<typeof channelHas>[2], severity: Issue['severity'],
  title: (who: string) => string, detail: string,
): Rule {
  return rule(ruleId, ['mixer'], (r) => {
    const missing = r.channels.filter((c) => !channelHas(r, c, cap));
    if (missing.length === 0) return [];
    const ids = r.modules.filter((m) => m.def.scope === 'channel' && missing.includes(m.placed.channel ?? 1)).map((m) => m.placed.id);
    return [issue(ruleId, {
      severity, category: 'completeness', moduleIds: ids, channel: missing.length === 1 ? missing[0] : undefined,
      title: title(subjectHave('Channel', missing)), detail,
    })];
  });
}

const mixerTrim = perChannel('mixer.trim', 'mix.trim', 'info', (who) => `${who} no trim`,
  'Trim (gain) matches a quiet track to a loud one before the fader. Without it, levels jump between tracks.');
const mixerCue = perChannel('mixer.cue', 'mix.cue', 'info', (who) => `${who} no headphone cue button`,
  'Without a cue button you cannot pre-listen to that channel in your headphones before the crowd hears it.');

const mixerHeadphoneLevel: Rule = rule('mix.headphone-level', ['mixer'], (r) => {
  if (isEmpty(r) || r.globalCaps.has('mix.headphoneLevel')) return [];
  return [issue('mix.headphone-level', {
    severity: 'warning', category: 'completeness',
    title: 'No headphone volume control',
    detail: 'You need a headphone level knob to hear the next track clearly over the room. Add it to the master section.',
    fix: masterFix(r, 'Add master and headphone level knobs'),
  })];
});

const mixerNoCrossfader: Rule = rule('mixer.no-crossfader', ['mixer'], (r) => {
  if (isEmpty(r) || r.globalCaps.has('mix.crossfader')) return [];
  return [issue('mixer.no-crossfader', {
    severity: 'info', category: 'workflow',
    title: 'No crossfader: a club-style layout',
    detail: 'Plenty of club and rotary mixers have no crossfader and blend with the channel faders alone. Add one if you cut or scratch.',
    fix: addFix(r, 'crossfader', 'Add a crossfader'),
  })];
});

const mixerMidiOnly: Rule = rule('mixer.midi-only', ['mixer'], (r) => {
  // standalone and hybrid playback need a sound card: that is an error from standalone.audio, so no "valid choice" note here
  if (isEmpty(r) || hasAudio(r) || isStandalone(r)) return [];
  return [issue('mixer.midi-only', {
    severity: 'info', category: 'system',
    title: 'This mixer sends control messages only',
    detail: 'With no built-in sound card it steers DJ software and the sound comes from your computer. That is a valid choice. To plug in players, turntables and speakers, add a sound card.',
    fix: { kind: 'setSystem', patch: { audio: '4-in-4-out', ...(r.build.system.masterOut.length === 0 ? { masterOut: ['xlr'] as Array<'xlr'> } : {}) }, label: 'Add a built-in sound card' },
  })];
});

/**
 * A mixer that carries decks has become an all-in-one. The name (describeBuild) and the checklist (deck rows)
 * already follow that, so there is no "you added decks" note. What is worth saying is the one thing that usually
 * comes next: a deck with no channel strip of the same number.
 */
const mixerHasDecks: Rule = rule('mixer.has-decks', ['mixer'], (r) => {
  const noStrip = r.decks.filter((d) => d <= MAX_CHANNELS && !r.channels.includes(d));
  if (noStrip.length === 0) return [];
  const base = issue('mixer.has-decks', {
    severity: 'info', category: 'workflow', deck: noStrip.length === 1 ? noStrip[0] : undefined,
    title: `${subjectHave('Deck', noStrip)} no channel strip of ${noStrip.length === 1 ? 'its' : 'their'} own`,
    detail: `With decks on board this mixer works as an all-in-one, and each deck normally plays through the channel strip with the same number. There is no channel ${listNums(noStrip)} yet. Skip this if ${noStrip.length === 1 ? 'that deck' : 'those decks'} only steer software.`,
  });
  return [withFixes(base, noStrip.map((d) => addFix(r, 'channel-strip', `Add a channel strip for deck ${d}`, { channel: d })))];
});

/* -------------------------------- turntable -------------------------------- */

type R = Parameters<Rule['check']>[0];
const firstOfType = (r: R, type: string, deck?: number) => r.modules.find((m) => m.placed.type === type && (deck === undefined || (m.placed.deck ?? 1) === deck));
/** decks that carry a record platter or a tonearm: each one is a record deck and is checked on its own (review R4-5) */
/** a turntable-shaped unit that plays files: a real unit (strictness 'reference') with a motorized jog and no record parts */
const recordFree = (r: R): boolean => strictness(r.build) === 'reference' && recordDecks(r).length === 0 && r.decks.some((d) => deckHas(r, d, 'deck.jog'));

/** every record deck needs a platter; a turntable with no record deck at all needs its first one */
const ttPlatter: Rule = rule('tt.platter', ['turntable'], (r) => {
  if (isEmpty(r)) return [];
  const rec = recordDecks(r);
  if (rec.length === 0) {
    if (recordFree(r) || r.globalCaps.has('tt.platter')) return [];
    return [issue('tt.platter', {
      severity: 'error', category: 'completeness',
      title: 'Your turntable has no platter',
      detail: 'The platter is the plate that spins the record. A turntable cannot play without one.',
      fix: addFix(r, 'platter', 'Add a record platter', { deck: 1 }),
    })];
  }
  return perDeck('tt.platter', r, rec.filter((d) => !deckProvides(r, d, 'tt.platter')), {
    severity: 'error', missing: 'a tonearm but no platter',
    detail: 'The platter is the plate that spins the record. A tonearm with no platter under it has nothing to read.',
    fix: (d) => addFix(r, 'platter', `Add a record platter to deck ${d}`, { deck: d }),
  });
});

const ttTonearm: Rule = rule('tt.tonearm', ['turntable'], (r) => {
  if (isEmpty(r)) return [];
  const rec = recordDecks(r);
  if (rec.length === 0) {
    if (recordFree(r) || r.globalCaps.has('tt.tonearm')) return [];
    return [issue('tt.tonearm', {
      severity: 'error', category: 'completeness',
      title: 'Your turntable has no tonearm',
      detail: 'The tonearm carries the needle across the record. Without it nothing reads the groove.',
      fix: addFix(r, 'tonearm', 'Add a tonearm', { deck: 1 }),
    })];
  }
  const missing = rec.filter((d) => !deckProvides(r, d, 'tt.tonearm'));
  if (missing.length === 0) return [];
  // the only record deck: the plain headline. A second platter with no arm is named by its deck.
  if (rec.length === 1) {
    return [issue('tt.tonearm', {
      severity: 'error', category: 'completeness', deck: missing[0],
      title: 'Your turntable has no tonearm',
      detail: 'The tonearm carries the needle across the record. Without it nothing reads the groove.',
      fix: addFix(r, 'tonearm', 'Add a tonearm', { deck: missing[0] }),
    })];
  }
  return perDeck('tt.tonearm', r, missing, {
    severity: 'error', missing: 'a platter but no tonearm',
    detail: 'The tonearm carries the needle across the record. A platter with no tonearm spins the record but nothing reads the groove.',
    fix: (d) => addFix(r, 'tonearm', `Add a tonearm to deck ${d}`, { deck: d }),
  });
});

const canStart = (r: R, d: number): boolean => deckProvides(r, d, 'tt.startStop') || deckHas(r, d, 'deck.play');

const ttStart: Rule = rule('tt.start', ['turntable'], (r) => {
  if (isEmpty(r)) return [];
  const platters = r.decks.filter((d) => deckProvides(r, d, 'tt.platter'));
  // no platter yet: one start control anywhere is enough for now (tt.platter is the blocker)
  const missing = platters.length === 0
    ? (r.decks.some((d) => canStart(r, d)) || r.globalCaps.has('tt.startStop') || r.globalCaps.has('deck.play') || recordFree(r) ? [] : [1])
    : platters.filter((d) => !canStart(r, d));
  return missing.map((d) => {
    const p = firstOfType(r, 'platter', platters.length === 0 ? undefined : d);
    const many = platters.length > 1;
    return issue('tt.start', {
      subject: many ? d : undefined, deck: many ? d : undefined,
      severity: 'error', category: 'completeness', moduleIds: p ? [p.placed.id] : undefined,
      title: many ? `Deck ${d} has no start and stop button` : 'No start and stop button',
      detail: 'There is no way to start or stop the platter. Add a start and stop button.',
      fix: p ? { kind: 'setParam', moduleId: p.placed.id, key: 'buttons', value: 'start-33-45', label: many ? `Add start, 33 and 45 buttons to deck ${d}` : 'Add start, 33 and 45 buttons' }
        : addFix(r, 'transport', 'Add a start and stop button', { deck: d }),
    });
  });
});

const ttSpeed: Rule = rule('tt.speed', ['turntable'], (r) => {
  if (isEmpty(r) || recordFree(r)) return [];
  const platters = r.decks.filter((d) => deckProvides(r, d, 'tt.platter'));
  const ok = (d: number): boolean => deckProvides(r, d, 'tt.speed') || deckHas(r, d, 'deck.tempo');
  const missing = platters.length === 0 ? (r.decks.some(ok) || r.globalCaps.has('tt.speed') ? [] : [1]) : platters.filter((d) => !ok(d));
  return missing.map((d) => {
    const p = firstOfType(r, 'platter', platters.length === 0 ? undefined : d);
    const many = platters.length > 1;
    const base = issue('tt.speed', {
      subject: many ? d : undefined, deck: many ? d : undefined,
      severity: 'warning', category: 'completeness', moduleIds: p ? [p.placed.id] : undefined,
      title: many ? `Deck ${d} has no speed or pitch control` : 'No speed or pitch control',
      detail: 'Records play at 33 or 45 turns a minute, and DJs fine-tune the speed with a pitch fader. This turntable has neither, so it is stuck at one speed.',
    });
    return withFixes(base, [
      p && String(p.params.buttons) !== 'start-33-45' && String(p.params.buttons) !== 'start-33-45-78'
        ? { kind: 'setParam', moduleId: p.placed.id, key: 'buttons', value: 'start-33-45', label: 'Add 33 and 45 buttons' } : undefined,
      addFix(r, 'tempo', 'Add a pitch fader', { deck: d }),
    ]);
  });
});

const ttOutput: Rule = rule('tt.output', ['turntable'], (r) => {
  if (isEmpty(r) || hasAudio(r)) return [];
  return [issue('tt.output', {
    severity: 'error', category: 'system',
    title: 'No sound output',
    detail: 'A turntable sends its sound to a mixer or an amplifier through a phono or line output. This one has none.',
    fix: { kind: 'setSystem', patch: { audio: '2-out', ...(r.build.system.masterOut.length === 0 ? { masterOut: ['rca'] as Array<'rca'> } : {}) }, label: 'Add a phono and line output' },
  })];
});

/* --------------------------------- add-on ---------------------------------- */

const addonControl: Rule = rule('addon.control', ['addon'], (r) => {
  if (isEmpty(r) || r.primitives.some((p) => isControl(p.prim))) return [];
  return [issue('addon.control', {
    severity: 'error', category: 'completeness',
    title: 'Nothing to press, turn or slide',
    detail: 'An add-on unit needs at least one control. Add a button grid, a bank of knobs or a row of faders.',
    fix: addFix(r, 'button-grid', 'Add a button grid'),
  })];
});

const addonConnection: Rule = rule('addon.connection', ['addon'], (r) => {
  const s = r.build.system;
  if (isEmpty(r) || s.usbPorts > 0 || (s.midiPorts ?? 0) > 0 || hasAudio(r)) return [];
  return [issue('addon.connection', {
    severity: 'error', category: 'system',
    title: 'No way to connect it',
    detail: 'An add-on unit talks to a computer or other gear over USB or MIDI, or passes sound through audio sockets. This one has none of them.',
    fix: { kind: 'setSystem', patch: { usbPorts: 1 }, label: 'Add a USB port' },
  })];
});

export const completenessRules: Rule[] = [
  ttPlatter, ttTonearm, ttStart, ttSpeed, ttOutput, addonControl, addonConnection,
  empty, sparse, needsDeck, deckPlay, deckCue, deckTempo, deckNudge, deckHotcues,
  blend, channelsPerDeck, masterLevel, headphoneCue, browseLaptop, playerMultiDeck,
  mixerChannels, mixerTrim, mixerCue, mixerHeadphoneLevel, mixerNoCrossfader, mixerMidiOnly, mixerHasDecks,
];
