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
