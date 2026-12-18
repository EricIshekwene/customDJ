/**
 * RULES ENGINE — decides whether a build makes sense as an instrument and explains problems in plain DJ language.
 *
 *   error   = the build cannot work (no play button, sections overlapping, no power for a motor)
 *   warning = it works, but a DJ will regret it (no tempo fader, no headphone cue)
 *   info    = unconventional but valid (play button at the back, no crossfader on a mixer)
 *
 * Two things hold at once (policy.ts):
 *   - a build started from our own bases and templates is held to the BEGINNER standard: every deck can be started,
 *     cued, beat-matched by hand and pre-listened, or it reads "Worth a look" with a fix;
 *   - a build started from a real unit (`build.inspiredBy`) is judged against what that unit is: anything a shipping
 *     product does (no tempo fader, no jog, no crossfader, one channel, a very wide body) is at most a suggestion.
 * Severity depends only on the problem and that standard. validate() never promotes or demotes an item (R4-2, N19b).
 * The deck rules follow the PARTS on every base (`deckDuties`): turntable and add-on have their own short lists
 * (tt.*, addon.*) and get the deck rules as soon as deck parts are added.
 *
 * For the UI there are only two words: errors and warnings are ISSUES, info is a SUGGESTION (`issue.level`).
 * A build whose only items are info has zero issues. Use `verdict.issueCount`, `verdict.suggestions` and `verdict.status`.
 * Round 13: an info item that is one of the build's limits (`issue.limit`) is counted as a LIMIT, never as a
 * suggestion: `verdict.limitCount` + `verdict.suggestions` = the info items, and the counts read "2 limits · 1 suggestion".
 *
 * Every rule is a small pure function with a stable id. Issue ids are `ruleId` or `ruleId:subject`.
 * The rulebook in knowledge/05-validity-rules.md documents each one — keep the two in step.
 */
import type { Build, ChecklistItem, Issue, ResolvedBuild, Rule, Severity, Verdict, VerdictIssue, VerdictTone } from '../types';
import { buildChecklist, checklistProgress, checklistScore, rowsOf } from './checklist';
import type { RichChecklistItem } from './checklist';
import { completenessRules } from './completeness';
import { ergonomicsRules } from './ergonomics';
import { fitRules } from './fit';
import { systemRules } from './system';
import { strictness } from './policy';
import type { Strictness } from './policy';
import { FIX_PLACE, clampTitle, decksOfIssue, isEmpty, levelOf, listNums, stepOf } from './util';
import type { LabelledFix, RichIssue } from './util';
import { isFreshResolve } from '../resolve';

export const RULES: Rule[] = [...completenessRules, ...systemRules, ...fitRules, ...ergonomicsRules];

const ORDER: Record<Severity, number> = { error: 0, warning: 1, info: 2 };


/**
 * Decides whether an offered fix would really be applied. The store registers one (its applyFixChecked), so the
 * rules never offer a one-tap fix that would be refused because it leaves the build worse.
 */
export type FixVetter = (build: Build, fix: LabelledFix) => boolean;
let vetter: FixVetter | null = null;
let vetting = false;
export function setFixVetter(fn: FixVetter | null): void { vetter = fn; }

type WithFixes = Issue;

const lowerFirst = (s: string): string => (/^[A-Z][a-z ]/.test(s) ? s.charAt(0).toLowerCase() + s.slice(1) : s);

/**
 * Never show the same issue twice. Issues from one rule with the same headline (one per deck or per part) are
 * merged into one: the decks are named in the headline, every part stays selectable and every fix is kept.
 */
