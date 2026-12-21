import test from 'node:test'
import assert from 'node:assert/strict'
import { createCanvas } from '@napi-rs/canvas'
import { wallLegend, layoutLegend } from '../lab/legends.js'
import { build } from '../catalog/build.mjs'

test('descriptive notes become small engraved symbols on remounted walls', () => {
  const label = wallLegend({ label: 'laptop / phone icons; 5V 3A (Output)' })
  assert.deepEqual(label, [{ icon: 'laptop' }, { icon: 'phone' }, '5V 3A'])
  assert.deepEqual(wallLegend({ label: 'speaker icon (on the top face)' }), [{ icon: 'speaker' }])
  assert.equal(wallLegend({ label: 'OUTPUT (printed on the top edge)' }), 'OUTPUT')
  assert.equal(wallLegend({ caption: 'My power icon', label: 'lock icon' }), 'MY POWER ICON')
  assert.equal(wallLegend({ name: 'Round blank (charging LED position on the Pro Go)' }), '')
  assert.equal(wallLegend({ name: 'Power ON/OFF push button' }), 'POWER ON/OFF')
})
test('generated wall legends fit and all catalog symbols produce pixels', () => {
  let glyphs = 0
  for (const d of build().devices)
    for (const p of d.parts) {
      if (p.face === 'top') continue
      const legend = wallLegend({ ...p, src: p })
      if (typeof legend === 'string') {
        assert.doesNotMatch(legend, /\b(?:icon|icons|printed|top edge|top face|unknown)\b/i)
        continue
      }
      const cv = createCanvas(170, 64),
        ctx = cv.getContext('2d')
      ctx.fillStyle = '#fff'
      ctx.font = 'bold 22px sans-serif'
      ctx.textBaseline = 'middle'
      ctx.textAlign = 'center'
      const placement = layoutLegend(ctx, legend, 24, 130)
      assert.ok(placement.width > 0 && placement.width <= 130.000001, p.id)
      placement.draw(85, 32)
      const image = ctx.getImageData(0, 0, 170, 64).data
      let count = 0
      for (let i = 3; i < image.length; i += 4)
        if (image[i]) {
          const x = (i >> 2) % 170,
            y = Math.floor((i >> 2) / 170)
          assert.ok(x > 18 && x < 152 && y > 17 && y < 47, p.id)
          count++
        }
      assert.ok(count > 25, p.id)
      glyphs++
    }
  assert.ok(glyphs > 30)
})

test('a custom FLX10 Beat Jump frame follows the measured pair and respects captions', async () => {
  const { paintBeatJump, beatJumpPairs } = await import('../lab/legends.js')
  const p = (x, k) => ({
    x,
    y: 36,
    w: 11.6,
    d: 11.35,
    src: { device: 'ddj-flx10', id: 'deck_right.beat_jump_' + k },
    role: 'R.beat_jump_' + k,
  })
  const a = p(32, 'back'),
    b = p(48.11, 'fwd')
  const cv = createCanvas(800, 800),
    c = cv.getContext('2d')
  c.scale(10, 10)
  c.textAlign = 'center'
  const labels = [],
    plate = { width: 80, depth: 80 }
  assert.equal(beatJumpPairs([a]).length, 0)
  assert.equal(beatJumpPairs([a, { ...b, x: 49 }]).length, 0)
  assert.equal(beatJumpPairs([a, { ...b, src: { ...b.src, device: 'other' } }]).length, 0)
  assert.equal(beatJumpPairs([a, b, { x: 40, y: 32, w: 1, d: 2 }]).length, 0)
  assert.equal(paintBeatJump(c, plate, [a, b], labels, 'white', false).size, 2)
  assert.ok(Math.abs(labels[0][0] - 40.055) < 0.001)
  const alpha = (x) => c.getImageData(x, 360, 1, 1).data[3]
  assert.deepEqual([alpha(239), alpha(253), alpha(548), alpha(562)], [0, 255, 255, 0])
  assert.equal(paintBeatJump(c, plate, [a, { ...b, caption: 'FORWARD' }], [], 'white', false).size, 0)
  assert.equal(paintBeatJump(c, plate, [a, { ...b, role: 'R.play' }], [], 'white', false).size, 0)
})

