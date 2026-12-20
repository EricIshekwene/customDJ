// Headphone signals never enter the program bus. The destination receives
// only the main stereo mix until an explicit action changes the output.
export const OUTPUTS = {
  main: 'Master stereo',
  phones: 'Headphones',
  split: 'Split cue',
  four: 'Four channels',
}
const clip = (v) => Math.max(0, Math.min(1, v))
const equal = (v) => Math.cos((clip(v) * Math.PI) / 2)
const db = (v) => (v > 0 ? 20 * Math.log10(v) : -Infinity)
export const trimDb = (value) => (value <= 0 ? -Infinity : (clip(value) - 0.5) * (value < 0.5 ? 48 : 24))
export const trimGain = (value) => 10 ** (trimDb(value) / 20)
const channel = (id) => /^mixer\.cue_ch([1-4])$/.exec(id)?.[1] - 1

function meter(ctx, input, index = 0) {
  const node = ctx.createAnalyser()
  node.fftSize = 1024
  input.connect(node, index)
  const samples = new Float32Array(node.fftSize)
  return () => {
    node.getFloatTimeDomainData(samples)
    let power = 0,
      peak = 0
    for (const x of samples) {
      power += x * x
      peak = Math.max(peak, Math.abs(x))
    }
    const rms = db(Math.sqrt(power / samples.length))
    return { rms, peak: db(peak), level: clip((rms + 54) / 54) }
  }
}
function stereoMeter(ctx, input) {
  const splitter = ctx.createChannelSplitter(2)
  input.connect(splitter)
  return [0, 1].map((i) => meter(ctx, splitter, i))
}
function silence() {
  return { rms: -Infinity, peak: -Infinity, level: 0 }
}

