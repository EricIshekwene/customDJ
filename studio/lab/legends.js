import {capFits} from './key-art.js'
// Rebuilt walls use the same compact symbol vocabulary as factory/legends.py.
// Never treat a user-entered inscription or part caption as a dossier note.
import { words, roles, extent } from './project.js'

export function wallLegend(p) {
  if (p.caption) return p.caption.toUpperCase()
  const raw = String(p.label || p.name || words(p.src.id.split('.').at(-1)))
  if (/\bicons?\b/i.test(raw)) {
    const symbols =
      raw.match(/\b(?:headphones|power|lock|laptop|plug|speaker|phone|tablet|usb|20W|5V 3A)\b/gi) || []
    return symbols.map((s) => (/^(USB|\d)/i.test(s) ? s.toUpperCase() : { icon: s.toLowerCase() }))
  }
  if (/^round blank/i.test(raw)) return ''
  return raw
    .split(' (')[0]
    .toUpperCase()
    .replace(/ (PUSH )?BUTTON$/, '')
    .replace(/ PORT$/, '')
    .replace(/ STEREO.*/, '')
    .replace(/^CROSSFADER CONTOUR$/, 'XF CURVE')
    .replace(/^HEADPHONES (1\/[48]) IN$/, 'PHONES $1')
    .replace(/^BOOTH \/ ZONE L$/, 'BOOTH L')
    .replace(/^LINE \/ PHONO$/, 'LINE/PHONO')
    .replace(/CROSSFADER TENSION ADJUST/, 'XF TENSION')
}

function symbol(c, name) {
  c.lineWidth = 0.108
  c.lineJoin = 'round'
  c.lineCap = 'round'
  c.strokeStyle = c.fillStyle
  const line = (x, y, a, b) => {
    c.beginPath()
    c.moveTo(x, y)
    c.lineTo(a, b)
    c.stroke()
  }
  const arc = (x, y, r, a, b) => {
    c.beginPath()
    c.arc(x, y, r, a * Math.PI, b * Math.PI)
    c.stroke()
  }
  switch (name) {
    case 'headphones':
      arc(0.5, 0.49, 0.425, 1, 2)
      c.fillRect(0.04, 0.45, 0.22, 0.48)
      c.fillRect(0.74, 0.45, 0.22, 0.48)
      break
    case 'speaker':
      c.beginPath()
      c.moveTo(0.04, 0.34)
      c.lineTo(0.24, 0.34)
      c.lineTo(0.49, 0.1)
      c.lineTo(0.49, 0.9)
      c.lineTo(0.24, 0.66)
      c.lineTo(0.04, 0.66)
      c.fill()
      arc(0.51, 0.5, 0.2, -0.29, 0.29)
      arc(0.51, 0.5, 0.42, -0.29, 0.29)
      break
    case 'lock':
      arc(0.5, 0.34, 0.25, 1, 2)
      c.strokeRect(0.14, 0.37, 0.72, 0.52)
      line(0.5, 0.58, 0.5, 0.69)
      break
    case 'power':
      arc(0.5, 0.54, 0.39, 1.68, 3.32)
      line(0.5, 0.06, 0.5, 0.5)
      break
    case 'plug':
      line(0.32, 0.05, 0.32, 0.4)
      line(0.68, 0.05, 0.68, 0.4)
      line(0.5, 0.63, 0.5, 0.95)
      c.fillRect(0.17, 0.34, 0.66, 0.34)
      break
    case 'laptop':
      c.strokeRect(0.13, 0.13, 0.74, 0.57)
      line(0.05, 0.88, 0.95, 0.88)
      break
    case 'phone':
    case 'tablet': {
      const pad = name === 'phone' ? 0.25 : 0.12
      c.strokeRect(pad, 0.08, 1 - 2 * pad, 0.84)
      line(0.46, 0.75, 0.54, 0.75)
    }
  }
}
// The measured width is used by the wall collision check before drawing.
export function layoutLegend(c, tokens, size, maximum) {
  const widths = tokens.map((t) => (typeof t === 'string' ? c.measureText(t).width : size))
  const total = widths.reduce((a, b) => a + b, 0) + Math.max(0, widths.length - 1) * size * 0.31
  const scale = total ? Math.min(1, maximum / total) : 0
  return {
    width: total * scale,
    draw(x, y) {
      c.save()
      c.translate(x, y)
      c.scale(scale, scale)
      let start = -total / 2
      for (const [i, item] of tokens.entries()) {
        if (typeof item === 'string') c.fillText(item, start + widths[i] / 2, 0, widths[i])
        else {
          c.save()
          c.translate(start, -size * 0.5)
          c.scale(size, size)
          symbol(c, item.icon)
          c.restore()
        }
        start += widths[i] + size * 0.31
      }
      c.restore()
    },
  }
}

