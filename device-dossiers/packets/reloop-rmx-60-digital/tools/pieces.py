# ---- 3. pieces -------------------------------------------------------------------------------------------------------------
BLACK, SOFT, GLOSS, PRINT, GREY, BLUE, AMBER = "#1b1b1c", "#121213", "#0a0a0b", "#e9e9e9", "#8a8b8d", "#6fbde0", "#f2a24a"
METER = ["#e8231c"] * 2 + ["#f5a51e"] * 2 + ["#9ad21c"] * 8  # from the rear: 2 red, 2 amber, 8 green (TP, PP, TH_TOP)
# places of the movable pieces on the maker's three photos, read through the solved cameras (work/moving.json)
FADER_Y = {1: 298.0, 2: 282.0, 3: 264.6, 4: 241.4}
XF_X, SLIDE, TRIM = 138.12, dict(half=2.0, talk=-0.5), dict(ch=0, xf=0)
DRAWN, SEEN = "size and place in the drawing", "real look"
NUM_PTS = lambda L: [[round(float(a), 2), round(float(b), 2)] for a, b in L]
pol = lambda a, q: (
    q * math.sin(math.radians(a)),
    -q * math.cos(math.radians(a)),
)  # angle from the rear edge, clockwise from above
CASE_W, CASE_D, CASE_H = X1 - X0, Y1 - Y0, H - PLATE - FOOT
SKIN = est(1.2, "usual sheet of a mixer case; no picture shows a cut edge", 0.4)

P.part(
    "case_shell",
    "Case: bottom with front and rear wall, bent from one sheet",
    "chassis",
    dict(w=CASE_W, d=CASE_D, h=CASE_H),
    look=dict(type="chassis"),
    dims=dict(sheet=SKIN, pocket_w=CASE_W - 2 * SKIN - 1.0, pocket_d=CASE_D - 2 * SKIN - 1.0, pocket_depth=CASE_H - SKIN),
    profile=dict(
        kind="extrude",
        pts=NUM_PTS(
            [
                (2.0, FOOT),
                (CASE_W - 2.0, FOOT),
                (CASE_W - 0.6, FOOT + 0.6),
                (CASE_W, FOOT + 2.0),
                (CASE_W, H - PLATE),
                (0, H - PLATE),
                (0, FOOT + 2.0),
                (0.6, FOOT + 0.6),
            ]
        ),
        c="drw",
        src="FRONT_D+REAR_D",
        tol=0.1,
        base="desk; x from the left end of the case",
    ),
    material="sheet steel, painted",
    colour=BLACK,
    finish="black, fine texture",
    detail=[
        "Front and rear wall are folded up from the bottom sheet and turn round all four corners as a flange that shows on the ends.",
        "The screws that hold the top plate's brackets sit at the bottom of round dishes pressed into the walls.",
    ],
    refs=[
        ("FRONT_D", "front outline"),
        ("REAR_D", "rear outline"),
        ("BA", "rear wall and its corners"),
        ("TH_R2", "front right corner: flange, seam, side panel"),
    ],
    build=[
        "Make a tray, 1.2 mm sheet, bends with 2 mm outside radius.",
        "Press the dishes, cut the socket openings and the notches at the upper edge.",
        "Print the front and the rear.",
    ],
    unknown=["thickness of the sheet", "inside"],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(corner_r=t(3.0, "corner", 0.2), edge_round=est(0.4, "a thin bright line runs along the edge in PP", 0.2)),
    material="metal plate, painted",
    colour="#1c1c1d",
    finish="black, fine texture, silk-screened",
    detail=[
        "Stands out 1.07 mm over the case at both ends.",
        "All openings have square edges; bare or light edges show round the AUX opening and the crossfader plate.",
    ],
    refs=[
        ("TOP", "outline, openings, printing"),
        ("TP", SEEN),
        ("PP", "edge and overhang at the front"),
        ("TH_R1", "edge, right end"),
    ],
    build=[
        "Cut the plate, 3 mm corner radius, break the edges by 0.4 mm.",
        "Cut one opening for every control.",
        "Print white, grey and light blue artwork.",
    ],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=f(18.95, "width"), h=FOOT),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve", rz=[[7.6, 0.0], [8.9, 0.35], [9.48, 1.85], [9.48, 6.24]], base="desk", c="drw", src="FRONT_D", tol=0.15
    ),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    refs=[("FRONT_D", "width, height, rounded lower edge"), ("REAR_D", "the same from behind"), ("TH_REAR", SEEN)],
    build=["Revolve the outline."],
    unknown=["the screw or pin in the middle"],
)


# ---- knobs: the same two knobs as on the RMX-44 BT, whose CAD drawing gives the side outlines; they fit the front view of this manual within 0.1 mm
def flutes(r0, r1, z0, z1, deep, wide, first=30, step=30, count=11):
    "round grooves that follow the cone of the knob; none under the pointer"
    q = (wide * wide / 4 + deep * deep) / (2 * deep)
    lean = (r0 - r1) / 16.64
    out = []
    for k in range(count):
        a = first + step * k
        x, y = pol(a, r0 - deep + q - lean * z0)
        ux, uy = pol(a, -lean)
        out.append(
            dict(cyl=[round(2 * q, 3), 19.0], at=[round(x, 3), round(y, 3), z0], axis=[round(ux, 4), round(uy, 4), 1.0], cut=True)
        )
    return out


SMALL = [[0.0, 0.5], [6.9, 0.5], [5.44, 17.14], [5.29, 17.42], [4.94, 17.6], [0.0, 17.6]]
BIG = [[0.0, 1.2], [8.5, 1.2], [8.5, 3.8], [7.53, 17.14], [7.38, 17.42], [7.04, 17.6], [0.0, 17.6]]


def small_knob(ring, line):
    return (
        [dict(rz=SMALL, colour=SOFT)]
        + flutes(6.9, 5.44, 1.16, 17.6, 0.5, 1.9)
        + [
            dict(rz=[[6.4, 0.05], [7.93, 0.05], [7.93, 0.16], [6.9, 0.55], [6.4, 0.55], [6.4, 0.05]], colour=ring),
            dict(
                pts=[
                    [-7.45, 0.3],
                    [-7.3, 0.6],
                    [-5.86, 17.2],
                    [-5.5, 17.85],
                    [-5.0, 18.1],
                    [-2.9, 18.1],
                    [-2.7, 17.9],
                    [-2.7, 17.2],
                    [-5.0, 17.2],
                    [-6.5, 0.3],
                ],
                d=1.5,
                turn=90,
                colour=line,
            ),
        ]
    )


def big_knob(ring, line):
    return (
        [dict(rz=BIG, colour=SOFT)]
        + flutes(8.5, 7.53, 5.1, 17.6, 1.0, 2.45)
        + [
            dict(rz=[[0.0, 0.0], [8.05, 0.0], [8.02, 1.2], [0.0, 1.2]], colour=GLOSS),
            dict(rz=[[8.0, 1.2], [9.5, 1.2], [9.46, 2.74], [8.55, 3.8], [8.0, 3.8], [8.0, 1.2]], colour=ring),
            dict(
                pts=[
                    [-9.4, 2.9],
                    [-8.75, 3.9],
                    [-7.98, 17.2],
                    [-7.6, 17.85],
                    [-7.1, 18.1],
                    [-5.1, 18.1],
                    [-4.9, 17.9],
                    [-4.9, 17.2],
                    [-7.0, 17.2],
                    [-8.0, 2.9],
                ],
                d=1.5,
                turn=90,
                colour=line,
            ),
        ]
    )


KNOB_REFS = [
    ("TOP", "plan"),
    ("FRONT_D", "side outline"),
    ("CAD44", "the same knob in the maker's CAD, true outline"),
    ("PP", SEEN),
    ("EQPIC", "from above, close"),
]


