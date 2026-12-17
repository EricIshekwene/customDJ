import { useEffect, useRef } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder, useResolved, useVerdict } from '../../core/store';
import type { ChecklistItem, ResolvedModule } from '../../core/types';
import { Section } from '../controls/Section';
import { IconCheck, IconChevronDown, IconDuplicate, IconPlus, IconTarget, IconTrash } from '../icons';
import Inspector from '../Inspector';
import { removeComponent, useUi } from '../uiState';

function Checklist({ items }: { items: ChecklistItem[] }) {
  const applyFix = useBuilder((s) => s.applyFix);
  const firstUndone = items.find((i) => !i.done)?.id;
  const done = items.filter((i) => i.done).length;
  if (items.length === 0) return null;
  return (
    <Section title="What a complete build needs" action={<span className="count num">{done} of {items.length}</span>}>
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
                    {item.fix && (
                      <button type="button" className="btn btn-small btn-tint" onClick={() => applyFix(item.fix!)}>{item.fix.label || 'Fix'}</button>
                    )}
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

/** One line of the most telling options, e.g. "Jog size 152 mm · Side grip Dimpled". */
function summarise(m: ResolvedModule): string {
  const parts: string[] = [];
  for (const p of m.def.params) {
    if (p.level !== 'basic' || parts.length >= 3) continue;
    const v = m.params[p.key] ?? p.default;
    if (p.type === 'select') parts.push(p.options?.find((o) => o.value === v)?.label ?? String(v));
    else if (p.type === 'range') parts.push(`${p.label} ${v}${p.unit ? ` ${p.unit}` : ''}`);
    else if (p.type === 'toggle' && v) parts.push(p.label);
  }
  return parts.join(' · ') || m.def.blurb;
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
        <button type="button" className="module-main" aria-expanded={selected} onClick={() => (selected ? a.select(null) : a.focusModule(placed.id))}>
          <span className="module-text">
            <span className="module-name">
              {def.name}
              {def.scope === 'channel' && <span className="tag num">Ch {placed.channel ?? 1}</span>}
            </span>
            <span className="module-summary">{summarise(module)}</span>
          </span>
        </button>
        <div className="module-actions">
          <button type="button" className="icon-btn" aria-label={`Focus ${def.name}`} title="Focus" onClick={() => a.focusModule(placed.id)}><IconTarget size={16} /></button>
          <button type="button" className="icon-btn" aria-label={`Duplicate ${def.name}`} title="Duplicate" onClick={() => a.duplicateModule(placed.id)}><IconDuplicate size={16} /></button>
          <button type="button" className="icon-btn" data-danger aria-label={`Remove ${def.name}`} title="Remove" onClick={() => removeComponent(placed.id)}><IconTrash size={16} /></button>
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
  const verdict = useVerdict();
  const selectedId = useBuilder((s) => s.selectedModuleId);
  const openCatalog = useUi((s) => s.openCatalog);
  const groups = groupModules(resolved.modules);
  const a = useBuilder.getState();
  return (
    <>
      <div className="step-intro">
        <h2 className="step-title">Lay it out your way</h2>
        <p className="step-sub">Add sections from any kind of gear, then drag them where your hands want them.</p>
      </div>

      <Checklist items={verdict.checklist} />

      <Section
        title="Your components"
        action={<button type="button" className="link" onClick={a.autoArrange}>Auto-arrange</button>}
      >
        <button type="button" className="btn btn-primary btn-block" onClick={openCatalog}><IconPlus size={16} />Add a component</button>
        {groups.length > 0 && !selectedId && <p className="tip">Tip: click a part on the model to edit it, or drag it to move it.</p>}
        {groups.length === 0 && <p className="quiet-note">Nothing on the surface yet. Add your first component to get started.</p>}
        {groups.map((g) => (
          <div key={g.key} className="module-group">
            <h4 className="group-title">{g.label}</h4>
            <ul className="module-list">
              <AnimatePresence initial={false}>
                {g.modules.map((m) => <ModuleRow key={m.placed.id} module={m} selected={m.placed.id === selectedId} />)}
              </AnimatePresence>
            </ul>
          </div>
        ))}
      </Section>
    </>
  );
}
