import { BEATS, COLOR_FX, MAIN_FX, beatName } from './effects.js'

const cues = ['#ff6077', '#ffc35a', '#6fa2ff', '#ffde58', '#42e696', '#bd92ff', '#61dffb', '#f091fc']
const text = (node, value) => {
  if (node.textContent !== value) node.textContent = value
}
const choice = (node, value) => {
  if (node.value !== String(value)) node.value = String(value)
}
const pressed = (node, v) => {
  if (node.getAttribute('aria-pressed') !== String(v)) node.setAttribute('aria-pressed', String(v))
}
const options = (items) =>
  items.map((name, i) => '<option value="' + i + '">' + name + '</option>').join('')
function shell(where, title) {
  const panel = document.createElement('details')
  panel.className = 'dj-live'
  panel.innerHTML = '<summary>' + title + '<small></small></summary>'
  where.append(panel)
  return panel
}
function installStyles() {
  if (document.getElementById('dj-live-style')) return
  const css = document.createElement('style')
  css.id = 'dj-live-style'
  css.textContent = `
 .dj-live{margin:10px 0 0;font-size:13px;color:inherit}
 .dj-live summary{cursor:pointer;font-weight:570;padding:4px 0}
 .dj-live summary small{float:right;font-weight:450;color:var(--sub);font-size:12px}
 .dj-live summary:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
 .dj-live .djr{display:flex;align-items:center;gap:6px;margin-top:8px}
 .dj-live .djr>*{min-width:0;flex:1}
 .dj-live .djr span{flex:0 0 75px}
 .dj-live button,.dj-live select{width:100%;border:1px solid var(--border);border-radius:7px;padding:6px 4px;font:inherit;color:inherit;background:transparent}
 .dj-live button[aria-pressed=true]{background:var(--blue);border-color:var(--blue);color:white}
 .dj-live .dj-pad{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px;margin-top:8px}
 .dj-live .dj-pad button{border-top-width:3px;font:500 11px ui-monospace,monospace;white-space:nowrap;display:block;text-align:center}
 .dj-live .dj-pad button b{display:block;font:600 12px system-ui;margin-bottom:4px}
 .dj-live .dj-help{font-size:12px;line-height:1.45;color:var(--sub);margin-top:9px}
 #playPanel .dj-fx{padding:9px 0;border-bottom:1px solid var(--border)}
 .dj-live input[type=range]{margin:0;width:100%}`
  document.head.append(css)
}

