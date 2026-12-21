"""Replay the private reference checks against an exported LC6000 PRIME.
Use the inspection environment with OpenCV and PyMuPDF.
Pass a directory containing denon-dj-lc6000-prime.glb as the first argument.
"""

from pathlib import Path
from types import SimpleNamespace
import json, sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root.parents[1] / "studio/inspection"))
import grade

private = Path.home() / "code/gear-builder-assets/dossiers"
dossier = json.loads((root / "dossier.json").read_text())
import pymupdf
from math import atan2, degrees
from geometry import Model

m = Model(Path(sys.argv[1]) / (root.name + ".glb"))
assert all(abs(a - b) < 0.12 for a, b in zip(m.dimensions, [319.5, 359.5, 115.75])), (
    m.dimensions
)
guide = pymupdf.open(private / root.name / dossier["reference_files"][0])
p = guide[5].get_drawings()
cx = (p[4004]["rect"].x0 + p[4004]["rect"].x1) / 2
scale = 319.5 / (2 * (p[363]["rect"].x0 - cx))
parts = {q["id"]: q for q in dossier["top_panel"]["controls"]}
assert len(parts) == 39
for k, q in parts.items():
    r = p[q["path"]]["rect"]
    if k != "deck.tempo":
        assert abs(((r.x0 + r.x1) / 2 - cx) * scale + 159.75 - q["x"]) < 0.01, k
    if k.startswith("deck.pad_"):
        r = p[2782]["rect"]
    if k not in ["screen_panel.back", "screen_panel.fwd"]:
        b = p[q["path2"]]["rect"] if "path2" in q else r
        assert (
            abs(((r.y0 + r.y1 + b.y0 + b.y1) / 4 - p[4004]["rect"].y0) * scale - q["y"])
            < 0.011
        ), k


def polar(i):
    a, b, c, d = p[i]["rect"]
    return degrees(atan2((b + d) / 2 - 258.68, (a + c) / 2 - cx))


assert round(360 / (polar(470) - polar(462))) == parts["deck.jog"]["grip_count"] == 24
assert "Pixels:deck.jog" in m.children["deck.jog"]
assert "Rotor:deck.jog" in m.children["deck.jog"]
args = SimpleNamespace(
    catalog=root.parent,
    models=Path(sys.argv[1]),
    performer=None,
    raw=private,
    overlays=None,
)
refs = grade.read(root / "references.json")
for batch in (refs, [grade.read(root / "tilt.json")]):
    report = grade.inspect(root.name, batch, args)
    assert not report["issues"], report["issues"]
    assert report["mapped"] == 43 and report["checks"]["faders"]["passed"] == 1
    for v in report["views"]:
        print(v["name"], v.get("anchorRmsPx"), v["rmsPx"], v["points"], v["failures"])
    assert report["viewsPassed"] == len(batch), report["notes"]
