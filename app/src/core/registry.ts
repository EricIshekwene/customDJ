import type { ModuleDef } from './types';

/** Module registry. The catalog registers every ModuleDef here at startup (see core/catalog/index.ts). */
const defs = new Map<string, ModuleDef>();

export function registerModules(list: ModuleDef[]): void {
  for (const d of list) defs.set(d.type, d);
}

export function getModuleDef(type: string): ModuleDef | undefined {
  return defs.get(type);
}

export function allModuleDefs(): ModuleDef[] {
  return [...defs.values()];
}

export function clearRegistry(): void {
  defs.clear();
}
