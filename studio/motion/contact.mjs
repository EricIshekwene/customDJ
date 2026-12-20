// A side-by-side sheet for checking matching timing and different hardware.
import { createCanvas, loadImage, GlobalFonts } from '@napi-rs/canvas'
import { fileURLToPath } from 'node:url'
import { join, resolve } from 'node:path'
import { writeFileSync, readFileSync } from 'node:fs'

const here = fileURLToPath(new URL('.', import.meta.url))
const root = resolve(process.env.MOTION_OUT || join(here, '.build'))
const source = process.argv.includes('--movie') ? 'frames' : 'checks'
const shots = [
  [1, 'A', 'Opening'],
  [35, 'B', 'Start'],
  [48, 'B', 'Hot cue 2'],
  [70, 'C', 'Platter'],
  [78, 'C', 'Platter'],
  [108, 'D', 'Crossfade'],
  [156, 'E', 'Wide'],
]
GlobalFonts.registerFromPath(join(here, '../assets/BarlowCondensed-600.woff2'), 'Barlow Condensed')
const w = 576,
  h = 324,
  gap = 12,
  left = 168,
  pad = 34
const width = left + 2 * w + gap + pad
const canvas = createCanvas(width, 105 + (h + gap) * shots.length + 38)
const g = canvas.getContext('2d')
g.fillStyle = '#121720'
g.fillRect(0, 0, width, canvas.height)
function ink(x, y, msg, size, color = '#f7f7f9') {
  g.fillStyle = color
  g.font = '600 ' + size + 'px "Barlow Condensed", sans-serif'
  g.fillText(msg, x, y)
}
ink(pad, 38, 'MOTION   /   TWO CONTROL SURFACES', 18, '#a5b3c5')
ink(width - 178, 38, '6.5 s   /   24 FPS', 18, '#a5b3c5')
ink(left, 88, '01     MOTOR DRIVE', 27)
ink(left + w + gap, 88, '02     PASSIVE JOG', 27)
for (const [row, [frame, shot, label]] of shots.entries()) {
  const y = 105 + row * (h + gap)
  ink(pad, y + 38, shot + '   •   ' + String(frame).padStart(3, '0'), 19, '#87d9f6')
  ink(pad, y + 70, label, 24)
  ink(pad, y + 96, ((frame - 1) / 24).toFixed(2) + ' s', 18, '#a5b3c5')
  for (const [col, part] of ['performer', 'four'].entries()) {
    const img = await loadImage(
      readFileSync(join(root, part, source, String(frame).padStart(4, '0') + '.jpg')),
    )
    g.drawImage(img, left + col * (w + gap), y, w, h)
  }
}
writeFileSync(join(root, 'contact-' + source + '.jpg'), canvas.toBuffer('image/jpeg', 94))