test('both FLX10 key groups fit next to a real circular jog after assembly', async () => {
  const { paintBeatJump } = await import('../lab/legends.js')
  const { indexCatalog, recipe, addPart, mapping, compile } = await import('../lab/project.js')
  const db = indexCatalog(build())
  const src = db.devices.get('ddj-flx10'),
    layout = recipe('custom')
  layout.size = [src.width, src.depth, src.height]
  for (const p of src.parts.filter((x) => x.face === 'top'))
    addPart(layout, p, p.x, p.y, mapping(p, src))
  const job = compile(db, layout)
  const cv = createCanvas(800, 500),
    c = cv.getContext('2d'),
    labels = []
  assert.equal(paintBeatJump(c, job, job.parts, labels, 'white', false).size, 4)
  assert.deepEqual(
    labels.map(([x]) => +x.toFixed(3)),
    [32.145, 499.035],
  )
})

test('cap text suppresses only its own duplicate caption on the panel', async () => {
  const { panelCaption } = await import('../lab/legends.js')
  const q = { capText: 'Beat\nSync', label: '– MASTER', src: { id: 'deck_left.beat_sync' } }
  assert.equal(panelCaption(q), '– MASTER')
  for (const caption of ['Beat Sync', 'beatSYNC', 'BEAT  \t SYNC', ' beAT  Sync  '])
    assert.equal(panelCaption({ ...q, caption }), '')
  assert.equal(panelCaption({ ...q, caption: 'SYNC B' }), 'SYNC B')
  assert.equal(panelCaption({ ...q, caption: 'BEAT/SYNC' }), 'BEAT/SYNC')
  assert.equal(panelCaption({ ...q, capText: ' ', caption: 'Cue' }), 'CUE')
  const d = build().devices.find((d) => d.id === 'ddj-flx4')
  const p = d.parts.find((p) => p.id === 'deck_left.cue')
  assert.equal(panelCaption({ ...p, src: p, caption: '  c U e  ' }), '')
})

test('remounted legends use below and side positions only with clearance', async () => {
  const { placeCaptions } = await import('../lab/legends.js')
  const c = createCanvas(640, 640).getContext('2d')
  c.font = 'bold 3.25px Arial'
  const panel = { width: 70, depth: 70 }
  const key = { x: 35, y: 35, w: 10, d: 10, type: 'button', caption: 'LOCK' }
  const obstacle = (x, y) => ({ ...key, x, y })
  const position = (others, existing = []) =>
    placeCaptions(c, panel, [key, ...others], new Set(others), existing)[0]?.position
  assert.equal(position([]), 'above')
  assert.equal(position([], [[35, 26.85, 15]]), 'below')
  const upper = obstacle(35, 23),
    lower = obstacle(35, 47)
  assert.equal(position([upper]), 'below')
  assert.equal(position([upper, lower]), 'right')
  assert.equal(position([upper, lower, obstacle(47, 35)]), 'left')
  assert.equal(position([upper, lower, obstacle(47, 35), obstacle(23, 35)]), undefined)
  // The stationary cap does not intersect, its travel does.
  assert.equal(position([{ ...obstacle(35, 9), axis: 'y', travel: 30 }]), 'below')
  assert.equal(position([{ ...obstacle(35, 9), cutout: { d: 38 } }]), 'below')
  assert.equal(placeCaptions(c, panel, [{ ...key, y: 5 }], new Set(), [])[0].position, 'below')
  assert.equal(
    placeCaptions(c, { width: 11, depth: 11 }, [{ ...key, x: 5.5, y: 5.5 }], new Set(), []).length,
    0,
  )
})

test('a round platter leaves its corners clear for neighbouring captions', async () => {
  const { placeCaptions } = await import('../lab/legends.js')
  const c = createCanvas(120, 120).getContext('2d')
  c.font = 'bold 3.25px Arial'
  const key = { x: 15, y: 17, w: 8, d: 8, caption: 'POWER', type: 'knob' }
  const platter = { x: 60, y: 60, w: 110, d: 110, type: 'turntable_platter' }
  const position = (q) =>
    placeCaptions(c, { width: 120, depth: 120 }, [key, q], new Set([q]), [])[0]?.position
  assert.equal(position(platter), 'above')
  assert.equal(position({ ...platter, type: 'display' }), undefined)
})
test('CDJ directional keys retain the group title and use their molded arrow for direction', async () => {
  const { panelCaption } = await import('../lab/legends.js')
  const cdj = build().devices.find(d => d.id === 'cdj-3000')
  for (const [key, title] of [['right.cue_loop_call_', 'CALL'], ['transport.track_search_', 'TRACK'], ['transport.search_', 'SEARCH']]) {
    for (const suffix of ['back', 'fwd']) {
      const src = cdj.parts.find(p => p.id === key + suffix)
      assert.ok(src.capArtwork)
      assert.equal(panelCaption({ ...src, src }), title)
      assert.equal(panelCaption({ ...src, src, caption: 'marker' }), 'MARKER')
    }
  }
})
