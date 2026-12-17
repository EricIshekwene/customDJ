/**
 * Hand-laid reference units ("flagships") and the flat top-view picture used to compare a layout with a reference.
 * The file format is described in tools/library/flagships/FORMAT.md. Nothing here touches the DOM or the file system,
 * so the checker (tools/library/check-flagship.mjs), the converter and the tests all use the same code.
 */
import { loadCatalog } from '../catalog';
import { MAX_CHANNELS, MAX_DECKS, MAX_MODULES, SIZE_LIMITS, emptyBuild, uid } from '../defaults';
import { FADER_BODY, FADER_END, primExtent } from '../primitives';
import { getModuleDef } from '../registry';
import { resolveBuild } from '../resolve';
import type { BaseKind, Build, Chassis, Look, Params, PlacedModule, SystemSpec } from '../types';

/** one hand-placed part: x, y are mm from the top-left (back-left) corner of the faceplate to the part's top-left corner */
export interface FlagshipPart {
  type: string;
  deck?: number;
  channel?: number;
  params?: Params;
  x: number;
  y: number;
  rot?: 0 | 90 | 180 | 270;
  mirrored?: boolean;
  /** free text for the person laying the unit out; ignored by the pipeline */
  note?: string;
}

export interface FlagshipFile {
  /** the library id; must equal the file name without .json */
  id: string;
  /** optional: defaults to the library record's base */
  base?: BaseKind;
  body: Partial<Chassis> & { width: number; depth: number; height: number };
  look?: Partial<Look>;
  system?: Partial<SystemSpec>;
  parts: FlagshipPart[];
  /** where the layout came from (reference sheet, memory of the unit); ignored by the pipeline */
  notes?: string;
}

/** compact form of the parts in data.json: [type, params, x, y, rot, deck or channel (0 = none), mirrored 0/1] */
export type HandLaidSpec = [type: string, params: Params, x: number, y: number, rot: number, slot: number, mirrored: number];

const BASES: BaseKind[] = ['controller', 'player', 'mixer', 'turntable', 'addon'];
const MATERIALS = ['abs', 'polycarbonate', 'aluminum', 'steel'];
const FINISHES = ['matte', 'satin', 'gloss', 'brushed', 'anodized'];
const HEX = /^#[0-9a-fA-F]{6}$/;
const num = (v: unknown): v is number => typeof v === 'number' && Number.isFinite(v);

