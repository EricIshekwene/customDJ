#!/usr/bin/env node
/**
 * Check one hand-laid flagship file and draw its top view.
 *   node tools/library/check-flagship.mjs <library id> [--no-png]
 * Reads tools/library/flagships/{controllers,other}/<id>.json (format: tools/library/flagships/FORMAT.md), builds it
 * with the given positions (no auto-arrange) and prints: format problems, the part table, overlaps (pairs and mm),
 * parts outside the body, every engine issue with its severity, part count and price estimate.
 * Writes tools/library/flagships/out/<id>.svg (1 unit = 1 mm) and <id>.png. Exit code 0 = PASS.
 * topview.mjs is the same picture for the converter's own result of any unit.
 */
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, '../..');

export async function run(mode, argv) {
  const id = argv.find((a) => !a.startsWith('--'));
  if (!id) { console.error(`usage: node tools/library/${mode === 'check' ? 'check-flagship' : 'topview'}.mjs <library id> [--no-png]${mode === 'topview' ? ' [--starter]' : ''}`); process.exit(2); }
  const outDir = resolve(HERE, mode === 'check' ? 'flagships/out' : 'topviews');
  const txt = resolve(outDir, `${id}.txt`);
  try { writeFileSync(txt, ''); } catch { /* the folder is made by the script */ }
  const res = spawnSync('npx', ['vitest', 'run', '--config', '../tools/library/vitest.gen.config.mjs', 'flagship'], {
    cwd: resolve(ROOT, 'app'), encoding: 'utf8',
    env: { ...process.env, LIB_FLAGSHIP_ID: id, LIB_FLAGSHIP_MODE: mode, LIB_FLAGSHIP_STARTER: argv.includes('--starter') ? '1' : '0' },
  });
  const report = existsSync(txt) ? readFileSync(txt, 'utf8') : '';
  if (!report.trim()) { console.error(`${res.stdout ?? ''}${res.stderr ?? ''}`.slice(-3000)); console.error('The checker did not run (see the vitest output above).'); process.exit(2); }
  process.stdout.write(report);
  const svgPath = resolve(outDir, `${id}.svg`);
  if (!argv.includes('--no-png') && existsSync(svgPath)) {
    try {
      const require = createRequire(import.meta.url);
      let pw;
      try { pw = require('playwright'); } catch { pw = require('/opt/node-tools/node_modules/playwright'); }
      const svg = readFileSync(svgPath, 'utf8');
      const m = /width="(\d+)" height="(\d+)"/.exec(svg);
      const w = Number(m?.[1] ?? 1200); const h = Number(m?.[2] ?? 800);
      const browser = await pw.chromium.launch();
      try {
        const page = await browser.newPage({ viewport: { width: w, height: h } });
        await page.setContent(`<body style="margin:0">${svg}</body>`);
        await page.screenshot({ path: resolve(outDir, `${id}.png`) });
        console.log(`Top view PNG: ${resolve(outDir, `${id}.png`)}`);
      } finally { await browser.close(); }
    } catch (e) { console.log(`(no PNG: ${e instanceof Error ? e.message.split('\n')[0] : String(e)}; the SVG is complete)`); }
  }
  if (mode === 'check') process.exitCode = /RESULT: PASS/.test(report) ? 0 : 1;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) await run('check', process.argv.slice(2));
