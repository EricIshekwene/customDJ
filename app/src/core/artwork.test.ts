/** Round 11 (D9): your own picture. The decoding runs in the browser (checked there); here the rules around it. */
import { describe, expect, it } from 'vitest';
import {
  ART_MAX_BYTES, ART_SVG_REFUSED, artAspectOf, artEngravingWidth, artIdFor, artIdsOf, artKindOf, artPlacement, artRect, artworkStatus, checkArtFile,
  checkArtPixels, fitWithin, getArtwork, imageHeaderSize, pickArtwork, svgRefusal,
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

describe('round 12: pictures that would break the builder are refused before they are drawn', () => {
  it('R6-1: an SVG with HTML inside (foreignObject) is refused in plain words; a plain SVG is not', () => {
    const evil = '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="50"><foreignObject width="200" height="50"><div xmlns="http://www.w3.org/1999/xhtml">KAI</div></foreignObject></svg>';
    expect(svgRefusal(evil)).toBe(ART_SVG_REFUSED);
    expect(ART_SVG_REFUSED).toBe('That SVG has parts the builder cannot draw. Save it as a PNG and pick that.');
    expect(svgRefusal('<svg><svg:foreignObject/></svg>')).toBe(ART_SVG_REFUSED);
    expect(svgRefusal('< FOREIGNOBJECT >')).toBe(ART_SVG_REFUSED);
    expect(svgRefusal('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 10"><path d="M0 0h40v10H0z"/><text>foreignObjects are not here</text></svg>')).toBeNull();
  });

  it('R6-8: reads the pixel size from a PNG, JPEG or WebP header and refuses giant pictures', () => {
    // a PNG header for 20000 x 20000 px
    const png = new Uint8Array(33);
    png.set([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0, 0, 0, 13, 0x49, 0x48, 0x44, 0x52, 0, 0, 0x4e, 0x20, 0, 0, 0x4e, 0x20]);
    expect(imageHeaderSize(png)).toEqual({ w: 20000, h: 20000 });
    expect(checkArtPixels(20000, 20000)).toBe('That picture is 20000 x 20000 px. Pick one under 8000 px on its long side.');
    expect(checkArtPixels(6000, 4000)).toBeNull();
    expect(checkArtPixels(20000, 100)).toMatch(/20000 x 100 px/);
    // a JPEG: SOI, an APP0 segment, then SOF0 with height 1200 and width 1600
    const jpg = new Uint8Array([0xff, 0xd8, 0xff, 0xe0, 0, 4, 0, 0, 0xff, 0xc0, 0, 11, 8, 0x04, 0xb0, 0x06, 0x40, 3, 1, 0x22, 0]);
    expect(imageHeaderSize(jpg)).toEqual({ w: 1600, h: 1200 });
    // a WebP (VP8X) of 5000 x 3000
    const webp = new Uint8Array(30);
    webp.set(new TextEncoder().encode('RIFF'), 0); webp.set(new TextEncoder().encode('WEBPVP8X'), 8);
    webp.set([4999 & 0xff, (4999 >> 8) & 0xff, 0, 2999 & 0xff, (2999 >> 8) & 0xff, 0], 24);
    expect(imageHeaderSize(webp)).toEqual({ w: 5000, h: 3000 });
    expect(imageHeaderSize(new TextEncoder().encode('not a picture at all, just words'))).toBeNull();
  });

  it('R6-10: a file just over the limit never reads as the limit itself', () => {
    expect(checkArtFile({ name: 'big.png', size: 11_000_000, type: 'image/png' })).toBe('That file is 10.5 MB. Pick one under 10 MB.');
    expect(checkArtFile({ name: 'big.png', size: ART_MAX_BYTES + 1, type: 'image/png' })).toBe('That file is 10.1 MB. Pick one under 10 MB.');
  });

  it('R6-2: a logo keeps its proportions in the build (artAspect) and its width follows them', () => {
    expect(artAspectOf({ w: 1024, h: 256 })).toBe(4);
    expect(artAspectOf({ w: 1, h: 1000 })).toBe(0.1);
    expect(artEngravingWidth({ art: 'art-0000000000000b', size: 12, artAspect: 4 })).toBe(48);
    expect(artEngravingWidth({ art: 'art-0000000000000b', size: 12 })).toBe(12);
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
