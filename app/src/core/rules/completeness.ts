/**
 * COMPLETENESS — does this build have what it needs to work as an instrument?
 * Errors only for builds that cannot work; warnings for things a DJ will regret; info for valid but unusual choices.
 */
import type { Issue, Rule } from '../types';
import {
  ALL_BASES, addFix, anyChannelHas, channelHas, deckHas, decksOf, firstFree, hasAudio, isEmpty, isStandalone, issue, listNums, rule, subjectHave,
} from './util';

const NOUN = { controller: 'controller', player: 'player', mixer: 'mixer' } as const;

const empty: Rule = rule('build.empty', ALL_BASES, (r) => {
  if (!isEmpty(r)) return [];
  const base = r.build.base;
  const first = base === 'mixer' ? 'a channel strip' : base === 'player' ? 'a jog wheel or transport section' : 'a deck section';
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
    detail: 'A controller needs at least one deck: the controls that start, stop and steer a track. Add a transport section to create deck 1.',
    fix: addFix(r, 'transport', 'Add play and cue for deck 1', { deck: 1 }),
  })];
});

const deckPlay: Rule = rule('deck.play', ['controller', 'player'], (r) => decksOf(r)
  .filter((d) => !deckHas(r, d, 'deck.play'))
  .map((d) => issue('deck.play', {
    subject: d, deck: d, severity: 'error', category: 'completeness',
    title: `Deck ${d} has no play button`,
    detail: 'Without a play button you cannot start or stop the track on this deck. Put it anywhere you like, but it has to be there.',
    fix: addFix(r, 'transport', `Add play and cue to deck ${d}`, { deck: d }),
  })));

const deckCue: Rule = rule('deck.cue', ['controller', 'player'], (r) => decksOf(r)
  .filter((d) => !deckHas(r, d, 'deck.cue'))
  .map((d) => issue('deck.cue', {
    subject: d, deck: d, severity: r.build.base === 'player' ? 'error' : 'warning', category: 'completeness',
    title: `Deck ${d} has no cue button`,
    detail: r.build.base === 'player'
      ? 'A player needs a cue button to set and jump back to the start point of a track. It is how you line up the next mix.'
      : 'The cue button sets and jumps back to the start point of a track. Without it, lining up the next mix is slow and fiddly.',
    fix: addFix(r, 'transport', `Add play and cue to deck ${d}`, { deck: d }),
  })));

const deckTempo: Rule = rule('deck.tempo', ['controller', 'player'], (r) => decksOf(r)
  .filter((d) => !deckHas(r, d, 'deck.tempo'))
  .map((d) => issue('deck.tempo', {
    subject: d, deck: d, severity: 'warning', category: 'completeness',
    title: `Deck ${d} has no tempo control`,
    detail: 'Without a tempo fader you cannot match speeds by hand. You would rely on the sync button for every mix.',
    fix: addFix(r, 'tempo', `Add a tempo fader to deck ${d}`, { deck: d }),
  })));

const deckNudge: Rule = rule('deck.nudge', ['controller', 'player'], (r) => {
  const player = r.build.base === 'player';
  return decksOf(r)
    .filter((d) => (player ? !deckHas(r, d, 'deck.jog') : !deckHas(r, d, 'deck.jog') && !deckHas(r, d, 'deck.pitchBend')))
    .map((d) => issue('deck.nudge', {
      subject: d, deck: d, severity: 'warning', category: 'completeness',
      title: player ? `Deck ${d} has no jog wheel` : `Deck ${d} has no jog or pitch bend`,
      detail: player
        ? 'The jog wheel is how you nudge a track into time, scratch and find a spot quickly. A player without one is hard to mix on.'
        : 'You have no way to nudge a track forward or back to keep two beats together, or to scratch. Add a jog wheel or pitch bend buttons.',
      fix: addFix(r, 'jog', `Add a jog wheel to deck ${d}`, { deck: d }),
    }));
});

const deckHotcues: Rule = rule('deck.hotcues', ['controller'], (r) => r.decks
  .filter((d) => !deckHas(r, d, 'deck.hotcues') && !deckHas(r, d, 'deck.pads'))
  .map((d) => issue('deck.hotcues', {
    subject: d, deck: d, severity: 'info', category: 'completeness',
    title: `Deck ${d} has no hot cues or pads`,
    detail: 'That is a valid, minimal layout. Pads let you jump to saved points in a track and trigger loops or samples, if you want them later.',
    fix: addFix(r, 'pads', `Add performance pads to deck ${d}`, { deck: d }),
  })));

/** number of mixer channels that actually have a volume fader */
const fadedChannels = (r: Parameters<Rule['check']>[0]): number[] => r.channels.filter((c) => channelHas(r, c, 'mix.channelFader'));

const blend: Rule = rule('mix.blend', ['controller'], (r) => {
  if (r.decks.length < 2) return [];
  if (r.globalCaps.has('mix.crossfader') || fadedChannels(r).length >= 2) return [];
  return [issue('mix.blend', {
    severity: 'error', category: 'completeness',
    title: 'No way to blend between your decks',
    detail: 'With two or more decks you need a crossfader or a volume fader per channel to move from one track to the next. Right now there is neither.',
    fix: addFix(r, 'crossfader', 'Add a crossfader') ?? addFix(r, 'channel-strip', 'Add a channel strip', { channel: firstFree(r.channels) }),
  })];
});

