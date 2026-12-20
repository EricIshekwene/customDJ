import { wallFrame, wallOpening, wallPosition } from './walls.js'
// Face coordinates are in millimetres. This is a swept 2D envelope check.
// It cannot prove hidden shaft, wiring or electrical compatibility.
const EPS = 1e-5
const faces = new Set(['top', 'front', 'rear', 'left', 'right'])
const finite = Number.isFinite
const positive = (n) => finite(n) && n > 0
const name = (p) => p.name || p.id
const mm = (n) => (Math.ceil((n - EPS) * 10) / 10).toFixed(1) + ' mm'
const side = (p) => p.face === 'left' || p.face === 'right'
const axis = (p) => p.axis === 'x' || p.axis === 'y'
const report = (issues) => ({ ok: !issues.some((i) => i.severity === 'error'), issues })
const issue = (severity, code, message, ...ids) => ({ severity, code, message, ids })

export function footprint(p) {
  const x = side(p) ? p.y : p.x,
    y = p.face === 'top' ? p.y : -p.z
  let w = Math.max(p.w, p.skirt || 0, p.cutout?.w || 0)
  let d = Math.max(p.d, p.skirt || 0, p.cutout?.d || 0)
  if (p.face !== 'top') {
    const a = wallOpening(p)
    w = Math.max(w, a?.w || 0, p.flange?.w || 0)
    d = Math.max(d, a?.d || 0, p.flange?.d || 0)
  }
  if (axis(p)) {
    const stroke = p.travel || 0,
      rail = p.slotLength || 0,
      slot = p.slotWidth || 0
    if (p.axis === 'x') {
      w = Math.max(w + stroke, rail)
      d = Math.max(d, slot)
    } else {
      d = Math.max(d + stroke, rail)
      w = Math.max(w, slot)
    }
  }
  const r =
    p.shape === 'round' &&
    !p.flange &&
    !axis(p) &&
    Math.abs(w - d) < EPS &&
    (!p.cutout || p.cutout.shape === 'round')
      ? w / 2
      : 0
  return { x, y, w, d, r }
}

