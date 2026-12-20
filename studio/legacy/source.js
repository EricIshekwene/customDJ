// Only the old builder's pure model code belongs here. Its UI parser imports
// artwork and storage, so check the same build-code envelope before sanitizing.
import { loadCatalog } from '../../app/src/core/catalog/index.ts'
import { DEFAULT_LOOK, MAX_MODULES } from '../../app/src/core/defaults.ts'
import { primExtent } from '../../app/src/core/primitives.ts'
import { resolveBuildFresh } from '../../app/src/core/resolve.ts'
import { sanitizeBuildReport, upgradeBuild } from '../../app/src/core/sanitize.ts'
import { socketRows } from '../../app/src/core/system.ts'
import { buildFromTemplate, TEMPLATES } from '../../app/src/core/templates.ts'
import { defaults, finishes, paints, recipe, round } from '../lab/project.js'

export const legacyTemplates = TEMPLATES.map((t) => Object.freeze({ ...t }))
export function fromTemplate(id) {
  const t = legacyTemplates.find((t) => t.id === id)
  if (!t) throw Error('Unknown original builder template.')
  return buildFromTemplate(t.base, t.id)
}

const object = (v) => v && typeof v === 'object' && !Array.isArray(v)
const text = (v) => typeof v === 'string'
const finite = Number.isFinite
function read(raw, note) {
  const code = text(raw) ? raw : JSON.stringify(raw)
  if (!code || code.length > 4_000_000)
    throw Error('Use one original build code of up to 4 million characters.')
  let src
  try {
    src = JSON.parse(code)
  } catch {
    throw Error('The build code must be complete JSON.')
  }
  if (src?.schema !== 1) throw Error('Expected an original CustomDJ schema 1 build code.')
  const { chassis: c, modules, engravings, system: s } = src
  if (
    !object(c) ||
    !object(c.skin) ||
    ![c.width, c.depth, c.height].every(finite) ||
    !object(src.look) ||
    !object(s) ||
    ![s.masterOut, s.headphones, s.software, modules, engravings].every(Array.isArray) ||
    !modules.every(
      (m) =>
        object(m) &&
        text(m.id) &&
        text(m.type) &&
        m.type &&
        finite(m.x) &&
        finite(m.y) &&
        [0, 90, 180, 270].includes(m.rot) &&
        object(m.params),
    ) ||
    !engravings.every(
      (e) => object(e) && text(e.id) && text(e.text) && [e.x, e.y, e.size].every(finite),
    )
  )
    throw Error('This code is missing part of the original design.')
  if (modules.length > MAX_MODULES || engravings.length > 24)
    throw Error('This code exceeds the original limit of 120 modules or 24 engravings.')
  if (!text(src.name) || !src.name.trim()) src.name = 'Loaded build'
  loadCatalog()
  const { build, changes } = sanitizeBuildReport(src)
  if (!build) throw Error('Unknown original builder base.')
  for (const change of changes) note('change', 'Original builder', change)
  const b = upgradeBuild(build)
  for (const key of Object.keys(src)) {
    if (
      ![
        'schema',
        'base',
        'name',
        'id',
        'templateId',
        'chassis',
        'look',
        'modules',
        'system',
        'engravings',
        'handArranged',
        'pins',
        'overrides',
        'inspiredBy',
      ].includes(key)
    )
      note('omitted', key, 'Unknown design field.')
  }
  for (const [i, m] of modules.entries()) {
    for (const k of Object.keys(m))
      if (
        !['id', 'x', 'y', 'type', 'rot', 'params', 'deck', 'channel', 'mirrored', 'face'].includes(
          k,
        )
      )
        note('omitted', modulePath(i, m), 'Unknown module field ' + k + '.')
    const q = b.modules[i]
    for (const key of ['deck', 'channel', 'x', 'y', 'rot', 'face', 'mirrored'])
      if (m[key] !== q[key])
        note(
          'change',
          modulePath(i, m),
          key +
            ' adjusted by the original builder from ' +
            JSON.stringify(m[key] ?? 'unset') +
            ' to ' +
            JSON.stringify(q[key] ?? 'unset') +
            '.',
        )
  }
  for (const pin of Array.isArray(src.pins) ? src.pins : [])
    note('omitted', 'Pinned setting', JSON.stringify(pin) + ' is editable in V3.')
  for (const item of Array.isArray(src.overrides) ? src.overrides : [])
    note('omitted', 'Forced link', JSON.stringify(item) + ' does not carry over.')
  if (src.inspiredBy)
    note(
      'change',
      'Reference',
      'A matching reference unit is preferred when available. Inspiration metadata stays in the original design.',
    )
  return { b, src }
}

