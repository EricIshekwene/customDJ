// Small readouts share their painter and initial engine state with the GLB.
// Sizes describe the visible window in mm, not the housing. The FLX10 field
// list follows DRI1822D p54. PLX-CRSS12 follows DRI1842B p19.
const screens = [
  ['djm-450', 'fx.screen', 37.6, 14.45, 'fx'],
  ['ddj-flx10', 'fx.display', 29.94, 11.15, 'fx'],
  ['ddj-rev7', 'mixer.fx_display', 33.5, 11.5, 'fx'],
  ['rane-seventy', 'display', 36.5, 18.3, 'fx'],
  ['plx-crss12', 'display.oled', 38.9 - 1.2, 19.6 - 1.2, 'turntable'],
  ['reloop-rp-8000-mk2', 'pitch.lcd', 42.5, 17, 'pitch'],
].map(([device, id, width, depth, kind]) => ({ device, id, width, depth, kind }))

export function instrument(src, role) {
  return screens.find(
    (s) =>
      s.device === src.device &&
      s.id === src.id &&
      (role === undefined ||
        (s.kind === 'fx' ? role === 'mixer.screen' : /^deck_\w+\.screen$/.test(role))),
  )
}

function pitchDigits(c, pitch, ink) {
  // Four independent 7-segment cells on a 10.16 mm pitch. The left
  // cell is the sign below ten percent, or the tens position above.
  c.scale(1 / 42.5, 1 / 17)
  const negative = pitch < -0.00005
  const n = Math.abs(pitch * 100)
  const precision = n >= 99.95 ? 0 : n >= 9.995 ? 1 : 2
  const digits = (negative ? '–' : '') + n.toFixed(precision).replace('.', '')
  const patterns = [
    'abcdef',
    'bc',
    'abdeg',
    'abcdg',
    'bcfg',
    'acdfg',
    'acdefg',
    'abc',
    'abcdefg',
    'abcdfg',
  ]
  const glyphs = digits.slice(-4).padStart(4)
  c.fillStyle = ink
  for (let i = 0; i < 4; i++) {
    const cx = 21.25 + (i - 1.5) * 10.16
    const mask = glyphs[i] === '–' ? 'g' : patterns[glyphs[i]] || ''
    for (const name of mask) {
      if ('adg'.includes(name))
        c.fillRect(cx - 2.9, 8.5 + (name === 'a' ? -4.45 : name === 'd' ? 4.45 : 0) - 0.5, 5.8, 1)
      else
        c.fillRect(
          cx + ('bc'.includes(name) ? 2.83 : -3.83),
          8.5 + ('bf'.includes(name) ? -4.05 : 0.42),
          1,
          3.63,
        )
    }
  }
  if (precision) c.fillRect(21.25 + (2 - precision) * 10.16 - 0.64, 12.3, 1.31, 1.31)
}

export function drawInstrument(canvas, screen, engine, side = 'L') {
  const c = canvas.getContext('2d')
  const width = 600,
    height = (width * screen.depth) / screen.width
  c.save()
  c.fillStyle = '#06070a'
  c.fillRect(0, 0, canvas.width, canvas.height)
  const ink = '#f1f5ff'
  if (screen.kind === 'pitch') {
    c.scale(canvas.width, canvas.height)
    pitchDigits(c, engine.state(side).pitch, ink)
    c.restore()
    return
  }
  c.scale(canvas.width / width, canvas.height / height)
  c.textBaseline = 'middle'
  function label(message, x, y, size, max, align = 'left', color = ink) {
    c.font = 'bold ' + Math.round(size) + 'px Arial, sans-serif'
    c.textAlign = align
    c.fillStyle = color
    c.fillText(message, x, height * y, max)
  }
  if (screen.kind === 'turntable') {
    const t = engine.state(side)
    label('DECK ' + (engine.sides.indexOf(side) + 1), 21, 0.17, 53, 285)
    label('±' + Math.round(100 * t.range) + '%', 575, 0.17, 51, 230, 'right')
    label(t.bpm.toFixed(1), 25, 0.65, 103, 339)
    label('BPM', 25, 0.9, 32, 180)
    label(engine.tracks[side].key || '—', 567, 0.65, 97, 176, 'right')
    label('KEY', 567, 0.9, 32, 178, 'right')
    c.fillRect(21, height * 0.33, 552, 4)
  } else {
    const fx = engine.fxState()
    const active = fx.active.some(Boolean)
    // BPM normally follows the selected deck. Master uses the first
    // running deck and falls back to the currently selected left deck.
    const running = engine.sides.find((s, i) => fx.assigned[i] && engine.tracks[s].playing)
    const dest = typeof fx.destination === 'number' ? engine.sides[fx.destination - 1] : null
    const source = dest || running || engine.banks?.L || side
    const tempo = engine.state(source).bpm
    const target = dest ? 'CH ' + fx.destination : String(fx.destination).toUpperCase()
    const tall = screen.device === 'rane-seventy'
    const mode = tall ? 'SW FX' : target
    label(fx.name.toUpperCase(), 19, tall ? 0.2 : 0.22, 70, 369)
    label(mode, 581, tall ? 0.2 : 0.22, 42, 178, 'right')
    c.fillStyle = '#515860'
    c.fillRect(18, height * (tall ? 0.38 : 0.46), 564, 5)
    c.fillStyle = ink
    c.fillRect(18, height * (tall ? 0.38 : 0.46), 564 * fx.depth, 5)
    const row = tall ? 0.598 : 0.75
    label(fx.beat, 16, row, 63, 135)
    label('BEAT', 159, row + 0.025, 34, 99)
    label(tempo.toFixed(1), 479, row, 61, 198, 'right')
    label('BPM', 582, row + 0.025, 34, 91, 'right')
    if (tall) {
      label(target, 20, 0.88, 39, 164)
      label('DEPTH ' + Math.round(fx.depth * 100) + '%', 329, 0.88, 38, 206, 'center')
      label(active ? 'ON' : 'OFF', 580, 0.88, 42, 113, 'right')
    } else if (active) {
      c.fillRect(391, 17, 9, Math.max(16, height * 0.29))
    }
  }
  c.restore()
}
