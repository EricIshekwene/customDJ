import { useMemo } from 'react';
import type { ReactNode } from 'react';
import { MAX_CHANNELS } from '../../core/defaults';
import { useBuilder } from '../../core/store';
import type { Issue, SystemSpec } from '../../core/types';
import { fixesOf, useCheck } from '../check';
import type { RichIssue } from '../check';
import { applyFixWithToast } from '../Toast';
import { IconAlert, IconError, IconInfo } from '../icons';
import { Stepper, Switch } from '../controls/Inputs';
import { Field, Section, StepTitle } from '../controls/Section';
import { Chips } from '../controls/Tiles';
import type { TileOption } from '../controls/Tiles';
import { MODE_ART, POWER_ART, PicTiles, SOCKET_ART, audioArt, systemCost } from './connectArt';
import { PlayLock } from '../PlayLock';
import { MIDI_MAX, midiCount, portsOf } from '../ports';
import { connectPlan } from './connectPlan';
import type { ConnectPlan, ConnectSection } from './connectPlan';

const AUDIO: TileOption<SystemSpec['audio']>[] = [
  { value: 'none', label: 'None', hint: 'MIDI only. Sound comes from your computer.' },
  { value: '2-out', label: '2-out', hint: 'One stereo output for the speakers.' },
  { value: '4-out', label: '4-out', hint: 'Speakers plus a separate headphone cue.' },
  { value: '4-in-4-out', label: '4-in / 4-out', hint: 'Adds inputs for turntables and players.' },
];

const POWER: TileOption<SystemSpec['power']>[] = [
  { value: 'usb-bus', label: 'USB bus', hint: 'One cable. Limited power.' },
  { value: 'dc-adapter', label: 'DC adapter', hint: 'External power brick.' },
  { value: 'internal-psu', label: 'Internal power supply', hint: 'Mains cable straight in.' },
  { value: 'battery', label: 'Built-in battery', hint: 'Plays away from a wall socket. Charges over USB.' },
];

const MASTER: Array<{ value: SystemSpec['masterOut'][number]; label: string }> = [
  { value: 'xlr', label: 'XLR' }, { value: 'rca', label: 'RCA' }, { value: 'trs', label: 'TRS' },
];

const PHONES: Array<{ value: SystemSpec['headphones'][number]; label: string }> = [
  { value: '6.35', label: '6.35 mm' }, { value: '3.5', label: '3.5 mm' },
];

/** UI16 (D-7): one short line per tile, the first sentence of the longer help. */
const short = (hint: string): string => hint.split(/(?<=\.)\s/)[0];
/** Adds or takes away one value of a multi choice. */
function toggle<T>(list: readonly T[], v: T): T[] { return list.includes(v) ? list.filter((x) => x !== v) : [...list, v]; }
const OUT_HINT: Record<string, string> = { xlr: 'Locking, for club speakers', rca: 'Home speakers', trs: 'Studio monitors' };

const SOFTWARE = [
  'Laptop DJ software (MIDI)', 'Open-source DJ software', 'Tablet and phone DJ apps', 'Stems-capable software',
].map((s) => ({ value: s, label: s }));
/** An older chip that repeated "How it plays". It is no longer offered: the line under the chips is derived from the mode instead. */
const RETIRED_SOFTWARE = 'Standalone, no computer';

type Spot = 'mode' | 'audio' | 'power' | 'outputs' | 'inputs';
const SPOT_OF_KEY: Record<string, Spot> = {
  mode: 'mode', audio: 'audio', power: 'power', masterOut: 'outputs', boothOut: 'outputs', headphones: 'outputs',
  micInputs: 'inputs', midiPorts: 'inputs', lineInputs: 'inputs', phonoInputs: 'inputs', mediaSlots: 'inputs', usbPorts: 'inputs', link: 'inputs',
};
/** Where on this step a connection problem is best shown: beside the choice its fix would change. */
function spotOf(issue: Issue): Spot | null {
  if (issue.category !== 'system') return null;
  if (issue.fix?.kind === 'setSystem') {
    for (const key of Object.keys(issue.fix.patch)) if (SPOT_OF_KEY[key]) return SPOT_OF_KEY[key];
  }
  const id = issue.ruleId;
  if (/power|motor/.test(id)) return 'power';
  if (/audio|sound/.test(id)) return 'audio';
  if (/headphone|master|booth|output/.test(id)) return 'outputs';
  if (/mic|line|phono|media|link|usb|midi|input|connection/.test(id)) return 'inputs';
  return issue.fix ? null : 'mode';
}

/** A problem shown right under the choice that causes it, with its one-tap fix. */
function InlineIssues({ issues }: { issues: RichIssue[] }) {
  if (issues.length === 0) return null;
  return (
    <ul className="inline-issues">
      {issues.map((i) => (
        <li key={i.id} className="inline-issue" data-severity={i.severity} role={i.severity === 'info' ? 'note' : 'alert'}>
          <span className="inline-issue-icon" aria-hidden="true">
            {i.severity === 'error' ? <IconError size={18} /> : i.severity === 'warning' ? <IconAlert size={18} /> : <IconInfo size={18} />}
          </span>
          <div className="inline-issue-text">
            <p className="inline-issue-title">{i.title}</p>
            <p className="inline-issue-detail">{i.detail}</p>
            {fixesOf(i).length > 0 && (
              <div className="inline-issue-fixes">
                {fixesOf(i).map((fix, n) => (
                  <button key={`${n}:${fix.label}`} type="button" className="btn btn-small btn-fill" onClick={() => applyFixWithToast(fix)}>{fix.label || 'Fix'}</button>
                ))}
              </div>
            )}
          </div>
        </li>
      ))}
    </ul>
  );
}

