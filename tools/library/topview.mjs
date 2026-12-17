#!/usr/bin/env node
/**
 * Flat top view (mm accurate) of any unit as the library builds it today (converted, or hand-laid when a flagship
 * file was merged). Writes tools/library/topviews/<id>.svg and .png and prints the part table.
 *   node tools/library/topview.mjs <library id> [--no-png] [--starter]
 * --starter also writes tools/library/topviews/<id>.starter.json: the unit as a flagship file to start hand-laying from.
 */
import { run } from './check-flagship.mjs';

await run('topview', process.argv.slice(2));
