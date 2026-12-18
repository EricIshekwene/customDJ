/**
 * Round 8: the body edited "like a product" (core/BODY.md "Body like a product").
 * Pure helpers on a Build: how slim it is, what the parts need from the shell, and faceplate panel presets.
 */
import { wallNeeds } from './arrange';
import { BEVEL_LIMITS, SIZE_LIMITS, faceOf } from './defaults';
import { resolveBuild } from './resolve';
import { cleanSections } from './sanitize';
import { socketsFit } from './system';
import type { Build, ChassisSection, Rect, ResolvedModule } from './types';
// round 8 (R7-1, R7-3): also reachable from here for the guide's run-time lookups (ui/guide/sizing.ts, symmetry.ts)
export { deckSymmetry, previewParamChange } from './room';

const clamp = (v: number, lo: number, hi: number): number => Math.min(Math.max(v, lo), hi);

/** shell height of the chunkiest body the "how slim" slider reaches, mm */
export const CHUNKY_HEIGHT = 120;
/** room a control needs inside the shell under the faceplate, mm */
const DEPTH_UNDER = { motorJog: 38, jog: 22, fader: 20, screen: 16, other: 12 } as const;

/**
 * What this build needs from the shell height, mm, and why. The slimmest body is never lower than this: the tallest
 * socket must fit the wall, wall parts must fit the wall, and the deepest control needs room under the faceplate.
 */
export function bodyNeeds(build: Build): { minHeight: number; reason: string } {
  let minHeight: number = SIZE_LIMITS.height[0]; let reason = '';
  const need = (h: number, why: string): void => { if (h > minHeight) { minHeight = h; reason = why; } };
  try { need(socketsFit(build).minHeight, 'the sockets on the back'); } catch { /* no sockets */ }
  need(wallNeeds(build).height, 'the parts on the front or back wall');
  for (const p of resolveBuild(build).primitives) {
    const k = p.prim;
    if (k.kind === 'jog') need(k.motorized || k.record ? DEPTH_UNDER.motorJog : DEPTH_UNDER.jog, k.motorized || k.record ? 'the motor under the platter' : 'the jog wheel');
    else if (k.kind === 'fader') need(DEPTH_UNDER.fader, 'the faders');
    else if (k.kind === 'screen') need(DEPTH_UNDER.screen, 'the screen');
    else if (k.kind !== 'label') need(DEPTH_UNDER.other, 'the controls');
  }
  return { minHeight: Math.min(Math.ceil(minHeight), SIZE_LIMITS.height[1]), reason };
}

/** the shell height range the "how slim" slider covers for this build: [slimmest, chunkiest] */
export function slimRange(build: Build): readonly [number, number] {
  const lo = bodyNeeds(build).minHeight;
  return [lo, Math.max(lo, Math.min(SIZE_LIMITS.height[1], CHUNKY_HEIGHT))];
}

/** How slim the body is, 0 (chunky) to 1 (as slim as the parts allow), read from its shell height. */
export function slimnessOf(build: Build): number {
  const [lo, hi] = slimRange(build);
  if (hi <= lo) return 1;
  return Math.round(clamp((hi - build.chassis.height) / (hi - lo), 0, 1) * 100) / 100;
}

/**
 * The build with its body made slim (v = 1) or chunky (v = 0) in one move: shell height from the chunkiest 120 mm
 * down to what the tallest part needs, the bottom tray share from 50 % down to 30 %, the top-edge bevel from 8 mm
 * down to 2 mm. Never lower than `bodyNeeds(build).minHeight`. The same build when nothing changes.
 */
export function setSlimness(build: Build, v: number): Build {
  const t = clamp(Number.isFinite(v) ? v : 0, 0, 1);
  const [lo, hi] = slimRange(build);
  const height = Math.round(hi - (hi - lo) * t);
  const trayHeight = Math.round((0.5 - 0.2 * t) * 100) / 100;
  const bevel = clamp(Math.round((8 - 6 * t) * 2) / 2, BEVEL_LIMITS[0], Math.min(BEVEL_LIMITS[1], height / 2));
  const c = build.chassis;
  if (c.height === height && c.trayHeight === trayHeight && c.bevel === bevel) return build;
  return { ...build, chassis: { ...c, height, trayHeight, bevel } };
}

