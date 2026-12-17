import { useEffect, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder, useResolved } from '../../core/store';
import type { ResolvedModule } from '../../core/types';
import { fixesOf, useCheck } from '../check';
import type { LabelledFix, RichChecklistItem, RichIssue } from '../check';
import { Section, StepTitle } from '../controls/Section';
import { IconCheck, IconChevronDown, IconChevronRight, IconDuplicate, IconFit, IconPlus, IconSparkle, IconTarget, IconTrash, PartGlyph } from '../icons';
import Inspector from '../Inspector';
import { beginPartDrag } from '../dragPart';
import { applyFixWithToast, autoArrangeWithToast, estimateMove, fitBodyWithToast, plainName, removeWithToast, showUndoToast } from '../Toast';
import { useUi } from '../uiState';
import { PlayLock } from '../PlayLock';
import { useTapWord } from '../pointerWords';

/** The essentials for this base. `done` and `total` come from the build check, the same numbers the pill shows. */
function Checklist({ items, issues, done, total }: { items: RichChecklistItem[]; issues: RichIssue[]; done: number; total: number }) {
  const firstUndone = items.find((i) => !i.done)?.id;
  // a row carries the first fix of the issue that keeps it open; that issue may offer one per deck, so show them all
  const fixesFor = (item: RichChecklistItem): LabelledFix[] => {
    const own = fixesOf(item);
    if (own.length !== 1) return own;
    const source = issues.find((i) => fixesOf(i).some((f) => f.kind === own[0].kind && f.label === own[0].label));
    return source ? fixesOf(source) : own;
  };
  const [open, setOpen] = useState(false);
  if (items.length === 0) return null;
  // everything in place: one line, so "Add a component" and the parts list start at the top of the step
  if (done === total && !open) {
    return (
      <button type="button" className="check-done" aria-expanded={false} onClick={() => setOpen(true)}>
        <span className="check-mark" data-done="true"><span><IconCheck size={14} /></span></span>
        <span className="check-done-text">Everything a complete build needs is here</span>
        <span className="count num">{done} of {total}</span>
        <IconChevronDown size={16} className="chev" />
      </button>
    );
  }
  return (
    <Section
      title="What a complete build needs"
      action={done === total
        ? <button type="button" className="link" onClick={() => setOpen(false)}>Hide</button>
        : <span className="count num">{done} of {total}</span>}
    >
      <ul className="checklist">
        {items.map((item) => (
          <motion.li key={item.id} layout="position" className="check-item" data-done={item.done} data-open={item.id === firstUndone}>
            <span className="check-mark" data-level={item.level}>
              <AnimatePresence initial={false}>
                {item.done && (
                  <motion.span key="tick" initial={{ scale: 0.4, opacity: 0 }} animate={{ scale: 1, opacity: 1 }} exit={{ scale: 0.4, opacity: 0 }}>
                    <IconCheck size={14} />
                  </motion.span>
                )}
              </AnimatePresence>
            </span>
            <div className="check-text">
              <span className="check-label">
                {item.label}
                {!item.done && item.level === 'recommended' && <span className="tag">Recommended</span>}
              </span>
              <AnimatePresence initial={false}>
                {item.id === firstUndone && (
                  <motion.div className="check-more" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
                    <p className="check-hint">{item.hint}</p>
                    {fixesFor(item).map((fix, i) => (
                      <button key={`${i}:${fix.label}`} type="button" className="btn btn-small btn-tint" onClick={() => applyFixWithToast(fix)}>{fix.label || 'Fix'}</button>
                    ))}
                  </motion.div>
                )}
              </AnimatePresence>
            </div>
          </motion.li>
        ))}
      </ul>
    </Section>
  );
}

