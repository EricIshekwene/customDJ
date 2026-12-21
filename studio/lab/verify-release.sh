#!/bin/bash
# Validate a complete local build. No network or publishing step.
set -euo pipefail
: "${SCR:?set the scratch root}" "${OUT:?set the build destination}" "${BP:?set Blender Python}" "${PY:?set inspection Python}"
site="$OUT/BuilderV3"
npm test
node lab/pack.mjs
node lab/evidence.mjs
"$PY" lab/part-maps.py
node lab/check-maps.mjs
for id in afterhours highline studio-mix;do node lab/export-player.mjs "$id";done
node lab/archive.mjs
node lab/sweep.mjs --studies
node lab/sweep.mjs
node lab/print-check.mjs "$site/models/"*.glb
"$BP" lab/natives.py
node lab/interaction-batch.mjs
"$PY" lab/check-phases.py
node lab/evidence.mjs
