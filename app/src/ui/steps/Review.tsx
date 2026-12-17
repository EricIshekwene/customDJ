import { useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder, usePrice, useResolved, useVerdict } from '../../core/store';
import type { PriceBreakdown, PriceLine, PrimitiveKind } from '../../core/types';
import { IssueList } from '../BuildCheck';
import { Section, StepTitle } from '../controls/Section';
import { IconChevronDown, IconCopy } from '../icons';
import { ESTIMATE_NOTE } from '../PriceTicker';
import { parseBuildCode } from '../buildCode';
import { FAST, copyBuildCode, usd, useUi } from '../uiState';

const KIND_LABELS: Array<{ kind: PrimitiveKind; one: string; many: string }> = [
  { kind: 'jog', one: 'jog wheel', many: 'jog wheels' },
  { kind: 'fader', one: 'fader', many: 'faders' },
  { kind: 'knob', one: 'knob', many: 'knobs' },
  { kind: 'encoder', one: 'encoder', many: 'encoders' },
  { kind: 'pad', one: 'pad', many: 'pads' },
  { kind: 'button', one: 'button', many: 'buttons' },
  { kind: 'switch', one: 'switch', many: 'switches' },
  { kind: 'screen', one: 'screen', many: 'screens' },
  { kind: 'meter', one: 'meter', many: 'meters' },
  { kind: 'touchstrip', one: 'touch strip', many: 'touch strips' },
];

const LINE_GROUPS: Array<{ id: PriceLine['group']; label: string }> = [
  { id: 'controls', label: 'Controls' },
  { id: 'jogs', label: 'Jog wheels' },
  { id: 'screens', label: 'Screens' },
  { id: 'chassis', label: 'Body' },
  { id: 'electronics', label: 'Electronics' },
  { id: 'io', label: 'Connections' },
  { id: 'finish', label: 'Finish' },
  { id: 'assembly', label: 'Assembly' },
];

/** One bag line: label and item count left, amount right. Opens to show what is inside it. */
function LineItem({ label, lines }: { label: string; lines: PriceLine[] }) {
  const [open, setOpen] = useState(false);
  const subtotal = lines.reduce((sum, l) => sum + l.cost, 0);
  const count = lines.reduce((sum, l) => sum + Math.max(1, l.qty), 0);
  return (
    <li className="bag-line">
      <button type="button" className="bag-row bag-row-button" aria-expanded={open} onClick={() => setOpen(!open)}>
        <span className="bag-row-text">
          <span className="bag-row-label">{label}<IconChevronDown size={14} className="chev" data-open={open} /></span>
          <span className="bag-row-sub num">{count} {count === 1 ? 'item' : 'items'}</span>
        </span>
        <span className="bag-amount num">{usd(subtotal)}</span>
      </button>
      <AnimatePresence initial={false}>
        {open && (
          <motion.ul className="bag-sublines" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }} transition={FAST}>
            {lines.map((l) => (
              <li key={l.id} className="bag-subline">
                <span>{l.label}{l.qty > 1 && <span className="num"> × {l.qty}</span>}</span>
                <span className="num">{usd(l.cost)}</span>
              </li>
            ))}
          </motion.ul>
        )}
      </AnimatePresence>
    </li>
  );
}

/** Apple bag totals: line items with hairlines, quiet subtotals, then one bold total. */
function BagLines({ price }: { price: PriceBreakdown }) {
  return (
    <div className="bag">
      <ul className="bag-list">
        {LINE_GROUPS.map((g) => {
          const lines = price.lines.filter((l) => l.group === g.id);
          return lines.length ? <LineItem key={g.id} label={g.label} lines={lines} /> : null;
        })}
      </ul>
      <ul className="bag-list bag-subtotals">
        <li className="bag-row"><span>Parts</span><span className="num">{usd(price.parts)}</span></li>
        <li className="bag-row"><span>Assembly and test</span><span className="num">{usd(price.assembly)}</span></li>
        <li className="bag-row"><span>Made-to-order margin</span><span className="num">{usd(price.margin)}</span></li>
      </ul>
      <div className="bag-total">
        <span className="bag-total-label">Estimated total</span>
        <span className="bag-total-amount num">{usd(price.total)}</span>
      </div>
      <p className="bag-note">{ESTIMATE_NOTE}</p>
    </div>
  );
}

