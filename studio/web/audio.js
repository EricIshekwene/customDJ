import { sampleBuffer, samplePress, sampleLit, stopSamples } from './sampler.js'
import { deckAction, deckLit, remember, triggerPad, startLoop } from './actions.js'
import {
  beginSlip,
  resumeSlip,
  slipClock,
  gridOrigin,
  loopUntil,
  snapped,
  padLabels,
  reverseTime,
  reverseOff,
  reverseOn,
} from './performance.js'
import { Wheel, layoutProfiles, wheelProfile, OMEGA as RPM } from './mechanics.js'
import { MonitorRack, trimGain } from './monitor.js'
import { EffectsRack, effectsBus, beatOrder, routes } from './effects.js'
import { restoreCues, storeCues } from './cues.js'
// Two or four decks. The same sample data feeds the turntables, overview and OLEDs.
// Decode happens on this device. No audio, metadata or filenames are sent anywhere.
const TAU = 2 * Math.PI
const clamp = (v, lo = 0, hi = 1) => Math.min(hi, Math.max(lo, v))
const mod = (v, n) => ((v % n) + n) % n
const names = { L: 'deck_left.', R: 'deck_right.', C: 'deck_c.', D: 'deck_d.' }
const prefix = (s) => names[s]
const colors = ['#ff4365', '#ffaf34', '#5499ff', '#ffdf41', '#20e07e', '#b273fd', '#0fdcff', '#e286f6']
const clock = (seconds) => {
  const n = Math.floor(Math.max(0, seconds) * 10)
  return (
    String(Math.floor(n / 600)).padStart(2, '0') +
    ':' +
    String(Math.floor(n / 10) % 60).padStart(2, '0') +
    '.' +
    (n % 10)
  )
}

// Render the original demo loops once. Drum transients and panned chords are made
// directly in PCM so a user gesture is unnecessary for the initial display.
function pattern(right, alternate = false) {
  const sr = 32000,
    bpm = alternate ? (right ? 120 : 128) : right ? 126 : 124,
    beat = 60 / bpm,
    n = Math.round(beat * 32 * sr)
  const channels = [new Float32Array(n), new Float32Array(n)]
  const gates = alternate ? [1, 2, 7, 9, 12, 15] : right ? [2, 5, 7, 10, 11, 14] : [2, 3, 6, 9, 10, 14]
  const starts = right ? [1, 6, 10, 13] : [2, 7, 11, 14]
  let rand = right ? 986 : 131,
    prev = 0
  const random = () => (rand = (Math.imul(rand, 1664525) + 1013904223) >>> 0) / 2147483648 - 1
  const tone = (hz, t) => Math.sin(TAU * hz * t)
  const roots = alternate
    ? right
      ? [49, 41.203, 55, 65.406]
      : [65.406, 55, 49, 43.654]
    : right
      ? [55, 65.406, 49, 55]
      : [55, 55, 43.654, 49]
  for (let i = 0; i < n; i++) {
    const b = (i / n) * 32,
      step = Math.floor(b * 4),
      k = step % 16,
      bar = Math.floor(b / 4)
    const root = roots[(bar >> 1) % 4],
      t = (b % 1) * beat,
      t16 = (((b * 4) % 1) * beat) / 4
    const noise = random(),
      air = noise - prev
    prev = noise
    const attack = Math.min(1, t / 0.002)
    const kick =
      attack *
      (0.75 * Math.sin(TAU * (49 * t + 2.1 * (1 - Math.exp(-43 * t)))) * Math.exp(-11 * t) +
        0.14 * noise * Math.exp(-350 * t))
    const clap =
      (Math.floor(b) % 2) *
      (0.165 * noise * Math.exp(-24 * t) + 0.07 * air * Math.exp(-58 * (t % 0.011)) * (t < 0.035))
    const hat =
      air * Math.exp(-(k % 4 === 2 ? 23 : 80) * t16) * (k % 4 === 2 ? 0.115 : k % 2 ? 0.04 : 0.012)
    const bass = gates.includes(k)
      ? Math.max(0, Math.sin((Math.PI * t16 * 4) / beat)) ** 0.48 *
        0.31 *
        (tone(root, t16) + 0.3 * tone(root * 2, t16))
      : 0
    const start = starts.includes(k)
    const env = start
      ? Math.min(1, t16 * 500) * Math.exp(-20 * t16) * Math.min(1, (beat / 4 - t16) * 350)
      : 0
    const chord =
      0.082 *
      env *
      (tone(root * 4, t16) + tone(root * 4.76, t16) + tone(root * 6, t16) + tone(root * 7.12, t16))
    const l = kick + clap + bass + hat * (k % 2 ? 0.54 : 1) + chord * 0.87
    const r =
      kick + clap + bass + hat * (k % 2 ? 1 : 0.73) + chord + 0.036 * env * tone(root * 9.52, t16)
    for (let c = 0; c < 2; c++) channels[c][i] = (c ? r : l) * 0.78
  }
  const delay = Math.round(beat * sr * 0.75)
  for (let c = 0; c < 2; c++)
    for (let i = 0; i < n; i++) channels[c][i] += 0.075 * channels[1 - c][(i + n - delay) % n]
  return {
    channels,
    sr,
    bpm,
    key: '8A',
    name: alternate ? (right ? 'Mercury' : 'Sun Deck') : right ? 'Glass Steps' : 'Night Shift',
    duration: n / sr,
    demo: true,
  }
}

