import { createMonitorEditor } from '../live/monitor.js'
import { addCueControls, addFxControls } from './live-controls.js'
// Playback panel. Models, waveform seeks and controls share the same audio clock.
const clamp = (v) => Math.max(0, Math.min(1, v))
const stamp = (seconds) => {
  const s = Math.floor(Math.max(0, seconds))
  return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0')
}

// Cache two full-track envelopes per loaded buffer. Each bar samples both
// channels over its own time window, including short percussive transients.
function overview(peaks, width, height, active, side, cues, duration) {
  const bitmap = document.createElement('canvas')
  bitmap.width = width
  bitmap.height = height
  const ctx = bitmap.getContext('2d')
  const count = peaks.length / 4
  const middle = height / 2
  ctx.fillStyle = '#141820'
  ctx.fillRect(0, 0, width, height)
  ctx.fillStyle = '#505a6a'
  ctx.fillRect(0, middle, width, 1)
  const bright = side === 'L' ? '#73bcff' : '#4defce'
  const base = side === 'L' ? '#467af2' : '#16acac'
  for (let x = 0; x < width; x += 4) {
    const end = Math.min(count, Math.ceil((count * (x + 4)) / width))
    let left = 0,
      right = 0,
      high = 0,
      lEnergy = 0,
      rEnergy = 0
    const start = Math.floor((count * x) / width)
    for (let j = start; j < end; j++) {
      lEnergy += peaks[j * 4] ** 2
      rEnergy += peaks[j * 4 + 1] ** 2
      left = Math.max(left, peaks[j * 4])
      right = Math.max(right, peaks[j * 4 + 1])
      high = Math.max(high, peaks[j * 4 + 2])
    }
    // Mix peaks with local energy so very short drum hits do not flatten the outline.
    const top = (0.48 * left + 0.52 * Math.sqrt(lEnergy / (end - start))) * (middle - 7)
    const bottom = (0.48 * right + 0.52 * Math.sqrt(rEnergy / (end - start))) * (middle - 7)
    ctx.fillStyle = active ? bright : '#9baac0'
    ctx.fillRect(x, middle - top, 3, top + bottom)
    ctx.fillStyle = active ? base : '#5c6b84'
    ctx.fillRect(x, middle - top * 0.6, 3, (top + bottom) * 0.6)
    if (high > 0.28) {
      ctx.fillStyle = active ? '#ffc775' : '#e1b694'
      ctx.fillRect(x, middle - top * 0.32, 3, (top + bottom) * 0.32)
    }
  }
  for (let i = 0; i < 8; i++) {
    if (cues[i] === null) continue
    const x = (cues[i] * width) / duration
    ctx.fillStyle = '#ffffff2a'
    ctx.fillRect(x, 0, 1, height)
    ctx.fillStyle = [
      '#ff6077',
      '#ffc35a',
      '#6fa2ff',
      '#ffde58',
      '#42e696',
      '#bd92ff',
      '#61dffb',
      '#f091fc',
    ][i]
    ctx.fillRect(x, 0, 7, 7)
  }
  return bitmap
}