/** One line of the most telling options, e.g. "6 inch (152 mm) · Touch metal · Dimpled". Options that are hidden right now are left out. */
export function summarise(m: ResolvedModule): string {
  const parts: string[] = [];
  const value = (key: string) => m.params[key] ?? m.def.params.find((p) => p.key === key)?.default;
  // switches that are on come first: they say the most ("Motorized")
  for (const p of m.def.params) {
    if (p.type !== 'toggle' || p.level !== 'basic' || !value(p.key)) continue;
    if (p.visibleIf && !p.visibleIf.in.includes(value(p.visibleIf.key) as never)) continue;
    parts.push(p.label.replace(/ platter$/, ''));
  }
  // a motorized platter always has a vinyl top, whatever was picked before
  if (m.def.type === 'jog' && value('motorized')) parts.push('Vinyl top');
  for (const p of m.def.params) {
    if (p.level !== 'basic' || parts.length >= 3 || p.type === 'toggle') continue;
    if (p.visibleIf && !p.visibleIf.in.includes(value(p.visibleIf.key) as never)) continue;
    const v = value(p.key);
    if (p.type === 'select') parts.push(p.options?.find((o) => o.value === v)?.label ?? String(v));
    else if (p.type === 'range') parts.push(`${p.label} ${v}${p.unit ? ` ${p.unit}` : ''}`);
  }
  return parts.join(' · ') || m.def.blurb;
}

function PartIcon({ type, category }: { type: string; category: string }) {
  return <span className="module-icon" aria-hidden="true"><PartGlyph type={type} category={category} size={16} /></span>;
}

/** Copies a part and says which deck or channel the copy joined. The copy opens, with its deck picker at the top. */
function duplicatePart(m: ResolvedModule): void {
  const s = useBuilder.getState();
  const before = s.build;
  const id = s.duplicateModule(m.placed.id);
  if (!id) return;
  const copy = useBuilder.getState().build.modules.find((x) => x.id === id);
  const where = m.def.scope === 'deck' ? ` on deck ${copy?.deck ?? 1}` : m.def.scope === 'channel' ? ` on channel ${copy?.channel ?? 1}` : '';
  const hint = m.def.scope === 'deck' ? '. Pick another deck in its options' : m.def.scope === 'channel' ? '. Pick another channel in its options' : '';
  s.focusModule(id);
  showUndoToast(`Copied ${plainName(m.def.name)}${where}${hint}${estimateMove(before)}`);
}

interface Group { key: string; label: string; modules: ResolvedModule[] }

function groupModules(modules: ResolvedModule[]): Group[] {
  const groups: Group[] = [];
  const decks = [...new Set(modules.filter((m) => m.def.scope === 'deck').map((m) => m.placed.deck ?? 1))].sort((a, b) => a - b);
  for (const d of decks) {
    groups.push({ key: `deck-${d}`, label: `Deck ${d}`, modules: modules.filter((m) => m.def.scope === 'deck' && (m.placed.deck ?? 1) === d) });
  }
  const channels = modules.filter((m) => m.def.scope === 'channel').sort((a, b) => (a.placed.channel ?? 1) - (b.placed.channel ?? 1));
  if (channels.length) groups.push({ key: 'channels', label: 'Mixer channels', modules: channels });
  const shared = modules.filter((m) => m.def.scope === 'global');
  if (shared.length) groups.push({ key: 'shared', label: 'Shared', modules: shared });
  return groups;
}

