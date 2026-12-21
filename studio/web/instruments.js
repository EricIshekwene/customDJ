import { primeDisplay } from './prime4.js'
import { motorDisplay, primeJog } from './sc6m.js'
// Small readouts share their painter and initial engine state with the GLB.
// Sizes describe the visible window in mm, not the housing. The FLX10 field
// list follows DRI1822D p54. PLX-CRSS12 follows DRI1842B p19.
import { drawMixMeter } from './mix-meter.js'
import { playerXDisplay } from './player-x.js'
import { drawNDX } from './ndx.js'
import { sampleGrid } from './sampler.js'
import { compactDisplay } from './compact-player.js'
const screens = [
  ['denon-dj-prime-4', 'screen.touchscreen', 216, 139, 'prime-main'],
  ...['deck_left','deck_right'].map(k=>['denon-dj-prime-4',k+'.jog',56,56,'capacitive-jog']),
  ...['mic_fx1.fx1_display','media_fx2.fx2_display'].map(k=>['denon-dj-prime-4',k,171,6.8,'fx']),
  ['sc5000-prime', 'screen_panel.touchscreen', 152, 91, 'motor-player'],
  ['sc5000-prime', 'deck.jog', 56, 56, 'capacitive-jog'],
  ['denon-dj-lc6000-prime','deck.jog',56,56,'capacitive-jog'],
  ['sc6000m-prime', 'screen_panel.touchscreen', 217.67, 144.2, 'motor-player'],
  ['djs-1000', 'hood.display', 153.4, 84.781, 'sampler'],
  ['xdj-1000mk2', 'hood.display', 152.62, 83.928, 'compact'],
  ['xdj-700','hood.display',150.12,80.57,'compact'],
  ['numark-ndx500','deck.display',103,25.3,'ndx'],
  ['allen-heath-xone-px5', 'mixer.fx_screen', 19.81, 19.94, 'fx'],
  ['cdj-3000x', 'hood.display', 217.2, 135.58, 'player'],
  ['alphatheta-euphonia', 'mixer.fx_meter', 99, 56.6, 'fx'],
  ['djm-v10', 'mixer.fx_screen', 69, 51.4, 'fx'],
  ['djm-v10-lf', 'mixer.fx_screen', 69, 51.4, 'fx'],
  ['djm-750mk2', 'fx.screen', 37.26, 12.51, 'fx'],
  ['djm-450', 'fx.screen', 37.6, 14.45, 'fx'],
  ['djm-a7', 'mixer.fx_display', 44.838, 20.145, 'fx'],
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
        (s.kind === 'capacitive-jog' ? /\.jog$/.test(role) : s.kind === 'fx' ? role === 'mixer.screen' : /^deck_\w+\.screen$/.test(role))),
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
  if (screen.kind==='prime-main') return primeDisplay(canvas,engine)
  if (screen.device==='denon-dj-prime-4' && screen.kind==='fx') {
    const c=canvas.getContext('2d')
    c.fillStyle='#060709'
    c.fillRect(0,0,canvas.width,canvas.height)
    c.textAlign='center'
    c.font='500 '+canvas.height*.65+'px sans-serif'
    c.fillStyle='#e5f1fa'
    const s=screen.id.startsWith('mic')?'L':'R'
    const fx=engine.fxState()
    const labels=[fx.name.toUpperCase(),fx.beat+' BEAT',engine.state(s).bpm.toFixed(1),Math.round(fx.depth*100)+'%']
    labels.forEach((label,i)=>c.fillText(label,(11.75+i*49.17)*canvas.width/171,canvas.height*.74,canvas.width*.127))
    return
  }
  if (screen.kind === 'sampler') return sampleGrid(canvas,engine,side)
  if (screen.kind === 'ndx') return drawNDX(canvas,engine,side)
  if (screen.kind === 'compact') return compactDisplay(canvas,engine,side)
  if (screen.kind === 'capacitive-jog') {
    primeJog(canvas,engine,side)
    if (screen.device === 'denon-dj-lc6000-prime') {
      // The outer cursor follows the rotor. The inner arc follows the needle drop strip.
      const t = engine.state(side)
      if (t.duration > 0 && t.time > 0) {
        const c = canvas.getContext('2d')
        c.save()
        c.scale(canvas.width/360,canvas.height/360)
        c.strokeStyle = '#68b8ff'
        c.lineWidth = 5
        c.beginPath()
        c.arc(180,180,129,-Math.PI/2,2*Math.PI*t.time/t.duration-Math.PI/2)
        c.stroke()
        c.restore()
      }
    }
    return
  }
  if (screen.kind === 'motor-player') return motorDisplay(canvas,engine,side)
  if (screen.kind === 'player') return playerXDisplay(canvas,engine,side)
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
    if (screen.device === 'allen-heath-xone-px5') {
      const amber = '#ff9b48'
      c.fillStyle = amber
      c.fillRect(8, 12, 584, 118)
      label(fx.name.toUpperCase(), 300, 0.122, 82, 560, 'center', '#14100e')
      label('AUTO', 24, 0.315, 68, 275, 'left', amber)
      label(active ? 'ON' : 'OFF', 571, 0.315, 66, 200, 'right', amber)
      label(tempo.toFixed(1), 22, 0.55, 122, 367, 'left', amber)
      label('BPM', 569, 0.535, 70, 148, 'right', amber)
      label(fx.beat, 28, 0.835, 115, 262)
      label('BEAT', 567, 0.814, 83, 225, 'right')
      c.restore()
      return
    }
    if (screen.device === 'alphatheta-euphonia') {
      drawMixMeter(c, engine, height, label, fx, tempo)
      c.restore()
      return
    }
    if (screen.device === 'djm-v10' || screen.device === 'djm-v10-lf') {
      // A live readout of the builder's effect, timing and depth. The cursor
      // and the value track the same continuous control as the physical knob.
      const accent = active ? '#ff7777' : '#c2cfdd'
      c.fillStyle = '#252830'
      c.fillRect(14, 13, 572, 56)
      label(target, 28, 0.096, 28, 230)
      label('BEAT FX', 300, 0.096, 29, 151, 'center')
      label(active ? 'ON' : 'OFF', 564, 0.096, 31, 124, 'right', accent)
      label(fx.name.toUpperCase(), 19, 0.25, 60, 346)
      label(tempo.toFixed(1), 580, 0.25, 59, 187, 'right')
      label('BPM', 578, 0.372, 30, 96, 'right')
      label(fx.beat + ' BEAT', 22, 0.372, 36, 321)
      c.fillStyle = '#666c79'
      c.fillRect(17, height * 0.447, 566, 3)
      label('MIN', 23, 0.52, 24, 84)
      label('MAX', 577, 0.52, 24, 84, 'right')
      label('DEPTH  ' + Math.round(fx.depth * 100) + '%', 300, 0.52, 29, 294, 'center')
      const span = height * 0.34
      for (let i = 0; i <= 4; i++) {
        c.fillStyle = '#5c6371'
        c.fillRect(36 + i * 132, height * 0.59, 2, span)
      }
      c.beginPath()
      c.moveTo(37, height * 0.93)
      c.lineTo(565, height * 0.59)
      c.lineTo(565, height * 0.93)
      c.closePath()
      c.strokeStyle = ink
      c.lineWidth = 3
      c.stroke()
      c.fillStyle = accent
      c.fillRect(34 + 528 * fx.depth, height * 0.58, 6, span + 10)
      c.restore()
      return
    }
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
