// Gridded copies of a reference photo, to measure a real unit from.
// Usage: node tools/compare/grid.cjs <image.png> <outDir> --body x0,y0,x1,y1 --mm W,D [--cols 3 --rows 2 --zoom 4]
//   --body  the faceplate's corners in the photo, in pixels (left, top, right, bottom)
//   --mm    the real size that rectangle stands for, in mm (the scale is taken from the width; the depth is printed
//           beside what the photo gives, so a published depth that includes knobs and sockets shows up)
// Writes <outDir>/grid-full.png (whole body, 10 mm lines, labels every 50 mm and a 5 % scale on the far edges) and
// grid-rC-cR.png (zoomed tiles, 5 mm lines, labels every 10 mm). Origin = the faceplate's top-left corner.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
(async () => {
  const [img, out] = process.argv.slice(2);
  if (!img || !out) { console.error('usage: grid.cjs <image> <outDir> --body x0,y0,x1,y1 --mm W,D'); process.exit(2); }
  const body = arg('body', '').split(',').map(Number);
  const mm = arg('mm', '').split(',').map(Number);
  const cols = +arg('cols', 3), rows = +arg('rows', 2), zoom = +arg('zoom', 4);
  fs.mkdirSync(out, { recursive: true });
  const data = 'data:image/png;base64,' + fs.readFileSync(img).toString('base64');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent('<canvas id="c"></canvas>');
  const shots = await page.evaluate(async ({ data, body, mm, cols, rows, zoom }) => {
    const im = new Image(); im.src = data; await im.decode();
    const [x0, y0, x1, y1] = body; const s = mm[0] / (x1 - x0);            // mm per px
    const Dphoto = (y1 - y0) * s;
    const res = { scale: s, depthFromPhoto: Dphoto, tiles: [] };
    const draw = (mx0, my0, mx1, my1, z, minor, label) => {
      const pad = 34; const c = document.createElement('canvas');
      const sx = x0 + mx0 / s, sy = y0 + my0 / s, sw = (mx1 - mx0) / s, sh = (my1 - my0) / s;
      c.width = Math.round(sw * z) + pad * 2; c.height = Math.round(sh * z) + pad * 2;
      const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
      g.imageSmoothingQuality = 'high'; g.drawImage(im, sx, sy, sw, sh, pad, pad, sw * z, sh * z);
      const X = (m) => pad + (m - mx0) / s * z, Y = (m) => pad + (m - my0) / s * z;
      g.font = '11px sans-serif'; g.textBaseline = 'middle';
      for (let m = Math.ceil(mx0 / minor) * minor; m <= mx1; m += minor) {
        const big = m % label === 0; g.strokeStyle = big ? 'rgba(255,60,60,0.75)' : 'rgba(0,255,255,0.28)'; g.lineWidth = 1;
        g.beginPath(); g.moveTo(X(m) + 0.5, pad); g.lineTo(X(m) + 0.5, c.height - pad); g.stroke();
        if (big) { g.fillStyle = '#c00'; g.textAlign = 'center'; g.fillText(String(m), X(m), 12); g.fillText(String(m), X(m), c.height - 12); }
      }
      for (let m = Math.ceil(my0 / minor) * minor; m <= my1; m += minor) {
        const big = m % label === 0; g.strokeStyle = big ? 'rgba(255,60,60,0.75)' : 'rgba(0,255,255,0.28)';
        g.beginPath(); g.moveTo(pad, Y(m) + 0.5); g.lineTo(c.width - pad, Y(m) + 0.5); g.stroke();
        if (big) { g.fillStyle = '#c00'; g.textAlign = 'right'; g.fillText(String(m), pad - 3, Y(m)); g.textAlign = 'left'; g.fillText(String(m), c.width - pad + 3, Y(m)); }
      }
      return c.toDataURL('image/png');
    };
    const W = mm[0], D = Math.max(mm[1] || 0, Dphoto);
    res.full = draw(-10, -15, W + 10, D + 15, 2, 10, 50);
    const tw = W / cols, th = D / rows, ov = 12;
    for (let r = 0; r < rows; r++) for (let cc = 0; cc < cols; cc++)
      res.tiles.push({ name: `grid-r${r + 1}-c${cc + 1}.png`, url: draw(Math.floor(cc * tw - ov), Math.floor(r * th - ov), Math.ceil((cc + 1) * tw + ov), Math.ceil((r + 1) * th + ov), zoom, 5, 10) });
    return res;
  }, { data, body, mm, cols, rows, zoom });
  const save = (name, url) => fs.writeFileSync(path.join(out, name), Buffer.from(url.split(',')[1], 'base64'));
  save('grid-full.png', shots.full);
  for (const t of shots.tiles) save(t.name, t.url);
  console.log(`scale ${shots.scale.toFixed(4)} mm/px; depth from the photo ${shots.depthFromPhoto.toFixed(1)} mm (given ${mm[1]}); wrote grid-full.png + ${shots.tiles.length} tiles to ${out}`);
  await browser.close();
})();
