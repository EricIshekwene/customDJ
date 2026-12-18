import { useMemo, useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder, usePrice, useResolved } from '../../core/store';
import type { PriceBreakdown, PriceLine, PrimitiveKind } from '../../core/types';
import { describeBuild } from '../../core/describe';
import { useCheck } from '../check';
import { savePicture, useCanSavePicture } from '../savePicture';
import { LoadNotes } from '../LoadCode';
import { Essentials, IssueList, checkWords } from '../BuildCheck';
import { ESTIMATE_ORIGIN_NOTE } from '../library/format';
import { socketSummary } from '../ports';
import { Section, StepTitle } from '../controls/Section';
import { IconCheck, IconChevronDown, IconCopy } from '../icons';
import { CompareList, ESTIMATE_NOTE } from '../PriceTicker';
import { showUndoToast } from '../Toast';
import { isUntouched } from './Base';
import { bodyRows, engravingRows } from '../bodyWords';
import { goTo } from '../guide/goTo';
import { YourWaySection } from '../YourWay';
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
  const inspired = useBuilder((s) => Boolean(s.build.inspiredBy));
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
        {/* D-11: no "margin" line; assembly, testing and the made-to-order work are one plain line */}
        <li className="bag-row"><span>Build, test and support</span><span className="num">{usd(price.assembly + (price.margin ?? 0))}</span></li>
      </ul>
      <div className="bag-total">
        <span className="bag-total-label">Estimated total</span>
        <span className="bag-total-amount num">{usd(price.total)}</span>
      </div>
      <p className="bag-note">{ESTIMATE_NOTE}</p>
      {inspired && <p className="bag-note origin-price-note">{ESTIMATE_ORIGIN_NOTE}</p>}
      <CompareList price={price} />
    </div>
  );
}

/**
 * UI16 (D-9): ONE "Save and share" card (Apple bag): save a picture, copy the build code, load one, and a proper
 * Start over with a confirm step in red. The estimate is said once, under the headline.
 */
function SaveAndShare() {
  const canSave = useCanSavePicture();
  const base = useBuilder((s) => s.build.base);
  const [confirming, setConfirming] = useState(false);
  const startOver = () => {
    const s = useBuilder.getState();
    s.newBuild(base);
    setConfirming(false);
    useUi.getState().setLoadNotes([]);
    s.setStep('base');
    showUndoToast('Started over');
  };
  return (
    <section className="share-card" aria-label="Save and share">
      <h3 className="share-title">Save and share</h3>
      <p className="share-text">Your whole design fits in a piece of text, the build code. Copy it to open this design again later, here or on another device.</p>
      <div className="pill-row">
        {canSave && <button type="button" className="btn btn-small btn-fill" onClick={savePicture}>Save picture</button>}
        <button type="button" className="btn btn-small btn-fill" onClick={copyBuildCode}><IconCopy size={15} />Copy build code</button>
        <button type="button" className="btn btn-small btn-fill" onClick={() => useUi.getState().setLoadOpen(true)}>Load a code</button>
      </div>
      <LoadNotes />
      <div className="share-foot">
        {confirming ? (
          <div className="moment-confirm" role="alertdialog" aria-label="Start over">
            <p className="moment-confirm-text">Start over with a fresh {base}? This build goes away. You can undo it straight afterwards.</p>
            <div className="pill-row">
              <button type="button" className="btn btn-small btn-fill" onClick={() => setConfirming(false)}>Keep my build</button>
              <button type="button" className="btn btn-small btn-danger" onClick={startOver}>Start over</button>
            </div>
          </div>
        ) : (
          <button type="button" className="btn btn-small btn-danger-quiet share-reset" onClick={() => setConfirming(true)}>Start over…</button>
        )}
      </div>
    </section>
  );
}

/** UI16 (D-9): when every essential is in place and nothing needs a look, one line ("9 of 9 essentials") that opens. */
function CheckSummary() {
  const verdict = useCheck();
  const [open, setOpen] = useState(false);
  const clean = verdict.issues.length === 0 && verdict.done === verdict.total;
  if (clean && !open) {
    return (
      <button type="button" className="check-done" aria-expanded={false} onClick={() => setOpen(true)}>
        <span className="check-mark" data-done="true"><span><IconCheck size={14} /></span></span>
        <span className="check-done-text">{verdict.total} of {verdict.total} essentials in place</span>
        <span className="count">Show</span>
        <IconChevronDown size={16} className="chev" />
      </button>
    );
  }
  return (
    <>
      <IssueList verdict={verdict} />
      <Essentials verdict={verdict} />
      {clean && <button type="button" className="link" onClick={() => setOpen(false)}>Hide</button>}
    </>
  );
}

