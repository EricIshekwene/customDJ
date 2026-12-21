import { wallFaces, wallFrame, wallOpening, wallPoint } from './walls.js'
// Top views from the housing studies. Y projects along the desk, except for
// the display bezel which is specified in local glass coordinates from its lip.
// These are envelopes for independent, flat plate studies, not hinge designs.
// [rear Y, front Y, tilt, left X, right X, source control group]
const pods = {
  'denon-dj-lc6000-prime': [0,63.58,19.05,0,319.5,/^screen_panel\./],
  'xdj-700': [4.92, 114.46, 9.04, 0, 238, /^hood\./],
  'djs-1000': [-8.08,98.72,11.665418,39.73,280.53,/^(hood|wing)\./],
  'xdj-1000mk2': [-12.76,96.95,11.34,20.05,284.91,/^(hood|wing)\./],
  'cdj-2000nxs2': [-9.9,120.88,11.03,44.5,275.5,/^(hood|wing)\./],
  'cdj-3000x': [-60.6, 120.2, 12.6, 42.65, 301.95, /^(hood|wing)\./],
  'cdj-3000': [-21, 117.3, 11.7, 49.4, 279.5, /^(hood|wing)\./],
  'opus-quad': [-67.31, 95.15, 14, 290.84, 634.84, /^screen\./],
  'prime-2': [-35.47, 77.06, 19.8, 232.5, 412.2, /^screen\.touchscreen$/],
  'denon-dj-prime-4': [-43.9, 90.7, 32, 244.34, 484.14, /^screen\.touchscreen$/],
  'prime-4-plus': [-43.9, 90.7, 32, 244.34, 484.14, /^screen\.touchscreen$/],
  'sc-live-2': [-48.4, 72, 19.7, 195.59, 456.09, /^screen_pod\./],
  'sc-live-4': [-50.3, 70.2, 19, 229.1, 489.6, /^screen_pod\./],
  'sc5000-prime': [0, 129.59, 18.67, 0, 320, /^screen_panel\./],
  'sc6000m-prime': [0, 174.47, 18.76, 0, 319.5, /^screen_panel\./],
  'sc6000-prime': [0, 174.45, 18.35, 0, 319.5, /^screen_panel\./],
  'xdj-az': [-54.5, 123.49, 13.995, 302, 594, /^(screen|browse)\./],
  'xdj-rx3': [-88.45, 82.85, 12.8, 237.87, 489.6, /^(screen|browse)\./],
  'xdj-xz': [-14.8, 109.99, 13.26, 298.5, 579.5, /^screen\./],
}
const mm = (x) => Math.round(x * 1e5) / 1e5
const src = (p) => p.src ?? p
const key = (p) => src(p).id
const original = (p) => !p.swapped && !p.moved && (!p.extra || p.group)
const linked = (a, b) =>
  original(a) &&
  original(b) &&
  src(a).device === src(b).device &&
  a.group === b.group &&
  ['x', 'y'].every((k) => Math.abs(a[k] - b[k] - src(a)[k] + src(b)[k]) <= 0.02)

