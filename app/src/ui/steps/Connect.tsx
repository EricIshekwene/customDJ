import { useBuilder } from '../../core/store';
import type { SystemSpec } from '../../core/types';
import { Stepper, Switch } from '../controls/Inputs';
import { Field, Section } from '../controls/Section';
import { Chips, Tiles } from '../controls/Tiles';
import type { TileOption } from '../controls/Tiles';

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
  'Laptop DJ software (MIDI)', 'Open-source DJ software', 'Tablet and phone DJ apps', 'Stems-capable software', 'Standalone, no computer',
].map((s) => ({ value: s, label: s }));

export default function ConnectStep() {
  const system = useBuilder((s) => s.build.system);
  const setSystem = useBuilder((s) => s.setSystem);
  const count = (label: string, key: 'micInputs' | 'lineInputs' | 'phonoInputs' | 'mediaSlots' | 'usbPorts', min: number, max: number, help?: string) => (
    <Field label={label} help={help} inline>
      <Stepper label={label} value={system[key]} min={min} max={max} onChange={(v) => setSystem({ [key]: v })} />
    </Field>
  );
  return (
    <>
      <div className="step-intro">
        <h2 className="step-title">Plug it in</h2>
        <p className="step-sub">Decide how it plays, how it is powered and what it connects to.</p>
      </div>

      <Section title="How it plays">
        <Tiles label="How it plays" options={MODES} value={system.mode} onChange={(v) => setSystem({ mode: v })} columns={3} />
      </Section>

      <Section title="Sound card">
        <Tiles label="Sound card" options={AUDIO} value={system.audio} onChange={(v) => setSystem({ audio: v })} />
      </Section>

      <Section title="Power">
        <Tiles label="Power" options={POWER} value={system.power} onChange={(v) => setSystem({ power: v })} columns={3} />
      </Section>

      <Section title="Outputs">
        <Field label="Master outputs"><Chips label="Master outputs" options={MASTER} value={system.masterOut} onChange={(v) => setSystem({ masterOut: v })} /></Field>
        <Field label="Booth out" help="A second output for the monitors next to you." inline>
          <Switch label="Booth out" checked={system.boothOut} onChange={(v) => setSystem({ boothOut: v })} />
        </Field>
        <Field label="Headphone jacks"><Chips label="Headphone jacks" options={PHONES} value={system.headphones} onChange={(v) => setSystem({ headphones: v })} /></Field>
      </Section>

      <Section title="Inputs and ports">
        {count('Mic inputs', 'micInputs', 0, 2)}
        {count('Line inputs', 'lineInputs', 0, 4, 'For media players and other line-level gear.')}
        {count('Phono inputs', 'phonoInputs', 0, 4, 'For turntables.')}
        {count('Media slots', 'mediaSlots', 0, 3, 'USB drive and card slots for standalone playback.')}
        {count('Laptop USB ports', 'usbPorts', 1, 2, 'Two ports make DJ changeovers seamless.')}
        <Field label="Link" help="Network port to sync several players." inline>
          <Switch label="Link" checked={system.link} onChange={(v) => setSystem({ link: v })} />
        </Field>
      </Section>

      <Section title="Works with" hint="Tell us what you plan to play with. Pick any that apply.">
        <Chips label="Works with" options={SOFTWARE} value={system.software} onChange={(v) => setSystem({ software: v })} />
      </Section>
    </>
  );
}
