import { rig, parts, names, paints, finishes } from './rig.js'
import templates from '../model/templates.json'
import { DeckEngine } from './audio.js'
import { decks } from './decks.js'
const $ = (id) => document.getElementById(id)
import outlines from '../model/outlines.json'
const paths = {
  search: 'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0zm-2 5 6 6',
  eye: 'M2 12Q12-3 22 12Q12 27 2 12z M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0',

  stack: 'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
  split: 'M3 4h18v16H3zM12 4v16',
  sliders: 'M3 6h6m4 0h8M3 17h10m4 0h4M9 3h4v6H9zM13 14h4v6h-4z',
  triangle: 'M6 4l13 8-13 8z',
  undo: 'M8 4L3 9l5 5M4 9h10a6 6 0 0 1 0 12',
  redo: 'M16 4l5 5-5 5M20 9H10a6 6 0 0 0 0 12',
  download: 'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
  expand: 'M4 10V4h6m4 0h6v6m0 4v6h-6m-4 0H4v-6',
  fit: 'M3 8V3h5m8 0h5v5m0 8v5h-5m-8 0H3v-5M7 9h10v6H7z',
  close: 'M6 6l12 12M6 18L18 6',
  minus: 'M5 12h14',
  plus: 'M5 12h14M12 5v14',
  right: 'M9 5l7 7-7 7',
  photo: 'M3 4h18v16H3zM3 16l6-6 5 5 3-3 4 4M15 8h1',
}
const icon = (k) => '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + paths[k] + '"/></svg>'
document.querySelectorAll('[data-i]').forEach((i) => (i.outerHTML = icon(i.dataset.i)))
let timer
function toast(msg) {
  clearTimeout(timer)
  $('message').hidden = false
  $('message').textContent = msg
  timer = setTimeout(() => ($('message').hidden = true), 2850)
}
const layouts = {
  LMR: 'Full controller',
  LM: 'Deck A + mixer',
  M: 'Mixer only',
  L: 'Single deck',
  MR: 'Mixer + deck B',
  R: 'Deck B',
  LR: 'Dual decks',
  RML: 'Reversed decks',
  ML: 'Mixer + deck A',
  RM: 'Deck B + mixer',
  RL: 'Reversed dual decks',
}
const defaults = () => ({ version: 1, layout: 'LMR', finish: 'Graphite', swap: {}, paint: {}, bare: [] })
const rotaries = templates.filter((t) => t.type === 'knob' && t.surface === 'top')
function validate(v) {
  const knob = (id) => rotaries.some((t) => t.instances.includes(id))
  if (
    v.version !== 1 ||
    !Object.hasOwn(layouts, v.layout) ||
    !Object.hasOwn(finishes, v.finish) ||
    !Array.isArray(v.bare) ||
    v.bare.some((id) => parts.get(id)?.type !== 'jog_wheel') ||
    Object.entries(v.paint).some(([id, p]) => !parts.has(id) || !Object.hasOwn(paints, p)) ||
    Object.entries(v.swap).some(([k, id]) => !knob(k) || !knob(id))
  )
    throw Error()
  return {
    version: 1,
    layout: v.layout,
    finish: v.finish,
    paint: { ...v.paint },
    swap: { ...v.swap },
    bare: [...v.bare],
  }
}
const key = 'customdj.studio.2',
  undo = [],
  redo = []
let config = defaults(),
  selected,
  live = false,
  view
try {
  const saved = localStorage.getItem(key)
  if (saved) config = validate(JSON.parse(saved))
} catch {}
function press(b, on) {
  b.setAttribute('aria-pressed', String(on))
}
function set(next) {
  const changed = config.layout !== next.layout
  config = next
  if (changed) selected = null
  try {
    localStorage.setItem(key, JSON.stringify(config))
  } catch {
    toast('Local storage unavailable. Export a design to keep it.')
  }
  draw()
}
function edit(fn) {
  const c = structuredClone(config)
  fn(c)
  if (JSON.stringify(config) === JSON.stringify(c)) return
  undo.push(config)
  if (undo.length > 75) undo.shift()
  redo.length = 0
  set(c)
}
function palettes(host, colors, active, onpick) {
  host.replaceChildren()
  for (const [k, col] of Object.entries(colors)) {
    const b = document.createElement('button')
    b.title = k
    b.className = 'swatch'
    b.setAttribute('aria-label', k)
    b.style.setProperty(
      '--paint',
      col || 'conic-gradient(#f96b72,#ecd665,#64e9a7,#549ffa,#c78bf6,#f96b72)',
    )
    press(b, k === active)
    b.onclick = () => onpick(k)
    host.append(b)
  }
}
function layoutSVG(keys) {
  let x = (52 - keys.length * 16) / 2
  let html = '<svg viewBox="0 0 52 28">'
  for (const k of keys) {
    html += '<rect x="' + x + '" y="2" width="15" height="24" rx="1.6"/>'
    html +=
      k === 'M'
        ? [4, 7.5, 11].map((n) => '<path d="M' + (x + n) + ' 7v13m-1 -7h2"/>').join('')
        : '<circle cx="' + (x + 7.5) + '" cy="11" r="5"/><path d="M' + (x + 3) + ' 20h9"/>'
    x += 16
  }
  return html + '</svg>'
}
const labels = (id) =>
  id
    .split('.')[1]
    .replaceAll('_', ' ')
    .replace(/^(\w)/, (s) => s.toUpperCase())
    .replace('Ch', 'Channel ')
    .replace(/\bfx\b/i, 'FX')
    .replace(/\busb\b/i, 'USB')
    .replace(/\brca\b/i, 'RCA')
    .replace(/\b(l|r|a|b)$/, (c) => c.toUpperCase())
    .replace('xlr', 'XLR')
