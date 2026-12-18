/** Shared helpers for the rules. Everything here is pure. */
import type { BaseKind, Capability, FixStep, Issue, IssueLevel, LabelledFix, ResolvedBuild, ResolvedModule, Rule, Severity, VerdictIssue } from '../types';

export type { FixStep, IssueLevel, LabelledFix } from '../types';

/** every base: rules about fit, power and engravings apply to anything with a faceplate */
export const ALL_BASES: BaseKind[] = ['controller', 'player', 'mixer', 'turntable', 'addon'];
/** the bases that play and mix tracks: deck, mixer and standalone rules only make sense on these */
export const GEAR_BASES: BaseKind[] = ['controller', 'player', 'mixer'];

/** Transport-case limits, mm */
export const MAX_WIDTH = 900;
export const MAX_DEPTH = 500;
/** How much larger than the fitted size (by area) the chassis may be before we suggest trimming it */
export const MAX_CHASSIS_SLACK = 0.15;
export const HEAVY_KG = 12;
/** Ergonomic limits, mm */
export const MIN_PAD = 22;
export const MIN_SCRATCH_JOG = 110;
export const MIN_MOTOR_PLATTER = 178;
export const MIN_TEMPO_TRAVEL = 60;

export function rule(id: string, bases: BaseKind[], check: (r: ResolvedBuild) => Issue[]): Rule {
  return { id, bases, check };
}

/** Headlines stay short enough for one line in the issue list. */
export const MAX_TITLE = 60;
export function clampTitle(title: string): string {
  return title.length <= MAX_TITLE ? title : `${title.slice(0, MAX_TITLE - 1).trimEnd()}…`;
}

interface IssueInit {
  subject?: string | number;
  severity: Severity;
  title: string;
  detail: string;
  category: Issue['category'];
  moduleIds?: string[];
  deck?: number;
  channel?: number;
  fix?: LabelledFix;
}

export function issue(ruleId: string, init: IssueInit): Issue {
  const { subject, fix, moduleIds, deck, channel, ...rest } = init;
  const out: Issue = { id: subject === undefined ? ruleId : `${ruleId}:${subject}`, ruleId, ...rest, title: clampTitle(rest.title) };
  if (moduleIds && moduleIds.length) out.moduleIds = moduleIds;
  if (deck !== undefined) out.deck = deck;
  if (channel !== undefined) out.channel = channel;
  if (fix) out.fix = fix;
  return out;
}

/** "2", "2 and 3", "1, 2 and 3" */
export function listNums(nums: number[]): string {
  if (nums.length <= 1) return nums.join('');
  return `${nums.slice(0, -1).join(', ')} and ${nums[nums.length - 1]}`;
}

/** "Channel 2 has" / "Channels 2 and 3 have" */
export function subjectHave(noun: string, nums: number[]): string {
  return nums.length === 1 ? `${noun} ${nums[0]} has` : `${noun}s ${listNums(nums)} have`;
}

export const isEmpty = (r: ResolvedBuild): boolean => r.build.modules.length === 0;
export const isStandalone = (r: ResolvedBuild): boolean => r.build.system.mode === 'standalone' || r.build.system.mode === 'hybrid';
export const hasAudio = (r: ResolvedBuild): boolean => r.build.system.audio !== 'none';

export const deckHas = (r: ResolvedBuild, deck: number, cap: Capability): boolean => r.deckCaps[deck]?.has(cap) ?? false;
export const channelHas = (r: ResolvedBuild, channel: number, cap: Capability): boolean => r.channelCaps[channel]?.has(cap) ?? false;
export const anyChannelHas = (r: ResolvedBuild, cap: Capability): boolean => r.channels.some((c) => channelHas(r, c, cap));

/** The decks a rule should look at. A player is one deck even before the first deck section is placed. */
export function decksOf(r: ResolvedBuild): number[] {
  if (r.decks.length > 0) return r.decks;
  return r.build.base === 'player' && !isEmpty(r) ? [1] : [];
}

/** Lowest number from 1 that is not in `used` */
export function firstFree(used: number[]): number {
  let n = 1;
  while (used.includes(n)) n += 1;
  return n;
}

