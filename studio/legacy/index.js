import { openings } from '../lab/plate.js'
import { verticalPanels } from '../catalog/panels.js'
import { addPart, compile, editPart, round, roles, validRoles, validate } from '../lab/project.js'
import { clearance, checkLayout, footprint, nearestFree } from '../catalog/fit.js'
import { wallFrame } from '../catalog/walls.js'
import { expand, fromTemplate } from './source.js'
import { candidates, donorPool, roleFor } from './matching.js'
export { legacyTemplates } from './source.js'

export function previewTemplate(db, id) {
  return previewLegacy(db, fromTemplate(id))
}

function fits(device, face, b, x, y, occupied) {
  const wall = face === 'top' ? null : wallFrame(device, face)
  const horizontal = wall ? wall.left + wall.marginX : 0
  if (
    x - b.w / 2 < horizontal ||
    x + b.w / 2 > device.width - horizontal ||
    y - b.d / 2 < (wall ? wall.top + wall.marginTop : 0) ||
    y + b.d / 2 > (wall ? device.height - 10 - wall.marginBottom : device.depth)
  )
    return false
  const box = { ...b, x, y }
  return occupied.every((o) => o.face !== face || clearance(box, o) >= 0.09)
}

function pick(row, db, donors, device, occupied) {
  const options = candidates(row, donors)
  if (!options.length)
    return {
      why:
        'No measured equivalent for ' +
        (row.p.media || row.p.kind) +
        ' on the ' +
        row.face +
        ' face.',
    }
  const { x, y, face } = row
  const exact = options.find((o) => fits(device, face, o.b, x, y, occupied))
  if (exact && exact.score < options[0].score + 0.45) return { src: exact.src, x, y }
  // Prefer a close match displaced slightly over a drastically different
  // component. Never move a control to the other side of a crowded panel.
  const checked = new Set()
  for (const o of options) {
    if (checked.size >= 4 || o.score > options[0].score + 0.65) break
    const dim = o.b.w + '/' + o.b.d
    if (checked.has(dim)) continue
    checked.add(dim)
    const spot = nearestFree(device, o.src, x, face === 'top' ? y : -y)
    if (!spot) continue
    const u = round(spot.x),
      v = round(face === 'top' ? spot.y : -spot.z)
    const delta = Math.hypot(u - x, v - y)
    if (
      delta > Math.min(20, Math.max(4, Math.max(row.w, row.d) * 0.25)) ||
      (exact && o.score + delta * 0.08 > exact.score)
    )
      continue
    if (fits(device, face, o.b, u, v, occupied)) return { src: o.src, x: u, y: v }
  }
  if (exact) return { src: exact.src, x, y }
  return {
    why: 'No nearby measured ' + row.p.kind + ' fit the available space on the ' + face + ' face.',
  }
}

// A free-standing arm cannot track a record. Keep the bearings, cartridge,
// counterweight and spindle in their measured relationship to the platter.
// The V3 arm solver checks this same invariant before enabling playback.
function recordDeck(db, rows, device, note) {
  const donor = db.devices.get('technics-sl-1200gr2')
  const platter = rows.find((r) => r.p.role === 'tt-platter' && r.face === 'top')
  const arm = rows.find(
    (r) => r.p.kind === 'tonearm' && r.face === 'top' && r.m.deck === platter?.m.deck,
  )
  if (!platter || !donor || !arm) return []
  const pivot = donor.byId.get('deck.platter')
  const rig = donor.parts.filter(
    (p) =>
      p.face === 'top' && (p.id.startsWith('tonearm.') || p.id === 'deck.spindle' || p === pivot),
  )
  const members = rig
    .filter((p) => p.type !== 'counterweight' || arm.p.counterweight)
    .filter((p) => p.type !== 'tonearm_dial' || arm.p.antiSkate)
  const positions = members.map((src) => {
    const row = src === pivot ? platter : src.type === 'tonearm' ? arm : null
    const x = round(platter.x + src.x - pivot.x),
      y = round(platter.y + src.y - pivot.y)
    return { src, x, y, row }
  })
  if (positions.some(({ src, x, y }) => !fits(device, 'top', footprint(src), x, y, []))) return []
  const p = positions.find(({ src }) => src.type === 'tonearm')
  if (!p || Math.hypot(p.x - arm.x, p.y - arm.y) > 35) return []
  note(
    'change',
    arm.path,
    'A rigid measured turntable group preserves stylus reach. Its spindle, bearings, arm and pickup share a fixed offset from the platter. Arm options use the donor hardware.',
  )
  return positions.map(({ src, x, y, row }) => ({
    src,
    x,
    y,
    row: {
      ...(row || {
        path: arm.path + ' / ' + src.id,
        p: { kind: src.type },
        x,
        y,
        w: src.w,
        d: src.d,
        face: 'top',
        role: '',
      }),
      group: 'legacy-record',
      groupName: 'Record and tonearm',
    },
  }))
}

