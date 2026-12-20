// Stable local cue profiles. Derive an identity from decoded audio samples so
// renaming a source file keeps its cues. Neither audio nor filenames are saved.
function cueKey(track) {
  const channels = track.channels
  const n = channels[0].length
  let a = 2166136261,
    b = 5381
  for (const data of channels)
    for (let i = 0; i < 2048; i++) {
      const value = Math.round(data[Math.floor(((i + 0.5) * n) / 2048)] * 32768)
      a = Math.imul(a ^ value, 16777619)
      b = Math.imul(b, 33) ^ value
    }
  return ['customdj.cues.v1', track.sr, n, channels.length, a >>> 0, b >>> 0].join('.')
}
export function restoreCues(track) {
  track.cueId = cueKey(track)
  track.cues = Array.from({ length: 8 }, (_, n) => (track.demo ? (n * track.duration) / 8 : null))
  track.cuePage = 0
  track.cueBanks = [track.cues, Array(8).fill(null)]
  track.hotLoops = Array(16).fill(null)
  track.memories = []
  track.cueVersion = 0
  track.cuesSaved = null
  const valid = (t) => Number.isFinite(t) && t >= 0 && t < track.duration
  try {
    const saved = JSON.parse(globalThis.localStorage?.getItem(track.cueId) || 'null')
    if (
      valid(saved?.cue) &&
      Array.isArray(saved?.cues) &&
      saved.cues.length === 8 &&
      saved.cues.every((t) => t === null || valid(t))
    ) {
      track.cue = saved.cue
      track.cueBanks[0] = track.cues = saved.cues
      if (
        Array.isArray(saved.extraCues) &&
        saved.extraCues.length === 8 &&
        saved.extraCues.every((t) => t === null || valid(t))
      )
        track.cueBanks[1] = saved.extraCues
      const span = (n) => n === null || (Number.isFinite(n) && n >= 0.01 && n <= track.duration)
      if (Array.isArray(saved.hotLoops) && saved.hotLoops.length === 16 && saved.hotLoops.every(span))
        track.hotLoops = saved.hotLoops
      if (Array.isArray(saved.memories))
        track.memories = saved.memories
          .filter((m) => valid(m?.time) && span(m.span) && m.time + m.span <= track.duration + 0.0001)
          .slice(0, 10)
          .sort((a, b) => a.time - b.time)

      track.cuesSaved = true
    }
  } catch {}
  return track
}
export function storeCues(track, others) {
  let persisted = false
  try {
    const storage = globalThis.localStorage
    if (storage) {
      storage.setItem(
        track.cueId,
        JSON.stringify({
          cue: track.cue,
          cues: track.cueBanks[0],
          extraCues: track.cueBanks[1],
          hotLoops: track.hotLoops,
          memories: track.memories,
        }),
      )
      persisted = true
    }
  } catch {}
  for (const other of others) {
    if (other.cueId !== track.cueId) continue
    other.cueBanks = track.cueBanks.map((bank) => bank.slice())
    other.cues = other.cueBanks[other.cuePage]
    other.hotLoops = track.hotLoops.slice()
    other.memories = track.memories.map((m) => ({ ...m }))
    other.cue = track.cue
    other.cuesSaved = persisted
    other.cueVersion++
    if (other.hot && other.cues[other.hot - 1] === null) other.hot = 0
  }
  return persisted
}
