#!/usr/bin/env node
/**
 * Device dossier -> hand-laid flagship file (tools/library/flagships/FORMAT.md, section "From a measured dossier").
 *
 *   node tools/library/flagships/gen-from-dossier.cjs <dossier folder> [--id <library id>] [--out <file>]
 *                                                     [--ban word,word] [--dry]
 *   <dossier folder>  a folder with dossier.json (schema: device-dossiers/SCHEMA.md), for example
 *                     /mnt/project-files/gear-builder/device-dossiers/rane-four
 *   --id              the library id (default: the dossier's own id); the file is written to
 *                     tools/library/flagships/controllers/<id>.json unless --out says otherwise
 *   --ban             extra words that must never reach a legend (brand and partner names are banned by themselves)
 *   --dry             print the report, write nothing
 *
 * Needs the dev server (http://localhost:5190, or GB_URL): the engine itself says where each control lies inside a
 * part, so every part is placed by ANCHOR ("this control's centre is at x, y mm") and the gaps of banks, grids, pad
 * blocks and transport stacks are tuned until the other controls land on their measured spots too.
 *
 * The dossier is DATA. Only numbers, control types, colours and printed legends are read. Its photos, manuals and
 * logos are never opened or copied; `brand_mark` zones are skipped; a legend that holds a brand word is dropped.
 *
 * What it does, in order:
 *   1. body      faceplate = the measured top face (the published depth usually counts bumpers and sockets), shell =
 *                chassis height, feet, end caps -> `endCaps: 'rails'`, colours from `materials`
 *   2. sections  `body.modules` -> one panel each (the seams), `removable_plate` and `raised_inset` panels on top
 *   3. controls  grouped by type and neighbourhood into catalog parts (table at "GROUPING" below)
 *   4. walls     `front_panel.controls` knobs and switches -> parts with `face: 'front'`; sockets -> `system`
 *   5. system    sockets of `io` -> master, booth, headphone, mic, line, phono, USB and power fields
 *   6. limits    a build holds 80 parts: when there are more, the smallest single controls are left out and listed
 * The report at the end lists every control that was merged, left out or approximated.
 */
const fs = require('fs');
const path = require('path');
const { open, probe } = require('../../compare/engine.cjs');

const argv = process.argv.slice(2);
const opt = (name) => { const i = argv.indexOf(name); return i >= 0 ? argv[i + 1] : undefined; };
const folder = argv.find((a, i) => !a.startsWith('--') && !(i > 0 && ['--id', '--out', '--ban'].includes(argv[i - 1])));
if (!folder) { console.error('usage: node tools/library/flagships/gen-from-dossier.cjs <dossier folder> [--id <library id>] [--out <file>] [--ban a,b] [--dry]'); process.exit(2); }
const D = JSON.parse(fs.readFileSync(path.join(folder, 'dossier.json'), 'utf8'));
const ID = opt('--id') || D.id || path.basename(folder);
const OUT = opt('--out') || path.resolve(__dirname, 'controllers', `${ID}.json`);
const MAX_PARTS = 80;

/* ------------------------------------------------------------------ helpers */
const val = (v) => (v && typeof v === 'object' && 'v' in v ? v.v : v);
const numOf = (v, d = 0) => { const n = Number(val(v)); return Number.isFinite(n) ? n : d; };
const r1 = (v) => Math.round(v * 10) / 10;
const r2 = (v) => Math.round(v * 100) / 100;
const half = (v) => Math.round(v * 2) / 2;
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
const isHex = (s) => typeof s === 'string' && /^#[0-9a-fA-F]{6}$/.test(s);
const report = { merged: [], dropped: [], approx: [], todo: [] };

