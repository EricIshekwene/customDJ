import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../core/store';
import { usePlay } from '../play/store';
import type { Severity } from '../core/types';
import { fixesOf, openIssue, useCheck } from './check';
import type { RichIssue, RichVerdict } from './check';
import { IconAlert, IconCheck, IconClose, IconError, IconInfo, IconPlus } from './icons';
import { applyFixWithToast } from './Toast';
import { useUi } from './uiState';

type Tone = 'ok' | 'warn' | 'bad';

const toneOf = (v: RichVerdict): Tone => (v.errors > 0 ? 'bad' : v.warnings > 0 ? 'warn' : 'ok');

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

export function BuildCheckPill() {
  const verdict = useCheck();
  const openIssues = useUi((s) => s.openIssues);
  const tone = toneOf(verdict);
  const { done, total, issueCount } = verdict;
  // the core words the status ("2 issues", "Complete, 1 suggestion"); the part after the comma is set quieter
  const [status, ...rest] = verdict.status.split(', ');
  // a status that does not name the open issues ("Nothing here yet") still shows how many there are
  const extra = rest.join(', ') || (issueCount > 0 && !/issue/.test(status) ? plural(issueCount, 'issue') : '');
  return (
    <button type="button" className="check-pill" data-tone={tone} onClick={openIssues} aria-label={`Build check: ${status}${extra ? `, ${extra}` : ''}${total ? `, ${done} of ${total} essentials in place` : ''}. Open details`}>
      <Ring score={total ? (done / total) * 100 : 100} tone={tone} />
      <span>{status}</span>
      {extra && <span className="check-notes num">{extra}</span>}
    </button>
  );
}

const SEVERITIES: Array<{ id: Severity; label: string }> = [
  { id: 'error', label: 'Needs fixing' },
  { id: 'warning', label: 'Worth a look' },
  { id: 'info', label: 'Suggestions' },
];

const SeverityIcon = ({ severity }: { severity: Severity }) =>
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
      layout className="issue" data-severity={issue.severity}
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

/** Green banner for a build with nothing left to fix. */
function CompleteBanner() {
  return (
    <div className="empty">
      <span className="empty-badge"><IconCheck size={18} /></span>
      <div className="empty-copy">
        <p className="empty-title">This build works. Nice.</p>
        <p className="empty-text">Every deck, channel and connection it needs is in place.</p>
      </div>
    </div>
  );
}

/** Issues grouped by severity. Shared by the drawer and the Review step. */
export function IssueList({ verdict, onOpen }: { verdict: RichVerdict; onOpen?(): void }) {
  if (verdict.issues.length === 0) return <CompleteBanner />;
  return (
    <div className="issues">
      {verdict.issueCount === 0 && <CompleteBanner />}
      {SEVERITIES.map((sev) => {
        const list = verdict.issues.filter((i) => i.severity === sev.id);
        if (!list.length) return null;
        return (
          <section key={sev.id}>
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

/** The essentials for this base as a read-only list with check circles. Fixes live on the issue cards above. */
function Essentials({ verdict }: { verdict: RichVerdict }) {
  if (verdict.checklist.length === 0) return null;
  return (
    <section className="essentials">
      <h4 className="issues-head">Essentials</h4>
      <ul className="checklist essentials-list">
        {verdict.checklist.map((item) => (
          <li key={item.id} className="check-item" data-done={item.done}>
            <span className="check-mark" data-level={item.level}>{item.done && <span><IconCheck size={14} /></span>}</span>
            <div className="check-text">
              <span className="check-label">
                {item.label}
                {!item.done && item.level === 'recommended' && <span className="tag">Recommended</span>}
              </span>
              {!item.done && <p className="check-hint">{item.hint}</p>}
            </div>
          </li>
        ))}
      </ul>
    </section>
  );
}

export function IssuesDrawer() {
  const verdict = useCheck();
  const close = useUi((s) => s.closeSheets);
  const { done, total, issueCount, suggestions } = verdict;
  const tone = toneOf(verdict);
  const summary = [
    verdict.buildable ? 'Playable as is' : 'Not playable yet',
    issueCount > 0 ? `${plural(issueCount, 'issue')} to fix` : '',
    suggestions > 0 ? plural(suggestions, 'suggestion') : '',
  ].filter(Boolean).join(' · ');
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
