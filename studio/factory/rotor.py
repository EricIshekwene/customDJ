"""Measure radial extrema from released glTF positions, including raised grip dots."""

from datum import OUT, HERE
import numpy as np
import json, struct, sys

sys.path.insert(0, str(HERE.parent / "inspection"))
from geometry import matrix


def verify():
    path = OUT / "dist/rane-four.glb"
    data = path.read_bytes()
    n = struct.unpack_from("<I", data, 12)[0]
    g = json.loads(data[20 : 20 + n])
    nodes = g["nodes"]
    out = {}
    for side in ("left", "right"):
        name = f"deck_{side}.jog"
        rotor = next(o for o in nodes if o.get("name") == "Rotor:" + name)
        base = next(o for o in nodes if o.get("name") == name)
        assert abs(base["extras"]["wheelDiameterMm"] - 215.9) < 0.001
        assert abs(base["extras"]["clearanceDiameterMm"] - 216.4) < 0.001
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
                    ring.append(float(max(diameters)))
                    # The black lower rim ends below 1.74 mm. Only the grip dots
                    # use this material above the lower rim on the rotor.
                    if g["materials"][part["material"]]["name"] == "Anodized graphite":
                        selected = diameters[verts[:, 1] > 1.74]
                        if len(selected):
                            studs.append(float(max(selected)))
            for i in node.get("children", []):
                walk(nodes[i], m)

        walk(rotor, np.eye(4))
        assert abs(max(ring) - 215.9) < 0.001 and max(studs) < 215.9
        out[name] = dict(
            publishedDiameterMm=215.9,
            allocationMm=216.4,
            meshMaxDiameterMm=round(max(ring), 5),
            gripDotEnvelopeMm=round(max(studs), 5),
            radialAllowanceMm=round((216.4 - max(ring)) * 0.5, 5),
        )
    return out


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
