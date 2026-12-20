// Rebuilt walls use the same compact symbol vocabulary as factory/legends.py.
// Never treat a user-entered inscription or part caption as a dossier note.
import { words } from './project.js'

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
