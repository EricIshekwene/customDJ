// No audio device required. Checks sequencing against a manually stepped audio clock.
// Run from studio with node --test tests/audio.test.mjs
import test from 'node:test'
import assert from 'node:assert/strict'
import { DeckEngine } from '../web/audio.js'

const close = (actual, expected) =>
  assert.ok(Math.abs(actual - expected) < 1e-6, `${actual} ≠ ${expected}`)
const param = () => ({
  value: 0,
  setValueAtTime(v) {
    this.value = v
  },
  setTargetAtTime(v) {
    this.value = v
  },
  cancelScheduledValues() {},
  linearRampToValueAtTime(v) {
    this.value = v
  },
})
const connected = () => ({
  connect(next) {
    return next
  },
})
class TestContext {
  currentTime = 0
  destination = {}
  createAnalyser() {
    return {
      ...connected(),
      getFloatTimeDomainData(a) {
        a.fill(0.125)
      },
    }
  }
  createDynamicsCompressor() {
    return {
      ...connected(),
      threshold: param(),
      ratio: param(),
      knee: param(),
      attack: param(),
      release: param(),
    }
  }
  createBiquadFilter() {
    return { ...connected(), frequency: param(), Q: param(), gain: param() }
  }
  createGain() {
    return { ...connected(), gain: param() }
  }
  createBuffer(channels, length, sr) {
    const audio = Array.from({ length: channels }, () => new Float32Array(length))
    return {
      duration: length / sr,
      sampleRate: sr,
      numberOfChannels: channels,
      getChannelData(i) {
        return audio[i]
      },
      copyToChannel(a, i) {
        audio[i].set(a)
      },
    }
  }
  createBufferSource() {
    return { ...connected(), playbackRate: param(), start() {}, stop() {} }
  }
  decodeAudioData() {
    return this.createBuffer(1, 44100, 44100)
  }
  close() {
    this.state = 'closed'
  }
}
globalThis.AudioContext = TestContext
test('transport, cue, pitch and sync run off the audio clock', () => {
  const a = new DeckEngine()
  assert.equal(a.ctx, undefined)
  assert.equal(a.state('L').bpm, 124)
  assert.equal(a.press('deck_left.start_stop'), true)
  a.ctx.currentTime = 1
  close(a.state('L').time, 1)
  a.set('deck_left.pitch_fader', 1)
  close(a.state('L').bpm, 136.4)
  a.ctx.currentTime = 2
  close(a.state('L').time, 2.1)
  a.setCue('L')
  a.toggle('R')
  a.sync('R')
  close(a.state('R').bpm, a.state('L').bpm)
  a.ctx.currentTime = 3
  a.cue('L')
  close(a.state('L').time, 2.1)
  assert.equal(a.state('L').playing, false)
  a.destroy()
})
test('loop bounds, hot cues and paused platter movement', () => {
  const a = new DeckEngine()
  a.press('deck_right.pad_5')
  const mid = a.state('R').duration / 2
  close(a.state('R').time, mid)
  a.press('deck_right.loop_on')
  a.press('deck_right.loop_half')
  assert.equal(a.state('R').beats, 2)
  a.ctx.currentTime = 2
  close(a.state('R').time, mid + (2 % (120 / 126)))
  a.toggle('R')
  a.seek('R', 1)
  a.turn('R', Math.PI * 2)
  close(a.state('R').time, 2.8)
  assert.equal(a.state('R').loop, false)
  a.destroy()
})
test('mixer applies normalized values to channel filters and equal-power fades', () => {
  const a = new DeckEngine()
  a.toggle('L')
  a.set('mixer.crossfader', 1)
  close(a.buses.L.cross.gain.value, 0)
  close(a.buses.R.cross.gain.value, 1)
  a.set('mixer.ch2_low', 0)
  close(a.buses.R.low.gain.value, -28)
  a.set('mixer.ch1_fx', 1)
  close(a.buses.L.hp.frequency.value, 9000)
  a.set('mixer.fader_ch1', 0)
  close(a.buses.L.fader.gain.value, 0)
  assert.equal(a.set('mixer.ch1_mid', NaN), false)
  assert.equal(a.press('deck_left.fake_control'), false)
  a.destroy()
})
test('new track rejects stale decodes, fallback BPM is editable and play stops at the end', async () => {
  const a = new DeckEngine()
  let resolve
  const waiting = a.load('L', {
    name: 'Old.mp3',
    arrayBuffer: () =>
      new Promise((done) => {
        resolve = done
      }),
  })
  await a.load('L', { name: 'Latest.wav', arrayBuffer: async () => new ArrayBuffer(1) })
  resolve()
  await waiting
  assert.equal(a.state('L').name, 'Latest')
  assert.equal(a.state('L').estimated, 'fallback')
  assert.equal(a.setBpm('L', 112), true)
  a.toggle('L')
  a.ctx.currentTime = 1.1
  assert.equal(a.state('L').playing, false)
  close(a.state('L').time, 1)
  a.destroy()
})
test('LCD waveform uses PCM data and moves with playback', async () => {
  const a = new DeckEngine()
  const bands = []
  const c = {
    setTransform() {},
    save() {},
    restore() {},
    beginPath() {},
    moveTo() {},
    lineTo() {},
    arc() {},
    fill() {},
    stroke() {},
    fillText() {},
    measureText() {
      return { width: 95 }
    },
    fillRect(x, y, w, h) {
      if (w === 1.2) bands.push(h)
    },
  }
  const display = { getContext: () => c, width: 360, height: 480 }
  a.draw('L', display)
  const initial = bands.splice(0)
  assert.ok(initial.some((h) => h > 0))
  a.toggle('L')
  a.ctx.currentTime = 0.22
  a.draw('L', display)
  assert.notDeepEqual(initial, bands)
  bands.length = 0
  await a.load('L', { name: 'Silence.wav', arrayBuffer: async () => new ArrayBuffer(1) })
  a.draw('L', display)
  assert.ok(bands.length > 0 && bands.every((h) => h === 0))
  a.destroy()
})
test('a sustained note is not a beat and a regular pulse is detected', async () => {
  const a = new DeckEngine()
  const ctx = a._activate()
  const file = { name: 'test.wav', arrayBuffer: async () => new ArrayBuffer(1) }
  const buf = ctx.createBuffer(1, 44100 * 10, 44100)
  const signal = buf.getChannelData(0)
  ctx.decodeAudioData = async () => buf
  for (let i = 0; i < signal.length; i++) signal[i] = 0.1 * Math.sin((2 * Math.PI * 220 * i) / 44100)
  await a.load('L', file)
  assert.equal(a.state('L').estimated, 'fallback')
  for (let i = 0; i < signal.length; i++) signal[i] *= Math.exp(-40 * ((i / 44100) % (60 / 124)))
  await a.load('R', file)
  assert.equal(a.state('R').estimated, 'estimate')
  assert.ok(Math.abs(a.state('R').bpm - 124) < 1)
  a.destroy()
})
