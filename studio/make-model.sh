#!/bin/bash
set -eu
export SCR="${SCR:-$PWD/.build}"
site="${OUT:-dist}/StudioV2"
mkdir -p "$site/model" "$site/renders"
./run.sh cad
"$SCR/cad/bin/python" model/check_fit.py "$SCR/build/Enclosure.step" --csv "$site/fit.csv"
./run.sh modules
./run.sh ink
./run.sh blend
views=(hero overhead jog lens dial mixer pads faders front back side)
SAMPLES=32 ./run.sh render "${views[@]}"
./run.sh animate
SAMPLES=20 ./run.sh render exploded
for view in "${views[@]}" exploded; do cp "$SCR/build/$view.jpg" "$site/renders/"; done
cp "$SCR/build"/{Twin.glb,Twin.blend,Enclosure.step,Modules.glb,Modules.step} "$site/model/"
