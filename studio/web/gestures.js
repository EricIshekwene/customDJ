// Return a camera intent for trackpad, wheel or keyboard-modified scroll input.
// Pinch always takes precedence, even while the deck is in Play.
export function gesture(e, preference, speed = 1) {
  const unit = e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? 100 : 1
  const dx = e.deltaX * unit,
    dy = e.deltaY * unit
  const scale = (k) => Math.exp(Math.max(-0.35, Math.min(0.35, -k * dy * speed)))
  if (e.ctrlKey || e.metaKey) return ['zoom', scale(0.012), e.clientX, e.clientY]
  if (e.shiftKey || e.button === 2 || (preference === 'pan' && !e.altKey))
    return ['pan', -dx * speed, -dy * speed]
  if (!e.altKey && (preference === 'zoom' || e.deltaMode !== 0))
    return ['zoom', scale(0.0028), e.clientX, e.clientY]
  return ['rotate', dx * 0.0046 * speed, -dy * 0.0046 * speed]
}
