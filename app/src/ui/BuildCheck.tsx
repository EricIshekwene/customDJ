import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import { checkWords } from '../core/rules';
import { usePlay } from '../play/store';
import { fixesOf, openIssue, useCheck } from './check';
import type { RichIssue, RichVerdict } from './check';
import { IconAlert, IconCheck, IconClose, IconError, IconInfo, IconPlus } from './icons';
import { setYourWayWords } from './links';
import { applyFixWithToast } from './Toast';
import { useUi } from './uiState';

/** ok = green, limits = neutral (works, but something is left out: no praise), warn = orange, bad = red */
type Tone = 'ok' | 'limits' | 'warn' | 'bad';

/** The verdict's newer, optional fields. Everything shown comes from the verdict: nothing is counted or judged here. */
type Extra = { tone?: unknown; headline?: unknown; summary?: unknown; limits?: unknown };
/** The colour of the check: the verdict's own `tone` when it has one, else its error and warning counts. */
export const toneOf = (v: RichVerdict): Tone => {
  const t = (v as Extra).tone;
  if (typeof t === 'string') {
    if (/^(bad|error|danger|red|incomplete|broken)/i.test(t)) return 'bad';
    if (/^(limit|partial|neutral)/i.test(t)) return 'limits';
    if (/^(warn|caution|amber)/i.test(t)) return 'warn';
    if (/^(ok|good|success|green|complete|fine)/i.test(t)) return 'ok';
  }
  return v.errors > 0 ? 'bad' : v.warnings > 0 ? 'warn' : 'ok';
};
/** True only when the verdict's own status says the build is complete. */
export const saysComplete = (v: RichVerdict): boolean => typeof v.status === 'string' && /^\s*complete\b/i.test(v.status);

/** The three states of an essentials row. */
export type RowState = 'done' | 'missing' | 'optional';
/** Reads `row.state` when the rules send it ("done", "missing", "optional, not fitted"), else today's `done` flag. */
export function rowStateOf(item: { done?: unknown; state?: unknown }): RowState {
  const st = typeof item.state === 'string' ? item.state.toLowerCase() : '';
  if (/optional|not[-_ ]?fitted|skipped|n\/a/.test(st)) return 'optional';
  if (/^(done|ok|fitted|complete|present|yes)/.test(st)) return 'done';
  if (st) return 'missing';
  return item.done === true ? 'done' : 'missing';
}

const plural = (n: number, word: string): string => `${n} ${word}${n === 1 ? '' : 's'}`;

function Ring({ score, tone }: { score: number; tone: Tone }) {
  const r = 7;
  const c = 2 * Math.PI * r;
  return (
    <svg className="ring" data-tone={tone} width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">
      <circle cx="10" cy="10" r={r} className="ring-track" />
      <motion.circle
        cx="10" cy="10" r={r} className="ring-value" strokeDasharray={c} transform="rotate(-90 10 10)"
        initial={false} animate={{ strokeDashoffset: c * (1 - Math.min(100, Math.max(0, score)) / 100) }}
        transition={{ duration: 0.26, ease: [0.25, 0.1, 0.25, 1] }}
      />
    </svg>
  );
}

/**
 * The words of the build check, ONE source for the pill, the sheet and the Review step (user test B10 / R7-5, round 9):
 * core/rules `checkWords` reads the verdict's own `headline` and `summary` ("Playable, with limits · 1 worth a look ·
 * 4 suggestions"). The pill shows the headline and, quieter, the counts after it; the sheet and Review show the whole
 * line. Nothing is counted or reworded here, and the word "issue" never appears.
 */
export { checkWords };

export function BuildCheckPill() {
  const verdict = useCheck();
  const openIssues = useUi((s) => s.openIssues);
  const tone = toneOf(verdict);
  const { done, total } = verdict;
  const { headline, counts: checkCounts } = checkWords(verdict);
  // UI14: overrides in Advanced mode ("1 set your way"), after the check's own counts; Simple mode never shows them
  const yourWay = useBuilder((s) => setYourWayWords(s.build, s.mode));
  const counts = [checkCounts, yourWay].filter(Boolean).join(' · ');
  return (
    <button type="button" className="check-pill" data-tone={tone} onClick={openIssues} title={counts ? `${headline} · ${counts}` : headline} aria-label={`Build check: ${headline}${counts ? `, ${counts.replace(/ · /g, ', ')}` : ''}${total ? `, ${done} of ${total} essentials in place` : ''}. Open details`}>
      <Ring score={total ? (done / total) * 100 : 100} tone={tone} />
      {/* round 12 (R10-6): the words always read in full. With counts the pill has two lines, the headline over the
          counts, and a long count line breaks between its counts ("1 worth a look ·" / "2 suggestions"), never inside one */}
      <span className="check-words">
        <span className="check-headline">{headline}</span>
        {counts && (
          <span className="check-notes num">
            {counts.split(' · ').map((c, i, all) => <span key={c} className={c === yourWay ? 'check-count check-count-yourway' : 'check-count'}>{c}{i < all.length - 1 ? ' ·' : ''}</span>)}
          </span>
        )}
      </span>
    </button>
  );
}

