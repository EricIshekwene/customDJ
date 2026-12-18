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

export type PickResult = { ok: true; art: LoadedArt } | { ok: false; message: string };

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

const mb = (bytes: number): string => {
  const v = bytes / (1024 * 1024);
  return `${v >= 10 ? Math.round(v) : Math.round(v * 10) / 10} MB`;
};

/** Plain words for a file the app will not take, or null when it is fine. */
export function checkArtFile(file: { name: string; size: number; type?: string }): string | null {
  if (!artKindOf(file)) return 'That is not a picture the builder can use. Pick a PNG, JPEG, WebP or SVG file.';
  if (file.size > ART_MAX_BYTES) return `That file is ${mb(file.size)}. Pick one under 10 MB.`;
  if (file.size === 0) return 'That file is empty. Pick another picture.';
  return null;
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

/** the skin as this module reads it: the placement fields are optional extras on `chassis.skin` */
export type ArtSkin = Chassis['skin'] & { fit?: 'cover' | 'contain'; posX?: number; posY?: number };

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

interface Stored { id: string; name: string; w: number; h: number; alpha: boolean; blob?: Blob; url?: string; at: number }

const loaded = new Map<string, LoadedArt>();
const status = new Map<string, ArtStatus>();
const listeners = new Set<() => void>();
let version = 0;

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

async function putStored(rec: Stored): Promise<'device' | 'visit'> {
  memory.set(rec.id, rec);
  const d = await db();
  if (d) {
    const ok = await new Promise<boolean>((resolve) => {
      try {
        const tx = d.transaction(STORE, 'readwrite');
        tx.objectStore(STORE).put(rec);
        tx.oncomplete = () => resolve(true);
        tx.onerror = () => resolve(false);
        tx.onabort = () => resolve(false);
      } catch { resolve(false); }
    });
    if (ok) return 'device';
  }
  // no IndexedDB: localStorage, while the picture and the whole set stay under the cap
  try {
    if (typeof localStorage !== 'undefined' && rec.url && rec.url.length <= ART_LOCAL_ONE) {
      let total = 0;
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        if (k && k.startsWith(LOCAL_PREFIX) && k !== LOCAL_PREFIX + rec.id) total += (localStorage.getItem(k) ?? '').length;
      }
      if (total + rec.url.length <= ART_LOCAL_TOTAL) {
        const { blob: _b, ...rest } = rec; void _b;
        localStorage.setItem(LOCAL_PREFIX + rec.id, JSON.stringify(rest));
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

/** draws a decoded picture into a canvas at most ART_MAX_PX and says whether it has see-through parts */
function rasterise(src: CanvasImageSource, sw: number, sh: number): { canvas: HTMLCanvasElement; alpha: boolean } {
  const { w, h } = fitWithin(sw, sh);
  const canvas = document.createElement('canvas');
  canvas.width = w; canvas.height = h;
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  if (!ctx) throw new Error('canvas');
  ctx.imageSmoothingQuality = 'high';
  ctx.drawImage(src, 0, 0, w, h);
  let alpha = false;
  try {
    const d = ctx.getImageData(0, 0, w, h).data;
    let clear = 0;
    for (let i = 3; i < d.length; i += 16) if (d[i] < 245) clear++;
    alpha = clear > (d.length / 16) * 0.02;
  } catch { /* a tainted canvas cannot be read: treat as opaque */ }
  return { canvas, alpha };
}

async function decodeFile(file: Blob, kind: ArtKind): Promise<{ canvas: HTMLCanvasElement; alpha: boolean }> {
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
    try {
      const bmp = await createImageBitmap(file);
      try { return rasterise(bmp, bmp.width, bmp.height); } finally { bmp.close?.(); }
    } catch { /* fall back to an <img> */ }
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

/** the plain name of a file, without its extension, kept short */
export function artName(fileName: string): string {
  const base = fileName.replace(/\.[a-z0-9]+$/i, '').replace(/[_-]+/g, ' ').trim();
  return (base || 'Your picture').slice(0, 40);
}

/**
 * Takes a file the person picked: checks it, decodes it here, scales it down, stores it on this device and returns
 * the loaded picture (its `id` goes into the build). Never throws; refusals come back in plain words.
 */
export async function pickArtwork(file: File): Promise<PickResult> {
  const refused = checkArtFile(file);
  if (refused) return { ok: false, message: refused };
  if (!hasDom()) return { ok: false, message: 'Pictures can only be added in the browser.' };
  const kind = artKindOf(file)!;
  let bytes: Uint8Array;
  try { bytes = new Uint8Array(await file.arrayBuffer()); } catch { return { ok: false, message: 'That file could not be read. Pick it again.' }; }
  const id = artIdFor(bytes);
  let pic: { canvas: HTMLCanvasElement; alpha: boolean };
  try { pic = await decodeFile(file, kind); } catch {
    return { ok: false, message: kind === 'svg' ? 'That SVG could not be drawn. Save it as a PNG and pick that.' : 'That picture could not be opened. It may be damaged; try another file.' };
  }
  const name = artName(file.name);
  const art: LoadedArt = { id, name, w: pic.canvas.width, h: pic.canvas.height, image: pic.canvas, alpha: pic.alpha };
  loaded.set(id, art);
  status.set(id, 'ready');
  const blob = await canvasBlob(pic.canvas);
  let url: string | undefined;
  try { url = pic.canvas.toDataURL(pic.alpha ? 'image/png' : 'image/jpeg', 0.86); } catch { url = undefined; }
  await putStored({ id, name, w: art.w, h: art.h, alpha: art.alpha, ...(blob ? { blob } : {}), ...(url ? { url } : {}), at: Date.now() });
  changed();
  return { ok: true, art };
}

async function load(id: string): Promise<void> {
  const rec = await getStored(id);
  if (!rec || (!rec.blob && !rec.url)) { status.set(id, 'missing'); changed(); return; }
  try {
    let pic: { canvas: HTMLCanvasElement; alpha: boolean };
    if (rec.blob) pic = await decodeFile(rec.blob, 'png');
    else { const img = await loadImage(rec.url!); pic = rasterise(img, img.naturalWidth, img.naturalHeight); }
    loaded.set(id, { id, name: rec.name, w: pic.canvas.width, h: pic.canvas.height, image: pic.canvas, alpha: rec.alpha ?? pic.alpha });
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
  if (a) return a;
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

const masks = new Map<string, HTMLCanvasElement>();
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

/** The width of a logo engraving in mm: its height (`size`) times the picture's ratio (1 until it has loaded). */
export function artEngravingWidth(e: Pick<Engraving, 'art' | 'size'>): number {
  const a = e.art ? loaded.get(e.art) : undefined;
  return e.size * (a ? a.w / Math.max(1, a.h) : 1);
}
