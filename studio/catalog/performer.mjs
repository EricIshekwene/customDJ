// Keep matching common.py in the V2 Blender source. Dossier instance and
// template IDs stay stable as measurements supersede the original values.
import { readFileSync } from 'node:fs'
const read = (file) =>
  JSON.parse(readFileSync(new URL('../model/' + file + '.json', import.meta.url), 'utf8'))
export function alignPerformer(data) {
  const measurements = read('measurements'),
    outlines = read('outlines'),
    details = read('measured_details')
  const ref = read('reference')
  const {offsets}=JSON.parse(readFileSync(new URL('../inspection/performer-offsets.json',import.meta.url),'utf8'))
  const faderHeights = { pitch_fader: 12.3, crossfader: 15.5, channel_fader: 14.5 }
  const base = new Map(
    ['top', 'front', 'rear'].flatMap((face) => ref[face + '_panel'].controls.map((p) => [p.id, p])),
  )
  for (const face of ['top', 'front', 'rear']) {
    for (const q of data[face + '_panel'].controls) {
      const { type: t, id } = q
      Object.assign(q, base.get(id), measurements[id])
      if(offsets[id])q.x=Number((q.x+offsets[id].dx).toFixed(3))
      const [w, d] = outlines[id.replace(/pad_mode_1$/, 'pad_mode_2')]
      if (face === 'front' && t === 'knob') q.dia = w
      if (face === 'rear') {
        if ('w' in q) Object.assign(q, { w, hgt: d })
        else if ('dia' in q && !id.includes('rca')) q.dia = w
      }
      if (face !== 'top') continue
      if (['button', 'performance_pad', 'display', 'led_meter'].includes(t)) Object.assign(q, { w, d })
      if (['knob', 'encoder', 'rotary_switch', 'joystick', 'jog_wheel'].includes(t)) q.dia = w
      if (['knob', 'encoder'].includes(t)) q.h = 16.5
      if (t === 'jog_wheel') q.h = 17.44
      if (t in faderHeights) {
        Object.assign(q.cap, { w, d, h: faderHeights[t] })
        if (t === 'pitch_fader')
          Object.assign(q.slot, {
            x: q.x,
            y0: details.deck_pitch_slot_y[0],
            y1: details.deck_pitch_slot_y[1],
          })
        if (t === 'channel_fader') {
          Object.assign(q.slot, { x: q.x, y0: 264.5, y1: 318.172 })
          // Match the stock pose in model/scene.py. In Play, the engine
          // independently controls channel gain and animated thumb position.
          q.y = (q.slot.y0 + q.slot.y1) / 2 + (/[12]$/.test(id) ? -20 : 20)
        }
        if (t === 'crossfader') q.slot.y = q.y
      }
    }
  }
}
