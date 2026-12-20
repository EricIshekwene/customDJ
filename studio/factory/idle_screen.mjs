// Static model previews use the same readout and idle engine as the editor.
import { createCanvas } from '@napi-rs/canvas'
import { DeckEngine } from '../web/audio.js'
import { drawInstrument, instrument } from '../web/instruments.js'
const [device, id, w, d] = process.argv.slice(2)
const screen = instrument({ device, id })
if (!screen) throw new Error('Unknown readout ' + device + '/' + id)
const canvas = createCanvas(720, Math.round((720 * Number(d)) / Number(w)))
drawInstrument(canvas, screen, new DeckEngine(device === 'ddj-flx10' ? 4 : 2))
process.stdout.write(canvas.toBuffer('image/png'))
