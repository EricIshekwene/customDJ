import { useRef } from 'react';
import { useBuilder } from '../../core/store';
import { IconCheck, IconChevronDown, IconMinus, IconPlus } from '../icons';

export function Switch({ label, checked, onChange }: { label: string; checked: boolean; onChange(v: boolean): void }) {
  return (
    <button type="button" role="switch" aria-checked={checked} aria-label={label} className="switch" onClick={() => onChange(!checked)}>
      <span className="switch-thumb" />
    </button>
  );
}

export function Stepper({ label, value, min, max, step = 1, unit, onChange }: {
  label: string; value: number; min: number; max: number; step?: number; unit?: string; onChange(v: number): void;
}) {
  return (
    <div className="stepper" role="group" aria-label={label}>
      <button type="button" aria-label={`Decrease ${label}`} disabled={value <= min} onClick={() => onChange(Math.max(min, value - step))}>
        <IconMinus size={16} />
      </button>
      <span className="stepper-value num" aria-live="polite">{value}{unit ? ` ${unit}` : ''}</span>
      <button type="button" aria-label={`Increase ${label}`} disabled={value >= max} onClick={() => onChange(Math.min(max, value + step))}>
        <IconPlus size={16} />
      </button>
    </div>
  );
}

/** One undo step per editing session: the gesture opens on the first change after focus, later keystrokes are transient. */
export function TextField({ label, value, max, placeholder, onChange }: {
  label: string; value: string; max: number; placeholder?: string; onChange(v: string, transient: boolean): void;
}) {
  const editing = useRef(false);
  return (
    <label className="textfield">
      <span className="sr-only">{label}</span>
      <input
        value={value} maxLength={max} placeholder={placeholder}
        onFocus={() => { editing.current = false; }}
        onBlur={() => { editing.current = false; }}
        onChange={(e) => {
          const next = e.target.value.slice(0, max);
          if (next === value) return;
          if (!editing.current) { useBuilder.getState().beginGesture(); editing.current = true; }
          onChange(next, true);
        }}
      />
      <span className="textfield-count num">{value.length}/{max}</span>
    </label>
  );
}

export function Dropdown({ label, value, options, onChange }: {
  label: string; value: string; options: Array<{ value: string; label: string }>; onChange(v: string): void;
}) {
  return (
    <label className="dropdown">
      <span className="sr-only">{label}</span>
      <select value={value} onChange={(e) => onChange(e.target.value)}>
        {options.map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
      </select>
      <IconChevronDown size={16} />
    </label>
  );
}

const SWATCHES: Array<{ value: string; name: string }> = [
  { value: '#151517', name: 'Black' }, { value: '#f5f5f7', name: 'White' }, { value: '#8e8e93', name: 'Grey' },
  { value: '#d70015', name: 'Red' }, { value: '#ff5a1f', name: 'Orange' }, { value: '#ffcc00', name: 'Yellow' },
  { value: '#34c759', name: 'Green' }, { value: '#19d3ff', name: 'Cyan' }, { value: '#0071e3', name: 'Blue' },
  { value: '#5e5ce6', name: 'Indigo' }, { value: '#ff2d55', name: 'Pink' }, { value: '#7a4a25', name: 'Walnut' },
];

/** Curated swatches, an optional "Default" (stores ''), and a custom native colour input. */
export function Swatches({ label, value, allowDefault, onChange }: {
  label: string; value: string; allowDefault?: boolean; onChange(v: string, transient: boolean): void;
}) {
  const picking = useRef(false);
  const current = value.toLowerCase();
  const isCustom = current !== '' && !SWATCHES.some((s) => s.value === current);
  return (
    <div className="swatches" role="group" aria-label={label}>
      {allowDefault && (
        <button type="button" className="swatch swatch-default" aria-pressed={current === ''} aria-label="Default" title="Default" onClick={() => onChange('', false)}>
          <span />Default
        </button>
      )}
      {SWATCHES.map((s) => (
        <button
          key={s.value} type="button" className="swatch" aria-pressed={current === s.value} aria-label={s.name} title={s.name}
          onClick={() => onChange(s.value, false)}
        >
          <span style={{ background: s.value }}>{current === s.value && <IconCheck size={14} />}</span>
        </button>
      ))}
      <label className="swatch swatch-custom" data-on={isCustom} title="Custom colour">
        <span style={isCustom ? { background: value } : undefined} />
        <input
          type="color" aria-label={`${label}: custom colour`} value={/^#[0-9a-f]{6}$/.test(current) ? current : '#888888'}
          onBlur={() => { picking.current = false; }}
          onChange={(e) => {
            if (!picking.current) { useBuilder.getState().beginGesture(); picking.current = true; }
            onChange(e.target.value, true);
          }}
        />
      </label>
    </div>
  );
}