export function addCueControls(deck, side, label, engine, changed, toast) {
  installStyles()
  const el = shell(deck, 'Cues and loops')
  const summary = el.querySelector('small')
  el.insertAdjacentHTML(
    'beforeend',
    `<div class="djr"><button data-action="hot_cue">Hot cue</button><button data-action="beat_jump_mode">Beat jump</button></div>
    <div class="djr"><button data-action="page_back" aria-label="Previous pad page">A–H</button><button data-action="page_fwd" aria-label="Next pad page">I–P</button><select aria-label="${label} hot cue action"><option>Trigger</option><option>Store</option><option>Clear</option></select></div>
    <div class="dj-pad"></div>
    <div class="dj-help" data-pad-help></div>
    <div class="djr"><button data-action="loop_in">In</button><button data-action="loop_out">Out</button><button data-action="loop_on">Loop</button></div>
    <div class="djr"><button data-action="slip">Slip</button><button data-action="quantize">Quantize</button></div>
    <div class="dj-help" data-memory></div>
    <div class="djr"><button data-action="call_back" aria-label="Previous memory">‹</button><button data-action="store">Save</button><button data-action="remove">Clear</button><button data-action="call_fwd" aria-label="Next memory">›</button></div>`,
  )
  const mode = el.querySelector('select')
  const prefix = { L: 'deck_left.', R: 'deck_right.', C: 'deck_c.', D: 'deck_d.' }[side]
  const memory = el.querySelector('[data-memory]')
  const help = el.querySelector('[data-pad-help]')
  const actions = [...el.querySelectorAll('[data-action]')]
  for (const btn of actions) {
    btn.type = 'button'
    btn.onclick = () => {
      const key = btn.dataset.action
      if (key === 'store' || key === 'remove') {
        const storing = key === 'store'
        const ok = storing ? engine.storeMemory(side) : engine.deleteMemory(side)
        toast(
          ok
            ? storing
              ? 'Cue or loop saved'
              : 'Memory cleared'
            : storing
              ? 'This track has 10 memories. Clear one to add another.'
              : 'Recall a memory first.',
        )
      } else engine.press(prefix + key)
      mode.selectedIndex = 0
      changed()
    }
  }
  const pads = Array.from({ length: 8 }, (_, i) => {
    const n = i + 1
    const btn = document.createElement('button')
    btn.type = 'button'
    btn.innerHTML = '<b>' + n + '</b><span></span>'
    btn.onclick = (e) => {
      if (engine.state(side).padMode === 'jump') {
        engine.press(prefix + 'pad_' + n)
        changed()
        return
      }
      const action = e.shiftKey ? (e.altKey ? 'Clear' : 'Store') : mode.value
      if (action === 'Clear') engine.clearHot(side, n)
      else if (action === 'Store') engine.setHot(side, n)
      else engine.pad(side, n)
      mode.selectedIndex = 0
      if (engine.state(side).cuesSaved === false)
        toast('Cue kept for this session. Browser storage is unavailable.')
      changed()
    }
    el.querySelector('.dj-pad').append(btn)
    return { btn, time: btn.querySelector('span') }
  })
  let version = -1,
    active = -1,
    lastId = ''
  return (state) => {
    const jump = state.padMode === 'jump'
    const id = [
      engine.tracks[side].cueId,
      state.padMode,
      state.padLabels?.join(','),
      state.loop,
      state.loopIn,
      state.memoryIndex,
      state.memoryCount,
      state.slip,
      state.quantize,
    ].join('|')
    if (version === state.cueVersion && active === state.hot && id === lastId) return
    version = state.cueVersion
    active = state.hot
    lastId = id
    mode.hidden = jump
    const page = state.cuePage ? 'I–P' : 'A–H'
    text(summary, jump ? 'Beat jump' : page + ' · ' + state.cues.filter(Number.isFinite).length + ' / 8')
    text(
      memory,
      'Cue and loop memory · ' +
        state.memoryCount +
        ' / 10' +
        (state.memoryIndex == null ? '' : ' · #' + (state.memoryIndex + 1)),
    )
    text(
      help,
      jump
        ? 'Jump by the beat count on each pad. Change page to double or halve the steps.'
        : 'An empty pad saves the current position or active loop. Shift-click to replace and Option-Shift-click to clear.',
    )
    for (const btn of actions) {
      const key = btn.dataset.action
      if (key === 'page_back') text(btn, jump ? 'Smaller' : 'A–H')
      if (key === 'page_fwd') text(btn, jump ? 'Larger' : 'I–P')
      if (key === 'loop_in') text(btn, state.loop ? 'Half' : 'In')
      if (key === 'loop_out') text(btn, state.loop ? 'Double' : 'Out')
      if (key === 'loop_on') text(btn, state.loop ? 'Exit' : 'Loop')
      if (key === 'remove') btn.disabled = !state.memoryCount
      if (!['store', 'remove', 'call_back', 'call_fwd'].includes(key))
        pressed(btn, key === 'loop_on' ? state.loop : engine.lit(prefix + key))
    }
    state.cues.forEach((point, i) => {
      const { btn, time } = pads[i]
      const set = Number.isFinite(point)
      const stamp = set
        ? Math.floor(point / 60) + ':' + String(Math.floor(point % 60)).padStart(2, '0')
        : 'Empty'
      const pad = state.padLabels[i]
      text(btn.querySelector('b'), pad)
      text(time, jump ? 'Beat' : state.hotLoopSpans[i] ? '↻ ' + stamp : stamp)
      btn.style.borderTopColor = jump || set ? cues[i] : 'var(--border)'
      btn.title = jump
        ? label + ' · Jump ' + pad + ' beats'
        : label + ' · Cue ' + pad + ' · ' + (set ? point.toFixed(2) + ' s' : 'Empty')
      btn.setAttribute('aria-label', btn.title)
      pressed(btn, !jump && i + 1 === state.hot)
    })
  }
}

