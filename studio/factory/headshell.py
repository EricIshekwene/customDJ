"""Machine the slotted headshell from a tapered blank in the shell frame."""

import cadquery as cq
import numpy as np


def shell(d, spec):
    h = spec["headshell"]
    length = h["plate_len_mm"]
    width = h["plate_w_mm"]
    t = h["plate_t_mm"]
    # y=0 is the bayonet shoulder. The plate tapers upward into the ferrule.
    e = 0.5 * width
    outline = [
        (4.55, 0),
        (4.6, -7),
        (e - 0.7, -0.61 * length),
        (e, -0.73 * length),
        (e, -length),
        (-e, -length),
        (-e, -0.73 * length),
        (-e + 0.7, -0.61 * length),
        (-4.6, -7),
        (-4.55, 0),
    ]
    blank = cq.Workplane("XY").polyline(outline).close().extrude(-t).edges("|Z").fillet(0.88)
    # Sliding 1/2" cartridge pattern and the lightening holes.
    holes = []
    for sign in (-1, 1) if e > 8.3 else ():  # a narrow moulded head has no slots
        holes.append(
            cq.Workplane("XY")
            .center(6.35 * sign, -length + 8.6)
            .slot2D(11.9, 2.88, 90)
            .extrude(-2 * t)
            .val()
        )
    if d.id.startswith(("sl-", "technics-")):
        for row in [13, 20.25, 27.5]:
            holes.append(cq.Workplane("XY").center(0, -row).circle(2.12).extrude(-2 * t).val())
    elif e > 8.3:
        holes.append(cq.Workplane("XY").center(0, -19.5).slot2D(19, 4.35, 90).extrude(-2 * t).val())
    solid = blank.val().cut(*holes) if holes else blank.val()
    try:
        solid = cq.Workplane(obj=solid).edges(">Z").fillet(0.19).val()
    except Exception as error:  # the small rounding does not fit every outline
        print(d.id, "headshell edge left sharp:", error, flush=True)
    assert solid.isValid() and len(solid.Solids()) == 1
    path = d.home / "headshell.step"
    cq.exporters.export(solid, str(path))
    reopened = cq.importers.importStep(str(path)).val()
    assert reopened.isValid() and len(reopened.Solids()) == 1 and reopened.Volume() > 0
    verts, faces = solid.tessellate(0.008, 0.12)
    np.savez(d.home / "headshell.npz", v=np.asarray([q.toTuple() for q in verts]), f=np.asarray(faces))
    print(d.id, "headshell", round(reopened.Volume(), 1), "mm3", flush=True)
