import {openingsExpected,unsupportedExpected} from '../catalog/inventory.mjs'
import test from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { fileURLToPath } from 'node:url'
import { build } from './build.mjs'
import { wallFrame, wallPoint, wallPosition, wallOpening } from './walls.js'
import { nearestFree, checkLayout } from './fit.js'
import { clearance, verticalPanels } from './panels.js'
import { openings, cut } from '../lab/plate.js'
import { study, exportStudy } from './export.mjs'
import { indexCatalog, recipe, compose, editPart, addPart } from '../lab/project.js'

const data = build(),
  db = indexCatalog(data)
const rig = compose(
  db,
  ['cdj-3000', 'djm-s11', 'cdj-3000'].map((device, i) => ({
    device,
    section: 'Whole panel',
    side: i === 2 ? 'R' : 'L',
  })),
)
const panelRig = structuredClone(rig)
for (const [device, id, u, z] of [
  ['rane-four', 'rear.main_xlr_l', 320, -33],
  ['rane-four', 'rear.main_xlr_r', 360, -33],
  ['djm-s11', 'front.phones_6_35', 495, -28],
  ['ddj-flx2', 'left.master_out', 60, -28],
  ['reloop-ready', 'right.cue_mix', 80, -30],
]) {
  const p = db.devices.get(device).byId.get(id)
  const [width, depth, height] = panelRig.size
  const position = wallPosition({ width, depth, height }, p.face, u, z)
  addPart(panelRig, p, position.x, position.y, '', '', '', position.z)
}
const moved = panelRig.extra.at(-1)
editPart(panelRig, moved.uid, { y: 108, z: -33 })
const modified = recipe('rane-performer')
const knob = db.devices.get('ddj-flx4').parts.find((p) => p.type === 'knob' && p.face === 'top')
editPart(modified, 'mixer.ch1_high', { device: knob.device, part: knob.id })
editPart(modified, 'deck_left.pad_8', { removed: true })

test('every stored control is explicitly represented, omitted or outside the shell scope', () => {
  for (const d of data.devices) {
    const cad = study(recipe(d.id), db)
    const ids = [...cad.omittedOffPanel, ...cad.skippedTop]
    assert.deepEqual(cad.skippedTop, [], d.id)
    for (const p of [cad, ...cad.auxiliary, ...cad.vertical]) {
      const direct = new Set(p.holes.map((h) => h.id))
      assert.equal(p.holes.length, p.estimatedOpenings + p.recordedOpenings)
      assert.ok(p.shared.every((q) => q.reason && direct.has(q.host)))
      ids.push(...direct, ...p.shared.map((q) => q.id))
    }
    assert.equal(
      cad.wallControls,
      cad.vertical.reduce((n, a) => n + a.holes.length + a.skipped.length, 0),
    )
    assert.equal(
      cad.omittedOffPanel.length,
      cad.vertical.reduce((n, a) => n + a.unresolved.length, 0),
    )
    assert.deepEqual(ids.sort(), d.parts.map((p) => p.id).sort())
  }
  const updated = study(modified, db)
  assert.equal(updated.sourceParts, 190)
  assert.ok(updated.customized)
  assert.ok(!updated.holes.some((h) => h.id === 'deck_left.pad_8'))
  const combined = study(rig, db)
  assert.equal(combined.sourceParts, 205)
  assert.equal(combined.topControls, 205)
  assert.equal(combined.holes.length, 177)
  assert.equal(combined.shared.length, 2)
  assert.deepEqual(
    combined.auxiliary.map((a) => a.holes.length),
    [13, 13],
  )
  assert.deepEqual(combined.skippedTop, [])
})