/** "Need a moment?" Copy the build as text, or paste one back in. The textarea opens inline, nothing leaves the page. */
function BuildCode() {
  const showToast = useUi((s) => s.showToast);
  const base = useBuilder((s) => s.build.base);
  const [open, setOpen] = useState(false);
  const [text, setText] = useState('');
  const [error, setError] = useState('');
  const [confirming, setConfirming] = useState(false);
  const close = () => { setOpen(false); setText(''); setError(''); };
  const load = () => {
    const result = parseBuildCode(text);
    if (!result.ok) { setError(result.message); return; }
    useBuilder.getState().loadBuild(result.build);
    close();
    showToast('Build loaded. Undo brings back the one you had.');
  };
  return (
    <section className="moment" aria-label="Build code">
      <h3 className="moment-title">Need a moment?</h3>
      <p className="moment-text">Your whole design fits in a piece of text. Copy the build code to keep or share it, then load it here to pick up where you left off.</p>
      <div className="pill-row">
        <button type="button" className="btn btn-small btn-fill" onClick={copyBuildCode}><IconCopy size={15} />Copy build code</button>
        <button type="button" className="btn btn-small btn-fill" aria-expanded={open} onClick={() => (open ? close() : setOpen(true))}>Load a build code</button>
      </div>
      <AnimatePresence initial={false}>
        {open && (
          <motion.div className="load-sheet" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
            <div className="load-inner">
              <label className="load-label" htmlFor="build-code">Paste a build code</label>
              <textarea
                id="build-code" className="load-text" rows={5} spellCheck={false} autoFocus value={text} placeholder="Paste the code here"
                aria-invalid={error ? true : undefined} aria-describedby={error ? 'build-code-error' : undefined}
                onChange={(e) => { setText(e.target.value); if (error) setError(''); }}
              />
              {error && <p id="build-code-error" className="load-error" role="alert">{error}</p>}
              <p className="load-note">Loading replaces the build you have now. You can undo it afterwards.</p>
              <div className="button-row">
                <button type="button" className="btn btn-small btn-primary" onClick={load}>Load build</button>
                <button type="button" className="btn btn-small btn-fill" onClick={close}>Cancel</button>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
      <div className="moment-foot">
        {confirming ? (
          <div className="moment-confirm" role="alertdialog" aria-label="Start over">
            <p className="moment-confirm-text">Start over with a fresh {base}? You can undo it afterwards.</p>
            <div className="pill-row">
              <button type="button" className="btn btn-small btn-fill" onClick={() => setConfirming(false)}>Keep my build</button>
              <button type="button" className="btn btn-small btn-danger" onClick={() => { useBuilder.getState().newBuild(base); setConfirming(false); }}>Start over</button>
            </div>
          </div>
        ) : (
          <button type="button" className="link moment-reset" onClick={() => setConfirming(true)}>Start over</button>
        )}
      </div>
    </section>
  );
}

const BASE_NAMES = { controller: 'Controller', player: 'Player', mixer: 'Mixer' } as const;
const POWER_NAMES = { 'usb-bus': 'USB bus power', 'dc-adapter': 'DC adapter', 'internal-psu': 'Internal supply' } as const;

export default function ReviewStep() {
  const resolved = useResolved();
  const verdict = useVerdict();
  const price = usePrice();
  const focusModule = useBuilder((s) => s.focusModule);
  const { build } = resolved;
  const { width, depth, height } = build.chassis;
  const counts = KIND_LABELS
    .map((k) => ({ ...k, n: resolved.primitives.filter((p) => p.prim.kind === k.kind).length }))
    .filter((k) => k.n > 0);

  const partCount = resolved.modules.length;
  const controlCount = resolved.primitives.length;
  const issueCount = verdict.issues.length;

  return (
    <>
      <div className="bag-hero num">
        <p className="eyebrow">{BASE_NAMES[build.base]} · {build.name}</p>
        <StepTitle
          lead={`Your build comes to ${usd(price.total)}.`}
          sub={`This is an estimate, not a quote. Expect between ${usd(price.low)} and ${usd(price.high)}.`}
        />
      </div>

      <dl className="stat-grid">
        <div className="stat-card">
          <dt className="eyebrow">Size</dt>
          <dd className="stat-value num">{Math.round(width)} × {Math.round(depth)}<span className="stat-unit">mm</span></dd>
          <dd className="stat-sub num">{Math.round(height)} mm tall</dd>
        </div>
        <div className="stat-card">
          <dt className="eyebrow">Weight</dt>
          <dd className="stat-value num">{price.weightKg.toFixed(1)}<span className="stat-unit">kg</span></dd>
          <dd className="stat-sub num">{(price.weightKg * 2.20462).toFixed(1)} lb</dd>
        </div>
        <div className="stat-card">
          <dt className="eyebrow">Power draw</dt>
          <dd className="stat-value num">{Math.round(price.powerW)}<span className="stat-unit">W</span></dd>
          <dd className="stat-sub">{POWER_NAMES[build.system.power]}</dd>
        </div>
        <div className="stat-card">
          <dt className="eyebrow">Parts</dt>
          <dd className="stat-value num">{partCount}</dd>
          <dd className="stat-sub num">{controlCount} {controlCount === 1 ? 'control' : 'controls'}</dd>
        </div>
      </dl>

      {counts.length > 0 && (
        <ul className="hero-counts" aria-label="Controls">
          {counts.map((k) => <li key={k.kind}><span className="num">{k.n}</span> {k.n === 1 ? k.one : k.many}</li>)}
        </ul>
      )}

      <Section
        title="Build check"
        badge={<span className="count num">{issueCount === 0 ? 'All clear' : `${issueCount} to look at`}</span>}
      >
        <IssueList verdict={verdict} />
      </Section>

      <Section title="Price estimate" hint="Open a line to see what is in it.">
        <BagLines price={price} />
      </Section>

      <Section title="Components" badge={<span className="count num">{partCount} {partCount === 1 ? 'part' : 'parts'}</span>}>
        <ul className="review-list">
          {resolved.modules.map((m) => (
            <li key={m.placed.id}>
              <button type="button" className="review-row" onClick={() => focusModule(m.placed.id)}>
                <span>{m.def.name}</span>
                <span className="review-meta num">
                  {m.def.scope === 'deck' ? `Deck ${m.placed.deck ?? 1}` : m.def.scope === 'channel' ? `Channel ${m.placed.channel ?? 1}` : 'Shared'}
                </span>
              </button>
            </li>
          ))}
        </ul>
        {resolved.modules.length === 0 && <p className="quiet-note">No components yet.</p>}
      </Section>

      <BuildCode />

      <p className="disclaimer">{ESTIMATE_NOTE} Prices, weight and power are rough figures for a one-off, made-to-order build.</p>
    </>
  );
}
