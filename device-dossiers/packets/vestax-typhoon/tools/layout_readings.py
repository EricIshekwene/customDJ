"""Vestax Typhoon: turns the edge readings of the straight-on picture into work/layout.json for packet.py (P.drawing).

    python3 tools/layout_readings.py

Key tops, jogs and lamps come from pic.py snap (work/top.json, medians of 0.02 to 0.1 mm); its outlines of the openings mixed several
edges, so openings, slots, caps, meter bars and rings were read again from edge profiles averaged over 2 to 30 mm of the same picture.
Every rect is x0, x1, y0, y1 in mm, origin at the rear-left corner of the frame, y toward the player."""

import json, os

RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), "vestax-typhoon")
S = {f["id"]: f for f in json.load(open(f"{RAW}/work/top.json"))["features"]}
F = []


def rect(id, x0, x1, y0, y1, r=None):
    F.append(
        dict(
            id=id,
            kind="rect",
            x0=x0,
            x1=x1,
            y0=y0,
            y1=y1,
            x=(x0 + x1) / 2,
            y=(y0 + y1) / 2,
            w=x1 - x0,
            h=y1 - y0,
            **({"corner_r": r} if r else {}),
        )
    )


def circle(id, x, y, dia):
    F.append(
        dict(
            id=id, kind="circle", x=x, y=y, w=dia, h=dia, dia=dia, x0=x - dia / 2, x1=x + dia / 2, y0=y - dia / 2, y1=y + dia / 2
        )
    )


for k, f in S.items():
    if k.endswith("_open") or k == "shift":
        continue
    F.append({a: f[a] for a in ("id", "kind", "x", "y", "w", "h", "x0", "x1", "y0", "y1", "dia") if a in f})
rect("shift", 168.88, 184.88, 72.5, 78.62, 1.2)
# cross key: the two bars and the outline
rect("cross_h", 164.38, 189.5, 43.97, 51.13, 1.1)
rect("cross_v", 173.55, 180.57, 34.88, 60.13, 1.1)
# light outer line of the edge round the openings (the edge is 0.4 mm wide)
for id, x0, x1, y0, y1 in (
    ("open_16", 61.55, 79.15, 39.1, 46.85),
    ("open_8", 12.3, 22.0, 72.3, 80.05),
    ("open_14", 24.15, 40.0, 72.3, 80.05),
    ("open_20", 144.35, 165.85, 90.0, 101.88),
    ("open_24", 22.93, 48.95, 210.85, 226.83),
    ("open_cue", 56.65, 78.35, 212.75, 224.8),
    ("open_cross", 163.55, 190.3, 34.1, 60.95),
):
    rect(id, x0, x1, y0, y1)
circle("open_fx", 144.95, 20.36, 10.3)
# slots (inner edges)
for id, x0, x1, y0, y1 in (
    ("slot_low_l", 91.53, 95.03, 39.7, 80.85),
    ("slot_mid_l", 107.46, 111.01, 39.7, 80.85),
    ("slot_high_l", 123.38, 127.05, 39.7, 80.85),
    ("slot_gain_l", 143.36, 146.91, 39.7, 80.85),
    ("slot_gain_r", 207.09, 210.72, 39.7, 80.85),
    ("slot_low_r", 226.85, 230.6, 39.7, 80.85),
    ("slot_mid_r", 242.84, 246.55, 39.7, 80.85),
    ("slot_high_r", 258.87, 262.51, 39.7, 80.85),
    ("slot_tempo_l", 30.25, 33.85, 8.86, 65.98),
    ("slot_tempo_r", 320.2, 323.9, 8.86, 65.98),
    ("slot_ch_l", 154.41, 158.56, 118.0, 189.9),
    ("slot_ch_r", 195.34, 199.43, 118.0, 189.9),
    ("slot_cross", 148.4, 205.4, 217.84, 221.94),
):
    rect(id, x0, x1, y0, y1, (y1 - y0) / 2 if y1 - y0 < 5 else (x1 - x0) / 2)
# caps seen from above
rect("cap_tempo_l", 24.0, 39.5, 29.2, 45.5)
rect("cap_eq", 103.6, 113.9, 56.6, 62.6)
rect("cap_ch_l", 146.8, 165.6, 150.1, 157.9)
rect("cap_cross", 173.2, 180.9, 210.5, 229.7)
# knob openings (fit of the light ring, rms 0.07 to 0.11 mm)
for id, x, y in (("knob_fx1", 93.03, 19.58), ("knob_fx2", 120.52, 19.59), ("knob_out", 283.64, 19.42)):
    circle(id, x, y, 14.19)
# output meter: seven bars in two rows
for i in range(7):
    rect(f"seg_l{i + 1}", 226.43 + 6.005 * i, 230.78 + 6.005 * i, 14.95, 16.3)
    rect(f"seg_r{i + 1}", 226.45 + 6.005 * i, 230.8 + 6.005 * i, 20.93, 22.28)
# frame and plates
rect("frame", 0.0, 354.0, 0.0, 242.08, 15.4)
rect("window_up", 2.8, 351.2, 2.54, 83.74, 12.55)
rect("window_low", 2.8, 351.2, 86.15, 239.31, 12.55)
rect("plate_up", 3.4, 350.6, 3.38, 83.3, 11.9)
rect("plate_low", 3.4, 350.6, 87.01, 238.6, 11.9)
rect("field_shift", 166.21, 186.93, 67.93, 79.57, 1.4)
rect("field_play_l", 23.51, 48.28, 228.37, 232.06)
rect("field_play_r", 249.58, 274.26, 228.33, 232.02)
rect("field_cue_l", 57.22, 77.82, 226.23, 229.92)
rect("field_cup_l", 83.3, 103.87, 226.23, 229.92)
rect("field_cue_r", 283.23, 303.85, 226.2, 229.9)
rect("field_cup_r", 309.3, 329.95, 226.2, 229.9)
for f in F:
    for k, v in f.items():
        if isinstance(v, float):
            f[k] = round(v, 3)
json.dump(
    dict(picture="sera_vestex-typhoon-top-down-flat-xl.jpg", face="top", body_mm=354.0, features=F),
    open(f"{RAW}/work/layout.json", "w"),
    indent=0,
)
print(len(F), "shapes ->", f"{RAW}/work/layout.json")
