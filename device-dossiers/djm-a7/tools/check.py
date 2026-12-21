"""Replay the private reference checks against an exported DJM-A7.
Use the inspection environment with OpenCV and PyMuPDF.
Pass a directory containing djm-a7.glb as the first argument.
"""

from pathlib import Path
from types import SimpleNamespace
import json, sys
import pymupdf

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root.parents[1] / "studio/inspection"))
import grade

private = Path.home() / "code/gear-builder-assets/dossiers"
dossier = json.loads((root / "dossier.json").read_text())
drawing = pymupdf.open(private / root.name / dossier["reference_files"][0])
parts = {q["id"]: q for q in dossier["top_panel"]["controls"]}
paths = drawing[9].get_drawings()
outline = paths[5]["rect"]
scale = 331 / outline.width
assert abs(outline.height * scale - 387.8) < 0.03
origin_y = paths[14]["rect"].y0
assert abs((origin_y - outline.y0) * scale - 13.9) < 0.01


def check(key, *indices):
    rs = [paths[i]["rect"] for i in indices]
    x = ((min(r.x0 for r in rs) + max(r.x1 for r in rs)) / 2 - outline.x0) * scale
    y = ((min(r.y0 for r in rs) + max(r.y1 for r in rs)) / 2 - origin_y) * scale
    q = parts[key]
    assert abs(x - q["x"]) < 0.32 and abs(y - q["y"]) < 0.32, (key, x, y)
    if q["type"].endswith("fader"):
        r = rs[0]
        assert (
            abs(r.width * scale - q["w"]) < 0.05
            and abs(r.height * scale - q["d"]) < 0.05
        )
    measured.add(key)


measured = set()


def edges(key, j, n=4):
    check(key, j, j + n)


for i in range(4):
    n = str(i + 1)
    ch = "mixer.ch" + n + "_"
    for suffix, j in [
        ("source", 4029 + 58 * i),
        ("level", 4919 + 108 * i),
        ("low", [4261, 4316, 4371, 4425][i]),
        ("mid", [4480, 4535, 4590, 4644][i]),
        ("high", [4699, 4754, 4809, 4864][i]),
        ("fx", [5351, 5454, 5555, 5651][i]),
    ]:
        check(ch + suffix, j)
    edges(ch + "meter", 102 - 8 * i, 2)
    check("mixer.fader_ch" + n, 2917 + 29 * i)
    check("mixer.xf_assign_ch" + n, 3048 + 26 * i)
    edges("mixer.cue_ch" + n, 287 + 24 * i)
    edges("mixer.fx_assign_ch" + n, 176 + 28 * i)
for name, j in [
    ("mixer.crossfader", 2889),
    ("link.level", 3974),
    ("scfx.parameter", 3809),
    ("mixer.cue_mix", 3754),
    ("mixer.cue_level", 3699),
    ("phones.3_5", 3427),
    ("phones.6_35", 3210),
    ("mixer.main_level", 3919),
    ("texture.air", 5748),
    ("texture.low", 5792),
    ("mixer.booth_level", 3864),
    ("mixer.eq_curve", 3201),
    ("mixer.ch_curve", 3176),
    ("mixer.xf_curve", 3151),
    ("fx.tap", 50),
    ("mixer.quantize", 51),
    ("mixer.fx_beat", 5836),
    ("mixer.fx_depth", 3644),
    ("mixer.fx_on", 174),
]:
    if name == "mixer.eq_curve":
        edges(name, 3187)
    else:
        check(name, j)
for name, j in [
    ("computer.usb", 17),
    ("link.cue", 25),
    ("mixer.chfx_sel_5", 113),
    ("mixer.chfx_sel_6", 129),
    ("mixer.split_filter", 145),
    ("mixer.chfx_sel_1", 161),
    ("mixer.master_cue", 383),
    ("send.usb", 42),
    ("fx.delay", 1473),
    ("mixer.main_fx_14", 1489),
    ("mixer.main_fx_15", 1505),
    ("mixer.main_fx_1", 1425),
    ("mixer.main_fx_4", 1441),
    ("mixer.main_fx_19", 1457),
    ("mixer.fx_display", 35),
    ("mixer.beat_left", 1521),
    ("mixer.beat_right", 1537),
    ("fx.freq_low", 1361),
    ("fx.freq_mid", 1377),
    ("fx.freq_hi", 1409),
    ("fx.master", 1393),
]:
    edges(name, j)
edges("mixer.main_meter_l", 70, 2)
edges("mixer.main_meter_r", 62, 2)
assert measured == set(parts), set(parts) - measured
print(len(measured), "top components cross-checked")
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
    assert report["mapped"] == 116 and report["checks"]["faders"]["passed"] == 5
    for v in report["views"]:
        print(v["name"], v.get("anchorRmsPx"), v["rmsPx"], v["points"], v["failures"])
    assert report["viewsPassed"] == len(batch), report["notes"]
