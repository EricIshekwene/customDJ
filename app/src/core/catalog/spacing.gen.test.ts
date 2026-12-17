// @ts-nocheck
/** SPACING_MD=1 npx vitest run src/core/catalog/spacing.gen.test.ts  writes /tmp/fit/spacing-table.md (the table in SPACING.md) */
import { mkdirSync, writeFileSync } from 'node:fs';
import { describe, it } from 'vitest';
import { allModuleDefs } from '../registry';
import { loadCatalog } from './index';
import { SPACINGS } from './spacing';

loadCatalog();
const defs = () => allModuleDefs();
const base = (def) => Object.fromEntries(def.params.map((p) => [p.key, p.default]));
const size = (def, params) => {
  const l = def.layout(params, { base: 'controller', deck: 1, channel: 1 });
  return `${Math.round(l.w)} x ${Math.round(l.d)}`;
};

describe.runIf(process.env.SPACING_MD === '1')('table', () => {
  it('writes the footprint table', () => {
    const rows = ['| Part | Choice | roomy | standard | compact | tight |', '| --- | --- | --- | --- | --- | --- |'];
    for (const def of defs()) {
      const b = base(def);
      const line = (label, params) => `| \`${def.type}\` | ${label} | ${SPACINGS.map((s) => size(def, { ...params, spacing: s })).join(' | ')} |`;
      rows.push(line('default', b));
      const main = def.params.filter((p) => p.key !== 'spacing' && p.type === 'select' && (p.group === 'Size' || p.group === 'Layout' || ['size', 'count', 'layout', 'arrangement', 'travel', 'grid', 'bands', 'rows', 'cols'].includes(p.key)) && p.key !== 'function' && !(p.options ?? []).some((o) => o.value === 'custom' && false)).slice(0, 3);
      for (const p of main) for (const o of p.options ?? []) if (o.value !== p.default && o.value !== 'custom') rows.push(line(`${p.key} = ${o.value}`, { ...b, [p.key]: o.value }));
      const ranges = def.params.filter((p) => p.type === 'range' && ['rows', 'cols', 'count', 'size', 'travel', 'diameter', 'pitch'].includes(p.key)).slice(0, 3);
      for (const p of ranges) for (const v of [p.min, p.max]) if (v !== undefined && v !== p.default) rows.push(line(`${p.key} = ${v}`, { ...b, [p.key]: v }));
    }
    mkdirSync('/tmp/fit', { recursive: true });
    writeFileSync('/tmp/fit/spacing-table.md', `${rows.join('\n')}\n`);
  });
});
