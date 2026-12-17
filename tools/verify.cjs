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
  await fixBtn.click({ timeout: 5000 }).catch((e) => { res.fix.clickError = e.message.slice(0, 80); });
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
  const playToggle = page.getByRole('button', { name: /^Play$/ }).first();
  await playToggle.click({ timeout: 5000 }).catch((e) => { res.playToggleError = e.message.slice(0, 80); });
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

  // F. mobile
  await page.setViewportSize({ width: 390, height: 844 });
  await S(() => { const s = window.__builder.getState(); s.newBuild('player', 'ply-club'); s.setStep('layout'); });
  await page.waitForTimeout(3500);
  await page.screenshot({ path: `${out}/v-3-mobile.png` });
  res.errors = errors.slice(0, 10);
  console.log(JSON.stringify(res, null, 1));
  await browser.close();
})();
