/**
 * RULES ENGINE — decides whether a build makes sense as an instrument and explains problems in plain DJ language.
 *
 *   error   = the build cannot work (no play button, sections overlapping, no power for a motor)
 *   warning = it works, but a DJ will regret it (no tempo fader, no headphone cue)
 *   info    = unconventional but valid (play button at the back, no crossfader on a mixer)
 *
 * Every rule is a small pure function with a stable id. Issue ids are `ruleId` or `ruleId:subject`.
 * The rulebook in knowledge/05-validity-rules.md documents each one — keep the two in step.
 */
import type { ChecklistItem, Issue, ResolvedBuild, Rule, Severity, Verdict } from '../types';
import { buildChecklist, checklistScore } from './checklist';
import { completenessRules } from './completeness';
import { ergonomicsRules } from './ergonomics';
import { fitRules } from './fit';
import { systemRules } from './system';
import { isEmpty } from './util';

export const RULES: Rule[] = [...completenessRules, ...systemRules, ...fitRules, ...ergonomicsRules];

const ORDER: Record<Severity, number> = { error: 0, warning: 1, info: 2 };

/** Run every rule that applies to this base. A rule that throws is skipped rather than breaking the UI. */
export function runRules(r: ResolvedBuild, rules: Rule[] = RULES): Issue[] {
  const out: Issue[] = [];
  const seen = new Set<string>();
  for (const rule of rules) {
    if (!rule.bases.includes(r.build.base)) continue;
    let found: Issue[] = [];
    try { found = rule.check(r); } catch { found = []; }
    for (const i of found) {
      if (seen.has(i.id)) continue;
      seen.add(i.id);
      out.push(i);
    }
  }
  // stable sort: errors, then warnings, then info; rule order inside each class
  return out.map((i, idx) => ({ i, idx })).sort((a, b) => ORDER[a.i.severity] - ORDER[b.i.severity] || a.idx - b.idx).map((x) => x.i);
}

export function validate(r: ResolvedBuild): Verdict {
  const all = runRules(r);
  // an empty build gets one friendly nudge and no other noise
  const issues = isEmpty(r) ? all.filter((i) => i.ruleId === 'build.empty') : all;
  const errors = issues.filter((i) => i.severity === 'error').length;
  const warnings = issues.filter((i) => i.severity === 'warning').length;
  // nothing above an info note means the build is complete: info never holds a checklist item open or lowers the score
  const clean = !isEmpty(r) && errors === 0 && warnings === 0;
  const checklist = clean
    ? buildChecklist(r, all).map((c): ChecklistItem => ({ id: c.id, label: c.label, done: true, hint: c.hint, level: c.level }))
    : buildChecklist(r, all);
  return { issues, errors, warnings, buildable: errors === 0, score: checklistScore(checklist), checklist };
}

export { buildChecklist, checklistScore } from './checklist';
