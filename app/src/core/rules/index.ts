/**
 * RULES ENGINE — decides whether a build makes sense as an instrument and explains problems in plain DJ language.
 *
 *   error   = the build cannot work (no play button, sections overlapping, no power for a motor)
 *   warning = it works, but a DJ will regret it (no tempo fader, no headphone cue)
 *   info    = unconventional but valid (play button at the back, no crossfader on a mixer)
 *
 * For the UI there are only two words: errors and warnings are ISSUES, info is a SUGGESTION (`issue.level`).
 * A build whose only items are info has zero issues. Use `verdict.issueCount`, `verdict.suggestions` and `verdict.status`.
 *
 * Every rule is a small pure function with a stable id. Issue ids are `ruleId` or `ruleId:subject`.
 * The rulebook in knowledge/05-validity-rules.md documents each one — keep the two in step.
 */
import type { Issue, ResolvedBuild, Rule, Severity, Verdict } from '../types';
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

/** The verdict with everything the UI needs to word it. A superset of Verdict: every old field is still there. */
export interface RichVerdict extends Verdict {
  issues: RichIssue[];
  checklist: RichChecklistItem[];
  /** errors + warnings: things that need attention. Word these as "issues". */
  issueCount: number;
  /** info items: the build is fine without them. Word these as "suggestions". */
  suggestions: number;
  /** checklist rows done and in total. `score` is exactly done / total, so show "8 of 9" wherever a number is needed. */
  done: number;
  total: number;
  /** ready-made one-liner for the pill: "2 issues", "Complete, 1 suggestion", "Complete" */
  status: string;
}

type WithFixes = Issue & { fixes?: LabelledFix[] };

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

const enrich = (i: Issue): RichIssue => ({ ...i, level: levelOf(i.severity), step: stepOf(i) });
const plural = (n: number, word: string): string => `${n} ${word}${n === 1 ? '' : 's'}`;

export function validate(r: ResolvedBuild): RichVerdict {
  const all = runRules(r);
  // an empty build gets one friendly nudge and no other noise
  const issues = (isEmpty(r) ? all.filter((i) => i.ruleId === 'build.empty') : all).map(enrich);
  const errors = issues.filter((i) => i.severity === 'error').length;
  const warnings = issues.filter((i) => i.severity === 'warning').length;
  const suggestions = issues.length - errors - warnings;
  // nothing above an info note means the build is complete: info never holds a checklist item open or lowers the score
  const clean = !isEmpty(r) && errors === 0 && warnings === 0;
  const checklist = clean
    ? buildChecklist(r, all).map((c): RichChecklistItem => ({ id: c.id, label: c.label, done: true, hint: c.hint, level: c.level, step: c.step }))
    : buildChecklist(r, all);
  const { done, total } = checklistProgress(checklist);
  const issueCount = errors + warnings;
  const status = isEmpty(r) ? 'Nothing here yet'
    : issueCount > 0 ? plural(issueCount, 'issue')
      : suggestions > 0 ? `Complete, ${plural(suggestions, 'suggestion')}` : 'Complete';
  return { issues, errors, warnings, buildable: errors === 0, score: checklistScore(checklist), checklist, issueCount, suggestions, done, total, status };
}

export { buildChecklist, checklistProgress, checklistScore } from './checklist';
export type { RichChecklistItem } from './checklist';
export { engravingRect, engravingSize, levelOf } from './util';
export type { FixStep, IssueLevel, RichIssue } from './util';
