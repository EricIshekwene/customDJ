import { beforeEach, describe, expect, it } from 'vitest';
import { loadCatalog } from './catalog';
import { emptyBuild } from './defaults';
import { priceBuild } from './pricing/engine';
import { registerModules } from './registry';
import { resolveBuild } from './resolve';
import { sanitizeBuild } from './sanitize';
import { useBuilder } from './store';
import { deriveConnectors } from './system';
import type { ModuleDef } from './types';

/** a shared (global-scope) single control that carries deck, channel and build-wide capabilities */
const TEST_SINGLE: ModuleDef = {
  type: 'test-global-single', name: 'Test single', category: 'single', scope: 'global', blurb: 'Test.', origin: 'test',
  suggestedFor: ['controller'], unique: false, params: [],
  layout: () => ({
    w: 40, d: 40,
    primitives: [{ id: 'b', kind: 'button', x: 20, y: 20, w: 24, h: 24, shape: 'round', style: 'rubber', led: 'single', role: 'play' }],
    provides: ['deck.play', 'mix.cue', 'mix.crossfader'],
  }),
};

const st = () => useBuilder.getState();

beforeEach(() => {
  loadCatalog();
  registerModules([TEST_SINGLE]);
  st().newBuild('controller', 'ctl-essentials');
  useBuilder.setState({ past: [], future: [], selectedModuleId: null, selectedEngravingId: null });
});

describe('store: no-op commits', () => {
  it('push no history and keep the build object', () => {
    const before = st().build;
    const jog = before.modules.find((m) => m.type === 'jog')!;
    st().removeModule('nope');
    st().rotateModule('nope');
    st().moveModule(jog.id, jog.x, jog.y);
    st().setModuleParam(jog.id, 'size', jog.params.size);
    st().setModuleParam('nope', 'size', '7in');
    st().setModuleAssign(jog.id, { deck: jog.deck });
    st().setChassis({ material: before.chassis.material, width: before.chassis.width });
    st().setSkin({ pattern: before.chassis.skin.pattern });
    st().setLook({ accent: before.look.accent });
    st().setSystem({ masterOut: [...before.system.masterOut], audio: before.system.audio });
    st().updateEngraving('nope', { text: 'x' });
    st().removeEngraving('nope');
    st().autoArrange();
    st().fitChassis();
    expect(st().build).toBe(before);
    expect(st().past).toHaveLength(0);
  });

  it('keep the redo stack', () => {
    st().setLook({ accent: '#00ff00' });
    st().undo();
    expect(st().future).toHaveLength(1);
    const frame = st().frameNonce;
    st().setLook({ accent: st().build.look.accent });
    st().removeModule('nope');
    st().autoArrange();
    st().fitChassis();
    expect(st().future).toHaveLength(1);
    expect(st().past).toHaveLength(0);
    expect(st().frameNonce).toBe(frame);
  });

  it('real changes still record one step each', () => {
    const jog = st().build.modules.find((m) => m.type === 'jog')!;
    st().rotateModule(jog.id);
    st().setSystem({ audio: 'none' });
    st().setChassis({ height: 60 });
    expect(st().past).toHaveLength(3);
    expect(st().build.modules.find((m) => m.id === jog.id)!.rot).toBe(90);
  });

  it('an engraving edit with the same values is ignored, a real one is recorded', () => {
    const id = st().addEngraving({ text: 'HELLO' });
    const n = st().past.length;
    st().updateEngraving(id, { text: 'HELLO' });
    expect(st().past).toHaveLength(n);
    st().updateEngraving(id, { text: 'WORLD' });
    expect(st().past).toHaveLength(n + 1);
  });
});

