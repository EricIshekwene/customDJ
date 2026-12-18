import { useDeferredValue, useEffect, useId, useMemo, useState } from 'react';
import { MAX_CHANNELS, MAX_DECKS } from '../core/defaults';
import { useBuilder } from '../core/store';
import type { Build, Capability, ParamDef, ParamValue, ResolvedModule } from '../core/types';
import { stageHandles } from '../three/shared';
import { useTools } from './command/state';
import { GroupTabs, editorGroups } from './controls/Grouped';
import { Dropdown, SlotPicker, Stepper, Swatches, Switch, TextField } from './controls/Inputs';
import { optionArt } from './controls/optionArt';
import { Field } from './controls/Section';
import { focusStage } from './guide/focus';
import { singleDeck } from './guide/flows';
import { Slider } from './controls/Slider';
import { Tiles } from './controls/Tiles';
import { IconClose, IconRotate, IconTrash } from './icons';
import { MoreButton } from './menu/MoreButton';
import { YourWayList } from './YourWay';
import { overridesOn } from './links';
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

/** Longest text a part option takes when the catalog gives no limit of its own. */
const TEXT_MAX: Record<string, number> = { displayText: 12, labelText: 16 };

function ParamInner({ def, value, prices, art, onChange }: {
  def: ParamDef; value: ParamValue; prices: Map<string, number>; art: boolean; onChange(v: ParamValue, transient: boolean): void;
}) {
  switch (def.type) {
    case 'select': {
      const all = def.options ?? [];
      const options = all.map((o, i) => {
        const d = prices.get(`${def.key}=${o.value}`);
        const withArt = art && all.length <= 10 ? { ...o, hint: undefined, preview: <span className="option-art">{optionArt(def.key, o.value, i, all.length)}</span> } : o;
        return d ? { ...withArt, meta: `${deltaText(d)} est.` } : withArt;
      });
      const chosen = all.find((o) => o.value === String(value));
      const tiles = options.length <= 6 || (art && options.length <= 10);
      return (
        <Field label={def.label} help={art && chosen?.hint ? `${def.help ? `${def.help} ` : ''}${chosen.label}: ${chosen.hint}` : def.help}>
          {tiles
            ? <Tiles label={def.label} options={options} value={String(value)} onChange={(v) => onChange(v, false)} columns={art ? 3 : options.length === 3 || options.length > 4 ? 3 : 2} />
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
          <TextField label={def.label} value={String(value)} max={TEXT_MAX[def.key] ?? (def.max && def.max <= 64 ? def.max : 32)} placeholder="Type here" engravable onChange={onChange} />
        </Field>
      );
  }
}

/** One option of a part. `data-param` lets search point at it; `art` draws picture tiles for its choices. */
function ParamControl(props: {
  def: ParamDef; value: ParamValue; prices: Map<string, number>; art?: boolean; onChange(v: ParamValue, transient: boolean): void;
}) {
  return <div className="param" data-param={props.def.key} data-kind={props.def.type}><ParamInner {...props} art={Boolean(props.art)} /></div>;
}

/** capabilities that belong to one mixer channel (the same list resolveBuild routes by) */
const CHANNEL_CAPS: ReadonlySet<Capability> = new Set<Capability>([
  'mix.channelFader', 'mix.trim', 'mix.eq', 'mix.filter', 'mix.cue', 'mix.meter', 'mix.fxAssign', 'mix.crossfaderAssign',
]);
/** module types whose layout is never flipped, so a "Mirrored" switch would do nothing */
const NEVER_MIRRORED: ReadonlySet<string> = new Set(['tempo', 'pads', 'deck-display', 'browse', 'main-display']);

/** Sections whose subject is the middle of a wheel: the camera looks straight down at it. */
const TOP_DOWN = /centre|center|display|label/i;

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
  // gear with one implicit deck (a turntable, an add-on, a one-deck player): nothing is keyed to decks
  const deckCount = useMemo(() => new Set(build.modules.filter((m) => m.deck !== undefined).map((m) => m.deck)).size, [build.modules]);
  const oneDeck = singleDeck(build.base, deckCount);
  const askDeck = needsDeck && !oneDeck;

  // a long list of options is a tabbed editor: one section at a time, picture tiles for the choices
  const uid = useId();
  const layout = useMemo(() => editorGroups(shown), [shown.map((p) => `${p.key}:${p.group}`).join(',')]); // eslint-disable-line react-hooks/exhaustive-deps
  const [picked, setPicked] = useState<{ id: string; group: string } | null>(null);
  const tab = layout.tabs ? (picked && picked.id === id && layout.groups.some((g) => g.group === picked.group) ? picked.group : layout.groups[0].group) : '';
  const lookAt = (group: string) => {
    if (!layout.tabs) return;
    const down = TOP_DOWN.test(group);
    focusStage({ moduleIds: [id], pad: down ? 6 : 28, top: down } as Parameters<typeof focusStage>[0]);
    if (down) {
      // straight down at the centre of the wheel, once the flight has arrived
      const calm = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      window.setTimeout(() => {
        const c = stageHandles.controls as unknown as { rotatePolarTo?: (polar: number, animate: boolean) => unknown } | null;
        try { void c?.rotatePolarTo?.(0.06, !calm); } catch { /* the 3D view is not up */ }
      }, calm ? 220 : 980);
    }
  };
  const pickTab = (group: string) => { setPicked({ id, group }); lookAt(group); };
  // search pointed at one option of this part: open the section that holds it (advanced ones too)
  const want = useTools((t) => t.want);
  useEffect(() => {
    if (!want || (want.moduleId && want.moduleId !== id)) return;
    const p = visible.find((x) => x.key === want.param);
    if (!p) return;
    if (p.level === 'advanced' && !advanced) setShowAll(true);
    setPicked({ id, group: editorGroups(advanced || p.level === 'advanced' ? visible : shown).groups.find((g) => g.params.includes(p))?.group ?? p.group });
    if (TOP_DOWN.test(p.group)) lookAt(p.group);
  }, [want?.n, id]); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <div className="inspector">
      <header className="inspector-head">
        <div>
          <h3 className="inspector-title">{def.name}</h3>
          {!oneDeck && <p className="inspector-origin">From: {def.origin}</p>}
        </div>
        <div className="inspector-head-actions">
          {/* the same menu as a right-click on the part: duplicate, move to a wall, engrave, nudge, delete */}
          <MoreButton target={{ kind: 'part', id }} name={def.name} />
          <button type="button" className="icon-btn" aria-label={`Close ${def.name} options`} title="Close" onClick={() => a.select(null)}><IconClose size={16} /></button>
        </div>
      </header>
      {(askDeck || needsChannel) && showAssign && (
        <div className="inspector-group inspector-assign">
          {askDeck && (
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
      {layout.tabs && <GroupTabs id={uid} groups={layout.groups} value={tab} onChange={pickTab} />}
      {layout.groups.filter((g) => !layout.tabs || g.group === tab).map((g) => (
        <div
          key={g.group} className={layout.tabs ? 'inspector-group group-panel' : 'inspector-group'} data-group={g.group}
          {...(layout.tabs ? { role: 'tabpanel', id: `${uid}-panel`, 'aria-labelledby': `${uid}-tab-${g.group}` } : {})}
        >
          {!layout.tabs && <h4 className="group-title">{g.group}</h4>}
          {g.params.map((p) => (
            <ParamControl key={p.key} def={p} value={params[p.key] ?? p.default} prices={prices} art={layout.tabs} onChange={(v, t) => a.setModuleParam(id, p.key, v, t)} />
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

      {/* UI14: links this part was kept out of, its own way (Advanced mode; YourWayList shows nothing in Simple) */}
      {advanced && overridesOn(build, id).length > 0 && (
        <div className="inspector-group inspector-yourway">
          <h4 className="group-title">Set your way</h4>
          <YourWayList part={id} />
        </div>
      )}

      <div className="inspector-actions">
        {advanced && <button type="button" className="btn btn-small btn-fill btn-block" onClick={() => a.resetModuleParams(id)}>Reset options</button>}
        <button type="button" className="btn btn-small btn-danger btn-block" onClick={() => removeWithToast(id)}>
          <IconTrash size={14} />Remove component
        </button>
      </div>
    </div>
  );
}
