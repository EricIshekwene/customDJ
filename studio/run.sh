#!/bin/bash
set -eu
SCR="${SCR:-$PWD/.build}"
export BUILD="$SCR/build"
mkdir -p "$BUILD"
case "$1" in
 cad) "$SCR/cad/bin/python" -u model/case.py ;;
 modules) "$SCR/cad/bin/python" -u model/modules.py ;;
 ink) node model/ink.cjs ;;
 blend) "$SCR/bp/bin/python" -u model/scene.py && python3 model/metres.py ;;
 animate) "$SCR/bp/bin/python" model/animate.py ;;
 render) shift; "$SCR/bp/bin/python" -u model/render.py "$@" ;;
 *) echo "Unknown stage: $1"; exit 1 ;;
esac
