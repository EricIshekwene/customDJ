/**
 * Round 11 (D9): the person's own picture, as a top-panel skin (`chassis.skin.art`) and as a logo engraving
 * (`Engraving.art`). Everything happens on this device:
 *
 *  - `pickArtwork(file)` takes a PNG, JPEG, WebP or SVG (at most 10 MB), decodes it locally (an SVG is drawn by the
 *    browser as an image, so it is rasterised and its markup never enters the page), scales it down to at most
 *    1024 px on the long side and stores it under `art-<hash>` in IndexedDB (or, where that is missing, in
 *    localStorage under a size cap, or only for this visit). Nothing goes over the network.
 *  - `getArtwork(id)` / `useArtwork(id)` give the loaded picture (a canvas) or null; asking starts the load, and
 *    `subscribeArtwork` / `artworkVersion()` say when a picture arrived so the 3D can redraw once.
 *  - The build only holds the id, so a build code stays small and never carries the picture.
 *
 * The id format is `ART_ID` in core/sanitize.ts.
 */
import { useSyncExternalStore } from 'react';
import type { Build, Chassis, Engraving } from './types';

/** files bigger than this are refused with plain words */
export const ART_MAX_BYTES = 10 * 1024 * 1024;
/** the stored picture is at most this many pixels on its long side */
export const ART_MAX_PX = 1024;
/** what the file chooser offers */
export const ART_ACCEPT = 'image/png,image/jpeg,image/webp,image/svg+xml,.png,.jpg,.jpeg,.webp,.svg';
/** localStorage fallback: one picture at most this many characters of data URL, all of them at most ART_LOCAL_TOTAL */
const ART_LOCAL_ONE = 1_400_000;
const ART_LOCAL_TOTAL = 3_000_000;
const LOCAL_PREFIX = 'gear-builder.art.';

export type ArtKind = 'png' | 'jpeg' | 'webp' | 'svg';

/** the largest picture decoded at all: about 40 megapixels (a bigger one can stall or crash a phone browser) */
export const ART_MAX_PIXELS = 40_000_000;
/** and no side longer than this (a canvas limit in some browsers) */
export const ART_MAX_SIDE = 16_384;

/** The person's picture once it is decoded: a canvas at most 1024 px, its name and whether it has see-through parts. */
export interface LoadedArt {
  id: string;
  name: string;
  w: number;
  h: number;
  image: HTMLCanvasElement;
  /** true when some of the picture is see-through (a logo cut out on transparency) */
  alpha: boolean;
}

export type ArtStatus = 'none' | 'loading' | 'ready' | 'missing';

/**
 * `stored`: 'device' = saved in this browser (it is there after a reload); 'visit' = the browser did not let the
 * builder save it, so it is kept only until the page closes.
 */
export type PickResult = { ok: true; art: LoadedArt; stored: 'device' | 'visit' } | { ok: false; message: string };

/** what to tell the person when a picture could only be kept for this visit */
export const ART_VISIT_ONLY = 'This picture is kept only until you close the page. Your browser did not let the builder save it.';
/** an SVG the browser draws but will not let the builder read back (it has HTML inside) */
export const ART_SVG_REFUSED = 'That SVG has parts the builder cannot draw. Save it as a PNG and pick that.';

/* ------------------------------------------------------------------ */
/* checks and ids (pure, tested in node)                                */
/* ------------------------------------------------------------------ */

/** The kind of picture a file is, from its type or its name; null when the app cannot use it. */
export function artKindOf(file: { name: string; type?: string }): ArtKind | null {
  const t = (file.type ?? '').toLowerCase();
  const ext = (file.name.split('.').pop() ?? '').toLowerCase();
  if (t === 'image/png' || ext === 'png') return 'png';
  if (t === 'image/jpeg' || t === 'image/jpg' || ext === 'jpg' || ext === 'jpeg') return 'jpeg';
  if (t === 'image/webp' || ext === 'webp') return 'webp';
  if (t === 'image/svg+xml' || ext === 'svg') return 'svg';
  return null;
}

