import type { ReactNode } from 'react';

/** Apple Store step headline: "Base. Which kind of gear?" Bold lead, grey tail. */
export function StepTitle({ lead, tail, sub }: { lead: string; tail?: string; sub?: string }) {
  return (
    <div className="step-intro">
      <h2 className="step-title lead-title">
        {lead}{tail && <> <span className="lead-tail">{tail}</span></>}
      </h2>
      {sub && <p className="step-sub lead-sub">{sub}</p>}
    </div>
  );
}

export function Section({ title, hint, action, badge, children }: {
  title: string; hint?: string; action?: ReactNode; badge?: ReactNode; children: ReactNode;
}) {
  return (
    <section className="section">
      <header className="section-head">
        <div>
          <h3 className="section-title">{title}</h3>
          {hint && <p className="section-hint">{hint}</p>}
        </div>
        {badge}
        {action}
      </header>
      <div className="section-body">{children}</div>
    </section>
  );
}

export function Field({ label, help, inline, tag, children }: {
  label: string; help?: string; inline?: boolean; /** small note beside the label, e.g. "+$300 est." */ tag?: string; children: ReactNode;
}) {
  return (
    <div className={inline ? 'field field-inline' : 'field'}>
      <div className="field-text">
        <span className="field-label">{label}{tag && <span className="price-tag num">{tag}</span>}</span>
        {help && <span className="field-help">{help}</span>}
      </div>
      <div className="field-control">{children}</div>
    </div>
  );
}