export function modulesOfType(r: ResolvedBuild, type: string, where: { deck?: number; channel?: number } = {}): ResolvedModule[] {
  return r.modules.filter((m) => m.placed.type === type
    && (where.deck === undefined || (m.placed.deck ?? 1) === where.deck)
    && (where.channel === undefined || (m.placed.channel ?? 1) === where.channel));
}

/**
 * "Add this section" fix. Returns undefined when that section is already there for the same deck / channel
 * (adding a second copy would not help — the section exists but is configured without the missing control).
 */
export function addFix(r: ResolvedBuild, type: string, label: string, where: { deck?: number; channel?: number } = {}, params?: Record<string, string | number | boolean>): LabelledFix | undefined {
  if (modulesOfType(r, type, where).length > 0) return undefined;
  const fix: LabelledFix & { kind: 'addModule' } = { kind: 'addModule', type, label };
  if (where.deck !== undefined) fix.deck = where.deck;
  if (where.channel !== undefined) fix.channel = where.channel;
  if (params && Object.keys(params).length > 0) fix.params = params;
  return fix;
}

/**
 * "Add a master section" that fits this build: without a booth output the booth knob is left off, so the fix never
 * trades one warning for another (review R4-2).
 */
export function masterFix(r: ResolvedBuild, label: string): LabelledFix | undefined {
  return addFix(r, 'master', label, {}, hasAudio(r) && !r.build.system.boothOut ? { booth: false } : undefined);
}

/** deck number a module belongs to (deck scope only) */
export function deckOfModule(m: ResolvedModule): number | undefined {
  return m.def.scope === 'deck' ? m.placed.deck ?? 1 : undefined;
}

/** Any jog that a DJ would scratch on: declared scratch capability, vinyl-style top, or a motorized platter. */
export function hasScratchJog(r: ResolvedBuild): boolean {
  if (r.decks.some((d) => deckHas(r, d, 'deck.scratch'))) return true;
  return r.primitives.some((p) => p.prim.kind === 'jog' && (p.prim.top === 'vinyl' || p.prim.motorized));
}

/* ------------------------------------------------------------------ */
/* Levels: how the UI should word an item                               */
/* ------------------------------------------------------------------ */

/** error and warning are "issues" (need attention); info is a "suggestion" (the build is fine as it is). */
export const levelOf = (severity: Severity): IssueLevel => (severity === 'info' ? 'suggestion' : 'issue');

/** The step of the app where an item is fixed. Ids match the store's StepId ('system' is the Connect step). */

/** An issue with everything the UI needs to word and act on it. A superset of Issue, so old readers still work. */
export type RichIssue = VerdictIssue;

/** Attach more than one action to an issue: the first becomes `fix`, all are kept in `fixes`. */
export function withFixes<T extends Issue>(i: T, fixes: Array<LabelledFix | undefined>): T {
  const list = fixes.filter((f): f is LabelledFix => f !== undefined);
  if (list.length === 0) return i;
  return { ...i, fix: list[0], fixes: list };
}

/* ------------------------------------------------------------------ */
/* Decks and channels                                                   */
/* ------------------------------------------------------------------ */

/** "1 jog wheel" / "5 jog wheels" */
export function count(n: number, noun: string): string {
  return `${n} ${noun}${n === 1 ? '' : 's'}`;
}

/** Lowest number from 1 up to `max` that is not in `used`, or undefined when all are taken */
export function firstFreeUpTo(used: number[], max: number): number | undefined {
  const n = firstFree(used);
  return n <= max ? n : undefined;
}

/* ------------------------------------------------------------------ */
/* Engravings: size on the faceplate and colour contrast                */
/* ------------------------------------------------------------------ */

interface EngravingLike { text: string; x: number; y: number; size: number; rot?: number; font?: string; letterSpacing?: number }

/**
 * Letter widths as a share of the font size, measured on the fonts the 3D faceplate draws with
 * (capital letters and digits, small letters, spaces), and how much wider or narrower each font runs.
 */
const GLYPH = { upper: 0.7, lower: 0.53, space: 0.28 };
const FONT_WIDTH: Record<string, number> = { sans: 1, serif: 1.02, script: 1.22, stencil: 0.92 };
const MONO_WIDTH = 0.6;

