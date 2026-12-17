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
import { Chips, Tiles } from '../controls/Tiles';
import type { TileOption } from '../controls/Tiles';
import { PlayLock } from '../PlayLock';

const MODES: TileOption<SystemSpec['mode']>[] = [
  { value: 'controller', label: 'Controller', hint: 'Plugs into a laptop, tablet or phone that runs the music.' },
  { value: 'standalone', label: 'Standalone', hint: 'Plays from USB drives or cards. No computer needed.' },
  { value: 'hybrid', label: 'Hybrid', hint: 'Works on its own and as a controller.' },
];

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
];

const MASTER: Array<{ value: SystemSpec['masterOut'][number]; label: string }> = [
  { value: 'xlr', label: 'XLR' }, { value: 'rca', label: 'RCA' }, { value: 'trs', label: 'TRS' },
];

const PHONES: Array<{ value: SystemSpec['headphones'][number]; label: string }> = [
  { value: '6.35', label: '6.35 mm' }, { value: '3.5', label: '3.5 mm' },
];

const SOFTWARE = [
  'Laptop DJ software (MIDI)', 'Open-source DJ software', 'Tablet and phone DJ apps', 'Stems-capable software',
].map((s) => ({ value: s, label: s }));
/** An older chip that repeated "How it plays". It is no longer offered: the line under the chips is derived from the mode instead. */
const RETIRED_SOFTWARE = 'Standalone, no computer';

