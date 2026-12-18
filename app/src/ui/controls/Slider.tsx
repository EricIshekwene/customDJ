import { useState } from 'react';
import type { CSSProperties } from 'react';
import { useBuilder } from '../../core/store';
import { useScrub } from './useScrub';

/**
 * R7-9 (round 15): a typed number is taken as asked. In Advanced mode it runs inside the store's `forcing()`, so what
 * it breaks is kept as an override (LINKED-PARTS 4.5: "a typed number" is forced), like a drag on the model; in Simple
 * mode it is clamped or refused as any other edit. Every NumberField (and so every Slider's number box) commits
 * through here.
 */
export function commitTyped(commit: () => void): void {
  const s = useBuilder.getState();
  if (s.mode === 'advanced' && typeof s.forcing === 'function') s.forcing(commit);
  else commit();
}

const clamp = (v: number, min: number, max: number) => Math.min(max, Math.max(min, v));
const decimals = (step: number) => (String(step).split('.')[1] ?? '').length;

export function NumberField({ label, value, min, max, step = 1, unit, onCommit }: {
  label: string; value: number; min: number; max: number; step?: number; unit?: string; onCommit(v: number): void;
}) {
  const shown = value.toFixed(decimals(step));
  // a draft only counts while the value it was typed over is still the current one
  const [edit, setEdit] = useState<{ text: string; over: string } | null>(null);
  const draft = edit && edit.over === shown ? edit.text : null;
  const [rejected, setRejected] = useState(false);
  // the text in the box when it lets go: what was typed over the current value, or the value itself (nothing typed)
  const commit = (text: string) => {
    setEdit(null);
    if (text === shown) return;
    const n = Number(text.trim().replace(',', '.'));
    // not a number: keep the value that was there and flag the box for a moment
    if (text.trim() === '' || !Number.isFinite(n)) {
      setRejected(true);
      window.setTimeout(() => setRejected(false), 1600);
      return;
    }
    // a typed value is kept to the whole unit (592 mm stays 592 mm); only the slider itself moves in bigger steps
    const grid = Math.min(step, 1);
    const next = clamp(Math.round(n / grid) * grid, min, max);
    if (next !== value) commitTyped(() => onCommit(Number(next.toFixed(decimals(grid)))));
  };
  return (
    <label className="numfield" data-rejected={rejected} title={rejected ? 'Numbers only. The value was kept.' : undefined}>
      <span className="sr-only">{label}</span>
      <input
        className="num" inputMode="decimal" value={draft ?? shown} size={Math.max(3, shown.length)} aria-invalid={rejected || undefined}
        onChange={(e) => setEdit({ text: e.target.value, over: shown })}
        onBlur={(e) => commit(draft ?? e.currentTarget.value)}
        onKeyDown={(e) => { if (e.key === 'Enter') e.currentTarget.blur(); }}
      />
      {unit && <span className="numfield-unit">{unit}</span>}
      {rejected && <span className="numfield-note" role="status">Numbers only</span>}
    </label>
  );
}

export function Slider({ label, help, value, min, max, step = 1, unit, onChange }: {
  label: string; help?: string; value: number; min: number; max: number; step?: number; unit?: string;
  onChange(v: number, transient: boolean): void;
}) {
  const scrub = useScrub();
  const pct = max > min ? clamp(((value - min) / (max - min)) * 100, 0, 100) : 0;
  return (
    <div className="slider">
      <div className="slider-head">
        <div className="field-text">
          <span className="field-label">{label}</span>
          {help && <span className="field-help">{help}</span>}
        </div>
        <NumberField label={label} value={value} min={min} max={max} step={step} unit={unit} onCommit={(v) => onChange(v, false)} />
      </div>
      <input
        type="range" aria-label={label} min={min} max={max} step={step} value={value}
        style={{ '--pct': `${pct}%` } as CSSProperties}
        onPointerDown={scrub.start}
        onChange={(e) => onChange(Number(e.target.value), scrub.transient())}
      />
    </div>
  );
}
