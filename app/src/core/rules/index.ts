/**
 * RULES ENGINE — decides whether a build makes sense as an instrument and explains problems in plain DJ language.
 *
 *   error   = the build cannot work (no play button, sections overlapping, no power for a motor)
 *   warning = it works, but a DJ will regret it (no tempo fader, no headphone cue)
 *   info    = unconventional but valid (play button at the back, no crossfader on a mixer)
 *
 * Round 5: real gear must pass. A faithful copy of a shipping unit gets zero errors, so anything a shipping product
 * does (no tempo fader, no jog, no crossfader, rotary volume, one channel, a very wide body) is at most a suggestion.
 * A warning is an issue TO FIX: validate() turns any warning that has no one-tap fix into a suggestion (finding B10).
 * Bases: controller, player and mixer run the deck / mixer / standalone rules (GEAR_BASES); turntable and addon have
 * their own short lists (tt.*, addon.*) plus the fit, power and engraving rules that apply to every base.
 *
 * For the UI there are only two words: errors and warnings are ISSUES, info is a SUGGESTION (`issue.level`).
 * A build whose only items are info has zero issues. Use `verdict.issueCount`, `verdict.suggestions` and `verdict.status`.
 *
 * Every rule is a small pure function with a stable id. Issue ids are `ruleId` or `ruleId:subject`.
 * The rulebook in knowledge/05-validity-rules.md documents each one — keep the two in step.
 */
import type { Build, ChecklistItem, Issue, ResolvedBuild, Rule, Severity, Verdict, VerdictIssue } from '../types';
import { buildChecklist, checklistProgress, checklistScore } from './checklist';
import type { RichChecklistItem } from './checklist';
import { completenessRules } from './completeness';
import { ergonomicsRules } from './ergonomics';
import { fitRules } from './fit';
import { systemRules } from './system';
import { clampTitle, decksOfIssue, isEmpty, levelOf, listNums, stepOf } from './util';
import type { LabelledFix, RichIssue } from './util';

export const RULES: Rule[] = [...completenessRules, ...systemRules, ...fitRules, ...ergonomicsRules];

const ORDER: Record<Severity, number> = { error: 0, warning: 1, info: 2 };

/** The verdict with everything the UI needs to word it. Now simply the Verdict of core/types (kept as an alias for old imports). */
export type RichVerdict = Verdict;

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

/**
 * `status` is the wording the UI shows verbatim: "Nothing here yet, 1 issue" for an empty build, "N issue(s)" when
 * there are errors or warnings, otherwise "Complete" (with ", N suggestion(s)" when only info notes are left).
 * It always has the word "issue" when errors + warnings > 0, and "Complete" (never "issue") when there are none.
 * `opts.vet = false` skips the check of the offered fixes (used while a fix is being tried out).
 */
export function validate(r: ResolvedBuild, opts: { vet?: boolean } = {}): RichVerdict {
  const found = runRules(r);
  // an empty build gets one friendly nudge and no other noise
  const shown = (isEmpty(r) ? found.filter((i) => i.ruleId === 'build.empty') : found).map(enrich);
  // fixes that would be refused are taken off first, so "has a fix" below means a fix that really works
  const vetted = new Map<string, boolean>(); // one fix is tried once, for the issue list and the checklist together
  if (opts.vet !== false) vetFixes(r.build, shown, [], vetted);
  // A warning is an issue TO FIX, so it must come with a fix. A "worth a look" note with no one-tap fix is a
  // suggestion: it never counts as an issue and never turns the status orange (user-test finding B10).
  const demoted = new Set<string>();
  const issues = sortBySeverity(shown.map((i) => {
    if (i.severity !== 'warning' || i.fix || (i.fixes?.length ?? 0) > 0) return i;
    demoted.add(i.id);
    return { ...i, severity: 'info' as const, level: 'suggestion' as const };
  }));
  const all = demoted.size === 0 ? found : found.map((i) => (demoted.has(i.id) ? { ...i, severity: 'info' as const } : i));
  const errors = issues.filter((i) => i.severity === 'error').length;
  const warnings = issues.filter((i) => i.severity === 'warning').length;
  const suggestions = issues.length - errors - warnings;
  // nothing above an info note means the build is complete: info never holds a checklist item open or lowers the score
  const clean = !isEmpty(r) && errors === 0 && warnings === 0;
  const checklist = clean
    ? buildChecklist(r, all).map((c): RichChecklistItem => ({ id: c.id, label: c.label, done: true, hint: c.hint, level: c.level, step: c.step }))
    : buildChecklist(r, all);
  if (opts.vet !== false) vetFixes(r.build, [], checklist, vetted);
  const { done, total } = checklistProgress(checklist);
  const issueCount = errors + warnings;
  const status = isEmpty(r) ? (issueCount > 0 ? `Nothing here yet, ${plural(issueCount, 'issue')}` : 'Nothing here yet')
    : issueCount > 0 ? plural(issueCount, 'issue')
      : suggestions > 0 ? `Complete, ${plural(suggestions, 'suggestion')}` : 'Complete';
  return { issues, errors, warnings, buildable: errors === 0, score: checklistScore(checklist), checklist, issueCount, suggestions, done, total, status };
}

export { buildChecklist, checklistProgress, checklistScore } from './checklist';
export type { RichChecklistItem } from './checklist';
export { engravingRect, engravingSize, levelOf } from './util';
export type { FixStep, IssueLevel, LabelledFix, RichIssue } from './util';
