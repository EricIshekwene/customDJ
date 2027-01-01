"""Pioneer DDJ-SZ packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Starts from the finished DDJ-SZ2 packet. The DDJ-SZ's own line drawings (basic edition of its manual, pages 9 and 10) show the same case
and the same places for every shared control; what is different is measured on those drawings and on the maker's own DDJ-SZ pictures.
"""

import os, sys, json

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import tagged
from derive import Derived

ID = "pioneer-dj-ddj-sz"
P = Derived("pioneer-dj-ddj-sz2", ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT, sister="DDJ-SZ2")

# ==== 1. SOURCES
M, L = "manual/54d5b2bf-072d-44eb-96ea-fd9ea1fcc40a.pdf", "manual/rukovodstvo_polzovatelya_pioneer_ddj_sz.pdf"
P.source(
    "Z9",
    M,
    page=9,
    title="DDJ-SZ operating instructions, basic edition, p.9: line drawings of the whole unit and of the left deck",
    tag="drw",
    tol=0.1,
)
P.source(
    "Z10", M, page=10, title="DDJ-SZ operating instructions, basic edition, p.10: line drawing of the mixer", tag="drw", tol=0.1
)
P.source("Z15", L, page=15, title="DDJ-SZ operating instructions p.15: specifications")
P.source("ZSM", "service/DDJ-SZ.pdf", title="DDJ-SZ service parts list with exploded views", kind="manual")
B = "photo/bonedo_Pioneer_DDJ-SZ_"
for k, f, t in (
    ("ZTOP", "photo/digitaldjtips_Main-image.png", "Maker picture of the DDJ-SZ, straight from above, 2936 px"),
    ("ZTOP2", "photo/pioneerdj_ddj-sz_1.png", "Maker picture of the DDJ-SZ, straight from above, 5740 px, with an award badge"),
    ("ZLEFT", "photo/pioneerdj_ddj-sz_2.png", "Maker photo of the DDJ-SZ, lit, from the front left"),
    ("ZRIGHT", "photo/pioneerdj_ddj-sz_5.webp", "Maker photo of the DDJ-SZ, lit, from the front right"),
    ("ZFRONT", "photo/pioneerdj_ddj-sz_3.png", "Maker photo of the DDJ-SZ, front"),
    ("ZREAR", "photo/pioneerdj_ddj-sz_4.png", "Maker picture of the DDJ-SZ, straight from the rear"),
    ("ZJOG", "photo/digitaldjtips_Jogwheel.png", "Maker picture of the DDJ-SZ: left jog and the GRID keys"),
    ("ZR_REAR", B + "3_Backpanel-2048x1205.jpg", "Real unit, test photo: rear"),
    ("ZR_REAR1", B + "5_BP_Closeup1-2048x1204.jpg", "Real unit, test photo: rear, inputs and mains side"),
    ("ZR_REAR2", B + "6_BP_Closeup2-2048x1205.jpg", "Real unit, test photo: rear, output side"),
    ("ZR_FADER", B + "7_Fader-2048x1205.jpg", "Real unit, test photo: channel faders and colour knobs"),
    ("ZR_XF", B + "8_Crossfader-2048x1205.jpg", "Real unit, test photo: crossfader"),
    ("ZR_XF2", "photo/djworx_pioneer-dj-ddj-sz-review-8.jpg", "Real unit, test photo: crossfader from the front"),
    ("ZR_METER", B + "23_Master_LED_Meter-2048x1205.jpg", "Real unit, test photo: master meter and GRID keys"),
    ("ZR_TEMPO", B + "24_Pitch_Fader_mit_LED-2048x1205.jpg", "Real unit, test photo: tempo slider"),
    ("ZR_OSC", B + "22_Master_OSC_und_Color_FX_-2048x1205.jpg", "Real unit, test photo: oscillator keys and deck keys"),
    ("ZR_DECK", B + "10_Deckswitch-2048x1205.jpg", "Real unit, test photo: deck keys and jog edge"),
    ("ZR_FRONT", B + "2_Front-2048x1205.jpg", "Real unit, test photo: from the front"),
    ("ZR_TOP", B + "9a_Deck.jpg", "Real unit, test photo: from above, not lit"),
):
    P.source(k, f, title=t, tag="photo", tol=0.3)
f2 = lambda v: round(float(v), 2)
DX = 558.0

