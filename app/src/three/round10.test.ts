import { beforeAll, describe, expect, it } from 'vitest';
import { rowsSqueeze, socketsStripWidth, socketWidth, wallSocketRows } from './textures';
import { socketRows } from '../core/system';
import { buildFromTemplate } from '../core/templates';
import { loadCatalog } from '../core/catalog';

// visibleArea (three/view.ts) is pure when it is given its rectangles
const rect = (left: number, top: number, width: number, height: number): DOMRect => ({ left, top, width, height, right: left + width, bottom: top + height, x: left, y: top, toJSON: () => ({}) }) as DOMRect;
const el = (r: DOMRect, stage?: DOMRect) => ({ getBoundingClientRect: () => r, closest: (sel: string) => (sel === '.stage' && stage ? ({ getBoundingClientRect: () => stage } as unknown as Element) : null) });
const ov = (r: DOMRect, hidden = false) => ({ getBoundingClientRect: () => r, hidden });

describe('round 10 three', () => {
  beforeAll(() => { loadCatalog(); });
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
  // round 12: white light is no longer driven differently in the dark (no bloom, no dark drive; see round12.test.ts)
  it('rear sockets are drawn in the rows the wall check gives (THREE10 3, R7-15: core socketRows)', () => {
    // a mixer-style back wall: core packs it in two rows on a tall body, one row on a wide one
    const b = buildFromTemplate('mixer');
    const tall = { ...b, chassis: { ...b.chassis, width: 280, height: 70 } };
    const core = socketRows(tall, 'rear');
    const rows = wallSocketRows(tall, 'rear');
    // exactly core's split: every slot drawn once, in core's row, left to right
    expect(rows.flat().length).toBe(core.slots.length);
    expect(core.rows).toBe(2);
    expect(rows.length).toBe(2);
    for (const ri of [0, 1]) expect(rows[ri]).toEqual(core.slots.filter((s) => s.row === ri).sort((p, q) => p.x - q.x).map((s) => s.connector));
    // a wide body: one row, as core says
    const wide = { ...b, chassis: { ...b.chassis, width: 900, height: 70 } };
    expect(socketRows(wide, 'rear').rows).toBe(1);
    expect(wallSocketRows(wide, 'rear').length).toBe(1);
    // the strip is sized from the widest row it draws, so nothing is squeezed while the body has room
    const w = socketsStripWidth(rows, 2000);
    expect(rowsSqueeze(rows, w)).toBe(1);
    const widest = Math.max(...rows.map((r) => r.reduce((a, s) => a + socketWidth(s), 0)));
    expect(w).toBeCloseTo(Math.max(80, widest * 1.25), 5);
    // capped by the body: squeezed, never past the strip
    expect(rowsSqueeze(rows, widest / 2)).toBeCloseTo(0.5, 5);
  });
});
