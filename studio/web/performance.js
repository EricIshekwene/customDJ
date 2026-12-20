// Each deck uses decoded track seconds as its source coordinate. Beat-grid
// estimates are measured on the imported samples. Synthesized demos start at 0.
const mod = (n, m) => ((n % m) + m) % m
const bounded = (t, seconds) => Math.max(0, Math.min(t.duration - 0.001, seconds))
export const position = (t, seconds) => (t.demo ? mod(seconds, t.duration) : bounded(t, seconds))
export const beatSeconds = (t) => 60 / t.bpm
export const loopUntil = (t) =>
  Math.min(t.duration, t.loopStart + (t.loopLength ?? t.beats * beatSeconds(t)))
export function gridOrigin(onsets, hz, bpm) {
  const period = 60 / bpm
  let re = 0,
    im = 0,
    sum = 0
  for (let j = 0; j < onsets.length; j++) {
    const phase = (2 * Math.PI * j) / hz / period
    re += Math.cos(phase) * onsets[j]
    im += Math.sin(phase) * onsets[j]
    sum += onsets[j]
  }
  if (!sum || Math.hypot(re, im) < 0.08 * sum) return 0
  return mod((Math.atan2(im, re) * period) / (2 * Math.PI), period)
}
export function snapped(t, seconds = t.time) {
  if (!t.quantize) return bounded(t, seconds)
  const beat = beatSeconds(t),
    origin = t.grid || 0
  return bounded(t, origin + Math.round((seconds - origin) / beat) * beat)
}
export function page(t, who) {
  if (t.padMode === 'jump') t.jumpPage = Math.max(-2, Math.min(3, t.jumpPage + who))
  else {
    t.cuePage = who > 0 ? 1 : 0
    t.cues = t.cueBanks[t.cuePage]
    t.hot = 0
    t.cueVersion++
  }
}
export function jumpOffset(t, n) {
  return (n % 2 ? -1 : 1) * 2 ** (Math.floor((n - 1) / 2) + t.jumpPage)
}
export function padLabels(t) {
  return Array.from({ length: 8 }, (_, i) => {
    if (t.padMode !== 'jump') return String.fromCharCode(65 + t.cuePage * 8 + i)
    const beats = jumpOffset(t, i + 1)
    return (beats > 0 ? '+' : '−') + Math.abs(beats)
  })
}
export function beginSlip(t, kind, now) {
  if (!t.slip || !t.playing || t.shadow) return false
  t.shadow = { time: t.time, stamp: now, kind }
  return true
}
export function slipClock(t, now) {
  const s = t.shadow
  if (!s) return
  const elapsed = Math.max(0, now - s.stamp)
  const advance = t.nudge && now > t.nudgeEnd ? Math.max(0, t.nudgeEnd - s.stamp) : elapsed
  const next = s.time + advance * t.rate + (elapsed - advance) * t.nominal
  s.time = t.demo ? mod(next, t.duration) : Math.min(t.duration, next)
  s.stamp = now
}
export function resumeSlip(t, kind, now) {
  if (!t.shadow || (kind && t.shadow.kind !== kind)) return false
  slipClock(t, now)
  t.time = t.shadow.time
  t.shadow = null
  t.hot = 0
  t.loop = false
  if (t.time >= t.duration) t.playing = false
  return true
}
// Reverse a bounded window of up to eight beats into a dedicated source.
// The original source keeps running behind a scheduled gain crossfade. Both
// ramps and automatic restoration run even when the render loop is suspended.
export function reverseOn(t, ctx, output, beats = 8) {
  if (!ctx || !t.playing || !t.src || t.held || t.reverse) return false
  const count = Math.min(
    Math.floor(t.sr * beatSeconds(t) * beats),
    t.demo ? Infinity : Math.floor(t.time * t.sr),
  )
  if (count < 32) return false
  const raw = ctx.createBuffer(t.channels.length, count, t.sr)
  const start = Math.floor(t.time * t.sr)
  t.channels.forEach((src, ch) => {
    const dst = raw.getChannelData(ch)
    let index = start
    for (let i = 0; i < count; i++) {
      if (--index < 0) index = src.length - 1
      dst[i] = src[index]
    }
  })
  const src = ctx.createBufferSource(),
    gate = ctx.createGain()
  const now = ctx.currentTime,
    end = now + count / t.sr / t.rate
  const fade = Math.min(0.004, (end - now) / 3)
  src.buffer = raw
  src.playbackRate.setValueAtTime(t.rate, now)
  src.connect(gate).connect(output)
  for (const [param, from] of [
    [t.gain.gain, 1],
    [gate.gain, 0],
  ]) {
    param.cancelScheduledValues(now)
    param.setValueAtTime(from, now)
    param.linearRampToValueAtTime(1 - from, now + fade)
    param.setValueAtTime(1 - from, end - fade)
    param.linearRampToValueAtTime(from, end)
  }
  src.start(now)
  t.reverse = { src, gate, now, end, time: t.time, rate: t.rate }
  return true
}
export function reverseOff(t, now) {
  const r = t.reverse
  if (!r) return
  if (now < r.end) {
    for (const [p, v] of [
      [t.gain.gain, 1],
      [r.gate.gain, 0],
    ]) {
      p.cancelScheduledValues(now)
      p.setTargetAtTime(v, now, 0.0015)
    }
    r.src.stop(now + 0.012)
  }
  t.reverse = null
}
export function reverseTime(t, now) {
  const r = t.reverse
  return r ? position(t, r.time - (now - r.now) * r.rate) : t.time
}
