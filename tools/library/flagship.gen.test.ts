/**
 * Not a test: this is how check-flagship.mjs and topview.mjs run flagship-check.ts with the project's own tooling.
 * Only reachable through tools/library/vitest.gen.config.mjs (globals on), never from the app's test run.
 */
declare const it: (name: string, opts: { timeout: number }, fn: () => Promise<void>) => void;

it('checks one flagship file or draws one top view', { timeout: 120_000 }, async () => {
  await import('./flagship-check');
});
