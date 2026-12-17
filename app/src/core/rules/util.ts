/** Shared helpers for the rules. Everything here is pure. */
import type { BaseKind, Capability, Fix, Issue, ResolvedBuild, ResolvedModule, Rule, Severity } from '../types';

export type LabelledFix = Fix & { label: string };

export const ALL_BASES: BaseKind[] = ['controller', 'player', 'mixer'];

/** Minimum clear gap between two sections before we call it "almost touching", mm */
export const MIN_MODULE_GAP = 3;
/** Transport-case limits, mm */
export const MAX_WIDTH = 900;
export const MAX_DEPTH = 500;
/** Share of the faceplate that may stay empty before we suggest trimming it */
export const MAX_UNUSED_SHARE = 0.45;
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
export function addFix(r: ResolvedBuild, type: string, label: string, where: { deck?: number; channel?: number } = {}): LabelledFix | undefined {
  if (modulesOfType(r, type, where).length > 0) return undefined;
  const fix: LabelledFix = { kind: 'addModule', type, label };
  if (where.deck !== undefined) fix.deck = where.deck;
  if (where.channel !== undefined) fix.channel = where.channel;
  return fix;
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
