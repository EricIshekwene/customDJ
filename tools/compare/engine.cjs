// Shared helper: a headless page on the dev server (http://localhost:5190) with the engine modules importable.
const { chromium } = require('playwright');
const URL = process.env.GB_URL || 'http://localhost:5190/';
async function open(opts = {}) {
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: opts.viewport || { width: 1600, height: 1000 }, deviceScaleFactor: opts.dpr || 1 });
  const errors = [];
  page.on('pageerror', (e) => errors.push('PAGEERROR ' + e.message));
  await page.routeWebSocket(/.*/, () => {});          // other engineers' hot reloads must not reset the page
  await page.addInitScript(() => { try { localStorage.setItem('gear-builder.welcome.v1', '1'); } catch (e) { /* no storage */ } });
  await page.goto(URL, { waitUntil: 'load' });
  return { browser, page, errors };
}
/** resolve a list of flagship parts, each alone at (0, 0): footprint and every primitive with its centre and size */
async function probe(page, parts) {
  return page.evaluate(async (parts) => {
    const fl = await import('/src/core/library/flagship.ts');
    const { resolveBuild } = await import('/src/core/resolve.ts');
    const prim = await import('/src/core/primitives.ts');
    const out = [];
    for (const p of parts) {
      const problems = fl.validateFlagship({ id: 'probe', body: { width: 1200, depth: 600, height: 60 }, parts: [{ ...p, x: 0, y: 0 }] }, 'probe');
      const b = fl.flagshipToBuild({ id: 'probe', body: { width: 1200, depth: 600, height: 60 }, parts: [{ ...p, x: 0, y: 0 }] });
      const r = resolveBuild(b);
      const m = r.modules[0];
      if (!m) { out.push({ problems, bounds: null, prims: [] }); continue; }
      out.push({
        problems, bounds: m.bounds,
        prims: m.primitives.map((rp) => {
          let ext = null; try { ext = prim.primExtent ? prim.primExtent(rp.prim) : null; } catch (e) { ext = null; }
          const q = rp.prim;
          return { id: q.id, kind: q.kind, x: +rp.fx.toFixed(2), y: +rp.fy.toFixed(2), w: q.w ?? q.size ?? q.diameter ?? q.cap ?? null, h: q.h ?? q.travel ?? null, text: q.text ?? q.legend ?? null, ext };
        }),
      });
    }
    return out;
  }, parts);
}
module.exports = { open, probe, URL };