export class MonitorRack {
  constructor(sides) {
    this.sides = sides
    this.selected = sides.map(() => false)
    this.blend = false
    this.master = false
    this.mode = 'main'
    this.lastMode = 'main'
    this.limit = 2
  }
  layout(parts) {
    // Preserve the chosen audition mode across unrelated layout edits.
    const key = parts
      .map((p) => p.role)
      .filter((r) => /^mixer\.cue_(ch[1-4]|crossfader)$/.test(r))
      .sort()
      .join('|')
    if (key === this.layoutKey) return
    this.layoutKey = key
    const manual = parts.some((p) => /^mixer\.cue_ch[1-4]$/.test(p.role))
    this.blend = !manual && parts.some((p) => p.role === 'mixer.cue_crossfader')
  }
  state(values, banks) {
    const v = (k) => values['mixer.' + k]
    const cross = v('cue_crossfader')
    const sends = this.sides.map((s, i) =>
      !this.blend
        ? Number(this.selected[i])
        : s === banks.L
          ? equal(cross)
          : s === banks.R
            ? equal(1 - cross)
            : 0,
    )
    return {
      mode: this.mode,
      canFour: this.limit >= 4,
      blend: this.blend,
      selected: [...this.selected],
      sends,
      master: this.master,
      split: this.mode === 'split',
      cross,
      level: v('cue_level'),
      mix: v('cue_mix'),
      left: banks.L,
      right: banks.R,
    }
  }
  press(id) {
    const n = channel(id)
    if (n >= 0 && n < this.selected.length) {
      this.blend = false
      this.selected[n] = !this.selected[n]
    } else if (id === 'mixer.master_cue') this.master = !this.master
    else if (id === 'mixer.split_cue') return this.route(this.mode === 'split' ? this.lastMode : 'split')
    else return false
    return true
  }
  lit(id) {
    if (id === 'mixer.split_cue') return this.mode === 'split'
    if (id === 'mixer.master_cue') return this.master
    return !this.blend && !!this.selected[channel(id)]
  }
  route(mode) {
    if (!Object.hasOwn(OUTPUTS, mode) || (mode === 'four' && this.limit < 4)) return false
    if (this.mode === mode) return true
    if (this.router && !this.router.route(mode)) return false
    if (this.mode !== 'split') this.lastMode = this.mode
    this.mode = mode
    return true
  }
  connect(ctx, buses, mix, master) {
    if (!ctx.createChannelMerger || !ctx.createChannelSplitter) {
      master.connect(ctx.destination)
      return
    }
    const target = ctx.destination
    const native = target.channelCount
    this.limit = Math.max(2, target.maxChannelCount || native || 2)
    const gain = (n = 0) => {
      const g = ctx.createGain()
      g.gain.value = n
      return g
    }
    const input = gain(1)
    const sends = this.sides.map((s) => {
      const send = gain()
      buses[s].pre.connect(send).connect(input)
      return send
    })
    // Master Cue adds the pre-master program mix to the monitored selection.
    // A separate mix control blends that selection with the same program mix.
    const masterCue = gain(),
      cueAmount = gain(),
      mixAmount = gain(),
      level = gain()
    mix.connect(masterCue).connect(input)
    input.connect(cueAmount).connect(level)
    mix.connect(mixAmount).connect(level)
    const phones = ctx.createDynamicsCompressor()
    phones.threshold.value = -7
    phones.ratio.value = 12
    phones.knee.value = 2
    phones.attack.value = 0.003
    phones.release.value = 0.14
    level.connect(phones)
    const meters = {
      channels: this.sides.map((s) => meter(ctx, buses[s].pre)),
      phones: stereoMeter(ctx, phones),
      main: stereoMeter(ctx, master),
    }
    const destinations = {}
    function output(name, source) {
      const route = gain()
      source.connect(route).connect(target)
      destinations[name] = route
    }
    output('main', master)
    output('phones', phones)
    const split = ctx.createChannelMerger(2)
    ;[phones, master].forEach((src, i) => {
      const mono = gain(1)
      mono.channelCount = 1
      mono.channelCountMode = 'explicit'
      src.connect(mono)
      mono.connect(split, 0, i)
    })
    output('split', split)
    let expanded = false
    function switchMode(mode) {
      const four = mode === 'four'
      if (four && !destinations.four) {
        const multichannel = ctx.createChannelMerger(4)
        ;[master, phones].forEach((source, i) => {
          const pair = ctx.createChannelSplitter(2)
          source.connect(pair)
          pair.connect(multichannel, 0, i * 2)
          pair.connect(multichannel, 1, i * 2 + 1)
        })
        output('four', multichannel)
      }
      // Set all output gates to zero before changing the channel topology.
      // A failed request restores the old path and never folds cue into master.
      const previous = Object.keys(destinations).find((k) => destinations[k].gain.value > 0)
      for (const node of Object.values(destinations)) node.gain.value = 0
      try {
        if (four && !expanded) {
          if (target.channelCount !== 4) target.channelCount = 4
          if (target.channelCount !== 4) throw Error('The output only supports stereo.')
          expanded = true
        } else if (!four && expanded) {
          if (target.channelCount !== native) target.channelCount = native
          expanded = false
        }
      } catch {
        if (previous) destinations[previous].gain.value = 1
        return false
      }
      destinations[mode].gain.value = 1
      return true
    }
    this.router = { route: switchMode, meters, sends, masterCue, cueAmount, mixAmount, level }
    if (!switchMode(this.mode)) {
      this.mode = 'main'
      switchMode('main')
    }
  }
  mix(values, banks, adjust) {
    const graph = this.router
    if (!graph) return
    const state = this.state(values, banks)
    graph.sends.forEach((send, i) => adjust(send.gain, state.sends[i]))
    adjust(graph.masterCue.gain, state.master ? 1 : 0)
    const amount = state.split ? 0 : state.mix
    adjust(graph.cueAmount.gain, equal(amount))
    adjust(graph.mixAmount.gain, equal(1 - amount))
    adjust(graph.level.gain, state.level * 0.75)
  }
  meters() {
    const m = this.router?.meters
    const read = (fn) => fn()
    return {
      channels: m?.channels.map(read) ?? this.sides.map(silence),
      phones: m?.phones.map(read) ?? [silence(), silence()],
      main: m?.main.map(read) ?? [silence(), silence()],
    }
  }
}
