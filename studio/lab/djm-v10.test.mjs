import assert from 'node:assert/strict'
import test from 'node:test'
import { createCanvas } from '@napi-rs/canvas'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import { DeckEngine } from '../web/audio.js'
import { instrument, drawInstrument } from '../web/instruments.js'
import { openings } from './plate.js'
import { compose, indexCatalog, recipe, validate, compile } from './project.js'

const db = indexCatalog(build())
const reopen = (design) => compile(db, validate(db, JSON.parse(JSON.stringify(design))))

for (const mixer of ['djm-v10', 'djm-v10-lf']) {
  const lf = mixer.endsWith('-lf')
  test(mixer + ' keeps all sockets, six strips and the correct fader mechanism', () => {
    const panel = reopen(recipe(mixer))
    assert.deepEqual([panel.width, panel.depth, panel.height], [437.6, 447.6, 88])
    assert.equal(panel.parts.length, lf ? 206 : 213)
    assert.equal(panel.parts.filter((p) => p.face === 'rear').length, 56)
    assert.equal(panel.parts.filter((p) => p.face === 'front').length, 2)
    const moving = panel.parts.filter((p) => p.axis)
    assert.deepEqual(moving.map((p) => p.travel), Array(lf ? 6 : 7).fill(lf ? 60 : 45))
    assert.equal(moving.some((p) => p.src.id === 'mixer.crossfader'), !lf)
    assert.ok(checkLayout(panel).ok)
  })

  test(mixer + ' keeps hardware channels 5 and 6 separate from the four playback buses', () => {
    const player = (side) => ({ device: 'cdj-3000', section: 'Whole panel', side })
    const layout = [player('L'), { device: mixer, section: 'Whole panel' }, player('R')]
    const panel = reopen(compose(db, layout))
    const roles = new Map(panel.parts.filter((p) => p.src.device === mixer).map((p) => [p.src.id, p.role]))
    assert.equal(roles.size, lf ? 148 : 155)
    for (let i = 1; i <= 6; i++) {
      for (const key of ['ch' + i + '_level', 'cue_ch' + i, 'fx_assign_ch' + i, 'fader_ch' + i]) {
        const role = 'mixer.' + key
        assert.equal(roles.get(role) || '', i <= 4 ? role : '')
      }
    }
    assert.equal(roles.get('mixer.fx_screen'), 'mixer.screen')
    assert.equal(openings(panel).skipped.length, 0)
    assert.ok(checkLayout(panel).ok)
  })

  test(mixer + ' FX window follows the routed channel, beat and depth', () => {
    const src = { device: mixer, id: 'mixer.fx_screen' }
    const screen = instrument(src, 'mixer.screen')
    assert.equal(instrument(src, 'deck_left.screen'), undefined)
    const engine = new DeckEngine(4)
    const canvas = createCanvas(690, 514)
    const ctx = canvas.getContext('2d')
    const words = []
    const fill = ctx.fillText.bind(ctx)
    ctx.fillText = (...args) => {
      words.push(args[0])
      fill(...args)
    }
    drawInstrument(canvas, screen, engine)
    const idle = canvas.toBuffer('image/png')
    words.length = 0
    engine.values['mixer.fx_depth'] = 0.75
    engine.effects.destination = 2
    drawInstrument(canvas, screen, engine)
    assert.ok(words.includes('CH 2'))
    assert.ok(words.includes('DEPTH  75%'))
    assert.ok(words.includes(engine.fxState().beat + ' BEAT'))
    assert.ok(words.includes(engine.state('R').bpm.toFixed(1)))
    assert.notDeepEqual(idle, canvas.toBuffer('image/png'))
  })
}