const clipped = (v, n) => v.slice(0, n).replace(/[\uD800-\uDBFF]$/, '')
const channel = (v, i) => parseInt(v.slice(i, i + 2), 16)
function nearest(hex, palette) {
  const cost = (color) =>
    [1, 3, 5].reduce((sum, i) => sum + (channel(hex, i) - channel(color, i)) ** 2, 0)
  return Object.keys(palette)
    .filter((k) => palette[k])
    .sort((a, b) => cost(palette[a]) - cost(palette[b]))[0]
}
function appearance(b, src, note) {
  const c = b.chassis
  const result = recipe('custom', b.name)
  // Old height excludes feet. The V3 enclosure includes 10 mm feet.
  const sizes = [c.width, c.depth, c.height + 10]
  result.size = sizes.map((n, i) => Math.min([1800, 850, 185][i], Math.max(n, [180, 160, 28][i])))
  result.finish = nearest(c.faceColor, finishes)
  const coat = {
    anodized: 'Satin',
    satin: 'Satin',
    gloss: 'Gloss',
    matte: 'Powder coat',
    brushed: 'Brushed alloy',
  }[c.faceFinish]
  result.look = { ...defaults, coat }
  note(
    'change',
    'Enclosure',
    `Flat V3 enclosure, ${result.size.join(' × ')} mm including 10 mm feet. Original ${c.width} × ${c.depth} × ${c.height} mm excluded feet. Positions are in millimetres and centered on the new panel.`,
  )
  note(
    'change',
    'Finish',
    `${c.faceColor} ${c.faceFinish} ${c.faceMaterial} → ${result.finish}, ${coat}. The separate ${c.color} ${c.finish} ${c.material} shell, ${c.corner} mm corners and original foot geometry are replaced.`,
  )
  const {
    width,
    depth,
    height,
    corner,
    color,
    finish,
    material,
    faceColor,
    faceMaterial,
    faceFinish,
    skin,
    ...details
  } = src.chassis
  note(
    'change',
    'Body details',
    'V3 uses standard walls, feet and a flat top in place of ' + JSON.stringify(details) + '.',
  )
  if (skin.pattern !== 'none' || skin.art)
    note(
      'omitted',
      'Skin',
      'The ' + (skin.pattern || 'custom') + ' skin is omitted. No picture files are read.',
    )
  note(
    'change',
    'Lighting and legends',
    'Donors supply their own lighting and graphics. Custom cap colors use the nearest paint. Legends use V3 placement and ink. Original look ' +
      JSON.stringify(src.look) +
      '.',
  )
  note(
    'change',
    'System',
    'Sockets represent the requested ports visually. No electronics, software, price or wiring are inferred. Original settings ' +
      JSON.stringify(src.system) +
      '.',
  )
  for (const [i, e] of src.engravings.entries()) {
    const path = 'Engraving ' + (i + 1)
    if (e.art) {
      note('omitted', path, 'Artwork “' + e.text + '” stays with the original design.')
      continue
    }
    if (!e.text.trim() || result.look.inscription) {
      note(
        'omitted',
        path,
        'Only one nonempty text inscription is supported. Skipped “' + e.text + '”.',
      )
      continue
    }
    result.look.inscription = clipped(e.text.trim(), 36)
    note(
      'change',
      path,
      `“${e.text}” → “${result.look.inscription}” on the front wall where space permits. Original ${JSON.stringify(e.surface || 'top')} position, size, rotation, spacing, typeface, color and application method are replaced.`,
    )
  }
  return result
}

