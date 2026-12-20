// Two physical decks. The same sample data feeds the turntables, overview and OLEDs.
// Decode happens on this device. No audio, metadata or filenames are sent anywhere.
const TAU = 2 * Math.PI,
  RPM = (TAU * 100) / 180
const clamp = (v, lo = 0, hi = 1) => Math.min(hi, Math.max(lo, v))
const mod = (v, n) => ((v % n) + n) % n
const SIDES = ['L', 'R'],
  prefix = (s) => (s === 'L' ? 'deck_left.' : 'deck_right.')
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
function pattern(right) {
  const sr = 32000,
    bpm = right ? 126 : 124,
    beat = 60 / bpm,
    n = Math.round(beat * 32 * sr)
  const channels = [new Float32Array(n), new Float32Array(n)]
  const gates = right ? [2, 5, 7, 10, 11, 14] : [2, 3, 6, 9, 10, 14]
  const starts = right ? [1, 6, 10, 13] : [2, 7, 11, 14]
  let rand = right ? 986 : 131,
    prev = 0
  const random = () => (rand = (Math.imul(rand, 1664525) + 1013904223) >>> 0) / 2147483648 - 1
  const tone = (hz, t) => Math.sin(TAU * hz * t)
  const roots = right ? [55, 65.406, 49, 55] : [55, 55, 43.654, 49]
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
  return { channels, sr, bpm, name: right ? 'Glass Steps' : 'Night Shift', duration: n / sr, demo: true }
}

// Peak envelopes for both channels. Bass and treble energy color the waveform.
// An onset autocorrelation over up to 90 seconds gives a rough file tempo.
function analyze(track) {
  const [a, b = a] = track.channels,
    sr = track.sr
  const stride = Math.max(72, Math.ceil(a.length / 36000)),
    n = Math.ceil(a.length / stride)
  const peaks = new Float32Array(n * 4)
  let max = 0.001
  for (let j = 0, i = 0; j < n; j++) {
    let l = 0,
      r = 0,
      delta = 0
    const end = Math.min(a.length, i + stride)
    for (; i < end; i++) {
      l = Math.max(l, Math.abs(a[i]))
      r = Math.max(r, Math.abs(b[i]))
      delta += Math.abs(a[i] - (a[i - 1] || 0))
    }
    peaks.set([l, r, clamp((delta * 8) / (stride * (l + 0.04))), 0], j * 4)
    max = Math.max(max, l, r)
  }
  for (let i = 0; i < peaks.length; i += 4) {
    peaks[i] = Math.sqrt(peaks[i] / max)
    peaks[i + 1] = Math.sqrt(peaks[i + 1] / max)
  }
  track.peaks = peaks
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
  }
  return Object.assign(track, {
    playing: false,
    time: 0,
    angle: 0,
    stamp: 0,
    rate: 1,
    range: 0.1,
    cue: 0,
    beats: 4,
    loop: false,
    loopStart: 0,
    hot: 0,
    bank: 0,
  })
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
  input
    .connect(trim)
    .connect(low)
    .connect(mid)
    .connect(high)
    .connect(lp)
    .connect(hp)
    .connect(fader)
    .connect(analyser)
    .connect(cross)
    .connect(out)
  return { input, trim, low, mid, high, lp, hp, fader, cross, analyser, samples: new Float32Array(512) }
}

