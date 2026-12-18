import { beforeEach, describe, expect, it } from 'vitest';
import { engravingCovers } from './spots';
import { loadCatalog } from './catalog';
import { MAX_MODULES, surfaceOf } from './defaults';
import { FULL_REASON, menuFor, runMenu } from './menu';
import { allModuleDefs, getModuleDef, registerModules } from './registry';
import { useBuilder } from './store';
import type { Build, ModuleDef } from './types';

const st = () => useBuilder.getState();
const ids = (b: Build, t: Parameters<typeof menuFor>[1]): string[] => menuFor(b, t).map((i) => i.id);
const get = (b: Build, t: Parameters<typeof menuFor>[1], id: string) => menuFor(b, t).find((i) => i.id === id)!;

const LIP: ModuleDef = {
  type: 'test-lip-knob', name: 'Test lip knob', category: 'single', scope: 'global', blurb: 'Test.', origin: 'test',
  suggestedFor: ['controller'], unique: false, params: [], faces: ['top', 'front'],
  layout: () => ({ w: 20, d: 12, primitives: [{ id: 'k', kind: 'knob', x: 10, y: 6, diameter: 8, height: 8, cap: 'slim', detent: false }], provides: [] }),
};

beforeEach(() => {
  loadCatalog();
  registerModules([LIP]);
  st().newBuild('controller', 'ctl-essentials');
  useBuilder.setState({ past: [], future: [], lastLayout: null, selectedModuleId: null, selectedEngravingId: null });
});

