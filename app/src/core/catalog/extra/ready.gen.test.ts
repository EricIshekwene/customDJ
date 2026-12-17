// @ts-nocheck
/** READY_MD=1 npx vitest run src/core/catalog/extra/ready.gen.test.ts  rewrites the "Every part in the catalog" section of READY.md from the live registry */
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, it } from 'vitest';
import { allModuleDefs } from '../../registry';
import { partPrice } from '../../pricing/partPrice';
import { fillParams } from '../../resolve';
import { getModuleDef } from '../../registry';
import { loadCatalog } from '../index';
import { applySpacing, asSpacing } from '../spacing';

loadCatalog();
const file = join(dirname(fileURLToPath(import.meta.url)), 'READY.md');
const MARK = '## Every part in the catalog';

function paramRow(p, def) {
  const only = p.visibleIf ? ` Only used when \`${p.visibleIf.key}\` is ${p.visibleIf.in.map((v) => `\`${v}\``).join(' or ')}.` : '';
  const help = p.help ? ` ${p.help}` : '';
  let what = '';
  if (p.type === 'select') what = (p.options ?? []).map((o) => `\`${o.value}\` ${o.label}${o.hint ? ` (${o.hint})` : ''}`).join('; ') + (help ? `.${help}` : '');
  else if (p.type === 'range') what = `${p.min} to ${p.max}${p.unit ? ` ${p.unit}` : ''}, step ${p.step}.${help}`;
  else if (p.type === 'toggle') what = `true / false.${help}`;
  else if (p.type === 'color') what = `css hex, or empty to follow the build colours.${help}`;
  else what = `free text.${help}`;
  const d = p.default === '' ? "''" : String(p.default);
  return `| \`${p.key}\` | ${p.type} | \`${d}\` | ${(what + only).replace(/\|/g, '/')} |`;
}

describe.runIf(process.env.READY_MD === '1')('READY.md', () => {
  it('rewrites the part tables', () => {
    const out = [MARK, '', 'Generated from the live registry (`READY_MD=1 npx vitest run src/core/catalog/extra/ready.gen.test.ts`), so keys, values and', 'defaults are exact. Every part also has `spacing` (last row of each table).', ''];
    for (const def of allModuleDefs()) {
      const base = Object.fromEntries(def.params.map((p) => [p.key, p.default]));
      const l = def.layout(base, { base: 'controller', deck: 1, channel: 1 });
      const scope = def.scope === 'deck' ? '**deck** (set `deck`)' : def.scope === 'channel' ? '**channel** (set `channel`)' : '**global**';
      const count = def.unique ? `one per ${def.scope === 'global' ? 'build' : def.scope}` : 'any number';
      const faces = def.faces ? ` · faces: ${def.faces.join(', ')}` : '';
      out.push(`### \`${def.type}\` (${def.name})`, '',
        `scope: ${scope} · ${count} · default footprint ${Math.round(l.w)} x ${Math.round(l.d)} mm · gives: ${l.provides.join(', ') || 'nothing by default'}${faces}`, '',
        def.blurb, '', '| param | type | default | allowed values and what they stand for |', '|---|---|---|---|',
        ...def.params.map((p) => paramRow(p, def)), '');
    }
    const text = readFileSync(file, 'utf8');
    const at = text.indexOf(MARK);
    if (at < 0) throw new Error('marker not found');
    writeFileSync(file, `${text.slice(0, at)}${out.join('\n')}`);
  });
});

/** READY_SIZES=1: footprints, primitive counts and prices of the round 7 recipes quoted in READY.md and SPACING.md, to /tmp/sizes.txt */
describe.runIf(process.env.READY_SIZES === '1')('sizes', () => {
  it('writes them', () => {
    const out = [];
    const sz = (type, params) => {
      const d = getModuleDef(type);
      const l = d.layout(fillParams(d, params), { base: 'controller', deck: 1, channel: 1 });
      out.push(`${type} ${JSON.stringify(params)}: ${l.w} x ${l.d} prims ${l.primitives.length} $${partPrice(type, params)}`);
    };
    sz('knob-bank', { rows: 8, cols: 16, size: 'custom', knobMm: 55, gap: 40 });
    sz('encoder-bank', { rows: 8, cols: 16, size: 'custom', knobMm: 60, gap: 40 });
    sz('fader-bank', { count: 16, pitch: 60, orientation: 'horizontal' });
    sz('channel-strip', { knobSize: 'pocket', width: '28', travel: 'custom', travelMm: 20, spacing: 'tight' });
    sz('channel-strip', {});
    for (const [t, p] of [['mic', { layout: 'row' }], ['headphones', {}], ['single-knob', {}], ['single-button', {}], ['single-switch', {}], ['media-slot', {}], ['text-display', {}]]) sz(t, { ...p, spacing: 'tight' });
    sz('knob-bank', { role: 'eq', rows: 4, cols: 4, tickRing: true, legends: 'jobs', spacing: 'compact' });
    sz('knob-bank', { role: 'eq', rows: 4, cols: 4, tickRing: true, gap: 8, rowGap: 6 });
    sz('encoder-bank', { cols: 4, ring: 'blue', size: 'large' });
    sz('fader-bank', { role: 'channel-faders', count: 4, pitch: 34, travel: '60' });
    sz('pads', { led: 'rainbow', modeRow: '4', modeStyle: 'backlit', spacing: 'compact' });
    sz('transport', { style: 'square-stack' });
    sz('transport', { style: 'single-start' });
    sz('jog', { size: '7in', motorized: true, rim: 'strobe', slipmat: 'grey', center: 'screen-round' });
    sz('fx-paddles', { display: true });
    sz('text-display', { lines: '2' });
    for (const t of ['media-slot', 'headphones', 'single-knob']) sz(t, {});
    sz('single-meter', { style: 'needle' }); sz('single-switch', { style: 'joystick' }); sz('tonearm', { length: '150' });
    writeFileSync('/tmp/sizes.txt', out.join('\n'));
  });
});

