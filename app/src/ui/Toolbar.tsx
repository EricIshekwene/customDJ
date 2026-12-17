import { useEffect, useId, useRef, useState } from 'react';
import type { ReactNode } from 'react';
import { useBuilder } from '../core/store';
import type { ViewMode } from '../core/store';
import { usePlay } from '../play/store';
import { stageHandles } from '../three/shared';
import { Segmented } from './controls/Tiles';
import { removeWithToast } from './Toast';
import {
  IconBack, IconChevronDown, IconDuplicate, IconFit, IconFront, IconMoon, IconOrbit, IconRedo, IconRotate, IconSun, IconTop,
  IconTrash, IconUndo,
} from './icons';

const VIEWS: Array<{ id: ViewMode; label: string; icon: ReactNode }> = [
  { id: 'orbit', label: 'Orbit', icon: <IconOrbit size={18} /> },
  { id: 'top', label: 'Top', icon: <IconTop size={18} /> },
  { id: 'front', label: 'Front', icon: <IconFront size={18} /> },
  { id: 'back', label: 'Back', icon: <IconBack size={18} /> },
];

/**
 * True once the camera has been turned by hand since a named view was last asked for. "Top" is only lit while the
 * model really is seen from the top: a drag that orbits away clears it, picking a view or "Fit to view" sets it again.
 */
function useTurnedByHand(): boolean {
  const [turned, setTurned] = useState(false);
  useEffect(() => {
    type Controls = NonNullable<typeof stageHandles.controls>;
    let c: Controls | null = null;
    let from: { az: number; polar: number } | null = null;
    const start = () => { if (c) from = { az: c.azimuthAngle, polar: c.polarAngle }; };
    const move = () => {
      if (!c || !from) return;
      if (Math.abs(c.azimuthAngle - from.az) > 0.02 || Math.abs(c.polarAngle - from.polar) > 0.02) setTurned(true);
    };
    const detach = () => { c?.removeEventListener('controlstart', start); c?.removeEventListener('control', move); c = null; };
    // the stage mounts after the toolbar and may be remounted: follow whichever controls are live
    const attach = () => {
      const live = stageHandles.controls;
      if (live === c) return;
      detach();
      if (!live) return;
      c = live;
      c.addEventListener('controlstart', start);
      c.addEventListener('control', move);
    };
    attach();
    const poll = window.setInterval(attach, 500);
    const off = useBuilder.subscribe((s, prev) => {
      if (s.view !== prev.view || s.frameNonce !== prev.frameNonce) { from = null; setTurned(false); }
    });
    return () => { window.clearInterval(poll); off(); detach(); };
  }, []);
  return turned;
}

/** Goes to a named view. Asking for the view the store already holds re-frames, so the camera returns to it. */
function goToView(v: ViewMode): void {
  const a = useBuilder.getState();
  if (a.view === v) a.frame(); else a.setView(v);
}

function Tool({ label, onClick, disabled, danger, children }: {
  label: string; onClick(): void; disabled?: boolean; danger?: boolean; children: ReactNode;
}) {
  return (
    <button type="button" className="tool" data-danger={danger} aria-label={label} title={label} disabled={disabled} onClick={onClick}>
      {children}
    </button>
  );
}

function PlaySwitch() {
  const playing = usePlay((s) => s.enabled);
  return (
    <div className="tool-play">
      <Segmented
        id="play" label="Design or play" value={playing ? 'play' : 'design'}
        onChange={(v) => usePlay.getState().setEnabled(v === 'play')}
        options={[{ value: 'design', label: 'Design' }, { value: 'play', label: 'Play' }]}
      />
    </div>
  );
}

/** A named menu for the compact bar: one labelled button, a short list of labelled actions. */
function BarMenu({ label, disabled, align, children }: {
  label: string; disabled?: boolean; align?: 'end'; children(close: () => void): ReactNode;
}) {
  const [open, setOpen] = useState(false);
  const root = useRef<HTMLDivElement>(null);
  const id = useId();
  const shown = open && !disabled;
  useEffect(() => {
    if (!shown) return;
    const away = (e: PointerEvent) => { if (!root.current?.contains(e.target as Node)) setOpen(false); };
    const key = (e: KeyboardEvent) => {
      if (e.key !== 'Escape') return;
      e.preventDefault();
      setOpen(false);
      root.current?.querySelector<HTMLElement>('.bar-btn')?.focus();
    };
    document.addEventListener('pointerdown', away, true);
    document.addEventListener('keydown', key, true);
    return () => { document.removeEventListener('pointerdown', away, true); document.removeEventListener('keydown', key, true); };
  }, [shown]);
  const onKeyDown = (e: React.KeyboardEvent) => {
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
    const items = Array.from(root.current?.querySelectorAll<HTMLElement>('.bar-item:not(:disabled)') ?? []);
    if (!items.length) return;
    e.preventDefault();
    const at = items.indexOf(document.activeElement as HTMLElement);
    items[(at + (e.key === 'ArrowDown' ? 1 : items.length - 1)) % items.length]?.focus();
  };
  return (
    <div className="bar-menu" ref={root} onKeyDown={onKeyDown}>
      <button
        type="button" className="bar-btn" aria-haspopup="menu" aria-expanded={shown} aria-controls={shown ? id : undefined}
        disabled={disabled} onClick={() => setOpen((v) => !v)}
      >
        {label}<IconChevronDown size={14} />
      </button>
      {shown && (
        <div className="bar-pop" id={id} role="menu" aria-label={label} data-align={align}>
          {children(() => setOpen(false))}
        </div>
      )}
    </div>
  );
}

