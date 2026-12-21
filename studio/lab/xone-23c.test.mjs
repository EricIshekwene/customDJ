import assert from 'node:assert/strict'
import test from 'node:test'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import { openings } from './plate.js'
import { compose, indexCatalog, recipe, validate, compile } from './project.js'
import { reshell } from './reshell.js'

const mixer = 'allen-heath-xone-23c'
const db = indexCatalog(build())
const reopen = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('23C retains its overhanging 240 mm faceplate, both headphone jacks and three throws', () => {
  const panel = reopen(recipe(mixer))
  assert.deepEqual([panel.width, panel.depth, panel.height], [240, 300, 88.2])
  assert.equal(panel.parts.length, 59)
  assert.equal(panel.parts.filter(p => p.face === 'rear').length, 24)
  assert.equal(panel.parts.filter(p => p.face === 'front').length, 2)
  assert.deepEqual(panel.parts.filter(p => p.axis).map(p => p.travel), [44, 44, 52])
  assert.ok(checkLayout(panel).ok)
})

test('Custom enclosure follows the plate width and retains connector positions', () => {
  const source = recipe(mixer)
  const { next, missing, moved, wallCount } = reshell(db, source)
  const custom = reopen(next)
  assert.deepEqual(next.size, [240, 300, 90.2])
  assert.deepEqual(moved, [])
  assert.deepEqual(missing, ['Cord hook'])
  assert.equal(wallCount, 25)
  assert.equal(custom.parts.length, 59)
  assert.deepEqual(openings(custom).skipped, [])
  assert.ok(checkLayout(custom).ok)
  assert.equal(reopen(source).height, 88.2)
})

test('23C between two players preserves cue, gain, EQ and channel routing', () => {
  const player = side => ({device:'cdj-3000', section:'Whole panel', side})
  const panel = reopen(compose(db, [player('L'), {device:mixer, section:'Whole panel'}, player('R')]))
  const roles = new Map(panel.parts.filter(p => p.src.device === mixer).map(p => [p.src.id, p.role]))
  assert.equal(roles.size, 33)
  for (const ch of [1, 2]) {
    for (const part of ['cue_ch'+ch,'fader_ch'+ch,...['level','high','mid','low'].map(k=>'ch'+ch+'_'+k)]) {
      assert.equal(roles.get('mixer.'+part), 'mixer.'+part)
    }
  }
  assert.equal(roles.get('mixer.crossfader'), 'mixer.crossfader')
  assert.notEqual(roles.get('fx.frequency'), 'mixer.fx_parameter')
  assert.deepEqual(openings(panel).skipped, [])
  assert.ok(checkLayout(panel).ok)
})