export type SectionPreset = 'none' | 'three-panel' | 'mixer-recess' | 'decks-raised';
export const SECTION_PRESETS: ReadonlyArray<{ id: SectionPreset; label: string; hint: string }> = [
  { id: 'none', label: 'One plate', hint: 'A single flat top with no seams.' },
  { id: 'three-panel', label: 'Three panels', hint: 'Deck, mixer, deck, with a seam between them.' },
  { id: 'mixer-recess', label: 'Sunken faders', hint: 'Three panels, and the fader area sits a little lower.' },
  { id: 'decks-raised', label: 'Raised decks', hint: 'Three panels, with both deck panels standing a little proud.' },
];

const boxOf = (list: ResolvedModule[]): Rect | null => {
  if (list.length === 0) return null;
  const x0 = Math.min(...list.map((m) => m.bounds.x)); const y0 = Math.min(...list.map((m) => m.bounds.y));
  const x1 = Math.max(...list.map((m) => m.bounds.x + m.bounds.w)); const y1 = Math.max(...list.map((m) => m.bounds.y + m.bounds.h));
  return { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
};

/**
 * Faceplate panels generated from where the parts are. The mixer panel spans the parts that belong to no deck
 * (channel strips, crossfader, effects, browse); the seams run halfway between it and the deck parts on each side.
 * A build with no such split (no decks, or no mixer parts) is cut in thirds. 'mixer-recess' adds a 3 mm recessed
 * panel from the top of the faders to the front edge; 'decks-raised' lifts both deck panels by 2 mm.
 */
export function sectionsForPreset(build: Build, preset: SectionPreset): ChassisSection[] {
  if (preset === 'none') return [];
  const { width: W, depth: D } = build.chassis;
  const tops = resolveBuild(build).modules.filter((m) => faceOf(m.placed) === 'top');
  const mixerParts = tops.filter((m) => m.def.scope !== 'deck');
  const mixer = boxOf(mixerParts);
  let x1 = Math.round(W / 3); let x2 = Math.round((2 * W) / 3);
  if (mixer) {
    const cx = mixer.x + mixer.w / 2;
    const decks = tops.filter((m) => m.def.scope === 'deck');
    const left = decks.filter((m) => m.bounds.x + m.bounds.w / 2 < cx && m.bounds.x + m.bounds.w <= mixer.x + 0.5);
    const right = decks.filter((m) => m.bounds.x + m.bounds.w / 2 > cx && m.bounds.x >= mixer.x + mixer.w - 0.5);
    if (left.length && right.length) {
      x1 = Math.round((Math.max(...left.map((m) => m.bounds.x + m.bounds.w)) + mixer.x) / 2);
      x2 = Math.round((mixer.x + mixer.w + Math.min(...right.map((m) => m.bounds.x))) / 2);
    }
  }
  x1 = clamp(x1, 8, W - 16); x2 = clamp(x2, x1 + 8, W - 8);
  const raise = preset === 'decks-raised' ? { drop: -2 } : {};
  const out: ChassisSection[] = [
    { id: 'deck-l', x: 0, y: 0, w: x1, h: D, ...raise },
    { id: 'mixer', x: x1, y: 0, w: x2 - x1, h: D },
    { id: 'deck-r', x: x2, y: 0, w: W - x2, h: D, ...raise },
  ];
  if (preset === 'mixer-recess') {
    const faders = boxOf(mixerParts.filter((m) => m.primitives.some((p) => p.prim.kind === 'fader') && m.bounds.x >= x1 - 0.5 && m.bounds.x + m.bounds.w <= x2 + 0.5));
    const y = faders ? clamp(Math.round(faders.y - 6), 0, D - 8) : Math.round(D * 0.6);
    out.push({ id: 'faders', x: x1, y, w: x2 - x1, h: D - y, drop: 3 });
  }
  return cleanSections(out, build.chassis).sections;
}

/** The build with `chassis.sections` set from a preset (see sectionsForPreset). The same build when nothing changes. */
export function sectionPreset(build: Build, preset: SectionPreset): Build {
  const sections = sectionsForPreset(build, preset);
  if (JSON.stringify(sections) === JSON.stringify(build.chassis.sections ?? [])) return build;
  return { ...build, chassis: { ...build.chassis, sections } };
}

/** which preset the current panels match, or 'custom' (hand-made panels) */
export function sectionPresetOf(build: Build): SectionPreset | 'custom' {
  const now = JSON.stringify(build.chassis.sections ?? []);
  for (const p of ['none', 'three-panel', 'mixer-recess', 'decks-raised'] as const) if (JSON.stringify(sectionsForPreset(build, p)) === now) return p;
  return 'custom';
}