function mergeRepeats(found: Issue[]): Issue[] {
  const groups = new Map<string, WithFixes[]>();
  for (const i of found) {
    // parts that do not fit are separate physical problems: each keeps its own row (their headlines name the part
    // and its deck), so the error count stays exact for the "a fix must not make things worse" check in the store
    const own = i.category === 'fit' && i.severity === 'error';
    const key = own ? i.id : `${i.ruleId}|${i.severity}|${i.title}`;
    groups.set(key, [...(groups.get(key) ?? []), i]);
  }
  const out: Issue[] = [];
  for (const group of groups.values()) {
    if (group.length === 1) { out.push(group[0]); continue; }
    const first = group[0];
    const decks = [...new Set(group.flatMap((i) => decksOfIssue(i)))].sort((a, b) => a - b);
    const channels = [...new Set(group.flatMap((i) => (i.channel === undefined ? [] : [i.channel])))].sort((a, b) => a - b);
    const who = decks.length > 1 ? `Decks ${listNums(decks)}` : channels.length > 1 ? `Channels ${listNums(channels)}` : '';
    const moduleIds = [...new Set(group.flatMap((i) => i.moduleIds ?? []))];
    const fixes = group.flatMap((i) => {
      const own = i.fixes ?? (i.fix ? [i.fix] : []);
      const where = i.deck !== undefined && decks.length > 1 ? ` on deck ${i.deck}` : i.channel !== undefined && channels.length > 1 ? ` on channel ${i.channel}` : '';
      return own.map((f) => (where && !f.label.includes(where.trim()) ? { ...f, label: `${f.label}${where}` } : f));
    });
    const merged: WithFixes = { ...first, title: who ? clampTitle(`${who}: ${lowerFirst(first.title)}`) : `${first.title} (${group.length} times)`.length <= 60 ? `${first.title} (${group.length} times)` : first.title };
    if (moduleIds.length) merged.moduleIds = moduleIds;
    if (decks.length > 1) delete merged.deck;
    if (channels.length > 1) delete merged.channel;
    if (fixes.length) { merged.fix = fixes[0]; merged.fixes = fixes; } else { delete merged.fix; delete merged.fixes; }
    out.push(merged);
  }
  return out;
}

/** Run every rule that applies to this base. A rule that throws is skipped rather than breaking the UI. */
export function runRules(r: ResolvedBuild, rules: Rule[] = RULES): Issue[] {
  const out: Issue[] = [];
  const seen = new Set<string>();
  for (const rule of rules) {
    if (!rule.bases.includes(r.build.base)) continue;
    let found: Issue[] = [];
    try { found = mergeRepeats(rule.check(r)); } catch { found = []; }
    for (const i of found) {
      if (seen.has(i.id)) continue;
      seen.add(i.id);
      out.push(i);
    }
  }
  // stable sort: errors, then warnings, then info; rule order inside each class
  return out.map((i, idx) => ({ i, idx })).sort((a, b) => ORDER[a.i.severity] - ORDER[b.i.severity] || a.idx - b.idx).map((x) => x.i);
}

/** stable: errors, then warnings, then suggestions, keeping the order inside each class */
function sortBySeverity<T extends Issue>(list: T[]): T[] {
  return list.map((i, idx) => ({ i, idx })).sort((a, b) => ORDER[a.i.severity] - ORDER[b.i.severity] || a.idx - b.idx).map((x) => x.i);
}

const enrich = (i: Issue): RichIssue => ({ ...i, level: levelOf(i.severity), step: stepOf(i) });
const plural = (n: number, word: string): string => `${n} ${word}${n === 1 ? '' : 's'}`;

/** Take every fix the vetter refuses off the issues and checklist rows (the next fix in line becomes `fix`). */
function vetFixes(build: Build, issues: VerdictIssue[], checklist: ChecklistItem[], memo = new Map<string, boolean>()): void {
  if (!vetter || vetting) return;
  vetting = true;
  try {
    const ok = (f: LabelledFix): boolean => {
      const { label: _label, ...plain } = f;
      const key = JSON.stringify(plain);
      let v = memo.get(key);
      if (v === undefined) { try { v = vetter!(build, f); } catch { v = true; } memo.set(key, v); }
      return v;
    };
    issues.forEach((i, idx) => {
      const offered = i.fixes ?? (i.fix ? [i.fix] : []);
      if (offered.length === 0) return;
      const kept = offered.filter(ok);
      if (kept.length === offered.length) return;
      const next = { ...i };
      if (kept.length) { next.fix = kept[0]; if (i.fixes) next.fixes = kept; } else { delete next.fix; delete next.fixes; }
      issues[idx] = next;
    });
    checklist.forEach((c, idx) => {
      if (!c.fix || ok(c.fix)) return;
      const next = { ...c };
      delete next.fix;
      checklist[idx] = next;
    });
  } finally { vetting = false; }
}

/** How the whole verdict should feel. One source for the colour of the pill, the ring and the banner. */
export type { VerdictTone } from '../types';

