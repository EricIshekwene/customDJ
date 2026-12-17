import type { SystemSpec } from '../core/types';

/** One line of the rear-panel summary. `icon` names a glyph of the Connect step. */
export interface Port { id: string; icon: 'usb' | 'out' | 'phones' | 'mic' | 'line' | 'media' | 'link' | 'power' | 'midi'; name: string; note: string; meta: string }

/** The most MIDI sockets a build can have. */
export const MIDI_MAX = 4;
/** How many five-pin MIDI sockets the build has: 0 to 4, whatever an older or a loaded build carries. */
export function midiCount(sys: SystemSpec): number {
  const n = (sys as { midiPorts?: unknown }).midiPorts;
  return typeof n === 'number' && Number.isFinite(n) ? Math.min(MIDI_MAX, Math.max(0, Math.round(n))) : 0;
}

const POWER_PORTS: Record<string, { name: string; note: string }> = {
  'usb-bus': { name: 'Power over USB', note: 'Shares the laptop cable' },
  'dc-adapter': { name: 'DC power inlet', note: 'For the external power brick' },
  'internal-psu': { name: 'Mains inlet', note: 'Standard mains cable' },
  battery: { name: 'Charging port', note: 'Tops up the built-in battery' },
};

/** The sockets the Connect choices put on the back panel. Display only, read straight from the spec. */
export function portsOf(sys: SystemSpec): Port[] {
  const ports: Port[] = [];
  const x = (n: number) => `×${n}`;
  const midi = midiCount(sys);
  if (sys.mode !== 'standalone') ports.push({ id: 'usb', icon: 'usb', name: 'USB to laptop', note: sys.usbPorts > 1 ? 'Two laptops for changeovers' : 'Data and control', meta: x(sys.usbPorts) });
  if (sys.masterOut.length) ports.push({ id: 'master', icon: 'out', name: 'Master out', note: sys.masterOut.map((m) => m.toUpperCase()).join(', '), meta: x(sys.masterOut.length) });
  if (sys.boothOut) ports.push({ id: 'booth', icon: 'out', name: 'Booth out', note: 'For the monitors next to you', meta: x(1) });
  if (sys.headphones.length) ports.push({ id: 'phones', icon: 'phones', name: 'Headphones', note: sys.headphones.map((h) => `${h} mm`).join(', '), meta: x(sys.headphones.length) });
  if (sys.micInputs) ports.push({ id: 'mic', icon: 'mic', name: 'Mic in', note: 'Combo socket', meta: x(sys.micInputs) });
  if (sys.lineInputs) ports.push({ id: 'line', icon: 'line', name: 'Line in', note: 'Stereo pair each', meta: x(sys.lineInputs) });
  if (sys.phonoInputs) ports.push({ id: 'phono', icon: 'line', name: 'Phono in', note: 'With ground post', meta: x(sys.phonoInputs) });
  if (midi) ports.push({ id: 'midi', icon: 'midi', name: 'MIDI sockets', note: 'Five-pin, for drum machines and synths', meta: x(midi) });
  if (sys.mediaSlots) ports.push({ id: 'media', icon: 'media', name: 'Media slots', note: 'USB drives and cards', meta: x(sys.mediaSlots) });
  if (sys.link) ports.push({ id: 'link', icon: 'link', name: 'Link', note: 'Network sync between players', meta: x(1) });
  const power = POWER_PORTS[sys.power] ?? { name: 'Power', note: '' };
  ports.push({ id: 'power', icon: 'power', ...power, meta: sys.power === 'usb-bus' ? 'Shared' : x(1) });
  return ports;
}

/** The same list as short labels for the Review step: "Master out ×2", "MIDI sockets ×1". */
export function socketSummary(sys: SystemSpec): string[] {
  return portsOf(sys).map((p) => (p.meta.startsWith('×') && p.meta !== '×1' ? `${p.name} ${p.meta}` : p.meta === 'Shared' ? p.name : p.name));
}
