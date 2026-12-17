import { useMemo } from 'react';
import { create } from 'zustand';
import { autoArrange, findFreeSpot, fitChassis, snap } from './arrange';
import { emptyBuild, uid } from './defaults';
import { priceBuild } from './pricing/engine';
import { getModuleDef } from './registry';
import { resolveBuild, resolveModule } from './resolve';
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

function loadSaved(): Build | null {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return null;
    const b = JSON.parse(raw) as Build;
    return b && b.schema === 1 && Array.isArray(b.modules) ? b : null;
  } catch { return null; }
}
function save(build: Build): void {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(build)); } catch { /* storage may be unavailable */ }
}

export const useBuilder = create<BuilderState>((set, get) => {
  /** apply a build change, recording history unless transient */
  const commit = (fn: (b: Build) => Build, transient = false): void => {
    const { build, past } = get();
    const next = fn(build);
    if (next === build) return;
    save(next);
    if (transient) set({ build: next });
    else set({ build: next, past: [...past.slice(-HISTORY_LIMIT + 1), build], future: [] });
  };
  const patchModule = (b: Build, id: string, fn: (m: PlacedModule) => PlacedModule): Build => ({
    ...b, modules: b.modules.map((m) => (m.id === id ? fn(m) : m)),
  });

  const addModuleTo = (b: Build, type: string, opts: AddModuleOptions = {}): { build: Build; id: string } | null => {
    const def = getModuleDef(type);
    if (!def) return null;
    const id = uid('m');
    const draft: PlacedModule = {
      id, type, x: 0, y: 0, rot: 0, params: { ...(opts.params ?? {}) },
      deck: def.scope === 'deck' ? opts.deck ?? 1 : undefined,
      channel: def.scope === 'channel' ? opts.channel ?? 1 : undefined,
      mirrored: opts.mirrored,
    };
    const r = resolveBuild(b);
    const rm = resolveModule(draft, def, b);
    const spot = opts.x !== undefined && opts.y !== undefined
      ? { x: opts.x, y: opts.y }
      : findFreeSpot(r, rm.bounds.w, rm.bounds.h);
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
      commit(() => build);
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
      commit((b) => ({ ...b, modules: b.modules.filter((m) => m.id !== id) }));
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
    setModuleAssign: (id, patch) => commit((b) => patchModule(b, id, (m) => ({ ...m, ...patch }))),

    setChassis: (patch, transient) => commit((b) => ({ ...b, chassis: { ...b.chassis, ...patch } }), transient),
    setSkin: (patch, transient) =>
      commit((b) => ({ ...b, chassis: { ...b.chassis, skin: { ...b.chassis.skin, ...patch } } }), transient),
    setLook: (patch, transient) => commit((b) => ({ ...b, look: { ...b.look, ...patch } }), transient),
    setSystem: (patch) => commit((b) => ({ ...b, system: { ...b.system, ...patch } })),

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
      commit((b) => ({ ...b, engravings: b.engravings.map((e) => (e.id === id ? { ...e, ...patch } : e)) }), transient),
    removeEngraving: (id) => {
      commit((b) => ({ ...b, engravings: b.engravings.filter((e) => e.id !== id) }));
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
      }
    },
    autoArrange: () => { commit((b) => autoArrange(b)); set((s) => ({ frameNonce: s.frameNonce + 1 })); },
    fitChassis: () => { commit((b) => fitChassis(b, true)); set((s) => ({ frameNonce: s.frameNonce + 1 })); },

    beginGesture: () => {
      const { build, past } = get();
      set({ past: [...past.slice(-HISTORY_LIMIT + 1), build], future: [] });
    },
    undo: () => {
      const { past, future, build } = get();
      if (!past.length) return;
      const prev = past[past.length - 1];
      save(prev);
      set({ build: prev, past: past.slice(0, -1), future: [build, ...future] });
    },
    redo: () => {
      const { past, future, build } = get();
      if (!future.length) return;
      const next = future[0];
      save(next);
      set({ build: next, past: [...past, build], future: future.slice(1) });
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
