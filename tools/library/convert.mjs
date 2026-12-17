#!/usr/bin/env node
/**
 * Reference library converter. Plain Node, no dependencies.
 *   node tools/library/convert.mjs [path/to/controllers.json]
 * Reads the research library (369 real units) and writes app/src/core/library/data.json: one compact record per
 * model with the LibraryEntry fields and a `x` spec (builder modules with params, chassis, look and system patches).
 * Also writes tools/library/convert-stats.json (what each library component type was mapped to), which
 * tools/library/finalize.ts turns into session/LIBRARY-COVERAGE.md after building every entry with the real engine.
 *
 * Phase 2 (bank parts, record platter, tonearm, bases 'turntable' and 'addon') switches on by itself when
 * app/src/core/catalog/extra/READY.md exists, or with LIB_PHASE=2 / LIB_PHASE=1.
 */
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, '../..');
const SRC = process.argv[2] ?? '/mnt/project-files/gear-builder/controller-library/controllers.json';
const OUT = resolve(ROOT, 'app/src/core/library/data.json');
const STATS = resolve(HERE, 'convert-stats.json');
const READY = resolve(ROOT, 'app/src/core/catalog/extra/READY.md');
const EXTRA = resolve(ROOT, 'app/src/core/catalog/extra');
// READY.md is the signal; the part files themselves count too (the catalog registers them as soon as they exist)
const PHASE = process.env.LIB_PHASE ? Number(process.env.LIB_PHASE) : existsSync(READY) || (existsSync(resolve(EXTRA, 'banks.ts')) && existsSync(resolve(EXTRA, 'platter.ts')) && existsSync(resolve(EXTRA, 'tonearm.ts'))) ? 2 : 1;

// limits come from the app (core/defaults.ts), with the round 5 values as a fallback
const defaultsSrc = (() => { try { return readFileSync(resolve(ROOT, 'app/src/core/defaults.ts'), 'utf8'); } catch { return ''; } })();
const lim = (key, fallback) => { const m = new RegExp(`${key}: \\[(\\d+), (\\d+)\\]`).exec(defaultsSrc); return m ? [Number(m[1]), Number(m[2])] : fallback; };
const SIZE_LIMITS = { width: lim('width', [100, 1600]), depth: lim('depth', [80, 700]), height: lim('height', [15, 200]) };
const MAX_CHANNELS = Number((/MAX_CHANNELS = (\d+)/.exec(defaultsSrc) ?? [])[1]) || 8;
/** most loose single parts one entry gets in phase 1 (bank parts replace them in phase 2) */
const MAX_SINGLES = 8;

const src = JSON.parse(readFileSync(SRC, 'utf8'));
const models = Array.isArray(src) ? src : src.controllers;

const lc = (s) => String(s ?? '').toLowerCase();
const v = (o) => (o && typeof o === 'object' && typeof o.v === 'number' && Number.isFinite(o.v) ? o.v : null);
const clamp = (x, lo, hi) => Math.min(Math.max(x, lo), hi);
const has = (s, re) => re.test(s);
const nearest = (x, table) => table.reduce((best, t) => (Math.abs(t[0] - x) < Math.abs(best[0] - x) ? t : best));

const stats = { phase: PHASE, types: {}, models: {} };
try { writeFileSync(resolve(HERE, 'finalize-summary.txt'), ''); } catch { /* first run */ }
const stat = (type, how, target, n = 1) => {
  const t = (stats.types[type] ??= { rows: 0, mapped: 0, approximated: 0, dropped: 0, targets: {} });
  t.rows += n;
  t[how] += n;
  if (target) t.targets[target] = (t.targets[target] ?? 0) + n;
};

const CAT = {
  controller: 'controller', 'all-in-one': 'all-in-one', mixer: 'mixer', 'media-player': 'player', turntable: 'turntable',
  'pad-controller': 'pads', 'fx-unit': 'effects', modular: 'modular', other: 'other',
};

/* ------------------------------ colour and material guesses ------------------------------ */
const COLOURS = [
  [/white|ivory|cream|pearl/, '#e9e9ec', '#f4f4f6', true],
  [/silver|alumin|chrome|stainless|champagne|nickel/, '#b4b5ba', '#c9cacf', true],
  [/\bgold\b/, '#9a7b32', '#b8963e', true],
  [/\bred\b|crimson|burgundy/, '#8f1d25', '#b3202a', false],
  [/\bblue\b|navy/, '#1a3f85', '#1f4fa3', false],
  [/\bgreen\b|olive/, '#24553a', '#2c6a48', false],
  [/orange/, '#c4551a', '#d9641f', false],
  [/purple|violet/, '#4a2d7a', '#5a3795', false],
  [/\bpink\b|\brose\b/, '#c0668c', '#d67aa0', true],
  [/yellow/, '#c9a51c', '#e0ba22', true],
  [/gr[ae]y|graphite|anthracite|gunmetal|titanium|charcoal/, '#2f3035', '#3d3f45', false],
  [/wood|walnut|oak/, '#3a2a1d', '#1c1c1f', false],
  [/black|dark/, '#151517', '#1c1c1f', false],
];

function chassisOf(c, text) {
  const body = c.body ?? {};
  const mat = lc(body.materials);
  const fin = lc((body.finish_colors ?? [])[0]);
  const out = {};
  // the colour named first in the finish wins ("black with silver trim" is black)
  const hit = COLOURS.map((x) => ({ x, at: fin.search(x[0]) })).filter((h) => h.at >= 0).sort((a, b) => a.at - b.at)[0]?.x;
  let light = false;
  if (hit) { out.color = hit[1]; out.faceColor = hit[2]; light = hit[3]; }
  if (/steel/.test(mat)) { out.material = 'steel'; out.faceMaterial = 'steel'; }
  else if (/all[- ]metal|metal chassis|metal body|alumin\w* (chassis|body|case|enclosure)/.test(mat)) { out.material = 'aluminum'; out.faceMaterial = 'aluminum'; }
  else if (/polycarbonate/.test(mat)) { out.material = 'polycarbonate'; }
  else if (/plastic|abs/.test(mat)) { out.material = 'abs'; }
  if (/alumin\w* (face|top|panel|plate)|brushed alumin|metal (face|top|panel)/.test(mat)) out.faceMaterial = 'aluminum';
  else if (/plastic (face|top)|all[- ]plastic/.test(mat)) out.faceMaterial = 'abs';
  out.faceFinish = /brushed/.test(mat + fin) ? 'brushed' : /anodi/.test(mat + fin) ? 'anodized' : /gloss/.test(mat + fin) ? 'gloss' : /satin/.test(mat + fin) ? 'satin' : 'matte';
  if (/wood|walnut|oak|bamboo/.test(mat) || /wood(en)? (side|cheek|panel|end)/.test(text)) { out.sideCheeks = 'wood'; }
  out.corner = /rounded|soft|large[- ]radius/.test(lc(body.corner_style)) ? 14 : /sharp|square/.test(lc(body.corner_style)) ? 4 : 8;
  const h = v(body.height_mm);
  if (h) out.height = Math.round(clamp(h, SIZE_LIMITS.height[0], SIZE_LIMITS.height[1]));
  const look = light ? { legendColor: '#2b2b30' } : {};
  return { chassis: out, look };
}

