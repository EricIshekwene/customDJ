import { useEffect, useMemo, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../../core/store';
import type { Engraving } from '../../core/types';
import { Swatches, Switch, TextField } from '../controls/Inputs';
import { Field, Section, StepTitle } from '../controls/Section';
import { Slider } from '../controls/Slider';
import { Tiles } from '../controls/Tiles';
import type { TileOption } from '../controls/Tiles';
import { IconChevronDown, IconPlus, IconTrash } from '../icons';
import { useEngraveFocus } from '../engraveFocus';
import { deltaText, estimateOf, removeEngravingWithToast } from '../Toast';
import { PlayLock } from '../PlayLock';
import { engravingSpots } from '../guide/Placement';
import { focusStage } from '../guide/focus';
import { useGuide } from '../guide/state';
import { useResolved, engravingFootprint } from '../../core/store';
import { useTapWord, capital } from '../pointerWords';
import { IconTarget } from '../icons';

const FONT_FACES: Record<Engraving['font'], string> = {
  sans: 'var(--font)',
  mono: 'ui-monospace, "SF Mono", Menlo, Consolas, monospace',
  serif: '"New York", Georgia, "Times New Roman", serif',
  script: '"Snell Roundhand", "Brush Script MT", "Segoe Script", cursive',
  stencil: '"Stencil", "Stencil Std", Impact, "Arial Narrow", sans-serif',
};

/** Font tiles show the face itself: a large "Aa" specimen above the name, both set in that font. */
const FONTS: TileOption<Engraving['font']>[] = (
  [['sans', 'Sans'], ['mono', 'Mono'], ['serif', 'Serif'], ['script', 'Script'], ['stencil', 'Stencil']] as const
).map(([value, label]) => ({
  value, label,
  preview: <span className="font-specimen" aria-hidden="true" style={{ fontFamily: FONT_FACES[value] }}>Aa</span>,
  labelStyle: { fontFamily: FONT_FACES[value] },
}));

const STYLE_NAMES: Record<Engraving['style'], string> = { engraved: 'Engraved', printed: 'Printed', inlay: 'Inlay' };

const STYLES: TileOption<Engraving['style']>[] = [
  { value: 'engraved', label: 'Engraved', hint: 'Cut into the surface' },
  { value: 'printed', label: 'Printed', hint: 'Silk-screen ink' },
  { value: 'inlay', label: 'Inlay', hint: 'Engraved, colour-filled' },
];

function EngravingCard({ engraving, selected }: { engraving: Engraving; selected: boolean }) {
  const chassis = useBuilder((s) => s.build.chassis);
  const a = useBuilder.getState();
  const id = engraving.id;
  const set = (patch: Partial<Engraving>, transient = false) => a.updateEngraving(id, patch, transient);
  // when the card opens (a new engraving, a press on the model, an issue): bring it into view, and put the cursor
  // in the text field while there is no text yet, because an empty engraving shows nothing on the model
  const cardRef = useRef<HTMLLIElement>(null);
  const isEmpty = engraving.text === '';
  const tap = useTapWord();
  const resolved = useResolved();
  // quick places, worked out from this layout (faceplate edges, and beside the platter or jog wheel)
  const spots = useMemo(() => {
    if (!selected) return [];
    const wheel = resolved.modules.find((m) => m.face === 'top' && (m.def.type === 'platter' || m.def.type === 'jog'));
    return engravingSpots(resolved.build, engraving, wheel ? { ...wheel.bounds, name: wheel.def.type === 'platter' ? 'platter' : 'jog wheel' } : null);
  }, [selected, resolved, engraving]);
  const moveTo = (x: number, y: number): void => {
    a.updateEngraving(id, { x, y });
    // a still close-up of where it went
    const box = engravingFootprint({ ...engraving, x, y });
    focusStage({ rect: box, face: 'top', pad: 55 });
  };
  useEffect(() => {
    if (!selected) return;
    const card = cardRef.current;
    if (isEmpty) card?.querySelector<HTMLInputElement>('.engrave-form input')?.focus({ preventScroll: true });
    const t = window.setTimeout(() => card?.scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 260);
    return () => window.clearTimeout(t);
    // only when the card opens: typing the first letter must not run this again
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selected]);
  return (
    <motion.li ref={cardRef} layout="position" className="module" data-selected={selected} initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, height: 0 }}>
      <div className="module-row">
        <button type="button" className="module-main" aria-expanded={selected} onClick={() => a.selectEngraving(selected ? null : id)}>
          <span className="module-icon engrave-glyph" aria-hidden="true" style={{ fontFamily: FONT_FACES[engraving.font] }}>Aa</span>
          <span className="module-text">
            <span className="module-name" style={{ fontFamily: FONT_FACES[engraving.font] }}>{engraving.text || 'Empty engraving'}</span>
            <span className="module-summary num">{STYLE_NAMES[engraving.style]} · {engraving.size} mm</span>
          </span>
          <span className="module-meta num">{engraving.text.length}/40</span>
        </button>
        <div className="module-actions engrave-actions">
          <button type="button" className="icon-btn" data-danger aria-label="Delete engraving" title="Delete" onClick={() => removeEngravingWithToast(id)}><IconTrash size={16} /></button>
        </div>
        <IconChevronDown size={16} className="chev module-chev" data-open={selected} />
      </div>
      <AnimatePresence initial={false}>
        {selected && (
          <motion.div className="module-inspector" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
            <div className="inspector engrave-form">
              <Field label="Text" help="Up to 40 letters, numbers and signs. Emoji cannot be engraved."><TextField label="Engraving text" value={engraving.text} max={40} placeholder="Your name" engravable onChange={(v, t) => set({ text: v }, t)} /></Field>
              <Field label="Font"><div className="font-tiles"><Tiles label="Font" options={FONTS} value={engraving.font} onChange={(v) => set({ font: v })} columns={5} /></div></Field>
              <Field label="Style"><div className="style-tiles"><Tiles label="Style" options={STYLES} value={engraving.style} onChange={(v) => set({ style: v })} columns={3} /></div></Field>
              <Field label="Place" help={`Drag it on the model, pick a spot, or ${tap} a new place.`}>
                <div className="spot-row">
                  <div className="spot-chips" role="group" aria-label="Quick places">
                    {spots.map((sp) => (
                      <button key={sp.id} type="button" className="chip" aria-pressed={Math.abs(engraving.x - sp.x) < 1 && Math.abs(engraving.y - sp.y) < 1} onClick={() => moveTo(sp.x, sp.y)}>{sp.label}</button>
                    ))}
                  </div>
                  <button type="button" className="btn btn-small btn-fill" onClick={() => useGuide.getState().setPlacing({ text: engraving.text, moveId: id })}><IconTarget size={15} />{capital(tap)} a new place</button>
                </div>
              </Field>
              <Slider label="Size" value={engraving.size} min={3} max={30} step={0.5} unit="mm" onChange={(v, t) => set({ size: v }, t)} />
              <Slider label="Rotation" value={engraving.rot} min={-180} max={180} step={1} unit="°" onChange={(v, t) => set({ rot: v }, t)} />
              <Slider label="Letter spacing" value={engraving.letterSpacing} min={0} max={0.6} step={0.01} unit="em" onChange={(v, t) => set({ letterSpacing: v }, t)} />
              <Slider label="Position X" value={Math.round(Math.min(engraving.x, chassis.width))} min={0} max={Math.round(chassis.width)} step={1} unit="mm" onChange={(v, t) => set({ x: v }, t)} />
              <Slider label="Position Y" value={Math.round(Math.min(engraving.y, chassis.depth))} min={0} max={Math.round(chassis.depth)} step={1} unit="mm" onChange={(v, t) => set({ y: v }, t)} />
              {engraving.style !== 'engraved' && (
                <Field label="Colour"><Swatches label="Engraving colour" value={engraving.color} onChange={(v, t) => set({ color: v }, t)} /></Field>
              )}
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </motion.li>
  );
}

const PLATTER_MAX = 32;

/** Text around the platter of each jog wheel, edited here so nobody has to hunt for it in a part's advanced options. */
function JogEngravings() {
  const modules = useBuilder((s) => s.build.modules);
  const jogs = useMemo(() => modules.filter((m) => m.type === 'jog').sort((a, b) => (a.deck ?? 1) - (b.deck ?? 1)), [modules]);
  const texts = jogs.map((j) => (typeof j.params.engraving === 'string' ? j.params.engraving : ''));
  const allSame = texts.every((t) => t === texts[0]);
  // one text for every wheel is the usual wish, so it starts on unless the wheels already differ
  const [together, setTogether] = useState(allSame);
  const a = useBuilder.getState();
  if (jogs.length === 0) return null;
  const many = jogs.length > 1;
  const all = many && together;
  const write = (ids: string[], text: string, transient: boolean) => { for (const id of ids) a.setModuleParam(id, 'engraving', text, transient); };
  const setAll = (on: boolean) => {
    setTogether(on);
    if (!on || allSame) return;
    // switching on copies the first text that is filled in to every wheel, as one undo step
    const text = texts.find((t) => t.trim()) ?? '';
    a.beginGesture();
    write(jogs.map((j) => j.id), text, true);
    a.endGesture();
  };
  return (
    <Section title="Jog wheels" hint="Text engraved around the platter. Up to 32 characters.">
      <div className="jog-engrave">
        {many && (
          <Field label="Apply to all jog wheels" help="One text on every platter." inline>
            <Switch label="Apply to all jog wheels" checked={together} onChange={setAll} />
          </Field>
        )}
        {all ? (
          <Field label={`All ${jogs.length} jog wheels`}>
            <TextField label="Platter engraving for all jog wheels" value={texts[0]} max={PLATTER_MAX} placeholder="Your name" engravable onChange={(v, t) => write(jogs.map((j) => j.id), v, t)} />
          </Field>
        ) : jogs.map((j, i) => (
          <Field key={j.id} label={`Deck ${j.deck ?? 1} jog wheel`}>
            <TextField label={`Platter engraving, deck ${j.deck ?? 1}`} value={texts[i]} max={PLATTER_MAX} placeholder="Your name" engravable onChange={(v, t) => write([j.id], v, t)} />
          </Field>
        ))}
      </div>
    </Section>
  );
}

export default function EngraveStep() {
  const engravings = useBuilder((s) => s.build.engravings);
  const selectedId = useBuilder((s) => s.selectedEngravingId);
  const build = useBuilder((s) => s.build);
  const a = useBuilder.getState();
  // One owner: the selected engraving in the build store decides which card is open. The focus store mirrors it
  // for the 3D stage (outline, camera, drag target), and is cleared once the step is left.
  const focusId = selectedId && engravings.some((e) => e.id === selectedId) ? selectedId : null;
  useEffect(() => { if (useEngraveFocus.getState().id !== focusId) useEngraveFocus.getState().set(focusId); }, [focusId]);
  useEffect(() => () => useEngraveFocus.getState().set(null), []);
  // The stage writes the engraving that was pressed on the model into the focus store. That is a request:
  // select it, and the mirror above then has nothing left to do, so the two never chase each other.
  useEffect(() => useEngraveFocus.subscribe((f) => {
    const s = useBuilder.getState();
    if (f.id && f.id !== s.selectedEngravingId && s.build.engravings.some((e) => e.id === f.id)) s.selectEngraving(f.id);
  }), []);
  // what one more engraving would add to the estimate, from the real engine
  const addPrice = useMemo(() => {
    try {
      const d = estimateOf({ ...build, engravings: [...build.engravings, { id: 'price-probe', text: 'YOUR NAME', x: 0, y: 0, size: 7, rot: 0, font: 'sans', style: 'engraved', color: '#e9e9ee', letterSpacing: 0.12 }] }) - estimateOf(build);
      return deltaText(d);
    } catch { return ''; }
  }, [build]);
  const placing = useGuide((s) => s.placing);
  const tap = useTapWord();
  // "Add an engraving" asks where: the stage waits for a tap. Leaving the step ends the wait.
  const startPlacing = (): void => { a.selectEngraving(null); useGuide.getState().setPlacing({ text: '' }); };
  useEffect(() => () => useGuide.getState().setPlacing(null), []);
  const priceNote = addPrice ? `Each engraving adds about ${addPrice} to the estimate, a little more for longer text.` : '';
  return (
    <PlayLock>
      <StepTitle lead="Engrave." tail="Sign your work." sub={`Add a name or a short message, then ${tap} the model where it should go.`} />

      <Section
        title="Engravings"
        badge={engravings.length > 0 ? <span className="count num">{engravings.length} added</span> : undefined}
      >
        <AnimatePresence initial={false}>
          {placing && (
            <motion.div key="placing" className="place-card" role="group" aria-label="Place the engraving" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, height: 0, marginBottom: 0, padding: 0 }}>
              <div>
                <p className="place-card-title">{placing.moveId ? 'Where should it move to?' : 'Where should it go?'}</p>
                <p className="place-card-text">{capital(tap)} the top of the model to put it there. You can drag it afterwards. Engravings go on the faceplate, not on the side walls.</p>
              </div>
              {!placing.moveId && (
                <Field label="Text" help="You can also type it after placing.">
                  <TextField label="Engraving text" value={placing.text} max={40} placeholder="Your name" engravable onChange={(v) => useGuide.getState().setPlacing({ ...placing, text: v })} />
                </Field>
              )}
              <div className="button-row">
                {!placing.moveId && <button type="button" className="btn btn-small btn-fill" onClick={() => { const text = placing.text; useGuide.getState().setPlacing(null); a.addEngraving({ text }); }}>Put it in a free spot</button>}
                <button type="button" className="btn btn-small btn-quiet" onClick={() => useGuide.getState().setPlacing(null)}>Cancel</button>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
        {engravings.length === 0 && !placing && (
          <div className="engrave-empty">
            <span className="engrave-empty-mark" aria-hidden="true">Aa</span>
            <p className="engrave-empty-title">No engravings yet.</p>
            <p className="engrave-empty-text">Put your name, a crew tag or a date on the faceplate. You choose the font, the size and exactly where it goes.</p>
            <button type="button" className="btn btn-primary" onClick={startPlacing}><IconPlus size={16} />Add an engraving{addPrice && <span className="btn-price num">{addPrice} est.</span>}</button>
          </div>
        )}
        <ul className="module-list">
          <AnimatePresence initial={false}>
            {engravings.map((e) => <EngravingCard key={e.id} engraving={e} selected={e.id === selectedId} />)}
          </AnimatePresence>
        </ul>
        {engravings.length > 0 && (
          <button type="button" className="btn btn-fill btn-block" onClick={startPlacing}><IconPlus size={16} />Add an engraving{addPrice && <span className="btn-price num">{addPrice} est.</span>}</button>
        )}
        {priceNote && <p className="option-price num">{priceNote}</p>}
      </Section>

      <JogEngravings />
    </PlayLock>
  );
}
