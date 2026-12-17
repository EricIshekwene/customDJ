import { BASE_KINDS } from '../core/defaults';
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