def knob_part(id, name, big, ring, line, where):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=c(17.0 if big else 13.8, "body at the bottom"),
            skirt_dia=c(19.0 if big else 15.86, "coloured ring at the foot"),
            h=c(18.1, "to the top of the pointer rib"),
        ),
        look=dict(
            type="knob",
            style="pointer ring " + ("grey" if ring == GREY else "blue" if ring == BLUE else "white"),
            body_color=SOFT,
            cap_color=SOFT,
            ring_color=ring,
            pointer_color=line,
        ),
        dims=dict(
            top_dia=c(15.06 if big else 10.88, "body just under the upper edge"),
            flat_top_dia=c(14.08 if big else 9.88, "flat top"),
            top_h=c(17.6, "flat top above the panel"),
            flute_count=11,
            flute_w=c(2.45 if big else 1.9, "groove at the surface"),
            flute_deep=c(1.0 if big else 0.5, "groove"),
            flute_from=c(5.1 if big else 1.16, "lower end of the grooves"),
            pointer_w=c(1.5, "rib"),
            pointer_from_r=c(4.9 if big else 2.7, "inner end on the top"),
            pointer_rises=c(0.5, "above the flat top"),
            ring_top=c(3.8 if big else 0.5, "upper edge of the ring"),
            collar_dia=c(16.1 if big else 13.8, "under the ring"),
            collar_h=c(1.2 if big else 0.05, "free height under the ring"),
            opening_dia=c(17.0, "hole in the plate"),
        ),
        profile=dict(
            kind="solids",
            solids=big_knob(ring, line) if big else small_knob(ring, line),
            base="top face",
            c="drw",
            src="CAD44+FRONT_D",
            tol=0.1,
        ),
        material="plastic, soft-touch black, ring and pointer moulded in "
        + ("grey" if ring == GREY else "light blue" if ring == BLUE else "white"),
        colour=SOFT,
        finish="matt",
        detail=[
            "11 round flutes, 30 degrees apart, none under the pointer; their lower ends are round.",
            "Pointer rib 1.5 wide, runs from the top over the edge down to the ring.",
            where,
        ],
        motion=dict(kind="rotate", axis="z", range_deg=t(300, "scale dots or arc from -150 to +150 degrees", 2)),
        mount="push fit on the potentiometer shaft",
        refs=KNOB_REFS,
        build=[
            "Revolve the outline.",
            "Cut 11 leaning flutes with round lower ends.",
            "Add the ring and the pointer rib, round their edges by 0.3 mm.",
        ],
        unknown=["shaft"],
    )


knob_part("knob_white", "Small knob, white ring", False, PRINT, PRINT, "Used for HIGH, MID, LOW, CUE EQ, CUE MIX and MST BAL.")
knob_part(
    "knob_grey",
    "Small knob, grey ring",
    False,
    GREY,
    GREY,
    "Used for GAIN, microphone levels, CUE LEVEL, BOOTH, BEATFX and CH SELECT; the last two click.",
)
knob_part("knob_big_grey", "Large knob, grey ring", True, GREY, GREY, "Used for MASTER and LEVEL/DEPTH.")
knob_part(
    "knob_big_blue",
    "Large knob, light blue ring",
    True,
    BLUE,
    BLUE,
    "Used for FILTER; ring and pointer are light blue plastic, they do not light up.",
)

ENC_H = est(19.0, "first guess, to be measured", 2)
P.part(
    "encoder_time",
    "TIME encoder knob",
    "encoder",
    dict(dia=t(18.84, "outer ring in the top view"), h=ENC_H),
    look=dict(type="encoder", style="large no_pointer", body_color=SOFT),
    dims=dict(
        top_dia=t(13.62, "rim round the hollow, outer edge", 0.2),
        hollow_dia=t(11.08, "hollow, upper edge", 0.2),
        hollow_floor_dia=t(7.72, "flat floor of the hollow", 0.2),
        flute_count=11,
        opening_dia=est(17.0, "as for the other knobs", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, 0.3],
                    [8.6, 0.3],
                    [9.42, 0.6],
                    [9.42, 1.6],
                    [8.7, 2.4],
                    [7.9, 17.0],
                    [7.3, 18.2],
                    [6.81, 18.8],
                    [6.1, 19.0],
                    [5.54, 18.8],
                    [3.86, 17.2],
                    [0, 17.0],
                ],
                colour=SOFT,
            )
        ]
        + flutes(8.7, 7.9, 4.0, 19.0, 0.8, 2.2),
        base="top face",
        c="est",
        src="PP",
        tol=2,
    ),
    material="plastic, soft-touch black",
    colour=SOFT,
    finish="matt",
    detail=[
        "No pointer: it turns without end and can be pressed (BPM TAP).",
        "Raised rim with a round hollow for the finger tip.",
    ],
    motion=dict(kind="rotate and press", axis="z", range_deg=None),
    refs=[
        ("TOP", "plan, all rings"),
        ("PP", "side and hollow"),
        ("FXPIC", "from above, close"),
        ("TH_R2", "from the right"),
        ("TH_FXON", "from the front"),
    ],
    build=["Revolve the outline with the hollow.", "Cut 11 flutes."],
)
P.part(
    "trimmer",
    "Fader curve trimmer",
    "knob",
    dict(dia=t(8.2, "knob in the top view, circle fits of 4.0 to 4.2 radius", 0.2), h=f(5.2, "top above the panel")),
    look=dict(type="knob", style="smooth no_pointer", body_color=GLOSS, cap_color="#1c1c1e"),
    dims=dict(
        collar_dia=f(10.1, "collar at the foot"),
        collar_h=f(1.55, "collar"),
        dot_dia=t(0.87, "white dot", 0.1),
        dot_r=t(2.32, "dot from the middle", 0.1),
        top_edge=f(0.5, "bevel of the upper edge"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [5.05, 0], [5.05, 1.35], [4.85, 1.55], [0, 1.55]], colour=GLOSS),
            dict(rz=[[0, 1.5], [4.0, 1.5], [4.0, 4.7], [3.55, 5.2], [0, 5.2]], colour="#161618"),
            dict(cyl=[0.87, 0.06], at=[0, -2.32, 5.2], colour="#f4f4f4"),
        ],
        base="top face",
        c="drw",
        src="REAR_D+TOP",
        tol=0.15,
    ),
    material="plastic",
    colour=GLOSS,
    finish="glossy, turned top face that mirrors light in two sectors",
    motion=dict(kind="rotate", axis="z", range_deg=est(270, "end dots stand at about 154 and 206 degrees", 40)),
    refs=[("REAR_D", "side outline"), ("TOP", "plan"), ("TP", "turned top and white dot"), ("PP", "side")],
    build=["Revolve knob and collar.", "Add the dot."],
)

# ---- faders
WIDE = [[11.1, 1.2], [10.53, 14.68], [10.28, 15.7], [9.6, 16.38], [8.57, 16.6]]
NARROW = [[5.0, 1.2], [3.3, 15.72], [2.95, 16.4], [2.3, 16.6]]
both_sides = lambda L, s=0.0, top=0.0: [[x - s, min(z, 16.6 - top)] for x, z in L] + [
    [-(x - s), min(z, 16.6 - top)] for x, z in reversed(L)
]


def cap(low):
    up = low - 1.2
    lift = lambda L: [[x, round(z + up, 3)] for x, z in L]
    return [
        dict(pts=lift(both_sides(WIDE)), d=10.0, within=dict(pts=lift(both_sides(NARROW)), d=22.4, turn=90), colour=SOFT),
        dict(box=[30, 1.12, 2.0], at=[0, 0, round(16.1 + up, 3)], cut=True),
        dict(pts=lift(both_sides(WIDE, -0.03, 0.5)), d=1.05, colour="#f2f2f2"),
        dict(box=[4.0, 1.2, 6.0], at=[0, 0, -4.0], colour=GLOSS),
    ]


