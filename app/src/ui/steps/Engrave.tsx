import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder } from '../../core/store';
import type { Engraving } from '../../core/types';
import { Swatches, TextField } from '../controls/Inputs';
import { Field, Section, StepTitle } from '../controls/Section';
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
  return (
    <motion.li layout="position" className="module" data-selected={selected} initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, height: 0 }}>
      <div className="module-row">
        <button type="button" className="module-main" aria-expanded={selected} onClick={() => a.selectEngraving(selected ? null : id)}>
          <span className="module-icon engrave-glyph" aria-hidden="true" style={{ fontFamily: FONT_FACES[engraving.font] }}>Aa</span>
          <span className="module-text">
            <span className="module-name" style={{ fontFamily: FONT_FACES[engraving.font] }}>{engraving.text || 'Empty engraving'}</span>
            <span className="module-summary num">{STYLE_NAMES[engraving.style]} · {engraving.size} mm</span>
          </span>
          <span className="module-meta num">{engraving.text.length}/40</span>
        </button>
        <div className="module-actions">
          <button type="button" className="icon-btn" data-danger aria-label="Delete engraving" title="Delete" onClick={() => a.removeEngraving(id)}><IconTrash size={16} /></button>
        </div>
        <IconChevronDown size={16} className="chev module-chev" data-open={selected} />
      </div>
      <AnimatePresence initial={false}>
        {selected && (
          <motion.div className="module-inspector" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
            <div className="inspector engrave-form">
              <Field label="Text" help="Up to 40 characters."><TextField label="Engraving text" value={engraving.text} max={40} placeholder="Your name" onChange={(v, t) => set({ text: v }, t)} /></Field>
              <Field label="Font"><div className="font-tiles"><Tiles label="Font" options={FONTS} value={engraving.font} onChange={(v) => set({ font: v })} columns={5} /></div></Field>
              <Field label="Style"><div className="style-tiles"><Tiles label="Style" options={STYLES} value={engraving.style} onChange={(v) => set({ style: v })} columns={3} /></div></Field>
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
      <StepTitle lead="Engrave." tail="Sign your work." sub="Add a name or a short message anywhere on the faceplate." />

      <Section
        title="Engravings"
        badge={engravings.length > 0 ? <span className="count num">{engravings.length} added</span> : undefined}
      >
        {engravings.length === 0 && (
          <div className="engrave-empty">
            <span className="engrave-empty-mark" aria-hidden="true">Aa</span>
            <p className="engrave-empty-title">No engravings yet.</p>
            <p className="engrave-empty-text">Put your name, a crew tag or a date on the faceplate. You choose the font, size and place.</p>
            <button type="button" className="btn btn-primary" onClick={() => a.addEngraving()}><IconPlus size={16} />Add an engraving</button>
          </div>
        )}
        <ul className="module-list">
          <AnimatePresence initial={false}>
            {engravings.map((e) => <EngravingCard key={e.id} engraving={e} selected={e.id === selectedId} />)}
          </AnimatePresence>
        </ul>
        {engravings.length > 0 && (
          <button type="button" className="btn btn-fill btn-block" onClick={() => a.addEngraving()}><IconPlus size={16} />Add an engraving</button>
        )}
      </Section>

      <div className="note-card engrave-note">
        <p>Want your name on the platter? Open a jog wheel and use Platter engraving.</p>
        {jogId && (
          <button type="button" className="btn btn-small btn-fill" onClick={() => { a.setStep('layout'); a.focusModule(jogId); }}>Open jog wheel</button>
        )}
      </div>
    </>
  );
}