// A signed separation (negative means shared area) for disc/box, disc/disc and box/box.
export function clearance(a, b) {
  const x = Math.abs(a.x - b.x) - (a.w + b.w) * 0.5 + a.r + b.r
  const y = Math.abs(a.y - b.y) - (a.d + b.d) * 0.5 + a.r + b.r
  const outside = x > 0 || y > 0
  return (outside ? Math.hypot(Math.max(x, 0), Math.max(y, 0)) : Math.max(x, y)) - a.r - b.r
}
function limits(device, p, b) {
  const width = side(p) ? device.depth : device.width
  const depth = p.face === 'top' ? device.depth : device.height
  const edges =
    p.face === 'top'
      ? ['left', 'right', 'rear', 'front']
      : [side(p) ? 'rear' : 'left', side(p) ? 'front' : 'right', 'top', 'bottom']
  const gaps = [b.x - b.w / 2, width - b.x - b.w / 2, b.y - b.d / 2, depth - b.y - b.d / 2]
  if (p.face !== 'top') {
    const f = wallFrame(device, p.face)
    gaps[0] -= f.left + f.marginX
    gaps[1] -= f.left + f.marginX
    gaps[2] -= f.top + f.marginTop
    gaps[3] -= 10 + f.marginBottom
  }
  const gap = Math.min(...gaps)
  return [gap, edges[gaps.indexOf(gap)]]
}
function valid(p) {
  if (!p || !p.id || !faces.has(p.face) || ![p.w, p.d].every(positive) || !finite(p.x) || !finite(p.y))
    return false
  if (p.face !== 'top' && !finite(p.z)) return false
  if ((p.axis || p.type?.endsWith('fader')) && (!axis(p) || !positive(p.travel))) return false
  const b = footprint(p)
  return positive(b.w) && positive(b.d)
}
function originalOf(device, parts) {
  // A compiled build has the current instances in .parts, with original stored
  // on each one. Raw catalogs are paired with a separate proposed parts list.
  const bases = new Map()
  if (device.parts !== parts || device.parts?.some((p) => p?.original)) {
    for (const q of device.parts ?? []) if (q && !q.extra) bases.set(q.id, q.original ?? q)
  } else if (device.source && device.kind !== 'custom') {
    for (const q of device.parts ?? []) if (q && !q.extra && !q.moved && !q.swapped) bases.set(q.id, q)
  }
  for (const p of parts) if (p?.original && !p.extra) bases.set(p.id, p.original)
  return bases
}
function compare(target, p) {
  if (target.type !== p.type)
    return issue(
      'error',
      'type',
      'Choose another ' + target.type.replaceAll('_', ' ') + ' for ' + name(target) + '.',
      target.id,
    )
  if (target.face !== p.face)
    return issue(
      'error',
      'face',
      'Choose a ' + target.face + '-panel donor for ' + name(target) + '.',
      target.id,
    )
  if (target.axis !== p.axis)
    return issue(
      'error',
      'axis',
      'Use a ' + (target.axis === 'x' ? 'horizontal' : 'vertical') + ' fader for ' + name(target) + '.',
      target.id,
    )
  return null
}
export function replacePart(target, donor) {
  const original = target.original ?? target,
    src = donor.src ?? donor
  return {
    ...src,
    id: target.id,
    x: target.x,
    y: target.y,
    z: target.z,
    section: target.section,
    role: target.role,
    extra: !!target.extra,
    group: target.group,
    groupName: target.groupName,
    paint: target.paint,
    moved: !!target.moved,
    swapped: src.id !== original.id || src.device !== original.device,
    original,
    src,
  }
}
function mountIssue(p, base) {
  if (!base) return
  if (
    axis(p) &&
    (Math.abs((base.slotWidth || 0) - (p.slotWidth || 0)) > 0.1 ||
      Math.abs((base.slotLength || 0) - (p.slotLength || 0)) > 0.1)
  ) {
    return issue(
      'warning',
      'slot',
      name(p) +
        ' needs a new slot. Verify the ' +
        mm(p.slotLength || p.travel) +
        ' rail and mounting depth.',
      p.id,
    )
  }
  if (
    base.cutout &&
    p.cutout &&
    (base.cutout.shape !== p.cutout.shape ||
      Math.abs(base.cutout.w - p.cutout.w) > 0.1 ||
      Math.abs(base.cutout.d - p.cutout.d) > 0.1)
  ) {
    return issue(
      'warning',
      'cutout',
      name(p) +
        ' needs a new opening. Check ' +
        mm(p.cutout.w) +
        ' × ' +
        mm(p.cutout.d) +
        ' against the panel.',
      p.id,
    )
  }
  if (p.type === 'socket' && p.style !== base.style)
    return issue(
      'warning',
      'connector',
      'Verify the opening, wiring and signal type for ' + name(p) + '.',
      p.id,
    )
}
function samePosition(p, q) {
  return p.x === q.x && p.y === q.y && p.z === q.z && p.face === q.face
}
function unchanged(p, q) {
  return (
    q &&
    samePosition(p, q) &&
    !p.swapped &&
    p.device === q.device &&
    p.template === q.template &&
    ['w', 'd', 'shape', 'skirt', 'travel', 'slotLength', 'slotWidth'].every((k) => p[k] === q[k]) &&
    p.cutout?.w === q.cutout?.w &&
    p.cutout?.d === q.cutout?.d
  )
}
// Shared source sections retain their own internal overlap. Constrain the
// exception to a rigid translation of two distinct original placements.
// Rounded design positions may differ by up to 0.01 mm across a pair.
function inheritedPair(p, q) {
  const a = p.original,
    b = q.original
  if (!p.group || p.group !== q.group || !a?.device || a.device !== b?.device || a.id === b.id)
    return false
  if (p.moved || p.swapped || q.moved || q.swapped) return false
  if (
    p.template !== a.template ||
    q.template !== b.template ||
    p.device !== a.device ||
    q.device !== b.device
  )
    return false
  return (
    Math.abs(p.x - q.x - (a.x - b.x)) <= 0.02 + EPS &&
    Math.abs(p.y - q.y - (a.y - b.y)) <= 0.02 + EPS &&
    Math.abs(p.z - q.z - (a.z - b.z)) <= 0.02 + EPS
  )
}
function inspect(device, parts, only) {
  if (!device || !Array.isArray(parts) || ![device.width, device.depth, device.height].every(positive))
    return report([issue('error', 'body', 'Set positive panel dimensions in millimetres.')])
  const issues = [],
    stock = originalOf(device, parts),
    seen = new Set(),
    rows = []
  const uncertain = [],
    mounts = []
  for (const p of parts) {
    const active = !only || p?.id === only
    if (!valid(p)) {
      if (active)
        issues.push(
          issue(
            'error',
            'dimensions',
            'Check the position, dimensions and fader travel for ' + (p?.id || 'the part') + '.',
            p?.id,
          ),
        )
      continue
    }
    if (seen.has(p.id) && active)
      issues.push(issue('error', 'duplicate', 'Give each control a distinct instance ID.', p.id))
    seen.add(p.id)
    const base = stock.get(p.id),
      changed = !unchanged(p, base)
    const b = footprint(p)
    const before = base && valid(base) ? footprint(base) : null
    rows.push({ p, b, before, changed })
    if (!active || !changed) continue
    const incompatible = base && compare(base, p)
    if (incompatible) {
      issues.push(incompatible)
      continue
    }
    const [gap, edge] = limits(device, p, b)
    if (
      gap < -EPS &&
      (!before ||
        (p.face !== 'top' && !samePosition(p, base)) ||
        gap < limits(device, p, before)[0] - EPS)
    ) {
      issues.push(
        issue(
          'error',
          'bounds',
          name(p) + ' crosses the ' + edge + ' edge by ' + mm(-gap) + '. Move it inward.',
          p.id,
        ),
      )
    }
    if (p.estimated?.length) uncertain.push(p.id)
    const mounting = mountIssue(p, base)
    if (mounting) issues.push(mounting)
    else if (!base || p.template !== base.template || p.swapped) mounts.push(p.id)
  }
  // Compare edits with their stock pair, so an untouched nested control (for
  // example a record spindle inside a platter) cannot block an unrelated edit.
  for (let i = 0; i < rows.length; i++) {
    const { p, b, before, changed } = rows[i]
    if ((only && p.id !== only) || (!only && !changed)) continue
    for (let j = 0; j < rows.length; j++) {
      const other = rows[j],
        q = other.p
      if (j === i || (!only && other.changed && j < i) || p.face !== q.face) continue
      const gap = clearance(b, other.b)
      const tolerance =
        (p.confidence?.tolerance?.size || 0) * 0.5 + (q.confidence?.tolerance?.size || 0) * 0.5
      const minimum = p.face === 'top' ? 0 : 0.08
      if (gap >= Math.max(tolerance, minimum) - EPS) continue
      const baseline = before && other.before ? clearance(before, other.before) : Infinity
      if (gap >= baseline - EPS || inheritedPair(p, q)) continue
      if (gap >= -EPS && gap < minimum - EPS) {
        issues.push(
          issue(
            'error',
            'web',
            'Leave at least 0.08 mm of material between ' + name(p) + ' and ' + name(q) + '.',
            p.id,
            q.id,
          ),
        )
      } else if (gap < -EPS) {
        const motion = axis(p) || axis(q) ? ' through fader travel' : ''
        issues.push(
          issue(
            'error',
            'collision',
            name(p) +
              ' overlaps ' +
              name(q) +
              ' by ' +
              mm(-gap) +
              motion +
              '. Move a part or choose a smaller one.',
            p.id,
            q.id,
          ),
        )
      } else {
        issues.push(
          issue(
            'warning',
            'clearance',
            'Check the ' +
              mm(gap) +
              ' gap between ' +
              name(p) +
              ' and ' +
              name(q) +
              ' against the size estimates.',
            p.id,
            q.id,
          ),
        )
      }
    }
  }
  if (uncertain.length)
    issues.push(
      issue(
        'warning',
        'estimated',
        uncertain.length === 1
          ? 'One or more dimensions are estimated. Verify before fabrication.'
          : uncertain.length + ' parts have estimated dimensions. Verify before fabrication.',
        ...uncertain,
      ),
    )
  if (mounts.length)
    issues.push(
      issue(
        'info',
        'mount',
        'Confirm cutouts, shafts, wiring and hidden clearance separately.',
        ...mounts,
      ),
    )
  issues.sort(
    (a, b) =>
      ['error', 'warning', 'info'].indexOf(a.severity) -
      ['error', 'warning', 'info'].indexOf(b.severity),
  )
  return report(issues)
}
export function checkSwap(device, targetID, donorPart, parts = device?.parts) {
  const target = parts?.find((p) => p.id === targetID)
  if (!target || !donorPart)
    return report([issue('error', 'missing', 'Choose a target part and a donor.', targetID)])
  const bad = compare(target, donorPart)
  if (bad) return report([bad])
  const next = replacePart(target, donorPart)
  return {
    ...inspect(
      device,
      parts.map((p) => (p === target ? next : p)),
      targetID,
    ),
    part: next,
  }
}
export function checkLayout(device, parts = device?.parts) {
  return inspect(device, parts, null)
}

