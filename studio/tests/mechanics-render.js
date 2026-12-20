// Native offline test. Count interpolated positive zero crossings on actual
// PCM instead of sampling engine state, AudioParam values or wall-clock time.
import { DeckEngine } from '../web/audio.js'
const rate = 48000,
  n = Math.round(1.6 * rate)
const cases = [
  ['MK7 · 33⅓', 'sl-1200mk7', 33, 0.5, 200, 400],
  ['MK7 · 45', 'sl-1200mk7', 45, 0.5, 200, 540],
  ['MK7 · 45 +8%', 'sl-1200mk7', 45, 1, 200, 583.2],
  ['PLX · 33⅓', 'plx-1000', 33, 0.5, 400, 400],
  ['Control disc · 45', 'rane-twelve-mkii', 45, 0.5, 400, 400],
  ['Motor · 45', 'ddj-rev7', 45, 0.5, 400, 400],
  ['Passive wheel', 'cdj-3000', 33, 0.5, 400, 400],
]
function frequency(data, time) {
  const center = Math.round(time * rate),
    half = Math.round(0.033 * rate)
  let first,
    last,
    count = 0
  for (let i = Math.max(1, center - half); i < Math.min(data.length, center + half); i++) {
    if (data[i] > 0 && data[i - 1] <= 0) {
      last = i - data[i] / (data[i] - data[i - 1])
      if (!count) first = last
      count++
    }
  }
  return count > 1 ? ((count - 1) * rate) / (last - first) : 0
}
async function render(device, rpm, pitch) {
  const analog = device === 'sl-1200mk7' || device === 'plx-1000'
  const ctx = new OfflineAudioContext(2, n, rate)
  const engine = new DeckEngine(4, () => ctx)
  const style = device === 'cdj-3000' ? 'jog_scalloped_display' : 'platter'
  engine.mechanicsLayout([
    { device, type: analog ? 'turntable_platter' : 'jog_wheel', style, role: 'deck_left.jog' },
  ])
  const raw = ctx.createBuffer(2, n, rate)
  for (let c = 0; c < 2; c++) {
    const data = raw.getChannelData(c)
    for (let i = 0; i < n; i++) data[i] = 0.08 * Math.sin((i * 2 * Math.PI * 400) / rate)
  }
  engine.tracks.L.buffer = raw
  if (rpm === 45) engine.press('deck_left.speed_45')
  engine.set('deck_left.pitch_fader', pitch)
  engine.toggle('L')
  const buffer = await ctx.startRendering()
  return buffer.getChannelData(0)
}
// Each second has its own tone. Rewinding from t=4.25 must play second 3,
// then second 1. After eight beats, the original source reaches second 8.
async function reverse() {
  const ctx = new OfflineAudioContext(2, Math.round(4.3 * rate), rate)
  const engine = new DeckEngine(4, () => ctx)
  const samples = new Float32Array(9 * rate)
  for (let i = 0; i < samples.length; i++) {
    const hz = 200 + 100 * Math.floor(i / rate)
    samples[i] = 0.08 * Math.sin((2 * Math.PI * hz * i) / rate)
  }
  Object.assign(engine.tracks.L, {
    sr: rate,
    duration: 9,
    channels: [samples, samples],
    buffer: null,
    demo: false,
    bpm: 120,
  })
  engine.seek('L', 4.25)
  engine.toggle('L')
  if (!engine.hold('deck_left.slip_reverse', true)) throw Error('Slip reverse unavailable')
  const data = (await ctx.startRendering()).getChannelData(0)
  const hz = [0.4, 2.7, 4.13].map((t) => frequency(data, t))
  const ok = hz.every((value, i) => Math.abs(value - [500, 300, 1000][i]) < 0.5)
  return { ok, text: 'Slip reverse ' + hz.map((n) => n.toFixed(1)).join(' → ') + ' Hz' }
}
const summary = document.getElementById('summary')
let passed = 0
try {
  for (const [name, device, rpm, pitch, early, steady] of cases) {
    const signal = await render(device, rpm, pitch)
    const a = frequency(signal, 0.35),
      b = frequency(signal, 1.4)
    const good = signal.every(Number.isFinite) && Math.abs(a - early) < 10 && Math.abs(b - steady) < 0.5
    if (good) passed++
    const row = document.createElement('section')
    row.innerHTML =
      '<span></span><canvas width="1000" height="66"></canvas><output></output><output></output>'
    row.firstElementChild.textContent = name
    if (!good) row.style.color = '#bf293d'
    row.children[2].textContent = a.toFixed(1) + ' Hz'
    row.children[3].textContent = b.toFixed(1) + ' Hz'
    const c = row.querySelector('canvas').getContext('2d')
    c.strokeStyle = '#d6deef'
    c.beginPath()
    c.moveTo(0, 22)
    c.lineTo(1000, 22)
    c.stroke()
    c.beginPath()
    for (let x = 0; x < 1000; x += 2) {
      const hz = frequency(signal, (x * 1.6) / 1000)
      c.lineTo(x, 62 - hz / 10)
    }
    c.lineWidth = 4
    c.strokeStyle = good ? '#2b65dd' : '#bf293d'
    c.stroke()
    document.querySelector('main').append(row)
  }
  const check = await reverse()
  summary.dataset.result = check.ok && passed === cases.length ? 'pass' : 'fail'
  summary.textContent =
    passed +
    ' / ' +
    cases.length +
    ' drives passed · 48 kHz · startup within 10 Hz and steady playback within 0.5 Hz · ' +
    check.text +
    (check.ok ? ' ✓' : ' failed')
} catch (error) {
  summary.dataset.result = 'fail'
  summary.textContent = 'Failed · ' + error.message
}
