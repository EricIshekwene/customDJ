import { useEffect, useMemo, useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder, usePrice, useResolved, useVerdict } from '../../core/store';
import type { PriceBreakdown, PriceLine, PrimitiveKind } from '../../core/types';
import { MAX_CHANNELS, MAX_DECKS } from '../../core/defaults';
import { describeBuild } from '../../core/describe';
import type { Build } from '../../core/types';
import { stageHandles } from '../../three/shared';
import { IssueList } from '../BuildCheck';
import { Section, StepTitle } from '../controls/Section';
import { IconChevronDown, IconCopy } from '../icons';
import { CompareList, ESTIMATE_NOTE } from '../PriceTicker';
import { showUndoToast } from '../Toast';
import { isUntouched } from './Base';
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
      <CompareList price={price} />
    </div>
  );
}

/** What changed between the code that was pasted and the build that was loaded, in plain words. Empty when nothing did. */
function loadChanges(asked: Build, got: Build, reported: unknown): string[] {
  const notes: string[] = Array.isArray(reported) ? reported.filter((n): n is string => typeof n === 'string' && n.trim().length > 0) : [];
  if (notes.length > 0) return notes;
  const out: string[] = [];
  const size = (label: string, a: number, b: number) => { if (Math.round(a) !== Math.round(b)) out.push(`${label} ${Math.round(a).toLocaleString('en-US')} mm became ${Math.round(b)} mm`); };
  size('Width', asked.chassis.width, got.chassis.width);
  size('Depth', asked.chassis.depth, got.chassis.depth);
  size('Height', asked.chassis.height, got.chassis.height);
  if (got.modules.length < asked.modules.length) out.push(`${asked.modules.length - got.modules.length} of ${asked.modules.length} parts were left out`);
  const high = (list: Build['modules'], key: 'deck' | 'channel', max: number) => list.filter((m) => (m[key] ?? 1) > max).length;
  const decks = high(asked.modules, 'deck', MAX_DECKS) - high(got.modules, 'deck', MAX_DECKS);
  if (decks > 0) out.push(`${decks} ${decks === 1 ? 'part was' : 'parts were'} moved to deck ${MAX_DECKS} or lower`);
  const channels = high(asked.modules, 'channel', MAX_CHANNELS) - high(got.modules, 'channel', MAX_CHANNELS);
  if (channels > 0) out.push(`${channels} ${channels === 1 ? 'part was' : 'parts were'} moved to channel ${MAX_CHANNELS} or lower`);
  if (got.engravings.length < asked.engravings.length) out.push(`${asked.engravings.length - got.engravings.length} engravings were left out`);
  return out;
}

/** Downloads a PNG of the model as it looks right now. Returns false when the stage could not make one. */
function savePicture(name: string): boolean {
  try {
    const url = stageHandles.snapshot?.();
    if (!url || !url.startsWith('data:image')) return false;
    const a = document.createElement('a');
    a.href = url;
    a.download = `${name.trim().replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '').toLowerCase() || 'my-build'}.png`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    return true;
  } catch {
    return false;
  }
}

/** The end of the flow: something to keep, and a plain line about what happens next (nothing, yet). */
function Finish({ name }: { name: string }) {
  const showToast = useUi((s) => s.showToast);
  // the stage sets its snapshot handle once the 3D view is up: look again for a moment if it is not there yet
  const [canSave, setCanSave] = useState(() => typeof stageHandles.snapshot === 'function');
  useEffect(() => {
    if (canSave) return;
    const t = window.setInterval(() => { if (typeof stageHandles.snapshot === 'function') setCanSave(true); }, 500);
    return () => window.clearInterval(t);
  }, [canSave]);
  return (
    <section className="finish" aria-label="Keep your design">
      <h3 className="finish-title">Keep your design</h3>
      <p className="finish-text">Save a picture to show around, or copy the build code to open this design again later.</p>
      <div className="pill-row">
        {canSave && (
          <button type="button" className="btn btn-small btn-fill" onClick={() => showToast(savePicture(name) ? 'Picture saved to your downloads' : 'Could not make the picture. Try again in a moment.')}>
            <IconPicture />Save picture
          </button>
        )}
        <button type="button" className="btn btn-small btn-fill" onClick={copyBuildCode}><IconCopy size={15} />Copy build code</button>
      </div>
      <p className="finish-note">This is a design preview. Nothing is ordered and nothing is charged. Every price here is an estimate.</p>
    </section>
  );
}
const IconPicture = () => (
  <svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <rect x="3" y="4.500" width="14" height="11" rx="2" /><circle cx="7.500" cy="8.500" r="1.250" /><path d="m4 14 3.500-3 2.500 2 3-3.500 3.500 4" />
  </svg>
);

