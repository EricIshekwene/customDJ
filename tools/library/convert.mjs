#!/usr/bin/env node
/**
 * Reference library converter. Plain Node, no dependencies.
 *   node tools/library/convert.mjs [path/to/controllers.json]
 * Reads the research library (369 real units) and writes app/src/core/library/data.json: one compact record per
 * model with the LibraryEntry fields and a `x` spec (builder modules with params, chassis, look and system patches).
 * Also writes tools/library/convert-stats.json (what each library component type was mapped to), which
 * tools/library/finalize.ts turns into session/LIBRARY-COVERAGE.md after building every entry with the real engine.
 *
 * Round 7 rules (search for RULE): jog (none unless the record, its text or an empty record's category says so),
 * add-on (no decks, crossfader or mixer by inference), pocket mixer, fader (volume knobs when the record lists no
 * channel faders), ring and strip (buttons around a pad grid, one per fader), screen (none inferred on a full record;
 * strip displays sized by area), deck (a row says what loads), section (three faceplate panels), plus the hidden list
 * (HIDDEN: entries that are not units) and software mapped to the builder's own chips. finalize.ts measures real
 * footprints: ring block layout, panels, sanitize-stable body fields, built decks and channels, the likeness score.
 * The generators run through tools/library/vitest.gen.config.mjs, never in the app's test run.
 *
 * Phase 2 (bank parts, record platter, tonearm, bases 'turntable' and 'addon') switches on by itself when
 * app/src/core/catalog/extra/READY.md exists, or with LIB_PHASE=2 / LIB_PHASE=1.
 */
import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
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

/*
 * SIZE FIX (round 8, from the round 7 user test): units whose research size is missing or was borrowed from a sibling
 * that is plainly a different kind of unit. Each line says where the number comes from: '3p' = a shop's spec page,
 * 'mem' = from memory (read as the researcher's estimate, never as published). `drop` takes out part types the
 * converter inferred for a record that lists no parts (a jog on a mixer-format unit), `keep` keeps only these types
 * (one module of a modular family), `set` adds settings per part type. Width x depth is the top face as the DJ sees it, height the overall height.
 */
const SIZE_FIX = {
  'numark-ns7': { w: 762, d: 403, h: 98, c: '3p', why: 'shop spec page: 762 x 403.2 x 98.4 mm' },
  'rane-sixty-one': { w: 254, d: 363, h: 107, c: 'mem', why: 'a 10 inch two-channel battle mixer' },
  'rane-sixty-two': { w: 254, d: 363, h: 107, c: 'mem', why: 'a 10 inch two-channel battle mixer' },
  'native-instruments-traktor-kontrol-z2': { w: 320, d: 355, h: 107, c: 'mem', why: 'a full two-channel club-format mixer, not the pocket Z1' },
  'pioneer-dj-xdj-aero': { w: 620, d: 341, h: 108, c: 'mem', why: 'two-deck all-in-one, smaller than the XDJ-RX family' },
  'pioneer-dj-xdj-r1': { w: 617, d: 354, h: 103, c: 'mem', why: 'two-deck all-in-one, smaller than the XDJ-RX family' },
  'denon-dj-dn-hc4500': { w: 482, d: 133, h: 80, c: 'mem', why: 'a 19 inch rack-width controller, 3 units high' },
  'hercules-djcontrol-jogvision': { w: 530, d: 275, h: 60, c: 'mem', why: 'two-deck controller with large lit jog wheels' },
  'reloop-mixtour': { drop: ['jog', 'tempo'], set: { transport: { sync: true } }, why: 'mixer-format unit: no jog wheels or pitch faders inferred; sync keys in the transport' },
  'intech-studio-grid': { keep: ['encoder-bank'], why: 'one module of the modular family (16 encoders), not the whole family on one plate' },
  // round 10: the size outliers (built over 1.3x the carried size). `add` puts one shared part on the plate.
  'monster-go-dj': { drop: ['deck-display', 'stems'], add: [['main-display', { size: 'custom', diagonal: 4.3 }]], why: 'one touch screen in the middle for both decks, not one per deck; no stem keys (mem)' },
  'korg-kaoss-dj': { drop: ['search', 'loop'], why: 'the touch pad in the middle does the effects and loops: no needle-search strips or loop rows (mem)' },
  'hercules-djcontrol-mix': { drop: ['loop'], why: 'loops live on the four pads of each deck, no loop row (mem)' },
  'hercules-djcontrol-starlight': { drop: ['loop'], why: 'loops live on the four pads of each deck, no loop row (mem)' },
  'numark-dj2go2-touch': { drop: ['loop'], why: 'loops live on the four pads of each deck, no loop row (mem)' },
  // sizes borrowed from a sibling of another kind (the rack-width DN-HC4500, the Mix Ultra): from memory, read as estimates
  'denon-dj-dn-mc3000': { w: 488, d: 262, h: 58, c: 'mem', why: 'a 19 inch wide laptop controller with 6 inch jogs, not a 3U rack unit' },
  'denon-dj-dn-mc2000': { w: 480, d: 239, h: 56, c: 'mem', why: 'a 19 inch wide laptop controller with 6 inch jogs, not a 3U rack unit' },
  'hercules-p32-dj': { w: 320, d: 230, h: 50, c: 'mem', why: 'two 4 x 4 pad grids with a small mixer: deeper than the Mix Ultra it borrowed from' },
  // round 14 (LIB13): controllers built without jog wheels or pitch faders. `deckAdd` puts one part on every deck
  // (with its left-deck position hint, 0 = free room); the touch strip nudges as well as searching (mem)
  'native-instruments-traktor-kontrol-s8': { set: { search: { stripNudge: true } }, deckAdd: [['tempo', { control: 'encoder', rangeButton: false, keylock: false }, 0]], why: 'no jogs or pitch faders: the touch strip nudges, the tempo is an endless knob (mem)' },
  'novation-twitch': { set: { search: { stripNudge: true } }, deckAdd: [['tempo', { control: 'encoder', rangeButton: false, keylock: false }, 0]], why: 'no jogs or pitch faders: the touch strip nudges, the tempo is an endless knob (mem)' },
};
for (const c of models) {
  const fix = SIZE_FIX[c.id];
  if (!fix || !fix.w) continue;
  c.body = { ...(c.body ?? {}), width_mm: { v: fix.w, c: fix.c }, depth_mm: { v: fix.d, c: fix.c }, ...(fix.h ? { height_mm: { v: fix.h, c: fix.c } } : {}) };
}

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
  [/gr[ae]y|graphite|anthracite|gunmetal|titanium|charcoal/, '#34353a', '#42444a', false],
  [/wood|walnut|oak/, '#3a2a1d', '#28282c', false],
  [/black|dark/, '#1f1f22', '#28282c', false],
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
  else { out.color = '#1f1f22'; out.faceColor = '#28282c'; }
  // gloss or "deep" black is a shade darker, still not pure black
  if (hit && /black/.test(String(hit[0])) && /gloss|piano|deep black|pure black/.test(fin)) { out.color = '#19191b'; out.faceColor = '#212124'; }
  const silver = Boolean(hit) && /silver/.test(String(hit[0]));
  if (/steel/.test(mat)) { out.material = 'steel'; out.faceMaterial = 'steel'; }
  else if (/all[- ]metal|metal chassis|metal body|alumin\w* (chassis|body|case|enclosure)/.test(mat)) { out.material = 'aluminum'; out.faceMaterial = 'aluminum'; }
  else if (/polycarbonate/.test(mat)) { out.material = 'polycarbonate'; }
  else if (/plastic|abs/.test(mat)) { out.material = 'abs'; }
  if (/alumin\w* (face|top|panel|plate)|brushed alumin|metal (face|top|panel)/.test(mat)) out.faceMaterial = 'aluminum';
  else if (/plastic (face|top)|all[- ]plastic/.test(mat)) out.faceMaterial = 'abs';
  // round 12 (user test: the Kontrol S8 style read light grey): "glossy display windows" or "a gloss display strip" is
  // about the screens, not the top plate, so only a gloss that is not on a display, window, strip or key counts
  const face = (mat + ' ' + fin).replace(/(semi-)?gloss\w* (colou?r |touch ?)?(display|screen|window|strip|lens|button|pad|key|knob|cap)\w*/g, '');
  out.faceFinish = /brushed/.test(mat + fin) ? 'brushed' : /anodi/.test(mat + fin) ? 'anodized' : /gloss/.test(face) ? 'gloss' : /satin/.test(mat + fin) ? 'satin' : 'matte';
  // a gloss top on a plastic unit is plastic, and it is drawn satin: the stage's gloss mirrors the white studio from
  // the top camera, so a gloss black top read mid grey and a gloss red one pink (round 12, LIB12; reported to THREE)
  if (out.faceFinish === 'gloss') {
    if (!out.faceMaterial && (out.material === 'abs' || out.material === 'polycarbonate')) out.faceMaterial = out.material;
    out.faceFinish = 'satin';
  }
  // silver units are aluminium (or look it): body and face
  if (silver) { out.material = out.material === 'steel' ? 'steel' : 'aluminum'; out.faceMaterial = 'aluminum'; if (out.faceFinish === 'matte') out.faceFinish = /anodi/.test(mat + fin) ? 'anodized' : 'brushed'; }
  out.finish = /gloss|piano/.test(fin) ? 'gloss' : /satin|semi-gloss/.test(fin) ? 'satin' : silver ? (out.faceFinish === 'anodized' ? 'anodized' : 'satin') : 'matte';
  if (/silver (side|trim|edge|rail|end)|alumin\w* (side|trim|rail|end)|metal (side|end) (panel|cheek|rail)/.test(mat + ' ' + fin + ' ' + text) && !silver) { out.sideCheeks = 'aluminum'; out.cheekColor = '#b4b5ba'; }
  if (/wood|walnut|oak|bamboo/.test(mat) || /wood(en)? (side|cheek|panel|end)/.test(text)) { out.sideCheeks = 'wood'; }
  out.corner = /rounded|soft|large[- ]radius/.test(lc(body.corner_style)) ? 14 : /sharp|square/.test(lc(body.corner_style)) ? 4 : 8;
  out.overall = v(body.height_mm);
  const look = light ? { legendColor: '#2b2b30' } : {};
  return { chassis: out, look };
}

