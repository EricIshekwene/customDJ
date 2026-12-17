/**
 * COMPLETENESS — does this build have what it needs to work as an instrument?
 * Errors only for builds that cannot work; warnings for things a DJ will regret; info for valid but unusual choices.
 */
import { MAX_CHANNELS } from '../defaults';
import type { Issue, Rule } from '../types';
import {
  ALL_BASES, addFix, anyChannelHas, channelHas, count, deckHas, decksOf, firstFree, firstFreeUpTo, hasAudio, isEmpty, isStandalone, issue, listNums, rule, subjectHave, withFixes,
} from './util';

const NOUN = { controller: 'controller', player: 'player', mixer: 'mixer' } as const;

const empty: Rule = rule('build.empty', ALL_BASES, (r) => {
  if (!isEmpty(r)) return [];
  const base = r.build.base;
  const first = base === 'mixer' ? 'a channel strip' : base === 'player' ? 'a jog wheel or play and cue buttons' : 'a deck section';
  return [issue('build.empty', {
    severity: 'error', category: 'completeness',
    title: `Your ${NOUN[base]} is a blank canvas`,
    detail: `Nothing is on the faceplate yet. Pick a starting layout or add ${first} to begin, and the checklist will guide you from there.`,
  })];
});

const needsDeck: Rule = rule('controller.needs-deck', ['controller'], (r) => {
  if (isEmpty(r) || r.decks.length > 0) return [];
  return [issue('controller.needs-deck', {
    severity: 'error', category: 'completeness',
    title: 'Your controller has no deck',
    detail: 'A controller needs at least one deck: the controls that start, stop and steer a track. Add play and cue buttons to create deck 1.',
    fix: addFix(r, 'transport', 'Add play and cue buttons to deck 1', { deck: 1 }),
  })];
});

/**
 * One issue for every deck that misses the same thing, with the decks named ("Decks 3 and 4 have no play button")
 * and one fix per deck, instead of one identical row per deck.
 */
function perDeck(
  ruleId: string, r: Parameters<Rule['check']>[0], decks: number[],
  init: { severity: Issue['severity']; missing: string; detail: string; fix: (deck: number) => ReturnType<typeof addFix> },
): Issue[] {
  if (decks.length === 0) return [];
  const one = decks.length === 1;
  const base = issue(ruleId, {
    subject: decks.join('+'), deck: one ? decks[0] : undefined, severity: init.severity, category: 'completeness',
    moduleIds: r.modules.filter((m) => m.def.scope === 'deck' && decks.includes(m.placed.deck ?? 1)).map((m) => m.placed.id),
    title: `${subjectHave('Deck', decks)} ${init.missing}`,
    detail: one ? init.detail : init.detail.replace(/\bthis deck\b/g, 'those decks'),
  });
  return [{ ...withFixes(base, decks.map((d) => init.fix(d))), decks } as Issue];
}

/**
 * A deck with neither play nor cue gets ONE row ("no play or cue buttons"): both come from the same part and
 * the same fix, so two rows with the same button would read like a repeat. deck.cue covers decks that can play.
 */
const deckPlay: Rule = rule('deck.play', ALL_BASES, (r) => {
  const noPlay = decksOf(r).filter((d) => !deckHas(r, d, 'deck.play'));
  const neither = noPlay.filter((d) => !deckHas(r, d, 'deck.cue'));
  const playOnly = noPlay.filter((d) => deckHas(r, d, 'deck.cue'));
  const fix = (d: number): ReturnType<typeof addFix> => addFix(r, 'transport', `Add play and cue buttons to deck ${d}`, { deck: d });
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
  ];
});

const deckCue: Rule = rule('deck.cue', ALL_BASES, (r) => perDeck('deck.cue', r, decksOf(r).filter((d) => deckHas(r, d, 'deck.play') && !deckHas(r, d, 'deck.cue')), {
  severity: r.build.base === 'player' ? 'error' : 'warning', missing: 'no cue button',
  detail: r.build.base === 'player'
    ? 'A player needs a cue button to set and jump back to the start point of a track. It is how you line up the next mix.'
    : 'The cue button sets and jumps back to the start point of a track. Without it, lining up the next mix is slow and fiddly.',
  fix: (d) => addFix(r, 'transport', `Add play and cue buttons to deck ${d}`, { deck: d }),
}));

const deckTempo: Rule = rule('deck.tempo', ALL_BASES, (r) => perDeck('deck.tempo', r, decksOf(r).filter((d) => !deckHas(r, d, 'deck.tempo')), {
  severity: 'warning', missing: 'no tempo control',
  detail: 'Without a tempo fader you cannot match speeds by hand. You would rely on the sync button for every mix.',
  fix: (d) => addFix(r, 'tempo', `Add a tempo fader to deck ${d}`, { deck: d }),
}));