describe('store: undo and redo', () => {
  it('undo clears a selection that points at a removed module', () => {
    const id = st().addModule('jog', { deck: 2 })!;
    expect(st().selectedModuleId).toBe(id);
    st().undo();
    expect(st().build.modules.some((m) => m.id === id)).toBe(false);
    expect(st().selectedModuleId).toBeNull();
    const past = st().past.length;
    st().rotateModule(id);
    st().removeModule(id);
    expect(st().past).toHaveLength(past);
    expect(st().future).toHaveLength(1);
  });

  it('undo clears a selection that points at a removed engraving, redo keeps a live one', () => {
    const id = st().addEngraving();
    expect(st().selectedEngravingId).toBe(id);
    st().undo();
    expect(st().selectedEngravingId).toBeNull();
    st().redo();
    st().selectEngraving(id);
    st().setLook({ glow: 0.1 });
    st().undo();
    expect(st().selectedEngravingId).toBe(id);
  });

  it('redo clears a selection of a module that the redone step removes', () => {
    const jog = st().build.modules.find((m) => m.type === 'jog')!;
    st().removeModule(jog.id);
    st().undo();
    st().select(jog.id);
    st().redo();
    expect(st().selectedModuleId).toBeNull();
  });
});

describe('store: gestures', () => {
  it('a drag that ends where it started leaves history untouched', () => {
    st().setLook({ accent: '#00ff00' });
    st().undo();
    const before = st().build;
    const jog = before.modules.find((m) => m.type === 'jog')!;
    st().beginGesture();
    st().moveModule(jog.id, jog.x + 20, jog.y + 10, true);
    st().moveModule(jog.id, jog.x, jog.y, true);
    st().endGesture();
    expect(st().past).toHaveLength(0);
    expect(st().future).toHaveLength(1);
    expect(st().build).toBe(before);
  });

  it('a gesture with no update at all leaves history untouched', () => {
    st().beginGesture();
    st().endGesture();
    expect(st().past).toHaveLength(0);
  });

  it('beginGesture is idempotent while the gesture is open', () => {
    st().beginGesture();
    st().beginGesture();
    st().beginGesture();
    expect(st().past).toHaveLength(1);
  });

  it('a gesture that changed something is one undo step', () => {
    const before = st().build;
    const jog = before.modules.find((m) => m.type === 'jog')!;
    st().beginGesture();
    st().moveModule(jog.id, jog.x + 20, jog.y, true);
    st().moveModule(jog.id, jog.x + 40, jog.y, true);
    st().endGesture();
    expect(st().past).toHaveLength(1);
    st().undo();
    expect(st().build).toBe(before);
  });

  it('a commit right after beginGesture does not record the same build twice', () => {
    st().beginGesture();
    st().setLook({ accent: '#123456' });
    expect(st().past).toHaveLength(1);
  });

  it('an abandoned empty gesture is skipped by undo', () => {
    st().setLook({ accent: '#00ff00' });
    st().beginGesture();
    expect(st().past).toHaveLength(2);
    st().undo();
    expect(st().build.look.accent).not.toBe('#00ff00');
    expect(st().past).toHaveLength(0);
  });
});