/** Local line glyphs for the back panel list, on the same 20px grid as the shared icons. */
const GLYPHS = {
  midi: <><circle cx="10" cy="10" r="6.500" /><path d="M6.500 10v.010M7.600 12.600v.010M10 13.600v.010M12.400 12.600v.010M13.500 10v.010" /><path d="M9 4v1.500h2V4" /></>,
  usb: <><path d="M10 3.500v11" /><path d="M7.500 6 10 3.500 12.500 6" /><path d="M10 12 6.500 10V8" /><path d="M10 10.500l3.500-2V7" /><circle cx="10" cy="15.750" r="1.250" /></>,
  out: <><path d="M4 8v4h2.500L10 15V5L6.500 8H4Z" /><path d="M13 7.500a3.500 3.500 0 0 1 0 5M15 5.500a6.500 6.500 0 0 1 0 9" /></>,
  phones: <><path d="M4 12.500V10a6 6 0 0 1 12 0v2.500" /><rect x="3.500" y="11.500" width="3" height="5" rx="1.250" /><rect x="13.500" y="11.500" width="3" height="5" rx="1.250" /></>,
  mic: <><rect x="7.750" y="3" width="4.500" height="8.500" rx="2.250" /><path d="M5 10a5 5 0 0 0 10 0M10 15v2" /></>,
  line: <><circle cx="10" cy="10" r="6.250" /><circle cx="10" cy="10" r="2" /></>,
  media: <><path d="M6 3.500h5.500L15 7v8.500a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-11a1 1 0 0 1 1-1Z" /><path d="M8 6.500v2M10.500 6.500v2" /></>,
  link: <><rect x="4" y="5.500" width="12" height="9" rx="1.500" /><path d="M7 14.500v-3h6v3M8.500 8.500v.010M11.500 8.500v.010" /></>,
  power: <><path d="M11 2.500 5.500 11H10l-1 6.500L14.500 9H10l1-6.500Z" /></>,
} satisfies Record<string, ReactNode>;

function Glyph({ name }: { name: keyof typeof GLYPHS }) {
  return (
    <span className="port-icon" aria-hidden="true">
      <svg width={18} height={18} viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth={1.5} strokeLinecap="round" strokeLinejoin="round">
        {GLYPHS[name]}
      </svg>
    </span>
  );
}