// Check the requested location first. Then sample nearby tangencies and an
// expanding grid. Limit search work on a dense panel. Null means no candidate
// was found at this resolution, not proof that packing is impossible.
export function nearestFree(device, p, x = side(p) ? p.y : p.x, y = p.face === 'top' ? p.y : p.z) {
  if (p.face !== 'top' && valid(p) && positive(device.height)) {
    const frame = wallFrame(device, p.face)
    const left = frame.left + frame.marginX,
      top = frame.top + frame.marginTop
    const width = frame.span - 2 * left,
      depth = frame.depth - frame.marginTop - frame.marginBottom
    const others = device.parts
      .filter((q) => q.face === p.face && q.id !== p.id && valid(q))
      .map((q) => {
        const b = footprint(q)
        return { ...b, x: b.x - left, y: b.y - top }
      })
    const result = search(width, depth, footprint(p), others, x - left, -y - top, 0.08)
    return result
      ? wallPosition(
          device,
          p.face,
          Math.round((result.x + left) * 100) / 100,
          -Math.round((result.y + top) * 100) / 100,
        )
      : null
  }
  if (
    !valid(p) ||
    p.face !== 'top' ||
    ![device.width, device.depth].every(positive) ||
    !finite(x) ||
    !finite(y)
  )
    return null
  const others = device.parts.filter((q) => q.face === 'top' && q.id !== p.id && valid(q)).map(footprint)
  return search(device.width, device.depth, footprint(p), others, x, y, 0)
}
function search(width, depth, b, others, x, y, minGap) {
  if (![width, depth].every(positive) || ![x, y].every(finite)) return null
  const ox = x,
    oy = y
  const clamp = (n, lo, hi) => Math.max(lo, Math.min(hi, n))
  const step = Math.max(2, Math.max(width, depth) / 230)
  for (const margin of [1, minGap]) {
    const lx = Math.ceil(100 * (b.w / 2 + margin)) / 100,
      rx = Math.floor(100 * (width - b.w / 2 - margin)) / 100
    const ly = Math.ceil(100 * (b.d / 2 + margin)) / 100,
      ry = Math.floor(100 * (depth - b.d / 2 - margin)) / 100
    if (rx < lx || ry < ly) continue
    x = clamp(ox, lx, rx)
    y = clamp(oy, ly, ry)
    let best = null,
      cost = Infinity
    function visit(cx, cy) {
      b.x = clamp(Math.round(cx * 100) / 100, lx, rx)
      b.y = clamp(Math.round(cy * 100) / 100, ly, ry)
      const length = (b.x - ox) ** 2 + (b.y - oy) ** 2
      if (length >= cost) return
      for (const o of others) {
        if (
          Math.abs(o.x - b.x) >= (o.w + b.w) / 2 + margin ||
          Math.abs(o.y - b.y) >= (o.d + b.d) / 2 + margin
        )
          continue
        if (clearance(b, o) < margin - EPS) return
      }
      best = { x: b.x, y: b.y }
      cost = length
    }
    visit(x, y)
    if (best) return best
    for (const o of others) {
      const dx = Math.ceil((o.w + b.w) * 50) / 100 + margin + 0.01,
        dy = Math.ceil((o.d + b.d) * 50) / 100 + margin + 0.01
      visit(o.x - dx, y)
      visit(o.x + dx, y)
      visit(x, o.y - dy)
      visit(x, o.y + dy)
    }
    const radius = Math.ceil(Math.max(rx - lx, ry - ly) / step)
    for (let n = 1; n <= radius && ((n - 1) * step) ** 2 < cost; n++) {
      const r = n * step
      for (let j = -n; j <= n; j++) {
        const t = j * step
        visit(x + t, y - r)
        visit(x + t, y + r)
        if (j !== n && j !== -n) {
          visit(x - r, y + t)
          visit(x + r, y + t)
        }
      }
    }
    if (best) return best
  }
  return null
}
