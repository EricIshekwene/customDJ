// Live DSP for the custom instrument. These are original treatments for the
// labeled selections, with no manufacturer impulse responses or DSP assets.
export const MAIN_FX = [
  'Echo',
  'Recycler',
  'Scale Down',
  'Reverb',
  'Matrix',
  'Echo Out',
  'Back Spin',
  'Flanger',
  'Vinyl Brake',
  'Phaser',
  'Riser',
  'Low Cut Echo',
  'Multi Tap',
  'Spiral',
  'Trans',
  'Enigma Jet',
  'Stretch',
  'Slip Roll',
  'Roll',
  'Mobius Saw',
  'Mobius Tri',
]
export const COLOR_FX = [
  'Filter',
  'Filter Roll',
  'Noise',
  'Flanger',
  'Space',
  'Dub Echo',
  'Crush',
  'Pitch',
]
// Physical order from the FLX10 instructions, pp. 94–98 and the channel
// legend. Processor indices stay stable for older saved MIDI assignments.
export const beatOrder = [12, 1, 13, 14, 4, 15, 16, 8, 10, 17, 18, 19, 20, 21]
export const routes = [3, 1, 2, 4, 'Mic', 'Sampler', 'Master']
export const BEATS = [1 / 16, 1 / 8, 1 / 4, 1 / 2, 1, 2]
export const beatName = (b) => (b >= 1 ? String(b) : '1/' + Math.round(1 / b))
const help = [
  'Beat delay with adjustable feedback',
  'Short repeating slice with feedback',
  'Lower pitch without changing playback speed',
  'Stereo room with an adjustable high cut',
  'Beat gate with an adjustable floor',
  'Fade into a repeating echo tail',
  'Capture a short phrase and reverse it',
  'Sweep a moving comb filter',
  'Slow a wet copy to a stop',
  'Sweep four phase-shifted stages',
  'Build a rising resonant sweep',
  'High-pass the repeating echo',
  'Hear seven fading taps',
  'Feed a changing delay into a short room',
  'Gate the signal on every division',
  'Sweep three interleaved flangers',
  'Retrigger overlapping slowed slices',
  'Recapture the slice as the beat changes',
  'Hold one beat-synced phrase',
  'Layer rising saw waves',
  'Layer rising triangle waves',
]
const paddle = ['mixer.fx_paddle_left', 'mixer.fx_paddle_right']
export class EffectsRack {
  constructor(count) {
    this.selection = 0
    this.color = 0
    this.destination = 'Master'
    this.assign = Array(count).fill(true)
    this.latched = [false, false]
    this.held = [false, false]
  }
  reset() {
    this.latched.fill(false)
    this.held.fill(false)
  }
  active(i) {
    return this.latched[i] || this.held[i]
  }
  selector(role, v) {
    if (role === 'mixer.fx_rotary')
      this.selection = beatOrder[Math.round(v * (beatOrder.length - 1))] - 1
    else if (role === 'mixer.fx_route') {
      this.destination = routes[Math.round(v * (routes.length - 1))]
      this.assign = this.assign.map(
        (_, i) => this.destination === 'Master' || this.destination === i + 1,
      )
    } else return false
    return true
  }
  hold(role, down) {
    const i = paddle.indexOf(role)
    if (i === -1) return false
    this.held[i] = !!down
    return true
  }
  lit(role) {
    const i = paddle.indexOf(role)
    if (i >= 0) return this.active(i)
    if (role === 'mixer.fx_on') return this.active(0) || this.active(1)
    if (
      role === 'mixer.main_fx_' + (this.selection + 1) ||
      role === 'mixer.chfx_sel_' + (this.color + 1)
    )
      return true
    const n = role.match(/^mixer\.fx_assign_ch([1-4])$/)
    return !!n && !!this.assign[+n[1] - 1]
  }
  press(role, values) {
    const i = paddle.indexOf(role)
    const preset = role.match(/^mixer\.main_fx_([1-9]|1[0-9]|2[01])$/)
    const tone = role.match(/^mixer\.chfx_sel_([1-8])$/)
    const target = role.match(/^mixer\.fx_assign_ch([1-4])$/)
    if (i >= 0) this.latched[i] = !this.latched[i]
    else if (preset) this.selection = +preset[1] - 1
    else if (tone) this.color = +tone[1] - 1
    else if (target && +target[1] <= this.assign.length) {
      const ch = +target[1] - 1
      this.assign[ch] = !this.assign[ch]
      this.destination = this.assign.every(Boolean) ? 'Master' : 'Manual'
    } else if (role === 'mixer.fx_on') this.latched.fill(!this.latched.some(Boolean))
    else if (role === 'mixer.fx_select') this.selection = (this.selection + 1) % MAIN_FX.length
    else if (role === 'mixer.beat_left' || role === 'mixer.beat_right') {
      const last = BEATS.length - 1
      values['mixer.fx_beat'] =
        Math.max(
          0,
          Math.min(last, Math.round(values['mixer.fx_beat'] * last) + (role.endsWith('right') ? 1 : -1)),
        ) / last
    } else return false
    return true
  }
  state(values) {
    const beats = BEATS[Math.round(values['mixer.fx_beat'] * (BEATS.length - 1))]
    return {
      name: MAIN_FX[this.selection],
      destination: this.destination,
      color: COLOR_FX[this.color],
      number: this.selection + 1,
      colorNumber: this.color + 1,
      left: this.active(0),
      right: this.active(1),
      assigned: [...this.assign],
      active: this.assign.map((v, i) => v && this.active(i % 2)),
      latched: [...this.latched],
      held: [...this.held],
      depth: values['mixer.fx_depth'],
      parameter: values['mixer.fx_parameter'],
      beats,
      beat: beatName(beats),
      help: ['Mic', 'Sampler'].includes(this.destination)
        ? this.destination + ' input unavailable'
        : help[this.selection],
    }
  }
}