/** megabytes with one decimal, rounded up so a file over the limit never reads as the limit itself */
const mb = (bytes: number): string => `${Math.ceil((bytes / (1024 * 1024)) * 10) / 10} MB`;

/** Plain words for a file the app will not take, or null when it is fine. */
export function checkArtFile(file: { name: string; size: number; type?: string }): string | null {
  if (!artKindOf(file)) return 'That is not a picture the builder can use. Pick a PNG, JPEG, WebP or SVG file.';
  if (file.size > ART_MAX_BYTES) return `That file is ${mb(file.size)}. Pick one under 10 MB.`;
  if (file.size === 0) return 'That file is empty. Pick another picture.';
  return null;
}

/**
 * Round 12 (R6-1): an SVG with HTML inside (`<foreignObject>`, as diagrams.net and many editors export) taints any
 * canvas it is drawn on, so it is refused before it is drawn. The text is only searched, never put into the page.
 */
export function svgRefusal(text: string): string | null {
  return /<\s*(?:[a-z0-9_-]+:)?foreignObject\b/i.test(text) ? ART_SVG_REFUSED : null;
}

/**
 * Round 12 (R6-8): the picture's size in pixels read from the first bytes of a PNG, JPEG or WebP file, without
 * decoding it; null when the header cannot be read (the decoder then decides).
 */
export function imageHeaderSize(b: Uint8Array): { w: number; h: number } | null {
  const u16be = (i: number): number => (b[i] << 8) | b[i + 1];
  const u16le = (i: number): number => b[i] | (b[i + 1] << 8);
  const u24le = (i: number): number => b[i] | (b[i + 1] << 8) | (b[i + 2] << 16);
  const u32be = (i: number): number => ((b[i] << 24) >>> 0) + ((b[i + 1] << 16) | (b[i + 2] << 8) | b[i + 3]);
  const ascii = (i: number, n: number): string => String.fromCharCode(...b.subarray(i, i + n));
  // PNG: the IHDR chunk comes first
  if (b.length >= 24 && b[0] === 0x89 && ascii(1, 3) === 'PNG' && ascii(12, 4) === 'IHDR') return { w: u32be(16), h: u32be(20) };
  // JPEG: walk the markers to the first start-of-frame
  if (b.length >= 4 && b[0] === 0xff && b[1] === 0xd8) {
    let i = 2;
    while (i + 9 < b.length) {
      if (b[i] !== 0xff) { i++; continue; }
      const m = b[i + 1];
      if (m === 0xff) { i++; continue; }
      if (m === 0xd8 || m === 0x01 || (m >= 0xd0 && m <= 0xd7)) { i += 2; continue; }
      const len = u16be(i + 2);
      if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { w: u16be(i + 7), h: u16be(i + 5) };
      if (len < 2) return null;
      i += 2 + len;
    }
    return null;
  }
  // WebP: RIFF....WEBP and a VP8, VP8L or VP8X chunk
  if (b.length >= 30 && ascii(0, 4) === 'RIFF' && ascii(8, 4) === 'WEBP') {
    const c = ascii(12, 4);
    if (c === 'VP8X') return { w: u24le(24) + 1, h: u24le(27) + 1 };
    if (c === 'VP8L' && b[20] === 0x2f) { const v = b[21] | (b[22] << 8) | (b[23] << 16) | (b[24] << 24); return { w: (v & 0x3fff) + 1, h: ((v >>> 14) & 0x3fff) + 1 }; }
    if (c === 'VP8 ') return { w: u16le(26) & 0x3fff, h: u16le(28) & 0x3fff };
  }
  return null;
}

/** Plain words for a picture too big to decode, or null when it is fine. */
export function checkArtPixels(w: number, h: number): string | null {
  if (!(w > 0) || !(h > 0)) return null;
  if (w * h <= ART_MAX_PIXELS && Math.max(w, h) <= ART_MAX_SIDE) return null;
  return `That picture is ${w} x ${h} px. Pick one under 8000 px on its long side.`;
}