/** The verdict with everything the UI needs to word it: the Verdict of core/types plus the honest wording of round 7. */
export interface RichVerdict extends Verdict {
  /** the standard the build was held to (policy.ts). Everything else (tone, headline, summary, limits, optional, row states) is on Verdict in core/types since round 8. */
  strictness: Strictness;
  /**
   * round 13: info items that are limits (`issue.limit` set). They are listed under "Limits" and counted here, not in
   * `suggestions`, so the headline, the counts and the list agree: errors + warnings + limitCount + suggestions = issues.
   */
  limitCount: number;
}

/** Every headline the UI can see. */
export const HEADLINES = {
  empty: 'Nothing here yet',
  blocked: 'Not playable yet',
  notMixing: 'Not ready to mix yet',
  check: 'Playable, with things to check',
  limits: 'Playable, with limits',
  ok: 'Playable as is',
} as const;

/** rules that mean a deck cannot be beat-matched by hand or cued, whatever their severity on this build */
const LIMIT_RULES: Record<string, (who: string, i: Issue) => string> = {
  'deck.tempo': (who) => `${who} cannot be beat-matched by hand (no tempo fader)`,
  'deck.nudge': (who, i) => (rowsOf(i).includes('tempo') ? `${who} cannot be beat-matched by hand (a jog wheel or a tempo fader is missing)` : `${who} cannot be nudged into time (no jog or pitch bend)`),
  'deck.cue': (who) => `${who} cannot be cued (no cue button)`,
  'deck.play': (who) => `${who} cannot be started from this unit`,
  'mix.headphone-cue': () => 'You cannot pre-listen to the next track in headphones',
  'mix.blend': () => 'There is no way to blend between the decks on this unit',
  'mix.master-level': () => 'There is no master volume control',
  'mix.headphone-level': () => 'There is no headphone volume control',
};
/** "Worth a look" items from these rules mean the unit cannot be used for mixing yet */
const MIXING_RULES = new Set(['mix.blend', 'mix.headphone-cue', 'mix.master-level', 'mix.headphone-level', 'controller.needs-deck', 'build.sparse']);

function limitsOf(issues: Issue[]): string[] {
  const out: string[] = [];
  for (const i of issues) {
    const text = limitText(i);
    if (text && !out.includes(text)) out.push(text);
  }
  return out;
}
const limitText = (i: Issue): string | undefined => {
  const say = LIMIT_RULES[i.ruleId];
  if (!say) return undefined;
  const decks = decksOfIssue(i);
  return say(decks.length === 0 ? 'A deck' : decks.length === 1 ? `Deck ${decks[0]}` : `Decks ${listNums(decks)}`, i);
};

/**
 * Round 12 (R10-7): "Playable, with limits" over a list of nothing but suggestions read as a contradiction (9 real
 * units, e.g. "Channels 1 to 4 have no trim"). Every suggestion behind a limit now says so (`Issue.limit`), and a
 * checklist row left optional adds its suggestions' titles to `limits`, so the limits are always named.
 */
function markLimits<T extends Issue>(issues: T[], checklist: ChecklistItem[], limits: string[]): { issues: T[]; limits: string[] } {
  const extra = new Map<string, string>();
  for (const row of checklist) for (const id of row.because ?? []) {
    const i = issues.find((x) => x.id === id);
    if (i && !limitText(i)) extra.set(id, i.title);
  }
  const all = [...limits];
  const out = issues.map((i) => {
    if (i.severity !== 'info') return i;
    const text = limitText(i) ?? extra.get(i.id);
    if (!text) return i;
    if (!all.includes(text)) all.push(text);
    return { ...i, limit: text };
  });
  return { issues: out, limits: all };
}

/** "2 limits" / "1 limit" ('' for none): the count of info items that are limits (round 13) */
const limitWords = (n: number | undefined): string => ((n ?? 0) > 0 ? plural(n ?? 0, 'limit') : '');

/** The pill's words, split: `main` is set as the status, `extra` quieter beside it. `text` = `status` of the verdict. */
export interface StatusLine { text: string; main: string; extra: string }

/**
 * One status line for the pill, the sheet and every other place, from the same counts as the headline (R7-5, B10):
 *  - empty build: "Nothing here yet" (+ ", N to fix")
 *  - errors: "N to fix" (+ ", M worth a look")
 *  - warnings only: "N worth a look"
 *  - nothing loud but a required row missing (cannot happen, see the property test): "N essentials to add"
 *  - tone 'limits' (no errors or warnings, but the build cannot do something, or an optional row is not fitted):
 *    "With limits" (+ ", N suggestions"); the headline then says "Playable, with limits". Round 13: items that are
 *    limits are not suggestions, so "With limits" over three limits and no other info item has no count after it
 *  - tone 'ok': "Complete" (+ ", N suggestions"); the headline says "Playable as is"
 * Never the word "issue": an error is "to fix", a warning "worth a look", an info item a "suggestion", the same words
 * as `summary` and the sheet's three groups.
 */
