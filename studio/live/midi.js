// Receive-only MIDI. Importing, creating or restoring a map never asks for
// permission. A caller must deliberately invoke connect() from a user action.
import { bankRole, sideOf, continuous, roles } from '../lab/project.js'

const clamp = (v) => Math.min(1, Math.max(0, v))
const integer = (v, a, b) => Number.isInteger(v) && v >= a && v <= b
const relativeModes = ['relative', 'offset', 'sign']
const configFields = ['mode', 'invert', 'sensitivity', 'pickup']
const defaults = { invert: false, sensitivity: 1, pickup: false }
const standard = (value, center) =>
  value <= center ? value / (2 * center) : 0.5 + (value - center) / (2 * (center - 1))

export function decodeMidi(bytes) {
  if (!bytes || bytes.length !== 3) return null
  const [status, a, b] = bytes
  if (!integer(status, 128, 239) || !integer(a, 0, 127) || !integer(b, 0, 127)) return null
  const event = { channel: 1 + (status & 15), number: a, value: b }
  switch (status >> 4) {
    case 8:
      return { ...event, type: 'note', value: 0 }
    case 9:
      return { ...event, type: 'note' }
    case 11:
      return a >= 120 ? null : { ...event, type: 'cc' }
    case 14:
      return { ...event, type: 'bend', number: 0, value: a + (b << 7) }
    default:
      return null
  }
}
export function controlKind(p) {
  const r = p?.role
  if (!r || !Object.hasOwn(roles, r) || /(?:\.screen|\.pads)$/.test(r)) return null
  if (/\.(?:pitch_bend_(minus|plus)|slip_reverse)$/.test(r)) return 'nudge'
  if (/^mixer\.fx_paddle_(left|right)$/.test(r)) return 'paddle'
  return r.endsWith('.jog') ? 'jog' : continuous(r) ? 'value' : 'press'
}
export function midiModes(type, kind, number) {
  if (kind === 'paddle' || kind === 'nudge')
    return type === 'note' ? ['hold', 'button'] : type === 'cc' ? ['hold', 'button', 'toggle'] : []
  if (type === 'note') return kind === 'press' ? ['button'] : []
  if (type === 'bend') return kind === 'value' ? ['absolute'] : []
  if (type !== 'cc') return []
  if (kind === 'press') return ['button', 'toggle']
  if (kind === 'jog') return relativeModes.slice()
  if (kind !== 'value') return []
  return ['absolute', ...(number < 32 ? ['cc14'] : []), ...relativeModes]
}
function validateBinding(binding, kind) {
  if (!binding || typeof binding !== 'object') throw Error('Choose a MIDI message.')
  const { id, type, channel, number, mode, invert, sensitivity, pickup } = { ...defaults, ...binding }
  if (
    !id ||
    typeof id !== 'string' ||
    id.length > 160 ||
    !integer(channel, 1, 16) ||
    !integer(number, 0, type === 'bend' ? 0 : type === 'cc' ? 119 : 127) ||
    typeof invert !== 'boolean' ||
    typeof pickup !== 'boolean' ||
    !Number.isFinite(sensitivity) ||
    sensitivity < 0.05 ||
    sensitivity > 8 ||
    !midiModes(type, kind, number).includes(mode)
  )
    throw Error('This MIDI message cannot drive the selected control.')
  return { id, type, channel, number, mode, invert, pickup, sensitivity }
}
const key = (m, offset = 0) => [m.type, m.channel, m.number + offset].join(':')
const keys = (m) => (m.mode === 'cc14' ? [key(m), key(m, 32)] : [key(m)])
const relative = (mode, v) =>
  mode === 'offset' ? v - 64 : mode === 'sign' ? (v & 64 ? -(v & 63) : v) : v < 64 ? v : v - 128
export function messageLabel(m) {
  if (!m) return ''
  const n =
    m.type === 'note'
      ? 'Note ' + m.number
      : m.type === 'bend'
        ? 'Pitch bend'
        : 'CC ' + m.number + (m.mode === 'cc14' ? ' + ' + (m.number + 32) : '')
  return 'Ch ' + m.channel + ' · ' + n
}

