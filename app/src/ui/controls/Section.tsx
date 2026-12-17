import type { ReactNode } from 'react';

export function Section({ title, hint, action, children }: {
  title: string; hint?: string; action?: ReactNode; children: ReactNode;
}) {
  return (
    <section className="section">
      <header className="section-head">
        <div>
          <h3 className="section-title">{title}</h3>
          {hint && <p className="section-hint">{hint}</p>}
        </div>
        {action}
      </header>
      <div className="section-body">{children}</div>
    </section>
  );
}

export function Field({ label, help, inline, children }: {
  label: string; help?: string; inline?: boolean; children: ReactNode;
}) {
  return (
    <div className={inline ? 'field field-inline' : 'field'}>
      <div className="field-text">
        <span className="field-label">{label}</span>
        {help && <span className="field-help">{help}</span>}
      </div>
      <div className="field-control">{children}</div>
    </div>
  );
}
