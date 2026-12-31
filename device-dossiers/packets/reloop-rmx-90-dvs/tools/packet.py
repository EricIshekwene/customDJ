"""Reloop RMX-90 DVS packet. Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/reloop-rmx-90-dvs/ (pictures, manual, measured boxes in work/*.json, solved cameras).
"""

import json, math, os, re, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-rmx-90-dvs"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
HERE = os.path.dirname(os.path.abspath(__file__))
CAMERAS = [
    ("PP", "pp"),
    ("AB1", "ab1"),
    ("FR", "fr"),
    ("BA", "ba"),
    ("DSPP", "dspp"),
]  # (source key, solved camera file); proof.py reads it
for part in ("sources", "body", "pieces", "walls", "places", "printing", "proof"):
    exec(open(f"{HERE}/{part}.py", encoding="utf-8").read())
if __name__ == "__main__":
    sys.exit(0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)) else 1)
