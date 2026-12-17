import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../../core/store';
import type { Engraving } from '../../core/types';
import { Swatches, TextField } from '../controls/Inputs';
import { Field, Section } from '../controls/Section';
import { Slider } from '../controls/Slider';
import { Tiles } from '../controls/Tiles';
import type { TileOption } from '../controls/Tiles';
import { IconChevronDown, IconPlus, IconTrash } from '../icons';

const FONT_FACES: Record<Engraving['font'], string> = {
  sans: 'var(--font)',
  mono: 'ui-monospace, "SF Mono", Menlo, Consolas, monospace',
  serif: '"New York", Georgia, "Times New Roman", serif',
  script: '"Snell Roundhand", "Brush Script MT", "Segoe Script", cursive',
  stencil: '"Stencil", "Stencil Std", Impact, "Arial Narrow", sans-serif',
};

const FONTS: TileOption<Engraving['font']>[] = (
  [['sans', 'Sans'], ['mono', 'Mono'], ['serif', 'Serif'], ['script', 'Script'], ['stencil', 'Stencil']] as const
).map(([value, label]) => ({ value, label, labelStyle: { fontFamily: FONT_FACES[value], fontSize: 17 } }));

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
  return (
    <motion.li layout="position" className="module" data-selected={selected} initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, height: 0 }}>
      <div className="module-row">
        <button type="button" className="module-main" aria-expanded={selected} onClick={() => a.selectEngraving(selected ? null : id)}>
          <span className="module-text">
            <span className="module-name" style={{ fontFamily: FONT_FACES[engraving.font] }}>{engraving.text || 'Empty engraving'}</span>
            <span className="module-summary num">{engraving.style} · {engraving.size} mm</span>
          </span>
        </button>
        <div className="module-actions">
          <button type="button" className="icon-btn" data-danger aria-label="Delete engraving" title="Delete" onClick={() => a.removeEngraving(id)}><IconTrash size={16} /></button>
        </div>
        <IconChevronDown size={16} className="chev module-chev" data-open={selected} />
      </div>
      <AnimatePresence initial={false}>
        {selected && (
          <motion.div className="module-inspector" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
            <div className="inspector">
              <Field label="Text"><TextField label="Engraving text" value={engraving.text} max={40} placeholder="Your name" onChange={(v, t) => set({ text: v }, t)} /></Field>
              <Field label="Font"><Tiles label="Font" options={FONTS} value={engraving.font} onChange={(v) => set({ font: v })} columns={5} /></Field>
              <Field label="Style"><Tiles label="Style" options={STYLES} value={engraving.style} onChange={(v) => set({ style: v })} columns={3} /></Field>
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

export default function EngraveStep() {
  const engravings = useBuilder((s) => s.build.engravings);
  const selectedId = useBuilder((s) => s.selectedEngravingId);
  const jogId = useBuilder((s) => s.build.modules.find((m) => m.type === 'jog')?.id);
  const a = useBuilder.getState();
  return (
    <>
      <div className="step-intro">
        <h2 className="step-title">Sign your work</h2>
        <p className="step-sub">Add a name, a logo line or a message anywhere on the faceplate.</p>
      </div>

      <Section title="Engravings">
        {engravings.length === 0 && <p className="quiet-note">No engravings yet.</p>}
        <ul className="module-list">
          <AnimatePresence initial={false}>
            {engravings.map((e) => <EngravingCard key={e.id} engraving={e} selected={e.id === selectedId} />)}
          </AnimatePresence>
        </ul>
        <button type="button" className="btn btn-primary btn-block" onClick={() => a.addEngraving()}><IconPlus size={16} />Add an engraving</button>
      </Section>

      <div className="note-card">
        <p>Want your name on the platter? Open a jog wheel and use Platter engraving.</p>
        {jogId && (
          <button type="button" className="btn btn-small btn-tint" onClick={() => { a.setStep('layout'); a.focusModule(jogId); }}>Open jog wheel</button>
        )}
      </div>
    </>
  );
}
