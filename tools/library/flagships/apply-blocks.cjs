#!/usr/bin/env node
/**
 * Puts the round 7 and 8 building blocks on hand-laid units that were laid out before those blocks existed:
 * panels with seams (deck | mixer | deck, mixer columns, a screen panel), feet, end caps, the right jog centre and
 * platter look, and front-wall parts where the research record lists front controls.
 *
 *   node tools/library/flagships/apply-blocks.cjs [id ...]        (no id = every unit in the table below)
 *
 * Needs the dev server (http://localhost:5190 or GB_URL): the engine gives every part's footprint, the seams are put
 * in the clear strips between the deck parts and the mixer parts, and a seam that would cut through a part is not made.
 * Safe to run again: panels are rebuilt, settings are set, wall parts carry a note that starts "front wall:".
 * Settings the catalog does not have are left out and printed. Then run check-flagship.mjs for each unit.
 */
const fs = require('fs');
const path = require('path');
const { open } = require('../../compare/engine.cjs');

const DISPLAY_JOG = { display: 'screen-small', displaySize: 36, displayContent: 'art', displayColor: 'white' };
/** per unit: body fields, settings per part type, the kind of panels, wall parts */
const UNITS = {
  'pioneer-dj-ddj-flx10': { body: { feet: 'round', feetHeight: 6, endCaps: 'none' }, panels: 'decks', set: { jog: { display: 'screen-round', displaySize: 38, displayContent: 'art', displayColor: 'white', rim: 'plain' } } },
  'pioneer-dj-ddj-rev7': {
    body: { feet: 'round', feetHeight: 8, endCaps: 'none' }, panels: 'decks',
    set: { jog: { rim: 'plain', platterColor: '#0c0c0e', slipmat: 'black', display: 'screen-round', displaySize: 40, displayContent: 'art', displayColor: 'white' } },
    front: [['mic', { mics: '1', eq: true, onButton: false, layout: 'row', knobSize: 'pocket', spacing: 'tight' }, 0.36, 'mic level and tone (place approximate)'], ['headphones', { mix: true, split: false, layout: 'row', knobSize: 'pocket', spacing: 'tight' }, 0.6, 'headphone mix and level (place approximate)']],
  },
  'pioneer-dj-cdj-3000': { body: { feet: 'round', feetHeight: 6 }, panels: 'screen-row', set: { jog: DISPLAY_JOG } },
  'pioneer-dj-djm-900nxs2': { body: { feet: 'round', feetHeight: 5 }, panels: 'columns' },
  'technics-sl-1200mk7': { body: { feet: 'round', feetHeight: 14 }, panels: 'none' },
  'rane-one-mkii': {
    body: { feet: 'round', feetHeight: 8, endCaps: 'none' }, panels: 'decks',
    set: { jog: { rim: 'strobe', platterColor: '#0c0c0e', slipmat: 'black' } },
    front: [['headphones', { mix: true, split: true, layout: 'row', knobSize: 'pocket', spacing: 'tight' }, 0.38, 'headphone mix, level and split cue (place approximate)'], ['single-knob', { function: 'xfader-curve', legend: 'CONTOUR', size: '11', spacing: 'tight' }, 0.5, 'crossfader contour (place approximate)']],
  },
  'rane-one': { body: { feet: 'round', feetHeight: 8, endCaps: 'none' }, panels: 'decks', set: { jog: { rim: 'strobe', platterColor: '#0c0c0e', slipmat: 'black' } } },
  'alphatheta-xdj-az': { body: { feet: 'round', feetHeight: 6, endCaps: 'none' }, panels: 'decks+screen', set: { jog: DISPLAY_JOG } },
  'denon-dj-sc6000-prime': { body: { feet: 'round', feetHeight: 6 }, panels: 'screen-row', set: { jog: { display: 'screen-round', displaySize: 40, displayContent: 'art', displayColor: 'white' } } },
  'pioneer-dj-ddj-flx4': { body: { feet: 'round', feetHeight: 3, endCaps: 'none' }, panels: 'decks' },
  'allen-heath-xone-96': { body: { feet: 'round', feetHeight: 5 }, panels: 'columns' },
};
const MIXER_TYPES = ['channel-strip', 'crossfader', 'fader-bank'];
const SCREEN_TYPES = ['main-display', 'deck-display', 'single-screen'];
const r1 = (v) => Math.round(v * 10) / 10;

