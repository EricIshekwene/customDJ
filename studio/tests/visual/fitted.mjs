// Instrument the editor's real label painter with the local canvas implementation.
// No browser is required. The shipped texture can differ when a design predates
// the latest painter. Compare these candidates with the mounted photographs.
import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs'
import { join } from 'node:path'
import { createCanvas, GlobalFonts } from '@napi-rs/canvas'
import { fileURLToPath } from 'node:url'
import { parseArgs } from 'node:util'
import { compile, indexCatalog, mapping, validate, extent } from '../../lab/project.js'
import { plate, chassis } from '../../lab/plate.js'
import { wallFaces, wallFrame, wallPoint } from '../../catalog/walls.js'
import { verticalPanels } from '../../catalog/panels.js'
import { wallLegend, panelCaption, sameCapText } from '../../lab/legends.js'
import { sectorKey } from '../../lab/sectors.js'

const { values } = parseArgs({
  options: {
    site: { type: 'string', default: 'dist/BuilderV3' },
    out: { type: 'string' },
    recipe: { type: 'string' },
    proof: { type: 'string' },
  },
})
const read = (file) => JSON.parse(readFileSync(file))
const db = indexCatalog(read(join(values.site, 'catalog.json')))
const path = join(values.site, 'examples')
const list = values.recipe
  ? [values.recipe]
  : readdirSync(path)
      .filter((f) => f.endsWith('.json'))
      .map((f) => join(path, f))
GlobalFonts.registerFromPath(
  fileURLToPath(new URL('../../assets/BarlowCondensed-600.woff2', import.meta.url)),
  'Barlow Condensed',
)
let canvases = []
globalThis.document = {
  createElement(name) {
    if (name !== 'canvas') throw Error(name)
    const cv = createCanvas(32, 32),
      c = cv.getContext('2d')
    const original = c.fillText.bind(c)
    const texts = []
    canvases.push({ texts, cv })
    c.fillText = (text, x, y, max) => {
      const w = c.measureText(text).width
      const h = parseFloat(c.font.match(/([\d.]+)px/)[1])
      texts.push({
        text,
        x,
        y,
        w: Math.min(w, max),
        h,
        condense: Math.round(100 * Math.min(1, max / w)),
      })
      return original(text, x, y, max)
    }
    return cv
  },
}
const overlap = (a, b) =>
  Math.abs(a.x - b.x) < 0.5 * (a.w + b.w) && Math.abs(a.y - b.y) < 0.5 * (a.h + b.h)
