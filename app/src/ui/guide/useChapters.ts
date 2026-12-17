import { useMemo } from 'react';
import { useBuilder, useResolved } from '../../core/store';
import type { BaseKind, ResolvedBuild, ResolvedModule } from '../../core/types';
import { ALL_PARTS, flowFor } from './flows';
import type { ChapterDef, FlowDef } from './flows';
import { useGuide } from './state';

export interface LiveChapter {
  def: ChapterDef;
  /** the parts on the board this chapter covers, in board order (decks first, then channels) */
  modules: ResolvedModule[];
  done: boolean;
}

const order = (m: ResolvedModule): number => (m.placed.deck ?? 0) * 100 + (m.placed.channel ?? 0);

/** The chapters of a build's flow that apply to what is on the board. Pure: Panel and the step share it. */
export function chaptersOf(flow: FlowDef, r: ResolvedBuild, seen: Record<string, true>): LiveChapter[] {
  const key = r.build.id;
  const fromRealUnit = Boolean(r.build.inspiredBy);
  const out: LiveChapter[] = [];
  for (const def of flow.chapters) {
    const modules = r.modules.filter((m) => def.types.includes(m.def.type)).sort((a, b) => order(a) - order(b));
    const deckParts = r.modules.some((m) => m.def.scope === 'deck');
    const has = def.widget === 'decks' ? deckParts
      : def.widget === 'addon-kind' ? r.modules.length > 0
        : def.widget === 'sockets' ? true
          : modules.length > 0;
    // a build that follows a real unit only walks through what that unit has
    if (fromRealUnit && !has) continue;
    const visited = Boolean(seen[`${key}:${def.id}`]);
    out.push({ def, modules, done: def.done === 'visited' ? visited : has && visited });
  }
  return out;
}

export interface Chapters {
  base: BaseKind;
  /** the build this position belongs to */
  key: string;
  flow: FlowDef;
  list: LiveChapter[];
  /** current chapter id, or 'all' for the free-form list */
  current: string;
  /** index in `list`, or list.length for 'all' */
  index: number;
  dir: 1 | -1;
  go(id: string): void;
  /** the id after / before the current one, or null at the ends of the step */
  nextId: string | null;
  prevId: string | null;
}

export function useChapters(): Chapters {
  const resolved = useResolved();
  const base = useBuilder((s) => s.build.base);
  const key = useBuilder((s) => s.build.id);
  const stored = useGuide((s) => s.chapter[key]);
  const seen = useGuide((s) => s.seen);
  const dir = useGuide((s) => s.dir);
  return useMemo(() => {
    const flow = flowFor(base);
    const list = chaptersOf(flow, resolved, seen);
    const ids = [...list.map((c) => c.def.id), ALL_PARTS];
    const current = stored && ids.includes(stored) ? stored : ids[0];
    const index = ids.indexOf(current);
    const go = (id: string): void => useGuide.getState().setChapter(key, id, ids.indexOf(id) >= index ? 1 : -1);
    return { base, key, flow, list, current, index, dir, go, nextId: ids[index + 1] ?? null, prevId: index > 0 ? ids[index - 1] : null };
  }, [base, key, resolved, seen, stored, dir]);
}

/** Label for a chapter id in the footer ("Next: Pads"). */
export function chapterLabel(c: Chapters, id: string): string {
  return id === ALL_PARTS ? 'All parts' : c.list.find((x) => x.def.id === id)?.def.title ?? '';
}
