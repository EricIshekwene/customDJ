import test from 'node:test'
import assert from 'node:assert/strict'
import { gesture } from '../web/gestures.js'
const touch = { deltaMode: 0, deltaX: 10, deltaY: -30, clientX: 300, clientY: 100 }
test('trackpad supports orbit, pan, zoom and preferred speed', () => {
  assert.deepEqual(gesture(touch, 'pan', 0.5), ['pan', -5, 15])
  const [name, x, y] = gesture(touch, 'orbit')
  assert.equal(name, 'rotate')
  assert.ok(x > 0 && y > 0)
  assert.equal(gesture(touch, 'zoom')[0], 'zoom')
  assert.equal(gesture({ ...touch, altKey: true }, 'pan')[0], 'rotate')
  assert.equal(gesture({ ...touch, shiftKey: true }, 'zoom')[0], 'pan')
})
test('pinch anchors at pointer across presets, extreme scroll is bounded', () => {
  for (const preset of ['orbit', 'pan', 'zoom']) {
    const [name, gain, ...point] = gesture({ ...touch, ctrlKey: true, deltaY: -2000 }, preset)
    assert.deepEqual(point, [300, 100])
    assert.equal(name, 'zoom')
    assert.ok(gain > 1 && gain < 1.42)
  }
  assert.equal(gesture({ ...touch, deltaMode: 1 }, 'orbit')[0], 'zoom')
})
