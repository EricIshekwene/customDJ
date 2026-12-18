import { bodyLimit, faceOf, sectionAt, DROP_LIMITS } from './defaults';
import { bandEdge, bandLiftAt, panelUnderBand, wholeOnBand } from './links/edge';
import { getModuleDef } from './registry';
import type {
  Build, Capability, ModuleDef, Params, PlacedModule, Rect, ResolvedBuild, ResolvedModule, ResolvedPrimitive,
} from './types';

export function fillParams(def: ModuleDef, overrides: Params): Params {
  const out: Params = {};
  for (const p of def.params) out[p.key] = overrides[p.key] ?? p.default;
  return out;
}

/** Rotate a local point (inside a w×d module) by rot degrees clockwise; returns the point inside the rotated footprint. */
export function rotateLocal(x: number, y: number, w: number, d: number, rot: number): { x: number; y: number } {
  switch (((rot % 360) + 360) % 360) {
    case 90: return { x: d - y, y: x };
    case 180: return { x: w - x, y: d - y };
    case 270: return { x: y, y: w - x };
    default: return { x, y };
  }
}

export function footprint(w: number, d: number, rot: number): { w: number; h: number } {
  return rot === 90 || rot === 270 ? { w: d, h: w } : { w, h: d };
}

export function resolveModule(placed: PlacedModule, def: ModuleDef, build: Build): ResolvedModule {
  const params = fillParams(def, placed.params);
  const layout = def.layout(params, { base: build.base, deck: placed.deck, channel: placed.channel, mirrored: placed.mirrored });
  const fp = footprint(layout.w, layout.d, placed.rot);
  const bounds: Rect = { x: placed.x, y: placed.y, w: fp.w, h: fp.h };
  const primitives: ResolvedPrimitive[] = layout.primitives.map((prim) => {
    const p = rotateLocal(prim.x, prim.y, layout.w, layout.d, placed.rot);
    return {
      key: `${placed.id}:${prim.id}`,
      moduleId: placed.id,
      prim,
      fx: placed.x + p.x,
      fy: placed.y + p.y,
      frot: (placed.rot + (prim.rot ?? 0)) % 360,
    };
  });
  // data only: which surface the part is on and how far its section sits below (+) or above (-) the main plate
  const face = faceOf(placed);
  const section = face === 'top' ? sectionAt(build.chassis, bounds.x + bounds.w / 2, bounds.y + bounds.h / 2) : null;
  const d = section?.drop;
  const drop = typeof d === 'number' && Number.isFinite(d) ? Math.min(Math.max(d, DROP_LIMITS[0]), DROP_LIMITS[1]) : 0;
  const rm: ResolvedModule = { placed, def, params, layout, bounds, primitives, face, drop };
  if (section) rm.sectionId = section.id;
  // LINK13: the raised band carries whole parts only (no centre test); a part in front of it keeps its panel's recess
  const edge = bandEdge(build.chassis);
  if (face === 'top') {
    rm.onBand = edge !== null && wholeOnBand(edge, bounds.y, bounds.h);
    rm.lift = rm.onBand ? bandLiftAt(build.chassis, bounds.y) : section && panelUnderBand(build.chassis, section) ? 0 : -drop;
  } else {
    rm.lift = face === 'rear' && edge !== null ? bodyLimit('rearRise', Number(build.chassis.rearRise) || 0, 0) : 0;
  }
  return rm;
}

/** capabilities that belong to one mixer channel */
const CHANNEL_CAPS: ReadonlySet<Capability> = new Set<Capability>([
  'mix.channelFader', 'mix.trim', 'mix.eq', 'mix.filter', 'mix.cue', 'mix.meter', 'mix.fxAssign', 'mix.crossfaderAssign',
]);

/* ------------------------------------------------------------------ */
/* Round 15 (C1-9): one resolve per build object                        */
/* ------------------------------------------------------------------ */

/**
 * Every reader on a drag frame (stage, price, build check, chapters) asks for the same build: it is resolved once.
 * The cache is keyed on the build object (a WeakMap, so old builds are freed) and guarded by a flat signature of the
 * build's values four levels deep (build, modules, module, params; chassis, sections, section), so code that edits a
 * build in place (sanitize, the library, tests) never reads a stale result. The signature costs microseconds; a resolve
 * of the largest real unit costs milliseconds.
 */