export function createMidi({
  engine,
  getParts,
  isPlaying = () => true,
  changed = () => {},
  notify = () => {},
  onState = () => {},
  onInput = () => {},
  onMap = () => {},
  navigator: host = globalThis.navigator,
}) {
  const part = (id) => getParts()?.find((p) => p.id === id)
  let access = null,
    input = null,
    connecting = false,
    epoch = 0,
    learning = null,
    pending = null
  let map = new Map(),
    lookup = new Map()
  const motion = new Map()
  const supported = typeof host?.requestMIDIAccess === 'function'
  const ports = () =>
    Array.from(access?.inputs?.values() || [])
      .filter((p) => p.state !== 'disconnected')
      .map((p, i) => ({ id: p.id, name: p.name || 'MIDI input ' + (i + 1) }))
  const save = () => Array.from(map.values(), (r) => ({ ...r }))
  const binding = (id) => (map.has(id) ? { ...map.get(id) } : null)
  function reset() {
    for (const [id, state] of motion)
      if (state.held) {
        engine.hold(state.role, false)
        changed(id, state.role)
      }
    motion.clear()
    pending = null
  }
  function apply(rows, persist = true) {
    const next = new Map(),
      routes = new Map()
    for (const row of rows) {
      const value = validateBinding(row, controlKind(part(row?.id)))
      if (next.has(value.id) || keys(value).some((k) => routes.has(k)))
        throw Error('A control or message is assigned twice.')
      next.set(value.id, value)
      for (const code of keys(value)) routes.set(code, value)
    }
    map = next
    lookup = routes
    learning = null
    reset()
    if (persist) onMap(save())
    onState()
  }
  function load(rows) {
    if (!Array.isArray(rows) || rows.length > 1024) throw Error('Choose a saved MIDI map.')
    apply(rows, false)
  }
  function assign(id, source) {
    const kind = controlKind(part(id))
    const mode = source?.mode ?? midiModes(source?.type, kind, source?.number)[0]
    const m = validateBinding({ ...source, id, mode }, kind)
    const clashes = new Set(
      keys(m)
        .map((k) => lookup.get(k)?.id)
        .filter((v) => v && id !== v),
    )
    apply([...save().filter((row) => row.id !== id && !clashes.has(row.id)), m])
    return [...clashes]
  }
  function configure(id, patch) {
    const current = binding(id)
    if (!current || Object.keys(patch).some((k) => !configFields.includes(k)))
      throw Error('Choose a mapped control.')
    return assign(id, { ...current, ...patch })
  }
  function cancel() {
    learning = null
    onState()
  }
  function learn(id) {
    if (!input) throw Error('Connect a MIDI input first.')
    if (!controlKind(part(id))) throw Error('Choose a control with a playback function.')
    learning = id
    reset()
    onState()
  }
  const clear = (id) => apply(save().filter((p) => p.id !== id))
  const clearAll = () => apply([])
  function useValue(m, state, role, event) {
    let value
    if (relativeModes.includes(m.mode)) {
      const distance = relative(m.mode, event.value) * m.sensitivity * (m.invert ? -1 : 1)
      if (!distance) return false
      if (role.endsWith('.jog')) {
        // Default calibration is 256 encoder steps per full revolution.
        engine.turn(sideOf(role), (Math.PI * 2 * distance) / 256)
        return true
      }
      value = clamp(engine.value(role) + distance / 127)
    } else {
      if (m.mode === 'cc14') {
        state[event.number === m.number ? 'hi' : 'lo'] = event.value
        if (state.hi === undefined || state.lo === undefined) return false
        value = standard((state.hi << 7) + state.lo, 8192)
      } else value = standard(event.value, event.type === 'bend' ? 8192 : 64)
      if (m.invert) value = 1 - value
      if (m.pickup) {
        const target = engine.value(role)
        if (state.sent !== undefined && Math.abs(state.sent - target) > 0.0001) {
          state.locked = false
          state.last = undefined
        }
        const crossed = state.last !== undefined && (target - state.last) * (target - value) <= 0
        if (!state.locked && !crossed && Math.abs(value - target) > 0.008) {
          state.last = value
          state.sent = target
          return false
        }
        state.locked = true
        state.last = value
        state.sent = value
      }
    }
    return engine.set(role, value) !== false
  }
  function receive(bytes) {
    const event = decodeMidi(bytes)
    if (!event) return false
    const code = key(event),
      m = lookup.get(code)
    onInput(event, m?.id)
    if (learning) {
      const id = learning,
        kind = controlKind(part(id))
      if (!kind) {
        cancel()
        return false
      }
      if (event.type === 'note' && !event.value) return false
      const mode = midiModes(event.type, kind, event.number)[0]
      if (!mode) return false
      const replaced = assign(id, { ...event, mode })
      // A press used for learning is never also a Play or Cue action.
      if ((kind === 'press' || kind === 'paddle' || kind === 'nudge') && event.value) pending = code
      notify(messageLabel(event) + (replaced.length ? ' reassigned' : ' assigned'))
      return false
    }
    if (pending === code) {
      if (!event.value) pending = null
      return false
    }
    if (!m) return false
    if (!isPlaying()) {
      reset()
      return false
    }
    const p = part(m.id),
      kind = controlKind(p)
    if (!midiModes(m.type, kind, m.number).includes(m.mode)) return false
    const role = bankRole(p.role, engine.banks)
    let state = motion.get(m.id)
    if (!state || state.role !== role) {
      // A layer key may have moved the hardware button since note-on.
      // Its note-off must always release the original deck.
      if (state?.held) {
        engine.hold(state.role, false)
        changed(m.id, state.role)
      }
      state = { role }
      motion.set(m.id, state)
    }
    let acted = false
    if (
      m.mode === 'hold' ||
      (m.mode === 'button' &&
        /\.pad_[1-8]$/.test(role) &&
        engine.hold &&
        (state.held || engine.state?.(sideOf(role))?.slip))
    ) {
      const down = !!event.value
      if (down !== !!state.held) {
        state.held = down
        acted = engine.hold(role, down) !== false
      }
    } else if (kind === 'press' || kind === 'paddle' || kind === 'nudge') {
      const down = m.invert ? !event.value : !!event.value
      const trigger = m.mode === 'toggle' ? down !== state.down : down && !state.down
      state.down = down
      if (trigger) acted = engine.press(role) !== false
    } else acted = useValue(m, state, role, event)
    if (acted) changed(m.id, role)
    return acted
  }
  function onMessage(e) {
    if (e.currentTarget !== input) return
    try {
      receive(e.data)
    } catch {
      disconnect()
      notify('MIDI input stopped. Check playback and reconnect.')
    }
  }
  function detach() {
    input?.removeEventListener('midimessage', onMessage)
    input = null
    learning = null
    reset()
  }
  function selectPort(id) {
    const next = access?.inputs?.get(id)
    if (!next || next.state === 'disconnected') throw Error('This MIDI input is disconnected.')
    if (input !== next) {
      detach()
      input = next
      input.addEventListener('midimessage', onMessage)
    }
    onState()
  }
  function refreshPorts() {
    if (input && (input.state === 'disconnected' || access?.inputs?.get(input.id) !== input)) {
      detach()
      notify('MIDI input disconnected. Select an input to resume.')
    }
    onState()
  }
  function disconnect() {
    epoch++
    connecting = false
    access?.removeEventListener('statechange', refreshPorts)
    detach()
    access = null
    onState()
  }
  async function connect() {
    if (!supported) throw Error('Web MIDI is unavailable here. Use a compatible browser on localhost.')
    if (access || connecting) return
    const ticket = ++epoch
    connecting = true
    onState()
    try {
      const a = await host.requestMIDIAccess({ sysex: false })
      if (ticket !== epoch) return
      access = a
      access.addEventListener('statechange', refreshPorts)
      const available = ports()
      if (available.length === 1) selectPort(available[0].id)
    } catch (error) {
      if (ticket !== epoch) return
      disconnect()
      throw Error(
        error?.name === 'NotAllowedError'
          ? 'MIDI access declined. Allow access in browser settings to connect.'
          : 'Could not open Web MIDI. Check browser permissions.',
      )
    } finally {
      if (ticket === epoch) {
        connecting = false
        onState()
      }
    }
  }
  return {
    supported,
    ports,
    connect,
    disconnect,
    selectPort,
    learn,
    cancel,
    assign,
    configure,
    clear,
    clearAll,
    save,
    load,
    binding,
    describe: (id) => messageLabel(binding(id)),
    reset,
    get connected() {
      return !!access
    },
    get connecting() {
      return connecting
    },
    get portId() {
      return input?.id ?? ''
    },
    get listening() {
      return learning
    },
  }
}
