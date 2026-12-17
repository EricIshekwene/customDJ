/**
 * SYSTEM — do the controls on top match the electronics and sockets inside?
 * (standalone needs, headphone / mic / booth paths, master output, power budget, link, external inputs)
 */
import { estimatePowerW } from '../pricing/engine';
import { COST } from '../pricing/costTable';
import { hasCap } from '../resolve';
import type { Rule, SystemSpec } from '../types';
import { MAX_CHANNELS } from '../defaults';
import { ALL_BASES, GEAR_BASES, addFix, anyChannelHas, firstFreeUpTo, hasAudio, isEmpty, isStandalone, issue, rule, withFixes } from './util';

const modeWord = (r: Parameters<Rule['check']>[0]): string => (r.build.system.mode === 'hybrid' ? 'hybrid' : 'standalone');

const standaloneDisplay: Rule = rule('standalone.display', GEAR_BASES, (r) => {
  if (isEmpty(r) || !isStandalone(r) || hasCap(r, 'deck.display') || hasCap(r, 'display.main')) return [];
  const fix = r.build.base === 'player'
    ? addFix(r, 'deck-display', 'Add a deck display', { deck: r.decks[0] ?? 1 }) ?? addFix(r, 'main-display', 'Add a main display')
    : addFix(r, 'main-display', 'Add a main display');
  return [issue('standalone.display', {
    severity: 'error', category: 'system',
    title: 'Standalone playback needs a screen',
    detail: `In ${modeWord(r)} mode there is no laptop to look at, so the unit needs its own display to show your tracks and waveforms.`,
    fix,
  })];
});

/**
 * Choosing a track without a laptop needs a browse knob or a touch screen. The text follows the parts:
 * when the build has screens that are not touch screens it says so, and offers to make one a touch screen.
 */
const standaloneBrowse: Rule = rule('standalone.browse', GEAR_BASES, (r) => {
  if (isEmpty(r) || !isStandalone(r)) return [];
  const screens = r.primitives.filter((p) => p.prim.kind === 'screen');
  const touch = hasCap(r, 'display.touch') || screens.some((p) => p.prim.kind === 'screen' && p.prim.touch);
  if (hasCap(r, 'browse.encoder') || touch) return [];
  const screenMods = [...new Set(screens.map((p) => p.moduleId))].flatMap((id) => r.modules.filter((m) => m.placed.id === id));
  // a screen part with a "touch" switch that is off can be turned into a touch screen with one tap
  const canTouch = screenMods.find((m) => m.def.params.some((p) => p.key === 'touch' && p.type === 'toggle') && m.params.touch === false);
  const n = screens.length;
  const base = issue('standalone.browse', {
    severity: 'error', category: 'system', moduleIds: screenMods.map((m) => m.placed.id),
    title: n === 0 ? 'No way to choose a track' : n === 1 ? 'No way to choose a track: the screen is not touch' : 'No way to choose a track: the screens are not touch',
    detail: n === 0
      ? `In ${modeWord(r)} mode you pick music on the unit itself, so it needs a browse knob or a touch screen to scroll your library and load a track.`
      : `In ${modeWord(r)} mode you pick music on the unit itself. Your ${n === 1 ? 'screen shows' : `${n} screens show`} the track but ${n === 1 ? 'is not a touch screen' : 'are not touch screens'}, so you cannot scroll or load from ${n === 1 ? 'it' : 'them'}. Add a browse knob${canTouch ? ', or make a screen a touch screen' : ''}.`,
  });
  return [withFixes(base, [
    addFix(r, 'browse', 'Add a browse knob'),
    canTouch ? { kind: 'setParam', moduleId: canTouch.placed.id, key: 'touch', value: true, label: 'Make the screen a touch screen' } : undefined,
  ])];
});

const standaloneMedia: Rule = rule('standalone.media', GEAR_BASES, (r) => {
  if (isEmpty(r) || !isStandalone(r) || r.build.system.mediaSlots >= 1) return [];
  return [issue('standalone.media', {
    severity: 'error', category: 'system',
    title: 'Nowhere to plug in your music',
    detail: `A ${modeWord(r)} unit plays from a USB stick or SD card, but this build has no media slot. Add at least one.`,
    fix: { kind: 'setSystem', patch: { mediaSlots: 1 }, label: 'Add a USB media slot' },
  })];
});

const standaloneAudio: Rule = rule('standalone.audio', GEAR_BASES, (r) => {
  if (isEmpty(r) || !isStandalone(r) || hasAudio(r)) return [];
  const patch: Partial<SystemSpec> = { audio: '2-out' };
  if (r.build.system.masterOut.length === 0) patch.masterOut = ['rca'];
  return [issue('standalone.audio', {
    severity: 'error', category: 'system',
    title: 'Standalone playback needs a sound card',
    detail: 'With no computer attached, the unit has to turn your tracks into sound itself. Add a built-in audio output.',
    fix: { kind: 'setSystem', patch, label: 'Add a stereo audio output' },
  })];
});

