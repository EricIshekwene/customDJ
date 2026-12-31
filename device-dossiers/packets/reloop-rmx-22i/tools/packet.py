"""Reloop RMX-22i packet. Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/reloop-rmx-22i/ (pictures, manual, solved cameras in work/cam-*.json, work/flat.json).
All numbers stand in these files; the pictures are only needed for the list of images and for the proof."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-rmx-22i"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
HERE = os.path.dirname(os.path.abspath(__file__))
for part in ("sources", "body", "pieces", "sockets", "places", "printing", "proof"):
    exec(open(f"{HERE}/{part}.py", encoding="utf-8").read())
if __name__ == "__main__":
    sys.exit(0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)) else 1)