const deckNudge: Rule = rule('deck.nudge', ALL_BASES, (r) => {
  const player = r.build.base === 'player';
  const decks = decksOf(r).filter((d) => (player ? !deckHas(r, d, 'deck.jog') : !deckHas(r, d, 'deck.jog') && !deckHas(r, d, 'deck.pitchBend')));
  return perDeck('deck.nudge', r, decks, {
    severity: 'warning', missing: player ? 'no jog wheel' : 'no jog or pitch bend',
    detail: player
      ? 'The jog wheel is how you nudge a track into time, scratch and find a spot quickly. A player without one is hard to mix on.'
      : 'You have no way to nudge a track forward or back to keep two beats together, or to scratch. Add a jog wheel or pitch bend buttons.',
    fix: (d) => addFix(r, 'jog', `Add a jog wheel to deck ${d}`, { deck: d }),
  });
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
  return [issue('mix.blend', {
    severity: 'error', category: 'completeness',
    title: 'No way to blend between your decks',
    detail: 'With two or more decks you need a crossfader or a volume fader per channel to move from one track to the next. Right now there is neither.',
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
  return [issue('mix.channels-per-deck', {
    severity: 'warning', category: 'workflow', deck: forDeck ? ch : undefined,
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
  if (!mixer && (r.decks.length < 2 || !hasAudio(r))) return [];
  return [issue('mix.master-level', {
    severity: mixer ? 'error' : 'warning', category: 'completeness',
    title: 'No master volume control',
    detail: mixer
      ? 'A mixer needs a master level knob to set how loud the main output is. Without it you cannot control the room volume.'
      : 'Your build has its own sound card but no master level knob, so you could only change the main volume in software or on the speakers.',
    fix: addFix(r, 'master', 'Add a master level knob'),
  })];
});

const headphoneCue: Rule = rule('mix.headphone-cue', ['controller'], (r) => {
  if (r.decks.length < 2 || !hasAudio(r)) return [];
  const cueButtons = anyChannelHas(r, 'mix.cue');
  const level = r.globalCaps.has('mix.headphoneLevel');
  if (cueButtons && level) return [];
  const fix = !level
    ? addFix(r, 'master', 'Add master and headphone level knobs')
    : stripFix(r, 'Add a channel strip with a cue button');
  return [issue('mix.headphone-cue', {
    severity: 'warning', category: 'completeness',
    title: "You can't pre-listen in headphones",
    detail: !cueButtons && !level
      ? 'There are no headphone cue buttons and no headphone level knob, so you cannot hear the next track before the crowd does.'
      : !cueButtons
        ? 'No channel has a headphone cue button, so you cannot choose which track to hear in your headphones before you bring it in.'
        : 'There is no headphone level knob, so you cannot set how loud the next track is in your headphones.',
    fix,
  })];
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
  return [issue('mixer.channels', {
    severity: 'error', category: 'completeness',
    title: r.channels.length === 0 ? 'Your mixer has no channels' : 'Your mixer has only one channel',
    detail: 'Mixing means blending at least two sound sources, so a mixer needs two channel strips or more.',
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

const mixerTrim = perChannel('mixer.trim', 'mix.trim', 'warning', (who) => `${who} no trim`,
  'Trim (gain) matches a quiet track to a loud one before the fader. Without it, levels jump between tracks.');
const mixerCue = perChannel('mixer.cue', 'mix.cue', 'warning', (who) => `${who} no headphone cue button`,
  'Without a cue button you cannot pre-listen to that channel in your headphones before the crowd hears it.');

const mixerHeadphoneLevel: Rule = rule('mix.headphone-level', ['mixer'], (r) => {
  if (isEmpty(r) || r.globalCaps.has('mix.headphoneLevel')) return [];
  return [issue('mix.headphone-level', {
    severity: 'warning', category: 'completeness',
    title: 'No headphone volume control',
    detail: 'You need a headphone level knob to hear the next track clearly over the room. Add it to the master section.',
    fix: addFix(r, 'master', 'Add master and headphone level knobs'),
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

export const completenessRules: Rule[] = [
  empty, needsDeck, deckPlay, deckCue, deckTempo, deckNudge, deckHotcues,
  blend, channelsPerDeck, masterLevel, headphoneCue, browseLaptop, playerMultiDeck,
  mixerChannels, mixerTrim, mixerCue, mixerHeadphoneLevel, mixerNoCrossfader, mixerMidiOnly, mixerHasDecks,
];
