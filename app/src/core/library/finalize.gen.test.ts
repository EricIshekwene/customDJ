import { it } from 'vitest';

/**
 * Not a test of the app: this is how tools/library/convert.mjs runs tools/library/finalize.ts with the project's own
 * tooling (vitest), so the conversion needs no extra dependency. Skipped unless LIB_FINALIZE=1.
 *   cd app && LIB_FINALIZE=1 npx vitest run src/core/library/finalize.gen.test.ts
 */
const env = (globalThis as { process?: { env?: Record<string, string | undefined> } }).process?.env ?? {};
// a variable path keeps the Node-only script out of the app's type check
const script = new URL('../../../../tools/library/finalize.ts', import.meta.url).pathname;

it.skipIf(env.LIB_FINALIZE !== '1')('writes final sizes into data.json and the coverage report', { timeout: 120_000 }, async () => {
  await import(/* @vite-ignore */ script);
});
