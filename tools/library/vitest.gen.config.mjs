/**
 * The library generators (finalize, flagship check, top view) run on the app's own tooling (vitest) but are not tests
 * of the app, so they live here and never show up in the app's suite, skipped or otherwise (REVIEW-4 R4-18).
 *   cd app && npx vitest run --config ../tools/library/vitest.gen.config.mjs finalize
 * convert.mjs, check-flagship.mjs and topview.mjs call this for you.
 */
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));

export default {
  root: resolve(HERE, '../../app'),
  test: {
    dir: HERE,
    include: ['*.gen.test.ts'],
    globals: true,
    testTimeout: 300_000,
    server: { deps: { inline: [/tools\/library/] } },
  },
  server: { fs: { allow: [resolve(HERE, '../..')] } },
};
