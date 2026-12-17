import { useEffect, useRef } from 'react';
import type { ReactNode } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { useBuilder, useResolved, useVerdict } from '../../core/store';
import type { ChecklistItem, ModuleCategory, ResolvedModule } from '../../core/types';
import { Section, StepTitle } from '../controls/Section';
import { IconCheck, IconChevronDown, IconChevronRight, IconDuplicate, IconFit, IconPlus, IconSparkle, IconTarget, IconTrash } from '../icons';
import Inspector from '../Inspector';
import { beginPartDrag } from '../dragPart';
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

/** Small line glyph per part category, drawn on the same 20px grid as the shared icons. */
const PART_GLYPHS: Record<ModuleCategory, ReactNode> = {
  deck: <><circle cx="10" cy="10" r="6.5" /><circle cx="10" cy="10" r="1.75" /></>,
  mixer: <><path d="M5.5 3.5v13M10 3.5v13M14.500 3.500v13" /><rect x="4" y="6" width="3" height="2.5" rx="0.75" fill="currentColor" stroke="none" /><rect x="8.500" y="11" width="3" height="2.5" rx="0.75" fill="currentColor" stroke="none" /><rect x="13" y="8" width="3" height="2.5" rx="0.75" fill="currentColor" stroke="none" /></>,
  fx: <><circle cx="10" cy="10" r="5.5" /><path d="M10 10 12.500 6" /></>,
  browse: <><path d="M4 5.500h12M4 10h12M4 14.500h7" /></>,
  display: <><rect x="3.500" y="4.500" width="13" height="9" rx="1.500" /><path d="M7.500 16.500h5" /></>,
  single: <><rect x="4" y="4" width="5" height="5" rx="1.250" /><rect x="11" y="4" width="5" height="5" rx="1.250" /><rect x="4" y="11" width="5" height="5" rx="1.250" /><rect x="11" y="11" width="5" height="5" rx="1.250" /></>,
};

/** A few parts get their own glyph so a deck's rows are easy to tell apart. The rest fall back to the category. */
const TYPE_GLYPHS: Record<string, ReactNode> = {
  transport: <path d="M7 4.500v11l8.500-5.500L7 4.500Z" />,
  tempo: <><path d="M10 3.500v13" /><rect x="6.500" y="7" width="7" height="3.500" rx="1" fill="currentColor" stroke="none" /></>,
  pads: <><rect x="4" y="4" width="5" height="5" rx="1.250" /><rect x="11" y="4" width="5" height="5" rx="1.250" /><rect x="4" y="11" width="5" height="5" rx="1.250" /><rect x="11" y="11" width="5" height="5" rx="1.250" /></>,
  hotcues: <><rect x="3.500" y="7" width="3.500" height="6" rx="1" /><rect x="8.250" y="7" width="3.500" height="6" rx="1" /><rect x="13" y="7" width="3.500" height="6" rx="1" /></>,
  loop: <><path d="M5 9a4 4 0 0 1 4-4h5.500M12.500 3l2 2-2 2" /><path d="M15 11a4 4 0 0 1-4 4H5.500M7.500 17l-2-2 2-2" /></>,
  stems: <path d="M4 12.500v-5M7 15V5M10 13V7M13 16V4M16 12V8" />,
  search: <><circle cx="9" cy="9" r="5.250" /><path d="m13 13 3.500 3.500" /></>,
  'deck-select': <><rect x="3.500" y="6" width="5.500" height="8" rx="1.500" /><rect x="11" y="6" width="5.500" height="8" rx="1.500" fill="currentColor" stroke="none" /></>,
  'deck-display': <><rect x="3.500" y="4.500" width="13" height="9" rx="1.500" /><path d="M7.500 16.500h5" /></>,
  mic: <><rect x="7.750" y="3" width="4.500" height="8.500" rx="2.250" /><path d="M5 10a5 5 0 0 0 10 0M10 15v2" /></>,
  crossfader: <><path d="M3.500 10h13" /><rect x="8" y="6.500" width="4" height="7" rx="1" fill="currentColor" stroke="none" /></>,
  master: <><path d="M4 12.500V10a6 6 0 0 1 12 0v2.500" /><rect x="3.500" y="11.500" width="3" height="5" rx="1.250" /><rect x="13.500" y="11.500" width="3" height="5" rx="1.250" /></>,
  'master-meter': <path d="M6 16V9M10 16V4M14 16v-9" />,
};

function PartIcon({ type, category }: { type: string; category: ModuleCategory }) {
  return (
    <span className="module-icon" aria-hidden="true">
      <svg width={16} height={16} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth={1.5} strokeLinecap="round" strokeLinejoin="round">
        {TYPE_GLYPHS[type] ?? PART_GLYPHS[category] ?? PART_GLYPHS.single}
      </svg>
    </span>
  );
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
  const partCount = resolved.modules.length;
  const a = useBuilder.getState();
  return (
    <>
      <StepTitle lead="Layout." tail="Put every control where your hands want it." sub="Add parts from any kind of gear, then drag them on the model." />

      <Checklist items={verdict.checklist} />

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
        <p className="tip drag-tip">Drag a part onto the model, or tap to add it.</p>
        <div className="pill-row">
          <button type="button" className="btn btn-small btn-fill" onClick={a.autoArrange}><IconSparkle size={15} />Auto-arrange</button>
          <button type="button" className="btn btn-small btn-fill" onClick={a.fitChassis}><IconFit size={15} />Fit body to layout</button>
        </div>
        {groups.length > 0 && !selectedId && <p className="tip">Tip: click a part on the model to edit it, or drag it to move it.</p>}
        {groups.length === 0 && <p className="quiet-note">Nothing on the surface yet. Add your first component to get started.</p>}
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
    </>
  );
}