function glyphWidth(ch: string, font: string): number {
  if (font === 'mono') return MONO_WIDTH;
  const w = ch === ' ' ? GLYPH.space : ch === ch.toLowerCase() && ch !== ch.toUpperCase() ? GLYPH.lower : /[.,:;'!|il]/.test(ch) ? GLYPH.space : GLYPH.upper;
  return w * (FONT_WIDTH[font] ?? 1);
}

/**
 * Estimated size of an engraving on the faceplate, mm, before rotation.
 * Same arithmetic as the 3D faceplate texture (three/textures.ts drawEngraving): `size` is the cap height,
 * the font size is size / 0.72, each letter is followed by the letter spacing (in em, stencil adds 0.12 em).
 * The 3D code measures real glyphs on a canvas; rules must run without one, so letter widths are averages.
 */
export function engravingSize(e: EngravingLike): { w: number; h: number } {
  const chars = [...(e.text ?? '').trim()];
  const size = Math.max(0, Number(e.size) || 0);
  if (chars.length === 0 || size === 0) return { w: 0, h: 0 };
  const font = e.font ?? 'sans';
  const em = size / 0.72;
  const spacing = (Number(e.letterSpacing) || 0) * em + (font === 'stencil' ? em * 0.12 : 0);
  const w = chars.reduce((sum, ch) => sum + glyphWidth(ch, font), 0) * em + Math.max(0, chars.length - 1) * spacing;
  return { w, h: font === 'script' ? size * 1.5 : size * 1.2 };
}

/** Axis-aligned box an engraving covers on the faceplate, mm, rotation included. */
export function engravingRect(e: EngravingLike): { x: number; y: number; w: number; h: number } {
  const s = engravingSize(e);
  const a = ((Number(e.rot) || 0) * Math.PI) / 180;
  const w = Math.abs(s.w * Math.cos(a)) + Math.abs(s.h * Math.sin(a));
  const h = Math.abs(s.w * Math.sin(a)) + Math.abs(s.h * Math.cos(a));
  return { x: e.x - w / 2, y: e.y - h / 2, w, h };
}

function channelsOf(hex: string): [number, number, number] | undefined {
  const m = /^#?([0-9a-f]{3}|[0-9a-f]{6})$/i.exec((hex ?? '').trim());
  if (!m) return undefined;
  const h = m[1].length === 3 ? [...m[1]].map((c) => c + c).join('') : m[1];
  return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16) / 255) as [number, number, number];
}

/** Relative luminance 0..1 of a css hex colour (0 for anything that is not a hex colour). */
export function luminanceOf(hex: string): number {
  const c = channelsOf(hex);
  if (!c) return 0;
  const lin = c.map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2];
}

/** Contrast ratio between two luminances, 1 (identical) to 21 (black on white). */
export function contrast(a: number, b: number): number {
  const hi = Math.max(a, b); const lo = Math.min(a, b);
  return (hi + 0.05) / (lo + 0.05);
}

/** Blend a hex colour toward black by `t` (0 keeps it, 1 is black) and return its luminance. */
export function darkenedLuminance(hex: string, t: number): number {
  const c = channelsOf(hex);
  if (!c) return 0;
  const lin = c.map((v) => v * (1 - t)).map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2];
}

/** The step of the app where an issue is fixed: engravings in Engrave, sockets and power in Connect, parts in Layout. */
export function stepOf(i: Issue): FixStep {
  if (i.ruleId.includes('engraving') || i.fix?.kind === 'updateEngraving') return 'engrave';
  if (i.fix) return i.fix.kind === 'setSystem' ? 'system' : 'layout';
  return i.category === 'system' ? 'system' : 'layout';
}

/** the step's name as the app shows it (the Build step holds All parts, Finish and Engraving as chapters) */
export const STEP_NAME: Record<FixStep, string> = { layout: 'Build', look: 'Build', engrave: 'Build', system: 'Connect' };
/**
 * Round 15 (S5, P3): where an item is fixed, as words that follow "in": a step and chapter that exist today
 * ("Build, All parts", "Build, Finish", "Build, Engraving", "the Connect step"). Never "the Layout step".
 */
export const FIX_PLACE: Record<FixStep, string> = { layout: 'Build, All parts', look: 'Build, Finish', engrave: 'Build, Engraving', system: 'the Connect step' };

/** every deck an issue is about (merged per-deck issues carry `decks`) */
export function decksOfIssue(i: Issue): number[] {
  const many = i.decks;
  return many ?? (i.deck === undefined ? [] : [i.deck]);
}
