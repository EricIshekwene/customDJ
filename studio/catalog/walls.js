// Outside-view orientation of the modular shell's front/rear walls and side
// rails. All local coordinates are measured from each profile's upper left.
export const wallFaces = ['front', 'rear', 'left', 'right']
const mm = (v) => Math.round(v * 1e5) / 1e5
export function wallFrame(device, face) {
  if (!wallFaces.includes(face)) throw Error('Unknown wall')
  const side = face === 'left' || face === 'right'
  const span = side ? device.depth : device.width
  const left = side ? 0 : 4.7,
    top = 1.8
  return {
    id: face,
    face,
    side,
    span,
    left,
    top,
    mirror: face === 'rear' || face === 'right',
    width: mm(span - left * 2),
    depth: mm(device.height - 10 - top),
    thickness: side ? 4.5 : 2,
    // Preserve the face's full-depth material around its vertical fillets.
    // The inner floor rises 2.2 mm above the base of each wall.
    marginX: side ? 2.5 : 0.85,
    marginTop: 0.4,
    marginBottom: 2.6,
  }
}
export function wallPoint(frame, p) {
  const u = frame.side ? p.y : p.x
  return { x: mm((frame.mirror ? frame.span - u : u) - frame.left), y: mm(-p.z - frame.top) }
}
export function wallPosition(device, face, u, z) {
  const x = face === 'left' ? 0 : face === 'right' ? device.width : u
  const y = face === 'rear' ? 0 : face === 'front' ? device.depth : u
  return { x, y, z }
}
export function wallOpening(p) {
  if (p.type === 'hinge_block' || p.type === 'cord_hook') return null
  if (p.cutout)
    return {
      ...p.cutout,
      est: p.type === 'socket',
      basis: p.type === 'socket' ? 'Visible plug bore' : 'Source opening',
    }
  if (p.mouth) return { ...p.mouth, est: true, basis: 'Visible inlet opening' }
  if (p.type === 'knob')
    return { w: 7.1, d: 7.1, shape: 'round', est: true, basis: 'Rotary shaft allowance' }
  const shape = p.shape === 'round' && p.w === p.d ? 'round' : 'rect'
  return { w: p.w, d: p.d, shape, est: true, basis: 'Visible component envelope' }
}
