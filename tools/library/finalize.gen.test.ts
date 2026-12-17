/**
 * Not a test: this is how tools/library/convert.mjs runs finalize.ts with the project's own tooling (vitest), so the
 * conversion needs no extra dependency. It rewrites app/src/core/library/data.json and session/LIBRARY-COVERAGE.md.
 * Only reachable through tools/library/vitest.gen.config.mjs (globals on), never from the app's test run.
 */
declare const it: (name: string, opts: { timeout: number }, fn: () => Promise<void>) => void;

it('writes final sizes into data.json and the coverage report', { timeout: 600_000 }, async () => {
  await import('./finalize');
});
