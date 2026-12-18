import type { ReactNode } from 'react';
import { motion } from 'framer-motion';
import type { Build, SystemSpec } from '../../core/types';
import { deltaText, estimateOf } from '../Toast';
import { IconCheck } from '../icons';

/**
 * UI16 (D-5): Connect as tailored picture tiles, like the Build chapters. Each choice is drawn (laptop, USB stick,
 * power brick, mains plug, battery, the sockets at their real proportions), carries one cost line pinned to the
 * bottom of the tile, and is picked with the same accent ring. References: DESIGN-REFS "Round 16 (UI16)" R16.connect.
 */

const S = { fill: 'none', stroke: 'currentColor', strokeWidth: 1.6, strokeLinecap: 'round', strokeLinejoin: 'round' } as const;

const Laptop = ({ x = 0 }: { x?: number }) => (
  <g transform={`translate(${x} 0)`}>
    <rect x="10" y="8" width="36" height="22" rx="2.5" {...S} />
    <path d="M5 34h46l-3 4H8Z" {...S} />
    <path d="M17 15h10M17 20h18M17 25h14" {...S} strokeWidth={1.2} opacity={0.55} />
  </g>
);
const Stick = ({ x = 0 }: { x?: number }) => (
  <g transform={`translate(${x} 0)`}>
    <rect x="24" y="14" width="14" height="22" rx="3" {...S} />
    <rect x="27" y="7" width="8" height="7" rx="1" {...S} />
    <path d="M29.5 10h3" {...S} strokeWidth={1.2} />
  </g>
);

/** Pictures for "how it plays" (and the player's own wording of the same three values). */
export const MODE_ART: Record<SystemSpec['mode'], ReactNode> = {
  controller: <svg viewBox="0 0 64 44" aria-hidden="true"><Laptop x={4} /></svg>,
  standalone: <svg viewBox="0 0 64 44" aria-hidden="true"><Stick x={1} /><rect x="16" y="38" width="30" height="2" rx="1" fill="currentColor" opacity={0.25} /></svg>,
  hybrid: <svg viewBox="0 0 64 44" aria-hidden="true"><g transform="translate(-6 4) scale(0.85)"><Laptop /></g><g transform="translate(22 6) scale(0.8)"><Stick /></g></svg>,
};

/** Pictures for power. */
export const POWER_ART: Record<SystemSpec['power'], ReactNode> = {
  'usb-bus': (
    <svg viewBox="0 0 64 44" aria-hidden="true">
      <rect x="6" y="17" width="12" height="10" rx="2" {...S} /><path d="M9 21h6" {...S} strokeWidth={1.2} />
      <path d="M18 22c10 0 12-10 22-10s10 10 18 10" {...S} />
    </svg>
  ),
  'dc-adapter': (
    <svg viewBox="0 0 64 44" aria-hidden="true">
      <rect x="20" y="12" width="24" height="16" rx="3" {...S} />
      <path d="M26 12V7M38 12V7" {...S} /><path d="M32 28c0 8 8 8 14 8h10" {...S} />
    </svg>
  ),
  'internal-psu': (
    <svg viewBox="0 0 64 44" aria-hidden="true">
      <rect x="10" y="10" width="18" height="24" rx="3" {...S} />
      <path d="M16 18v5M22 18v5" {...S} /><path d="M28 22h26" {...S} />
      <path d="M44 16l4 6-4 6" {...S} strokeWidth={1.2} opacity={0.6} />
    </svg>
  ),
  battery: (
    <svg viewBox="0 0 64 44" aria-hidden="true">
      <rect x="12" y="14" width="36" height="16" rx="3" {...S} /><path d="M48 19v6" {...S} strokeWidth={2.4} />
      <rect x="15.5" y="17.5" width="20" height="9" rx="1.5" fill="currentColor" opacity={0.35} />
    </svg>
  ),
};

