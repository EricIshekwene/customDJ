#!/bin/sh
# The Four proof (round 11): the library entry beside two maker photos, at the photos' own cameras.
#   top:   the top render (3000 px), faceplate measured at 265,167 .. 2734,1353 px (NOTES-rane-four.md)
#   angle: a three-quarter render from the front left, rolled about 23 deg, scaled to 1768 px; the camera is fitted to the four corners of
#          the top (the back-right one is hidden behind a knob, fitted from the others) and the two
#          jog screen centres (120.5 / 625 mm from the left, 144 mm from the back, 14 mm above the plate).
# The photos are private: real-*.png and compare-*.png under session/ref-photos/ are git-ignored. Make them with
#   python3 (PIL) from the dossier's raw/photos-retailer/djkit-top-1.jpg and zzounds-angle-1.jpg (resized to 1768 wide).
cd "$(dirname "$0")/../.." || exit 1
export NODE_PATH="${NODE_PATH:-/opt/node22/lib/node_modules}"
R=session/ref-photos/rane-four
node tools/compare/compare.cjs rane-four $R/real-top.png $R/real-angle.png \
  --top-body 265,167,2734,1353 --angle-corners "24,50;292,655;1755,502;1370,52" \
  --angle-points "120.5,144,14,400,238;625,144,14,1290,190"
