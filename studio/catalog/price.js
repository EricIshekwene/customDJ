// Reuse the dated small-batch worksheet in CustomDJ. A design is a modeled
// build, not an order for spare parts or a reconciliation of retail prices.
import { COST as C } from '../../app/src/core/pricing/costTable.ts'

const cents = (n) => Math.round(n * 100) / 100
const ten = (n) => Math.round(n / 10) * 10
const motor = (p) =>
  p.type === 'turntable_platter' || /motori[sz]ed|direct drive|belt drive/i.test(p.style + ' ' + p.name)
const jog = (p) => ['jog', 'jog_wheel', 'turntable_platter'].includes(p.type)
const socket = (p) => ['socket', 'terminal'].includes(p.type)
const controls = (p) =>
  !jog(p) && !socket(p) && !['led', 'led_meter', 'indicator', 'display'].includes(p.type)
function assembly(dia) {
  const points = C.jog.assembly
  if (dia <= points[0].diameter) return points[0].cost
  for (let i = 1; i < points.length; i++) {
    const a = points[i - 1],
      b = points[i]
    if (dia <= b.diameter)
      return cents(a.cost + ((b.cost - a.cost) * (dia - a.diameter)) / (b.diameter - a.diameter))
  }
  return points.at(-1).cost
}
function connector(p) {
  const s = p.style.toLowerCase().replaceAll(' ', '_')
  if (/combo/.test(s)) return C.socket.combo
  if (/xlr/.test(s)) return C.socket.xlr
  if (/3_5|mini/.test(s)) return C.socket['jack-3.5']
  if (/trs|6_35/.test(s)) return C.socket['jack-6.35']
  if (/rca/.test(s)) return C.io['rca-pair'] / 2
  if (/usb_[abc]/.test(s)) return C.io[s.match(/usb_[abc]/)[0].replace('_', '-')]
  if (/ground|^post/.test(s)) return C.io['ground-post']
  if (/midi|^din$/.test(s)) return C.io['midi-din']
  if (/rj45|ethernet/.test(s)) return C.io.ethernet
  if (/iec/.test(s)) return C.io.iec
  if (/^dc/.test(s)) return C.io['dc-in']
  if (s === 'sd') return C.io.sd
  return null
}
const titles = {
  button: 'Keys',
  knob: 'Rotary knobs',
  encoder: 'Encoders',
  switch: 'Switches',
  performance_pad: 'Performance pads',
  channel_fader: 'Channel faders',
  pitch_fader: 'Tempo faders',
  crossfader: 'Crossfaders',
  fader: 'Faders',
  led: 'Indicator lights',
  indicator: 'Status lights',
  led_meter: 'Level meters',
  display: 'Displays',
  jog: 'Jog wheels',
  jog_wheel: 'Jog wheels',
  turntable_platter: 'Record platters',
  tonearm: 'Tonearms',
  counterweight: 'Counterweights',
  arm_height_ring: 'Tonearm height adjusters',
  cue_lever: 'Cue levers',
  headshell: 'Headshells',
  socket: 'Connectors',
  terminal: 'Terminals',
  rotary_switch: 'Rotary selectors',
  paddle_lever: 'FX paddles',
  joystick: 'Joysticks',
  touch_strip: 'Touch strips',
}
export function unitCost(p) {
  const t = p.type,
    s = (p.style + ' ' + p.name).toLowerCase()
  if (jog(p)) {
    let v = assembly(p.w)
    if (motor(p)) v += C.jog.motorized
    if (/display|screen/.test(s)) v += C.jog.center.lcd
    if (/acrylic/.test(s)) v += C.jog.top.acrylic
    else if (/vinyl/.test(s)) v += C.jog.top.vinyl
    if (/led_ring/.test(s)) v += C.jog.ring['led-ring']
    return cents(v)
  }
  if (socket(p)) return connector(p)
  if (t === 'button') {
    const style = /tact/.test(s)
      ? 'tact'
      : /rubber/.test(s)
        ? 'rubber'
        : /arcade/.test(s)
          ? 'arcade'
          : 'hard'
    const led = /rgb/.test(s) ? 'rgb' : p.light || /\blit\b|_lit|backlit/.test(s) ? 'single' : 'none'
    return cents(
      C.button.style[style] + C.button.led[led] + (Math.min(p.w, p.d) >= 30 ? C.button.large : 0),
    )
  }
  if (t === 'performance_pad')
    return cents(
      C.pad.base +
        C.pad.led[/rgb/.test(s) ? 'rgb' : 'single'] +
        (/velocity/.test(s) ? C.pad.velocity : 0),
    )
  if (t === 'knob' || t === 'encoder') {
    const cfg = C[t],
      cap = cfg.cap[/alumini?um/.test(s) ? 'aluminum' : 'soft-touch']
    const base = t === 'knob' ? cfg.pot : cfg.base + (/push/.test(s) ? cfg.push : 0)
    return cents(base + cap + (/led_ring/.test(s) ? cfg.ledRing : 0))
  }
  if (/fader$/.test(t)) {
    const cross = t === 'crossfader',
      tech = p.contactless
        ? cross
          ? C.fader.magneticCross
          : C.fader.tech.magnetic
        : C.fader.tech.carbon
    return cents(
      tech.base +
        tech.perMm * p.travel +
        C.fader.cap[cross ? 'cross' : t === 'pitch_fader' ? 'tempo' : 'line'],
    )
  }
  if (t === 'led_meter') return cents(C.meter.perSegment * p.segments)
  if (t === 'led' || t === 'indicator') return C.button.led.single
  if (t === 'display') {
    const a = (p.w * p.d) / 25.4 ** 2,
      small = /oled|text|segment/.test(s)
    return cents(
      small
        ? C.screen.textBase + C.screen.textPerSqIn * a
        : C.screen.base + (C.screen.perSqIn + (/touch/.test(s) ? C.screen.touchPerSqIn : 0)) * a,
    )
  }
  if (t === 'touch_strip') return cents(C.touchstrip.base + C.touchstrip.perMm * Math.max(p.w, p.d))
  if (t === 'switch') return /toggle|bat/.test(s) ? C.switch.toggle : C.switch.slide
  if (t === 'rotary_switch') return C.switch.rotary
  if (t === 'paddle_lever') return C.switch.paddle
  if (t === 'joystick') return C.switch.joystick
  if (t === 'tonearm') return C.tonearm.shape[/straight/.test(s) ? 'straight' : 's']
  if (t === 'counterweight') return C.tonearm.counterweight
  if (t === 'arm_height_ring') return C.tonearm.heightRing
  if (t === 'cue_lever') return C.tonearm.cueLever
  if (t === 'headshell') return C.tonearm.cartridge.headshell
  return null
}
const materialLabel = {
  steel: 'Steel',
  abs: 'ABS',
  aluminum: 'Aluminium',
  polycarbonate: 'Polycarbonate',
}
export function estimate(compiled) {
  const lines = [],
    unpriced = [],
    groups = new Map()
  const { parts, kind, width, depth } = compiled
  if (![width, depth].every((v) => Number.isFinite(v) && v > 0))
    throw Error('Price estimate requires a valid panel.')
  const area = (width * depth) / 100
  function add(id, label, count, total) {
    if (count > 0 && total > 0) lines.push({ id, label, count, total: cents(total) })
  }
  for (const p of parts) {
    const price = unitCost(p)
    if (!Number.isFinite(price)) {
      unpriced.push(p.id)
      continue
    }
    const row = groups.get(p.type) ?? { count: 0, total: 0 }
    row.count++
    row.total += price
    groups.set(p.type, row)
  }
  for (const [id, row] of [...groups].sort((a, b) => b[1].total - a[1].total)) {
    add(id, titles[id] ?? id, row.count, row.total)
  }
  const materials = compiled.materials ?? {}
  for (const [id, label, fallback] of [
    ['body', 'body', 'abs'],
    ['faceplate', 'faceplate', 'steel'],
  ]) {
    const type = Object.hasOwn(C.chassis[id], materials[id]) ? materials[id] : fallback
    const rate = C.chassis[id][type]
    add(id, materialLabel[type] + ' ' + label, 1, rate.base + rate.perCm2 * area)
  }
  add('hardware', 'Feet and mounting hardware', 1, C.chassis.feetAndHardware)
  const count = parts.filter(controls).length,
    wheels = parts.filter(jog).length
  const E = C.electronics,
    A = C.assembly
  add('board', 'Main board', 1, E.mainBoard)
  add('drivers', 'Control scan and drivers', count, count * E.perControl)
  if (kind === 'standalone' || kind === 'player')
    add('compute', 'Standalone compute', 1, E.standaloneCompute)
  if (parts.some((p) => socket(p) && /xlr|rca|trs|jack/.test(p.style)))
    add('interface', 'Basic audio interface', 1, E.audio['2-out'])
  if (parts.some((p) => socket(p) && /iec/.test(p.style)))
    add('psu', 'Internal power supply', 1, E.power['internal-psu'])
  else if (parts.some((p) => socket(p) && /^dc/.test(p.style)))
    add('adapter', 'External power supply', 1, E.power['dc-adapter'])
  const subtotal = () => cents(lines.reduce((sum, line) => sum + line.total, 0))
  const partsCost = subtotal()
  add('assembly', 'Bench assembly', 1, A.base)
  add('wiring', 'Control fitting and wiring', count, count * A.perControl)
  add('calibration', 'Wheel fitting and calibration', wheels, wheels * A.perJog)
  add('review', 'Testing and packaging', 1, A.testAndQa + A.packaging)
  const base = subtotal(),
    assemblyCost = cents(base - partsCost)
  const total = ten(base * C.margin.multiplier)
  add('margin', 'Planning margin', 1, total - base)
  const low = Math.min(total, ten(total * C.margin.lowBand)),
    high = Math.max(total, ten(total * C.margin.highBand))
  const note =
    'Estimated USD per unit at about 100 units. Excludes tooling, certification, licences, tax and shipping.' +
    (unpriced.length ? ' Excludes ' + unpriced.length + ' unpriced components.' : '')
  return {
    currency: C.currency,
    asOf: C.asOf,
    version: C.version,
    low,
    high,
    total,
    lines,
    partsCost,
    assemblyCost,
    unpriced,
    note,
  }
}
