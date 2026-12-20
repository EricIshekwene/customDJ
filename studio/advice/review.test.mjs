import test from 'node:test'
import assert from 'node:assert/strict'
import { review, intents } from './review.js'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import {
  indexCatalog,
  recipe,
  compose,
  compile,
  editPart,
  removePart,
  addPart,
  validate,
} from '../lab/project.js'

const db = indexCatalog(build())
const inspect = (c, o) => review(db, c, o)
const intern = (c, id) => compile(db, c).parts.find((p) => p.id === id)
const whole = (...devices) =>
  compose(
    db,
    devices.map((device, i) => ({ device, side: i === 2 ? 'R' : 'L', section: 'Whole panel' })),
  )
function vetted(c, issue, opts = {}) {
  assert.ok(issue.fix, issue.title)
  const next = issue.fix.next
  assert.notEqual(c, next)
  assert.deepEqual(next, validate(db, next))
  assert.ok(checkLayout(compile(db, next)).ok)
  assert.ok(!inspect(next, opts).issues.some((i) => i.id === issue.id), 'Still present ' + issue.id)
  return next
}
test('the measured presets do not inherit beginner requirements', () => {
  for (const d of db.devices.values()) {
    const c = recipe(d.id),
      r = inspect(c)
    assert.equal(r.intent, d.kind)
    assert.ok(r.reference)
    assert.deepEqual(r.issues, [], d.id)
    assert.ok(
      r.checklist.every((q) => q.ok),
      d.id,
    )
  }
})
test('intent follows composed sections, with mixer pads distinct from player controls', () => {
  for (const [c, intent] of [
    [whole('djm-s11'), 'mixer'],
    [whole('cdj-3000'), 'player'],
    [whole('rane-performer'), 'controller'],
    [whole('cdj-3000', 'djm-s11', 'cdj-3000'), 'controller'],
    [whole('plx-1000'), 'turntable'],
    [whole('rane-twelve-mkii'), 'turntable'],
    [compose(db, [{ device: 'rane-performer', section: 'Pad bank' }]), 'addon'],
  ]) {
    const r = inspect(c)
    assert.equal(r.intent, intent)
    assert.deepEqual(r.issues, [])
  }
})
test('an empty panel asks only once and each suggested change is reversible and feasible', () => {
  for (const intent of Object.keys(intents)) {
    const opts = { intent, onboard: true }
    let c = recipe('custom')
    assert.deepEqual(
      inspect(c, opts).issues.map((q) => q.id),
      ['build.empty'],
    )
    for (let step = 0; step < 12; step++) {
      const source = structuredClone(c),
        r = inspect(c, opts)
      assert.deepEqual(c, source)
      const issue = r.issues.find((q) => q.fix)
      if (!issue) break
      c = vetted(c, issue, opts)
    }
    if (intent !== 'turntable') assert.deepEqual(inspect(c, opts).issues, [], intent)
  }
})
test('a missing source part is restored before adding a donor, and a visual-only part keeps its placement', () => {
  for (const [device, id, expected] of [
    ['rane-performer', 'deck_left.start_stop', 'deck.play:L'],
    ['rane-four', 'deck_left.cue', 'deck.cue:L'],
    ['rane-performer', 'mixer.fx_depth', 'fx.depth'],
    ['plx-1000', 'tonearm.arm', 'tt.tonearm:base'],
    ['xdj-az', 'screen.display', 'standalone.display'],
  ]) {
    const c = recipe(device)
    removePart(c, intern(c, id))
    const issue = inspect(c).issues.find((q) => q.id === expected)
    assert.ok(issue, expected)
    const next = vetted(c, issue)
    assert.equal(next.extra.length, 0)
    assert.ok(intern(next, id))
  }
  const c = recipe('rane-performer')
  editPart(c, 'deck_right.start_stop', { role: '' })
  const fix = inspect(c).issues.find((q) => q.id === 'deck.play:R')
  const corrected = vetted(c, fix)
  assert.equal(intern(corrected, 'deck_right.start_stop').role, 'deck_right.start_stop')
  assert.equal(corrected.extra.length, 0)
})
test('a proposed stereo pair is atomic, optional and confined to custom builds', () => {
  const c = whole('djm-s11')
  assert.deepEqual(inspect(c).issues, [])
  const opts = { onboard: true }
  const pair = inspect(c, opts).issues.find((q) => q.id === 'system.master-out')
  const after = vetted(c, pair, opts)
  assert.equal(after.extra.length, c.extra.length + 2)
  const outputs = compile(db, after).parts.filter((p) => p.face === 'rear')
  assert.equal(outputs.length, 2)
  assert.ok(outputs.every((p) => p.z < 0 && p.y === 0))
  removePart(after, outputs[0])
  const missing = inspect(after, opts).issues.find((q) => q.id === 'system.master-out:pair')
  vetted(after, missing, opts)
  assert.ok(inspect(c, { ...opts, available: () => false }).issues.every((q) => !q.fix))
})
test('a mirrored pair of player groups can be routed independently without moving either', () => {
  const c = whole('cdj-3000', 'cdj-3000')
  const issue = inspect(c).issues.find((q) => q.ruleId === 'deck.duplicate')
  const next = vetted(c, issue)
  const before = compile(db, c),
    after = compile(db, next)
  assert.deepEqual(
    before.parts.map((p) => [p.x, p.y, p.z]),
    after.parts.map((p) => [p.x, p.y, p.z]),
  )
  assert.equal(after.parts.filter((p) => p.role === 'deck_right.start_stop').length, 1)
})
test('offers only vetted spacing fixes and never silently replaces an unavailable donor', () => {
  const c = recipe('custom')
  const p = db.devices.get('rane-performer').byId.get('deck_left.start_stop')
  addPart(c, p, 60, 60, 'deck_left.start_stop')
  addPart(c, p, 60, 60, 'deck_right.start_stop')
  const layout = inspect(c)
  assert.equal(layout.issues.length, 1)
  assert.equal(layout.issues[0].severity, 'error')
  vetted(c, layout.issues[0])
  const blank = recipe('custom')
  assert.equal(inspect(blank, { available: () => false }).issues[0].fix, null)
  assert.throws(() => inspect({ ...blank, version: 0 }))
  assert.throws(() => inspect(blank, { intent: 'invalid' }))
})
