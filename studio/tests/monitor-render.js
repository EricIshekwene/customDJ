// Silent native Web Audio regression. Sine amplitudes use an integer-cycle
// projection on the last 250 ms after the initial ramps and filter transients.
import { DeckEngine } from '../web/audio.js'

const rate = 48000,
  n = 0.5 * rate
const cases = [
  ['Stereo master', 'main', {}, ['B', 'B']],
  ['Headphones', 'phones', {}, ['A', 'A']],
  ['Cue at +6 dB trim', 'phones', { trim: 0.75 }, ['A', 'A']],
  ['Cue at −12 dB trim', 'phones', { trim: 0.25 }, ['A', 'A']],
  ['Muted headphones', 'phones', { level: 0 }, ['', '']],
  ['Cue / master center', 'phones', { mix: 0.5 }, ['AB', 'AB']],
  ['Master in phones', 'phones', { mix: 1 }, ['B', 'B']],
  ['Channel blend left', 'phones', { cross: 0 }, ['A', 'A']],
  ['Channel blend right', 'phones', { cross: 1 }, ['B', 'B']],
  ['Master cue', 'phones', { master: true }, ['AB', 'AB']],
  ['Split cue', 'split', { mix: 0.75 }, ['A', 'B']],
  ['Four outputs', 'four', {}, ['B', 'B', 'A', 'A']],
]
function measure(a, hz) {
  let re = 0,
    im = 0
  for (let i = n / 2; i < n; i++) {
    const phase = (i * 2 * Math.PI * hz) / rate
    re += a[i] * Math.cos(phase)
    im += a[i] * Math.sin(phase)
  }
  return (4 * Math.hypot(re, im)) / n
}
async function render(mode, opts) {
  const channels = mode === 'four' ? 4 : 2
  const ctx = new OfflineAudioContext(channels, n, rate)
  const engine = new DeckEngine(2, () => ctx)
  engine.set('mixer.fader_ch1', 0)
  engine.set('mixer.fader_ch2', 1)
  engine.set('mixer.ch1_level', opts.trim ?? 0.5)
  engine.set('mixer.cue_level', opts.level ?? 0.65)
  engine.set('mixer.cue_mix', opts.mix ?? 0)
  if (opts.cross !== undefined) engine.set('mixer.cue_crossfader', opts.cross)
  else engine.press('mixer.cue_ch1')
  if (opts.master) engine.press('mixer.master_cue')
  engine._activate()
  if (!engine.setOutput(mode)) throw Error('Output mode unavailable in this offline renderer.')
  for (const [i, s] of engine.sides.entries()) {
    const raw = ctx.createBuffer(2, n, rate)
    const freq = i ? 880 : 220
    for (let c = 0; c < 2; c++) {
      const data = raw.getChannelData(c)
      for (let j = 0; j < n; j++) data[j] = 0.09 * Math.sin((j * 2 * Math.PI * freq) / rate)
    }
    engine.tracks[s].buffer = raw
    engine.toggle(s)
  }
  const buffer = await ctx.startRendering()
  return Array.from({ length: channels }, (_, i) =>
    [220, 880].map((f) => measure(buffer.getChannelData(i), f)),
  )
}
const db = (v) => 20 * Math.log10(v)
function paint(name, readings, passed) {
  const row = document.createElement('section'),
    title = document.createElement('span')
  title.textContent = name
  row.append(title)
  for (let i = 0; i < 4; i++) {
    const cell = document.createElement('output')
    const pair = readings[i]
    if (pair) {
      cell.textContent = pair.map((v) => (v < 0.000001 ? '−∞' : db(v).toFixed(1))).join(' / ')
      for (const v of pair) {
        const bar = document.createElement('i')
        bar.style.setProperty('--v', Math.min(100, Math.max(0, (db(v) + 72) / 0.72)) + '%')
        cell.append(bar)
      }
    } else cell.textContent = '—'
    row.append(cell)
  }
  const result = document.createElement('strong')
  result.textContent = passed ? 'Pass' : 'Fail'
  if (!passed) result.className = 'bad'
  row.append(result)
  document.querySelector('main').append(row)
}
let passed = 0,
  reference = 0
const summary = document.getElementById('summary')
try {
  for (const [name, mode, opts, expected] of cases) {
    const output = await render(mode, opts)
    let ok = output.every((pair, i) =>
      pair.every(
        (v, n) => Number.isFinite(v) && (expected[i].includes('AB'[n]) ? v > 0.001 : v < 0.000001),
      ),
    )
    if (name === 'Headphones') reference = output[0][0]
    if (opts.trim) {
      const expectedTrim = opts.trim > 0.5 ? 6 : -12
      if (Math.abs(db(output[0][0] / reference) - expectedTrim) > 0.05) ok = false
    }
    if (ok) passed++
    paint(name, output, ok)
  }
  summary.dataset.result = passed === cases.length ? 'pass' : 'fail'
  summary.textContent =
    passed +
    ' / ' +
    cases.length +
    ' routes passed · 48 kHz · unwanted tone below −120 dBFS · trim within 0.05 dB'
} catch (error) {
  summary.dataset.result = 'fail'
  summary.textContent = 'Failed · ' + error.message
}
