// The optional MIDI panel is self-contained. It creates a local profile only
// when a control is assigned. No device names, IDs or MIDI traces are stored.
import { roles } from '../lab/project.js'
import { createMidi, controlKind, midiModes, messageLabel } from './midi.js'

const styles = `
dialog.dj-midi{width:min(94%,650px);max-height:90dvh;padding:22px;color:#15181e}
.dj-midi .mi-line{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.dj-midi .mi-row{display:grid;gap:12px;grid-template-columns:1fr auto;align-items:end}
.dj-midi h2{flex:1;margin:0;font-size:22px;letter-spacing:-.5px}
.dj-midi .mi-caption{display:block;font-size:12px;color:var(--sub);margin:4px 0;line-height:1.55}
.dj-midi section{padding:16px 0;border-bottom:1px solid var(--border)}
.dj-midi .mi-title{font-size:13px;font-weight:600;display:block;margin-bottom:8px}
.dj-midi button{font-size:13px;white-space:nowrap;border:1px solid var(--border)}
.dj-midi .mi-accent{background:var(--blue);color:white;border-color:transparent}
.dj-midi .mi-action{color:var(--blue);font-size:13px}
.dj-midi select,.dj-midi input:not([type=checkbox]){border:1px solid #d6dbe4;border-radius:8px;height:36px;color:#1e293b;padding:0 9px;background:white;width:100%;font-size:13px}
.dj-midi .mi-hardware{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:11px}
.dj-midi .mi-live{height:4px;border-radius:2px;background:#e5e9ef;margin:9px 0 5px;overflow:hidden}
.dj-midi .mi-live i{display:block;background:#2e62db;height:100%;transform-origin:0;transform:scaleX(0)}
.dj-midi .mi-info{padding:12px 14px;background:var(--bg);border-radius:10px;margin-top:12px;display:flex;align-items:center;gap:9px;flex-wrap:wrap}
.dj-midi .mi-info strong{font:600 13px/1.6 ui-monospace,monospace;flex:1}
.dj-midi label{display:block;margin:0;font-size:12px;color:var(--sub)}
.dj-midi label :is(input,select):not([type=checkbox]){display:block;margin-top:5px;color:#182233}
.dj-midi input[type=checkbox]{margin:0 5px 0 0;width:14px;height:14px;vertical-align:-2px;accent-color:var(--blue)}
.dj-midi .mi-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;align-items:end;margin-top:12px}
.dj-midi .mi-manual{display:grid;grid-template-columns:1.4fr .9fr .9fr auto;gap:8px;align-items:end;margin-top:9px}
.dj-midi summary{cursor:pointer;font-size:13px;font-weight:530;margin:14px 0 4px}
.dj-midi .mi-footer{display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding-top:15px}
.dj-midi .mi-footer span{flex:1 0 120px}
.dj-midi .mi-note{color:#2452bd;font-size:13px;line-height:1.4;margin-top:12px;min-height:18px}
.dj-midi .mi-go{display:flex;gap:8px;align-items:center;margin-top:10px}
.dj-midi .mi-go span{flex:1}
.dj-midi [hidden]{display:none!important}
@media (max-width:520px){
 dialog.dj-midi{padding:16px}
 .dj-midi .mi-manual{grid-template-columns:1fr 1fr}
 .dj-midi .mi-row,.dj-midi .mi-grid{grid-template-columns:1fr}
 .dj-midi .mi-row button{width:100%}
}
`
const template = `
<div class="mi-line"><h2 id="dj-midi-title">MIDI mapping</h2><button data-id="done">Done</button></div>
<span class="mi-caption">Use a hardware controller to play this design. Input only.</span>
<section>
  <span class="mi-title">MIDI input</span>
  <div class="mi-hardware">
   <select data-id="input" aria-label="MIDI input"></select>
   <button class="mi-accent" data-id="connect">Connect MIDI</button>
  </div>
  <div class="mi-live" aria-hidden="true"><i data-id="level"></i></div>
  <span data-id="activity" class="mi-caption"></span>
</section>
<section>
  <div class="mi-line"><span class="mi-title" style="flex:1">Virtual control</span><label><input type="checkbox" data-id="mapped">Mapped only</label></div>
  <div class="mi-row" style="margin-top:6px">
    <select data-id="control" aria-label="Virtual control"></select>
    <button data-id="learn" class="mi-accent">Learn</button>
  </div>
  <div class="mi-go"><span data-id="hint" class="mi-caption"></span></div>
  <div data-id="config" hidden>
   <div class="mi-info"><strong data-id="summary"></strong><button data-id="clear">Clear mapping</button></div>
   <div class="mi-grid">
     <label>Response<select data-id="mode"></select></label>
     <label data-id="gainWrap">Sensitivity<select data-id="gain"></select></label>
     <label data-id="pickupWrap" title="Wait until the physical position crosses the virtual setting."><input type="checkbox" data-id="pickup">Wait for matching position</label>
     <label data-id="invertWrap"><input type="checkbox" data-id="invert">Reverse direction</label>
   </div>
  </div>
  <details data-id="details">
   <summary>Assign a message manually</summary>
   <div class="mi-manual">
    <label>Message<select data-id="type"></select></label>
    <label>Channel<input data-id="channel" type="number" min="1" max="16" value="1"></label>
    <label>Number<input data-id="number" type="number" min="0" max="127" value="0"></label>
    <button data-id="assign" class="mi-action">Assign</button>
   </div>
   <span class="mi-caption">Each message controls one part. A new assignment replaces its previous destination.</span>
  </details>
  <div role="status" data-id="status" class="mi-note"></div>
</section>
<div class="mi-footer"><span data-id="total" class="mi-caption"></span><button data-id="undo" hidden>Undo</button><button data-id="reset">Clear all</button></div>
<span class="mi-caption">Mappings stay in this browser. Hardware controls take effect in Play.</span>
`
const labels = {
  button: 'Trigger on press',
  hold: 'Hold while pressed',
  toggle: 'Alternating switch',
  absolute: 'Absolute position',
  cc14: '14-bit CC pair',
  relative: 'Relative · 1 / 127',
  offset: 'Relative · 65 / 63',
  sign: 'Relative · 1 / 65',
}
const activeRows = (parts) => parts.filter(controlKind)
const makeOption = (value, text) => new Option(text, value)
const storagePrefix = 'customdj.v3.midi.'
export function createMidiEditor({
  engine,
  getParts,
  isPlaying = () => true,
  changed,
  notify = () => {},
  designKey,
  navigator,
}) {
  const dialog = document.createElement('dialog')
  dialog.className = 'dj-midi'
  dialog.setAttribute('aria-labelledby', 'dj-midi-title')
  dialog.innerHTML = '<style>' + styles + '</style>' + template
  document.body.append(dialog)
  const ui = Object.fromEntries(
    Array.from(dialog.querySelectorAll('[data-id]'), (el) => [el.dataset.id, el]),
  )
  let selected = '',
    scope = null,
    undo = null,
    last = [],
    visible = [],
    destroyed = false
  const selectedPart = () => visible.find((p) => p.id === selected)
  const status = (text) => {
    ui.status.textContent = text
  }
  function message(text) {
    if (dialog.open) status(text)
    else notify(text)
  }
  function save(rows) {
    if (scope === null) return
    undo = last
    last = rows
    try {
      if (rows.length) localStorage.setItem(scope, JSON.stringify(rows))
      else localStorage.removeItem(scope)
    } catch {
      message('This mapping is active for the session. Browser storage is unavailable.')
    }
  }
  function signal(event, id) {
    if (!dialog.open) return
    const p = id ? getParts().find((x) => x.id === id) : null
    ui.activity.textContent =
      messageLabel(event) + ' · ' + event.value + (p ? ' → ' + roles[p.role] : '')
    ui.level.style.transform = 'scaleX(' + event.value / (event.type === 'bend' ? 16383 : 127) + ')'
  }
  const midi = createMidi({
    engine,
    getParts,
    isPlaying,
    changed,
    notify: message,
    onInput: signal,
    onMap: save,
    onState: render,
    navigator,
  })
  function refresh() {
    const parts = getParts() || []
    const next =
      storagePrefix +
      (designKey?.() ??
        JSON.stringify(parts.map((p) => [p.id, p.original?.device ?? p.device, p.original?.id ?? p.id])))
    const different = next !== scope
    scope = next
    let rows = last
    if (different) {
      undo = null
      try {
        rows = JSON.parse(localStorage.getItem(scope) || '[]')
      } catch {
        rows = []
      }
    }
    if (!Array.isArray(rows)) rows = []
    const kinds = new Map(activeRows(parts).map((p) => [p.id, controlKind(p)]))
    last = rows.filter(
      (m) => m && kinds.has(m.id) && midiModes(m.type, kinds.get(m.id), m.number).includes(m.mode),
    )
    try {
      midi.load(last)
    } catch {
      last = []
      midi.load(last)
    }
  }
  function updateManual() {
    const t = ui.type.value
    ui.number.disabled = t === 'bend'
    ui.number.max = t === 'cc' ? '119' : '127'
    if (t === 'bend') ui.number.value = '0'
  }
  function render() {
    if (!dialog.open || destroyed) return
    const connected = midi.connected,
      ports = midi.ports(),
      ready = !!midi.portId
    ui.connect.textContent = midi.connecting ? 'Connecting…' : connected ? 'Disconnect' : 'Connect MIDI'
    ui.connect.disabled = !midi.supported || midi.connecting
    ui.connect.classList.toggle('mi-accent', !connected)
    const placeholder = !connected
      ? 'Not connected'
      : ports.length
        ? 'Select MIDI input'
        : 'No MIDI inputs found'
    ui.input.replaceChildren(makeOption('', placeholder), ...ports.map((p) => makeOption(p.id, p.name)))
    ui.input.firstElementChild.disabled = true
    ui.input.disabled = !ports.length
    ui.input.value = midi.portId
    if (!ready) {
      ui.level.style.transform = 'scaleX(0)'
      ui.activity.textContent = !midi.supported
        ? 'Web MIDI is unavailable. Use a compatible browser on localhost.'
        : connected
          ? 'Attach a controller and select its input.'
          : 'Connect to listen for notes, control changes and pitch bend.'
    } else ui.activity.textContent = 'Connected. Move a hardware control to see its message.'
    visible = activeRows(getParts() || []).filter((p) => !ui.mapped.checked || midi.binding(p.id))
    if (!selectedPart()) selected = visible[0]?.id || ''
    const p = selectedPart(),
      kind = controlKind(p),
      row = midi.binding(selected)
    ui.control.replaceChildren(
      ...(p
        ? visible.map((q) =>
            makeOption(
              q.id,
              (midi.binding(q.id) ? '✓  ' : '') +
                roles[q.role] +
                ' · ' +
                (q.name || q.id) +
                ' · ' +
                q.id,
            ),
          )
        : [makeOption('', 'No available controls')]),
    )
    ui.control.value = selected
    ui.control.disabled = !p
    ui.learn.disabled = !ready || !p
    ui.learn.textContent = midi.listening ? 'Cancel learn' : 'Learn'
    ui.hint.textContent = !p
      ? ui.mapped.checked
        ? 'Show all controls to add a mapping.'
        : 'Assign a playback function in Design first.'
      : midi.listening
        ? kind === 'press' || kind === 'paddle' || kind === 'nudge'
          ? 'Press the matching hardware button.'
          : kind === 'jog'
            ? 'Turn the hardware jog wheel.'
            : 'Move a hardware knob or fader.'
        : kind === 'jog'
          ? 'Learn a relative encoder. Choose the response matching its step values.'
          : kind === 'press' || kind === 'paddle' || kind === 'nudge'
            ? kind === 'nudge'
              ? p.role.endsWith('.slip_reverse')
                ? 'Hold for up to eight beats in reverse, or choose Button for a single beat.'
                : 'Learn a note or CC. Hold to bend until release, or choose Button for a brief nudge.'
              : 'Learn a note or CC button. Paddles can latch or follow a held button.'
            : 'Learn a CC or pitch bend message. Relative and 14-bit modes are available after learning.'
    ui.config.hidden = !row
    ui.details.hidden = !p
    if (row) {
      ui.summary.textContent = messageLabel(row)
      const modes = midiModes(row.type, kind, row.number)
      ui.mode.replaceChildren(...modes.map((k) => makeOption(k, labels[k])))
      ui.mode.value = row.mode
      ui.mode.disabled = modes.length === 1
      const abs = ['absolute', 'cc14'].includes(row.mode)
      ui.pickupWrap.hidden = !abs
      ui.gainWrap.hidden = abs || kind === 'press' || kind === 'paddle' || kind === 'nudge'
      ui.invertWrap.hidden = kind === 'press' || kind === 'paddle' || kind === 'nudge'
      ui.gain.replaceChildren(...[0.25, 0.5, 1, 2, 4, 8].map((v) => makeOption(String(v), v + '×')))
      ui.gain.value = String(row.sensitivity)
      ui.invert.checked = row.invert
      ui.pickup.checked = row.pickup
    }
    ui.type.replaceChildren(
      ...Object.entries({ note: 'Note', cc: 'CC', bend: 'Pitch bend' })
        .filter(([type]) => midiModes(type, kind, 0).length)
        .map(([k, v]) => makeOption(k, v)),
    )
    if (row) {
      ui.type.value = row.type
      ui.channel.value = String(row.channel)
      ui.number.value = String(row.number)
    }
    updateManual()
    ui.undo.hidden = !undo
    ui.total.textContent = last.length + ' mapped'
    ui.reset.disabled = !last.length
  }
  function safe(fn) {
    return async () => {
      try {
        await fn()
      } catch (e) {
        message(e.message)
      }
    }
  }
  ui.connect.onclick = safe(async () => {
    status('')
    if (midi.connected) {
      midi.disconnect()
      return
    }
    await midi.connect()
  })
  ui.input.onchange = safe(() => midi.selectPort(ui.input.value))
  ui.control.onchange = () => {
    selected = ui.control.value
    status('')
    midi.cancel()
  }
  ui.mapped.onchange = () => {
    status('')
    midi.cancel()
  }
  ui.learn.onclick = safe(() => {
    status('')
    if (midi.listening) midi.cancel()
    else midi.learn(selected)
  })
  ui.type.onchange = updateManual
  ui.assign.onclick = safe(() => {
    const replaced = midi.assign(selected, {
      type: ui.type.value,
      channel: ui.channel.valueAsNumber,
      number: ui.number.valueAsNumber,
    })
    status(replaced.length ? 'Message moved to the selected control.' : 'Message assigned.')
  })
  for (const [id, key] of [
    ['mode', 'mode'],
    ['invert', 'invert'],
    ['pickup', 'pickup'],
    ['gain', 'sensitivity'],
  ])
    ui[id].onchange = safe(() => {
      const element = ui[id]
      const value =
        id === 'gain' ? Number(element.value) : id === 'mode' ? element.value : element.checked
      const replaced = midi.configure(selected, { [key]: value })
      status(replaced.length ? 'The second CC was reassigned to this pair.' : 'Response updated.')
    })
  ui.clear.onclick = () => {
    midi.clear(selected)
    status('Mapping cleared.')
  }
  ui.reset.onclick = () => {
    midi.clearAll()
    status('All mappings cleared.')
  }
  ui.undo.onclick = safe(() => {
    if (!undo) return
    const before = undo
    midi.load(before)
    save(before)
    undo = null
    render()
    status('Previous mappings restored.')
  })
  const close = () => {
    midi.cancel()
    dialog.close()
  }
  ui.done.onclick = close
  dialog.addEventListener('cancel', () => midi.cancel())
  dialog.addEventListener('click', (e) => {
    if (e.target !== dialog) return
    const r = dialog.getBoundingClientRect()
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) close()
  })
  dialog.addEventListener('keydown', (e) => e.stopPropagation())
  function open(id) {
    if (destroyed) return
    selected = id || selected
    ui.mapped.checked = false
    ui.details.open = false
    status('')
    refresh()
    if (!dialog.open) dialog.showModal()
    render()
  }
  return {
    open,
    close,
    refresh,
    midi,
    destroy() {
      destroyed = true
      midi.disconnect()
      dialog.remove()
    },
  }
}