export function addFxControls(host, engine, changed) {
  installStyles()
  const el = shell(host.parentNode, 'Effects')
  el.classList.add('dj-fx')
  el.addEventListener('toggle', () => {
    if (el.open) changed()
  })
  host.after(el)
  const channels = engine.sides
    .map((s, i) => '<button data-route="' + (i + 1) + '">' + 'ABCD'[i] + '</button>')
    .join('')
  el.insertAdjacentHTML(
    'beforeend',
    `
   <label class="djr"><span>Main FX</span><select data-main>${options(MAIN_FX)}</select></label>
   <div class="djr"><button data-left>Latch left</button><button data-right>Latch right</button></div>
   <div role="group" aria-label="Route effects to channels" class="djr"><span>Assign</span>${channels}</div>
   <label class="djr"><span>Timing</span><select data-beat>${options(BEATS.map((v) => beatName(v) + (v > 1 ? ' beats' : ' beat')))}</select></label>
   <label class="djr"><span>Depth</span><input type="range" min="0" max="1" step=".01" data-depth></label>
   <label class="djr"><span>Parameter</span><input type="range" min="0" max="1" step=".01" data-parameter></label>
   <label class="djr"><span>Channel FX</span><select data-color>${options(COLOR_FX)}</select></label>
   <div class="dj-help"></div>`,
  )
  const get = (name) => el.querySelector('[data-' + name + ']')
  const main = get('main'),
    color = get('color'),
    beat = get('beat'),
    depth = get('depth'),
    parameter = get('parameter')
  const left = get('left'),
    right = get('right'),
    assign = [...el.querySelectorAll('[data-route]')]
  const help = el.querySelector('.dj-help'),
    summary = el.querySelector('small')
  const press = (role) => {
    engine.press('mixer.' + role)
    changed()
  }
  const set = (role, v) => {
    engine.set('mixer.fx_' + role, v)
    changed()
  }
  main.onchange = () => press('main_fx_' + (main.selectedIndex + 1))
  color.onchange = () => press('chfx_sel_' + (color.selectedIndex + 1))
  beat.onchange = () => set('beat', beat.selectedIndex / (BEATS.length - 1))
  depth.oninput = () => set('depth', Number(depth.value))
  parameter.oninput = () => set('parameter', Number(parameter.value))
  assign.forEach((button, i) => (button.onclick = () => press('fx_assign_ch' + (i + 1))))
  left.onclick = () => press('fx_paddle_left')
  right.onclick = () => press('fx_paddle_right')
  return () => {
    const fx = engine.fxState()
    const live = fx.active.map((on, i) => (on ? 'ABCD'[i] : '')).join('')
    text(summary, fx.name + ' · ' + (live || 'Off'))
    if (el.open) {
      choice(main, fx.number - 1)
      choice(color, fx.colorNumber - 1)
      choice(beat, BEATS.indexOf(fx.beats))
      if (Math.abs(Number(depth.value) - fx.depth) > 0.005) choice(depth, fx.depth)
      if (Math.abs(Number(parameter.value) - fx.parameter) > 0.005) choice(parameter, fx.parameter)
      pressed(left, fx.left)
      pressed(right, fx.right)
      assign.forEach((button, i) => pressed(button, fx.assigned[i]))
      text(
        help,
        fx.help +
          '. Left affects A and C. Right affects B and D. Use the channel filter knobs for Channel FX.',
      )
    }
    return fx.left || fx.right
  }
}
