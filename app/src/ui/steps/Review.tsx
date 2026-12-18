import { useMemo, useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder, usePrice, useResolved } from '../../core/store';
import type { PriceBreakdown, PriceLine, PrimitiveKind } from '../../core/types';
import { describeBuild } from '../../core/describe';
import { useCheck } from '../check';
import { useCanSavePicture } from '../savePicture';
import { Essentials, IssueList, checkWords } from '../BuildCheck';
import { ESTIMATE_ORIGIN_NOTE } from '../library/format';
import { socketSummary } from '../ports';
import { Section, StepTitle } from '../controls/Section';
import { IconChevronDown, IconCopy } from '../icons';
import { CompareList, ESTIMATE_NOTE } from '../PriceTicker';
import { showUndoToast } from '../Toast';
import { isUntouched } from './Base';
import { missingArtNotes, parseBuildCode } from '../buildCode';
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
        <li className="bag-row"><span>Assembly and test</span><span className="num">{usd(price.assembly)}</span></li>
        <li className="bag-row"><span>Made-to-order margin</span><span className="num">{usd(price.margin)}</span></li>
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
 * The end of the flow: something to keep, and a plain line about what happens next (nothing, yet).
 * "Save picture" is the main button at the foot of the panel; when the 3D view cannot make one it is left out.
 */
function Finish() {
  const canSave = useCanSavePicture();
  return (
    <section className="finish" aria-label="Keep your design">
      <h3 className="finish-title">Keep your design</h3>
      <p className="finish-text">{canSave
        ? 'Save a picture to show around with the button below, or copy the build code to open this design again later.'
        : 'Copy the build code to open this design again later.'}</p>
      <div className="pill-row">
        <button type="button" className="btn btn-small btn-fill" onClick={copyBuildCode}><IconCopy size={15} />Copy build code</button>
      </div>
      <p className="finish-note">This is a design preview. Nothing is ordered and nothing is charged. Every price here is an estimate.</p>
    </section>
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
  const [changes, setChanges] = useState<string[]>([]);
  const close = () => { setOpen(false); setText(''); setError(''); };
  const load = () => {
    const result = parseBuildCode(text);
    if (!result.ok) { setError(result.message); return; }
    const before = useBuilder.getState().build;
    // the store says what it had to change to make the build safe: as the returned list, or in `loadNotes`
    const returned: unknown = useBuilder.getState().loadBuild(result.build);
    const state = useBuilder.getState();
    const reported: unknown = Array.isArray(returned) ? returned : state.loadNotes;
    const notes = [...new Set(Array.isArray(reported) ? reported.filter((n): n is string => typeof n === 'string' && n.trim().length > 0) : [])];
    if (state.build === before) { setError(notes[0] ?? 'This code could not be opened. Copy the whole code and paste it again.'); return; }
    setChanges(notes);
    close();
    // round 11: a picture this device does not have shows the plain skin or the text, and says where to pick it again
    void missingArtNotes(useBuilder.getState().build).then((art) => { if (art.length) setChanges((c) => [...new Set([...c, ...art])]); });
    showToast(notes.length
      ? `Build loaded with ${notes.length} ${notes.length === 1 ? 'change' : 'changes'} to make it fit. See the notes on this page. Undo brings back the one you had.`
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
          <p className="load-changes-title">The code had values the builder does not allow. This is what was changed to fit:</p>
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
          sub={`This is an estimate, not a quote. Expect between ${usd(price.low)} and ${usd(price.high)}.`}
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
        <IssueList verdict={verdict} />
        <Essentials verdict={verdict} />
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

      <Finish />

      <BuildCode />

      <p className="disclaimer">{ESTIMATE_NOTE} Prices, weight and power are rough figures for a one-off, made-to-order build.</p>
    </>
  );
}
