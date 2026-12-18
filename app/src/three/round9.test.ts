import { describe, expect, it } from 'vitest';
import { DRIFT_S, bloomFor, driftSpeed, farShare, footWidthOf, meterDots, noseAt, noseOf } from './shared';

describe('round 9 three helpers', () => {
  it('bloom in the dark gets weaker, tighter and picks only the brightest emitters in a close-up (FIX-THREE 2)', () => {
    const whole = bloomFor(farShare(1100, 783, 376));
    const close = bloomFor(farShare(260, 783, 376));
    expect(whole.strength).toBeCloseTo(0.62, 5); // round 10: a little less, with a higher threshold and a soft knee
    expect(close.strength).toBeLessThan(whole.strength * 0.35);
    expect(close.threshold).toBeGreaterThan(whole.threshold + 0.25);
    expect(close.radius).toBeLessThan(whole.radius);
    expect(farShare(Number.NaN, 783, 376)).toBe(1);
  });
  it('the orbit drift slows to a stop and ends about 8 s after it began (R5-9)', () => {
    expect(DRIFT_S).toBeGreaterThanOrEqual(7);
    expect(DRIFT_S).toBeLessThanOrEqual(9);
    expect(driftSpeed(0)).toBe(1);
    expect(driftSpeed(DRIFT_S - 1)).toBeGreaterThan(0);
    expect(driftSpeed(DRIFT_S - 1)).toBeLessThan(1);
    expect(driftSpeed(DRIFT_S)).toBe(0);
    expect(driftSpeed(DRIFT_S + 5)).toBe(0);
  });
  it('a section that reaches the front edge can stand proud as a nose, read defensively (FIX-THREE 1)', () => {
    const ch = { width: 783, depth: 376, sections: [
      { id: 'deck-l', x: 0, y: 0, w: 278, h: 376 },
      { id: 'mixer', x: 278, y: 0, w: 227, h: 376, frontExtend: 7 },
      { id: 'top', x: 505, y: 0, w: 278, h: 200, frontExtend: 9 },
      { id: 'bad', x: 0, y: 0, w: 10, h: 376, frontExtend: 'x' },
    ] };
    expect(noseOf(ch.sections[1], ch.depth)).toBe(7);
    expect(noseOf(ch.sections[2], ch.depth)).toBe(0); // does not reach the front edge
    expect(noseOf(ch.sections[3], ch.depth)).toBe(0);
    expect(noseOf({ y: 0, h: 376, frontExtend: 99 }, 376)).toBe(20);
    expect(noseAt(ch, 390)).toBe(7);
    expect(noseAt(ch, 100)).toBe(0);
    expect(noseAt({ width: 300, depth: 200 }, 100)).toBe(0);
  });
  it('big controllers stand on wide block feet up to 70 mm (FIX-THREE 1)', () => {
    expect(footWidthOf({ width: 783.3, feetHeight: 22 }, 22)).toBe(68);
    expect(footWidthOf({ width: 2000, feetHeight: 22 }, 22)).toBe(70);
    expect(footWidthOf({ width: 482, feetHeight: 3 }, 3)).toBe(0);
    expect(footWidthOf({ width: 783, feetHeight: 4 }, 4)).toBe(0);
    expect(footWidthOf({ width: 400, feetWidth: 90 }, 4)).toBe(70);
  });
  it('a level meter is a ladder of separate round LEDs with gaps (FIX-THREE 1)', () => {
    const m = meterDots({ segments: 10, w: 4, h: 40, orientation: 'vertical', stereo: false });
    expect(m.n).toBe(10);
    expect(m.dot).toBeLessThan(m.pitch); // a visible gap between LEDs
    expect(m.dot).toBeLessThanOrEqual(4 * 0.78);
    const st = meterDots({ segments: 12, w: 8, h: 50, orientation: 'vertical', stereo: true });
    expect(st.cols).toBe(2);
    expect(st.dot).toBeLessThan((8 - 1.2) / 2);
  });
});
