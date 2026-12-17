import { useMemo } from 'react';
import { create } from 'zustand';
import { autoArrange, findFreeSpot, fitChassis, sameLayout, snap } from './arrange';
import { emptyBuild, uid } from './defaults';
import { priceBuild } from './pricing/engine';
import { getModuleDef } from './registry';
import { resolveBuild, resolveModule } from './resolve';
import { sanitizeBuild } from './sanitize';
import { validate } from './rules';
import { buildFromTemplate } from './templates';
import type {
  BaseKind, Build, Chassis, Engraving, Fix, Look, Params, ParamValue, PlacedModule, PriceBreakdown,
  ResolvedBuild, SystemSpec, Verdict,
} from './types';

export type StepId = 'base' | 'layout' | 'look' | 'engrave' | 'system' | 'review';
export type ViewMode = 'orbit' | 'top' | 'front' | 'back';
export type DetailMode = 'simple' | 'advanced';

export interface AddModuleOptions {
  deck?: number;
  channel?: number;
  params?: Params;
  x?: number;
  y?: number;
  mirrored?: boolean;
  select?: boolean;
}

export interface BuilderState {
  build: Build;
  past: Build[];
  future: Build[];

  // ui
  step: StepId;
  mode: DetailMode;
  view: ViewMode;
  selectedModuleId: string | null;
  selectedEngravingId: string | null;
  hoveredModuleId: string | null;
  /** id of an issue being hovered in the build-check list: the scene highlights its modules */
  highlightModuleIds: string[];
  dragging: boolean;
  /** bumps whenever the camera should re-frame the whole build */
  frameNonce: number;
  /** bumps whenever the camera should ease in on the selected module */
  focusNonce: number;
  /** studio = bright product-shot stage, club = dark stage with LED glow */
  stage: 'studio' | 'club';

  // build lifecycle
  newBuild(base: BaseKind, templateId?: string): void;
  loadBuild(build: Build): void;
  setName(name: string): void;

  // modules
  addModule(type: string, opts?: AddModuleOptions): string | null;
  removeModule(id: string): void;
  duplicateModule(id: string): string | null;
  /** transient=true while dragging: no history entry. Call beginGesture() once before a drag. */
  moveModule(id: string, x: number, y: number, transient?: boolean): void;
  rotateModule(id: string): void;
  setModuleParam(id: string, key: string, value: ParamValue, transient?: boolean): void;
  resetModuleParams(id: string): void;
  setModuleAssign(id: string, patch: { deck?: number; channel?: number; mirrored?: boolean }): void;

  // look / chassis / system
  setChassis(patch: Partial<Chassis>, transient?: boolean): void;
  setSkin(patch: Partial<Chassis['skin']>, transient?: boolean): void;
  setLook(patch: Partial<Look>, transient?: boolean): void;
  setSystem(patch: Partial<SystemSpec>): void;

  // engravings
  addEngraving(partial?: Partial<Engraving>): string;
  updateEngraving(id: string, patch: Partial<Engraving>, transient?: boolean): void;
  removeEngraving(id: string): void;

  // intelligence
  applyFix(fix: Fix): void;
  autoArrange(): void;
  fitChassis(): void;

  // history
  /** push the current build on the undo stack once, before a series of transient updates (drag, slider scrub) */
  beginGesture(): void;
  /** close the gesture opened by beginGesture(); if the build ended up exactly where it started, the undo entry is removed again */
  endGesture(): void;
  undo(): void;
  redo(): void;

  // ui actions
  setStep(step: StepId): void;
  setMode(mode: DetailMode): void;
  setView(view: ViewMode): void;
  select(moduleId: string | null): void;
  selectEngraving(id: string | null): void;
  hover(moduleId: string | null): void;
  setHighlight(ids: string[]): void;
  setDragging(d: boolean): void;
  frame(): void;
  /** select a module and ease the camera in on it */
  focusModule(id: string): void;
  setStage(stage: 'studio' | 'club'): void;
}

const STORAGE_KEY = 'gear-builder.build.v1';
const HISTORY_LIMIT = 80;

const SAVE_DELAY_MS = 400;

const storage = (): Storage | null => {
  try { return typeof localStorage === 'undefined' ? null : localStorage; } catch { return null; }
};

function loadSaved(): Build | null {
  try {
    const raw = storage()?.getItem(STORAGE_KEY);
    if (!raw) return null;
    return sanitizeBuild(JSON.parse(raw));
  } catch { return null; }
}