/** READY_BASE=1: the default layout of every older part against /tmp/old-base.json (dumped from the review 4 tree); differences to /tmp/base-diff.txt */
describe.runIf(process.env.READY_BASE === '1')('defaults did not move', () => {
  it('compares', () => {
    const old = JSON.parse(readFileSync('/tmp/old-base.json', 'utf8')).layouts;
    const diff = [];
    for (const d of allModuleDefs()) {
      if (!old[d.type]) continue;
      const params = Object.fromEntries(d.params.map((p) => [p.key, p.default]));
      const now = JSON.parse(JSON.stringify(d.layout(params, { base: 'controller', deck: 1, channel: 1 })));
      if (JSON.stringify(now) !== JSON.stringify(old[d.type])) diff.push(d.type);
    }
    writeFileSync('/tmp/base-diff.txt', `compared ${Object.keys(old).length} parts; different: ${diff.join(', ') || 'none'}\n`);
  });
});

/** READY_LIB=1: every [type, params] pair in the library data, laid out by this catalog and by the review 4 tree (/tmp/review4); differences to /tmp/lib-diff.txt */
describe.runIf(process.env.READY_LIB === '1')('library parts did not move', () => {
  it('compares', async () => {
    const oldCat = await import('/tmp/review4/src/app/src/core/catalog');
    const oldReg = await import('/tmp/review4/src/app/src/core/registry');
    oldCat.loadCatalog();
    const data = JSON.parse(readFileSync(join(dirname(fileURLToPath(import.meta.url)), '../../library/data.json'), 'utf8'));
    const seen = new Map();
    const walk = (v, sp) => {
      if (Array.isArray(v)) {
        if (typeof v[0] === 'string' && v[1] && typeof v[1] === 'object' && !Array.isArray(v[1]) && getModuleDef(v[0])) seen.set(`${v[0]}|${JSON.stringify(v[1])}|${sp}`, [v[0], v[1], sp]);
        for (const x of v) walk(x, sp);
      } else if (v && typeof v === 'object') { const s = v.x?.sp ?? v.sp ?? sp; for (const k of Object.keys(v)) walk(v[k], s); }
    };
    walk(data, 'standard');
    const diff = [];
    for (const [type, params, sp] of seen.values()) {
      const od = oldReg.getModuleDef(type);
      if (!od) continue;
      const nd = getModuleDef(type);
      // the review 4 tree is older than `spacing`: lay it out plain and squeeze it with today's applySpacing
      const plain = od.layout({ ...Object.fromEntries(od.params.map((p) => [p.key, p.default])), ...params }, { base: 'controller', deck: 1, channel: 1 });
      const a = applySpacing(plain, asSpacing(params.spacing ?? sp));
      const b = nd.layout({ ...Object.fromEntries(nd.params.map((p) => [p.key, p.default])), ...params, spacing: params.spacing ?? sp }, { base: 'controller', deck: 1, channel: 1 });
      // settings the old tree did not know (renamed in round 6) cannot be compared
      if ('knobGap' in params || 'pitch' in params || (type === 'channel-strip' && 'spacing' in params)) continue;
      if (a.w !== b.w || a.d !== b.d || a.primitives.length !== b.primitives.length || a.primitives.some((q, i) => q.x !== b.primitives[i].x || q.y !== b.primitives[i].y || q.id !== b.primitives[i].id)) diff.push(`${type} ${JSON.stringify(params)} ${sp}: ${a.w} x ${a.d} -> ${b.w} x ${b.d}`);
    }
    writeFileSync('/tmp/lib-diff.txt', `compared ${seen.size} part settings from the library; different: ${diff.length}\n${diff.slice(0, 40).join('\n')}\n`);
  });
});
