/**
 * DEV FIXTURE — two fake modules that together emit every primitive kind, so the 3D scene and the UI
 * can be developed before the real catalog exists. Registered by registerFixture().
 */
import { registerModules } from '../registry';
import type { ModuleDef, PlacedModule, Primitive } from '../types';

const fxDeck: ModuleDef = {
  type: 'fx-deck', name: 'Fixture deck', category: 'deck', scope: 'deck', unique: false,
  blurb: 'Dev fixture: jog, transport, tempo, pads, screen.', origin: 'dev', suggestedFor: ['controller'],
  params: [
    { key: 'jogSize', label: 'Jog size', type: 'range', level: 'basic', group: 'Size', default: 152, min: 100, max: 206, step: 2, unit: 'mm', help: 'Outer diameter of the platter.' },
    { key: 'side', label: 'Side grip', type: 'select', level: 'basic', group: 'Feel', default: 'dimpled', options: [
      { value: 'dimpled', label: 'Dimpled' }, { value: 'ribbed', label: 'Ribbed' }, { value: 'smooth', label: 'Smooth' },
      { value: 'knurled', label: 'Knurled' }, { value: 'finger-grooves', label: 'Finger grooves' }] },
    { key: 'ring', label: 'Light ring', type: 'toggle', level: 'basic', group: 'Look', default: true },
    { key: 'padColor', label: 'Pad colour', type: 'color', level: 'advanced', group: 'Look', default: '#19d3ff' },
    { key: 'engraving', label: 'Platter engraving', type: 'text', level: 'advanced', group: 'Look', default: '' },
  ],
  layout(p) {
    const jog = Number(p.jogSize);
    const w = Math.max(jog + 70, 250);
    const prims: Primitive[] = [
      { id: 'title', kind: 'label', x: 10, y: 6, text: 'DECK', size: 3, align: 'left', weight: 'bold' },
      { id: 'screen', kind: 'screen', x: w / 2 - 20, y: 34, w: 120, h: 44, touch: false, content: 'waveform', tilt: 0, bezel: 3 },
      { id: 'jog', kind: 'jog', x: (w - 40) / 2, y: 70 + jog / 2, diameter: jog, height: 18, top: 'touch-metal',
        side: p.side as never, ring: p.ring ? 'led-ring' : 'none', center: 'lcd', motorized: false, tensionAdjust: true,
        engraving: String(p.engraving || '') || undefined },
      { id: 'tempo', kind: 'fader', x: w - 22, y: 70 + jog / 2, travel: 100, orientation: 'vertical', cap: 'tempo', tech: 'conductive-plastic', centerDetent: true, value: 0.5, scale: true, role: 'tempo', legend: 'TEMPO' },
      { id: 'strip', kind: 'touchstrip', x: (w - 40) / 2, y: 58, length: 120, w: 8, orientation: 'horizontal', leds: true, role: 'needle' },
    ];
    const padY = 70 + jog + 22;
    for (let i = 0; i < 8; i++) {
      prims.push({ id: `pad${i}`, kind: 'pad', x: 70 + (i % 4) * 32, y: padY + Math.floor(i / 4) * 32, size: 28, led: 'rgb', color: String(p.padColor), velocity: true, material: 'rubber', role: `hotcue-${i + 1}` });
    }
    prims.push(
      { id: 'cue', kind: 'button', x: 26, y: padY, w: 30, h: 30, shape: 'round', style: 'hard', led: 'single', color: '#ff9a1f', lit: true, role: 'cue', legend: 'CUE', legendPos: 'on', icon: 'cue' },
      { id: 'play', kind: 'button', x: 26, y: padY + 36, w: 30, h: 30, shape: 'round', style: 'hard', led: 'single', color: '#2bff6a', lit: true, role: 'play', icon: 'play-pause', legendPos: 'on' },
      { id: 'sync', kind: 'button', x: 26, y: padY - 28, w: 24, h: 12, shape: 'pill', style: 'rubber', led: 'single', role: 'sync', legend: 'SYNC', legendPos: 'on' },
      { id: 'shift', kind: 'button', x: w - 22, y: padY + 36, w: 22, h: 12, shape: 'rect', style: 'rubber', led: 'none', role: 'shift', legend: 'SHIFT', legendPos: 'on' },
      { id: 'tact', kind: 'button', x: w - 22, y: padY + 14, w: 8, h: 8, shape: 'round', style: 'tact', led: 'single', role: 'keylock', legend: 'KEY' },
      { id: 'arcade', kind: 'button', x: w - 22, y: padY - 14, w: 24, h: 24, shape: 'round', style: 'arcade', led: 'rgb', color: '#ff2d55', lit: true, role: 'censor' },
    );
    return { w, d: padY + 60, primitives: prims, provides: ['deck.play', 'deck.cue', 'deck.jog', 'deck.tempo', 'deck.pads', 'deck.display', 'deck.sync'] };
  },
};

