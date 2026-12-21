import {extent} from './project.js'

// The stock mixer has a second faceplate 12.47 mm above the main plate.
// Keep its mounts when a user only edits the lower channel strips.
// A layout that changes the raised region instead gets one new flat panel.
export function bridgePlan(d) {
  const upper = p => p.face === 'top' && p.y - extent(p).d / 2 < 135.3
  const raised = new Set([...d.byId.values()].filter(upper).map(p => p.id))
  let keep = true
  let clearEdges = false
  for (const p of d.parts) {
    if (p.face !== 'top') continue
    if (raised.has(p.id)) {
      if (p.moved || p.swapped || p.caption) keep = false
    } else if (upper(p)) keep = false
    if (p.x - extent(p).w / 2 < 12.71 || p.x + extent(p).w / 2 > d.width - 12.71) clearEdges = true
  }
  if (d.parts.filter(p => raised.has(p.id)).length !== raised.size) keep = false
  return {
    preserve: p => keep && raised.has(p.id),
    prepare(o, name, parent, layers) {
      if (parent !== 'Chassis') return
      const screw = name.startsWith('Cross recess screw')
      const bridge = /^(Raised bridge|Upper face|Bridge fold|High cheek|Cheek return)/.test(name)
      if (screw || bridge) {
        o.visible = keep && (bridge || o.position.y > 10)
        if (o.visible) layers.push([o, o.position.y, 45])
      } else if (clearEdges && name.startsWith('Timber cheek')) o.visible = false
    }
  }
}
