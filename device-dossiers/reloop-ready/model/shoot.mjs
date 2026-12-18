import { createRequire } from 'module'; import path from 'path'; const require = createRequire('/usr/lib/node_modules/'); let chromium; try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = createRequire(import.meta.url)('playwright')); }
const shots = JSON.parse(process.argv[2]);
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
for (const s of shots) {
  const page = await browser.newPage({ viewport: { width: s.w, height: s.h }, deviceScaleFactor: s.dpr || 1 });
  page.on('console', (m) => { if (m.type() === 'error') console.log('console error:', m.text()); }); page.on('pageerror', (e) => console.log('pageerror', e.message));
  await page.goto('file://' + path.resolve('dist/index.html') + '?shot=1&' + s.q);
  await page.waitForFunction('window.__ready || window.__error', null, { timeout: 180000 });
  const err = await page.evaluate('window.__error'); if (err) console.log('ERR', err);
  await page.evaluate("document.getElementById('note').style.display='none'");
  await page.waitForTimeout(500); await page.screenshot({ path: s.out }); console.log('shot', s.out); await page.close();
}
await browser.close();