# ==== 2. WHAT IT IS
P.identity = dict(
    brand="Pioneer",
    model="DDJ-SZ",
    maker="Pioneer Corporation (now AlphaTheta)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=pub(2014, "Z9", "announced in January 2014; the manual file is of 2014"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-SZ", "gold DDJ-SZ-N"],
)
P.W, P.D = drw(870.0, "Z9", "case edge to case edge in its own drawing, set to the published width", 0.1), drw(
    410.0, "Z9", "case in its own drawing, 870 wide; the same on page 10", 0.1
)
P.bodyd["published"] = tagged(
    dict(
        width_mm=pub(870, "Z15"),
        depth_mm=pub(419.5, "Z15", "includes 3.6 mm of rear sockets and 5.3 mm of the front knob"),
        height_mm=pub(98.4, "Z15", "desk to the top of the knob pointers"),
        weight_kg=pub(10.4, "Z15"),
    )
)
P.bodyd["measured"].update(tagged(dict(top_face_width_mm=P.W, top_face_depth_mm=P.D)))
P.specs = dict(P.specs, weight_kg=10.4)
P.check("case depth against the DDJ-SZ2, both from their own drawings", P.D, 409.94, "Z9", 0.1)
P.check("overall height, desk to knob pointer", 98.43, 98.4, "Z15", 0.5)
P.check("depth with the rear sockets and the front knob", 410.0 + 3.6 + 5.3, 419.5, "Z15", 0.3)

# ==== 3. PIECES THAT LOOK DIFFERENT
BLACK = "#19191a"
P.relook(
    "tempo_cap",
    BLACK,
    "satin black, white line",
    "plastic (est)",
    cap=dict(color=BLACK, finish="satin black"),
    see=[("ZR_TEMPO", "black cap"), ("ZTOP", "plan")],
)
P.relook(
    "fader_cap",
    BLACK,
    "satin black, white line over the top and down both ends",
    "plastic; white insert",
    cap=dict(color=BLACK, finish="satin black"),
    see=[("ZR_FADER", "four black caps"), ("ZR_XF", "crossfader cap"), ("ZR_XF2", "two halves and the white insert")],
)
P.relook(
    "knob_browse",
    "#1c1c1d",
    "gloss black, ribbed side, spun dark top, no bar",
    "plastic (est)",
    look=dict(style="encoder fluted", cap_color="#2b2b2c", body_color="#1c1c1d"),
    see=[("ZRIGHT", "black dial"), ("ZTOP", "from above")],
)
P.relook("key_lock", light="#ff2a1f", see=[("ZRIGHT", "lit red"), ("ZR_TEMPO", "not lit")])
P.relook(
    "key_mode",
    light="#2aa9ff",
    see=[("ZRIGHT", "lit blue"), ("ZTOP", "plan")],
    detail=[
        "On the maker's two lit photos all four keys shine blue; the straight picture shows HOT CUE white, ROLL turquoise, SLICER red and SAMPLER violet.",
        "When off, the sides and the edge are milky white, the lettering light grey.",
    ],
)
P.relook(
    "rca",
    finish="bright silver barrel",
    material="plated barrel, plastic insert",
    build=["Silver barrel, coloured ring, dark hole."],
    see=[("ZREAR", "silver, white and red"), ("ZR_REAR1", "real")],
)
for part, *refs in (
    ("meter", ("ZR_METER", "lit and not lit"), ("Z10", "window and bars")),
    ("key_osc", ("ZR_OSC", "lit")),
    ("jog_rim", ("ZR_DECK", "hollows"), ("ZJOG", "from above")),
    ("key_deck", ("ZR_DECK", "not lit")),
    ("upper_case", ("ZLEFT", "whole unit"), ("ZRIGHT", "whole unit")),
    ("pad", ("ZRIGHT", "lit")),
    ("front_sheet", ("ZFRONT", "print")),
    ("rear_sheet", ("ZREAR", "print"), ("ZR_REAR", "real")),
):
    P.see(part, *refs)

# ==== 4. CONTROLS THAT ARE NOT THERE, AND THE TWO GRID KEYS
TD = P.drawing("work/deck.json", "Z9")
g = P.parts["key_loop"]
for s in ("deck_left", "deck_right"):
    P.drop(f"{s}.key_up", f"{s}.key_down", f"{s}.quantize", f"{s}.flip_rec", f"{s}.flip_start", f"{s}.flip_slot")