CAP_REFS = [
    ("FRONT_D", "seen along the slot, height, line"),
    ("CAD44", "the same cap in the maker's CAD, true outline"),
    ("XFCAP", "the same cap, close"),
    ("XFCAP2", "from the side"),
    ("PP", SEEN),
]
for id, name, low, typ in (
    ("fader_cap", "Channel fader cap", 1.2, "channel_fader"),
    ("crossfader_cap", "Crossfader cap", 1.4, "crossfader"),
):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=c(22.2, "long side at the foot"),
                d=c(10.0, "short side at the foot"),
                h=f(15.4 + low, "top above the panel"),
                color=SOFT,
                finish="satin",
                line=True,
                line_color="#f2f2f2",
            )
        ),
        look=dict(type=typ),
        dims=dict(
            base_above_panel=f(low, "underside above the panel"),
            top_w=c(17.1, "flat top, long side"),
            top_d=c(4.6, "flat top, short side"),
            corner_r=c(2.0, "upper corners seen along the slot"),
            line_w=t(1.05, "white line", 0.1),
            line_deep=f(0.5, "the line lies in a groove", 0.15),
            stem_w=est(4.0, "hidden under the cap", 2),
        ),
        profile=dict(kind="solids", solids=cap(low), base="top face", c="drw", src="CAD44+FRONT_D", tol=0.1),
        material="plastic, soft-touch black, white insert",
        colour=SOFT,
        finish="satin",
        detail=[
            "The white line runs over the top and down both narrow ends in a shallow groove.",
            "Both broad faces carry the maker's emblem, sunk by a few tenths of a millimetre: leave them plain.",
        ],
        motion=dict(
            kind="slide",
            axis="y" if low < 1.3 else "x",
            travel_mm=t(60.0 if low < 1.3 else 45.0, "length of the scale and the slot", 3),
        ),
        mount="push fit on the lever",
        refs=CAP_REFS,
        build=[
            "Take the body that both outlines share.",
            "Round the edges by 0.5 mm.",
            "Cut the groove and lay in the white strip.",
        ],
        unknown=["lever of the fader"],
        same_as=None if low < 1.3 else "fader_cap",
    )
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "plate",
    dict(
        w=t(116.9, "plate, edge to edge"),
        d=t(28.9, "plate, edge to edge"),
        h=est(2.0, "thinner than the top plate; the opened unit in the guide shows a bent sheet", 1),
    ),
    look=dict(type="plate"),
    dims=dict(
        opening_w=t(118.3, "cut-out in the top plate"),
        opening_d=t(30.26, "cut-out in the top plate"),
        corner_r=t(1.6, "corner"),
        slot_w=t(2.98, "slot across"),
        slot_len=t(56.86, "slot"),
        gap=t(0.7, "dark line round the plate"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[116.9, 28.9, 2.0], r=1.6, bevel=0.2, colour="#1c1c1d"),
            dict(box=[56.86, 2.98, 9.0], r=1.45, at=[-0.08, -0.12, -3.0], cut=True),
        ],
        base="its own underside",
        c="drw",
        src="TOP",
        tol=0.15,
    ),
    material="metal plate, painted",
    colour="#1c1c1d",
    finish="black, fine texture, white scale lines",
    detail=["Lies flush in the top plate and carries the crossfader; two screws hold it, so that the fader can be changed."],
    refs=[
        ("TOP", "outline, slot, scale"),
        ("XFGUIDE", "the plate taken out, with the fader under it"),
        ("TP", SEEN),
        ("PP", "edge"),
    ],
    build=["Cut the plate and its slot.", "Place it flush with the top face."],
    unknown=["its bent edge under the plate"],
)

# ---- switches
P.part(
    "slide_frame",
    "Slide switch body in its window",
    "bezel",
    dict(w=t(11.26, "window across", 0.05), d=t(7.04, "window along", 0.05), h=est(1.0, "black body under the plate", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=t(11.26, "window"),
        opening_d=t(7.04, "window"),
        opening_corner_r=c(0.3, "window"),
        floor_below_panel=est(2.5, "black floor seen beside the knob in TP", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[11.2, 7.0, 0.8], r=0.3, colour="#060607")],
        base="floor of the window",
        c="est",
        src="TP",
        tol=1,
    ),
    material="black plastic",
    colour="#060607",
    finish="matt",
    refs=[("TOP", "window"), ("TP", SEEN), ("CAD44", "the same window")],
    build=["Cut the window, put a black floor 2.5 mm below the panel."],
)
P.part(
    "slide_knob",
    "Slide switch knob",
    "switch",
    dict(w=c(5.52, "foot, along the travel"), d=c(6.59, "foot, across"), h=f(2.95, "top above the panel")),
    look=dict(type="switch", style="slide", cap_color=SOFT),
    dims=dict(
        top_w=c(4.0, "flat top along the travel"),
        top_d=c(6.2, "flat top across"),
        mark_w=c(1.03, "white mark"),
        mark_d=c(4.73, "white mark"),
        shoulder_h=f(2.15, "where the sides begin to slope"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-2.76, -2.0], [2.76, -2.0], [2.76, 2.15], [2.0, 2.95], [-2.0, 2.95], [-2.76, 2.15]],
                d=6.59,
                within=dict(pts=[[-3.3, -2.0], [3.3, -2.0], [3.3, 2.5], [3.1, 2.95], [-3.1, 2.95], [-3.3, 2.5]], d=6.0, turn=90),
                colour=SOFT,
            ),
            dict(box=[1.03, 4.73, 0.05], at=[0, 0, 2.95], colour="#f4f4f4"),
        ],
        base="top face",
        c="drw",
        src="CAD44+FRONT_D",
        tol=0.1,
    ),
    material="plastic",
    colour=SOFT,
    finish="satin black, white mark",
    motion=dict(kind="slide", axis="x", travel_mm=c(4.0, "two or three places")),
    refs=[("CAD44", "plan"), ("FRONT_D", "outline seen from the front"), ("TP", "three facets and white mark"), ("PP", SEEN)],
    build=["Extrude the outline.", "Add the white mark."],
)
P.part(
    "lever_well",
    "Black well of an input lever",
    "bezel",
    dict(w=t(20.2, "slot", 0.15), d=t(6.9, "slot", 0.3), h=est(1.0, "black floor", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=t(20.2, "slot"),
        opening_d=t(6.9, "slot"),
        opening_corner_r=t(3.4, "round ends"),
        floor_below_panel=est(4.0, "no floor can be seen in the pictures", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[20.1, 6.8, 1.0], r=3.35, colour="#050506")],
        base="floor of the well",
        c="est",
        src="TP",
        tol=1,
    ),
    material="black plastic",
    colour="#050506",
    finish="matt",
    refs=[("TOP", "slot"), ("TP", SEEN), ("CAD44", "the same slot")],
    build=["Cut the slot with round ends."],
)
P.part(
    "lever",
    "Input select lever",
    "lever",
    dict(dia=r(4.7, "across the lever, rear view"), h=est(14.0, "first guess, to be measured", 3)),
    look=dict(type="switch", style="toggle", cap_color=SOFT),
    dims=dict(lean_deg=r(30, "from upright, rear view", 1)),
    profile=dict(
        kind="solids", solids=[dict(cyl=[4.7, 14.0], bevel=0.3, colour="#161617")], base="turning point", c="est", src="PP", tol=2
    ),
    material="metal lever with a black plastic sleeve",
    colour="#161617",
    finish="satin, long grooves",
    refs=[("REAR_D", "lean and width"), ("BA", "lengthwise grooves"), ("PP", "round flat end"), ("TH_REAR", "from behind")],
    build=["Cylinder with lengthwise grooves and a flat end, leaning 30 degrees."],
    motion=dict(kind="flip", axis="x", range_deg=r(60, "two places, 30 degrees to each side", 4)),
)

