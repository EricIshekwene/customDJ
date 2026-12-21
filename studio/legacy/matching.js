import { capFits } from '../lab/key-art.js'
import { prefix, sides, roles } from '../lab/project.js'
import { footprint } from '../catalog/fit.js'

const deckJobs = {
  play: 'start_stop',
  cue: 'cue',
  sync: 'sync',
  tempo: 'pitch_fader',
  jog: 'jog',
  'tt-platter': 'jog',
  'tt-33': 'speed_33',
  'tt-45': 'speed_45',
  'tempo-range': 'range',
  'pitch-bend-minus': 'pitch_bend_minus',
  'pitch-bend-plus': 'pitch_bend_plus',
  'beatjump-back': 'beat_jump_back',
  'beatjump-fwd': 'beat_jump_fwd',
  'loop-auto': 'loop_on',
  reloop: 'loop_on',
  'loop-half': 'loop_half',
  'loop-double': 'loop_double',
}
const channelJobs = {
  trim: 'level',
  'eq-hi': 'high',
  'eq-mid': 'mid',
  'eq-low': 'low',
  filter: 'fx',
}
const mixerJobs = {
  xfader: 'crossfader',
  'master-level': 'main_level',
  'phones-mix': 'cue_mix',
  'phones-level': 'cue_level',
  'fx-on': 'fx_on',
  'fx-depth': 'fx_depth',
  'fx-beats': 'fx_beat',
  'fx-param-1': 'fx_parameter',
  'fx-param-2': 'fx_depth',
}
function action(row) {
  const { m, p, params } = row
  if (!m) return ''
  const n = Number(p.id.match(/-(\d+)$/)?.[1]),
    role = p.role
  const deck = sides[(m.deck || 1) - 1]
  const use = deck ? prefix(deck) : ''
  let channel = m.channel || 1
  if (m.type.endsWith('-bank'))
    channel = (params.firstChannel || 1) + ((n - 1) % (params.cols || params.count || 1))
  if (p.kind === 'screen') {
    if (['fx', 'mixer'].includes(p.content) || m.type === 'fx-unit' || params.shows === 'fx')
      return 'mixer.screen'
    if (p.content === 'text' && params.shows !== 'deck') return ''
    return use + 'screen'
  }
  if (Object.hasOwn(deckJobs, role)) return use + deckJobs[role]
  if (Object.hasOwn(channelJobs, role)) return 'mixer.ch' + channel + '_' + channelJobs[role]
  if (role === 'cue-select')
    return p.id === 'master-cue' ? 'mixer.master_cue' : 'mixer.cue_ch' + channel
  if (role === 'channel-fader') return 'mixer.fader_ch' + channel
  if (role === 'deck-select' && ['L', 'R'].includes(deck)) {
    const target = p.legend.includes('/') ? 'toggle' : sides[Number(p.legend.split(' ').pop()) - 1]
    return 'bank.' + deck + '.' + target
  }
  const pad = /^(?:pad|hotcue)-([1-8])$/.exec(role)
  if (pad && params.function !== 'sampler') return use + 'pad_' + pad[1]
  if (role === 'fx-paddle') return 'mixer.fx_paddle_' + (n === 2 ? 'right' : 'left')
  if (role === 'fx-select') return n ? 'mixer.main_fx_' + n : 'mixer.fx_select'
  if (role === 'fx-assign' && p.kind === 'button') return 'mixer.fx_assign_ch' + channel
  if (p.id === 'beat-minus' || p.id === 'beat-plus')
    return 'mixer.beat_' + (p.id === 'beat-minus' ? 'left' : 'right')
  if (p.id === 'split' && m.type === 'headphones') return 'mixer.split_cue'
  if (Object.hasOwn(mixerJobs, role)) return 'mixer.' + mixerJobs[role]
  // The original add-on has generic MIDI cells. Give its audition useful
  // defaults while leaving unrelated generic buttons and custom units alone.
  if (row.addon && /^bank-/.test(role)) {
    if (p.kind === 'pad' && n <= 16)
      return prefix(n <= 8 ? 'L' : 'R') + 'pad_' + (1 + ((n - 1) % 8))
    if (p.kind === 'knob' && n <= 8)
      return 'mixer.ch' + (1 + ((n - 1) % 4)) + (n <= 4 ? '_level' : '_fx')
    if (p.kind === 'fader' && n <= 4) return 'mixer.fader_ch' + n
  }
  return ''
}
export function roleFor(row) {
  const r = action(row)
  return Object.hasOwn(roles, r) ? r : ''
}
const socketStyles = {
  iec: /^iec(?! c8)/,
  'dc-in': /^dc/,
  'usb-c': /^usb_c/,
  'usb-b': /^usb_b/,
  'usb-a': /^usb_a/,
  usb: /^usb_a/,
  ethernet: /^rj45/,
  sd: /^sd$/,
  'ground-post': /^ground|^post$/,
  'midi-din': /^din$/,
  'xlr-pair': /^xlr_male/,
  xlr: /^xlr_female/,
  'mic-combo': /combo/,
  combo: /combo/,
  'phones-6.35': /jack[ _]6_35|trs_1_4/,
  'jack-6.35': /jack[ _]6_35|trs_1_4/,
  'trs-pair': /jack[ _]6_35|trs_1_4/,
  'phones-3.5': /3_5/,
  'jack-3.5': /3_5/,
}
function types({ p }) {
  if (p.media) return ['socket', 'terminal']
  const tt = {
    'tt-target-light': 'target_light',
    'tt-strobe': 'strobe_light',
    'tt-adaptor': 'ep_adaptor',
    'tt-platter': 'turntable_platter',
  }
  if (Object.hasOwn(tt, p.role)) return [tt[p.role]]
  if (p.kind === 'switch') {
    if (p.style === 'paddle') return ['paddle_lever']
    if (p.style === 'rotary') return ['rotary_switch']
    if (p.style === 'joystick') return ['joystick']
    return ['switch']
  }
  return (
    {
      jog: ['jog_wheel', 'jog'],
      button: ['button'],
      pad: ['performance_pad'],
      knob: ['knob'],
      encoder: ['encoder'],
      meter: ['led_meter'],
      touchstrip: ['touch_strip'],
      screen: ['display'],
      tonearm: ['tonearm'],
      fader: ['channel_fader', 'crossfader', 'pitch_fader', 'fader'],
    }[p.kind] || []
  )
}
// Keep physical families together and avoid loading a whole extra GLB for
// fractional millimetres. A closer or more appropriate donor can still win.
const families = {
  'ctl-essentials': ['mixstream-pro-plus', 'ddj-flx4', 'ddj-rev1'],
  'ctl-performance': ['prime-4-plus', 'rane-four', 'ddj-flx10'],
  'ctl-battle': ['ddj-rev7', 'djcontrol-inpulse-t7', 'rane-four'],
  'ctl-pocket': ['reloop-ready', 'ddj-rev1', 'ddj-flx4'],
  'ply-club': ['cdj-3000', 'sc6000-prime', 'rane-one'],
  'ply-compact': ['mixstream-pro-plus', 'prime-go-plus', 'reloop-ready'],
  'mix-club': ['djm-a9', 'rane-four', 'djm-900nxs2'],
  'mix-battle': ['djm-s11', 'rane-four', 'djm-s7'],
  'mix-rotary': ['djm-a9', 'xone-96', 'rane-four'],
  'tt-direct': ['technics-sl-1200gr2'],
  'add-pads': ['ddj-flx4', 'reloop-ready'],
}
export function donorPool(db, build) {
  const pool = new Map(),
    ids = [...db.devices.keys()],
    preferred = new Set(Object.hasOwn(families, build.templateId) ? families[build.templateId] : [])
  for (const d of db.devices.values())
    for (const src of d.parts) {
      const key = src.face + '/' + src.type
      if (!pool.has(key)) pool.set(key, [])
      pool.get(key).push({ src, b: footprint(src) })
    }
  function reference(id) {
    if (typeof id !== 'string') return
    return ids.find((device) => id === device || id.endsWith('-' + device))
  }
  const original = reference(build.inspiredBy?.id)
  if (original) preferred.add(original)
  return { pool, preferred, reference, original }
}
function extraCost({ w, d, p, role, m }, q) {
  if (p.media) {
    const style = p.media.startsWith('rca-')
      ? p.right
        ? /^rca_red/
        : /^rca_white/
      : socketStyles[p.media]
    if (!style?.test(q.style)) return Infinity
  }
  if (p.kind === 'fader') {
    if (q.axis !== (w > d ? 'x' : 'y')) return Infinity
    const type =
      p.role === 'tempo' ? 'pitch_fader' : p.role === 'xfader' ? 'crossfader' : 'channel_fader'
    return (
      (type === q.type
        ? 0
        : role === 'mixer.crossfader' || role.endsWith('pitch_fader')
          ? 0.23
          : 0.73) +
      (6 * Math.abs(p.travel - q.travel)) / p.travel
    )
  }
  if (p.kind === 'jog') {
    const motor = /motoris|motoriz|platter/.test(q.style)
    const screen = /display|screen/.test(q.style) || q.device === 'ddj-rev7'
    const want = /lcd|screen|waveform|color/.test(p.display) || p.center === 'lcd'
    return (p.motorized === motor ? 0 : 1) + (screen === want ? 0 : 0.26)
  }
  if (p.kind === 'button') {
    const round = p.shape === 'round'
    const tail = q.id.split('.').at(-1)
    const fit = role && role.split('.').at(-1)
    const transport = /^(play|play_pause|start_stop|cue|sync)$/.test(tail)
    const match = fit === tail || (fit === 'start_stop' && /^play/.test(tail))
    return (round === (q.shape === 'round') ? 0 : 0.31) + (match ? -0.26 : transport ? 0.35 : 0)
  }
  if (p.kind === 'encoder' && role.endsWith('.loop_on'))
    return /\.(?:loop|auto_?loop|beat_loop)$/.test(q.id) ? 0 : 2
  if (p.kind === 'meter') {
    if (Math.max(q.d, q.w) < 14) return Infinity
    if (w > d) return q.w > q.d ? 0 : Infinity
    if (q.w > q.d) return Infinity
    // Match the source column the lamp mesh responds to in the mixer.
    const channel = q.id.match(/(?:ch(?:annel)?|meter|vu|deck)_?([1-4])(?:[._]|$)/)?.[1]
    if (p.role === 'meter-channel' && channel !== String(m.channel || 1)) return Infinity
    if (p.role === 'meter-master' && !/master|main_meter/.test(q.id)) return Infinity
    if (p.stereo && /_(l|r)$/.test(q.id)) return 0.6
  }
  if (p.kind === 'screen') {
    if (w > d && q.w < q.d) return Infinity
    if (role === 'mixer.screen' && /fx/i.test(q.id)) return -0.4
  }
  if (p.kind === 'knob') {
    const id = q.id.toLowerCase()
    const eq = role.match(/^mixer\.ch([1-4])_(high|low|mid|level|fx)$/)
    if (eq) {
      const word = {
        high: /hi|high/,
        low: /lo|low|bass/,
        mid: /mid/,
        fx: /fx|color|filter/,
        level: /trim|gain|level/,
      }[eq[2]]
      if (word.test(id) && !/(mic|sampler|master|headphone|phones|booth)/.test(id)) return -0.18
    }
  }
  if (p.kind === 'pad') {
    const target = /pad_(\d+)$/.exec(role)?.[1]
    const number = /pad_?(\d+)$/.exec(q.id)?.[1]
    if (target && number === target) return -0.13
  }

  return 0
}
export function candidates(row, { pool, preferred, reference, original }) {
  const preferredUnit = reference(row.m?.params.fromUnit) || original
  const result = []
  for (const type of types(row))
    for (const { src, b } of pool.get(row.face + '/' + type) || []) {
      if (row.compactSelector && (src.id!=='mixer.browse'||Math.max(b.w,b.d)>16)) continue
      if (!capFits(src,row.caption,row.role)) continue
      let score = extraCost(row, src)
      if(src.capArtwork)score-=0.38
      if (!Number.isFinite(score)) continue
      const dw = Math.abs(b.w / row.w - 1),
        dd = Math.abs(b.d / row.d - 1)
      if (
        (row.role.startsWith('deck_right.') && src.id.startsWith('deck_right.')) ||
        (row.role.startsWith('deck_left.') && src.id.startsWith('deck_left.'))
      )
        score -= 0.03
      score += dw + dd + (preferred.has(src.device) ? 0 : 0.45)
      if (src.device === preferredUnit) score -= 0.45
      result.push({ src, b, score })
    }
  return result.sort((a, b) => a.score - b.score)
}