/** `art-` and a 64-bit FNV-1a hash of the bytes in base 36: the same picture always gets the same id. */
export function artIdFor(bytes: Uint8Array): string {
  let h1 = 0x811c9dc5, h2 = 0x01000193 ^ bytes.length;
  for (let i = 0; i < bytes.length; i++) {
    h1 = Math.imul(h1 ^ bytes[i], 0x01000193) >>> 0;
    h2 = Math.imul(h2 ^ bytes[i] ^ (i & 0xff), 0x5bd1e995) >>> 0;
  }
  return `art-${h1.toString(36).padStart(7, '0')}${h2.toString(36).padStart(7, '0')}`;
}

/** The picture's size scaled down so its long side is at most `max` px (never up). */
export function fitWithin(w: number, h: number, max = ART_MAX_PX): { w: number; h: number } {
  const k = Math.min(1, max / Math.max(1, w, h));
  return { w: Math.max(1, Math.round(w * k)), h: Math.max(1, Math.round(h * k)) };
}

/** How a picture skin sits on the top panel. Kept on `chassis.skin` beside `art` (optional, read defensively). */
export interface ArtPlacement {
  /** cover = fills the whole panel (edges may be cut), contain = the whole picture shows, Colour A around it */
  fit: 'cover' | 'contain';
  /** where the picture's centre sits, 0..1 across (left to right) and 0..1 down (back to front) of the panel */
  posX: number;
  posY: number;
  /** size, 1 = the fit size */
  scale: number;
}

/** the skin with its picture placement (`fit`, `posX`, `posY`, `scale` are fields of `Chassis['skin']`) */
export type ArtSkin = Chassis['skin'];

const clamp = (v: number, lo: number, hi: number): number => Math.min(hi, Math.max(lo, v));
const finite = (v: unknown, d: number): number => (typeof v === 'number' && Number.isFinite(v) ? v : d);

/** The placement of a picture skin with every field filled in and kept in range. */
export function artPlacement(skin: Partial<ArtSkin> | undefined): ArtPlacement {
  return {
    fit: skin?.fit === 'contain' ? 'contain' : 'cover',
    posX: clamp(finite(skin?.posX, 0.5), 0, 1),
    posY: clamp(finite(skin?.posY, 0.5), 0, 1),
    scale: clamp(finite(skin?.scale, 1), 0.25, 4),
  };
}

/**
 * Where the picture lands on a panel `W` x `H` (any unit): its rectangle, which may run past the edges. Cover fills
 * the panel, contain shows it whole; then it is scaled about the chosen centre, and the centre is kept so the picture
 * never leaves a gap it did not leave at scale 1 (cover) or never runs off the panel (contain, while it fits).
 */
export function artRect(W: number, H: number, iw: number, ih: number, p: ArtPlacement): { x: number; y: number; w: number; h: number } {
  const k = (p.fit === 'cover' ? Math.max(W / iw, H / ih) : Math.min(W / iw, H / ih)) * p.scale;
  const w = iw * k, h = ih * k;
  // the picture slides between its two edges: with room round it (contain) it never leaves the panel, overhanging
  // (cover) it never opens a gap; 0 = against the left / back edge, 1 = against the right / front edge
  return { x: (W - w) * p.posX, y: (H - h) * p.posY, w, h };
}

/* ------------------------------------------------------------------ */
/* the picture store                                                    */
/* ------------------------------------------------------------------ */

/** one-colour marks, per picture and colour (see `artMask`) */
const masks = new Map<string, HTMLCanvasElement>();

interface Stored { id: string; name: string; w: number; h: number; alpha: boolean; blob?: Blob; url?: string; at: number }

/** at most this many decoded pictures are kept in memory; the oldest unused one is let go and read again when asked */
const LOADED_MAX = 8;
const loaded = new Map<string, LoadedArt>();
const status = new Map<string, ArtStatus>();
/** where each picture picked in this visit was kept */
const keptWhere = new Map<string, 'device' | 'visit'>();
const listeners = new Set<() => void>();
let version = 0;