export class DeckEngine {
  constructor() {
    this.tracks = { L: analyze(pattern(false)), R: analyze(pattern(true)) }
    this.values = {
      'mixer.main_level': 0.75,
      'mixer.fader_ch1': 1,
      'mixer.fader_ch2': 1,
      'mixer.fader_ch3': 0,
      'mixer.fader_ch4': 0,
    }
    this.requests = { L: 0, R: 0 }
    this.buses = {}
    this.fx = 'FILTER'
  }
  _activate() {
    if (!this.ctx) {
      const ctx = (this.ctx = new AudioContext({ latencyHint: 'interactive' }))
      const out = (this.out = ctx.createGain()),
        limiter = ctx.createDynamicsCompressor()
      limiter.threshold.value = -5
      limiter.ratio.value = 12
      limiter.knee.value = 2
      limiter.attack.value = 0.003
      limiter.release.value = 0.14
      out.connect(limiter).connect(ctx.destination)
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
      for (const side of SIDES) this.buses[side] = makeBus(ctx, out)
      this._mix()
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
    return this.values[id] ?? 0.5
  }
  _mix() {
    if (!this.ctx) return
    const now = this.ctx.currentTime,
      adjust = (p, v) => p.setTargetAtTime(v, now, 0.008),
      v = (id) => this.value('mixer.' + id)
    adjust(this.out.gain, v('main_level') * 0.75)
    SIDES.forEach((side, i) => {
      const b = this.buses[side],
        ch = 'ch' + (i + 1) + '_'
      adjust(b.trim.gain, v(ch + 'level') * 2)
      for (const k of ['low', 'mid', 'high']) {
        const pos = v(ch + k) - 0.5
        adjust(b[k].gain, pos * (pos < 0 ? 56 : 24))
      }
      const f = v(ch + 'fx') * 2 - 1
      adjust(b.lp.frequency, 20000 * Math.pow(0.004, Math.max(0, -f)))
      adjust(b.hp.frequency, 18 * Math.pow(500, Math.max(0, f)))
      adjust(b.fader.gain, v('fader_ch' + (i + 1)))
      adjust(b.cross.gain, Math.cos(((i ? 1 - v('crossfader') : v('crossfader')) * Math.PI) / 2))
    })
  }
  _clock(t) {
    if (!t.playing) return
    const now = this.ctx.currentTime,
      dt = (now - t.stamp) * t.rate
    const elapsed = t.loop || t.demo ? dt : Math.min(dt, t.duration - t.time)
    t.stamp = now
    t.angle = mod(t.angle + RPM * elapsed, TAU)
    t.time += elapsed
    if (t.loop) {
      const end = Math.min(t.duration, t.loopStart + (60 * t.beats) / t.bpm)
      if (t.time >= end)
        t.time = t.loopStart + mod(t.time - t.loopStart, Math.max(0.00001, end - t.loopStart))
    } else if (t.time >= t.duration) {
      if (t.demo) t.time %= t.duration
      else {
        t.time = t.duration
        t.playing = false
        this._stop(t)
      }
    }
  }
  _stop(t) {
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
    if (!t.playing) return
    const ctx = this._activate(),
      now = ctx.currentTime
    const src = (t.src = ctx.createBufferSource()),
      gain = (t.gain = ctx.createGain())
    src.buffer = this._buffer(t)
    src.loop = t.demo || t.loop
    if (t.loop) {
      src.loopStart = t.loopStart
      src.loopEnd = Math.min(t.duration, t.loopStart + (60 * t.beats) / t.bpm)
      t.time =
        src.loopStart + mod(t.time - src.loopStart, Math.max(0.00001, src.loopEnd - src.loopStart))
    }
    if (t.time >= t.duration) t.time = 0
    src.playbackRate.value = t.rate
    src.connect(gain).connect(this.buses[side].input)
    gain.gain.setValueAtTime(0, now)
    gain.gain.linearRampToValueAtTime(1, now + 0.004)
    t.stamp = now
    src.start(now, t.time)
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
    this._stop(this.tracks[side])
    this.tracks[side] = track
    this.values[prefix(side) + 'pitch_fader'] = 0.5
    return this.state(side)
  }
  toggle(side) {
    const t = this.tracks[side]
    this._clock(t)
    t.playing = !t.playing
    this._restart(side)
    return t.playing
  }
  cue(side) {
    const t = this.tracks[side]
    this._clock(t)
    t.playing = false
    t.loop = false
    t.time = t.cue
    t.angle = mod(t.time * RPM, TAU)
    t.hot = 0
    this._stop(t)
  }
  setCue(side) {
    const t = this.tracks[side]
    this._clock(t)
    t.cue = clamp(t.time, 0, t.duration - 0.001)
  }
  seek(side, seconds) {
    if (!Number.isFinite(seconds)) return
    const t = this.tracks[side]
    this._clock(t)
    t.time = clamp(seconds, 0, t.duration - 0.00001)
    t.angle = mod(t.time * RPM, TAU)
    t.loop = false
    t.hot = 0
    this._restart(side)
  }
  pad(side, n) {
    const t = this.tracks[side]
    if (!Number.isInteger(n) || n < 1 || n > 8) return
    this.seek(side, ((n - 1) * t.duration) / 8)
    t.hot = n
    if (!t.playing) this.toggle(side)
  }
  // Audition a short forward or reverse PCM slice when scratching a paused platter.
  turn(side, radians) {
    if (!Number.isFinite(radians) || !radians) return
    const t = this.tracks[side]
    this._clock(t)
    const ctx = this._activate()
    const before = t.time
    this.seek(side, mod(t.time + radians / RPM, t.duration))
    if (t.playing || ctx.currentTime < (t.grainAt || 0)) return
    const n = Math.min(t.channels[0].length, Math.floor(0.054 * t.sr))
    const buf = ctx.createBuffer(t.channels.length, n, t.sr)
    for (let ch = 0; ch < t.channels.length; ch++) {
      const src = t.channels[ch],
        dest = buf.getChannelData(ch)
      for (let i = 0; i < n; i++)
        dest[i] =
          src[mod(Math.floor(before * t.sr) + Math.sign(radians) * i, src.length)] *
          Math.sin((i * Math.PI) / n) *
          0.52
    }
    const grain = ctx.createBufferSource()
    grain.buffer = buf
    grain.connect(this.buses[side].input)
    grain.start()
    t.grainAt = ctx.currentTime + 0.026
  }
  setBpm(side, bpm) {
    if (!Number.isFinite(bpm) || bpm < 30 || bpm > 300) return false
    const t = this.tracks[side]
    this._clock(t)
    t.bpm = bpm
    t.estimated = false
    if (t.loop) this._restart(side)
    return true
  }
  sync(side) {
    const t = this.tracks[side],
      other = this.tracks[side === 'L' ? 'R' : 'L']
    this._clock(t)
    this._clock(other)
    const rate = clamp((other.bpm * other.rate) / t.bpm, 0.5, 1.5)
    if (Math.abs(rate - 1) > t.range) t.range = 0.5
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
    if (/^deck_(left|right)\.pitch_fader$/.test(id)) {
      const side = id.startsWith('deck_left') ? 'L' : 'R',
        t = this.tracks[side]
      this._clock(t)
      t.rate = 1 + (2 * v - 1) * t.range
      if (t.src) t.src.playbackRate.setValueAtTime(t.rate, this.ctx.currentTime)
    } else if (!/^mixer\.(ch[12]_(fx|low|mid|high|level)|crossfader|main_level|fader_ch[12])$/.test(id))
      return false
    this.values[id] = v
    this._mix()
    return true
  }
  press(id) {
    const side = id.startsWith('deck_left.') ? 'L' : id.startsWith('deck_right.') ? 'R' : null
    if (!side) return false
    const k = id.split('.')[1],
      t = this.tracks[side]
    this._clock(t)
    if (/^pad_[1-8]$/.test(k)) this.pad(side, +k.slice(-1))
    else if (k === 'start_stop') this.toggle(side)
    else if (k === 'cue') this.cue(side)
    else if (k === 'sync') this.sync(side)
    else if (k === 'loop_on') {
      t.loop = !t.loop
      if (t.loop) t.loopStart = clamp(t.time, 0, t.duration - 0.01)
      this._restart(side)
    } else if (k === 'loop_half' || k === 'loop_double') {
      t.beats = clamp(t.beats * (k === 'loop_half' ? 0.5 : 2), 1 / 16, 32)
      if (t.loop) this._restart(side)
    } else if (k === 'beat_jump_back' || k === 'beat_jump_fwd') {
      this.seek(
        side,
        mod(t.time + ((k === 'beat_jump_back' ? -1 : 1) * t.beats * 60) / t.bpm, t.duration),
      )
    } else if (k === 'range') {
      const ranges = [0.06, 0.1, 0.16, 0.5]
      t.range = ranges[(ranges.indexOf(t.range) + 1) % 4]
      this.set(prefix(side) + 'pitch_fader', this.value(prefix(side) + 'pitch_fader'))
    } else if (k === 'pitch_bend_minus' || k === 'pitch_bend_plus') {
      const key = prefix(side) + 'pitch_fader'
      this.set(key, this.value(key) + (k === 'pitch_bend_plus' ? 0.01 : -0.01))
    } else return false
    return true
  }
  state(side) {
    const t = this.tracks[side],
      b = this.buses[side]
    this._clock(t)
    let level = 0
    if (b && t.playing) {
      b.analyser.getFloatTimeDomainData(b.samples)
      let sum = 0
      for (const x of b.samples) sum += x * x
      level = clamp(Math.sqrt(sum / b.samples.length) * 3.7)
    }
    return {
      playing: t.playing,
      bpm: t.rate * t.bpm,
      baseBpm: t.bpm,
      time: t.time,
      duration: t.duration,
      angle: t.angle,
      name: t.name,
      cue: t.cue,
      loop: t.loop,
      beats: t.beats,
      rate: t.rate,
      level,
      hot: t.hot,
      pitch: t.rate - 1,
      range: t.range,
      estimated: t.estimated || false,
    }
  }
  draw(side, canvas) {
    const { c, text, box, line, circle } = surface(canvas, 360, 480)
    const t = this.state(side),
      track = this.tracks[side]
    const accent = side === 'L' ? '#357dff' : '#14cbb9',
      fg = '#f7faff',
      dim = '#bfc8d9'
    const percent = t.time / t.duration
    box(0, 0, 360, 480, '#040609')
    // The position arc follows the track. The long white needle follows the motor.
    circle(180, 242, 163, '#272c36', 22)
    if (percent > 0) circle(180, 242, 163, accent, 22, -Math.PI / 2, -Math.PI / 2 + TAU * percent)
    circle(180 + 163 * Math.sin(TAU * percent), 242 - 163 * Math.cos(TAU * percent), 8.5, fg)
    text((t.estimated ? '~' : '') + t.bpm.toFixed(1), 180, 38, 61, fg, 169)
    text('±' + Math.round(t.range * 100) + '%', 312, 24, 23, dim, 82)
    text((t.pitch >= 0 ? '+' : '') + (t.pitch * 100).toFixed(1) + '%', 312, 52, 24, fg, 88)
    text(t.playing ? '▶' : 'Ⅱ', 25, 39, 26, t.playing ? '#4ef4a4' : fg)
    text(side === 'L' ? '1' : '2', 62, 39, 38, fg)
    // The colored bands map to the sampled channels. Narrow amber highlights show
    // higher-frequency transients. Each column spans the actual audio range shown.
    const peaks = track.peaks,
      n = peaks.length / 4,
      w = 282,
      left = 39,
      y = 242
    const offset = clamp(Math.floor(percent * n), 0, n - 1)
    const window = Math.min(n, Math.max(150, Math.floor((((n * 60) / t.baseBpm) * 10) / t.duration)))
    const first = offset - Math.floor(window * 0.5)
    box(left, y - 43, w, 86, '#0f141e')
    const sliceSecs = (window * t.duration) / n,
      beat = 60 / t.baseBpm
    const start = (first * t.duration) / n
    for (
      let j = Math.max(0, Math.ceil(start / beat));
      j * beat <= Math.min(start + sliceSecs, t.duration);
      j++
    ) {
      const x = left + (w * (j * beat - start)) / sliceSecs
      line(x, y - 43, x, y + 43, j % 4 ? '#22303d' : '#385273', j % 4 ? 1 : 2)
    }
    for (let x = 0; x < w; x++) {
      const from = first + Math.floor((x * window) / w),
        to = first + Math.ceil(((x + 1) * window) / w)
      if ((from < 0 || from >= n) && !track.demo) continue
      let l = 0,
        r = 0,
        hi = 0
      for (let j = from; j < to; j++) {
        const index = 4 * (track.demo ? mod(j, n) : Math.min(j, n - 1))
        l = Math.max(l, peaks[index])
        r = Math.max(r, peaks[index + 1])
        hi = Math.max(hi, peaks[index + 2])
      }
      const h1 = l * 41,
        h2 = r * 41
      if (track.demo && (from < 0 || from >= n)) c.globalAlpha = 0.55
      box(left + x, y - h1, 1.2, h1 + h2, hi > 0.39 ? '#6fa8ff' : hi > 0.24 ? '#ee77fa' : '#fa425c')
      box(left + x, y - h1 * 0.65, 1.2, (h1 + h2) * 0.65, hi > 0.39 ? '#abf9ff' : '#ff922e')
      box(left + x, y - h1 * 0.23, 1.2, (h1 + h2) * 0.23, '#ffeab4')
      c.globalAlpha = 1
    }
    line(180, y - 44, 180, y + 44, fg, 2)
    const dx = 148 * Math.sin(t.angle),
      dy = -148 * Math.cos(t.angle)
    line(180, 242, 180 + dx, 242 + dy, '#0007', 14)
    line(180, 242, 180 + dx, 242 + dy, '#fefefe', 9)
    circle(180, 242, 12, '#030405')
    circle(180, 242, 6.2, '#fff')
    // Keep labels legible when the virtual needle passes the readouts.
    const readout = (str, y, size, col, max) => {
      c.font = '700 ' + size + 'px "Barlow Condensed", "Arial Narrow", sans-serif'
      const width = Math.min(max, c.measureText(str).width) + 9
      box(180 - width / 2, y - size * 0.53, width, size * 1.06, '#040609')
      text(str, 180, y, size, col, max)
    }
    readout(t.name, 136, 23, dim, 185)
    readout(clock(t.time), 171, 34, fg, 195)
    readout(t.loop ? 'LOOP' : 'DECK ' + (side === 'L' ? 1 : 2), 313, 28, t.loop ? '#82f8c3' : fg, 200)
    readout(
      t.hot ? 'CUE ' + t.hot : t.playing ? 'PLAY' : 'CUE',
      347,
      21,
      t.playing ? '#59e7ac' : dim,
      180,
    )
    text(
      t.beats < 1 ? '1/' + Math.round(1 / t.beats) : String(t.beats),
      42,
      447,
      34,
      t.loop ? '#71f6b5' : fg,
      62,
    )
    text('−' + clock(t.duration - t.time), 186, 447, 42, fg, 206)
    // Channel meter reads after EQ and trim, before the crossfader.
    for (let i = 0; i < 7; i++)
      box(
        307,
        463 - i * 6,
        32,
        4.5,
        i < Math.round(t.level * 7) ? (i === 6 ? '#ff4747' : i >= 4 ? '#ffd262' : '#37f18b') : '#26313b',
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
        box(x - 78, y - 11, 7, 22, colors[n])
        text(
          n + 1 + '   ' + clock((n * s.duration) / 8),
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
    const a = this.state('L'),
      b = this.state('R')
    text('1   ' + a.bpm.toFixed(1) + '      2   ' + b.bpm.toFixed(1), 180, 34, 42, '#f4ffff', 336)
    text(
      this.fx + '      MIX   ' + Math.round(this.value('mixer.crossfader') * 100) + '%',
      180,
      85,
      33,
      '#c2d4da',
      330,
    )
    c.restore()
  }
  destroy() {
    for (const s of SIDES) {
      this.requests[s]++
      this.tracks[s].playing = false
      this._stop(this.tracks[s])
    }
    if (this.ctx && this.ctx.state !== 'closed') return this.ctx.close()
  }
}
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
      c.font = '700 ' + size + 'px "Barlow Condensed", "Arial Narrow", sans-serif'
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
