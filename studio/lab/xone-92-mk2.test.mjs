import assert from 'node:assert/strict'
import test from 'node:test'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import { openings } from './plate.js'
import { compose, indexCatalog, recipe, validate, compile } from './project.js'

const mixer = 'allen-heath-xone-92-mk2'
const db = indexCatalog(build())
const reopen = design => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

test('92 Mk2 has six 60 mm faders, one 45 mm crossfader, two top phone jacks and 41 rear parts', () => {
  const panel = reopen(recipe(mixer))
  assert.deepEqual([panel.width, panel.depth, panel.height], [320, 358, 88])
  assert.equal(panel.parts.length, 193)
  assert.equal(panel.parts.filter(p => p.face === 'rear').length, 41)
  assert.equal(panel.parts.filter(p => p.face === 'top' && p.src.id.startsWith('phones.jack_')).length, 2)
  assert.deepEqual(panel.parts.filter(p => p.axis).map(p => p.travel), [60,60,60,60,60,60,45])
  assert.ok(checkLayout(panel).ok)
})

test('92 Mk2 uses four program channels, distinct from the mic returns and the two VCF buses', () => {
  const player = side => ({device:'cdj-3000', section:'Whole panel', side})
  const panel = reopen(compose(db, [player('L'), {device:mixer, section:'Whole panel'}, player('R')]))
  const roles = new Map(panel.parts.filter(p => p.src.device === mixer).map(p => [p.src.id,p.role]))
  assert.equal(roles.size, 152)
  for (let i=1; i<=4; i++) {
    for (const id of ['cue_ch','xf_assign_ch','fader_ch']) {
      assert.equal(roles.get('mixer.'+id+i), 'mixer.'+id+i)
    }
    assert.equal(roles.get('mixer.ch'+i+'_hi_mid'), 'mixer.ch'+i+'_mid')
    assert.ok(!roles.get('mixer.ch'+i+'_lo_mid'))
  }
  for (const id of ['mic1.return','mic2.return','vcf1.freq','vcf2.freq']) {
    assert.ok(roles.has(id) && !roles.get(id))
  }
  assert.equal(openings(panel).skipped.length, 0)
  assert.ok(checkLayout(panel).ok)
})