function remember(art: LoadedArt): void {
  loaded.delete(art.id);
  loaded.set(art.id, art);
  while (loaded.size > LOADED_MAX) {
    const old = loaded.keys().next().value as string;
    loaded.delete(old);
    status.delete(old); // asked again, it loads again from this device
    for (const k of [...masks.keys()]) if (k.startsWith(`${old}|`)) masks.delete(k);
  }
}

function changed(): void {
  version += 1;
  for (const l of [...listeners]) { try { l(); } catch { /* a listener must not break the others */ } }
}

/** Called whenever a picture finished loading (or was found missing). Returns the unsubscribe. */
export function subscribeArtwork(fn: () => void): () => void {
  listeners.add(fn);
  return () => { listeners.delete(fn); };
}
/** Goes up by one each time a picture arrives: a cheap key for caches and redraws. */
export function artworkVersion(): number { return version; }

const hasDom = (): boolean => typeof document !== 'undefined' && typeof window !== 'undefined';

/* IndexedDB, with localStorage (under a cap) and memory behind it */
const DB_NAME = 'gear-builder-art';
const STORE = 'art';
let dbPromise: Promise<IDBDatabase | null> | null = null;
function db(): Promise<IDBDatabase | null> {
  if (dbPromise) return dbPromise;
  dbPromise = new Promise((resolve) => {
    try {
      if (typeof indexedDB === 'undefined') { resolve(null); return; }
      const req = indexedDB.open(DB_NAME, 1);
      req.onupgradeneeded = () => { if (!req.result.objectStoreNames.contains(STORE)) req.result.createObjectStore(STORE, { keyPath: 'id' }); };
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => resolve(null);
      req.onblocked = () => resolve(null);
    } catch { resolve(null); }
  });
  return dbPromise;
}
const memory = new Map<string, Stored>();

/** a data URL the builder made itself (never a link that would make the page fetch something) */
const isPictureUrl = (u: unknown): u is string => typeof u === 'string' && /^data:image\/(png|jpeg|webp);base64,/.test(u);

/**
 * Saves a picture on this device: the PNG in IndexedDB, or where that is missing or fails, a data URL in localStorage
 * while it stays under the cap (`makeUrl` is only called then). A record with no pixels is never saved. 'visit' = it
 * is only in memory until the page closes.
 */
async function putStored(rec: Stored, makeUrl: () => string | undefined): Promise<'device' | 'visit'> {
  memory.set(rec.id, rec);
  const d = rec.blob ? await db() : null;
  if (d && rec.blob) {
    const { url: _u, ...withBlob } = rec; void _u;
    const ok = await new Promise<boolean>((resolve) => {
      try {
        const tx = d.transaction(STORE, 'readwrite');
        tx.objectStore(STORE).put(withBlob);
        tx.oncomplete = () => resolve(true);
        tx.onerror = () => resolve(false);
        tx.onabort = () => resolve(false);
      } catch { resolve(false); }
    });
    if (ok) return 'device';
  }
  // no IndexedDB: localStorage, while the picture and the whole set stay under the cap
  try {
    const url = rec.url ?? makeUrl();
    if (typeof localStorage !== 'undefined' && isPictureUrl(url) && url.length <= ART_LOCAL_ONE) {
      memory.set(rec.id, { ...rec, url });
      let total = 0;
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        if (k && k.startsWith(LOCAL_PREFIX) && k !== LOCAL_PREFIX + rec.id) total += (localStorage.getItem(k) ?? '').length;
      }
      if (total + url.length <= ART_LOCAL_TOTAL) {
        const { blob: _b, ...rest } = rec; void _b;
        localStorage.setItem(LOCAL_PREFIX + rec.id, JSON.stringify({ ...rest, url }));
        return 'device';
      }
    }
  } catch { /* full or blocked */ }
  return 'visit';
}