/** Every problem of a flagship file as plain sentences (empty = the file is well formed). Unknown params are reported too. */
export function validateFlagship(raw: unknown, expectedId?: string): string[] {
  loadCatalog();
  const out: string[] = [];
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) return ['the file is not a JSON object'];
  const f = raw as Partial<FlagshipFile> & Record<string, unknown>;
  if (typeof f.id !== 'string' || !f.id) out.push('"id" is missing');
  else if (expectedId && f.id !== expectedId) out.push(`"id" is "${f.id}" but the file is named ${expectedId}.json`);
  if (f.base !== undefined && !BASES.includes(f.base as BaseKind)) out.push(`"base" must be one of ${BASES.join(', ')}`);
  const body = f.body as Record<string, unknown> | undefined;
  if (!body || typeof body !== 'object') out.push('"body" is missing');
  else {
    for (const k of ['width', 'depth', 'height'] as const) {
      const v = body[k];
      if (!num(v)) out.push(`body.${k} must be a number of mm`);
      else if (v < SIZE_LIMITS[k][0] || v > SIZE_LIMITS[k][1]) out.push(`body.${k} ${v} is outside ${SIZE_LIMITS[k][0]} to ${SIZE_LIMITS[k][1]} mm`);
    }
    for (const k of ['material', 'faceMaterial']) if (body[k] !== undefined && !MATERIALS.includes(String(body[k]))) out.push(`body.${k} must be one of ${MATERIALS.join(', ')}`);
    for (const k of ['finish', 'faceFinish']) if (body[k] !== undefined && !FINISHES.includes(String(body[k]))) out.push(`body.${k} must be one of ${FINISHES.join(', ')}`);
    for (const k of ['color', 'faceColor', 'cheekColor']) if (body[k] !== undefined && !HEX.test(String(body[k]))) out.push(`body.${k} must be a colour like #1c1c1f`);
    if (body.corner !== undefined && (!num(body.corner) || body.corner < 0 || body.corner > 60)) out.push('body.corner must be 0 to 60 mm');
    if (body.sideCheeks !== undefined && !['none', 'wood', 'aluminum', 'color'].includes(String(body.sideCheeks))) out.push('body.sideCheeks must be none, wood, aluminum or color');
    if (body.tilt !== undefined && (!num(body.tilt) || body.tilt < 0 || body.tilt > 20)) out.push('body.tilt must be 0 to 20 degrees');
  }
  if (f.look !== undefined) {
    const look = f.look as Record<string, unknown>;
    for (const k of ['accent', 'capColor', 'buttonColor', 'padColor', 'legendColor']) if (look[k] !== undefined && !HEX.test(String(look[k]))) out.push(`look.${k} must be a colour like #ff5a1f`);
  }
  if (!Array.isArray(f.parts) || f.parts.length === 0) { out.push('"parts" must be a list with at least one part'); return out; }
  if (f.parts.length > MAX_MODULES) out.push(`${f.parts.length} parts: the most one build can carry is ${MAX_MODULES} (a bank counts as one)`);
  f.parts.forEach((p, i) => {
    const at = `parts[${i}]${p && typeof p.type === 'string' ? ` (${p.type})` : ''}`;
    if (!p || typeof p !== 'object') { out.push(`${at} is not an object`); return; }
    const def = typeof p.type === 'string' ? getModuleDef(p.type) : undefined;
    if (!def) { out.push(`${at}: unknown part type "${String(p.type)}" (see app/src/core/catalog/extra/READY.md)`); return; }
    if (!num(p.x) || !num(p.y)) out.push(`${at}: x and y must be numbers of mm`);
    if (p.rot !== undefined && ![0, 90, 180, 270].includes(p.rot)) out.push(`${at}: rot must be 0, 90, 180 or 270`);
    if (def.scope === 'deck' && !(num(p.deck) && Number.isInteger(p.deck) && p.deck >= 1 && p.deck <= MAX_DECKS)) out.push(`${at}: a deck part needs "deck" 1 to ${MAX_DECKS}`);
    if (def.scope === 'channel' && !(num(p.channel) && Number.isInteger(p.channel) && p.channel >= 1 && p.channel <= MAX_CHANNELS)) out.push(`${at}: a channel part needs "channel" 1 to ${MAX_CHANNELS}`);
    if (p.params !== undefined && (typeof p.params !== 'object' || Array.isArray(p.params) || p.params === null)) { out.push(`${at}: params must be an object`); return; }
    for (const [k, v] of Object.entries(p.params ?? {})) {
      const pd = def.params.find((d) => d.key === k);
      if (!pd) { out.push(`${at}: no param "${k}" (has: ${def.params.map((d) => d.key).join(', ')})`); continue; }
      const opts = (pd as { options?: Array<{ value: string }> }).options;
      const open = def.type === 'pads' && k === 'grid';
      if (pd.type === 'select' && opts && !open && !opts.some((o) => o.value === v)) out.push(`${at}: ${k} "${String(v)}" is not one of ${opts.map((o) => o.value).join(', ')}`);
      if (pd.type === 'range') {
        const r = pd as { min?: number; max?: number };
        if (!num(v)) out.push(`${at}: ${k} must be a number`);
        else if ((r.min !== undefined && v < r.min) || (r.max !== undefined && v > r.max)) out.push(`${at}: ${k} ${v} is outside ${r.min} to ${r.max}`);
      }
      if (pd.type === 'toggle' && typeof v !== 'boolean') out.push(`${at}: ${k} must be true or false`);
      if (pd.type === 'color' && v !== '' && !HEX.test(String(v))) out.push(`${at}: ${k} must be a colour like #ff5a1f or ""`);
    }
  });
  return out;
}

export function toHandLaid(parts: FlagshipPart[]): HandLaidSpec[] {
  return parts.map((p) => [p.type, p.params ?? {}, Math.round(p.x * 10) / 10, Math.round(p.y * 10) / 10, p.rot ?? 0, p.deck ?? p.channel ?? 0, p.mirrored ? 1 : 0]);
}

