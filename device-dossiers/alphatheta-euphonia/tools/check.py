"""Replay the private reference checks against an exported euphonia.
Use the inspection environment with OpenCV and PyMuPDF.
Pass a directory containing alphatheta-euphonia.glb as the first argument.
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

import numpy as np


def panel(page, index):
    global paths, outline, scale, top
    paths = drawing[page - 1].get_drawings()
    outline = paths[index]["rect"]
    scale = 429.2 / outline.width
    top = page == 7


measured = set()


def check(key, j, *other):
    q = parts[key]
    rs = [paths[t]["rect"] for t in (j, *other)]
    if key == "iso.hi_led":
        # The fifth item on 1025 belongs to the rest of the page.
        endpoints = [item[1] for item in paths[j]["items"][:4]]
        rs = [
            pymupdf.Rect(
                min(p.x for p in endpoints),
                min(p.y for p in endpoints),
                max(p.x for p in endpoints),
                max(p.y for p in endpoints),
            )
        ]
    x = ((min(r.x0 for r in rs) + max(r.x1 for r in rs)) * 0.5 - outline.x0) * scale
    y = ((min(r.y0 for r in rs) + max(r.y1 for r in rs)) * 0.5 - outline.y0) * scale
    if q["type"] == "rotary_switch":
        # Fit a circle to the outline. Exclude the printed index.
        xy = []
        for _, a, b, c, d in paths[j]["items"][2:5]:
            for t in np.linspace(0, 1, 16):
                p = (
                    a * (1 - t) ** 3
                    + b * (3 * t * (1 - t) ** 2)
                    + c * (3 * t * t * (1 - t))
                    + d * t**3
                )
                xy.append([(p.x - outline.x0) * scale, (p.y - outline.y0) * scale])
        points = np.array(xy)
        x, y, _ = np.linalg.lstsq(
            np.c_[points * 2, np.ones(len(points))], (points**2).sum(1), rcond=None
        )[0]
    elif q["type"] == "knob" and abs(rs[0].height * scale - 15.49) < 0.02:
        # Drop the protruding pointer and use the bottom tangent.
        y = (rs[0].y1 - outline.y0) * scale - rs[0].width * scale / 2
    if top:
        y -= 10.5
    else:
        x = 429.2 - x
        y = 119.9 - y
    # The send selector has a profiled index. Compare the fitted circular base
    # with the nominal index axis at a 0.4 mm tolerance for this control.
    tol = 0.4 if key == "send.selector" else 0.31
    assert abs(q["x"] - x) < tol and abs(q.get("y", q.get("z")) - y) < tol, (
        key,
        x,
        y,
    )
    measured.add(key)


panel(7, 6)
assert abs(outline.height * scale - 331.46) < 0.02
for i, key in enumerate(("iso.low", "iso.mid", "iso.hi")):
    check(key, 5971 + 96 * i)
    check(key + "_send", 58 + i)
    check(key + "_led", 1023 + i)
for i in range(4):
    n = str(i + 1)
    p = "mixer.ch" + n + "_"
    check(p + "source", 5764 + 48 * i)
    check(p + "level", [2517, 3265, 3843, 4428][i])
    check(p + "high", [2825, 3408, 3988, 4570][i])
    check(p + "mid", [2969, 3550, 4130, 5159][i])
    check(p + "low", [3112, 3691, 4274, 5304][i])
    check("send.ch" + n, 1423 + 51 * i)
    check("mixer.fader_ch" + n, [6353, 6446, 6536, 6626][i])
    j = [3255, 3833, 4418, 5451][i]
    check("mixer.cue_ch" + n, j)
    check(p + "meter", j + 3, j + 5)
for key, j in [
    ("send.selector", 2162),
    ("send.tap", 64),
    ("mixer.fx_beat", 2008),
    ("mixer.fx_parameter", 1854),
    ("mixer.fx_depth", 1702),
    ("iso.boost", 1240),
    ("mixer.fx_meter", 1022),
    ("screen.view", 61),
    ("screen.brightness", 62),
    ("screen.master_insert", 63),
    ("mixer.main_level", 6258),
    ("mic.on", 66),
    ("mic.mode", 1639),
    ("mic.level", 2210),
    ("mic.high", 2364),
    ("mic.low", 2671),
    ("booth.low", 5550),
    ("booth.hi", 5461),
    ("mixer.booth_level", 4716),
    ("mixer.cue_mix", 4864),
    ("mixer.cue_level", 5010),
    ("phones.3_5", 44),
    ("phones.6_35", 43),
]:
    check(key, j)
check("mixer.split_cue", 35, 37)
panel(8, 8)
parts.update({q["id"]: q for q in dossier["rear_panel"]["controls"]})
for suffix, j in [
    ("power", 2619),
    ("ac", 9614),
    ("mic", 2617),
    ("usb", 2590),
    ("lock", 2247),
    ("ground1", 9610),
    ("ground2", 2640),
    ("rec_l", 6331),
    ("rec_r", 6114),
    ("master_r", 2630),
    ("master_l", 2639),
    ("booth_r", 7639),
    ("booth_l", 7420),
]:
    check("rear." + suffix, j)
for i in range(4):
    n = str(4 - i)
    check("rear.digital_ch" + n, 6552 + 217 * i)
    for k, s in enumerate(("phono_l", "phono_r", "line_l", "line_r")):
        check("rear.ch" + n + "_" + s, 5897 - 217 * (4 * i + k))
    for k, s in enumerate(("r", "l")):
        check(
            "rear."
            + ("insert" if i % 2 == 0 else "external")
            + ("_return_" if i < 2 else "_send_")
            + s,
            9391 - 219 * (2 * i + k),
        )
assert measured == set(parts), set(parts) - measured
print(len(measured), "top and rear components cross-checked")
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
    assert report["mapped"] == 110 and report["checks"]["faders"]["passed"] == 0
    for v in report["views"]:
        print(v["name"], v.get("anchorRmsPx"), v["rmsPx"], v["points"], v["failures"])
    assert report["viewsPassed"] == len(batch), report["notes"]
