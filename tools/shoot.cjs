// Usage: node tools/shoot.cjs <outDir> [templateIds...]   (dev server on :5190)
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2] || '/tmp/shots';
  const ids = process.argv.slice(3);
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('pageerror', (e) => errors.push('PAGEERROR ' + e.message));
  await page.goto('http://localhost:5190/', { waitUntil: 'load' });
  await page.evaluate(() => localStorage.clear());
  await page.reload({ waitUntil: 'load' });
  await page.waitForTimeout(6000);
  const templates = await page.evaluate(() => window.__templates || []);
  const list = ids.length ? ids : ['default'];
  for (const id of list) {
    if (id !== 'default') {
      const [tid, view, stage] = id.split(':');
      await page.evaluate(([tid, view, stage]) => {
        const s = window.__builder.getState();
        const base = tid.startsWith('ctl') ? 'controller' : tid.startsWith('ply') ? 'player' : 'mixer';
        s.newBuild(base, tid); s.setView(view || 'orbit'); s.setStage(stage || 'studio');
      }, [tid, view, stage]);
      await page.waitForTimeout(4500);
    }
    await page.screenshot({ path: `${out}/${id.replace(/:/g, '-')}.png` });
    console.log('shot', id);
  }
  console.log('errors:', JSON.stringify(errors.slice(0, 8), null, 1));
  await browser.close();
})();
