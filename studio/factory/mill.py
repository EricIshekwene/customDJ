"""CadQuery plate blanks and separate drilled review stock. Booleans use local dimensions."""

import cadquery as cq
import sys, numpy as np, traceback
from datum import Device, ORDER, slot, size
from math import cos


def plate(k, drill=True):
    d = Device(k)
    arm = next((q["tonearm"] for q in d.deck if q["type"] == "tonearm"), None)
    if arm and arm.get("headshell"):
        from headshell import shell

        shell(d, arm)
    w, l, h = d.W, d.D, d.t
    if k == "opus-quad":
        outline = [
            (30.15, 0),
            (w - 30.15, 0),
            (w - 1.54, 397.6),
            (586.74, 422.4),
            (338.94, 422.4),
            (1.54, 397.6),
        ]
        p = (
            cq.Workplane("XY")
            .polyline([(x - w / 2, (l / 2 - y) / cos(d.tilt)) for x, y in outline])
            .close()
            .extrude(-h)
            .edges("|Z")
            .fillet(2.6)
        )
    else:
        p = cq.Workplane("XY").rect(w, l).extrude(-h).edges("|Z").fillet(d.radius)
    blank = p.edges(">Z").fillet(min(d.radius * 0.48, 0.41)).val()
    assert blank.isValid() and len(blank.Solids()) == 1
    verts, faces = blank.tessellate(0.015, 0.17)
    np.savez(d.home / "plate.npz", v=np.asarray([q.toTuple() for q in verts]), f=np.asarray(faces))
    if not drill:
        return
    cutters = []
    for c in d.deck:
        x, y = c["x"], c["y"]
        w1, d1 = size(c)
        if c["type"] in ("knob", "encoder", "rotary_switch", "joystick"):
            tool = cq.Workplane("XY").circle(min(w1 * 0.32, 3.76))
        elif c["type"].endswith("fader"):
            x, y, hor, width, length = slot(c)
            tool = cq.Workplane("XY").slot2D(length, width, 0 if hor else 90)
        elif c["type"] in ("button", "performance_pad"):
            if c.get("shape") == "round" or c.get("dia"):
                tool = cq.Workplane("XY").circle(w1 / 2 + 0.24)
            else:
                tool = cq.Workplane("XY").rect(w1 + 0.42, d1 + 0.42)
        elif c["type"] in ("jog_wheel", "jog", "turntable_platter"):
            tool = cq.Workplane("XY").circle(10)
        else:
            continue
        if (
            not (0 < x < w and 0 < y < l)
            or c.get("base_z", 0)
            or k == "cdj-3000"
            and y < 124.7
            or k == "opus-quad"
            and y < 95
        ):
            continue
        cutters.append(
            tool.extrude(2 * h).val().translate((x - w / 2, (l / 2 - y) / cos(d.tilt), -h * 1.5))
        )
    solid = blank.cut(*cutters) if cutters else blank
    assert solid.isValid() and len(solid.Solids()) == 1
    path = d.home / "mounting-study.step"
    cq.exporters.export(solid, str(path))
    reopened = cq.importers.importStep(str(path)).val()
    assert reopened.isValid() and len(reopened.Solids()) == 1
    print(k, len(cutters), "cuts", round(reopened.Volume(), 2), "mm3", flush=True)


if __name__ == "__main__":
    failed = False
    for k in sys.argv[1:] or ORDER:
        try:
            plate(k)
        except Exception:
            failed = True
            traceback.print_exc()
            print("FAIL", k, flush=True)
    if failed:
        sys.exit(1)
