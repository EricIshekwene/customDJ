import type { RichChecklistItem, RichIssue, RichVerdict } from '../core/rules';
import { useBuilder, useVerdict } from '../core/store';
import type { StepId } from '../core/store';
import type { Fix } from '../core/types';

export type { RichChecklistItem, RichIssue, RichVerdict };
export type LabelledFix = Fix & { label: string };

/**
 * The build check as the core words it: `status`, `done`, `total`, `issueCount`, `suggestions`, and issues that
 * carry `step`, `fixes` and `engravingId`. The UI shows these as they come and never counts on its own.
 */
export function useCheck(): RichVerdict {
  return useVerdict() as RichVerdict;
}

/** Every one-tap action on offer for an issue or a checklist row, best first. */
export function fixesOf(item: { fix?: LabelledFix; fixes?: LabelledFix[] }): LabelledFix[] {
  if (Array.isArray(item.fixes) && item.fixes.length > 0) return item.fixes;
  return item.fix ? [item.fix] : [];
}

const STEPS: Record<string, StepId> = { layout: 'layout', look: 'look', engrave: 'engrave', system: 'system' };

/** Goes to the step where an issue is fixed and puts its subject in front of the user: the part or the engraving. */
export function openIssue(issue: RichIssue): void {
  const a = useBuilder.getState();
  const engravingId = issue.engravingId && a.build.engravings.some((e) => e.id === issue.engravingId) ? issue.engravingId : null;
  const step = STEPS[issue.step] ?? (engravingId ? 'engrave' : 'layout');
  const part = issue.moduleIds?.find((id) => a.build.modules.some((m) => m.id === id));
  a.setHighlight([]);
  a.setStep(step);
  if (engravingId) a.selectEngraving(engravingId);
  // a selected part only shows on the Layout step; the other steps let go of it
  else if (part && step === 'layout') a.focusModule(part);
}
