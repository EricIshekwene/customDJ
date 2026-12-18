import { useBuilder } from '../core/store';
import { Section } from './controls/Section';
import { canPutBack, overrideGroups, overrideWords, putGroupBack } from './links';
import { estimateMove, showUndoToast } from './Toast';
import { flashParts } from '../three/shared';

/**
 * UI14 (round 14): the parts set the person's own way (overrides, Advanced mode), one row each: what the link would
 * keep in line, the parts, and "Put it back in line" (the override goes and the settle pass lines them up again, one
 * Undo). Review lists all of them; the inspector lists the ones on its part (`part`). Simple mode shows nothing.
 * Hovering a row outlines its parts on the model for a moment.
 */
export function YourWayList({ part }: { part?: string }) {
  const build = useBuilder((s) => s.build);
  const advanced = useBuilder((s) => s.mode === 'advanced');
  if (!advanced) return null;
  const rows = overrideGroups(build).filter((g) => !part || g.ids.includes(part));
  if (rows.length === 0) return null;
  const can = canPutBack();
  return (
    <ul className="yourway" aria-label="Set your way">
      {rows.map((g) => {
        const w = overrideWords(build, g);
        return (
          <li key={g.link} className="yourway-row" data-link={g.link} onPointerEnter={() => flashParts(g.ids)}>
            <span className="yourway-mark" aria-hidden="true" />
            <span className="yourway-text">
              <span className="yourway-name">{w.title}</span>
              <span className="yourway-note">{w.parts ? `${w.parts}. ` : ''}{w.kept}.</span>
            </span>
            <button type="button" className="yourway-put" disabled={!can} title={can ? 'Let the linked parts line up again' : undefined}
              onClick={() => {
                const before = useBuilder.getState().build;
                if (putGroupBack(g)) showUndoToast(`Put back in line: ${w.title.charAt(0).toLowerCase()}${w.title.slice(1)}${estimateMove(before)}`);
              }}>
              Put it back in line
            </button>
          </li>
        );
      })}
    </ul>
  );
}

/** the Review section around the list: nothing in Simple mode or when nothing is set your way */
export function YourWaySection() {
  const n = useBuilder((s) => (s.mode === 'advanced' ? overrideGroups(s.build).length : 0));
  if (!n) return null;
  return (
    <Section title="Set your way" hint="What you kept your own way. The amber outline on the model shows where." badge={<span className="count num">{n}</span>}>
      <YourWayList />
    </Section>
  );
}