function ModuleRow({ module, selected }: { module: ResolvedModule; selected: boolean }) {
  const ref = useRef<HTMLLIElement>(null);
  const a = useBuilder.getState();
  const { placed, def } = module;
  const controls = module.primitives.length;
  useEffect(() => {
    if (!selected) return;
    const t = window.setTimeout(() => ref.current?.scrollIntoView({ block: 'start', behavior: 'smooth' }), 260);
    return () => window.clearTimeout(t);
  }, [selected]);
  return (
    <motion.li
      ref={ref} layout="position" className="module" data-selected={selected}
      initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, height: 0 }}
      onPointerEnter={() => a.hover(placed.id)} onPointerLeave={() => a.hover(null)}
    >
      <div className="module-row">
        <button
          type="button" className="module-main" aria-expanded={selected}
          onPointerDown={(e) => beginPartDrag(e, { kind: 'move', id: placed.id }, def.name)}
          onClick={() => (selected ? a.select(null) : a.focusModule(placed.id))}
        >
          <PartIcon type={def.type} category={def.category} />
          <span className="module-text">
            <span className="module-name">
              {def.name}
              {def.scope === 'channel' && <span className="tag num">Ch {placed.channel ?? 1}</span>}
            </span>
            <span className="module-summary">{summarise(module)}</span>
          </span>
          <span className="module-meta num">{controls} {controls === 1 ? 'control' : 'controls'}</span>
        </button>
        <div className="module-actions">
          <button type="button" className="icon-btn" aria-label={`Focus ${def.name}`} title="Focus" onClick={() => a.focusModule(placed.id)}><IconTarget size={16} /></button>
          <button type="button" className="icon-btn" aria-label={`Duplicate ${def.name}`} title="Duplicate" onClick={() => duplicatePart(module)}><IconDuplicate size={16} /></button>
          <button type="button" className="icon-btn" data-danger aria-label={`Remove ${def.name}`} title="Remove" onClick={() => removeWithToast(placed.id)}><IconTrash size={16} /></button>
        </div>
        <IconChevronDown size={16} className="chev module-chev" data-open={selected} />
      </div>
      <AnimatePresence initial={false}>
        {selected && (
          <motion.div className="module-inspector" initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
            <Inspector module={module} />
          </motion.div>
        )}
      </AnimatePresence>
    </motion.li>
  );
}

export default function LayoutStep() {
  const resolved = useResolved();
  const verdict = useCheck();
  const selectedId = useBuilder((s) => s.selectedModuleId);
  const openCatalog = useUi((s) => s.openCatalog);
  const groups = groupModules(resolved.modules);
  const partCount = resolved.modules.length;
  const a = useBuilder.getState();
  const tap = useTapWord();
  const setStep = useBuilder((s) => s.setStep);
  return (
    <PlayLock>
      <StepTitle lead="Layout." tail="Put every control where your hands want it." sub="Add parts from any kind of gear, then drag them on the model." />

      <Checklist items={verdict.checklist} issues={verdict.issues} done={verdict.done} total={verdict.total} />

      <Section
        title="Your components"
        badge={<span className="count num">{partCount} {partCount === 1 ? 'part' : 'parts'}</span>}
      >
        <button type="button" className="add-row" onClick={openCatalog}>
          <span className="add-row-icon" aria-hidden="true"><IconPlus size={18} /></span>
          <span className="add-row-text">
            <span className="add-row-title">Add a component</span>
            <span className="add-row-sub">Decks, mixer strips, pads, screens and more</span>
          </span>
          <IconChevronRight size={16} className="add-row-chev" />
        </button>
        <p className="tip drag-tip">Drag a part onto the model, or {tap} to add it.</p>
        <div className="pill-row">
          <button type="button" className="btn btn-small btn-fill" onClick={autoArrangeWithToast}><IconSparkle size={15} />Auto-arrange</button>
          <button type="button" className="btn btn-small btn-fill" onClick={fitBodyWithToast}><IconFit size={15} />Fit body to layout</button>
        </div>
        {groups.length > 0 && !selectedId && <p className="tip">Tip: {tap} a part on the model to edit it, or drag it to move it.</p>}
        {groups.length === 0 && (
          <div className="empty-start">
            <p className="quiet-note">Nothing on the surface yet. Add your first part, or start from a ready-made layout.</p>
            <div className="pill-row">
              <button type="button" className="btn btn-small btn-primary" onClick={openCatalog}><IconPlus size={15} />Add your first part</button>
              <button type="button" className="btn btn-small btn-fill" onClick={() => setStep('base')}>Start from a template</button>
            </div>
          </div>
        )}
        {groups.map((g) => (
          <div key={g.key} className="module-group">
            <h4 className="group-title eyebrow">{g.label}</h4>
            <ul className="module-list">
              <AnimatePresence initial={false}>
                {g.modules.map((m) => <ModuleRow key={m.placed.id} module={m} selected={m.placed.id === selectedId} />)}
              </AnimatePresence>
            </ul>
          </div>
        ))}
      </Section>
    </PlayLock>
  );
}