test('meter apertures follow individual emitter positions and only intact assemblies share a host', () => {
  const meter = study(recipe('reloop-elite'), db)
  const leds = meter.holes.filter((p) => p.id.startsWith('mixer.level_meter'))
  assert.equal(leds.length, 36)
  assert.ok(leds.every((p) => p.est && p.basis && p.w === 1.5))
  for (let i = 1; i < leds.length; i++)
    assert.ok(leds.slice(0, i).every((q) => clearance(q, leds[i]) >= 0.08))
  const turn = study(recipe('sl-1200mk7'), db)
  const speed = turn.holes.find((h) => h.id === 'deck.speed_33')
  assert.equal(speed.w, 48.7)
  assert.ok(speed.est && turn.shared.some((p) => p.id === 'deck.speed_45' && p.host === speed.id))
  assert.ok(turn.shared.some((p) => p.id === 'deck.spindle' && p.host === 'deck.platter'))
  const stray = structuredClone(db.devices.get('sl-1200mk7'))
  stray.parts.find((p) => p.id === 'deck.spindle').moved = true
  assert.ok(
    openings(stray).unresolved.some((q) => q.id === 'deck.spindle' && q.reason.includes('deck.platter')),
  )
})
test('round openings clear diagonally while edge and overlap failures remain reported', () => {
  const point = (id, x, y) => ({
    id,
    x,
    y,
    w: 10,
    d: 10,
    face: 'top',
    type: 'button',
    cutout: { shape: 'round', w: 10, d: 10 },
  })
  const panel = {
    width: 50,
    depth: 50,
    parts: [point('a', 10, 10), point('b', 18, 18), point('c', 1, 1), point('d', 10, 20.07)],
  }
  const out = openings(panel)
  assert.deepEqual(
    out.holes.map((h) => h.id),
    ['a', 'b'],
  )
  assert.deepEqual(out.skipped, ['c', 'd'])
  assert.equal(cut(db.devices.get('rane-seventy-two-mkii').byId.get('screen')).dy, 14.56)
})
test('all measured display pods keep their cut coordinates when grouped and a solo donor stays on the main plate', () => {
  const pods = data.devices.filter((d) => openings(d).auxiliary.length)
  assert.deepEqual(pods.map(d=>d.id).sort(), ['cdj-2000nxs2','cdj-3000','cdj-3000x','denon-dj-prime-4','djs-1000','opus-quad','prime-2','prime-4-plus','sc-live-2','sc-live-4','sc5000-prime','sc6000-prime','sc6000m-prime','xdj-1000mk2','xdj-700','xdj-az','xdj-rx3','xdj-xz'])
  for (const d of pods) {
    const [a] = openings(d).auxiliary
    const plan = study(compose(db, [{ device: d.id, section: 'Whole panel' }]), db)
    const b = plan.auxiliary[0]
    assert.ok(b, d.id)
    assert.equal(a.holes.length, b.holes.length)
    for (const [i, h] of b.holes.entries())
      assert.ok(Math.hypot(a.holes[i].x - h.x, a.holes[i].y - h.y) < 0.02, d.id)
  }
  const solo = recipe('custom')
  addPart(solo, db.devices.get('cdj-3000').byId.get('hood.display'), 180, 110, '')
  const single = study(solo, db)
  assert.equal(single.auxiliary.length, 0)
  assert.equal(single.holes.length, 1)
})

test('wall projection matches the outside view with rear and right reversed', () => {
  const custom = { width: 480, depth: 240, height: 72, parts: [], kind: 'custom' }
  for (const [face, x] of [
    ['front', 55.3],
    ['rear', 415.3],
    ['left', 60],
    ['right', 180],
  ]) {
    const donor = data.devices
      .flatMap((d) => d.parts)
      .find((p) => p.face === face && p.type === 'socket')
    const pose = nearestFree(custom, donor, 60, -37)
    assert.deepEqual(pose, wallPosition(custom, face, 60, -37))
    const p = { ...donor, ...pose, id: 'test' + face }
    custom.parts.push(p)
    assert.deepEqual(wallPoint(wallFrame(custom, face), p), { x, y: 35.2 })
  }
  assert.ok(checkLayout(custom).ok)
  const panels = verticalPanels(custom)
  assert.equal(panels.length, 4)
  assert.deepEqual(
    panels.map((f) => f.holes[0].x),
    [55.3, 415.3, 60, 180],
  )
  assert.ok(panels.every((p) => p.holes[0].y === 35.2))
  const b = custom.parts[0]
  const duplicate = { ...b, id: 'duplicate' }
  assert.ok(checkLayout(custom, [...custom.parts, duplicate]).issues.some((i) => i.code === 'collision'))
  const shifted = nearestFree(custom, duplicate, 60, -37)
  assert.ok(checkLayout(custom, [...custom.parts, { ...duplicate, ...shifted }]).ok)
  for (const z of [-1, -63])
    assert.ok(checkLayout(custom, [{ ...b, z, moved: true }]).issues.some((i) => i.code === 'bounds'))
})
test('donors with wall apertures fit a reasonable custom chassis or report missing hardware', () => {
  let count = 0,
    unsupported = 0
  for (const p of data.devices.flatMap((d) => d.parts)) {
    if (p.face === 'top') continue
    const custom = { width: 480, depth: 240, height: 72, parts: [], kind: 'custom' }
    const position = nearestFree(custom, p, 1, 0)
    assert.ok(position, p.id)
    custom.parts.push({ ...p, ...position, id: 'new1', extra: true })
    assert.ok(checkLayout(custom).ok, p.id)
    const [plate] = verticalPanels(custom)
    if (!wallOpening(p)) {
      assert.equal(plate.unresolved.length, 1)
      unsupported++
      continue
    }
    assert.equal(plate.holes.length, 1, p.id)
    count++
  }
  assert.equal(count, openingsExpected)
  assert.equal(unsupported, unsupportedExpected)
})

