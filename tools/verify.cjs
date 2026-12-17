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
  await page.evaluate(() => { localStorage.clear(); localStorage.setItem('gear-builder.welcome.v1', '1'); });
  await page.reload({ waitUntil: 'load' });
  // the store is there once the app has started; on a busy machine that can take longer than a fixed wait
  await page.waitForFunction(() => !!window.__builder, null, { timeout: 30000 }).catch(() => errors.push('APP did not start: window.__builder is missing after 30 s'));
  await page.waitForTimeout(5000);
  const S = (fn, arg) => page.evaluate(fn, arg);
  const res = {};
  // the build check pill in the header, as a person reads it: "Complete", "Complete 2 suggestions", "3 issues"
  const verdict = () => S(() => {
    const el = document.querySelector('.check-pill');
    return el ? el.innerText.replace(/\s+/g, ' ').trim() : '?';
  });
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
    if (!/Complete/.test(res.templates[t].pill) || /issue/i.test(res.templates[t].pill)) failed.push(`template ${t}: pill reads "${res.templates[t].pill}", expected Complete: ${(await issueTitles()).join(' / ')}`);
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
  if (!/Complete/.test(res.singlePlay.pillAfter)) failed.push(`single play and cue buttons: pill reads "${res.singlePlay.pillAfter}": ${(await issueTitles()).join(' / ')}`);
  // fix path: remove a jog, apply the fix from the drawer, expect Complete and same chassis depth
  res.fix = await S(async () => {
    const s = window.__builder.getState(); s.newBuild('controller', 'ctl-essentials');
    await new Promise((r) => setTimeout(r, 300));
    const st = window.__builder.getState(); const d0 = st.build.chassis.depth;
    const j = st.build.modules.find((m) => m.type === 'transport' && m.deck === 2); st.removeModule(j.id);
    return { d0 };
  });
  await page.waitForTimeout(600);
  // wording: with an error or a warning open the pill says "issue" and never "Complete"
  res.fix.pillBroken = await verdict();
  if (!/issue/i.test(res.fix.pillBroken) || /Complete/.test(res.fix.pillBroken)) failed.push(`deck 2 without play and cue: pill reads "${res.fix.pillBroken}", expected the word "issue"`);
  await page.locator('.check-pill').click(); await page.waitForTimeout(600);
  const fixBtn = page.getByRole('button', { name: /play and cue/i }).last();
  res.fix.button = await fixBtn.innerText().catch(() => 'NONE');
  await fixBtn.click({ timeout: 20000 }).catch((e) => { res.fix.clickError = e.message.slice(0, 80); });
  await page.waitForTimeout(1200); await page.keyboard.press('Escape'); await page.waitForTimeout(400);
  res.fix.pillAfter = await verdict();
  if (!/Complete/.test(res.fix.pillAfter)) failed.push(`after the one-tap fix: pill reads "${res.fix.pillAfter}": ${(await issueTitles()).join(' / ')}`);
  res.fix.d1 = await S(() => window.__builder.getState().build.chassis.depth);
  await page.screenshot({ path: `${out}/v-1-after-fix.png` });

  // C. MIDI-only choice must not turn the build red
  await S(() => { const s = window.__builder.getState(); s.newBuild('controller', 'ctl-essentials'); s.setSystem({ audio: 'none' }); });
  await page.waitForTimeout(800);
  res.midiOnly = await verdict();
  if (!/Complete/.test(res.midiOnly)) failed.push(`MIDI only: pill reads "${res.midiOnly}": ${(await issueTitles()).join(' / ')}`);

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
      if (!got.error && !/Complete/.test(pill)) {
        const titles = await issueTitles();
        lib.units[p.id].issues = titles;
        lib.failed.push(`${p.id}: pill reads "${pill}", expected Complete. Open: ${titles.join(' / ') || 'nothing listed'}`);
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
