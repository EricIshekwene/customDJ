/**
 * Round 8 parts: audio sockets you can see. A headphone or microphone socket set into the top panel or the front
 * wall, where a real unit has them (the sound card behind it is still chosen in the System step).
 */
import type { ModuleDef } from '../../types';
import { bool, opt, select, str, text, toggle } from '../helpers';
import { finish, hgroup, item } from '../mixer/kit';
import type { Item } from '../mixer/kit';

/** flange diameter of each socket, mm */
export const SOCKET_SIZES: Record<string, number> = { 'jack-6.35': 13, 'jack-3.5': 8, xlr: 24, combo: 26 };
const SOCKET_LEGEND: Record<string, string> = { 'jack-6.35': 'PHONES', 'jack-3.5': 'PHONES', xlr: 'MIC', combo: 'MIC' };

export const socket: ModuleDef = {
  type: 'socket',
  name: 'Headphone or mic socket',
  category: 'single',
  scope: 'global',
  unique: false,
  blurb: 'A socket for your headphones or a microphone, on the top or on the front edge where you can reach it.',
  origin: 'The front edge of performance controllers and club mixers',
  suggestedFor: ['controller', 'mixer', 'player'],
  faces: ['top', 'front'],
  params: [
    select('kind', 'Socket', 'Layout', 'phones', [
      opt('phones', 'Headphones', 'Where your headphones plug in.'),
      opt('mic', 'Microphone', 'Where a microphone plugs in.'),
    ], { help: 'What plugs in here. Remember to add it in the Connect step too, so the sound card has the matching output or input.' }),
    select('phonesPlug', 'Headphone plug size', 'Size', 'both', [
      opt('both', 'Large and small', 'One socket of each size, so any headphones fit without an adaptor.'),
      opt('6.35', 'Large (6.35 mm)', 'The big plug of DJ headphones.'),
      opt('3.5', 'Small (3.5 mm)', 'The small plug of everyday headphones.'),
    ], { visibleIf: { key: 'kind', in: ['phones'] }, help: 'The size of the headphone plug.' }),
    select('micPlug', 'Microphone plug', 'Size', 'combo', [
      opt('combo', 'Both kinds in one', 'One socket that takes the three-pin plug and the large jack plug.'),
      opt('xlr', 'Three-pin (XLR)', 'The round three-pin plug of stage microphones.'),
      opt('jack', 'Large jack (6.35 mm)', 'The plug of simple microphones.'),
    ], { visibleIf: { key: 'kind', in: ['mic'] }, help: 'The kind of microphone plug.' }),
    toggle('label', 'Printed label', 'Look', true, { help: 'Prints PHONES or MIC by the socket.' }),
    text('legend', 'Your label', 'Look', '', { visibleIf: { key: 'label', in: [true] }, help: 'Leave empty for the standard word.' }),
  ],
  layout(p, ctx) {
    const mic = str(p, 'kind', 'phones') === 'mic';
    const medias: Array<'jack-6.35' | 'jack-3.5' | 'xlr' | 'combo'> = mic
      ? [({ combo: 'combo', xlr: 'xlr', jack: 'jack-6.35' } as const)[str(p, 'micPlug', 'combo') as 'combo' | 'xlr' | 'jack'] ?? 'combo']
      : str(p, 'phonesPlug', 'both') === '6.35' ? ['jack-6.35'] : str(p, 'phonesPlug', 'both') === '3.5' ? ['jack-3.5'] : ['jack-6.35', 'jack-3.5'];
    const own = str(p, 'legend').trim().slice(0, 12).toUpperCase();
    const labelled = bool(p, 'label', true);
    const sockets: Item[] = medias.map((media, i) => item({
      id: `socket-${i + 1}`, kind: 'switch', style: 'slot', media, positions: 1, w: SOCKET_SIZES[media], h: SOCKET_SIZES[media],
      role: 'custom', legend: labelled && i === 0 ? own || SOCKET_LEGEND[media] : undefined, legendPos: labelled && i === 0 ? 'above' : 'none',
    }));
    return finish(hgroup(sockets, 6), [], ctx, { mirror: false });
  },
};
