// Regenerate print layers from measured legends in millimetres.
const fs = require('fs'),
  { createCanvas, GlobalFonts } = require('@napi-rs/canvas')
const out = process.env.BUILD || 'dist'
const data = JSON.parse(fs.readFileSync(out + '/layout.json'))
GlobalFonts.registerFromPath('assets/BarlowCondensed-600.woff2', 'Barlow Condensed')
function tile(name, w, h, s, draw) {
  const a = createCanvas(Math.ceil(w * s), Math.ceil(h * s))
  const c = a.getContext('2d')
  c.scale(s, s)
  draw(c)
  fs.writeFileSync(out + '/' + name + '.png', a.toBuffer('image/png'))
}
const pi = Math.PI,
  tau = 2 * pi,
  W = 783.3,
  D = 376.9,
  H = 90.5
const ink = '#c2c5cc',
  blue = '#479aff',
  red = '#ee815b',
  dark = '#222327'
function label(c, t, x, y, h = 3.5, color = ink, max = 60, font = '"Barlow Condensed"') {
  if (!t) return
  c.fillStyle = color
  c.font = '600 ' + h + 'px ' + font
  c.textAlign = 'center'
  c.textBaseline = 'middle'
  c.fillText(t, x, y, max)
}
function rect(c, x, y, w, d, r, col, l = 0) {
  c.beginPath()
  c.roundRect(x, y, w, d, r)
  if (l) {
    c.lineWidth = l
    c.strokeStyle = col
    c.stroke()
  } else {
    c.fillStyle = col
    c.fill()
  }
}
function circle(c, x, y, r, col, l = 0, a = 0, b = tau) {
  c.beginPath()
  c.arc(x, y, r, a, b)
  if (l) {
    c.lineWidth = l
    c.strokeStyle = col
    c.stroke()
  } else {
    c.fillStyle = col
    c.fill()
  }
}
// The deck and channel diagrams use a handheld mic and three piano keys.
// Draw the symbols within each measured frame, masking the connecting rule.
function stemIcon(c, x, y, w, h, radius, border, mic) {
  rect(c, x, y, w, h, radius, y > 300 ? '#252529' : dark)
  rect(c, x, y, w, h, radius, border, 0.42)
  c.save()
  c.translate(x + w / 2, y + h / 2)
  c.scale(w / 8, h / 8)
  if (mic) {
    c.rotate(pi / 4)
    circle(c, 0, -1.26, 1.43, ink)
    rect(c, -1.55, -1.52, 3.1, 0.32, 0, dark)
    c.fillStyle = ink
    c.beginPath()
    c.moveTo(-0.81, 0.19)
    c.lineTo(0.81, 0.19)
    c.lineTo(0.38, 2.87)
    c.lineTo(-0.38, 2.87)
    c.fill()
    rect(c, -0.35, 0.53, 0.7, 0.63, 0.16, dark)
  } else {
    rect(c, -2.38, -2.2, 4.76, 4.4, 0.21, ink)
    rect(c, -1.92, -1.61, 3.84, 0.32, 0.08, dark)
    for (const dx of [-0.8, 0.8]) {
      rect(c, dx - 0.41, -0.78, 0.82, 1.88, 0.08, dark)
      rect(c, dx - 0.12, 0.5, 0.24, 1.7, 0, dark)
    }
  }
  c.restore()
}
function panel(c, data) {
  rect(c, 0, 0, W, D, 0, dark)
  rect(c, 278, 0, 227, D, 0, '#1f2025')
  rect(c, 278.6, 233, 225.8, 144, 0, '#252529')
  // Keep connection rules below the blue STEM-SPLIT text boxes.
  const aboveRule = (p) => p.id.startsWith('mixer.stem_split_box')
  const prints = [...data.panels_and_prints].sort((a, b) => Number(aboveRule(a)) - Number(aboveRule(b)))
  for (const p of prints) {
    const { kind: k, color: col = ink, r = 0 } = p
    if (k === 'printed_lines') {
      if (p.y_list) for (const y of p.y_list) rect(c, p.x[0], y, p.x[1] - p.x[0], 0.36, 0, col)
      else for (const x of p.x) rect(c, x, p.y[0], 0.4, p.y[1] - p.y[0], 0, col)
    }
    if (k === 'printed_arc')
      circle(c, ...p.centre, r, col, p.line_mm, (p.from_deg * pi) / 180, (p.to_deg * pi) / 180)
    if (k === 'recess_ring') circle(c, ...p.centre, p.r1, col)
    if (!p.rect || k === 'brand_mark') continue
    const [x, y, u, v] = p.rect,
      w = u - x,
      h = v - y,
      X = x + w / 2,
      Y = y + h / 2
    if (['printed_fill', 'printed_line', 'printed_box', 'raised_inset'].includes(k))
      rect(
        c,
        x,
        y,
        w,
        h,
        r,
        k === 'raised_inset' ? '#2d2e33' : p.id.startsWith('mixer.assign_line_') ? '#4b8ee8' : col,
      )
    if (k === 'printed_frame') {
      rect(c, x, y, w, h, r, col, 0.35)
      if (p.title) {
        rect(
          c,
          X - p.title.length * 1.2,
          y - 1.9,
          p.title.length * 2.4,
          3.8,
          0.5,
          col === blue ? blue : dark,
        )
        label(c, p.title, X, y, 3.6)
      }
    }
    if (k === 'printed_icon') {
      if (p.id.includes('pitch')) label(c, p.icon ? (p.icon === 'arrow_up' ? '▲' : '▼') : '0', X, Y, 2.7)
      else {
        stemIcon(c, x, y, w, h, r, col, p.icon === 'mic')
      }
    }
    if (p.text) label(c, p.text, X, Y, p.text_size ? p.text_size * 1.45 : 3.45, p.text_color || ink, w)
  }
  for (const x of [278.25, 504.81]) rect(c, x - 0.4, 0, 0.8, D, 0, '#070709')
  rect(c, 278, 232.45, 227, 0.9, 0, '#040405')
  for (const o of [0, 505.05]) {
    label(c, '◀     BEAT JUMP     ▶', o + 40.5, 10.5, 3.6)
    label(c, 'INSTANT DOUBLE', o + 248.4, 34.1, 3.2)
    label(c, o ? 2 : 1, o + 258.2, 75.2, 5)
    label(c, o ? 4 : 3, o + 258.2, 98.3, 5)
    c.save()
    c.translate(o + 122.24, 146.8)
    c.rotate(0.84)
    rect(c, -1.4, -116, 2.8, 6, 1, ink)
    c.restore()
  }
  for (const q of data.controls) {
    let { x, y, w, d, dia, type: t, id, label: a, sublabel: b } = q
    if (q.slot) {
      let s = q.slot
      if (s.x) rect(c, s.x - 1.4, s.y0, 2.8, s.y1 - s.y0, 1.4, '#030306')
      else rect(c, s.x0, s.y - 1.6, s.x1 - s.x0, 3.2, 1.6, '#030306')
    }
    if (['knob', 'encoder', 'rotary_switch', 'joystick'].includes(t)) {
      let g = c.createRadialGradient(x, y, 1, x, y, dia * 0.87)
      g.addColorStop(0, '#000')
      g.addColorStop(0.53, '#000a')
      g.addColorStop(1, '#0000')
      circle(c, x, y, dia * 0.87, g)
      if (t === 'knob' && !q.style.includes('fx_led'))
        for (let i = 0; i < 9; i++)
          circle(
            c,
            x + Math.sin((i - 4) * 0.62) * 9.65,
            y - Math.cos((i - 4) * 0.62) * 9.65,
            0.37,
            '#9fa1aa',
          )
      if (q.side_labels?.[1] && q.style.includes('fx_led')) label(c, q.side_labels[1], x + 14, y + 8, 5)
      if (t === 'rotary_switch') {
        label(c, 'A  •     •  B', x, y - 9, 3.5)
        label(c, b, x, y + 11, 3.4)
      } else if (id === 'mixer.fx_beat') {
        for (const side of [-1, 1]) {
          const mark = side < 0 ? '◀' : '▶'
          const bpm = q.side_labels[side < 0 ? 0 : 1]
          label(c, side < 0 ? mark + ' ' + bpm : bpm + ' ' + mark, x + side * 8.9, y, 3.12, ink, 7.1)
          label(c, side < 0 ? a : b, x, y + side * 7.45, 3.12, ink, 7)
          label(c, side < 0 ? '▲' : '▼', x, y + side * 9.85, 2.18)
        }
      } else if (t === 'encoder' || t === 'joystick') {
        label(c, a, x, y - 9, 3.5, ink, 24)
        label(c, b, x, y + (dia > 15 ? 12 : 9), 3.4)
      } else label(c, a || b, x, y + 10.65, 3.35, ink, 23)
    }
    if (t === 'button' || t === 'performance_pad') {
      c.save()
      c.shadowBlur = 6
      c.shadowColor = '#000'
      rect(c, x - w / 2 - 0.5, y - d / 2 - 0.5, w + 1, d + 1, 1.6, '#09090c')
      c.restore()
      if (id.includes('cue_ch')) a = 'CUE'
      if (id.endsWith('.stem_split')) {
        label(c, b, x, y + d / 2 + 3, 3.25, ink, 16)
        continue
      }
      if (id === 'mixer.sampler_to_ch4') label(c, '◀', x - 9, y, 3.9)
      if (id.includes('fx_assign')) label(c, id.slice(-1), x < 350 ? x - 12 : x + 12, y, 5)
      label(c, a, x, y - d / 2 - 3, 3.5, ink, id.includes('censor') ? 22 : Math.max(w, 17))
      label(
        c,
        b,
        x + (id.endsWith('jump_back') ? 12 : 0),
        y + d / 2 + 3,
        3.25,
        id.includes('scroll') ? ink : red,
        Math.max(w, 17),
      )
    }
    if (t === 'switch') {
      label(c, a, x, y - 8, 3.3)
      label(c, b, x, y + 8, 3.3)
    }
    if (t === 'paddle_lever') {
      rect(c, x - 17, y - 17, 34, 34, 1, '#07070a')
      label(c, b, x, y + 19, 3.4)
    }
  }
  label(c, 'MAIN FX', 391.8, 169.5, 3.6)
  for (let x of [302.7, 481]) label(c, 'FX ASSIGN', x, 211.5, 3.1)
}
tile('Surface', W, D + 7.5, 8, (c) => {
  rect(c, 0, 0, W, D + 7.5, 0, '#242529')
  panel(c, data.top_panel)
  for (const x of [0, 505.05]) {
    label(c, '◀◀', x + 28.5, 316, 3.2)
    label(c, '−', x + 263, 151, 4)
    label(c, '+', x + 263, 250.5, 4)
    label(c, '0', x + 263, 200.8, 3.6)
    label(c, '0', x + 233.7, 200.8, 3.6)
  }
})
for (let rear of [false, true]) {
  const controls = data[rear ? 'rear_panel' : 'front_panel'].controls
  const getX = (q) => (rear ? W - q.x : q.x)
  tile(rear ? 'Rear' : 'Front', W, 65, 7, (c) => {
    rect(c, 0, 0, W, 65, 0, '#292a2f')
    for (let x of [278, 505]) rect(c, x, 0, 0.9, 63, 0, '#0a0b0c')
    if (!rear) {
      for (let [x, l, t] of [
        [33, 115, 'MIC 2'],
        [617, 132, 'HEADPHONES'],
      ]) {
        rect(c, x, 14, l, 37, 2, ink, 0.42)
        rect(c, x + l / 2 - 13, 12, 26, 4, 0, '#292a2f')
        label(c, t, x + l / 2, 14)
      }
      rect(c, 296, 0, 191, 26, 1, '#09090b')
    }
    if (rear) {
      // Registered to the back elevation using the two USB centres, the
      // booth and the mic connectors. Keep channel letters in the gap.
      for (const [x, y, text, h] of [
        [30, 22.25, 'POWER', 4.1],
        [72.45, 22.25, 'AC IN', 4.1],
        [72.45, 52.7, 'AC INPUT  100–240V ~  50/60 Hz  150W', 2.95],
        [249.84, 29.8, 'USB B', 4.2],
        [267.83, 29.8, 'USB A', 4.2],
        [342.9, 14, 'MAIN OUT', 4.25],
        [339.4, 22.1, 'R', 3.45],
        [366.8, 22.1, 'L', 3.45],
        [387.85, 32, 'STEREO', 2.8],
        [387.85, 45.9, 'MONO', 2.8],
        [401.29, 14, 'MAIN OUT', 4.15],
        [409.55, 22.1, 'L', 3.45],
        [409.55, 42.9, 'R', 3.45],
        [422.93, 7.95, 'BOOTH / ZONE', 3.28],
        [432.1, 12.9, 'L', 3.38],
        [432.1, 46.9, 'R', 3.38],
        [464.8, 14, '4', 5.8],
        [480.79, 14, '3', 5.8],
        [472.8, 25.02, 'L', 3.45],
        [472.8, 39.01, 'R', 3.45],
        [496.07, 22.4, 'PHONO', 3.29],
        [496.07, 25.8, 'GROUND', 3.29],
        [526.41, 14, 'MIC 2', 4.1],
        [553.9, 14, 'MIC 1', 4.1],
      ])
        label(c, text, x, y, h)
      for (const x of [411.68, 434.8]) rect(c, x, 8.75, 0.47, 41.67, 0, ink)
      for (const x of [449.11, 496.48]) {
        label(c, 'LINE', x, 32, 2.85)
        label(c, 'PHONO', x, 45.9, 2.85)
      }
      return
    }
    for (const q of controls) {
      const x = getX(q)
      const y = 88.3 - q.z
      if (q.type === 'knob') {
        if (q.id.includes('xf_tension')) continue
        label(c, q.label, x, y + 13, 3.5, ink, 36)
        for (let i = -4; i < 5; i++)
          circle(c, x + Math.sin(i * 0.58) * 9, y - Math.cos(i * 0.58) * 9, 0.45, ink)
      } else if (q.id.includes('assign')) {
        label(c, q.label, x, y - 17, 4.6)
        label(c, 'L   THRU   R', x, y - 7, 3.4)
      } else if (q.style.startsWith('slide')) label(c, q.label, x, y - 9, 3.4)
      else if (!q.style.startsWith('jack'))
        label(c, q.label, x, y - (q.dia || q.hgt) / 2 - 7, 4.1, ink, 24)
    }
  })
}
for (let q of data.top_panel.controls.filter((q) => q.section === 'deck_left')) {
  const text = q.cap_text || (/acapella|instrumental/.test(q.id) ? q.id.split('.')[1].toUpperCase() : '')
  if (!text) continue
  const fr = !!q.cap_text
  const w = q.w - (fr ? 4 : 1),
    h = q.d - (fr ? 4 : 1)
  tile(q.id.split('.')[1], w, h, 12, (c) => {
    rect(c, 0, 0, w, h, 0, fr ? '#111216' : q.light)
    label(c, text, w / 2, h / 2, fr ? 4.7 : 3.2, fr ? ink : '#2c3248', w - 2)
  })
}
// Use a real offline sample of the live decks for the packed Blender texture.
import('../web/audio.js').then(({ DeckEngine }) => {
  const engine = new DeckEngine()
  for (const side of ['L', 'R']) {
    engine.seek(side, side === 'L' ? 3.32 : 4.18)
    tile('Deck' + side, 360, 480, 1, (c) => engine.draw(side, c.canvas))
  }
  tile('Pads', 800, 86, 1, (c) => engine.drawPads('L', c.canvas))
  tile('Effect', 360, 120, 1, (c) => engine.drawFx(c.canvas))
})
