// Contact sheet of PNGs for quick checking. Usage: node sheet.cjs <out.png> <cols> <cellW> <cellH> <png...>
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
(async () => {
  const [out, cols, cw, ch, ...files] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: cols * cw, height: Math.ceil(files.length / cols) * ch } });
  const html = '<body style="margin:0;background:#fff;display:grid;grid-template-columns:repeat(' + cols + ',' + cw + 'px)">' + files.map((f) => '<div style="position:relative;width:' + cw + 'px;height:' + ch + 'px;overflow:hidden;border:1px solid #888;box-sizing:border-box"><img src="data:image/png;base64,' + fs.readFileSync(f).toString('base64') + '" style="max-width:100%;max-height:100%;display:block;margin:auto"><span style="position:absolute;left:2px;top:2px;background:#ff0;font:12px sans-serif;padding:1px 3px">' + path.basename(f) + '</span></div>').join('') + '</body>';
  await p.setContent(html); await p.waitForTimeout(300); await p.screenshot({ path: out }); await b.close();
})();
