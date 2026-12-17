/**
 * TEST KIT for the rules and pricing tests — small synthetic modules that use the real catalog's type ids
 * (transport, jog, tempo, pads, channel-strip, crossfader, master ...) so the tests do not depend on the
 * real catalog. Not imported by the app.
 */
import { autoArrange } from '../arrange';
import { emptyBuild } from '../defaults';
import { clearRegistry, registerModules } from '../registry';
import { resolveBuild } from '../resolve';
import type {
  BaseKind, Build, Capability, Chassis, ModuleDef, ParamDef, Params, PlacedModule, Primitive, ResolvedBuild, Scope, SystemSpec,
} from '../types';

const toggle = (key: string, def: boolean): ParamDef => ({ key, label: key, type: 'toggle', level: 'basic', group: 'Test', default: def });
const range = (key: string, def: number): ParamDef => ({ key, label: key, type: 'range', level: 'basic', group: 'Test', default: def, min: 0, max: 100000, step: 1 });
const select = (key: string, def: string, values: string[]): ParamDef => ({ key, label: key, type: 'select', level: 'basic', group: 'Test', default: def, options: values.map((v) => ({ value: v, label: v })) });

function def(type: string, name: string, scope: Scope, params: ParamDef[], layout: ModuleDef['layout'], unique = true): ModuleDef {
  return { type, name, category: scope === 'deck' ? 'deck' : 'mixer', scope, blurb: `Test ${name}.`, origin: 'test', suggestedFor: ['controller'], unique, params, layout };
}

const btn = (id: string, x: number, y: number, role: string): Primitive => ({ id, kind: 'button', x, y, w: 24, h: 24, shape: 'round', style: 'rubber', led: 'single', role });
const knob = (id: string, x: number, y: number, role: string): Primitive => ({ id, kind: 'knob', x, y, diameter: 15, height: 14, cap: 'soft-touch', detent: true, role });

export const TEST_MODULES: ModuleDef[] = [
  def('transport', 'Transport', 'deck', [toggle('play', true), toggle('cue', true), toggle('sync', false)], (p) => {
    const prims: Primitive[] = [];
    const provides: Capability[] = [];
    if (p.sync) { prims.push(btn('sync', 22, 8, 'sync')); provides.push('deck.sync'); }
    if (p.cue) { prims.push(btn('cue', 22, 20, 'cue')); provides.push('deck.cue'); }
    if (p.play) { prims.push(btn('play', 58, 20, 'play')); provides.push('deck.play'); }
    return { w: 80, d: 40, primitives: prims, provides };
  }),
  def('jog', 'Jog wheel', 'deck', [range('size', 152), toggle('motorized', false), select('top', 'touch-metal', ['touch-metal', 'vinyl', 'textured', 'acrylic']), { key: 'engraving', label: 'engraving', type: 'text', level: 'advanced', group: 'Test', default: '' }], (p) => {
    const size = Number(p.size);
    const scratch = p.top === 'vinyl' || Boolean(p.motorized);
    return {
      w: size + 20, d: size + 20,
      primitives: [{ id: 'jog', kind: 'jog', x: size / 2 + 10, y: size / 2 + 10, diameter: size, height: 18, top: p.top as 'vinyl', side: 'dimpled', ring: 'led-ring', center: 'none', motorized: Boolean(p.motorized), tensionAdjust: false, role: 'jog', engraving: String(p.engraving || '') || undefined }],
      provides: scratch ? ['deck.jog', 'deck.scratch'] : ['deck.jog'],
    };
  }),
  def('tempo', 'Tempo fader', 'deck', [range('travel', 100)], (p) => ({
    w: 30, d: Number(p.travel) + 30,
    primitives: [{ id: 'tempo', kind: 'fader', x: 15, y: Number(p.travel) / 2 + 15, travel: Number(p.travel), orientation: 'vertical', cap: 'tempo', tech: 'conductive-plastic', role: 'tempo' }],
    provides: ['deck.tempo'],
  })),
  def('pads', 'Performance pads', 'deck', [range('size', 28), range('count', 8)], (p) => {
    const size = Number(p.size); const count = Number(p.count); const pitch = size + 4;
    const prims: Primitive[] = [];
    for (let i = 0; i < count; i++) prims.push({ id: `pad${i}`, kind: 'pad', x: 4 + size / 2 + (i % 4) * pitch, y: 4 + size / 2 + Math.floor(i / 4) * pitch, size, led: 'rgb', velocity: false, material: 'rubber', role: `pad-${i + 1}` });
    return { w: 4 * pitch + 4, d: Math.max(1, Math.ceil(count / 4)) * pitch + 4, primitives: prims, provides: ['deck.pads', 'deck.hotcues'] };
  }),
  def('stems', 'Stems', 'deck', [], () => ({ w: 120, d: 30, primitives: [1, 2, 3, 4].map((n) => btn(`s${n}`, n * 26 - 8, 15, `stem-${n}`)), provides: ['deck.stems'] })),
  def('deck-display', 'Deck display', 'deck', [], () => ({
    w: 140, d: 70, primitives: [{ id: 'screen', kind: 'screen', x: 70, y: 35, w: 120, h: 50, touch: false, content: 'waveform', tilt: 0, bezel: 4, role: 'display' }], provides: ['deck.display'],
  })),
  def('channel-strip', 'Channel strip', 'channel', [toggle('fader', true), toggle('trim', true), toggle('eq', true), toggle('cue', true)], (p) => {
    const prims: Primitive[] = [];
    const provides: Capability[] = [];
    if (p.trim) { prims.push(knob('trim', 22, 16, 'trim')); provides.push('mix.trim'); }
    if (p.eq) { ['eq-hi', 'eq-mid', 'eq-low'].forEach((role, i) => prims.push(knob(role, 22, 44 + i * 26, role))); provides.push('mix.eq'); }
    if (p.cue) { prims.push({ ...btn('cue', 22, 126, 'cue-select'), w: 20, h: 12, shape: 'rect' } as Primitive); provides.push('mix.cue'); }
    if (p.fader) { prims.push({ id: 'fader', kind: 'fader', x: 22, y: 186, travel: 60, orientation: 'vertical', cap: 'line', tech: 'conductive-plastic', role: 'channel-fader' }); provides.push('mix.channelFader'); }
    return { w: 44, d: 232, primitives: prims, provides };
  }),
  def('crossfader', 'Crossfader', 'global', [select('tech', 'conductive-plastic', ['carbon', 'conductive-plastic', 'magnetic'])], (p) => ({
    w: 100, d: 34,
    primitives: [{ id: 'xf', kind: 'fader', x: 50, y: 17, travel: 45, orientation: 'horizontal', cap: 'cross', tech: p.tech as 'carbon', role: 'xfader' }],
    provides: ['mix.crossfader'],
  })),
  def('master', 'Master section', 'global', [toggle('master', true), toggle('phones', true), toggle('booth', false)], (p) => {
    const prims: Primitive[] = [];
    const provides: Capability[] = [];
    if (p.master) { prims.push(knob('master', 16, 16, 'master-level')); provides.push('mix.masterLevel'); }
    if (p.phones) { prims.push(knob('phones', 44, 16, 'phones-level')); provides.push('mix.headphoneLevel'); }
    if (p.booth) { prims.push(knob('booth', 72, 16, 'booth-level')); provides.push('mix.boothLevel'); }
    return { w: 88, d: 32, primitives: prims, provides };
  }),
  def('browse', 'Browse', 'global', [], () => ({
    w: 60, d: 40, primitives: [{ id: 'browse', kind: 'encoder', x: 30, y: 20, diameter: 22, height: 16, push: true, stepped: true, cap: 'knurled', role: 'browse' }], provides: ['browse.encoder', 'browse.load'],
  })),
  def('mic', 'Mic section', 'global', [], () => ({ w: 32, d: 32, primitives: [knob('mic', 16, 16, 'mic-level')], provides: ['mix.micLevel'] })),
  def('main-display', 'Main display', 'global', [], () => ({
    w: 200, d: 120, primitives: [{ id: 'screen', kind: 'screen', x: 100, y: 60, w: 180, h: 100, touch: true, content: 'library', tilt: 0, bezel: 5, role: 'display' }], provides: ['display.main', 'display.touch'],
  })),
];

