import type { ResolvedBuild, Verdict } from '../types';
// STUB — replaced by the rules-engine task.
export function validate(_r: ResolvedBuild): Verdict {
  return { issues: [], errors: 0, warnings: 0, buildable: true, score: 100, checklist: [] };
}
