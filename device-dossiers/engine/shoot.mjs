// Headless screenshots of a built viewer page (software WebGL).
// usage: node shoot.mjs <page.html> '<json list of {q, w, h, out, dpr}>'
//   q is the URL query, for example "view=top" or "view=persp&fov=30&pos=0,600,700&look=0,20,0".
import { createRequire } from 'module'; import path from 'path';
const req = createRequire('/usr/lib/node_modules/'); let chromium; try { ({ chromium } = req('playwright')); } catch (e) { ({ chromium } = createRequire(import.meta.url)('playwright')); }
const [page0, list] = process.argv.slice(2); const shots = JSON.parse(list);
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
for (const s of shots) {
  const page = await browser.newPage({ viewport: { width: s.w || 1600, height: s.h || 1000 }, deviceScaleFactor: s.dpr || 1 });
  page.on('console', (m) => { if (m.type() === 'error') console.log('console error:', m.text()); }); page.on('pageerror', (e) => console.log('pageerror', e.message));
  await page.goto('file://' + path.resolve(page0) + '?shot=1&' + (s.q || ''));
  await page.waitForFunction('window.__ready || window.__error', null, { timeout: 240000 });
  const err = await page.evaluate('window.__error'); if (err) console.log('ERR', err);
  await page.evaluate("{const n=document.getElementById('note'); if(n) n.style.display='none'}");
  await page.waitForTimeout(300); await page.screenshot({ path: s.out, type: s.out.endsWith('.png') ? 'png' : 'jpeg', ...(s.out.endsWith('.png') ? {} : { quality: s.quality || 90 }) }); console.log('shot', s.out); await page.close();
}
await browser.close();
