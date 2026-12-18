/**
 * The Connect step, tailored per kind of gear (round 9): a turntable is never asked about "Controller" or decks, a
 * mixer talks about its inputs and outputs, an add-on about USB and power. Pure: Connect.tsx renders it, tests read it.
 * Every choice a build already uses stays visible (a library unit with a sound card keeps its sound card row), so
 * nothing on the build becomes unreachable.
 */
import { getModuleDef } from '../../core/registry';
import type { BaseKind, Build, SystemSpec } from '../../core/types';

export type ConnectSection = 'mode' | 'audio' | 'power' | 'outputs' | 'inputs' | 'software';
export type ConnectCount = 'micInputs' | 'lineInputs' | 'phonoInputs' | 'mediaSlots' | 'usbPorts';

export interface ConnectPlan {
  lead: string;
  tail: string;
  sub: string;
  /** the sections in the order they are shown */
  sections: ConnectSection[];
  titles: Record<ConnectSection, string>;
  /** the words of the three ways it plays, in this kind of gear's words */
  modes: Array<{ value: SystemSpec['mode']; label: string; hint: string }>;
  /** the sound card tiles' words */
  audioHint: Partial<Record<SystemSpec['audio'], string>>;
  /** round 13: the sound card tiles on offer, in order (a turntable's USB out is none or 2-out); the build's own
   *  choice always stays on offer, so nothing on the build becomes unreachable */
  audioOptions: Array<SystemSpec['audio']>;
  /** which rows of the outputs section */
  booth: boolean;
  headphones: boolean;
  /** which steppers of the inputs section, with their help in this kind's words */
  counts: Array<{ key: ConnectCount; label: string; min: number; max: number; help?: string }>;
  midi: boolean;
  link: boolean;
  usbLabel: string;
}

const TITLES: Record<ConnectSection, string> = {
  mode: 'How it plays', audio: 'Sound card', power: 'Power', outputs: 'Outputs', inputs: 'Inputs and ports', software: 'Works with',
};

const scopeCount = (build: Build, scope: 'deck' | 'channel'): number =>
  new Set(build.modules.filter((m) => getModuleDef(m.type)?.scope === scope).map((m) => (scope === 'deck' ? m.deck : m.channel) ?? 1)).size;
const hasType = (build: Build, re: RegExp): boolean => build.modules.some((m) => re.test(m.type));

