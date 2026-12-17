// Final verification pass against the dev server on :5190. Usage: node tools/verify.cjs <outDir>
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2] || '/tmp/shots';
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text().slice(0, 300)); });
  page.on('pageerror', (e) => errors.push('PAGEERROR ' + e.message.slice(0, 300)));
  await page.goto('http://localhost:5190/', { waitUntil: 'load' });
  await page.evaluate(() => { localStorage.clear(); localStorage.setItem('gear-builder.welcome.v1', '1'); });
  await page.reload({ waitUntil: 'load' });
  // the store is there once the app has started; on a busy machine that can take longer than a fixed wait
  await page.waitForFunction(() => !!window.__builder, null, { timeout: 30000 }).catch(() => errors.push('APP did not start: window.__builder is missing after 30 s'));
  await page.waitForTimeout(5000);
  const S = (fn, arg) => page.evaluate(fn, arg);
  const res = {};
  const verdict = () => S(() => {
    const el = [...document.querySelectorAll('button')].find((b) => /Complete|issue|note/i.test(b.innerText) && b.innerText.length < 40);
    return el ? el.innerText.replace(/\s+/g, ' ') : '?';
  });
  await page.screenshot({ path: `${out}/v-0-first.png` });

  // A. every template: pill must read Complete
  res.templates = {};
  for (const t of ['ctl-essentials', 'ctl-performance', 'ctl-battle', 'ctl-pocket', 'ply-club', 'ply-compact', 'mix-club', 'mix-battle', 'mix-rotary']) {
    await S((t) => { const s = window.__builder.getState(); s.newBuild(t.startsWith('ctl') ? 'controller' : t.startsWith('ply') ? 'player' : 'mixer', t); }, t);
    await page.waitForTimeout(3500);
    res.templates[t] = { pill: await verdict(), price: await S(() => document.body.innerText.match(/\$[\d,]+/)?.[0]) };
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
  // fix path: remove a jog, apply the fix from the drawer, expect Complete and same chassis depth
  res.fix = await S(async () => {
    const s = window.__builder.getState(); s.newBuild('controller', 'ctl-essentials');
    await new Promise((r) => setTimeout(r, 300));
    const st = window.__builder.getState(); const d0 = st.build.chassis.depth;
    const j = st.build.modules.find((m) => m.type === 'transport' && m.deck === 2); st.removeModule(j.id);
    return { d0 };
  });
  await page.waitForTimeout(600);
  await page.getByText(/issue/i).first().click(); await page.waitForTimeout(600);
  const fixBtn = page.getByRole('button', { name: /play and cue/i }).last();
  res.fix.button = await fixBtn.innerText().catch(() => 'NONE');
  await fixBtn.click({ timeout: 20000 }).catch((e) => { res.fix.clickError = e.message.slice(0, 80); });
  await page.waitForTimeout(1200); await page.keyboard.press('Escape'); await page.waitForTimeout(400);
  res.fix.pillAfter = await verdict();
  res.fix.d1 = await S(() => window.__builder.getState().build.chassis.depth);
  await page.screenshot({ path: `${out}/v-1-after-fix.png` });

  // C. MIDI-only choice must not turn the build red
  await S(() => { const s = window.__builder.getState(); s.newBuild('controller', 'ctl-essentials'); s.setSystem({ audio: 'none' }); });
  await page.waitForTimeout(800);
  res.midiOnly = await verdict();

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

  // G. library: 12 real units across all five bases, through the picker's path (buildFromLibrary + startFrom)
  {
    const lib = { units: {}, failed: [] };
    const mem = () => S(() => (window.__stage && window.__stage.memory ? window.__stage.memory() : null));
    const toTemplate = async () => { await S(() => window.__builder.getState().newBuild('controller', 'ctl-essentials')); await page.waitForTimeout(3000); };
    const loadUnit = (id) => S(async (id) => {
      const m = await import('/src/core/library/index.ts');
      const b = await m.buildFromLibrary(id);
      window.__builder.getState().startFrom(b);
      const st = window.__builder.getState().build;
      return { base: st.base, parts: st.modules.length, inspiredBy: st.inspiredBy ? st.inspiredBy.id : null };
    }, id);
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
      return out.slice(0, 12).map((e) => ({ id: e.id, base: e.base }));
    }).catch((e) => { lib.failed.push('library did not load: ' + e.message.slice(0, 120)); return []; });
    // warm up once (shaders, shared caches), then take the baseline on a template
    await toTemplate();
    if (picks[0]) { await loadUnit(picks[0].id).catch(() => null); await page.waitForTimeout(2500); await toTemplate(); }
    const before = await mem();
    const errorsBefore = errors.length;
    for (const p of picks) {
      const got = await loadUnit(p.id).catch((e) => ({ error: e.message.slice(0, 120) }));
      await page.waitForTimeout(2500);
      const pill = await verdict();
      lib.units[p.id] = { base: got.base || p.base, parts: got.parts, pill };
      if (got.error) lib.failed.push(`${p.id}: ${got.error}`);
      else if (got.inspiredBy !== p.id) lib.failed.push(`${p.id}: build does not say where it came from`);
      else if (!/Complete/.test(pill)) lib.failed.push(`${p.id}: pill reads "${pill}", expected Complete`);
    }
    await page.screenshot({ path: `${out}/v-4-library-last.png` });
    lib.bases = [...new Set(Object.values(lib.units).map((u) => u.base))].sort();
    if (picks.length < 12) lib.failed.push(`only ${picks.length} units to load`);
    if (lib.bases.length < 5) lib.failed.push(`bases covered: ${lib.bases.join(', ')}`);
    lib.consoleErrors = errors.length - errorsBefore;
    if (lib.consoleErrors) lib.failed.push(`${lib.consoleErrors} console errors while loading units`);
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
    for (const f of lib.failed) errors.push('LIBRARY ' + f);
    res.library = lib;
  }

  // F. mobile
  await page.setViewportSize({ width: 390, height: 844 });
  await S(() => { const s = window.__builder.getState(); s.newBuild('player', 'ply-club'); s.setStep('layout'); });
  await page.waitForTimeout(3500);
  await page.screenshot({ path: `${out}/v-3-mobile.png` });
  res.errors = errors.slice(0, 10);
  console.log(JSON.stringify(res, null, 1));
  await browser.close();
})();
