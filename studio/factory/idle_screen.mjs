// Static model previews use the same readout and idle engine as the editor.
import { createCanvas } from '@napi-rs/canvas'
import { DeckEngine } from '../web/audio.js'
import { drawInstrument, instrument } from '../web/instruments.js'
import { nxsJog, playerDisplay } from '../lab/waves.js'
const [device, id, w, d] = process.argv.slice(2)
const screen = instrument({ device, id })
const nxs = (device === 'cdj-2000nxs2' && id === 'hood.display') ||
  (['cdj-2000nxs2', 'xdj-1000mk2'].includes(device) && id === 'jog.wheel')
if (!nxs && !screen) throw new Error('Unknown readout ' + device + '/' + id)
const canvas = createCanvas(720, Math.round((720 * Number(d)) / Number(w)))
const engine = new DeckEngine(['ddj-flx10','denon-dj-prime-4'].includes(device) ? 4 : 2)
if (nxs) (id === 'hood.display' ? playerDisplay : nxsJog)(canvas, engine, 'L')
else drawInstrument(canvas, screen, engine, device==='denon-dj-prime-4' && id==='deck_right.jog' ? 'R':'L')
process.stdout.write(canvas.toBuffer('image/png'))
