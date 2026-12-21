import assert from 'node:assert/strict'
import test from 'node:test'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import { openings } from './plate.js'
import { compose, indexCatalog, recipe, validate, compile } from './project.js'

const mixer = 'djm-250mk2'
const db = indexCatalog(build())
const reopen = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('250MK2 keeps the 305 mm worktop, two headphone jacks and three 45 mm throws', () => {
  const panel = reopen(recipe(mixer))
  assert.deepEqual([panel.width, panel.depth, panel.height], [230, 305, 87.4])
  assert.equal(panel.parts.length, 54)
  assert.equal(panel.parts.filter(p => p.face === 'rear').length, 21)
  assert.equal(panel.parts.filter(p => p.face === 'front').length, 2)
  assert.deepEqual(panel.parts.filter(p => p.axis).map(p => p.travel), [45,45,45])
  assert.ok(checkLayout(panel).ok)
})

test('250MK2 between two players preserves cue and channel routing, keeps resonance separate from beat FX', () => {
  const player = side => ({device:'cdj-3000', section:'Whole panel', side})
  const panel = reopen(compose(db, [player('L'), {device:mixer, section:'Whole panel'}, player('R')]))
  const roles = new Map(panel.parts.filter(p => p.src.device === mixer).map(p => [p.src.id,p.role]))
  assert.equal(roles.size, 31)
  for (const id of ['cue_ch1','cue_ch2','ch1_fx','ch2_fx','fader_ch1','fader_ch2','crossfader']) {
    assert.equal(roles.get('mixer.'+id), 'mixer.'+id)
  }
  assert.equal(roles.get('mixer.chfx_filter'), 'mixer.chfx_sel_1')
  assert.notEqual(roles.get('mixer.filter_resonance'), 'mixer.fx_parameter')
  assert.equal(openings(panel).skipped.length, 0)
  assert.ok(checkLayout(panel).ok)
})
