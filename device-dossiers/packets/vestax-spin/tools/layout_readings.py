"""Vestax Spin: edge readings of the maker's straight-on picture (3,932 px, 10.88 px per mm) -> work/layout.json for packet.py (P.drawing).

    /home/user/envs/measure/bin/python tools/layout_readings.py

Every rect is x0, x1, y0, y1 in mm; origin = rear-left corner of the white frame, y toward the player. Each value is the place where the
brightness, averaged along the edge, crosses the middle between its two sides. The printing of the upper sheet lies 0.04 degrees turned in the
picture (left keys 0.2 mm nearer to the rear than their mates on the right); that turn is taken out here: y - 0.0013 * (x - 177) for y < 84.
"""

import json, os

RAW = os.environ.get("RAW", "/home/user/raw/vestax-spin")
F = []
turn = lambda x, y: y - (0.0013 * (x - 177) if y < 84 else 0)


def rect(id, x0, x1, y0, y1, r=None, flat=False):
    if not flat:
        c = (x0 + x1) / 2
        y0, y1 = turn(c, y0), turn(c, y1)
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
    y = turn(x, y)
    F.append(
        dict(
            id=id, kind="circle", x=x, y=y, w=dia, h=dia, dia=dia, x0=x - dia / 2, x1=x + dia / 2, y0=y - dia / 2, y1=y + dia / 2
        )
    )


# keys: upper edge of the key; o_ = the opening in the sheet, measured at the outer end of the dark line
KEYS = dict(
    nudge_minus_l=(13.10, 20.97, 72.90, 78.71, 12.43, 21.65, 72.32, 79.47),
    sync_l=(24.92, 38.78, 72.97, 78.79, 24.17, 39.45, 72.39, 79.49),
    nudge_plus_l=(42.65, 50.46, 73.03, 78.81, 41.90, 51.20, 72.40, 79.58),
    auto_l=(62.18, 78.17, 39.87, 45.83, 61.44, 78.67, 39.28, 46.41),
    inout_l=(62.12, 77.98, 55.81, 61.68, 61.43, 78.63, 55.27, 62.38),
    fx_l=(62.15, 78.01, 72.27, 78.08, 61.45, 78.64, 71.74, 78.76),
    automix=(168.78, 184.72, 16.37, 22.35, 168.14, 185.23, 15.98, 22.99),
    shift=(168.79, 184.63, 72.37, 78.24, 168.23, 185.26, 71.93, 78.78),
    auto_r=(275.43, 291.49, 40.10, 46.06, 274.80, 291.92, 39.59, 46.68),
    inout_r=(275.36, 291.32, 55.93, 61.89, 274.81, 291.94, 55.54, 62.58),
    fx_r=(275.47, 291.43, 72.47, 78.43, 274.78, 291.93, 72.00, 78.95),
    nudge_minus_r=(302.99, 311.03, 73.22, 79.14, 302.35, 311.35, 72.74, 79.74),
    sync_r=(314.81, 328.90, 73.30, 79.21, 314.12, 329.13, 72.76, 79.75),
    nudge_plus_r=(332.59, 340.66, 73.31, 79.22, 331.95, 340.89, 72.77, 79.76),
    scratch_l=(118.96, 138.79, 90.63, 100.31, 118.35, 139.49, 90.17, 101.17),
    cue_l=(144.97, 164.81, 90.62, 100.39, 144.33, 165.47, 90.14, 101.15),
    cue_r=(188.92, 208.74, 90.62, 100.36, 188.27, 209.39, 90.13, 101.14),
    scratch_r=(214.94, 234.79, 90.67, 100.39, 214.21, 235.35, 90.13, 101.17),
    play_l=(24.11, 47.98, 211.26, 225.12, 23.48, 48.70, 210.67, 225.73),
    set_l=(57.64, 77.57, 213.18, 223.02, 56.94, 78.18, 212.62, 223.65),
    jump_l=(83.70, 103.61, 213.13, 223.01, 82.97, 104.11, 212.60, 223.62),
    play_r=(250.05, 273.89, 211.11, 224.87, 249.33, 274.41, 210.58, 225.55),
    set_r=(283.48, 303.37, 213.14, 222.93, 282.81, 303.96, 212.56, 223.51),
    jump_r=(309.37, 329.34, 213.06, 222.99, 308.81, 329.92, 212.57, 223.50),
)
for k, v in KEYS.items():
    rect(k, *v[:4])
    rect("o_" + k, *v[4:])
