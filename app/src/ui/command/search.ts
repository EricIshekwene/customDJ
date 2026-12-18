/**
 * What the search palette can find. The ranking and the index belong to core (`core/search.ts`: `buildSearchIndex`,
 * `searchBuild`); this file adapts to it and carries a small local index for the time core's is not there, plus the
 * actions that only the UI can run (dark mode, camera views, opening the catalog).
 */
import { partName } from '../../core/place';
import { allModuleDefs, getModuleDef } from '../../core/registry';
import type { Build, ModuleDef, ParamDef } from '../../core/types';

export type ResultKind = 'part' | 'setting' | 'action' | 'catalog' | 'gear';
export interface SearchResult {
  kind: ResultKind;
  id: string;
  title: string;
  subtitle?: string;
  chapter?: string;
  moduleId?: string;
  param?: string;
  /** a function (UI actions) or core's action as data (`{ action: 'autoArrange' }`), run by command/run.ts */
  run?: (() => unknown) | { action: string; type?: string; gearId?: string };
  /** catalog part type, when the result is a part to add or a part on the board */
  type?: string;
}

export const GROUPS: Array<{ kind: ResultKind; label: string }> = [
  { kind: 'part', label: 'On your build' },
  { kind: 'setting', label: 'Settings' },
  { kind: 'action', label: 'Actions' },
  { kind: 'catalog', label: 'Add a part' },
  { kind: 'gear', label: 'Real gear' },
];

interface CoreSearch {
  buildSearchIndex?: (build: Build) => unknown;
  searchBuild?: (index: unknown, query: string) => SearchResult[];
}
// present once the core engineer lands it; an optional import so the palette never waits on it
const found = import.meta.glob('../../core/search.ts', { eager: true }) as Record<string, CoreSearch>;
const core: CoreSearch | undefined = Object.values(found)[0];
export const hasCoreSearch = (): boolean => typeof core?.buildSearchIndex === 'function' && typeof core?.searchBuild === 'function';

const norm = (s: string): string => s.toLowerCase().replace(/color/g, 'colour').replace(/[^a-z0-9]+/g, ' ').trim();

interface Entry extends SearchResult { words: string }

/** Body and finish settings that are not part options. Chapters are the Build step's own (body, finish, engraving). */
const BODY_SETTINGS: Array<{ id: string; title: string; subtitle: string; chapter: string; words: string }> = [
  { id: 'tilt', title: 'Tilt', subtitle: 'Body · how much the top slopes toward you', chapter: 'body', words: 'tilt slope slant angle wedge raised rear' },
  { id: 'height', title: 'How slim it is', subtitle: 'Body · height', chapter: 'body', words: 'slim thin thick height tall profile' },
  { id: 'width', title: 'Width and depth', subtitle: 'Body · size', chapter: 'body', words: 'width depth size bigger smaller wide deep' },
  { id: 'feet', title: 'Feet and legs', subtitle: 'Body', chapter: 'body', words: 'feet foot legs stand rubber tall' },
  { id: 'endCaps', title: 'End rails and cheeks', subtitle: 'Body · the left and right ends', chapter: 'body', words: 'end rails cheeks side handles wood caps' },
  { id: 'color', title: 'Body colour', subtitle: 'Finish', chapter: 'finish', words: 'body colour paint finish black white' },
  { id: 'material', title: 'Material and finish', subtitle: 'Finish · aluminum, steel, matte, gloss', chapter: 'finish', words: 'material aluminum aluminium steel plastic wood matte gloss brushed skin' },
  { id: 'led', title: 'Lighting colour', subtitle: 'Finish · pads, rings and backlit keys', chapter: 'finish', words: 'lighting light led glow colour rgb backlight' },
  { id: 'engraving', title: 'Engraving', subtitle: 'Add text to a surface', chapter: 'engraving', words: 'engrave engraving text name logo print letters' },
];