o, k, q = TD["F29"], TD["F31"], TD["F32"]
RED, WHT, INK, TAGC, GRY = "#ff2a1f", "#f4f4f4", "#161615", "#b0b0b0", "#9a9a9a"
P.part(
    "key_grid",
    "GRID ADJUST and GRID SLIDE key",
    "button",
    dict(w=k.w, d=k.h, h=g["size"]["h"], corner_r=est(0.6, "read by eye", 0.3)),
    dims=dict(opening_w=o.w, opening_d=o.h, top_bevel=g["dims"]["top_bevel"], print_w=q.w, print_d=q.h),
    look=dict(type="button", style="framed", hole=dict(w=f2(o.w), d=f2(o.h)), light=RED),
    material="clear plastic, printed top",
    colour="black top",
    finish="gloss black print on a clear moulding",
    light=dict(colour=RED, where="sides, edge and the bar in the middle"),
    motion=dict(g["motion"]),
    refs=[("Z9", "plan"), ("ZR_METER", "real, not lit"), ("ZJOG", "lit"), ("ZRIGHT", "lit")],
    detail=[
        "When off, the sides and the edge are milky white, the bar light grey.",
        "Height as the other lit keys of the same deck.",
    ],
    build=["Rounded box with a small bevel.", "Opening 0.4 mm larger all round."],
)
for s, dx in (("deck_left", 0), ("deck_right", DX)):
    for n, fid, nm, lab, sub, ref in (
        ("grid_adjust", "F29", "Grid adjust", "ADJUST", "SET", 27),
        ("grid_slide", "F42", "Grid slide", "SLIDE", "CLEAR", 26),
    ):
        P.put(
            "key_grid",
            f"{s}.{n}",
            (TD[fid].x + dx, TD[fid].y),
            s,
            nm,
            cap_text="—",
            label=lab,
            sublabel=sub,
            group_label="GRID",
            manual_ref=f"deck {ref}",
        )
for a, b, nm in (
    ("osc_noise", "NOISE", None),
    ("osc_drop", "CYMBAL", "Oscillator: cymbal"),
    ("osc_laser", "SIREN", "Oscillator: siren"),
    ("osc_siren", "HORN", "Oscillator: horn"),
):
    if nm:
        P.change(f"mixer.{a}", name=nm, cap_text=b)
for s in ("deck_left", "deck_right"):
    P.change(f"{s}.censor", label=None, cap_text="CENSOR", cap_icon=None)
    P.change(f"{s}.mode_sampler", sublabel="VELOCITY SAMPLER")
# screws that sit elsewhere on the deck plates
for side, dx in (("left", 0), ("right", DX)):
    for n in [i["id"] for i in P.items if i["id"].startswith(f"screw_{side}_")]:
        x, y = (float(P.item(n)[c]) for c in "xy")
        x -= dx
        for (a, b), (c, d) in (((118.42, 296.83), (73.95, 281.0)), ((193.43, 296.87), (238.0, 281.0))):
            if abs(x - a) < 1.5 and abs(y - b) < 1.5:
                P.move(n, photo(c + dx, "ZTOP", "screw head", 0.3), photo(d, "ZTOP", "screw head", 0.3))
                P.item(n)["note"] = "beside the end of the REV or FWD arrow; the DDJ-SZ2 has it nearer the pads"