// Peak envelopes for both channels. Bass and treble energy color the waveform.
// An onset autocorrelation over up to 90 seconds gives a rough file tempo.
function analyze(track) {
  const [a, b = a] = track.channels,
    sr = track.sr
  const stride = Math.max(72, Math.ceil(a.length / 36000)),
    n = Math.ceil(a.length / stride)
  const peaks = new Float32Array(n * 4)
  // Use envelope ratios of three bands for the color of each vertical scanline.
  const lowPole = 1 - Math.exp((-TAU * 190) / sr)
  const highPole = 1 - Math.exp((-TAU * 2800) / sr)
  let low = 0,
    body = 0
  let max = 0.001
  for (let j = 0, i = 0; j < n; j++) {
    let l = 0,
      r = 0,
      treb = 0,
      mids = 0,
      bass = 0
    const end = Math.min(a.length, i + stride)
    for (; i < end; i++) {
      l = Math.max(l, Math.abs(a[i]))
      r = Math.max(r, Math.abs(b[i]))
      const sum = (a[i] + b[i]) * 0.5
      low += lowPole * (sum - low)
      body += highPole * (sum - body)
      bass += Math.abs(low)
      mids += Math.abs(body - low)
      treb += Math.abs(sum - body)
    }
    const sum = Math.max(0.00001, treb + mids + bass)
    const k = j * 4
    peaks[k] = l
    peaks[k + 1] = r
    peaks[k + 2] = treb / sum
    peaks[k + 3] = mids / sum
    max = Math.max(max, l, r)
  }
  for (let i = 0; i < peaks.length; i += 4) {
    peaks[i] = Math.sqrt(peaks[i] / max)
    peaks[i + 1] = Math.sqrt(peaks[i + 1] / max)
  }
  track.peaks = peaks
  track.overview = new Float32Array(168 * 4)
  for (let y = 0; y < 168; y++) {
    let strength = 0
    const out = y * 4
    for (let i = Math.floor((y * n) / 168); i < Math.ceil(((y + 1) * n) / 168); i++) {
      const k = 4 * i
      const weight = peaks[k] + peaks[k + 1]
      track.overview[out] = Math.max(track.overview[out], peaks[k])
      track.overview[out + 1] = Math.max(track.overview[out + 1], peaks[k + 1])
      track.overview[out + 2] += weight * peaks[k + 2]
      track.overview[out + 3] += weight * peaks[k + 3]
      strength += weight
    }
    if (strength) {
      track.overview[out + 2] /= strength
      track.overview[out + 3] /= strength
    }
  }
  if (!track.demo) {
    const step = Math.max(1, Math.round(sr / 200)),
      len = Math.floor(Math.min(a.length, sr * 90) / step)
    const onsets = new Float32Array(len)
    let last = 0,
      energy = 0,
      total = 0,
      totalSq = 0
    for (let j = 0; j < len; j++) {
      let e = 0
      for (let i = j * step; i < (j + 1) * step; i++) e += Math.abs(a[i]) + Math.abs(b[i])
      onsets[j] = Math.max(0, e - last)
      last = e
      energy += onsets[j] ** 2
      total += e
      totalSq += e * e
    }
    const ac = (d) => {
      let sum = 0
      for (let j = d; j < len; j++) sum += onsets[j] * onsets[j - d]
      return sum / Math.max(0.00001, energy)
    }
    let best = 0,
      tempo = 0
    for (let lag = 68; lag <= 160; lag++) {
      const score = ac(lag) + 0.5 * ac(lag * 2) + 0.2 * ac(lag * 3)
      if (score > best) {
        const left = ac(lag - 1),
          mid = ac(lag),
          right = ac(lag + 1)
        const d = clamp((0.5 * (left - right)) / (left - 2 * mid + right) || 0, -0.5, 0.5)
        tempo = (60 * sr) / (step * (lag + d))
        best = score
      }
    }
    // Refine over several beats to reduce the single-sample timing error at 200 Hz.
    if (tempo && best > 0.11 && len > 550) {
      const period = (60 * sr) / (step * tempo),
        count = Math.min(8, Math.floor(len / (period * 2)))
      const guess = Math.round(period * count)
      let bestLag = guess
      for (let i = guess - 3; i <= guess + 3; i++) if (ac(i) > ac(bestLag)) bestLag = i
      if (ac(bestLag) > 0.1) {
        const l = ac(bestLag - 1),
          m = ac(bestLag),
          r = ac(bestLag + 1)
        const d = clamp((0.5 * (l - r)) / (l - 2 * m + r) || 0, -0.5, 0.5)
        tempo = (60 * sr * count) / (step * (bestLag + d))
      }
    }
    // Require audible envelope variation. A pure tone can alias to a strong false pulse.
    const reliable = best > 0.11 && len > 550 && totalSq * len > 1.01 * total * total
    track.bpm = reliable ? Math.round(tempo * 10) / 10 : 120
    track.estimated = reliable ? 'estimate' : 'fallback'
    track.grid = gridOrigin(onsets, sr / step, track.bpm)
  }
  return restoreCues(
    Object.assign(track, {
      playing: false,
      time: 0,
      wheel: new Wheel(),
      stamp: 0,
      braking: false,
      held: false,
      rate: 1,
      nominal: 1,
      bendPlus: false,
      bendMinus: false,
      nudge: 0,
      nudgeEnd: 0,
      range: 0.1,
      cue: 0,
      beats: 4,
      autoBeats: 4,
      inPoint: null,
      loopLength: null,
      slip: false,
      quantize: false,
      tempoLock: false,
      shadow: null,
      padMode: 'hot',
      jumpPage: 0,
      loop: false,
      loopStart: 0,
      hot: 0,
      bank: 0,
    }),
  )
}

function makeBus(ctx, out) {
  const input = ctx.createGain(),
    trim = ctx.createGain(),
    fader = ctx.createGain(),
    cross = ctx.createGain()
  const eq = (type, freq, q = 0.7) => {
    const b = ctx.createBiquadFilter()
    b.type = type
    b.frequency.value = freq
    b.Q.value = q
    return b
  }
  const low = eq('lowshelf', 240),
    mid = eq('peaking', 1100),
    high = eq('highshelf', 5000)
  const lp = eq('lowpass', 20000, 0.72),
    hp = eq('highpass', 18, 0.72)
  const analyser = ctx.createAnalyser()
  analyser.fftSize = 512
  input.connect(trim).connect(low).connect(mid).connect(high).connect(lp).connect(hp)
  const pre = ctx.createGain()
  const effects = effectsBus(ctx, hp, pre)
  pre.connect(fader)
  fader.connect(analyser).connect(cross).connect(out)
  return {
    input,
    effects,
    pre,
    trim,
    low,
    mid,
    high,
    lp,
    hp,
    fader,
    cross,
    analyser,
    samples: new Float32Array(512),
  }
}

