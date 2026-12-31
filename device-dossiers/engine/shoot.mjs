// Headless screenshots of a built viewer page (software WebGL).
// usage: node shoot.mjs <page.html> '<json list of {q, w, h, out, dpr}>'
//   q is the URL query, for example "view=top" or "view=persp&fov=30&pos=0,600,700&look=0,20,0".
import { createRequire } from 'module'; import path from 'path';
const req = createRequire('/usr/lib/node_modules/'); let chromium; try { ({ chromium } = req('playwright')); } catch (e) { ({ chromium } = createRequire(import.meta.url)('playwright')); }
const [page0, list] = process.argv.slice(2); const shots = JSON.parse(list);
// Render slots: at most SHOOT_SLOTS (default 2) Chromium renders at once on this machine, so parallel workers queue
// instead of starving each other. A slot whose owner process is gone is taken over.
import fs from 'fs';
const SLOTS = +(process.env.SHOOT_SLOTS || 2); let slot = null;
const alive = (pid) => { try { process.kill(pid, 0); return true; } catch (e) { return e.code === 'EPERM'; } };
for (let t0 = Date.now(); slot === null; ) {
  for (let i = 0; i < SLOTS && slot === null; i++) {
    const dir = `/tmp/shoot-slot-${i}`;
    try { fs.mkdirSync(dir); fs.writeFileSync(dir + '/pid', String(process.pid)); slot = dir; }
    catch (e) { let pid = 0; try { pid = +fs.readFileSync(dir + '/pid', 'utf8'); } catch (_) {}
      if (pid && !alive(pid)) { try { fs.rmSync(dir, { recursive: true, force: true }); } catch (_) {} } }
  }
  if (slot === null) { if (Date.now() - t0 > 3600e3) { console.log('no render slot after 1 h'); process.exit(3); } await new Promise((r) => setTimeout(r, 1500)); }
}
const release = () => { try { fs.rmSync(slot, { recursive: true, force: true }); } catch (_) {} };
process.on('exit', release); process.on('SIGINT', () => process.exit(130)); process.on('SIGTERM', () => process.exit(143));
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