describe('sanitizeBuild', () => {
  it('rejects junk', () => {
    for (const junk of [null, undefined, 'x', 42, [], {}, { schema: 2 }, { schema: 1, base: 'toaster', modules: [], engravings: [] },
      { schema: 1, base: 'mixer', modules: 'no', engravings: [] }, { schema: 1, base: 'mixer', modules: [] }]) {
      expect(sanitizeBuild(junk)).toBeNull();
    }
  });

  it('repairs missing fields so the app cannot crash on a stored build', () => {
    const b = sanitizeBuild({
      schema: 1, base: 'mixer',
      modules: [{ type: 'crossfader' }, { id: 'no-type', x: 4 }, null, { type: 'jog', id: 'j', x: 'a', rot: 45, params: { size: '7in', bad: {} } }],
      engravings: [{ text: 'HI' }, { nope: true }],
      chassis: { width: 500, material: 7 },
      system: { audio: 'none', masterOut: 'xlr' },
      look: { glow: 'bright' },
    })!;
    expect(b).not.toBeNull();
    const d = emptyBuild('mixer');
    expect(b.modules.map((m) => m.type)).toEqual(['crossfader', 'jog']);
    // R3-18: parts without a readable position are placed in free space one by one, not stacked at 0,0
    expect(b.modules[1]).toMatchObject({ id: 'j', rot: 0, params: { size: '7in' } });
    expect([b.modules[0].x, b.modules[0].y]).not.toEqual([b.modules[1].x, b.modules[1].y]);
    expect(Number.isFinite(b.modules[1].x) && Number.isFinite(b.modules[1].y)).toBe(true);
    expect(typeof b.modules[0].id).toBe('string');
    expect(b.chassis.width).toBe(500);
    expect(b.chassis.material).toBe(d.chassis.material);
    expect(b.chassis.skin).toEqual(d.chassis.skin);
    expect(b.system.audio).toBe('none');
    expect(b.system.masterOut).toEqual(d.system.masterOut);
    expect(b.system.headphones).toEqual(d.system.headphones);
    expect(b.look).toEqual(d.look);
    expect(b.engravings).toHaveLength(1);
    expect(b.engravings[0]).toMatchObject({ text: 'HI', font: 'sans', style: 'engraved' });
    expect(() => deriveConnectors(b.system)).not.toThrow();
    expect(Number.isFinite(priceBuild(resolveBuild(b)).total)).toBe(true);
  });

  it('keeps a valid build as it is', () => {
    const b = st().build;
    expect(sanitizeBuild(JSON.parse(JSON.stringify(b)))).toEqual(b);
  });

  it('loadBuild ignores junk and loads a repaired build', () => {
    const before = st().build;
    st().loadBuild({ schema: 1 } as never);
    expect(st().build).toBe(before);
    st().loadBuild({ schema: 1, base: 'player', modules: [], engravings: [] } as never);
    expect(st().build.base).toBe('player');
    expect(st().build.system.masterOut.length).toBeGreaterThan(0);
  });
});

describe('capability routing', () => {
  it('a shared module assigned to deck 2 gives deck 2 its deck capabilities', () => {
    const id = st().addModule('test-global-single', { deck: 2, channel: 2 })!;
    const placed = st().build.modules.find((m) => m.id === id)!;
    expect(placed.deck).toBe(2);
    expect(placed.channel).toBe(2);
    const bare = { ...st().build, modules: [placed] };
    const r = resolveBuild(bare);
    expect(r.decks).toEqual([2]);
    expect(r.channels).toEqual([2]);
    expect(r.deckCaps[2].has('deck.play')).toBe(true);
    expect(r.channelCaps[2].has('mix.cue')).toBe(true);
    expect(r.globalCaps.has('mix.crossfader')).toBe(true);
    expect(r.globalCaps.has('deck.play')).toBe(false);
    expect(r.deckCaps[1]).toBeUndefined();
  });

  it('a shared module with no deck given has none, and its deck capabilities fall to deck 1', () => {
    const id = st().addModule('test-global-single')!;
    const placed = st().build.modules.find((m) => m.id === id)!;
    expect(placed.deck).toBeUndefined();
    expect(placed.channel).toBeUndefined();
    const r = resolveBuild({ ...st().build, modules: [placed] });
    expect(r.deckCaps[1].has('deck.play')).toBe(true);
  });

  it('duplicating keeps the deck, and a deck module still defaults to deck 1', () => {
    const id = st().addModule('test-global-single', { deck: 2 })!;
    const copy = st().duplicateModule(id)!;
    expect(st().build.modules.find((m) => m.id === copy)!.deck).toBe(2);
    const jog = st().addModule('jog')!;
    expect(st().build.modules.find((m) => m.id === jog)!.deck).toBe(1);
  });

  it('adding a module back into the hole it left does not grow the chassis', () => {
    const before = st().build;
    const jog = before.modules.find((m) => m.type === 'jog' && m.deck === 2)!;
    st().removeModule(jog.id);
    const id = st().addModule('jog', { deck: 2, params: { ...jog.params } })!;
    const placed = st().build.modules.find((m) => m.id === id)!;
    expect({ x: placed.x, y: placed.y }).toEqual({ x: jog.x, y: jog.y });
    expect(st().build.chassis.width).toBe(before.chassis.width);
    expect(st().build.chassis.depth).toBe(before.chassis.depth);
  });
});