export function statusLine(v: Pick<Verdict, 'errors' | 'warnings' | 'suggestions' | 'tone'> & { empty?: boolean; missing?: number }): StatusLine {
  const loud = [v.errors > 0 ? `${v.errors} to fix` : '', v.warnings > 0 ? `${v.warnings} worth a look` : ''].filter(Boolean);
  const sugg = v.suggestions > 0 ? plural(v.suggestions, 'suggestion') : '';
  let main: string; let extra: string;
  if (v.empty) { main = 'Nothing here yet'; extra = loud.join(', '); }
  else if (loud.length > 0) { main = loud[0]; extra = loud.slice(1).join(', '); }
  else if ((v.missing ?? 0) > 0) { main = `${plural(v.missing ?? 0, 'essential')} to add`; extra = ''; }
  else { main = v.tone === 'limits' ? 'With limits' : 'Complete'; extra = sugg; }
  return { text: extra ? `${main}, ${extra}` : main, main, extra };
}

/** What `checkWords` gives: the same words for the pill, the build-check sheet and the Review step. */
export interface CheckWords {
  /** "Playable, with limits" (the verdict's headline) */
  headline: string;
  /** "1 worth a look · 2 limits · 1 suggestion" (what the line says after the headline; '' when nothing) */
  counts: string;
  /** headline and counts in one line: "Playable, with limits · 1 worth a look · 4 suggestions" (the verdict's summary) */
  line: string;
  /** the short status: "Complete, 4 suggestions", "2 to fix, 1 worth a look", "With limits" (the verdict's status) */
  status: string;
}

/**
 * R5 round 9: ONE source of the build-check words for the pill, the sheet and Review, read from the verdict so they can
 * never disagree. Never the word "issue": errors are "to fix", warnings "worth a look", info items "suggestions".
 */
export function checkWords(v: Pick<Verdict, 'errors' | 'warnings' | 'suggestions' | 'tone'> & Partial<Pick<Verdict, 'headline' | 'summary' | 'status'>> & { buildable?: boolean; issueCount?: number; limitCount?: number }): CheckWords {
  const counts = [
    v.errors > 0 ? `${v.errors} to fix` : '',
    v.warnings > 0 ? `${v.warnings} worth a look` : '',
    limitWords(v.limitCount),
    v.suggestions > 0 ? plural(v.suggestions, 'suggestion') : '',
  ].filter(Boolean);
  const fallback = v.errors > 0 ? HEADLINES.blocked : v.errors + v.warnings > 0 ? HEADLINES.check : v.tone === 'limits' ? HEADLINES.limits : HEADLINES.ok;
  const headline = typeof v.headline === 'string' && v.headline.trim() ? v.headline.trim() : fallback;
  const line = typeof v.summary === 'string' && v.summary.trim() ? v.summary.trim() : [headline, ...counts].join(' · ');
  const rest = line.startsWith(headline) ? line.slice(headline.length).replace(/^\s*·\s*/, '') : counts.join(' · ');
  const status = typeof v.status === 'string' && v.status.trim() ? v.status.trim() : statusLine(v).text;
  return { headline, counts: rest, line, status };
}

/**
 * `status` is the wording the pill shows verbatim, from `statusLine` (see there for every case).
 *
 * Severity is what the rule said (policy.ts): nothing here promotes or demotes an item. A warning whose one-tap fixes
 * were all refused stays a warning, and its text gains the step to do by hand (review R4-2).
 * `opts.vet = false` skips the check of the offered fixes (used while a fix is being tried out); the counts, the
 * status and the checklist states are the same either way.
 */
export function validate(r: ResolvedBuild, opts: { vet?: boolean } = {}): RichVerdict {
  // round 15 (C1-9): the quick verdict (no fix vetting, which depends on the store) is computed once per resolved build
  if (opts.vet === false && isFreshResolve(r)) {
    const hit = QUICK.get(r);
    if (hit) return hit;
    const v = validateFresh(r, opts);
    QUICK.set(r, v);
    return v;
  }
  return validateFresh(r, opts);
}
const QUICK = new WeakMap<ResolvedBuild, RichVerdict>();

