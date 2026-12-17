import { useBuilder, usePrice, useResolved, useVerdict } from '../../core/store';
import type { PrimitiveKind } from '../../core/types';
import { IssueList } from '../BuildCheck';
import { Section } from '../controls/Section';
import { ESTIMATE_NOTE, PriceBreakdownView } from '../PriceTicker';
import { usd } from '../uiState';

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

const BASE_NAMES = { controller: 'Controller', player: 'Player', mixer: 'Mixer' } as const;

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

  return (
    <>
      <div className="hero-card">
        <p className="hero-eyebrow">{BASE_NAMES[build.base]}</p>
        <h2 className="hero-name">{build.name}</h2>
        <p className="hero-price num">{usd(price.total)} <span>estimated</span></p>
        <dl className="hero-facts">
          <div><dt>Size</dt><dd className="num">{Math.round(width)} × {Math.round(depth)} × {Math.round(height)} mm</dd></div>
          <div><dt>Weight</dt><dd className="num">{price.weightKg.toFixed(1)} kg</dd></div>
          <div><dt>Components</dt><dd className="num">{resolved.modules.length}</dd></div>
        </dl>
        {counts.length > 0 && (
          <ul className="hero-counts">
            {counts.map((k) => <li key={k.kind}><span className="num">{k.n}</span> {k.n === 1 ? k.one : k.many}</li>)}
          </ul>
        )}
      </div>

      <Section title="Build check"><IssueList verdict={verdict} /></Section>

      <Section title="Price estimate"><PriceBreakdownView price={price} /></Section>

      <Section title="Components">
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

      <p className="disclaimer">{ESTIMATE_NOTE} Prices, weight and power are rough figures for a one-off, made-to-order build.</p>
    </>
  );
}