export function registerTestModules(): void {
  clearRegistry();
  registerModules(TEST_MODULES);
}

let seq = 0;
/** shorthand for a placed module; position is filled by autoArrange unless given */
export function mod(type: string, opts: Partial<Omit<PlacedModule, 'type' | 'params'>> & { params?: Params } = {}): PlacedModule {
  seq += 1;
  return { id: opts.id ?? `${type}-${opts.deck ?? opts.channel ?? 'g'}-${seq}`, type, x: opts.x ?? 0, y: opts.y ?? 0, rot: opts.rot ?? 0, deck: opts.deck, channel: opts.channel, mirrored: opts.mirrored, params: opts.params ?? {} };
}

export interface MakeOpts { system?: Partial<SystemSpec>; chassis?: Partial<Chassis>; arrange?: boolean; /** set to judge the build as one started from a real unit (policy.ts) */ inspiredBy?: Build['inspiredBy'] }

export function makeBuild(base: BaseKind, modules: PlacedModule[], opts: MakeOpts = {}): Build {
  const b = emptyBuild(base);
  b.id = `test-${base}`;
  b.system = { ...b.system, ...opts.system };
  b.modules = modules;
  if (opts.inspiredBy) b.inspiredBy = opts.inspiredBy;
  const arranged = opts.arrange === false || modules.length === 0 ? b : autoArrange(b);
  return { ...arranged, chassis: { ...arranged.chassis, ...opts.chassis } };
}

export function make(base: BaseKind, modules: PlacedModule[], opts: MakeOpts = {}): ResolvedBuild {
  return resolveBuild(makeBuild(base, modules, opts));
}

/** the sections of one complete test deck */
export function deckModules(deck: number, jogParams: Params = {}): PlacedModule[] {
  return [mod('jog', { deck, params: jogParams }), mod('tempo', { deck }), mod('pads', { deck }), mod('transport', { deck })];
}

/** a complete, conventional two-deck controller */
export function completeController(): PlacedModule[] {
  return [
    ...deckModules(1), ...deckModules(2),
    mod('browse'), mod('master'), mod('channel-strip', { channel: 1 }), mod('channel-strip', { channel: 2 }), mod('crossfader'),
  ];
}

/** Trademark guardrail check: the names are stored ROT13-encoded so no brand name appears in src/. */
const ENCODED_BRANDS = ['cvbarre', 'nycungurgn', 'pqw', 'enar', 'frengb', 'erxbeqobk', 'qraba', 'grpuavpf', 'genxgbe', 'ahznex', 'nyyra & urngu', 'angvir vafgehzragf'];
const rot13 = (s: string): string => s.replace(/[a-z]/g, (c) => String.fromCharCode(((c.charCodeAt(0) - 97 + 13) % 26) + 97));
export function brandPattern(): RegExp {
  return new RegExp(ENCODED_BRANDS.map((b) => `\\b${rot13(b)}\\b`).join('|'), 'i');
}