# ==== 5. PRINT
GONE = {
    "KEY",
    "UP",
    "DOWN",
    "QUANTIZE",
    "CENSOR",
    "FLIP",
    "REC",
    "START",
    "SLOT",
    "SAVE",
    "ON/OFF",
    "BEATS",
    "PITCH PLAY",
    "— SAVED FLIP",
    "— VELOCITY SAMPLER",
    "— 4 BEAT",
    "▲",
    "▼",
    "●",
    "REV",
    "FWD",
}
inside = lambda f, b: f["rect"][0] >= b[0] and f["rect"][2] <= b[2] and f["rect"][1] >= b[1] and f["rect"][3] <= b[3]
for dx in (0, DX):
    m = lambda b: [b[0] + dx, b[1], b[2] + dx, b[3]]
    for z in (
        (17, 93, 39.6, 146),
        (46, 92, 60.5, 113.5),
        (19, 56, 37.5, 60),
        (26, 64.5, 31, 70),
        (61.5, 276, 81, 280),
        (84.5, 278, 111.5, 294.5),
        (201, 278, 227.5, 294.5),
        (88, 324.4, 110, 327.5),
        (197, 319.8, 228, 327.5),
        (231.5, 274, 261.5, 306),
        (231.5, 321.5, 246, 326),
        (257.5, 327.3, 287, 330.8),
        (254.5, 347, 268, 349.6),
        (236.5, 288, 257, 292),
    ):
        P.drop_prints(lambda f: inside(f, m(z)), "top")
    word = lambda t, b, c=WHT, src="Z9", **k: P.text(t, [f2(v) for v in m(b)], src=src, color=c, **k)
    tagbox = lambda b: P.print(
        "printed_box",
        [f2(v) for v in m(b)],
        "Z9",
        color=TAGC,
        corner_r=0.15,
        note="filled field, dark letters on it: second use of the key with SHIFT",
    )
    P.print(
        "printed_frame",
        [f2(v) for v in m((17.53, 96.74, 39.13, 145.6))],
        "Z9",
        line_mm=0.3,
        corner_r=1.0,
        color=TAGC,
        title="GRID",
        title_gap=[f2(21.9 + dx), 96.6, f2(34.7 + dx), 96.9],
        note="thin grey frame, open at the word GRID",
    )
    word("GRID", (24.18, 95.63, 32.44, 98.24))
    word("ADJUST", (21.78, 102.83, 35.26, 105.44))
    word("SLIDE", (23.52, 124.83, 33.2, 127.44))
    tagbox((21.22, 117.03, 35.22, 120.03))
    word("SET", (25.69, 117.47, 30.97, 119.58), INK)
    tagbox((21.33, 139.03, 35.33, 142.03))
    word("CLEAR", (23.78, 139.47, 32.88, 141.58), INK)
    for y in (111.2, 133.2):
        P.print(
            "printed_line",
            [f2(v) for v in m((25.83, y - 0.5, 30.83, y + 0.5))],
            "Z9",
            points=[[f2(26.33 + dx), y], [f2(30.33 + dx), y]],
            line_mm=1.0,
            color=RED,
            level=1.5,
            note="bar with round ends on the key",
        )
    word("CENSOR", (23.39 - 0.6, 66.31, 33.27, 68.69), RED, level=1.5, note="on the key")
    for fid, w_ in (("F89", "to the right"), ("F95", "to the left")):
        e = TD[fid]
        P.print(
            "printed_icon",
            [f2(v) for v in m((e.x0, e.y0, e.x1, e.y1))],
            "Z9",
            icon=f"arrow bent round the jog wheel, its point {w_}",
            outlines=[[[f2(x + dx), f2(y)] for x, y in e.pts]],
            color=WHT,
        )
    P.print(
        "printed_line",
        [f2(v) for v in m((81.98, 283.1, 84.19, 283.55))],
        "Z9",
        points=[[f2(81.98 + dx), 283.34], [f2(84.19 + dx), 283.34]],
        line_mm=0.4,
        color=WHT,
    )
    word("REV", (79.64, 285.6, 86.34, 288.08))
    word("+", (227.72, 282.01, 230.14, 284.43))
    word("FWD", (225.33, 285.6, 232.98, 288.08))
    word("— QUANTIZE", (90.63, 325.21, 107.57, 327.43), "#d8d8d8", note="long dash: hold the key")
    P.print(
        "printed_box",
        [f2(v) for v in m((197.5, 320.1, 227.12, 323.34))],
        "Z9",
        color=TAGC,
        corner_r=0.1,
        note="filled field, dark letters on it: second use of the key with SHIFT",
    )
    word("VELOCITY SAMPLER", (201.44, 320.49, 223.05, 322.61), INK)
for f in P.prints["top"]:
    if f.get("color") == "#91b7fe":
        f["color"] = RED
    if f.get("text") == "CUE LOOP":
        pass