/** The groups of the list, in order. Round 13: a suggestion behind one of the build's limits (`Issue.limit`, CORE12)
 *  is listed under "Limits", apart from the suggestions: it is what the build leaves out, not advice. */
type Group = 'error' | 'warning' | 'limit' | 'info';
const GROUPS: Array<{ id: Group; label: string }> = [
  { id: 'error', label: 'Needs fixing' },
  { id: 'warning', label: 'Worth a look' },
  { id: 'limit', label: 'Limits' },
  { id: 'info', label: 'Suggestions' },
];
/** The limit an item names, or '' for any other item. */
export const limitOf = (issue: RichIssue): string => {
  const l = (issue as { limit?: unknown }).limit;
  return issue.severity === 'info' && typeof l === 'string' && l.trim() ? l.trim() : '';
};
/** Which group of the list an item goes in. */
export const issueGroupOf = (issue: RichIssue): Group => (limitOf(issue) ? 'limit' : issue.severity);

const SeverityIcon = ({ severity }: { severity: RichIssue['severity'] }) =>
  severity === 'error' ? <IconError size={18} /> : severity === 'warning' ? <IconAlert size={18} /> : <IconInfo size={18} />;

/** The two ways forward from an empty board: the add-a-part sheet, or the Base step with its ready-made layouts. */
function startEmpty(how: 'part' | 'template'): void {
  const a = useBuilder.getState();
  a.setHighlight([]);
  // both are edits, and Play mode is read-only
  if (usePlay.getState().enabled) usePlay.getState().setEnabled(false);
  if (how === 'part') {
    a.setStep('layout');
    useUi.getState().openCatalog();
  } else {
    useUi.getState().closeSheets();
    a.setStep('base');
  }
}

function IssueRow({ issue, onOpen }: { issue: RichIssue; onOpen?(): void }) {
  const a = useBuilder.getState();
  const fixes = fixesOf(issue);
  return (
    <motion.li
      layout className="issue" data-severity={issue.severity} data-group={issueGroupOf(issue)}
      initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
      onPointerEnter={() => a.setHighlight(issue.moduleIds ?? [])}
      onPointerLeave={() => a.setHighlight([])}
    >
      <button type="button" className="issue-main" onClick={() => { openIssue(issue); onOpen?.(); }}>
        <span className="issue-icon"><SeverityIcon severity={issue.severity} /></span>
        <span className="issue-text">
          <span className="issue-title">{issue.title}</span>
          <span className="issue-detail">{issue.detail}</span>
        </span>
      </button>
      {issue.id.startsWith('build.empty') && (
        <div className="issue-fixes issue-start">
          <button type="button" className="btn btn-small btn-primary" onClick={() => startEmpty('part')}><IconPlus size={15} />Add your first part</button>
          <button type="button" className="btn btn-small btn-fill" onClick={() => startEmpty('template')}>Start from a template</button>
        </div>
      )}
      {fixes.length > 0 && (
        <div className="issue-fixes">
          {fixes.map((fix, i) => (
            <button key={`${i}:${fix.label}`} type="button" className="btn btn-small btn-fill issue-fix" onClick={() => { a.setHighlight([]); applyFixWithToast(fix); }}>
              {fix.label || 'Fix'}
            </button>
          ))}
        </div>
      )}
    </motion.li>
  );
}

/**
 * The banner over a build with no open issue. Green "This build works. Nice." only when the verdict's status says
 * complete, its tone is ok and every essentials row is in place. A build that works with limits gets a neutral banner
 * with the verdict's own headline and its list of what the build cannot do. Anything else: no banner.
 */
function CompleteBanner({ verdict }: { verdict: RichVerdict }) {
  const tone = toneOf(verdict);
  if (!saysComplete(verdict) || (tone !== 'ok' && tone !== 'limits')) return null;
  const rows = verdict.checklist.map(rowStateOf);
  const all = tone === 'ok' && rows.every((r) => r === 'done');
  const left = rows.filter((r) => r === 'optional').length;
  const x = verdict as Extra;
  // the limits the list below already shows under "Limits" are not repeated here
  const listed = new Set(verdict.issues.map(limitOf).filter(Boolean));
  const limits = Array.isArray(x.limits) ? x.limits.filter((l): l is string => typeof l === 'string' && l.trim().length > 0 && !listed.has(l.trim())) : [];
  const headline = typeof x.headline === 'string' && x.headline.trim() ? x.headline.trim() : 'Playable, with limits';
  return (
    <div className="empty" data-banner={all ? 'complete' : 'limits'}>
      <span className="empty-badge">{all ? <IconCheck size={18} /> : <IconInfo size={18} />}</span>
      <div className="empty-copy">
        <p className="empty-title">{all ? 'This build works. Nice.' : `${headline}.`}</p>
        {all ? <p className="empty-text">Every deck, channel and connection it needs is in place.</p>
          : limits.length > 0 ? <ul className="empty-limits">{limits.map((l) => <li key={l}>{l}</li>)}</ul>
          : listed.size > 0 ? <p className="empty-text">What it leaves out is listed under Limits.</p>
          : <p className="empty-text">{left > 0 ? 'Some optional parts are not fitted. The essentials list shows which.' : 'The essentials list shows what is left out.'}</p>}
      </div>
    </div>
  );
}

