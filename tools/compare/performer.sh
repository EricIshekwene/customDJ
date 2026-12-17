#!/bin/sh
# The Performer proof, start to finish: rebuild the flagship file from the measured table, check it, shoot the comparison.
# `performer.sh library` shoots the unit as the library entry builds it (run `node tools/library/convert.mjs` first);
# without it the flagship file is loaded directly through flagshipToBuild.
cd "$(dirname "$0")/../.." || exit 1
export NODE_PATH="${NODE_PATH:-/opt/node22/lib/node_modules}"
R=session/ref-photos/rane-performer
node tools/compare/gen-performer.cjs || exit 1
node tools/library/check-flagship.mjs rane-performer | sed -n '/verlaps\|VERLAPS/,$p'
SRC="--file tools/library/flagships/controllers/rane-performer.json"; [ "$1" = "library" ] && SRC=""
node tools/compare/compare.cjs rane-performer $R/real-top.png $R/real-angle.png $SRC \
  --top-body 115,94,1112,572 --angle-corners "70,408;362,652;1066,302;762,186"
