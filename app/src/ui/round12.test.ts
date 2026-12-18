/**
 * Round 12 (UI12): the words Review and the Feet tile use, and the toast's undo detection. Browser pictures for the
 * layout fixes (pill, sticky rail, phone model, group tabs) are under /tmp/ui12-agent/{before,after}/.
 */
import { beforeAll, describe, expect, it } from 'vitest';
import { loadCatalog } from '../core/catalog';
import { buildFromLibrary } from '../core/library';
import { useBuilder } from '../core/store';
import type { Build } from '../core/types';
import { bodyRows, engravingRows, feetWords, roundFeetWords } from './bodyWords';
import { bodyCopy } from './guide/flows';
import { isUndo } from './Toast';

beforeAll(() => { loadCatalog(); });

const starter = (): Build => {
  useBuilder.getState().newBuild('controller');
  return useBuilder.getState().build;
};

describe('Feet tile names what the model draws (R10-7)', () => {
  it('a unit on pucks reads "Pucks", one on its end caps "End caps"', async () => {
    const four = await buildFromLibrary('rane-four');
    const performer = await buildFromLibrary('rane-performer');
    expect(feetWords(four!.chassis)).toMatchObject({ drawn: 'puck', label: 'Pucks' });
    expect(feetWords(four!.chassis).hint).toMatch(/70 mm/);
    expect(feetWords(performer!.chassis)).toMatchObject({ drawn: 'caps', label: 'End caps' });
  });
  it('the plain styles keep their names; no feet reads None; pucks give way to wedge and tall (R6-4)', async () => {
    const ch = starter().chassis;
    expect(feetWords({ ...ch, feet: 'round', feetHeight: 4 })).toMatchObject({ drawn: 'round', label: 'Round' });
    expect(feetWords({ ...ch, feetHeight: 0 }).label).toBe('None');
    const four = (await buildFromLibrary('rane-four'))!.chassis;
    expect(feetWords({ ...four, feet: 'wedge' }).label).toBe('Wedge');
    expect(feetWords({ ...four, feet: 'tall' }).label).toBe('Tall');
    // the round tile on a wedge-footed Four still says what picking it brings back: the pucks
    expect(roundFeetWords({ ...four, feet: 'wedge' }).label).toBe('Pucks');
    // a big body on tall round feet stands on wide blocks (three/shared footWidthOf)
    expect(feetWords({ ...ch, width: 800, feet: 'round', feetHeight: 20 }).label).toBe('Blocks');
  });
});

describe('Review lists the body choices and the engravings by name (R10-7)', () => {
  it('one row per Body chapter group, in the chapter order, with the chosen words', () => {
    const b = starter();
    const tilted: Build = { ...b, chassis: { ...b.chassis, tilt: 6, rearLegs: 'legs', endCaps: 'rails' } };
    const rows = bodyRows(tilted);
    expect(rows.map((r) => r.group)).toEqual(bodyCopy('controller').order);
    const byGroup = Object.fromEntries(rows.map((r) => [r.group, r.value]));
    expect(byGroup.tilt).toBe('6° · on rear legs');
    expect(byGroup.ends).toBe('Rails');
    expect(byGroup.size).toBe(`${Math.round(b.chassis.width)} × ${Math.round(b.chassis.depth)} mm`);
    for (const r of rows) expect(r.value.length).toBeGreaterThan(0);
  });
  it('each engraving: its words (or "Your logo"), its surface and its style', () => {
    const b = starter();
    const withText: Build = {
      ...b,
      engravings: [
        { id: 'e1', text: 'NIGHT SHIFT', surface: 'front', x: 100, y: 20, size: 8, rot: 0, font: 'sans', style: 'engraved', color: '#fff', letterSpacing: 0.1 },
        { id: 'e2', text: 'Logo', art: 'art-abc', surface: 'top', x: 100, y: 40, size: 20, rot: 0, font: 'sans', style: 'printed', color: '#fff', letterSpacing: 0 },
      ],
    };
    const rows = engravingRows(withText);
    expect(rows[0]).toMatchObject({ title: '“NIGHT SHIFT”', logo: false });
    expect(rows[0].meta).toMatch(/^Front.* · Etched · 8 mm$/);
    expect(rows[1]).toMatchObject({ title: 'Your logo', logo: true });
    expect(rows[1].meta).toMatch(/Painted · 20 mm$/);
  });
});

describe('a toast with Undo closes when its change is undone any way (R10-7)', () => {
  it('isUndo is true for an undo only', () => {
    const s = useBuilder.getState();
    s.newBuild('controller');
    const a = useBuilder.getState();
    s.setChassis({ corner: 20 });
    const b = useBuilder.getState();
    expect(isUndo(b, a)).toBe(false); // a change
    s.undo();
    const c = useBuilder.getState();
    expect(isUndo(c, b)).toBe(true);
    s.redo();
    expect(isUndo(useBuilder.getState(), c)).toBe(false);
  });
});