async function getStored(id: string): Promise<Stored | null> {
  const m = memory.get(id);
  if (m) return m;
  const d = await db();
  if (d) {
    const rec = await new Promise<Stored | null>((resolve) => {
      try {
        const req = d.transaction(STORE, 'readonly').objectStore(STORE).get(id);
        req.onsuccess = () => resolve((req.result as Stored | undefined) ?? null);
        req.onerror = () => resolve(null);
      } catch { resolve(null); }
    });
    if (rec) return rec;
  }
  try {
    const raw = typeof localStorage !== 'undefined' ? localStorage.getItem(LOCAL_PREFIX + id) : null;
    if (raw) return JSON.parse(raw) as Stored;
  } catch { /* unreadable */ }
  return null;
}

/** every picture id saved on this device (IndexedDB and localStorage) */
async function storedIds(): Promise<string[]> {
  const out = new Set<string>(memory.keys());
  const d = await db();
  if (d) {
    const keys = await new Promise<IDBValidKey[]>((resolve) => {
      try {
        const req = d.transaction(STORE, 'readonly').objectStore(STORE).getAllKeys();
        req.onsuccess = () => resolve(req.result ?? []);
        req.onerror = () => resolve([]);
      } catch { resolve([]); }
    });
    for (const k of keys) if (typeof k === 'string') out.add(k);
  }
  try {
    if (typeof localStorage !== 'undefined') for (let i = 0; i < localStorage.length; i++) {
      const k = localStorage.key(i);
      if (k && k.startsWith(LOCAL_PREFIX)) out.add(k.slice(LOCAL_PREFIX.length));
    }
  } catch { /* blocked */ }
  return [...out];
}

/** Takes a picture off this device (IndexedDB, localStorage and memory). */
export async function forgetArtwork(id: string): Promise<void> {
  memory.delete(id); loaded.delete(id); status.delete(id); keptWhere.delete(id);
  for (const k of [...masks.keys()]) if (k.startsWith(`${id}|`)) masks.delete(k);
  const d = await db();
  if (d) await new Promise<void>((resolve) => {
    try { const tx = d.transaction(STORE, 'readwrite'); tx.objectStore(STORE).delete(id); tx.oncomplete = () => resolve(); tx.onerror = () => resolve(); tx.onabort = () => resolve(); } catch { resolve(); }
  });
  try { if (typeof localStorage !== 'undefined') localStorage.removeItem(LOCAL_PREFIX + id); } catch { /* blocked */ }
  changed();
}

/** Takes every picture off this device that none of `keep` uses (the builds still around). Returns how many went. */
export async function forgetUnusedArtwork(keep: Iterable<string>): Promise<number> {
  const used = new Set(keep);
  const gone = (await storedIds()).filter((id) => !used.has(id));
  for (const id of gone) await forgetArtwork(id);
  return gone.length;
}

/* decoding: everything through an <img> or createImageBitmap, drawn onto a canvas */
function loadImage(src: string): Promise<HTMLImageElement> {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.decoding = 'async';
    img.onload = () => resolve(img);
    img.onerror = () => reject(new Error('decode'));
    img.src = src;
  });
}

/** thrown when the browser will not let the builder read a picture back (an SVG with HTML inside) */
class TaintedError extends Error { constructor() { super('tainted'); } }

/**
 * Draws a decoded picture into a canvas at most ART_MAX_PX and says whether it has see-through parts. A picture the
 * browser will not let the page read back (it taints the canvas) is refused here, so it can never reach the shared
 * faceplate canvas (R6-1).
 */
function rasterise(src: CanvasImageSource, sw: number, sh: number): { canvas: HTMLCanvasElement; alpha: boolean } {
  const { w, h } = fitWithin(sw, sh);
  const canvas = document.createElement('canvas');
  canvas.width = w; canvas.height = h;
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  if (!ctx) throw new Error('canvas');
  ctx.imageSmoothingQuality = 'high';
  ctx.drawImage(src, 0, 0, w, h);
  let d: Uint8ClampedArray;
  try { d = ctx.getImageData(0, 0, w, h).data; } catch { throw new TaintedError(); }
  let clear = 0;
  for (let i = 3; i < d.length; i += 16) if (d[i] < 245) clear++;
  const alpha = clear > (d.length / 16) * 0.02;
  clean.add(canvas);
  return { canvas, alpha };
}

