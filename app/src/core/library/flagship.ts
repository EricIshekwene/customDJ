/**
 * Hand-laid reference units ("flagships") and the flat top-view picture used to compare a layout with a reference.
 * The file format is described in tools/library/flagships/FORMAT.md. Nothing here touches the DOM or the file system,
 * so the checker (tools/library/check-flagship.mjs), the converter and the tests all use the same code.
 */
import { loadCatalog } from '../catalog';
import { END_CAPS, FEET, MAX_CHANNELS, MAX_DECKS, MAX_MODULES, MAX_SECTIONS, SIZE_LIMITS, emptyBuild, faceAllowed, sectionsOf, uid, wallSize } from '../defaults';
import { FADER_BODY, FADER_END, primExtent } from '../primitives';
import { getModuleDef } from '../registry';
import { resolveBuild } from '../resolve';
import { controlsCollide } from '../rules/fit';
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
  /**
   * which surface the part sits on (default 'top'). On 'front' and 'rear': x = mm from the body's left edge as the DJ
   * sees it, y = mm down from the top edge of that wall (core/BODY.md). Only parts whose catalog entry allows the wall.
   */
  face?: 'top' | 'front' | 'rear';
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

/**
 * compact form of the parts in data.json: [type, params, x, y, rot, deck or channel (0 = none), mirrored 0/1,
 * face (absent or 0 = top, 1 = front wall, 2 = rear wall)]
 */
export type HandLaidSpec = [type: string, params: Params, x: number, y: number, rot: number, slot: number, mirrored: number, face?: number];

const FACES = ['top', 'front', 'rear'] as const;
/** the face of a hand-laid part as the number stored in data.json */
export const faceCode = (face: unknown): number => Math.max(0, FACES.indexOf(face as (typeof FACES)[number]));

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
    if (body.endCaps !== undefined && !(END_CAPS as readonly string[]).includes(String(body.endCaps))) out.push(`body.endCaps must be one of ${END_CAPS.join(', ')}`);
    if (body.feet !== undefined && !(FEET as readonly string[]).includes(String(body.feet))) out.push(`body.feet must be one of ${FEET.join(', ')}`);
    if (body.feetHeight !== undefined && (!num(body.feetHeight) || body.feetHeight < 0 || body.feetHeight > 30)) out.push('body.feetHeight must be 0 to 30 mm');
    if (body.sections !== undefined) {
      if (!Array.isArray(body.sections)) out.push('body.sections must be a list of panels');
      else {
        if (body.sections.length > MAX_SECTIONS) out.push(`body.sections: at most ${MAX_SECTIONS} panels`);
        (body.sections as Array<Record<string, unknown>>).forEach((sec, i) => {
          const at = `body.sections[${i}]`;
          if (!sec || typeof sec !== 'object') { out.push(`${at} is not an object`); return; }
          if (typeof sec.id !== 'string' || !sec.id) out.push(`${at}: "id" is missing`);
          if (!num(sec.x) || !num(sec.y) || !num(sec.w) || !num(sec.h) || sec.w <= 0 || sec.h <= 0) out.push(`${at}: x, y, w, h must be numbers of mm (w and h above 0)`);
          if (sec.drop !== undefined && (!num(sec.drop) || sec.drop < -20 || sec.drop > 20)) out.push(`${at}: drop must be -20 to 20 mm`);
          if (sec.color !== undefined && !HEX.test(String(sec.color))) out.push(`${at}: color must be a colour like #1c1c1f`);
          if (sec.finish !== undefined && !FINISHES.includes(String(sec.finish))) out.push(`${at}: finish must be one of ${FINISHES.join(', ')}`);
        });
      }
    }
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
    if (p.face !== undefined && !(FACES as readonly string[]).includes(String(p.face))) out.push(`${at}: face must be top, front or rear`);
    else if (p.face && p.face !== 'top') {
      if (!faceAllowed(def, p.face)) out.push(`${at}: this part cannot sit on the ${p.face} wall (allowed: ${((def as { faces?: string[] }).faces ?? ['top']).join(', ')})`);
      if (p.rot) out.push(`${at}: a part on a wall has rot 0`);
    }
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
  return parts.map((p) => {
    const spec: HandLaidSpec = [p.type, p.params ?? {}, Math.round(p.x * 10) / 10, Math.round(p.y * 10) / 10, p.rot ?? 0, p.deck ?? p.channel ?? 0, p.mirrored ? 1 : 0];
    const face = faceCode(p.face);
    if (face) spec.push(face);
    return spec;
  });
}