function drawDeck(panel, side, engine, changed, toast) {
  const deck = document.createElement('section')
  const tag = { L: 'A', R: 'B', C: 'C', D: 'D' }[side]
  const prefix = { L: 'deck_left.', R: 'deck_right.', C: 'deck_c.', D: 'deck_d.' }[side]
  const pitchId = prefix + 'pitch_fader'
  const label = 'Deck ' + tag
  deck.className = 'deck block'
  deck.setAttribute('aria-label', label)
  deck.style.minWidth = '0'
  // File metadata is assigned via textContent only.
  deck.innerHTML = `
    <div class="deckHead">
      <b>${tag}</b><strong></strong>
      <button class="file" type="button" aria-label="Load audio into ${label}">Load</button>
      <input type="file" hidden accept="audio/*,.mp3,.wav,.m4a,.flac,.aac,.ogg,.aif,.aiff">
    </div>
    <canvas width="640" height="116" tabindex="0" role="slider" aria-label="${label} playback position"
      aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" title="Drag to seek · Arrow keys move one beat"></canvas>
    <div class="times"><span></span><button class="bpm" aria-label="Edit ${label} BPM"></button><span></span></div>
    <div class="row">
      <button class="transport" title="Play or pause ${label}">Play</button>
      <button class="cue" title="Return to cue · Shift-click to store cue">Cue</button>
      <button class="sync" title="Match tempo to the other deck">Sync</button>
      <button class="loop">Loop</button>
    </div>
    <div class="track" style="margin:10px 0 0;gap:5px">
      <small>Pitch</small>
      <input type="range" min="0" max="1" value=".5" step=".001" style="min-width:0" aria-label="${label} pitch">
      <button type="button" class="pitch" style="min-width:43px;font:11px ui-monospace,monospace;color:var(--sub);padding:4px 0" title="Reset pitch" aria-label="Reset ${label} pitch"></button>
    </div>`
  // This row is part of the four-deck builder. The two-deck Performer view
  // keeps its original panel height and motor defaults.
  const motor = engine.sides.length === 4 ? document.createElement('div') : null
  if (motor) {
    motor.className = 'row'
    motor.style.marginTop = '10px'
    motor.hidden = true
    motor.innerHTML =
      '<button data-key="motor">Motor</button><button data-key="speed_33">33⅓</button><button data-key="speed_45">45</button><small style="min-width:63px;text-align:right;font-variant-numeric:tabular-nums"></small>'
    for (const button of motor.querySelectorAll('button')) {
      const key = button.dataset.key
      button.setAttribute(
        'aria-label',
        label + ' ' + (key === 'motor' ? 'motor' : button.textContent + ' rpm'),
      )
      button.onclick = () => {
        engine.press(prefix + key)
        changed()
      }
    }
    deck.append(motor)
  }
  panel.appendChild(deck)
  const updateCues =
    engine.sides.length === 4 ? addCueControls(deck, side, label, engine, changed, toast) : null
  const $ = (selector) => deck.querySelector(selector)
  const name = $('strong'),
    load = $('.file'),
    file = $('input[type=file]')
  const canvas = $('canvas'),
    ctx = canvas.getContext('2d')
  const [elapsed, tempo, remaining] = deck.querySelectorAll('.times > *')
  const play = $('.transport'),
    loop = $('.loop'),
    sync = $('.sync')
  const pitch = $('input[type=range]'),
    percent = $('.pitch')
  const { width, height } = canvas
  let cached,
    cueVersion = -1,
    future,
    past,
    lastColumn = -1,
    pointer = null,
    loading = false

  tempo.onclick = () => {
    const edit = document.createElement('input')
    edit.type = 'number'
    edit.min = '30'
    edit.max = '300'
    edit.step = '0.1'
    edit.setAttribute('aria-label', label + ' original BPM')
    edit.value = engine.state(side).baseBpm
    edit.style.cssText = 'width:68px;font:inherit'
    tempo.hidden = true
    tempo.after(edit)
    edit.focus()
    edit.select()
    let cancelled = false
    edit.onkeydown = (e) => {
      if (e.key === 'Escape' || e.key === 'Enter') {
        e.stopPropagation()
        cancelled = e.key === 'Escape'
        edit.blur()
      }
    }
    edit.onblur = () => {
      if (!cancelled && !engine.setBpm(side, Number(edit.value)))
        toast('Enter a tempo between 30 and 300 BPM')
      edit.remove()
      tempo.hidden = false
      changed()
    }
  }
  // Store only File references in this deck view. Decode one song at a time,
  // never serialize the local selection or include it in exported players.
  let queue = [], index = 0
  load.onclick = () => {
    file.multiple = !!engine.trackSearch
    file.click()
  }
  load.stepTrack = step => {
    if (queue.length < 2) return load.click()
    choose(queue, (index + queue.length + step) % queue.length)
  }
  file.onchange = () => {
    const tracks = Array.from(file.files)
    file.value = ''
    return choose(tracks, 0)
  }
  async function choose(tracks, next) {
    const selected = tracks[next]
    if (!selected || loading) return
    loading = load.disabled = true
    load.textContent = '…'
    changed()
    try {
      const track = await engine.load(side, selected)
      if (track) {
        engine.tracks[side].trackNumber = next + 1
        engine.tracks[side].trackCount = tracks.length
        queue = tracks
        index = next
        const position = tracks.length > 1 ? ' · ' + (next + 1) + '/' + tracks.length : ''
        toast(label + ' loaded' + position + (track.estimated === 'fallback' ? ' · Using 120 BPM' : ''))
      }
    } catch {
      toast('Could not decode this track. Try MP3 or WAV.')
    } finally {
      loading = load.disabled = false
      load.textContent = 'Load'
      changed()
    }
  }
  play.onclick = () => {
    engine.toggle(side)
    changed()
  }
  $('.cue').onclick = (e) => {
    if (e.shiftKey) {
      engine.setCue(side)
      toast(label + ' cue saved')
    } else engine.cue(side)
    changed()
  }
  sync.onclick = () => {
    engine.sync(side)
    changed()
    const a = engine.state(side),
      b = engine.state(engine.syncTo(side))
    if (Math.abs(a.bpm - b.bpm) > 0.05) toast('Tempo is outside the pitch range.')
    else toast(label + ' matched ' + a.bpm.toFixed(1) + ' BPM')
  }
  loop.onclick = () => {
    engine.press(prefix + 'loop_on')
    changed()
  }
  pitch.oninput = () => {
    engine.set(pitchId, Number(pitch.value))
    changed()
  }
  percent.onclick = () => {
    engine.set(pitchId, 0.5)
    changed()
  }

  const seek = (fraction) => {
    engine.seek(side, clamp(fraction) * engine.state(side).duration)
    changed()
  }
  const seekPointer = (e) => {
    const rect = canvas.getBoundingClientRect()
    if (rect.width) seek((e.clientX - rect.left) / rect.width)
  }
  canvas.onpointerdown = (e) => {
    if (e.button !== 0 || pointer !== null) return
    pointer = e.pointerId
    canvas.setPointerCapture(pointer)
    seekPointer(e)
  }
  canvas.onpointermove = (e) => {
    if (e.pointerId === pointer) seekPointer(e)
  }
  canvas.onpointerup =
    canvas.onpointercancel =
    canvas.onlostpointercapture =
      (e) => {
        if (e.pointerId === pointer) pointer = null
      }
  canvas.onkeydown = (e) => {
    const t = engine.state(side),
      step = ((e.shiftKey ? 4 : 1) * 60) / t.baseBpm
    const next = {
      ArrowLeft: t.time - step,
      ArrowRight: t.time + step,
      ArrowUp: t.time + step,
      ArrowDown: t.time - step,
      Home: 0,
      End: t.duration,
    }
    if (!Object.hasOwn(next, e.key)) return
    e.preventDefault()
    seek(next[e.key] / t.duration)
  }

  return () => {
    const t = engine.state(side),
      track = engine.tracks[side]
    updateCues?.(t)
    if (track !== cached || cueVersion !== t.cueVersion) {
      cueVersion = t.cueVersion
      cached = track
      lastColumn = -1
      future = overview(track.peaks, width, height, false, side, t.cues, t.duration)
      past = overview(track.peaks, width, height, true, side, t.cues, t.duration)
      name.textContent = name.title = t.name
    }
    const fraction = clamp(t.time / t.duration),
      x = Math.round(fraction * width)
    if (x !== lastColumn) {
      lastColumn = x
      ctx.drawImage(future, 0, 0)
      if (x > 0) ctx.drawImage(past, 0, 0, x, height, 0, 0, x, height)
      ctx.fillStyle = '#fff'
      ctx.fillRect(Math.max(0, Math.min(width - 4, x - 2)), 0, 4, height)
      canvas.setAttribute('aria-valuenow', (fraction * 100).toFixed(2))
      canvas.setAttribute('aria-valuetext', stamp(t.time) + ' of ' + stamp(t.duration))
    }
    const text = (element, value) => {
      if (element.textContent !== value) element.textContent = value
    }
    text(elapsed, stamp(t.time))
    text(tempo, (t.estimated ? '~' : '') + t.bpm.toFixed(1) + ' BPM')
    tempo.title =
      t.estimated === 'fallback'
        ? 'No reliable tempo detected. Default is 120 BPM.'
        : t.estimated
          ? 'Estimated tempo'
          : 'Current tempo'
    text(remaining, '−' + stamp(t.duration - t.time))
    if (motor) {
      motor.hidden = t.wheel === 'jog'
      if (!motor.hidden) {
        for (const button of motor.querySelectorAll('button')) {
          button.setAttribute('aria-pressed', String(engine.lit(prefix + button.dataset.key)))
        }
        text(motor.lastElementChild, t.rpm.toFixed(1) + ' rpm')
        motor.title =
          t.wheel === 'record'
            ? 'Record speed changes playback pitch and tempo.'
            : 'Motor speed changes the physical rotation. Track tempo follows pitch.'
      }
    }
    play.disabled = t.wheel === 'record' && !t.motor
    text(play, t.playing ? (t.wheel === 'record' ? 'Stop' : 'Pause') : 'Play')
    play.setAttribute('aria-pressed', String(t.playing))
    loop.title = (t.loop ? 'Exit ' : 'Start ') + t.beats + '-beat loop'
    loop.setAttribute('aria-pressed', String(t.loop))
    text(percent, (t.pitch > 0 ? '+' : '') + (100 * t.pitch).toFixed(1) + '%')
    pitch.setAttribute('aria-valuetext', percent.textContent)
    pitch.title = 'Pitch range ±' + Math.round(100 * t.range) + '%'
    if (Math.abs(Number(pitch.value) - engine.value(pitchId)) >= 0.0005)
      pitch.value = engine.value(pitchId)
    return t.playing || t.braking
  }
}

