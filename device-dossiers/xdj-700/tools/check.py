"""Replay the private reference checks against an exported XDJ-700.
Use the inspection environment with OpenCV and PyMuPDF.
Pass a directory containing xdj-700.glb as the first argument.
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
from geometry import Model

m = Model(Path(sys.argv[1]) / "xdj-700.glb")
for i, key in enumerate(("width_mm", "depth_mm", "height_mm")):
    assert abs(dossier["body"]["published"][key]["v"] - m.dimensions[i]) < 0.15, (
        m.dimensions
    )
docs = pymupdf.open(private / root.name / dossier["reference_files"][0])
for face, page, base in [("top", 11, 7), ("rear", 12, 9)]:
    paths = docs[page].get_drawings()
    frame = paths[base]["rect"]
    for part in dossier[face + "_panel"]["controls"]:
        p = paths[part["path"]]
        r = p["rect"]
        if "path_slice" in part:
            points = [
                s[j] for s in p["items"][slice(*part["path_slice"])] for j in (1, -1)
            ]
            r = pymupdf.Rect(
                min(v.x for v in points),
                min(v.y for v in points),
                max(v.x for v in points),
                max(v.y for v in points),
            )
        cx = ((r.x0 + r.x1) / 2 - frame.x0) * 238 / frame.width
        cy = (r.y0 + r.y1) / 2
        if face == "rear":
            assert abs(238 - cx - part["x"]) < 0.01
            assert (
                abs((paths[49]["rect"].y1 - cy) * 238 / frame.width - part["z"]) < 0.01
            )
        else:
            assert abs(cx - part["x"]) < 0.01
            assert (
                abs((cy - paths[6]["rect"].y0) * 238 / frame.width - part["y"]) < 0.01
            )
parts = {p["id"]: p for p in dossier["top_panel"]["controls"]}
assert len(parts) == 22
assert parts["jog.wheel"]["dia"] == 140.43
assert "Lens.hood.display" in m.bounds
assert "Pixels:jog.wheel" not in m.bounds
assert "Removable stand" in m.bounds
assert (
    abs(m.bounds["Removable stand"][1, 1] - m.bounds["Removable stand"][0, 1] - 29.08)
    < 0.03
)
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
    assert report["mapped"] == 29 and report["checks"]["faders"]["passed"] == 1
    for v in report["views"]:
        print(v["name"], v.get("anchorRmsPx"), v["rmsPx"], v["points"], v["failures"])
    assert report["viewsPassed"] == len(batch), report["notes"]
