import { useDeferredValue, useMemo, useState } from 'react';
import { MAX_CHANNELS, MAX_DECKS } from '../core/defaults';
import { useBuilder } from '../core/store';
import type { Build, Capability, ParamDef, ParamValue, ResolvedModule } from '../core/types';
import { Dropdown, SlotPicker, Stepper, Swatches, Switch, TextField } from './controls/Inputs';
import { Field } from './controls/Section';
import { Slider } from './controls/Slider';
import { Tiles } from './controls/Tiles';
import { IconClose, IconRotate, IconTrash } from './icons';
import { deltaText, estimateOf, removeWithToast } from './Toast';

/** What each choice of a part's options would do to the estimate, keyed `${param}=${value}`. Only real moves are kept. */
function optionPrices(build: Build, moduleId: string, params: ParamDef[]): Map<string, number> {
  const out = new Map<string, number>();
  const now = estimateOf(build);
  const withParam = (key: string, value: ParamValue): number => estimateOf({
    ...build, modules: build.modules.map((m) => (m.id === moduleId ? { ...m, params: { ...m.params, [key]: value } } : m)),
  });
  try {
    for (const p of params) {
      if (p.type === 'toggle') {
        // what the switch adds while on, read from both sides so the note does not change when it is flipped
        const d = withParam(p.key, true) - withParam(p.key, false);
        if (Math.abs(d) >= 5) out.set(`${p.key}=on`, d);
      } else if (p.type === 'select' && (p.options?.length ?? 0) <= 6) {
        for (const o of p.options ?? []) {
          const d = withParam(p.key, o.value) - now;
          if (Math.abs(d) >= 5) out.set(`${p.key}=${o.value}`, d);
        }
      }
    }
  } catch { /* a price note is a nicety: never let it break the options */ }
  return out;
}

function ParamControl({ def, value, prices, onChange }: {
  def: ParamDef; value: ParamValue; prices: Map<string, number>; onChange(v: ParamValue, transient: boolean): void;
}) {
  switch (def.type) {
    case 'select': {
      const options = (def.options ?? []).map((o) => {
        const d = prices.get(`${def.key}=${o.value}`);
        return d ? { ...o, meta: `${deltaText(d)} est.` } : o;
      });
      return (
        <Field label={def.label} help={def.help}>
          {options.length <= 6
            ? <Tiles label={def.label} options={options} value={String(value)} onChange={(v) => onChange(v, false)} columns={options.length === 3 || options.length > 4 ? 3 : 2} />
            : <Dropdown label={def.label} options={options} value={String(value)} onChange={(v) => onChange(v, false)} />}
        </Field>
      );
    }
    case 'range':
      return (
        <Slider
          label={def.label} help={def.help} value={Number(value)} min={def.min ?? 0} max={def.max ?? 100}
          step={def.step ?? 1} unit={def.unit} onChange={onChange}
        />
      );
    case 'toggle':
      return (
        <Field label={def.label} help={def.help} inline tag={prices.has(`${def.key}=on`) ? `${deltaText(prices.get(`${def.key}=on`)!)} est.` : undefined}>
          <Switch label={def.label} checked={Boolean(value)} onChange={(v) => onChange(v, false)} />
        </Field>
      );
    case 'color':
      return (
        <Field label={def.label} help={def.help}>
          <Swatches label={def.label} value={String(value)} allowDefault onChange={onChange} />
        </Field>
      );
    case 'text':
      return (
        <Field label={def.label} help={def.help}>
          <TextField label={def.label} value={String(value)} max={32} placeholder="Type here" engravable onChange={onChange} />
        </Field>
      );
  }
}

/** capabilities that belong to one mixer channel (the same list resolveBuild routes by) */
const CHANNEL_CAPS: ReadonlySet<Capability> = new Set<Capability>([
  'mix.channelFader', 'mix.trim', 'mix.eq', 'mix.filter', 'mix.cue', 'mix.meter', 'mix.fxAssign', 'mix.crossfaderAssign',
]);
/** module types whose layout is never flipped, so a "Mirrored" switch would do nothing */
const NEVER_MIRRORED: ReadonlySet<string> = new Set(['tempo', 'pads', 'deck-display', 'browse', 'main-display']);

function groupParams(params: ParamDef[]): Array<{ group: string; params: ParamDef[] }> {
  const groups: Array<{ group: string; params: ParamDef[] }> = [];
  for (const p of params) {
    const g = groups.find((x) => x.group === p.group);
    if (g) g.params.push(p); else groups.push({ group: p.group, params: [p] });
  }
  return groups;
}