function intersectsLegend(q, x, y, hw, hd) {
  const dx = Math.abs(q.x - x) - hw,
    dy = Math.abs(q.y - y) - hd
  if (q.shape === 'round' || /jog|platter/.test(q.type)) {
    return Math.hypot(Math.max(dx, 0), Math.max(dy, 0)) < q.w / 2
  }
  return dx < q.w / 2 && dy < q.d / 2
}

// Use a shared keyline only while both donor keys still sit in their measured
// arrangement. A single moved key or an explicit caption keeps its own label.
export function beatJumpPairs(top) {
  const pairs = []
  for (const back of top) {
    if (back.src?.device !== 'ddj-flx10' || !back.src.id.endsWith('.beat_jump_back')) continue
    const next = back.src.id.replace(/_back$/, '_fwd')
    const forward = top.find(
      (q) =>
        q.src?.device === back.src.device &&
        q.src.id === next &&
        Math.abs(q.x - back.x - 16.11) <= 0.02 &&
        Math.abs(q.y - back.y) <= 0.02,
    )
    if (!forward) continue
    const x = (back.x + forward.x) / 2,
      y = (back.y + forward.y) / 2
    const blocked = top.some((q) => q !== back && q !== forward && intersectsLegend(q, x, y, 15.7, 7.65))
    if (!blocked) pairs.push({ back, forward, x, y })
  }
  return pairs
}

export function paintBeatJump(c, d, top, texts, ink, light) {
  const labelled = new Set()
  c.save()
  for (const { back, forward, x, y } of beatJumpPairs(top)) {
    if (x < 15.7 || y < 7.6 || x + 15.7 > d.width || y + 7.6 > d.depth) continue
    c.beginPath()
    c.roundRect(x - 15.43, y - 7.37, 30.86, 14.74, 1.5)
    c.lineWidth = 0.45
    c.fillStyle = light ? '#14151920' : '#141519'
    c.fill()
    c.strokeStyle = light ? '#20213490' : '#606269'
    c.stroke()
    if (
      back.caption ||
      forward.caption ||
      !back.role?.endsWith('beat_jump_back') ||
      !forward.role?.endsWith('beat_jump_fwd')
    )
      continue
    const ty = y - 9.94
    if (ty < 2 || top.some((q) => intersectsLegend(q, x, ty, 12.8, 1.7))) continue
    c.font = '600 2.8px "Barlow Condensed",Arial'
    c.fillStyle = ink
    c.fillText('BEAT JUMP', x, ty, 24)
    texts.push([x, ty, 24])
    labelled.add(back)
    labelled.add(forward)
  }
  c.restore()
  return labelled
}

// Match only a literal cap inscription. Punctuation can distinguish alternate
// functions, while cap designers often break one phrase over two lines.
export function sameCapText(a, b) {
  const key = (s) =>
    String(s ?? '')
      .toUpperCase()
      .replace(/\s+/gu, '')
  return !!key(a) && key(a) === key(b)
}

// Use the compact hardware legends for panel space. Keep the expanded
// action names in tooltips and the mapping list, including inactive layers.
function compactCaption(p) {
  const key = p.src?.id?.split('.').at(-1)
  if (p.src?.id === 'phones.3_5') return '3.5 mm'
  if (p.src?.id === 'phones.6_35') return '6.35 mm'
  if (p.src?.id === 'mixer.quantize') return 'QUANTIZE'
  if (p.src?.id === 'transport.direction') return 'DIRECTION'
  if (['cdj-3000', 'cdj-3000x', 'cdj-2000nxs2','xdj-1000mk2', 'xdj-700'].includes(p.src?.device)) {
    // The integral arrow glyph identifies the direction on each cap.
    if (/^cue_loop_call_(back|fwd)$/.test(key)) return 'CALL'
    if (/^track_search_(back|fwd)$/.test(key)) return 'TRACK'
    if (/^search_(back|fwd)$/.test(key)) return 'SEARCH'
  }
  if (['rane-performer', 'rane-four'].includes(p.src?.device)) {
    if (key === 'pad_mode_4') return 'STEMS'
    if (key === 'mic1_echo_switch') return 'ECHO ON'
    if (key === 'censor') return 'CENSOR'
    if (key === 'deck_layer_a' || key === 'deck_layer_b') {
      if (p.role?.startsWith('bank.')) return roles[p.role]?.split(' · ').at(-1)
      const layer = p.src.name?.match(/layer ([1-4])/i)?.[1]
      if (layer) return 'DECK ' + layer
    }
  }
  if (['rane-performer', 'rane-four', 'djm-s11', 'rane-seventy'].includes(p.src?.device)) {
    if (key === 'param_left') return '‹ PARAM'
    if (key === 'param_right') return 'PARAM ›'
  }
  if (!p.label && !p.capText && p.capArtwork === 'play_pause') return ''
  return undefined
}