const BASE_NAMES: Record<string, string> = { controller: 'Controller', player: 'Player', mixer: 'Mixer', turntable: 'Turntable', addon: 'Add-on' };
const POWER_NAMES: Record<string, string> = { 'usb-bus': 'USB bus power', 'dc-adapter': 'DC adapter', 'internal-psu': 'Internal supply', battery: 'Built-in battery' };

export default function ReviewStep() {
  const resolved = useResolved();
  const verdict = useCheck();
  const price = usePrice();
  const focusModule = useBuilder((s) => s.focusModule);
  const { build } = resolved;
  const { width, depth, height } = build.chassis;
  const counts = KIND_LABELS
    .map((k) => ({ ...k, n: resolved.primitives.filter((p) => p.prim.kind === k.kind).length }))
    .filter((k) => k.n > 0);

  const partCount = resolved.modules.length;
  const controlCount = resolved.primitives.length;
  // the title says what the build has become; a starting point that was changed is marked as edited
  const what = describeBuild(resolved);
  const edited = useMemo(() => Boolean(build.templateId) && !isUntouched(build), [build]);

  return (
    <>
      <div className="bag-hero num">
        <p className="eyebrow review-kind">{what.label || BASE_NAMES[build.base] || 'Custom build'}{what.summary ? ` · ${what.summary}` : ''}</p>
        <p className="review-name">{build.name}{edited && <span className="review-edited"> (edited)</span>}</p>
        <StepTitle
          lead={`Your build comes to ${usd(price.total)}.`}
          sub={`An estimate for a one-off, made-to-order build, not a quote: nothing is ordered or charged. Expect between ${usd(price.low)} and ${usd(price.high)}.`}
        />
        {build.inspiredBy && <p className="origin-price-note">{ESTIMATE_ORIGIN_NOTE}</p>}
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
          <dd className="stat-sub">{POWER_NAMES[build.system.power] ?? 'Power'}</dd>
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
        badge={<span className="count num review-check-words">{checkWords(verdict).line}</span>}
      >
        <CheckSummary />
      </Section>

      <YourWaySection />

      <Section title="On the back panel" hint="The sockets this build has. Change them in the Connect step.">
        <ul className="socket-chips" aria-label="Sockets">
          {socketSummary(build.system).map((t) => <li key={t} className="socket-chip num">{t}</li>)}
        </ul>
      </Section>

      <Section title="Price estimate" hint="Open a line to see what is in it.">
        <BagLines price={price} />
      </Section>

      {/* round 12 (R10-7): the body choices and the engravings by name, each one tap from its control in Build */}
      <Section title="Body" hint="The shell and how it stands. Tap a line to change it.">
        <ul className="review-list review-body">
          {bodyRows(build).map((row) => (
            <li key={row.group}>
              <button type="button" className="review-row" onClick={() => goTo({ chapter: 'body', param: row.param })}>
                <span>{row.title}</span>
                <span className="review-meta num">{row.value}</span>
              </button>
            </li>
          ))}
        </ul>
      </Section>

      <Section title="Engravings" badge={build.engravings.length ? <span className="count num">{build.engravings.length}</span> : undefined} hint={build.engravings.length ? 'Tap one to change its words, place or style.' : undefined}>
        {build.engravings.length > 0 ? (
          <ul className="review-list review-engravings">
            {engravingRows(build).map((row) => (
              <li key={row.id}>
                <button type="button" className="review-row" onClick={() => goTo({ chapter: 'engraving', moduleId: row.id })}>
                  <span className="review-engraving-title">{row.title}</span>
                  <span className="review-meta num">{row.meta}</span>
                </button>
              </li>
            ))}
          </ul>
        ) : (
          <div className="review-empty">
            <p className="quiet-note">No engravings. Your name or a logo can go on the top, the walls or a jog.</p>
            <button type="button" className="btn btn-small btn-fill" onClick={() => goTo({ chapter: 'engraving' })}>Add an engraving</button>
          </div>
        )}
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

      <SaveAndShare />
    </>
  );
}
