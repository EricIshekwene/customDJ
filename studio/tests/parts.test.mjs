import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
const read = (name) => JSON.parse(readFileSync(new URL('../model/' + name + '.json', import.meta.url)))
const templates = read('templates'),
  measurements = read('measurements')
test('50 templates account for every surveyed part once', () => {
  const ids = templates.flatMap((t) => t.instances)
  assert.equal(templates.length, 50)
  assert.equal(ids.length, 191)
  assert.equal(new Set(ids).size, 191)
  assert.deepEqual(ids.sort(), Object.keys(measurements).sort())
})
test('the main right output is on the left when viewed from the rear', () => {
  assert.ok(measurements['rear.main_xlr_r'].x > measurements['rear.main_xlr_l'].x)
})
test('deck spacing and pitch scales agree with the survey', () => {
  const d = read('measured_details')
  for (const id of Object.keys(measurements).filter((k) => k.startsWith('deck_left.'))) {
    const l = measurements[id],
      r = measurements[id.replace('left', 'right')]
    assert.ok(Math.abs(r.x - l.x - (783.3 - d.deck_width)) < 0.002)
    assert.equal(l.y, r.y)
  }
  assert.ok(Math.abs(Math.abs(d.deck_pitch_ink_y[1] - d.deck_pitch_ink_y[0]) - 100) < 0.5)
})
