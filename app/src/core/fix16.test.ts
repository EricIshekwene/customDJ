/**
 * FIX16 (user test after round 14).
 * R13-1: an engraving on a jog wheel (or any part, wall or side) survives a page reload and a build code round-trip.
 * The saved build used to be read before the catalog was registered (the store is imported before main.tsx runs
 * loadCatalog), so every part surface looked "gone" and its engravings went to the top panel.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { loadCatalog } from './catalog';
import { surfaceId, surfaceInfo, surfacesOf } from './defaults';
import { useBuilder } from './store';
import { buildFromTemplate } from './templates';
import type { Build } from './types';

const st = () => useBuilder.getState();

/** a fake localStorage holding one saved build, as the page has it right after a reload */
function fakeStorage(saved: Build): Storage {
  const data = new Map<string, string>([['gear-builder.build.v1', JSON.stringify(saved)]]);
  return {
    get length() { return data.size; },
    clear: () => data.clear(),
    getItem: (k: string) => data.get(k) ?? null,
    key: (i: number) => [...data.keys()][i] ?? null,
    removeItem: (k: string) => { data.delete(k); },
    setItem: (k: string, v: string) => { data.set(k, String(v)); },
  };
}

/** the store as a fresh page builds it: a new module graph (empty registry), the store imported before anything else */
async function reloadPage(saved: Build): Promise<typeof import('./store')> {
  vi.resetModules();
  vi.stubGlobal('localStorage', fakeStorage(saved));
  return import('./store');
}

/** a controller with one engraving on every surface it offers: walls, sides, the jog, the deck screen, browse */
function engravedEverywhere(): Build {
  loadCatalog();
  st().newBuild('controller');
  const b = st().build;
  const surfaces = surfacesOf(b).filter((s) => s.id !== 'top');
  expect(surfaces.some((s) => s.kind === 'part')).toBe(true);
  for (const s of surfaces) st().addEngraving({ text: 'NOVA', surface: s.surface });
  return st().build;
}

beforeEach(() => { loadCatalog(); });
afterEach(() => { vi.unstubAllGlobals(); vi.resetModules(); });

describe('FIX16 R13-1: engravings keep their surface across a reload', () => {
  it('a saved jog engraving is still on the jog after the page reloads (the store loads before the catalog)', async () => {
    loadCatalog();
    st().newBuild('controller');
    const jog = st().build.modules.find((m) => m.type === 'jog' && m.deck === 1)!;
    st().addEngraving({ text: 'NOVA', surface: { part: jog.id } });
    const saved = JSON.parse(JSON.stringify(st().build)) as Build;
    expect(saved.engravings[0].surface).toEqual({ part: jog.id });

    const fresh = await reloadPage(saved);
    const loaded = fresh.useBuilder.getState().build;
    expect(loaded.engravings).toHaveLength(1);
    expect(loaded.engravings[0].surface).toEqual({ part: jog.id });
    expect(loaded.engravings[0].x).toBe(saved.engravings[0].x);
    expect(loaded.engravings[0].y).toBe(saved.engravings[0].y);
    expect(fresh.useBuilder.getState().loadNotes).toEqual([]);
  });

  it('every surface of the build keeps its engravings after a reload: walls, sides and every part face', async () => {
    const saved = JSON.parse(JSON.stringify(engravedEverywhere())) as Build;
    const fresh = await reloadPage(saved);
    const loaded = fresh.useBuilder.getState().build;
    expect(loaded.engravings.map((e) => surfaceId(e.surface))).toEqual(saved.engravings.map((e) => surfaceId(e.surface)));
    expect(loaded.engravings.map((e) => [e.x, e.y, e.size])).toEqual(saved.engravings.map((e) => [e.x, e.y, e.size]));
    for (const e of loaded.engravings) expect(surfaceInfo(loaded, e.surface)).not.toBeNull();
  });

  it('a turntable platter engraving survives a reload', async () => {
    loadCatalog();
    st().newBuild('turntable');
    const platter = surfacesOf(st().build).find((s) => s.kind === 'part');
    expect(platter).toBeTruthy();
    st().addEngraving({ text: 'NOVA', surface: platter!.surface });
    const saved = JSON.parse(JSON.stringify(st().build)) as Build;
    const fresh = await reloadPage(saved);
    expect(surfaceId(fresh.useBuilder.getState().build.engravings[0].surface)).toBe(platter!.id);
  });

  it('an engraving whose part is truly gone moves to the top panel and the page says so on load', async () => {
    const b = buildFromTemplate('controller');
    const saved = JSON.parse(JSON.stringify({ ...b, engravings: [{ id: 'e1', text: 'NOVA', x: 10, y: 10, size: 6, rot: 0, font: 'sans', style: 'inlay', color: '#ffffff', letterSpacing: 0.12, surface: { part: 'no-such-part' } }] })) as Build;
    const fresh = await reloadPage(saved);
    const s = fresh.useBuilder.getState();
    expect(s.build.engravings[0].surface).toBeUndefined();
    expect(s.loadNotes).toContain('1 engraving was on a part that is gone and was moved to the top panel');
  });

  it('a build code round-trip keeps every engraving on its surface', async () => {
    const built = engravedEverywhere();
    const { buildCodeText, parseBuildCode } = await import('../ui/buildCode');
    const parsed = parseBuildCode(buildCodeText(built));
    expect(parsed.ok).toBe(true);
    st().newBuild('mixer');
    const notes = st().loadBuild((parsed as { build: Build }).build);
    expect(notes).toEqual([]);
    expect(st().build.engravings.map((e) => surfaceId(e.surface))).toEqual(built.engravings.map((e) => surfaceId(e.surface)));
  });
});
