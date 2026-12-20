#!/bin/bash
set -eu
site="${OUT:-dist}/StudioV2"
mkdir -p "$site"/{v1,renders,progress}
cp web/{index.html,studio.css} assets/{BarlowCondensed-600.woff2,OFL-BarlowCondensed.txt} "$site"
cp node_modules/three/LICENSE "$site/THREE-LICENSE.txt"
node_modules/.bin/esbuild web/studio.js --bundle --format=esm --minify --outfile="$site/studio.js"
cp assets/v1/*.jpg "$site/v1/"
cp assets/v2/* "$site/progress/"
cp node_modules/camera-controls/LICENSE "$site/CAMERA-CONTROLS-LICENSE.txt"
mkdir -p "$site/claude"
cp ../device-dossiers/rane-performer/model/renders/{hero,top,closeup-platter,closeup-mixer,closeup-pads,rear,front}.jpg "$site/claude/"
