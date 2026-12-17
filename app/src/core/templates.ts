import { emptyBuild, uid } from './defaults';
import { fixtureModules } from './dev/fixture';
import type { BaseKind, Build } from './types';

export interface TemplateInfo {
  id: string;
  base: BaseKind;
  name: string;
  blurb: string;
}

// PLACEHOLDER — real templates are written once the catalog lands.
export const TEMPLATES: TemplateInfo[] = [
  { id: 'fixture', base: 'controller', name: 'Dev fixture', blurb: 'Every primitive kind, for development.' },
];

export function buildFromTemplate(base: BaseKind, _templateId?: string): Build {
  const b = emptyBuild(base);
  b.modules = fixtureModules().map((m) => ({ ...m, id: uid('m') }));
  b.chassis.width = 700; b.chassis.depth = 380;
  return b;
}
