#!/bin/bash
# Build packed editable files in a separate workspace. Publish a file only when
# its glTF matches the current interactive assembly byte for byte.
set -euo pipefail
cd "$(dirname "$0")/.."
: "${SCR:?Specify the V3 scratch tree}" "${OUT:?Specify the output tree}" "${BP:?Set BP to the bpy environment interpreter}"
export FACTORY_OUT="$SCR/native" BLENDS=1
mkdir -p "$FACTORY_OUT/build" "$OUT/BuilderV3/blender"
ids=()
for model in "$OUT"/BuilderV3/models/*.glb; do
  id=$(basename "$model" .glb)
  if [[ "$id" == "rane-performer" ]]; then
    if cmp -s "$model" "$SCR/inspection/performer/build/Twin.glb"; then
      cp "$SCR/inspection/performer/build/Twin.blend" "$OUT/BuilderV3/blender/$id.blend"
    fi
    continue
  fi
  if [[ -s "$OUT/BuilderV3/blender/$id.blend" ]] && cmp -s "$model" "$FACTORY_OUT/dist/$id.glb"; then continue; fi
  mkdir -p "$FACTORY_OUT/build/$id"
  cp "$SCR/factory/build/$id/"*.npz "$FACTORY_OUT/build/$id/"
  ids+=("$id")
done
if [[ ${#ids[@]} -gt 0 ]]; then
  "$BP" factory/forge.py "${ids[@]}"
  for id in "${ids[@]}"; do
    if cmp -s "$OUT/BuilderV3/models/$id.glb" "$FACTORY_OUT/dist/$id.glb"; then
      cp "$FACTORY_OUT/build/$id/$id.blend" "$OUT/BuilderV3/blender/$id.blend"
    else
      echo "Review native file before publication $id"
    fi
  done
fi
