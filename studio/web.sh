#!/bin/bash
set -eu
site="${OUT:-dist}/Studio"
mkdir -p "$site"/{claude,renders}
cp web/{index.html,studio.css} assets/{BarlowCondensed-600.woff2,OFL-BarlowCondensed.txt} "$site"
cp assets/history/*.jpg "$site/renders/"
cp ../device-dossiers/rane-performer/model/renders/{hero,top,closeup-platter,closeup-mixer,closeup-pads,rear,front}.jpg "$site/claude/"
cp node_modules/three/LICENSE "$site/THREE-LICENSE.txt"
node_modules/.bin/esbuild web/studio.js --bundle --format=esm --minify --outfile="$site/studio.js"
