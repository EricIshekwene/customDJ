// Whitelisted, deterministic data compiler. Keep private references out of the browser package.
import {capArtwork,faceText} from '../lab/print-spec.js'
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs'
import { dirname, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

import { alignPerformer } from './performer.mjs'
const here = dirname(fileURLToPath(import.meta.url))
const read = (file) => JSON.parse(readFileSync(file, 'utf8'))
const keyProfiles = read(join(here, "../factory/control-profiles.json"))
const mm = (value) => Math.round(value * 10000) / 10000
const val = (entry) => entry?.v ?? (Number.isFinite(entry) ? entry : undefined)
const good = (n) => Number.isFinite(n) && n > 0
const faces = ['top', 'front', 'rear', 'left', 'right']
function category(category) {
  if (/turntable/i.test(category)) return 'turntable'
  if (/standalone|all-in-one/i.test(category)) return 'standalone'
  if (/mixer/i.test(category)) return 'mixer'
  if (/player/i.test(category)) return 'player'
  if (/controller/i.test(category)) return 'controller'
  throw Error('Unrecognized category ' + category)
}
const words = (s) =>
  s
    .split('.')
    .pop()
    .replaceAll('_', ' ')
    .replace(/^./, (c) => c.toUpperCase())
const color = (s) => (typeof s === 'string' && /^#[a-f\d]{6}$/i.test(s) ? s : undefined)
function dimensions(q, face, estimated) {
  const fader = /fader$/.test(q.type)
  const shape = fader
    ? q.cap
    : (q.cover ?? (q.w || q.dia ? q : (q.surround ?? q.bezel ?? q.opening ?? q)))
  let w = shape.w ?? shape.dia,
    d = (face === 'top' ? shape.d : (shape.hgt ?? shape.d)) ?? shape.dia
  if (q.type === 'led_meter' && !w) {
    const { count, pitch, w: sw, d: sd, dia, columns } = q.leds
    const strip = Math.max(0, count - 1) * Math.abs(pitch || 0)
    const columnWidth = Array.isArray(columns) ? Math.max(...columns) - Math.min(...columns) : 0
    w = (sw ?? dia) + (q.orientation === 'horizontal' ? strip : 0) + columnWidth
    d = (sd ?? dia) + (q.orientation === 'horizontal' ? 0 : strip)
  }
  // PLX-CRSS12 records the joint centers only. Use the homologous PLX-1000
  // footprints for layout previews. Never use those stand-ins for a fit verdict.
  if ((!good(w) || !good(d)) && ['cue_lever', 'arm_rest', 'arm_clamp'].includes(q.type)) {
    ;[w, d] = { cue_lever: [12, 19], arm_rest: [9, 9], arm_clamp: [16, 4] }[q.type]
    estimated.add('w')
    estimated.add('d')
  }
  let h = val(fader ? q.cap.h : face === 'top' ? (q.cover?.h ?? q.h ?? q.protrude) : q.protrude)
  if (!Number.isFinite(h)) {
    h = 0
    estimated.add('h')
  }
  return { w: mm(w), d: mm(d), h: mm(h) }
}
function faderPose(q, estimated, device) {
  const s = q.slot,
    axis = 'x0' in s ? 'x' : 'y'
  const a = s[axis + '0'],
    b = s[axis + '1']
  const center = (a + b) / 2
  const corrected = device === 'ns4fx' && q.type === 'pitch_fader'
  // The guide shows a shorter slot than the stroke. The 1200px maker view
  // spans 902px across the 597 mm body and both slots cover rows 271..432.
  const length = corrected ? Math.round(((162 * 597) / 902) * 100) / 100 : Math.abs(a - b)
  const published = [q.travel_mm, q.travel_conf, q.travel].find((x) => good(val(x)))
  const travel = val(published) ?? length
  const travelSource =
    published?.c ?? q.travel_conf?.c ?? q.travel?.c ?? (published ? 'untagged' : 'slot-bound')
  if (!published || !['drw', 'photo', 'pub'].includes(travelSource)) estimated.add('travel')
  const cap = Math.max(-travel / 2, Math.min(travel / 2, q[axis] - center))
  return {
    ...(corrected
      ? { slotSource: 'photo', slotTolerance: 1.3, guideSlotLength: mm(Math.abs(a - b)) }
      : {}),
    homeDelta: mm(q[axis] - center - cap),
    axis,
    travel: mm(travel),
    travelSource,
    x: mm(axis === 'x' ? center : s.x),
    y: mm(axis === 'y' ? center : s.y),
    sourceX: q.x,
    sourceY: q.y,
    slotLength: mm(length),
    slotWidth: s.w,
    home: mm(Math.max(0, Math.min(1, 0.5 + (q.stockOffset ?? (q[axis] - center)) / travel))),
  }
}
// Shared with the factory model. Only controlled dimensional fields enter
// the browser catalog. Survey hashes and evidence stay in the source file.
const flxSurvey = read(resolve(here, '../factory/flx-measures.json')).overrides
const opusSurvey = read(resolve(here, '../factory/opus-measures.json'))
const tableSurvey = read(resolve(here, '../inspection/turntable-measures.json')).instruments
function controls(device, face, q, template) {
  const { id, type } = q
  // Match the assembled switch housing, including its orientation (factory/datum.py).
  if (device.id === 'reloop-elite' && face === 'front' && q.orientation === 'horizontal' && q.frame)
    q = { ...q, w: q.frame.w, hgt: q.frame.hgt }
  if (device.id === 'roland-dj-808' && id === 'vt.mic_switch' && q.rotation_deg === -90)
    q = { ...q, w: q.d, d: q.w, rotation_deg: 0 }
  if (['prime-4-plus','denon-dj-prime-4'].includes(device.id) && id.endsWith('.xf_assign'))
    q = { ...q, ...q.frame, rotation_deg: 0 }
  if (device.id === 'ddj-flx10' && face === 'rear' && flxSurvey[id])
    q = { ...q, ...flxSurvey[id] }
  const { pos, size, h, tol_mm: tol } = q.conf
  const estimated = new Set()
  if (pos === 'est') estimated.add('position')
  if (q.bay_source === 'est') estimated.add('y')
  if (size === 'est') {
    estimated.add('w')
    estimated.add('d')
  }
  if (!h || h === 'est') estimated.add('h')
  const geometry = dimensions(q, face, estimated)
  const mixed = q.surface !== face
  const shape = q.shape ?? (q.dia ? 'round' : 'rect')
  const p = {
    device: device.id,
    id,
    type,
    style: q.style || template.style || type,
    name: q.name ?? q.label ?? words(q.id),
    face,
    section: q.section ?? (id.includes('.') ? id.split('.')[0] : face),
    shape,
    template: template.id,
    x: face === 'left' ? 0 : face === 'right' ? device.width : q.x,
    y: q.face_y ?? (face === 'front' ? device.depth : face === 'rear' ? 0 : q.y),
    z: face === 'top' ? 0 : mm(q.z - device.height),
    ...geometry,
    ...(/fader$/.test(type) ? faderPose(q, estimated, device.id) : {}),
    ...(mixed ? { surface: q.surface } : {}),
    ...(q.type === 'display' &&
    good(q.screen?.w) &&
    good(q.screen?.d) &&
    [
      'numark-ndx500',
      'djs-1000',
      'xdj-1000mk2',
      'cdj-2000nxs2',
      'cdj-3000',
      'cdj-3000x',
      'xdj-700',
      'opus-quad',
      'prime-2',
      'denon-dj-prime-4',
      'prime-4-plus',
      'sc-live-2',
      'sc-live-4',
      'sc5000-prime',
      'sc6000m-prime',
      'sc6000-prime',
      'xdj-az',
      'xdj-rx3',
      'xdj-xz',
      'rane-seventy-two-mkii',
    ].includes(device.id)
      ? { window: { dx: mm(q.screen.x - q.x), dy: mm(q.screen.y - q.y), w: q.screen.w, d: q.screen.d } }
      : {}),
    ...(q.type === 'led_meter' &&
    Array.isArray(q.leds?.columns) &&
    good(q.leds.pitch) &&
    ['rane-one', 'rane-seventy', 'reloop-elite'].includes(device.id)
      ? {
          array: {
            x: q.leds.columns.map((x) => mm(x - q.x)),
            dy: mm(q.leds.y0 - q.y),
            n: q.leds.count,
            pitch: q.leds.pitch,
            w: q.leds.w ?? q.leds.dia,
            d: q.leds.d ?? q.leds.dia,
            shape: q.leds.dia ? 'round' : 'rect',
          },
        }
      : {}),
    ...(q.type === 'led_meter' ? { segments: q.leds.count * (q.leds.columns?.length || 1) } : {}),
    ...(/fader$/.test(type) &&
    (q.magnetic === true || /magnetic|magvel|mag four|innofader/i.test([q.name, q.mechanism].join(' ')))
      ? { contactless: true }
      : {}),
    // The translucent ring extends beyond the encoder shaft and cap.
    ...(q.type==='encoder'&&(good(q.energy_ring?.outer_dia)||good(q.ring_dia))
      ? { skirt: Math.max(q.energy_ring?.outer_dia||0,q.ring_dia||0,q.skirt_dia||0) }
      : good(q.skirt_dia) ? { skirt: q.skirt_dia } : {}),
    ...(q.type==='performance_pad' && (q.pad_number || q.corner_number)
      ? { padNumber: Number(q.pad_number || q.corner_number) } : {}),
    ...(q.cap_mark==='two white triangles pointing at each other' ? {guideSymbol:true} : {}),
    ...(good(q.hole_dia)
      ? { cutout: { w: q.hole_dia, d: q.hole_dia, shape: 'round' } }
      : good(q.hole?.w) && good(q.hole?.d)
        ? { cutout: { w: q.hole.w, d: q.hole.d, shape: 'rect' } }
        : {}),
    ...(face !== 'top' && good(q.opening?.w) && good(q.opening?.hgt)
      ? { mouth: { w: q.opening.w, d: q.opening.hgt, shape: 'rect' } }
      : face !== 'top' && good(q.slot?.w) && good(q.slot?.h)
        ? { mouth: { w: q.slot.w, d: q.slot.h, shape: 'rect' } }
        : {}),
    ...(face !== 'top' && (q.flange_w || q.flange_dia || q.flange?.w)
      ? {
          flange: {
            w: q.flange_w ?? q.flange_dia ?? q.flange.w,
            d: q.flange_dia ?? q.flange?.hgt ?? geometry.d,
          },
        }
      : {}),
    light: color(q.light),
    color: color(q.photo_color) ?? color(q.cap_color) ?? color(q.cap?.color),
    label: typeof q.label === 'string' ? q.label : undefined,
    capArtwork: capArtwork(q,device.id),
    capText: faceText(q,device.id),
    confidence: {
      pos,
      size,
      h: h ?? 'unknown',
      tolerance: { pos: val(tol?.pos), size: val(tol?.size), h: val(tol?.h) },
    },
    estimated: [...estimated],
  }
  if (
    device.id === 'xdj-az' &&
    face === 'top' &&
    (type === 'performance_pad' || /^deck_(left|right)\.(cue|play)$/.test(id))
  ) {
    p.originalHeight = p.h
    p.h = type === 'performance_pad' ? 2 : 1.5
    if (type === 'button') p.rimHeight = 2
    p.elevationPage = 1
    p.confidence.h = 'drw'
    delete p.confidence.tolerance.h
    p.estimated = p.estimated.filter((key) => key !== 'h')
  }
  if (device.id === 'opus-quad' && face === 'front' && opusSurvey.tips[id]) {
    p.originalHeight = p.h
    p.h = opusSurvey.standOff
    p.elevationPage = opusSurvey.page
    p.confidence.h = 'drw'
    delete p.confidence.tolerance.h
    p.estimated = p.estimated.filter((key) => key !== 'h')
  }
  const key = /^deck_(?:left|right)\.(.+)$/.exec(id)?.[1]
  const profile = keyProfiles[device.id]?.find(r => r.controls.includes(key))
  if (profile?.width && face === 'top') {
    p.originalWidth = p.w
    p.originalDepth = p.d
    p.w = profile.width
    p.d = profile.depth
    p.confidence.size = profile.source
    p.confidence.tolerance.size = profile.tolerance
  } else if (profile && face === 'top') {
    p.originalHeight = p.h
    p.h = profile.height
    if (profile.rim != null) p.rimHeight = profile.rim
    p.confidence.h = profile.source
    p.confidence.tolerance.h = profile.tolerance
    if (profile.source !== 'est') p.estimated = p.estimated.filter(k => k !== 'h')
  }
  const survey = tableSurvey[device.id]
  const override = face === 'top' ? survey?.overrides?.[id] : null
  if (override?.led && type === 'button') {
    p.x = override.x
    p.w = override.w
    p.d = override.d
    p.led = { ...override.led }
    p.confidence.pos = p.confidence.size = 'photo'
    p.confidence.tolerance.pos = p.confidence.tolerance.size = survey.speedCaps.mmUncertainty
    p.estimated = p.estimated.filter((key) => !['w', 'd', 'position'].includes(key))
  }
  if (type === 'tonearm_dial' && override) {
    const { h: aboveDeck, base_z: plinth } = override
    const page = survey.rearDrawing.page
    p.originalHeight = p.h
    p.h = aboveDeck
    p.plinth = plinth
    p.elevationPage = page
    if (Number.isFinite(override.x)) {
      p.originalX = p.x
      p.x = override.x
      p.confidence.x = 'drw'
      p.confidence.y = p.confidence.pos
    }
    p.confidence.h = 'drw'
    delete p.confidence.tolerance.h
    p.estimated = p.estimated.filter((key) => key !== 'h')
  }
  if (
    ![p.x, p.y, p.z, p.h].every(Number.isFinite) ||
    !good(p.w) ||
    !good(p.d) ||
    typeof p.name !== 'string' ||
    typeof p.style !== 'string' ||
    typeof p.section !== 'string' ||
    (p.axis && (!good(p.travel) || !Number.isFinite(p.home)))
  ) {
    throw Error('Invalid part ' + JSON.stringify(p))
  }
  return p
}
function dimensionsRecord(source) {
  const published = {},
    alternatives = {},
    confidence = {}
  for (const [key, entry] of Object.entries({
    width: source.width_mm,
    depth: source.depth_mm,
    height: source.height_mm,
    weightKg: source.weight_kg,
  })) {
    const options = [entry].flat().filter((s) => good(val(s)))
    const selected = options.find((s) => s.c === 'pub') ?? options[0]
    if (!selected) continue
    published[key] = val(selected)
    confidence[key] = selected.c ?? 'untagged'
    const others = [...new Set(options.map(val))].filter((n) => n !== published[key])
    if (others.length) alternatives[key] = others
  }
  return { ...published, confidence, ...(Object.keys(alternatives).length ? { alternatives } : {}) }
}
function compile(dir, id) {
  const data = read(join(dir, id, 'dossier.json'))
  if (id === 'rane-performer') alignPerformer(data)
  const { templates } = read(join(dir, id, 'components.json'))
  const { measured, published } = data.body
  const [width, depth] = data.top_panel.size_mm
  const height = val(measured.top_face_above_desk_mm)
  if (![width, depth, height].every(good)) throw Error('Invalid body for ' + id)
  const bay = measured.rear_bay_mm?.depth ?? measured.rear_plate_mm?.recess
  if (bay && ['cdj-3000', 'cdj-3000x', 'cdj-2000nxs2', 'xdj-az', 'xdj-rx3', 'xdj-xz'].includes(id))
    for (const q of data.rear_panel.controls) {
      if (q.in_bay) {
        q.face_y = val(bay)
        q.bay_source = bay.c
      }
    }
  if (id === 'prime-2') {
    const panel = data.rear_panel.io_panel
    for (const q of data.rear_panel.controls)
      if (q.z < panel.z[1]) {
        q.face_y = val(panel.recess_mm)
        q.bay_source = panel.recess_mm.c
      }
  }
  if (['plx-1000', 'plx-crss12', 'sc5000-prime', 'sc6000m-prime', 'sc6000-prime', 'technics-sl-1200gr2'].includes(id)) {
    const rear = data.rear_panel
    for (const q of rear.controls) {
      if (q.type === 'hinge_block') continue
      if (['sc6000-prime', 'sc6000m-prime', 'sc5000-prime'].includes(id)) q.face_y = q.face_setback_mm
      else if (id === 'technics-sl-1200gr2') q.face_y = q.depth_mm ?? 3
      else q.face_y = val((rear.recess ?? rear.well).depth_mm)
      q.bay_source = 'est'
    }
    if (['sc6000-prime', 'sc6000m-prime', 'sc5000-prime'].includes(id))
      for (const q of data.front_panel.controls) {
        q.face_y = mm(depth - q.face_setback_mm)
        q.bay_source = 'est'
      }
  }
  const { identity } = data
  const device = {
    id,
    brand: identity.brand,
    name: identity.model,
    kind: category(identity.category),
    width,
    depth,
    height,
    published: dimensionsRecord(published),
    source: id === 'rane-performer' ? 'performer-v3' : 'dossier',
    confidence: {
      width: measured.top_face_width_mm?.c,
      depth: measured.top_face_depth_mm?.c,
      height: measured.top_face_above_desk_mm?.c,
    },
    templateCount: templates.length,
  }
  const map = new Map()
  for (const template of templates)
    for (const part of template.instances) {
      if (map.has(part)) throw Error('Duplicate template assignment ' + id + ' ' + part)
      map.set(part, template)
    }
  device.parts = faces.flatMap((face) =>
    (data[face + '_panel']?.controls ?? []).map((q) => {
      const template = map.get(q.id)
      if (!template || template.type !== q.type)
        throw Error('Missing or incompatible template ' + id + ' ' + q.id)
      map.delete(q.id)
      return controls(device, face, q, template)
    }),
  )
  if (map.size) throw Error('Missing controls in ' + id)
  return device
}
export function build(dir = resolve(here, '../../device-dossiers'), include = () => true) {
  const devices = readdirSync(dir)
    .filter((id) => include(id) && existsSync(join(dir, id, 'components.json')))
    .sort()
    .map((id) => compile(dir, id))
  const templates = devices.reduce((n, d) => n + d.templateCount, 0)
  const parts = devices.flatMap((d) => d.parts)
  if (new Set(parts.map((p) => p.template)).size !== templates) throw Error('Nonunique template ID')
  return {
    schema: 1,
    units: 'mm',
    counts: { devices: devices.length, templates, parts: parts.length },
    devices,
  }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const path = resolve(process.argv[2] ?? 'dist/catalog.json')
  const catalog = build()
  mkdirSync(dirname(path), { recursive: true })
  writeFileSync(path, JSON.stringify(catalog) + '\n')
  console.log('Component catalog', catalog.counts, path)
}