describe('menu for a part', () => {
  it('lists edit, duplicate, engrave, rotate, nudge and delete; engraving is refused on small parts with a plain reason', () => {
    const b = st().build;
    const jog = b.modules.find((m) => m.type === 'jog')!;
    const small = b.modules.find((m) => m.type !== 'jog')!;
    expect(ids(b, { kind: 'part', id: jog.id })).toEqual(['edit', 'duplicate', 'engrave', 'rotate', 'nudge', 'delete']);
    expect(get(b, { kind: 'part', id: jog.id }, 'engrave').enabled).toBe(true);
    expect(get(b, { kind: 'part', id: small.id }, 'engrave')).toMatchObject({ enabled: false, reason: 'Too small to engrave' });
    expect(get(b, { kind: 'part', id: jog.id }, 'delete')).toMatchObject({ danger: true, enabled: true });
    expect(menuFor(b, { kind: 'part', id: 'gone' })).toEqual([]);
  });

  it('offers the walls only to parts that may sit there, and the way back to the top', () => {
    const id = st().addModule('test-lip-knob')!;
    expect(ids(st().build, { kind: 'part', id })).toContain('move-front');
    expect(ids(st().build, { kind: 'part', id })).not.toContain('move-rear');
    const jog = st().build.modules.find((m) => m.type === 'jog')!;
    expect(ids(st().build, { kind: 'part', id: jog.id })).not.toContain('move-front');
    const r = runMenu('move-front', { kind: 'part', id });
    expect(r).toMatchObject({ done: true, message: 'Moved test lip knob to the front wall' });
    expect(st().build.modules.find((m) => m.id === id)!.face).toBe('front');
    expect(ids(st().build, { kind: 'part', id })).toEqual(['edit', 'duplicate', 'move-top', 'engrave', 'delete']);
    expect(get(st().build, { kind: 'part', id }, 'engrave').reason).toBe('Parts on a wall cannot be engraved');
    expect(runMenu('move-top', { kind: 'part', id }).done).toBe(true);
    expect(st().build.modules.find((m) => m.id === id)!.face ?? 'top').toBe('top');
  });

  it('runs: edit focuses, duplicate copies, engrave adds text on the part, nudge snaps, delete removes', () => {
    const jog = st().build.modules.find((m) => m.type === 'jog')!;
    const t = { kind: 'part' as const, id: jog.id };
    const n = st().build.modules.length;
    const focus = st().focusNonce;
    expect(runMenu('edit', t)).toMatchObject({ done: true, goTo: { moduleId: jog.id } });
    expect(st().selectedModuleId).toBe(jog.id);
    expect(st().focusNonce).toBe(focus + 1);
    const strip = st().build.modules.filter((m) => m.type === 'channel-strip' && (m.channel ?? 1) === 1).length;
    const dup = runMenu('duplicate', t);
    expect(dup.done).toBe(true);
    // FIX14: Duplicate on a jog makes deck 3, and deck 3 gets its own channel strip (deck-has-strip, R10-7)
    expect(st().build.modules.length).toBe(n + 1 + strip);
    expect(st().build.modules.some((m) => m.type === 'channel-strip' && m.channel === 3)).toBe(true);
    const eng = runMenu('engrave', t);
    expect(eng).toMatchObject({ done: true, goTo: { chapter: 'engraving' } });
    expect(surfaceOf(st().build.engravings[0])).toEqual({ part: jog.id });
    st().moveModule(jog.id, jog.x + 1, jog.y + 1);
    const off = st().build.modules.find((m) => m.id === jog.id)!;
    if (off.x % 2 !== 0 || off.y % 2 !== 0) {
      expect(get(st().build, t, 'nudge').enabled).toBe(true);
      expect(runMenu('nudge', t).done).toBe(true);
    }
    const now = st().build.modules.find((m) => m.id === jog.id)!;
    expect(now.x % 2).toBe(0); expect(now.y % 2).toBe(0);
    expect(get(st().build, t, 'nudge')).toMatchObject({ enabled: false, reason: 'Already on the 2 mm grid' });
    expect(runMenu('nudge', t)).toEqual({ done: false, refused: 'Already on the 2 mm grid' });
    const del = runMenu('delete', t);
    expect(del).toMatchObject({ done: true, message: 'Moved 1 engraving from jog wheel to the top panel.' });
    expect(st().build.modules.some((m) => m.id === jog.id)).toBe(false);
    expect(runMenu('edit', t)).toMatchObject({ done: false });
  });

  it('a full build greys out Duplicate with the reason', () => {
    const b = st().build;
    const many = { ...b, modules: Array.from({ length: MAX_MODULES }, (_, i) => ({ ...b.modules[i % b.modules.length], id: `m${i}` })) };
    expect(get(many, { kind: 'part', id: 'm0' }, 'duplicate')).toMatchObject({ enabled: false, reason: FULL_REASON });
    expect(FULL_REASON).toBe(`A build can hold ${MAX_MODULES} parts`);
    expect(get(many, { kind: 'body' }, 'add-part')).toMatchObject({ enabled: false, reason: FULL_REASON });
  });
});