/** canvases this module drew and read back: safe to draw on any other canvas */
const clean = new WeakSet<HTMLCanvasElement>();
/** True when the picture can be drawn on a shared canvas without tainting it (every picture this module hands out). */
export function artIsClean(art: LoadedArt | null | undefined): art is LoadedArt {
  if (!art) return false;
  if (clean.has(art.image)) return true;
  try { art.image.getContext('2d')?.getImageData(0, 0, 1, 1); clean.add(art.image); return true; } catch { return false; }
}

async function decodeFile(file: Blob, kind: ArtKind, size?: { w: number; h: number } | null): Promise<{ canvas: HTMLCanvasElement; alpha: boolean }> {
  if (kind === 'svg') {
    // the SVG is only ever an image source: no markup goes into the page, scripts and outside links do not run
    const url = URL.createObjectURL(new Blob([file], { type: 'image/svg+xml' }));
    try {
      const img = await loadImage(url);
      // an SVG without a size draws at 300 x 150: give it a sensible raster size from its own ratio
      let w = img.naturalWidth || 0, h = img.naturalHeight || 0;
      if (!w || !h) { w = ART_MAX_PX; h = ART_MAX_PX; }
      const k = ART_MAX_PX / Math.max(w, h);
      return rasterise(img, Math.round(w * k), Math.round(h * k));
    } finally { URL.revokeObjectURL(url); }
  }
  if (typeof createImageBitmap === 'function') {
    let bmp: ImageBitmap | null = null;
    try {
      // a big picture is scaled down while it is decoded, so the full size never sits in memory
      const t = size && Math.max(size.w, size.h) > ART_MAX_PX ? fitWithin(size.w, size.h) : null;
      bmp = t ? await createImageBitmap(file, { resizeWidth: t.w, resizeHeight: t.h, resizeQuality: 'high' }) : await createImageBitmap(file);
    } catch { bmp = null; /* fall back to an <img> */ }
    if (bmp) { try { return rasterise(bmp, bmp.width, bmp.height); } finally { bmp.close?.(); } }
  }
  const url = URL.createObjectURL(file);
  try {
    const img = await loadImage(url);
    return rasterise(img, img.naturalWidth, img.naturalHeight);
  } finally { URL.revokeObjectURL(url); }
}

const canvasBlob = (c: HTMLCanvasElement): Promise<Blob | null> => new Promise((resolve) => {
  try { c.toBlob((b) => resolve(b), 'image/png'); } catch { resolve(null); }
});

/** the plain name of a file, without its extension, kept short. It stays on this device: never put it in a build. */
export function artName(fileName: string): string {
  const base = fileName.replace(/\.[a-z0-9]+$/i, '').replace(/[_-]+/g, ' ').trim();
  return (base || 'Your picture').slice(0, 40);
}

/**
 * Takes a file the person picked: checks it, decodes it here, scales it down, stores it on this device and returns
 * the loaded picture (its `id` goes into the build) and whether it was saved or is kept for this visit only. Never
 * throws; refusals come back in plain words.
 */