/** PlacedModules from the compact hand-laid list: positions are kept exactly, nothing is arranged */
export function handLaidModules(list: HandLaidSpec[]): { modules: PlacedModule[]; unknown: string[] } {
  loadCatalog();
  const modules: PlacedModule[] = [];
  const unknown: string[] = [];
  for (const [type, params, x, y, rot, slot, mirrored] of list) {
    const def = getModuleDef(type);
    if (!def) { if (!unknown.includes(type)) unknown.push(type); continue; }
    modules.push({
      id: uid('m'), type, x, y, rot: ([0, 90, 180, 270].includes(rot) ? rot : 0) as PlacedModule['rot'],
      ...(def.scope === 'deck' ? { deck: slot || 1 } : {}),
      ...(def.scope === 'channel' ? { channel: slot || 1 } : {}),
      ...(mirrored ? { mirrored: true } : {}),
      params: { ...params },
    });
  }
  return { modules, unknown };
}

/** A Build straight from a flagship file: the given body and positions, no auto-arrange, no fixes. */
export function flagshipToBuild(f: FlagshipFile, ref?: { base: BaseKind; brand: string; model: string }): Build {
  loadCatalog();
  const b = emptyBuild(f.base ?? ref?.base ?? 'controller');
  b.name = ref ? `${ref.model} style` : `${f.id} style`;
  b.chassis = { ...b.chassis, ...f.body };
  b.chassis.skin = { ...b.chassis.skin, ...(f.body.skin ?? {}), colorA: f.body.skin?.colorA ?? b.chassis.faceColor };
  b.look = { ...b.look, ...(f.look ?? {}) };
  b.system = { ...b.system, ...(f.system ?? {}) };
  b.modules = handLaidModules(toHandLaid(f.parts)).modules;
  if (ref) b.inspiredBy = { id: f.id, brand: ref.brand, model: ref.model, approximate: false };
  return b;
}

/* ------------------------------------------------------------------ */
/* layout problems                                                      */
/* ------------------------------------------------------------------ */

export interface LayoutProblems {
  /** pairs of part footprints that overlap, with the size of the shared area in mm */
  overlaps: Array<{ a: number; b: number; aType: string; bType: string; w: number; h: number }>;
  /** parts that stick out of the faceplate, with how far on each side in mm */
  outside: Array<{ index: number; type: string; left: number; right: number; back: number; front: number }>;
}

const r1 = (v: number): number => Math.round(v * 10) / 10;

export function layoutProblems(build: Build): LayoutProblems {
  const r = resolveBuild(build);
  const { width, depth } = build.chassis;
  const eps = 0.01;
  const overlaps: LayoutProblems['overlaps'] = [];
  const outside: LayoutProblems['outside'] = [];
  const name = (i: number): string => {
    const p = r.modules[i].placed;
    return `${p.type}${p.deck ? ` d${p.deck}` : ''}${p.channel ? ` ch${p.channel}` : ''}`;
  };
  for (let i = 0; i < r.modules.length; i++) {
    const a = r.modules[i].bounds;
    const o = { left: Math.max(0, -a.x), right: Math.max(0, a.x + a.w - width), back: Math.max(0, -a.y), front: Math.max(0, a.y + a.h - depth) };
    if (o.left > eps || o.right > eps || o.back > eps || o.front > eps) outside.push({ index: i, type: name(i), left: r1(o.left), right: r1(o.right), back: r1(o.back), front: r1(o.front) });
    for (let j = i + 1; j < r.modules.length; j++) {
      const c = r.modules[j].bounds;
      const w = Math.min(a.x + a.w, c.x + c.w) - Math.max(a.x, c.x);
      const h = Math.min(a.y + a.h, c.y + c.h) - Math.max(a.y, c.y);
      if (w > eps && h > eps) overlaps.push({ a: i, b: j, aType: name(i), bType: name(j), w: r1(w), h: r1(h) });
    }
  }
  return { overlaps, outside };
}

/* ------------------------------------------------------------------ */
/* flat top view                                                        */
/* ------------------------------------------------------------------ */

const esc = (s: string): string => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const DECK_TINT = ['#8a8a93', '#2f7de1', '#e1672f', '#2fae6b', '#b44fd0', '#c9a51c', '#d04f7a'];

