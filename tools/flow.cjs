// End-to-end interaction check against the dev server on :5190. Usage: node tools/flow.cjs <outDir>
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2] || '/tmp/shots';
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('pageerror', (e) => errors.push('PAGEERROR ' + e.message));
  await page.goto('http://localhost:5190/', { waitUntil: 'load' });
  await page.evaluate(() => localStorage.clear());
  await page.reload({ waitUntil: 'load' });
  await page.waitForTimeout(5000);
  const S = (fn, arg) => page.evaluate(fn, arg);
  const log = (...a) => console.log(...a);
  const pill = async () => (await page.locator('header, .panel-header, [class*=header]').first().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 160);

  // 1. remove play/cue from deck 2 -> error -> fix
  const price0 = await S(() => document.body.innerText.match(/\$[\d,]+/)?.[0]);
  await S(() => { const s = window.__builder.getState(); const t = s.build.modules.find((m) => m.type === 'transport' && m.deck === 2); s.removeModule(t.id); s.setStep('layout'); });
  await page.waitForTimeout(900);
  log('after remove:', await pill());
  await page.getByText(/issue/i).first().click();
  await page.waitForTimeout(700);
  await page.screenshot({ path: `${out}/flow-1-issues.png` });
  const fix = page.getByRole('button', { name: 'Add play and cue to deck 2' }).last();
  log('fix button:', await fix.innerText().catch(() => 'NONE'));
  await fix.click({ timeout: 5000 }).catch((e) => log('fix click failed', e.message.slice(0, 80)));
  await page.waitForTimeout(1200);
  log('after fix:', await pill());
  await page.keyboard.press('Escape');
  await S(() => window.__builder.getState().autoArrange());
  await page.waitForTimeout(1500);

  // 2. drag a module in the 3D view (top view), via real mouse events
  await S(() => window.__builder.getState().setView('top'));
  await page.waitForTimeout(2500);
  const target = await S(async () => {
    const stageHandles = window.__stage;
    const s = window.__builder.getState();
    const m = s.build.modules.find((x) => x.type === 'browse');
    const cam = stageHandles.controls.camera; const c = s.build.chassis;
    const canvas = document.querySelector('canvas'); const r = canvas.getBoundingClientRect();
    const v = cam.position.clone().set(m.x + 43 - c.width / 2, c.height, m.y + 20 - c.depth / 2).project(cam);
    return { id: m.id, x0: m.x, y0: m.y, sx: r.left + (v.x + 1) / 2 * r.width, sy: r.top + (1 - v.y) / 2 * r.height };
  });
  await page.mouse.move(target.sx, target.sy); await page.waitForTimeout(200);
  await page.mouse.down(); await page.waitForTimeout(100);
  for (let i = 1; i <= 12; i++) { await page.mouse.move(target.sx - i * 6, target.sy - i * 1); await page.waitForTimeout(40); }
  await page.screenshot({ path: `${out}/flow-2-dragging.png` });
  await page.mouse.up(); await page.waitForTimeout(600);
  const moved = await S((id) => { const m = window.__builder.getState().build.modules.find((x) => x.id === id); return { x: m.x, y: m.y, sel: window.__builder.getState().selectedModuleId === id }; }, target.id);
  log('drag: from', target.x0, target.y0, 'to', moved.x, moved.y, 'selected', moved.sel);
  await S(() => window.__builder.getState().undo());
  await page.waitForTimeout(400);
  const undone = await S((id) => { const m = window.__builder.getState().build.modules.find((x) => x.id === id); return m.x; }, target.id);
  log('undo restores x:', undone === target.x0);

  // 3. deep options: jog grip + platter engraving, in Advanced mode
  await S(() => { const s = window.__builder.getState(); s.setView('orbit'); s.setMode('advanced'); const j = s.build.modules.find((m) => m.type === 'jog' && m.deck === 1); s.setModuleParam(j.id, 'side', 'finger-grooves'); s.setModuleParam(j.id, 'engraving', 'DJ LOVD'); s.setModuleParam(j.id, 'center', 'lcd'); s.focusModule(j.id); });
  await page.waitForTimeout(3000);
  await page.screenshot({ path: `${out}/flow-3-jog.png` });

  // 4. look: skin + colours + engraving
  await S(() => { const s = window.__builder.getState(); s.select(null); s.setStep('look'); s.setSkin({ pattern: 'camo', colorA: '#22262b', colorB: '#3b4a3f' }); s.setChassis({ sideCheeks: 'wood' }); s.setLook({ accent: '#19d3ff' }); s.addEngraving({ text: 'AWOO BOYS', size: 9, y: 16, style: 'inlay', color: '#19d3ff' }); s.setStep('engrave'); s.frame(); });
  await page.waitForTimeout(3000);
  await page.screenshot({ path: `${out}/flow-4-look.png` });
  const price1 = await S(() => document.body.innerText.match(/\$[\d,]+/)?.[0]);
  log('price before/after custom look:', price0, price1);

  // 5. review + price popover
  await S(() => window.__builder.getState().setStep('review'));
  await page.waitForTimeout(800);
  await page.screenshot({ path: `${out}/flow-5-review.png` });
  await page.getByText('Estimate').first().click(); await page.waitForTimeout(700);
  await page.screenshot({ path: `${out}/flow-6-price.png` });
  await page.keyboard.press('Escape');

  // 6. mobile
  await page.setViewportSize({ width: 390, height: 844 });
  await S(() => { const s = window.__builder.getState(); s.setStep('layout'); s.frame(); });
  await page.waitForTimeout(3000);
  await page.screenshot({ path: `${out}/flow-7-mobile.png` });
  log('errors:', JSON.stringify(errors.slice(0, 8), null, 1));
  await browser.close();
})();