function Item({ label, text, icon, checked, danger, onClick }: {
  label: string; text: string; icon: ReactNode; checked?: boolean; danger?: boolean; onClick(): void;
}) {
  return (
    <button
      type="button" className="bar-item" role={checked === undefined ? 'menuitem' : 'menuitemradio'} aria-checked={checked}
      aria-label={label} data-danger={danger} onClick={onClick}
    >
      {icon}<span>{text}</span>
    </button>
  );
}

/**
 * Phones and short landscape windows: one compact row outside the model. Design/Play, a "View" menu with named
 * camera views, a "Part" menu for the selected part (always there, so nothing shifts), undo and redo.
 */
function ViewBar() {
  const view = useBuilder((s) => s.view);
  const stage = useBuilder((s) => s.stage);
  const canUndo = useBuilder((s) => s.past.length > 0);
  const canRedo = useBuilder((s) => s.future.length > 0);
  const selected = useBuilder((s) => s.selectedModuleId);
  const playing = usePlay((s) => s.enabled);
  const a = useBuilder.getState();
  const turned = useTurnedByHand();
  // a named view (not Orbit) stops being the current one once the camera is turned by hand
  const shown = turned && view !== 'orbit' ? null : view;
  return (
    <div className="viewbar" role="toolbar" aria-label="3D view" data-club={stage === 'club'}>
      <PlaySwitch />
      <BarMenu label="View">
        {(close) => (
          <>
            {VIEWS.map((v) => (
              <Item key={v.id} label={`${v.label} view`} text={`${v.label} view`} icon={v.icon} checked={shown === v.id} onClick={() => { goToView(v.id); close(); }} />
            ))}
            <span className="bar-rule" role="separator" />
            <Item label="Fit to view" text="Fit to view" icon={<IconFit size={18} />} onClick={() => { a.frame(); close(); }} />
            <Item
              label={stage === 'studio' ? 'Switch to club lighting' : 'Switch to studio lighting'}
              text={stage === 'studio' ? 'Club lighting' : 'Studio lighting'}
              icon={stage === 'studio' ? <IconMoon size={18} /> : <IconSun size={18} />}
              onClick={() => { a.setStage(stage === 'studio' ? 'club' : 'studio'); close(); }}
            />
          </>
        )}
      </BarMenu>
      <BarMenu label="Part" disabled={!selected || playing} align="end">
        {(close) => selected && (
          <>
            <Item label="Rotate" text="Rotate" icon={<IconRotate size={18} />} onClick={() => a.rotateModule(selected)} />
            <Item label="Duplicate" text="Duplicate" icon={<IconDuplicate size={18} />} onClick={() => { a.duplicateModule(selected); close(); }} />
            <Item label="Delete" text="Delete" danger icon={<IconTrash size={18} />} onClick={() => { removeWithToast(selected); close(); }} />
          </>
        )}
      </BarMenu>
      <span className="bar-space" />
      <Tool label="Undo" disabled={!canUndo} onClick={a.undo}><IconUndo size={18} /></Tool>
      <Tool label="Redo" disabled={!canRedo} onClick={a.redo}><IconRedo size={18} /></Tool>
    </div>
  );
}

export default function Toolbar({ bar }: { bar?: boolean }) {
  const view = useBuilder((s) => s.view);
  const stage = useBuilder((s) => s.stage);
  const canUndo = useBuilder((s) => s.past.length > 0);
  const canRedo = useBuilder((s) => s.future.length > 0);
  const selected = useBuilder((s) => s.selectedModuleId);
  const playing = usePlay((s) => s.enabled);
  const a = useBuilder.getState();
  const turned = useTurnedByHand();
  if (bar) return <ViewBar />;
  const shown = turned && view !== 'orbit' ? null : view;
  // the selection tools are always in the row (dimmed until a part is selected) so the toolbar never changes width
  const active = Boolean(selected) && !playing;
  const id = selected ?? '';
  return (
    <div className="toolbar" role="toolbar" aria-label="3D view">
      <PlaySwitch />
      <span className="tool-sep tool-play-sep" aria-hidden="true" />
      <div className="tool-group" role="group" aria-label="Camera">
        {VIEWS.map((v) => (
          <button key={v.id} type="button" className="tool tool-view" aria-pressed={shown === v.id} aria-label={`${v.label} view`} title={`${v.label} view`} onClick={() => goToView(v.id)}>
            {v.icon}<span className="tool-text">{v.label}</span>
          </button>
        ))}
      </div>
      <span className="tool-sep" aria-hidden="true" />
      <Tool label="Fit to view" onClick={a.frame}><IconFit size={18} /></Tool>
      <Tool label={stage === 'studio' ? 'Switch to club lighting' : 'Switch to studio lighting'} onClick={() => a.setStage(stage === 'studio' ? 'club' : 'studio')}>
        {stage === 'studio' ? <IconSun size={18} /> : <IconMoon size={18} />}
        <span className="tool-text">{stage === 'studio' ? 'Studio' : 'Club'}</span>
      </Tool>
      <span className="tool-sep" aria-hidden="true" />
      <Tool label="Undo" disabled={!canUndo} onClick={a.undo}><IconUndo size={18} /></Tool>
      <Tool label="Redo" disabled={!canRedo} onClick={a.redo}><IconRedo size={18} /></Tool>
      <div className="tool-group tool-selection" role="group" aria-label="Selected component" data-active={active}>
        <span className="tool-sep" aria-hidden="true" />
        <Tool label="Rotate" disabled={!active} onClick={() => a.rotateModule(id)}><IconRotate size={18} /></Tool>
        <Tool label="Duplicate" disabled={!active} onClick={() => a.duplicateModule(id)}><IconDuplicate size={18} /></Tool>
        <Tool label="Delete" danger disabled={!active} onClick={() => removeWithToast(id)}><IconTrash size={18} /></Tool>
      </div>
    </div>
  );
}
