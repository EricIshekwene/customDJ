import { OUTPUTS, trimDb } from '../web/monitor.js'

const tag = (s) => ({ L: 'A', R: 'B', C: 'C', D: 'D' })[s]
const style = `
dialog.dj-monitor{width:min(94%,660px);max-height:90dvh;padding:22px;color:inherit}
.dj-monitor h2{font-size:22px;letter-spacing:-.65px;flex:1}
.dj-monitor button,.dj-monitor select{border:1px solid var(--border);font-size:13px;border-radius:8px;padding:8px 10px}
.dj-monitor select{width:100%;background:white;color:inherit}
.dj-monitor button[aria-pressed=true]{background:#2854dd;border-color:#2854dd;color:white}
.dj-monitor .mo-line{display:flex;align-items:center;gap:10px}
.dj-monitor label{font-weight:510;margin:0;display:grid;gap:8px;font-size:13px}
.dj-monitor .mo-dest{margin-top:15px;grid-template-columns:1fr 2fr}
.dj-monitor .mo-info{margin:10px 0 14px;font-size:13px;line-height:1.45;color:var(--sub)}
.dj-monitor .mo-pair{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:14px 0;border-top:1px solid var(--border)}
.dj-monitor .mo-pair label{grid-template-columns:1fr auto}
.dj-monitor .mo-pair input,.dj-monitor .mo-fade input{grid-column:1/-1;width:100%;margin:0}
.dj-monitor .mo-list{margin:8px 0 14px;display:grid;gap:8px}
.dj-monitor .mo-channel{display:grid;grid-template-columns:24px minmax(76px,1.3fr) 55px minmax(50px,1fr) 55px 54px;align-items:center;column-gap:8px}
.dj-monitor .mo-channel input{width:100%;min-width:0;margin:0}
.dj-monitor .mo-channel b{font-size:14px}
.dj-monitor .mo-meter{position:relative;overflow:hidden;height:7px;background:#e5eaf1;border-radius:3px;min-width:0}
.dj-monitor .mo-meter i{display:block;height:100%;width:100%;background:linear-gradient(to right,#0c9374 0 76%,#e0a342 76% 94%,#df3c4d 94%);clip-path:inset(0 100% 0 0)}
.dj-monitor .mo-meter span{position:absolute;top:0;bottom:0;width:2px;background:#4d5b73}
.dj-monitor output{font:11px ui-monospace,monospace;text-align:right;color:#46536b;font-variant-numeric:tabular-nums}
.dj-monitor .mo-fade{display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:8px;margin-bottom:11px}
.dj-monitor h3{font-size:13px;margin:14px 0 8px}
.dj-monitor .mo-stereo{display:grid;grid-template-columns:1fr 54px;gap:7px;align-items:center;padding-top:6px}
.dj-monitor .mo-ch-label{font-size:11px;color:var(--sub);font-weight:550}
.dj-monitor [hidden]{display:none!important}
.dj-monitor [data-over=true]{color:#c02736}
button.dj-monitor-open{border:1px solid var(--border);padding:10px 12px;font-size:13px;width:100%;justify-content:space-between;margin-top:12px}
.dj-monitor-open small{color:var(--blue)}
@media(max-width:530px){dialog.dj-monitor{padding:16px}.dj-monitor .mo-channel{grid-template-columns:16px minmax(55px,1fr) 44px minmax(35px,1fr) 46px;gap:6px}.dj-monitor .mo-channel [data-peak]{display:none}.dj-monitor .mo-stereo{grid-template-columns:1fr}.dj-monitor .mo-stereo output{display:none}.dj-monitor .mo-dest{grid-template-columns:1fr}}
`
const field = (name, title) =>
  `<label>${title}<output data-read="${name}"></output><input type="range" min="0" max="1" step=".005" data-input="${name}"></label>`