const RESOLVED = new WeakMap<Build, { sig: unknown[]; r: ResolvedBuild }>();
function flatSig(v: unknown, depth: number, out: unknown[]): void {
  out.push(v);
  if (depth <= 0 || v === null || typeof v !== 'object') return;
  if (Array.isArray(v)) { out.push(v.length); for (const x of v) flatSig(x, depth - 1, out); return; }
  for (const k in v as Record<string, unknown>) { out.push(k); flatSig((v as Record<string, unknown>)[k], depth - 1, out); }
}
function buildSig(build: Build): unknown[] {
  const out: unknown[] = []; flatSig(build, 4, out);
  // the part definitions too: tests clear and refill the registry
  if (Array.isArray(build.modules)) for (const m of build.modules) out.push(m && typeof m === 'object' ? getModuleDef(m.type) : undefined);
  return out;
}
const sameSig = (a: unknown[], b: unknown[]): boolean => {
  if (a.length !== b.length) return false;
  for (let i = 0; i < a.length; i++) if (!Object.is(a[i], b[i])) return false;
  return true;
};
/** true when `r` is the cached resolve of `r.build` and that build has not been edited in place since */
export function isFreshResolve(r: ResolvedBuild): boolean {
  const hit = r && r.build && typeof r.build === 'object' ? RESOLVED.get(r.build) : undefined;
  return hit !== undefined && hit.r === r && sameSig(hit.sig, buildSig(r.build));
}

export function resolveBuild(build: Build): ResolvedBuild {
  if (!build || typeof build !== 'object') return resolveBuildFresh(build);
  const sig = buildSig(build);
  const hit = RESOLVED.get(build);
  if (hit && sameSig(hit.sig, sig)) return hit.r;
  const r = resolveBuildFresh(build);
  RESOLVED.set(build, { sig, r });
  return r;
}

/** the resolve itself, never cached (resolveBuild caches it) */
export function resolveBuildFresh(build: Build): ResolvedBuild {
  const modules: ResolvedModule[] = [];
  const unknown: PlacedModule[] = [];
  const deckCaps: Record<number, Set<Capability>> = {};
  const channelCaps: Record<number, Set<Capability>> = {};
  const globalCaps = new Set<Capability>();

  for (const placed of build.modules) {
    const def = getModuleDef(placed.type);
    if (!def) { unknown.push(placed); continue; }
    const rm = resolveModule(placed, def, build);
    modules.push(rm);
    // each capability is routed by its own level, not by the module's scope: a global single
    // "Play" button assigned to deck 2 gives deck 2 a play button
    for (const cap of rm.layout.provides) {
      if (cap.startsWith('deck.')) (deckCaps[placed.deck ?? 1] ??= new Set()).add(cap);
      else if (CHANNEL_CAPS.has(cap)) (channelCaps[placed.channel ?? 1] ??= new Set()).add(cap);
      else globalCaps.add(cap);
    }
    // role banks (round 7): capabilities a part gives to OTHER channels or decks, exactly as if a part assigned there provided them
    for (const e of rm.layout.providesFor ?? []) {
      if (!e || !Array.isArray(e.caps)) continue;
      const ch = typeof e.channel === 'number' && Number.isFinite(e.channel) ? e.channel : undefined;
      const dk = typeof e.deck === 'number' && Number.isFinite(e.deck) ? e.deck : undefined;
      for (const cap of e.caps) {
        if (ch !== undefined && CHANNEL_CAPS.has(cap)) (channelCaps[ch] ??= new Set()).add(cap);
        else if (dk !== undefined && cap.startsWith('deck.')) (deckCaps[dk] ??= new Set()).add(cap);
        else if (ch !== undefined) (channelCaps[ch] ??= new Set()).add(cap);
        else if (dk !== undefined) (deckCaps[dk] ??= new Set()).add(cap);
        else globalCaps.add(cap);
      }
    }
  }
  const decks = Object.keys(deckCaps).map(Number).sort((a, b) => a - b);
  const channels = Object.keys(channelCaps).map(Number).sort((a, b) => a - b);
  return {
    build, modules, unknown,
    primitives: modules.flatMap((m) => m.primitives),
    decks, channels, deckCaps, channelCaps, globalCaps,
  };
}

/** true if any deck/channel/global scope provides the capability */
export function hasCap(r: ResolvedBuild, cap: Capability): boolean {
  if (r.globalCaps.has(cap)) return true;
  for (const d of r.decks) if (r.deckCaps[d].has(cap)) return true;
  for (const c of r.channels) if (r.channelCaps[c].has(cap)) return true;
  return false;
}

export function rectsOverlap(a: Rect, b: Rect, gap = 0): boolean {
  return a.x < b.x + b.w + gap && a.x + a.w + gap > b.x && a.y < b.y + b.h + gap && a.y + a.h + gap > b.y;
}

/** the resolved parts of one face. `r.modules` holds the parts of every face; faceplate checks use `onFace(r, 'top')`. */
export function onFace(r: ResolvedBuild, face: 'top' | 'front' | 'rear'): ResolvedModule[] {
  return r.modules.filter((m) => (m.face ?? 'top') === face);
}
