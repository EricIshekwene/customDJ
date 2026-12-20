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
test('LCD portrait waveform uses stereo PCM, scrolls and reflects the track spectrum', async () => {
  const a = new DeckEngine()
  const bands = [],
    shades = []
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
      // The detailed waveform straddles the central axis, running top to bottom.
      if (y >= 72 && y < 408 && x <= 180 && x + w >= 180 && h > 1 && h < 2) {
        bands.push(w)
        shades.push(this.fillStyle)
      }
    },
  }
  const display = { getContext: () => c, width: 360, height: 480 }
  a.draw('L', display)
  const initial = bands.splice(0)
  assert.equal(initial.length, 168)
  assert.ok(initial.some((w) => w > 0))
  assert.ok(new Set(shades).size > 4)
  a.toggle('L')
  a.ctx.currentTime = 0.22
  a.draw('L', display)
  assert.notDeepEqual(initial, bands)
  bands.length = 0
  await a.load('L', { name: 'Silence.wav', arrayBuffer: async () => new ArrayBuffer(1) })
  a.draw('L', display)
  assert.ok(bands.length > 0 && bands.every((w) => w === 0))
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
test('platter spin-up and coast are independent of render cadence and DSP clock', () => {
  const a = new DeckEngine()
  assert.equal(a.moving(), false)
  a.toggle('L')
  a.toggle('R')
  a.ctx.currentTime = 0.075
  close(a.state('L').rpm, 100 / 6)
  close(a.state('L').time, 0.075)
  a.ctx.currentTime = 0.3
  const left = a.state('L')
  close(left.rpm, 100 / 3)
  close(left.angle, a.state('R').angle)
  a.toggle('L')
  a.toggle('R')
  assert.equal(a.moving(), true)
  a.ctx.currentTime = 0.42
  close(a.state('L').rpm, 100 / 6)
  close(a.state('L').time, 0.3)
  a.ctx.currentTime = 0.55
  assert.equal(a.moving(), false)
  close(a.state('L').angle, a.state('R').angle)
  close(a.state('L').angle - left.angle, (2 * Math.PI * 0.12) / 1.8)
  a.toggle('L')
  a.ctx.currentTime = 0.8
  const angle = a.state('L').angle
  a.pad('L', 6)
  close(a.state('L').angle, angle)
  close(a.state('L').time, (a.state('L').duration * 5) / 8)
  a.destroy()
})

test('grabbing stops transport, plays reverse PCM and resumes only a playing deck', () => {
  const a = new DeckEngine()
  a.toggle('L')
  a.ctx.currentTime = 2
  a.grab('L')
  assert.equal(a.state('L').held, true)
  assert.equal(a.tracks.L.src, null)
  a.ctx.currentTime = 2.6
  close(a.state('L').time, 2)
  const ctx = a.ctx
  let grain
  const create = ctx.createBufferSource.bind(ctx)
  ctx.createBufferSource = () => (grain = create())
  const track = a.tracks.L
  for (let i = 0; i < track.channels[0].length; i++) track.channels[0][i] = i / track.sr / 20
  a.turn('L', -Math.PI)
  const samples = grain.buffer.getChannelData(0)
  assert.ok(samples[samples.length / 4] > samples[(3 * samples.length) / 4])
  close(samples[0], 0)
  close(a.state('L').time, 1.1)
  ctx.currentTime = 3.1
  a.release('L')
  assert.ok(a.tracks.L.src)
  ctx.currentTime = 4.1
  close(a.state('L').time, 2.1)
  a.grab('R')
  a.turn('R', Math.PI / 2)
  a.release('R')
  assert.equal(a.state('R').playing, false)
  close(a.state('R').time, 0.45)
  a.destroy()
})
test('V3 has independent four-deck clocks, mixer buses and layer switching',()=>{
 const a=new DeckEngine(4)
 assert.equal(new Set(a.sides.map(s=>a.state(s).name)).size,4)
 for(const side of a.sides)a.toggle(side)
 a.ctx.currentTime=1
 for(const side of a.sides)close(a.state(side).time,1)
 a.set('deck_c.pitch_fader',1)
 a.set('mixer.fader_ch4',.45)
 a.set('mixer.ch3_high',.75)
 a.set('mixer.crossfader',1)
 a.ctx.currentTime=2
 close(a.state('C').time,2.1)
 close(a.state('L').time,2)
 close(a.buses.D.fader.gain.value,.45)
 close(a.buses.C.high.gain.value,6)
 for(const s of ['L','C'])close(a.buses[s].cross.gain.value,0)
 for(const s of ['R','D'])close(a.buses[s].cross.gain.value,1)
 assert.equal(a.press('bank.L.C'),true)
 assert.equal(a.banks.L,'C')
 assert.equal(a.press('bank.R.C'),false)
 a.press('bank.R.toggle')
 assert.equal(a.banks.R,'D')
 a.press('deck_d.start_stop')
 assert.equal(a.state('D').playing,false)
 assert.equal(a.state('R').playing,true)
 a.destroy()
})

