"""Reloop RMX-60 Digital packet. Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/reloop-rmx-60-digital/ (pictures, manual, work/top.json, front.json, rear.json, solved cameras).
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-rmx-60-digital"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
HERE = os.path.dirname(os.path.abspath(__file__))
CAMERAS = []  # (source key, name of the solved camera file); proof.py reads it
for part in ("sources", "body", "pieces", "places", "printing", "proof"):
    exec(open(f"{HERE}/{part}.py", encoding="utf-8").read())
if __name__ == "__main__":
    sys.exit(0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)) else 1)
