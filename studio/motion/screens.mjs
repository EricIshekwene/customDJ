// Offline transport for an editable silent product study. All trace samples
// and titles come from the same local PCM generator used by the live decks.
import { createCanvas, GlobalFonts } from '@napi-rs/canvas'
import { fileURLToPath } from 'node:url'
import { join } from 'node:path'
import { mkdirSync, writeFileSync } from 'node:fs'
import { DeckEngine } from '../web/audio.js'
import { Wheel, wheelProfile, OMEGA, ramp } from '../web/mechanics.js'

const [variant, root] = process.argv.slice(2)
const engine = new DeckEngine()
const motor = variant === 'performer'
const frameCount = 156,
  fps = 24,
  cols = 13,
  rows = 12
const tau = Math.PI * 2,
  speed = OMEGA
const profile = wheelProfile({
  device: 'rane-' + variant,
  style: motor ? 'platter_motorized' : 'touch_jog',
})
for (const track of Object.values(engine.tracks)) track.wheel = new Wheel(profile)
GlobalFonts.registerFromPath(
  fileURLToPath(new URL('../assets/BarlowCondensed-600.woff2', import.meta.url)),
  'Barlow Condensed',
)
mkdirSync(root, { recursive: true })

function ease(x) {
  const t = Math.min(1, Math.max(0, x))
  return t * t * (3 - 2 * t)
}

function pose(side, frame) {
  const track = engine.tracks[side]
  const left = side === 'L'
  const elapsed = (frame - (left ? 35 : 1)) / fps
  // A rigid motor reaches full rate after 150 ms. The passive jog is
  // nudged back and forth once to jog the transport, then rests.
  const spin = Math.max(0, elapsed)
  const accelerated = ramp(0, 1, profile.start, spin).distance
  const touch =
    left && !motor
      ? -0.64 * ease((frame - 64) / 7) +
        1.23 * ease((frame - 72) / 10) -
        0.3 * ease((frame - 81) / 6)
      : 0
  const rotor = motor ? speed * (left ? accelerated : elapsed + 2.4) : touch
  const playing = !left || elapsed >= 0
  const time = left
    ? (frame < 48 ? spin : track.cues[1] + (frame - 48) / fps) + touch / speed
    : elapsed + 2.4
  const hot = left && frame >= 48 && frame < 54 ? 2 : 0
  const angle = motor ? rotor : speed * time
  const level = rms(track, time, playing)
  const pos = {
    rotor,
    angle,
    playing,
    time,
    speed: playing ? (left ? Math.min(1, spin / profile.start) : 1) : 0,
    hot,
    level,
  }
  Object.assign(track, pos)
  Object.assign(track.wheel, { angle: rotor % tau, speed: pos.speed, jogAngle: touch })
  const actual = engine.state(side)
  if (Math.abs(Math.sin((actual.angle - angle) / 2)) > 1e-6)
    throw new Error('LCD phase drift at ' + frame)
  return pos
}

function rms(t, time, playing) {
  if (!playing) return 0
  const end = Math.round(time * t.sr)
  const samples = Math.floor(t.sr / fps)
  let sum = 0
  for (const ch of t.channels)
    for (let i = end - samples; i < end; i++) {
      const v = ch[(i + ch.length) % ch.length]
      sum += v * v
    }
  return Math.min(1, 3.7 * Math.sqrt(sum / (samples * t.channels.length)))
}

function circular(canvas, side) {
  const t = engine.state(side)
  const ctx = canvas.getContext('2d'),
    color = side === 'L' ? '#69b3ff' : '#68f0da'
  ctx.save()
  ctx.setTransform(
    canvas.width / 360,
    0,
    0,
    canvas.height / 360,
    canvas.width / 2,
    canvas.height / 2,
  )
  ctx.fillStyle = '#090c10'
  ctx.fillRect(-180, -180, 360, 360)
  const arc = (span, shade) => {
    ctx.lineWidth = 15
    ctx.strokeStyle = shade
    ctx.beginPath()
    ctx.arc(0, 0, 156, -Math.PI / 2, -Math.PI / 2 + span)
    ctx.stroke()
  }
  arc(tau, '#303641')
  arc((tau * t.time) / t.duration, color)
  ctx.fillStyle = '#fff'
  ctx.textAlign = 'center'
  ctx.font = '600 51px Barlow Condensed,sans-serif'
  ctx.fillText(t.bpm.toFixed(1), 0, -55)
  const rem = t.duration - t.time
  ctx.font = '600 38px Barlow Condensed,sans-serif'
  ctx.fillText(
    '−0:' + String(Math.floor(rem)).padStart(2, '0') + '.' + (Math.floor(rem * 10) % 10),
    0,
    91,
  )
  const data = engine.tracks[side].peaks
  for (let x = -128; x < 128; x += 3) {
    const i = 4 * Math.floor(((t.time + x / 82) * data.length) / (t.duration * 4))
    if (i < 0 || i >= data.length) continue
    const y = 1 + 48 * Math.max(data[i], data[i + 1])
    ctx.fillStyle = data[i + 2] > 0.3 ? '#ff9d70' : color
    ctx.fillRect(x, -y, 2, y * 2)
  }
  ctx.fillStyle = 'white'
  ctx.fillRect(-1.5, -40, 3, 80)
  ctx.rotate(t.angle)
  ctx.fillRect(-4, -177, 8, 42)
  ctx.restore()
}

const take = { variant, fps, frameCount, cols, rows, L: [], R: [] }
for (const side of ['L', 'R']) {
  const width = side === 'L' ? 288 : 144,
    height = motor ? (width * 4) / 3 : width
  const tile = createCanvas(width, height),
    atlas = createCanvas(width * cols, height * rows)
  const context = atlas.getContext('2d')
  for (let i = 0; i < frameCount; i++) {
    take[side].push(pose(side, i + 1))
    if (motor) engine.draw(side, tile)
    else circular(tile, side)
    context.drawImage(tile, (i % cols) * width, Math.floor(i / cols) * height)
  }
  writeFileSync(join(root, side + '.png'), atlas.toBuffer('image/png'))
  const pads = createCanvas(800, 86)
  engine.drawPads(side, pads)
  writeFileSync(join(root, 'pads-' + side + '.png'), pads.toBuffer('image/png'))
}
const fx = createCanvas(360, 120)
engine.drawFx(fx)
writeFileSync(join(root, 'effect.png'), fx.toBuffer('image/png'))
writeFileSync(join(root, 'take.json'), JSON.stringify(take))
