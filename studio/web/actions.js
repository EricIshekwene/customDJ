import {
  beginSlip,
  resumeSlip,
  beatSeconds,
  loopUntil,
  snapped,
  jumpOffset,
  page,
  position,
  reverseOn,
} from './performance.js'
import { storeCues } from './cues.js'

export function remember(engine, side, remove = false) {
  const t = engine.tracks[side]
  if (!t) return false
  engine._clock(t)
  const time = t.loop ? t.loopStart : snapped(t)
  const span = t.loop ? loopUntil(t) - time : null
  const i = t.memories.findIndex((m) => Math.abs(m.time - time) < 0.01)
  if (remove) {
    const index = i >= 0 ? i : t.memoryIndex
    if (index == null || index < 0 || index >= t.memories.length) return false
    t.memories.splice(index, 1)
    t.memoryIndex = null
  } else {
    if (i < 0 && t.memories.length >= 10) return false
    const mark = { time, span }
    if (i < 0) t.memories.push(mark)
    else t.memories[i] = mark
    t.memories.sort((a, b) => a.time - b.time)
    t.memoryIndex = t.memories.indexOf(mark)
  }
  storeCues(t, Object.values(engine.tracks))
  return true
}
function recall(engine, side, t, forward) {
  // Existing cue markers provide a useful fallback for tracks with no
  // separate cue/loop memories. Never seek to a blank pad.
  const known = t.memories.length
    ? t.memories
    : t.cueBanks
        .flat()
        .map((time, i) => ({ time, span: t.hotLoops[i] }))
        .filter((m) => m.time !== null)
        .sort((a, b) => a.time - b.time)
  if (!known.length) return
  const index = forward
    ? known.findIndex((m) => m.time > t.time + 0.01)
    : known.findLastIndex((m) => m.time < t.time - 0.01)
  const selected = index === -1 ? (forward ? 0 : known.length - 1) : index
  const m = known[selected]
  t.memoryIndex = t.memories.length ? selected : null
  engine.seek(side, m.time)
  if (m.span) startLoop(engine, side, t, m.time, m.span)
}
export function startLoop(engine, side, t, start, length = null) {
  beginSlip(t, 'loop', engine.ctx?.currentTime ?? 0)
  t.loop = true
  t.loopStart = Math.min(t.duration - 0.01, Math.max(0, start))
  t.loopLength = length === null ? null : Math.max(0.01, Math.min(length, t.duration - t.loopStart))
  if (t.loopLength) t.beats = t.loopLength / beatSeconds(t)
  t.inPoint = null
  t.time = t.loopStart
  engine._restart(side)
}
function resize(engine, side, t, factor) {
  if (t.loopLength) {
    t.loopLength = Math.min(t.duration - t.loopStart, Math.max(0.01, t.loopLength * factor))
    t.beats = t.loopLength / beatSeconds(t)
  } else t.beats = Math.max(1 / 16, Math.min(32, t.beats * factor))
  if (t.loop) engine._restart(side)
}
export function stopLoop(engine, side, t) {
  t.loop = false
  t.loopLength = null
  t.inPoint = null
  t.beats = t.autoBeats
  resumeSlip(t, 'loop', engine.ctx?.currentTime ?? 0)
  engine._restart(side)
}
export function triggerPad(engine, side, t, n) {
  if (t.padMode === 'jump') {
    engine.seek(side, position(t, t.time + jumpOffset(t, n) * beatSeconds(t)))
    return
  }
  engine.pad(side, n)
}
export function deckAction(engine, side, t, k) {
  switch (k) {
    case 'loop_on':
      if (t.loop) stopLoop(engine, side, t)
      else {
        if (t.flx) t.beats = 4
        t.autoBeats = t.beats
        startLoop(engine, side, t, snapped(t))
      }
      break
    case 'loop_half':
    case 'loop_double':
      resize(engine, side, t, k === 'loop_half' ? 0.5 : 2)
      if (!t.loopLength) t.autoBeats = t.beats
      break
    case 'beat_loop_4':
    case 'beat_loop_8':
      if (t.loop) resize(engine, side, t, k === 'beat_loop_4' ? 0.5 : 2)
      else {
        t.beats = t.autoBeats = k === 'beat_loop_4' ? 4 : 8
        startLoop(engine, side, t, snapped(t))
      }
      break
    case 'loop_in':
      if (t.loop) resize(engine, side, t, 0.5)
      else t.inPoint = snapped(t)
      break
    case 'loop_out': {
      if (t.loop) resize(engine, side, t, 2)
      else {
        const start = t.inPoint ?? t.cue,
          end = snapped(t)
        if (end > start + 0.009) startLoop(engine, side, t, start, end - start)
      }
      break
    }
    case 'quantize':
      t.quantize = !t.quantize
      break
    case 'slip': {
      t.slip = !t.slip
      if (!t.slip && resumeSlip(t, null, engine.ctx?.currentTime ?? 0)) engine._restart(side)
      break
    }
    case 'slip_reverse':
      reverseOn(t, engine.ctx, engine.buses[side]?.input, 1)
      break
    case 'tempo_reset':
      t.tempoLock = !t.tempoLock
      t.nominal =
        t.wheel.recordRatio * (t.tempoLock ? 1 : 1 + (2 * engine.value(t.pitchId) - 1) * t.range)
      engine._bend(t)
      engine._mix()
      break
    case 'call_back':
    case 'call_fwd':
      recall(engine, side, t, k === 'call_fwd')
      break
    case 'memory':
      remember(engine, side)
      break
    case 'delete_memory':
      remember(engine, side, true)
      break
    case 'hot_cue':
      t.padMode = 'hot'
      break
    case 'beat_jump_mode':
      t.padMode = 'jump'
      break
    case 'page_back':
    case 'page_fwd':
      page(t, k === 'page_fwd' ? 1 : -1)
      break
    default:
      return false
  }
  return true
}
export function deckLit(t, k) {
  switch (k) {
    case 'loop_in':
      return t.inPoint !== null || t.loop
    case 'loop_out':
      return t.loop
    case 'slip':
      return t.slip
    case 'slip_reverse':
      return !!t.reverse
    case 'tempo_reset':
      return t.tempoLock
    case 'quantize':
      return t.quantize
    case 'hot_cue':
      return t.padMode === 'hot'
    case 'beat_jump_mode':
      return t.padMode === 'jump'
    case 'page_back':
      return t.padMode === 'jump' ? t.jumpPage < 0 : t.cuePage === 0
    case 'page_fwd':
      return t.padMode === 'jump' ? t.jumpPage > 0 : t.cuePage === 1
    default:
      return false
  }
}