// Exact clearance between rounded rectangles (includes capsules and circles).
export function clearance(a, b) {
  const r = a.r + b.r
  const x = Math.abs(a.x - b.x) - (a.w + b.w) / 2 + r,
    y = Math.abs(a.y - b.y) - (a.d + b.d) / 2 + r
  return (x > 0 || y > 0 ? Math.hypot(Math.max(x, 0), Math.max(y, 0)) : Math.max(x, y)) - r
}
function inside(h, w, d) {
  const x = Math.abs(h.x - w / 2) + h.w / 2 - h.r,
    y = Math.abs(h.y - d / 2) + h.d / 2 - h.r
  const r = 3.4
  return (
    Math.min(w / 2 - x, d / 2 - y) - h.r >= 0.4 - 1e-9 &&
    (h.r >= r - 0.4 ||
      Math.hypot(Math.max(x - w / 2 + r, 0), Math.max(y - d / 2 + r, 0)) + h.r <= r - 0.4 + 1e-9)
  )
}
function profile(p, a) {
  const half = Math.min(a.w, a.d) / 2
  const r = a.r ?? (a.shape === 'round' || a.shape === 'slot' ? half : Math.min(1.5, half))
  const x = mm(p.x + (a.dx || 0)),
    y = mm(p.y + (a.dy || 0))
  return { ...a, x, y, id: p.id, r, ...(a.shape === 'round' ? { w: 2 * r, d: 2 * r } : {}) }
}
function emitters(p) {
  const { x, dy, n, pitch, w, d, shape } = p.array
  return x.flatMap((dx) =>
    Array.from({ length: n }, (_, i) =>
      profile(p, {
        dx,
        dy: dy + i * pitch,
        w,
        d,
        shape,
        r: shape === 'round' ? w / 2 : 0.2,
        est: true,
        basis: 'Individual meter emitter',
      }),
    ),
  )
}
const browses = {
  'prime-2': 'mixer.browse',
  'denon-dj-prime-4': 'mixer.browse',
  'prime-4-plus': 'mixer.browse',
  'prime-go-plus': 'browse.encoder',
  'sc-live-2': 'screen_pod.browse',
  'sc-live-4': 'screen_pod.browse',
}
function carrier(parts, cut) {
  // The printed bezel extends 0.3 mm past the individual key envelopes.
  // Use its complete drawing boundary as an estimated carrier footprint.
  const host = parts[0]
  if (src(host).device === 'sl-1200mk7' && key(host) === 'deck.speed_33') {
    return {
      id: host.id,
      x: mm(host.x - src(host).x + 80.95),
      y: host.y,
      w: 48.7,
      d: 12.5,
      r: 1.6,
      shape: 'rect',
      est: true,
      basis: 'Speed bezel outside bounds',
    }
  }
  const a = parts.map((p) => profile(p, cut(p)))
  const bounds = (k, s) => [
    Math.min(...a.map((p) => p[k] - p[s] / 2)),
    Math.max(...a.map((p) => p[k] + p[s] / 2)),
  ]
  const [x0, x1] = bounds('x', 'w'),
    [y0, y1] = bounds('y', 'd')
  return {
    id: parts[0].id,
    x: mm((x1 + x0) / 2),
    y: mm((y1 + y0) / 2),
    w: mm(x1 - x0),
    d: mm(y1 - y0),
    shape: 'rect',
    r: 1.5,
    est: true,
    basis: 'Combined carrier envelope',
  }
}
// Associate children with a host only if that exact subassembly stayed intact.
// Use source coords for this test before projecting the tilted plate.
function associations(parts) {
  const shares = new Map(),
    carriers = new Map()
  function share(p, host, reason) {
    if (host) shares.set(p.id, { id: p.id, host: host.id, reason })
  }
  for (const p of parts) {
    if (!original(p)) continue
    const id = key(p),
      device = src(p).device
    const find = (k) => parts.find((q) => key(q) === k && linked(p, q))
    if (p.type === 'spindle' || p.type === 'record_clamp')
      share(p, find('deck.platter'), 'Coaxial platter hardware')
    if (id.startsWith('tonearm.') && p.type !== 'tonearm')
      share(p, find('tonearm.arm'), 'Tonearm assembly or accessory. Separate fasteners not modeled.')
    if (p.type === 'strobe_light') share(p, find('deck.power'), 'Power tower strobe')
    if (device === 'cdj-3000' && id === 'media.usb_indicator')
      share(p, find('media.usb_port'), 'Illuminated port surround')
    if (device === 'plx-crss12' && ['pitch.reset_led', 'deck.motor_off_led'].includes(id))
      share(p, find(id.replace(/_led$/, '')), 'Indicator inside key')
    const browse = id === browses[device]
    if (browse || (device === 'sl-1200mk7' && id === 'deck.speed_33')) {
      const names = browse ? ['back', 'fwd', 'load_left', 'load_right'] : ['speed_45']
      const children = names.map((name) => find(id.split('.')[0] + '.' + name))
      if (children.every(Boolean)) {
        carriers.set(
          p.id,
          [p, ...children].map((q) => q.id),
        )
        for (const q of children)
          share(
            q,
            p,
            browse
              ? 'Estimated carrier for browse encoder and four curved keys'
              : 'Two speed keys in common bezel',
          )
      }
    }
  }
  return { shares, carriers }
}
function panel(parts, width, depth, cut, project = (p) => p, wall = null) {
  const { shares, carriers } = associations(parts)
  const holes = [],
    skipped = [],
    shared = [],
    unresolved = []
  const projected = new Map(parts.map((p) => [p.id, project(p)]))
  function skip(id, reason) {
    skipped.push(id)
    unresolved.push({ id, reason })
  }
  for (const p of projected.values()) {
    if (shares.has(p.id)) continue
    const opening = cut(p)
    if (!opening) {
      skip(p.id, 'Surface hardware needs a separate mounting pattern')
      continue
    }
    const group = carriers.get(p.id)
    const candidates = group
      ? [
          carrier(
            group.map((k) => projected.get(k)),
            cut,
          ),
        ]
      : p.array
        ? emitters(p)
        : [profile(p, opening)]
    let error
    for (const [i, h] of candidates.entries()) {
      if (
        wall &&
        (Math.min(h.x, width - h.x) - h.w / 2 < wall.marginX - 1e-9 ||
          h.y - h.d / 2 < wall.marginTop - 1e-9 ||
          depth - h.y - h.d / 2 < wall.marginBottom - 1e-9)
      ) {
        error = 'Outside wall, rail or base clearance'
        break
      }
      if (!inside(h, width, depth)) {
        error = 'Outside plate clearance'
        break
      }
      const near = (b) => clearance(h, b) < 0.08 - 1e-9
      const conflict = holes.find(near) || candidates.slice(0, i).find(near)
      if (conflict) {
        error = 'Intersects ' + conflict.id + ' or its clearance'
        break
      }
    }
    if (error) skip(p.id, error)
    else holes.push(...candidates)
  }
  const hosts = new Set(holes.map((h) => h.id))
  for (const record of shares.values()) {
    if (hosts.has(record.host)) shared.push(record)
    else skip(record.id, 'Host ' + record.host + ' unresolved')
  }
  return { holes, skipped, shared, unresolved }
}
export function planOpenings(build, cut) {
  const top = build.parts.filter((p) => p.face === 'top')
  const auxiliary = [],
    base = new Set(top)
  for (const anchor of top) {
    const source = anchor.original ?? anchor
    const pod = pods[source.device]
    if (
      !pod ||
      source.type !== 'display' ||
      !pod[5].test(source.id) ||
      !base.has(anchor) ||
      anchor.moved
    )
      continue
    const [rear, front, angle, left, right, match] = pod
    const dx = anchor.x - source.x,
      dy = anchor.y - source.y
    const raised = top.filter((p) => {
      if (!base.has(p) || p.moved) return false
      const q = p.original ?? p
      if (q.device !== source.device || !match.test(q.id)) return false
      if (!anchor.extra) return !p.extra && build.id === source.device
      return (
        p.extra &&
        p.group &&
        p.group === anchor.group &&
        Math.abs(p.x - q.x - dx) <= 0.02 &&
        Math.abs(p.y - q.y - dy) <= 0.02
      )
    })
    if (!raised.length || (anchor.extra && !top.some((p) => p !== anchor && linked(anchor, p)))) continue
    for (const p of raised) base.delete(p)
    const cos = Math.cos((angle * Math.PI) / 180)
    // PRIME 4+ stores folded-flat glass coordinates. Its diagram specifies
    // a centered display in a 239.8 × 158.7 panel at the chosen tilt.
    const folded = ['prime-4-plus','denon-dj-prime-4'].includes(source.device)
    const depth = folded ? source.d : mm((front - rear) / cos)
    const project = (p) => ({
      ...p,
      x: p.x - dx - left,
      y:
        p.type === 'display'
          ? folded
            ? depth / 2
            : depth - (front - p.y + dy)
          : (p.y - dy - rear) / cos,
    })
    // One rectangular study includes the browse wing. Its separate step
    // in height is omitted. The RX3 adds a 2 mm envelope beyond its keys.
    const edge =
      source.device === 'xdj-rx3'
        ? Math.max(
            right,
            ...raised.filter((p) => key(p).startsWith('browse.')).map((p) => p.x - dx + p.w / 2 + 2),
          )
        : source.device === 'cdj-3000'
          ? 311.6
          : source.device === 'cdj-3000x' ? 332.3 : right
    const width = mm(edge - left)
    auxiliary.push({
      id: anchor.extra ? anchor.id : 'display',
      device: source.device,
      group: anchor.group || '',
      angle,
      width,
      depth,
      left: mm(left + dx),
      rear: mm(rear + dy),
      front: mm(front + dy),
      extension: mm(edge - right),
      basis: 'Estimated detached flat study of tilted display plate and controls',
      ...panel(raised, width, depth, cut, project),
    })
  }
  return { ...panel([...base], build.width, build.depth, cut), auxiliary }
}

export function verticalPanels(build) {
  const output = []
  for (const face of wallFaces) {
    const parts = build.parts.filter((p) => p.face === face)
    if (!parts.length) continue
    const frame = wallFrame(build, face)
    const projected = (p) => ({ ...p, ...wallPoint(frame, p) })
    output.push({ ...frame, ...panel(parts, frame.width, frame.depth, wallOpening, projected, frame) })
  }
  return output
}
