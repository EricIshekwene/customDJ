import { it } from 'vitest';

/**
 * Not a test of the app: this is how tools/library/check-flagship.mjs and topview.mjs run
 * tools/library/flagship-check.ts with the project's own tooling. Skipped unless LIB_FLAGSHIP_ID is set.
 */
const env = (globalThis as { process?: { env?: Record<string, string | undefined> } }).process?.env ?? {};
const script = new URL('../../../../tools/library/flagship-check.ts', import.meta.url).pathname;

it.skipIf(!env.LIB_FLAGSHIP_ID)('checks one flagship file or draws one top view', { timeout: 60_000 }, async () => {
  await import(/* @vite-ignore */ script);
});