export default function ConnectStep() {
  const build = useBuilder((s) => s.build);
  const system = build.system;
  const setSystem = useBuilder((s) => s.setSystem);
  // the questions of this kind of gear, from its base and the parts on the board (connectPlan.ts)
  const plan = useMemo(() => connectPlan(build, MAX_CHANNELS), [build]);
  const count = (c: ConnectPlan['counts'][number]) => (
    <Field key={c.key} label={c.label} help={c.help} inline>
      <Stepper label={c.label} value={system[c.key]} min={c.min} max={c.max} onChange={(v) => setSystem({ [c.key]: v })} />
    </Field>
  );
  const verdict = useCheck();
  const at = (spot: Spot) => verdict.issues.filter((i) => spotOf(i) === spot);
  const flag = (spot: Spot) => (at(spot).some((i) => i.severity === 'error') ? 'error' : at(spot).some((i) => i.severity === 'warning') ? 'warning' : undefined);
  const software = system.software.filter((x) => x !== RETIRED_SOFTWARE);
  const ports = portsOf(system);
  const portCount = ports.reduce((n, p) => n + (p.meta.startsWith('×') ? Number(p.meta.slice(1)) : 0), 0);
  // a problem whose section this kind of gear does not show is still said, at the top
  const shownSpots = new Set<Spot>(plan.sections.filter((x): x is Spot => x !== 'software'));
  const elsewhere = (['mode', 'audio', 'power', 'outputs', 'inputs'] as Spot[]).filter((x) => !shownSpots.has(x)).flatMap(at);
  const audioOptions = AUDIO.filter((o) => plan.audioOptions.includes(o.value)).map((o) => (plan.audioHint[o.value] ? { ...o, hint: plan.audioHint[o.value] } : o));
  const SECTIONS: Record<ConnectSection, ReactNode> = {
    mode: (
      <Section key="mode" title={plan.titles.mode}>
        <div className="option-rows" data-flag={flag('mode')}>
          <PicTiles
            label={plan.titles.mode} columns={3} isOn={(v) => v === system.mode} onPick={(v) => setSystem({ mode: v })}
            options={plan.modes.map((m) => ({ value: m.value, label: m.label, hint: short(m.hint), art: MODE_ART[m.value], cost: systemCost(build, { mode: m.value }, false) }))}
          />
        </div>
        <InlineIssues issues={at('mode')} />
      </Section>
    ),
    audio: (
      <Section key="audio" title={plan.titles.audio}>
        <div className="option-rows" data-flag={flag('audio')}>
          <PicTiles
            label={plan.titles.audio} columns={audioOptions.length > 3 ? 2 : audioOptions.length} isOn={(v) => v === system.audio} onPick={(v) => setSystem({ audio: v })}
            options={audioOptions.map((o) => ({ value: o.value, label: o.label, hint: o.hint ? short(o.hint) : undefined, art: audioArt(o.value), cost: systemCost(build, { audio: o.value }, false) }))}
          />
        </div>
        <InlineIssues issues={at('audio')} />
      </Section>
    ),
    power: (
      <Section key="power" title={plan.titles.power}>
        <div className="option-rows" data-flag={flag('power')}>
          <PicTiles
            label="Power" columns={2} isOn={(v) => v === system.power} onPick={(v) => setSystem({ power: v })}
            options={POWER.map((o) => ({ value: o.value, label: o.label, hint: o.hint, art: POWER_ART[o.value], cost: systemCost(build, { power: o.value }, false) }))}
          />
        </div>
        <InlineIssues issues={at('power')} />
      </Section>
    ),
    outputs: (
      <Section key="outputs" title={plan.titles.outputs}>
        <Field label="Master outputs" help="Pick one or more. Drawn to scale.">
          <PicTiles
            label="Master outputs" columns={3} multi isOn={(v) => system.masterOut.includes(v)}
            onPick={(v) => setSystem({ masterOut: toggle(system.masterOut, v) })}
            options={MASTER.map((o) => ({ value: o.value, label: o.label, hint: OUT_HINT[o.value], art: SOCKET_ART[o.value], cost: systemCost(build, { masterOut: toggle(system.masterOut, o.value) }, false) }))}
          />
        </Field>
        {plan.booth && (
          <Field label="Booth out" help="A second output for the monitors next to you." inline>
            <Switch label="Booth out" checked={system.boothOut} onChange={(v) => setSystem({ boothOut: v })} />
          </Field>
        )}
        {plan.headphones && (
          <Field label="Headphone jacks">
            <PicTiles
              label="Headphone jacks" columns={2} multi isOn={(v) => system.headphones.includes(v)}
              onPick={(v) => setSystem({ headphones: toggle(system.headphones, v) })}
              options={PHONES.map((o) => ({ value: o.value, label: o.label, hint: o.value === '6.35' ? 'Big studio plug' : 'Earbud plug', art: SOCKET_ART[o.value], cost: systemCost(build, { headphones: toggle(system.headphones, o.value) }, false) }))}
            />
          </Field>
        )}
        <InlineIssues issues={at('outputs')} />
      </Section>
    ),
    inputs: (
      <Section key="inputs" title={plan.titles.inputs}>
        {plan.counts.map(count)}
        {plan.midi && (
          <Field label="MIDI sockets" help="Round five-pin sockets that send the beat and notes to drum machines, synths and older gear. Most laptop setups need none." inline>
            <Stepper label="MIDI sockets" value={midiCount(system)} min={0} max={MIDI_MAX} onChange={(v) => setSystem({ midiPorts: v })} />
          </Field>
        )}
        {plan.link && (
          <Field label="Link" help="Network port to sync several players." inline>
            <Switch label="Link" checked={system.link} onChange={(v) => setSystem({ link: v })} />
          </Field>
        )}
        <InlineIssues issues={at('inputs')} />
      </Section>
    ),
    software: (
      <Section key="software" title={plan.titles.software} hint="Tell us what you plan to play with. Pick any that apply.">
        <Chips label="Works with" options={SOFTWARE} value={software} onChange={(v) => setSystem({ software: v })} />
        {system.mode !== 'controller' && plan.sections.includes('mode') && (
          <p className="derived-note">
            <span className="derived-chip">Plays on its own, no computer</span>
            Set by “{plan.titles.mode}: {plan.modes.find((m) => m.value === system.mode)?.label ?? system.mode}” above.
          </p>
        )}
      </Section>
    ),
  };
  return (
    <PlayLock>
      <StepTitle lead={plan.lead} tail={plan.tail} sub={plan.sub} />
      {elsewhere.length > 0 && <InlineIssues issues={elsewhere} />}

      {plan.sections.filter((x) => x !== 'software').map((x) => SECTIONS[x])}

      <Section title="On the back panel" hint="The sockets your choices add up to." badge={<span className="count num">{portCount} {portCount === 1 ? 'socket' : 'sockets'}</span>}>
        <ul className="port-list" aria-label="Ports">
          {ports.map((p) => (
            <li key={p.id} className="port-row">
              <Glyph name={p.icon} />
              <span className="port-text">
                <span className="port-name">{p.name}</span>
                <span className="port-note">{p.note}</span>
              </span>
              <span className="port-meta num">{p.meta}</span>
            </li>
          ))}
        </ul>
      </Section>

      {plan.sections.includes('software') && SECTIONS.software}
    </PlayLock>
  );
}