# ---- keys
P.part(
    "key_cue",
    "CUE key",
    "button",
    dict(w=t(14.1, "foot"), d=t(8.98, "foot"), h=f(1.9, "top above the panel, key M in the front view")),
    look=dict(type="button", style="framed", light=AMBER),
    dims=dict(
        corner_r=c(1.5, "foot"),
        top_print_w=t(12.88, "black field"),
        top_print_d=t(8.0, "black field"),
        top_print_r=c(1.0, "black field"),
        opening_w=c(15.0, "hole in the plate"),
        opening_d=c(10.0, "hole in the plate"),
        opening_corner_r=c(2.0, "hole in the plate"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -2.0], [0, 1.0], [0.45, 1.85]], w=14.1, d=8.98, r=1.5, colour=AMBER, glow=0.35),
            dict(box=[12.88, 8.0, 0.08], r=1.0, bevel=0.02, at=[0, 0, 1.82], colour="#141009"),
        ],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.1,
    ),
    material="clear plastic, top printed black",
    colour=AMBER,
    finish="sides satin",
    light=dict(colour=AMBER, where="the frame round the black field and the word CUE", off="smoky grey sides, grey word"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for a tact switch", 0.3)),
    printed="black field with the word CUE left clear",
    refs=[
        ("TOP", "plan"),
        ("FRONT_D", "height"),
        ("PP", "lit, sides"),
        ("TP", "lit, from above"),
        ("TH_R1", "one key off, the others lit"),
    ],
    build=["Box with sloping sides.", "Black print on top with the word left open."],
)
P.part(
    "key_round",
    "Round key (BEAT, CH START, XF START)",
    "button",
    dict(dia=t(9.9, "foot"), h=f(1.9, "middle of the top above the panel")),
    look=dict(type="button", style="round_icon", light=AMBER),
    dims=dict(
        edge_h=f(1.5, "outer edge above the panel"),
        top_print_dia=t(8.0, "black disc"),
        opening_dia=t(10.8, "hole in the plate, lower right edge", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -2.0], [4.95, -2.0], [4.95, 1.15], [4.0, 1.68], [2.0, 1.83], [0, 1.88]], colour=AMBER, glow=0.3),
            dict(rz=[[0, 1.6], [4.0, 1.6], [4.0, 1.7], [2.0, 1.87], [0, 1.92]], colour="#120e0a"),
        ],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.12,
    ),
    material="clear plastic, top printed black",
    colour=AMBER,
    finish="sides satin",
    light=dict(colour="#f08a30", where="ring and arrow", off="pale pink grey ring"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for a tact switch", 0.3)),
    printed="black disc; an arrow on the two BEAT keys, nothing on the START keys",
    refs=[
        ("TOP", "plan"),
        ("FRONT_D", "height and slightly domed top"),
        ("PP", "side, off"),
        ("TP", "BEAT keys lit, START keys off"),
        ("TH_R2", "one lit, one off"),
    ],
    build=["Revolve the outline.", "Add the black disc."],
)
P.part(
    "fx_dish",
    "Ring round the FX ON key",
    "bezel",
    dict(dia=t(23.4, "outer edge"), h=f(1.55, "inner edge above the panel")),
    look=dict(type="ring"),
    dims=dict(
        edge_h=f(0.75, "outer edge above the panel"),
        inner_dia=t(17.0, "round the key", 0.3),
        slope_dia=f(18.9, "where the slope ends at the top"),
        opening_dia=est(20.0, "hidden under the ring", 2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[8.45, -1.0], [11.7, 0.0], [11.7, 0.75], [9.45, 1.5], [8.7, 1.55], [8.45, 1.4], [8.45, -1.0]],
        base="top face",
        c="drw",
        src="FRONT_D+TOP",
        tol=0.15,
    ),
    material="plastic",
    colour=GLOSS,
    finish="glossy black",
    refs=[("FRONT_D", "side outline"), ("TOP", "plan"), ("TP", SEEN), ("TH_FXON", "close, key off")],
    build=["Revolve the outline."],
)
P.part(
    "key_fx_on",
    "FX ON key",
    "button",
    dict(dia=t(16.3, "lit ring, outer edge"), h=f(2.95, "middle of the top above the panel")),
    look=dict(type="button", style="transport", light="#f7a51e"),
    dims=dict(edge_h=f(2.2, "outer edge of the top"), top_print_dia=t(12.0, "black disc")),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, -2.0], [8.15, -2.0], [8.15, 1.5], [7.6, 2.2], [6.0, 2.6], [3.0, 2.85], [0, 2.9]],
                colour="#f7a51e",
                glow=0.45,
            ),
            dict(rz=[[0, 2.5], [6.0, 2.5], [6.0, 2.64], [3.0, 2.9], [0, 2.95]], colour="#150c05"),
        ],
        base="top face",
        c="drw",
        src="FRONT_D+TOP",
        tol=0.15,
    ),
    material="clear plastic, top printed black",
    colour="#f7a51e",
    finish="satin",
    light=dict(colour="#f7a51e", where="ring, the words FX and ON and the line between them", off="dark orange brown"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual for a large key", 0.4)),
    printed="black disc with FX, a line and ON left clear",
    refs=[("FRONT_D", "side outline"), ("TOP", "plan"), ("TP", "lit, from above"), ("PP", "lit, side"), ("TH_FXON", "off")],
    build=["Revolve the outline.", "Add the black disc with the words left open."],
)

