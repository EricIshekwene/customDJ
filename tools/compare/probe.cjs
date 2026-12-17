// Print the footprint and primitives of parts. Usage: node tools/compare/probe.cjs '<json list of parts>' [--labels]
const { open, probe } = require('./engine.cjs');
(async () => {
  const parts = JSON.parse(process.argv[2]);
  const { browser, page } = await open();
  const res = await probe(page, parts);
  res.forEach((r, i) => {
    console.log(`\n# ${parts[i].type} ${JSON.stringify(parts[i].params || {})}`);
    if (r.problems.length) console.log('  PROBLEMS: ' + r.problems.join(' | '));
    if (!r.bounds) return;
    console.log(`  footprint ${r.bounds.w} x ${r.bounds.h}`);
    for (const p of r.prims) { if (p.kind === 'label' && !process.argv.includes('--labels')) continue; console.log(`  ${p.kind.padEnd(8)} ${String(p.id).padEnd(16)} c=(${p.x}, ${p.y}) w=${p.w} h=${p.h}${p.text ? ' "' + p.text + '"' : ''}${p.ext ? ' ext=' + JSON.stringify(p.ext) : ''}`); }
  });
  await browser.close();
})();
