// CLI and pure adapter for a local saved V3 recipe. The only CAD input comes
// from our indexed library and the validated, finite positions in the recipe.
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from 'node:fs'
import { dirname, resolve, join } from 'node:path'
import { tmpdir } from 'node:os'
import { fileURLToPath } from 'node:url'
import { spawnSync } from 'node:child_process'
import { parseArgs } from 'node:util'
import { build } from './build.mjs'
import { checkLayout } from './fit.js'
import { compile, indexCatalog, validate } from '../lab/project.js'
import { verticalPanels } from './panels.js'
import { openings } from '../lab/plate.js'

const file = fileURLToPath(import.meta.url),
  here = dirname(file)
export function study(recipe, db = indexCatalog(build())) {
  const project = compile(db, validate(db, recipe))
  const fit = checkLayout(project)
  if (!fit.ok)
    throw Error('Resolve layout issues first. ' + fit.issues.find((i) => i.severity === 'error').message)
  const { width, depth, height, parts } = project
  const { holes, skipped, shared, unresolved, auxiliary } = openings(project)
  const top = parts.filter((p) => p.face === 'top')
  const offPanel = parts.filter((p) => p.face !== 'top').map((p) => p.id)
  const vertical = verticalPanels(project)
  const accounted = new Set()
  for (const panel of [{ holes, skipped, shared }, ...auxiliary]) {
    const direct = [...new Set(panel.holes.map((h) => h.id))]
    for (const id of [...direct, ...panel.shared.map((p) => p.id), ...panel.skipped]) {
      if (accounted.has(id)) throw Error('Duplicate control in opening plan')
      accounted.add(id)
    }
  }
  if (top.length !== accounted.size || top.some((p) => !accounted.has(p.id)))
    throw Error('Unaccounted openings')
  for (const panel of vertical) {
    for (const id of [...panel.holes.map((h) => h.id), ...panel.skipped]) {
      if (accounted.has(id)) throw Error('Duplicate wall control')
      accounted.add(id)
    }
  }
  if (parts.length !== accounted.size || offPanel.some((id) => !accounted.has(id)))
    throw Error('Unaccounted wall placement')
  return {
    schema: 1,
    scope:
      'Concept enclosure with top and wall openings. Estimated cutouts and omitted hardware require engineering review before fabrication.',
    units: 'mm',
    preset: project.id,
    customized: project.rebuilt,
    coordinates:
      'Opening centers are from rear left, +X right, +Y toward operator. STEP origin is the desk center, +X right, +Y rear, +Z up.',
    width,
    depth,
    height,
    sourceParts: parts.length,
    topControls: top.length,
    wallControls: offPanel.length,
    omittedOffPanel: vertical.flatMap((a) => a.skipped),
    vertical: vertical.map((a) => ({
      ...a,
      recordedOpenings: a.holes.filter((h) => !h.est).length,
      estimatedOpenings: a.holes.filter((h) => h.est).length,
    })),
    wallScope:
      'Assembled vertical surfaces and separate flattened copies of populated walls, viewed from outside. Hole coordinates from each upper left. Plug bores and component envelopes are approximations. Wall openings can be omitted for floor or rail clearance.',
    skippedTop: [...skipped, ...auxiliary.flatMap((a) => a.skipped)],
    unresolved,
    shared,
    auxiliary: auxiliary.map((a) => ({
      ...a,
      recordedOpenings: a.holes.filter((h) => !h.est).length,
      estimatedOpenings: a.holes.filter((h) => h.est).length,
    })),
    auxiliaryScope:
      'Detached flat plates centered side by side with 10 mm spacing. No hinge, bracket or mating geometry.',
    recordedOpenings: holes.filter((h) => !h.est).length,
    estimatedOpenings: holes.filter((h) => h.est).length,
    holes,
    diagnostics: fit.issues.map(({ severity, code, ids }) => ({ severity, code, ids })),
  }
}
export function exportStudy(
  document,
  python = process.env.CAD_PYTHON || resolve(here, '../.build/cad/bin/python'),
) {
  const folder = mkdtempSync(join(tmpdir(), 'customdj-cad-'))
  try {
    const result = spawnSync(python, ['-I', join(here, 'enclosure.py'), folder], {
      input: JSON.stringify(document),
      encoding: 'utf8',
      timeout: 120000,
      maxBuffer: 2 * 1024 * 1024,
    })
    if (result.error)
      throw Error(
        result.error.code === 'ENOENT'
          ? 'Set CAD_PYTHON to the CadQuery interpreter.'
          : result.error.message,
      )
    if (result.status !== 0)
      throw Error('CAD failed. ' + (result.stderr.trim().split('\n').at(-1) || 'Process exited.'))
    const step = readFileSync(join(folder, 'enclosure.step'))
    const verification = JSON.parse(readFileSync(join(folder, 'verification.json'), 'utf8'))
    if (step.subarray(0, 13).toString() !== 'ISO-10303-21;' || !verification.passed)
      throw Error('STEP validation failed.')
    const auxiliary = document.auxiliary?.length ? readFileSync(join(folder, 'auxiliary.step')) : null
    if (
      auxiliary &&
      (!verification.auxiliary?.passed || auxiliary.subarray(0, 13).toString() !== 'ISO-10303-21;')
    )
      throw Error('Display STEP validation failed.')
    const walls = document.vertical?.some((p) => p.holes.length)
      ? readFileSync(join(folder, 'walls.step'))
      : null
    if (walls && (!verification.walls?.passed || walls.subarray(0, 13).toString() !== 'ISO-10303-21;'))
      throw Error('Wall STEP validation failed.')
    return { step, auxiliary, walls, report: { ...document, verification } }
  } finally {
    rmSync(folder, { recursive: true, force: true })
  }
}
function main() {
  const { values } = parseArgs({
    options: {
      recipe: { type: 'string' },
      output: { type: 'string' },
      report: { type: 'string' },
      auxiliary: { type: 'string' },
      display: { type: 'boolean' },
      vertical: { type: 'string' },
      walls: { type: 'boolean' },
    },
  })
  const targets = Object.values(values)
    .filter((v) => typeof v === 'string')
    .map((path) => resolve(path))
  if (targets.length !== new Set(targets).size)
    throw Error('Use distinct paths for input, output and report.')
  const recipe = JSON.parse(readFileSync(values.recipe || 0, 'utf8'))
  if (values.display && values.auxiliary) throw Error('Choose --display or --auxiliary.')
  if (values.walls && (values.vertical || values.display)) throw Error('Choose --walls or --vertical.')
  const plan = study(recipe)
  if (!plan.vertical.some((p) => p.holes.length) && (values.vertical || values.walls))
    throw Error('This design has no supported wall openings.')
  if (!plan.auxiliary.length && (values.auxiliary || values.display))
    throw Error('This design has no separate display plate.')
  const { step, auxiliary, walls, report } = exportStudy(plan)
  const primary = values.walls ? walls : values.display ? auxiliary : step
  if (values.vertical) writeFileSync(values.vertical, walls)
  if (values.auxiliary) writeFileSync(values.auxiliary, auxiliary)
  if (values.report) writeFileSync(values.report, JSON.stringify(report, null, 2) + '\n')
  if (values.output) writeFileSync(values.output, primary)
  else process.stdout.write(primary)
  const n = report.holes.length
  console.error(
    'STEP design study. ' +
      n +
      ' top openings (' +
      report.estimatedOpenings +
      ' estimated), ' +
      report.auxiliary.length +
      ' detached plates (' +
      report.auxiliary.reduce((n, a) => n + a.holes.length, 0) +
      ' cuts' +
      (auxiliary && !values.auxiliary && !values.display ? ', separate output with --display' : '') +
      '), ' +
      (report.shared.length + report.auxiliary.reduce((n, a) => n + a.shared.length, 0)) +
      ' shared placements, ' +
      report.skippedTop.length +
      ' omitted top openings, ' +
      report.vertical.reduce((n, w) => n + w.holes.length, 0) +
      ' wall openings, ' +
      report.omittedOffPanel.length +
      ' side, front or rear controls excluded.',
  )
}
if (process.argv[1] && resolve(process.argv[1]) === file)
  try {
    main()
  } catch (e) {
    console.error(e instanceof SyntaxError ? 'Expected a UTF-8 V3 JSON recipe.' : e.message)
    process.exitCode = 1
  }