export function previewLegacy(db, raw, study) {
  const notes = [],
    note = (kind, path, message) => notes.push({ kind, path, message })
  const { design, build, rows } = expand(raw, note)
  if (study) study(design,rows,notes)
  const device = compile(db, design),
    occupied = [],
    donors = donorPool(db, build)
  const stats = {
    modules: build.modules.length,
    parts: 0,
    connected: 0,
    omitted: 0,
    moved: 0,
    sockets: 0,
  }
  function put(row, src, x, y) {
    const role = validRoles(src).some(([r]) => r === row.role) ? row.role : ''
    const wall = row.face !== 'top'
    const uid = addPart(
      design,
      src,
      x,
      wall ? (row.face === 'rear' ? 0 : device.depth) : y,
      role,
      row.group,
      row.groupName,
      wall ? -y : 0,
    )
    if (row.caption || row.paint) editPart(design, uid, { paint: row.paint, caption: row.caption })
    const b = { ...footprint(src), face: row.face, x, y }
    occupied.push(b)
    const e = design.extra.at(-1)
    device.parts.push({ ...src, id: uid, x: e.x, y: e.y, z: e.z ?? 0 })
    donors.preferred.add(src.device)
    stats.parts++
    if (role) {
      stats.connected++
      if (device.parts.slice(0, -1).some((p) => p.role === role))
        note(
          'change',
          row.path,
          'Also controls ' + roles[role] + '. These controls share one function.',
        )
      device.parts.at(-1).role = role
    }
    if (src.type === 'socket' || src.type === 'terminal') stats.sockets++
    const moved = x !== row.x || y !== row.y
    if (moved) stats.moved++
    const old = row.p
    const shift = moved ? ` Moved from (${row.x}, ${row.y}).` : ''
    const travel = src.axis ? ` Travel ${old.travel} → ${src.travel} mm along ${src.axis}.` : ''
    const paint = row.paint ? ' Paint ' + row.paint + '.' : ''
    const size = `${row.w} × ${row.d} → ${round(b.w)} × ${round(b.d)} mm`
    note(
      'part',
      row.path,
      `${uid} · ${src.device} / ${src.id} · ${old.role || old.kind} → ${roles[role]}. ${row.face} (${x}, ${y}) mm. ${size}.${shift}${travel}${paint}`,
    )
  }
  for (const row of rows) {
    row.addon = build.base === 'addon' && build.templateId === 'add-pads'
    row.role = roleFor(row)
  }
  const assembly = recordDeck(db, rows, device, note)
  const fixed = new Set(assembly.map((a) => a.row.path))
  for (const { row, src, x, y } of assembly) put(row, src, x, y)
  // Larger parts have fewer fitting alternatives. Resolve them first, with
  // stable ordering within a size class and explicit wall controls before I/O.
  rows.sort((a, b) => Number(!a.m) - Number(!b.m) || b.w * b.d - a.w * a.d)
  for (const row of rows) {
    if (fixed.has(row.path)) continue
    if (design.extra.length >= 400) {
      note('omitted', row.path, 'V3 supports up to 400 parts.')
      continue
    }
    const { src, x, y, why } = pick(row, db, donors, device, occupied)
    if (!src) {
      note('omitted', row.path, why)
      continue
    }
    put(row, src, x, y)
    if (src.type === 'target_light' && src.id === 'deck.stylus_light') {
      const key = db.devices.get(src.device).byId.get('deck.stylus_light_switch')
      if (!key) continue
      const sx = round(x + key.x - src.x), sy = round(y + key.y - src.y)
      const pos = nearestFree(device, key, sx, sy)
      if (!pos || Math.hypot(pos.x - sx, pos.y - sy) > 12 || design.extra.length >= 400) {
        note('omitted', row.path, 'No adjacent space for the release switch. Press the lamp directly.')
        continue
      }
      note('change', row.path, 'Added the matching pop-up light release from ' + src.device + '.')
      put({ ...row, x:sx, y:sy, w:key.w, d:key.d, p:{kind:'lamp release'}, role:'', caption:'', paint:'' },
        key, pos.x, pos.y)
    }
  }
  stats.omitted = notes.filter((n) => n.kind === 'omitted').length
  const recipe = validate(db, design)
  const panel = compile(db, recipe)
  const fit = checkLayout(panel)
  if (!fit.ok) throw Error(fit.issues.find((i) => i.severity === 'error').message)
  for (const issue of fit.issues)
    note('fit', issue.code, issue.message + (issue.ids.length ? ' ' + issue.ids.join(', ') : ''))
  const top = openings(panel)
  for (const face of [top, ...top.auxiliary, ...verticalPanels(panel)])
    for (const u of face.unresolved)
      note('fit', u.id, 'Mounting opening unresolved. ' + u.reason + '.')
  return { recipe, stats, notes }
}
