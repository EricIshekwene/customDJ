import type { CSSProperties, ReactNode } from 'react';
import { motion } from 'framer-motion';
import { BASE } from '../uiState';

export interface TileOption<T extends string> {
  value: T;
  label: string;
  hint?: string;
  /** Right-aligned note such as a price: "From $960" or "+$40". */
  meta?: string;
  preview?: ReactNode;
  labelStyle?: CSSProperties;
}

/** Single-select option tiles. The selected tile gets the animated accent ring. */
export function Tiles<T extends string>({ label, options, value, onChange, columns = 2 }: {
  label: string; options: TileOption<T>[]; value: T; onChange(v: T): void; columns?: number;
}) {
  return (
    <div className="tiles" role="group" aria-label={label} data-cols={columns} style={{ '--cols': columns } as CSSProperties}>
      {options.map((o) => (
        <button
          key={o.value} type="button" className="tile" aria-pressed={o.value === value}
          onClick={() => onChange(o.value)}
        >
          {o.preview}
          <span className="tile-label" style={o.labelStyle}>{o.label}</span>
          {o.hint && <span className="tile-hint">{o.hint}</span>}
          {o.meta && <span className="tile-meta num">{o.meta}</span>}
        </button>
      ))}
    </div>
  );
}

/** Multi-select chips. */
export function Chips<T extends string>({ label, options, value, onChange }: {
  label: string; options: Array<{ value: T; label: string }>; value: T[]; onChange(v: T[]): void;
}) {
  return (
    <div className="chips" role="group" aria-label={label}>
      {options.map((o) => {
        const on = value.includes(o.value);
        return (
          <button
            key={o.value} type="button" className="chip" aria-pressed={on}
            onClick={() => onChange(on ? value.filter((v) => v !== o.value) : [...value, o.value])}
          >
            {o.label}
          </button>
        );
      })}
    </div>
  );
}

/** Segmented switch with a sliding thumb. `id` keeps the thumb animation scoped to one control. */
export function Segmented<T extends string>({ id, label, options, value, onChange }: {
  id: string; label: string; options: Array<{ value: T; label: string }>; value: T; onChange(v: T): void;
}) {
  return (
    <div className="segmented" role="group" aria-label={label}>
      {options.map((o) => (
        <button
          key={o.value} type="button" className="segment" aria-pressed={o.value === value}
          onClick={() => onChange(o.value)}
        >
          {o.value === value && <motion.span layoutId={`seg-${id}`} className="segment-thumb" transition={BASE} />}
          <span className="segment-label">{o.label}</span>
        </button>
      ))}
    </div>
  );
}