/* ------------------------------------- software ------------------------------------- */
/** the "Works with" chips of the Connect step (app/src/ui/steps/Connect.tsx); nothing else may ride in a saved build */
const SW_CHIPS = { laptop: 'Laptop DJ software (MIDI)', open: 'Open-source DJ software', tablet: 'Tablet and phone DJ apps', stems: 'Stems-capable software' };
/** software names the picker may match as "made for" (lower case, our own short spellings; never shown as a brand claim) */
const SW_NAMES = [[/serato/, 'serato'], [/rekordbox/, 'rekordbox'], [/traktor/, 'traktor'], [/virtual ?dj/, 'virtualdj'], [/djay/, 'djay'], [/engine ?(dj|os|prime)?/, 'engine'], [/ableton|\blive\b/, 'ableton'], [/mixxx/, 'mixxx'], [/djuced/, 'djuced'], [/cross ?dj|mixvibes/, 'crossdj'], [/\bfl studio|fruity/, 'flstudio'], [/maschine/, 'maschine'], [/\bmpc\b/, 'mpc'], [/edjing/, 'edjing'], [/dj\.?studio/, 'djstudio'], [/itch\b/, 'serato'], [/scratch live/, 'serato'], [/deckadance/, 'deckadance'], [/torq/, 'torq'], [/bitwig/, 'bitwig'], [/logic/, 'logic']];
function softwareOf(c) {
  const list = (c.software ?? []).filter((s) => typeof s === 'string').map(lc);
  const real = list.filter((s) => !/^standalone|^none|interface$|^usb audio/.test(s));
  const all = real.join(' | ');
  const chips = [];
  if (real.length && /serato|rekordbox|traktor|virtual ?dj|djuced|engine|ableton|midi|daw|mixvibes|cross ?dj|software|itch|scratch live|deckadance|torq|mixxx|djay|maschine|fl studio/.test(all)) chips.push(SW_CHIPS.laptop);
  if (/mixxx|open[- ]source/.test(all)) chips.push(SW_CHIPS.open);
  if (/\bios\b|android|ipad|iphone|tablet|djay|edjing|\bapp\b|mobile/.test(all)) chips.push(SW_CHIPS.tablet);
  if (/stems?\b/.test(all) || /stems?\b|track separation/.test(lc((c.signature_features ?? []).join(' ')))) { if (chips.length) chips.push(SW_CHIPS.stems); }
  const names = [...new Set(SW_NAMES.filter(([re]) => re.test(all)).map((x) => x[1]))];
  return { chips, names };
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
  const software = softwareOf(c).chips;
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

/* ------------------------------------ not units ------------------------------------ */
/** Research entries that are not a unit with a faceplate you can build on. Kept in data.json, left out of the picker. */
const HIDDEN = [
  [/^ortofon-/, 'a cartridge for a tonearm, not a unit with controls'],
  [/^mwm-phase/, 'a wireless sender that sits on a record, not a control surface'],
  [/innofader|innobender/, 'a replacement fader that lives inside another mixer'],
  [/^reloop-tape/, 'a pocket recorder with one button'],
  [/^teenage-engineering-tp-7$/, 'a pocket recorder with a motorised reel'],
  [/^denon-dj-ds1$/, 'an audio interface box with no controls'],
  [/^reloop-flux$/, 'an audio interface box: sockets and three thru buttons'],
  [/^soundswitch-control-one$/, 'a lighting remote; the research has no control counts or positions'],
  [/^yaeltex-custom$/, 'made to order, so there is no fixed layout to start from'],
  [/^pioneer-dj-toraiz-as-1$/, 'a synthesiser with a touch keyboard; the builder has no keys'],
];
const hiddenWhy = (c) => (HIDDEN.find(([re]) => re.test(c.id)) ?? [])[1] ?? '';

/* ------------------------------------ one model ------------------------------------ */
const JOG_SIZES = [[60, 'mini'], [100, 'compact'], [127, '5in'], [152, '6in'], [178, '7in'], [206, 'club'], [305, '12in']];
const SCREEN_DECK = [[2, '2in'], [4.3, '4.3in'], [5, '5in'], [7, '7in'], [9, '9in'], [10.1, '10.1in']];
const SCREEN_MAIN = [[5, '5'], [7, '7'], [10.1, '10.1'], [12, '12']];
const SCREEN_SINGLE = [[2, '2'], [4.3, '4.3'], [5, '5'], [7, '7']];

/** colour words in research text -> css hex. `led` true = a light colour, false = a cap or body colour */
const LED_HEX = [[/\bred\b/, '#ff2a2a'], [/orange|amber/, '#ff8a1f'], [/yellow/, '#ffd21f'], [/green/, '#2bff6a'], [/cyan|turquoise|teal|aqua/, '#1fd8ff'], [/blue/, '#2f7dff'], [/purple|violet|magenta/, '#b44fff'], [/pink/, '#ff5fa8'], [/white/, '#f2f2f4']];
const CAP_HEX = [[/silver|alumin|chrome|metal(lic)?\b|nickel/, '#b9bac0'], [/white|ivory|cream/, '#e8e8ea'], [/light gr[ae]y|pale gr[ae]y/, '#9a9ba1'], [/gr[ae]y|graphite|gunmetal/, '#5c5d63'], [/\bred\b/, '#b3202a'], [/orange/, '#d9641f'], [/yellow/, '#e0ba22'], [/green/, '#2c8a4f'], [/blue/, '#1f4fa3'], [/gold|brass/, '#b8963e']];
const hexOf = (text, table) => { const t = lc(text); const hit = table.map((x) => ({ x, at: t.search(x[0]) })).filter((h) => h.at >= 0).sort((a, b) => a.at - b.at)[0]; return hit ? hit.x[1] : ''; };
const appText = (k) => (k ? lc([...(k.appearance?.materials ?? []), ...(k.appearance?.colors ?? []), k.appearance?.surface, k.geometry?.profile, ...(k.template_tags ?? [])].join(' ')) : '');
const capColour = (k) => { if (!k) return ''; const cols = lc((k.appearance?.colors ?? []).join(', ')); if (/^\s*(matte |gloss |satin )?black/.test(cols) || !cols) return /alumin|metal cap|chrome/.test(lc((k.appearance?.materials ?? []).join(' '))) && !/black/.test(cols) ? '#b9bac0' : ''; return hexOf(cols.split(',')[0], CAP_HEX); };
const knobCapOf = (k) => { const t = appText(k); return /pointer|chicken/.test(t) ? 'pointer' : /alumin|metal|chrome|machined/.test(t) && !/metal-look|plastic/.test(t) ? 'aluminum' : /slim|narrow|thin/.test(t) ? 'slim' : /large-knob|\bfat\b|chunky|big /.test(t) ? 'fat' : /chroma|coloured cap|colored cap/.test(t) ? 'chroma' : ''; };
const ledColour = (k) => { if (!k) return ''; const t = lc(k.appearance?.lighting); if (!t || /rgb|multi|full[- ]colou?r|none|unlit/.test(t)) return ''; return hexOf(t, LED_HEX); };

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
  /** round 7 rules that changed what this unit is built as (for the coverage report) */
  const ruleNotes = [];
  const mark = (k, how, target) => { stat(k.type, how, target); if (how !== 'dropped') mappedRows += 1; };

  /* base */
  const twEarly = v(c.body?.width_mm); const tdEarly = v(c.body?.depth_mm);
  // JOG RULE (round 7): a jog is built only when the record lists one, or the text names one, or the record lists no
  // parts at all and its category is a deck unit. A record that describes four or more groups of controls and no jog,
  // a text that says "no jog", and a body under 200 mm wide never get one by inference.
  const jogRowsEarly = rows('jog_wheel', 'motorized_platter', 'turntable_platter');
  const saysNoJog = /\bno jogs?\b|no jog[- ]wheels?|without (a |any )?jogs?|jogless|no platters?\b|instead of jogs?|replace[sd]? the jogs?/.test(text);
  const saysJog = !saysNoJog && /\bjogs?\b|jog[- ]wheels?|touch wheels?|scratch wheels?|platters?\b/.test(text);
  const deckCat = cat === 'controller' || cat === 'all-in-one';
  const noJog = cat !== 'player' && cat !== 'turntable' && jogRowsEarly.length === 0
    && (!deckCat || saysNoJog || (!saysJog && (comps.length >= 4 || (twEarly !== null && twEarly < 200))));
  // POCKET MIXER RULE: a mixer too narrow for one channel strip per channel (under 24 mm each) is built from its own
  // knob and fader rows as an add-on surface with a sound card, never as a club mixer
  const pocketMixer = cat === 'mixer' && twEarly !== null && Number.isFinite(c.mixer_channels) && c.mixer_channels > 0 && twEarly / c.mixer_channels < 24 && comps.length >= 2;
  // a motorized control platter with no tonearm (the research lists none) is a player in our engine: a turntable needs an arm
  const armless = cat === 'turntable' && comps.length >= 6 && rows('tonearm').length === 0 && rows('motorized_platter').length > 0;
  let base;
  // ADD-ON RULE: a unit with no jog and no play buttons is an add-on surface; so is every pad, effects, modular or
  // other unit unless its own rows list play buttons AND a mixer (channel faders or a crossfader)
  const ownMixer = rows('channel_fader', 'crossfader').length > 0;
  const ownPlay = rows('transport_button').length > 0;
  if (deckCat && noJog) ruleNotes.push('jog rule: no jog built, the record has none');
  if (pocketMixer) ruleNotes.push('pocket mixer rule: built from its own knob and fader rows, not as a club mixer');
  if (!deckCat && cat !== 'mixer' && cat !== 'player' && cat !== 'turntable' && decksDeclared >= 1 && chDeclared >= 2 && !(ownPlay && ownMixer)) ruleNotes.push('add-on rule: no decks or mixer inferred');
  if (deckCat && noJog && !ownPlay) base = 'addon';
  else if (deckCat) base = 'controller';
  else if (pocketMixer) base = 'addon';
  else if (cat === 'mixer') base = 'mixer';
  else if (cat === 'player') base = 'player';
  else if (cat === 'turntable') base = PHASE >= 2 && !armless ? 'turntable' : 'player';
  else base = decksDeclared >= 1 && chDeclared >= 2 && ownPlay && ownMixer ? 'controller' : 'addon';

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
      if (armless) p.buttons = 'none';
      dk.push(['platter', p]);
    } else {
      const p = {};
      // an inferred jog is sized to the real body: at most 60% of its depth and 27% of its width on a two-deck unit
      const d0 = dia ?? Math.min(isTurntable ? 305 : base === 'player' ? 206 : small ? 100 : tw !== null && tw < 520 ? 127 : tw !== null && tw > 680 ? 178 : 152, td !== null && !isTurntable ? Math.max(40, td * 0.6) : 999, tw !== null && pd >= 2 ? Math.max(40, tw * 0.27) : 999);
      const [nd, name] = nearest(d0, JOG_SIZES);
      // a published or measured diameter is kept to the mm; only a guess snaps to the nearest standard size
      if (Math.abs(nd - d0) <= (dia ? 2 : 7)) p.size = name; else { p.size = 'custom'; p.diameter = Math.round(clamp(d0, 30, 340)); }
      if (motorized) { p.motorized = true; p.top = 'vinyl'; p.ring = 'none'; } else if (/vinyl/.test(tags)) p.top = 'vinyl';
      else if (/textured top|rubber\w* top|plastic top|textured plastic top/.test(tags)) p.top = 'textured';
      if (disp.length) p.center = 'lcd'; else if (!motorized && /led|light|illum/.test(lit) && /cent|marker|needle|position/.test(lit + tags)) p.center = 'led-marker';
      if (!motorized) p.ring = /ring|halo|illuminat|rgb/.test(lit) ? 'led-ring' : 'none';
      if (jr && (jr.mechanism?.feel_adjust ?? []).length > 0) p.tensionAdjust = true;
      if (/knurl/.test(tags)) p.side = 'knurled'; else if (/groove|finger/.test(tags)) p.side = 'finger-grooves'; else if (/rib/.test(tags)) p.side = 'ribbed';
      if (/\bslip\b/.test(names)) p.slipButton = true;
      if (/vinyl (mode|button)|jog mode/.test(names)) p.vinylButton = true;
      if (!noJog) dk.push(['jog', p]);
    }
    jogRows.forEach((k, i) => mark(k, i === 0 && dia ? 'mapped' : 'approximated', isTurntable && PHASE >= 2 ? 'platter' : 'jog'));
    disp.forEach((k) => mark(k, 'mapped', 'jog (center screen)'));
    if (!jr && !noJog) flags.push('jog assumed');

    /* tonearm */
    const arms = rows('tonearm');
    if (isTurntable && PHASE >= 2 && !armless) { const at = lc(arms[0]?.name) + lc(arms[0]?.geometry?.profile) + lc(arms[0]?.geometry?.shape) + text; dk.push(['tonearm', { ...(/straight/.test(at) && !/s-shape|s shape/.test(at) ? { shape: 'straight' } : /j-shape|j shape/.test(at) ? { shape: 'j' } : {}), ...(td !== null && td < 330 ? { length: '200' } : {}) }]); arms.forEach((k) => mark(k, 'mapped', 'tonearm')); if (!arms.length) flags.push('tonearm assumed'); }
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
      if (k || (base !== 'addon' && !noJog)) dk.push(['tempo', p]);
      pf.forEach((x, i) => mark(x, i === 0 && tr ? 'mapped' : 'approximated', 'tempo'));
      if (!k && !noJog) flags.push('tempo assumed');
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
      const onPlatter = isTurntable && PHASE >= 2 && !armless;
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
      if (tw !== null && tw < 420 && /^1x[5-8]$/.test(grid)) { p.padSize = 'custom'; p.padMm = Math.round(clamp(w ?? 14, 10, 15)); p.gap = 2; }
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
        // an add-on keeps the crossfader its record lists, as a plain sideways fader (no mixer is inferred around it)
        if (base === 'addon') { used.xf = p; leftovers.push({ kind: 'xfader', n: 1, travel: tr, tech: p.tech, k }); break; }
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
        // SCREEN SIZE RULE: our screens are 16:9. A letterbox or strip display (more than 2.5 times as wide as tall) is
        // sized by its area, not its diagonal, so a 165 x 30 mm text strip does not become a 7 inch screen
        const strip = w && d ? Math.max(w, d) / Math.min(w, d) > 2.5 : false;
        const diag = w && d ? (strip ? Math.hypot(Math.sqrt((w * d * 16) / 9), Math.sqrt((w * d * 9) / 16)) : Math.hypot(w, d)) / 25.4 : null;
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
    // FADER RULE: channel faders are built only when the record lists them (or says too little to tell). A record with
    // four or more control groups and no channel fader has volume knobs; an inferred mixer on a body under 130 mm deep
    // is level knobs only
    const shallow = td !== null && td < 130 && base === 'controller';
    const knobLevel = !rotary && chRows.length === 0 && (comps.length >= 4 || shallow);
    if (knobLevel) { p.level = 'rotary'; delete p.travel; delete p.travelMm; ruleNotes.push('fader rule: volume knobs, the record lists no channel faders'); }
    if (shallow && comps.length < 4) { p.eq = 'none'; p.trim = false; p.filter = false; p.meter = 'none'; }
    if (!p.eq) { const bands = eqPer || (/2-band|two-band/.test(all) ? 2 : /4-band|four-band/.test(all) ? 4 : 3); if (bands !== 3) p.eq = String(bands); }
    if (!p.travel && !rotary && !knobLevel) p.travel = chRows.length === 0 && base === 'mixer' && !small ? '60' : '45';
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
  let noScreen = false;
  if ((base === 'player' || (base === 'controller' && Boolean(c.standalone))) && !isTurntable && !used.mainDisplay && !used.deckDisplay) {
    // SCREEN RULE: a record that lists its parts in full and no screen gets none (it then loads as a controller, not
    // as a standalone unit); a thin record gets one that fits the real body
    if (base === 'controller' && comps.length >= 6 && rows('screen').length === 0) { noScreen = true; ruleNotes.push('screen rule: no screen inferred, loads as a controller'); }
    else {
      if (base === 'player') dk.unshift(['deck-display', { size: small ? '4.3in' : '7in' }]);
      else g.push(['main-display', { size: tw !== null && tw < 420 ? '5' : '7' }]);
      flags.push('screen assumed');
    }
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
    let rws = n <= 4 ? 1 : n <= 10 ? 2 : n <= 24 ? Math.round(Math.sqrt(n / 2)) || 2 : Math.round(Math.sqrt(n));
    let cols = Math.ceil(n / rws);
    // a bank cannot be wider than the body it sits on
    const pitch = l.kind === 'pad' ? 32 : l.kind === 'knob' ? 22 : l.kind === 'fader' ? 20 : 25;
    const maxCols = tw ? Math.max(1, Math.floor((tw - 8) / pitch)) : 16;
    if (cols > maxCols) { cols = maxCols; rws = Math.min(8, Math.ceil(n / cols)); }
    return [rws, cols];
  };
  const rowOf = new Map();
  let curRow = null;
  const pushG = g.push.bind(g);
  g.push = (...specs) => { for (const sp of specs) if (curRow) rowOf.set(sp, curRow); return pushG(...specs); };
  /* a big pad grid (4x4 or more, the unit's main surface) and what the text says about the buttons around it */
  const hintOf = new Map();
  /** the parts of a ring layout (grid, top, right, left, bottom), for finalize to set them out as one block */
  const ringSpecs = {};
  const padW = (l) => v(l.k?.geometry?.width_mm) ?? v(l.k?.geometry?.diameter_mm);
  const mainGrid = (() => {
    const pr = leftovers.filter((l) => l.kind === 'pad' && l.n >= 16).sort((a, b) => b.n - a.n)[0];
    if (!pr) return null;
    const [r, cc] = gridOf(pr, pr.n);
    return r >= 4 && cc >= 4 && r * cc === pr.n ? { r, c: cc, l: pr } : null;
  })();
  const ring = mainGrid ? {
    top: /(across|along) the (back|top)|top row|row (of [a-z ]+)?above|back edge/.test(text) || /9x9/.test(text),
    right: /right column|on (its|the) right|down each side|each side|both sides|either side|column down/.test(text) || /9x9/.test(text),
    left: /down each side|each side|both sides|either side|on (its|the) left/.test(text),
    bottom: /beneath|below (it|the grid|the pads)|along the front|across the front|rows? (of [a-z ]+)?(under|below)/.test(text),
  } : null;
  // a pure grid unit: nothing but pads and buttons on the board (launch grids). Only these get the ring rule and
  // pads at the record's own size; on every other unit a pad is never larger than the catalog's usual size for the grid
  const pureGrid = Boolean(mainGrid) && leftovers.every((l) => l.kind === 'pad' || l.kind === 'button') && dk.length === 0 && !strips;
  const ringPlan = (n) => {
    if (!pureGrid || !ring) return null;
    let left = n; const pieces = [];
    const piece = (side, rr, cl, hint) => { if (left < rr * cl) return; pieces.push({ side, rr, cl, hint }); left -= rr * cl; };
    if (ring.top) piece('top', 1, mainGrid.c, [0.5, 0.04]);
    if (ring.right) piece('right', mainGrid.r, 1, [0.96, 0.5]);
    if (ring.left) piece('left', mainGrid.r, 1, [0.04, 0.5]);
    if (ring.bottom) piece('bottom', left >= mainGrid.c * 2 ? 2 : 1, mainGrid.c, [0.5, 0.96]);
    if (!pieces.length) return null;
    const cols = pieces.filter((q) => q.cl === 1).length; const bands = pieces.filter((q) => q.rr <= 2 && q.cl > 1).reduce((t, q) => t + q.rr, 0);
    return { pieces, left, cols, bands };
  };
  // ring buttons are pad-sized keys in line with the grid; small bank keys (under 40% of a pad) are their own little row
  const ringSized = (l) => { const bw = v(l.k?.geometry?.width_mm); const bd = v(l.k?.geometry?.depth_mm); const lo = bw !== null && bd !== null ? Math.min(bw, bd) : bw ?? bd; const pw = mainGrid ? padW(mainGrid.l) ?? v(mainGrid.l.k?.geometry?.diameter_mm) : null; return lo === null || pw === null || lo >= pw * 0.4; };
  const ringButtons = pureGrid ? leftovers.find((l) => l.kind === 'button' && l.n >= Math.min(mainGrid.r, mainGrid.c) && !/(\d+)\s*x\s*(\d+)/.test(l.grid ?? '') && ringSized(l)) : null;
  const plan = ringButtons ? ringPlan(ringButtons.n) : null;
  const sizeName = (mm) => (mm === 28 ? {} : mm === 22 ? { size: 'large' } : mm === 15 ? { size: 'medium' } : mm === 34 ? { size: 'big-pad' } : mm === 11 ? { size: 'small' } : { size: 'custom', sizeMm: mm });
  const gridSize = (rr, cl, w, isMain) => {
    const usual = rr * cl > 32 ? 15 : rr * cl > 16 ? 22 : 28;
    if (isMain && pureGrid) {
      const exC = plan ? plan.cols : 0; const exR = plan ? plan.bands : 0;
      const fitW = tw ? Math.floor((tw - 10) / (cl + exC)) - 3 : 40; const fitD = td ? Math.floor((td - 10 - (exR ? 8 : 0)) / (rr + exR)) - 3 : 40;
      return sizeName(clamp(Math.min(w ? Math.round(w) : usual, fitW, fitD), 6, 40));
    }
    return sizeName(clamp(Math.min(w ? Math.round(w) : usual, usual), 6, 40));
  };
  // loose buttons at the record's own size (most real function keys are 8 to 12 mm, not 15)
  const buttonLook = (k) => {
    const bw = v(k.geometry?.width_mm); const bd = v(k.geometry?.depth_mm); const dia = v(k.geometry?.diameter_mm);
    const lo = dia ?? (bw !== null && bd !== null ? Math.min(bw, bd) : bw ?? bd);
    if (lo === null) return { size: 'medium', shape: 'wide' };
    const round = dia !== null || /round|circ/.test(lc(k.geometry?.shape));
    return { size: lo <= 9 ? 'mini' : lo <= 12.5 ? 'small' : lo <= 18 ? 'medium' : 'large', shape: round ? 'round' : bw !== null && bd !== null && Math.max(bw, bd) >= lo * 1.3 ? 'wide' : 'square' };
  };
  const stripFaders = leftovers.find((l) => l.kind === 'fader' && l.n >= 4);
  for (const l of leftovers) {
    const k = l.k; const n = l.n;
    curRow = k;
    if (PHASE >= 2 && l.kind === 'xfader') {
      const t = l.travel ?? 45;
      const sp = ['single-fader', { function: 'xfader', orientation: 'horizontal', cap: 'cross', ...(Math.abs(t - 45) <= 3 ? { travel: '45' } : Math.abs(t - 30) <= 3 ? { travel: '30' } : Math.abs(t - 60) <= 3 ? {} : { travel: 'custom', travelMm: Math.round(clamp(t, 20, 125)) }), ...(l.tech ? { tech: 'magnetic' } : {}) }, 1];
      g.push(sp); mark(k, 'mapped', 'single-fader (crossfader)'); ruleNotes.push('add-on rule: the record\'s crossfader kept as a plain fader'); continue;
    }
    if (PHASE >= 2 && l.kind === 'button' && n >= 2 && !/(\d+)\s*x\s*(\d+)/.test(l.grid ?? '')) {
      const lit = lc(k.appearance?.lighting);
      const led = /rgb|multi|full[- ]colou?r/.test(lit) ? {} : /none|unlit/.test(lit) && !/led|backlit/.test(lit) ? { led: 'none' } : { led: 'single' };
      // RING RULE: on a pure grid unit, buttons the text places around the pad grid become rows and columns on those sides
      if (plan && l === ringButtons) {
        ruleNotes.push('ring rule: buttons placed around the pad grid');
        const sz = gridSize(mainGrid.r, mainGrid.c, padW(mainGrid.l), true);
        for (const q of plan.pieces) { const sp = ['button-grid', { rows: q.rr, cols: q.cl, style: 'rubber', shape: 'square', ...led, ...(sz.size ? sz : { size: 'pad' }) }, 1]; g.push(sp); hintOf.set(sp, q.hint); ringSpecs[q.side] = sp; }
        if (plan.left >= 2) { const [r2, c2] = gridOf({ kind: 'button' }, plan.left); g.push(['button-grid', { rows: clamp(r2, 1, 8), cols: clamp(c2, 1, 16), style: 'rubber', ...buttonLook(k), ...led }, 1]); }
        mark(k, plan.left === 0 ? 'mapped' : 'approximated', 'button-grid (around the pad grid)'); continue;
      }
      // STRIP RULE: on a fader box, buttons come in rows of one per fader (mute, solo, arm); what is left is its own block
      if (stripFaders && n >= stripFaders.n * 2 && !mainGrid) {
        ruleNotes.push('strip rule: buttons in rows of one per fader');
        const N = clamp(stripFaders.n, 1, 16); const rr = Math.min(3, Math.floor(n / N));
        const fh = k.position_norm && stripFaders.k?.position_norm ? [stripFaders.k.position_norm.x, Math.max(0.05, stripFaders.k.position_norm.y - 0.25)] : null;
        const sp = ['button-grid', { rows: rr, cols: N, style: 'tact', size: 'small', shape: 'square', ...led }, 1];
        g.push(sp); if (fh) hintOf.set(sp, fh);
        const rest = n - rr * N;
        if (rest >= 2) { const [r2, c2] = gridOf({ kind: 'button' }, rest); g.push(['button-grid', { rows: clamp(r2, 1, 8), cols: clamp(c2, 1, 16), style: 'rubber', ...buttonLook(k), ...led }, 1]); }
        mark(k, 'mapped', 'button-grid (one per fader)'); continue;
      }
    }
    if (PHASE >= 2) {
      const [r, cc] = gridOf(l, n);
      const rr = clamp(r, 1, 8); const cl = clamp(cc, 1, 16);
      const grids = clamp(Math.round(n / (rr * cl)), 1, 4);
      const exact = rr * cl * grids === n;
      const title = leg(l.legend);
      const T = title && l.kind !== 'pad' ? { title } : {};
      if (l.kind === 'knob' && n >= 2) { const d = l.dia ?? 15; for (let q = 0; q < grids; q++) g.push(['knob-bank', { rows: rr, cols: cl, ...(d >= 26 ? { size: 'xl' } : d >= 19 ? { size: 'large' } : d <= 9.5 ? { size: 'mini' } : d <= 11 ? { size: 'small' } : {}), ...T }, 1]); mark(k, exact ? 'mapped' : 'approximated', 'knob-bank'); continue; }
      if (l.kind === 'fader' && n >= 2) { const t = l.travel ?? 60; g.push(['fader-bank', { count: clamp(n, 1, 16), ...(Math.abs(t - 60) <= 5 ? {} : Math.abs(t - 45) <= 5 ? { travel: '45' } : Math.abs(t - 100) <= 8 ? { travel: '100' } : Math.abs(t - 30) <= 5 ? { travel: '30' } : { travel: 'custom', travelMm: Math.round(clamp(t, 20, 125)) }), ...T }, 1]); mark(k, n <= 16 ? 'mapped' : 'approximated', 'fader-bank'); continue; }
      if (l.kind === 'pad' && n >= 2) {
        const lit = lc(k.appearance?.lighting);
        const isMain = Boolean(mainGrid) && mainGrid.l === l;
        const sz = gridSize(rr, cl, padW(l), isMain);
        for (let q = 0; q < grids; q++) { const sp = ['button-grid', { rows: rr, cols: cl, ...sz, ...(/none|unlit/.test(lit) && !/rgb|led|backlit/.test(lit) ? { led: 'none' } : !/rgb|multi|colou?r/.test(lit) && lit ? { led: 'single' } : {}), ...(/arcade/.test(nm(k) + appText(k)) ? { style: 'arcade', shape: 'round' } : {}) }, 1]; g.push(sp); if (isMain && plan) ringSpecs.grid = sp; if (isMain && plan) { const has = (sd) => plan.pieces.filter((q) => q.side === sd).reduce((t, q) => t + Math.min(q.rr, q.cl), 0); hintOf.set(sp, [0.5 + (has('left') - has('right')) * 0.045, 0.5 + (has('top') - has('bottom')) * 0.045]); } }
        mark(k, exact ? 'mapped' : 'approximated', 'button-grid (pads)'); continue;
      }
      if (l.kind === 'button' && n >= 2) { for (let q = 0; q < grids; q++) g.push(['button-grid', { rows: rr, cols: cl, style: 'rubber', ...buttonLook(k), led: 'single', ...T }, 1]); mark(k, exact ? 'mapped' : 'approximated', 'button-grid'); continue; }
      // a lit ring around each encoder, in the colour the record names (round 7 look option)
      const ringLook = (() => { const t = lc(k.appearance?.lighting); if (l.kind !== 'encoder' || !/ring|halo|collar/.test(t) || (/none|unlit/.test(t) && !/led/.test(t))) return {}; const one = ledColour(k); return /rgb|multi|full[- ]colou?r/.test(t) ? { ring: 'rgb' } : /blue/.test(t) ? { ring: 'blue' } : /white/.test(t) ? { ring: 'white' } : one ? { ring: 'rgb', ringColor: one } : { ring: 'white' }; })();
      if (l.kind === 'encoder' && n >= 2) { for (let q = 0; q < grids; q++) g.push(['encoder-bank', { rows: rr, cols: cl, ...(l.big ? { size: 'xl' } : {}), ...ringLook, ...T }, 1]); mark(k, exact ? 'mapped' : 'approximated', 'encoder-bank'); continue; }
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

  delete g.push; curRow = null;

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
  let realH = null;
  {
    // the published height is the whole unit: the body shell is what is left under the tallest control and above the feet
    const overall = chassis.overall; delete chassis.overall; realH = overall;
    const tall = Math.max(0, ...comps.map((k) => v(k.geometry?.height_above_panel_mm) ?? 0));
    const stick = isTurntable ? 45 : clamp(tall || (dk.some((x) => x[0] === 'jog') ? 18 : 16), 12, 25);
    const feet = isTurntable ? 12 : base === 'mixer' || base === 'player' ? 5 : overall !== null && overall < 40 ? 3 : 4;
    const big = overall !== null && overall >= 85;
    const range = isTurntable ? [90, 150] : base === 'mixer' ? (big || overall === null ? [80, 110] : [22, 80]) : base === 'player' ? (big || overall === null ? [70, 110] : [30, 70]) : base === 'controller' ? [30, 60] : [10, 60];
    const fallback = isTurntable ? 100 : base === 'mixer' ? 90 : base === 'player' ? 88 : base === 'controller' ? (small ? 36 : 44) : 28;
    let shell = overall !== null ? overall - stick - feet : fallback;
    // a thin unit keeps at least 60% of its published height as body
    if (overall !== null) shell = Math.max(shell, overall * 0.6);
    chassis.height = Math.round(clamp(shell, Math.max(range[0], SIZE_LIMITS.height[0]), Math.min(range[1], SIZE_LIMITS.height[1])));
    if (overall !== null && base !== 'controller' && !isTurntable && overall < range[0]) chassis.height = Math.round(clamp(overall * 0.8, SIZE_LIMITS.height[0], range[1]));
  }
  /* ---------------- the real look: caps, lights, plates ---------------- */
  const untraits = [];
  {
    const row = (...types) => comps.find((k) => types.includes(k.type));
    const named = (types, re) => comps.find((k) => types.includes(k.type) && re.test(nm(k)));
    const set = (spec, key, val) => { if (spec && val !== '' && val !== undefined && spec[1][key] === undefined) spec[1][key] = val; };
    const jr = row('jog_wheel', 'motorized_platter');
    const jog = dk.find((x) => x[0] === 'jog');
    if (jog && jr) {
      const cols = lc((jr.appearance?.colors ?? []).join(' ')); const mats = lc((jr.appearance?.materials ?? []).join(' '));
      if (/silver|alumin|chrome/.test(cols) || (/alumin|metal/.test(mats) && !/black/.test(cols))) set(jog, 'color', '#b9bac0'); else if (/white/.test(cols)) set(jog, 'color', '#e8e8ea');
      if (!jog[1].motorized && jog[1].top === undefined) { if (/acrylic|clear top|translucent top/.test(mats)) jog[1].top = 'acrylic'; else if (/textured|rubber/.test(lc(jr.appearance?.surface)) && !/metal|alumin/.test(mats)) jog[1].top = 'textured'; }
      const lit = lc(jr.appearance?.lighting);
      if (jog[1].ring === 'led-ring' && /halo|under|glow/.test(lit) && !/ring/.test(lit)) jog[1].ring = 'halo';
      if (jog[1].ring && jog[1].ring !== 'none') set(jog, 'ringColor', ledColour(jr));
      if (jog[1].center === undefined && /logo|badge/.test(lc(jr.geometry?.profile))) jog[1].center = 'logo';
      const h = v(jr.geometry?.height_above_panel_mm); if (h !== null && Math.abs(h - 18) >= 3) jog[1].height = Math.round(clamp(h, 2, 32));
      if (/smooth (rim|edge|side)/.test(appText(jr)) && jog[1].side === undefined) jog[1].side = 'smooth';
      if (/concentric|dual ring|two rings/.test(lit)) untraits.push('jog with two light rings');
      // round 7 look options: the rim people recognise first, a slipmat, a round centre screen
      const prof = `${appText(jr)} ${lc(jr.name)} ${lc(jr.mechanism?.technology)}`;
      if (/strobe/.test(prof)) jog[1].rim = 'strobe'; else if (/dimple|dotted/.test(prof)) jog[1].rim = 'dimpled'; else if (/ribbed|\bribs\b|grooved|serrat|knurl/.test(prof)) jog[1].rim = 'ribbed'; else if (/smooth|polished|plain (rim|edge)/.test(prof)) jog[1].rim = 'plain';
      else if (jog[1].motorized) jog[1].rim = 'ribbed';
      if (jog[1].motorized && /slipmat|slip mat|felt/.test(prof + ' ' + text)) jog[1].slipmat = /white (slipmat|felt)/.test(prof + text) ? 'white' : /red (slipmat|felt)/.test(prof + text) ? 'red' : /gr[ae]y (slipmat|felt)/.test(prof + text) ? 'grey' : 'black';
      const dr = row('jog_display');
      if (jog[1].center === 'lcd' && dr && (v(dr.geometry?.diameter_mm) !== null || /round|circ/.test(`${lc(dr.geometry?.shape)} ${lc(dr.name)} ${appText(dr)}`)) && (jog[1].diameter ?? (JOG_SIZES.find((q) => q[1] === jog[1].size) ?? [152])[0]) >= 100) jog[1].center = 'screen-round';
    }
    const plat = dk.find((x) => x[0] === 'platter'); const pr = row('turntable_platter');
    if (plat && pr) {
      const t = appText(pr);
      if (/silver|alumin|chrome|polished/.test(lc((pr.appearance?.colors ?? []).join(' ')))) set(plat, 'color', '#b9bac0');
      if (/rubber mat/.test(t)) set(plat, 'mat', 'rubber'); else if (/cork/.test(t)) set(plat, 'mat', 'cork');
      const sl = hexOf(lc(pr.appearance?.lighting), LED_HEX); if (sl && sl !== '#ff2a2a') untraits.push('strobe light colour (blue or white strobe)');
    }
    const arm = dk.find((x) => x[0] === 'tonearm'); const ar = row('tonearm');
    if (arm && ar) { const cc = capColour(ar); if (cc && cc !== '#b9bac0') set(arm, 'color', cc); if (/black/.test(lc((ar.appearance?.colors ?? [])[0]))) set(arm, 'color', '#232326'); }
    const pads = dk.find((x) => x[0] === 'pads'); const pdr = row('performance_pad');
    if (pads && pdr) {
      const mats = lc((pdr.appearance?.materials ?? []).join(' '));
      if (/translucent|clear|silicone/.test(mats)) set(pads, 'material', 'translucent'); else if (/hard|abs|plastic/.test(mats) && !/rubber/.test(mats)) set(pads, 'material', 'hard');
      if (pads[1].led === 'single') set(pads, 'padColor', ledColour(pdr));
      // full-colour pads light each pad in its own colour, the way the unit looks switched on
      else if (pads[1].led === undefined && /rgb|multi[- ]?colou?r|full[- ]colou?r/.test(lc(pdr.appearance?.lighting))) pads[1].led = 'rainbow';
    }
    const tr = dk.find((x) => x[0] === 'transport'); const trr = row('transport_button');
    if (tr && trr) {
      const lit = lc(trr.appearance?.lighting);
      const play = /play[^,;.]{0,24}(green|white|blue|red|orange|amber)/.exec(lit) ?? /(green|white|blue|red|orange|amber)[^,;.]{0,16}play/.exec(lit);
      const cue = /cue[^,;.]{0,24}(green|white|blue|red|orange|amber)/.exec(lit) ?? /(green|white|blue|red|orange|amber)[^,;.]{0,16}cue/.exec(lit);
      if (play) { const h = hexOf(play[1], LED_HEX); if (h && h !== '#2bff6a') tr[1].playColor = h; }
      if (cue) { const h = hexOf(cue[1], LED_HEX); if (h && h !== '#ff8a1f') tr[1].cueColor = h; }
      if (/arcade/.test(appText(trr))) tr[1].style = 'arcade';
    }
    const tp = dk.find((x) => x[0] === 'tempo'); if (tp) set(tp, 'capColor', capColour(row('pitch_fader')));
    const eqr = named(['knob'], /\beq\b|hi\b|low|trim|gain|filter|level/) ?? row('knob');
    const cap = knobCapOf(eqr); const kcol = capColour(eqr);
    const fr = row('channel_fader');
    if (strips) {
      if (cap && strips[1].knobCap === undefined) strips[1].knobCap = cap;
      if (kcol) strips[1].knobColor = kcol;
      const ft = appText(fr);
      if (/\bfat\b|wide cap|chunky/.test(ft)) strips[1].faderCap = 'fat'; else if (/slim|narrow|thin cap/.test(ft)) strips[1].faderCap = 'slim';
      const fc = capColour(fr); if (fc) strips[1].faderCapColor = fc;
    }
    for (const spec of g) {
      if (['master', 'mic', 'fx-unit'].includes(spec[0])) { if (cap && spec[1].knobCap === undefined) spec[1].knobCap = cap; if (kcol && spec[0] !== 'fx-unit') spec[1].knobColor = kcol; }
      if (spec[0] === 'fx-unit') { const fxr = row('fx_unit'); const lc2 = ledColour(fxr); if (lc2) spec[1].ledColor = lc2; }
      if (spec[0] === 'crossfader') { const xr = row('crossfader'); const xt = appText(xr); if (/\bfat\b|wide cap|chunky/.test(xt)) spec[1].cap = 'fat'; else if (/slim|narrow/.test(xt)) spec[1].cap = 'slim'; const xc = capColour(xr); if (xc) spec[1].capColor = xc; }
      if (spec[0] === 'browse') { const br = row('browse_encoder'); const bt = appText(br); if (/alumin|metal|chrome/.test(bt) && !/metal-look/.test(bt)) spec[1].cap = 'aluminum'; else if (/rubber|soft/.test(bt)) spec[1].cap = 'soft-touch'; }
      if (spec[0] === 'knob-bank' && spec[1].cap === undefined && cap) spec[1].cap = cap;
    }
    // the unit's accent: the light colour its controls name most often (multi-colour lights do not count)
    const votes = new Map();
    for (const k of comps) { const h = ledColour(k); if (h && h !== '#f2f2f4') votes.set(h, (votes.get(h) ?? 0) + (k.type === 'jog_wheel' || k.type === 'performance_pad' ? 2 : 1)); }
    const top = [...votes].sort((a, b) => b[1] - a[1])[0];
    if (!top) {
      // no single control names one colour: look for "red LEDs", "blue backlight", "amber illumination" anywhere in the research text
      const pool = lc([c.layout_summary, ...(c.signature_features ?? []), c.body?.notable_shape, ...comps.flatMap((k) => [k.appearance?.lighting, ...(k.appearance?.colors ?? [])])].join(' | '));
      const COL = '(red|orange|amber|yellow|green|cyan|blue|purple|violet|pink)';
      const LIT = '(leds?|backlight\\w*|backlit|illuminat\\w*|light\\w*|glow\\w*|ring|halo|accent\\w*|lit)';
      for (const re of [new RegExp(`${COL}[ -]${LIT}`, 'g'), new RegExp(`${LIT}[^,.;|]{0,14}\\b${COL}\\b`, 'g')]) {
        for (const m of pool.matchAll(re)) { const word = /^(red|orange|amber|yellow|green|cyan|blue|purple|violet|pink)$/.test(m[1]) ? m[1] : m[2]; const h = hexOf(word, LED_HEX); if (h) votes.set(h, (votes.get(h) ?? 0) + 1); }
      }
    }
    const top2 = top ?? [...votes].sort((a, b) => b[1] - a[1])[0];
    if (top2) look.accent = top2[0];
    else if (comps.some((k) => /white/.test(lc(k.appearance?.lighting)) && !/rgb|multi/.test(lc(k.appearance?.lighting)))) look.accent = '#f2f2f4';
    // caps and buttons that are not black on most rows
    const capVotes = new Map(); let capRows = 0;
    for (const k of comps) if (k.type === 'knob') { capRows += 1; const h = capColour(k); if (h) capVotes.set(h, (capVotes.get(h) ?? 0) + 1); }
    const capTop = [...capVotes].sort((a, b) => b[1] - a[1])[0];
    if (capTop && capTop[1] * 2 > capRows) look.capColor = capTop[0];
    else if (look.legendColor) look.capColor = '#2a2a2e';
    const btnVotes = new Map(); let btnRows = 0;
    for (const k of comps) if (k.type === 'button' || k.type === 'transport_button') { btnRows += 1; const h = capColour(k); if (h) btnVotes.set(h, (btnVotes.get(h) ?? 0) + 1); }
    const btnTop = [...btnVotes].sort((a, b) => b[1] - a[1])[0];
    if (btnTop && btnTop[1] * 2 > btnRows) look.buttonColor = btnTop[0];
    if (pdr && /white|light gr[ae]y|translucent white|milky/.test(lc((pdr.appearance?.colors ?? [])[0]))) look.padColor = '#d9d9dd';
    // traits the catalog has no param for (collected for the coverage report)
    // body furniture the record names: end rails or handles, tall feet
    {
      const bt = lc(`${c.body?.materials} ${(c.body?.finish_colors ?? []).join(' ')} ${c.body?.notable_shape} ${c.body?.feet}`);
      if (/end rails?|side rails?|rails? (on|along|at|down) (both|each|either|the) (side|end)s?|protective rails?|bumper rails?|grip rails?/.test(`${bt} ${text}`)) chassis.endCaps = 'rails';
      else if (/carry(ing)? handles?|grab handles?|side handles?|handles? (on|at) (both|each|either) (side|end)s?/.test(bt)) chassis.endCaps = 'handles';
      const ft = lc(c.body?.feet);
      if (isTurntable && base === 'turntable') { chassis.feet = 'tall'; chassis.feetHeight = 12; }
      else if (/tall|large|big|isolation|insulator|height-adjust|sprung/.test(ft)) { chassis.feet = 'tall'; chassis.feetHeight = 8; }
      else if (/wedge|angled|fold|tilt/.test(ft)) chassis.feet = 'wedge';
    }
    const allApp = comps.map((k) => `${k.type}: ${appText(k)} ${lc(k.appearance?.lighting)} ${lc(k.appearance?.legend)}`).join(' | ');
    const bodyText = lc(`${c.body?.materials} ${(c.body?.finish_colors ?? []).join(' ')} ${c.body?.notable_shape} ${c.body?.feet}`);
    const T = (re, src, label) => { if (re.test(src)) untraits.push(label); };
    T(/concentric|dual[- ]concentric|stacked knob/, allApp, 'concentric (dual) knobs');
    T(/motori[sz]ed fader/, allApp, 'motorized faders');
    T(/oled (strip|scribble)|scribble strip|per-channel (oled|display)/, allApp, 'small per-channel text displays');
    T(/led ring around (each|every|the) (knob|encoder)|ring of leds|led collar/, allApp, 'LED collars around knobs with their own colour');
    T(/two-tone|two tone|contrasting (ring|band|stripe)|colou?red (ring|band|stripe|collar)|colour-coded caps|color-coded caps/, allApp, 'two-tone or colour-coded cap sets (a different colour per knob row)');
    T(/chrome (ring|bezel|trim)|metal (ring|bezel) around/, allApp, 'chrome trim rings around buttons and jogs');
    T(/backlit legend|illuminated legend|lit legend/, allApp, 'backlit legends');
    T(/silk[- ]?screen|printed (graphic|zone|panel)|colou?red (zone|section|panel)|two-tone (panel|top|face)/, allApp + bodyText, 'printed zones or two-tone faceplate sections');
    T(/dust cover|hinged lid|lid\b/, bodyText, 'dust covers and lids');
    T(/handle|grip rail|carry/, bodyText, 'carry handles and grip rails');
    T(/rack ear|rack-mount|19[- ]inch rack|rackmount/, bodyText, 'rack ears');
    T(/wedge|sloped|angled (top|panel|face)|raked/, bodyText, 'wedge or stepped body profile beyond one tilt angle');
    T(/speaker/, bodyText + allApp, 'built-in speakers');
    T(/isolation feet|insulator|sprung feet|large feet|height-adjustable feet/, bodyText + allApp, 'large isolation feet');
    T(/gloss (strip|band|panel)|piano black (strip|band|panel)|glossy (strip|section|top)/, bodyText + allApp, 'gloss strips on a matte top');
    T(/leather|fabric|rubberi[sz]ed (coating|body)|soft-touch (coating|body)/, bodyText, 'leather, fabric or rubberized body coatings');
    T(/transparent|see-through|clear (case|body|shell)/, bodyText, 'transparent bodies');
    T(/front panel|front edge|front-mounted|side-mounted|on the front/, lc(comps.map((k) => k.location).join(' | ')), 'controls on the front or side walls');
    T(/curved|arc|horseshoe/, lc(comps.filter((k) => k.type === 'touch_strip' || k.type === 'vu_meter').map((k) => `${k.geometry?.shape} ${k.geometry?.profile}`).join(' ')), 'curved touch strips and arc meters');
    T(/hex|triang|octagon|irregular/, lc(comps.filter((k) => /button|pad/.test(k.type)).map((k) => k.geometry?.shape).join(' ')), 'pads and buttons that are not square, round or pill shaped');
    T(/screen|display|lcd|oled/, lc(comps.filter((k) => k.type === 'knob' || k.type === 'rotary_encoder').map((k) => `${k.geometry?.profile} ${(k.appearance?.materials ?? []).join(' ')}`).join(' ')), 'knobs with a display in the cap');
  }
  const phones = Boolean(used.master.any || used.master.phones || wantMaster);
  const sy = systemOf(c, base, { turntable: isTurntable, text: all, motorized, strips: nch, booth: wantMaster && !g.find((x) => x[0] === 'master')?.[1].booth === false ? false : wantMaster, phones, mic: g.some((x) => x[0] === 'mic') });
  { const master = g.find((x) => x[0] === 'master'); sy.boothOut = Boolean(master && master[1].booth !== false && sy.audio !== 'none'); }
  if (noScreen && sy.mode !== 'controller') { sy.mode = 'controller'; sy.mediaSlots = 0; if (!sy.usbPorts) sy.usbPorts = 1; }
  if (base === 'controller' && c.category === 'all-in-one' && sy.mode === 'controller' && !noScreen) { sy.mode = 'standalone'; sy.mediaSlots = Math.max(1, sy.mediaSlots); if (sy.audio === 'none') sy.audio = '4-out'; if (sy.power === 'usb-bus') sy.power = 'dc-adapter'; }

  /* ---------------- where things sit: position hints from the research (rough, normalised 0..1) ---------------- */
  const P = (k) => { const q = k?.position_norm; return q && typeof q.x === 'number' && typeof q.y === 'number' ? [Math.round(clamp(q.x, 0, 1) * 1000) / 1000, Math.round(clamp(q.y, 0, 1) * 1000) / 1000] : null; };
  const hRow = (...types) => comps.find((k) => types.includes(k.type) && P(k));
  const hName = (types, re) => comps.find((k) => types.includes(k.type) && re.test(nm(k)) && P(k));
  const multi = pd >= 2;
  // a per-deck row gives one position: keep the left deck's
  const leftDeck = (h) => (h && multi && h[0] > 0.5 ? [Math.round((1 - h[0]) * 1000) / 1000, h[1]] : h);
  const deckRows = {
    jog: hRow('jog_wheel', 'motorized_platter', 'turntable_platter'), platter: hRow('turntable_platter', 'motorized_platter'), tonearm: hRow('tonearm'),
    tempo: hRow('pitch_fader'), transport: hRow('transport_button'), pads: hRow('performance_pad'),
    loop: hName(['button', 'rotary_encoder'], /loop/), stems: hName(['button', 'knob'], /stem|track separation|part (iso|select)/),
    hotcues: hName(['button'], /hot ?cue/), search: hRow('touch_strip') ?? hName(['button'], /search|skip/),
    'deck-display': comps.find((k) => k.type === 'screen' && P(k) && (k.per_deck || base === 'player' || cnt(k) >= 2)) ?? (base === 'player' ? hRow('screen') : undefined),
    'deck-select': hName(['button', 'switch'], /deck (select|switch|[1-4a-d]\b)|layer/),
  };
  const globalRows = {
    crossfader: hRow('crossfader'), master: hName(['knob'], /master/) ?? hRow('headphone_section'), mic: hRow('mic_section') ?? hName(['knob'], /\bmic\b/),
    'fx-unit': hRow('fx_unit') ?? hName(['knob', 'button', 'rotary_encoder'], /fx|effect/), browse: hRow('browse_encoder'),
    'main-display': comps.find((k) => k.type === 'screen' && P(k) && !k.per_deck) ?? hRow('screen'), 'master-meter': hRow('vu_meter'),
  };
  const dh = dk.map((sp) => leftDeck(P(deckRows[sp[0]])) ?? 0);
  let fxSeen = 0;
  const gh = g.map((sp) => {
    const forced = hintOf.get(sp);
    if (forced) return [Math.round(clamp(forced[0], 0, 1) * 1000) / 1000, Math.round(clamp(forced[1], 0, 1) * 1000) / 1000];
    const own = rowOf.get(sp);
    if (own) return P(own) ?? 0;
    if (sp[0] === 'fx-unit') {
      const h = sp[1].variant === 'paddles' ? P(hRow('paddle_lever')) ?? P(globalRows['fx-unit']) : P(globalRows['fx-unit']);
      fxSeen += 1;
      // two units sit on either side
      return h ? (fxSeen === 2 ? [Math.round((1 - h[0]) * 1000) / 1000, h[1]] : h) : 0;
    }
    return P(globalRows[sp[0]]) ?? 0;
  });
  const sh = strips ? P(hRow('channel_fader')) : null;
  // decks: mirrored (pitch fader on the outside of both) or the same way round (pitch fader on the right of both)
  let mr = 1;
  {
    const jh = leftDeck(P(deckRows.jog)); const th = leftDeck(P(deckRows.tempo));
    const sum = lc(c.layout_summary);
    if (/(tempo|pitch) (slider|fader)[^.]{0,50}(on (its|the|their) right|right (edge|side|of))|same (orientation|way round)|not mirrored|non-mirrored|identical decks/.test(sum)) mr = 0;
    else if (/mirror(ed)?[- ](image|layout|decks?|style)|decks? (are )?mirrored|symmetric/.test(sum)) mr = 1;
    else if (jh && th) mr = th[0] > jh[0] + 0.02 ? 0 : 1;
  }

  const sizeConf = c.body?.width_mm?.c;
  const sizeKnown = tw !== null && td !== null && (sizeConf === 'pub' || sizeConf === '3p');
  const kw = [
    rotary ? 'rotary' : '', motorized ? 'motorized motorised' : '', /battle|scratch/.test(text) ? 'battle scratch' : '',
    sy.mode !== 'controller' ? 'standalone' : '', /stem/.test(text) ? 'stems' : '', isTurntable ? (/(direct)[- ]drive/.test(all) ? 'direct drive' : /belt/.test(all) ? 'belt drive' : '') : '',
    c.status === 'discontinued' ? 'discontinued classic' : 'current',
  ].filter(Boolean).join(' ');

  const partsWord = [];
  // DECK RULE: a row says what loads. Physical decks are counted; a unit that switches them to more software decks says so
  const layered = base === 'controller' && pd > 0 && decksDeclared > pd;
  if (pd > 0 && !isTurntable && !mixerPads) partsWord.push(`${pd} deck${pd === 1 ? '' : 's'}${layered ? ` (switch to ${decksDeclared})` : ''}`);
  if (realCh > 0) partsWord.push(`${realCh} channel${realCh === 1 ? '' : 's'}`);
  const kind = { controller: 'Controller', 'all-in-one': 'Standalone all-in-one', mixer: rotary ? 'Rotary mixer' : 'Mixer', player: 'Media player', turntable: 'Turntable', pads: 'Pad controller', effects: 'Effects unit', modular: 'Modular controller', other: 'Add-on unit' }[cat];
  const blurb = `${kind}${partsWord.length ? `, ${partsWord.join(', ')}` : ''}${c.year_released ? `, ${c.year_released}` : ''}`;

  const fidelity = mappedRows >= 8 && flags.filter((f) => /shown as/.test(f)).length === 0 ? 1 : 0;
  stats.models[c.id] = { rows: comps.length, mapped: mappedRows, flags, msrp: v(c.msrp_usd), size: tw !== null && td !== null ? sizeConf ?? 'est' : null, untraits: [...new Set(untraits)], rules: [...new Set(ruleNotes)] };

  // SECTION RULE: a controller whose summary puts the mixer between the decks gets three faceplate panels (deck, mixer,
  // deck) with seams; the mixer panel is recessed when the text says so. finalize measures the panels off the fitted layout.
  let sec = 0;
  {
    const sum = lc(`${c.layout_summary} ${c.body?.notable_shape}`);
    if (base === 'controller' && pd >= 2 && strips && /(mixer|mixing)[^.]{0,60}(centre|center|middle|between)|(centre|center|central|middle)[^.]{0,30}(mixer|mixing)|flank|decks? (on|at) (each|either|both) (side|end)|mirror|symmetric|either side of the mixer/.test(sum)) sec = /recess|sunken|inset|separate (mixer )?(panel|plate|section)|stepped/.test(sum) ? 2 : 1;
  }
  const rec = {
    i: c.id, b: c.brand, m: c.model,
    ...(c.year_released ? { y: c.year_released } : {}),
    c: cat, s: base,
    d: base === 'mixer' || base === 'addon' ? 0 : Math.max(pd, isTurntable || base === 'player' ? 1 : 0), n: realCh,
    ...(layered ? { ld: decksDeclared } : {}),
    ...(hiddenWhy(c) ? { hd: hiddenWhy(c) } : {}),
    ...(softwareOf(c).names.length ? { sw: softwareOf(c).names } : {}),
    ...(realH ? { rh: Math.round(realH) } : {}),
    w: tw ? Math.round(tw) : 0, dp: td ? Math.round(td) : 0, h: chassis.height ?? 0,
    k: sizeKnown ? 1 : 0, f: fidelity, p: 0, t: blurb, kw,
    x: {
      pd, dk, g, ...(strips ? { st: strips } : {}), ch: chassis, ...(Object.keys(look).length ? { lk: look } : {}), sy, tw: tw && td ? Math.round(tw) : 0, td: tw && td ? Math.round(td) : 0,
      ...(dh.some(Boolean) ? { dh } : {}), ...(gh.some(Boolean) ? { gh } : {}), ...(sh ? { sh } : {}), ...(pd >= 2 ? { mr } : {}),
      // where the size comes from: pub (maker), 3p (a shop or review), mem or est (the researcher's estimate), sib (closest sibling in the library)
      ...(tw && td ? { sz: sizeConf === 'pub' || sizeConf === '3p' ? sizeConf : 'est' } : {}),
      ...(sec ? { sec } : {}),
      ...(ringSpecs.grid && Object.keys(ringSpecs).length > 1 && pd === 0 && !strips ? { rg: Object.fromEntries(Object.entries(ringSpecs).map(([side, sp]) => [side, g.indexOf(sp)])) } : {}),
    },
  };
  return rec;
}

const out = models.map(convert);
for (const r of out) {
  const fix = SIZE_FIX[r.i];
  if (!fix) continue;
  const keepIt = (m) => (fix.keep ? fix.keep.includes(m[0]) : !(fix.drop ?? []).includes(m[0]));
  // position hints run in step with the part lists: drop them with their part
  if (r.x.dh) r.x.dh = r.x.dh.filter((_, i) => keepIt(r.x.dk[i]));
  if (r.x.gh) r.x.gh = r.x.gh.filter((_, i) => keepIt(r.x.g[i]));
  r.x.dk = r.x.dk.filter(keepIt);
  r.x.g = r.x.g.filter(keepIt);
  if (fix.keep) { delete r.x.st; delete r.x.rg; }
  for (const m of [...r.x.dk, ...r.x.g]) if (fix.set?.[m[0]]) Object.assign(m[1], fix.set[m[0]]);
  for (const [type, params] of fix.add ?? []) {
    r.x.g.push([type, { ...params }, 1]); // a leftover: it takes free room on the real faceplate
    if (r.x.gh) r.x.gh.push(0);
  }
  for (const [type, params, hint] of fix.deckAdd ?? []) {
    if (r.x.dk.some((m) => m[0] === type)) continue;
    r.x.dk.push([type, { ...params }]);
    if (r.x.dh) r.x.dh.push(hint ?? 0);
  }
}
const ids = new Set(out.map((r) => r.i));
if (ids.size !== out.length) throw new Error('duplicate ids in the library');

/* ---------- units with no size at all: the closest sibling's (same brand and family, else same kind, decks and channels) ---------- */
{
  const family = (m) => lc(m).replace(/[^a-z]+/g, ' ').trim().split(' ')[0] ?? '';
  const sized = out.filter((r) => r.x.tw > 0 && r.x.td > 0 && r.x.sz !== 'sib');
  for (const r of out) {
    if (r.x.tw > 0 && r.x.td > 0) continue;
    const score = (o) => (o.c === r.c ? 0 : 50) + (o.b === r.b ? 0 : 6) + (o.b === r.b && family(o.m) === family(r.m) ? 0 : 4) + Math.abs(o.d - r.d) * 5 + Math.abs(o.n - r.n) * 3 + Math.abs(o.x.pd - r.x.pd) * 8
      + Math.abs((o.x.dk.length * o.x.pd + o.x.g.length + (o.x.st?.[0] ?? 0)) - (r.x.dk.length * r.x.pd + r.x.g.length + (r.x.st?.[0] ?? 0))) * 0.6 + Math.abs((o.y ?? 2015) - (r.y ?? 2015)) * 0.1;
    const best = sized.filter((o) => o.s === r.s).sort((a, b) => score(a) - score(b) || (a.i < b.i ? -1 : 1))[0];
    if (best) { r.x.tw = best.x.tw; r.x.td = best.x.td; r.x.sz = 'sib'; r.x.sb = best.i; r.w = best.x.tw; r.dp = best.x.td; }
  }
}

/* ---------- family signature: a unit with no light colour of its own takes the one its closest family names most ---------- */
{
  const fam = (r) => `${r.b}|${lc(r.m).replace(/[^a-z]+/g, ' ').trim().split(' ')[0] ?? ''}`;
  const tally = (key) => { const t = new Map(); for (const r of out) { const a = r.x.lk?.accent; if (!a || a === '#f2f2f4') continue; const k = key(r); const m = t.get(k) ?? new Map(); m.set(a, (m.get(a) ?? 0) + 1); t.set(k, m); } return t; };
  const byFam = tally(fam); const byBrand = tally((r) => r.b);
  const best = (m) => (m ? [...m].sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1))[0] : null);
  for (const r of out) {
    if (r.x.lk?.accent) continue;
    const pick = best(byFam.get(fam(r))) ?? best(byBrand.get(r.b));
    if (pick && pick[1] >= 2) { r.x.lk = { ...(r.x.lk ?? {}), accent: pick[0] }; r.x.fa = 1; }
  }
}