# meters
NUM = {"15": None, "12": "9", "9": "5", "6": "2", "0": "0", "-6": "-2", "-12": "-4", "-18": "-7", "-24": "-10", "-30": "-15"}
YS = {
    "9": (96.02, 98.04),
    "5": (103.75, 105.74),
    "2": (111.41, 113.40),
    "0": (119.11, 121.14),
    "-2": (126.81, 128.80),
    "-4": (134.55, 136.50),
    "-7": (142.25, 144.20),
    "-10": (149.91, 151.94),
    "-15": (157.65, 159.64),
}
P.drop_prints(
    lambda f: f.get("text")
    and str(f["text"]).replace("− ", "-") in NUM
    and 86 < f["rect"][1] < 160
    and (
        540 < (f["rect"][0] + f["rect"][2]) / 2 < 544
        or any(355 + o < (f["rect"][0] + f["rect"][2]) / 2 < 359.5 + o for o in (0, 43.0, 85.97, 128.98))
    ),
    "top",
)
WX = {
    "9": (356.33, 357.70),
    "5": (356.37, 357.72),
    "2": (356.36, 357.69),
    "0": (356.32, 357.68),
    "-2": (355.54, 358.57),
    "-4": (355.54, 358.60),
    "-7": (355.54, 358.66),
    "-10": (355.54, 359.55),
    "-15": (355.54, 359.49),
}
MX = {
    "9": (541.83, 543.19),
    "5": (541.87, 543.22),
    "2": (541.86, 543.19),
    "0": (541.83, 543.17),
    "-2": (539.64, 543.27),
    "-4": (539.64, 543.30),
    "-7": (539.64, 543.36),
    "-10": (539.27, 544.04),
    "-15": (539.27, 544.04),
}
for o in (0, 43.0, 85.99, 128.99):
    P.text("OVER", [f2(355.4 + o), 83.1, f2(363.0 + o), 85.3], src="ZTOP", color="#a8302c")
    for t, (a, b) in WX.items():
        P.text(t, [f2(a + o), YS[t][0], f2(b + o), YS[t][1]], src="Z10", color=WHT)
P.text("OVER", [538.74, 88.25, 546.08, 90.34], src="Z10", color="#c0302f")
for t, (a, b) in MX.items():
    P.text(t.replace("-", "− "), [a, YS[t][0], b, YS[t][1]], src="Z10", color=WHT)
# oscillator keys, corner words, names
P.drop_prints(lambda f: f.get("text") in ("DROP", "LASER", "SIREN"), "top")
P.drop_prints(lambda f: f.get("text") == "MIC" and f["rect"][1] > 200, "top")
for t, b in (
    ("CYMBAL", (547.3, 247.12, 557.1, 249.46)),
    ("SIREN", (528.43, 265.84, 537.18, 268.16)),
    ("HORN", (547.92, 265.84, 556.48, 268.16)),
):
    P.text(t, list(b), src="Z10", color=RED, level=1.5, note="on the key")
P.drop_prints(
    lambda f: f["kind"] == "brand_mark"
    and f["rect"][0] > 300
    and f["rect"][2] < 565
    and (f["rect"][1] < 30 or f["rect"][1] > 370),
    "top",
)
P.brand([403.7, 14.3, 466.0, 24.9], "ZTOP", "maker logo, white, in the middle of the rear edge of the mixer")
P.brand([375.06, 375.18, 404.6, 378.05], "Z10", "trade mark of the crossfader in plain capitals")
P.brand(
    [526.5, 390.2, 558.2, 396.0], "ZTOP", "product name in white letters 5.4 mm high: write the neutral name of your model here"
)
# front
P.drop_prints(lambda f: f["kind"] == "brand_mark" and f["rect"][0] > 400, "front")
P.brand(
    [464.8, 47.3, 488.9, 51.9],
    "ZFRONT",
    "product name in white letters 4.6 mm high: write the neutral name of your model here",
    face="front",
)
P.brand([631.8, 37.1, 797.0, 61.8], "ZFRONT", "maker logo, large", face="front")
# rear: x as on the top, z above the desk
P.drop_prints(
    lambda f: f.get("text") in ("MASTER 1", "MASTER 2", "BOOTH")
    or f.get("text") == "TRS"
    and f["rect"][0] < 300
    or f.get("note") == "between MIC 2 and TRS"
    or f["kind"] == "brand_mark",
    "rear",
)
rz = lambda a, y0, b, y1: [f2(870 - b), f2(98.45 - y1), f2(870 - a), f2(98.45 - y0)]
RW = lambda t, b, c=WHT: P.text(t, rz(*b), src="ZREAR", face="rear", color=c)
P.brand([752.2, 46.6, 842.2, 60.9], "ZREAR", "maker logo", face="rear")
for t, b in (
    ("MASTER OUT1", (173.9, 45.7, 200.8, 48.7)),
    ("MASTER OUT2", (227.5, 45.7, 254.6, 48.7)),
    ("BOOTH OUT", (268.5, 45.7, 291.0, 48.7)),
):
    RW(t, b, INK)
