import * as T from 'three'
import { GLTFExporter } from 'three/addons/exporters/GLTFExporter.js'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js'
import templates from '../model/templates.json'
export const parts = new Map(templates.flatMap((t) => t.instances.map((id) => [id, t])))
export const names = { L: 'deck_left', M: 'mixer', R: 'deck_right' }
const trays = { L: 'LeftTray', M: 'MixTray', R: 'RightTray' },
  widths = { L: 278.25, M: 226.56, R: 278.49 },
  centers = { L: -252.525, M: -0.12, R: 252.405 }
export const finishes = {
  Graphite: '#25262b',
  Titanium: '#727579',
  Marine: '#314b70',
  Carmine: '#772a36',
  Forest: '#314e43',
  Bronze: '#7c5642',
}
export const paints = {
  Original: null,
  Ice: '#eeeeed',
  Cobalt: '#397ffd',
  Mint: '#2dd8b3',
  Cherry: '#fb4c62',
  Amber: '#ffa641',
}
const tap = T.MathUtils.clamp,
  V = T.Vector3
const name = (o) => o.userData.name || o.name
export async function rig(canvas, engine, update, toast) {
  const r = new T.WebGLRenderer({
    canvas,
    antialias: true,
    alpha: true,
    powerPreference: 'high-performance',
  })
  r.toneMapping = T.NeutralToneMapping
  r.toneMappingExposure = 0.95
  r.shadowMap.enabled = true
  r.shadowMap.type = T.PCFShadowMap
  r.shadowMap.autoUpdate = false
  r.shadowMap.needsUpdate = true
  const scene = new T.Scene(),
    camera = new T.PerspectiveCamera(26, 1, 14, 13000),
    loader = new GLTFLoader()
  const pm = new T.PMREMGenerator(r),
    room = new RoomEnvironment()
  scene.environment = pm.fromScene(room, 0.037).texture
  scene.environmentIntensity = 0.86
  room.dispose()
  pm.dispose()
  const key = new T.DirectionalLight(0xfff9f2, 1.55)
  key.position.set(-330, 850, 320)
  scene.add(key)
  key.castShadow = true
  key.shadow.mapSize.set(2048, 2048)
  Object.assign(key.shadow.camera, {
    left: -545,
    right: 545,
    top: 495,
    bottom: -495,
    near: 310,
    far: 1500,
  })
  key.shadow.camera.updateProjectionMatrix()
  key.shadow.normalBias = 0.45
  key.shadow.bias = -0.00015
  key.shadow.radius = 3.4
  const rim = new T.DirectionalLight(0xe5efff, 1.28)
  rim.position.set(340, 290, -450)
  scene.add(rim)
  const idle = new Map()
  const nodes = new Map(),
    leds = [],
    plates = [],
    items = new Map(),
    screens = [],
    rotors = {},
    originals = new Map()
  const [twin, kit] = await Promise.all(
    ['Twin', 'Modules'].map((n) => loader.loadAsync('model/' + n + '.glb')),
  )
  for (const { scene: g } of [twin, kit]) {
    g.scale.setScalar(1000)
    scene.add(g)
    g.traverse((o) => {
      const n = name(o)
      nodes.set(n, o)
      if (parts.has(n)) items.set(n, o)
      if (n.startsWith('Rotor.')) rotors[n.at(-1)] = o
      if (!o.isMesh) return
      o.castShadow = true
      o.receiveShadow = true
      const m = o.material
      if (m.map) m.map.anisotropy = Math.min(12, r.capabilities.getMaxAnisotropy())
      if (m.name.startsWith('Silkscreen')) plates.push(m)
      if (n.startsWith('LED.')) leds.push([o, m, n.split('.')])
      if (/^(LCD|OLED)\./.test(n)) {
        const c = document.createElement('canvas'),
          s = n.at(-1),
          fn =
            n === 'OLED.FX'
              ? () => engine.drawFx(c)
              : () => (n.startsWith('LCD') ? engine.draw(s, c) : engine.drawPads(s, c))
        c.width = n === 'OLED.FX' ? 360 : n.startsWith('LCD') ? 360 : 800
        c.height = n === 'OLED.FX' ? 120 : n.startsWith('LCD') ? 480 : 86
        fn()
        const map = new T.CanvasTexture(c)
        map.flipY = false
        map.colorSpace = T.SRGBColorSpace
        map.anisotropy = 6
        idle.set(n, o.material)
        o.material = new T.MeshBasicMaterial({ map, toneMapped: false })
        screens.push(() => {
          fn()
          map.needsUpdate = true
        })
      }
    })
  }
  if (items.size !== 191) throw new Error('Incomplete component map ' + items.size)
  for (const [id, o] of items) {
    o.traverse((p) => {
      if (p.isMesh) p.userData.part = id
    })
    if (parts.get(id).type === 'knob' && parts.get(id).surface === 'top')
      originals.set(id, o.children[0].clone())
  }
  let split = 0,
    targetSplit = 0
  const layers = []
  for (const [id, o] of items) {
    if (parts.get(id).surface !== 'top') continue
    const jog = parts.get(id).type === 'jog_wheel'
    layers.push([o, 90.5, jog ? 86 : /knob|encoder|fader/.test(parts.get(id).type) ? 102 : 76])
  }
  for (const k of ['PanelMixer', 'PanelFaders', 'PanelLeft', 'PanelRight'])
    layers.push([nodes.get(k), 0, 46])
  for (const k of ['L', 'R']) {
    for (const [n, h] of Object.entries({
      'Acrylic disc': 93,
      'Grooved surface': 93,
      'Cue sticker': 109,
      'Slip ring': 52,
      'Fixed bezel': 26,
      LCD: 45,
    })) {
      const o = nodes.get(n + '.' + k)
      layers.push([o, o.position.y, h])
    }
  }
  nodes
    .get('mixer')
    .children.filter((o) => name(o).startsWith('Cross recess screw'))
    .forEach((o) => layers.push([o, o.position.y, 67]))
  function explode(on) {
    targetSplit = on ? 1 : 0
    document.querySelector('#explode').setAttribute('aria-pressed', String(on))
    document.querySelector('#explode span').textContent = on ? 'Assemble' : 'Explode'
    if (on) {
      detail = false
      currentView = ''
      Object.assign(goal, { x: 0, y: 146, z: 0, a: -0.36, e: 0.395, w: span + 212, h: 545, zoom: 1 })
    }
    dirty = true
  }
  const shadowCanvas = document.createElement('canvas')
  shadowCanvas.width = 1024
  shadowCanvas.height = 768
  const shadowMap = new T.CanvasTexture(shadowCanvas),
    floor = new T.Mesh(
      new T.PlaneGeometry(1, 1),
      new T.MeshBasicMaterial({ map: shadowMap, transparent: true, depthWrite: false }),
    )
  floor.rotation.x = -Math.PI / 2
  floor.position.y = -0.1
  scene.add(floor)
  function shadow(w) {
    const c = shadowCanvas.getContext('2d'),
      h = 690,
      wide = w + 314
    c.setTransform(1024 / wide, 0, 0, 768 / h, 512, 384)
    c.clearRect(-wide / 2, -h / 2, wide, h)
    for (const [a, b, d] of [
      [0.24, 33, 23],
      [0.26, 14, 13],
      [0.28, 6, 1],
    ]) {
      c.filter = 'blur(' + b + 'px)'
      c.fillStyle = 'rgba(11,18,32,' + a + ')'
      c.beginPath()
      c.roundRect(-w / 2 + 13, -178 + d, w - 26, 359, 13)
      c.fill()
    }
    floor.scale.set(wide, h, 1)
    shadowMap.needsUpdate = true
  }
  let span = 783.3,
    layout = '',
    playing = false,
    dirty = true,
    last = 0,
    wide = canvas.clientWidth,
    high = canvas.clientHeight,
    currentView = 'angle',
    detail = false
  const pose = { x: 0, y: 40, z: 0, a: -0.46, e: 0.714, w: 940, h: 614, zoom: 1 },
    goal = { ...pose }
  function fit(view = 'angle', immediate = false) {
    const a = view === 'angle',
      top = view === 'top'
    explode(false)
    currentView = view
    detail = false
    Object.assign(goal, {
      x: 0,
      y: a ? 34 : 55,
      z: 0,
      a: a ? (wide / high > 1.52 ? -0.365 : -0.46) : view === 'rear' ? Math.PI : 0,
      e: a ? (wide / high > 1.52 ? 0.62 : 0.714) : top ? 1.57075 : 0.068,
      w: a ? 0.99 * span + 188 : span * 1.13,
      h: a ? 346 + 0.235 * span : top ? 425 : 190,
      zoom: 1,
    })
    if (immediate) Object.assign(pose, goal)
    dirty = true
  }
  function focus(id, context = false) {
    explode(false)
    const o = items.get(id),
      p = o.getWorldPosition(new V()),
      t = parts.get(id)
    if (t.surface === 'top') p.y = 90.5
    const front = t.surface === 'front',
      back = t.surface === 'rear',
      jog = t.type === 'jog_wheel',
      flat = front || back
    let w = jog
      ? 285
      : t.type === 'display'
        ? 190
        : /fader/.test(t.type)
          ? 165
          : t.type === 'performance_pad'
            ? 164
            : 111
    if (context && id.includes('ch1_high')) {
      p.x = nodes.get('mixer').position.x
      p.z = -87
      w = 229
    }
    if (context && t.type === 'performance_pad') {
      p.x += 48
      p.z += 6
      w = 196
    }
    if (context && id.includes('fader_ch1')) {
      p.x += 23
      p.z = 123
      w = 221
    }
    currentView = ''
    detail = true
    Object.assign(goal, {
      x: p.x,
      y: p.y + (flat ? 0 : jog ? 11 : 6),
      z: p.z,
      a: back ? Math.PI : front ? 0 : -0.23,
      e: flat ? 0.12 : jog ? 1.025 : 0.98,
      w,
      h: w * (jog ? 0.86 : 0.73),
      zoom: 1,
    })
    dirty = true
  }
  function cameraFrame() {
    let changed = false
    if (split !== targetSplit) {
      split += (targetSplit - split) * 0.12
      if (Math.abs(targetSplit - split) < 0.001) split = targetSplit
      for (const [o, y, d] of layers) o.position.y = y + split * d
      changed = true
      r.shadowMap.needsUpdate = true
    }
    for (const k in pose) {
      const d = goal[k] - pose[k]
      if (Math.abs(d) > 0.0002) {
        pose[k] += d * 0.19
        changed = true
      } else pose[k] = goal[k]
    }
    const { x, y, z, a, e, w, h, zoom } = pose,
      aspect = wide / high
    const room = high < 470 ? Math.max(0.685, (high - 99) / high) : Math.min(0.92, (high - 143) / high)
    const dist = (Math.max(w, (h * aspect) / (detail ? 0.88 : room)) * 1.92) / zoom
    camera.aspect = aspect
    camera.fov = (2 * Math.atan(1 / (3.84 * aspect)) * 180) / Math.PI
    camera.position.set(
      x + Math.sin(a) * Math.cos(e) * dist,
      y + Math.sin(e) * dist,
      z + Math.cos(a) * Math.cos(e) * dist,
    )
    camera.lookAt(x, y, z)
    camera.updateProjectionMatrix()
    camera.updateMatrixWorld()
    canvas.parentNode.classList.toggle('detail', detail || zoom > 1.23)
    document
      .querySelectorAll('[data-view]')
      .forEach((b) => b.setAttribute('aria-pressed', b.dataset.view === currentView))
    return changed
  }
  new ResizeObserver(() => {
    wide = canvas.clientWidth
    high = canvas.clientHeight
    if (!wide || !high) return
    r.setPixelRatio(Math.min(2, window.devicePixelRatio || 1))
    r.setSize(wide, high, false)
    dirty = true
  }).observe(canvas)
  const custom = new Set()
  function apply(config) {
    const full = config.layout === 'LMR'
    if (layout !== config.layout) {
      layout = config.layout
      span = Array.from(layout).reduce((w, k) => w + widths[k], 0)
      for (const k of ['Enclosure', 'front', 'rear']) nodes.get(k).visible = full
      for (const k of ['L', 'M', 'R']) {
        nodes.get(names[k]).visible = false
        nodes.get(trays[k]).visible = false
      }
      let x = -span / 2
      for (const k of layout) {
        const zone = nodes.get(names[k]),
          tray = nodes.get(trays[k])
        zone.visible = true
        tray.visible = !full
        zone.position.x = tray.position.x = full ? 0 : x + widths[k] / 2 - centers[k]
        x += widths[k]
      }
      shadow(span)
      fit('angle', true)
    }
    const tint = new T.Color(finishes[config.finish]),
      base = new T.Color(finishes.Graphite)
    for (const p of plates) {
      p.color.setRGB(tint.r / base.r, tint.g / base.g, tint.b / base.b)
    }
    for (const id of custom) {
      items.get(id).traverse((o) => {
        if (o.isMesh && o._stock) {
          o.material.dispose()
          o.material = o._stock
          delete o._stock
        }
      })
    }
    custom.clear()
    for (const [id, orig] of originals) {
      const o = items.get(id),
        source = originals.get(config.swap[id]) || orig
      if (o._source === source) continue
      o.clear()
      const copy = source.clone()
      copy.traverse((m) => {
        if (m.isMesh) m.userData.part = id
      })
      o.add(copy)
      o._source = source
    }
    for (const [id, o] of items) {
      const col = paints[config.paint[id]],
        t = parts.get(id)
      if (t.type === 'jog_wheel')
        nodes.get('Cue sticker.' + (id.startsWith('deck_left') ? 'L' : 'R')).visible =
          !config.bare.includes(id)
      if (!col) continue
      o.traverse((m) => {
        if (!m.isMesh) return
        const n = m.material.name
        if (
          !/Thermoplastic grip|Fader mould|Cut acrylic|Diffuser|Key • pad|Brushed nickel|Anthracite ABS/.test(
            n,
          )
        )
          return
        if (
          (t.type === 'jog_wheel' && !n.includes('Cut acrylic')) ||
          (t.type === 'crossfader' && !n.includes('Fader mould')) ||
          (t.type === 'channel_fader' && !n.includes('Fader mould')) ||
          (t.type === 'pitch_fader' && !n.includes('Brushed nickel'))
        )
          return
        m._stock = m.material
        m.material = m.material.clone()
        custom.add(id)
        const mat = m.material
        if (n.startsWith('Key • pad')) {
          mat.map = null
          mat.emissiveMap = null
        }
        mat.color.set(col)
        if (mat.emissiveIntensity && /Diffuser|Key • pad/.test(n)) mat.emissive.set(col)
      })
    }
    scene.updateMatrixWorld(true)
    r.shadowMap.needsUpdate = true
    dirty = true
  }
  const lamps = ['#1e2127', '#35ee86', '#ffb712', '#ff3535'].map(
    (color) => new T.MeshBasicMaterial({ color, toneMapped: false }),
  )
  let refresh = true,
    wasRunning = false
  function mechanics() {
    const L = engine.state('L'),
      R = engine.state('R'),
      master = engine.outputMeters()
    rotors.L.rotation.y = -L.angle
    rotors.R.rotation.y = -R.angle
    for (const [m, stock, [, , id, l, i]] of leds) {
      let level =
        id === 'ch1_meter'
          ? L.level
          : id === 'ch2_meter'
            ? R.level
            : id === 'main_meter'
              ? master[+l]
              : 0
      m.material = playing
        ? lamps[+i < Math.round(level * 8) ? (+i > 6 ? 3 : +i >= 5 ? 2 : 1) : 0]
        : stock
    }
    for (const [id, v] of Object.entries(engine.values)) {
      const o = items.get(id)
      if (!o) continue
      if (id === 'mixer.crossfader') o.position.x = (v - 0.5) * 45
      else if (id.includes('pitch_fader')) o.position.z = 11.964 + (v - 0.5) * 100
      else if (id.includes('fader_ch')) o.position.z = 102.886 + (0.5 - v) * 45
      else o.rotation.y = (0.5 - v) * 4.74
    }
  }
  function frame(now) {
    requestAnimationFrame(frame)
    const running = engine.tracks.L.playing || engine.tracks.R.playing
    if (!dirty && !refresh && !running && !wasRunning) return
    dirty = cameraFrame()
    if (refresh || now - last >= 50 || running !== wasRunning) {
      if (refresh) r.shadowMap.needsUpdate = true
      screens.forEach((fn) => fn())
      update()
      last = now
      refresh = false
    }
    mechanics()
    r.render(scene, camera)
    wasRunning = running
  }
  requestAnimationFrame(frame)
  const ray = new T.Raycaster(),
    plane = new T.Plane(new V(0, 1, 0), -106)
  function pointer(e) {
    const b = canvas.getBoundingClientRect()
    ray.setFromCamera(
      { x: (2 * (e.clientX - b.left)) / wide - 1, y: 1 - (2 * (e.clientY - b.top)) / high },
      camera,
    )
  }
  function pick(e) {
    pointer(e)
    for (const { object } of ray.intersectObject(twin.scene, true)) {
      let p = object
      while (p && p.visible) p = p.parent
      if (!p) return object.userData.part
    }
  }
  function theta(e, id) {
    pointer(e)
    const hit = ray.ray.intersectPlane(plane, new V()),
      center = items.get(id).getWorldPosition(new V())
    return hit ? Math.atan2(hit.z - center.z, hit.x - center.x) : 0
  }
  function zoom(f) {
    goal.zoom = tap(goal.zoom * f, 0.53, detail ? 2 : 6)
    dirty = true
  }
  canvas.addEventListener(
    'wheel',
    (e) => {
      e.preventDefault()
      zoom(Math.exp(-e.deltaY * 0.0027))
    },
    { passive: false },
  )
  let drag = null,
    pinch = null
  const touches = new Map()
  const distance = () => {
    const [a, b] = [...touches.values()]
    return Math.hypot(a[0] - b[0], a[1] - b[1])
  }
  canvas.oncontextmenu = (e) => e.preventDefault()
  canvas.onpointerdown = (e) => {
    canvas.setPointerCapture(e.pointerId)
    touches.set(e.pointerId, [e.clientX, e.clientY])
    if (touches.size > 1) {
      drag = null
      pinch = distance()
      return
    }
    const id = pick(e),
      type = parts.get(id)?.type || '',
      pan = e.shiftKey || e.button === 2
    const scratch = playing && !pan && type === 'jog_wheel'
    const adjust =
      playing &&
      !pan &&
      /^(deck_(left|right)\.pitch_fader|mixer\.(ch[12]_(level|low|mid|high|fx)|main_level|crossfader|fader_ch[12]))$/.test(
        id,
      )
    drag = {
      id,
      type,
      pan,
      scratch,
      adjust,
      x: e.clientX,
      y: e.clientY,
      prev: scratch ? theta(e, id) : 0,
      start: engine.value(id),
      moved: false,
      ox: goal.x,
      oz: goal.z,
      a: goal.a,
      e: goal.e,
    }
  }
  canvas.onpointermove = (e) => {
    if (!touches.has(e.pointerId)) return
    touches.set(e.pointerId, [e.clientX, e.clientY])
    if (touches.size > 1) {
      const next = distance()
      if (pinch && next) zoom(next / pinch)
      pinch = next
      return
    }
    if (!drag) return
    const { id, type, x, y, pan, scratch, adjust } = drag,
      dx = e.clientX - x,
      dy = e.clientY - y
    if (!drag.moved && Math.hypot(dx, dy) < 3) return
    drag.moved = true
    if (scratch) {
      const a = theta(e, id),
        da = a - drag.prev
      engine.turn(id.startsWith('deck_left') ? 'L' : 'R', Math.atan2(Math.sin(da), Math.cos(da)))
      drag.prev = a
      refresh = true
    } else if (adjust) {
      let delta = -dy / 120
      if (type.includes('fader')) {
        const p = items.get(id).getWorldPosition(new V()),
          axis =
            type === 'crossfader' ? new V(45, 0, 0) : new V(0, 0, type === 'pitch_fader' ? 100 : -45)
        const q = p.clone().add(axis).project(camera)
        p.project(camera)
        const vx = ((q.x - p.x) * wide) / 2,
          vy = ((p.y - q.y) * high) / 2
        delta = (dx * vx + dy * vy) / Math.max(64, vx * vx + vy * vy)
      }
      engine.set(id, drag.start + delta)
      refresh = true
    } else if (pan) {
      const scale = pose.w / pose.zoom / wide
      goal.x = drag.ox - scale * (dx * Math.cos(goal.a) + dy * Math.sin(goal.a))
      goal.z = drag.oz - scale * (dy * Math.cos(goal.a) - dx * Math.sin(goal.a))
    } else {
      goal.a = drag.a - dx * 0.009
      goal.e = tap(drag.e + dy * 0.009, 0.012, 1.57075)
      currentView = ''
    }
    dirty = true
  }
  canvas.onpointerup = (e) => {
    touches.delete(e.pointerId)
    const d = drag
    drag = null
    if (!d || d.moved || d.pan) return
    if (!playing) {
      api.select?.(d.id)
      return
    }
    if (!d.id || d.adjust) return
    if (d.scratch) {
      if (detail) fit('top')
      else focus(d.id)
      return
    }
    if (!engine.press(d.id)) {
      toast('This part is for inspection only')
      return
    }
    const o = items.get(d.id)
    o.position.y = 89.1
    clearTimeout(o._timer)
    o._timer = setTimeout(() => {
      o.position.y = 90.5
      dirty = true
    }, 120)
    refresh = true
  }
  canvas.onpointercancel = (e) => {
    touches.delete(e.pointerId)
    drag = null
  }
  // Export visible meshes in metres. Use the stock LCDs to keep local track names private.
  async function exportModel() {
    const pack = new T.Scene(),
      tints = new Map()
    for (const src of [twin.scene, kit.scene]) {
      const g = src.clone()
      g.scale.setScalar(1)
      g.traverseVisible((o) => {
        const n = name(o)
        if (idle.has(n)) o.material = idle.get(n)
        if (!o.isMesh || !o.material.name.startsWith('Silkscreen')) return
        const m = o.material
        if (Math.max(...m.color.toArray()) <= 1) return
        if (!tints.has(m.map)) {
          const img = m.map.image,
            texture = document.createElement('canvas')
          texture.width = img.width
          texture.height = img.height
          const ctx = texture.getContext('2d')
          ctx.drawImage(img, 0, 0)
          const buf = ctx.getImageData(0, 0, img.width, img.height)
          const lut = m.color.toArray().map((k) =>
            Array.from({ length: 256 }, (_, i) => {
              const v = i / 255,
                a = k * (v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)
              return Math.round(255 * (a < 0.0031308 ? 12.92 * a : 1.055 * a ** (1 / 2.4) - 0.055))
            }),
          )
          for (let i = 0; i < buf.data.length; i += 4)
            for (let k = 0; k < 3; k++) buf.data[i + k] = lut[k][buf.data[i + k]]
          ctx.putImageData(buf, 0, 0)
          const map = new T.CanvasTexture(texture)
          map.flipY = false
          map.colorSpace = T.SRGBColorSpace
          tints.set(m.map, map)
        }
        o.material = m.clone()
        o.material.map = tints.get(m.map)
        o.material.color.set(0xffffff)
      })
      pack.add(g)
    }
    pack.updateMatrixWorld(true)
    const data = await new GLTFExporter().parseAsync(pack, {
      binary: true,
      onlyVisible: true,
      trs: true,
    })
    for (const tex of tints.values()) tex.dispose()
    return new Blob([data], { type: 'model/gltf-binary' })
  }
  const api = {
    exportModel,
    explode,
    fit,
    focus,
    apply,
    zoom,
    mode(v) {
      playing = v
      refresh = true
    },
    refresh() {
      refresh = true
    },
    picture() {
      r.render(scene, camera)
      return canvas.toDataURL('image/png')
    },
  }
  return api
}