/** The Connect step for this build: the base decides the questions, the parts on the board decide the extras. */
export function connectPlan(build: Build, maxChannels: number): ConnectPlan {
  const base: BaseKind = build.base;
  const sys = build.system;
  const channels = scopeCount(build, 'channel');
  const decks = scopeCount(build, 'deck');
  const browses = hasType(build, /browse|media|display/);
  const mic = hasType(build, /mic/) || sys.micInputs > 0;
  const usesAudio = sys.audio !== 'none';
  const plan: ConnectPlan = {
    lead: 'Connect.', tail: 'How will you play it?', sub: 'Choose how it plays, how it is powered and what plugs in.',
    sections: ['mode', 'audio', 'power', 'outputs', 'inputs', 'software'],
    titles: { ...TITLES },
    modes: [
      { value: 'controller', label: 'Controller', hint: 'Plugs into a laptop, tablet or phone that runs the music.' },
      { value: 'standalone', label: 'Standalone', hint: 'Plays from USB drives or cards. No computer needed.' },
      { value: 'hybrid', label: 'Hybrid', hint: 'Works on its own and as a controller.' },
    ],
    audioHint: {},
    audioOptions: ['none', '2-out', '4-out', '4-in-4-out'],
    booth: true, headphones: true,
    counts: [
      { key: 'micInputs', label: 'Mic inputs', min: 0, max: 2 },
      { key: 'lineInputs', label: 'Line inputs', min: 0, max: maxChannels, help: 'For media players and other line-level gear.' },
      { key: 'phonoInputs', label: 'Phono inputs', min: 0, max: maxChannels, help: 'For turntables.' },
      { key: 'mediaSlots', label: 'Media slots', min: 0, max: 3, help: 'USB drive and card slots for standalone playback.' },
      { key: 'usbPorts', label: 'Laptop USB ports', min: 1, max: 2, help: 'Two ports make DJ changeovers seamless.' },
    ],
    midi: true, link: true, usbLabel: 'Laptop USB ports',
  };

  if (base === 'controller') {
    // a controller with no mixer channels has nothing to plug turntables or players into
    if (channels === 0 && sys.phonoInputs === 0 && sys.lineInputs === 0) plan.counts = plan.counts.filter((c) => c.key !== 'phonoInputs' && c.key !== 'lineInputs');
    if (decks > 0) plan.sub = `Choose how it plays, how it is powered and what plugs in. ${decks === 1 ? 'One deck' : `${decks} decks`} on the board.`;
    return plan;
  }

  if (base === 'player') {
    plan.tail = 'Where does the music come from?';
    plan.sub = 'A player reads tracks from USB drives and cards, or from a laptop, and sends its sound to a mixer.';
    plan.modes = [
      { value: 'standalone', label: 'From drives and cards', hint: 'Plays tracks from USB drives or SD cards. No computer needed.' },
      { value: 'hybrid', label: 'Drives or a laptop', hint: 'Plays on its own, and can also drive DJ software.' },
      { value: 'controller', label: 'Laptop only', hint: 'Every track comes from the software on a laptop.' },
    ];
    plan.titles.mode = 'Where the music comes from';
    plan.titles.outputs = 'Sound out';
    plan.booth = sys.boothOut;
    plan.counts = [
      { key: 'mediaSlots', label: 'Media slots', min: 0, max: 3, help: 'USB drive and card slots for the tracks.' },
      { key: 'usbPorts', label: 'Laptop USB ports', min: 1, max: 2, help: 'For DJ software, or to load tracks from a computer.' },
      ...(mic ? [{ key: 'micInputs' as const, label: 'Mic inputs', min: 0, max: 2 }] : []),
    ];
    plan.sections = ['mode', 'outputs', 'inputs', 'power', 'audio', 'software'];
    plan.titles.inputs = 'Media and ports';
    return plan;
  }

  if (base === 'mixer') {
    plan.tail = 'What plugs in, and where does it go?';
    plan.sub = `A mixer is its inputs and outputs: turntables and players in, speakers, booth and headphones out.${channels ? ` ${channels} ${channels === 1 ? 'channel' : 'channels'} on the board.` : ''}`;
    plan.sections = ['inputs', 'outputs', 'audio', 'power', 'software'];
    if (sys.mode !== 'controller' || browses) plan.sections.splice(4, 0, 'mode');
    plan.titles.inputs = 'Inputs';
    plan.titles.audio = 'Sound card for a laptop';
    plan.titles.software = 'Works with';
    plan.audioHint = { none: 'No laptop sound: the mixer only mixes what plugs in.', '4-in-4-out': 'Plays and records with DJ software on a laptop.' };
    const most = Math.max(maxChannels, channels);
    plan.counts = [
      { key: 'phonoInputs', label: 'Phono inputs', min: 0, max: most, help: 'For turntables: one per channel that takes a record player.' },
      { key: 'lineInputs', label: 'Line inputs', min: 0, max: most, help: 'For media players, samplers and other line-level gear.' },
      { key: 'micInputs', label: 'Mic inputs', min: 0, max: 2, help: 'For a microphone on the front or the back.' },
      { key: 'usbPorts', label: 'Laptop USB ports', min: 1, max: 2, help: 'Two ports make DJ changeovers seamless.' },
      ...(sys.mediaSlots > 0 ? [{ key: 'mediaSlots' as const, label: 'Media slots', min: 0, max: 3 }] : []),
    ];
    return plan;
  }

  if (base === 'turntable') {
    plan.tail = 'Where does the sound go?';
    plan.sub = 'A turntable sends its sound out to a mixer or a phono preamp. Pick its leads, its power and an optional USB out.';
    // a turntable plays records: no question about controllers, decks or what it plays from
    plan.sections = ['outputs', 'power', ...(usesAudio || sys.usbPorts > 0 ? ['audio' as const] : []), 'inputs'];
    plan.titles.outputs = 'Sound out';
    plan.titles.audio = 'USB out';
    plan.titles.inputs = 'Ports';
    plan.audioHint = { none: 'Only the analogue leads.', '2-out': 'Also records your vinyl to a computer over USB.' };
    // a turntable's USB out is one stereo pair or nothing: no cue output, no inputs (R10-7)
    plan.audioOptions = ['none', '2-out', ...(sys.audio !== 'none' && sys.audio !== '2-out' ? [sys.audio] : [])];
    plan.booth = false;
    plan.headphones = sys.headphones.length > 0;
    plan.counts = [{ key: 'usbPorts', label: 'USB out', min: 0, max: 1, help: 'Record your vinyl to a computer.' }];
    plan.midi = sys.midiPorts !== undefined && sys.midiPorts > 0;
    plan.link = false;
    plan.usbLabel = 'USB out';
    return plan;
  }

  // add-on: it plugs into a laptop or the main controller: USB and power first
  plan.tail = 'How does it plug in?';
  plan.sub = 'An add-on joins your main setup over USB. Pick how it is powered, its ports and the software it talks to.';
  plan.sections = ['power', 'inputs', 'software', ...(usesAudio ? ['audio' as const, 'outputs' as const] : [])];
  plan.titles.inputs = 'USB and ports';
  plan.counts = [
    { key: 'usbPorts', label: 'USB ports', min: 1, max: 2, help: 'One to the laptop; a second passes the connection on.' },
    ...(sys.micInputs > 0 ? [{ key: 'micInputs' as const, label: 'Mic inputs', min: 0, max: 2 }] : []),
  ];
  plan.link = sys.link;
  plan.usbLabel = 'USB ports';
  return plan;
}
