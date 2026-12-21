"""Replay the private reference checks against an exported DJ2GO2 Touch.
Use the inspection environment with OpenCV and PyMuPDF.
Pass a directory containing numark-dj2go2-touch.glb as the first argument.
"""

from pathlib import Path
from types import SimpleNamespace
import json, sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root.parents[1] / "studio/inspection"))
import grade

private = Path.home() / "code/gear-builder-assets/dossiers"
dossier = json.loads((root / "dossier.json").read_text())
from geometry import Model
import pymupdf

m = Model(Path(sys.argv[1]) / (root.name + ".glb"))
assert all(abs(a - b) < 0.12 for a, b in zip(m.dimensions, [315.22, 86.04, 33.65])), (
    m.dimensions
)
doc = pymupdf.open(private / root.name / dossier["reference_files"][0])
p = doc[2].get_drawings()
for q in dossier["top_panel"]["controls"]:
    r = p[q["path"]]["rect"]
    assert abs(q["x"] - ((r.x0 + r.x1) / 2 - 42.2) * 314 / 311.14) < 0.01
    assert abs(q["y"] - (r.y0 + r.y1) / 2 + 75.51) < 0.01
for side in ["left", "right"]:
    assert "Rotor:deck_" + side + ".jog" in m.bounds
args = SimpleNamespace(
    catalog=root.parent,
    models=Path(sys.argv[1]),
    performer=None,
    raw=private,
    overlays=None,
)
refs = grade.read(root / "references.json")
for batch in (refs,):
    report = grade.inspect(root.name, batch, args)
    assert not report["issues"], report["issues"]
    assert report["mapped"] == 32 and report["checks"]["faders"]["passed"] == 3
    for v in report["views"]:
        print(v["name"], v.get("anchorRmsPx"), v["rmsPx"], v["points"], v["failures"])
    assert report["viewsPassed"] == len(batch), report["notes"]
