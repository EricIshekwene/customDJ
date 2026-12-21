import test from 'node:test'
import assert from 'node:assert/strict'
import { build as bundle } from 'esbuild'
import { fileURLToPath } from 'node:url'
import { mkdirSync, writeFileSync } from 'node:fs'
import { build } from '../catalog/build.mjs'
import { checkLayout } from '../catalog/fit.js'
import { compile, indexCatalog, validate } from '../lab/project.js'

const root = fileURLToPath(new URL('.', import.meta.url))
const result = await bundle({
  stdin: {
    contents: `export * from './index.js'; export {fromTemplate} from './source.js'`,
    resolveDir: root,
  },
  write: false,
  format: 'esm',
  bundle: true,
  platform: 'browser',
  minify: true,
  metafile: true,
})
assert.ok(!Object.keys(result.metafile.inputs).some((name) => /store\.ts|artwork\.ts/.test(name)))
assert.ok(!/localStorage|indexedDB/.test(result.outputFiles[0].text))
const { legacyTemplates, previewLegacy, previewTemplate, fromTemplate } = await import(
  'data:text/javascript;base64,' + Buffer.from(result.outputFiles[0].contents).toString('base64')
)
const db = indexCatalog(build())
const counts = {
  'ctl-essentials': 82,
  'ctl-performance': 165,
  'ctl-battle': 95,
  'ctl-pocket': 39,
  'ply-club': 43,
  'ply-compact': 29,
  'mix-club': 86,
  'mix-battle': 58,
  'mix-rotary': 56,
  'tt-direct': 29,
  'add-pads': 29,
}
assert.deepEqual(
  legacyTemplates.map((t) => t.id),
  Object.keys(counts),
)
for (const { id, name } of legacyTemplates)
  test(name + ' converts without dropping hardware', () => {
    const report = previewTemplate(db, id)
    const { recipe, stats, notes } = report
    const b = compile(db, validate(db, JSON.parse(JSON.stringify(recipe))))
    assert.equal(b.title, name)
    if(id==='tt-direct'){
      const lamp=b.parts.find(p=>p.src.id==='deck.stylus_light')
      const release=b.parts.find(p=>p.src.id==='deck.stylus_light_switch')
      assert.ok(lamp && release)
      assert.equal(lamp.group,release.group)
      assert.equal(lamp.src.device,release.src.device)
      assert.ok(Math.hypot(lamp.x-release.x,lamp.y-release.y)<26)
    }
    assert.equal(b.parts.length, counts[id])
    assert.equal(b.parts.length, stats.parts)
    assert.equal(stats.connected, b.parts.filter((p) => p.role).length)
    assert.ok(stats.connected > 0)
    assert.equal(notes.filter((n) => n.kind === 'part').length, stats.parts)
    assert.ok(
      notes
        .filter((n) => n.kind === 'omitted')
        .every((n) => n.message.startsWith('Standalone printed label')),
    )
    assert.ok(notes.every((n) => !n.message.includes('unresolved')))
    assert.ok(checkLayout(b).ok)
    const original = fromTemplate(id)
    const snapshot = JSON.stringify(original)
    const converted = previewLegacy(db, original)
    assert.equal(JSON.stringify(original), snapshot)
    assert.deepEqual(converted.recipe, recipe)
    if (id === 'ctl-battle')
      assert.equal(
        b.parts.filter((p) => p.role.endsWith('.pitch_fader') && p.axis === 'x' && p.travel === 100)
          .length,
        2,
      )
    if (id === 'ctl-performance')
      assert.equal(b.parts.filter((p) => p.type === 'channel_fader' && p.travel === 60).length, 4)
    if (id === 'tt-direct') {
      const platter = b.parts.find((p) => p.type === 'turntable_platter')
      const arm = b.parts.find((p) => p.type === 'tonearm')
      assert.equal(arm.group, platter.group)
      assert.equal(arm.src.device, platter.src.device)
      for (const k of ['x', 'y'])
        assert.ok(Math.abs(arm[k] - platter[k] - arm.src[k] + platter.src[k]) < 0.02)
    }
    if (process.env.LEGACY_EXAMPLES) {
      const folder = root + '.build/examples/'
      mkdirSync(folder, { recursive: true })
      writeFileSync(folder + id + '.json', JSON.stringify(recipe, null, 2) + '\n')
      writeFileSync(folder + id + '.preview.json', JSON.stringify({ stats, notes }, null, 2) + '\n')
    }
  })
test('Invalid or unrelated codes are rejected', () => {
  for (const input of ['{', null, {}, { schema: 1 }, { version: 3 }, 'x'.repeat(4000001)])
    assert.throws(() => previewLegacy(db, input))
  assert.throws(() => previewTemplate(db, 'constructor'))
})
test('Preserves hand positions, jobs and text while reporting unsupported settings', () => {
  const src = fromTemplate('ctl-essentials')
  src.modules = [
    {
      id: 'm1',
      type: 'single-button',
      deck: 3,
      x: 110,
      y: 52,
      rot: 0,
      params: { function: 'play', legend: 'go', fromUnit: 'pioneer-dj-ddj-flx10' },
    },
    {
      id: 'm2',
      type: 'single-knob',
      channel: 4,
      x: 258,
      y: 74,
      rot: 0,
      params: { function: 'trim', mystery: true },
    },
    { id: 'm3', type: 'future-control', x: 211, y: 260, rot: 0, params: {} },
  ]
  src.handArranged = true
  src.chassis.faceColor = '#afb2b7'
  src.chassis.faceFinish = 'brushed'
  const e = { text: 'Studio sound', id: 'e', x: 90, y: 220, size: 5 }
  src.engravings = [
    e,
    { ...e, id: 'f', text: 'Extra label' },
    { ...e, id: 'g', text: 'Logo', art: 'art-123456' },
  ]
  const { recipe, notes } = previewLegacy(db, JSON.stringify(src))
  const parts = compile(db, recipe).parts
  const play = parts.find((p) => p.role === 'deck_c.start_stop')
  assert.equal(play.caption, 'GO')
  assert.ok(play.x >= 110 && play.x < 145 && play.y >= 52 && play.y < 88)
  assert.ok(parts.some((p) => p.role === 'mixer.ch4_level'))
  assert.equal(recipe.finish, 'Silver')
  assert.equal(recipe.look.coat, 'Brushed alloy')
  assert.equal(recipe.look.inscription, 'Studio sound')
  for (const term of ['Extra label', 'Logo', 'future-control', 'mystery'])
    assert.ok(
      notes.some((n) => n.kind === 'omitted' && (n.path + n.message).includes(term)),
      term,
    )
})