/** words that must never be printed on the model: the maker, the model name when it is a made-up word, software partners */
const BANNED = (() => {
  const words = new Set();
  const add = (s) => String(s || '').split(/[^A-Za-z0-9]+/).filter((w) => w.length >= 4).forEach((w) => words.add(w.toLowerCase()));
  add(D.identity && D.identity.brand); add(D.identity && D.identity.maker);
  for (const s of [].concat(val(D.specs && D.specs.software) || [])) add(String(s).split(/[ (]/)[0]);
  (opt('--ban') || '').split(',').filter(Boolean).forEach((w) => words.add(w.toLowerCase()));
  ['brands', 'inmusic'].forEach((w) => words.delete(w)); words.add('inmusic');
  return words;
})();
const legend = (s) => {
  const t = String(s || '').replace(/\s+/g, ' ').trim().toUpperCase();
  if (!t || t.length > 18) return t ? t.slice(0, 18).trim() : '';
  return t.split(/[^A-Z0-9]+/).some((w) => BANNED.has(w.toLowerCase())) ? '' : t;
};
/** the main printed word of a control: on the cap, above it, or below it */
const wordOf = (c) => legend(c.cap_text) || legend(c.label) || legend(c.sublabel) || '';
/** the lit colour of a control when the dossier gives one as a hex value */
const lightOf = (c, d) => (isHex(c.light) ? c.light.toLowerCase() : d);
const WHITE = '#eef2ff';
/** the second printed word of a control (the shift function), when the first word is another one */
const word2Of = (c) => { const a = wordOf(c); const b = legend(c.sublabel); return b && b !== a ? b : ''; };

/* ------------------------------------------------------------------ 1. body */
const B = D.body || {};
const W = r2(numOf(B.measured && B.measured.top_face_width_mm, numOf(B.published && B.published.width_mm)));
const DEPTH = r2(numOf(B.measured && B.measured.top_face_depth_mm, numOf(B.published && B.published.depth_mm)));
const SHELL = r1(clamp(numOf(B.measured && B.measured.chassis_height_mm, numOf(B.published && B.published.height_mm) - 30), 20, 160));
const FEET_REAL = numOf(B.feet && B.feet.height_mm, numOf(B.measured && B.measured.foot_height_mm, 4));
const material = (re) => (D.materials || []).find((m) => re.test(String(m.part)));
const hexOf = (m, d) => { const h = m && val(m.color_hex); return isHex(h) ? h.toLowerCase() : d; };
const faceColor = hexOf(material(/top plate|chassis/i), '#1c1c1f');
const bodyColor = hexOf(material(/cheek|end|side/i), faceColor);
const metal = /metal|alumin|steel/i.test(String(val((material(/top plate|chassis/i) || {}).material) || ''));
const body = {
  width: W, depth: DEPTH, height: SHELL, corner: 2,
  material: metal ? 'steel' : 'abs', finish: 'matte', color: bodyColor, faceColor,
  faceMaterial: metal ? 'aluminum' : 'abs', faceFinish: 'matte', sideCheeks: 'none', tilt: 0,
  endCaps: B.end_caps && numOf(B.end_caps.count) >= 2 ? 'rails' : 'none',
  feet: 'round', feetHeight: clamp(Math.round(FEET_REAL), 0, 30),
  // round 11 likeness (core/BODY.md section 18): big round puck feet at their measured diameter, framed plates behind
  // the front controls (the printed MIC and HEADPHONES frames), the lit strip along the front edge of the top
  ...(B.feet && numOf(B.feet.diameter_mm) >= 30 ? { puckFeet: clamp(numOf(B.feet.diameter_mm), 30, 100) } : {}),
  ...(((D.front_panel && D.front_panel.prints) || []).some((p) => p.kind === 'printed_frame') ? { frontPlates: true } : {}),
  ...(ID === 'rane-four' ? { ledStrip: '#2f7bff' } : {}),
};
if (FEET_REAL > 30) report.approx.push(`feet ${FEET_REAL} mm tall: the engine stops at 30 mm`);
if (B.feet && numOf(B.feet.diameter_mm) > 30) report.approx.push(`feet ${numOf(B.feet.diameter_mm)} mm wide at ${JSON.stringify(B.feet.centres_mm || [])}: drawn as puckFeet (round 11), centred ${numOf(B.feet.diameter_mm) / 2 + 17} mm in from the ends`);
if (B.end_caps) report.todo.push(`end caps: ${numOf(B.end_caps.width_mm)} mm wide, ribbed, with front bumpers ${numOf(B.end_caps.front_projection_mm)} mm proud: drawn as plain rails`);

/* ------------------------------------------------------------------ 2. sections */
const inPlate = (x0, y0, x1, y1) => { const x = clamp(x0, 0, W); const y = clamp(y0, 0, DEPTH); return { x: r2(x), y: r2(y), w: r2(clamp(x1, 0, W) - x), h: r2(clamp(y1, 0, DEPTH) - y) }; };
const sections = [];
/**
 * A panel's colour, sampled off the photo, set halfway (PANEL_TINT) toward the faceplate colour: in our renderer a
 * panel of the sampled colour reads far lighter beside the main plate than the real one does (compare-top, round 8).
 */
const PANEL_TINT = 0.4;
const panelColor = (hex) => { if (!isHex(hex)) return {}; const mix = [1, 3, 5].map((i) => Math.round(parseInt(faceColor.slice(i, i + 2), 16) * (1 - PANEL_TINT) + parseInt(hex.slice(i, i + 2), 16) * PANEL_TINT)); return { color: '#' + mix.map((v) => v.toString(16).padStart(2, '0')).join('') }; };
for (const m of B.modules || []) if (Array.isArray(m.rect)) sections.push({ id: String(m.id).replace(/_/g, '-'), ...inPlate(...m.rect) });
const prints = (D.top_panel && D.top_panel.panels_and_prints) || [];
const plates = prints.filter((p) => p.kind === 'removable_plate' && Array.isArray(p.rect));
const insets = prints.filter((p) => p.kind === 'raised_inset' && Array.isArray(p.rect)).sort((a, b) => (b.rect[2] - b.rect[0]) * (b.rect[3] - b.rect[1]) - (a.rect[2] - a.rect[0]) * (a.rect[3] - a.rect[1]));
for (const p of plates) sections.push({ id: String(p.id).split('.').pop().replace(/_/g, '-'), ...inPlate(...p.rect), drop: r1(numOf(p.drop_mm, numOf(p.depth_mm, 1))), ...panelColor(p.color), finish: 'matte' });
for (const p of insets) {
  if (sections.length >= 12) { report.dropped.push(`panel ${p.id} (a build holds 12 panels)`); continue; }
  sections.push({ id: String(p.id).replace(/[._]/g, '-'), ...inPlate(...p.rect), drop: -r1(numOf(p.raise_mm, 0.6)), ...panelColor(p.color) });
}
if (sections.length) body.sections = sections.filter((s) => s.w >= 4 && s.h >= 4);
for (const p of prints.filter((q) => q.kind === 'printed_frame' || q.kind === 'printed_icon')) report.todo.push(`print ${p.id} (${p.kind}): no printed frames or icons in the engine`);

/* ------------------------------------------------------------------ 3. controls -> rows */
const controls = ((D.top_panel && D.top_panel.controls) || []).map((c) => ({ ...c, w: c.w, d: c.d }));
/** decks: the sections that hold a jog wheel or pads, left to right */
const deckSections = [...new Set(controls.filter((c) => c.type === 'jog_wheel' || c.type === 'performance_pad').map((c) => c.section))]
  .sort((a, b) => Math.min(...controls.filter((c) => c.section === a).map((c) => c.x)) - Math.min(...controls.filter((c) => c.section === b).map((c) => c.x)));
const deckOf = (c) => { const i = deckSections.indexOf(c.section); return i >= 0 ? i + 1 : 0; };
const used = new Set();
const take = (list) => list.forEach((c) => used.add(c.id));
const free = (type) => controls.filter((c) => c.type === type && !used.has(c.id));
/**
 * one catalog part: { type, params, anchor: primitive id, at: [x, y] of that primitive, extra: { deck, channel, face },
 * note, tune: [{ prim, at: [x, y], axis: 'x' | 'y', param, sign }], size: area for the 80-part limit }
 */
const rows = [];
const push = (row) => { rows.push({ tune: [], extra: {}, ...row }); };

/** GROUPING: equal controls on a regular grid -> { rows, cols, cells (row by row), pitchX, pitchY } blocks */
function blocks(list, sizeOf, maxGapX, maxGapY) {
  const tol = 0.9;
  const out = [];
  const pool = [...list].sort((a, b) => a.y - b.y || a.x - b.x);
  const key = (c) => { const s = sizeOf(c); return `${c.section}|${Math.round(s[0])}|${Math.round(s[1])}`; };
  const groups = new Map();
  for (const c of pool) { const k = key(c); if (!groups.has(k)) groups.set(k, []); groups.get(k).push(c); }
  for (const g of groups.values()) {
    // runs along x
    const left = [...g]; const runs = [];
    while (left.length) {
      const first = left.shift(); const run = [first];
      const same = left.filter((c) => Math.abs(c.y - first.y) <= tol).sort((a, b) => a.x - b.x);
      let pitch = 0;
      for (const c of same) {
        const last = run[run.length - 1]; const step = c.x - last.x; const gap = step - sizeOf(c)[0];
        if (gap < 1.4 || gap > maxGapX) break;
        if (pitch && Math.abs(step - pitch) > tol) break;
        pitch = pitch || step; run.push(c); left.splice(left.indexOf(c), 1);
      }
      runs.push({ cells: [run], pitchX: pitch, pitchY: 0 });
    }
    // stack runs with the same columns
    runs.sort((a, b) => a.cells[0][0].y - b.cells[0][0].y);
    const done = new Set();
    for (let i = 0; i < runs.length; i++) {
      if (done.has(i)) continue;
      const blk = runs[i]; done.add(i);
      for (let j = i + 1; j < runs.length; j++) {
        if (done.has(j)) continue;
        const top = blk.cells[blk.cells.length - 1]; const next = runs[j].cells[0];
        if (next.length !== top.length || next.some((c, k) => Math.abs(c.x - top[k].x) > tol)) continue;
        const step = next[0].y - top[0].y; const gap = step - sizeOf(next[0])[1];
        if (gap < 1.4 || gap > maxGapY) continue;
        if (blk.pitchY && Math.abs(step - blk.pitchY) > tol) continue;
        if (blk.pitchX && runs[j].pitchX && Math.abs(blk.pitchX - runs[j].pitchX) > tol) continue;
        blk.pitchY = blk.pitchY || step; blk.cells.push(next); done.add(j);
      }
      out.push({ rows: blk.cells.length, cols: blk.cells[0].length, cells: blk.cells.flat(), pitchX: blk.pitchX, pitchY: blk.pitchY });
    }
  }
  return out;
}
const idsOf = (list) => list.map((c) => c.id.split('.').pop()).join(', ');
const where = (c) => `${c.section}: ${c.id.split('.').pop()}`;

/* jog wheels */
for (const c of free('jog_wheel')) {
  const dia = numOf(c.dia, 150); const top = numOf(c.top_dia, dia); const disp = numOf(c.hub_dia, numOf(c.display_dia, 0));
  const motor = /motor/i.test(`${c.name} ${c.style}`) && !/static/i.test(`${c.name} ${c.style}`);
  push({
    type: 'jog', anchor: 'jog', at: [c.x, c.y], extra: { deck: deckOf(c) || 1 }, note: where(c), size: 1e6,
    params: {
      size: 'custom', diameter: clamp(Math.round(dia), 30, 340), height: clamp(r1(numOf(c.h, 18)), 2, 32), top: 'vinyl', motorized: motor,
      rim: 'plain', side: /dot|dimple|stud/i.test(String(c.profile)) ? 'dimpled' : 'smooth', ring: 'none',
      ...(disp > 0 ? { center: numOf(c.display_dia) > 0 ? 'lcd' : 'logo', display: numOf(c.display_dia) > 0 ? 'screen-small' : 'logo', displaySize: clamp(Math.round((disp / dia) * 100), 20, 70), displayContent: 'bpm', displayColor: 'blue' } : { center: 'none' }),
      ...(top < dia - 6 ? { sideHeight: 2, sideDots: 'none' } : {}),
      color: hexOf(material(/jog side/i), '#2a2b2e'), platterColor: hexOf(material(/jog top/i), '#1a1b1d'), rimColor: hexOf(material(/jog side/i), '#2a2b2e'), rimFinish: 'matte', spacing: 'tight',
    },
  });
  if (top < dia - 6) rows[rows.length - 1].cone = `${where(c)}: a cone (${dia} mm at the panel, ${top} mm flat top) drawn as a straight-walled wheel`;
  take([c]);
}

/* pitch faders */
for (const c of free('pitch_fader')) {
  const y = c.slot && Number.isFinite(c.slot.y0) ? (c.slot.y0 + c.slot.y1) / 2 : c.y;
  const horizontal = c.orientation === 'horizontal';
  push({
    type: 'tempo', anchor: 'tempo', at: [c.x, y], extra: { deck: deckOf(c) || 1 }, note: where(c), size: 1e5,
    params: { travel: 'custom', travelMm: clamp(Math.round(numOf(c.travel_mm, 60)), 20, 130), orientation: horizontal ? 'horizontal' : 'vertical', rangeButton: false, keylock: false, pitchBend: false, capColor: isHex(c.cap && c.cap.color) ? c.cap.color : '', scale: c.scale ? 'ticks' : 'none', spacing: 'tight' },
  });
  if (c.scale) rows[rows.length - 1].needs = { scale: `${where(c)}: no printed tick scale (${c.scale.ticks} ticks) beside the slot` };
  take([c]);
}

/* pads with their mode keys and display strip */
for (const sec of [...new Set(free('performance_pad').map((c) => c.section))]) {
  for (const blk of blocks(free('performance_pad').filter((c) => c.section === sec), (c) => [c.w, c.d], 10, 24)) {
    const p0 = blk.cells[0]; const ratio = p0.w / p0.d;
    const shape = ratio > 1.42 ? 'wide' : ratio > 1.15 ? 'wide-4-3' : 'square';
    const x0 = p0.x - p0.w / 2; const x1 = blk.cells[blk.cols - 1].x + p0.w / 2; const top = p0.y - p0.d / 2;
    const above = (c) => c.section === sec && !used.has(c.id) && c.y < top && c.y > top - 70 && c.x > x0 - 4 && c.x < x1 + 4;
    const modeRows = blocks(controls.filter((c) => c.type === 'button' && above(c)), (c) => [c.w, c.d], 20, 0).filter((m) => m.rows === 1 && m.cols >= 2 && m.cols <= 8 && m.cells[0].w > p0.w * 0.6);
    const mode = modeRows.sort((a, b) => b.cells[0].y - a.cells[0].y)[0];
    const strip = controls.find((c) => c.type === 'display' && above(c) && c.w > (x1 - x0) * 0.6);
    const tune = [];
    if (blk.cols > 1) tune.push({ prim: 'pad-2', at: [blk.cells[1].x, blk.cells[1].y], axis: 'x', param: 'gap', sign: 1 });
    if (blk.rows > 1) tune.push({ prim: `pad-${blk.cols + 1}`, at: [blk.cells[blk.cols].x, blk.cells[blk.cols].y], axis: 'y', param: 'rowGap', sign: 1 });
    if (mode) tune.push({ prim: 'pad-mode-1', at: [mode.cells[0].x, mode.cells[0].y], axis: 'y', param: 'modeRowGap', sign: -1 });
    push({
      type: 'pads', anchor: 'pad-1', at: [p0.x, p0.y], extra: { deck: deckOf(p0) || 1 }, tune, size: 1e5,
      note: `${sec}: ${blk.rows} x ${blk.cols} pads ${r1(p0.w)} x ${r1(p0.d)}${mode ? `, ${mode.cols} mode keys` : ''}${strip ? ', display strip' : ''}`,
      params: {
        grid: `${blk.rows}x${blk.cols}`, padShape: shape, padSize: 'custom', padMm: clamp(Math.round(shape === 'square' ? Math.max(p0.w, p0.d) : p0.d), 10, 40),
        gap: clamp(r1((blk.pitchX || p0.w + 4) - p0.w), 2, 10), rowGap: clamp(r1((blk.pitchY || p0.d + 4) - p0.d), 0, 24),
        material: 'translucent', led: /rgb/i.test(`${p0.light} ${p0.style}`) ? 'rainbow' : 'single', modes: 'none',
        ...(mode ? { modeRow: String(mode.cols), modeRowHeight: clamp(Math.round(mode.cells[0].d), 6, 14), modeRowGap: clamp(r1(top - (mode.cells[0].y + mode.cells[0].d / 2)), 3, 40), modeStyle: 'backlit', modeColor: lightOf(mode.cells[0], WHITE) } : {}),
        ...(strip ? { displayStrip: true, ...(mode && mode.cells.every(wordOf) ? { stripText: mode.cells.map(wordOf).join('  ') } : {}) } : {}), spacing: 'standard',
      },
    });
    take(blk.cells); if (mode) take(mode.cells); if (strip) take([strip]);
    if (mode) rows[rows.length - 1].modeWords = mode.cells.map(wordOf);
  }
}

/* transport: SYNC, CUE and the big START / STOP in one column */
for (const sec of deckSections) {
  const mine = controls.filter((c) => c.section === sec && c.type === 'button' && !used.has(c.id));
  const find = (re) => mine.find((c) => re.test(c.id.split('.').pop()));
  const play = find(/^play/); const cue = find(/^cue$/); const sync = find(/^sync/);
  if (!play) continue;
  const column = cue && Math.abs(cue.x - play.x) < 3 && cue.y < play.y && (!sync || (Math.abs(sync.x - play.x) < 3 && sync.y < cue.y));
  if (column) {
    const tune = [{ prim: 'cue', at: [cue.x, cue.y], axis: 'y', param: 'bigKeyGap', sign: -1 }];
    if (sync) tune.push({ prim: 'sync', at: [sync.x, sync.y], axis: 'y', param: 'keyGap', sign: -1 });
    push({
      type: 'transport', anchor: 'play', at: [play.x, play.y], extra: { deck: deckOf(play) || 1 }, tune, size: 1e5, note: `${sec}: ${idsOf([sync, cue, play].filter(Boolean))}`,
      params: { style: 'square-stack', scale: clamp(Math.round((play.w / 34) * 100), 45, 130), sync: !!sync, shift: false, bigKeyGap: clamp(r1(play.y - play.d / 2 - (cue.y + cue.d / 2)), 3, 30), keyGap: sync ? clamp(r1(cue.y - cue.d / 2 - (sync.y + sync.d / 2)), 3, 30) : 6, playColor: lightOf(play, '#2bff6a'), cueColor: lightOf(cue, '#f2f2f2'), ...(/framed|edge/.test(String(play.style)) ? { keyLight: 'edge' } : {}), spacing: 'standard' },
    });
    take([play, cue, ...(sync ? [sync] : [])]);
    if (/framed|edge/.test(String(play.style))) rows[rows.length - 1].needs = { keyLight: `${sec}: transport keys are filled with light (the real ones are dark with a lit edge)` };
  } else {
    push({ type: 'transport', anchor: 'play', at: [play.x, play.y], extra: { deck: deckOf(play) || 1 }, size: 1e5, note: `${sec}: play`, params: { style: 'single-start', scale: clamp(Math.round((play.w / 34) * 100), 45, 130), playColor: lightOf(play, '#2bff6a'), spacing: 'tight' } });
    take([play]);
  }
}

/* channel faders with the cue keys above them */
{
  const blks = blocks(free('channel_fader'), () => [10, 10], 60, 0).filter((b) => b.rows === 1);
  let first = 1;
  for (const blk of blks.sort((a, b) => a.cells[0].x - b.cells[0].x)) {
    const f = blk.cells; const f0 = f[0];
    const y = (c) => (c.slot && Number.isFinite(c.slot.y0) ? (c.slot.y0 + c.slot.y1) / 2 : c.y);
    const keys = f.map((c) => controls.find((k) => k.type === 'button' && !used.has(k.id) && Math.abs(k.x - c.x) < 2 && k.y < y(c) && k.y > y(c) - numOf(c.travel_mm, 45) - 40));
    const hasKeys = keys.every(Boolean);
    const travel = Math.round(numOf(f0.travel_mm, 45));
    const tune = [];
    if (f.length > 1) tune.push({ prim: 'fader-2', at: [f[1].x, y(f[1])], axis: 'x', param: 'pitch', sign: 1 });
    if (hasKeys) tune.push({ prim: 'btn-1', at: [keys[0].x, keys[0].y], axis: 'y', param: 'buttonGap', sign: -1 });
    push({
      type: 'fader-bank', anchor: 'fader-1', at: [f0.x, y(f0)], tune, size: 1e5, note: `${f0.section}: ${f.length} channel faders${hasKeys ? ' with their cue keys' : ''}`,
      params: { count: f.length, role: 'channel-faders', firstChannel: first, ...(['30', '45', '60', '100'].includes(String(travel)) ? { travel: String(travel) } : { travel: 'custom', travelMm: clamp(travel, 20, 125) }), pitch: clamp(r1(blk.pitchX || 26), 18, 60), cap: 'line', tech: 'conductive-plastic', scale: !!f0.scale, buttons: hasKeys ? 'above' : 'none', ...(hasKeys ? { buttonGap: 8 } : {}), legends: 'numbers', capColor: isHex(f0.cap && f0.cap.color) ? f0.cap.color : '', spacing: 'standard' },
    });
    first += f.length; take(f); if (hasKeys) take(keys);
    if (hasKeys && f.some((c, i) => legend(c.label) && legend(c.label) !== String(i + 1))) report.approx.push(`${f0.section}: channels are numbered by position (1 to ${f.length}), the unit prints ${f.map((c) => legend(c.label)).join(' ')}`);
  }
}
for (const c of free('channel_fader')) { report.dropped.push(`${where(c)} (a lone channel fader)`); take([c]); }

/* crossfader */
for (const c of free('crossfader')) {
  const x = c.slot && Number.isFinite(c.slot.x0) ? (c.slot.x0 + c.slot.x1) / 2 : c.x;
  const travel = Math.round(numOf(c.travel_mm, 45));
  push({ type: 'crossfader', anchor: 'xfader', at: [x, c.y], size: 1e5, note: where(c), params: { ...(['30', '45', '60'].includes(String(travel)) ? { travel: String(travel) } : { travel: 'custom', travelMm: clamp(travel, 20, 75) }), cap: 'slim', tech: /contactless|magnet|mag\b/i.test(`${c.name} ${c.style}`) ? 'magnetic' : 'conductive-plastic', curve: false, capColor: isHex(c.cap && c.cap.color) ? c.cap.color : '', spacing: 'tight' } });
  take([c]);
}

/* effect paddles: two in a row make one part */
{
  const blks = blocks(free('paddle_lever'), (c) => [c.w, c.d], 120, 0);
  for (const blk of blks) {
    for (let i = 0; i < blk.cells.length; i += 2) {
      const a = blk.cells[i]; const b = blk.cells[i + 1];
      push({
        type: 'fx-paddles', anchor: 'paddle-1', at: [a.x, a.y], size: 1e5, note: `${a.section}: ${idsOf(b ? [a, b] : [a])}`,
        tune: b ? [{ prim: 'paddle-2', at: [b.x, b.y], axis: 'x', param: 'gap', sign: 1 }] : [],
        params: { count: b ? '2' : '1', size: 'large', ...(b ? { gap: clamp(r1(b.x - a.x - 18), 6, 120) } : {}), display: false, depth: false, legend: 'FX', look: 'flat', spacing: 'standard' },
      });
      take(b ? [a, b] : [a]);
    }
  }
  for (const r of rows.filter((q) => q.type === 'fx-paddles')) r.needs = { look: 'effect paddles: upright levers (the real ones are flat levers lying in a gloss well)' };
}

/* level meters */
{
  const meters = free('led_meter').sort((a, b) => a.x - b.x);
  let ch = 0;
  for (const c of meters) {
    const master = /main|master/i.test(c.id);
    const count = numOf(c.leds && c.leds.count, 10);
    const seg = master ? [10, 12, 15, 24] : [5, 10, 12, 15, 24];
    const segments = seg.reduce((best, s) => (Math.abs(s - count) < Math.abs(best - count) ? s : best), seg[0]);
    const pitch = clamp(r1(numOf(c.d, count * 5) / segments), 3, 7);
    const cols = ((c.leds && c.leds.colors) || []).map((h) => String(h).toLowerCase());
    const ledColor = cols.length && cols.every((h) => /^#(f|e|d)[0-9a-f](f|e|d)[0-9a-f](f|e|d)[0-9a-f]$/.test(h)) ? 'white' : 'classic';
    if (master) push({ type: 'master-meter', anchor: 'meter', at: [c.x, c.y], size: 400, note: where(c), params: { segments: String(segments), pitch, title: false, ledColor, spacing: 'tight' } });
    else { ch += 1; push({ type: 'single-meter', anchor: 'meter', at: [c.x, c.y], extra: { channel: ch }, size: 300, note: where(c), params: { function: 'channel', legend: '', segments: String(segments), pitch, stereo: /x2/.test(String(c.style)), ledColor, spacing: 'tight' } }); }
    if (segments !== count) report.approx.push(`${where(c)}: ${count} LEDs drawn as ${segments} segments over the same length`);
    take([c]);
  }
}

/* knobs: grids become banks (an EQ grid becomes the role bank that does the channels' work) */
const capColor = (c) => (isHex(c.light) && /lit/.test(String(c.style)) ? c.light.toLowerCase() : /white/.test(String(c.style)) ? '#f2f2f2' : /grey|gray/.test(String(c.style)) ? '#8a8a90' : '');
const JOB = [[/level|trim|gain/i, 'trim'], [/high|treble|\bhi\b/i, 'high'], [/mid/i, 'mid'], [/low|bass/i, 'low'], [/filter|fx/i, 'filter']];
const jobOf = (c) => (JOB.find(([re]) => re.test(c.name || c.id)) || [0, ''])[1];
for (const blk of blocks(free('knob'), (c) => [c.dia, c.dia], 40, 40)) {
  const k0 = blk.cells[0]; const n = blk.cells.length;
  if (n === 1) continue;
  const lit = isHex(k0.light) && /ring/.test(String(k0.style));
  const colJobs = Array.from({ length: blk.rows }, (_, r) => jobOf(blk.cells[r * blk.cols]));
  const isEq = blk.cols >= 2 && blk.rows >= 2 && colJobs.includes('high') && colJobs.includes('low') && colJobs.every(Boolean);
  const isFilter = blk.rows === 1 && blk.cols >= 2 && blk.cells.every((c) => /filter|fx/i.test(c.name || ''));
  const tune = [];
  const id = lit ? 'enc' : 'knob';
  if (blk.cols > 1) tune.push({ prim: `${id}-2`, at: [blk.cells[1].x, blk.cells[1].y], axis: 'x', param: 'gap', sign: 1 });
  if (blk.rows > 1) tune.push({ prim: `${id}-${blk.cols + 1}`, at: [blk.cells[blk.cols].x, blk.cells[blk.cols].y], axis: 'y', param: 'rowGap', sign: 1 });
  const words = blk.cells.map(wordOf);
  const common = { rows: blk.rows, cols: blk.cols, ...(isEq ? { role: 'eq', firstChannel: 1, eqRows: colJobs.join(',') } : isFilter ? { role: 'filter', firstChannel: 1 } : {}), size: 'custom', knobMm: clamp(r1(k0.dia), lit ? 10 : 6, 55), gap: clamp(r1((blk.pitchX || k0.dia + 10) - k0.dia), 3, 40), rowGap: clamp(r1((blk.pitchY || 0) - (blk.pitchY ? k0.dia : 0)), 0, 40), cap: 'soft-touch', spacing: 'standard' };
  if (lit) push({ type: 'encoder-bank', anchor: 'enc-1', at: [k0.x, k0.y], tune, size: 1e4, note: `${k0.section}: ${n} lit-ring knobs (${idsOf(blk.cells)})`, params: { ...common, push: false, stepped: false, ring: 'rgb', ringColor: k0.light.toLowerCase() } });
  else {
    const rowColors = Array.from({ length: blk.rows }, (_, r) => capColor(blk.cells[r * blk.cols]) || '#8a8a90');
    push({ type: 'knob-bank', anchor: 'knob-1', at: [k0.x, k0.y], tune, size: 1e4, note: `${k0.section}: ${blk.rows} x ${blk.cols} knobs (${idsOf(blk.cells)})`, params: { ...common, tickRing: /ring/.test(String(k0.style)), color: rowColors[0], ...(new Set(rowColors).size > 1 ? { rowColors: rowColors.join(',') } : {}), pointer: /white/.test(String(blk.cells[blk.cells.length - 1].style)) ? '#1a1a1c' : '', ...(!isEq && words.every(Boolean) ? { legends: 'custom', legendText: words.join(',') } : {}) } });
  }
  take(blk.cells); if (n > 1) report.merged.push(`${n} knobs -> one ${lit ? 'encoder-bank' : 'knob-bank'} (${idsOf(blk.cells)})`);
}
const KNOB_FN = [[/main|master/i, 'master'], [/booth/i, 'booth'], [/mic/i, 'mic'], [/depth/i, 'fx-depth'], [/filter/i, 'filter'], [/contour|curve/i, 'xfader-curve'], [/cue.?mix|phones.?mix|\bmix\b/i, 'phones-mix'], [/phones|headphone|cue.?level/i, 'phones']];
const knobFn = (c) => (KNOB_FN.find(([re]) => re.test(`${c.id} ${c.name}`)) || [0, 'custom'])[1];
for (const c of free('knob')) {
  const lit = isHex(c.light) && /ring/.test(String(c.style));
  if (lit) push({ type: 'single-encoder', anchor: 'encoder', at: [c.x, c.y], size: c.dia * c.dia, note: where(c), params: { function: 'custom', legend: wordOf(c), size: 'custom', diameter: clamp(r1(c.dia), 10, 60), push: false, stepped: false, ring: 'rgb', ringColor: c.light.toLowerCase(), spacing: 'tight' } });
  else push({ type: 'single-knob', anchor: 'knob', at: [c.x, c.y], size: c.dia * c.dia, note: where(c), params: { function: knobFn(c), legend: wordOf(c), size: 'custom', diameter: clamp(r1(c.dia), 6, 55), tickRing: /ring/.test(String(c.style)), knobColor: capColor(c), spacing: 'tight' } });
  take([c]);
}

/* encoders, selectors, switches, joysticks */
const ENC_FN = [[/scroll|browse|load/i, 'browse'], [/jump/i, 'beatjump'], [/loop/i, 'loop'], [/param|select/i, 'fx-select'], [/beat/i, 'fx-beats']];
for (const c of free('encoder')) {
  push({ type: 'single-encoder', anchor: 'encoder', at: [c.x, c.y], size: c.dia * c.dia, note: where(c), params: { function: (ENC_FN.find(([re]) => re.test(`${c.id} ${c.name}`)) || [0, 'custom'])[1], legend: wordOf(c), size: 'custom', diameter: clamp(r1(c.dia), 10, 60), cap: /large/.test(String(c.style)) ? 'knurled' : 'soft-touch', spacing: 'tight' } });
  if (numOf(c.dia) < 10) report.approx.push(`${where(c)}: ${c.dia} mm encoder drawn at the 10 mm minimum`);
  take([c]);
}
const positions = (n, allowed) => String(allowed.reduce((best, s) => (Math.abs(s - n) < Math.abs(best - n) ? s : best), allowed[0]));
for (const c of [...free('rotary_switch'), ...free('switch'), ...free('joystick')]) {
  const style = c.type === 'rotary_switch' ? 'rotary' : c.type === 'joystick' ? 'joystick' : /slide/.test(`${c.shape} ${c.style}`) ? 'slide' : 'toggle';
  const fn = /source|input|line|usb|phono/i.test(`${c.id} ${c.name}`) ? 'input' : /assign/i.test(c.id) ? 'xfader-assign' : c.type === 'joystick' ? 'fx-select' : 'custom';
  push({ type: 'single-switch', anchor: 'switch', at: [c.x, c.y], size: 150, note: where(c), params: { function: fn, legend: c.type === 'switch' ? '' : '', style, positions: positions(numOf(c.positions, style === 'rotary' ? 4 : style === 'joystick' ? 4 : 2), [2, 3, 4, 6, 12]), scale: 80, spacing: 'tight' } });
  take([c]);
}

/* displays that are not part of a pad block or a jog */
for (const c of free('display')) {
  if (numOf(c.d) <= 20) push({ type: 'text-display', anchor: 'screen', at: [c.x, c.y], size: 1e4, note: where(c), params: { lines: numOf(c.d) > 11 ? '2' : '1', width: 'custom', widthMm: clamp(Math.round(numOf(c.w, 50)), 16, 160), shows: /fx/i.test(c.id) ? 'fx' : 'info', text: '', glow: 'white', spacing: 'tight' } });
  else push({ type: 'single-screen', anchor: 'screen', at: [c.x, c.y], size: 1e5, note: where(c), params: { function: 'main', size: 'custom', diagonal: clamp(r1(Math.hypot(c.w, c.d) / 25.4), 1.5, 13), frame: 'thin', bezel: 1.5, spacing: 'tight' } });
  take([c]);
}

/* keys: rows, columns and grids of equal keys become one button-grid; the rest are single keys */
const BTN_FN = [[/^shift/, 'shift'], [/^slip/, 'slip'], [/^censor/, 'censor'], [/^back/, 'back'], [/^tap/, 'tap'], [/^load/, 'load'], [/mic.*on/, 'mic-on']];
const btnFn = (c) => (BTN_FN.find(([re]) => re.test(c.id.split('.').pop())) || [0, 'custom'])[1];
const singleButton = (c, extra = {}) => ({ function: btnFn(c), legend: wordOf(c), size: 'custom', w: clamp(r1(c.w), 6, 60), h: clamp(r1(c.d), 6, 60), style: 'backlit', shape: /pill/.test(String(c.shape)) ? 'pill' : /round$|circle/.test(String(c.shape)) ? 'round' : 'rect', led: 'single', glow: lightOf(c, WHITE), ...(word2Of(c) ? { legend2: word2Of(c) } : {}), spacing: 'tight', ...extra });
for (const blk of blocks(free('button'), (c) => [c.w, c.d], 20, 30)) {
  const k = blk.cells; const k0 = k[0];
  if (k.length === 1) continue;
  const colors = k.map((c) => lightOf(c, WHITE)); const words = k.map(wordOf);
  const tune = [];
  if (blk.cols > 1) tune.push({ prim: 'btn-2', at: [k[1].x, k[1].y], axis: 'x', param: 'gap', sign: 1 });
  if (blk.rows > 1) tune.push({ prim: `btn-${blk.cols + 1}`, at: [k[blk.cols].x, k[blk.cols].y], axis: 'y', param: 'rowGap', sign: 1 });
  push({
    type: 'button-grid', anchor: 'btn-1', at: [k0.x, k0.y], tune, size: 1e3 * k.length, note: `${k0.section}: ${idsOf(k)}`,
    params: { rows: blk.rows, cols: blk.cols, style: 'backlit', size: 'custom', sizeMm: clamp(Math.round(k0.d), 6, 40), shape: 'square', keyW: clamp(r1(k0.w), 0, 60), keyH: clamp(r1(k0.d), 0, 40), gap: clamp(r1((blk.pitchX || k0.w + 3) - k0.w), 1.5, 20), rowGap: clamp(r1(blk.pitchY ? blk.pitchY - k0.d : 0), 0, 30), led: 'single', color: colors[0], ...(new Set(colors).size > 1 ? { keyColors: colors.join(',') } : {}), ...(words.some(Boolean) || k.some(word2Of) ? { legends: 'custom', legendText: words.map((w) => w || ' ').join(','), ...(k.some(word2Of) ? { legendText2: k.map((c) => word2Of(c) || ' ').join(',') } : {}) } : {}), spacing: 'standard' },
  });
  take(k); report.merged.push(`${k.length} keys -> one button-grid (${idsOf(k)})`);
}
for (const c of free('button')) { push({ type: 'single-button', anchor: 'button', at: [c.x, c.y], size: c.w * c.d, note: where(c), params: singleButton(c) }); take([c]); }
for (const c of controls.filter((q) => !used.has(q.id))) report.dropped.push(`${where(c)}: no catalog part for type "${c.type}"`);

/* ------------------------------------------------------------------ 4. walls */
const system = { mode: 'controller', mediaSlots: 0, link: false };
const front = (D.front_panel && D.front_panel.controls) || [];
const frontTop = numOf(D.front_panel && D.front_panel.face_mm && D.front_panel.face_mm.z1, numOf(B.measured && B.measured.top_face_above_desk_mm, SHELL + FEET_REAL));
const phones = [];
for (const c of front) {
  const at = [c.x, frontTop - c.z];
  const FRONT = { face: 'front' };
  if (c.type === 'knob') push({ type: 'single-knob', anchor: 'knob', at, extra: FRONT, size: 120, note: c.id, params: { function: knobFn(c), legend: legend(c.label), size: 'custom', diameter: clamp(r1(numOf(c.dia, 11)), 6, 55), knobColor: '#2a2a2e', spacing: 'tight' } });
  else if (c.type === 'switch') push({ type: 'single-switch', anchor: 'switch', at, extra: FRONT, size: 60, note: c.id, params: { function: /assign/.test(c.id) ? 'xfader-assign' : 'custom', legend: legend(c.label), style: /slide/.test(`${c.shape} ${c.style}`) ? 'slide' : 'toggle', positions: positions(numOf(c.positions, 2), [2, 3, 4, 6, 12]), scale: 60, spacing: 'tight' } });
  else if (c.type === 'button') push({ type: 'single-button', anchor: 'button', at, extra: FRONT, size: 60, note: c.id, params: { function: 'custom', legend: legend(c.label), size: 'custom', w: clamp(numOf(c.w, numOf(c.dia, 10)), 6, 60), h: clamp(numOf(c.hgt, numOf(c.dia, 10)), 6, 60), style: 'backlit', led: 'single', glow: WHITE, spacing: 'tight' } });
  else if (c.type === 'socket' && /jack|phones/i.test(`${c.style} ${c.id}`)) phones.push(/3_5|mini/.test(`${c.style} ${c.id}`) ? '3.5' : '6.35');
  else report.dropped.push(`${c.id}: front "${c.type}" has no wall part`);
}
if (phones.length) system.headphones = [...new Set(phones)];
for (const c of (D.rear_panel && D.rear_panel.controls) || []) if (c.type !== 'socket' && c.type !== 'terminal') report.todo.push(`${c.id}: rear ${c.type} (the rear wall takes sockets from the system settings, and media slots)`);

/* ------------------------------------------------------------------ 5. system from the socket list */
{
  const io = D.io || []; const has = (re, role) => io.filter((s) => re.test(String(s.type)) && (!role || role.test(String(s.role))));
  const count = (list) => list.reduce((t, s) => t + numOf(s.count, 1), 0);
  const master = [];
  if (has(/xlr/i, /main|master/i).length) master.push('xlr');
  if (has(/trs|1\/4/i, /main|master/i).length) master.push('trs');
  if (has(/rca/i, /main|master/i).length) master.push('rca');
  if (master.length) system.masterOut = master;
  system.boothOut = has(/./, /booth|zone/i).length > 0;
  system.micInputs = clamp(count(has(/./, /mic/i)), 0, 4);
  const sw = has(/line\/phono|phono/i); const line = has(/rca|trs/i, /input|line|aux/i);
  system.lineInputs = clamp(count(line), 0, 8); system.phonoInputs = clamp(count(sw), 0, 4);
  system.usbPorts = clamp(count(has(/usb/i)), 0, 4);
  system.power = has(/iec|mains/i).length ? 'internal-psu' : has(/dc|barrel/i).length ? 'dc-adapter' : 'usb';
  const ins = system.lineInputs + system.micInputs; const chans = numOf(D.specs && D.specs.mixer_channels, 2);
  system.audio = master.length ? (chans >= 4 || ins >= 3 ? '4-in-4-out' : '2-in-4-out') : 'none';
  // the builder's own software chips only: partner names never go into a build
  system.software = ['Laptop DJ software (MIDI)', ...(/stem/i.test(JSON.stringify(D.specs || {})) ? ['Stems-capable software'] : [])];
}

/* ------------------------------------------------------------------ 6. the 80-part limit */
if (rows.length > MAX_PARTS) {
  const order = rows.map((r, i) => ({ r, i })).filter(({ r }) => ['single-button', 'single-switch', 'single-knob', 'single-encoder'].includes(r.type)).sort((a, b) => (a.r.size || 0) - (b.r.size || 0));
  for (const { r } of order.slice(0, rows.length - MAX_PARTS)) { rows.splice(rows.indexOf(r), 1); report.dropped.push(`${r.note} (${r.type}): left out, a build holds ${MAX_PARTS} parts`); }
}

/* ------------------------------------------------------------------ probe, tune, place, write */
const look = (() => {
  const lit = {}; for (const c of controls) if (isHex(c.light)) { const h = c.light.toLowerCase(); const [r, g, b] = [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)); if (Math.max(r, g, b) - Math.min(r, g, b) > 60) lit[h] = (lit[h] || 0) + 1; }
  const accent = Object.entries(lit).sort((a, b) => b[1] - a[1])[0];
  return { accent: accent ? accent[0] : '#5f9bff', capColor: '#161618', buttonColor: '#222225', padColor: '#3a3a3e', legendColor: '#e6e6ea', legends: true, glow: 0.85 };
})();

(async () => {
  const { browser, page } = await open();
  const ask = () => probe(page, rows.map((r) => ({ type: r.type, params: r.params, ...r.extra })));
  let probes = await ask();
  // settings the catalog does not have (yet) are taken out and reported: the file stays valid while the catalog grows
  for (let round = 0; round < 4; round++) {
    let changed = false;
    probes.forEach((pr, i) => {
      for (const p of pr.problems) {
        const m = /no param "([^"]+)"/.exec(p) || /: (\w+) "[^"]*" is not one of/.exec(p) || /: (\w+) [-\d.]+ is outside/.exec(p);
        if (m && m[1] in rows[i].params) { report.todo.push(`${rows[i].type} (${rows[i].note}): setting ${m[1]} = ${JSON.stringify(rows[i].params[m[1]])} is not in the catalog yet`); if (rows[i].needs && rows[i].needs[m[1]]) report.approx.push(rows[i].needs[m[1]]); delete rows[i].params[m[1]]; changed = true; }
      }
    });
    if (!changed) break;
    probes = await ask();
  }
  // tune gaps until the second control of every block lies on its measured spot
  for (let round = 0; round < 4; round++) {
    let changed = false;
    probes.forEach((pr, i) => {
      const row = rows[i]; const a = pr.prims.find((p) => p.id === row.anchor);
      if (!a) return;
      for (const t of row.tune) {
        const q = pr.prims.find((p) => p.id === t.prim);
        if (!q || !(t.param in row.params)) continue;
        const want = t.axis === 'x' ? t.at[0] - row.at[0] : t.at[1] - row.at[1];
        const got = t.axis === 'x' ? q.x - a.x : q.y - a.y;
        const err = (want - got) * t.sign;
        if (Math.abs(err) < 0.08) continue;
        const next = Math.round((Number(row.params[t.param]) + err) * 10) / 10;
        if (next !== row.params[t.param] && next > 0) { row.params[t.param] = next; changed = true; }
      }
    });
    if (!changed) break;
    probes = await ask();
  }
  await browser.close();
  const parts = [];
  let worst = { err: 0, what: '' };
  probes.forEach((pr, i) => {
    const row = rows[i];
    if (pr.problems.length) console.log(`! ${row.type} (${row.note}): ${pr.problems.join(' | ')}`);
    const a = pr.prims.find((p) => p.id === row.anchor);
    if (!pr.bounds || !a) { report.dropped.push(`${row.note} (${row.type}): did not resolve${pr.bounds ? `, no primitive "${row.anchor}" (has ${pr.prims.map((p) => p.id).join(', ')})` : ''}`); return; }
    for (const t of row.tune) { const q = pr.prims.find((p) => p.id === t.prim); if (q) { const err = Math.abs((t.axis === 'x' ? t.at[0] - row.at[0] : t.at[1] - row.at[1]) - (t.axis === 'x' ? q.x - a.x : q.y - a.y)); if (err > worst.err) worst = { err, what: `${row.note} (${t.param})` }; if (err > 0.6) report.approx.push(`${row.note}: ${t.prim} is ${r1(err)} mm off along ${t.axis} (${t.param} at its limit)`); } }
    if (row.cone && !('sideHeight' in row.params)) report.approx.push(row.cone);
    if (row.modeWords) { const ours = pr.prims.filter((p) => /^pad-mode-/.test(p.id)).map((p) => String(p.text || '').toUpperCase()); if (row.modeWords.some((w, k) => w && w !== ours[k])) report.approx.push(`${row.note}: the mode keys print ${ours.join(' / ')}, the unit prints ${row.modeWords.join(' / ')}`); }
    parts.push({ type: row.type, ...row.extra, params: row.params, x: half(row.at[0] - a.x), y: half(row.at[1] - a.y), note: row.note });
  });
  const uniq = (l) => [...new Set(l)];
  const file = {
    id: ID, base: 'controller', body, look, system, parts,
    notes: `Written by tools/library/flagships/gen-from-dossier.cjs from a measured device dossier (${controls.length} top controls, ${front.length} front parts): edit the generator or the dossier, not this file. Faceplate = the measured top face. Not expressible yet: ${uniq(report.todo).slice(0, 12).join('; ') || 'nothing'}.`,
  };
  console.log(`\n${ID}: ${controls.length} top controls + ${front.length} front parts -> ${parts.length} parts (${parts.filter((p) => p.face === 'front').length} on the front wall), ${(body.sections || []).length} panels`);
  console.log(`largest leftover error after tuning: ${r1(worst.err)} mm${worst.what ? ` (${worst.what})` : ''}`);
  for (const [title, list] of [['MERGED', report.merged], ['APPROXIMATED', uniq(report.approx)], ['LEFT OUT', report.dropped], ['NOT EXPRESSIBLE YET', uniq(report.todo)]]) { console.log(`\n${title} (${list.length})`); for (const l of list) console.log(`  - ${l}`); }
  if (argv.includes('--dry')) return;
  fs.writeFileSync(OUT, JSON.stringify(file, null, 1) + '\n');
  console.log(`\nwritten: ${OUT}\nnext: node tools/library/check-flagship.mjs ${ID}`);
})();