/* ------------------------------------- sockets ------------------------------------- */
function systemOf(c, base, ctx) {
  const io = (c.io ?? []).map((x) => ({ t: lc(x.type), n: typeof x.count === 'number' && x.count > 0 ? x.count : 1 }));
  const any = (re) => io.some((x) => re.test(x.t));
  const sum = (re, not) => io.filter((x) => re.test(x.t) && !(not && not.test(x.t))).reduce((s, x) => s + x.n, 0);
  const isIn = /\bin\b|input|phono|mic|aux|line/;
  const phones = /head|phones/;
  const masterOut = [];
  if (any(/xlr/) && io.some((x) => /xlr/.test(x.t) && !/mic|\bin\b|input|combo/.test(x.t))) masterOut.push('xlr');
  if (io.some((x) => /rca/.test(x.t) && !isIn.test(x.t) && !/digital|coax/.test(x.t))) masterOut.push('rca');
  if (io.some((x) => /1\/4|trs|6\.35/.test(x.t) && !isIn.test(x.t) && !phones.test(x.t) && /master|main|out/.test(x.t))) masterOut.push('trs');
  const headphones = [];
  if (io.some((x) => /1\/4|6\.35/.test(x.t) && (phones.test(x.t) || !/mic|booth|master|\bin\b|out/.test(x.t)))) headphones.push('6.35');
  if (io.some((x) => /3\.5/.test(x.t) && !/remote|mic|aux|\bin\b|start/.test(x.t))) headphones.push('3.5');
  const mic = clamp(sum(/mic/), 0, 2);
  const phono = clamp(sum(/phono/, /ground$/), 0, 6);
  const line = clamp(sum(/line in|aux|cd\b|\bline\b.*\bin\b|\(line in/, /phono/), 0, 6);
  const usbHost = sum(/usb-b|usb-c|usb mini|usb micro/);
  const media = sum(/usb-a|\bsd\b|sata/);
  const powerIn = io.find((x) => /power|iec|\bac\b|\bdc\b/.test(x.t));
  const standalone = Boolean(c.standalone);
  const software = (c.software ?? []).filter((s) => typeof s === 'string').slice(0, 4).map((s) => s.slice(0, 28));
  const mode = base === 'turntable' || ctx.turntable || base === 'mixer' || base === 'addon' ? 'controller' : standalone ? (software.length ? 'hybrid' : 'standalone') : base === 'player' ? 'standalone' : 'controller';
  const isStandalone = mode !== 'controller';
  const outs = masterOut.length > 0;
  const isAudioGear = base === 'mixer' || base === 'player' || isStandalone || outs || headphones.length > 0 || ctx.strips > 0;
  if (isAudioGear && base !== 'addon' && base !== 'turntable' && masterOut.length === 0) masterOut.push('rca');
  const ins = phono + line;
  let audio = 'none';
  if (base === 'turntable' || ctx.turntable) audio = '2-out';
  else if (base === 'addon') audio = outs ? '2-out' : 'none';
  else if (isAudioGear) audio = base === 'mixer' || ins > 0 ? '4-in-4-out' : base === 'player' && headphones.length === 0 ? '2-out' : '4-out';
  if ((base === 'turntable' || ctx.turntable) && masterOut.length === 0) masterOut.push('rca');
  let power = powerIn ? (/iec|internal|\bac\b|mains/.test(powerIn.t) && !/adapter|adaptor|external/.test(powerIn.t) ? 'internal-psu' : 'dc-adapter') : 'usb-bus';
  // mains gear: mixers, turntables and players have the supply inside unless the list names an adapter
  if ((base === 'mixer' || base === 'turntable' || ctx.turntable || base === 'player') && !(powerIn && /adapter|adaptor|external|\bdc\b|usb/.test(powerIn.t))) power = 'internal-psu';
  if (ctx.motorized && power === 'usb-bus') power = 'dc-adapter';
  if (isStandalone && power === 'usb-bus' && !/battery/.test(ctx.text)) power = 'dc-adapter';
  return {
    mode, audio, power, masterOut,
    boothOut: any(/booth|zone|monitor out/) && ctx.booth,
    headphones: ctx.phones || base === 'mixer' ? (headphones.length ? headphones : (isAudioGear && base !== 'player' && base !== 'turntable' && base !== 'addon' ? ['6.35'] : [])) : headphones.filter(() => base !== 'turntable'),
    micInputs: ctx.mic ? Math.max(1, mic) : 0,
    lineInputs: ctx.strips > 0 ? Math.min(line, MAX_CHANNELS) : 0,
    phonoInputs: ctx.strips > 0 ? Math.min(phono, MAX_CHANNELS) : 0,
    mediaSlots: isStandalone ? Math.max(1, Math.min(media, 4)) : 0,
    link: any(/ethernet|link|rj45/),
    usbPorts: clamp(usbHost || (software.length ? 1 : 0), 0, 2),
    ...(any(/midi/) ? { midiPorts: clamp(sum(/midi/), 1, 3) } : {}),
    software,
  };
}

/* ------------------------------------ one model ------------------------------------ */
const JOG_SIZES = [[60, 'mini'], [100, 'compact'], [127, '5in'], [152, '6in'], [178, '7in'], [206, 'club'], [305, '12in']];
const SCREEN_DECK = [[2, '2in'], [4.3, '4.3in'], [5, '5in'], [7, '7in'], [9, '9in'], [10.1, '10.1in']];
const SCREEN_MAIN = [[5, '5'], [7, '7'], [10.1, '10.1'], [12, '12']];
const SCREEN_SINGLE = [[2, '2'], [4.3, '4.3'], [5, '5'], [7, '7']];

function convert(c) {
  const comps = Array.isArray(c.components) ? c.components : [];
  const cat = CAT[c.category] ?? 'other';
  const decksDeclared = Number.isFinite(c.decks) ? c.decks : 0;
  const chDeclared = Number.isFinite(c.mixer_channels) ? c.mixer_channels : 0;
  const text = lc([c.model, c.layout_summary, ...(c.signature_features ?? []), c.body?.notable_shape].join(' | '));
  const names = lc(comps.map((k) => `${k.name} ${k.role ?? ''}`).join(' | '));
  const all = `${text} | ${names}`;
  const rows = (...types) => comps.filter((k) => types.includes(k.type));
  const nm = (k) => lc(`${k.name} ${k.role ?? ''} ${k.location ?? ''}`);
  const cnt = (k) => (typeof k.count === 'number' && k.count > 0 ? k.count : 1);
  let mappedRows = 0;
  const flags = [];
  const mark = (k, how, target) => { stat(k.type, how, target); if (how !== 'dropped') mappedRows += 1; };

  /* base */
  let base;
  if (cat === 'controller' || cat === 'all-in-one') base = 'controller';
  else if (cat === 'mixer') base = 'mixer';
  else if (cat === 'player') base = 'player';
  else if (cat === 'turntable') base = PHASE >= 2 ? 'turntable' : 'player';
  else base = decksDeclared >= 1 && chDeclared >= 2 ? 'controller' : 'addon';

  /* physical decks */
  const jogRows = rows('jog_wheel', 'motorized_platter', 'turntable_platter');
  const jogCount = jogRows.reduce((s, k) => s + (k.per_deck && cnt(k) === 1 && decksDeclared >= 2 && cat !== 'player' ? 2 : cnt(k)), 0);
  let pd = 0;
  if (base === 'controller') pd = jogCount > 0 ? clamp(jogCount, 1, 4) : clamp(decksDeclared || 2, 1, 2);
  else if (base === 'player') pd = clamp(jogCount || 1, 1, 2);
  else if (base === 'turntable') pd = 1;
  if (base === 'controller' && decksDeclared > 0) pd = Math.min(pd, decksDeclared);
  if (base === 'controller' && pd === 3) pd = 2;
  // a battle mixer carries a pad block per channel: deck parts on a mixer are allowed (no play button asked)
  const mixerPads = base === 'mixer' && rows('performance_pad').length > 0 && PHASE >= 2;
  if (mixerPads) pd = 2;
  const perDeck = (k) => {
    const n = cnt(k);
    return Math.max(1, pd > 1 && (k.per_deck || n % pd === 0) && n >= pd ? Math.round(n / pd) : n);
  };

  const dk = []; // per deck: [type, params]
  const g = []; // global: [type, params]
  const leftovers = []; // { kind, n, legend }
  const tw = v(c.body?.width_mm); const td = v(c.body?.depth_mm);
  const small = tw !== null && tw < 400 && base === 'controller';

  /* ---------------- deck parts ---------------- */
  let motorized = false;
  const isTurntable = cat === 'turntable';
  if ((pd > 0 || isTurntable) && !mixerPads) {
    /* jog / platter */
    const jr = jogRows[0];
    const dia = jr ? v(jr.geometry?.diameter_mm) : null;
    motorized = jogRows.some((k) => k.type !== 'jog_wheel' || k.mechanism?.motorized === true);
    const disp = rows('jog_display');
    const lit = jr ? lc(jr.appearance?.lighting) : '';
    const tags = jr ? lc((jr.template_tags ?? []).join(' ') + ' ' + (jr.geometry?.profile ?? '') + ' ' + (jr.appearance?.surface ?? '')) : '';
    if (isTurntable && PHASE >= 2) {
      const p = {};
      if (dia && Math.abs(dia - 254) <= 10) p.size = '10in';
      else if (dia && Math.abs(dia - 178) <= 10) p.size = '7in';
      else if (dia && !(Math.abs(dia - 332) <= 12 || Math.abs(dia - 305) <= 10)) { p.size = 'custom'; p.diameter = Math.round(clamp(dia, 170, 340)); }
      if (/belt[- ]dr/.test(all)) p.drive = 'belt';
      if (/\b78\b/.test(all)) p.buttons = 'start-33-45-78';
      if (!/strobe/.test(all) && comps.length >= 6) p.strobe = false;
      if (!/target light|stylus (light|illum)|pop-?up/.test(all) && comps.length >= 6) p.targetLight = false;
      dk.push(['platter', p]);
    } else {
      const p = {};
      const d0 = dia ?? (isTurntable ? 305 : base === 'player' ? 206 : small ? 100 : tw !== null && tw < 520 ? 127 : tw !== null && tw > 680 ? 178 : 152);
      const [nd, name] = nearest(d0, JOG_SIZES);
      if (Math.abs(nd - d0) <= 7) p.size = name; else { p.size = 'custom'; p.diameter = Math.round(clamp(d0, 30, 340)); }
      if (motorized) { p.motorized = true; p.top = 'vinyl'; p.ring = 'none'; } else if (/vinyl/.test(tags)) p.top = 'vinyl';
      else if (/textured top|rubber\w* top|plastic top|textured plastic top/.test(tags)) p.top = 'textured';
      if (disp.length) p.center = 'lcd'; else if (!motorized && /led|light|illum/.test(lit) && /cent|marker|needle|position/.test(lit + tags)) p.center = 'led-marker';
      if (!motorized) p.ring = /ring|halo|illuminat|rgb/.test(lit) ? 'led-ring' : 'none';
      if (jr && (jr.mechanism?.feel_adjust ?? []).length > 0) p.tensionAdjust = true;
      if (/knurl/.test(tags)) p.side = 'knurled'; else if (/groove|finger/.test(tags)) p.side = 'finger-grooves'; else if (/rib/.test(tags)) p.side = 'ribbed';
      if (/\bslip\b/.test(names)) p.slipButton = true;
      if (/vinyl (mode|button)|jog mode/.test(names)) p.vinylButton = true;
      dk.push(['jog', p]);
    }
    jogRows.forEach((k, i) => mark(k, i === 0 && dia ? 'mapped' : 'approximated', isTurntable && PHASE >= 2 ? 'platter' : 'jog'));
    disp.forEach((k) => mark(k, 'mapped', 'jog (center screen)'));
    if (!jr) flags.push('jog assumed');

    /* tonearm */
    const arms = rows('tonearm');
    if (isTurntable && PHASE >= 2) { const at = lc(arms[0]?.name) + lc(arms[0]?.geometry?.profile) + lc(arms[0]?.geometry?.shape) + text; dk.push(['tonearm', /straight/.test(at) && !/s-shape|s shape/.test(at) ? { shape: 'straight' } : /j-shape|j shape/.test(at) ? { shape: 'j' } : {}]); arms.forEach((k) => mark(k, 'mapped', 'tonearm')); if (!arms.length) flags.push('tonearm assumed'); }
    else arms.forEach((k) => mark(k, 'dropped'));

    /* tempo */
    const pf = rows('pitch_fader');
    {
      const k = pf[0];
      const tr = k ? v(k.geometry?.travel_mm) : null;
      const p = {};
      const t0 = tr ?? (isTurntable || base === 'player' ? 100 : small ? 45 : 60);
      if (Math.abs(t0 - 45) <= 5) p.travel = 'short'; else if (Math.abs(t0 - 60) <= 6) p.travel = 'standard'; else if (Math.abs(t0 - 100) <= 8) p.travel = 'long';
      else { p.travel = 'custom'; p.travelMm = Math.round(clamp(t0, 20, 130)); }
      if (k && /horizontal/.test(nm(k) + lc(k.geometry?.profile))) p.orientation = 'horizontal';
      if (!/key ?lock|master tempo|key sync/.test(all)) p.keylock = false;
      if (!/range|\u00b1|\+\/-/.test(all)) p.rangeButton = false;
      if (/pitch bend (button|\+|-)|bend buttons/.test(all)) p.pitchBend = true;
      if (/reset|quartz/.test(all)) p.reset = true;
      if (isTurntable) { p.detent = true; }
      if (k || base !== 'addon') dk.push(['tempo', p]);
      pf.forEach((x, i) => mark(x, i === 0 && tr ? 'mapped' : 'approximated', 'tempo'));
      if (!k) flags.push('tempo assumed');
    }

    /* transport */
    const tb = rows('transport_button');
    {
      const k = tb[0];
      const p = {};
      const round = k ? /round|circ/.test(lc(k.geometry?.shape)) : base === 'player';
      p.style = small ? 'compact' : round ? 'club-round' : 'controller-rect';
      if (isTurntable) { p.style = 'controller-rect'; p.sync = false; }
      else if (!/sync/.test(all)) p.sync = false;
      if (/shift/.test(all)) p.shift = true;
      const onPlatter = isTurntable && PHASE >= 2;
      if (!onPlatter) dk.push(['transport', p]);
      tb.forEach((x) => mark(x, 'mapped', onPlatter ? 'platter (start/stop and speed buttons)' : 'transport'));
      if (!k && !onPlatter) flags.push('play and cue assumed');
    }

  }
  {
    /* pads */
    const pads = rows('performance_pad');
    if (pads.length && base !== 'addon' && pd > 0) {
      const k = pads[0];
      const gs = lc(k.geometry?.grid);
      const per = perDeck(k);
      const m = /(\d+)\s*x\s*(\d+)/.exec(gs);
      let grid = m ? `${m[1]}x${m[2]}` : per >= 16 ? '4x4' : per >= 8 ? '2x4' : per >= 5 ? '2x4' : per === 4 ? '1x4' : '2x2';
      let exact = true;
      {
        const [r, cc] = grid.split('x').map(Number);
        if (!(r >= 1 && r <= 8 && cc >= 1 && cc <= 16)) { exact = false; grid = r * cc >= 16 ? '4x4' : '2x4'; }
        else if (m && r * cc > per * 1.5 && per >= 2) { exact = false; grid = per >= 16 ? '4x4' : per >= 8 ? '2x4' : per >= 4 ? '1x4' : '2x2'; }
      }
      const w = v(k.geometry?.width_mm);
      const p = { grid };
      p.padSize = w === null ? (small ? 'small' : 'medium') : w < 24 ? 'small' : w < 28.5 ? 'medium' : 'large';
      if (/velocity/.test(lc(k.mechanism?.specs) + lc(k.mechanism?.technology) + lc((k.template_tags ?? []).join(' '))) && !/not velocity|non-velocity|no velocity/.test(lc(k.mechanism?.specs) + lc(k.mechanism?.technology))) p.velocity = true;
      const lightTxt = lc(k.appearance?.lighting);
      if (/none|unlit/.test(lightTxt) && !/rgb|backlit|led/.test(lightTxt)) p.led = 'none'; else if (!/rgb|multi|colou?r/.test(lightTxt)) p.led = 'single';
      p.modes = /pad mode|mode (button|select)/.test(all) ? (per >= 8 && !small ? '4' : '4') : 'none';
      dk.push(['pads', p]);
      pads.forEach((x, i) => mark(x, i === 0 && exact ? 'mapped' : 'approximated', 'pads'));
    }
  }

  /* ---------------- walk the generic rows ---------------- */
  const strip = {}; // channel strip params
  let eqPer = 0; let rotary = false;
  let chRows = rows('channel_fader');
  let nch = base === 'mixer' ? Math.max(chDeclared, 2) : base === 'controller' ? chDeclared : 0;
  if (base === 'controller' && nch === 0 && chRows.length) nch = clamp(cnt(chRows[0]), 2, 4);
  if (base === 'addon' && chDeclared >= 2 && chRows.length && PHASE < 2) nch = 0;
  const realCh = nch;
  if (nch > MAX_CHANNELS) { flags.push(`${nch} channels shown as ${MAX_CHANNELS}`); nch = MAX_CHANNELS; }
  const used = { loop: null, stems: false, hotcues: null, search: null, deckDisplay: null, mainDisplay: null, browse: null, master: {}, mic: null, fx: [], xf: null, deckSelect: decksDeclared > pd && pd > 0 && base === 'controller' };
  const wantMaster = base === 'mixer' || nch > 0;

  if (/rotary/.test(text) && base === 'mixer') {
    const faderNames = lc(chRows.map((k) => k.name).join(' '));
    rotary = chRows.length === 0 || /rotary|knob|dial/.test(faderNames);
  }

  const dpd = mixerPads ? 0 : pd; // decks that are real decks (a battle mixer's pad blocks are not)
  for (const k of comps) {
    const n = nm(k); const count = cnt(k);
    switch (k.type) {
      case 'jog_wheel': case 'motorized_platter': case 'turntable_platter': case 'jog_display': case 'tonearm':
      case 'pitch_fader': case 'transport_button':
        if (dpd === 0 && !isTurntable) {
          if (k.type === 'pitch_fader' ) { leftovers.push({ kind: 'fader', n: count, legend: 'Pitch', k }); }
          else if (k.type === 'transport_button') { leftovers.push({ kind: 'button', n: count, legend: 'Play', k }); }
          else if (k.type === 'jog_wheel') { leftovers.push({ kind: 'encoder', n: count, legend: 'Jog', big: true, k }); }
          else mark(k, 'dropped');
        }
        break;
      case 'performance_pad':
        if (base === 'addon' || pd === 0) leftovers.push({ kind: 'pad', n: count, grid: lc(k.geometry?.grid), k });
        break;
      case 'channel_fader': {
        if (nch === 0) { leftovers.push({ kind: 'fader', n: count, legend: 'Level', travel: v(k.geometry?.travel_mm), k }); break; }
        const tr = v(k.geometry?.travel_mm);
        if (!rotary) {
          if (tr === null || Math.abs(tr - 60) <= 4) strip.travel = tr === null && (small || base === 'controller') ? '45' : '60';
          else if (Math.abs(tr - 45) <= 4) strip.travel = '45';
          else if (Math.abs(tr - 30) <= 3) strip.travel = '30';
          else if (Math.abs(tr - 100) <= 5) strip.travel = '100';
          else { strip.travel = 'custom'; strip.travelMm = Math.round(clamp(tr, 30, 100)); }
          if (/magnetic|magvel|mag four|contactless|innofader|non-contact/.test(lc(k.mechanism?.technology) + n)) strip.faderTech = 'magnetic';
        }
        mark(k, tr !== null || rotary ? 'mapped' : 'approximated', 'channel-strip');
        break;
      }
      case 'crossfader': {
        const p = {};
        const tech = lc(k.mechanism?.technology) + n;
        if (/magnetic|magvel|mag four|mag three|contactless|innofader|non-contact|optical/.test(tech)) p.tech = 'magnetic';
        if (/reverse|hamster/.test(all)) p.reverse = true;
        if (/tension|feeling adjust|feel adjust/.test(lc((k.mechanism?.feel_adjust ?? []).join(' ')))) p.tension = true;
        if (/cut[- ]in|cut lag/.test(all)) p.cutIn = true;
        if (!/curve|contour|slope/.test(all)) p.curve = false;
        const tr = v(k.geometry?.travel_mm);
        if (tr !== null && Math.abs(tr - 30) <= 3) p.travel = '30'; else if (tr !== null && Math.abs(tr - 60) <= 3) p.travel = '60';
        else if (tr !== null && Math.abs(tr - 45) > 3) { p.travel = 'custom'; p.travelMm = Math.round(clamp(tr, 20, 75)); }
        if (used.xf) { mark(k, 'dropped'); break; }
        used.xf = p; mark(k, 'mapped', 'crossfader');
        break;
      }
      case 'knob': {
        const perCh = nch > 0 ? count / Math.max(realCh, 1) : 0;
        if (nch > 0 && /\beq\b|equali|hi\b.*\blow|high.*low|treble|bass|isolator|3-band|2-band|4-band|tone/.test(n) && !/mic|master isolator|master 3-band|main isolator/.test(n)) {
          const withTrim = /trim|gain|level/.test(n);
          let bands = Math.round(perCh) - (withTrim ? 1 : 0) - (/filter|colou?r/.test(n) ? 1 : 0);
          const m = /(\d)-band/.exec(n); if (m) bands = Number(m[1]);
          if (bands >= 2 && bands <= 4) eqPer = Math.max(eqPer, bands);
          if (/isolator/.test(n) && !/\beq\b|equali/.test(n)) strip.eq = 'isolator';
          if (withTrim) strip.trim = true;
          if (/filter|colou?r/.test(n)) strip.filter = true;
          mark(k, bands >= 2 && bands <= 4 ? 'mapped' : 'approximated', 'channel-strip (EQ)');
        } else if (nch > 0 && /trim|gain/.test(n) && !/mic|master|booth|phones/.test(n)) { strip.trim = true; mark(k, 'mapped', 'channel-strip (trim)'); }
        else if (nch > 0 && /filter|colou?r fx|color|sweep/.test(n) && count >= Math.min(2, nch) && !/master|mic/.test(n)) { strip.filter = true; mark(k, 'mapped', 'channel-strip (filter)'); }
        else if (rotary && nch > 0 && /level|volume|channel|rotary fader|input/.test(n) && count >= Math.min(nch, realCh) && !/master|booth|mic|phones|headphone|cue/.test(n)) { mark(k, 'mapped', 'channel-strip (rotary level)'); }
        else if (wantMaster && /master|booth|headphone|phones|cue ?mix|cue vol|cue level|monitor|main\b|output level|balance/.test(n) && !/mic/.test(n.replace(/monitor/g, ''))) {
          if (/booth|monitor/.test(n)) used.master.booth = true;
          if (/cue ?mix|cue\/master|mixing|cue-master|headphone.*mix|phones.*mix/.test(n)) used.master.phonesMix = true;
          used.master.any = true;
          mark(k, 'mapped', 'master');
        } else if (/\bmic\b|microphone|talkover/.test(n) && base !== 'addon') { used.mic ??= {}; if (/eq|tone|hi|low|bass|treble/.test(n)) used.mic.eq = true; mark(k, 'mapped', 'mic'); }
        else if (/jog|tension|feeling|torque|brake|stop time|start time|vinyl speed/.test(n) && dpd > 0) { const j = dk.find((x) => x[0] === 'jog'); if (j) j[1].tensionAdjust = true; mark(k, j ? 'mapped' : 'dropped', j ? 'jog (feel adjust)' : undefined); }
        else if (/crossfader|curve|contour/.test(n) && used.xf !== undefined && (base === 'mixer' || nch > 0)) { used.xfCurve = true; mark(k, 'mapped', 'crossfader (curve)'); }
        else if (/fx|effect|depth|dry|wet|param|echo|reverb|delay|time\b|feedback/.test(n) && base !== 'addon') { used.fx.push({ knobs: count, k }); mark(k, 'mapped', 'fx-unit'); }
        else leftovers.push({ kind: 'knob', n: count, legend: k.name, dia: v(k.geometry?.diameter_mm), grid: lc(k.geometry?.grid), k });
        break;
      }
      case 'rotary_encoder':
        if (/loop|beat ?jump|move/.test(n) && dpd > 0) { used.loop = used.loop === 'buttons' ? 'both' : used.loop ?? 'encoder'; if (/jump|move/.test(n)) used.beatJump = true; mark(k, 'mapped', 'loop'); }
        else if (/brows|library|select|scroll|navigat|track/.test(n) && base !== 'addon') { used.browse ??= {}; mark(k, 'mapped', 'browse'); }
        else if (/fx|effect|beat|param|time/.test(n) && base !== 'addon') { used.fx.push({ k }); mark(k, 'mapped', 'fx-unit'); }
        else leftovers.push({ kind: 'encoder', n: count, legend: k.name, grid: lc(k.geometry?.grid), k });
        break;
      case 'browse_encoder':
        if (base === 'addon') { leftovers.push({ kind: 'encoder', n: count, legend: 'Browse', browse: true, k }); break; }
        used.browse ??= {};
        if (/ring|illum|led/.test(lc(k.appearance?.lighting)) && !/none/.test(lc(k.appearance?.lighting))) used.browse.ledRing = true;
        { const d = v(k.geometry?.diameter_mm); if (d !== null) used.browse.dia = d; }
        mark(k, 'mapped', 'browse');
        break;
      case 'button':
        if (/\bload\b/.test(n) && base !== 'addon') { used.browse ??= {}; used.browse.loads = true; mark(k, 'mapped', 'browse (load)'); }
        else if (dpd > 0 && /hot ?cue/.test(n) && (base === 'player' || !dk.some((x) => x[0] === 'pads'))) { used.hotcues = { n: perDeck(k) }; mark(k, 'mapped', 'hotcues'); }
        else if (dpd > 0 && /loop|beat ?jump|reloop|in\/out/.test(n)) { used.loop = used.loop === 'encoder' ? 'both' : used.loop ?? 'buttons'; if (/jump/.test(n)) used.beatJump = true; mark(k, 'mapped', 'loop'); }
        else if (dpd > 0 && /stem|track separation|part (iso|select|button)|acapella|instrumental/.test(n)) { used.stems = true; mark(k, 'mapped', 'stems'); }
        else if (dpd > 0 && /pad mode|mode (button|select)|performance mode|hot ?cue|sampler|roll|slicer/.test(n)) { const p = dk.find((x) => x[0] === 'pads'); if (p) p[1].modes = count / pd >= 8 ? '8' : '4'; mark(k, p ? 'mapped' : 'dropped', p ? 'pads (modes)' : undefined); }
        else if (dpd > 0 && /shift|sync|play|cue\b|start|stop|33|45|78|reverse|rpm/.test(n) && !/headphone|pfl|channel cue|cue button.*channel/.test(n)) { const t = dk.find((x) => x[0] === 'transport'); if (t && /shift/.test(n)) t[1].shift = true; mark(k, 'mapped', t ? 'transport' : 'platter (start/stop and speed buttons)'); }
        else if (dpd > 0 && /slip|vinyl|jog mode|scratch|censor/.test(n)) { const j = dk.find((x) => x[0] === 'jog'); if (j) { if (/slip/.test(n)) j[1].slipButton = true; if (/vinyl|scratch|jog mode/.test(n)) j[1].vinylButton = true; } mark(k, j ? 'mapped' : 'dropped', j ? 'jog (buttons)' : undefined); }
        else if (dpd > 0 && /key ?lock|master tempo|tempo range|range|pitch bend|key (sync|shift)|tempo reset|quartz/.test(n)) { const t = dk.find((x) => x[0] === 'tempo'); if (t) { if (/key ?lock|master tempo|key/.test(n)) delete t[1].keylock; if (/range/.test(n)) delete t[1].rangeButton; if (/bend/.test(n)) t[1].pitchBend = true; if (/reset|quartz/.test(n)) t[1].reset = true; } mark(k, 'mapped', 'tempo (buttons)'); }
        else if (dpd > 0 && /deck (select|switch|1|2|3|4|a|b|c|d)|layer/.test(n)) { used.deckSelect = used.deckSelect || base === 'controller'; mark(k, 'mapped', 'deck-select'); }
        else if (dpd > 0 && /search|track (skip|search)|skip|previous|next|needle/.test(n)) { used.search ??= { strip: 'none' }; used.search.trackButtons = true; mark(k, 'mapped', 'search'); }
        else if (nch > 0 && /headphone|pfl|\bcue\b|monitor/.test(n)) { strip.cue = true; mark(k, 'mapped', 'channel-strip (cue)'); }
        else if (nch > 0 && /fx (assign|on|1|2)|assign/.test(n)) { strip.fxAssign = true; mark(k, 'mapped', 'channel-strip (FX assign)'); }
        else if (/fx|effect|beat\b|tap|on\/off|param/.test(n) && base !== 'addon') { used.fx.push({ k }); mark(k, 'mapped', 'fx-unit'); }
        else if (/back|view|brows|library|menu|utility|tag/.test(n) && base !== 'addon') { used.browse ??= {}; mark(k, 'mapped', 'browse (buttons)'); }
        else if (/mic|talkover/.test(n) && base !== 'addon') { used.mic ??= {}; mark(k, 'mapped', 'mic'); }
        else leftovers.push({ kind: 'button', n: count, legend: k.name, grid: lc(k.geometry?.grid), k });
        break;
      case 'paddle_lever':
        if (base === 'addon') { leftovers.push({ kind: 'switch', n: count, legend: 'FX', paddle: true, k }); break; }
        if ((base === 'player' || base === 'turntable') && !/fx|effect/.test(n)) { mark(k, 'mapped', 'jog / tempo (direction or speed lever)'); break; }
        used.paddles = Math.max(used.paddles ?? 0, count); mark(k, 'mapped', 'fx-unit (paddles)');
        break;
      case 'fx_unit':
        if (base === 'addon') { leftovers.push({ kind: 'knob', n: 4, legend: 'FX', k }); break; }
        used.fx.push({ unit: true, n: count, perDeck: Boolean(k.per_deck), name: n, k }); mark(k, 'mapped', 'fx-unit');
        break;
      case 'touch_strip':
        if (dpd > 0 && (k.per_deck || count >= pd || /needle|search|strip search/.test(n))) {
          const len = Math.max(v(k.geometry?.width_mm) ?? 0, v(k.geometry?.depth_mm) ?? 0);
          used.search ??= {};
          if (len >= 60) { used.search.strip = 'custom'; used.search.stripMm = Math.round(clamp(len / 5, 12, 44)) * 5; } else used.search.strip = 'medium';
          mark(k, len >= 60 ? 'mapped' : 'approximated', 'search (needle strip)');
        } else leftovers.push({ kind: 'strip', n: count, legend: k.name, len: Math.max(v(k.geometry?.width_mm) ?? 0, v(k.geometry?.depth_mm) ?? 0), k });
        break;
      case 'screen': {
        const w = v(k.geometry?.width_mm); const d = v(k.geometry?.depth_mm);
        const diag = w && d ? Math.hypot(w, d) / 25.4 : null;
        const touch = /touch/.test(n + lc(k.mechanism?.technology));
        if ((base === 'mixer' && (diag === null || diag < 3.6)) || (diag !== null && diag < 2.6 && nch > 0 && /fx|bpm|beat|effect/.test(n))) { used.fxScreen = true; mark(k, 'mapped', 'fx-unit (screen)'); }
        else if (dpd > 0 && (base === 'player' || k.per_deck || (count >= pd && pd > 1)) && (diag === null || diag >= 1.8) && !used.deckDisplay) {
          used.deckDisplay = { size: nearest(diag ?? (base === 'player' ? 7 : 4.3), SCREEN_DECK)[1], ...(touch ? { touch: true } : {}) };
          if (count > pd && dpd > 0 && !used.mainDisplay && diag && diag >= 4) used.mainDisplay = { size: nearest(diag, SCREEN_MAIN)[1], ...(touch ? { touch: true } : {}) };
          mark(k, diag ? 'mapped' : 'approximated', 'deck-display');
        } else if ((diag === null || diag >= 3.6) && !used.mainDisplay && base !== 'addon') {
          used.mainDisplay = { size: nearest(diag ?? 7, SCREEN_MAIN)[1], ...(touch ? {} : { touch: false }) };
          if (diag && Math.abs(nearest(diag, SCREEN_MAIN)[0] - diag) > 0.6) { used.mainDisplay.size = 'custom'; used.mainDisplay.diagonal = Math.round(clamp(diag, 4, 13) * 10) / 10; }
          mark(k, diag ? 'mapped' : 'approximated', 'main-display');
        } else leftovers.push({ kind: 'screen', n: Math.min(count, 2), legend: k.name, diag, touch, k });
        break;
      }
      case 'vu_meter':
        if (wantMaster) {
          const seg = v(k.geometry?.grid) ?? (/(\d+)[- ]?(segment|led|step)/.exec(n + lc(k.geometry?.profile)) ?? [])[1];
          if (/channel|per[- ]channel|ch\b/.test(n) || count >= nch + 1 || (count >= nch && nch > 1)) used.chMeter = Number(seg) || 10;
          if (/master|main|output/.test(n) || count === 1 || count === 2 || count > nch) used.masterMeter = Number(seg) || 12;
          mark(k, 'mapped', 'channel-strip / master (meters)');
        } else leftovers.push({ kind: 'meter', n: Math.min(count, 2), legend: k.name, k });
        break;
      case 'switch':
        if (nch > 0 && /input|source|phono|line|usb/.test(n)) { strip.inputSelect = true; mark(k, 'mapped', 'channel-strip (input select)'); }
        else if (nch > 0 && /assign|thru/.test(n)) { strip.xfAssign = true; mark(k, 'mapped', 'channel-strip (crossfader assign)'); }
        else if (/reverse|curve|slope|contour|hamster/.test(n) && (base === 'mixer' || nch > 0)) { used.xfReverse = /reverse|hamster/.test(n); mark(k, 'mapped', 'crossfader (switches)'); }
        else if (dpd > 0 && /range|tempo|pitch|quartz|33|45|speed|brake|strobe|target|power|motor|torque|start|stop/.test(n)) { mark(k, 'mapped', isTurntable ? 'transport / tempo (speed and range)' : 'tempo (range)'); }
        else leftovers.push({ kind: 'switch', n: count, legend: k.name, k });
        break;
      case 'mic_section':
        if (base === 'addon') { mark(k, 'dropped'); break; }
        used.mic ??= {}; if (count >= 2 || /mic ?2|two mic|dual/.test(n)) used.mic.mics = '2'; if (/eq|tone|hi|low/.test(n)) used.mic.eq = true;
        mark(k, 'mapped', 'mic');
        break;
      case 'headphone_section':
        if (wantMaster) { used.master.any = true; used.master.phones = true; if (/mix|blend|cue\/m/.test(n)) used.master.phonesMix = true; mark(k, 'mapped', 'master (headphones)'); }
        else leftovers.push({ kind: 'knob', n: 1, legend: 'Phones', fn: 'phones', k });
        break;
      case 'led_indicator':
        mark(k, 'dropped');
        break;
      default: {
        if (/slider|fader/.test(n) && v(k.geometry?.travel_mm)) leftovers.push({ kind: 'fader', n: count, legend: k.name, travel: v(k.geometry?.travel_mm), k });
        else if (/x[- /]?y|touch ?pad|touchpad/.test(n)) leftovers.push({ kind: 'xy', n: 1, legend: k.name, k });
        else mark(k, 'dropped');
      }
    }
  }

  /* ---------------- assemble deck parts ---------------- */
  if (dpd > 0) {
    if (!used.loop && /\bloop/.test(all) && !isTurntable) { used.loop = 'buttons'; }
    if (used.loop) dk.unshift(['loop', { ...(used.loop !== 'buttons' ? { variant: used.loop } : {}), ...(used.beatJump || /beat ?jump/.test(all) ? { beatJump: true } : {}) }]);
    if (used.deckSelect) dk.unshift(['deck-select', pd < decksDeclared ? { layer: true } : {}]);
    if (!used.stems && /stems?\b|track separation/.test(text) && !isTurntable) used.stems = true;
    if (used.stems) dk.push(['stems', {}]);
    if (used.hotcues) dk.push(['hotcues', { count: used.hotcues.n >= 6 ? '8' : '4', ...(small ? { size: 'small' } : {}) }]);
    else if (base === 'player' && !isTurntable && !dk.some((x) => x[0] === 'pads') && /hot ?cue/.test(all)) dk.push(['hotcues', { count: /8 hot|eight hot/.test(all) ? '8' : '4' }]);
    if (used.search) { const p = { ...used.search }; if (!p.trackButtons) p.trackButtons = false; dk.push(['search', p]); }
    if (used.deckDisplay) dk.unshift(['deck-display', used.deckDisplay]);
  }

  /* ---------------- mixer section ---------------- */
  let strips = null;
  if (nch > 0) {
    const p = { ...strip };
    if (rotary) { p.level = 'rotary'; delete p.travel; delete p.travelMm; if (/isolator/.test(all)) p.eq ??= 'isolator'; }
    if (!p.eq) { const bands = eqPer || (/2-band|two-band/.test(all) ? 2 : /4-band|four-band/.test(all) ? 4 : 3); if (bands !== 3) p.eq = String(bands); }
    if (!p.travel && !rotary) p.travel = chRows.length === 0 && base === 'mixer' && !small ? '60' : '45';
    if (p.travel === '60') delete p.travel;
    const knobText = names;
    if (comps.length >= 8) {
      if (!p.trim && !/trim|gain/.test(knobText)) p.trim = false; else delete p.trim;
      if (!p.filter && !/filter|colou?r|sweep/.test(all)) p.filter = false; else delete p.filter;
    } else { delete p.trim; if (!/filter|colou?r/.test(all) && small) p.filter = false; else delete p.filter; }
    delete p.cue;
    const seg = used.chMeter;
    if (seg) { const s = nearest(seg, [[5, '5'], [10, '10'], [15, '15']])[1]; if (s !== '10') p.meter = s; }
    else if (comps.length >= 8 || small) p.meter = 'none';
    const perW = tw ? tw / (base === 'mixer' ? nch + 1.6 : 99) : 99;
    if (base === 'mixer' && perW < 42) p.width = '38'; else if (base === 'mixer' && nch <= 2 && tw && tw >= 250) p.width = '50';
    if (rotary) p.knobCap = /alumin|metal/.test(all) ? 'aluminum' : 'fat';
    strips = [nch, p];
  }
  const noXfader = /no crossfader|without (a )?crossfader|crossfader-less/.test(text);
  if (!used.xf && (base === 'mixer' || nch >= 2) && !rotary && !noXfader && comps.length < 8) { used.xf = {}; flags.push('crossfader assumed'); }
  if (used.xf && (base === 'mixer' || base === 'controller')) {
    const p = { ...used.xf };
    if (used.xfCurve) delete p.curve;
    if (used.xfReverse) p.reverse = true;
    if (strip.faderTech === 'magnetic' && !p.tech && /scratch|battle/.test(text)) p.tech = 'magnetic';
    g.push(['crossfader', p]);
  }
  if (wantMaster) {
    const p = {};
    const booth = Boolean(used.master.booth) || /booth/.test(all) || (c.io ?? []).some((x) => /booth/.test(lc(x.type)));
    if (!booth) p.booth = false;
    if (comps.length >= 8 && !used.master.phonesMix && !/cue ?mix|cue\/master|mixing/.test(all)) p.phonesMix = false;
    if (!used.masterMeter && comps.length >= 8) p.meter = false;
    else if (used.masterMeter) { const s = nearest(used.masterMeter, [[10, '10'], [12, '12'], [15, '15']])[1]; if (s !== '12') p.meterSegments = s; }
    if (rotary) p.knobCap = strips[1].knobCap;
    g.push(['master', p]);
  }
  if (used.mic && (base === 'mixer' || nch > 0 || base === 'controller')) {
    const p = {};
    if (used.mic.mics) p.mics = '2';
    if (!used.mic.eq) p.eq = false;
    g.push(['mic', p]);
  }
  /* effects */
  const units = used.fx.filter((f) => f.unit);
  if (base !== 'addon' && (units.length || used.paddles || used.fx.length >= 2)) {
    const first = units[0];
    const nUnits = first ? clamp(first.perDeck || first.n >= 2 ? 2 : 1, 1, 2) : 1;
    const name = first ? first.name : '';
    let variant = used.paddles ? 'paddles' : /beat ?fx|beat effect/.test(name + all) || base === 'mixer' ? 'beat-fx' : /touch|x-?pad|xy/.test(name) ? 'touch' : 'knobs';
    if (used.paddles && nUnits === 2 && /knob/.test(name)) variant = 'knobs';
    for (let i = 0; i < (variant === 'paddles' || variant === 'beat-fx' ? 1 : nUnits); i++) {
      const p = { variant };
      if (variant === 'beat-fx') { delete p.variant; if (!used.fxScreen && comps.length >= 8 && !/display|screen|lcd|oled/.test(name)) p.screen = false; }
      if (variant === 'paddles' && used.paddles >= 2) p.paddles = '2';
      g.push(['fx-unit', p]);
    }
    if (used.paddles && variant !== 'paddles') g.push(['fx-unit', { variant: 'paddles', ...(used.paddles >= 2 ? { paddles: '2' } : {}) }]);
  }
  /* browse */
  const standalone = Boolean(c.standalone) || base === 'player';
  if (!used.browse && base !== 'addon' && base !== 'turntable' && !isTurntable && (base === 'controller' || (base === 'player' && standalone)) && (comps.length < 8 || standalone)) { used.browse = {}; flags.push('browse knob assumed'); }
  if (used.browse && !isTurntable && base !== 'addon') {
    const p = {};
    const loads = base === 'controller' ? (decksDeclared > 2 || pd > 2 ? '4' : '2') : '0';
    if (loads !== '2') p.loads = loads;
    if (base === 'controller' && comps.length >= 8 && !used.browse.loads && !/\bload\b/.test(all)) p.loads = '0';
    if (used.browse.ledRing) p.ledRing = true;
    const d = used.browse.dia;
    if (d) { const [nd, name] = nearest(d, [[20, '20'], [24, '24'], [30, '30']]); if (Math.abs(nd - d) <= 2) { if (name !== '24') p.size = name; } else { p.size = 'custom'; p.sizeMm = Math.round(clamp(d, 16, 36)); } }
    if (small) { p.back = false; p.view = false; }
    g.push(['browse', p]);
  }
  if (used.mainDisplay && base !== 'addon') g.push(['main-display', used.mainDisplay]);
  if ((base === 'player' || (base === 'controller' && Boolean(c.standalone))) && !isTurntable && !used.mainDisplay && !used.deckDisplay) {
    if (base === 'player') dk.unshift(['deck-display', { size: small ? '4.3in' : '7in' }]);
    else g.push(['main-display', { size: '7' }]);
    flags.push('screen assumed');
  }

  /* ---------------- leftovers: nearest generic part ---------------- */
  let singles = 0;
  const single = (type, params, k, exact) => {
    if (singles >= MAX_SINGLES) return false;
    singles += 1;
    g.push([type, params, 1]);
    return true;
  };
  // only our own generic words are printed on the faceplate: maker names for controls can be trade marks
  const GENERIC = new Set(['Pitch', 'Play', 'Level', 'Jog', 'Browse', 'Phones', 'FX', 'XY']);
  const leg = (s) => (GENERIC.has(s) ? s : '');
  const gridOf = (l, n) => {
    const m = /(\d+)\s*x\s*(\d+)/.exec(l.grid ?? '');
    if (m && Number(m[1]) * Number(m[2]) >= n * 0.5) return [Number(m[1]), Number(m[2])];
    const rws = n <= 4 ? 1 : n <= 10 ? 2 : n <= 24 ? Math.round(Math.sqrt(n / 2)) || 2 : Math.round(Math.sqrt(n));
    return [rws, Math.ceil(n / rws)];
  };
  for (const l of leftovers) {
    const k = l.k; const n = l.n;
    if (PHASE >= 2) {
      const [r, cc] = gridOf(l, n);
      const rr = clamp(r, 1, 8); const cl = clamp(cc, 1, 16);
      const grids = clamp(Math.round(n / (rr * cl)), 1, 4);
      const exact = rr * cl * grids === n;
      const title = leg(l.legend);
      const T = title && l.kind !== 'pad' ? { title } : {};
      if (l.kind === 'knob' && n >= 2) { const d = l.dia ?? 15; for (let q = 0; q < grids; q++) g.push(['knob-bank', { rows: rr, cols: cl, ...(d >= 26 ? { size: 'xl' } : d >= 19 ? { size: 'large' } : d <= 11 ? { size: 'small' } : {}), ...T }, 1]); mark(k, exact ? 'mapped' : 'approximated', 'knob-bank'); continue; }
      if (l.kind === 'fader' && n >= 2) { const t = l.travel ?? 60; g.push(['fader-bank', { count: clamp(n, 1, 16), ...(Math.abs(t - 60) <= 5 ? {} : Math.abs(t - 45) <= 5 ? { travel: '45' } : Math.abs(t - 100) <= 8 ? { travel: '100' } : Math.abs(t - 30) <= 5 ? { travel: '30' } : { travel: 'custom', travelMm: Math.round(clamp(t, 20, 125)) }), ...T }, 1]); mark(k, n <= 16 ? 'mapped' : 'approximated', 'fader-bank'); continue; }
      if (l.kind === 'pad' && n >= 2) { for (let q = 0; q < grids; q++) g.push(['button-grid', { rows: rr, cols: cl, ...(rr * cl > 32 ? { size: 'medium' } : rr * cl > 16 ? { size: 'large' } : {}) }, 1]); mark(k, exact ? 'mapped' : 'approximated', 'button-grid (pads)'); continue; }
      if (l.kind === 'button' && n >= 2) { for (let q = 0; q < grids; q++) g.push(['button-grid', { rows: rr, cols: cl, style: 'rubber', size: 'medium', shape: 'wide', led: 'single', ...T }, 1]); mark(k, exact ? 'mapped' : 'approximated', 'button-grid'); continue; }
      if (l.kind === 'encoder' && n >= 2) { for (let q = 0; q < grids; q++) g.push(['encoder-bank', { rows: rr, cols: cl, ...(l.big ? { size: 'xl' } : {}), ...T }, 1]); mark(k, exact ? 'mapped' : 'approximated', 'encoder-bank'); continue; }
      if (l.kind === 'xy') { g.push(['xy-pad', {}, 1]); mark(k, 'mapped', 'xy-pad'); continue; }
    }
    const take = Math.min(n, l.kind === 'pad' ? 8 : 4);
    let placed = 0;
    for (let i = 0; i < take; i++) {
      let ok = false;
      const legend = leg(l.legend);
      if (l.kind === 'knob') { const d = l.dia ?? 15; ok = single('single-knob', { ...(l.fn ? { function: l.fn } : legend ? { legend } : {}), ...(d >= 26 ? { size: '30' } : d >= 19 ? { size: '22' } : d <= 12 ? { size: '11' } : {}) }); }
      else if (l.kind === 'button') ok = single('single-button', legend ? { legend } : {});
      else if (l.kind === 'pad') ok = single('single-pad', {});
      else if (l.kind === 'encoder') ok = single('single-encoder', { ...(l.browse ? { function: 'browse' } : legend ? { legend } : {}), ...(l.big ? { size: '28' } : {}) });
      else if (l.kind === 'fader') { const t = l.travel ?? 60; ok = single('single-fader', { ...(legend ? { legend } : {}), ...(Math.abs(t - 60) <= 5 ? {} : Math.abs(t - 45) <= 5 ? { travel: '45' } : Math.abs(t - 100) <= 8 ? { travel: '100' } : Math.abs(t - 30) <= 5 ? { travel: '30' } : { travel: 'custom', travelMm: Math.round(clamp(t, 20, 120)) }) }); }
      else if (l.kind === 'switch') ok = single('single-switch', { ...(l.paddle ? { style: 'paddle', function: 'fx-paddle' } : legend ? { legend } : {}) });
      else if (l.kind === 'strip') { const len = l.len || 100; ok = single('single-strip', { ...(legend ? { legend } : {}), ...(Math.abs(len - 100) <= 12 ? {} : Math.abs(len - 60) <= 10 ? { length: '60' } : Math.abs(len - 140) <= 12 ? { length: '140' } : { length: 'custom', lengthMm: Math.round(clamp(len, 40, 220)) }) }); }
      else if (l.kind === 'screen') { const dg = l.diag ?? 4.3; const [nd, name] = nearest(dg, SCREEN_SINGLE); ok = single('single-screen', { ...(Math.abs(nd - dg) <= 0.5 ? (name === '4.3' ? {} : { size: name }) : { size: 'custom', diagonal: Math.round(clamp(dg, 1.5, 13) * 10) / 10 }), ...(l.touch ? { touch: true } : {}) }); }
      else if (l.kind === 'meter') ok = single('single-meter', {});
      else if (l.kind === 'xy') ok = single('single-screen', { function: 'fx', touch: true, legend: 'XY' });
      if (!ok) break;
      placed += 1;
    }
    mark(k, placed === 0 ? 'dropped' : placed === n ? 'mapped' : 'approximated', placed === 0 ? undefined : `single-${l.kind === 'xy' ? 'screen' : l.kind}`);
  }

  /* an add-on with nothing mapped still needs a body with something on it */
  if (base === 'addon' && g.length === 0 && dk.length === 0) {
    flags.push('controls assumed from the kind of unit');
    if (cat === 'pads') g.push(...(PHASE >= 2 ? [['button-grid', { rows: 4, cols: 4, pad: true }]] : Array.from({ length: 8 }, () => ['single-pad', {}])));
    else if (cat === 'effects') g.push(...(PHASE >= 2 ? [['knob-bank', { rows: 1, cols: 4 }], ['button-grid', { rows: 1, cols: 4 }]] : [...Array.from({ length: 4 }, () => ['single-knob', { function: 'fx-param' }]), ['single-button', { function: 'fx-on' }]]));
    else if (/fader/.test(text)) g.push(['single-fader', { function: 'xfader', orientation: 'horizontal', travel: '45', cap: 'cross' }]);
    else g.push(...(PHASE >= 2 ? [['knob-bank', { rows: 2, cols: 4 }]] : Array.from({ length: 4 }, () => ['single-knob', {}])), ['single-button', {}]);
  }

  /* ---------------- patches ---------------- */
  const { chassis, look } = chassisOf(c, text);
  // a turntable's published height includes the dust cover and the tonearm: the plinth itself is about 100 mm at most
  if (isTurntable && chassis.height > 100) chassis.height = 100;
  const phones = Boolean(used.master.any || used.master.phones || wantMaster);
  const sy = systemOf(c, base, { turntable: isTurntable, text: all, motorized, strips: nch, booth: wantMaster && !g.find((x) => x[0] === 'master')?.[1].booth === false ? false : wantMaster, phones, mic: g.some((x) => x[0] === 'mic') });
  { const master = g.find((x) => x[0] === 'master'); sy.boothOut = Boolean(master && master[1].booth !== false && sy.audio !== 'none'); }
  if (base === 'controller' && c.category === 'all-in-one' && sy.mode === 'controller') { sy.mode = 'standalone'; sy.mediaSlots = Math.max(1, sy.mediaSlots); if (sy.audio === 'none') sy.audio = '4-out'; if (sy.power === 'usb-bus') sy.power = 'dc-adapter'; }

  const sizeConf = c.body?.width_mm?.c;
  const sizeKnown = tw !== null && td !== null && (sizeConf === 'pub' || sizeConf === '3p');
  const kw = [
    rotary ? 'rotary' : '', motorized ? 'motorized motorised' : '', /battle|scratch/.test(text) ? 'battle scratch' : '',
    sy.mode !== 'controller' ? 'standalone' : '', /stem/.test(text) ? 'stems' : '', isTurntable ? (/(direct)[- ]drive/.test(all) ? 'direct drive' : /belt/.test(all) ? 'belt drive' : '') : '',
    c.status === 'discontinued' ? 'discontinued classic' : 'current',
  ].filter(Boolean).join(' ');

  const partsWord = [];
  if (pd > 0 && !isTurntable) partsWord.push(`${decksDeclared > pd ? decksDeclared : pd} deck${(decksDeclared > pd ? decksDeclared : pd) === 1 ? '' : 's'}`);
  if (realCh > 0) partsWord.push(`${realCh} channel${realCh === 1 ? '' : 's'}`);
  const kind = { controller: 'Controller', 'all-in-one': 'Standalone all-in-one', mixer: rotary ? 'Rotary mixer' : 'Mixer', player: 'Media player', turntable: 'Turntable', pads: 'Pad controller', effects: 'Effects unit', modular: 'Modular controller', other: 'Add-on unit' }[cat];
  const blurb = `${kind}${partsWord.length ? `, ${partsWord.join(', ')}` : ''}${c.year_released ? `, ${c.year_released}` : ''}`;

  const fidelity = mappedRows >= 8 && flags.filter((f) => /shown as/.test(f)).length === 0 ? 1 : 0;
  stats.models[c.id] = { rows: comps.length, mapped: mappedRows, flags, msrp: v(c.msrp_usd), size: sizeConf ?? null };

  const rec = {
    i: c.id, b: c.brand, m: c.model,
    ...(c.year_released ? { y: c.year_released } : {}),
    c: cat, s: base,
    d: base === 'mixer' || base === 'addon' ? 0 : isTurntable || base === 'player' ? Math.max(pd, 1) : Math.max(decksDeclared, pd), n: realCh,
    w: tw ? Math.round(tw) : 0, dp: td ? Math.round(td) : 0, h: chassis.height ?? 0,
    k: sizeKnown ? 1 : 0, f: fidelity, p: 0, t: blurb, kw,
    x: { pd, dk, g, ...(strips ? { st: strips } : {}), ch: chassis, ...(Object.keys(look).length ? { lk: look } : {}), sy, tw: tw ? Math.round(tw) : 0, td: td ? Math.round(td) : 0 },
  };
  return rec;
}

const out = models.map(convert);
const ids = new Set(out.map((r) => r.i));
if (ids.size !== out.length) throw new Error('duplicate ids in the library');
writeFileSync(OUT, JSON.stringify(out));
writeFileSync(STATS, JSON.stringify(stats, null, 1));
const bytes = Buffer.byteLength(JSON.stringify(out));
console.log(`library: ${out.length} models, phase ${PHASE}, data.json ${(bytes / 1024).toFixed(1)} kB, detailed ${out.filter((r) => r.f).length}`);

// second half: build every record with the real engine (final body sizes, part counts, coverage report)
if (process.env.LIB_SKIP_FINALIZE !== '1') {
  const res = spawnSync('npx', ['vitest', 'run', 'src/core/library/finalize.gen.test.ts'], {
    cwd: resolve(ROOT, 'app'), env: { ...process.env, LIB_FINALIZE: '1' }, encoding: 'utf8',
  });
  const outText = `${res.stdout ?? ''}${res.stderr ?? ''}`;
  const sumFile = resolve(HERE, 'finalize-summary.txt');
  if (res.status === 0 && /1 passed/.test(outText) && existsSync(sumFile) && readFileSync(sumFile, 'utf8').trim()) console.log(readFileSync(sumFile, 'utf8').trim());
  else { console.error(outText.slice(-3000)); console.error('finalize did not run: data.json has no final sizes yet. Run: cd app && LIB_FINALIZE=1 npx vitest run src/core/library/finalize.gen.test.ts'); process.exitCode = 1; }
}