P.print(
    "printed_line",
    [258.9, 39.35, 259.3, 50.1],
    "ZREAR",
    face="rear",
    points=[[259.1, 39.35], [259.1, 50.1]],
    line_mm=0.4,
    color="#b0b0b0",
    note="from the words MIC 2 down to the socket",
)
P.print(
    "printed_frame", rz(762.1, 32.3, 799.8, 50.9), "ZREAR", face="rear", line_mm=0.45, corner_r=0.2, color=WHT, note="rating box"
)
P.brand(rz(770.5, 33.6, 793.0, 37.3), "ZREAR", "small maker logo in the rating box", face="rear")
RW("DJ CONTROLLER", (764.7, 38.8, 788.7, 40.8))
RW("CONTRÔLEUR POUR DJ", (764.7, 44.7, 797.9, 46.8))
P.brand(rz(764.7, 41.3, 785.8, 43.3), "ZREAR", "line with the product name", face="rear")
P.brand(rz(764.7, 47.5, 787.8, 49.5), "ZREAR", "line with the product name", face="rear")
P.brand(rz(709.2, 71.7, 751.3, 76.5), "ZREAR", "two small lines that name the maker and the country of design", face="rear")

# ==== 6. CAMERAS, PROOF AND WORDS
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("ZTOP", "work/flat.json", "every control of the packet laid on the maker's straight picture of the DDJ-SZ")
for k, f in (("ZLEFT", "cam-left"), ("ZRIGHT", "cam-right")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "No picture of the bottom was found; the parts drawing shows five thin oblong feet, taken from the DDJ-SZ2.",
    "No straight left or right end picture was found; the maker's two angled photos show both ends with a large maker logo.",
    "Heights of knobs, keys, caps and sockets come from the DDJ-SZ2 drawings: the DDJ-SZ manual only has drawings from above. The published height is the same (98.4 mm).",
    "Real units carry further approval labels on the rear wall beside the mains inlet and above the outputs; they differ from country to country and are not drawn.",
]
P.brief = dict(
    summary="Large four-channel club controller: three brushed black aluminium plates in a black case, two 202 mm silver jog wheels with finger hollows and a round display, sixteen lit pads, black fader caps with a white line and silver colour knobs.",
    start_from="The DDJ-SZ2 packet: the same case, plates, jogs, knobs, pads and sockets. Different: GRID keys in place of KEY UP/DOWN, no FLIP, SLOT or QUANTIZE keys, black fader and tempo caps, black browse dial, silver RCA sockets, other meter scale and other words.",
    new_shapes=[
        "Jog rim with 24 hollows that end in a crescent-shaped roof (as DDJ-SZ2).",
        "Two-part black fader cap with a white insert.",
        "Saddle-shaped black tempo cap in a sunk well.",
    ],
)
P.play = [
    "PLAY/PAUSE, CUE, SYNC: transport.",
    "Jog: scratch on the plate, nudge on the rim; JOG FEELING sets how heavy it turns, STOP TIME how fast the record stops.",
    "NEEDLE SEARCH: touch to jump in the track.",
    "GRID ADJUST and SLIDE with the jog: stretch or move the beat grid.",
    "HOT CUE, ROLL, SLICER, SAMPLER choose what the eight pads do; hold HOT CUE for quantize.",
    "AUTO LOOP, 1/2X, 2X, IN, OUT: loops. PARAMETER: options of the pad mode.",
    "KEY LOCK keeps the key when the tempo changes.",
    "DECK 1/3 and 2/4: which deck this side controls.",
    "FX 1 to 3 with ON, BEATS with TAP: effects of the software.",
    "Mixer per channel: input switch, FX 1/2, TRIM, HI, MID, LOW, COLOR, CUE, fader, crossfader assign.",
    "SOUND COLOR FX: ECHO, JET, PITCH, FILTER on the COLOR knobs. OSCILLATOR: NOISE, CYMBAL, SIREN, HORN.",
]
from quick import sockets

sockets(P, barrel=2.2)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