export async function pickArtwork(file: File): Promise<PickResult> {
  const refused = checkArtFile(file);
  if (refused) return { ok: false, message: refused };
  if (!hasDom()) return { ok: false, message: 'Pictures can only be added in the browser.' };
  const kind = artKindOf(file)!;
  let bytes: Uint8Array;
  try { bytes = new Uint8Array(await file.arrayBuffer()); } catch { return { ok: false, message: 'That file could not be read. Pick it again.' }; }
  if (kind === 'svg') {
    // read as text only to look for HTML inside; the text never goes into the page
    let text = '';
    try { text = new TextDecoder().decode(bytes); } catch { text = ''; }
    const no = svgRefusal(text);
    if (no) return { ok: false, message: no };
  }
  const size = kind === 'svg' ? null : imageHeaderSize(bytes);
  const tooBig = size ? checkArtPixels(size.w, size.h) : null;
  if (tooBig) return { ok: false, message: tooBig };
  const id = artIdFor(bytes);
  let pic: { canvas: HTMLCanvasElement; alpha: boolean };
  try { pic = await decodeFile(file, kind, size); } catch (err) {
    if (err instanceof TaintedError) return { ok: false, message: ART_SVG_REFUSED };
    return { ok: false, message: kind === 'svg' ? 'That SVG could not be drawn. Save it as a PNG and pick that.' : 'That picture could not be opened. It may be damaged; try another file.' };
  }
  const name = artName(file.name);
  const art: LoadedArt = { id, name, w: pic.canvas.width, h: pic.canvas.height, image: pic.canvas, alpha: pic.alpha };
  remember(art);
  status.set(id, 'ready');
  const blob = await canvasBlob(pic.canvas);
  const makeUrl = (): string | undefined => { try { return pic.canvas.toDataURL(pic.alpha ? 'image/png' : 'image/jpeg', 0.86); } catch { return undefined; } };
  const stored = await putStored({ id, name, w: art.w, h: art.h, alpha: art.alpha, ...(blob ? { blob } : {}), at: Date.now() }, makeUrl);
  keptWhere.set(id, stored);
  changed();
  return { ok: true, art, stored };
}

/** Where a picture picked in this visit was kept: 'device', 'visit' (lost when the page closes), or null when not known. */
export function artKeptWhere(id: string | undefined | null): 'device' | 'visit' | null {
  return id ? keptWhere.get(id) ?? null : null;
}

async function load(id: string): Promise<void> {
  const rec = await getStored(id);
  const url = rec && isPictureUrl(rec.url) ? rec.url : undefined;
  if (!rec || (!rec.blob && !url)) { status.set(id, 'missing'); changed(); return; }
  try {
    let pic: { canvas: HTMLCanvasElement; alpha: boolean };
    if (rec.blob) pic = await decodeFile(rec.blob, 'png');
    else { const img = await loadImage(url!); pic = rasterise(img, img.naturalWidth, img.naturalHeight); }
    remember({ id, name: rec.name, w: pic.canvas.width, h: pic.canvas.height, image: pic.canvas, alpha: rec.alpha ?? pic.alpha });
    status.set(id, 'ready');
  } catch { status.set(id, 'missing'); }
  changed();
}

/** Where a picture is: not asked for, loading, ready, or not on this device. Asking starts the load. */
export function artworkStatus(id: string | undefined | null): ArtStatus {
  if (!id) return 'none';
  const s = status.get(id);
  if (s) return s;
  if (!hasDom()) return 'missing';
  status.set(id, 'loading');
  void load(id);
  return 'loading';
}

/** The loaded picture, or null (not loaded yet, or not on this device). Asking starts the load. */
export function getArtwork(id: string | undefined | null): LoadedArt | null {
  if (!id) return null;
  const a = loaded.get(id);
  if (a) { if (loaded.size > LOADED_MAX / 2) { loaded.delete(id); loaded.set(id, a); } return a; }
  artworkStatus(id);
  return null;
}

/** React: the loaded picture or null; the component renders again when it arrives. */
export function useArtwork(id: string | undefined | null): LoadedArt | null {
  useSyncExternalStore(subscribeArtwork, artworkVersion, artworkVersion);
  return getArtwork(id);
}
/** React: where a picture is ('none', 'loading', 'ready', 'missing'). */
export function useArtworkStatus(id: string | undefined | null): ArtStatus {
  useSyncExternalStore(subscribeArtwork, artworkVersion, artworkVersion);
  return artworkStatus(id);
}

/* ------------------------------------------------------------------ */
/* the one-colour mark (engraved and deep cut logos)                    */
/* ------------------------------------------------------------------ */

/**
 * The picture as a one-colour mark in `color`: its see-through shape when it has one, otherwise its dark (or, on a
 * dark picture, its light) parts, judged from the colour round its edge. Cached per picture and colour.
 */