let pendingSave: Build | null = null;
let saveTimer: ReturnType<typeof setTimeout> | null = null;
function flushSave(): void {
  if (saveTimer !== null) { clearTimeout(saveTimer); saveTimer = null; }
  const build = pendingSave;
  pendingSave = null;
  if (!build) return;
  try { storage()?.setItem(STORAGE_KEY, JSON.stringify(build)); } catch { /* storage may be full or unavailable */ }
}
/** trailing debounce: a drag or a colour scrub writes once, shortly after it stops */
function save(build: Build): void {
  if (!storage()) return;
  pendingSave = build;
  if (saveTimer !== null) clearTimeout(saveTimer);
  saveTimer = setTimeout(flushSave, SAVE_DELAY_MS);
}
if (typeof window !== 'undefined' && typeof window.addEventListener === 'function') {
  window.addEventListener('pagehide', flushSave);
}

/** true when every key of the patch already has that value (small JSON values only) */
function patchIsNoop<T extends object>(current: T, patch: Partial<T>): boolean {
  for (const key of Object.keys(patch) as Array<keyof T>) {
    const a = current[key];
    const b = patch[key];
    if (a !== b && JSON.stringify(a) !== JSON.stringify(b)) return false;
  }
  return true;
}

export const useBuilder = create<BuilderState>((set, get) => {
  /** apply a build change, recording history unless transient */
  const commit = (fn: (b: Build) => Build, transient = false): void => {
    const { build, past } = get();
    const next = fn(build);
    if (next === build) return;
    save(next);
    if (transient) { set({ build: next }); return; }
    // an open gesture that has not changed anything yet already put this build on the stack: reuse that entry
    const reuse = gesture !== null && gesture.base === build && past[past.length - 1] === build;
    gesture = null;
    set({ build: next, past: reuse ? past : [...past.slice(-HISTORY_LIMIT + 1), build], future: [] });
  };
  /** the build as it was when beginGesture() ran, and the redo stack it cleared */
  let gesture: { base: Build; future: Build[] } | null = null;
  /** returns the same build object when the module is missing or fn changed nothing */
  const patchModule = (b: Build, id: string, fn: (m: PlacedModule) => PlacedModule): Build => {
    let changed = false;
    const modules = b.modules.map((m) => {
      if (m.id !== id) return m;
      const n = fn(m);
      if (n !== m) changed = true;
      return n;
    });
    return changed ? { ...b, modules } : b;
  };
  /** drop a selection that points at something the build no longer has */
  const liveSelection = (b: Build): Pick<BuilderState, 'selectedModuleId' | 'selectedEngravingId'> => {
    const { selectedModuleId, selectedEngravingId } = get();
    return {
      selectedModuleId: selectedModuleId && b.modules.some((m) => m.id === selectedModuleId) ? selectedModuleId : null,
      selectedEngravingId: selectedEngravingId && b.engravings.some((e) => e.id === selectedEngravingId) ? selectedEngravingId : null,
    };
  };

  const addModuleTo = (b: Build, type: string, opts: AddModuleOptions = {}): { build: Build; id: string } | null => {
    const def = getModuleDef(type);
    if (!def) return null;
    const id = uid('m');
    const draft: PlacedModule = {
      id, type, x: 0, y: 0, rot: 0, params: { ...(opts.params ?? {}) },
      // a deck / channel given by the caller is kept for any module (a single "Play" button can belong to deck 2)
      deck: opts.deck ?? (def.scope === 'deck' ? 1 : undefined),
      channel: opts.channel ?? (def.scope === 'channel' ? 1 : undefined),
      mirrored: opts.mirrored,
    };
    const r = resolveBuild(b);
    const rm = resolveModule(draft, def, b);
    let spot: { x: number; y: number };
    if (opts.x !== undefined && opts.y !== undefined) spot = { x: opts.x, y: opts.y };
    else {
      // land next to its own kind: the rest of its deck, the channel strips, or the other shared sections
      const kin = r.modules.filter((m) => (
        def.scope === 'deck' ? m.def.scope === 'deck' && (m.placed.deck ?? 1) === draft.deck
        : def.scope === 'channel' ? m.def.scope === 'channel'
        : m.def.scope === 'global'
      ));
      const near = kin.length
        ? {
          x: kin.reduce((s, m) => s + m.bounds.x + m.bounds.w / 2, 0) / kin.length,
          y: kin.reduce((s, m) => s + m.bounds.y + m.bounds.h / 2, 0) / kin.length,
        }
        : undefined;
      spot = findFreeSpot(r, rm.bounds.w, rm.bounds.h, undefined, near);
    }
    draft.x = spot.x; draft.y = spot.y;
    let next: Build = { ...b, modules: [...b.modules, draft] };
    // grow the chassis if the new module landed outside it
    next = fitChassis(next, false);
    return { build: next, id };
  };

  return {
    build: loadSaved() ?? buildFromTemplate('controller'),
    past: [],
    future: [],
    step: 'base',
    mode: 'simple',
    view: 'orbit',
    selectedModuleId: null,
    selectedEngravingId: null,
    hoveredModuleId: null,
    highlightModuleIds: [],
    dragging: false,
    frameNonce: 0,
    focusNonce: 0,
    stage: 'studio',

    newBuild: (base, templateId) => {
      commit(() => buildFromTemplate(base, templateId));
      set((s) => ({ selectedModuleId: null, selectedEngravingId: null, frameNonce: s.frameNonce + 1 }));
    },
    loadBuild: (build) => {
      const safe = sanitizeBuild(build);
      if (!safe) return;
      commit(() => safe);
      set((s) => ({ selectedModuleId: null, selectedEngravingId: null, frameNonce: s.frameNonce + 1 }));
    },
    setName: (name) => commit((b) => ({ ...b, name })),

    addModule: (type, opts) => {
      let newId: string | null = null;
      commit((b) => {
        const res = addModuleTo(b, type, opts);
        if (!res) return b;
        newId = res.id;
        return res.build;
      });
      if (newId && opts?.select !== false) set({ selectedModuleId: newId, selectedEngravingId: null });
      return newId;
    },
    removeModule: (id) => {
      commit((b) => (b.modules.some((m) => m.id === id) ? { ...b, modules: b.modules.filter((m) => m.id !== id) } : b));
      if (get().selectedModuleId === id) set({ selectedModuleId: null });
    },
    duplicateModule: (id) => {
      const src = get().build.modules.find((m) => m.id === id);
      if (!src) return null;
      return get().addModule(src.type, { deck: src.deck, channel: src.channel, params: { ...src.params }, mirrored: src.mirrored });
    },
    moveModule: (id, x, y, transient) =>
      commit((b) => patchModule(b, id, (m) => (m.x === snap(x) && m.y === snap(y) ? m : { ...m, x: snap(x), y: snap(y) })), transient),
    rotateModule: (id) =>
      commit((b) => patchModule(b, id, (m) => ({ ...m, rot: ((m.rot + 90) % 360) as PlacedModule['rot'] }))),
    setModuleParam: (id, key, value, transient) =>
      commit((b) => patchModule(b, id, (m) => (m.params[key] === value ? m : { ...m, params: { ...m.params, [key]: value } })), transient),
    resetModuleParams: (id) => commit((b) => patchModule(b, id, (m) => ({ ...m, params: {} }))),
    setModuleAssign: (id, patch) => commit((b) => patchModule(b, id, (m) => (patchIsNoop(m, patch) ? m : { ...m, ...patch }))),

    setChassis: (patch, transient) =>
      commit((b) => (patchIsNoop(b.chassis, patch) ? b : { ...b, chassis: { ...b.chassis, ...patch } }), transient),
    setSkin: (patch, transient) =>
      commit((b) => (patchIsNoop(b.chassis.skin, patch) ? b : { ...b, chassis: { ...b.chassis, skin: { ...b.chassis.skin, ...patch } } }), transient),
    setLook: (patch, transient) => commit((b) => (patchIsNoop(b.look, patch) ? b : { ...b, look: { ...b.look, ...patch } }), transient),
    setSystem: (patch) => commit((b) => (patchIsNoop(b.system, patch) ? b : { ...b, system: { ...b.system, ...patch } })),

    addEngraving: (partial) => {
      const id = uid('e');
      commit((b) => ({
        ...b,
        engravings: [...b.engravings, {
          id, text: 'YOUR NAME', x: b.chassis.width / 2, y: 14, size: 7, rot: 0, font: 'sans', style: 'engraved',
          color: '#e9e9ee', letterSpacing: 0.12, ...partial,
        }],
      }));
      set({ selectedEngravingId: id, selectedModuleId: null });
      return id;
    },
    updateEngraving: (id, patch, transient) =>
      commit((b) => {
        const cur = b.engravings.find((e) => e.id === id);
        if (!cur || patchIsNoop(cur, patch)) return b;
        return { ...b, engravings: b.engravings.map((e) => (e.id === id ? { ...e, ...patch } : e)) };
      }, transient),
    removeEngraving: (id) => {
      commit((b) => (b.engravings.some((e) => e.id === id) ? { ...b, engravings: b.engravings.filter((e) => e.id !== id) } : b));
      if (get().selectedEngravingId === id) set({ selectedEngravingId: null });
    },

    applyFix: (fix) => {
      const s = get();
      switch (fix.kind) {
        case 'addModule': s.addModule(fix.type, { deck: fix.deck, channel: fix.channel, params: fix.params }); break;
        case 'removeModule': s.removeModule(fix.moduleId); break;
        case 'moveModule': s.moveModule(fix.moduleId, fix.x, fix.y); break;
        case 'setParam': s.setModuleParam(fix.moduleId, fix.key, fix.value); break;
        case 'setSystem': s.setSystem(fix.patch); break;
        case 'setChassis': s.setChassis(fix.patch); break;
        case 'autoArrange': s.autoArrange(); break;
        case 'fitChassis': s.fitChassis(); break;
        case 'assign': s.setModuleAssign(fix.moduleId, { ...(fix.deck !== undefined ? { deck: fix.deck } : {}), ...(fix.channel !== undefined ? { channel: fix.channel } : {}) }); break;
        case 'updateEngraving': s.updateEngraving(fix.engravingId, fix.patch); break;
      }
    },
    autoArrange: () => {
      const before = get().build;
      commit((b) => { const next = autoArrange(b); return sameLayout(b, next) ? b : next; });
      if (get().build !== before) set((s) => ({ frameNonce: s.frameNonce + 1 }));
    },
    fitChassis: () => {
      const before = get().build;
      commit((b) => { const next = fitChassis(b, true); return sameLayout(b, next) ? b : next; });
      if (get().build !== before) set((s) => ({ frameNonce: s.frameNonce + 1 }));
    },

    beginGesture: () => {
      const { build, past, future } = get();
      // idempotent while a gesture is open and nothing has changed yet
      if (gesture !== null && gesture.base === build && past[past.length - 1] === build) return;
      gesture = { base: build, future };
      set({ past: [...past.slice(-HISTORY_LIMIT + 1), build], future: [] });
    },
    endGesture: () => {
      const g = gesture;
      gesture = null;
      if (!g) return;
      const { build, past } = get();
      if (past[past.length - 1] !== g.base) return;
      if (build !== g.base && JSON.stringify(build) !== JSON.stringify(g.base)) return;
      // nothing changed: take the entry back and restore the redo stack
      if (build !== g.base) save(g.base);
      set({ build: g.base, past: past.slice(0, -1), future: g.future });
    },
    undo: () => {
      gesture = null;
      const { future, build } = get();
      let { past } = get();
      // skip steps left by a gesture that never changed anything
      while (past.length && past[past.length - 1] === build) past = past.slice(0, -1);
      if (!past.length) { if (past !== get().past) set({ past }); return; }
      const prev = past[past.length - 1];
      save(prev);
      set({ build: prev, past: past.slice(0, -1), future: [build, ...future], ...liveSelection(prev) });
    },
    redo: () => {
      gesture = null;
      const { past, future, build } = get();
      if (!future.length) return;
      const next = future[0];
      save(next);
      set({ build: next, past: [...past, build], future: future.slice(1), ...liveSelection(next) });
    },

    setStep: (step) => set({ step }),
    setMode: (mode) => set({ mode }),
    setView: (view) => set({ view }),
    select: (moduleId) => set({ selectedModuleId: moduleId, selectedEngravingId: moduleId ? null : get().selectedEngravingId }),
    selectEngraving: (id) => set({ selectedEngravingId: id, selectedModuleId: id ? null : get().selectedModuleId }),
    hover: (moduleId) => { if (get().hoveredModuleId !== moduleId) set({ hoveredModuleId: moduleId }); },
    setHighlight: (ids) => set({ highlightModuleIds: ids }),
    setDragging: (dragging) => set({ dragging }),
    frame: () => set((s) => ({ frameNonce: s.frameNonce + 1 })),
    focusModule: (id) => set((s) => ({ selectedModuleId: id, selectedEngravingId: null, focusNonce: s.focusNonce + 1 })),
    setStage: (stage) => set({ stage }),
  };
});

/* ---------- derived hooks (memoised on the build object) ---------- */

export function useResolved(): ResolvedBuild {
  const build = useBuilder((s) => s.build);
  return useMemo(() => resolveBuild(build), [build]);
}

export function useVerdict(): Verdict {
  const r = useResolved();
  return useMemo(() => validate(r), [r]);
}

export function usePrice(): PriceBreakdown {
  const r = useResolved();
  return useMemo(() => priceBuild(r), [r]);
}

export { emptyBuild };
