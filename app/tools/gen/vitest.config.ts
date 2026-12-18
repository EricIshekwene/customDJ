// Generators, not tests: they write READY.md, SPACING.md tables and /tmp reports (review R5-14). Run them with
// `npm run gen:ready`, `gen:sizes`, `gen:base-diff`, `gen:lib-diff` or `gen:spacing` from app/. `npx vitest run` never
// collects them (they are not *.test.ts and live outside src/).
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: { include: ['tools/gen/**/*.gen.ts'], testTimeout: 120000 },
});