const meter = '<div class="mo-meter"><i></i><span></span></div><output data-peak></output>'
const stereo = (key) => `<div><b>${key}</b><div class="mo-stereo">${meter}${meter}</div></div>`
const template = `
 <div class="mo-line"><h2 id="mo-title">Cue and levels</h2><button data-close>Done</button></div>
 <label class="mo-dest">Audio output<select data-output>${Object.entries(OUTPUTS)
   .map(([id, name]) => '<option value="' + id + '">' + name + '</option>')
   .join('')}</select></label>
 <div class="mo-info" data-help role="status"></div>
 <div class="mo-pair">${stereo('Master')}${stereo('Headphones')}</div>
 <div class="mo-line"><button data-pfl>Channel cue</button><button data-blend>Channel blend</button><button data-master>Master cue</button></div>
 <div class="mo-list"></div>
 <div class="mo-fade" hidden><span data-wings></span><output data-read="cue_crossfader"></output><input aria-label="Channel blend" type="range" min="0" max="1" step=".005" data-input="cue_crossfader"></div>
 <div class="mo-pair">${field('cue_mix', 'Cue / master')}${field('cue_level', 'Headphone level')}</div>
 <div class="mo-info">Cue taps the signal before the channel fader. The meters show RMS with a peak marker in dBFS. Double-click a trim slider to return to 0 dB.</div>
`
const tips = {
  main: 'Only the stereo master reaches your speakers. Use Headphones to audition a cue on this same output.',
  phones:
    'This output now plays the headphone mix instead of the master. Select a channel and blend in the master as needed.',
  split:
    'Left plays mono cue. Right plays mono master. Use a splitter for separate feeds. The cue / master blend is bypassed.',
  four: 'Channels 1 and 2 carry stereo master. Channels 3 and 4 carry stereo headphones. Verify the interface routing before playing.',
}
const setText = (element, value) => {
  if (element.textContent !== value) element.textContent = value
}
const press = (element, toggled) => {
  if (element.getAttribute('aria-pressed') !== String(toggled))
    element.setAttribute('aria-pressed', String(toggled))
}
const decibels = (n) => (Number.isFinite(n) ? (n > 0 ? '+' : '') + n.toFixed(1) : '−∞')
const percent = (x) => Math.round(x * 100) + '%'
const refreshMeter = (node, m) => {
  const read = node.nextElementSibling
  node.firstElementChild.style.clipPath = 'inset(0 ' + percent(1 - m.level) + ' 0 0)'
  const x = Math.max(0, Math.min(1, (m.peak + 54) / 54))
  node.lastElementChild.style.left = 'calc(' + percent(x) + ' - 2px)'
  node.lastElementChild.hidden = x === 0
  setText(read, decibels(m.peak))
  read.dataset.over = String(m.peak >= 0)
}

