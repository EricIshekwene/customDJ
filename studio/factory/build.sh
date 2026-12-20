#!/bin/bash
# Set SCR to an existing V2 Python environment root, or set CAD and BP individually.
set -euo pipefail
cd "$(dirname "$0")"
SCR="${SCR:-$PWD/../.build}"
CAD="${CAD:-$SCR/cad/bin/python}"
BP="${BP:-$SCR/bp/bin/python}"
export FACTORY_OUT="${FACTORY_OUT:-$PWD/.build}"
mkdir -p "$FACTORY_OUT"
"$CAD" mill.py "$@"
"$BP" forge.py "$@"
"$BP" validate.py "$@"
if [[ "${PREVIEWS:-1}" == 1 ]]; then
  "$BP" preview.py "$@"
fi
