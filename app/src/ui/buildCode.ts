import { artIdsOf, artKeptWhere, artworkStatus } from '../core/artwork';
import { BASE_KINDS } from '../core/defaults';
import { priceBuild } from '../core/pricing/engine';
import { resolveBuild } from '../core/resolve';
import type { Build } from '../core/types';

export type ParsedCode = { ok: true; build: Build } | { ok: false; message: string };

const isObject = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);
const isNumber = (v: unknown): v is number => typeof v === 'number' && Number.isFinite(v);

function isModule(v: unknown): boolean {
  return isObject(v) && typeof v.id === 'string' && typeof v.type === 'string' && isNumber(v.x) && isNumber(v.y)
    && [0, 90, 180, 270].includes(v.rot as number) && isObject(v.params);
}
function isEngraving(v: unknown): boolean {
  return isObject(v) && typeof v.id === 'string' && typeof v.text === 'string' && isNumber(v.x) && isNumber(v.y) && isNumber(v.size);
}

/** Checks pasted text before it reaches the store. Never throws. */
export function parseBuildCode(text: string): ParsedCode {
  const raw = text.trim();
  if (!raw) return { ok: false, message: 'Paste a build code first.' };
  let data: unknown;
  try {
    data = JSON.parse(raw);
  } catch {
    return { ok: false, message: 'That does not look like a build code. Copy the whole code and paste it again.' };
  }
  if (!isObject(data)) return { ok: false, message: 'That does not look like a build code. Copy the whole code and paste it again.' };
  if (data.schema !== 1) return { ok: false, message: 'This code comes from a different version of the builder and cannot be opened here.' };
  const { chassis, look, system } = data;
  const complete = (typeof data.base === 'string' && (BASE_KINDS as readonly string[]).includes(data.base))
    && isObject(chassis) && isNumber(chassis.width) && isNumber(chassis.depth) && isNumber(chassis.height) && isObject(chassis.skin)
    && isObject(look) && isObject(system)
    && Array.isArray(system.masterOut) && Array.isArray(system.headphones) && Array.isArray(system.software)
    && Array.isArray(data.modules) && data.modules.every(isModule)
    && Array.isArray(data.engravings) && data.engravings.every(isEngraving);
  if (!complete) return { ok: false, message: 'This code is missing parts of a build, so it cannot be opened.' };
  const build = data as unknown as Build;
  return { ok: true, build: { ...build, id: typeof data.id === 'string' ? data.id : 'loaded', name: typeof data.name === 'string' && data.name.trim() ? data.name : 'Loaded build' } };
}

/* ------------------------------------------------------------------ */
/* round 11 (D9): your own pictures and the build code                  */
/* ------------------------------------------------------------------ */

/** The build code: the build as text. Pictures are only named by their id (`art-...`), never carried. */
export function buildCodeText(build: Build): string {
  return JSON.stringify(build);
}

/**
 * What to say after copying a code: the pictures stay on this device ('' when the build uses none). A picture the
 * browser did not let the builder save is said to last only until the page closes (R6-5).
 */
export function artCodeNote(build: Pick<Build, 'chassis' | 'engravings'>): string {
  const ids = artIdsOf(build);
  const n = ids.length;
  if (!n) return '';
  if (ids.some((id) => artKeptWhere(id) === 'visit')) return `The code does not carry your ${n === 1 ? 'picture' : 'pictures'}, and this browser keeps ${n === 1 ? 'it' : 'them'} only until you close the page.`;
  return n === 1 ? 'Your picture stays on this device: the code does not carry it.' : 'Your pictures stay on this device: the code does not carry them.';
}

/** The toast after a copy: the usual words, plus the picture note when the build uses one. */
export function copiedToast(build: Pick<Build, 'chassis' | 'engravings'>): string {
  const note = artCodeNote(build);
  return note ? `Build code copied. ${note}` : 'Build code copied to the clipboard';
}

/**
 * After loading a code: one note per picture this device does not have (the plain skin or the text shows instead),
 * each saying where to pick it again. Waits for the pictures to load (at most `waitMs`).
 */
export async function missingArtNotes(build: Pick<Build, 'chassis' | 'engravings'>, waitMs = 1500): Promise<string[]> {
  const ids = artIdsOf(build);
  if (!ids.length) return [];
  const t0 = Date.now();
  while (ids.some((id) => artworkStatus(id) === 'loading') && Date.now() - t0 < waitMs) await new Promise((r) => setTimeout(r, 50));
  const notes: string[] = [];
  const skin = build.chassis.skin;
  if (skin.pattern === 'artwork' && skin.art && artworkStatus(skin.art) === 'missing') notes.push('The skin picture is not on this device, so the plain skin shows. Pick the picture again in Build, Finish, Skin.');
  const logos = build.engravings.filter((e) => e.art && artworkStatus(e.art) === 'missing');
  if (logos.length) notes.push(`${logos.length === 1 ? 'A logo engraving shows its name' : `${logos.length} logo engravings show their names`} because the picture is not on this device. Pick the picture again in Build, Engraving.`);
  return notes;
}

/** the price engine's stable line ids for a picture (core/pricing/engine.ts) */
export const ART_PRICE_IDS = { skin: 'finish:artwork-skin', logo: 'finish:engraving-art' } as const;

/**
 * The name of the price sheet line that carries a picture, by its stable id (R6-13): `kind` 'skin' for the
 * top-panel print, 'logo' for a picture engraving. '' when the build has no such line.
 */
export function artPriceLine(build: Build, kind: 'skin' | 'logo'): string {
  try {
    return priceBuild(resolveBuild(build)).lines.find((l) => l.id === ART_PRICE_IDS[kind])?.label ?? '';
  } catch { return ''; }
}