export function decks(engine, refresh, toast) {
  const panel = document.getElementById('playPanel')
  const host = panel.querySelector('#decks')
  const stop = panel.querySelector('#stopall')
  const master = panel.querySelector('#master'),
    cross = panel.querySelector('#xfade')
  const level = panel.querySelector('#level')
  host.replaceChildren()
  const changed = () => {
    update()
    refresh()
  }
  const sides = engine.sides || ['L', 'R']
  const monitor = sides.length === 4 ? createMonitorEditor({ engine, changed, notify: toast }) : null
  if (monitor) host.before(monitor.button)
  const views = sides.map((s) => drawDeck(host, s, engine, changed, toast))
  // Use the same local file picker from the physical LOAD key and sidebar.
  engine.requestTrack = (side, step = 0) => {
    const button = host.children[sides.indexOf(side)]?.querySelector('button.file')
    if (!button || button.disabled || panel.hidden) return false
    if (step) button.stepTrack(step)
    else button.click()
    return true
  }
  const mixer = []
  if (sides.length === 4) {
    for (const [i, element] of [...host.children].entries()) {
      const volume = document.createElement('label')
      volume.className = 'track channel'
      volume.innerHTML =
        '<small>Level</small><input type="range" min="0" max="1" step=".01" aria-label="Deck ' +
        'ABCD'[i] +
        ' level">'
      const slider = volume.querySelector('input'),
        id = 'mixer.fader_ch' + (i + 1)
      slider.oninput = () => {
        engine.set(id, Number(slider.value))
        changed()
      }
      mixer.push(() => {
        slider.value = engine.value(id)
      })
      element.append(volume)
    }
  }
  const updateFx = sides.length === 4 ? addFxControls(host, engine, changed) : null
  stop.onclick = () => {
    engine.stopAll()
    changed()
  }
  for (const [slider, id] of [
    [master, 'mixer.main_level'],
    [cross, 'mixer.crossfader'],
  ]) {
    slider.oninput = () => {
      engine.set(id, Number(slider.value))
      changed()
    }
  }
  cross.ondblclick = () => {
    engine.set('mixer.crossfader', 0.5)
    changed()
  }
  function update() {
    monitor?.update()
    const playing = views.map((draw) => draw())
    const fxActive = updateFx?.()
    stop.disabled = !playing.some(Boolean) && !fxActive
    for (const update of mixer) update()
    if (sides.length === 4) {
      const wing = Object.values(engine.banks)
      for (const [i, element] of [...host.children].entries())
        element.classList.toggle('linked', wing.includes(sides[i]))
      for (const btn of panel.querySelectorAll('[data-layer]'))
        btn.setAttribute('aria-pressed', String(wing.includes(btn.dataset.layer)))
    }
    const output = engine.value('mixer.main_level'),
      fade = engine.value('mixer.crossfader')
    if (Math.abs(Number(master.value) - output) >= 0.005) master.value = output
    if (Math.abs(Number(cross.value) - fade) >= 0.0025) cross.value = fade
    const value = Math.round(100 * output) + '%'
    if (level.textContent !== value) level.textContent = value
  }
  update()
  return update
}