const fxMixer: ModuleDef = {
  type: 'fx-mixer', name: 'Fixture mixer', category: 'mixer', scope: 'global', unique: false,
  blurb: 'Dev fixture: knobs, faders, meters, encoder, switches.', origin: 'dev', suggestedFor: ['controller', 'mixer'],
  params: [
    { key: 'channels', label: 'Channels', type: 'range', level: 'basic', group: 'Size', default: 2, min: 2, max: 4, step: 1 },
    { key: 'cap', label: 'Knob cap', type: 'select', level: 'basic', group: 'Look', default: 'soft-touch', options: [
      { value: 'soft-touch', label: 'Soft touch' }, { value: 'chroma', label: 'Chroma' }, { value: 'aluminum', label: 'Aluminum' },
      { value: 'fat', label: 'Fat' }, { value: 'slim', label: 'Slim' }, { value: 'pointer', label: 'Pointer' }] },
  ],
  layout(p) {
    const n = Number(p.channels);
    const cw = 44;
    const w = n * cw + 20;
    const prims: Primitive[] = [
      { id: 'browse', kind: 'encoder', x: w / 2, y: 22, diameter: 24, height: 16, push: true, stepped: true, ledRing: true, cap: 'knurled', role: 'browse', legend: 'BROWSE' },
      { id: 'toggle', kind: 'switch', x: 16, y: 20, style: 'toggle', positions: 3, w: 8, h: 14, role: 'input', legend: 'IN' },
      { id: 'paddle', kind: 'switch', x: w - 16, y: 22, style: 'paddle', positions: 3, w: 12, h: 26, role: 'fx-paddle', legend: 'FX' },
      { id: 'rot', kind: 'switch', x: w - 40, y: 20, style: 'rotary', positions: 5, w: 16, h: 16, role: 'fx-select' },
      { id: 'slide', kind: 'switch', x: 40, y: 20, style: 'slide', positions: 2, w: 10, h: 5, role: 'curve' },
    ];
    for (let c = 0; c < n; c++) {
      const x = 10 + cw / 2 + c * cw;
      ['TRIM', 'HI', 'MID', 'LOW'].forEach((leg, i) => prims.push({
        id: `k${c}-${i}`, kind: 'knob', x, y: 56 + i * 30, diameter: i === 0 ? 13 : 16, height: 14, cap: p.cap as never, detent: i > 0, value: 0.5, role: `eq-${leg.toLowerCase()}`, legend: leg,
      }));
      prims.push({ id: `flt${c}`, kind: 'knob', x, y: 180, diameter: 22, height: 15, cap: 'fat', detent: true, value: 0.5, role: 'filter', legend: 'FILTER', ledRing: true });
      prims.push({ id: `cue${c}`, kind: 'button', x, y: 206, w: 22, h: 14, shape: 'rect', style: 'rubber', led: 'single', lit: c === 0, role: 'cue-select', icon: 'headphones', legendPos: 'on' });
      prims.push({ id: `f${c}`, kind: 'fader', x: x - 6, y: 262, travel: 60, orientation: 'vertical', cap: 'line', tech: 'conductive-plastic', value: 0.2 + 0.2 * c, scale: true, role: 'channel-fader' });
      prims.push({ id: `vu${c}`, kind: 'meter', x: x + 12, y: 262, segments: 10, w: 5, h: 70, orientation: 'vertical', stereo: false });
    }
    prims.push({ id: 'xf', kind: 'fader', x: w / 2, y: 326, travel: 45, orientation: 'horizontal', cap: 'cross', tech: 'magnetic', value: 0.5, role: 'xfader' });
    return { w, d: 348, primitives: prims, provides: ['mix.crossfader', 'mix.masterLevel', 'browse.encoder'] };
  },
};

export function registerFixture(): void {
  registerModules([fxDeck, fxMixer]);
}

export function fixtureModules(): PlacedModule[] {
  return [
    { id: 'fxd1', type: 'fx-deck', x: 10, y: 10, rot: 0, deck: 1, params: {} },
    { id: 'fxm', type: 'fx-mixer', x: 272, y: 10, rot: 0, params: {} },
    { id: 'fxd2', type: 'fx-deck', x: 392, y: 10, rot: 0, deck: 2, params: { padColor: '#ff3ea5', side: 'ribbed' } },
  ];
}
