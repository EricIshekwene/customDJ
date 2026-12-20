"""Compare profiles and centers in two independent export trees."""

import argparse
import json
from pathlib import Path

import numpy as np

import geometry
import grade
from parts import extents


def compare(dev, controls, base, trial):
    before = geometry.Model(base / (dev + ".glb"))
    after = geometry.Model(trial / (dev + ".glb"))
    d = grade.read(grade.DATA / dev / "dossier.json")
    scope = {p["id"]: p for p in d["top_panel"]["controls"]}
    records = {}
    for k, c in controls.items():
        if before.count[k] != 1 or after.count[k] != 1:
            raise ValueError(f"non-unique datum {dev} {k}")
        a = extents(before, k, k)
        b = extents(after, k, k)
        pos = float(np.linalg.norm(before.origins[k] - after.origins[k]))
        p = scope[k]
        # The optical band or external seat can be wider than the hand grip.
        envelope = c["target"]
        if isinstance(p.get("lit_ring"), dict):
            envelope = max(envelope, p["lit_ring"].get("outer_dia", 0))
        if dev == "ddj-flx10" and p.get("ring_dia"):
            envelope = max(envelope, p["ring_dia"])
        # Prime 2 has a separate outer bezel. Prime Go has a dark lip
        # outside its light pipe. Both widths are recorded in the dossier.
        if dev == "prime-2" and k == "mixer.browse":
            envelope = 27.4
        if dev == "prime-go-plus" and k == "browse.encoder":
            envelope = 26.1
        # Compare the measured skirt/knurl independently of a separate
        # fixed liner. A wide liner cannot hide an undersized shoulder.
        seats = {
            name: extents(after, k, name)["w"]
            for name in after.children[k]
            if name.startswith(("Circular collar", "Opening liner"))
        }
        body = max(
            (
                extents(after, k, name)["w"]
                for name in after.children[k]
                if name not in seats and name in after.local
            ),
            default=b["w"],
        )
        shell = max(envelope, p.get("ring_dia") or 0, p.get("hole_dia") or 0) if seats else envelope
        records[k] = dict(
            sourceShoulderMm=c["target"],
            sourceWidthMm=envelope,
            oldWidthMm=a["w"],
            widthMm=body,
            overallWidthMm=b["w"],
            sourceOuterMm=shell,
            fixedSeatsMm=seats,
            oldHeightMm=a["height"],
            heightMm=b["height"],
            datumShiftMm=round(pos, 5),
            source=c["source"],
            observation=c["status"],
        )
        if pos > 0.01 or abs(a["height"] - b["height"]) > 0.2:
            raise ValueError(f"unexpected datum or height drift {dev} {k}")
    return dict(originalSha256=before.digest, trialSha256=after.digest, controls=records)


def summary(r):
    rows = list(r.values())

    def error(k):
        return [abs(row[k] - row["sourceWidthMm"]) for row in rows]

    a = error("oldWidthMm")
    b = error("widthMm")
    return dict(
        n=len(rows),
        outsideBefore=sum(e > 0.1 for e in a),
        outsideAfter=sum(e > 0.1 for e in b),
        separateSeats=sum(bool(r["fixedSeatsMm"]) for r in rows),
        outsideOverall=sum(abs(r["overallWidthMm"] - r["sourceOuterMm"]) > 0.1 for r in rows),
        observedEdges=sum(row["observation"] == "compatible" for row in rows),
        maxDatumMm=max(row["datumShiftMm"] for row in rows),
        maxHeightChangeMm=round(max(abs(row["heightMm"] - row["oldHeightMm"]) for row in rows), 3),
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ("baseline", "trial", "survey", "out"):
        p.add_argument("--" + k, type=Path, required=True)
    p.add_argument("ids", nargs="*")
    a = p.parse_args()
    s = grade.read(a.survey)
    devices = a.ids or [dev for dev in s if dev != "rane-performer"]
    out = {dev: compare(dev, s[dev]["controls"], a.baseline, a.trial) for dev in devices}
    details = {k: summary(v["controls"]) for k, v in out.items()}
    total = summary({(dev, k): r for dev, v in out.items() for k, r in v["controls"].items()})
    a.out.write_text(
        json.dumps(dict(total=total, scope=details, devices=out), indent=2, allow_nan=False) + "\n"
    )
    print(total)


if __name__ == "__main__":
    main()