// Reuse impulse and modulation samples across buses within the same context.
const tables = new WeakMap()
function buffer(ctx, key, seconds, channels, fill) {
  let cache = tables.get(ctx)
  if (!cache) {
    cache = new Map()
    tables.set(ctx, cache)
  }
  if (cache.has(key)) return cache.get(key)
  const n = Math.round(ctx.sampleRate * seconds)
  const array = ctx.createBuffer(channels, n, ctx.sampleRate)
  let seed = 18231
  const noise = () => {
    seed = (seed * 16807) % 2147483647
    return (2 * seed) / 2147483647 - 1
  }
  for (let c = 0; c < channels; c++) {
    const data = array.getChannelData(c)
    for (let i = 0; i < n; i++) data[i] = fill(i / n, noise, c)
  }
  cache.set(key, array)
  return array
}

function processor(ctx, input, mode, initial) {
  const nodes = [],
    sources = []
  function track(node) {
    nodes.push(node)
    return node
  }
  function gain(initial = 1) {
    const node = track(ctx.createGain())
    node.gain.value = initial
    return node
  }
  function tone(type, hz) {
    const node = track(ctx.createBiquadFilter())
    node.type = type
    node.frequency.value = hz
    node.Q.value = 0.65
    return node
  }
  function run(source) {
    sources.push(source)
    source.start()
    return source
  }
  function loop(data) {
    const src = track(ctx.createBufferSource())
    src.buffer = data
    src.loop = true
    return run(src)
  }
  function oscillator(type, hz) {
    const source = track(ctx.createOscillator())
    source.type = type
    source.frequency.value = hz
    return run(source)
  }
  const params = new Map()
  function smooth(param, value) {
    if (params.get(param) === value) return
    if (params.has(param)) param.setTargetAtTime(value, ctx.currentTime, 0.012)
    else param.value = value
    params.set(param, value)
  }
  const source = gain(),
    result = gain()
  input.connect(source)
  let update
  if (mode === 'Multi Tap') {
    // Seven reflections taper independently of the feedback delay.
    const taps = Array.from({ length: 7 }, (_, i) => {
      const delay = track(ctx.createDelay(4))
      source
        .connect(delay)
        .connect(gain(0.42 * 0.8 ** i))
        .connect(result)
      return delay
    })
    update = ({ seconds }) => taps.forEach((v, i) => smooth(v.delayTime, ((i + 1) * seconds) / 8))
  } else if (mode === 'Roll' || mode === 'Slip Roll') {
    // Record one complete division into an audio-rate delay loop. Recapture
    // when the Slip Roll division changes. Normal Roll keeps its first slice.
    const head = track(ctx.createDelay(9)),
      feedback = gain(0.998)
    source.connect(head).connect(feedback).connect(head)
    source.connect(result)
    const replay = gain(0)
    head.connect(replay).connect(result)
    let last
    update = ({ seconds }) => {
      if (seconds === last || (last !== undefined && mode === 'Roll')) return
      const now = ctx.currentTime
      last = seconds
      head.delayTime.value = seconds
      for (const [node, a, b] of [
        [source, 1, 0],
        [feedback, 0, 0.998],
        [replay, 0, 1],
      ]) {
        node.gain.cancelScheduledValues(now)
        node.gain.setValueAtTime(a, now)
        node.gain.setValueAtTime(a, now + seconds - 0.002)
        node.gain.linearRampToValueAtTime(b, now + seconds)
      }
    }
  } else if (mode === 'Stretch') {
    // Overlap successive grain windows. Each window reads the live delay
    // head more slowly than real time, then retriggers on the next division.
    const voices = []
    for (const i of [0, 1]) {
      const delay = track(ctx.createDelay(9)),
        depth = gain(0.2),
        window = gain(0)
      const phase = (t) => (t + i * 0.5) % 1
      const ramp = loop(buffer(ctx, 'stretch' + i, 1, 1, phase))
      const hann = loop(buffer(ctx, 'stretch-win' + i, 1, 1, (t) => Math.sin(Math.PI * phase(t)) ** 2))
      ramp.connect(depth).connect(delay.delayTime)
      hann.connect(window.gain)
      source.connect(delay).connect(window).connect(result)
      voices.push({ ramp, hann, depth })
    }
    update = ({ seconds, depth }) => {
      for (const v of voices) {
        smooth(v.depth.gain, seconds * (0.1 + 0.72 * depth))
        for (const s of [v.ramp, v.hann]) smooth(s.playbackRate, 1 / seconds)
      }
    }
  } else if (mode === 'Mobius Saw' || mode === 'Mobius Tri' || mode === 'Enigma Jet') {
    const rates = []
    for (const i of [0, 1, 2]) {
      const phase = (t) => (t + i / 3) % 1
      const window = gain(0)
      const hann = loop(buffer(ctx, 'jet-hann' + i, 1, 1, (t) => Math.sin(Math.PI * phase(t)) ** 2))
      const ramp = loop(buffer(ctx, 'jet-ramp' + i, 1, 1, phase))
      rates.push(hann, ramp)
      hann.connect(window.gain)
      if (mode === 'Enigma Jet') {
        const tap = track(ctx.createDelay(0.04))
        tap.delayTime.value = 0.024
        ramp.connect(gain(-0.022)).connect(tap.delayTime)
        source.connect(tap).connect(window).connect(gain(0.68)).connect(result)
      } else {
        const synth = oscillator(mode === 'Mobius Saw' ? 'sawtooth' : 'triangle', 110)
        ramp.connect(gain(3600)).connect(synth.detune)
        synth.connect(window).connect(gain(0.083)).connect(result)
      }
    }
    update = ({ seconds }) => rates.forEach((l) => smooth(l.playbackRate, 1 / (seconds * 4)))
  } else if (mode === 'Crush') {
    const crush = track(ctx.createWaveShaper()),
      filter = tone('lowpass', 7000)
    source.connect(crush).connect(filter).connect(result)
    let old
    update = ({ signed, amount }) => {
      const steps = Math.round(2 ** (8 - 6 * amount))
      if (steps !== old) {
        crush.curve = Float32Array.from(
          { length: 4097 },
          (_, i) => Math.round((i / 2048 - 1) * steps) / steps,
        )
        old = steps
      }
      smooth(filter.frequency, Math.min(18000, 3500 * Math.pow(5, signed)))
    }
  } else if (mode === 'Spiral') {
    const tap = track(ctx.createDelay(9)),
      feedback = gain(0.3),
      room = track(ctx.createConvolver())
    room.buffer = buffer(ctx, 'spiral', 0.47, 2, (t, rng) =>
      t < 0.006 ? 0 : rng() * Math.pow(1 - t, 4),
    )
    source.connect(tap).connect(tone('lowpass', 5500)).connect(feedback).connect(tap)
    tap.connect(room).connect(result)
    tap.connect(gain(0.32)).connect(result)
    update = ({ seconds, depth }) => {
      smooth(tap.delayTime, seconds)
      smooth(feedback.gain, 0.12 + depth * 0.72)
    }
  } else if (mode === 'Reverb' || mode === 'Space') {
    const verb = track(ctx.createConvolver()),
      high = tone('lowpass', 5000)
    verb.buffer = buffer(ctx, 'room', 2.1, 2, (t, random) =>
      t < 0.006 ? 0 : random() * Math.pow(1 - t, 5.5),
    )
    source.connect(verb).connect(high).connect(result)
    update = ({ parameter, signed }) =>
      smooth(high.frequency, 1300 * Math.pow(11, mode === 'Space' ? (signed + 1) / 2 : parameter))
  } else if (mode === 'Matrix' || mode === 'Trans') {
    const gate = gain(0.5),
      amount = gain(0.5),
      clock = oscillator('square', 2)
    // A short low-pass on the control signal rounds the square wave edges.
    clock.connect(tone('lowpass', 125)).connect(amount).connect(gate.gain)
    source.connect(gate).connect(result)
    update = ({ seconds, parameter }) => {
      smooth(clock.frequency, 1 / seconds)
      if (mode === 'Trans') parameter = 0
      smooth(gate.gain, 0.5 + 0.35 * parameter)
      smooth(amount.gain, 0.5 - 0.35 * parameter)
    }
  } else if (mode === 'Scale Down' || mode === 'Pitch') {
    // Complementary Hann windows hide delay resets. A linear increase in
    // time offset resamples each grain at 2^(-semitones/12).
    const shifts = []
    for (const i of [0, 1]) {
      const delay = track(ctx.createDelay(0.25)),
        depth = gain(0),
        window = gain(0)
      if (mode === 'Pitch') delay.delayTime.value = 0.121
      const phase = (t) => (t + i * 0.5) % 1
      delay.delayTime.value = 0.004
      loop(buffer(ctx, 'ramp' + i, 0.12, 1, (t) => phase(t)))
        .connect(depth)
        .connect(delay.delayTime)
      loop(buffer(ctx, 'hann' + i, 0.12, 1, (t) => Math.sin(Math.PI * phase(t)) ** 2)).connect(
        window.gain,
      )
      source.connect(delay).connect(window).connect(result)
      shifts.push(depth)
    }
    update = ({ parameter, signed }) => {
      const steps = mode === 'Pitch' ? -signed * 12 : 1 + Math.round(11 * parameter),
        slope = 1 - Math.pow(2, -steps / 12)
      for (const v of shifts) smooth(v.gain, 0.12 * slope)
    }
  } else if (mode === 'Flanger') {
    const delay = track(ctx.createDelay(0.02)),
      feedback = gain(0.39),
      lfo = oscillator('sine', 0.2)
    delay.delayTime.value = 0.003
    lfo.connect(gain(0.0027)).connect(delay.delayTime)
    source.connect(delay).connect(feedback).connect(delay)
    delay.connect(result)
    update = ({ seconds, amount }) =>
      smooth(lfo.frequency, Math.min(2, (0.035 + 0.08 * amount) / seconds))
  } else if (mode === 'Phaser') {
    const clock = oscillator('sine', 0.5),
      sweep = gain(630)
    clock.connect(sweep)
    let tail = source
    for (const freq of [800, 910, 1050, 1210]) {
      const phase = tone('allpass', freq)
      sweep.connect(phase.frequency)
      tail = tail.connect(phase)
    }
    source.connect(gain(0.5)).connect(result)
    tail.connect(gain(0.5)).connect(result)
    update = ({ seconds, parameter }) => {
      smooth(clock.frequency, Math.min(4, 0.2 / seconds))
      smooth(sweep.gain, 250 + 510 * parameter)
    }
  } else if (mode === 'Back Spin' || mode === 'Vinyl Brake') {
    // A delay reading x(t) at wall time t needs delay t-x(t). One curve
    // reads a freshly captured phrase backwards. The other decelerates.
    const reverse = mode === 'Back Spin',
      now = ctx.currentTime
    const lead = reverse ? 0.12 + 0.2 * initial.parameter : 0
    const duration = reverse ? lead * 1.7 : 0.25 + initial.parameter * 1.1
    const glide = track(ctx.createDelay(2)),
      envelope = gain(1)
    const curve = Float32Array.from({ length: 513 }, (_, i) => {
      const t = i / 512
      return 0.004 + (reverse ? lead + duration * t - lead * (1 - t) ** 3 : (duration * t * t) / 2)
    })
    glide.delayTime.value = 0.004
    glide.delayTime.setValueCurveAtTime(curve, now + lead, duration)
    envelope.gain.setValueAtTime(1, now + lead)
    envelope.gain.linearRampToValueAtTime(0, now + lead + duration)
    source.connect(glide).connect(envelope).connect(result)
    update = () => {}
  } else if (mode === 'Riser') {
    const sweep = tone('bandpass', 180),
      now = ctx.currentTime
    const length = Math.max(0.36, Math.min(3, initial.seconds * 4))
    sweep.Q.value = 1.6 + initial.parameter * 3
    sweep.frequency.setValueAtTime(180, now)
    sweep.frequency.exponentialRampToValueAtTime(8700, now + length)
    source.connect(sweep).connect(gain(1.6)).connect(result)
    update = () => {}
  } else if (mode === 'Noise') {
    // Multiply by filtered noise so a stopped deck and a closed fader stay silent.
    const mod = gain(0),
      band = tone('bandpass', 2200)
    loop(buffer(ctx, 'noise', 1, 1, (_, random) => random()))
      .connect(band)
      .connect(gain(3))
      .connect(mod.gain)
    source.connect(mod).connect(result)
    update = ({ signed }) => smooth(band.frequency, 1800 * Math.pow(4, signed))
  } else {
    const delay = track(ctx.createDelay(10)),
      returnLevel = gain(0),
      dark = tone('lowpass', 6500)
    const feed = mode === 'Low Cut Echo' ? source.connect(tone('highpass', 580)) : source
    feed.connect(delay).connect(dark).connect(returnLevel).connect(delay)
    dark.connect(result)
    const slice = mode === 'Recycler' || mode === 'Filter Roll'
    if (mode === 'Echo Out' || mode === 'Recycler') {
      source.gain.setTargetAtTime(0, ctx.currentTime + 0.07, 0.09)
    }
    update = ({ seconds, parameter, amount, signed }) => {
      if (mode === 'Dub Echo') {
        smooth(dark.frequency, Math.min(18000, 3600 * Math.pow(5, signed)))
        parameter = 0.34 + 0.52 * amount
      }
      const span =
        mode === 'Filter Roll'
          ? seconds / Math.pow(2, 1 + Math.floor(amount * 2))
          : slice
            ? seconds / 2
            : seconds
      smooth(delay.delayTime, Math.min(9, Math.max(0.012, span)))
      const feedback =
        mode === 'Recycler'
          ? 0.75 + 0.22 * parameter
          : mode === 'Echo Out'
            ? 0.5 + 0.4 * parameter
            : mode === 'Filter Roll'
              ? 0.35 + 0.5 * amount
              : 0.12 + 0.7 * parameter
      smooth(returnLevel.gain, feedback)
    }
  }
  return {
    result,
    update,
    dispose() {
      input.disconnect(source)
      for (const src of sources) src.stop()
      for (const node of nodes) node.disconnect()
    },
  }
}
function stage(ctx, input, output) {
  const dry = ctx.createGain()
  input.connect(dry).connect(output)
  let current = null,
    mode = '',
    lastMix = 0
  const retiring = new Set()
  function dispose() {
    if (!current) return
    const fading = current
    fading.wet.gain.setTargetAtTime(0, ctx.currentTime, 0.007)
    retiring.add(fading)
    setTimeout(() => {
      if (retiring.delete(fading)) fading.dispose()
    }, 75)
    current = null
  }
  return {
    mix(next, mix, config) {
      if (!mix) next = ''
      if (next !== mode) {
        dispose()
        if (next) {
          current = processor(ctx, input, next, config)
          const wet = ctx.createGain()
          wet.gain.value = 0
          current.result.connect(wet).connect(output)
          current.wet = wet
        }
        mode = next
        lastMix = -1
      }
      current?.update(config)
      if (mix === lastMix) return
      lastMix = mix
      const dryAmount =
        mode === 'Flanger' || mode === 'Noise' || mode.startsWith('Mobius') || mode === 'Enigma Jet'
          ? 1 - 0.3 * mix
          : mode === 'Echo' || mode === 'Reverb' || mode === 'Filter Roll'
            ? 1 - 0.5 * mix
            : 1 - mix
      dry.gain.setTargetAtTime(dryAmount, ctx.currentTime, 0.007)
      current?.wet.gain.setTargetAtTime(mix, ctx.currentTime, 0.007)
    },
    destroy() {
      current?.dispose()
      for (const item of retiring) item.dispose()
      retiring.clear()
    },
  }
}
export function effectsBus(ctx, input, output) {
  if (typeof ctx.createDelay !== 'function') {
    input.connect(output)
    return null
  }
  const link = ctx.createGain()
  const color = stage(ctx, input, link),
    main = stage(ctx, link, output)
  return {
    apply(state, ch, bpm, signed, playing) {
      const seconds = (60 * state.beats) / Math.max(15, bpm)
      const amount = Math.abs(signed)
      const params = { seconds, signed, amount, parameter: state.parameter, depth: state.depth }
      color.mix(state.color, !playing || state.color === 'Filter' ? 0 : amount * 0.82, params)
      main.mix(state.name, playing && state.active[ch] ? state.depth : 0, {
        ...params,
        amount: state.parameter,
      })
    },
    destroy() {
      color.destroy()
      main.destroy()
    },
  }
}