function paintFor(p, look) {
  const key = {
    knob: 'capColor',
    encoder: 'capColor',
    fader: 'capColor',
    pad: 'padColor',
    button: 'buttonColor',
  }[p.kind]
  if (!key) return
  const hex = p.capColor || p.color || (look[key] !== DEFAULT_LOOK[key] ? look[key] : null)
  if (/^#[0-9a-f]{6}$/i.test(hex)) return nearest(hex, paints)
}
const modulePath = (i, m) =>
  `${i + 1} · ${m.type}` +
  (m.deck ? ' · deck ' + m.deck : '') +
  (m.channel ? ' · channel ' + m.channel : '')
export function expand(raw, note) {
  const { b, src } = read(raw, note),
    r = resolveBuildFresh(b)
  if (b.base === 'addon' && b.templateId === 'add-pads')
    note(
      'change',
      'Add-on MIDI',
      'For audition, generic pads trigger A and B hot cues. Generic knobs set trim and filter on channels 1–4 and faders control their levels. Each assignment is editable.',
    )
  const design = appearance(b, src, note),
    rows = []
  const dx = (design.size[0] - b.chassis.width) / 2,
    dy = (design.size[1] - b.chassis.depth) / 2
  const resolved = new Map(r.modules.map((m) => [m.placed.id, m]))
  for (const [i, m] of b.modules.entries()) {
    const rm = resolved.get(m.id),
      path = modulePath(i, m)
    if (!rm || !rm.primitives.length) {
      note('omitted', path, 'No controls could be resolved for this module.')
      continue
    }
    const { face, def, params } = rm
    const config = src.modules[i].params
    note(
      'change',
      path,
      'Mapped the original layout. Donor mechanics, cap shapes, display behavior, LED modes and initial values replace module settings ' +
        JSON.stringify(config) +
        '.' +
        (m.rot ? ' Centers follow the rotated layout. Donor graphics remain upright.' : '') +
        (rm.lift ? ' The original raised or recessed mounting is flattened.' : ''),
    )
    for (const k of Object.keys(config))
      if (!Object.hasOwn(params, k) && !['fromUnit', 'fromUnitName'].includes(k))
        note('omitted', path, 'Unrecognized option ' + k + '.')
    const group = 'legacy' + i,
      groupName =
        def.name +
        (m.deck ? ' · Deck ' + m.deck : '') +
        (m.channel ? ' · Channel ' + m.channel : '')
    for (const { prim: p, fx, fy, frot } of rm.primitives) {
      const target = path + ' / ' + p.id
      if (p.kind === 'label') {
        note(
          'omitted',
          target,
          'Standalone printed label “' + p.text + '” is replaced by V3 legends.',
        )
        continue
      }
      const { w, h } = primExtent(p)
      const [width, depth] = frot % 180 ? [h, w] : [w, h]
      const label = [p.legend, p.legend2].filter(Boolean).join(' / ') || p.role || p.id
      const caption = clipped(label, 28)
      if (label !== caption)
        note('change', target, 'Shortened legend “' + label + '” to “' + caption + '”.')
      rows.push({
        m,
        params,
        p,
        face,
        group,
        groupName,
        caption,
        paint: paintFor(p, b.look),
        path: target,
        x: round(fx + dx),
        y: round(fy + (face === 'top' ? dy : 0)),
        w: round(width),
        d: round(depth),
      })
    }
  }
  for (const face of ['rear', 'front'])
    for (const [i, slot] of socketRows(b, face).slots.entries()) {
      const { connector: id, label } = slot.connector
      const count = id.endsWith('-pair') ? 2 : 1
      for (let j = 0; j < count; j++) {
        const caption = label + (count === 2 ? (j ? ' R' : ' L') : '')
        const w = slot.w / count
        rows.push({
          p: { kind: 'socket', id, media: id, right: !!j },
          face,
          caption,
          group: face + i,
          groupName: label,
          x: round(dx + slot.x + w * (j + 0.5)),
          y: round(slot.y + slot.h / 2),
          w,
          d: slot.h,
          path: face + ' / ' + id + ' ' + (i + 1) + ' · ' + caption,
        })
      }
    }
  return { design, rows, build: b }
}
