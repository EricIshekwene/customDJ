// Renders reference GLBs to PNG through the local viewer page.
// Usage: node render.cjs <config.json> <outDir> <modes: top,grid,persp,detail,info> [id ...]
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
(async () => {
  const [cfgPath, outDir, modesArg, ...ids] = process.argv.slice(2);
  const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
  const modes = new Set(modesArg.split(','));
  const list = cfg.models.filter((m) => !ids.length || ids.includes(m.id));
  fs.mkdirSync(outDir, { recursive: true });
  const infoDir = cfg.infoDir; if (infoDir) fs.mkdirSync(infoDir, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const save = (name, r) => { fs.writeFileSync(path.join(outDir, name), Buffer.from(r.url.split(',')[1], 'base64')); console.log('  wrote', name, r.w + 'x' + r.h); };
  const regions = {};
  for (const m of list) {
    const t0 = Date.now();
    const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
    page.on('pageerror', (e) => console.log('  pageerror', String(e).slice(0, 300)));
    page.on('console', (msg) => { if (msg.type() === 'error') console.log('  console', msg.text().slice(0, 300)); });
    try {
      await page.goto('http://127.0.0.1:5199/page/viewer.html');
      await page.waitForFunction('window.READY === true', null, { timeout: 60000 });
      const info = await page.evaluate(([u, o]) => window.loadModel(u, o), ['/models/' + m.file, m.load || {}]);
      console.log(m.id, 'autoYaw', (info.autoYaw || 0).toFixed(1), 'tris', info.tris, 'raw', info.rawSize.map((v) => +v.toFixed(3)).join(' x '), 'norm', info.size.map((v) => +v.toFixed(1)).join(' x '));
      if (modes.has('info') && infoDir) fs.writeFileSync(path.join(infoDir, m.id + '.json'), JSON.stringify(info, null, 1));
      for (const v of m.views || []) {
        const name = v.name || m.id;
        if (v.type === 'top' && (modes.has('top') || modes.has('grid'))) {
          let reg = v.region || [0, 0, 1, 1];
          if (v.tighten) { reg = await page.evaluate(([rg, t]) => window.tighten(rg, t), [reg, v.tighten === true ? 0.5 : v.tighten]); console.log('  tightened', name, JSON.stringify(reg.map((x) => +x.toFixed(4)))); }
          regions[name] = { region: reg, normSize: info.size, rawSize: info.rawSize };
          const r = await page.evaluate((reg) => window.shotTop(reg), reg);
          if (modes.has('top')) save(name + '-top.png', r);
          if (modes.has('grid') && v.grid !== false) {
            const g = await page.evaluate(([u, l]) => window.gridImage(u, l), [r.url, name]);
            save(name + '-top-grid.png', g);
          }
        } else if (v.type === 'persp' && modes.has('persp')) {
          save(name + '-persp.png', await page.evaluate((o) => window.shotPersp(o), v));
        } else if (v.type === 'detail' && modes.has('detail')) {
          save(name + '-detail-' + v.n + '.png', await page.evaluate((o) => window.shotPersp(o), v));
        }
      }
    } catch (e) { console.log(m.id, 'FAILED', String(e).slice(0, 400)); }
    await page.close();
    console.log('  ', m.id, 'done in', ((Date.now() - t0) / 1000).toFixed(1) + 's');
  }
  await browser.close();
  if (cfg.regionsFile && Object.keys(regions).length) { let old = {}; try { old = JSON.parse(fs.readFileSync(cfg.regionsFile, 'utf8')); } catch (e) {} fs.writeFileSync(cfg.regionsFile, JSON.stringify(Object.assign(old, regions), null, 1)); }
})();
