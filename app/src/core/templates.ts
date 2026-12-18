import { autoArrange } from './arrange';
import { loadCatalog } from './catalog';
import { emptyBuild, uid } from './defaults';
import { getModuleDef } from './registry';
import type { BaseKind, Build, Chassis, Look, Params, PlacedModule, SystemSpec } from './types';

export interface TemplateInfo {
  id: string;
  base: BaseKind;
  name: string;
  blurb: string;
}

interface Spec { type: string; deck?: number; channel?: number; params?: Params }
interface Template extends TemplateInfo {
  modules: Spec[];
  chassis?: Partial<Chassis>;
  look?: Partial<Look>;
  system?: Partial<SystemSpec>;
}

/** the same module on several decks / channels */
const perDeck = (decks: number[], specs: Spec[]): Spec[] => decks.flatMap((deck) => specs.map((s) => ({ ...s, deck })));
const strips = (n: number, params: Params = {}): Spec[] =>
  Array.from({ length: n }, (_, i) => ({ type: 'channel-strip', channel: i + 1, params }));

const TEMPLATE_DEFS: Template[] = [
  /* ---------------- controllers ---------------- */
  {
    id: 'ctl-essentials', base: 'controller', name: 'Two-deck essentials',
    blurb: 'Two jogs, eight pads a side, a two-channel mixer. Everything you need, nothing you never touch.',
    modules: [
      ...perDeck([1, 2], [
        { type: 'loop', params: { variant: 'buttons' } },
        { type: 'jog', params: { size: '6in', center: 'led-marker' } },
        { type: 'tempo', params: { travel: 'standard' } },
        { type: 'transport', params: { style: 'controller-rect', arrangement: 'vertical', shift: true } },
        { type: 'pads', params: { grid: '2x4', padSize: 'medium' } },
      ]),
      { type: 'browse', params: { loads: '2' } },
      ...strips(2, { travel: '45', meter: '5' }),
      { type: 'master', params: { booth: false, meter: false } },
      { type: 'crossfader' },
    ],
    system: { mode: 'controller', audio: '4-out', power: 'usb-bus', masterOut: ['rca'], boothOut: false, headphones: ['6.35', '3.5'], micInputs: 0 },
  },
  {
    id: 'ctl-performance', base: 'controller', name: 'Four-channel performance',
    blurb: 'Big jogs with on-platter displays, stems, effects and a four-channel mixer for when two decks are not enough.',
    modules: [
      ...perDeck([1, 2], [
        { type: 'deck-select', params: { layer: false } },
        { type: 'loop', params: { variant: 'both', beatJump: true } },
        { type: 'jog', params: { size: '7in', center: 'lcd', side: 'finger-grooves', tensionAdjust: true, slipButton: true, vinylButton: true } },
        { type: 'tempo', params: { travel: 'long', reset: true } },
        { type: 'stems', params: { variant: 'buttons-fx' } },
        { type: 'transport', params: { style: 'club-round', shift: true } },
        { type: 'pads', params: { grid: '2x4', padSize: 'large', velocity: true, modes: '8' } },
      ]),
      { type: 'browse', params: { loads: '4', size: '30', ledRing: true } },
      { type: 'fx-unit', params: { variant: 'knobs' } },
      { type: 'mic', params: { mics: '1' } },
      ...strips(4, { travel: '60', meter: '10', filterRing: true, xfAssign: true }),
      { type: 'master', params: { booth: true } },
      { type: 'crossfader', params: { tech: 'magnetic', reverse: true } },
    ],
    chassis: { faceMaterial: 'aluminum', faceFinish: 'anodized', faceColor: '#202227', color: '#131416', height: 56 },
    look: { accent: '#19b8ff' },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'dc-adapter', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 1, lineInputs: 2, usbPorts: 2 },
  },
  {
    id: 'ctl-battle', base: 'controller', name: 'Battle and scratch',
    blurb: 'Motorized vinyl platters, a contactless crossfader, effect paddles and pitch faders across the top.',
    modules: [
      ...perDeck([1, 2], [
        { type: 'tempo', params: { travel: 'long', orientation: 'horizontal', rangeButton: true, keylock: true } },
        { type: 'jog', params: { size: '7in', motorized: true, top: 'vinyl', side: 'dimpled', ring: 'none', center: 'none' } },
        { type: 'transport', params: { style: 'controller-rect', arrangement: 'horizontal', sync: false, shift: true } },
        { type: 'pads', params: { grid: '2x4', padSize: 'large', modes: '4' } },
      ]),
      { type: 'browse', params: { loads: '2' } },
      { type: 'fx-unit', params: { variant: 'paddles', paddles: '2' } },
      ...strips(2, { travel: '45', meter: '10', faderTech: 'magnetic', eq: '3', width: '50' }),
      { type: 'master', params: { booth: true, layout: 'column' } },
      { type: 'crossfader', params: { tech: 'magnetic', reverse: true, tension: true, cutIn: true, cap: 'fat' } },
    ],
    chassis: { material: 'steel', faceMaterial: 'steel', faceFinish: 'matte', faceColor: '#17171a', height: 70 },
    look: { accent: '#ff2d55' },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 0, phonoInputs: 2, usbPorts: 2 },
  },
  {
    id: 'ctl-pocket', base: 'controller', name: 'Pocket',
    blurb: 'A backpack-sized board: compact jogs, four pads a side, short faders, pitch across the top. Runs off one cable.',
    modules: [
      ...perDeck([1, 2], [
        { type: 'jog', params: { size: 'compact', top: 'textured', side: 'ribbed', ring: 'none' } },
        { type: 'tempo', params: { travel: 'short', orientation: 'horizontal', rangeButton: false, keylock: false } },
        { type: 'transport', params: { style: 'compact', arrangement: 'vertical' } },
        { type: 'pads', params: { grid: '2x2', padSize: 'small', modes: 'none' } },
      ]),
      { type: 'browse', params: { loads: '2', size: '20', back: false, view: false } },
      ...strips(2, { travel: '45', meter: 'none', eq: '2', filter: false, width: '38' }),
      { type: 'master', params: { booth: false, meter: false, masterCue: false, layout: 'row' } },
      { type: 'crossfader', params: { curve: false } },
    ],
    chassis: { material: 'polycarbonate', finish: 'satin', color: '#e9e9ec', faceMaterial: 'polycarbonate', faceFinish: 'matte', faceColor: '#f4f4f6', height: 34, corner: 16 },
    look: { accent: '#0a84ff', capColor: '#d9d9de', buttonColor: '#e2e2e6', padColor: '#d4d4da', legendColor: '#4a4a50' },
    system: { mode: 'controller', audio: '4-out', power: 'usb-bus', masterOut: ['rca'], boothOut: false, headphones: ['3.5'], micInputs: 0 },
  },

  /* ---------------- players ---------------- */
  {
    id: 'ply-club', base: 'player', name: 'Club-style player',
    blurb: 'Full-size platter, long-throw tempo fader, hot cue row and a big tilted touch screen. Plays from a stick, no laptop.',
    modules: [
      { type: 'deck-display', deck: 1, params: { size: '9in', touch: true, tilt: 14, content: 'waveform' } },
      { type: 'browse', params: { loads: '0', size: '30' } },
      { type: 'hotcues', deck: 1, params: { count: '8', deleteButton: true } },
      { type: 'search', deck: 1, params: { strip: 'long', trackButtons: true, searchButtons: true } },
      { type: 'loop', deck: 1, params: { variant: 'buttons', beatJump: true } },
      { type: 'transport', deck: 1, params: { style: 'club-round', arrangement: 'vertical', sync: true } },
      { type: 'jog', deck: 1, params: { size: 'club', center: 'lcd', side: 'finger-grooves', tensionAdjust: true, vinylButton: true, slipButton: true } },
      { type: 'tempo', deck: 1, params: { travel: 'long', reset: true, pitchBend: false } },
    ],
    chassis: { height: 78, faceMaterial: 'aluminum', faceFinish: 'matte', faceColor: '#1a1a1d' },
    look: { accent: '#19b8ff' },
    system: { mode: 'standalone', audio: '2-out', power: 'internal-psu', masterOut: ['rca'], headphones: [], mediaSlots: 2, link: true, usbPorts: 1, micInputs: 0 },
  },
  {
    id: 'ply-compact', base: 'player', name: 'Compact player',
    blurb: 'A smaller standalone deck with a row of pads instead of hot cue buttons. The crossover the club players never made.',
    modules: [
      { type: 'deck-display', deck: 1, params: { size: '5in', touch: true, tilt: 10 } },
      { type: 'browse', params: { loads: '0' } },
      { type: 'loop', deck: 1, params: { variant: 'encoder' } },
      { type: 'jog', deck: 1, params: { size: '6in', center: 'led-marker', side: 'knurled' } },
      { type: 'tempo', deck: 1, params: { travel: 'standard' } },
      { type: 'transport', deck: 1, params: { style: 'controller-rect', arrangement: 'vertical' } },
      { type: 'pads', deck: 1, params: { grid: '2x4', padSize: 'medium', modes: 'none' } },
    ],
    chassis: { height: 62, faceMaterial: 'aluminum', faceFinish: 'brushed', faceColor: '#c9cacf', color: '#2a2b2f' },
    look: { accent: '#ff5a1f', legendColor: '#2b2b30' },
    system: { mode: 'standalone', audio: '2-out', power: 'dc-adapter', masterOut: ['rca'], headphones: [], mediaSlots: 2, link: true, usbPorts: 1, micInputs: 0 },
  },

  /* ---------------- mixers ---------------- */
  {
    id: 'mix-club', base: 'mixer', name: 'Four-channel club mixer',
    blurb: 'Four full strips, beat effects on the right, mic and monitoring on the left. The centre of a booth.',
    modules: [
      { type: 'mic', params: { mics: '1' } },
      ...strips(4, { travel: '60', meter: '15', xfAssign: true, inputSelect: true }),
      { type: 'master', params: { booth: true } },
      { type: 'fx-unit', params: { variant: 'beat-fx' } },
      { type: 'crossfader', params: { tech: 'magnetic', reverse: true } },
    ],
    chassis: { height: 105, material: 'steel', faceMaterial: 'steel', faceFinish: 'matte', faceColor: '#18181b' },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 1, lineInputs: 4, phonoInputs: 2, usbPorts: 2 },
  },
  {
    id: 'mix-battle', base: 'mixer', name: 'Two-channel battle mixer',
    blurb: 'Wide open crossfader area, contactless faders all round, effect paddles up top. Built for cuts.',
    modules: [
      { type: 'fx-unit', params: { variant: 'paddles', paddles: '2' } },
      ...strips(2, { travel: '45', meter: '10', faderTech: 'magnetic', width: '50', inputSelect: true, faderCap: 'fat' }),
      { type: 'master', params: { booth: true } },
      { type: 'crossfader', params: { tech: 'magnetic', reverse: true, tension: true, cutIn: true, cap: 'fat' } },
    ],
    chassis: { height: 105, material: 'steel', faceMaterial: 'steel', faceFinish: 'matte', faceColor: '#17171a' },
    look: { accent: '#ffb300' },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35', '3.5'], micInputs: 0, lineInputs: 2, phonoInputs: 2, usbPorts: 2 },
  },
  {
    id: 'mix-rotary', base: 'mixer', name: 'Rotary mixer',
    blurb: 'Big volume knobs instead of faders, three-band isolators, wood sides. For long, smooth blends.',
    modules: [
      ...strips(4, { level: 'rotary', eq: 'isolator', filter: false, meter: '10', knobCap: 'aluminum', width: '50' }),
      { type: 'master', params: { booth: true, knobCap: 'aluminum' } },
    ],
    chassis: { height: 95, material: 'steel', faceMaterial: 'aluminum', faceFinish: 'brushed', faceColor: '#c4c5ca', color: '#1c1c1f', sideCheeks: 'wood', cheekColor: '#7a4a25' },
    look: { accent: '#ff9a1f', capColor: '#b9babf', legendColor: '#2b2b30' },
    system: { mode: 'controller', audio: '4-in-4-out', power: 'internal-psu', masterOut: ['xlr', 'rca'], boothOut: true, headphones: ['6.35'], micInputs: 0, lineInputs: 4, phonoInputs: 2, usbPorts: 1 },
  },

  /* ---------------- turntable ---------------- */
  {
    id: 'tt-direct', base: 'turntable', name: 'Direct-drive turntable',
    blurb: 'A full size platter, an S-shaped tonearm and a long pitch fader: the classic DJ record deck.',
    modules: [
      { type: 'platter', deck: 1, params: { size: '12in', drive: 'direct' } },
      { type: 'tonearm', deck: 1, params: { shape: 's' } },
      { type: 'tempo', deck: 1, params: { travel: 'long', keylock: false, rangeButton: true, reset: true } },
    ],
    chassis: { height: 110, material: 'steel', faceMaterial: 'aluminum', faceFinish: 'brushed', faceColor: '#b9babf', color: '#1c1c1f' },
    look: { legendColor: '#2b2b30' },
  },

  /* ---------------- add-on ---------------- */
  {
    id: 'add-pads', base: 'addon', name: 'Pad and knob add-on',
    blurb: 'Sixteen pads, eight knobs and four faders on one USB cable, to sit beside the gear you already have.',
    modules: [
      { type: 'knob-bank', params: { rows: 2, cols: 4 } },
      { type: 'button-grid', params: { rows: 4, cols: 4, style: 'pad', size: 'pad' } },
      { type: 'fader-bank', params: { count: 4, travel: '45' } },
    ],
    chassis: { height: 36 },
  },
];