function where(m: { deck?: number; channel?: number }, def: ModuleDef): string {
  if (def.scope === 'deck' && m.deck) return ` · deck ${m.deck}`;
  if (def.scope === 'channel' && m.channel) return ` · channel ${m.channel}`;
  return '';
}
const paramWords = (p: ParamDef): string => `${p.label} ${p.group} ${p.type === 'color' ? 'colour' : ''} ${(p.options ?? []).map((o) => o.label).join(' ')}`;

function localIndex(build: Build): Entry[] {
  const out: Entry[] = [];
  for (const m of build.modules) {
    const def = getModuleDef(m.type);
    if (!def) continue;
    const name = partName(def.name, true);
    const at = where(m, def);
    out.push({ kind: 'part', id: `part:${m.id}`, title: `${name}${at}`, subtitle: def.blurb, moduleId: m.id, type: m.type, words: norm(`${def.name} ${at} ${def.category}`) });
    for (const p of def.params) {
      if (p.visibleIf && !p.visibleIf.in.includes(m.params?.[p.visibleIf.key] ?? def.params.find((x) => x.key === p.visibleIf!.key)?.default as never)) continue;
      out.push({ kind: 'setting', id: `set:${m.id}:${p.key}`, title: `${name}: ${p.label.toLowerCase()}`, subtitle: `${p.group}${at}`, moduleId: m.id, param: p.key, type: m.type, words: norm(`${def.name} ${at} ${paramWords(p)}`) });
    }
  }
  for (const b of BODY_SETTINGS) out.push({ kind: 'setting', id: `body:${b.id}`, title: b.title, subtitle: b.subtitle, chapter: b.chapter, param: b.id, words: norm(`${b.title} ${b.words}`) });
  for (const def of allModuleDefs()) {
    out.push({ kind: 'catalog', id: `catalog:${def.type}`, title: `Add ${partName(def.name)}`, subtitle: def.blurb, type: def.type, words: norm(`add ${def.name} ${def.category} ${def.blurb}`) });
  }
  return out;
}

function localSearch(index: Entry[], query: string): SearchResult[] {
  const q = norm(query);
  if (!q) return [];
  const tokens = q.split(' ');
  const scored: Array<{ e: Entry; score: number }> = [];
  for (const e of index) {
    if (!tokens.every((t) => e.words.includes(t))) continue;
    const title = norm(e.title);
    const score = (title === q ? 8 : 0) + (title.startsWith(q) ? 4 : 0) + (tokens.every((t) => title.includes(t)) ? 3 : 0)
      + (e.kind === 'part' ? 2 : e.kind === 'setting' ? 1 : 0) - title.length / 200;
    scored.push({ e, score });
  }
  return scored.sort((a, b) => b.score - a.score).map((s) => s.e);
}

export interface PaletteIndex { core: unknown; local: Entry[] | null; build: Build }

export function makeIndex(build: Build): PaletteIndex {
  if (hasCoreSearch()) {
    try { return { core: core!.buildSearchIndex!(build), local: null, build }; } catch { /* fall through to the local index */ }
  }
  return { core: null, local: localIndex(build), build };
}

/** Ranked results for the typed text, best first, at most `cap` per group. UI-only actions are added by the caller. */
export function searchIndex(index: PaletteIndex, query: string): SearchResult[] {
  if (index.core && hasCoreSearch()) {
    try {
      const list = core!.searchBuild!(index.core, query);
      if (Array.isArray(list)) return list;
    } catch { /* the local index answers instead */ }
  }
  return localSearch(index.local ?? (index.local = localIndex(index.build)), query);
}

/** The part type a result is about, for its little picture. */
export function typeOf(r: SearchResult, build: Build): string | undefined {
  if (r.type) return r.type;
  if (r.run && typeof r.run === 'object' && r.run.type) return r.run.type;
  if (r.kind === 'setting' && r.chapter === 'engraving') return undefined;
  if (r.moduleId) return build.modules.find((m) => m.id === r.moduleId)?.type;
  const m = /^(?:catalog|add|part)[:.-](.+)$/.exec(r.id);
  if (m && getModuleDef(m[1])) return m[1];
  return getModuleDef(r.id) ? r.id : undefined;
}

export { norm as normalize };
