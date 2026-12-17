import type { BaseKind, Connector, SystemSpec } from './types';

export interface PanelConnector {
  connector: Connector;
  face: 'rear' | 'front';
  label: string;
}

/** The sockets a SystemSpec implies. Used by pricing (IO cost) and by the 3D scene (rear / front panel). */
/**
 * `base` is optional (old callers pass the spec alone). A turntable labels its output PHONO / LINE and always has a
 * ground post beside it.
 */
export function deriveConnectors(s: SystemSpec, base?: BaseKind): PanelConnector[] {
  const turntable = base === 'turntable';
  const out: PanelConnector[] = [];
  if (s.power === 'internal-psu') out.push({ connector: 'iec', face: 'rear', label: 'AC IN' });
  if (s.power === 'dc-adapter') out.push({ connector: 'dc-in', face: 'rear', label: 'DC IN' });
  for (let i = 0; i < s.usbPorts; i++) out.push({ connector: 'usb-c', face: 'rear', label: s.usbPorts > 1 ? `USB ${String.fromCharCode(65 + i)}` : 'USB' });
  if (s.link) out.push({ connector: 'ethernet', face: 'rear', label: 'LINK' });
  if (s.audio !== 'none') {
    for (const m of s.masterOut) {
      out.push({ connector: m === 'xlr' ? 'xlr-pair' : m === 'rca' ? 'rca-pair' : 'trs-pair', face: 'rear', label: turntable ? 'PHONO / LINE' : 'MASTER' });
    }
    if (turntable && s.masterOut.length > 0 && s.phonoInputs <= 0) out.push({ connector: 'ground-post', face: 'rear', label: 'GND' });
    if (s.boothOut) out.push({ connector: 'trs-pair', face: 'rear', label: 'BOOTH' });
    for (let i = 0; i < s.lineInputs; i++) out.push({ connector: 'rca-in-pair', face: 'rear', label: `LINE ${i + 1}` });
    for (let i = 0; i < s.phonoInputs; i++) out.push({ connector: 'rca-in-pair', face: 'rear', label: `PHONO ${i + 1}` });
    if (s.phonoInputs > 0) out.push({ connector: 'ground-post', face: 'rear', label: 'GND' });
    for (let i = 0; i < s.micInputs; i++) out.push({ connector: 'mic-combo', face: 'rear', label: s.micInputs > 1 ? `MIC ${i + 1}` : 'MIC' });
    for (const h of s.headphones) out.push({ connector: h === '6.35' ? 'phones-6.35' : 'phones-3.5', face: 'front', label: 'PHONES' });
  }
  for (let i = 0; i < s.mediaSlots; i++) out.push({ connector: i === 0 ? 'usb-a' : i === 1 ? 'sd' : 'usb-a', face: 'front', label: i === 1 ? 'SD' : 'USB MEDIA' });
  return out;
}
