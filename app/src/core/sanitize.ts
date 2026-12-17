import { DEFAULT_LOOK, defaultChassis, defaultSystem, uid } from './defaults';
import type { BaseKind, Build, Engraving, Params, PlacedModule } from './types';

const BASES: BaseKind[] = ['controller', 'player', 'mixer'];
const FONTS: Engraving['font'][] = ['sans', 'mono', 'serif', 'script', 'stencil'];
const STYLES: Engraving['style'][] = ['engraved', 'printed', 'inlay'];

const isObj = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);
const num = (v: unknown, fallback: number): number => (typeof v === 'number' && Number.isFinite(v) ? v : fallback);
const str = (v: unknown, fallback: string): string => (typeof v === 'string' ? v : fallback);

/** Copy of `defaults` where every key present in `input` with the same kind of value (string, number, boolean, array) wins. */
function mergeOver<T extends object>(defaults: T, input: unknown): T {
  const out = { ...defaults } as Record<string, unknown>;
  if (!isObj(input)) return out as T;
  for (const key of Object.keys(out)) {
    const d = out[key];
    const v = input[key];
    if (v === undefined || v === null) continue;
    if (Array.isArray(d)) { if (Array.isArray(v)) out[key] = v.filter((x) => typeof x === 'string'); continue; }
    if (isObj(d)) continue; // nested objects are merged by the caller
    if (typeof v === typeof d && (typeof v !== 'number' || Number.isFinite(v))) out[key] = v;
  }
  return out as T;
}

function sanitizeParams(input: unknown): Params {
  const out: Params = {};
  if (!isObj(input)) return out;
  for (const [k, v] of Object.entries(input)) {
    if (typeof v === 'string' || typeof v === 'boolean' || (typeof v === 'number' && Number.isFinite(v))) out[k] = v;
  }
  return out;
}

function sanitizeModule(input: unknown): PlacedModule | null {
  if (!isObj(input) || typeof input.type !== 'string' || input.type === '') return null;
  const rot = input.rot === 90 || input.rot === 180 || input.rot === 270 ? input.rot : 0;
  const m: PlacedModule = {
    id: typeof input.id === 'string' && input.id ? input.id : uid('m'),
    type: input.type,
    x: num(input.x, 0),
    y: num(input.y, 0),
    rot,
    params: sanitizeParams(input.params),
  };
  if (typeof input.deck === 'number' && Number.isFinite(input.deck)) m.deck = input.deck;
  if (typeof input.channel === 'number' && Number.isFinite(input.channel)) m.channel = input.channel;
  if (typeof input.mirrored === 'boolean') m.mirrored = input.mirrored;
  return m;
}

function sanitizeEngraving(input: unknown, width: number): Engraving | null {
  if (!isObj(input) || typeof input.text !== 'string') return null;
  return {
    id: typeof input.id === 'string' && input.id ? input.id : uid('e'),
    text: input.text,
    x: num(input.x, width / 2),
    y: num(input.y, 14),
    size: num(input.size, 7),
    rot: num(input.rot, 0),
    font: FONTS.includes(input.font as Engraving['font']) ? (input.font as Engraving['font']) : 'sans',
    style: STYLES.includes(input.style as Engraving['style']) ? (input.style as Engraving['style']) : 'engraved',
    color: str(input.color, '#e9e9ee'),
    letterSpacing: num(input.letterSpacing, 0.12),
  };
}

/**
 * Turn anything (a stored build, a pasted file) into a Build that cannot crash the app, or null when it is not a build.
 * Accepted: an object with `schema: 1`, a known `base`, and arrays for `modules` and `engravings`.
 * Chassis, skin, look and system are merged over the defaults for that base; modules without a type are dropped.
 */
export function sanitizeBuild(input: unknown): Build | null {
  if (!isObj(input) || input.schema !== 1) return null;
  if (!BASES.includes(input.base as BaseKind)) return null;
  if (!Array.isArray(input.modules) || !Array.isArray(input.engravings)) return null;
  const base = input.base as BaseKind;
  const dc = defaultChassis(base);
  const chassis = mergeOver(dc, input.chassis);
  chassis.skin = mergeOver(dc.skin, isObj(input.chassis) ? input.chassis.skin : undefined);
  if (!(chassis.width > 0)) chassis.width = dc.width;
  if (!(chassis.depth > 0)) chassis.depth = dc.depth;
  if (!(chassis.height > 0)) chassis.height = dc.height;
  const seen = new Set<string>();
  const modules: PlacedModule[] = [];
  for (const raw of input.modules) {
    const m = sanitizeModule(raw);
    if (!m) continue;
    if (seen.has(m.id)) m.id = uid('m');
    seen.add(m.id);
    modules.push(m);
  }
  const engravings = input.engravings
    .map((e) => sanitizeEngraving(e, chassis.width))
    .filter((e): e is Engraving => e !== null);
  const build: Build = {
    schema: 1,
    id: typeof input.id === 'string' && input.id ? input.id : uid('build'),
    name: str(input.name, base === 'controller' ? 'My controller' : base === 'player' ? 'My player' : 'My mixer'),
    base,
    chassis,
    look: mergeOver(DEFAULT_LOOK, input.look),
    system: mergeOver(defaultSystem(base), input.system),
    modules,
    engravings,
  };
  if (typeof input.templateId === 'string') build.templateId = input.templateId;
  return build;
}