/**
 * A flat picture of the build seen from above, 1 SVG unit = 1 mm, drawn from the resolved primitives (their real
 * sizes) with each part's footprint outlined and named. Back of the unit is at the top, like every reference top view.
 */
export function topViewSvg(build: Build, title = build.name, pxPerMm = 2): string {
  const r = resolveBuild(build);
  const c = build.chassis;
  const pad = 26; const top = 34;
  const W = c.width + pad * 2; const H = c.depth + top + pad;
  const problems = layoutProblems(build);
  const bad = new Set<number>([...problems.outside.map((o) => o.index), ...problems.overlaps.flatMap((o) => [o.a, o.b])]);
  const s: string[] = [];
  s.push(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-pad} ${-top} ${W} ${H}" width="${Math.round(W * pxPerMm)}" height="${Math.round(H * pxPerMm)}" font-family="Helvetica, Arial, sans-serif">`);
  s.push(`<rect x="${-pad}" y="${-top}" width="${W}" height="${H}" fill="#ffffff"/>`);
  s.push(`<text x="0" y="${-top + 11}" font-size="9" font-weight="bold" fill="#111">${esc(title)}</text>`);
  s.push(`<text x="0" y="${-top + 21}" font-size="6.5" fill="#444">${c.width} x ${c.depth} mm body, ${c.height} mm shell. ${r.modules.length} parts. Back edge at the top. Grid 50 mm. Outlines are part footprints.</text>`);
  // body
  s.push(`<rect x="0" y="0" width="${c.width}" height="${c.depth}" rx="${c.corner}" fill="${esc(c.faceColor)}" stroke="#000" stroke-width="0.8"/>`);
  // rulers and grid
  for (let x = 0; x <= c.width; x += 50) {
    s.push(`<line x1="${x}" y1="0" x2="${x}" y2="${c.depth}" stroke="#ffffff" stroke-opacity="0.13" stroke-width="0.3"/>`);
    s.push(`<line x1="${x}" y1="-3" x2="${x}" y2="0" stroke="#333" stroke-width="0.4"/><text x="${x}" y="-4.5" font-size="5" fill="#333" text-anchor="middle">${x}</text>`);
  }
  for (let y = 0; y <= c.depth; y += 50) {
    s.push(`<line x1="0" y1="${y}" x2="${c.width}" y2="${y}" stroke="#ffffff" stroke-opacity="0.13" stroke-width="0.3"/>`);
    s.push(`<line x1="-3" y1="${y}" x2="0" y2="${y}" stroke="#333" stroke-width="0.4"/><text x="-4.5" y="${y + 1.8}" font-size="5" fill="#333" text-anchor="end">${y}</text>`);
  }
  // controls
  const ink = '#d7d7dc'; const dark = '#0c0c0e';
  for (const rp of r.primitives) {
    const p = rp.prim;
    if (p.kind === 'label') continue;
    const e = primExtent(p);
    const g = (inner: string): void => { s.push(`<g transform="translate(${r1(rp.fx)} ${r1(rp.fy)}) rotate(${rp.frot})">${inner}</g>`); };
    const box = (w: number, h: number, fill: string, rx = 1, extra = ''): string => `<rect x="${r1(-w / 2)}" y="${r1(-h / 2)}" width="${r1(w)}" height="${r1(h)}" rx="${rx}" fill="${fill}" stroke="${ink}" stroke-width="0.35" ${extra}/>`;
    switch (p.kind) {
      case 'jog': {
        const rad = p.diameter / 2;
        const ring = p.ring !== 'none' ? `<circle r="${r1(rad + 2)}" fill="none" stroke="${esc(p.ringColor || build.look.accent)}" stroke-width="1.2"/>` : '';
        const centre = p.center === 'lcd' ? `<circle r="${r1(rad * 0.36)}" fill="#12324a" stroke="${ink}" stroke-width="0.3"/>` : p.record ? `<circle r="${r1(Math.min(50, rad * 0.33))}" fill="${esc(p.labelColor || '#555')}"/><circle r="${r1((p.spindle ?? 7) / 2)}" fill="${ink}"/>` : `<circle r="${r1(rad * 0.12)}" fill="${ink}" fill-opacity="0.5"/>`;
        g(`${ring}<circle r="${r1(rad)}" fill="${esc(p.color || '#2b2b30')}" stroke="${ink}" stroke-width="0.5"/><circle r="${r1(rad * 0.82)}" fill="none" stroke="${ink}" stroke-opacity="0.45" stroke-width="0.3"/>${centre}`);
        break;
      }
      case 'knob': case 'encoder':
        g(`<circle r="${r1(p.diameter / 2)}" fill="${esc((p.kind === 'knob' && p.color) || build.look.capColor)}" stroke="${ink}" stroke-width="0.35"/><line x1="0" y1="0" x2="0" y2="${r1(-p.diameter / 2)}" stroke="${ink}" stroke-width="0.5"/>${p.kind === 'encoder' ? `<circle r="${r1(p.diameter / 4)}" fill="none" stroke="${ink}" stroke-width="0.3"/>` : ''}`);
        break;
      case 'fader': {
        const len = p.travel + FADER_END * 2;
        const v = p.orientation === 'vertical';
        g(`${v ? box(4, len, dark, 2) : box(len, 4, dark, 2)}${v ? box(FADER_BODY - 2, 9, '#4a4a52', 1) : box(9, FADER_BODY - 2, '#4a4a52', 1)}`);
        break;
      }
      case 'pad': g(box(p.size, p.size, esc(p.color || build.look.padColor), 2)); break;
      case 'button': g(p.shape === 'round' ? `<ellipse rx="${r1(p.w / 2)}" ry="${r1(p.h / 2)}" fill="${esc(p.color && p.lit ? p.color : build.look.buttonColor)}" stroke="${ink}" stroke-width="0.35"/>` : box(p.w, p.h, esc(build.look.buttonColor), p.shape === 'pill' ? Math.min(p.w, p.h) / 2 : 1)); break;
      case 'screen': g(`${box(e.w, e.h, dark, 1.5)}${box(p.w, p.h, '#12324a', 0.5)}`); break;
      case 'meter': g(box(p.w, p.h, '#16361f', 0.5)); break;
      case 'touchstrip': g(box(e.w, e.h, '#30303a', 2)); break;
      case 'switch': g(box(p.w, p.h, '#3a3a42', 1)); break;
      case 'xypad': g(box(p.w, p.h, '#1d2b3a', 2)); break;
      case 'tonearm':
        g(`<circle r="${r1(p.baseDiameter / 2)}" fill="#55555c" stroke="${ink}" stroke-width="0.4"/><line x1="0" y1="${r1(p.baseDiameter * 0.6)}" x2="0" y2="${r1(-p.length)}" stroke="${ink}" stroke-width="2.2" stroke-linecap="round"/><rect x="-4" y="${r1(-p.length - 9)}" width="8" height="12" fill="#55555c" stroke="${ink}" stroke-width="0.3"/>`);
        break;
      default: break;
    }
  }
  // footprints with names
  r.modules.forEach((m, i) => {
    const b = m.bounds;
    const tint = bad.has(i) ? '#ff2d2d' : DECK_TINT[(m.placed.deck ?? 0) % DECK_TINT.length];
    const tag = `${i} ${m.placed.type}${m.placed.deck ? ` d${m.placed.deck}` : ''}${m.placed.channel ? ` ch${m.placed.channel}` : ''}`;
    s.push(`<rect x="${r1(b.x)}" y="${r1(b.y)}" width="${r1(b.w)}" height="${r1(b.h)}" fill="${bad.has(i) ? '#ff2d2d' : 'none'}" fill-opacity="0.18" stroke="${tint}" stroke-width="${bad.has(i) ? 0.9 : 0.5}" stroke-dasharray="${bad.has(i) ? 'none' : '2 1.2'}"/>`);
    const fs = Math.max(3, Math.min(4.6, (b.w - 2) / (tag.length * 0.52)));
    s.push(`<text x="${r1(b.x + 1.2)}" y="${r1(b.y + fs + 0.4)}" font-size="${r1(fs)}" fill="#ffe14d" stroke="#000" stroke-width="0.6" paint-order="stroke">${esc(tag)}</text>`);
  });
  s.push('</svg>');
  return s.join('\n');
}
