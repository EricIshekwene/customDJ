import { useRef, useState } from 'react';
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

/** Characters a cutter or a print screen cannot make: emoji, pictographs and invisible control characters. */
const NOT_ENGRAVABLE = /[\p{Extended_Pictographic}\p{Emoji_Presentation}\p{Emoji_Modifier}\p{Regional_Indicator}\p{Cc}\p{Cf}\u20e3\ufe0f]/gu;
/** Takes out what cannot be engraved and says whether anything was removed. */
export function cleanEngraving(raw: string): { text: string; removed: boolean } {
  const text = raw.replace(NOT_ENGRAVABLE, '');
  return { text, removed: text !== raw };
}

/**
 * One undo step per editing session: the gesture opens on the first change after focus, later keystrokes are transient.
 * Text that is too long is cut at the limit and the field says so; nothing is dropped silently.
 * `engravable` also takes out emoji and control characters, with a short note.
 */
export function TextField({ label, value, max, placeholder, engravable, onChange }: {
  label: string; value: string; max: number; placeholder?: string; engravable?: boolean; onChange(v: string, transient: boolean): void;
}) {
  const editing = useRef(false);
  const [note, setNote] = useState('');
  return (
    <div className="textfield-wrap">
      <label className="textfield" data-full={value.length >= max}>
        <span className="sr-only">{label}</span>
        <input
          value={value} placeholder={placeholder} aria-label={label}
          onFocus={() => { editing.current = false; }}
          onBlur={() => { editing.current = false; }}
          onChange={(e) => {
            let next = e.target.value;
            const notes: string[] = [];
            if (engravable) {
              const cleaned = cleanEngraving(next);
              if (cleaned.removed) notes.push('Emoji and symbols cannot be engraved, so they were left out.');
              next = cleaned.text;
            }
            if (next.length > max) {
              const extra = next.length - max;
              notes.push(`Only the first ${max} characters fit. The last ${extra} ${extra === 1 ? 'was' : 'were'} left out.`);
              next = next.slice(0, max);
            }
            setNote(notes.join(' '));
            if (next === value) return;
            if (!editing.current) { useBuilder.getState().beginGesture(); editing.current = true; }
            onChange(next, true);
          }}
        />
        <span className="textfield-count num" aria-label={`${value.length} of ${max} characters`}>{value.length}/{max}</span>
      </label>
      {note && <p className="textfield-note" role="status">{note}</p>}
    </div>
  );
}

/** Numbered round buttons to pick a deck or a mixer channel (1 to max). */
export function SlotPicker({ label, max, value, used, onChange }: {
  label: string; max: number; value: number; used?: ReadonlySet<number>; onChange(v: number): void;
}) {
  return (
    <div className="slot-picker slot-picker-inline" role="group" aria-label={label}>
      {Array.from({ length: max }, (_, i) => i + 1).map((n) => (
        <button key={n} type="button" className="slot num" aria-label={`${label} ${n}`} aria-pressed={n === value} data-used={used?.has(n) ?? false} onClick={() => onChange(n)}>
          {n}
        </button>
      ))}
    </div>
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
