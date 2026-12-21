"""Replay the private reference checks against an exported DJM-450.
Use the inspection environment with OpenCV and PyMuPDF.
Pass a directory containing djm-450.glb as the first argument.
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
paths = drawing[4].get_drawings()
outline = paths[15]["rect"]
scale = 230 / outline.width
assert abs(outline.height * scale - 305) < 0.02


def check(names, index):
    for k, j in zip(names, index, strict=True):
        p = parts[k]
        r = paths[j]["rect"]
        x = ((r.x0 + r.x1) / 2 - outline.x0) * scale
        y = ((r.y0 + r.y1) / 2 - outline.y0) * scale
        assert abs(x - p["x"]) < 0.3 and abs(y - p["y"]) < 0.3, (k, j, x, y)
        measured.add(k)


measured = set()
for i, row in enumerate(
    [[1564, 1664, 1149, 1250, 1305, 1003, 54], [1565, 1974, 1665, 1830, 1885, 1526, 55]], 1
):
    check(
        ["mixer.ch%d_" % i + s for s in ["source", "level", "high", "mid", "low", "fx"]]
        + ["mixer.cue_ch%d" % i],
        row,
    )
check(
    [
        "mixer.main_level",
        "mixer.master_cue",
        "mixer.eq_curve",
        "mixer.xf_curve",
        "mixer.xf_reverse",
    ],
    [1204, 56, 2070, 2066, 2074],
)
check(
    [
        "aux.source",
        "aux.trim",
        "mic.level",
        "mic.tone",
        "mixer.chfx_sel_6",
        "mixer.sweep",
        "mixer.chfx_sel_3",
        "mixer.chfx_sel_1",
        "scfx.parameter",
        "mixer.split_cue",
        "mixer.cue_mix",
        "mixer.cue_level",
    ],
    [68, 1629, 1998, 66, 65, 64, 62, 63, 1360, 1611, 1415, 1470],
)
check(
    [
        "send.type",
        "send.usb",
        "send.level",
        "send.on",
        "fx.screen",
        "mixer.beat_left",
        "mixer.beat_right",
        "fx.tap",
        "fx.wake",
        "mixer.fx_rotary",
        "mixer.fx_route",
        "mixer.fx_beat",
        "mixer.fx_depth",
        "mixer.fx_on",
    ],
    [1566, 44, 1720, 2004, 799, 42, 40, 1628, 713, 2086, 2105, 36, 1775, 2005],
)
for k, j in zip(["ch1_meter", "ch2_meter", "main_meter_l", "main_meter_r"], [80, 102, 124, 146]):
    key = "mixer." + k
    q = parts[key]
    for i in range(11):
        rect = paths[j + 2 * i]["rect"]
        assert abs((rect.x0 + rect.x1 - 2 * outline.x0) * scale / 2 - q["x"]) < 0.05
        assert abs((rect.y0 + rect.y1 - 2 * outline.y0) * scale / 2 - q["y"] - (i - 5) * 6.5) < 0.05
    measured.add(key)
# Faders in the guide sit at the top of the travel. Check the cap
# transverse centre, slot width and cap size, allowing artist rounding.
for key, j in [("mixer.fader_ch1", 2013), ("mixer.fader_ch2", 2048), ("mixer.crossfader", 2057)]:
    q = parts[key]
    rect = paths[j]["rect"]
    cap = q["cap"]
    assert abs(rect.width * scale - cap["w"]) < 0.05 and abs(rect.height * scale - cap["d"]) < 0.05
    assert abs((rect.x0 + rect.x1 - 2 * outline.x0) * scale / 2 - q["x"]) < 0.2
    if key == "mixer.crossfader":
        assert abs((rect.y0 + rect.y1 - 2 * outline.y0) * scale / 2 - q["y"]) < 0.5
    else:
        assert (
            abs((rect.y0 + rect.y1 - 2 * outline.y0) * scale / 2 - q["y"] + q["travel_mm"] / 2)
            < 0.1
        )
    measured.add(key)
assert measured == set(parts)
print(len(measured), "top components cross-checked")
args = SimpleNamespace(
    catalog=root.parent, models=Path(sys.argv[1]), performer=None, raw=private, overlays=None
)
refs = grade.read(root / "references.json")
for batch in (refs, [grade.read(root / "booth.json")]):
    report = grade.inspect(root.name, batch, args)
    assert not report["issues"], report["issues"]
    assert report["mapped"] == 75 and report["checks"]["faders"]["passed"] == 3
    for v in report["views"]:
        print(v["name"], v.get("anchorRmsPx"), v["rmsPx"], v["points"], v["failures"])
    assert report["viewsPassed"] == len(batch), report["notes"]
