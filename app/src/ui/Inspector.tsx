import { useState } from 'react';
import { useBuilder } from '../core/store';
import type { Capability, ParamDef, ParamValue, ResolvedModule } from '../core/types';
import { Dropdown, Stepper, Swatches, Switch, TextField } from './controls/Inputs';
import { Field } from './controls/Section';
import { Slider } from './controls/Slider';
import { Tiles } from './controls/Tiles';
import { IconClose, IconRotate, IconTrash } from './icons';
import { removeComponent } from './uiState';

function ParamControl({ def, value, onChange }: {
  def: ParamDef; value: ParamValue; onChange(v: ParamValue, transient: boolean): void;
}) {
  switch (def.type) {
    case 'select': {
      const options = def.options ?? [];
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
        <Field label={def.label} help={def.help} inline>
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
          <TextField label={def.label} value={String(value)} max={32} placeholder="Type here" onChange={onChange} />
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
  const showAssign = (needsDeck || needsChannel) && (advanced || single);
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
      {groupParams(shown).map((g) => (
        <div key={g.group} className="inspector-group">
          <h4 className="group-title">{g.group}</h4>
          {g.params.map((p) => (
            <ParamControl key={p.key} def={p} value={params[p.key] ?? p.default} onChange={(v, t) => a.setModuleParam(id, p.key, v, t)} />
          ))}
        </div>
      ))}
      {shown.length === 0 && <p className="quiet-note">This component has no options to tune.</p>}
      {hidden > 0 && (
        <button type="button" className="link" onClick={() => setShowAll(!showAll)}>
          {showAll ? 'Hide advanced options' : `Show advanced options (${hidden})`}
        </button>
      )}

      {showAssign && (
        <div className="inspector-group">
          <h4 className="group-title">Assignment</h4>
          {needsDeck && (
            <Field label="Deck" help={single ? 'Which deck this control belongs to.' : undefined} inline>
              <Stepper label="Deck" min={1} max={4} value={placed.deck ?? 1} onChange={(v) => a.setModuleAssign(id, { deck: v })} />
            </Field>
          )}
          {needsChannel && (
            <Field label="Mixer channel" help={single ? 'Which mixer channel this control belongs to.' : undefined} inline>
              <Stepper label="Mixer channel" min={1} max={6} value={placed.channel ?? 1} onChange={(v) => a.setModuleAssign(id, { channel: v })} />
            </Field>
          )}
        </div>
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
        <button type="button" className="btn btn-small btn-danger btn-block" onClick={() => removeComponent(id)}>
          <IconTrash size={14} />Remove component
        </button>
      </div>
    </div>
  );
}