export function createMonitorEditor({ engine, changed = () => {}, notify = () => {} }) {
  const dialog = document.createElement('dialog')
  dialog.className = 'dj-monitor'
  dialog.setAttribute('aria-labelledby', 'mo-title')
  dialog.innerHTML = '<style>' + style + '</style>' + template
  document.body.append(dialog)
  const get = (s) => dialog.querySelector(s)
  const list = get('.mo-list'),
    selector = get('[data-output]'),
    help = get('[data-help]')
  const pfl = get('[data-pfl]'),
    blend = get('[data-blend]'),
    master = get('[data-master]')
  const stereoNodes = Array.from(dialog.querySelectorAll('.mo-stereo .mo-meter'))
  const details = get('.mo-fade')
  list.innerHTML =
    '<div class="mo-channel mo-ch-label"><span></span><span>Trim</span><span>dB</span><span>Input</span><span data-peak>Peak</span><span>Cue</span></div>'
  const selectCue = (id) => {
    engine.press('mixer.' + id)
    changed()
    update()
  }
  const rows = engine.sides.map((s, i) => {
    const row = document.createElement('div')
    row.className = 'mo-channel'
    row.innerHTML = `<b>${tag(s)}</b><input aria-label="Channel ${tag(s)} trim" type="range" min="0" max="1" step=".005"><output></output>${meter}<button aria-label="Cue channel ${tag(s)}">Cue</button>`
    list.append(row)
    const slider = row.querySelector('input'),
      button = row.querySelector('button'),
      role = 'mixer.ch' + (i + 1) + '_level'
    slider.oninput = () => {
      engine.set(role, slider.valueAsNumber)
      changed()
      update()
    }
    slider.ondblclick = () => {
      engine.set(role, 0.5)
      changed()
      update()
    }
    button.onclick = () => selectCue('cue_ch' + (i + 1))
    return {
      slider,
      button,
      role,
      value: row.querySelector('output'),
      meter: row.querySelector('.mo-meter'),
    }
  })
  const controls = Array.from(dialog.querySelectorAll('[data-input]')).map((slider) => {
    const key = slider.dataset.input,
      role = 'mixer.' + key,
      read = get('[data-read="' + key + '"]')
    slider.oninput = () => {
      engine.set(role, slider.valueAsNumber)
      changed()
      update()
    }
    return { slider, role, read, key }
  })
  const openButton = document.createElement('button')
  openButton.className = 'dj-monitor-open'
  openButton.innerHTML = 'Cue and levels <small></small>'
  const badge = openButton.querySelector('small')
  const four = selector.querySelector('[value=four]')
  let meterAt = 0
  function update() {
    const state = engine.monitorState()
    setText(badge, OUTPUTS[state.mode])
    if (!dialog.open) return
    if (selector.value !== state.mode) selector.value = state.mode
    four.disabled = !state.canFour
    setText(
      help,
      tips[state.mode] +
        (!state.canFour ? ' Four-channel output is unavailable on this connection.' : ''),
    )
    press(pfl, !state.blend)
    press(blend, state.blend)
    press(master, state.master)
    details.hidden = !state.blend
    setText(get('[data-wings]'), 'Blend ' + tag(state.left) + ' / ' + tag(state.right))
    for (const [i, r] of rows.entries()) {
      const v = engine.value(r.role),
        db = trimDb(v)
      if (Math.abs(r.slider.valueAsNumber - v) > 0.0025) r.slider.value = String(v)
      setText(r.value, decibels(db))
      r.slider.setAttribute('aria-valuetext', decibels(db) + ' dB')
      press(r.button, !state.blend && state.selected[i])
    }
    for (const { slider, role, read, key } of controls) {
      const v = engine.value(role)
      if (Math.abs(slider.valueAsNumber - v) > 0.0025) slider.value = String(v)
      const mixed = key === 'cue_mix',
        disabled = mixed && state.split
      slider.disabled = disabled
      setText(read, disabled ? 'Off' : mixed ? percent(v) + ' master' : percent(v))
    }
    if (performance.now() - meterAt > 40) {
      meterAt = performance.now()
      const meters = engine.monitorMeters()
      rows.forEach((r, i) => refreshMeter(r.meter, meters.channels[i]))
      ;[...meters.main, ...meters.phones].forEach((m, i) => refreshMeter(stereoNodes[i], m))
    }
  }
  selector.onchange = () => {
    if (!engine.setOutput(selector.value)) notify('This output configuration is unavailable.')
    changed()
    update()
  }
  master.onclick = () => selectCue('master_cue')
  for (const [button, state] of [
    [blend, true],
    [pfl, false],
  ])
    button.onclick = () => {
      engine.setCueBlend(state)
      changed()
      update()
    }
  get('[data-close]').onclick = () => dialog.close()
  dialog.addEventListener('keydown', (event) => event.stopPropagation())
  dialog.addEventListener('click', (e) => {
    if (e.target !== dialog) return
    const r = dialog.getBoundingClientRect()
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)
      dialog.close()
  })
  function open() {
    if (!dialog.open) dialog.showModal()
    meterAt = -Infinity
    update()
  }
  openButton.onclick = open
  update()
  return {
    button: openButton,
    open,
    update,
    close: () => dialog.close(),
    destroy() {
      openButton.remove()
      dialog.remove()
    },
  }
}