/** "Need a moment?" Copy the build as text, or paste one back in. The textarea opens inline, nothing leaves the page. */
function BuildCode() {
  const showToast = useUi((s) => s.showToast);
  const base = useBuilder((s) => s.build.base);
  const [open, setOpen] = useState(false);
  const [text, setText] = useState('');
  const [error, setError] = useState('');
  const [confirming, setConfirming] = useState(false);
  const [changes, setChanges] = useState<string[]>([]);
  const close = () => { setOpen(false); setText(''); setError(''); };
  const load = () => {
    const result = parseBuildCode(text);
    if (!result.ok) { setError(result.message); return; }
    const before = useBuilder.getState().build;
    const reported: unknown = useBuilder.getState().loadBuild(result.build);
    const got = useBuilder.getState().build;
    if (got === before) { setError('This code could not be opened. Copy the whole code and paste it again.'); return; }
    const notes = loadChanges(result.build, got, reported);
    setChanges(notes);
    close();
    showToast(notes.length
      ? `Build loaded. ${notes.length} ${notes.length === 1 ? 'value was' : 'values were'} out of range and changed to fit. Undo brings back the one you had.`
      : 'Build loaded. Undo brings back the one you had.');
  };
  const startOver = () => {
    const s = useBuilder.getState();
    s.newBuild(base);
    setConfirming(false);
    setChanges([]);
    s.setStep('base');
    showUndoToast('Started over');
  };
  return (
    <section className="moment" aria-label="Build code">
      <h3 className="moment-title">Need a moment?</h3>
      <p className="moment-text">Your whole design fits in a piece of text, the build code. Load one here to pick up where you left off.</p>
      <div className="pill-row">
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
      {changes.length > 0 && (
        <div className="load-changes" role="status">
          <p className="load-changes-title">The code had values outside what the builder allows. They were changed to fit:</p>
          <ul>{changes.map((c) => <li key={c}>{c}</li>)}</ul>
          <button type="button" className="link" onClick={() => setChanges([])}>Got it</button>
        </div>
      )}
      <div className="moment-foot">
        {confirming ? (
          <div className="moment-confirm" role="alertdialog" aria-label="Start over">
            <p className="moment-confirm-text">Start over with a fresh {base}? You can undo it afterwards.</p>
            <div className="pill-row">
              <button type="button" className="btn btn-small btn-fill" onClick={() => setConfirming(false)}>Keep my build</button>
              <button type="button" className="btn btn-small btn-danger" onClick={startOver}>Start over</button>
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
  const toFix = verdict.errors + verdict.warnings;
  const suggestions = verdict.issues.length - toFix;
  const checkBadge = toFix > 0 ? `${toFix} to fix` : suggestions > 0 ? `${suggestions} suggestion${suggestions === 1 ? '' : 's'}` : 'All clear';
  // the title says what the build has become; a starting point that was changed is marked as edited
  const what = describeBuild(resolved);
  const edited = useMemo(() => Boolean(build.templateId) && !isUntouched(build), [build]);

  return (
    <>
      <div className="bag-hero num">
        <p className="eyebrow review-kind">{what.label || BASE_NAMES[build.base]}{what.summary ? ` · ${what.summary}` : ''}</p>
        <p className="review-name">{build.name}{edited && <span className="review-edited"> (edited)</span>}</p>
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
        badge={<span className="count num">{checkBadge}</span>}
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

      <Finish name={build.name} />

      <BuildCode />

      <p className="disclaimer">{ESTIMATE_NOTE} Prices, weight and power are rough figures for a one-off, made-to-order build.</p>
    </>
  );
}