export function artMask(art: LoadedArt, color: string): HTMLCanvasElement {
  const key = `${art.id}|${color}`;
  const hit = masks.get(key);
  if (hit) return hit;
  const c = document.createElement('canvas');
  c.width = art.w; c.height = art.h;
  const ctx = c.getContext('2d', { willReadFrequently: true })!;
  // never draw a picture that would taint the canvas (R6-1): an empty mark instead
  if (!artIsClean(art)) return c;
  ctx.drawImage(art.image, 0, 0);
  try {
    const img = ctx.getImageData(0, 0, art.w, art.h);
    const d = img.data;
    const lum = (i: number): number => (0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]) / 255;
    // the colour round the edge is the background: the mark is whatever differs from it
    let edge = 0, n = 0;
    for (let x = 0; x < art.w; x += 4) { edge += lum(x * 4) + lum(((art.h - 1) * art.w + x) * 4); n += 2; }
    for (let y = 0; y < art.h; y += 4) { edge += lum(y * art.w * 4) + lum((y * art.w + art.w - 1) * 4); n += 2; }
    const lightBg = edge / Math.max(1, n) > 0.5;
    ctx.fillStyle = color;
    const [r, g, b] = (() => { ctx.clearRect(0, 0, 1, 1); ctx.fillRect(0, 0, 1, 1); const p = ctx.getImageData(0, 0, 1, 1).data; return [p[0], p[1], p[2]]; })();
    for (let i = 0; i < d.length; i += 4) {
      let a: number;
      if (art.alpha) a = d[i + 3] / 255;
      else {
        const l = lum(i);
        // a soft threshold so anti-aliased edges stay smooth
        a = clamp(((lightBg ? 1 - l : l) - 0.25) / 0.4, 0, 1);
      }
      d[i] = r; d[i + 1] = g; d[i + 2] = b; d[i + 3] = Math.round(a * 255);
    }
    ctx.putImageData(img, 0, 0);
  } catch {
    // unreadable pixels: a plain silhouette of the picture's box is better than nothing
    ctx.globalCompositeOperation = 'source-in';
    ctx.fillStyle = color;
    ctx.fillRect(0, 0, art.w, art.h);
  }
  if (masks.size > 24) masks.delete(masks.keys().next().value as string);
  masks.set(key, c);
  return c;
}

/* ------------------------------------------------------------------ */
/* what a build uses                                                    */
/* ------------------------------------------------------------------ */

/** every picture id a build uses (the skin and the logo engravings) */
export function artIdsOf(build: Pick<Build, 'chassis' | 'engravings'>): string[] {
  const out = new Set<string>();
  const s = build.chassis?.skin;
  if (s && s.pattern === 'artwork' && s.art) out.add(s.art);
  for (const e of build.engravings ?? []) if (e.art) out.add(e.art);
  return [...out];
}

/** true when the engraving shows a picture */
export const isArtEngraving = (e: Pick<Engraving, 'art'>): boolean => typeof e.art === 'string' && e.art.length > 0;

/** A picture's width / height as the build keeps it (`Engraving.artAspect`): two decimals, 0.1 to 10. */
export function artAspectOf(art: Pick<LoadedArt, 'w' | 'h'>): number {
  return Math.round(clamp(art.w / Math.max(1, art.h), 0.1, 10) * 100) / 100;
}

/**
 * The width of a logo engraving in mm: its height (`size`) times the picture's ratio, from the build's own
 * `artAspect` (what the rules use), else the loaded picture, else 1.
 */
export function artEngravingWidth(e: Pick<Engraving, 'art' | 'size' | 'artAspect'>): number {
  const kept = typeof e.artAspect === 'number' && Number.isFinite(e.artAspect) ? clamp(e.artAspect, 0.1, 10) : 0;
  const a = !kept && e.art ? loaded.get(e.art) : undefined;
  return e.size * (kept || (a ? a.w / Math.max(1, a.h) : 1));
}
