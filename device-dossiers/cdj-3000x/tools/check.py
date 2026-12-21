"""Replay the private reference checks against an exported CDJ-3000X.
Use the inspection environment with OpenCV and PyMuPDF.
Pass a directory containing cdj-3000x.glb as the first argument.
"""

from pathlib import Path
from types import SimpleNamespace
import json, sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root.parents[1] / "studio/inspection"))
import grade

private = Path.home() / "code/gear-builder-assets/dossiers"
dossier = json.loads((root / "dossier.json").read_text())
from math import hypot
from geometry import Model
from PIL import Image

press = Image.open(private / root.name / dossier["reference_files"][1])
assert press.size == (1751, 2400), press.size
m = Model(Path(sys.argv[1]) / "cdj-3000x.glb")
for i, key in enumerate(("width_mm", "depth_mm", "height_mm")):
    assert abs(m.dimensions[i] - dossier["body"]["published"][key]["v"]) < 0.4, (
        m.dimensions
    )
parts = {c["id"]: c for c in dossier["top_panel"]["controls"]}
assert len(parts) == 58
lcd = parts["hood.display"]["screen"]
assert abs(hypot(lcd["w"], lcd["d"]) / 25.4 - 10.1) < 0.04
assert parts["jog.wheel"]["dia"] == 205.2
assert "Lens.hood.display" in m.bounds
for i in ["back", "tag_track", "track_filter", "shortcut"]:
    name = "wing." + i
    assert m.bounds[name][0, 0] > m.bounds["Lens.hood.display"][1, 0]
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
    assert report["mapped"] == 67 and report["checks"]["faders"]["passed"] == 1
    for v in report["views"]:
        print(v["name"], v.get("anchorRmsPx"), v["rmsPx"], v["points"], v["failures"])
    assert report["viewsPassed"] == len(batch), report["notes"]
