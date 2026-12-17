// Prints each mesh's normalised top-view box from an info JSON written by render.cjs (mode "info").
// Usage: node meshboxes.cjs <info.json> [minTris] [x0,y0,x1,y1 region to normalise against]
const fs = require('fs'); const j = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const reg = (process.argv[4] || '0,0,1,1').split(',').map(Number);
const W = j.rawMax[0] - j.rawMin[0], H = j.rawMax[1] - j.rawMin[1], Dp = j.rawMax[2] - j.rawMin[2];
const nx = (v) => ((v - j.rawMin[0]) / W - reg[0]) / (reg[2] - reg[0]), ny = (v) => ((v - j.rawMin[2]) / Dp - reg[1]) / (reg[3] - reg[1]);
const rows = j.meshes.filter((m) => m.vis && m.t >= (Number(process.argv[3]) || 0)).map((m) => ({ n: m.name.split('/').slice(-2).join('/').slice(-44), x0: nx(m.min[0]), x1: nx(m.max[0]), y0: ny(m.min[2]), y1: ny(m.max[2]), h0: (m.min[1] - j.rawMin[1]) / H, h1: (m.max[1] - j.rawMin[1]) / H, c: m.mat && m.mat.c, r: m.mat && m.mat.r, mt: m.mat && m.mat.mt }));
rows.sort((a, b) => (a.y0 + a.y1) - (b.y0 + b.y1) || a.x0 - b.x0);
for (const r of rows) console.log(r.n.padEnd(44), 'cx', ((r.x0 + r.x1) / 2).toFixed(3), 'cy', ((r.y0 + r.y1) / 2).toFixed(3), 'w', (r.x1 - r.x0).toFixed(3), 'd', (r.y1 - r.y0).toFixed(3), 'h', r.h0.toFixed(2) + '-' + r.h1.toFixed(2), r.c, 'r' + (+r.r).toFixed(2), 'm' + (+r.mt).toFixed(2));
