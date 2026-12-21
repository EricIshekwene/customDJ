// Mac trackpads emit wheel deltas for two-finger gestures and Ctrl+wheel
// for browser pinch in Chromium. Safari provides gesture events instead.
// CameraControls owns the orbit radius, target and interpolation. We route
// events here so audio and camera input never compete for one drag.
import { gesture } from './gestures.js'
import * as T from 'three'
import CameraControls from 'camera-controls'
CameraControls.install({ THREE: T })
const V = T.Vector3,
  clamp = T.MathUtils.clamp,
  $ = (id) => document.getElementById(id)
const quarter = Math.PI / 2
const views = {
  angle: [-0.46, 0.71],
  top: [0, quarter - 0.00001],
  front: [0, 0.031],
  rear: [Math.PI, 0.031],
  left: [-quarter, 0.052],
  right: [quarter, 0.052],
  bottom: [0, -quarter + 0.00001],
}
const labels = {
  angle: 'Angled',
  top: 'Top',
  front: 'Front',
  rear: 'Rear',
  left: 'Left',
  right: 'Right',
  bottom: 'Base',
}
function compass(canvas, visit, rotate) {
  const c = canvas.getContext('2d')
  const faces = [
    ['front', [0, 0, 1]],
    ['right', [1, 0, 0]],
    ['rear', [0, 0, -1]],
    ['left', [-1, 0, 0]],
    ['top', [0, 1, 0]],
    ['bottom', [0, -1, 0]],
  ]
  let paths = [],
    start = null
  function draw(a, e) {
    c.setTransform(3, 0, 0, 3, 132, 132)
    c.clearRect(-44, -44, 88, 88)
    const right = new V(Math.cos(a), 0, -Math.sin(a)),
      up = new V(-Math.sin(a) * Math.sin(e), Math.cos(e), -Math.cos(a) * Math.sin(e)),
      eye = right.clone().cross(up)
    paths = []
    for (const [name, axis] of faces) {
      const normal = new V(...axis),
        f = normal.dot(eye)
      if (f < 0.001) continue
      const v = normal.y === 0 ? new V(0, 1, 0) : new V(0, 0, -normal.y)
      const u = v.clone().cross(normal)
      const proj = (t) => [t.dot(right), -t.dot(up)]
      const [ux, uy] = proj(u),
        [vx, vy] = proj(v),
        [x, y] = proj(normal.clone().multiplyScalar(24))
      const corners = [
        [-24, -24],
        [24, -24],
        [24, 24],
        [-24, 24],
      ].map(([i, j]) => [x + ux * i + vx * j, y + uy * i + vy * j])
      const path = new Path2D()
      for (const [i, j] of corners) path.lineTo(i, j)
      path.closePath()
      c.lineJoin = 'round'
      c.lineWidth = 1.1
      c.strokeStyle = '#818da4'
      c.fillStyle =
        f > 0.99 ? '#dce6ff' : name === 'top' ? '#fcfdff' : name === 'front' ? '#dfe6f0' : '#cbd5e3'
      c.fill(path)
      c.stroke(path)
      paths.push([path, name])
      if (f > 0.21) {
        c.save()
        c.transform(ux, uy, -vx, -vy, x, y)
        c.font = 'bold 10px -apple-system,Arial,sans-serif'
        c.textAlign = 'center'
        c.textBaseline = 'middle'
        c.fillStyle = f > 0.99 ? '#184bc2' : '#253047'
        c.fillText(labels[name].toUpperCase(), 0, 0.8, 40)
        c.restore()
      }
    }
  }
  canvas.onpointerdown = (e) => {
    canvas.setPointerCapture(e.pointerId)
    start = { x: e.clientX, y: e.clientY, moved: false }
  }
  canvas.onpointermove = (e) => {
    if (!start) return
    const dx = e.clientX - start.x,
      dy = e.clientY - start.y
    if (!start.moved && Math.hypot(dx, dy) < 3) return
    rotate(-dx * 0.021, dy * 0.021)
    start = { x: e.clientX, y: e.clientY, moved: true }
  }
  canvas.onpointerup = (e) => {
    const tap = start && !start.moved
    start = null
    if (!tap) return
    const rect = canvas.getBoundingClientRect()
    const hit = paths.find(([path]) =>
      c.isPointInPath(
        path,
        ((e.clientX - rect.left) * 264) / rect.width,
        ((e.clientY - rect.top) * 264) / rect.height,
      ),
    )
    if (hit) visit(hit[1])
  }
  canvas.onpointercancel = () => {
    start = null
  }
  return draw
}
export function navigation(canvas, camera, invalidate, getSpan, closeSplit, getBounds=null, surface=null) {
  camera.position.set(-728, 1134, 1422)
  const cam = new CameraControls(camera)
  cam.minDistance = 53
  cam.maxDistance = 6500
  const motion = matchMedia('(prefers-reduced-motion: reduce)')
  const animate = () => !motion.matches
  let w = canvas.clientWidth,
    h = canvas.clientHeight,
    mode = 'angle',
    inspect = false,
    last = 0,
    detail = false
  let wheel = 'orbit',
    nativePinch = 0,
    saved = null,
    navOnly = false
  try {
    wheel = localStorage.getItem('customdj.controls') || wheel
  } catch {}
  let anchor = null
  const speed = $('speed')
  try {
    speed.value = localStorage.getItem('customdj.speed') || '1'
  } catch {}
  speed.oninput = () => {
    try {
      localStorage.setItem('customdj.speed', speed.value)
    } catch {}
  }
  const wheelSel = $('gesture')
  if (!['orbit', 'pan', 'zoom'].includes(wheel)) wheel = 'orbit'
  wheelSel.value = wheel
  wheelSel.onchange = () => {
    wheel = wheelSel.value
    try {
      localStorage.setItem('customdj.controls', wheel)
    } catch {}
    hint()
  }
  function hint() {
    $('hint').textContent =
      wheel === 'zoom'
        ? 'Scroll to zoom   ·   Drag to orbit   ·   Shift-drag to pan'
        : 'Two fingers to ' +
          wheel +
          '   ·   Pinch to zoom   ·   ' +
          (wheel === 'orbit' ? 'Shift-drag to pan' : 'Drag to orbit')
  }
  hint()
  function setNav(v) {
    navOnly = v
    $('navlock').setAttribute('aria-pressed', v)
    $('navlock').title = v ? 'Resume using deck controls' : 'Lock controls while inspecting'
    $('navlock').querySelector('span').textContent = v ? 'Inspecting' : 'Inspect'
    canvas.style.cursor = v ? 'move' : 'grab'
  }
  $('navlock').onclick = () => setNav(!navOnly)
  $('navhelp').onclick = () => $('manual').showModal()
  const get = () => cam.getSpherical(new T.Spherical(), true)
  const center = () => cam.getTarget(new V(), true)
  function rotate(da, de) {
    anchor = null
    const s = get()
    mode = ''
    cam.smoothTime = 0.085
    cam.rotateTo(s.theta + da, clamp(s.phi - de, 0.00001, Math.PI - 0.00001), animate())
    invalidate()
  }
  function direct(x, y, z, a, e, d, immediate = false) {
    anchor = null
    cam.smoothTime = 0.17
    const s = get(),
      theta = s.theta + Math.atan2(Math.sin(a - s.theta), Math.cos(a - s.theta))
    const smooth = animate() && !immediate
    cam.moveTo(x, y, z, smooth)
    cam.rotateTo(theta, quarter - e, smooth)
    cam.dollyTo(d, smooth)
    invalidate()
  }
  function distance(width, height, isClose = false) {
    const usable = isClose
      ? Math.max(0.68, 1 - (h < 470 ? 97 : 159) / h)
      : Math.max(0.61, 1 - (h < 470 ? 103 : 165) / h)
    return Math.max(width, (height * w) / h / usable) * 1.92
  }
  function fit(view = 'angle', immediate = false) {
    closeSplit()
    detail = false
    mode = view
    saved = null
    const [a, e] = views[view] || views.angle
    const side = view === 'left' || view === 'right',
      flat = view === 'top' || view === 'bottom',
      angled = view === 'angle',
      span = getSpan()
    if(getBounds){
      const {width,depth,height,bounds}=getBounds()
      const elevation=angled?(w/h>1.52?.64:.79):e
      const azimuth=angled?(width>depth*1.6?-.355:-.435):a
      const at=height*.57,ca=Math.cos(azimuth),sa=Math.sin(azimuth),ce=Math.cos(elevation),se=Math.sin(elevation)
      let distance=100
      const verticalSpace=Math.max(.55,1-(h<450?106:166)/h)
      // The rear hood on a media player can project beyond the faceplate.
      // Enclose it and other overhangs without moving the orbit centre.
      const box = new T.Box3(new V(-width/2, 0, -depth/2-10), new V(width/2, height+18, depth/2+14))
      if (bounds) box.union(bounds)
      const {min, max} = box
      for(const x of [min.x,max.x])for(const z of [min.z,max.z])for(const y of [min.y-at,max.y-at]){
        const u=ca*x-sa*z,v=ce*y-se*(sa*x+ca*z),toward=se*y+ce*(sa*x+ca*z)
        distance=Math.max(distance,toward+3.84*Math.max(Math.abs(u)/.91,Math.abs(v)*w/h/verticalSpace))
      }
      // An extra-wide window can require more than the original 6.5 m
      // to see the entire panel. Keep room for zooming out after Fit.
      if (surface) {
        cam.maxDistance = Math.max(6500, distance * 1.5)
        camera.far = Math.max(18000, cam.maxDistance + 2400)
        camera.updateProjectionMatrix()
      }
      direct(0,at,0,azimuth,elevation,distance,immediate)
      return
    }
    const width = side
      ? 460 + span / 3.84
      : angled
        ? 0.99 * span + 188
        : flat
          ? span * 1.14
          : span * 1.13 + 95
    const height = side ? 190 : flat ? 438 : angled ? 346 + span * 0.235 : 190
    direct(
      0,
      angled ? 32 : 54,
      0,
      angled && w / h > 1.52 ? -0.345 : a,
      angled && w / h > 1.52 ? 0.6 : e,
      distance(width, height),
      immediate,
    )
  }
  function focus(x, y, z, a, e, width, height, isClose = true) {
    if (!detail) saved = mode === 'exploded' ? null : { p: center(), s: get(), mode }
    closeSplit()
    detail = isClose
    mode = ''
    direct(x, y, z, a, e, distance(width, height, isClose))
  }
  function exploded() {
    mode = 'exploded'
    detail = false
    direct(0, 146, 0, -0.36, 0.395, distance(getSpan() + 212, getBounds ? getBounds().depth*.44+365 : 545))
  }
  function back() {
    closeSplit()
    if (!saved || !detail) {
      fit()
      return
    }
    const { p, s, mode: prior } = saved
    if (prior in views) {
      fit(prior)
      return
    }
    mode = prior
    detail = false
    saved = null
    direct(p.x, p.y, p.z, s.theta, quarter - s.phi, s.radius)
  }
  function axes() {
    const s = get(),
      a = s.theta,
      e = quarter - s.phi
    return [
      new V(Math.cos(a), 0, -Math.sin(a)),
      new V(-Math.sin(a) * Math.sin(e), Math.cos(e), -Math.cos(a) * Math.sin(e)),
    ]
  }
  function pan(dx, dy) {
    anchor = null
    mode = ''
    const [right, up] = axes(),
      scale = get().radius / (1.92 * w)
    const p = center()
      .addScaledVector(right, -dx * scale)
      .addScaledVector(up, dy * scale)
    p.clamp(new V(-getSpan() / 2 - 38, -30, -(getBounds?getBounds().depth/2+35:235)), new V(getSpan() / 2 + 38, 300, getBounds?getBounds().depth/2+35:235))
    cam.smoothTime = 0.068
    cam.moveTo(p.x, p.y, p.z, animate())
    invalidate()
  }
  function zoom(f, clientX, clientY) {
    if (!Number.isFinite(f) || f <= 0 || !w || !h) return
    const d = get().radius
    const limit = surface ? cam.maxDistance : Math.max(1970, distance(getSpan() * 1.2, 565) * 1.42)
    const next = clamp(d / f, cam.minDistance, limit)
    if (clientX == null) anchor = null
    if (clientX != null && next !== d) {
      const rect = canvas.getBoundingClientRect(),
        [right, up] = axes()
      const dx = clientX - rect.left - w / 2,
        dy = clientY - rect.top - h / 2
      // Move both eye and orbit centre towards the same point on the
      // visible mesh. In perspective this leaves its projection unchanged,
      // including on a raised display viewed obliquely. Reuse one ray hit
      // through an uninterrupted pinch instead of tracing every wheel event.
      if (surface) {
        const now = performance.now()
        if (!anchor || now-anchor.time > 160 || Math.hypot(clientX-anchor.x,clientY-anchor.y) > 3)
          anchor = { x: clientX, y: clientY, point: surface(clientX,clientY) }
        anchor.time = now
      }
      const scale = (d - next) / (1.92 * w)
      const p = center()
      if (anchor?.point) p.lerp(anchor.point, 1-next/d)
      else p.addScaledVector(right, dx * scale).addScaledVector(up, -dy * scale)
      // Bound extrapolation into empty space. An inward zoom on a visible
      // part is already bounded, including the upper layers of an explosion.
      if (!anchor?.point || next > d)
        p.clamp(new V(-getSpan() / 2 - 20, 0, -(getBounds?getBounds().depth/2+20:210)), new V(getSpan() / 2 + 20, 275, getBounds?getBounds().depth/2+20:210))
      cam.moveTo(p.x, p.y, p.z, animate())
    }
    mode = ''
    cam.smoothTime = 0.075
    cam.dollyTo(next, animate())
    invalidate()
  }
  canvas.addEventListener(
    'wheel',
    (e) => {
      e.preventDefault()
      if (nativePinch) return
      const [intent, ...args] = gesture(e, wheel, Number(speed.value))
      const actions = { zoom, pan, rotate }
      actions[intent](...args)
    },
    { passive: false },
  )
  canvas.addEventListener(
    'gesturestart',
    (e) => {
      e.preventDefault()
      nativePinch = e.scale || 1
    },
    { passive: false },
  )
  canvas.addEventListener(
    'gesturechange',
    (e) => {
      e.preventDefault()
      if (nativePinch) zoom(Math.pow(e.scale / nativePinch, Number(speed.value)), e.clientX, e.clientY)
      nativePinch = e.scale || 1
    },
    { passive: false },
  )
  canvas.addEventListener(
    'gestureend',
    (e) => {
      e.preventDefault()
      nativePinch = 0
      anchor = null
    },
    { passive: false },
  )
  canvas.addEventListener('dblclick', (e) => {
    if (!navOnly && inspect) return
    if (detail) return
    zoom(2, e.clientX, e.clientY)
  })
  const cube = compass($('cube'), (v) => $(v + 'Snap').click(), rotate)
  window.addEventListener('keydown', (e) => {
    if (
      e.ctrlKey ||
      e.metaKey ||
      e.altKey ||
      document.querySelector('dialog[open]') ||
      /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)
    )
      return
    const arrows = {
      ArrowLeft: [-0.23, 0],
      ArrowRight: [0.23, 0],
      ArrowUp: [0, 0.19],
      ArrowDown: [0, -0.19],
    }
    if(e.target.getAttribute('role')==='slider')return
    if (arrows[e.key]) {
      e.preventDefault()
      const [x, y] = arrows[e.key]
      if (e.shiftKey) pan(-x * 220, y * 220)
      else rotate(x, y)
    }
    if (e.key === '+' || e.key === '=') zoom(1.23)
    if (e.key === '-') zoom(1 / 1.23)
    if (e.key.toLowerCase() === 'f') $('fit').click()
    if (e.key === '?') $('navhelp').click()
    if (e.key.toLowerCase() === 'i' && inspect) setNav(!navOnly)
    if (e.key === '/') {
      e.preventDefault()
      $('jump').click()
    }
  })
  function resize() {
    anchor = null
    w = canvas.clientWidth
    h = canvas.clientHeight
    if (!w || !h) return
    camera.aspect = w / h
    camera.fov = (2 * Math.atan(h / (3.84 * w)) * 180) / Math.PI
    camera.updateProjectionMatrix()
    if (mode in views) fit(mode, true)
    else if (mode === 'exploded') exploded()
    invalidate()
  }
  function update() {
    const now = performance.now(),
      dt = clamp((now - last) / 1000, 0.001, 0.05)
    last = now
    const active = cam.update(dt)
    camera.updateMatrixWorld()
    const s = cam.getSpherical(new T.Spherical(), false)
    if(getBounds){
      // At whole-controller scale a 3 mm near plane collapses the depth
      // difference between the key, diffuser, and printed legends.
      const near=clamp(s.radius*.105,2,240)
      if(Math.abs(near-camera.near)>.2){camera.near=near;camera.updateProjectionMatrix()}
    }
    cube(s.theta, quarter - s.phi)
    $('stage').classList.toggle('detail', detail || s.radius < getSpan() * 1.9)
    $('returnView').hidden = !detail
    for (const btn of document.querySelectorAll('[data-view]'))
      btn.setAttribute('aria-pressed', btn.dataset.view === mode)
    return active
  }
  return {
    fit,
    focus,
    rotate,
    pan,
    zoom,
    resize,
    update,
    back,
    exploded,
    hint,
    mode(p) {
      inspect = p
      setNav(false)
      hint()
    },
    get locked() {
      return navOnly
    },
    get detail() {
      return detail
    },
  }
}