const dirs = ['controllers', 'other'].map((d) => path.resolve(__dirname, d));
const fileOf = (id) => dirs.map((d) => path.join(d, `${id}.json`)).find((p) => fs.existsSync(p));

(async () => {
  const ids = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(UNITS);
  const { browser, page } = await open();
  /** footprints of every part, the wall size and the format problems of a flagship file, from the engine */
  const measure = (file) => page.evaluate(async (f) => {
    const fl = await import('/src/core/library/flagship.ts');
    const { resolveBuild } = await import('/src/core/resolve.ts');
    const { wallSize } = await import('/src/core/defaults.ts');
    const problems = fl.validateFlagship(f, f.id);
    let bounds = []; let wall = null; let lp = null;
    try { const b = fl.flagshipToBuild(f); bounds = resolveBuild(b).modules.map((m) => ({ ...m.bounds, face: m.face || 'top' })); wall = wallSize(b.chassis, 'front'); lp = fl.layoutProblems(b); } catch (e) { problems.push(String(e)); }
    return { problems, bounds, wall, overlaps: lp ? lp.overlaps.length : -1, outside: lp ? lp.outside.length : -1 };
  }, file);
  for (const id of ids) {
    const spec = UNITS[id]; const p = fileOf(id);
    if (!spec || !p) { console.log(`${id}: ${spec ? 'no flagship file' : 'not in the table'}, skipped`); continue; }
    const f = JSON.parse(fs.readFileSync(p, 'utf8'));
    const said = [];
    Object.assign(f.body, spec.body || {});
    for (const part of f.parts) if (spec.set && spec.set[part.type]) { part.params = { ...(part.params || {}), ...spec.set[part.type] }; if ('display' in spec.set[part.type]) delete part.params.center; }
    f.parts = f.parts.filter((q) => !String(q.note || '').startsWith('front wall:'));
    delete f.body.sections;
    // settings the catalog does not know are taken out again
    let m = await measure(f);
    for (let round = 0; round < 4 && m.problems.length; round++) {
      let changed = false;
      for (const pr of m.problems) { const k = /parts\[(\d+)\][^:]*: no param "([^"]+)"/.exec(pr) || /parts\[(\d+)\][^:]*: (\w+) "[^"]*" is not one of/.exec(pr); if (k && f.parts[+k[1]] && k[2] in f.parts[+k[1]].params) { said.push(`${f.parts[+k[1]].type}.${k[2]} not in the catalog, left out`); delete f.parts[+k[1]].params[k[2]]; changed = true; } }
      if (!changed) break;
      m = await measure(f);
    }
    const W = f.body.width; const D = f.body.depth;
    const top = f.parts.map((q, i) => ({ q, b: m.bounds[i] })).filter((x) => x.b && x.b.face === 'top');
    /** a vertical seam in the clear strip left (side -1) or right (side 1) of a block of parts; null when a part is in the way */
    const seamX = (edge, side) => {
      const others = top.map((x) => x.b).filter((b) => (side < 0 ? b.x + b.w <= edge + 0.5 : b.x >= edge - 0.5));
      const near = side < 0 ? Math.max(0, ...others.map((b) => b.x + b.w)) : Math.min(W, ...others.map((b) => b.x));
      const x = r1((near + edge) / 2);
      const cut = top.some(({ b }) => b.x < x - 0.5 && b.x + b.w > x + 0.5);
      return cut || x < 20 || x > W - 20 ? null : x;
    };
    const sections = [];
    const mix = top.filter((x) => MIXER_TYPES.includes(x.q.type));
    if ((spec.panels === 'decks' || spec.panels === 'decks+screen' || spec.panels === 'columns') && mix.length) {
      let x0 = Math.min(...mix.map((x) => x.b.x)); let x1 = Math.max(...mix.map((x) => x.b.x + x.b.w));
      // parts without a deck that stand in the mixer's column belong to it
      for (let round = 0; round < 3; round++) for (const { q, b } of top) if (!q.deck && !SCREEN_TYPES.includes(q.type) && Math.min(b.x + b.w, x1) - Math.max(b.x, x0) > b.w * 0.5) { x0 = Math.min(x0, b.x); x1 = Math.max(x1, b.x + b.w); }
      const L = seamX(x0, -1); const R = seamX(x1, 1);
      const names = spec.panels === 'columns' ? ['left', 'channels', 'right'] : ['deck-l', 'mixer', 'deck-r'];
      if (L !== null && R !== null && L > 20 && R < W - 20) sections.push({ id: names[0], x: 0, y: 0, w: L, h: D }, { id: names[1], x: L, y: 0, w: r1(R - L), h: D }, { id: names[2], x: R, y: 0, w: r1(W - R), h: D });
      else if (L !== null && L > 20) sections.push({ id: names[0], x: 0, y: 0, w: L, h: D }, { id: names[1], x: L, y: 0, w: r1(W - L), h: D });
      else if (R !== null && R < W - 20) sections.push({ id: names[1], x: 0, y: 0, w: R, h: D }, { id: names[2], x: R, y: 0, w: r1(W - R), h: D });
      else said.push('no clear strip for the seams, panels not made');
    }
    const screens = top.filter((x) => SCREEN_TYPES.includes(x.q.type)).sort((a, b) => b.b.w * b.b.h - a.b.w * a.b.h);
    if ((spec.panels === 'screen-row' || spec.panels === 'decks+screen') && screens.length) {
      const s = screens[0].b;
      if (spec.panels === 'screen-row') {
        const below = top.map((x) => x.b).filter((b) => b.y >= s.y + s.h - 0.5);
        const y = r1((s.y + s.h + Math.min(D, ...below.map((b) => b.y))) / 2);
        const cut = top.some(({ b }) => b.y < y - 0.5 && b.y + b.h > y + 0.5);
        if (!cut && y > 20 && y < D - 20) sections.push({ id: 'screen', x: 0, y: 0, w: W, h: y }, { id: 'deck', x: 0, y, w: W, h: r1(D - y) });
        else said.push('a part crosses the line under the screen, panels not made');
      } else sections.push({ id: 'screen', x: r1(Math.max(0, s.x - 3)), y: r1(Math.max(0, s.y - 3)), w: r1(Math.min(W, s.x + s.w + 3) - Math.max(0, s.x - 3)), h: r1(Math.min(D, s.y + s.h + 3) - Math.max(0, s.y - 3)), color: '#0d0d0f', finish: 'gloss' });
    }
    if (sections.length) f.body.sections = sections;
    // front wall parts: placed by their share of the width, in a row at mid height, only when the wall has room
    let added = 0;
    for (const [type, params, share, what] of spec.front || []) {
      if (f.parts.length >= 80) { said.push(`front ${type} left out: 80 parts`); continue; }
      const trial = { ...f, parts: [...f.parts, { type, face: 'front', params, x: 0, y: 0, note: `front wall: ${what}` }] };
      const t = await measure(trial); const b = t.bounds[t.bounds.length - 1];
      if (!b || !t.wall || b.h > t.wall.height || t.problems.length) { said.push(`front ${type} does not fit the wall (${b ? b.h : '?'} of ${t.wall ? t.wall.height : '?'} mm)${t.problems.length ? ': ' + t.problems[0] : ''}`); continue; }
      const x = Math.round(Math.min(t.wall.x0 + t.wall.width - b.w, Math.max(t.wall.x0, W * share - b.w / 2)) * 2) / 2;
      const y = Math.round((t.wall.y0 + (t.wall.height - b.h) / 2) * 2) / 2;
      f.parts.push({ type, face: 'front', params, x, y, note: `front wall: ${what}` }); added += 1;
    }
    const end = await measure(f);
    fs.writeFileSync(p, JSON.stringify(f, null, 1) + '\n');
    console.log(`${id}: ${(f.body.sections || []).length} panels (${(f.body.sections || []).map((s) => `${s.id} ${s.x}..${r1(s.x + s.w)}`).join(', ') || 'none'}), feet ${f.body.feet} ${f.body.feetHeight} mm, ${added} front parts, ${f.parts.length} parts; format problems ${end.problems.length}, overlaps ${end.overlaps}, outside ${end.outside}${said.length ? `\n   ${said.join('; ')}` : ''}${end.problems.length ? `\n   ! ${end.problems.slice(0, 3).join(' | ')}` : ''}`);
  }
  await browser.close();
})();