describe('menu for the body', () => {
  it('lists the body items; an empty build cannot be arranged or fitted', () => {
    const b = st().build;
    expect(ids(b, { kind: 'body' })).toEqual(['edit-body', 'add-part', 'auto-arrange', 'fit-body', 'engrave-here', 'reset-view']);
    expect(menuFor(b, { kind: 'body' }).every((i) => i.enabled)).toBe(true);
    const empty = { ...b, modules: [] };
    expect(get(empty, { kind: 'body' }, 'auto-arrange')).toMatchObject({ enabled: false, reason: 'Add a part first' });
    expect(get(empty, { kind: 'body' }, 'fit-body').enabled).toBe(false);
    expect(get(b, { kind: 'body', surface: 'left' }, 'add-part')).toMatchObject({ enabled: false, reason: 'Parts go on the top, the front or the back' });
  });

  it('runs: add a part here and reset view come back as requests, the rest call the store', () => {
    expect(runMenu('add-part', { kind: 'body', x: 120, y: 80 })).toEqual({ done: false, request: 'addPart', x: 120, y: 80, face: 'top' });
    expect(runMenu('add-part', { kind: 'body', surface: 'front', x: 40, y: 5 })).toMatchObject({ request: 'addPart', face: 'front' });
    const frame = st().frameNonce;
    expect(runMenu('reset-view', { kind: 'body' })).toEqual({ done: false, request: 'resetView' });
    expect(st().frameNonce).toBe(frame + 1);
    expect(runMenu('edit-body', { kind: 'body' })).toEqual({ done: true, goTo: { chapter: 'body' } });
    expect(runMenu('auto-arrange', { kind: 'body' }).done).toBe(true);
    st().setChassis({ width: st().build.chassis.width + 100 });
    const fit = runMenu('fit-body', { kind: 'body' });
    expect(fit).toMatchObject({ done: true });
    const top = runMenu('engrave-here', { kind: 'body', x: 100, y: 30 });
    expect(top.done).toBe(true);
    expect(st().build.engravings[0]).toMatchObject({ x: 100, y: 30 });
    const wall = runMenu('engrave-here', { kind: 'body', surface: 'rear', x: 50, y: 10 });
    expect(wall.done).toBe(true);
    // round 11: on a wall it lands on the nearest clear spot (inside the wall, off the sockets) to the point asked for
    const e1 = st().build.engravings[1];
    expect(e1.surface).toBe('rear');
    expect(Math.hypot(e1.x - 50, e1.y - 10)).toBeLessThan(60);
    expect(engravingCovers(st().build, e1)).toEqual([]);
    expect(st().selectedEngravingId).toBe(st().build.engravings[1].id);
  });
});

describe('menu for an engraving', () => {
  it('lists edit, move, move to another surface (every surface but its own) and delete', () => {
    const id = st().addEngraving({ text: 'KAI' });
    const t = { kind: 'engraving' as const, id };
    expect(ids(st().build, t)).toEqual(['edit', 'move', 'move-to', 'delete']);
    const kids = get(st().build, t, 'move-to').children!;
    expect(kids.find((k) => k.id === 'surface:top')).toMatchObject({ enabled: false, reason: 'It is already here' });
    expect(kids.filter((k) => k.enabled).length).toBeGreaterThanOrEqual(4);
    expect(menuFor(st().build, { kind: 'engraving', id: 'gone' })).toEqual([]);
  });

  it('runs: edit selects, move asks the UI, a surface moves it, delete removes it', () => {
    const id = st().addEngraving({ text: 'KAI' });
    const t = { kind: 'engraving' as const, id };
    st().selectEngraving(null);
    expect(runMenu('edit', t)).toMatchObject({ done: true, goTo: { chapter: 'engraving', moduleId: id } });
    expect(st().selectedEngravingId).toBe(id);
    expect(runMenu('move', t)).toEqual({ done: false, request: 'moveEngraving', id });
    expect(runMenu('surface:front', t).done).toBe(true);
    expect(st().build.engravings[0].surface).toBe('front');
    expect(runMenu('surface:front', t)).toEqual({ done: false, refused: 'It is already here' });
    const jog = st().build.modules.find((m) => m.type === 'jog')!;
    expect(runMenu(`surface:part:${jog.id}`, t).done).toBe(true);
    expect(st().build.engravings[0].surface).toEqual({ part: jog.id });
    expect(runMenu('delete', t)).toEqual({ done: true });
    expect(st().build.engravings).toHaveLength(0);
    st().undo();
    expect(st().build.engravings).toHaveLength(1);
  });
});

it('every catalog part gets a sensible menu', () => {
  const b = st().build;
  for (const def of allModuleDefs()) {
    const withIt = { ...b, modules: [{ id: 'x', type: def.type, x: 10, y: 10, rot: 0 as const, params: {}, deck: 1, channel: 1 }] };
    const menu = menuFor(withIt, { kind: 'part', id: 'x' });
    expect(menu[0].id).toBe('edit');
    expect(menu[menu.length - 1].id).toBe('delete');
    for (const i of menu) if (!i.enabled) expect(i.reason, `${def.type} ${i.id}`).toBeTruthy();
    expect(getModuleDef(def.type)).toBe(def);
  }
});
