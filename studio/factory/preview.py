"""Consistent camera, pixel width, highlight response and safe margins for the builder."""

import os, sys
from datum import Device, ORDER

os.environ["FROM_GLB"] = "1"
os.environ.setdefault("SAMPLES", "7")
os.environ.setdefault("PIXELS", "768")
from review import stage

for slug in sys.argv[1:] or ORDER:
    if slug == "rane-performer":
        continue
    stage(Device(slug), "preview")