# ---- lamps, meters, display
P.part(
    "led_peak",
    "PEAK lamp",
    "led",
    dict(dia=t(3.4, "lens"), h=f(0.65, "above the panel")),
    look=dict(type="lamp", style="led", light="#ff2a1c"),
    dims=dict(opening_dia=t(3.4, "hole")),
    profile=dict(
        kind="revolve",
        rz=[[0, -1.5], [1.7, -1.5], [1.7, 0.1], [1.3, 0.5], [0.6, 0.65], [0, 0.65]],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.1,
    ),
    material="red clear plastic",
    colour="#5a1512",
    finish="glossy",
    light=dict(colour="#ff2a1c", where="whole lens", off="dark red"),
    refs=[("TOP", "plan"), ("FRONT_D", "height"), ("TP", SEEN)],
    build=["Revolve the outline."],
)
P.part(
    "led_filter",
    "FILTER lamp",
    "led",
    dict(dia=t(3.06, "lens"), h=est(0.6, "as the PEAK lamp; hidden in the drawings", 0.3)),
    look=dict(type="lamp", style="led", light="#3f7dff"),
    dims=dict(opening_dia=t(3.1, "hole")),
    profile=dict(
        kind="revolve",
        rz=[[0, -1.5], [1.53, -1.5], [1.53, 0.1], [1.15, 0.45], [0.5, 0.6], [0, 0.6]],
        base="top face",
        c="est",
        src="TOP",
        tol=0.3,
    ),
    material="clear plastic",
    colour="#b9c6dc",
    finish="glossy",
    light=dict(colour="#3f7dff", where="whole lens, very bright", off="clear"),
    refs=[("TOP", "plan"), ("TP", "lit"), ("TH_L1", "lit"), ("TH_TOP", "lit")],
    build=["Revolve the outline."],
)
P.part(
    "meter_lens",
    "Level meter window",
    "lens",
    dict(w=t(5.1, "window"), d=t(75.6, "window"), h=f(0.65, "above the panel")),
    look=dict(type="led_meter", style="dark window"),
    dims=dict(
        corner_r=t(2.55, "round ends"),
        opening_w=t(5.7, "slot in the plate"),
        opening_d=t(76.2, "slot in the plate"),
        opening_corner_r=t(2.85, "slot in the plate"),
        top_edge=f(0.55, "slope of the rim"),
        leds_below_window_top=est(1.6, "lamps lie behind the window", 0.8),
        led_w=t(1.87, "lit field"),
        led_d=t(5.2, "lit field"),
        led_pitch=t(5.993, "field to field", 0.01),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -2.0], [0, 0.1], [0.55, 0.65]], w=5.1, d=75.6, r=2.55, colour="#17120f", alpha=0.45)],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.1,
    ),
    material="smoky clear plastic",
    colour="#17120f",
    finish="glossy",
    light=dict(
        colour="#9ad21c, #f5a51e, #e8231c",
        where="twelve fields behind the window: 2 red at the rear, 2 amber, 8 green",
        off="dark red, brown and dark green fields",
    ),
    refs=[
        ("TOP", "plan, twelve fields"),
        ("FRONT_D", "height"),
        ("TP", "ten fields lit, two off"),
        ("TH_TOP", SEEN),
        ("EQPIC", "close"),
    ],
    build=["Long window with round ends.", "Twelve lamps behind it."],
)
P.part(
    "display_window",
    "Display window",
    "lens",
    dict(w=t(46.19, "window"), d=t(127.8, "window"), h=f(0.25, "above the panel")),
    look=dict(type="bezel", style="glass"),
    dims=dict(corner_r=t(2.0, "corner", 0.3), screen_below_top=est(3.0, "first guess, to be measured", 2)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[46.19, 127.8, 0.25], r=2.0, bevel=0.08, colour="#050506")],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.1,
    ),
    material="clear plastic, printed black from behind, clear in front of the screen",
    colour="#050506",
    finish="high gloss",
    detail=[
        "Name and model are printed white and light blue behind the glossy surface.",
        "A lighter curved field at the right of the drawing is only a reflection.",
    ],
    refs=[("TOP", "outline"), ("DISP_D", "close"), ("TP", SEEN), ("PP", "gloss")],
    build=["Glossy black plate with a clear field for the screen."],
)
P.part(
    "lcd",
    "Display",
    "display",
    dict(w=t(25.94, "clear field"), d=t(75.04, "clear field"), h=est(0.3, "only its surface shows", 0.2)),
    look=dict(type="display", style="lcd"),
    dims=dict(digit_h=drw(7.05, "DISP_D", "figures", 0.1)),
    material="LCD, light words on a black ground",
    colour="#0a0a0c",
    finish="glossy",
    light=dict(
        colour="#f4f6fa, #ff2a1c",
        where="bars, figures and signs: white, tempo figures, channel fields and beat dots red",
        off="light grey field",
    ),
    refs=[("DISP_D", "every field lit"), ("DISPIC", "lit, close"), ("TP", "lit"), ("BA", "off: a light grey field")],
    build=["Dark plane with the drawn fields as light."],
)


# ---- sockets on the top
def rca(ring, insert, long, base):
    return [
        dict(rz=[[0, 0], [base / 2, 0], [base / 2, 0.8], [4.4, 1.0], [0, 1.0]], colour="#0c0c0d"),
        dict(
            rz=[[3.1, 0.6], [4.1, 0.6], [4.1, long - 0.55], [3.85, long - 0.1], [3.45, long], [3.1, long - 0.2], [3.1, 0.6]],
            colour=ring,
            metal=True,
        ),
        dict(
            rz=[
                [1.6, long - 6.0 if long > 7 else 0.6],
                [3.1, long - 6.0 if long > 7 else 0.6],
                [3.1, long - 0.35],
                [1.66, long - 0.35],
                [1.6, long - 6.0 if long > 7 else 0.6],
            ],
            colour=insert,
        ),
        dict(cyl=[3.3, 0.2], at=[0, 0, 0.9], colour="#040404"),
    ]


GOLD = "#c9a35a"
for col, code in (("white", "#eceae4"), ("red", "#b8222a")):
    P.part(
        f"rca_{col}",
        f"RCA socket, {col}",
        "socket",
        dict(dia=r(8.05, "barrel"), h=t(6.52, "end 5.52 behind the edge of the top plate, wall 1.0 in front of it", 0.3)),
        look=dict(type="socket", style=f"rca_{col}"),
        dims=dict(
            hole_dia=r(2.97, "hole"),
            insert_dia=r(6.05, "coloured insert"),
            collar_dia=r(9.18, "black collar at the wall"),
            rear_protrude=t(5.52, "rear sockets: end behind the edge of the top plate"),
        ),
        profile=dict(kind="solids", solids=rca(GOLD, code, 6.52, 9.18), base="panel", c="drw", src="FRONT_D+REAR_D", tol=0.2),
        material="gold-plated barrel, plastic insert",
        colour=GOLD,
        finish="polished, rolled front edge",
        standard="rca-jack",
        refs=[("REAR_D", "rings"), ("TOP", "length"), ("BA", SEEN), ("PP", "AUX pair"), ("TH_RL", "close")],
        build=["Revolve barrel, insert and collar."],
    )
P.part(
    "aux_plate",
    "Black carrier under the AUX sockets",
    "plate",
    dict(
        w=t(26.1, "opening over both sockets"),
        d=t(17.0, "opening with its screw tab"),
        h=est(0.1, "only its surface shows in the opening", 0.1),
    ),
    look=dict(type="plate"),
    dims=dict(
        ring_r=t(6.05, "round each socket"),
        tab_r=t(3.3, "round the screw", 0.3),
        below_panel=est(2.5, "it lies under the top plate, which is 3 mm thick", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[12.1, 0.1], at=[-7.0, -3.2, 0], colour="#0b0b0c"),
            dict(cyl=[12.1, 0.1], at=[7.0, -3.2, 0], colour="#0b0b0c"),
            dict(box=[14.0, 6.0, 0.1], at=[0, -2.4, 0], colour="#0b0b0c"),
            dict(cyl=[6.6, 0.1], at=[-0.04, 3.8, 0], colour="#0b0b0c"),
        ],
        base="top face",
        c="drw",
        src="TOP",
        tol=0.2,
    ),
    material="black plastic",
    colour="#0b0b0c",
    finish="glossy",
    detail=[
        "The opening in the top plate has the shape of two circles and a smaller one for the screw; its cut edge shows as a light line."
    ],
    refs=[("TOP", "outline"), ("PP", "gloss and light edge"), ("TP", SEEN)],
    build=["Cut the opening, set the glossy carrier below it."],
)
P.part(
    "combo_mic",
    "MIC 1 combo socket",
    "socket",
    dict(dia=t(23.3, "rim"), h=f(1.1, "rim above the panel")),
    look=dict(type="socket", style="combo"),
    dims=dict(
        ring_in_dia=t(19.4, "inner edge of the rim", 0.2),
        insert_dia=t(17.0, "disc with the holes", 0.2),
        pin_hole_dia=est(2.9, "holes for the pins of a standard XLR plug", 0.3),
        jack_hole_dia=est(6.6, "hole for a 6.35 mm plug", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, 0], [11.65, 0], [11.65, 0.7], [11.3, 1.1], [9.72, 1.1], [9.72, 0.3], [8.52, 0.3], [8.52, 0.7], [0, 0.7]],
                colour="#101011",
            ),
            dict(cyl=[6.6, 2.0], at=[0, 0, 0.2], cut=True),
            dict(cyl=[2.9, 2.0], at=[4.0, 0, 0.2], cut=True),
            dict(cyl=[2.9, 2.0], at=[-4.0, 0, 0.2], cut=True),
            dict(cyl=[2.9, 2.0], at=[0, 4.0, 0.2], cut=True),
            dict(cyl=[16.5, 0.1], at=[0, 0, 0.12], colour="#040404"),
            dict(box=[5.0, 2.4, 0.5], at=[0, -9.7, 0.7], colour="#070708", r=0.3),
        ],
        base="top face",
        c="drw",
        src="TOP+REAR_D",
        tol=0.2,
    ),
    material="black plastic",
    colour="#101011",
    finish="satin",
    detail=["Release tab at the rear edge of the rim.", "Fine raised maker's lettering on the disc: leave it out."],
    standard="xlr-combo",
    refs=[("TOP", "rings and holes"), ("REAR_D", "height of the rim"), ("TP", "holes and release tab"), ("PP", SEEN)],
    build=["Revolve rim and disc.", "Cut three pin holes and the jack hole.", "Add the release tab."],
)
P.part(
    "jack_635",
    "Headphone jack on the top",
    "socket",
    dict(dia=t(10.5, "black rim"), h=f(0.75, "rim above the panel")),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(hole_dia=t(6.4, "hole"), chrome_dia=t(8.48, "bright ring", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[3.2, -4.0], [5.25, -4.0], [5.25, 0.45], [4.95, 0.75], [4.3, 0.75], [3.2, 0.6], [3.2, -4.0]], colour="#141415"
            ),
            dict(rz=[[3.2, -3.0], [4.2, -3.0], [4.2, 0.85], [3.9, 0.95], [3.2, 0.75], [3.2, -3.0]], colour="#c9cacc", metal=True),
            dict(cyl=[6.4, 0.1], at=[0, 0, 0.02], colour="#030303"),
        ],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.15,
    ),
    material="black plastic rim, nickel-plated sleeve",
    colour="#141415",
    finish="satin, bright ring",
    standard="jack-6-35",
    refs=[("TOP", "rings"), ("PP", SEEN), ("TP", "bright ring")],
    build=["Revolve rim and sleeve."],
)