export const TEMPLATES: TemplateInfo[] = TEMPLATE_DEFS.map(({ id, base, name, blurb }) => ({ id, base, name, blurb }));

export const DEFAULT_TEMPLATE: Record<BaseKind, string> = {
  controller: 'ctl-essentials',
  player: 'ply-club',
  mixer: 'mix-club',
  turntable: 'tt-direct',
  addon: 'add-pads',
};

/** A complete starting build for a base. Layout comes from autoArrange, so templates always fit. */
const upgraded = (type: string, params: Params): Params => getModuleDef(type)?.upgrade?.(params) ?? params;

export function buildFromTemplate(base: BaseKind, templateId?: string): Build {
  loadCatalog();
  const t = TEMPLATE_DEFS.find((x) => x.id === (templateId ?? DEFAULT_TEMPLATE[base])) ?? TEMPLATE_DEFS.find((x) => x.base === base)!;
  const b = emptyBuild(t.base);
  b.templateId = t.id;
  b.name = t.name;
  b.chassis = { ...b.chassis, ...t.chassis };
  b.look = { ...b.look, ...t.look };
  b.system = { ...b.system, ...t.system };
  // a template's settings read as today's (ModuleDef.upgrade: a jog's old `center` becomes its centre display)
  b.modules = t.modules.map((s): PlacedModule => ({
    id: uid('m'), type: s.type, x: 0, y: 0, rot: 0, deck: s.deck, channel: s.channel, params: upgraded(s.type, { ...(s.params ?? {}) }),
  }));
  // the body is at least as wide as its sockets need (R5-7: autoArrange sees to it)
  return autoArrange(b);
}

