#!/bin/bash
# From studio, after independent review in $SCR/p34/<slug>.
set -euo pipefail
: "${SCR:?set the scratch root}" "${OUT:?set the build destination}" "${BP:?set Blender Python}" "${PY:?set inspection Python}"
test "$#" -gt 0

p="$SCR/p34"
site="$OUT/BuilderV3"
"$PY" lab/import-reviewed.py "$@"
export FACTORY_OUT="$SCR/factory"
bp="$BP"
py="$PY"
"$bp" factory/validate.py "$@"
"$py" inspection/parts.py --models "$FACTORY_OUT/dist" --out "$p/parts" "$@"
for i;do "$PY" -c "import json, sys; assert not json.load(open(sys.argv[1]))['flagged'],sys.argv[1]" "$p/parts/$i.parts.json"; done
"$py" inspection/grade.py --models "$FACTORY_OUT/dist" --out "$p/grades" --remeasure --strict "$@"
for slug; do
 cp "$p/parts/$slug.parts.json" "$SCR/inspection/parts"
 cp "$p/grades/$slug.json" "$SCR/inspection/dist"
done
"$py" - "$SCR/inspection/dist" "$@" <<'PY'
from pathlib import Path
import sys,json
sys.path.insert(0,'inspection')
import grade,corrections
p=Path(sys.argv[1])
reports={k:grade.read(p/(k+'.json')) for k in sorted(set(grade.read(p/'index.json'))|set(sys.argv[2:]))}
for k in list(reports):
 if k!='rane-performer' and not (p.parents[1]/'factory/dist'/(k+'.glb')).exists():reports.pop(k)
for name in Path(p).glob('*.json'):
 if not (p.parents[1]/'factory/dist'/(name.stem+'.glb')).exists():continue
 if (Path('lab/reviewed')/name.name).exists() and name.stem not in reports:reports[name.stem]=grade.read(name)
corrections.publish(p,reports)
grade.publish(p,reports)
PY
node lab/pack.mjs
node lab/evidence.mjs
"$py" lab/part-maps.py "$@"
node lab/check-maps.mjs
"$bp" factory/io_check.py --catalog "$site/catalog.json" --models "$site/models" --report "$p/ports.json" --strict "$@"
METAL="${METAL:-0}" BOUNCES=2 SAMPLES=4 PROOF_FAST=1 "$bp" factory/io_series.py "$site/models" "$p/ports.json" "$SCR/io-replay/final"
node lab/evidence.mjs
node lab/compare.mjs "$@"
node lab/examples.mjs --presets "$@"
for id;do node lab/print-check.mjs "$SCR/export-check/$id.glb";done
echo 'Verify inventory and run bash lab/verify-release.sh before marking complete.'
