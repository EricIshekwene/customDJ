import { useEffect, useRef, useState } from 'react';
import { AnimatePresence, motion, useReducedMotion, useSpring, useTransform } from 'framer-motion';
import { ANCHOR_CLASS_LABEL } from '../core/pricing/anchors';
import { anchorClass } from '../core/pricing/engine';
import { useBuilder, usePrice, useResolved } from '../core/store';
import type { PriceBreakdown, PriceLine } from '../core/types';
import { IconChevronDown } from './icons';
import { ESTIMATE_ORIGIN_NOTE } from './library/format';
import { FAST, usd } from './uiState';

const GROUPS: Array<{ id: PriceLine['group']; label: string }> = [
  { id: 'controls', label: 'Controls' },
  { id: 'jogs', label: 'Jog wheels' },
  { id: 'screens', label: 'Screens' },
  { id: 'chassis', label: 'Body' },
  { id: 'electronics', label: 'Electronics' },
  { id: 'io', label: 'Connections' },
  { id: 'finish', label: 'Finish' },
  { id: 'assembly', label: 'Assembly' },
];

export const ESTIMATE_NOTE = 'Estimate only. Nothing here is for sale yet.';

function RollingPrice({ value }: { value: number }) {
  const reduce = useReducedMotion();
  const spring = useSpring(value, { stiffness: 170, damping: 26, mass: 0.7 });
  const text = useTransform(spring, (v) => usd(v));
  useEffect(() => {
    if (reduce) spring.jump(value); else spring.set(value);
  }, [value, reduce, spring]);
  return <motion.span className="num">{text}</motion.span>;
}

function GroupRow({ label, lines }: { label: string; lines: PriceLine[] }) {
  const [open, setOpen] = useState(false);
  const subtotal = lines.reduce((sum, l) => sum + l.cost, 0);
  const more = lines.length - 1;
  const summary = lines.length ? `${lines[0].label}${more > 0 ? ` and ${more} more` : ''}` : '';
  return (
    <li className="price-group">
      <button type="button" className="price-row price-row-button" aria-expanded={open} onClick={() => setOpen(!open)}>
        <span className="price-row-text">
          <span className="price-row-label">{label}<IconChevronDown size={14} className="chev" data-open={open} /></span>
          <span className="price-row-sub">{summary}</span>
        </span>
        <span className="price-amount num">{usd(subtotal)}</span>
      </button>
      <AnimatePresence initial={false}>
        {open && (
          <motion.ul className="price-lines" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }} transition={FAST}>
            {lines.map((l) => (
              <li key={l.id} className="price-row price-line">
                <span>{l.label}{l.qty > 1 && <span className="price-qty num"> × {l.qty}</span>}</span>
                <span className="num">{usd(l.cost)}</span>
              </li>
            ))}
          </motion.ul>
        )}
      </AnimatePresence>
    </li>
  );
}

/** Like for like: street prices of typical retail gear in the same class as the build, and why a one-off costs more. */
export function CompareList({ price }: { price: PriceBreakdown }) {
  const resolved = useResolved();
  const klass = ANCHOR_CLASS_LABEL[anchorClass(resolved)];
  if (price.anchors.length === 0) return null;
  return (
        <div className="price-compare">
          <div>
            <h4 className="price-subhead">Compare</h4>
            <p className="price-caption">Street prices of typical retail {klass}, the same class as this build.</p>
          </div>
          <ul className="price-list">
            {price.anchors.map((a) => (
              <li key={a.label} className="price-row price-anchor"><span>{a.label}</span><span className="num">{usd(a.price)}</span></li>
            ))}
          </ul>
          <p className="price-caption price-why">Why a custom build costs more: it is made one at a time in a small batch, with a faceplate cut just for your layout. Retail gear is made by the thousand.</p>
        </div>
  );
}

/** The full grouped breakdown. Used in the ticker popover (with its title) and inline on the Review step. */
export function PriceBreakdownView({ price, titled, pinnedTotal }: { price: PriceBreakdown; titled?: boolean; pinnedTotal?: boolean }) {
  const lb = price.weightKg * 2.20462;
  const inspired = useBuilder((s) => Boolean(s.build.inspiredBy));
  return (
    <div className="price-breakdown">
      {titled && (
        <header className="price-head">
          <h3 className="price-title">Price breakdown</h3>
          <p className="price-lead">Change any part and the estimate follows.</p>
        </header>
      )}
      <ul className="price-list price-groups">
        {GROUPS.map((g) => {
          const lines = price.lines.filter((l) => l.group === g.id);
          return lines.length ? <GroupRow key={g.id} label={g.label} lines={lines} /> : null;
        })}
      </ul>
      <ul className="price-list price-totals">
        <li className="price-row"><span>Parts</span><span className="num">{usd(price.parts)}</span></li>
        {/* D-11: assembly, testing and the made-to-order work as one plain line, no "margin" */}
        <li className="price-row"><span>Build, test and support</span><span className="num">{usd(price.assembly + (price.margin ?? 0))}</span></li>
        {!pinnedTotal && <li className="price-row price-total"><span>Estimate</span><span className="num">{usd(price.total)}</span></li>}
      </ul>
      <dl className="price-facts">
        <div><dt>Weight</dt><dd className="num">{price.weightKg.toFixed(1)} kg · {lb.toFixed(1)} lb</dd></div>
        <div><dt>Power</dt><dd className="num">{Math.round(price.powerW)} W</dd></div>
      </dl>
      <CompareList price={price} />
      <p className="price-note">{ESTIMATE_NOTE}</p>
      {inspired && <p className="price-note origin-price-note">{ESTIMATE_ORIGIN_NOTE}</p>}
    </div>
  );
}

export default function PriceTicker() {
  const price = usePrice();
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!open) return;
    const onDown = (e: PointerEvent) => { if (!ref.current?.contains(e.target as Node)) setOpen(false); };
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') setOpen(false); };
    // capture phase: the 3D canvas stops pointer events from bubbling, so a click on the model must still close the popover
    window.addEventListener('pointerdown', onDown, true);
    window.addEventListener('keydown', onKey);
    return () => {
      window.removeEventListener('pointerdown', onDown, true);
      window.removeEventListener('keydown', onKey);
    };
  }, [open]);

  return (
    <div className="ticker-wrap" ref={ref}>
      <button type="button" className="ticker" aria-haspopup="dialog" aria-expanded={open} onClick={() => setOpen(!open)}>
        <span className="ticker-label eyebrow">Estimate<IconChevronDown size={12} className="chev" data-open={open} /></span>
        <span className="ticker-total"><RollingPrice value={price.total} /></span>
        <span className="ticker-range num">{usd(price.low)} – {usd(price.high)}</span>
      </button>
      <AnimatePresence>
        {open && (
          <motion.div
            className="popover price-popover" role="dialog" aria-label="Price estimate breakdown"
            initial={{ opacity: 0, y: -8, scale: 0.98 }} animate={{ opacity: 1, y: 0, scale: 1 }} exit={{ opacity: 0, y: -8, scale: 0.98 }}
            transition={FAST}
          >
            {/* the list scrolls; the estimate stays pinned at the foot, opaque, so the bottom edge is always one whole,
                readable row (on a phone the cut-off row under it used to read as the panel showing through) */}
            <div className="price-pop-scroll"><PriceBreakdownView price={price} titled pinnedTotal /></div>
            <div className="price-pop-foot">
              <span className="price-pop-total"><span>Estimate</span><span className="num">{usd(price.total)}</span></span>
              <span className="price-pop-range num">Expect {usd(price.low)} – {usd(price.high)}</span>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