# ---- pieces on the walls: x to the right and y downward as somebody sees that wall, height = out of the wall ------------------
INSET = 1.0  # the walls stand 1 mm behind the edge of the top plate
P.part(
    "xlr_male",
    "XLR socket, male",
    "socket",
    dict(dia=r(23.47, "outer ring"), protrude=est(1.6, "thin rim of the ring, seen from the side in TH_RL", 0.6)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        cup_dia=r(16.84, "dark cup"),
        pin_dia=r(2.33, "pins"),
        pin_circle_r=r(3.99, "pins from the middle", 0.05),
        recess=est(12, "usual depth of a chassis plug", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.42, 0], [11.74, 0], [11.74, 1.2], [11.3, 1.6], [10.3, 1.6], [8.42, 0.4], [8.42, 0]], colour="#131314"),
            dict(cyl=[16.84, 0.15], colour="#050505"),
            dict(box=[2.6, 5.1, 0.6], at=[-10.0, 0, 0.9], colour="#060606"),
        ]
        + [
            dict(cyl=[2.33, 0.35], at=[x, y, 0.1], bevel=0.3, colour="#d6d7d9", metal=True)
            for x, y in ((0, -4.01), (0, 4.0), (3.97, 0))
        ],
        base="wall",
        c="drw",
        src="REAR_D",
        tol=0.2,
    ),
    material="black plastic shell, silver-plated pins",
    colour="#131314",
    finish="satin",
    detail=["Pins at the top, right and bottom; the guide slot of the shell is at the left."],
    standard="xlr-male",
    refs=[("REAR_D", "rings and pins"), ("BA", SEEN), ("TH_RL", "depth")],
    build=["Revolve the ring, sink the cup.", "Add three pins with round ends."],
)


def jack(washer, nut, barrel, hole, long, chrome, flats, bright):
    s = []
    if washer:
        s.append(dict(cyl=[washer, 0.9], bevel=0.2, colour="#c4c5c7", metal=True))
    if nut:
        q = nut / math.sqrt(3)
        s.append(
            dict(
                xy=[
                    [round(q * math.sin(math.radians(a + flats)), 3), round(q * math.cos(math.radians(a + flats)), 3)]
                    for a in range(0, 360, 60)
                ],
                h=2.1,
                at=[0, 0, 0.9],
                colour="#c4c5c7",
                metal=True,
            )
        )
    s.append(
        dict(
            rz=[
                [hole / 2, 0],
                [barrel / 2, 0],
                [barrel / 2, long - 0.4],
                [barrel / 2 - 0.4, long],
                [hole / 2, long],
                [hole / 2, 0],
            ],
            colour="#0c0c0d",
        )
    )
    if chrome:
        s.append(
            dict(
                rz=[
                    [hole / 2, long - 1.0],
                    [chrome / 2, long - 1.0],
                    [chrome / 2, long + 0.02],
                    [chrome / 2 - 0.25, long + 0.25],
                    [hole / 2, long + 0.25],
                    [hole / 2, long - 1.0],
                ],
                colour="#d2d3d5",
                metal=True,
            )
        )
    s.append(dict(cyl=[hole, 0.3], at=[0, 0, 0.1], colour="#030303"))
    return s


