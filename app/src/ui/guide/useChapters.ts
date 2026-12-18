import { useMemo } from 'react';
import { useBuilder, useResolved } from '../../core/store';
import type { BaseKind, ResolvedBuild, ResolvedModule } from '../../core/types';
import type { StepId } from '../../core/store';
import { ALL_PARTS, BODY, ENGRAVING, FINISH, flowFor } from './flows';
import type { ChapterDef, ChapterGroup, FlowDef } from './flows';
import { useGuide } from './state';

export interface LiveChapter {
  def: ChapterDef;
  /** the parts on the board this chapter covers, in board order (decks first, then channels) */
  modules: ResolvedModule[];
  done: boolean;
}

const order = (m: ResolvedModule): number => (m.placed.deck ?? 0) * 100 + (m.placed.channel ?? 0);

/**
 * The chapters of a build's flow that apply to what is on the board. Pure: Panel and the step share it.
 * `worked`: the chapters the person has worked through (guide/state `done`): a chapter is ticked only when its own
 * criterion holds, never just because it was opened or jumped past (R7-4).
 * `keep`: the chapter that is open now. It is never dropped from the list while it is open (R5-12).
 */
export function chaptersOf(flow: FlowDef, r: ResolvedBuild, worked: Record<string, true>, keep?: string): LiveChapter[] {
  const key = r.build.id;
  const fromRealUnit = Boolean(r.build.inspiredBy);
  const out: LiveChapter[] = [];
  for (const def of flow.chapters) {
    const modules = r.modules.filter((m) => def.types.includes(m.def.type)).sort((a, b) => order(a) - order(b));
    const deckParts = r.modules.some((m) => m.def.scope === 'deck');
    const has = def.widget === 'decks' ? deckParts
      : def.widget === 'addon-kind' ? r.modules.length > 0
        : def.widget === 'sockets' || def.widget === 'body' || def.widget === 'finish' || def.widget === 'engraving' ? true
          : modules.length > 0;
    // a build that follows a real unit only walks through what that unit has; the open chapter stays in the list
    // until the person leaves it, even when its last part was just removed (R5-12)
    if (fromRealUnit && !has && def.id !== keep) continue;
    const visited = Boolean(worked[`${key}:${def.id}`]);
    out.push({ def, modules, done: def.done === 'visited' ? visited : has && visited });
  }
  return out;
}

/**
 * The store still has three step ids for what is now one Build step ('layout', 'look', 'engrave'): the stage and
 * the build check read them. The open chapter decides which one is set: the Engraving chapter is 'engrave' (the
 * stage then lets engravings be picked and dragged and holds the parts still), every other chapter is 'layout'.
 * 'look' is only ever set from outside (an old link, a build-check row): Panel.tsx turns it into the Finish chapter.
 */
export function stepOfChapter(id: string): StepId {
  return id === ENGRAVING ? 'engrave' : 'layout';
}
/** True for the three store steps that are the Build step. */
export const isBuildStep = (step: StepId): boolean => step === 'layout' || step === 'look' || step === 'engrave';

/** Which group of the rail a chapter id belongs to. */
export function groupOf(c: { list: LiveChapter[] }, id: string): ChapterGroup | 'all' {
  if (id === ALL_PARTS) return 'all';
  if (id === BODY) return 'shape';
  if (id === FINISH || id === ENGRAVING) return 'style';
  return c.list.find((x) => x.def.id === id)?.def.group ?? 'parts';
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
  const worked = useGuide((s) => s.done);
  const dir = useGuide((s) => s.dir);
  return useMemo(() => {
    const flow = flowFor(base);
    const list = chaptersOf(flow, resolved, worked, stored);
    const ids = [...list.map((c) => c.def.id), ALL_PARTS];
    const current = stored && ids.includes(stored) ? stored : ids[0];
    const index = ids.indexOf(current);
    const go = (id: string): void => {
      useGuide.getState().setChapter(key, id, ids.indexOf(id) >= index ? 1 : -1);
      // the store step follows the chapter (see stepOfChapter), but only inside the Build step
      const b = useBuilder.getState();
      if (isBuildStep(b.step) && b.step !== stepOfChapter(id)) b.setStep(stepOfChapter(id));
    };
    return { base, key, flow, list, current, index, dir, go, nextId: ids[index + 1] ?? null, prevId: index > 0 ? ids[index - 1] : null };
  }, [base, key, resolved, worked, stored, dir]);
}

/** Label for a chapter id in the footer ("Next: Pads"). */
export function chapterLabel(c: Chapters, id: string): string {
  return id === ALL_PARTS ? 'All parts' : c.list.find((x) => x.def.id === id)?.def.title ?? '';
}
