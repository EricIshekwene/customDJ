// Final verification pass against the dev server on :5190. Usage: node tools/verify.cjs <outDir>
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2] || '/tmp/shots';
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text().slice(0, 300)); });
  page.on('pageerror', (e) => errors.push('PAGEERROR ' + e.message.slice(0, 300)));
  // other engineers' hot reloads must not reset the page in the middle of a pass
  await page.routeWebSocket(/.*/, () => {});
  await page.goto('http://localhost:5190/', { waitUntil: 'load' });
  // the first visit follows the system colour scheme: pin the light theme so every check starts from the studio look
  await page.evaluate(() => { localStorage.clear(); localStorage.setItem('gear-builder.welcome.v1', '1'); localStorage.setItem('gear-builder.dark.v1', '0'); });
  await page.reload({ waitUntil: 'load' });
  // the store is there once the app has started; on a busy machine that can take longer than a fixed wait
  await page.waitForFunction(() => !!window.__builder, null, { timeout: 30000 }).catch(() => errors.push('APP did not start: window.__builder is missing after 30 s'));
  await page.waitForTimeout(5000);
  const S = (fn, arg) => page.evaluate(fn, arg);
  const res = {};
  // the build check pill in the header, as a person reads it. Since round 8 it shows the verdict's own headline and
  // counts, the same words as the sheet (B10 / R7-5): "Playable as is", "Playable as is 2 suggestions",
  // "Not playable yet 1 to fix", "Playable, with things to check 1 worth a look"
  const verdict = () => S(() => {
    const el = document.querySelector('.check-pill');
    return el ? el.innerText.replace(/\s+/g, ' ').trim() : '?';
  });
  // what "Complete" was: no error and no warning open (suggestions and limits are allowed)
  const clean = (pill) => /^Playable/.test(pill) && !/to fix|worth a look|issue/i.test(pill);
  const broken = (pill) => /Not playable yet|to fix/.test(pill) && !/^Playable as is/.test(pill);
  // what stands between a build and "Complete": the titles of its errors and warnings, straight from the rules
  const issueTitles = () => S(async () => {
    try {
      const rules = await import('/src/core/rules/index.ts');
      const { resolveBuild } = await import('/src/core/resolve.ts');
      const v = rules.validate(resolveBuild(window.__builder.getState().build));
      return v.issues.filter((i) => i.severity !== 'info').map((i) => `${i.severity}: ${i.title}`);
    } catch (e) { return ['(issue titles not available: ' + String(e.message || e).slice(0, 80) + ')']; }
  });
  const failed = [];
  await page.screenshot({ path: `${out}/v-0-first.png` });

  // A. every template: pill must read Complete
  res.templates = {};
  for (const t of ['ctl-essentials', 'ctl-performance', 'ctl-battle', 'ctl-pocket', 'ply-club', 'ply-compact', 'mix-club', 'mix-battle', 'mix-rotary']) {
    await S((t) => { const s = window.__builder.getState(); s.newBuild(t.startsWith('ctl') ? 'controller' : t.startsWith('ply') ? 'player' : 'mixer', t); }, t);
    await page.waitForTimeout(3500);
    res.templates[t] = { pill: await verdict(), price: await S(() => document.body.innerText.match(/\$[\d,]+/)?.[0]) };
    if (!clean(res.templates[t].pill)) failed.push(`template ${t}: pill reads "${res.templates[t].pill}", expected "Playable" with nothing to fix or look at: ${(await issueTitles()).join(' / ')}`);
    await page.screenshot({ path: `${out}/v-t-${t}.png` });
  }

  // B. the headline example: remove play/cue, add a single Play button for deck 2 -> no "no play button" error
  await S(() => { const s = window.__builder.getState(); s.newBuild('controller', 'ctl-essentials'); });
  await page.waitForTimeout(1500);
  res.singlePlay = await S(async () => {
    const s = window.__builder.getState();
    const t = s.build.modules.find((m) => m.type === 'transport' && m.deck === 2);
    s.removeModule(t.id);
    await new Promise((r) => setTimeout(r, 400));
    const before = document.body.innerText.includes('issue');
    window.__builder.getState().addModule('single-button', { deck: 2, params: { function: 'play' } });
    window.__builder.getState().addModule('single-button', { deck: 2, params: { function: 'cue' } });
    await new Promise((r) => setTimeout(r, 600));
    return { issueAfterRemove: before };
  });
  res.singlePlay.pillAfter = await verdict();
  if (!clean(res.singlePlay.pillAfter)) failed.push(`single play and cue buttons: pill reads "${res.singlePlay.pillAfter}": ${(await issueTitles()).join(' / ')}`);
  // fix path: remove a jog, apply the fix from the drawer, expect Complete and same chassis depth
  res.fix = await S(async () => {
    const s = window.__builder.getState(); s.newBuild('controller', 'ctl-essentials');
    await new Promise((r) => setTimeout(r, 300));
    const st = window.__builder.getState(); const d0 = st.build.chassis.depth;
    const j = st.build.modules.find((m) => m.type === 'transport' && m.deck === 2); st.removeModule(j.id);
    return { d0 };
  });
  await page.waitForTimeout(600);
  // wording: with an error open the pill says "Not playable yet · 1 to fix", the same words as the sheet
  res.fix.pillBroken = await verdict();
  if (!broken(res.fix.pillBroken)) failed.push(`deck 2 without play and cue: pill reads "${res.fix.pillBroken}", expected "Not playable yet" and "to fix"`);
  await page.locator('.check-pill').click(); await page.waitForTimeout(600);
  // B10 / R7-5: the sheet's line under "Build check" is the pill's words, headline and counts, in the same order
  res.fix.sheetLine = await S(() => document.querySelector('.check-drawer .sheet-sub')?.innerText.replace(/\s+/g, ' ').trim() || '?');
  const same = (t) => t.replace(/·/g, ' ').replace(/\s+/g, ' ').trim();
  if (same(res.fix.sheetLine) !== same(res.fix.pillBroken)) failed.push(`pill "${res.fix.pillBroken}" and sheet "${res.fix.sheetLine}" do not say the same`);
  const fixBtn = page.getByRole('button', { name: /play and cue/i }).last();
  res.fix.button = await fixBtn.innerText().catch(() => 'NONE');
  await fixBtn.click({ timeout: 20000 }).catch((e) => { res.fix.clickError = e.message.slice(0, 80); });
  await page.waitForTimeout(1200); await page.keyboard.press('Escape'); await page.waitForTimeout(400);
  res.fix.pillAfter = await verdict();
  if (!clean(res.fix.pillAfter)) failed.push(`after the one-tap fix: pill reads "${res.fix.pillAfter}": ${(await issueTitles()).join(' / ')}`);
  res.fix.d1 = await S(() => window.__builder.getState().build.chassis.depth);
  await page.screenshot({ path: `${out}/v-1-after-fix.png` });

  // C. MIDI-only choice must not turn the build red
  await S(() => { const s = window.__builder.getState(); s.newBuild('controller', 'ctl-essentials'); s.setSystem({ audio: 'none' }); });
  await page.waitForTimeout(800);
  res.midiOnly = await verdict();
  if (!clean(res.midiOnly)) failed.push(`MIDI only: pill reads "${res.midiOnly}": ${(await issueTitles()).join(' / ')}`);

  // D. play mode: sound + moving platter
  await S(() => { const s = window.__builder.getState(); s.newBuild('controller', 'ctl-essentials'); s.setView('orbit'); });
  await page.waitForTimeout(3000);
  // A real pointer click on the Design / Play switch, the way a person does it: find the button, make sure nothing
  // lies on top of its centre, press there. (locator.click() also waits for the page to hold still between several
  // round trips; under software WebGL on a busy machine that alone took 4.8 s of a 5 s limit and reported a timeout
  // although the click landed. The app was fine: nothing overlaps the switch and its name is still "Play".)
  const playToggle = page.getByRole('button', { name: /^Play$/ }).first();
  const playBox = await playToggle.boundingBox({ timeout: 20000 }).catch(() => null);
  if (!playBox) res.playToggleError = 'no button named Play';
  else {
    const at = [playBox.x + playBox.width / 2, playBox.y + playBox.height / 2];
    const onTop = await S(([x, y]) => { const e = document.elementFromPoint(x, y); const b = e && e.closest('button'); return b ? b.innerText.trim() : (e ? e.tagName + '.' + e.className : 'nothing'); }, at);
    if (onTop !== 'Play') res.playToggleError = `covered by ${String(onTop).slice(0, 60)}`;
    const t0 = Date.now();
    await page.mouse.click(at[0], at[1]);
    await page.waitForFunction(() => window.__play && window.__play.usePlay.getState().enabled, null, { timeout: 5000 }).catch(() => { res.playToggleError = res.playToggleError || 'clicked Play, play mode did not start'; });
    res.playToggle = { onTop, ms: Date.now() - t0 };
  }
  await page.waitForTimeout(800);
  res.play = await S(async () => {
    const P = window.__play; if (!P) return { missing: true };
    const st = P.usePlay.getState(); const enabled = st.enabled;
    const b = window.__builder.getState().build;
    const tr = b.modules.find((m) => m.type === 'transport' && m.deck === 1);
    st.press(`${tr.id}:play`); st.release(`${tr.id}:play`);
    await new Promise((r) => setTimeout(r, 2500));
    const dbg = P.debug || {};
    const rms = dbg.rms ? dbg.rms() : (dbg.level ? dbg.level() : null);
    return { enabled, rms, debugKeys: Object.keys(dbg) };
  });
  await page.screenshot({ path: `${out}/v-2-play-a.png` });
  await page.waitForTimeout(1200);
  await page.screenshot({ path: `${out}/v-2-play-b.png` });
  await S(() => window.__play && window.__play.usePlay.getState().setEnabled(false));

  // E. memory: scrub a platter colour 120 times
  res.memory = await S(async () => {
    const st = window.__builder.getState(); const j = st.build.modules.find((m) => m.type === 'jog');
    const mem = () => (window.__stage && window.__stage.memory ? window.__stage.memory() : null);
    const before = JSON.stringify(mem());
    st.beginGesture();
    for (let i = 0; i < 120; i++) { window.__builder.getState().setModuleParam(j.id, 'color', '#' + ((i * 2654435761) >>> 8 & 0xffffff).toString(16).padStart(6, '0'), true); await new Promise((r) => setTimeout(r, 30)); }
    await new Promise((r) => setTimeout(r, 1500));
    return { before, after: JSON.stringify(mem()) };
  });

  // G. library: 12 real units across all five bases, loaded the way a person does it: the Base step's gear list,
  // the search field, a click on the row, and "Replace" on the question when the build on screen has been edited.
  {
    const lib = { units: {}, failed: [] };
    const mem = () => S(() => (window.__stage && window.__stage.memory ? window.__stage.memory() : null));
    const toTemplate = async () => { await S(() => window.__builder.getState().newBuild('controller', 'ctl-essentials')); await page.waitForTimeout(3000); };
    // straight through the library module: only for the warm-up and the memory rounds, never for the checked pass
    const loadUnit = (id) => S(async (id) => {
      const m = await import('/src/core/library/index.ts');
      const b = await m.buildFromLibrary(id);
      window.__builder.getState().startFrom(b);
      const st = window.__builder.getState().build;
      return { base: st.base, parts: st.modules.length, inspiredBy: st.inspiredBy ? st.inspiredBy.id : null };
    }, id);
    /** The picker's own path. `edit` changes the build first, so the question must come up; untouched builds must load at once. */
    const pickUnit = async (p, edit) => {
      await S(() => { const s = window.__builder.getState(); if (s.step !== 'base') s.setStep('base'); });
      const input = page.locator('.gear-search input');
      await input.waitFor({ state: 'visible', timeout: 20000 });
      if (edit) await S(() => { const s = window.__builder.getState(); s.setName(`${s.build.name} (mine)`); });
      await input.fill(p.model);
      const row = page.locator(`.gear-row[data-id="${p.id}"]`);
      for (let i = 0; i < 12 && !(await row.count()); i++) {
        await page.waitForTimeout(350);
        if (await row.count()) break;
        const more = page.locator('.gear-more');
        if (i > 0 && await more.count()) await more.click();
      }
      if (!(await row.count())) throw new Error(`no row for "${p.model}" in the gear list`);
      await row.scrollIntoViewIfNeeded();
      await row.click();
      const question = page.locator('.gear-confirm');
      const asked = await question.waitFor({ state: 'visible', timeout: edit ? 3000 : 700 }).then(() => true, () => false);
      let askedText = '';
      if (asked) {
        askedText = (await question.innerText()).replace(/\s+/g, ' ');
        await question.getByRole('button', { name: 'Replace', exact: true }).click();
      }
      await page.waitForFunction((id) => window.__builder.getState().build.inspiredBy?.id === id, p.id, { timeout: 20000 });
      const st = await S(() => { const b = window.__builder.getState().build; return { base: b.base, parts: b.modules.length, inspiredBy: b.inspiredBy ? b.inspiredBy.id : null }; });
      return { ...st, asked, askedText };
    };
    const picks = await S(async () => {
      const m = await import('/src/core/library/index.ts');
      const list = await m.loadLibrary();
      const has = new Set(list.map((e) => e.id));
      const want = ['rane-performer', 'pioneer-dj-ddj-flx4', 'pioneer-dj-ddj-flx10', 'pioneer-dj-ddj-rev7', 'pioneer-dj-cdj-3000', 'pioneer-dj-djm-900nxs2', 'technics-sl-1200mk7', 'alphatheta-xdj-az'].filter((id) => has.has(id));
      const out = list.filter((e) => want.includes(e.id));
      // fill up to 12 so that every base has at least two units
      for (const base of ['controller', 'player', 'mixer', 'turntable', 'addon']) {
        for (const e of list) { if (out.filter((x) => x.base === base).length >= 2) break; if (e.base === base && !out.includes(e)) out.push(e); }
      }
      for (const e of list) { if (out.length >= 12) break; if (!out.includes(e)) out.push(e); }
      return out.slice(0, 12).map((e) => ({ id: e.id, base: e.base, model: e.model, handLaid: e.handLaid === true }));
    }).catch((e) => { lib.failed.push('library did not load: ' + e.message.slice(0, 120)); return []; });
    // warm up once (shaders, shared caches), then take the baseline on a template
    await toTemplate();
    if (picks[0]) { await loadUnit(picks[0].id).catch(() => null); await page.waitForTimeout(2500); await toTemplate(); }
    const before = await mem();
    const errorsBefore = errors.length;
    let n = 0;
    for (const p of picks) {
      // every second unit replaces an edited build: the question must be asked and answered
      const edit = n++ % 2 === 1;
      const got = await pickUnit(p, edit).catch((e) => ({ error: e.message.slice(0, 160) }));
      await page.waitForTimeout(2500);
      const pill = await verdict();
      lib.units[p.id] = { base: got.base || p.base, parts: got.parts, pill, asked: got.asked };
      if (got.error) lib.failed.push(`${p.id}: ${got.error}`);
      else if (got.inspiredBy !== p.id) lib.failed.push(`${p.id}: build does not say where it came from`);
      else if (edit && !got.asked) lib.failed.push(`${p.id}: replaced an edited build without asking`);
      else if (edit && !/Replace your current build\?/.test(got.askedText)) lib.failed.push(`${p.id}: the question reads "${got.askedText.slice(0, 80)}"`);
      else if (!edit && got.asked) lib.failed.push(`${p.id}: asked before replacing an untouched build`);
      if (!got.error && !clean(pill)) {
        const titles = await issueTitles();
        lib.units[p.id].issues = titles;
        lib.failed.push(`${p.id}: pill reads "${pill}", expected "Playable" with nothing to fix or look at. Open: ${titles.join(' / ') || 'nothing listed'}`);
      }
    }
    await page.screenshot({ path: `${out}/v-4-library-last.png` });
    lib.bases = [...new Set(Object.values(lib.units).map((u) => u.base))].sort();
    if (picks.length < 12) lib.failed.push(`only ${picks.length} units to load`);
    if (lib.bases.length < 5) lib.failed.push(`bases covered: ${lib.bases.join(', ')}`);
    lib.consoleErrors = errors.length - errorsBefore;
    if (lib.consoleErrors) lib.failed.push(`${lib.consoleErrors} console errors while loading units`);

    // Round trip: three hand-laid units. Load through the picker, let the build save, reload the page: the same
    // parts must come back in the same places.
    lib.roundTrip = {};
    const layoutNow = () => S(() => { const b = window.__builder.getState().build; return { inspiredBy: b.inspiredBy ? b.inspiredBy.id : null, parts: b.modules.map((m) => `${m.type}@${m.x},${m.y},${m.rot}${m.face && m.face !== 'top' ? ',' + m.face : ''}`) }; });
    for (const p of picks.filter((x) => x.handLaid).slice(0, 3)) {
      const got = await pickUnit(p, false).catch((e) => ({ error: e.message.slice(0, 160) }));
      if (got.error) { lib.failed.push(`round trip ${p.id}: ${got.error}`); continue; }
      await page.waitForTimeout(1500); // the save is debounced
      const saved = await layoutNow();
      await page.reload({ waitUntil: 'load' });
      await page.waitForFunction(() => !!window.__builder, null, { timeout: 30000 }).catch(() => {});
      await page.waitForTimeout(2500);
      const back = await layoutNow();
      const moved = saved.parts.filter((x, i) => back.parts[i] !== x).length;
      lib.roundTrip[p.id] = { parts: saved.parts.length, partsAfterReload: back.parts.length, moved };
      if (back.inspiredBy !== p.id) lib.failed.push(`round trip ${p.id}: after a reload the build is not this unit (${back.inspiredBy})`);
      else if (back.parts.length !== saved.parts.length) lib.failed.push(`round trip ${p.id}: ${saved.parts.length} parts saved, ${back.parts.length} after a reload`);
      else if (moved) lib.failed.push(`round trip ${p.id}: ${moved} of ${saved.parts.length} parts changed place or type after a reload`);
    }
    if (Object.keys(lib.roundTrip).length < 3) lib.failed.push(`round trip: only ${Object.keys(lib.roundTrip).length} hand-laid units checked`);

    await toTemplate(); await page.waitForTimeout(1500);
    const after = await mem();
    // The 3D stage keeps finished geometry and textures in size-capped caches (app/src/three/shared.ts), so the
    // counts do not drop to the template's own numbers. What must hold: they stop growing. Load half of the same
    // units a second time; nothing new may be left behind.
    for (const p of picks.slice(0, 6)) { await loadUnit(p.id).catch(() => null); await page.waitForTimeout(1500); }
    await toTemplate(); await page.waitForTimeout(1500);
    const again = await mem();
    lib.memory = { before: JSON.stringify(before), after: JSON.stringify(after), again: JSON.stringify(again), returnedToBaseline: null, bounded: null };
    if (before && after && again) {
      const keys = ['geometries', 'textures'].filter((k) => typeof before[k] === 'number');
      lib.memory.returnedToBaseline = keys.every((k) => after[k] <= before[k]);
      // textures are drawn a little after a build appears and evicted on the next insert, so the count wobbles by
      // a few dozen between two readings; a leak would add hundreds per round
      const cap = (k) => Math.max(after[k], before[k]) * 1.25 + 10;
      lib.memory.bounded = keys.every((k) => again[k] <= cap(k));
      for (const k of keys) if (again[k] > cap(k)) lib.failed.push(`memory: ${k} keeps growing, ${before[k]} -> ${after[k]} -> ${again[k]} when the same units are loaded again`);
    } else lib.failed.push('memory counts not available (window.__stage.memory)');
    for (const f of lib.failed) { errors.push('LIBRARY ' + f); failed.push('library: ' + f); }
    res.library = lib;
  }

  // H. round 8: the four steps, search to edit, the right-click menu, dark mode
  {
    const tools = { failed: [] };
    const count = () => S(() => window.__builder.getState().build.modules.length);
    await S(() => { const s = window.__builder.getState(); s.newBuild('controller', 'ctl-essentials'); s.setStep('base'); s.select(null); });
    await page.waitForTimeout(2500);
    // the flow reads Start, Build, Connect, Review
    tools.steps = await S(() => [...document.querySelectorAll('.tabs .tab')].map((t) => t.innerText.replace(/\s+/g, ' ').trim()).join(' · '));
    if (tools.steps !== 'Start · Build · Connect · Review') tools.failed.push(`steps read "${tools.steps}", expected "Start · Build · Connect · Review"`);
    await page.locator('.tabs .tab', { hasText: 'Build' }).click({ timeout: 10000 }).catch((e) => tools.failed.push('no Build tab to click: ' + e.message.slice(0, 80)));
    await page.waitForTimeout(1200);
    tools.buildStep = await S(() => document.querySelector('.tabs .tab[aria-current="step"]')?.innerText.trim());
    if (tools.buildStep !== 'Build') tools.failed.push(`after a click on Build the current step reads "${tools.buildStep}"`);

    // search to edit: open with the keyboard, type "pads", Enter: the pads editor is open
    await page.keyboard.press('Control+k');
    const field = page.locator('.palette [role="combobox"]');
    const opened = await field.waitFor({ state: 'visible', timeout: 5000 }).then(() => true, () => false);
    if (!opened) tools.failed.push('Ctrl+K did not open the search palette');
    else {
      await page.keyboard.type('pads');
      await page.waitForTimeout(900);
      tools.searchFirst = await S(() => document.querySelector('.palette-row[aria-selected="true"]')?.innerText.replace(/\s+/g, ' ').trim());
      tools.searchGroups = await S(() => [...document.querySelectorAll('.palette-group-label')].map((g) => g.innerText.trim()));
      await page.screenshot({ path: `${out}/v-5-search-pads.png` });
      await page.keyboard.press('Enter');
      await page.waitForTimeout(2200);
      tools.padsEditor = await S(() => {
        const s = window.__builder.getState();
        const m = s.build.modules.find((x) => x.id === s.selectedModuleId);
        const titles = [...document.querySelectorAll('.inspector-title, .part-block[data-open="true"] .part-title, .guide[data-chapter="pads"] h3')].map((e) => e.innerText.trim());
        return { selected: m ? m.type : null, titles, chapter: document.querySelector('.guide')?.getAttribute('data-chapter') || null, paletteOpen: !!document.querySelector('.palette') };
      });
      const pe = tools.padsEditor;
      if (pe.paletteOpen) tools.failed.push('the palette stayed open after Enter');
      if (pe.selected !== 'pads' && pe.chapter !== 'pads') tools.failed.push(`search "pads" + Enter: selected part is ${pe.selected}, chapter ${pe.chapter}, expected the pads editor`);
      if (!pe.titles.some((t) => /pads/i.test(t))) tools.failed.push(`search "pads" + Enter: no pads editor on screen (titles: ${pe.titles.join(' | ') || 'none'})`);
      await page.screenshot({ path: `${out}/v-5-search-opened.png` });
    }

    // the right-click menu: Delete takes one part away, Undo brings it back
    const n0 = await count();
    const padId = await S(() => window.__builder.getState().build.modules.find((m) => m.type === 'pads')?.id);
    const viaStore = await S((id) => {
      if (!window.__pointer || !id) return false;
      window.__pointer.getState().setContext({ kind: 'part', id, x: 0, y: 0, clientX: 320, clientY: 320 });
      return true;
    }, padId);
    if (!viaStore) await page.locator('.more-btn').first().click({ timeout: 5000 }).catch(() => {});
    const menuUp = await page.locator('.ctx-menu [role="menuitem"]').first().waitFor({ state: 'visible', timeout: 5000 }).then(() => true, () => false);
    tools.menu = { via: viaStore ? 'useStagePointer' : 'more button', items: await S(() => [...document.querySelectorAll('.ctx-item')].map((i) => i.querySelector('.ctx-label')?.innerText.trim())) };
    if (!menuUp) tools.failed.push(`the part menu did not open (${tools.menu.via})`);
    else {
      await page.screenshot({ path: `${out}/v-6-menu.png` });
      if (tools.menu.items[tools.menu.items.length - 1] !== 'Delete') tools.failed.push(`the menu's last row is "${tools.menu.items[tools.menu.items.length - 1]}", expected Delete`);
      await page.locator('.ctx-item[data-danger="true"]').click();
      await page.waitForTimeout(900);
      const n1 = await count();
      tools.menu.afterDelete = n1;
      if (n1 !== n0 - 1) tools.failed.push(`menu Delete: ${n0} parts before, ${n1} after, expected ${n0 - 1}`);
      const undo = page.locator('.toast-action');
      tools.menu.toast = await page.locator('.toast').innerText().then((t) => t.replace(/\s+/g, ' '), () => '');
      if (!(await undo.count())) tools.failed.push('no Undo on the toast after Delete');
      else {
        // a toast that is replaced while the pointer travels (a second message) is clicked where it is now
        await undo.click({ timeout: 5000 }).catch(async () => { tools.menu.undoRetried = await page.locator('.toast').innerText().catch(() => 'gone'); await S(() => document.querySelector('.toast-action')?.click()); });
        await page.waitForTimeout(900);
        const n2 = await count();
        tools.menu.afterUndo = n2;
        if (n2 !== n0) tools.failed.push(`Undo after Delete: ${n2} parts, expected ${n0}`);
      }
      if (await page.locator('.ctx-menu').count()) tools.failed.push('the menu stayed open after a choice');
    }

    // dark mode: the sun and moon switch sets data-theme on the root, and back
    const theme = () => S(() => document.documentElement.getAttribute('data-theme'));
    const sw = page.locator('.toolbar [data-theme-switch]').first();
    if (!(await sw.count())) tools.failed.push('no dark mode switch on the stage toolbar');
    else {
      tools.themeBefore = await theme();
      await sw.click();
      await page.waitForTimeout(1500);
      tools.themeOn = await theme();
      await page.screenshot({ path: `${out}/v-7-dark.png` });
      if (tools.themeOn !== 'dark') tools.failed.push(`after the switch the root has data-theme="${tools.themeOn}", expected dark`);
      await sw.click();
      await page.waitForTimeout(1200);
      tools.themeOff = await theme();
      if (tools.themeOff === 'dark') tools.failed.push('the switch did not turn dark mode off again');
    }
    // a real right-click on the model opens the menu for what is under the pointer
    {
      const box = await page.locator('.stage-canvas').boundingBox();
      if (box) {
        await page.mouse.click(box.x + box.width * 0.5, box.y + box.height * 0.5, { button: 'right' });
        const up = await page.locator('.ctx-menu').waitFor({ state: 'visible', timeout: 4000 }).then(() => true, () => false);
        tools.rightClick = up ? await S(() => ({ title: document.querySelector('.ctx-menu .ctx-title')?.innerText.trim(), items: [...document.querySelectorAll('.ctx-item .ctx-label')].map((e) => e.innerText.trim()) })) : null;
        if (!up) tools.failed.push('a right-click on the model did not open the menu');
        else if (!tools.rightClick.items.some((t) => /Edit/.test(t))) tools.failed.push(`right-click menu has no Edit row: ${tools.rightClick.items.join(' | ')}`);
        await page.keyboard.press('Escape'); await page.waitForTimeout(300);
        if (await page.locator('.ctx-menu').count()) tools.failed.push('Escape did not close the menu');
      }
    }

    // "/" opens search; a setting result jumps to its control ("tilt" -> the Body chapter's tilt)
    await page.locator('.panel').click({ position: { x: 5, y: 5 } }).catch(() => {});
    await page.keyboard.press('Escape');
    await page.keyboard.press('/');
    if (await page.locator('.palette').waitFor({ state: 'visible', timeout: 3000 }).then(() => true, () => false)) {
      await page.keyboard.type('tilt'); await page.waitForTimeout(700);
      tools.searchTilt = await S(() => document.querySelector('.palette-row[aria-selected="true"]')?.innerText.replace(/\s+/g, ' ').trim());
      await page.keyboard.press('Enter'); await page.waitForTimeout(1800);
      tools.tiltChapter = await S(() => document.querySelector('.guide')?.getAttribute('data-chapter'));
      if (tools.tiltChapter !== 'body') tools.failed.push(`search "tilt" + Enter opened chapter "${tools.tiltChapter}", expected body`);
    } else tools.failed.push('"/" did not open the search palette');

    // dark chrome: with dark mode on, the panel is dark (not the white card over a dark room)
    await S(() => { localStorage.setItem('gear-builder.dark.v1', '1'); });
    if (await sw.count()) {
      await sw.click(); await page.waitForTimeout(900);
      tools.darkPanel = await S(() => { const el = document.querySelector('.panel-main') || document.querySelector('aside.panel'); const c = el ? getComputedStyle(el).backgroundColor : ''; const m = c.match(/\d+(\.\d+)?/g) || []; return { color: c, light: m.length >= 3 ? (Number(m[0]) + Number(m[1]) + Number(m[2])) / 3 : null }; });
      if (tools.darkPanel.light !== null && tools.darkPanel.light > 120) tools.failed.push(`dark mode: the panel stays light (${tools.darkPanel.color})`);
      await page.keyboard.press('Control+k'); await page.waitForTimeout(500);
      await page.screenshot({ path: `${out}/v-7-dark-search.png` });
      await page.keyboard.press('Escape'); await page.waitForTimeout(200);
      await sw.click(); await page.waitForTimeout(600);
    }

    // the toast never covers the Design / Play switch (user test, 800 x 600)
    await page.setViewportSize({ width: 800, height: 600 });
    await page.waitForTimeout(1200);
    await S(() => { const s = window.__builder.getState(); s.select(null); });
    await page.keyboard.press('Control+k'); await page.waitForTimeout(400);
    await page.keyboard.type('auto arrange'); await page.waitForTimeout(600);
    await page.keyboard.press('Enter');
    const toastUp = await page.locator('.toast').waitFor({ state: 'visible', timeout: 4000 }).then(() => true, () => false);
    await page.waitForTimeout(400);
    if (toastUp) {
      const t = await page.locator('.toast').boundingBox();
      const p = await page.locator('.tool-play').filter({ visible: true }).first().boundingBox().catch(() => null);
      tools.toast800 = { toast: t, play: p };
      if (t && p && t.y < p.y + p.height && t.y + t.height > p.y && t.x < p.x + p.width && t.x + t.width > p.x) tools.failed.push('at 800 x 600 the toast covers the Design / Play switch');
      await page.screenshot({ path: `${out}/v-8-toast-800.png` });
    } else tools.failed.push('"auto arrange" from search raised no toast');
    await page.setViewportSize({ width: 1600, height: 1000 });
    await page.waitForTimeout(800);

    // R7-6: every row of the gear list has a badge, and one line says what the badges mean
    await S(() => window.__builder.getState().setStep('base'));
    await page.locator('.gear-row').first().waitFor({ state: 'visible', timeout: 15000 }).catch(() => {});
    tools.gearBadges = await S(() => { const rows = [...document.querySelectorAll('.gear-row')]; return { rows: rows.length, without: rows.filter((r) => !r.querySelector('.gear-badge')).length, key: document.querySelector('.gear-key')?.innerText.replace(/\s+/g, ' ').trim() || null, basedOn: /Based on/.test(document.body.innerText) }; });
    if (!tools.gearBadges.rows) tools.failed.push('the gear list shows no rows');
    else if (tools.gearBadges.without) tools.failed.push(`${tools.gearBadges.without} of ${tools.gearBadges.rows} gear rows have no badge`);
    if (!tools.gearBadges.key) tools.failed.push('no line explains the gear badges');

    for (const f of tools.failed) failed.push('tools: ' + f);
    res.tools = tools;
  }

  // I. round 9: Review says the pill's words, a "more" button on a part row opens the menu, one guided tap is one
  // undo step, Connect speaks the language of each kind of gear, a size tile never changes the build on hover
  {
    const r9 = { failed: [] };
    const norm = (t) => (t || '').replace(/·/g, ' ').replace(/\s+/g, ' ').trim();
    await S(() => { const s = window.__builder.getState(); s.newBuild('controller', 'ctl-essentials'); s.setStep('review'); s.select(null); });
    await page.waitForTimeout(2500);
    r9.words = await S(() => ({ pill: document.querySelector('.check-pill')?.innerText, review: document.querySelector('.review-check-words')?.innerText }));
    if (!r9.words.review) r9.failed.push('Review shows no build check words');
    else if (norm(r9.words.pill) !== norm(r9.words.review)) r9.failed.push(`pill "${norm(r9.words.pill)}" and Review "${norm(r9.words.review)}" disagree`);
    if (/issue/i.test(`${r9.words.pill} ${r9.words.review}`)) r9.failed.push('the build check says "issue"');
    // the jog chapter asks the real jog choices; hovering a size tile changes nothing
    await S(() => window.__builder.getState().setStep('layout'));
    await page.waitForTimeout(800);
    await page.locator('.chapter-tab#chapter-tab-jogs').click({ timeout: 8000 }).catch((e) => r9.failed.push('no jog chapter tab: ' + e.message.slice(0, 60)));
    await page.waitForTimeout(1500);
    const sizes = () => S(() => JSON.stringify(window.__builder.getState().build.modules.filter((m) => m.type === 'jog').map((m) => m.params.size)));
    const before = await sizes();
    const tile = page.locator('.choice-tiles[data-param="size"] .choice-tile[aria-pressed="false"]').first();
    if (await tile.count()) {
      await tile.hover(); await page.waitForTimeout(1200);
      if (await sizes() !== before) r9.failed.push('hovering a size tile changed the jog size before the tap');
      r9.sizePreview = await S(() => document.querySelector('.choice-tiles[data-param="size"] + .choice-preview')?.innerText || '');
      if (!r9.sizePreview) r9.failed.push('hovering a size tile says nothing about its cost');
      await page.mouse.move(4, 4);
    } else r9.failed.push('the jog chapter shows no size tiles');
    // one guided tap (Add on every deck) is one undo step, and Undo restores the build exactly
    await S(() => { const s = window.__builder.getState(); for (const m of s.build.modules.filter((x) => x.type === 'pads')) s.removeModule(m.id); });
    await page.waitForTimeout(500);
    await page.locator('.chapter-tab', { hasText: /pads/i }).first().click({ timeout: 8000 }).catch(() => {});
    await page.waitForTimeout(1200);
    if (await page.locator('.add-offer').count()) {
      const snap = await S(() => JSON.stringify(window.__builder.getState().build));
      const p0 = await S(() => window.__builder.getState().past.length);
      await page.locator('.add-offer').first().click(); await page.waitForTimeout(900);
      r9.offerSteps = (await S(() => window.__builder.getState().past.length)) - p0;
      if (r9.offerSteps !== 1) r9.failed.push(`one "add on every deck" tap made ${r9.offerSteps} undo steps`);
      // a real pointer press on Undo, once (locator.click() can hang on the busy swiftshader page and a retry would
      // press the next toast's button too)
      const ub = await page.locator('.toast-action').boundingBox().catch(() => null);
      if (ub) await page.mouse.click(ub.x + ub.width / 2, ub.y + ub.height / 2);
      else r9.failed.push('the "add on every deck" toast has no Undo button');
      await page.waitForTimeout(800);
      if (snap !== await S(() => JSON.stringify(window.__builder.getState().build))) r9.failed.push('Undo after "add on every deck" did not restore the build exactly');
    } else r9.failed.push('the pads chapter offers no add button after the pads are removed');
    // the "more" button on a part row in All parts opens the part menu
    await page.locator('.rail-tab[data-chapter="all"]').click({ timeout: 8000 }).catch(() => {});
    await page.waitForTimeout(1200);
    await page.locator('.module-row > .more-btn').first().click({ timeout: 5000 }).catch((e) => r9.failed.push('no more button on a part row: ' + e.message.slice(0, 60)));
    const up = await page.locator('.ctx-menu [role="menuitem"]').first().waitFor({ state: 'visible', timeout: 4000 }).then(() => true, () => false);
    r9.rowMenu = up ? await S(() => [...document.querySelectorAll('.ctx-item .ctx-label')].map((e) => e.innerText.trim())) : null;
    if (!up) r9.failed.push('the more button on a part row did not open the menu');
    await page.screenshot({ path: `${out}/v-9-row-menu.png` });
    await page.keyboard.press('Escape'); await page.waitForTimeout(300);
    // Connect on a turntable: no controllers, no decks
    await S(() => { const s = window.__builder.getState(); s.newBuild('turntable', 'tt-direct'); s.setStep('system'); });
    await page.waitForTimeout(2000);
    r9.turntable = await S(() => document.querySelector('.panel-body')?.innerText || '');
    if (/\bController\b|\bdecks?\b/i.test(r9.turntable)) r9.failed.push('the turntable Connect step talks about controllers or decks');
    r9.turntable = r9.turntable.slice(0, 120);
    for (const f of r9.failed) failed.push('round 9: ' + f);
    res.round9 = r9;
  }

  // F. mobile
  await page.setViewportSize({ width: 390, height: 844 });
  await S(() => { const s = window.__builder.getState(); s.newBuild('player', 'ply-club'); s.setStep('layout'); });
  await page.waitForTimeout(3500);
  await page.screenshot({ path: `${out}/v-3-mobile.png` });
  res.errors = errors.slice(0, 20);
  for (const e of errors) if (!/^LIBRARY /.test(e)) failed.push('console: ' + e);
  res.failed = failed;
  console.log(JSON.stringify(res, null, 1));
  console.log(failed.length ? `VERIFY: FAIL (${failed.length})\n- ${failed.join('\n- ')}` : 'VERIFY: PASS');
  await browser.close();
  if (failed.length) process.exitCode = 1;
})();