P.part(
    "jack_booth",
    "6.35 mm jack with washer and nut",
    "socket",
    dict(dia=r(18.05, "washer"), protrude=t(7.8, "end 6.8 behind the edge of the plate, wall 1.0 in front of it", 0.4)),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(
        washer_h=t(0.9, "washer", 0.3),
        nut_af=r(14.0, "hexagon nut, across the flats", 0.2),
        nut_h=est(2.1, "seen from the side in TH_RL", 0.4),
        barrel_dia=r(10.2, "threaded sleeve"),
        hole_dia=r(6.42, "hole"),
        chrome_dia=photo(8.6, "BA", "bright ring at the end", 0.3),
    ),
    profile=dict(
        kind="solids", solids=jack(18.05, 14.0, 10.2, 6.42, 7.55, 8.6, 0, True), base="wall", c="drw", src="REAR_D+TOP", tol=0.3
    ),
    material="nickel-plated steel, black plastic sleeve",
    colour="#c4c5c7",
    finish="polished washer and nut, black thread",
    standard="jack-6-35",
    refs=[
        ("REAR_D", "washer, nut, sleeve, hole"),
        ("TOP", "length"),
        ("BA", SEEN),
        ("TH_RL", "from the side"),
        ("PP", "the same jack as MIC 2"),
    ],
    build=["Washer, hexagon nut, black sleeve with thread, bright front ring."],
)
P.part(
    "jack_35",
    "PHONES 2, 3.5 mm jack",
    "socket",
    dict(dia=f(10.08, "foot"), protrude=est(3.5, "first guess, to be measured", 2)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(barrel_dia=f(7.94, "sleeve"), hole_dia=f(3.49, "hole")),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[10.08, 0.5], bevel=0.15, colour="#0d0d0e")]
        + jack(0, 0, 7.94, 3.49, 3.4, 0, 0, False)
        + [dict(rz=[[3.4, 3.2], [3.97, 3.2], [3.97, 3.35], [3.6, 3.5], [3.4, 3.5], [3.4, 3.2]], colour="#bfc0c2", metal=True)],
        base="wall",
        c="est",
        src="PP",
        tol=1.5,
    ),
    material="black plastic, bright rim",
    colour="#0d0d0e",
    finish="satin",
    standard="jack-3-5",
    refs=[("FRONT_D", "rings"), ("PP", SEEN), ("TH_L1", "from the left")],
    build=["Revolve the sleeve, add the bright rim."],
)
P.part(
    "jack_control",
    "CONTROL, 3.5 mm jack",
    "socket",
    dict(dia=r(7.95, "sleeve"), protrude=est(0.6, "flat black ring in BA", 0.4)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(hole_dia=r(3.45, "hole")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.73, 0], [3.97, 0], [3.97, 0.4], [3.75, 0.6], [2.9, 0.6], [1.73, 0.25], [1.73, 0]], colour="#101011"),
            dict(cyl=[3.45, 0.1], colour="#030303"),
        ],
        base="wall",
        c="drw",
        src="REAR_D",
        tol=0.2,
    ),
    material="black plastic",
    colour="#101011",
    finish="satin",
    standard="jack-3-5",
    refs=[("REAR_D", "rings"), ("BA", SEEN), ("TH_RL", "from the side")],
    build=["Revolve the ring with a sunk funnel."],
)
P.part(
    "gnd_post",
    "GND post",
    "terminal",
    dict(dia=r(7.46, "knurled head"), protrude=t(10.46, "end 9.46 behind the edge of the plate, wall 1.0 in front of it", 0.4)),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        slot_w=r(1.2, "screwdriver slot", 0.2), slot_deep=est(1.0, "seen in TH_RL", 0.4), dome=t(0.5, "slightly domed end")
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, 0], [2.0, 0], [2.0, 1.2], [3.73, 1.2], [3.73, 9.6], [3.3, 10.2], [2.0, 10.42], [0, 10.46]],
                colour="#c9cacc",
                metal=True,
            )
        ]
        + [
            dict(
                box=[0.35, 0.5, 8.0],
                at=[round(3.73 * math.sin(a * math.pi / 18), 3), round(-3.73 * math.cos(a * math.pi / 18), 3), 1.5],
                turn=a * 10,
                cut=True,
            )
            for a in range(0, 36, 2)
        ]
        + [dict(box=[1.2, 9.0, 3.0], at=[0, 0, 9.46], turn=-45, cut=True)],
        base="wall",
        c="drw",
        src="TOP+REAR_D",
        tol=0.3,
    ),
    material="nickel-plated steel",
    colour="#c9cacc",
    finish="bright, straight knurl round the head, slot in the end",
    detail=["The post can stand in any direction: the slot leans 45 degrees in the drawing and differs on each unit."],
    refs=[("REAR_D", "end with slot"), ("TOP", "length and knurl"), ("BA", SEEN), ("TH_RL", "from the side")],
    build=["Turned post, straight knurl, slot across the end."],
    unknown=["count of the knurls"],
)
RX = 287.945  # middle of the rocker switch
ROCK = [
    (280.3, 0.9),
    (281.0, 1.87),
    (282.0, 2.93),
    (283.0, 4.06),
    (283.5, 4.61),
    (284.0, 5.12),
    (284.5, 5.13),
    (285.0, 4.86),
    (286.0, 4.13),
    (287.0, 3.5),
    (288.0, 2.92),
    (290.0, 2.16),
    (292.0, 1.56),
    (294.0, 0.95),
    (295.6, 0.7),
]
P.part(
    "power_switch",
    "POWER rocker switch",
    "switch",
    dict(
        w=r(19.65, "frame"),
        hgt=r(13.94, "frame"),
        protrude=t(6.13, "ridge 5.13 behind the edge of the plate, wall 1.0 in front of it", 0.4),
    ),
    look=dict(type="switch", style="rocker", cap_color="#131314"),
    dims=dict(
        frame_h=t(1.88, "frame 0.88 behind the edge of the plate, wall 1.0 in front of it", 0.4),
        rocker_w=r(15.46, "opening of the frame"),
        rocker_h=r(11.16, "opening of the frame"),
        dot_dia=r(1.71, "white dot"),
        ridge_x=t(3.8, "ridge, to the right of the middle seen from behind", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[19.65, 13.94, 1.88], r=0.5, bevel=0.2, colour="#1a1a1b"),
            dict(box=[15.46, 11.16, 4.0], at=[-0.05, 0.12, 0.9], cut=True),
            dict(box=[15.4, 11.1, 0.1], at=[-0.05, 0.12, 0.9], colour="#040404"),
            dict(
                pts=[[round(RX - x, 3), round(h + INSET, 3)] for x, h in ROCK] + [[-7.7, 0.9], [7.65, 0.9]],
                d=10.8,
                at=[0, 0.12, 0],
                colour="#161617",
            ),
            dict(cyl=[1.71, 0.08], at=[2.15, 0.07, 5.28], axis=[-0.58, 0, 0.81], colour="#f2f2f2"),
        ],
        base="wall",
        c="drw",
        src="REAR_D+TOP",
        tol=0.3,
    ),
    material="black plastic",
    colour="#161617",
    finish="fine texture",
    detail=[
        "Seen from behind the ON side is at the right; the drawn and photographed place is the ridge at the right of the white dot."
    ],
    motion=dict(kind="rocker", axis="z", range_deg=est(16, "usual rocker", 6)),
    standard="rocker-switch",
    refs=[
        ("REAR_D", "frame, opening, dot"),
        ("TOP", "outline of the rocker from above"),
        ("BA", SEEN),
        ("TH_RR", "from the side"),
    ],
    build=["Frame, opening, rocker with its ridge, white dot."],
)
P.part(
    "iec_inlet",
    "Mains inlet IEC C14",
    "socket",
    dict(
        w=r(30.77, "outer body"),
        hgt=r(22.67, "outer body"),
        protrude=t(1.6, "0.59 behind the edge of the plate, wall 1.0 in front of it", 0.4),
    ),
    look=dict(type="socket", style="iec"),
    dims=dict(
        corner_r=r(4.0, "outer corners", 0.4),
        inner_w=r(24.04, "opening"),
        inner_h=r(16.07, "opening"),
        chamfer=r(4.1, "two upper corners cut at about 50 degrees", 0.3),
        pin_w=r(2.1, "pin"),
        pin_h=r(4.12, "pin"),
        pin_pitch=r(14.02, "outer pins", 0.1),
        earth_offset=r(3.98, "middle pin above the others", 0.1),
        recess=est(16, "usual depth of a C14 inlet", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[30.77, 22.67, 1.6], r=4.0, bevel=0.3, colour="#29292a"),
            dict(
                xy=[
                    [-12.0, -3.0],
                    [-7.8, -7.93],
                    [7.9, -7.93],
                    [12.04, -3.0],
                    [12.04, 5.8],
                    [9.8, 8.13],
                    [-9.7, 8.13],
                    [-12.0, 5.8],
                ],
                h=1.0,
                at=[0.06, 0, 0.75],
                colour="#060606",
            ),
        ]
        + [
            dict(box=[2.1, 4.12, 0.12], at=[x, y, 1.72], colour="#c9cacc", metal=True)
            for x, y in ((0.17, -1.94), (7.2, 2.05), (-6.82, 2.05))
        ],
        base="wall",
        c="drw",
        src="REAR_D",
        tol=0.2,
    ),
    material="black plastic, metal pins",
    colour="#29292a",
    finish="satin",
    standard="iec-c14",
    refs=[("REAR_D", "outline, opening, pins"), ("BA", SEEN), ("TH_RR", "from the side")],
    build=["Body with 4 mm corners, sunk opening with two cut corners at the top, three flat pins."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=r(12.13, "shell"), hgt=r(11.0, "shell"), protrude=est(0.4, "the shell stands just out of the wall", 0.4)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(opening_w=est(8.5, "standard type B opening", 0.3), opening_h=est(7.8, "standard type B opening", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12.13, 11.0, 0.4], r=0.5, bevel=0.1, colour="#cfc9c2", metal=True),
            dict(
                xy=[[-4.25, -2.2], [-2.6, -3.9], [2.6, -3.9], [4.25, -2.2], [4.25, 3.9], [-4.25, 3.9]],
                h=0.1,
                at=[0, 0, 0.38],
                colour="#8d857c",
            ),
            dict(box=[5.7, 3.2, 0.1], at=[0, -0.1, 0.46], colour="#f1efec"),
        ],
        base="wall",
        c="drw",
        src="REAR_D",
        tol=0.3,
    ),
    material="nickel-plated shell, white plastic",
    colour="#cfc9c2",
    finish="bright",
    standard="usb-b-receptacle",
    refs=[("REAR_D", "shell"), ("BA", SEEN), ("TH_RR", "from the side")],
    build=["Shell, opening with two cut corners at the top, white tongue."],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=r(3.28, "slot"), hgt=r(7.2, "slot"), recess=est(4, "usual depth", 2)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=r(0.7, "corner", 0.3)),
    profile=dict(
        kind="solids", solids=[dict(box=[3.28, 7.2, 0.06], r=0.7, colour="#020202")], base="wall", c="drw", src="REAR_D", tol=0.2
    ),
    material="opening in the rear wall",
    colour="#020202",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR_D", "slot"), ("BA", SEEN)],
    build=["Cut the slot; a dark plate shows behind it."],
)
cross = lambda dia, z, deep=0.5, turn=0: [
    dict(box=[round(0.5 * dia, 2), round(0.13 * dia, 2), 1.0], at=[0, 0, z - deep], turn=turn, cut=True),
    dict(box=[round(0.13 * dia, 2), round(0.5 * dia, 2), 1.0], at=[0, 0, z - deep], turn=turn, cut=True),
]