const headphoneSocket: Rule = rule('system.headphone-socket', ALL_BASES, (r) => {
  if (!hasAudio(r) || r.build.system.headphones.length > 0) return [];
  if (!r.globalCaps.has('mix.headphoneLevel') && !anyChannelHas(r, 'mix.cue')) return [];
  return [issue('system.headphone-socket', {
    severity: 'warning', category: 'system',
    title: 'Headphone controls but no headphone socket',
    detail: 'You have headphone cue controls on top, but nowhere to plug headphones in. Add a headphone socket.',
    fix: { kind: 'setSystem', patch: { headphones: ['6.35', '3.5'] }, label: 'Add headphone sockets' },
  })];
});

const headphonesNoAudio: Rule = rule('system.headphones-no-audio', ALL_BASES, (r) => {
  if (isEmpty(r) || hasAudio(r) || r.build.system.headphones.length === 0) return [];
  return [issue('system.headphones-no-audio', {
    severity: 'info', category: 'system',
    title: 'Headphone sockets do nothing without a sound card',
    detail: 'With no built-in sound card, sound comes from your computer, so the headphone sockets on this unit are not wired up or priced. You can remove them.',
    fix: { kind: 'setSystem', patch: { headphones: [] }, label: 'Remove the headphone sockets' },
  })];
});

const micInput: Rule = rule('system.mic-input', ALL_BASES, (r) => {
  if (!hasAudio(r) || r.build.system.micInputs > 0 || !r.globalCaps.has('mix.micLevel')) return [];
  return [issue('system.mic-input', {
    severity: 'warning', category: 'system',
    title: 'Mic controls but no mic input',
    detail: 'There is a microphone level control on top, but no socket to plug a microphone into.',
    fix: { kind: 'setSystem', patch: { micInputs: 1 }, label: 'Add a microphone input' },
  })];
});

const micControl: Rule = rule('system.mic-control', ALL_BASES, (r) => {
  if (isEmpty(r) || !hasAudio(r) || r.build.system.micInputs <= 0 || r.globalCaps.has('mix.micLevel')) return [];
  return [issue('system.mic-control', {
    severity: 'info', category: 'system',
    title: 'Mic input with no mic level control',
    detail: 'The microphone socket will work at a fixed level. Add a mic section if you want to set its volume from the faceplate.',
    fix: addFix(r, 'mic', 'Add a mic level knob'),
  })];
});

const boothOut: Rule = rule('system.booth-out', ALL_BASES, (r) => {
  if (!hasAudio(r) || r.build.system.boothOut || !r.globalCaps.has('mix.boothLevel')) return [];
  return [issue('system.booth-out', {
    severity: 'warning', category: 'system',
    title: 'Booth level knob but no booth output',
    detail: 'The booth knob sets the volume of your own monitor speakers, but there is no booth output on the back to feed them.',
    fix: { kind: 'setSystem', patch: { boothOut: true }, label: 'Add a booth output' },
  })];
});

const boothControl: Rule = rule('system.booth-control', ALL_BASES, (r) => {
  if (isEmpty(r) || !hasAudio(r) || !r.build.system.boothOut || r.globalCaps.has('mix.boothLevel')) return [];
  return [issue('system.booth-control', {
    severity: 'info', category: 'system',
    title: 'Booth output with no booth level knob',
    detail: 'Your monitor speakers will follow a fixed level. Add a booth knob to the master section if you want to turn them down separately.',
  })];
});

const masterOut: Rule = rule('system.master-out', ALL_BASES, (r) => {
  if (!hasAudio(r) || r.build.system.masterOut.length > 0) return [];
  return [issue('system.master-out', {
    severity: 'error', category: 'system',
    title: 'No main output to the speakers',
    detail: 'The build has a sound card but no master output socket, so there is nowhere to connect speakers or an amplifier.',
    fix: { kind: 'setSystem', patch: { masterOut: ['rca'] }, label: 'Add an RCA master output' },
  })];
});

/** a platter that needs real motor power: a belt-drive record platter turns on a small motor that USB power can feed */
const isMotor = (p: Parameters<Rule['check']>[0]['primitives'][number]): boolean =>
  p.prim.kind === 'jog' && p.prim.motorized && !(p.prim.record && p.prim.drive === 'belt');
const hasMotor = (r: Parameters<Rule['check']>[0]): boolean => r.primitives.some(isMotor);