export class DeckEngine {
  constructor(count = 2, makeContext = () => new AudioContext({ latencyHint: 'interactive' })) {
    this.makeContext = makeContext
    this.sides = count === 4 ? ['L', 'R', 'C', 'D'] : ['L', 'R']
    this.banks = { L: 'L', R: 'R' }
    this.tracks = { L: analyze(pattern(false)), R: analyze(pattern(true)) }
    if (count === 4) {
      this.tracks.C = analyze(pattern(false, true))
      this.tracks.D = analyze(pattern(true, true))
    }
    for (const side of this.sides) this.tracks[side].pitchId = prefix(side) + 'pitch_fader'
    this.values = {
      'mixer.main_level': 0.75,
      'mixer.xf_assign_ch1': 0,
      'mixer.xf_assign_ch2': 1,
      'mixer.xf_assign_ch3': 0,
      'mixer.xf_assign_ch4': 1,
      'mixer.cue_mix': 0,
      'mixer.cue_level': 0.45,
      'mixer.cue_crossfader': 0.5,
      'mixer.fx_depth': 0.45,
      'mixer.fx_parameter': 0.5,
      'mixer.fx_beat': 0.6,
      'mixer.fader_ch1': 1,
      'mixer.fader_ch2': 1,
      'mixer.fader_ch3': count === 4 ? 1 : 0,
      'mixer.fader_ch4': count === 4 ? 1 : 0,
    }
    this.requests = Object.fromEntries(this.sides.map((s) => [s, 0]))
    this.buses = {}
    this.monitor = new MonitorRack(this.sides)
    this.effects = new EffectsRack(this.sides.length)
  }
  _activate() {
    if (!this.ctx) {
      const ctx = (this.ctx = this.makeContext())
      const out = (this.out = ctx.createGain()),
        limiter = ctx.createDynamicsCompressor()
      limiter.threshold.value = -5
      limiter.ratio.value = 12
      limiter.knee.value = 2
      limiter.attack.value = 0.003
      limiter.release.value = 0.14
      const mix = ctx.createGain()
      mix.connect(out).connect(limiter)
      if (ctx.createChannelSplitter) {
        const stereo = ctx.createChannelSplitter(2)
        limiter.connect(stereo)
        this.postMaster = [0, 1].map((i) => {
          const node = ctx.createAnalyser()
          node.fftSize = 512
          stereo.connect(node, i)
          return { node, buffer: new Float32Array(512) }
        })
      }
      for (const side of this.sides) this.buses[side] = makeBus(ctx, mix)
      this.monitor.connect(ctx, this.buses, mix, limiter)
      this._mix(true)
    }
    if (this.ctx.state === 'suspended') this.ctx.resume().catch(() => {})
    return this.ctx
  }
  outputMeters() {
    if (!this.postMaster) return [0, 0]
    return this.postMaster.map(({ node, buffer }) => {
      node.getFloatTimeDomainData(buffer)
      let sum = 0
      for (const sample of buffer) sum += sample * sample
      return clamp(Math.sqrt(sum / buffer.length) * 5.3)
    })
  }
  value(id) {
    if (id === 'mixer.fx_rotary')
      return Math.max(0, beatOrder.indexOf(this.effects.selection + 1)) / (beatOrder.length - 1)
    if (id === 'mixer.fx_route')
      return Math.max(0, routes.indexOf(this.effects.destination)) / (routes.length - 1)
    return this.values[id] ?? 0.5
  }
  _mix(initial = false) {
    if (!this.ctx) return
    const now = this.ctx.currentTime,
      adjust = (p, v) => {
        if (initial) p.value = v
        else p.setTargetAtTime(v, now, 0.008)
      },
      v = (id) => this.value('mixer.' + id)
    this.monitor.mix(this.values, this.banks, adjust)
    const effects = this.fxState()
    adjust(this.out.gain, v('main_level') * 0.75)
    this.sides.forEach((side, i) => {
      const b = this.buses[side],
        ch = 'ch' + (i + 1) + '_'
      adjust(b.trim.gain, trimGain(v(ch + 'level')))
      for (const k of ['low', 'mid', 'high']) {
        const pos = v(ch + k) - 0.5
        adjust(b[k].gain, pos * (pos < 0 ? 56 : 24))
      }
      const signed = v(ch + 'fx') * 2 - 1
      const f = effects.colorNumber <= 2 ? signed : 0
      const track = this.tracks[side]
      b.effects?.apply(
        effects,
        i,
        track.bpm * track.rate,
        signed,
        track.playing || track.held || track.braking,
      )
      adjust(b.lp.frequency, 20000 * Math.pow(0.004, Math.max(0, -f)))
      adjust(b.hp.frequency, 18 * Math.pow(500, Math.max(0, f)))
      adjust(b.fader.gain, v('fader_ch' + (i + 1)))
      const route = v('xf_assign_ch' + (i + 1))
      adjust(
        b.cross.gain,
        route === 0.5
          ? 1
          : Math.cos(((route === 1 ? 1 - v('crossfader') : v('crossfader')) * Math.PI) / 2),
      )
    })
  }
  mechanicsLayout(parts) {
    const profiles = layoutProfiles(parts)
    this.trackSearch = parts.some(p => /\.(track_search_(back|fwd)|track_ten)$/.test(p.role))
    this.fxKnob = parts.some((p) => p.role === 'mixer.fx_rotary')
    for (const side of this.sides) {
      const t = this.tracks[side],
        profile = profiles[side] ?? wheelProfile()
      t.flx = profile.device === 'ddj-flx10'
      if (t.wheel.profile.device === profile.device && t.wheel.profile.kind === profile.kind) continue
      this._clock(t)
      t.wheel = new Wheel(profile)
      t.range = t.wheel.range
      this.values[prefix(side) + 'brake'] = 0
      this.set(prefix(side) + 'pitch_fader', this.value(prefix(side) + 'pitch_fader'))
    }
  }
  moving() {
    let any = false
    for (const side of this.sides) {
      const t = this.tracks[side]
      this._clock(t)
      any ||= t.playing || t.wheel.moving
    }
    return any
  }
  _clock(t) {
    if (!this.ctx || t.held) return
    const now = this.ctx.currentTime
    if (t.reverse && now >= t.reverse.end) reverseOff(t, now)
    slipClock(t, now)
    if (t.nudge && now >= t.nudgeEnd) {
      if (t.stamp < t.nudgeEnd) this._advance(t, t.nudgeEnd)
      t.nudge = 0
      t.rate = t.nominal
      this._mix()
    }
    this._advance(t, now)
  }
  _advance(t, now) {
    const dt = Math.max(0, now - t.stamp)
    t.stamp = now
    const wheel = t.wheel
    // Never integrate beyond the actual track end at the running velocity.
    // The remainder of a long frame is coast, even when the tab was hidden.
    const phrase = t.sampler?.audio && !t.loop && !t.sampler.muted && t.src?.buffer === t.sampler.audio
    const end = t.playing && !t.loop && !t.demo && !phrase ? wheel.timeToEnd(t.rate, t.duration - t.time) : Infinity
    const active = Math.min(dt, end)
    const distance = wheel.advance(active, t.playing, t.rate)
    if (dt > active) wheel.advance(dt - active, false, t.rate)
    if (!t.playing && !t.braking) return
    t.time += wheel.analog ? distance : active * t.rate
    if (phrase) t.time %= t.sampler.audio.duration
    if (dt >= end) t.time = t.duration
    if (t.braking && !wheel.moving) {
      t.braking = false
      t.src = null
      this._mix()
    }
    if (t.loop) {
      const end = loopUntil(t)
      if (t.time >= end)
        t.time = t.loopStart + mod(t.time - t.loopStart, Math.max(0.00001, end - t.loopStart))
    } else if (!phrase && t.time >= t.duration) {
      if (t.demo) t.time %= t.duration
      else {
        t.time = t.duration
        t.playing = false
        this._stop(t)
        this._mix()
      }
    }
  }
  _stop(t) {
    if (t.sampler) stopSamples(t)
    if (t.reverse) reverseOff(t, this.ctx.currentTime)
    t.braking = false
    if (!t.src) return
    const now = this.ctx.currentTime
    t.gain.gain.cancelScheduledValues(now)
    t.gain.gain.setTargetAtTime(0, now, 0.0015)
    t.src.stop(now + 0.012)
    t.src = null
  }
  _buffer(t) {
    if (!t.buffer) {
      t.buffer = this.ctx.createBuffer(t.channels.length, t.channels[0].length, t.sr)
      t.channels.forEach((ch, i) => t.buffer.copyToChannel(ch, i))
    }
    return t.buffer
  }
  _restart(side) {
    const t = this.tracks[side]
    this._stop(t)
    if (!t.playing || t.held) return
    const ctx = this._activate(),
      now = ctx.currentTime
    const src = (t.src = ctx.createBufferSource()),
      gain = (t.gain = ctx.createGain())
    const phrase = t.sampler && !t.loop ? sampleBuffer(ctx,t) : null
    src.buffer = phrase || this._buffer(t)
    src.loop = !!phrase || t.demo || t.loop
    if (t.loop) {
      src.loopStart = t.loopStart
      src.loopEnd = loopUntil(t)
      t.time =
        src.loopStart + mod(t.time - src.loopStart, Math.max(0.00001, src.loopEnd - src.loopStart))
    }
    if (t.time >= t.duration) t.time = 0
    this._schedule(t, now)
    src.connect(gain).connect(this.buses[side].input)
    gain.gain.setValueAtTime(0, now)
    gain.gain.linearRampToValueAtTime(1, now + 0.004)
    t.stamp = now
    src.start(now, phrase ? t.time % phrase.duration : t.time)
  }
  async load(side, file) {
    const serial = ++this.requests[side],
      ctx = this._activate()
    const buf = await ctx.decodeAudioData(await file.arrayBuffer())
    if (serial !== this.requests[side]) return
    if (buf.duration < 0.1) throw Error('Choose a longer track.')
    const track = analyze({
      buffer: buf,
      channels: Array.from({ length: Math.min(2, buf.numberOfChannels) }, (_, i) =>
        buf.getChannelData(i),
      ),
      duration: buf.duration,
      sr: buf.sampleRate,
      name: file.name.replace(/\.[^.]+$/, ''),
    })
    const old = this.tracks[side]
    this._stop(old)
    track.pitchId = old.pitchId
    track.flx = old.flx
    track.quantize = old.quantize
    track.slip = old.slip
    track.wheel = old.wheel
    track.wheel.rest()
    track.stamp = ctx.currentTime
    track.range = old.range
    track.rate = track.nominal = track.wheel.recordRatio
    this.tracks[side] = track
    this.values[prefix(side) + 'pitch_fader'] = 0.5
    this._mix()
    return this.state(side)
  }
  toggle(side) {
    const t = this.tracks[side]
    this._clock(t)
    if (!t.playing && t.wheel.analog && !t.wheel.enabled) return false
    if (t.playing) t.shadow = null
    t.playing = !t.playing
    if (!t.playing && t.wheel.analog && t.src && t.wheel.speed > 0) {
      // Schedule the brake in the audio graph so that a hidden tab still stops.
      t.braking = true
      this._schedule(t)
    } else this._restart(side)
    this._mix()
    return t.playing
  }
  _schedule(t, now = this.ctx?.currentTime) {
    if (!t.src) return
    const duration = t.wheel.schedule(
      t.src.playbackRate,
      now,
      t.playing,
      t.rate,
      t.nudge ? t.nudgeEnd : 0,
      t.nominal,
    )
    if (t.braking) t.src.stop(now + duration)
  }
  stopAll() {
    this.effects.reset()
    for (const side of this.sides) {
      const t = this.tracks[side]
      this._clock(t)
      this._stop(t)
      t.playing = t.held = t.bendPlus = t.bendMinus = false
      t.shadow = null
      t.nudge = 0
      t.rate = t.nominal
      t.wheel.rest()
    }
    this._mix()
  }
  cue(side) {
    const t = this.tracks[side]
    this._clock(t)
    t.playing = false
    t.loop = false
    t.loopLength = t.inPoint = t.shadow = null
    t.beats = t.autoBeats
    t.wheel.rest()
    t.time = t.cue
    t.hot = 0
    this._stop(t)
    this._mix()
  }
  setCue(side) {
    const t = this.tracks[side]
    this._clock(t)
    t.cue = snapped(t)
    storeCues(t, Object.values(this.tracks))
  }
  storeMemory(side) {
    return remember(this, side)
  }
  deleteMemory(side) {
    return remember(this, side, true)
  }
  seek(side, seconds, keepSlip = false) {
    if (!Number.isFinite(seconds)) return
    const t = this.tracks[side]
    this._clock(t)
    if (!keepSlip) t.shadow = null
    t.time = clamp(seconds, 0, t.duration - 0.00001)
    t.loopLength = null
    t.beats = t.autoBeats
    // Hot cues move the digital playhead without snapping a spinning platter.
    if (!t.playing) t.wheel.rest()
    t.loop = false
    t.hot = 0
    this._restart(side)
  }
  setHot(side, n, seconds) {
    const t = this.tracks[side]
    if (
      !t ||
      !Number.isInteger(n) ||
      n < 1 ||
      n > 8 ||
      (seconds !== undefined && !Number.isFinite(seconds))
    )
      return false
    this._clock(t)
    const loop = seconds === undefined && t.loop
    t.cues[n - 1] = loop
      ? t.loopStart
      : seconds === undefined
        ? snapped(t)
        : clamp(seconds, 0, t.duration - 0.001)
    t.hotLoops[t.cuePage * 8 + n - 1] = loop ? loopUntil(t) - t.loopStart : null
    t.hot = n
    storeCues(t, Object.values(this.tracks))
    return true
  }
  clearHot(side, n) {
    const t = this.tracks[side]
    if (!t || !Number.isInteger(n) || n < 1 || n > 8) return false
    t.cues[n - 1] = null
    t.hotLoops[t.cuePage * 8 + n - 1] = null
    storeCues(t, Object.values(this.tracks))
    return true
  }
  pad(side, n, keepSlip = false) {
    const t = this.tracks[side]
    if (!Number.isInteger(n) || n < 1 || n > 8) return
    if (t.cues[n - 1] === null) return this.setHot(side, n)
    this.seek(side, t.cues[n - 1], keepSlip)
    const span = t.hotLoops[t.cuePage * 8 + n - 1]
    if (span) startLoop(this, side, t, t.cues[n - 1], span)
    t.hot = n
    if (!t.playing) this.toggle(side)
  }
  // Hold the record without losing the play/paused state. On release, normal
  // transport resumes exactly at the PCM position reached by the last drag.
  grab(side) {
    const t = this.tracks[side]
    this._clock(t)
    beginSlip(t, 'scratch', this.ctx?.currentTime ?? 0)
    this._stop(t)
    t.held = true
    this._mix()
    t.wheel.grab(this.ctx?.currentTime ?? 0)
    t.grainAt = undefined
    t.sweep = 0
  }
  release(side) {
    const t = this.tracks[side]
    if (!t.held) return
    t.held = false
    t.stamp = this.ctx?.currentTime ?? 0
    this._clock(t)
    resumeSlip(t, 'scratch', t.stamp)
    t.wheel.release(t.stamp)
    this._restart(side)
    this._mix()
  }
  // Windowed, overlapping stereo grains. The speed and direction of the gesture
  // control the pitch. A turn without a grab is still a one-shot jog.
  turn(side, radians) {
    if (!Number.isFinite(radians) || !radians) return
    const t = this.tracks[side]
    this._clock(t)
    const ctx = this._activate()
    const distance = radians * t.wheel.secondsPerRadian
    t.sweep = (t.sweep || 0) + distance
    t.time = mod(t.time + distance, t.duration)
    t.wheel.turn(radians, ctx.currentTime)
    t.hot = 0
    t.loop = false
    if (!t.held) this._restart(side)
    const elapsed = ctx.currentTime - (t.grainAt ?? -1)
    if (elapsed < 0.014) return
    const velocity =
      Math.sign(t.sweep) * clamp(Math.abs(t.sweep) / (elapsed > 0.1 ? 0.024 : elapsed), 0.1, 4)
    t.grainAt = ctx.currentTime
    t.sweep = 0
    if (!velocity) return
    const n = Math.floor(0.045 * t.sr)
    const buf = ctx.createBuffer(t.channels.length, n, t.sr)
    for (let ch = 0; ch < t.channels.length; ch++) {
      const src = t.channels[ch],
        dest = buf.getChannelData(ch)
      let pos = mod(t.time * t.sr - 0.5 * n * velocity, src.length)
      for (let i = 0; i < n; i++) {
        const index = Math.floor(pos)
        const fraction = pos - index
        const sample = (1 - fraction) * src[index] + fraction * src[(index + 1) % src.length]
        dest[i] = sample * (1 - Math.cos((TAU * i) / n)) * 0.32
        pos += velocity
        if (pos >= src.length) pos -= src.length
        if (pos < 0) pos += src.length
      }
    }
    const grain = ctx.createBufferSource()
    grain.buffer = buf
    grain.connect(this.buses[side].input)
    grain.start()
  }
  setBpm(side, bpm) {
    if (!Number.isFinite(bpm) || bpm < 30 || bpm > 300) return false
    const t = this.tracks[side]
    this._clock(t)
    t.bpm = bpm
    t.estimated = false
    this._mix()
    if (t.loop) this._restart(side)
    return true
  }
  syncTo(side) {
    const partner = { L: 'R', R: 'L', C: 'D', D: 'C' }[side]
    return this.tracks[partner].playing
      ? partner
      : this.sides.find((s) => s !== side && this.tracks[s].playing) || partner
  }
  sync(side) {
    const t = this.tracks[side],
      other = this.tracks[this.syncTo(side)]
    this._clock(t)
    this._clock(other)
    const rate = clamp((other.bpm * other.nominal) / t.bpm / t.wheel.recordRatio, 0.5, 1.5)
    if (Math.abs(rate - 1) > t.range)
      t.range = t.wheel.ranges.find((r) => r >= Math.abs(rate - 1)) ?? t.wheel.ranges.at(-1)
    this.set(prefix(side) + 'pitch_fader', 0.5 + (rate - 1) / (2 * t.range))
    if (other.playing) {
      const phase = mod((other.time * other.bpm) / 60, 1)
      t.time = mod(((Math.floor((t.time * t.bpm) / 60) + phase) * 60) / t.bpm, t.duration)
      this._restart(side)
    }
  }
  set(id, v) {
    if (!Number.isFinite(v)) return false
    v = clamp(v)
    if (this.effects.selector(id, v)) {
      this._mix()
      return true
    }
    if (/^deck_(left|right|c|d)\.pitch_fader$/.test(id)) {
      const side = this.sides.find((s) => id.startsWith(names[s]))
      if (!side) return false
      const t = this.tracks[side]
      this._clock(t)
      t.tempoLock = false
      t.nominal = (1 + (2 * v - 1) * t.range) * t.wheel.recordRatio
      this._bend(t)
    } else if (/^deck_(left|right|c|d)\.jog_feel$/.test(id)) {
      const side = this.sides.find((s) => id.startsWith(names[s]))
      if (!side) return false
      this.tracks[side].wheel.feel = v
    } else if (/^deck_(left|right|c|d)\.brake$/.test(id)) {
      const side = this.sides.find((s) => id.startsWith(names[s]))
      if (!side) return false
      const t = this.tracks[side]
      this._clock(t)
      t.wheel.brake = 0.2 + 5.8 * v
      this._schedule(t)
    } else if (id === 'mixer.fx_beat') v = Math.round(v * 5) / 5
    else if (this.sides.length === 2 && /ch[34]/.test(id)) return false
    else if (
      !/^mixer\.(cue_mix|cue_level|cue_crossfader|ch[1-4]_(fx|low|mid|high|level)|crossfader|main_level|fader_ch[1-4]|fx_depth|fx_parameter)$/.test(
        id,
      )
    )
      return false
    if (id === 'mixer.cue_crossfader') this.monitor.blend = true
    this.values[id] = v
    this._mix()
    return true
  }
  monitorState() {
    return this.monitor.state(this.values, this.banks)
  }
  monitorMeters() {
    return this.monitor.meters()
  }
  monitorLayout(parts) {
    this.monitor.layout(parts)
    this._mix()
  }
  setOutput(mode) {
    if (!this.monitor.route(mode)) return false
    this._mix()
    return true
  }
  setCueBlend(active) {
    this.monitor.blend = !!active
    this._mix()
  }
  fxState() {
    return this.effects.state(this.values)
  }
  get fx() {
    return this.fxState().name.toUpperCase()
  }
  // Pitch bend temporarily nudges the transport. The stored pitch position
  // remains under the fader's control, even when it changes mid-gesture.
  _bend(t) {
    const offset = Number(t.bendPlus) - Number(t.bendMinus) || t.nudge
    t.rate = t.nominal * (1 + 0.04 * offset)
    this._schedule(t)
  }
  hold(id, down) {
    if (/^deck_(left|right|c|d)\.(?:slip_reverse|pad_[1-8])$/.test(id)) {
      const side = this.sides.find((s) => id.startsWith(names[s]))
      if (!side) return false
      const t = this.tracks[side]
      this._clock(t)
      const now = this.ctx?.currentTime ?? 0
      if (id.endsWith('.slip_reverse')) {
        if (down) return reverseOn(t, this.ctx, this.buses[side]?.input)
        reverseOff(t, now)
      } else if (down) {
        const n = Number(id.at(-1))
        if (!t.slip || t.padMode !== 'hot' || !t.playing || t.cues[n - 1] === null) return this.press(id)
        if (t.shadow?.kind.startsWith('deck_')) t.shadow.kind = id
        else beginSlip(t, id, now)
        this.pad(side, n, true)
      } else if (resumeSlip(t, id, now)) {
        this._restart(side)
      }
      return true
    }
    if (/^deck_(left|right|c|d)\.pitch_bend_(minus|plus)$/.test(id)) {
      const side = this.sides.find((s) => id.startsWith(names[s]))
      if (!side) return false
      const t = this.tracks[side]
      this._clock(t)
      t[id.endsWith('plus') ? 'bendPlus' : 'bendMinus'] = !!down
      t.nudge = 0
      this._bend(t)
    } else if (!this.effects.hold(id, down)) return false
    this._mix()
    return true
  }
  lit(id) {
    const side = this.sides.find((s) => id.startsWith(names[s]))
    if (side) {
      const t = this.tracks[side],
        k = id.split('.')[1]
      if (k.startsWith('sample_')) return sampleLit(t,k)
      if (k === 'pitch_bend_plus') return t.bendPlus || t.nudge === 1
      if (k === 'pitch_bend_minus') return t.bendMinus || t.nudge === -1
      return deckLit(t, k) || t.wheel.roleLit(k)
    }
    if (id === 'mixer.quantize') return this.sides.every((s) => this.tracks[s].quantize)
    return this.monitor.lit(id) || this.effects.lit(id)
  }
  resetFx() {
    this.effects.reset()
    this._mix()
  }
  press(id, fraction = 0.5) {
    if (id === 'mixer.quantize') {
      const next = !this.lit(id)
      for (const side of this.sides) this.tracks[side].quantize = next
      return true
    }
    if (/^mixer\.xf_assign_ch[1-4]$/.test(id) && +id.at(-1) <= this.sides.length) {
      this.values[id] = (this.values[id] + 0.5) % 1.5
      this._mix()
      return true
    }
    if (id.startsWith('mixer.')) {
      if (!this.monitor.press(id) && !this.effects.press(id, this.values)) return false
      this._mix()
      return true
    }
    if (id.startsWith('bank.') && this.sides.length === 4) {
      const [, wing, layer] = id.split('.'),
        other = { L: 'C', R: 'D' }[wing]
      if (!other || ![wing, other, 'toggle'].includes(layer)) return false
      this.banks[wing] = layer === 'toggle' ? (this.banks[wing] === wing ? other : wing) : layer
      this._mix()
      return true
    }
    const side = this.sides.find((s) => id.startsWith(names[s]))
    if (!side) return false
    if (id === prefix(side) + 'needle_drop') {
      if (!Number.isFinite(fraction)) return false
      this.seek(side, clamp(fraction, 0, 1) * this.tracks[side].duration)
      return true
    }
    if (id === prefix(side) + 'track_ten') return this.requestTrack?.(side, 10) === true
    if (id === prefix(side) + 'load') return this.requestTrack?.(side) === true
    if (/^deck_(left|right|c|d)\.track_search_(back|fwd)$/.test(id))
      return this.requestTrack?.(side, id.endsWith('_back') ? -1 : 1) === true
    const k = id.split('.')[1],
      t = this.tracks[side]
    this._clock(t)
    if (k.startsWith('sample_')) return samplePress(this,side,k)
    if (/^pad_[1-8]$/.test(k)) triggerPad(this, side, t, +k.slice(-1))
    else if (k === 'time_mode') t.elapsedMode = !t.elapsedMode
    else if (k === 'tap_bpm') {
      const now = this.ctx?.currentTime ?? performance.now()/1000
      const dt = now - (t.lastTap ?? -Infinity)
      t.lastTap = now
      if (dt > 2 || dt < .2) t.tapGaps = []
      else {
        t.tapGaps = [...(t.tapGaps || []),dt].slice(-7)
        const average = t.tapGaps.reduce((n,g)=>n+g,0)/t.tapGaps.length
        this.setBpm(side,60 / average / Math.max(.01,t.rate))
      }
    }
    else if (k === 'search_back' || k === 'search_fwd')
      this.seek(side, t.time + (k === 'search_back' ? -1 : 1))
    else if (k === 'start_stop') this.toggle(side)
    else if (t.wheel.select(k)) {
      if (!t.wheel.enabled && t.wheel.analog && t.playing) this.toggle(side)
      this.set(prefix(side) + 'pitch_fader', this.value(prefix(side) + 'pitch_fader'))
    } else if (k === 'cue') t.flx && !t.playing ? this.setCue(side) : this.cue(side)
    else if (k === 'sync') this.sync(side)
    else if (deckAction(this, side, t, k)) return true
    else if (k === 'beat_jump_back' || k === 'beat_jump_fwd') {
      this.seek(
        side,
        mod(
          t.time + ((k === 'beat_jump_back' ? -1 : 1) * (t.flx ? 4 : t.beats) * 60) / t.bpm,
          t.duration,
        ),
      )
    } else if (k === 'range') {
      const ranges = t.wheel.ranges
      t.range = ranges[(ranges.indexOf(t.range) + 1) % ranges.length]
      this.set(prefix(side) + 'pitch_fader', this.value(prefix(side) + 'pitch_fader'))
    } else if (k === 'pitch_bend_minus' || k === 'pitch_bend_plus') {
      if (t.playing && !t.held && !t.bendPlus && !t.bendMinus) {
        t.nudge = k === 'pitch_bend_plus' ? 1 : -1
        t.nudgeEnd = this.ctx.currentTime + 0.18
        this._bend(t)
        this._mix()
      }
    } else return false
    return true
  }
  state(side) {
    const t = this.tracks[side],
      b = this.buses[side]
    this._clock(t)
    let level = 0
    if (b && (t.playing || t.held || t.braking)) {
      b.analyser.getFloatTimeDomainData(b.samples)
      let sum = 0
      for (const x of b.samples) sum += x * x
      level = clamp(Math.sqrt(sum / b.samples.length) * 3.7)
    }
    return {
      playing: t.playing,
      bpm: t.rate * t.bpm,
      baseBpm: t.bpm,
      elapsedMode: !!t.elapsedMode,
      trackNumber: t.trackNumber || 1,
      trackCount: t.trackCount || 1,
      time: reverseTime(t, this.ctx?.currentTime ?? 0),
      slipTime: t.reverse ? t.time : (t.shadow?.time ?? null),
      reverse: !!t.reverse,
      slip: t.slip,
      quantize: t.quantize,
      grid: t.grid ?? 0,
      tempoReset: t.tempoLock,
      padMode: t.padMode,
      padLabels: padLabels(t),
      cuePage: t.cuePage,
      loopIn: t.loop ? t.loopStart : t.inPoint,
      loopEnd: t.loop ? loopUntil(t) : null,
      memoryCount: t.memories.length,
      memoryIndex: t.memoryIndex ?? null,
      hotLoopSpans: t.hotLoops.slice(t.cuePage * 8, t.cuePage * 8 + 8),
      duration: t.duration,
      angle: t.wheel.enabled ? t.wheel.angle : mod(t.time * RPM, TAU),
      motorAngle: t.wheel.angle,
      jogAngle: t.wheel.jogAngle,
      wheel: t.wheel.profile.kind,
      motor: t.wheel.enabled,
      rpm: t.wheel.rpmNow,
      rpmSetting: t.wheel.rpm,
      braking: t.braking,
      brake: t.wheel.brake,
      held: t.held,
      name: t.name,
      cue: t.cue,
      loop: t.loop,
      beats: t.beats,
      rate: t.rate,
      level,
      hot: t.hot,
      cues: t.cues.slice(),
      cueVersion: t.cueVersion,
      cuesSaved: t.cuesSaved,
      pitch: t.rate / t.wheel.recordRatio - 1,
      range: t.range,
      estimated: t.estimated || false,
    }
  }
  draw(side, canvas) {
    const { c, text, box, line, circle } = surface(canvas, 360, 480)
    const t = this.state(side),
      track = this.tracks[side]
    const left = side === 'L' || side === 'C',
      fg = '#f5faff',
      pale = '#9eeaff'
    const x = left ? 51 : 309
    const top = 72,
      height = 336,
      y = 240
    const trackY = (seconds) => top + (height * seconds) / t.duration
    // One rotation of the record spans the central view. The other strip shows
    // the full file. Both read from this track's PCM channel envelopes.
    const secondsPerRow = (TAU * track.wheel.secondsPerRadian) / height
    const detailY = (seconds) => y + (seconds - t.time) / secondsPerRow
    const peaks = track.peaks,
      n = peaks.length / 4
    const beat = 60 / t.baseBpm
    const loopEnd = loopUntil(track)
    const loopSpan = Math.max(0.00001, loopEnd - track.loopStart)
    const tri = (px, py, sign, color, w = 14) => {
      for (let i = 0; i < w; i++) {
        const radius = (w - i) * 0.68
        box(px + i * sign, py - radius, 1.1, 2 * radius, color)
      }
    }
    box(0, 0, 360, 480, '#05070c')
    box(99, top, 162, height, '#111320')
    box(x - 31, top, 62, height, '#111622')
    // Resample at the fractional sample position so seeking remains continuous.
    for (let row = 0; row < height; row += 2) {
      const cursor = t.time + (row - height / 2) * secondsPerRow
      const time = t.loop ? track.loopStart + mod(cursor - track.loopStart, loopSpan) : cursor
      if (!track.demo && (time < 0 || time >= t.duration)) continue
      const u = clamp(((track.demo ? mod(time, t.duration) : time) * n) / t.duration, 0, n - 1)
      const i = Math.floor(u),
        k = 4 * i,
        next = 4 * Math.min(i + 1, n - 1)
      const f = u - i
      const a = peaks[k] * (1 - f) + peaks[next] * f
      const b = peaks[k + 1] * (1 - f) + peaks[next + 1] * f
      const high = peaks[k + 2] * (1 - f) + peaks[next + 2] * f
      const mid = peaks[k + 3] * (1 - f) + peaks[next + 3] * f
      const color = spectrum(mid, high)
      const yy = top + row
      box(180 - 75 * a, yy, 75 * (a + b), 1.97, color)
      box(180 - 75 * a, yy, 75 * (a + b), 0.7, '#19346177')
      if (time < 0 || time >= t.duration) box(100, yy, 160, 2, '#00000058')
      if (t.loop && time - track.loopStart < 2 * secondsPerRow) box(99, yy, 162, 1.6, '#81ffb4')
    }
    for (let j = 0; j < 168; j++) {
      const k = j * 4,
        p = track.overview
      box(x - 29 * p[k], top + 2 * j, 29 * (p[k] + p[k + 1]), 2.03, spectrum(p[k + 3], p[k + 2]))
    }
    box(97, top, 1.6, height, '#868ea3')
    box(261, top, 1.6, height, '#868ea3')
    for (let j = Math.ceil((t.time - 0.9) / beat); j * beat < t.time + 0.9; j++) {
      const yy = detailY(j * beat)
      box(99, yy, 161, 1, j % 4 ? '#ffffff49' : '#ffffffa9')
      box(99, yy - 1, j % 4 ? 7 : 14, 2.5, fg)
      box(260 - (j % 4 ? 7 : 14), yy - 1, j % 4 ? 7 : 14, 2.5, fg)
    }
    // Eight cue points match the trigger pads, including the loop and cue state.
    for (let i = 0; i < 8; i++) {
      const point = t.cues[i]
      if (point === null) continue
      tri(x + (left ? 32 : -32), trackY(point), left ? -1 : 1, colors[i], 16)
      if (t.loop && (point < track.loopStart || point >= loopEnd)) continue
      const pos = detailY(point)
      if (pos > top && pos < top + height) {
        tri(100, pos, 1, colors[i], 17)
        tri(259, pos, -1, colors[i], 17)
      }
    }
    if (t.loop) {
      const start = trackY(track.loopStart)
      const end = trackY(loopEnd)
      box(x + (left ? -35 : 31), start, 4, end - start, '#81ffb4')
    }
    if (t.cue) box(x - 29, trackY(t.cue), 58, 2, '#ff9f34')
    tri(x + (left ? -37 : 37), trackY(t.time), left ? 1 : -1, fg, 17)
    box(x - 30, trackY(t.time) - 1, 60, 2, fg)
    box(left ? 99 : 0, y - 1, 261, 2, fg)
    c.lineCap = 'butt'
    const endX = 180 + 166 * Math.sin(t.angle),
      endY = y - 166 * Math.cos(t.angle)
    line(180, y, endX, endY, '#10182c70', 23)
    line(180, y, endX, endY, '#c9f4ff', 18)
    line(180, y, endX, endY, '#efffff', 6)
    circle(180, y, 12, '#111629')
    circle(180, y, 6, fg)

    // Stepped decimal readouts, playback direction and loop length.
    c.lineCap = 'round'
    circle(31, 41, 14, fg, 5, Math.PI * 1.07, Math.PI * 1.94)
    tri(40, 37, 1, fg, 12)
    text(String(this.sides.indexOf(side) + 1), 72, 36, 32, t.playing ? pale : fg)
    const readout = (whole, fraction, x, yy, size, width) => {
      c.font = font(size)
      const major = Math.min(c.measureText(whole).width, width)
      const tiny = Math.round(size * 0.64)
      c.font = font(tiny)
      const minor = Math.min(c.measureText(fraction).width, 35)
      text(whole, x - (minor + 3) * 0.5, yy, size, fg, major)
      text(fraction, x + (major + 3) * 0.5, yy + (size - tiny) * 0.34, tiny, fg, minor)
    }
    const [whole, tenth] = t.bpm.toFixed(1).split('.')
    readout((t.estimated ? '~' : '') + whole, '.' + tenth, 180, 35, 62, 106)
    text('±' + Math.round(t.range * 100), 311, 21, 26, fg)
    text((t.pitch >= 0 ? '+' : '') + (100 * t.pitch).toFixed(1) + '%', 311, 49, 27, pale, 82)
    const loopColor = t.loop ? '#67f1ab' : fg
    circle(27, 448, 10, loopColor, 4, Math.PI * 0.5, Math.PI * 1.5)
    circle(42, 448, 10, loopColor, 4, -Math.PI * 0.5, Math.PI * 0.5)
    box(27, 436, 15, 4, loopColor)
    box(27, 456, 15, 4, loopColor)
    tri(33, 458, -1, loopColor, 9)
    text(t.beats < 1 ? '1/' + Math.round(1 / t.beats) : String(t.beats), 78, 448, 31, loopColor, 36)
    const [time, decimal] = clock(t.duration - t.time).split('.')
    readout('−' + time, '.' + decimal, 180, 447, 47, 129)
    text(
      t.hot ? 'C' + t.hot : track.key || '––',
      311,
      447,
      32,
      t.hot ? colors[t.hot - 1] : '#9297ff',
      56,
    )
    c.restore()
  }
  drawPads(side, canvas) {
    const { c, text, box } = surface(canvas, 800, 86),
      s = this.state(side)
    box(0, 0, 800, 86, '#020305')
    for (let i = 0; i < 4; i++) {
      const x = 100 + 200 * i
      box(x - 87, 6, 174, 74, '#10131a')
      for (let j = 0; j < 2; j++) {
        const n = i + j * 4,
          y = 25 + j * 36
        box(x - 78, y - 11, 7, 22, s.padMode !== 'jump' && s.cues[n] === null ? '#394252' : colors[n])
        text(
          s.padMode === 'jump'
            ? s.padLabels[n] + ' BEAT'
            : s.padLabels[n] + '   ' + (s.cues[n] === null ? 'EMPTY' : clock(s.cues[n])),
          x + 6,
          y,
          25,
          s.hot === n + 1 ? 'white' : '#c0c9d3',
          142,
        )
      }
    }
    c.restore()
  }
  drawFx(canvas) {
    const { c, text, box } = surface(canvas, 360, 120)
    box(0, 0, 360, 120, '#020305')
    const fx = this.fxState()
    const lamp = fx.active.some(Boolean) ? '#53ecc4' : '#99a8b9'
    const live = fx.active.map((v, i) => (v ? 'ABCD'[i] : '')).join('')
    const label = live ? 'ON · ' + live : fx.assigned.some(Boolean) ? 'READY' : 'ASSIGN'
    text(fx.name.toUpperCase(), 118, 26, 37, '#ffffff', 219)
    text(label, 290, 26, 25, lamp, 120)
    box(13, 49, 334, 5, '#233243')
    if (fx.depth > 0) box(13, 49, 334 * fx.depth, 5, lamp)
    text(fx.beat + ' BEAT    DEPTH ' + Math.round(fx.depth * 100) + '%', 180, 75, 25, '#d6e4ef', 334)
    const note = this.fxKnob
      ? ['Mic', 'Sampler'].includes(fx.destination)
        ? fx.help
        : (typeof fx.destination === 'number' ? 'Channel ' : '') + fx.destination + ' · ' + fx.help
      : live
        ? fx.help
        : !fx.assigned.some(Boolean)
          ? 'Select a channel to route FX'
          : 'Hold paddle down · Push up to latch'
    text(note, 180, 104, 18, '#8fb3d7', 336)
    c.restore()
  }
  destroy() {
    for (const s of this.sides) {
      this.buses[s]?.effects?.destroy()
      this.requests[s]++
      this.tracks[s].playing = false
      this.tracks[s].wheel.rest()
      this._stop(this.tracks[s])
    }
    if (this.ctx && this.ctx.state !== 'closed') return this.ctx.close()
  }
}
// Warm kick energy, violet melodic material and cyan transients. Quantizing
// the palette keeps the display stable across zoom levels and screen sizes.
const shades = [
  '#ed5859',
  '#ff8840',
  '#ffce60',
  '#ffe6a2',
  '#ff98cd',
  '#e36acb',
  '#b973ff',
  '#899aff',
  '#53cdfc',
  '#a8fbff',
]
function spectrum(mid, high) {
  return shades[Math.round(9 * clamp(1.34 * mid + 2.45 * high - 0.06))]
}

const font = (size) => '700 ' + size + 'px "Barlow Condensed", "Arial Narrow", sans-serif'
function surface(canvas, w, h) {
  const c = canvas.getContext('2d')
  c.save()
  c.setTransform(canvas.width / w, 0, 0, canvas.height / h, 0, 0)
  c.textAlign = 'center'
  c.textBaseline = 'middle'
  c.lineCap = 'round'
  return {
    c,
    text(str, x, y, size, color, max = w) {
      c.fillStyle = color
      c.font = font(size)
      c.fillText(str, x, y, max)
    },
    box(x, y, width, height, color) {
      c.fillStyle = color
      c.fillRect(x, y, width, height)
    },
    line(x, y, x2, y2, color, width) {
      c.strokeStyle = color
      c.lineWidth = width
      c.beginPath()
      c.moveTo(x, y)
      c.lineTo(x2, y2)
      c.stroke()
    },
    circle(x, y, r, color, stroke = 0, a = 0, b = TAU) {
      c.beginPath()
      c.arc(x, y, r, a, b)
      if (stroke) {
        c.lineWidth = stroke
        c.strokeStyle = color
        c.stroke()
      } else {
        c.fillStyle = color
        c.fill()
      }
    },
  }
}