const disc = (device, style = 'platter', type = 'turntable_platter', role = 'deck_left.jog') => ({
  device,
  style,
  type,
  role,
})
test('passive wheel stays put during playback and decays to rest in either direction', () => {
  const a = new DeckEngine(4)
  const p = disc('cdj-3000', 'jog_scalloped_display', 'jog_wheel')
  a.mechanicsLayout([p])
  assert.equal(a.state('C').wheel, 'jog')
  assert.equal(a.press('deck_left.speed_45'), false)
  a.toggle('L')
  a.ctx.currentTime = 1
  let t = a.state('L')
  close(t.time, 1)
  close(t.rpm, 0)
  close(t.jogAngle, 0)
  assert.ok(t.angle > 0)
  a.grab('L')
  a.ctx.currentTime = 1.05
  a.turn('L', -0.3)
  a.release('L')
  assert.ok(a.state('L').rpm < 0)
  close(a.state('L').time, 1 - (0.3 * 1.8) / (2 * Math.PI))
  a.ctx.currentTime = 1.1
  assert.ok(a.state('L').jogAngle < 2 * Math.PI - 0.3)
  a.ctx.currentTime = 2
  const angle = a.state('L').jogAngle
  close(a.state('L').rpm, 0)
  a.seek('L', 1)
  a.ctx.currentTime = 3
  close(a.state('L').jogAngle, angle)
  close(a.state('L').time, 2)
  a.grab('L')
  a.turn('L', 0.1)
  a.ctx.currentTime = 3.15
  a.release('L')
  close(a.state('L').rpm, 0)
  a.stopAll()
  a.grab('L')
  a.turn('L', 0.1)
  a.release('L')
  assert.ok(a.moving())
  a.ctx.currentTime = 3.4
  assert.equal(a.moving(), false)
  close(a.state('L').rpm, 0)
  a.destroy()
})

test('analog deck pitch, 45 rpm and transport follow the acceleration scheduled on the audio source', () => {
  const a = new DeckEngine(4)
  a.mechanicsLayout([disc('sl-1200mk7')])
  assert.ok(a.lit('deck_left.speed_33'))
  assert.equal(a.state('L').range, 0.08)
  a.toggle('L')
  a.ctx.currentTime = 0.35
  close(a.state('L').rpm, 100 / 6)
  close(a.state('L').time, 0.0875)
  a.ctx.currentTime = 0.7
  close(a.state('L').time, 0.35)
  const rate = a.tracks.L.src.playbackRate
  const events = []
  rate.setValueAtTime = (...v) => events.push(v)
  rate.linearRampToValueAtTime = (...v) => events.push(v)
  assert.ok(a.press('deck_left.speed_45'))
  assert.ok(a.lit('deck_left.speed_45'))
  assert.ok(!a.lit('deck_left.speed_33'))
  close(events[0][0], 1)
  close(events[0][1], 0.7)
  close(events[1][0], 1.35)
  close(events[1][1], 0.945)
  a.ctx.currentTime = 1.945
  close(a.state('L').rpm, 45)
  close(a.state('L').time, 0.35 + 0.245 * 1.175 + 1.35)
  close(a.state('L').bpm, 124 * 1.35)
  close(a.state('L').pitch, 0)
  a.set('deck_left.pitch_fader', 1)
  close(a.state('L').pitch, 0.08)
  close(a.state('L').bpm, 124 * 1.35 * 1.08)
  a.ctx.currentTime = 2.3
  close(a.state('L').rpm, 45 * 1.08)
  a.press('deck_left.range')
  close(a.state('L').pitch, 0.16)
  a.press('deck_left.range')
  close(a.state('L').pitch, 0.08)
  a.stopAll()
  assert.equal(a.moving(), false)
  close(a.state('L').rpm, 0)
  a.destroy()
})

