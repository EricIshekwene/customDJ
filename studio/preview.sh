#!/bin/bash
set -eu
SCR="${SCR:-$PWD/.build}"
export BUILD="$SCR/build"
"$SCR/bp/bin/python" model/preview.py
ffmpeg -loglevel error -y -framerate 24 -i "$BUILD/anim/%03d.png" -c:v libx264 -preset medium -pix_fmt yuv420p -crf 16 -movflags +faststart "${OUT:-dist}/StudioV2/assembly.mp4"
