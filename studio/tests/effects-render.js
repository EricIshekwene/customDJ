// Standalone, silent native Web Audio verification. All samples are generated
// locally and the graph only uses OfflineAudioContext.
import { DeckEngine } from '../web/audio.js'
import { COLOR_FX, MAIN_FX } from '../web/effects.js'
const rate = 44100,
  n = rate * 1.2
async function render(id, color) {
  const ctx = new OfflineAudioContext(2, n, rate)
  const engine = new DeckEngine(2, () => ctx)
  engine.set('mixer.fx_depth', 0.75)
  engine.set('mixer.fx_parameter', 0.5)
  if (color) {
    engine.press('mixer.chfx_sel_' + id)
    engine.set('mixer.ch1_fx', 0.085)
  } else if (id) {
    engine.press('mixer.main_fx_' + id)
    engine.hold('mixer.fx_paddle_left', true)
  }
  engine._activate()
  if (color) {
    // Repeated live adjustments must be valid on a running processor.
    engine.set('mixer.ch1_fx', 0.2)
    engine.set('mixer.ch1_fx', 0.085)
  }
  const input = ctx.createBuffer(2, n, rate)
  for (let c = 0; c < 2; c++) {
    const raw = input.getChannelData(c)
    for (let i = 0; i < n; i++) {
      const t = i / rate,
        b = t % 0.19,
        f = 220 + c * 31
      raw[i] =
        t > 0.94
          ? 0
          : (0.48 * Math.sin(2 * Math.PI * f * t) +
              0.21 * Math.sin(2 * Math.PI * (t * 420 + t * t * 1100)) +
              0.15 * Math.sin(2 * Math.PI * 4133 * t)) *
            Math.exp(-12 * b)
    }
  }
  engine.tracks.L.buffer = input
  engine.toggle('L')
  const signal = await ctx.startRendering()
  return signal.getChannelData(0)
}
const db = (rms) => (20 * Math.log10(rms)).toFixed(2)
function row(title, signal, base, score, delta) {
  const line = document.createElement('section')
  const name = document.createElement('span'),
    canvas = document.createElement('canvas')
  name.textContent = title
  canvas.width = 1400
  canvas.height = 64
  const c = canvas.getContext('2d')
  function wave(data, fill) {
    c.fillStyle = fill
    const k = Math.floor(data.length / canvas.width)
    for (let i = 0; i < canvas.width; i++) {
      let peak = 0
      for (let j = 0; j < k; j++) peak = Math.max(peak, Math.abs(data[i * k + j]))
      const h = Math.max(1, Math.min(64, peak * 270))
      c.fillRect(i, 32 - h / 2, 1, h)
    }
  }
  wave(base, '#d3dae2')
  if (signal !== base) wave(signal, delta > 0.0004 ? '#2661d3' : '#ac2a43')
  line.append(name, canvas)
  for (const value of [score, delta]) {
    const cell = document.createElement('output')
    cell.textContent = value ? db(value) : '–'
    line.append(cell)
  }
  document.querySelector('main').append(line)
}
const rms = (signal) => Math.sqrt(signal.reduce((a, v) => a + v * v, 0) / signal.length)
const summary = document.getElementById('summary')
try {
  const base = await render(0, false)
  row('Bypass', base, base, rms(base), 0)
  let checked = 0,
    total = 0
  const bad = []
  for (const [list, color] of [
    [MAIN_FX, false],
    [COLOR_FX, true],
  ]) {
    for (const [i, fx] of list.entries()) {
      const title = color ? 'CH · ' + fx : fx
      const signal = await render(i + 1, color)
      const score = rms(signal),
        delta = rms(signal.map((v, k) => v - base[k]))
      if (signal.every(Number.isFinite) && score > 0.0002 && delta > 0.0004) checked++
      else bad.push(title)
      total++
      row(title, signal, base, score, delta)
      summary.textContent = 'Checked ' + total + ' effects'
    }
  }
  summary.textContent =
    checked + ' / ' + total + ' effects passed · finite output and audible-range signal changes'
  if (bad.length) summary.textContent += ' · Review ' + bad.join(', ')
  summary.dataset.result = bad.length ? 'fail' : 'pass'
} catch (e) {
  summary.textContent = 'Failed · ' + e.message
  summary.dataset.result = 'fail'
}