const motorPower: Rule = rule('system.motor-power', ALL_BASES, (r) => {
  if (r.build.system.power !== 'usb-bus' || !hasMotor(r)) return [];
  const ids = [...new Set(r.primitives.filter(isMotor).map((p) => p.moduleId))];
  return [issue('system.motor-power', {
    severity: 'error', category: 'system', moduleIds: ids,
    title: "Motorized platters can't run from USB power",
    detail: 'A spinning platter needs a strong motor, far more than a USB cable can supply. Switch to a power adapter.',
    fix: { kind: 'setSystem', patch: { power: 'dc-adapter' }, label: 'Switch to a power adapter' },
  })];
});

const powerBudget: Rule = rule('system.power-budget', ALL_BASES, (r) => {
  if (isEmpty(r) || r.build.system.power !== 'usb-bus' || hasMotor(r)) return [];
  const watts = estimatePowerW(r);
  const shown = watts.toFixed(1);
  if (watts > COST.power.usbCLimit) {
    return [issue('system.power-budget', {
      severity: 'error', category: 'system',
      title: 'Too power-hungry for USB power',
      detail: `This build draws about ${shown} W, more than the ${COST.power.usbCLimit} W a USB-C ${isStandalone(r) ? 'power source' : 'port'} can deliver. It needs its own power adapter.`,
      fix: { kind: 'setSystem', patch: { power: 'dc-adapter' }, label: 'Switch to a power adapter' },
    })];
  }
  if (watts > COST.power.usb2BusLimit) {
    const standalone = isStandalone(r);
    return [issue('system.power-budget', {
      severity: 'info', category: 'system',
      title: standalone ? 'Needs a USB-C power source' : 'Plug it into a USB-C port',
      detail: standalone
        ? `This build draws about ${shown} W, so it needs a USB-C power source such as a USB-C charger or power bank. Older USB-A supplies give only ${COST.power.usb2BusLimit} W. Or switch to a power adapter.`
        : `This build draws about ${shown} W. Older USB-A ports give only ${COST.power.usb2BusLimit} W, so use a USB-C port or switch to a power adapter.`,
      fix: { kind: 'setSystem', patch: { power: 'dc-adapter' }, label: 'Switch to a power adapter' },
    })];
  }
  return [];
});

const linkController: Rule = rule('system.link-controller', GEAR_BASES, (r) => {
  if (!r.build.system.link || r.build.system.mode !== 'controller') return [];
  return [issue('system.link-controller', {
    severity: 'info', category: 'system',
    title: 'Network link is not used in controller mode',
    detail: 'The link port syncs standalone players with each other. With a laptop running the show, the software handles that, so you could drop it.',
    fix: { kind: 'setSystem', patch: { link: false }, label: 'Remove the link port' },
  })];
});

const inputsNoChannels: Rule = rule('system.inputs-no-channels', GEAR_BASES, (r) => {
  const { lineInputs, phonoInputs } = r.build.system;
  if (isEmpty(r) || !hasAudio(r) || lineInputs + phonoInputs <= 0 || r.channels.length > 0) return [];
  const ch = firstFreeUpTo(r.channels, MAX_CHANNELS) ?? 1;
  return [issue('system.inputs-no-channels', {
    severity: 'warning', category: 'system',
    title: 'External inputs but no channel strips',
    detail: 'You have inputs for turntables or players on the back, but no channel strip to control their volume and EQ.',
    fix: addFix(r, 'channel-strip', `Add a channel strip for channel ${ch}`, { channel: ch }),
  })];
});

const inputsNoAudioIn: Rule = rule('system.inputs-no-audio-in', ALL_BASES, (r) => {
  const { lineInputs, phonoInputs, audio } = r.build.system;
  if (isEmpty(r) || lineInputs + phonoInputs <= 0 || audio === '4-in-4-out') return [];
  if (audio === 'none') {
    return [issue('system.inputs-no-audio-in', {
      severity: 'info', category: 'system',
      title: 'Input sockets do nothing without a sound card',
      detail: 'With no built-in sound card there is nothing for turntables or players to plug into, so the line and phono inputs are not wired up. You can remove them.',
      fix: { kind: 'setSystem', patch: { lineInputs: 0, phonoInputs: 0 }, label: 'Remove the inputs' },
    })];
  }
  return [issue('system.inputs-no-audio-in', {
    severity: 'warning', category: 'system',
    title: 'Input sockets but the sound card has no inputs',
    detail: 'You have line or phono inputs on the back, but the sound card you picked only plays out. Choose the 4-in / 4-out sound card so external players and turntables can be heard.',
    fix: { kind: 'setSystem', patch: { audio: '4-in-4-out' }, label: 'Switch to the 4-in / 4-out sound card' },
  })];
});

export const systemRules: Rule[] = [
  standaloneDisplay, standaloneBrowse, standaloneMedia, standaloneAudio,
  masterOut, motorPower, powerBudget,
  headphoneSocket, micInput, boothOut, inputsNoAudioIn, inputsNoChannels,
  headphonesNoAudio, micControl, boothControl, linkController,
];