/**
 * Where a global part's slot goes (round 14, LIB13): a single control doing a deck job (SYNC, SHIFT, LOAD, a needle
 * strip) keeps its deck, one doing a mixer-channel job (EQ, filter, a channel meter) its channel, so resolve and Play
 * count it there (the deck 2 SYNC of a hand-laid unit used to count for deck 1). Other global parts keep neither.
 */
function slotOf(def: NonNullable<ReturnType<typeof getModuleDef>>, params: Params, slot: number): Partial<PlacedModule> {
  if (!(slot > 0)) return {};
  let caps: readonly string[] = [];
  try { caps = def.layout(params, { base: 'controller', deck: slot, channel: slot }).provides; } catch { return {}; }
  if (caps.some((c) => c.startsWith('deck.'))) return { deck: slot };
  if (caps.some((c) => c.startsWith('mix.'))) return { channel: slot };
  return {};
}

/** PlacedModules from the compact hand-laid list: positions are kept exactly, nothing is arranged */
export function handLaidModules(list: HandLaidSpec[]): { modules: PlacedModule[]; unknown: string[] } {
  loadCatalog();
  const modules: PlacedModule[] = [];
  const unknown: string[] = [];
  for (const [type, params, x, y, rot, slot, mirrored, faceNo] of list) {
    const def = getModuleDef(type);
    if (!def) { if (!unknown.includes(type)) unknown.push(type); continue; }
    const face = FACES[faceNo ?? 0] ?? 'top';
    const onWall = face !== 'top' && faceAllowed(def, face);
    modules.push({
      id: uid('m'), type, x, y, rot: (!onWall && [0, 90, 180, 270].includes(rot) ? rot : 0) as PlacedModule['rot'],
      ...(onWall ? { face } : {}),
      ...(def.scope === 'deck' ? { deck: slot || 1 } : {}),
      ...(def.scope === 'channel' ? { channel: slot || 1 } : {}),
      ...(def.scope === 'global' ? slotOf(def, params, slot) : {}),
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
  /** pairs of parts whose CONTROLS collide (same face), with the size of the area their footprints share in mm */
  overlaps: Array<{ a: number; b: number; aType: string; bType: string; w: number; h: number }>;
  /** parts that stick out of the faceplate (or of their wall), with how far on each side in mm */
  outside: Array<{ index: number; type: string; left: number; right: number; back: number; front: number }>;
  /** pairs whose footprint rectangles overlap while their controls stay clear (a key tucked beside a round platter): allowed */
  tucked: Array<{ a: number; b: number; aType: string; bType: string; w: number; h: number }>;
}

const r1 = (v: number): number => Math.round(v * 10) / 10;

/**
 * Overlaps and parts outside the body of a hand-laid layout. Two parts overlap when their CONTROLS collide: the test
 * is the engine's own `controlsCollide` (core/rules/fit, real control footprints, circles for round controls, with
 * 1 mm between them), so keys can tuck into the corners around a round platter as on real gear. Parts on a wall are
 * compared with the other parts of that wall only, and must stay inside the wall's usable band (`wallSize`).
 */
export function layoutProblems(build: Build): LayoutProblems {
  const r = resolveBuild(build);
  const { width, depth } = build.chassis;
  const eps = 0.01;
  const overlaps: LayoutProblems['overlaps'] = [];
  const tucked: LayoutProblems['tucked'] = [];
  const outside: LayoutProblems['outside'] = [];
  const name = (i: number): string => {
    const p = r.modules[i].placed;
    return `${p.type}${p.deck ? ` d${p.deck}` : ''}${p.channel ? ` ch${p.channel}` : ''}${r.modules[i].face && r.modules[i].face !== 'top' ? ` (${r.modules[i].face})` : ''}`;
  };
  for (let i = 0; i < r.modules.length; i++) {
    const a = r.modules[i].bounds;
    const face = r.modules[i].face ?? 'top';
    let o: { left: number; right: number; back: number; front: number };
    if (face === 'top') o = { left: Math.max(0, -a.x), right: Math.max(0, a.x + a.w - width), back: Math.max(0, -a.y), front: Math.max(0, a.y + a.h - depth) };
    else {
      // a wall: "back" = above the wall's usable band, "front" = below it
      const wall = wallSize(build.chassis, face);
      o = { left: Math.max(0, wall.x0 - a.x), right: Math.max(0, a.x + a.w - (wall.x0 + wall.width)), back: Math.max(0, wall.y0 - a.y), front: Math.max(0, a.y + a.h - (wall.y0 + wall.height)) };
    }
    if (o.left > eps || o.right > eps || o.back > eps || o.front > eps) outside.push({ index: i, type: name(i), left: r1(o.left), right: r1(o.right), back: r1(o.back), front: r1(o.front) });
    for (let j = i + 1; j < r.modules.length; j++) {
      if ((r.modules[j].face ?? 'top') !== face) continue;
      const c = r.modules[j].bounds;
      const w = Math.min(a.x + a.w, c.x + c.w) - Math.max(a.x, c.x);
      const h = Math.min(a.y + a.h, c.y + c.h) - Math.max(a.y, c.y);
      if (!(w > eps && h > eps)) continue;
      const row = { a: i, b: j, aType: name(i), bType: name(j), w: r1(w), h: r1(h) };
      // on a wall every part is a flat rectangle: any shared area is a collision
      if (face !== 'top' || controlsCollide(r.modules[i], r.modules[j])) overlaps.push(row); else tucked.push(row);
    }
  }
  return { overlaps, outside, tucked };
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
  // parts on the front wall are drawn on a strip under the faceplate (the wall folded down toward the viewer)
  const frontParts = r.modules.filter((m) => m.face === 'front');
  const wallH = frontParts.length ? wallSize(c, 'front').fullHeight : 0;
  const wallY = c.depth + 12;
  const W = c.width + pad * 2; const H = c.depth + top + pad + (wallH ? wallH + 12 : 0);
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
  // panels (chassis.sections): a seam along every border; a recessed or raised panel says by how much
  for (const sec of sectionsOf(c)) {
    s.push(`<rect x="${r1(sec.x)}" y="${r1(sec.y)}" width="${r1(sec.w)}" height="${r1(sec.h)}" fill="${sec.color ? esc(sec.color) : 'none'}" stroke="#000" stroke-width="0.9"/>`);
    if (sec.drop) s.push(`<text x="${r1(sec.x + sec.w - 1.5)}" y="${r1(sec.y + sec.h - 1.8)}" font-size="4" fill="#9aa0aa" text-anchor="end">${sec.drop > 0 ? 'recessed' : 'raised'} ${Math.abs(sec.drop)} mm</text>`);
  }
  if (wallH) {
    s.push(`<rect x="0" y="${wallY}" width="${c.width}" height="${r1(wallH)}" fill="${esc(c.color)}" stroke="#000" stroke-width="0.8"/>`);
    s.push(`<text x="0" y="${wallY - 2}" font-size="5" fill="#333">Front wall (folded down): ${frontParts.length} parts</text>`);
  }
  // controls
  const ink = '#d7d7dc'; const dark = '#0c0c0e';
  for (const rp of r.primitives) {
    const p = rp.prim;
    if (p.kind === 'label') continue;
    const pface = (p as { face?: string }).face ?? 'top';
    if (pface === 'rear') continue;
    const oy = pface === 'front' ? wallY : 0;
    const e = primExtent(p);
    const g = (inner: string): void => { s.push(`<g transform="translate(${r1(rp.fx)} ${r1(rp.fy + oy)}) rotate(${rp.frot})">${inner}</g>`); };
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
    if (m.face === 'rear') return;
    const b = m.face === 'front' ? { ...m.bounds, y: m.bounds.y + wallY } : m.bounds;
    const tint = bad.has(i) ? '#ff2d2d' : DECK_TINT[(m.placed.deck ?? 0) % DECK_TINT.length];
    const tag = `${i} ${m.placed.type}${m.placed.deck ? ` d${m.placed.deck}` : ''}${m.placed.channel ? ` ch${m.placed.channel}` : ''}`;
    s.push(`<rect x="${r1(b.x)}" y="${r1(b.y)}" width="${r1(b.w)}" height="${r1(b.h)}" fill="${bad.has(i) ? '#ff2d2d' : 'none'}" fill-opacity="0.18" stroke="${tint}" stroke-width="${bad.has(i) ? 0.9 : 0.5}" stroke-dasharray="${bad.has(i) ? 'none' : '2 1.2'}"/>`);
    const fs = Math.max(3, Math.min(4.6, (b.w - 2) / (tag.length * 0.52)));
    s.push(`<text x="${r1(b.x + 1.2)}" y="${r1(b.y + fs + 0.4)}" font-size="${r1(fs)}" fill="#ffe14d" stroke="#000" stroke-width="0.6" paint-order="stroke">${esc(tag)}</text>`);
  });
  s.push('</svg>');
  return s.join('\n');
}