test('brake travels the same arc as the audible runout and stops without another frame', () => {
  const a = new DeckEngine()
  a.mechanicsLayout([disc('plx-crss12')])
  a.toggle('L')
  a.ctx.currentTime = 1
  close(a.state('L').time, 0.85)
  let end
  a.tracks.L.src.stop = (x) => (end = x)
  a.toggle('L')
  close(end, 1.5)
  assert.ok(a.state('L').braking)
  a.ctx.currentTime = 1.25
  close(a.state('L').rpm, 100 / 6)
  close(a.state('L').time, 0.85 + 0.1875)
  a.ctx.currentTime = 2
  close(a.state('L').time, 1.1)
  close(a.state('L').rpm, 0)
  assert.equal(a.state('L').braking, false)
  assert.equal(a.moving(), false)
  a.press('deck_left.brake_step')
  close(a.state('L').brake, 1)
  a.toggle('L')
  a.ctx.currentTime = 3
  a.press('deck_left.motor_off')
  assert.ok(a.lit('deck_left.motor_off'))
  assert.equal(a.state('L').playing, false)
  assert.equal(a.toggle('L'), false)
  a.ctx.currentTime = 4
  a.press('deck_left.motor')
  assert.ok(a.toggle('L'))
  a.stopAll()
  assert.equal(a.tracks.L.src, null)
  a.destroy()
})

test('control vinyl speed changes turn distance without transposing digital audio', () => {
  const a = new DeckEngine()
  a.mechanicsLayout([disc('rane-twelve-mkii', 'platter', 'jog_wheel')])
  a.press('deck_left.speed_45')
  a.toggle('L')
  a.ctx.currentTime = 1.2
  close(a.state('L').rpm, 45)
  close(a.state('L').bpm, 124)
  close(a.state('L').time, 1.2)
  a.grab('L')
  a.turn('L', Math.PI * 2)
  close(a.state('L').time, 1.2 + 60 / 45)
  a.release('L')
  a.ctx.currentTime = 2.2
  a.press('deck_left.motor')
  a.ctx.currentTime = 3.2
  close(a.state('L').rpm, 0)
  close(a.state('L').time, 3.2 + 60 / 45)
  a.destroy()
})

test('loaded media retains mechanical settings and stops at actual track end across a sleeping tab', async () => {
  for (const split of [true, false]) {
    const a = new DeckEngine()
    a.mechanicsLayout([disc('sl-1200mk7')])
    a.press('deck_left.speed_45')
    await a.load('L', { name: 'Silent.wav', arrayBuffer: async () => new ArrayBuffer(1) })
    close(a.state('L').rate, 1.35)
    a.toggle('L')
    if (split)
      for (let i = 1; i < 210; i++) {
        a.ctx.currentTime = i * 0.01
        a.state('L')
      }
    a.ctx.currentTime = 3
    const s = a.state('L')
    close(s.time, 1)
    close(s.rpm, 0)
    assert.equal(s.playing, false)
    close(s.motorAngle, ((1 + (1.35 ** 2 * 0.45) / 2) * Math.PI * 2) / 1.8)
    a.destroy()
  }
})

test('held pitch bend follows the active fader and releases back to it without moving the fader', () => {
  const a = new DeckEngine()
  a.toggle('L')
  a.hold('deck_left.pitch_bend_minus', true)
  close(a.state('L').rate, 0.96)
  assert.ok(a.lit('deck_left.pitch_bend_minus'))
  a.ctx.currentTime = 0.25
  a.set('deck_left.pitch_fader', 0.75)
  close(a.state('L').rate, 1.05 * 0.96)
  a.ctx.currentTime = 0.5
  a.hold('deck_left.pitch_bend_minus', false)
  close(a.state('L').time, 0.25 * (0.96 + 1.05 * 0.96))
  close(a.value('deck_left.pitch_fader'), 0.75)
  close(a.state('L').rate, 1.05)
  close(a.state('R').rate, 1)
  a.hold('deck_left.pitch_bend_minus', true)
  a.hold('deck_left.pitch_bend_plus', true)
  close(a.state('L').rate, 1.05)
  a.hold('deck_left.pitch_bend_minus', false)
  close(a.state('L').rate, 1.05 * 1.04)
  a.stopAll()
  close(a.state('L').rate, 1.05)
  assert.ok(!a.lit('deck_left.pitch_bend_plus'))
  a.destroy()
})
test('a one-shot nudge schedules restoration and only advances 180 ms at the bent speed', () => {
  const a = new DeckEngine()
  a.toggle('L')
  const points = []
  a.tracks.L.src.playbackRate.setValueAtTime = (...v) => points.push(v)
  a.press('deck_left.pitch_bend_plus')
  assert.deepEqual(points, [
    [1.04, 0],
    [1, 0.18],
  ])
  a.ctx.currentTime = 1.8
  close(a.state('L').time, 1.8 + 0.18 * 0.04)
  close(a.state('L').rate, 1)
  close(a.value('deck_left.pitch_fader'), 0.5)
  a.destroy()
})
