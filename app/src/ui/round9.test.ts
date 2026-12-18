/**
 * Round 9 (FIX-UI): each test here fails on the code before its fix.
 */
import { beforeEach, describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { JOG_GUIDE_CHOICES } from '../core/catalog/deck/jog';
import { MAX_CHANNELS } from '../core/defaults';
import { buildFromLibrary } from '../core/library';
import { getModuleDef } from '../core/registry';
import { resolveBuild } from '../core/resolve';
import { checkWords, validate } from '../core/rules';
import { useBuilder } from '../core/store';
import { TEMPLATES, buildFromTemplate } from '../core/templates';
import type { BaseKind, Build } from '../core/types';
import { addOnDecks, setChannelCount, toggleKind } from './guide/actions';
import { flowFor } from './guide/flows';
import { chaptersOf } from './guide/useChapters';
import { gearMeta } from './library/format';
import type { LibraryEntry } from '../core/library';
import { connectPlan } from './steps/connectPlan';
import indexHtml from '../../index.html?raw';

const st = () => useBuilder.getState();
// the sources as text (Vite's raw import: no Node file APIs in the type-checked app)
const TSX = import.meta.glob('./**/*.tsx', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
// CSS is read from disk: Vitest turns a CSS import into an empty string
const fsName = 'node:fs';
const fs = (await import(/* @vite-ignore */ fsName)) as { readFileSync(p: URL, enc: 'utf8'): string; readdirSync(p: URL): string[] };
const cssDir = new URL('./css/', import.meta.url);
const CSS: Record<string, string> = Object.fromEntries(fs.readdirSync(cssDir).filter((f) => f.endsWith('.css')).map((f) => [`./css/${f}`, fs.readFileSync(new URL(f, cssDir), 'utf8')]));
const source = (path: string): string => {
  const s = TSX[`./${path}`] ?? CSS[`./${path}`];
  if (typeof s !== 'string') throw new Error(`no source ${path}`);
  return s;
};
const start = (base: BaseKind, id: string): Build => {
  st().newBuild(base, id);
  useBuilder.setState({ past: [], future: [], selectedModuleId: null, selectedEngravingId: null });
  return st().build;
};

beforeEach(() => { loadCatalog(); });

describe('task 1: the jog chapter asks the jog guide choices, never the hidden `center`', () => {
  it('every flow with a jog uses JOG_GUIDE_CHOICES, and each key is a real jog param', () => {
    const jog = getModuleDef('jog')!;
    for (const base of ['controller', 'player'] as BaseKind[]) {
      const keys = flowFor(base).chapters.flatMap((c) => c.choices.jog ?? []);
      expect(keys.length, base).toBeGreaterThan(0);
      expect(keys).not.toContain('center');
      expect(new Set(keys)).toEqual(new Set(JOG_GUIDE_CHOICES));
      for (const k of keys) expect(jog.params.some((p) => p.key === k), k).toBe(true);
    }
  });
});

describe('task 2: pill, sheet and Review say the same words', () => {
  it('no UI file prints the raw verdict.status', () => {
    expect(Object.keys(TSX).length).toBeGreaterThan(20);
    for (const [f, text] of Object.entries(TSX)) expect(text, f).not.toMatch(/\{\s*verdict\.status\s*\}/);
  });
  it('Review and the pill read core checkWords; it never says "issue"', () => {
    const review = source('steps/Review.tsx');
    expect(review).toMatch(/checkWords\(verdict\)/);
    for (const t of TEMPLATES) {
      const v = validate(resolveBuild(buildFromTemplate(t.base, t.id)), { vet: false });
      const w = checkWords(v);
      expect(`${w.line} ${w.status}`, t.id).not.toMatch(/issue/i);
      expect(w.line.startsWith(w.headline), t.id).toBe(true);
    }
  });
});

describe('task 6 (R5-5): one guide tap is one undo step that restores the build exactly', () => {
  it('AddOffer on every deck', () => {
    const before = start('controller', 'ctl-essentials');
    const type = before.modules.some((m) => m.type === 'jog') ? 'pads' : 'jog';
    const n = addOnDecks(type, [1, 2]);
    expect(n).toBe(2);
    expect(st().past.length).toBe(1);
    st().undo();
    expect(JSON.stringify(st().build)).toBe(JSON.stringify(before));
  });
  it('an add-on kind switched off with several parts', () => {
    start('addon', 'add-pads');
    addOnDecks('knob-bank', [undefined, undefined]);
    useBuilder.setState({ past: [], future: [] });
    const before = st().build;
    expect(before.modules.filter((m) => m.type === 'knob-bank').length).toBeGreaterThanOrEqual(2);
    const r = toggleKind('knob-bank', 'Knobs');
    expect(r.message).toBe('Removed knobs');
    expect(st().build.modules.some((m) => m.type === 'knob-bank')).toBe(false);
    expect(st().past.length).toBe(1);
    st().undo();
    expect(JSON.stringify(st().build)).toBe(JSON.stringify(before));
  });
  it('more mixer channels', () => {
    const before = start('mixer', 'mix-battle');
    const strips = before.modules.filter((m) => m.type === 'channel-strip').length;
    const r = setChannelCount(strips + 2);
    expect(r.refused ?? false, r.message).toBe(false);
    expect(st().past.length).toBe(1);
    st().undo();
    expect(JSON.stringify(st().build)).toBe(JSON.stringify(before));
  });
  it('the deck count', () => {
    const before = start('controller', 'ctl-essentials');
    st().setDeckCount(4);
    expect(st().past.length).toBe(1);
    st().undo();
    expect(JSON.stringify(st().build)).toBe(JSON.stringify(before));
  });
});

describe('task 5: Connect is asked in the words of each kind of gear', () => {
  const text = (p: ReturnType<typeof connectPlan>): string => JSON.stringify(p);
  it('a turntable is not asked about controllers or decks', () => {
    const p = connectPlan(buildFromTemplate('turntable', 'tt-direct'), MAX_CHANNELS);
    expect(p.sections).not.toContain('mode');
    expect(p.sections[0]).toBe('outputs');
    const shown = { ...p, modes: [] };
    expect(text(shown)).not.toMatch(/controller|decks?\b/i);
  });
  it('a mixer starts with its inputs and outputs', () => {
    const p = connectPlan(buildFromTemplate('mixer', 'mix-club'), MAX_CHANNELS);
    expect(p.sections.slice(0, 2)).toEqual(['inputs', 'outputs']);
    expect(p.counts.map((c) => c.key)).toEqual(expect.arrayContaining(['phonoInputs', 'lineInputs']));
  });
  it('an add-on is about USB and power', () => {
    const p = connectPlan(buildFromTemplate('addon', 'add-pads'), MAX_CHANNELS);
    expect(p.sections.slice(0, 2)).toEqual(['power', 'inputs']);
    expect(p.counts[0].key).toBe('usbPorts');
    expect(p.sections).not.toContain('mode');
  });
  it('a player asks where the music comes from', () => {
    const p = connectPlan(buildFromTemplate('player', 'ply-club'), MAX_CHANNELS);
    expect(p.sections[0]).toBe('mode');
    expect(p.counts.map((c) => c.key)).not.toContain('phonoInputs');
  });
});

describe('task 7: loose ends', () => {
  it('R5-10: no switch tile also carries aria-pressed', () => {
    for (const [f, text] of Object.entries(TSX)) {
      for (const tag of text.match(/<button[^>]*role="switch"[^>]*>/g) ?? []) expect(tag, f).not.toMatch(/aria-pressed/);
    }
  });
  it('R5-11: the power tiles show battery and USB power when the build runs on them; the last output is disabled', async () => {
    const { powerOptions, LAST_OUT } = await import('./guide/actions');
    expect(powerOptions('battery').map((o) => o.value)).toContain('battery');
    expect(powerOptions('usb-bus').map((o) => o.value)).toContain('usb-bus');
    expect(powerOptions('internal-psu').map((o) => o.value)).toEqual(['internal-psu', 'dc-adapter']);
    expect(LAST_OUT).toMatch(/somewhere/);
    expect(source('guide/Chapters.tsx')).toMatch(/disabled=\{last\}/);
  });
  it('R5-12: the open chapter stays in the list after its last part is removed (real unit)', async () => {
    const b = await buildFromLibrary('rane-performer');
    const flow = flowFor(b.base);
    const chapter = chaptersOf(flow, resolveBuild(b), {}).find((c) => c.modules.length > 0 && !c.def.widget)!;
    const types = new Set(chapter.def.types);
    const without = { ...b, modules: b.modules.filter((m) => !types.has(m.type)) };
    expect(chaptersOf(flow, resolveBuild(without), {}).some((c) => c.def.id === chapter.def.id)).toBe(false);
    expect(chaptersOf(flow, resolveBuild(without), {}, chapter.def.id).some((c) => c.def.id === chapter.def.id)).toBe(true);
  });
  it('R4-19: no CSS selects on an inline style, and phones get viewport-fit=cover', () => {
    expect(Object.keys(CSS).length).toBeGreaterThan(20);
    for (const [f, text] of Object.entries(CSS)) expect(text, f).not.toMatch(/\[style\*?=/);
    expect(indexHtml).toMatch(/viewport-fit=cover/);
    expect(source('css/34-fix9.css')).toMatch(/safe-area-inset-top/);
  });
  it('R4-7: a gear row shows the size note, and its label does not repeat "In the style of"', () => {
    const e = { brand: 'X', model: 'Y', year: 2020, decks: 4, channels: 4, width: 783, depth: 376, realWidth: 783, realDepth: 402,
      sizeNote: 'top 783 × 376 mm, overall 783 × 402 mm with what sticks out' } as unknown as LibraryEntry;
    expect(gearMeta(e)).toContain('top 783 × 376 mm, overall 783 × 402 mm');
    expect(gearMeta(e, true)).toContain('real 783 × 402 mm');
    const picker = source('library/GearPicker.tsx');
    expect(picker.match(/In the style of \$\{gearTitle/g) ?? []).toHaveLength(0);
  });
});

describe('task 8: a size tile previews its cost, never the size', () => {
  it('a size key never starts the model preview', () => {
    const src = source('guide/Choices.tsx');
    const enter = src.slice(src.indexOf('onPointerEnter={(e) => {'), src.indexOf('onFocus='));
    expect(enter).toMatch(/if \(sizes\) \{ setSizeHover\(.*\); return; \}/);
    expect(enter.indexOf('return; }')).toBeLessThan(enter.indexOf('startPreview('));
  });
});
