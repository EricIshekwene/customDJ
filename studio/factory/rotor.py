"""Measure radial extrema from released glTF positions, including raised grip dots."""

from datum import OUT, HERE, ORDER, Device, v
import numpy as np
import json, struct, sys

sys.path.insert(0, str(HERE.parent / "inspection"))
from geometry import matrix


def verify(key="rane-four"):
    path = OUT / "dist" / (key + ".glb")
    d = Device(key)
    if not any(c["type"] in ("jog", "jog_wheel", "turntable_platter") for c in d.deck):
        return {}
    data = path.read_bytes()
    n = struct.unpack_from("<I", data, 12)[0]
    g = json.loads(data[20 : 20 + n])
    nodes = g["nodes"]
    out = {}
    for q in d.deck:
        if q["type"] not in ("jog", "jog_wheel", "turntable_platter"):
            continue
        name = q["id"]
        rotor = next(o for o in nodes if o.get("name") == "Rotor:" + name)
        base = next(o for o in nodes if o.get("name") == name)
        if key == "rane-four":
            assert abs(base["extras"]["wheelDiameterMm"] - 215.9) < 0.001
            assert abs(base["extras"]["clearanceDiameterMm"] - 216.4) < 0.001
        elevations = []
        ring = []
        studs = []

        def walk(node, parent):
            m = parent @ matrix(node)
            if "mesh" in node:
                for part in g["meshes"][node["mesh"]]["primitives"]:
                    attr = g["accessors"][part["attributes"]["POSITION"]]
                    view = g["bufferViews"][attr["bufferView"]]
                    start = 28 + n + view.get("byteOffset", 0) + attr.get("byteOffset", 0)
                    assert attr["componentType"] == 5126 and attr["type"] == "VEC3"
                    verts = np.ndarray(
                        (attr["count"], 3),
                        dtype="<f4",
                        buffer=data,
                        offset=start,
                        strides=(view.get("byteStride", 12), 4),
                    )
                    verts = verts @ m[:3, :3].T + m[:3, 3]
                    diameters = 2 * np.hypot(verts[:, 0], verts[:, 2])
                    ring.append(float(np.max(diameters)))
                    elevations.append(float(np.max(verts[:, 1])))
                    # The black lower rim ends below 1.74 mm. Only the grip dots
                    # use this material above the lower rim on the rotor.
                    if g["materials"][part["material"]]["name"] == "Anodized graphite":
                        selected = diameters[verts[:, 1] > 1.74]
                        if len(selected):
                            studs.append(float(max(selected)))
            for i in node.get("children", []):
                walk(nodes[i], m)

        walk(rotor, np.eye(4))
        if key != "rane-four":
            expected = v(q.get("dia"), v(q.get("diameter")))
            top = (q.get("platter") or {}).get("spindle", {}).get("top_above_panel")
            if top is None:
                top = q.get("slipmat", {}).get("top_h", v(q.get("h")))
            # Allow 0.10 mm for exposed foil edges, grooves and strobe trim.
            assert abs(max(ring) - expected) < 0.1, (key, name, expected, max(ring))
            assert abs(max(elevations) - top) < 0.1, (key, name, top, max(elevations))
            out[name] = dict(
                dossierMm=expected,
                envelopeTopMm=top,
                meshMaxDiameterMm=round(max(ring), 5),
                rotorTopMm=round(max(elevations), 5),
            )
            continue
        assert abs(max(ring) - 215.9) < 0.001 and max(studs) < 215.9
        out[name] = dict(
            publishedDiameterMm=215.9,
            allocationMm=216.4,
            meshMaxDiameterMm=round(max(ring), 5),
            gripDotEnvelopeMm=round(max(studs), 5),
            radialAllowanceMm=round((216.4 - max(ring)) * 0.5, 5),
        )
    return out


def audit_all():
    rows = {k: row for k in ORDER if (row := verify(k))}
    (OUT / "wheel-audit.json").write_text(json.dumps(rows, indent=2) + "\n")
    return rows


if __name__ == "__main__":
    if "--all" in sys.argv:
        rows = audit_all()
        print(sum(len(snapshot) for snapshot in rows.values()), "rotors")
    else:
        print(json.dumps(verify(), indent=2))
