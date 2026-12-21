// Inspect assembled controls with the same loader, poses, role resolver and
// Web Audio state machine used by the editor. See PERFORMANCE.md for the scope.
import { readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { parseArgs } from 'node:util'
import { createCanvas, loadImage } from '@napi-rs/canvas'
import * as T from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { assembly, unpack, label } from '../lab/assembly.js'
import {
  recipe,
  compile,
  validate,
  indexCatalog,
  validRoles,
  bankRole,
  sideOf,
  continuous,
} from '../lab/project.js'
import { checkLayout, footprint, clearance } from '../catalog/fit.js'
import { DeckEngine } from '../web/audio.js'
import { TestContext } from './audio-clock.mjs'
const { values: opt } = parseArgs({
  options: {
    models: { type: 'string', default: 'dist/BuilderV3/models' },
    catalog: { type: 'string', default: 'dist/BuilderV3/catalog.json' },
    device: { type: 'string' },
    recipe: { type: 'string' },
    out: { type: 'string' },
  },
})
globalThis.self = globalThis
globalThis.createImageBitmap = async (blob) => loadImage(Buffer.from(await blob.arrayBuffer()))
globalThis.document = {
  createElement(name) {
    if (name !== 'canvas') throw Error(name)
    return createCanvas(8, 8)
  },
}
const json = (path) => JSON.parse(readFileSync(path))
const cat = json(opt.catalog),
  db = indexCatalog(cat)
const plans = opt.recipe
  ? [json(opt.recipe)]
  : opt.device
    ? [recipe(opt.device)]
    : (cat.shipped || cat.devices.map((d) => d.id)).map((id) => recipe(id))
const round = (n) => Math.round(n * 100) / 100
const v = (...args) => new T.Vector3(...args)
const directions = {
  top: v(0, 1, 0),
  front: v(0, 0, 1),
  rear: v(0, 0, -1),
  right: v(1, 0, 0),
  left: v(-1, 0, 0),
}
async function device(id, refined) {
  const bytes = readFileSync(join(opt.models, id + '.glb'))
  const gltf = await new GLTFLoader().parseAsync(
    bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.length),
    '',
  )
  return unpack(gltf, db.devices.get(id), refined)
}
// As in stage.pick, the first visible triangle owns a pointer event. An
// untagged faceplate or glass can intercept a click even if transparent.
function probe(s) {
  s.root.updateMatrixWorld(true)
  const surfaces = []
  s.root.traverseVisible((o) => {
    if (o.isMesh) surfaces.push([o, new T.Box3().setFromObject(o)])
  })
  const caster = new T.Raycaster()
  return function (point, normal) {
    caster.set(point.clone().addScaledVector(normal, 1800), normal.clone().negate())
    const hits = []
    for (const [mesh, box] of surfaces) {
      if (caster.ray.intersectsBox(box)) caster.intersectObject(mesh, false, hits)
    }
    const object = hits[0]?.object
    if (!object) return ''
    let slot
    for (let o = object; o; o = o.parent) if (o.userData.slot) slot = o.userData.slot
    return slot || '@' + label(object)
  }
}
function pick(a, ray) {
  const { p, o, cap } = a
  const normal = directions[p.face]
  if (!normal) throw Error('Unsupported face ' + p.face)
  const right = p.face === 'left' || p.face === 'right' ? v(0, 0, 1) : v(1, 0, 0)
  const down = p.face === 'top' ? v(0, 0, 1) : v(0, -1, 0)
  const bounds = new T.Box3().setFromObject(cap || o, true)
  const center = (cap || o).getWorldPosition(v())
  if (bounds.isEmpty()) return { direct: '', angled: 0, pickable: false }
  const extreme = normal.dot(bounds.getCenter(v())) + Math.abs(normal.dot(bounds.getSize(v()))) / 2
  center.addScaledVector(normal, extreme - center.dot(normal) - 0.3)
  const direct = ray(center, normal)
  const bin = [],
    alternates = []
  for (let i = 0; i < 8; i++) {
    const t = (i * Math.PI) / 4
    const dx = Math.cos(t),
      dy = Math.sin(t)
    const approach = normal
      .clone()
      .addScaledVector(right, 0.84 * dx)
      .addScaledVector(down, 0.84 * dy)
      .normalize()
    bin.push(ray(center, approach))
    if (direct !== p.id && !alternates.includes(p.id)) {
      const offset = center
        .clone()
        .addScaledVector(right, 0.31 * p.w * dx)
        .addScaledVector(down, 0.31 * p.d * dy)
      alternates.push(ray(offset, normal))
    }
  }
  const angled = bin.filter((id) => id === p.id).length
  let edge = false
  if (direct !== p.id && !angled && !alternates.includes(p.id)) {
    // Two-column indicators, rings and recessed sockets have no surface at
    // the geometric center. Try individual visible submesh faces and rims.
    o.traverseVisible((m) => {
      if (!m.isMesh || edge) return
      const bounds = new T.Box3().setFromObject(m, true)
      const local = bounds.getCenter(v()),
        size = bounds.getSize(v())
      for (const f of [0, 0.42, -0.42]) {
        const target = local.clone().addScaledVector(right, Math.abs(right.dot(size)) * f)
        if (ray(target, normal) === p.id) {
          edge = true
          break
        }
      }
    })
  }
  return {
    direct,
    angled,
    pickable: direct === p.id || angled > 0 || alternates.includes(p.id) || edge,
    edge,
  }
}
function operate(s, a, engine) {
  const { p, o, rotor, cap } = a,
    role = bankRole(p.role, engine.banks),
    side = sideOf(role)
  const row = { role: p.role, signals: a.signals.length }
  if (!role) {
    row.mode = a.pickup
      ? 'arm'
      : a.toggleLamp
        ? 'lamp'
        : /meter|display|screen/.test(p.type)
          ? 'indicator'
          : 'static'
    if (a.toggleLamp) {
      a.toggleLamp()
      a.toggleLamp()
    }
    return row
  }
  if (!validRoles(p).some(([r]) => r === p.role)) row.error = 'role incompatible with physical control'
  if (/(?:screen|\.pads)$/.test(role)) {
    row.mode = 'display'
    return row
  }
  let ok = true
  if (role.endsWith('.jog')) {
    row.mode = 'rotate'
    const start = rotor?.rotation.y
    engine.grab(side)
    engine.turn(side, 0.7)
    s.tick(true, 0)
    row.radians = round(Math.abs((rotor?.rotation.y ?? 0) - start))
    engine.release(side)
    if (!row.radians) row.error = 'stationary rotor'
  } else if (continuous(role)) {
    row.mode = p.axis ? 'slide' : 'adjust'
    ok = engine.set(role, 0)
    s.tick(true, 0)
    const pos = cap?.position.clone(),
      angle = o.quaternion.clone()
    ok = engine.set(role, 1) && ok
    s.tick(true, 0)
    if (p.axis) {
      row.travel = round(cap?.position.distanceTo(pos) || 0)
      if (!row.travel || Math.abs(row.travel - p.travel) > 0.02)
        row.error = 'slider travel differs from catalog'
    } else {
      if (a.actuator?.type === 'stick') {
        row.radians = round(Math.abs(a.actuator.amount * 0.23))
        row.mode = 'tilt'
      } else row.radians = round(angle.angleTo(o.quaternion))
      if (!row.radians) row.motion = 'no visible rotation'
    }
    engine.set(role, 0.5)
  } else {
    row.mode = 'press'
    const lit = engine.lit(role)
    const start = a.actuator?.moving[0].position.clone()
    if (role.endsWith('.slip_reverse')) {
      engine.seek(side, 5)
      if (!engine.state(side).playing) engine.toggle(side)
      ok = engine.hold(role, true)
      row.engaged = engine.state(side).reverse
      engine.hold(role, false)
    } else ok = engine.press(role)
    if (role.endsWith('.load')) row.mode = 'local file picker'
    if (lit !== engine.lit(role)) row.toggled = true
    if (a.actuator) {
      s.tick(true, 0)
      row.mode = 'switch'
      row.travel = round(start.distanceTo(a.actuator.moving[0].position))
      if (!row.travel) row.motion = 'switch position unchanged'
    }
  }
  if (row.motion) row.error = row.motion
  if (!ok) row.error = 'engine declined ' + role
  return row
}
async function inspect(plan) {
  const board = compile(db, validate(db, plan))
  const assets = new Map()
  const ids = new Set(board.parts.map((p) => p.src.device))
  if (!board.custom) ids.add(board.id)
  for (const id of ids) assets.set(id, await device(id, board.look.refined))
  const engine = new DeckEngine(4, () => new TestContext())
  const picker = []
  engine.requestTrack = (side) => { picker.push(side); return true }
  engine.mechanicsLayout(board.parts)
  engine.monitorLayout(board.parts)
  const s = assembly(board, assets, engine)
  s.tick(true, 0)
  const ray = probe(s),
    rows = []
  for (const a of s.parts.values()) {
    const { p } = a
    const row = {
      id: p.id,
      source: p.src.device + '/' + p.src.id,
      type: p.type,
      face: p.face,
      ...pick(a, ray),
    }
    if (a.o.userData.slot !== p.id) row.error = 'missing slot'
    if (p.face === 'top') {
      const off = Math.hypot(
        a.o.position.x + board.width / 2 - p.x,
        a.o.position.z + board.depth / 2 - p.y,
      )
      if (off > 0.05) row.offset = round(off)
    }
    rows.push(row)
  }
  for (const row of rows) {
    try {
      const previous = picker.length
      Object.assign(row, operate(s, s.parts.get(row.id), engine))
      if (row.mode === 'local file picker' &&
          (picker.length !== previous+1 || picker.at(-1)!==sideOf(bankRole(row.role,engine.banks))))
        row.error = 'File picker dispatched to the wrong deck'
    } catch (e) {
      row.error = e.message
    }
  }
  for (const a of s.parts.values()) {
    if (a.fxChannel == null) continue
    const row = rows.find((r) => r.id === a.p.id)
    row.mode = 'indicator'
    engine.set('mixer.fx_route', 4 / 6)
    s.tick(true, 0)
    const dim = a.signals.length && a.signals.every(([node, , , off]) => node.material === off)
    engine.set('mixer.fx_route', 1)
    if (!engine.lit('mixer.fx_on')) engine.press('mixer.fx_on')
    s.tick(true, 0)
    const light = a.signals.every(([node, , on]) => node.material === on)
    if (!dim || !light) row.error = 'effect indicator state did not follow routing'
  }
  const shared = []
  for (const [i, p] of board.parts.entries())
    for (const other of board.parts.slice(i + 1)) {
      if (p.face !== other.face) continue
      const gap = clearance(footprint(p), footprint(other))
      if (gap < -0.05) shared.push({ a: p.id, b: other.id, overlap: round(-gap) })
    }
  const count = (predicate) => rows.filter(predicate).length
  const summary = {
    id: board.id,
    total: rows.length,
    top: count((r) => r.face === 'top'),
    routed: count((r) => r.role && r.mode !== 'display'),
    errors: count((r) => r.error),
    blocked: count((r) => !r.pickable),
    blockedRouted: count((r) => !r.pickable && r.role && r.mode !== 'display'),
    overlapPairs: shared.length,
    offset: count((r) => r.offset),
    layout: checkLayout(board).ok,
  }
  engine.destroy()
  s.dispose()
  for (const m of assets.values()) m.dispose()
  return { summary, shared, rows }
}
const results = []
for (const plan of plans) {
  try {
    const result = await inspect(plan)
    console.log(JSON.stringify(result.summary))
    if (result.summary.errors || result.summary.blockedRouted || !result.summary.layout)
      process.exitCode = 1
    results.push(result)
  } catch (e) {
    console.error(plan.base, e)
    results.push({ summary: { id: plan.base, error: e.message } })
    process.exitCode = 1
  }
}
if (opt.out) writeFileSync(opt.out, JSON.stringify(results, null, 2) + '\n')