/** Every option of one placed component, rendered from its ModuleDef. */
export default function Inspector({ module }: { module: ResolvedModule }) {
  const mode = useBuilder((s) => s.mode);
  const chassis = useBuilder((s) => s.build.chassis);
  const [showAll, setShowAll] = useState(false);
  const a = useBuilder.getState();
  const { placed, def, params } = module;
  const id = placed.id;
  const advanced = mode === 'advanced';

  const visible = def.params.filter((p) => !p.visibleIf || p.visibleIf.in.includes(params[p.visibleIf.key]));
  const hidden = advanced ? 0 : visible.filter((p) => p.level === 'advanced').length;
  const shown = advanced || showAll ? visible : visible.filter((p) => p.level === 'basic');
  // A control counts for a deck / channel when what it currently provides belongs to one, whatever the
  // def's scope is: a single button set to "Play" is a deck control, set to "Master level" it is not.
  const single = def.category === 'single';
  const provides = module.layout.provides;
  const needsDeck = def.scope === 'deck' || provides.some((c) => c.startsWith('deck.'));
  const needsChannel = def.scope === 'channel' || provides.some((c) => CHANNEL_CAPS.has(c));
  // the deck or channel a part belongs to is a basic choice: it sits at the top in Simple and in Advanced
  const showAssign = needsDeck || needsChannel;
  const build = useBuilder((s) => s.build);
  const calm = useDeferredValue(build);
  const prices = useMemo(() => optionPrices(calm, id, shown), [calm, id, shown.map((p) => p.key).join(',')]); // eslint-disable-line react-hooks/exhaustive-deps
  const usedDecks = useMemo(() => new Set(build.modules.filter((m) => m.type === def.type && m.id !== id).map((m) => m.deck ?? 1)), [build.modules, def.type, id]);
  const usedChannels = useMemo(() => new Set(build.modules.filter((m) => m.type === def.type && m.id !== id).map((m) => m.channel ?? 1)), [build.modules, def.type, id]);
  const motorized = def.type === 'jog' && Boolean(params.motorized);
  const showMirror = def.scope === 'deck' && !single && !NEVER_MIRRORED.has(def.type);

  return (
    <div className="inspector">
      <header className="inspector-head">
        <div>
          <h3 className="inspector-title">{def.name}</h3>
          <p className="inspector-origin">From: {def.origin}</p>
        </div>
        <button type="button" className="icon-btn" aria-label={`Close ${def.name} options`} title="Close" onClick={() => a.select(null)}><IconClose size={16} /></button>
      </header>
      {showAssign && (
        <div className="inspector-group inspector-assign">
          {needsDeck && (
            <Field label="Deck" help={single ? 'Which deck this control belongs to.' : `Which deck this part plays. Up to ${MAX_DECKS} decks.`}>
              <SlotPicker label="Deck" max={MAX_DECKS} value={placed.deck ?? 1} used={def.unique ? usedDecks : undefined} onChange={(v) => a.setModuleAssign(id, { deck: v })} />
            </Field>
          )}
          {needsChannel && (
            <Field label="Mixer channel" help={single ? 'Which mixer channel this control belongs to.' : `Which mixer channel this part controls. Up to ${MAX_CHANNELS} channels.`}>
              <SlotPicker label="Mixer channel" max={MAX_CHANNELS} value={placed.channel ?? 1} used={def.unique ? usedChannels : undefined} onChange={(v) => a.setModuleAssign(id, { channel: v })} />
            </Field>
          )}
        </div>
      )}
      {groupParams(shown).map((g) => (
        <div key={g.group} className="inspector-group">
          <h4 className="group-title">{g.group}</h4>
          {g.params.map((p) => (
            <ParamControl key={p.key} def={p} value={params[p.key] ?? p.default} prices={prices} onChange={(v, t) => a.setModuleParam(id, p.key, v, t)} />
          ))}
          {motorized && g.params.some((p) => p.key === 'motorized') && (
            <p className="quiet-note">A motorized platter always has a vinyl top, so the top surface choice is hidden while this is on.</p>
          )}
        </div>
      ))}
      {shown.length === 0 && <p className="quiet-note">This component has no options to tune.</p>}
      {hidden > 0 && (
        <button type="button" className="link" onClick={() => setShowAll(!showAll)}>
          {showAll ? 'Hide advanced options' : `Show advanced options (${hidden})`}
        </button>
      )}

      {advanced && (
        <div className="inspector-group">
          <h4 className="group-title">Placement</h4>
          {showMirror && (
            <Field label="Mirrored" help="Flip the layout left to right, as on right-hand decks." inline>
              <Switch label="Mirrored" checked={Boolean(placed.mirrored)} onChange={(v) => a.setModuleAssign(id, { mirrored: v })} />
            </Field>
          )}
          <Field label="Position X" inline>
            <Stepper label="Position X" unit="mm" min={0} max={Math.round(chassis.width)} step={5} value={Math.round(placed.x)} onChange={(v) => a.moveModule(id, v, placed.y)} />
          </Field>
          <Field label="Position Y" inline>
            <Stepper label="Position Y" unit="mm" min={0} max={Math.round(chassis.depth)} step={5} value={Math.round(placed.y)} onChange={(v) => a.moveModule(id, placed.x, v)} />
          </Field>
          <Field label="Rotation" inline>
            <button type="button" className="btn btn-small btn-fill" onClick={() => a.rotateModule(id)}>
              <IconRotate size={14} /><span className="num">{placed.rot}°</span>
            </button>
          </Field>
        </div>
      )}

      <div className="inspector-actions">
        {advanced && <button type="button" className="btn btn-small btn-fill btn-block" onClick={() => a.resetModuleParams(id)}>Reset options</button>}
        <button type="button" className="btn btn-small btn-danger btn-block" onClick={() => removeWithToast(id, def.name)}>
          <IconTrash size={14} />Remove component
        </button>
      </div>
    </div>
  );
}