const zone = (id) =>
  ({ deck_left: 'Deck A', deck_right: 'Deck B', mixer: 'Mixer', front: 'Front', rear: 'Rear' })[
    id.split('.')[0]
  ]
const enabled = (id) =>
  config.layout === 'LMR' || [...config.layout].some((k) => id.startsWith(names[k] + '.'))
function choose(id, context = false) {
  selected = id
  if (id) view.focus(id, context)
  else view.fit()
  drawSelection()
  if (id && !live && !document.body.classList.contains('focus'))
    $('selection').scrollIntoView({ block: 'nearest', behavior: 'smooth' })
}
function drawSelection() {
  const host = $('selection'),
    t = parts.get(selected)
  $('targetLabel').hidden = !t
  if (t) $('targetLabel').textContent = zone(selected) + ' · ' + labels(selected)
  host.hidden = !t
  host.replaceChildren()
  if (!t) return
  const id = selected
  host.innerHTML =
    '<h3>' +
    labels(id) +
    '<button title="Close selection">' +
    icon('close') +
    '</button></h3><p>' +
    zone(id) +
    ' · ' +
    t.name.split(',')[0] +
    ' · ' +
    outlines[config.swap[id] || id.replace(/pad_mode_1$/, 'pad_mode_2')]
      .map((v) => v.toFixed(1))
      .join(' × ') +
    ' mm footprint' +
    '</p>'
  host.querySelector('button').onclick = () => choose()
  if (t.instances.filter(enabled).length > 1) {
    const s = document.createElement('select')
    s.id = 'instance'
    s.setAttribute('aria-label', 'Position')
    for (const k of t.instances.filter(enabled)) s.add(new Option(zone(k) + ' · ' + labels(k), k))
    s.value = id
    s.onchange = () => choose(s.value)
    host.append(s)
  }
  if (rotaries.includes(t)) {
    const s = document.createElement('select')
    s.id = 'swap'
    s.setAttribute('aria-label', 'Swap knob')
    for (const part of rotaries)
      s.add(
        new Option(
          labels(part.instances[0]) + ' · Ø ' + outlines[part.instances[0]][0].toFixed(1) + ' mm',
          part.instances[0],
        ),
      )
    s.value = config.swap[id] || t.instances[0]
    s.onchange = () =>
      edit((c) => {
        if (s.value === t.instances[0]) delete c.swap[id]
        else c.swap[id] = s.value
      })
    const label = document.createElement('label')
    label.textContent = 'Knob profile'
    label.append(s)
    host.append(label)
  }
  if (t.type === 'jog_wheel') {
    const detail = document.createElement('div')
    detail.className = 'inspectrow'
    detail.innerHTML = '<button>Jog display</button><button>Platter layers</button>'
    detail.firstChild.onclick = () => choose(id, 'lcd')
    detail.lastChild.onclick = () => choose(id, 'layers')
    host.append(detail)
    const l = document.createElement('label')
    l.innerHTML = '<input type="checkbox">Cue sticker'
    const input = l.firstChild
    input.checked = !config.bare.includes(id)
    input.onchange = () =>
      edit((c) => {
        if (input.checked) c.bare = c.bare.filter((k) => k !== id)
        else c.bare.push(id)
      })
    host.append(l)
  }
  if (
    /^(jog_wheel|performance_pad|button|encoder|knob|rotary_switch|channel_fader|pitch_fader|crossfader)$/.test(
      t.type,
    ) &&
    t.surface === 'top'
  ) {
    const palette = document.createElement('div')
    palette.className = 'palette'
    host.append(palette)
    palettes(palette, paints, config.paint[id] || 'Original', (k) =>
      edit((c) => {
        if (k === 'Original') delete c.paint[id]
        else c.paint[id] = k
      }),
    )
    if (t.instances.length > 1) {
      const b = document.createElement('button')
      b.textContent = 'Match all ' + t.instances.length + ' finishes'
      b.style.cssText = 'font-size:12px;color:#305ded;padding:7px 0'
      b.onclick = () =>
        edit((c) => {
          for (const i of t.instances) {
            if (c.paint[id]) c.paint[i] = c.paint[id]
            else delete c.paint[i]
          }
        })
      host.append(b)
    }
  } else host.insertAdjacentHTML('beforeend', '<small>Inspection only</small>')
}
function draw() {
  view.apply(config)
  $('undo').disabled = !undo.length
  $('redo').disabled = !redo.length
  const l = config.layout
  $('size').textContent =
    l === 'LMR' ? '4 channels · 2 motorized decks' : layouts[l] + ' · Modular concept'
  $('layoutname').innerHTML = '<span>' + layouts[l] + '</span><button id="more">More layouts</button>'
  $('more').onclick = () => {
    const s = document.createElement('select')
    s.id = 'layoutSelect'
    s.setAttribute('aria-label', 'Choose layout')
    for (const [v, k] of Object.entries(layouts)) s.add(new Option(k, v))
    s.value = l
    s.onchange = () => edit((c) => (c.layout = s.value))
    $('layoutname').replaceChildren(s)
    s.focus()
  }
  for (const b of $('layouts').children) press(b, b.dataset.layout === l)
  $('finishname').textContent = config.finish
  palettes($('colors'), finishes, config.finish, (k) => edit((c) => (c.finish = k)))
  drawSelection()
  const list = $('components')
  list.replaceChildren()
  const deck = l.includes('L') ? 'deck_left' : 'deck_right'
  for (const [title, pic, id, desc] of [
    ['Motorized platter', 'jog', deck + '.platter', 'Record finish & cue sticker'],
    ['Mixer knobs', 'mixer', 'mixer.ch1_high', 'Swap profiles & finishes'],
    ['Performance pads', 'pads', deck + '.pad_1', 'Pad lighting'],
    ['Faders', 'faders', 'mixer.fader_ch1', 'Cap finish'],
  ]) {
    if (!enabled(id)) continue
    const b = document.createElement('button')
    b.innerHTML =
      '<img alt="" src="renders/' +
      pic +
      '.jpg"><span>' +
      title +
      '<small>' +
      desc +
      '</small></span>' +
      icon('right')
    b.onclick = () => choose(id, true)
    list.append(b)
  }
  const lib = document.createElement('select')
  lib.id = 'library'
  lib.setAttribute('aria-label', 'Part library')
  const available = templates.filter((t) => t.instances.some(enabled))
  lib.add(new Option('Browse ' + available.length + ' part templates…', ''))
  for (const t of available) {
    const id = t.instances.find(enabled)
    lib.add(new Option(labels(id) + ' · ' + t.name.split(',')[0], id))
  }
  lib.onchange = () => {
    if (lib.value) choose(lib.value)
    lib.value = ''
  }
  list.append(lib)
}
function compare(pic = 'overhead') {
  const group = $('comparebuttons')
  group.replaceChildren()
  const photos = {
    overhead: ['Top', 'top'],
    hero: ['Angled', 'hero'],
    jog: ['Platter', 'closeup-platter'],
    mixer: ['Mixer', 'closeup-mixer'],
    pads: ['Pads', 'closeup-pads'],
    front: ['Front', 'front'],
    back: ['Rear', 'rear'],
  }
  for (const [p, [label]] of Object.entries(photos)) {
    const b = document.createElement('button')
    b.textContent = label
    b.onclick = () => compare(p)
    press(b, p === pic)
    group.append(b)
  }
  $('newest').src = 'renders/' + pic + '.jpg'
  const earlier = $('baseline')
  $('earlier').src = (earlier.value === 'claude' ? 'claude/' + photos[pic][1] : 'v1/' + pic) + '.jpg'
  $('earlier').alt = earlier.selectedOptions[0].textContent + ' render'
  earlier.onchange = () => compare(pic)
  $('pairs').className = ''
  for (const img of [$('newest'), $('earlier')])
    img.onclick = () => ($('pairs').className = $('pairs').className ? '' : img.id)
  if (!$('comparison').open) $('comparison').showModal()
}
function gallery(pic = 'hero') {
  const group = $('gallerybuttons')
  group.replaceChildren()
  for (const [p, label] of Object.entries({
    hero: 'Angled',
    overhead: 'Overhead',
    jog: 'Platter',
    lens: 'Lens',
    dial: 'LCD',
    mixer: 'EQ',
    pads: 'Pads',
    faders: 'Faders',
    front: 'Front',
    back: 'Rear',
    side: 'Side',
    exploded: 'Exploded',
    '01-optics': '01 · Lens test',
    '02-rotaries': '02 · Knobs',
    '03-faders': '03 · Caps',
    '04-waveforms': '04 · Audio',
    '05-platter': '05 · Record',
    '06-assembled': '06 · Assembly',
  })) {
    const b = document.createElement('button')
    b.textContent = label
    b.onclick = () => gallery(p)
    press(b, p === pic)
    group.append(b)
  }
  $('still').src =
    (pic.startsWith('0') ? 'progress/' : 'renders/') + pic + (pic === '04-waveforms' ? '.png' : '.jpg')
  if (!$('photos').open) $('photos').showModal()
}
function download(url, ext) {
  const a = document.createElement('a')
  a.href = url
  a.download = 'Performer.' + ext
  a.click()
}
async function init() {
  await document.fonts.load('600 16px "Barlow Condensed"')
  const engine = new DeckEngine(),
    update = decks(engine, () => view?.refresh(), toast)
  view = await rig($('viewport'), engine, update, toast)
  view.select = (id) => choose(id)
  for (const k of ['LMR', 'LM', 'M', 'L']) {
    const b = document.createElement('button')
    b.title = layouts[k]
    b.setAttribute('aria-label', layouts[k])
    b.dataset.layout = k
    b.innerHTML = layoutSVG(k)
    b.onclick = () => edit((c) => (c.layout = k))
    $('layouts').append(b)
  }
  function mode(p) {
    if (!p) $('stopall').click()
    $('explode').hidden = p
    if (p && $('explode').getAttribute('aria-pressed') === 'true') choose()
    live = p
    view.mode(p)
    press($('play'), p)
    press($('design'), !p)
    $('playPanel').hidden = !p
    $('editPanel').hidden = p
    $('navlock').hidden = !p
    document.querySelector('aside').scrollTop = 0
  }
  $('returnView').onclick = () => {
    selected = null
    view.nav.back()
    drawSelection()
  }
  const query = $('query'),
    results = $('results')
  function search() {
    const words = query.value
      .toLowerCase()
      .trim()
      .replace(/headphone/g, 'phone')
      .replace(/cross fader/g, 'crossfader')
      .split(/\s+/)
    results.replaceChildren()
    function result(title, description, go, aliases = '') {
      const haystack = [title, description, aliases].join(' ').toLowerCase()
      if (!words.every((w) => haystack.includes(w))) return
      const b = document.createElement('button'),
        d = document.createElement('small')
      b.textContent = title
      d.textContent = description
      b.append(d)
      b.onclick = () => {
        $('finder').close()
        if (live && !view.nav.locked) $('navlock').click()
        go()
      }
      results.append(b)
    }
    for (const [k, n] of [
      ['L', 'Deck A'],
      ['M', 'Mixer'],
      ['R', 'Deck B'],
    ])
      if (config.layout.includes(k))
        result(
          n,
          'Overview',
          () => {
            selected = null
            drawSelection()
            view.section(k)
          },
          names[k],
        )
    for (const deck of ['deck_left', 'deck_right']) {
      const id = deck + '.platter'
      if (!live && enabled(id))
        result('Platter layers', zone(id), () => choose(id, 'layers'), deck + ' exploded assembly')
      if (enabled(id))
        result(
          'Jog display',
          zone(id),
          () => choose(id, 'lcd'),
          deck + ' LCD screen lens waveform wheel',
        )
    }
    for (const [id, t] of parts)
      if (enabled(id))
        result(
          labels(id),
          zone(id),
          () => choose(id),
          id +
            ' ' +
            t.name.split(',')[0] +
            ' ' +
            (id.startsWith('rear') ? 'rear ' : '') +
            (id.includes('.pad_') ? 'pads' : ''),
        )
    if (!results.childElementCount) results.textContent = 'No matching parts in this layout.'
    results.scrollTop = 0
  }
  query.oninput = search
  query.onkeydown = (e) => {
    if (e.key === 'Enter') {
      e.preventDefault()
      results.firstElementChild?.click()
    }
    if (e.key === 'ArrowDown') {
      e.preventDefault()
      results.firstElementChild?.focus()
    }
  }
  results.onkeydown = (e) => {
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault()
      ;(e.key === 'ArrowDown'
        ? e.target.nextElementSibling
        : e.target.previousElementSibling || query
      )?.focus()
    }
  }
  $('jump').onclick = () => {
    query.value = ''
    search()
    $('finder').showModal()
    query.focus()
  }
  $('design').onclick = () => mode(false)
  $('play').onclick = () => mode(true)
  $('undo').onclick = () => {
    if (undo.length) {
      redo.push(config)
      set(undo.pop())
    }
  }
  $('redo').onclick = () => {
    if (redo.length) {
      undo.push(config)
      set(redo.pop())
    }
  }
  $('reset').onclick = () => {
    edit((c) => Object.assign(c, defaults()))
    choose()
  }
  $('save').onclick = () => $('export').showModal()
  $('mesh').onclick = async () => {
    const b = $('mesh'),
      label = b.textContent
    b.disabled = true
    b.textContent = 'Packing geometry…'
    try {
      const url = URL.createObjectURL(await view.exportModel())
      download(url, 'glb')
      setTimeout(() => URL.revokeObjectURL(url), 30000)
    } catch (error) {
      console.error(error)
      $('export').close()
      toast('Model export failed. Save the JSON to preserve your design.')
    } finally {
      b.disabled = false
      b.textContent = label
    }
  }
  $('picture').onclick = () => download(view.picture(), 'png')
  $('recipe').onclick = () =>
    download(
      'data:application/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(config, null, 2)),
      'json',
    )
  $('restore').onchange = async (e) => {
    const f = e.target.files[0]
    if (!f) return
    try {
      if (f.size > 64000) throw Error()
      const c = validate(JSON.parse(await f.text()))
      edit((n) => Object.assign(n, c))
      choose()
      toast('Design loaded')
    } catch {
      toast('Choose a valid Performer Studio design')
    }
    e.target.value = ''
    $('export').close()
  }
  $('expand').onclick = () => {
    const full = document.body.classList.toggle('focus')
    $('expand').innerHTML = icon(full ? 'close' : 'expand')
    $('expand').title = full ? 'Show editor' : 'Focus view'
  }
  document
    .querySelectorAll('dialog .close')
    .forEach((b) => (b.onclick = () => b.closest('dialog').close()))
  $('gallery').onclick = () => gallery()
  $('compare').onclick = () => compare()
  $('explode').onclick = () => {
    if ($('explode').getAttribute('aria-pressed') === 'true')
      return selected ? choose(selected) : choose()
    if (parts.get(selected)?.type === 'jog_wheel') return choose(selected, 'layers')
    selected = null
    drawSelection()
    view.explode(true)
  }
  for (const b of $('views').children)
    b.onclick = () => {
      view.fit(b.dataset.view)
      selected = null
      drawSelection()
    }
  $('fit').onclick = () => choose()
  $('plus').onclick = () => view.zoom(1.28)
  $('minus').onclick = () => view.zoom(1 / 1.28)
  window.addEventListener('keydown', (e) => {
    if (document.querySelector('dialog[open]') || /INPUT|SELECT/.test(e.target.tagName)) return
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') {
      e.preventDefault()
      $(e.shiftKey ? 'redo' : 'undo').click()
    }
    if (e.key === 'Escape') {
      if (view.nav.detail) $('returnView').click()
      else if (document.body.classList.contains('focus')) $('expand').click()
      else choose()
    }
    if (live && e.key === ' ' && e.target === document.body) {
      e.preventDefault()
      $('stopall').click()
    }
  })
  draw()
  $('message').hidden = true
  function route() {
    document.querySelectorAll('dialog[open]').forEach((d) => d.close())
    const [path, part] = location.hash.slice(1).split('/')
    if (path === 'view' && Array.from($('views').children).some((b) => b.dataset.view === part))
      $(part + 'Snap').click()
    if (path === 'part' && parts.has(part) && enabled(part)) choose(part)
    if (path === 'claude') {
      $('baseline').value = 'claude'
      compare()
    }
    if (path === 'layers' && !live) {
      const id = (part === 'B' ? 'deck_right' : 'deck_left') + '.platter'
      if (enabled(id)) choose(id, 'layers')
    }
    if (path === 'display') {
      const id = (part === 'B' ? 'deck_right' : 'deck_left') + '.platter'
      if (enabled(id)) choose(id, 'lcd')
    }
    if (path === 'navigation') $('navhelp').click()
    if (location.hash === '#compare') compare()
    if (location.hash === '#build') gallery('01-optics')
  }
  window.addEventListener('hashchange', route)
  route()
}
init().catch((err) => {
  console.error(err)
  $('message').textContent = 'Studio could not start · ' + err.message
})
