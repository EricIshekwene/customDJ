import { describe, expect, it } from 'vitest';
import * as THREE from 'three';
import { bloomFor, farShare, whiteness } from './shared';
import { socketRows, socketsNaturalWidth, socketWidth } from './textures';
import type { PanelConnector } from '../core/system';

// visibleArea (three/view.ts) is pure when it is given its rectangles
const rect = (left: number, top: number, width: number, height: number): DOMRect => ({ left, top, width, height, right: left + width, bottom: top + height, x: left, y: top, toJSON: () => ({}) }) as DOMRect;
const el = (r: DOMRect, stage?: DOMRect) => ({ getBoundingClientRect: () => r, closest: (sel: string) => (sel === '.stage' && stage ? ({ getBoundingClientRect: () => stage } as unknown as Element) : null) });
const ov = (r: DOMRect, hidden = false) => ({ getBoundingClientRect: () => r, hidden });

describe('round 10 three', () => {
  it('frames inside the visible stage: title, toolbar and floating pills left out, panel beside the canvas ignored (THREE10 1)', async () => {
    const { visibleArea } = await import('./view');
    // 1440 x 900: canvas 806 wide, title 24..74, toolbar from 834, panel cards beside the canvas
    const a = visibleArea(el(rect(0, 0, 806, 900)), [ov(rect(24, 24, 252, 50)), ov(rect(12, 834, 782, 46)), ov(rect(806, 16, 618, 90)), ov(rect(806, 118, 618, 702))]);
    expect(a.y).toBe(82);
    expect(a.y + a.h).toBe(826);
    expect(a.x).toBe(0);
    expect(a.w).toBe(786); // the faded right edge is kept clear
    // 800 x 600: the Design/Play pill and the selection pill float above the toolbar
    const b = visibleArea(el(rect(0, 0, 448, 600)), [ov(rect(24, 24, 400, 50)), ov(rect(34, 536, 381, 44)), ov(rect(34, 482, 139, 46)), ov(rect(295, 490, 120, 44))]);
    expect(b.y + b.h).toBe(474);
    // a panel card floating over the right of a full-window canvas
    const c = visibleArea(el(rect(0, 0, 1440, 900)), [ov(rect(24, 24, 252, 50)), ov(rect(806, 16, 618, 868))]);
    expect(c.x + c.w).toBe(798);
    // phone: the strip clips the canvas; a title faded out does not count
    const d = visibleArea(el(rect(0, -36, 390, 193), rect(0, 0, 390, 120)), [ov(rect(8, 8, 183, 58), true), ov(rect(8, 120, 374, 46))]);
    expect(d.y).toBe(36);
    expect(d.h).toBe(120);
    // a sheet over most of the stage is not a band along an edge: the canvas stays (less its faded right edge)
    const e = visibleArea(el(rect(0, 0, 400, 300)), [ov(rect(0, 0, 400, 250))]);
    expect([e.x, e.y, e.w, e.h]).toEqual([0, 0, 380, 300]);
    // no canvas yet: a unit area, never NaN
    expect(visibleArea(null).w).toBe(1);
  });
  it('white light is driven less in the dark and the bloom has a soft knee above a higher threshold (THREE10 2)', () => {
    expect(whiteness(new THREE.Color('#ffffff'))).toBe(1);
    expect(whiteness(new THREE.Color('#f0f4ff'))).toBeGreaterThan(0.8);
    expect(whiteness(new THREE.Color('#ff2d95'))).toBe(0);
    expect(whiteness(new THREE.Color('#22ff66'))).toBe(0);
    expect(whiteness(new THREE.Color('#202020'))).toBe(0);
    const whole = bloomFor(farShare(1100, 783, 376));
    expect(whole.threshold).toBeGreaterThan(1);
    expect(whole.knee).toBeGreaterThan(0.3);
  });
  it('rear sockets are drawn in the rows the wall check gives (THREE10 3)', () => {
    const list: PanelConnector[] = [
      { connector: 'iec', face: 'rear', label: 'AC IN' }, { connector: 'usb-b', face: 'rear', label: 'USB' }, { connector: 'xlr-pair', face: 'rear', label: 'MASTER' },
      { connector: 'rca-pair', face: 'rear', label: 'BOOTH' }, { connector: 'rca-pair', face: 'rear', label: 'LINE 1' }, { connector: 'rca-pair', face: 'rear', label: 'LINE 2' },
    ] as PanelConnector[];
    const total = list.reduce((a, s) => a + socketWidth(s), 0);
    const two = socketRows(list, total, 60, 2);
    expect(two.rows.length).toBe(2);
    expect(two.rows.flat().length).toBe(list.length);
    expect(socketRows(list, total / 2, 100, 1).rows.length).toBe(1);
    expect(socketsNaturalWidth(list, 2000, 2)).toBeLessThan(socketsNaturalWidth(list, 2000, 1));
    // without a verdict the old guess stands
    expect(socketRows(list, total + 10, 60).rows.length).toBe(1);
  });
});