function inspect(file) {
  const plan = read(file)
  if (plan.version !== 3) return
  const d = compile(db, validate(db, plan))
  const counts = {},
    rows = [],
    risks = [],
    placements = [],
    ambiguous = []
  const tag = (p, kind) => {
    rows.push({ id: p.id, face: p.face, source: p.src.device + '/' + p.src.id, kind })
    counts[kind] = (counts[kind] || 0) + 1
  }
  const unresolved = []
  const panels = verticalPanels(d)
  const sides = wallFaces.map((f) => panels.find((w) => w.face === f) ?? wallFrame(d, f))
  canvases = []
  const printed = new Map()
  if (d.rebuilt) plate(d, (entry) => printed.set(entry.p.id, entry))
  if (d.custom) chassis(d)
  for (const f of ['top', ...wallFaces]) {
    const panel = sides.find((w) => w.face === f)
    const top = f === 'top',
      parts = d.parts.filter((p) => p.face === f)
    if (top ? !d.rebuilt : !d.custom) {
      parts.forEach((p) => tag(p, 'stock'))
      continue
    }
    const page = canvases.shift()
    if (values.proof && page) {
      mkdirSync(values.proof, { recursive: true })
      const name = file
        .split('/')
        .at(-1)
        .replace(/\.json$/, '')
      writeFileSync(join(values.proof, name + '-' + f + '.png'), page.cv.toBuffer('image/png'))
    }
    const placed = page?.texts || []
    const boxes = parts.map((p) => {
      const { x, y } = top ? p : wallPoint(panel, p)
      const dim = top
        ? extent(p)
        : { w: Math.max(p.w, p.flange?.w || 0), d: Math.max(p.d, p.flange?.d || 0) }
      return {
        id: p.id,
        x,
        y,
        w: dim.w,
        h: dim.d,
        round:
          top &&
          !p.axis &&
          Math.abs(dim.w - dim.d) < 0.05 &&
          (p.shape === 'round' || /jog|platter/.test(p.type)),
      }
    })
    for (const [i, p] of parts.entries()) {
      const q = boxes[i]
      const expectedY = top
        ? [q.y - Math.max(q.h, p.cutout?.d || 0) / 2 - (/knob/.test(p.type) ? 5 : 3.15)]
        : [q.y - q.h / 2 - 3.3, q.y + q.h / 2 + 3.3]
      const found = top && printed.get(p.id)
      const label = placed.find((t) =>
        top
          ? found && Math.abs(t.x - found.x) < 0.01 && Math.abs(t.y - found.y) < 0.01
          : Math.abs(t.x - q.x) < 0.01 && expectedY.some((y) => Math.abs(y - t.y) < 0.01),
      )
      if (label) {
        tag(p, 'printed')
        if (found) label.position = found.position
        if (top && sameCapText(label.text, p.capText))
          risks.push({ id: p.id, issue: 'duplicate cap lettering', label: label.text })
        label.id = p.id
        label.face = f
        label.source = p.src.device + '/' + p.src.id
        placements.push(label)
        const overlaps = boxes
          .filter(
            (box) =>
              box.id !== p.id &&
              (box.round
                ? Math.hypot(
                    Math.max(0, Math.abs(label.x - box.x) - label.w / 2),
                    Math.max(0, Math.abs(label.y - box.y) - label.h / 2),
                  ) <
                  box.w / 2
                : overlap(label, box)),
          )
          .map((box) => box.id)
        if (overlaps.length)
          risks.push({
            id: p.id,
            issue: 'near swept part envelope',
            others: overlaps,
            label: label.text,
          })
        if (label.condense < 54)
          risks.push({ id: p.id, issue: 'condensed under 54%', label: label.text })
        if (/\b(?:icons?|printed|top edge|top face|unknown)\b/i.test(label.text))
          risks.push({ id: p.id, issue: 'metadata on face', label: label.text })
      } else if (
        !top &&
        Array.isArray(wallLegend(p)) &&
        expectedY.some((y) => {
          // Icon-only labels have no fillText call. Verify legible ink at either allowed placement.
          const scale = page.cv.width / panel.width
          const area = page.cv
            .getContext('2d')
            .getImageData(
              Math.round((q.x - 2) * scale),
              Math.round((y - 1.5) * scale),
              Math.round(4 * scale),
              Math.round(3 * scale),
            )
          return area.data.some((v, i) => i % 4 === 0 && v > 120)
        })
      )
        tag(p, 'pictogram')
      else if (top && (/jog|platter|performance_pad|led_meter/.test(p.type) || sectorKey(p)))
        tag(p, 'self-evident or integrated')
      else if (top && p.capText && (!p.caption || sameCapText(p.caption, p.capText)))
        tag(p, 'cap marked')
      else if (top && !panelCaption(p)) tag(p, 'no separate legend')
      else {
        tag(p, 'unplaced')
        unresolved.push({
          id: p.id,
          face: p.face,
          source: p.src.device + '/' + p.src.id,
          role: p.role,
          caption: p.caption || p.label || p.name,
        })
      }
      if (
        p.extra &&
        !p.role &&
        mapping(p.src, db.devices.get(p.src.device)) &&
        !mapping(p.src, db.devices.get(p.src.device)).startsWith('bank.')
      )
        risks.push({
          id: p.id,
          issue: 'extra retained an empty action',
          source: p.src.device + '/' + p.src.id,
        })
    }
    for (const [i, a] of placed.entries())
      for (const b of placed.slice(i + 1)) {
        if (overlap(a, b)) risks.push({ id: a.id, issue: 'printed labels overlap', other: b.id })
        if (a.text === b.text && Math.hypot(a.x - b.x, a.y - b.y) < Math.max(22, (a.w + b.w) * 0.6 + 5))
          ambiguous.push({ label: a.text, ids: [a.id, b.id] })
      }
  }
  return {
    name: plan.name || d.title,
    file: file.split('/').at(-1),
    parts: rows.length,
    counts,
    unresolved,
    risks,
    ambiguous,
    placements,
  }
}
const items = list.map(inspect).filter(Boolean)
for (const item of items)
  console.log(item.file, item.counts, item.risks.length, 'risks', item.ambiguous.length, 'repeated')
if (values.out) writeFileSync(values.out, JSON.stringify(items, null, 2) + '\n')