test('wall positions persist in recipes, including a moved right side control', () => {
  const saved = JSON.parse(JSON.stringify(panelRig))
  const plan = study(saved, db)
  assert.equal(plan.wallControls, 5)
  assert.deepEqual(plan.omittedOffPanel, [])
  assert.equal(plan.vertical.length, 4)
  const [p] = plan.vertical.find((w) => w.face === 'right').holes
  assert.equal(p.x, plan.depth - 108)
  assert.equal(p.y, 31.2)
  editPart(saved, moved.uid, { y: 108, z: -2 })
  assert.throws(() => study(saved, db), /Resolve layout issues first/)
})

test('rejected or ambiguous layouts never produce a STEP', () => {
  const bad = recipe('custom')
  addPart(bad, knob, 30, 30, '')
  addPart(bad, knob, 30, 30, '')
  assert.throws(() => study(bad, db), /Resolve layout issues first/)
  assert.throws(() => study({ ...bad, version: 1 }, db))
  const proc = spawnSync(process.execPath, [fileURLToPath(new URL('export.mjs', import.meta.url))], {
    input: JSON.stringify(bad),
    encoding: 'utf8',
  })
  assert.equal(proc.status, 1)
  assert.equal(proc.stdout, '')
  assert.match(proc.stderr, /Resolve layout issues first/)
})

// Set CAD_PYTHON to exercise actual STEP creation. CAD_ALL=1 repeats this for
// all reviewed presets in isolated processes. The pure recipe tests always run.
if (process.env.CAD_PYTHON) {
  const examples = process.env.CAD_ALL
    ? data.devices.map((d) => recipe(d.id))
    : [recipe('rane-four'), recipe('ddj-flx4'), recipe('rane-performer')]
  const compact = { ...recipe('custom'), size: [314, 86, 35] }
  for (const r of [compact, ...examples, modified, rig, panelRig]) {
    const title =
      r === modified
        ? 'altered Performer'
        : r === rig
          ? 'CDJ / S11 / CDJ'
          : r === panelRig
            ? 'moved connectors on four walls'
            : r.base
    test('STEP round trip — ' + title, () => {
      const plan = study(r, db)
      const { step, auxiliary, walls, report } = exportStudy(plan)
      const { verification: v } = report
      assert.ok(v.passed)
      assert.equal(v.solids, 14)
      if (plan.auxiliary.length) {
        assert.equal(v.auxiliary.solids, plan.auxiliary.length)
        assert.equal(
          v.auxiliary.throughOpeningsChecked,
          plan.auxiliary.reduce((n, a) => n + a.holes.length, 0),
        )
        assert.match(auxiliary.subarray(-100).toString(), /END-ISO-10303-21;/)
      } else assert.equal(auxiliary, null)
      assert.equal(v.wallOpeningsChecked, plan.wallControls - plan.omittedOffPanel.length)
      if (v.wallOpeningsChecked) {
        assert.equal(v.walls.throughOpeningsChecked, v.wallOpeningsChecked)
        assert.equal(v.walls.solids, plan.vertical.filter((w) => w.holes.length).length)
        assert.match(walls.subarray(-100).toString(), /END-ISO-10303-21;/)
      } else assert.equal(walls, null)
      assert.equal(v.pairs, 91)
      assert.equal(v.throughOpeningsChecked, plan.holes.length)
      assert.deepEqual(v.dimensions, [plan.width, plan.depth, plan.height])
      assert.match(step.subarray(-100).toString(), /END-ISO-10303-21;/)
    })
  }
}