const channelsPerDeck: Rule = rule('mix.channels-per-deck', ['controller'], (r) => {
  const decks = r.decks.length;
  const strips = r.channels.length;
  if (decks < 2 || strips >= decks) return [];
  const ch = firstFree(r.channels);
  const fourOnTwo = decks >= 4 && strips > 0 && strips <= 2;
  return [issue('mix.channels-per-deck', {
    severity: 'warning', category: 'workflow',
    title: fourOnTwo ? `${decks} decks share only ${strips} channel strip${strips === 1 ? '' : 's'}` : strips === 0 ? 'Your decks have no channel strips' : `${decks} decks but only ${strips} channel strip${strips === 1 ? '' : 's'}`,
    detail: fourOnTwo
      ? 'Four decks on two channels means switching layers mid-mix, so you cannot set the level and EQ of every deck at once. Add a strip for each deck.'
      : 'Each deck normally gets its own channel strip (level, EQ, headphone cue) so you can shape every track separately. Add one per deck.',
    fix: addFix(r, 'channel-strip', `Add a channel strip for channel ${ch}`, { channel: ch }),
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
    fix: addFix(r, 'master', 'Add a master section'),
  })];
});

const headphoneCue: Rule = rule('mix.headphone-cue', ['controller'], (r) => {
  if (r.decks.length < 2 || !hasAudio(r)) return [];
  const cueButtons = anyChannelHas(r, 'mix.cue');
  const level = r.globalCaps.has('mix.headphoneLevel');
  if (cueButtons && level) return [];
  const fix = !level
    ? addFix(r, 'master', 'Add a master section with headphone level')
    : addFix(r, 'channel-strip', 'Add a channel strip with a cue button', { channel: firstFree(r.channels) });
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
    detail: `You have controls for ${r.decks.length} decks on one player. That is allowed, but you will also want a mixer section to blend them.`,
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

const mixerFader = perChannel('mixer.channel-fader', 'mix.channelFader', 'error', (who) => `${who} no volume fader`,
  'Every channel needs a fader (or level knob) to bring its sound in and out. Turn the fader on in that channel strip.');
const mixerTrim = perChannel('mixer.trim', 'mix.trim', 'warning', (who) => `${who} no trim`,
  'Trim (gain) matches a quiet track to a loud one before the fader. Without it, levels jump between tracks.');
const mixerEq = perChannel('mixer.eq', 'mix.eq', 'warning', (who) => `${who} no EQ`,
  'EQ knobs let you cut the bass of one track while bringing in another. Mixing without them sounds muddy.');
const mixerCue = perChannel('mixer.cue', 'mix.cue', 'warning', (who) => `${who} no headphone cue button`,
  'Without a cue button you cannot pre-listen to that channel in your headphones before the crowd hears it.');

const mixerHeadphoneLevel: Rule = rule('mix.headphone-level', ['mixer'], (r) => {
  if (isEmpty(r) || r.globalCaps.has('mix.headphoneLevel')) return [];
  return [issue('mix.headphone-level', {
    severity: 'warning', category: 'completeness',
    title: 'No headphone volume control',
    detail: 'You need a headphone level knob to hear the next track clearly over the room. Add it to the master section.',
    fix: addFix(r, 'master', 'Add a master section with headphone level'),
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
  if (isEmpty(r) || hasAudio(r)) return [];
  return [issue('mixer.midi-only', {
    severity: 'warning', category: 'system',
    title: 'This mixer passes no audio',
    detail: 'With no built-in sound card it only sends control messages to DJ software. To plug in players, turntables and speakers, add audio.',
    fix: { kind: 'setSystem', patch: { audio: '4-in-4-out', ...(r.build.system.masterOut.length === 0 ? { masterOut: ['xlr'] as Array<'xlr'> } : {}) }, label: 'Add a built-in sound card' },
  })];
});

const mixerHasDecks: Rule = rule('mixer.has-decks', ['mixer'], (r) => {
  if (r.decks.length === 0) return [];
  return [issue('mixer.has-decks', {
    severity: 'info', category: 'workflow',
    title: 'Deck controls on a mixer',
    detail: `You added deck controls for deck${r.decks.length === 1 ? '' : 's'} ${listNums(r.decks)}. That is your call: they will steer DJ software or linked players from the mixer.`,
  })];
});

export const completenessRules: Rule[] = [
  empty, needsDeck, deckPlay, deckCue, deckTempo, deckNudge, deckHotcues,
  blend, channelsPerDeck, masterLevel, headphoneCue, browseLaptop, playerMultiDeck,
  mixerChannels, mixerFader, mixerTrim, mixerEq, mixerCue, mixerHeadphoneLevel, mixerNoCrossfader, mixerMidiOnly, mixerHasDecks,
];