circle("mic_onoff", 144.8, 20.28, 8.62)
circle("rec", 208.77, 20.28, 8.63)
circle("o_round", 144.8, 20.26, 9.75)
circle("rec_dot", 208.88, 20.28, 4.95)
circle("status", 176.87, 95.66, 10.73)
circle("status_dot", 176.8, 95.62, 2.31)
# four-way key: bars, and the outline of the opening
rect("cross_h", 164.19, 189.08, 43.95, 50.84)
rect("cross_v", 173.2, 180.06, 34.98, 59.75)
rect("o_cross_h", 163.57, 189.73, 43.43, 51.56)
rect("o_cross_v", 172.58, 180.73, 34.3, 60.3)
# holes of the knobs (outer end of the dark ring, rms 0.03 to 0.05 mm)
circle("knob_micfx", 92.78, 19.48, 14.33)
circle("knob_micpitch", 120.3, 19.55, 14.33)
circle("knob_out", 283.42, 19.69, 14.33)
# slots, inner edges
for id, x0, x1, y0, y1 in (
    ("slot_speed_l", 30.38, 33.23, 9.35, 65.29),
    ("slot_speed_r", 320.27, 323.12, 9.79, 65.83),
    ("slot_low_l", 91.24, 94.29, 40.10, 79.99),
    ("slot_mid_l", 107.23, 110.27, 40.17, 80.01),
    ("slot_high_l", 123.19, 126.25, 40.20, 80.08),
    ("slot_gain_l", 143.17, 146.16, 39.94, 79.93),
    ("slot_gain_r", 207.14, 210.13, 40.29, 80.19),
    ("slot_low_r", 227.12, 230.12, 40.26, 80.14),
    ("slot_mid_r", 243.11, 246.11, 40.33, 80.16),
    ("slot_high_r", 259.10, 262.13, 40.27, 80.22),
    ("slot_ch_l", 154.97, 157.94, 118.04, 188.82),
    ("slot_ch_r", 195.89, 198.88, 118.01, 188.84),
    ("slot_cross", 148.92, 204.90, 217.85, 220.65),
):
    rect(id, x0, x1, y0, y1)
# level lamps and output meter
for s, x, ys in (("l", 154.38, (45.08, 52.58, 60.10, 67.61, 75.11)), ("r", 198.29, (45.14, 52.60, 60.15, 67.68, 75.17))):
    for i, y in enumerate(ys):
        circle(f"led_{s}{i}", x, y, 2.17)
for i in range(7):
    rect(f"seg_l{i + 1}", 226.37 + 6.002 * i, 230.55 + 6.002 * i, 15.20, 16.47)
    rect(f"seg_r{i + 1}", 226.34 + 6.002 * i, 230.52 + 6.002 * i, 21.16, 22.44)
# frame, windows, sheets, grey fields
rect("frame", 0.0, 354.0, 0.0, 241.55, 15.4, flat=True)
rect("sheet_up", 3.0, 350.6, 2.9, 83.0, 11.9, flat=True)
rect("sheet_low", 3.45, 350.6, 86.42, 237.9, 11.9, flat=True)
rect("field_shift", 166.6, 186.5, 67.96, 79.6, 1.4)
for s, d in (("l", 0.0), ("r", 226.0)):
    rect("field_play_" + s, 23.7 + d, 48.2 + d, 227.26, 230.9)
    rect("field_set_" + s, 57.2 + d, 77.65 + d, 225.15, 228.78)
    rect("field_jump_" + s, 83.2 + d, 103.65 + d, 225.15, 228.78)
for f in F:
    for k, v in f.items():
        if isinstance(v, float):
            f[k] = round(v, 3)
json.dump(
    dict(picture="audiofanzine_vestax-spin-95552.jpg", face="top", body_mm=354.0, features=F),
    open(f"{RAW}/work/layout.json", "w"),
    indent=0,
)
print(len(F), "shapes ->", f"{RAW}/work/layout.json")