/** Output sockets drawn at their real proportions (XLR is the big one). */
export const SOCKET_ART: Record<string, ReactNode> = {
  xlr: (
    <svg viewBox="0 0 64 44" aria-hidden="true">
      <circle cx="32" cy="22" r="14" {...S} /><circle cx="32" cy="22" r="10" {...S} strokeWidth={1.1} opacity={0.5} />
      <circle cx="27" cy="19" r="1.6" fill="currentColor" /><circle cx="37" cy="19" r="1.6" fill="currentColor" /><circle cx="32" cy="27" r="1.6" fill="currentColor" />
    </svg>
  ),
  rca: (
    <svg viewBox="0 0 64 44" aria-hidden="true">
      <circle cx="23" cy="22" r="7" {...S} /><circle cx="23" cy="22" r="2.2" fill="currentColor" />
      <circle cx="41" cy="22" r="7" {...S} /><circle cx="41" cy="22" r="2.2" fill="currentColor" />
      <path d="M17 32h12M35 32h12" {...S} strokeWidth={1.2} opacity={0.5} />
    </svg>
  ),
  trs: (
    <svg viewBox="0 0 64 44" aria-hidden="true">
      <circle cx="23" cy="22" r="9" {...S} /><circle cx="23" cy="22" r="3.4" {...S} />
      <circle cx="43" cy="22" r="9" {...S} /><circle cx="43" cy="22" r="3.4" {...S} />
    </svg>
  ),
  '6.35': <svg viewBox="0 0 64 44" aria-hidden="true"><circle cx="32" cy="22" r="9" {...S} /><circle cx="32" cy="22" r="3.4" {...S} /></svg>,
  '3.5': <svg viewBox="0 0 64 44" aria-hidden="true"><circle cx="32" cy="22" r="5" {...S} /><circle cx="32" cy="22" r="1.8" {...S} /></svg>,
};

/** Sound card pictures: the outputs drawn as pairs of sockets (and inputs as a row of their own). */
export function audioArt(value: SystemSpec['audio']): ReactNode {
  const outs = value === 'none' ? 0 : value === '2-out' ? 1 : 2;
  const ins = value === '4-in-4-out' ? 2 : 0;
  const pair = (x: number, y: number, k: string) => (
    <g key={k}><circle cx={x} cy={y} r="4.2" {...S} strokeWidth={1.3} /><circle cx={x + 11} cy={y} r="4.2" {...S} strokeWidth={1.3} /></g>
  );
  return (
    <svg viewBox="0 0 64 44" aria-hidden="true">
      {outs === 0 && <path d="M20 22h24" {...S} opacity={0.5} />}
      {Array.from({ length: outs }, (_, i) => pair(outs === 1 ? 26.5 : 12 + i * 29, ins ? 15 : 22, `o${i}`))}
      {Array.from({ length: ins }, (_, i) => pair(12 + i * 29, 31, `i${i}`))}
    </svg>
  );
}

/** "+$40 est." for a system change, or "Included" when the estimate does not move. */
export function systemCost(build: Build, patch: Partial<SystemSpec>, chosen: boolean): string {
  if (chosen) return 'Chosen';
  const d = deltaText(estimateOf({ ...build, system: { ...build.system, ...patch } }) - estimateOf(build));
  return d ? `${d} est.` : 'No change';
}

export interface PicOption<T extends string> { value: T; label: string; hint?: string; art: ReactNode; cost: string }

/**
 * Picture tiles (single choice, or several with `multi`): the drawing in a well, the name, one short line and the
 * cost pinned to the bottom, all tiles in a row the same height.
 */
export function PicTiles<T extends string>({ label, options, isOn, onPick, columns, multi }: {
  label: string; options: PicOption<T>[]; isOn(v: T): boolean; onPick(v: T): void; columns: number; multi?: boolean;
}) {
  return (
    <div className="pic-tiles" role="group" aria-label={label} style={{ '--cols': columns } as React.CSSProperties} data-multi={multi || undefined}>
      {options.map((o) => {
        const on = isOn(o.value);
        return (
          <button key={o.value} type="button" className="pic-tile" aria-pressed={on} onClick={() => onPick(o.value)}>
            <span className="pic-well">{o.art}</span>
            <span className="pic-label">{o.label}</span>
            {o.hint && <span className="pic-hint">{o.hint}</span>}
            <span className="pic-cost num" data-chosen={on || undefined}>{on ? (multi ? 'Added' : 'Chosen') : o.cost}</span>
            {on && (
              <motion.span className="pic-check" initial={{ scale: 0.5, opacity: 0 }} animate={{ scale: 1, opacity: 1 }} aria-hidden="true"><IconCheck size={12} /></motion.span>
            )}
          </button>
        );
      })}
    </div>
  );
}