function validateFresh(r: ResolvedBuild, opts: { vet?: boolean }): RichVerdict {
  const found = runRules(r);
  // an empty build gets one friendly nudge and no other noise
  const shown = (isEmpty(r) ? found.filter((i) => i.ruleId === 'build.empty') : found).map(enrich);
  // fixes that would be refused are taken off, so every button that is shown really works
  const vetted = new Map<string, boolean>(); // one fix is tried once, for the issue list and the checklist together
  const offered = new Map<string, string>(shown.flatMap((i) => (i.fix ? [[i.id, i.fix.label] as [string, string]] : [])));
  if (opts.vet !== false) vetFixes(r.build, shown, [], vetted);
  let issues = sortBySeverity(shown.map((i) => {
    const label = offered.get(i.id);
    if (i.severity === 'info' || i.fix || label === undefined) return i;
    // the fix would not fit here: the problem is as serious as before, so say how to do it by hand
    return { ...i, detail: `${i.detail} The one-tap fix does not fit this layout, so do it by hand in ${FIX_PLACE[i.step]}: ${lowerFirst(label)}.` };
  }));
  // ONE source of truth for the counts: the severities of the listed items (finding B10)
  const errors = issues.filter((i) => i.severity === 'error').length;
  const warnings = issues.filter((i) => i.severity === 'warning').length;
  const issueCount = errors + warnings;
  const checklist = buildChecklist(r, issues);
  if (opts.vet !== false) vetFixes(r.build, [], checklist, vetted);
  const { done, total } = checklistProgress(checklist);
  const missing = checklist.filter((c) => c.state === 'missing').length;
  const optional = checklist.filter((c) => c.state === 'optional').length;
  const empty = isEmpty(r);
  const marked = empty ? { issues, limits: [] } : markLimits(issues, checklist, limitsOf(issues));
  issues = marked.issues;
  const limits = marked.limits;
  // round 13: an info item behind a limit is counted as a limit, the rest of the info items as suggestions
  const limitCount = issues.filter((i) => i.severity === 'info' && i.limit).length;
  const suggestions = issues.length - errors - warnings - limitCount;
  const tone: VerdictTone = empty || errors > 0 || (issueCount === 0 && missing > 0) ? 'bad' : warnings > 0 ? 'warn' : limits.length > 0 || optional > 0 ? 'limits' : 'ok';
  const status = statusLine({ errors, warnings, suggestions, tone, empty, missing }).text;
  // "not ready to mix" is only said of gear that mixes: a controller or a mixer
  const mixes = r.build.base === 'controller' || r.build.base === 'mixer';
  const headline = empty ? HEADLINES.empty
    : errors > 0 || missing > 0 && issueCount === 0 ? HEADLINES.blocked
      : warnings > 0 ? (mixes && issues.some((i) => i.severity === 'warning' && MIXING_RULES.has(i.ruleId)) ? HEADLINES.notMixing : limits.length > 0 ? HEADLINES.limits : HEADLINES.check)
        : tone === 'limits' ? HEADLINES.limits : HEADLINES.ok;
  const summary = [
    headline,
    errors > 0 ? `${errors} to fix` : '',
    warnings > 0 ? `${warnings} worth a look` : '',
    limitWords(limitCount),
    suggestions > 0 ? plural(suggestions, 'suggestion') : '',
  ].filter(Boolean).join(' · ');
  return {
    issues, errors, warnings, buildable: errors === 0, score: checklistScore(checklist), checklist, issueCount, suggestions, done, total, status,
    tone, headline, summary, limits, optional, strictness: strictness(r.build), limitCount,
  };
}

export { strictness, deckDuties, severityFor } from './policy';
export type { Strictness, DeckDuties } from './policy';
export { OPTIONAL_NOTE, checklistRules } from './checklist';
export type { ChecklistState } from './checklist';
export { controlsCollide, CONTROL_CLEARANCE, fullyInside, spacingWords } from './fit';
export { moveToDeckFixes } from './completeness';
export { FIX_PLACE } from './util';
export { buildChecklist, checklistProgress, checklistScore } from './checklist';
export type { RichChecklistItem } from './checklist';
export { engravingRect, engravingSize, levelOf } from './util';
export type { FixStep, IssueLevel, LabelledFix, RichIssue } from './util';