export function panelCaption(p) {
  const user = p.caption?.trim()
  const cap = p.capText?.trim()
  const compact = user ? undefined : compactCaption(p)
  if (compact !== undefined) return sameCapText(compact, cap) ? '' : compact.toUpperCase()
  const text =
    user ||
    p.label?.trim() ||
    cap ||
    (p.role ? roles[p.role] : '')?.split(' · ').at(-1) ||
    words(p.src.id.split('.').at(-1))
  if ((p.capArtwork && capFits(p,text,p.role)) || sameCapText(text, cap)) return ''
  if (
    !user &&
    !p.label &&
    !p.role &&
    /^(tonearm|counterweight|stylus_pressure_ring|headshell|locking_nut|arm_|ep_adaptor|strobe_light|target_light|spindle|led$)/.test(
      p.type,
    )
  )
    return ''
  return text.replace(/\s+/gu, ' ').trim().toUpperCase()
}

function clearance(p, bounds) {
  const spread = extent(p)
  const rotary = /knob|rotary_switch/.test(p.type)
  // Reserve the full swept cap, slot, neighbouring radial ticks and fader scales.
  const w = Math.max(spread.w, p.cutout?.w || 0, bounds?.w || 0)
  const h = Math.max(spread.d, p.cutout?.d || 0, bounds?.h || 0)
  const over = rotary ? 2.65 : 0
  return {
    p,
    w,
    h,
    round:
      !p.axis &&
      !rotary &&
      Math.abs(w - h) < 0.05 &&
      (p.shape === 'round' || /jog|platter/.test(p.type)),
    left: p.x - w / 2 - over - (p.axis === 'y' ? 2.5 : 0),
    right: p.x + w / 2 + over,
    top: p.y - h / 2 - over - (p.axis === 'x' ? 2.5 : 0),
    // The lower arc is open. Its outermost tick is at 5 × .485 rad.
    bottom: p.y + (rotary ? Math.max(h / 2, -(w / 2 + 1.9) * Math.cos(2.425) + 0.36) : h / 2),
  }
}

export function placeCaptions(c, d, top, skip, texts) {
  const boxes = top.map(p=>clearance(p,d.inkBounds?.get(p.id)))
  const pending = []
  const result = []
  for (const box of boxes) {
    const p = box.p
    if (skip.has(p)) continue
    const text = panelCaption(p)
    if (!text) continue
    const width = Math.min(Math.max(12, box.w + 6), c.measureText(text).width, 52)
    if (width > 0) pending.push({ box, text, width })
  }
  function put(item, x, y, position) {
    const { box, text, width } = item
    const hw = width / 2
    if (x - hw < 1.5 || y < 2.65 || x + hw > d.width - 1.5 || y > d.depth - 2.65) return false
    if (texts.some(([tx, ty, tw]) => Math.abs(ty - y) < 3.9 && Math.abs(tx - x) < hw + tw / 2 + 0.8))
      return false
    if (
      boxes.some((b) =>
        b.round
          ? Math.hypot(
              Math.max(0, Math.abs(x - b.p.x) - hw - 0.45),
              Math.max(0, Math.abs(y - b.p.y) - 1.95),
            ) <
            b.w / 2
          : x + hw + 0.45 > b.left && x - hw - 0.45 < b.right && y + 1.95 > b.top && y - 1.95 < b.bottom,
      )
    )
      return false
    texts.push([x, y, width])
    result.push({ p: box.p, text, x, y, width, position })
    return true
  }
  // Reserve the conventional top position for all controls first. A fallback
  // for one control should never displace the normal label of its neighbour.
  const retry = pending.filter((item) => {
    const { box } = item
    const y =
      box.p.axis === 'x'
        ? box.top - 2.75
        : box.p.y - box.h / 2 - (/knob|rotary_switch/.test(box.p.type) ? 5 : 3.15)
    return !put(item, box.p.x, y, 'above')
  })
  for (const item of retry) {
    const { box, width } = item,
      p = box.p
    if (put(item, p.x, box.bottom + 2.75, 'below')) continue
    if (put(item, box.right + width / 2 + 1.55, p.y, 'right')) continue
    put(item, box.left - width / 2 - 1.55, p.y, 'left')
  }
  return result
}