/** Issues grouped by severity. Shared by the drawer and the Review step. */
export function IssueList({ verdict, onOpen }: { verdict: RichVerdict; onOpen?(): void }) {
  if (verdict.issues.length === 0) return <CompleteBanner verdict={verdict} />;
  return (
    <div className="issues">
      {verdict.issueCount === 0 && <CompleteBanner verdict={verdict} />}
      {GROUPS.map((sev) => {
        const list = verdict.issues.filter((i) => issueGroupOf(i) === sev.id);
        if (!list.length) return null;
        return (
          <section key={sev.id} data-group={sev.id}>
            <h4 className="issues-head" data-severity={sev.id}>{sev.label}<span className="num">{list.length}</span></h4>
            <ul className="issue-list">
              <AnimatePresence initial={false}>
                {list.map((issue) => <IssueRow key={issue.id} issue={issue} onOpen={onOpen} />)}
              </AnimatePresence>
            </ul>
          </section>
        );
      })}
    </div>
  );
}

const IconDash = () => (
  <svg width="14" height="14" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" aria-hidden="true"><path d="M5.5 10h9" /></svg>
);
const ROW_WORDS: Record<RowState, string> = { done: 'In place', missing: 'Missing', optional: 'Optional, not fitted' };
/** The words beside an optional row: the verdict's own note when it sends one. */
const noteOf = (item: object): string => { const n = (item as { note?: unknown }).note; return typeof n === 'string' && n.trim() ? n.trim() : ROW_WORDS.optional; };

/**
 * The essentials for this base. Three states, each read from the verdict: in place (green tick), missing (open
 * circle, what to do and its one-tap fix), optional and not fitted (grey, a dash). Shared by the drawer and Review.
 */
export function Essentials({ verdict }: { verdict: RichVerdict }) {
  if (verdict.checklist.length === 0) return null;
  return (
    <section className="essentials">
      <h4 className="issues-head">Essentials<span className="num">{verdict.done} of {verdict.total}</span></h4>
      <ul className="checklist essentials-list">
        {verdict.checklist.map((item) => {
          const state = rowStateOf(item);
          const fixes = state === 'missing' ? fixesOf(item) : [];
          return (
            <li key={item.id} className="check-item" data-done={state === 'done'} data-state={state}>
              <span className="check-mark" data-level={item.level} data-state={state} role="img" aria-label={state === 'optional' ? noteOf(item) : ROW_WORDS[state]}>
                {state === 'done' ? <span><IconCheck size={14} /></span> : state === 'optional' ? <span><IconDash /></span> : null}
              </span>
              <div className="check-text">
                <span className="check-label">
                  {item.label}
                  {state === 'missing' && item.level === 'recommended' && <span className="tag">Recommended</span>}
                  {state === 'optional' && <span className="tag tag-quiet">{noteOf(item)}</span>}
                </span>
                {state === 'missing' && item.hint && <p className="check-hint">{item.hint}</p>}
                {fixes.length > 0 && (
                  <div className="check-fixes">
                    {fixes.map((fix, i) => (
                      <button key={`${i}:${fix.label}`} type="button" className="btn btn-small btn-fill" onClick={() => { useBuilder.getState().setHighlight([]); applyFixWithToast(fix); }}>
                        {fix.label || 'Fix'}
                      </button>
                    ))}
                  </div>
                )}
              </div>
            </li>
          );
        })}
      </ul>
    </section>
  );
}

export function IssuesDrawer() {
  const verdict = useCheck();
  const close = useUi((s) => s.closeSheets);
  const { done, total } = verdict;
  const tone = toneOf(verdict);
  // the same words as the pill (checkWords): the headline and its counts on one line
  const yourWay = useBuilder((s) => setYourWayWords(s.build, s.mode));
  const summary = [checkWords(verdict).line, yourWay].filter(Boolean).join(' · ');
  return (
    <div className="sheet-inner check-drawer" role="dialog" aria-label="Build check">
      <header className="sheet-head check-head">
        <div className="check-head-row">
          <div>
            <h2 className="sheet-title">Build check</h2>
            <p className="sheet-sub num">{summary}</p>
          </div>
          <button type="button" className="icon-btn" aria-label="Close build check" title="Close" onClick={close}><IconClose size={18} /></button>
        </div>
        {total > 0 && (
          <div className="check-progress" data-tone={tone}>
            <div className="check-progress-track" role="progressbar" aria-label="Essentials in place" aria-valuemin={0} aria-valuemax={total} aria-valuenow={done}>
              <motion.span className="check-progress-fill" initial={false} animate={{ scaleX: done / total }} transition={{ duration: 0.26, ease: [0.25, 0.1, 0.25, 1] }} />
            </div>
            <span className="check-progress-count num">{done} of {total} essentials in place</span>
          </div>
        )}
      </header>
      <div className="sheet-body check-body">
        <IssueList verdict={verdict} onOpen={close} />
        <Essentials verdict={verdict} />
      </div>
    </div>
  );
}
