/** Round 11 (D9): your own picture. The decoding runs in the browser (checked there); here the rules around it. */
import { describe, expect, it } from 'vitest';
import {
  ART_MAX_BYTES, artIdFor, artIdsOf, artKindOf, artPlacement, artRect, artworkStatus, checkArtFile, fitWithin, getArtwork, pickArtwork,
} from './artwork';
import { ART_ID, sanitizeBuild } from './sanitize';
import { buildFromTemplate } from './templates';
import type { Build } from './types';
import { artCodeNote, buildCodeText, copiedToast, missingArtNotes, parseBuildCode } from '../ui/buildCode';

const bytes = (s: string): Uint8Array => new TextEncoder().encode(s);

function withArt(): Build {
  const b = buildFromTemplate('controller');
  const id = artIdFor(bytes('a logo drawn for this test'));
  return {
    ...b,
    chassis: { ...b.chassis, skin: { ...b.chassis.skin, pattern: 'artwork', art: id } },
    engravings: [...b.engravings, { id: 'e-logo', text: 'Crew logo', surface: 'front', x: 60, y: 12, size: 14, rot: 0, font: 'sans', style: 'printed', color: '#ffffff', letterSpacing: 0.12, art: id }],
  };
}

describe('picking a picture', () => {
  it('takes PNG, JPEG, WebP and SVG and nothing else', () => {
    expect(artKindOf({ name: 'logo.PNG' })).toBe('png');
    expect(artKindOf({ name: 'x', type: 'image/jpeg' })).toBe('jpeg');
    expect(artKindOf({ name: 'x.webp' })).toBe('webp');
    expect(artKindOf({ name: 'mark.svg', type: 'image/svg+xml' })).toBe('svg');
    expect(artKindOf({ name: 'anim.gif', type: 'image/gif' })).toBeNull();
    expect(checkArtFile({ name: 'anim.gif', size: 2000, type: 'image/gif' })).toMatch(/PNG, JPEG, WebP or SVG/);
  });

  it('refuses files over 10 MB in plain words', () => {
    expect(checkArtFile({ name: 'big.png', size: ART_MAX_BYTES, type: 'image/png' })).toBeNull();
    expect(checkArtFile({ name: 'big.png', size: 11 * 1024 * 1024, type: 'image/png' })).toBe('That file is 11 MB. Pick one under 10 MB.');
    expect(checkArtFile({ name: 'empty.png', size: 0, type: 'image/png' })).toMatch(/empty/);
  });

  it('refuses a big file before reading it, even here without a browser', async () => {
    const big = { name: 'huge.jpg', size: 12 * 1024 * 1024, type: 'image/jpeg', arrayBuffer: () => { throw new Error('must not read'); } } as unknown as File;
    await expect(pickArtwork(big)).resolves.toEqual({ ok: false, message: 'That file is 12 MB. Pick one under 10 MB.' });
  });

  it('names a picture art-<hash>: the id sanitize accepts, the same for the same bytes, different for others', () => {
    const a = artIdFor(bytes('one picture')), b = artIdFor(bytes('one picture')), c = artIdFor(bytes('another picture'));
    expect(a).toMatch(ART_ID);
    expect(a).toBe(b);
    expect(a).not.toBe(c);
    expect(artIdFor(new Uint8Array(0))).toMatch(ART_ID);
  });

  it('scales a picture down to at most 1024 px on its long side, never up', () => {
    expect(fitWithin(4000, 2000)).toEqual({ w: 1024, h: 512 });
    expect(fitWithin(300, 1200)).toEqual({ w: 256, h: 1024 });
    expect(fitWithin(200, 100)).toEqual({ w: 200, h: 100 });
  });
});

describe('a picture skin on the top panel', () => {
  it('cover fills the panel, contain shows it whole, position slides it between the edges', () => {
    // a square picture on a 400 x 200 panel
    const cover = artRect(400, 200, 100, 100, artPlacement({ fit: 'cover' }));
    expect(cover).toEqual({ x: 0, y: -100, w: 400, h: 400 });
    const contain = artRect(400, 200, 100, 100, artPlacement({ fit: 'contain' }));
    expect(contain).toEqual({ x: 100, y: 0, w: 200, h: 200 });
    const left = artRect(400, 200, 100, 100, artPlacement({ fit: 'contain', posX: 0 }));
    expect(left.x).toBe(0);
    const right = artRect(400, 200, 100, 100, artPlacement({ fit: 'contain', posX: 1 }));
    expect(right.x + right.w).toBe(400);
    // cover never opens a gap at any position
    for (const t of [0, 0.3, 1]) {
      const r = artRect(400, 200, 100, 100, artPlacement({ fit: 'cover', posY: t }));
      expect(r.y).toBeLessThanOrEqual(0);
      expect(r.y + r.h).toBeGreaterThanOrEqual(200);
    }
    // half size, centred
    const half = artRect(400, 200, 100, 100, artPlacement({ fit: 'contain', scale: 0.5 }));
    expect(half).toEqual({ x: 150, y: 50, w: 100, h: 100 });
  });

  it('placement is always complete and in range', () => {
    expect(artPlacement(undefined)).toEqual({ fit: 'cover', posX: 0.5, posY: 0.5, scale: 1 });
    expect(artPlacement({ fit: 'contain', posX: 3, posY: -1, scale: 99 })).toEqual({ fit: 'contain', posX: 1, posY: 0, scale: 4 });
  });
});

describe('the build code and pictures', () => {
  it('lists the pictures a build uses', () => {
    const b = withArt();
    expect(artIdsOf(b)).toEqual([b.chassis.skin.art]);
    expect(artIdsOf(buildFromTemplate('controller'))).toEqual([]);
  });

  it('stays small: the code names the picture, it never carries it', () => {
    const plain = buildCodeText(buildFromTemplate('controller'));
    const code = buildCodeText(withArt());
    expect(code).not.toMatch(/data:|base64|<svg/i);
    expect(code.length - plain.length).toBeLessThan(400);
    const parsed = parseBuildCode(code);
    expect(parsed.ok).toBe(true);
    if (parsed.ok) expect(parsed.build.engravings.find((e) => e.id === 'e-logo')?.art).toBe(withArt().chassis.skin.art);
  });

  it('copying a code with a picture says the picture stays on this device', () => {
    expect(artCodeNote(buildFromTemplate('controller'))).toBe('');
    expect(copiedToast(buildFromTemplate('controller'))).toBe('Build code copied to the clipboard');
    expect(copiedToast(withArt())).toBe('Build code copied. Your picture stays on this device: the code does not carry it.');
  });

  it('a code whose picture is not here: plain look, and a note to pick it again', async () => {
    const b = withArt();
    expect(getArtwork(b.chassis.skin.art)).toBeNull();
    expect(artworkStatus(b.chassis.skin.art)).toBe('missing');
    const notes = await missingArtNotes(b, 10);
    expect(notes).toHaveLength(2);
    expect(notes[0]).toMatch(/plain skin shows\. Pick the picture again/);
    expect(notes[1]).toMatch(/shows its name.*Pick the picture again/);
  });

  it('a logo engraving keeps its picture id through sanitize', () => {
    const b = withArt();
    const read = sanitizeBuild(JSON.parse(buildCodeText(b)));
    expect(read?.engravings.find((e) => e.id === 'e-logo')?.art).toBe(b.engravings.find((e) => e.id === 'e-logo')?.art);
  });
});