def screw(id, name, dia, h, colour, finish, refs, src, tol=0.15, extra=(), dims=None, metal=False, detail=(), turn=20, rz=None):
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=h),
        look=dict(type="screw"),
        dims=dict(dict(cross_w=est(round(0.5 * float(dia), 1), "cross recess, about half the head", 0.5)), **(dims or {})),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=rz
                    or [
                        [0, 0],
                        [float(dia) / 2, 0],
                        [float(dia) / 2, float(h) * 0.35],
                        [float(dia) * 0.36, float(h) * 0.85],
                        [float(dia) * 0.2, float(h)],
                        [0, float(h)],
                    ],
                    colour=colour,
                    metal=metal,
                )
            ]
            + cross(float(dia), float(h), min(0.6, 0.6 * float(h)), turn)
            + list(extra),
            base="surface it sits on",
            c=src[0],
            src=src[1],
            tol=tol,
        ),
        material="steel",
        colour=colour,
        finish=finish,
        detail=list(detail),
        refs=refs,
        build=["Head by its outline, cross recess (Phillips)."],
    )


screw(
    "screw_top",
    "Screw of the top plate",
    t(4.8, "head with its ring"),
    est(0.35, "flat head, hardly above the panel", 0.25),
    "#19191a",
    "black",
    [("TOP", "place and size"), ("TP", SEEN), ("PP", "lies almost flush")],
    ("drw", "TOP"),
    dims=dict(recess_dia=t(3.7, "inner ring of the head")),
)
screw(
    "screw_wall",
    "Screw of the sockets in the rear wall",
    r(5.4, "head", 0.05),
    t(1.62, "0.62 behind the edge of the plate, wall 1.0 in front of it", 0.4),
    "#161617",
    "black",
    [("REAR_D", "place and size"), ("TOP", "height"), ("BA", SEEN)],
    ("drw", "REAR_D"),
)
screw(
    "screw_usb",
    "Small screw over the USB socket",
    r(3.21, "head"),
    t(2.0, "1.0 behind the edge of the plate, wall 1.0 in front of it", 0.4),
    "#161617",
    "black",
    [("REAR_D", "place and size"), ("TOP", "height"), ("BA", SEEN)],
    ("drw", "REAR_D"),
)
screw(
    "screw_bottom",
    "Screw under the case",
    f(6.6, "head"),
    f(2.1, "head below the case"),
    "#19191a",
    "black",
    [("FRONT_D", "outline below the case"), ("REAR_D", "outline below the case")],
    ("drw", "FRONT_D"),
    detail=["Two are drawn at the right half; other screws of the bottom are not known."],
)
TEETH = [
    dict(
        box=[1.3, 1.5, 0.5],
        at=[round(3.75 * math.sin(math.radians(a)), 3), round(-3.75 * math.cos(math.radians(a)), 3), 0],
        turn=a,
        colour="#d5d6d8",
        metal=True,
        r=0.3,
    )
    for a in range(0, 360, 40)
]
screw(
    "screw_earth",
    "Earth screw with toothed washer",
    r(6.29, "head"),
    t(2.26, "1.26 behind the edge of the plate, wall 1.0 in front of it", 0.4),
    "#1a1a1b",
    "black head on a bright washer",
    [("REAR_D", "head and teeth"), ("BA", SEEN), ("TH_RR", "close")],
    ("drw", "REAR_D"),
    extra=TEETH,
    dims=dict(washer_dia=r(9.0, "tips of the teeth", 0.4), teeth=9),
    detail=["Bright toothed washer, nine teeth, under a black screw."],
)
P.part(
    "dish_screw",
    "Black screw in a pressed dish",
    "screw",
    dict(dia=f(9.94, "dish"), h=est(0.3, "the screw lies below the wall's surface", 0.3)),
    look=dict(type="screw"),
    dims=dict(
        head_dia=f(5.85, "screw head"),
        dish_deep=est(1.6, "light rim and shadow in BA", 0.6),
        dish_floor_dia=est(7.0, "flat floor round the head", 0.8),
        cross_w=est(2.9, "cross recess, about half the head", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.6, 0.0], [4.97, 0.0], [4.97, 0.06], [4.4, 0.12], [3.6, 0.05], [3.6, 0.0]], colour="#2a2a2b"),
            dict(cyl=[7.3, 0.04], colour="#0b0b0c"),
            dict(rz=[[0, 0.04], [2.92, 0.04], [2.92, 0.12], [2.2, 0.26], [1.2, 0.3], [0, 0.3]], colour="#1d1d1e"),
        ]
        + cross(5.85, 0.3, 0.2, 25),
        base="wall",
        c="drw",
        src="FRONT_D",
        tol=0.15,
    ),
    material="steel",
    colour="#1d1d1e",
    finish="black",
    detail=[
        "The wall is pressed inward to a round dish; the screw sits at its bottom. In the picture this is drawn flat on the wall."
    ],
    refs=[("FRONT_D", "dish and head"), ("REAR_D", "the same in the rear wall"), ("BA", SEEN), ("TH_R1", "the same in the end")],
    build=["Press a round dish 1.6 mm deep into the wall.", "Set the screw at its bottom."],
)
P.part(
    "wall_notch",
    "Notch with bright tab under the edge of the top plate",
    "bezel",
    dict(w=f(17.3, "notch across"), hgt=f(1.9, "with its round ends", 0.2), h=est(0.1, "it lies behind the wall's surface", 0.1)),
    look=dict(type="bezel"),
    dims=dict(
        lobe_dia=f(2.7, "round ends", 0.3), tab_w=photo(9.6, "BA", "bright tab", 0.6), tab_h=photo(0.9, "BA", "bright tab", 0.3)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[17.3, 1.3, 0.05], at=[0, -0.3, 0], colour="#040404"),
            dict(cyl=[2.7, 0.05], at=[-7.3, -0.1, 0], colour="#040404"),
            dict(cyl=[2.7, 0.05], at=[7.3, -0.1, 0], colour="#040404"),
            dict(box=[9.6, 0.9, 0.1], at=[0, -0.45, 0], colour="#a9abae", metal=True),
        ],
        base="wall",
        c="drw",
        src="FRONT_D",
        tol=0.3,
    ),
    material="cut-out in the wall; bare metal of a folded tab behind it",
    colour="#040404",
    finish="dark, tab bright",
    refs=[("FRONT_D", "outline"), ("REAR_D", "outline"), ("BA", "bright tab"), ("PP", "at the front")],
    build=["Cut the notch with two round ends into the upper edge of the wall.", "Bare steel tab behind it."],
)
P.part(
    "blank_hole",
    "Empty hole beside CH-1 and CH-4",
    "other",
    dict(dia=r(2.83, "hole"), h=est(0.05, "a hole", 0.05)),
    look=dict(type="label"),
    profile=dict(kind="solids", solids=[dict(cyl=[2.83, 0.05], colour="#020202")], base="wall", c="drw", src="REAR_D", tol=0.1),
    material="hole in the rear wall",
    colour="#020202",
    finish="dark",
    detail=["The place of a GND post that these two channels do not have."],
    refs=[("REAR_D", "hole"), ("BA", SEEN)],
    build=["Drill the hole."],
)