/* ---------- hand-laid flagship files replace the converter's result (checked again by finalize with the real engine) ---------- */
{
  const dirs = ['controllers', 'other'].map((d) => resolve(HERE, 'flagships', d));
  let merged = 0;
  for (const dir of dirs) {
    let files = [];
    try { files = readdirSync(dir).filter((f) => f.endsWith('.json')).sort(); } catch { /* no folder yet */ }
    for (const f of files) {
      const id = f.replace(/\.json$/, '');
      const r = out.find((o) => o.i === id);
      if (!r) { console.error(`flagship ${f}: no library unit with this id, skipped`); continue; }
      let file = null;
      try { file = JSON.parse(readFileSync(resolve(dir, f), 'utf8')); } catch (e) { console.error(`flagship ${f}: does not parse (${e.message}), the converter's result stays`); continue; }
      if (!file || !Array.isArray(file.parts) || !file.body || !(file.body.width > 0) || !(file.body.depth > 0)) { console.error(`flagship ${f}: no body or parts, the converter's result stays`); continue; }
      // kept beside the converter's own result: finalize takes the file only when it builds cleanly
      r.x.fl = { base: file.base, body: file.body, look: file.look, system: file.system, parts: file.parts.map((q) => { const spec = [q.type, q.params ?? {}, Math.round(q.x * 10) / 10, Math.round(q.y * 10) / 10, q.rot ?? 0, q.deck ?? q.channel ?? 0, q.mirrored ? 1 : 0]; const face = ['top', 'front', 'rear'].indexOf(q.face); if (face > 0) spec.push(face); return spec; }) };
      merged += 1;
    }
  }
  if (merged) console.log(`flagship files read: ${merged}`);
}
// position hints are only needed while fitting: they travel in their own file, not in the app's chunk
{
  const hints = {};
  for (const r of out) { if (r.x.dh || r.x.gh || r.x.sh) hints[r.i] = { ...(r.x.dh ? { dh: r.x.dh } : {}), ...(r.x.gh ? { gh: r.x.gh } : {}), ...(r.x.sh ? { sh: r.x.sh } : {}) }; delete r.x.dh; delete r.x.gh; delete r.x.sh; }
  writeFileSync(resolve(HERE, 'hints.json'), JSON.stringify(hints));
}
writeFileSync(OUT, JSON.stringify(out));
writeFileSync(STATS, JSON.stringify(stats, null, 1));
const bytes = Buffer.byteLength(JSON.stringify(out));
console.log(`library: ${out.length} models, phase ${PHASE}, data.json ${(bytes / 1024).toFixed(1)} kB, detailed ${out.filter((r) => r.f).length}`);

// second half: build every record with the real engine (final body sizes, part counts, coverage report)
if (process.env.LIB_SKIP_FINALIZE !== '1') {
  const res = spawnSync('npx', ['vitest', 'run', '--config', '../tools/library/vitest.gen.config.mjs', 'finalize'], {
    cwd: resolve(ROOT, 'app'), env: { ...process.env }, encoding: 'utf8', maxBuffer: 64 * 1024 * 1024,
  });
  const outText = `${res.stdout ?? ''}${res.stderr ?? ''}`;
  const sumFile = resolve(HERE, 'finalize-summary.txt');
  if (res.status === 0 && /1 passed/.test(outText) && existsSync(sumFile) && readFileSync(sumFile, 'utf8').trim()) console.log(readFileSync(sumFile, 'utf8').trim());
  else { console.error(outText.slice(-3000)); console.error('finalize did not run: data.json has no final sizes yet. Run: cd app && npx vitest run --config ../tools/library/vitest.gen.config.mjs finalize'); process.exitCode = 1; }
}