type Spot = 'mode' | 'audio' | 'power' | 'outputs' | 'inputs';
const SPOT_OF_KEY: Record<string, Spot> = {
  mode: 'mode', audio: 'audio', power: 'power', masterOut: 'outputs', boothOut: 'outputs', headphones: 'outputs',
  micInputs: 'inputs', lineInputs: 'inputs', phonoInputs: 'inputs', mediaSlots: 'inputs', usbPorts: 'inputs', link: 'inputs',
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
  if (/mic|line|phono|media|link|usb|input/.test(id)) return 'inputs';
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

interface Port { id: string; icon: keyof typeof GLYPHS; name: string; note: string; meta: string }

const POWER_PORTS: Record<SystemSpec['power'], { name: string; note: string }> = {
  'usb-bus': { name: 'Power over USB', note: 'Shares the laptop cable' },
  'dc-adapter': { name: 'DC power inlet', note: 'For the external power brick' },
  'internal-psu': { name: 'Mains inlet', note: 'Standard mains cable' },
};

/** The sockets the choices above put on the back panel. Display only, read straight from the spec. */
function portsOf(sys: SystemSpec): Port[] {
  const ports: Port[] = [];
  const x = (n: number) => `×${n}`;
  if (sys.mode !== 'standalone') ports.push({ id: 'usb', icon: 'usb', name: 'USB to laptop', note: sys.usbPorts > 1 ? 'Two laptops for changeovers' : 'Data and control', meta: x(sys.usbPorts) });
  if (sys.masterOut.length) ports.push({ id: 'master', icon: 'out', name: 'Master out', note: sys.masterOut.map((m) => m.toUpperCase()).join(', '), meta: x(sys.masterOut.length) });
  if (sys.boothOut) ports.push({ id: 'booth', icon: 'out', name: 'Booth out', note: 'For the monitors next to you', meta: x(1) });
  if (sys.headphones.length) ports.push({ id: 'phones', icon: 'phones', name: 'Headphones', note: sys.headphones.map((h) => `${h} mm`).join(', '), meta: x(sys.headphones.length) });
  if (sys.micInputs) ports.push({ id: 'mic', icon: 'mic', name: 'Mic in', note: 'Combo socket', meta: x(sys.micInputs) });
  if (sys.lineInputs) ports.push({ id: 'line', icon: 'line', name: 'Line in', note: 'Stereo pair each', meta: x(sys.lineInputs) });
  if (sys.phonoInputs) ports.push({ id: 'phono', icon: 'line', name: 'Phono in', note: 'With ground post', meta: x(sys.phonoInputs) });
  if (sys.mediaSlots) ports.push({ id: 'media', icon: 'media', name: 'Media slots', note: 'USB drives and cards', meta: x(sys.mediaSlots) });
  if (sys.link) ports.push({ id: 'link', icon: 'link', name: 'Link', note: 'Network sync between players', meta: x(1) });
  ports.push({ id: 'power', icon: 'power', ...POWER_PORTS[sys.power], meta: sys.power === 'usb-bus' ? 'Shared' : x(1) });
  return ports;
}

export default function ConnectStep() {
  const system = useBuilder((s) => s.build.system);
  const setSystem = useBuilder((s) => s.setSystem);
  const count = (label: string, key: 'micInputs' | 'lineInputs' | 'phonoInputs' | 'mediaSlots' | 'usbPorts', min: number, max: number, help?: string) => (
    <Field label={label} help={help} inline>
      <Stepper label={label} value={system[key]} min={min} max={max} onChange={(v) => setSystem({ [key]: v })} />
    </Field>
  );
  const verdict = useCheck();
  const at = (spot: Spot) => verdict.issues.filter((i) => spotOf(i) === spot);
  const flag = (spot: Spot) => (at(spot).some((i) => i.severity === 'error') ? 'error' : at(spot).some((i) => i.severity === 'warning') ? 'warning' : undefined);
  const software = system.software.filter((x) => x !== RETIRED_SOFTWARE);
  const ports = portsOf(system);
  const portCount = ports.reduce((n, p) => n + (p.meta.startsWith('×') ? Number(p.meta.slice(1)) : 0), 0);
  return (
    <PlayLock>
      <StepTitle lead="Connect." tail="How will you play it?" sub="Choose how it plays, how it is powered and what plugs in." />

      <Section title="How it plays">
        <div className="option-rows" data-flag={flag('mode')}><Tiles label="How it plays" options={MODES} value={system.mode} onChange={(v) => setSystem({ mode: v })} columns={1} /></div>
        <InlineIssues issues={at('mode')} />
      </Section>

      <Section title="Sound card">
        <div className="option-rows" data-flag={flag('audio')}><Tiles label="Sound card" options={AUDIO} value={system.audio} onChange={(v) => setSystem({ audio: v })} columns={2} /></div>
        <InlineIssues issues={at('audio')} />
      </Section>

      <Section title="Power">
        <div className="option-rows" data-flag={flag('power')}><Tiles label="Power" options={POWER} value={system.power} onChange={(v) => setSystem({ power: v })} columns={1} /></div>
        <InlineIssues issues={at('power')} />
      </Section>

      <Section title="Outputs">
        <Field label="Master outputs"><Chips label="Master outputs" options={MASTER} value={system.masterOut} onChange={(v) => setSystem({ masterOut: v })} /></Field>
        <Field label="Booth out" help="A second output for the monitors next to you." inline>
          <Switch label="Booth out" checked={system.boothOut} onChange={(v) => setSystem({ boothOut: v })} />
        </Field>
        <Field label="Headphone jacks"><Chips label="Headphone jacks" options={PHONES} value={system.headphones} onChange={(v) => setSystem({ headphones: v })} /></Field>
        <InlineIssues issues={at('outputs')} />
      </Section>

      <Section title="Inputs and ports">
        {count('Mic inputs', 'micInputs', 0, 2)}
        {count('Line inputs', 'lineInputs', 0, MAX_CHANNELS, 'For media players and other line-level gear.')}
        {count('Phono inputs', 'phonoInputs', 0, MAX_CHANNELS, 'For turntables.')}
        {count('Media slots', 'mediaSlots', 0, 3, 'USB drive and card slots for standalone playback.')}
        {count('Laptop USB ports', 'usbPorts', 1, 2, 'Two ports make DJ changeovers seamless.')}
        <Field label="Link" help="Network port to sync several players." inline>
          <Switch label="Link" checked={system.link} onChange={(v) => setSystem({ link: v })} />
        </Field>
        <InlineIssues issues={at('inputs')} />
      </Section>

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

      <Section title="Works with" hint="Tell us what you plan to play with. Pick any that apply.">
        <Chips label="Works with" options={SOFTWARE} value={software} onChange={(v) => setSystem({ software: v })} />
        {system.mode !== 'controller' && (
          <p className="derived-note">
            <span className="derived-chip">Plays on its own, no computer</span>
            Set by “How it plays: {system.mode === 'standalone' ? 'Standalone' : 'Hybrid'}” above.
          </p>
        )}
      </Section>
    </PlayLock>
  );
}
