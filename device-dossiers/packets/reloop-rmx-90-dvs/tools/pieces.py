# ---- 3. pieces on the top ---------------------------------------------------------------------------------------------------
BLACK, SOFT, GLOSS, PRINT, GREY, BLUE = "#1a1a1b", "#141415", "#0a0a0b", "#ededee", "#8c8d90", "#76bbec"
CUE_LIT, KEY_GREEN, KEY_BLUE = "#5db4e6", "#5ed28e", "#6da8ee"  # lit colours read off TP and PP
METER = ["#e8231c"] * 2 + ["#ffd24a"] * 2 + ["#a5d62a"] * 8  # from the rear: 2 red, 2 amber, 8 yellow-green (TP, EQPIC, DYK)
DRAWN, SEEN = "size and place in the drawing", "real look"
pol = lambda a, q: (
    q * math.sin(math.radians(a)),
    -q * math.cos(math.radians(a)),
)  # angle from the rear edge, clockwise from above
pts_of = lambda L: [[round(float(a), 3), round(float(b), 3)] for a, b in L]
TACT = est(0.5, "usual travel of a tact switch under a key", 0.3)

P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(
        corner_r=t(3.5, "corner", 0.3),
        edge_round=est(0.3, "a thin light line runs along the upper edge in FR and DSPP", 0.2),
        overhang=X0,
    ),
    material="metal plate, painted",
    colour="#161617",
    finish="deep black, faintly metallic, very fine grain, silk-screened",
    detail=[
        "Stands out 1.0 to 1.1 mm over the case on all four sides.",
        "All openings have plain square edges that catch the light as thin bright lines (levers, meters, AUX sockets, crossfader plate).",
        "The effect section at the right is printed mid grey, from y 187 to 368.",
    ],
    refs=[
        ("TOP", "outline, openings, printing"),
        ("TP", SEEN),
        ("DSTP", "a real unit, switched off"),
        ("FR", "front edge"),
        ("PP", "edge and overhang at the front right"),
    ],
    build=[
        "Cut the plate, corner radius 3.5 mm, break the edges by 0.3 mm.",
        "Cut one opening for every control (see opening and slot in assembly.json).",
        "Print the grey field first, then white, light grey and light blue.",
    ],
)


# ---- knobs: the outlines were measured on this mixer's drawings and photos; the CAD drawing of the RMX-44 BT shows the same knobs as vectors and lies on them within 0.1 mm
def flutes(r0, r1, z0, deep, wide, first=30, step=30, count=11):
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


SMALL = [
    [0.0, 0.5],
    [6.95, 0.5],
    [6.85, 2.0],
    [6.41, 6.0],
    [6.09, 10.0],
    [5.72, 14.0],
    [5.44, 17.14],
    [5.29, 17.45],
    [4.9, 17.65],
    [0.0, 17.65],
]
BIG = [
    [0.0, 1.05],
    [8.5, 1.05],
    [8.53, 3.8],
    [8.45, 5.0],
    [8.18, 8.0],
    [7.87, 12.0],
    [7.58, 16.0],
    [7.51, 17.0],
    [7.36, 17.45],
    [7.05, 17.65],
    [0.0, 17.65],
]


def small_knob(ring):
    return (
        [dict(rz=SMALL, colour=SOFT)]
        + flutes(6.95, 5.44, 1.2, 0.5, 1.83)
        + [
            dict(rz=[[6.4, 0.05], [7.95, 0.05], [7.95, 0.2], [6.95, 0.6], [6.4, 0.6], [6.4, 0.05]], colour=ring),
            dict(
                pts=[
                    [-7.45, 0.3],
                    [-7.3, 0.65],
                    [-5.86, 17.2],
                    [-5.5, 17.85],
                    [-5.0, 18.1],
                    [-2.9, 18.1],
                    [-2.7, 17.9],
                    [-2.7, 17.2],
                    [-5.0, 17.2],
                    [-6.5, 0.3],
                ],
                d=1.65,
                turn=90,
                colour=ring,
            ),
        ]
    )


def big_knob(ring, line, skin=SOFT, metal=False):
    body = [dict(rz=BIG, colour=skin, **(dict(metal=True) if metal else {}))] + flutes(8.55, 7.51, 5.1, 1.0, 2.2)
    top = [dict(rz=[[0.0, 17.6], [6.35, 17.6], [6.35, 17.68], [0.0, 17.68]], colour="#a9a5a6")] if metal else []
    return (
        body
        + top
        + [
            dict(rz=[[0.0, 0.0], [8.1, 0.0], [8.1, 1.05], [0.0, 1.05]], colour=GLOSS),
            dict(rz=[[8.0, 1.05], [9.55, 1.05], [9.55, 2.7], [8.53, 3.8], [8.0, 3.8], [8.0, 1.05]], colour=ring),
            dict(
                pts=[
                    [-9.45, 2.7],
                    [-8.75, 3.9],
                    [-7.98, 17.2],
                    [-7.6, 17.8],
                    [-7.1, 18.05],
                    [-4.95, 18.05],
                    [-4.7, 17.85],
                    [-4.7, 17.2],
                    [-7.0, 17.2],
                    [-8.0, 2.7],
                ],
                d=1.6,
                turn=90,
                colour=line,
            ),
        ]
    )


KNOB_REFS = [
    ("TOP", "plan"),
    ("FRONT_D", "side outline"),
    ("TOP80", "plan at double resolution"),
    ("CAD44", "the same knob in the maker's CAD, true outline"),
    ("KNOBS", "the knob on its own: side, flutes, underside"),
    ("PP", SEEN),
    ("EQPIC", "from above, close"),
]


def knob_part(id, name, big, ring, where, line=None, skin=SOFT, metal=False):
    word = "grey" if ring == GREY else "white"
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=t(17.06 if big else 13.9, "body at the bottom", 0.1),
            skirt_dia=t(19.1 if big else 15.9, "ring at the foot", 0.1),
            h=f(18.05 if big else 18.1, "to the top of the pointer rib", 0.1),
        ),
        look=dict(
            type="knob",
            style=f"pointer ring {word}" + (" silver" if metal else ""),
            body_color=skin,
            cap_color=skin,
            ring_color=ring,
            pointer_color=line or ring,
        ),
        dims=dict(
            top_dia=f(15.02 if big else 10.88, "body just under the upper edge", 0.1),
            flat_top_dia=f(14.1 if big else 9.8, "flat top", 0.15),
            top_h=f(17.65, "flat top above the panel", 0.1),
            flute_count=11,
            flute_w=t(2.2 if big else 1.83, "groove at the surface", 0.15),
            flute_deep=c(1.0 if big else 0.5, "groove"),
            flute_from=f(5.1 if big else 1.2, "round lower end of the grooves", 0.2),
            pointer_w=t(1.6 if big else 1.65, "rib", 0.1),
            pointer_from_r=t(4.7 if big else 2.7, "inner end on the top", 0.15),
            pointer_rises=f(0.4 if big else 0.45, "above the flat top", 0.1),
            ring_top=f(3.8 if big else 0.6, "upper edge of the ring", 0.1),
            collar_dia=f(16.2, "under the ring", 0.1) if big else c(13.8, "under the ring"),
            collar_h=f(1.05, "free height under the ring", 0.1) if big else c(0.05, "free height under the ring"),
            opening_dia=c(17.0, "hole in the plate"),
            shaft_hole_dia=est(6.0, "D-shaped hole of the caps in KNOBS, usual 6 mm shaft", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=big_knob(ring, line or ring, skin, metal) if big else small_knob(ring),
            base="top face",
            c="drw",
            src="FRONT_D+WALL80+CAD44",
            tol=0.1,
        ),
        material=("plastic, silver plated, matt top" if metal else "plastic, soft-touch black") + f"; ring and pointer {word}",
        colour=skin,
        finish="mirror flutes, brushed matt top" if metal else "matt",
        detail=[
            "11 round flutes, 30 degrees apart, none under the pointer; their lower ends are round.",
            f"Pointer rib {1.6 if big else 1.65} wide, runs from the top over the edge down to the ring.",
            where,
        ],
        motion=dict(kind="rotate", axis="z", range_deg=t(300, "scale dots from -150 to +150 degrees", 2)),
        mount="push fit on the potentiometer shaft (D-shaped)",
        refs=KNOB_REFS,
        build=[
            "Revolve the outline.",
            "Cut 11 leaning flutes with round lower ends.",
            "Add the ring and the pointer rib, round their edges by 0.3 mm.",
        ]
        + (["Silver body: mirror finish in the flutes, matt disc on the top."] if metal else []),
        unknown=["length of the shaft"],
    )


knob_part(
    "knob_white",
    "Small knob, white ring",
    False,
    PRINT,
    "Used for HIGH, MID and LOW of channels and microphones, CUE EQ, CUE MIX and MST BAL.",
)
knob_part(
    "knob_grey",
    "Small knob, grey ring",
    False,
    GREY,
    "Used for GAIN, the two microphone levels, CUE VOL, BOOTH and FX ROUTING; the last one clicks.",
)
knob_part("knob_big_grey", "Large knob, grey ring", True, GREY, "Used for MASTER and LEVEL / DEPTH.")
knob_part(
    "knob_filter",
    "Large silver knob, white ring",
    True,
    PRINT,
    "Used for SOUND FILTER on the four channels; the light blue ring round it is printed on the panel.",
    skin="#b4b2b5",
    metal=True,
)

ENC = [
    [0.0, 1.05],
    [9.54, 1.05],
    [9.5, 2.7],
    [8.53, 3.8],
    [8.45, 5.0],
    [8.18, 8.0],
    [7.87, 12.0],
    [7.58, 16.0],
    [7.51, 17.0],
    [7.2, 17.5],
    [6.76, 17.65],
    [6.1, 17.65],
    [5.8, 17.5],
    [5.4, 17.1],
    [3.77, 16.15],
    [0.0, 16.15],
]
P.part(
    "encoder",
    "Push encoder knob (CHOOSE FX, TIME)",
    "encoder",
    dict(dia=t(17.06, "body at the bottom", 0.1), skirt_dia=t(19.08, "black skirt", 0.1), h=f(17.65, "rim above the panel", 0.1)),
    look=dict(type="encoder", style="large no_pointer", body_color=SOFT, cap_color=SOFT),
    dims=dict(
        rim_dia=t(13.2, "wavy rim round the hollow, 12.9 to 13.5", 0.2),
        hollow_dia=t(11.2, "mouth of the hollow, 10.8 to 11.6", 0.3),
        hollow_floor_dia=t(7.54, "flat floor of the hollow", 0.2),
        hollow_deep=est(1.5, "shading of the hollow in TP and FXPIC, compared with the RMX-95", 0.6),
        flute_count=12,
        flute_w=t(2.2, "groove at the surface", 0.15),
        opening_dia=c(17.0, "hole in the plate, as for the other knobs", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=ENC, colour=SOFT)]
        + flutes(8.55, 7.51, 5.1, 1.0, 2.2, 0, 30, 12)
        + [dict(rz=[[0.0, 0.0], [8.1, 0.0], [8.1, 1.05], [0.0, 1.05]], colour=GLOSS)],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.15,
    ),
    material="plastic, soft-touch black",
    colour=SOFT,
    finish="matt",
    detail=[
        "No pointer: it turns without end and can be pressed (PUSH2SELECT, BPM TAP).",
        "Twelve flutes at the multiples of 30 degrees; they make the rim round the hollow wavy.",
    ],
    motion=dict(kind="rotate and press", axis="z", range_deg=None, travel_mm=TACT),
    refs=[
        ("TOP", "plan, all rings"),
        ("TOP80", "plan at double resolution"),
        ("TP", "lit from above: flutes, rim, hollow"),
        ("FXPIC", "close"),
        ("AB1", "from the front left"),
    ],
    build=["Revolve the outline with the hollow.", "Cut 12 flutes through the rim.", "Black skirt and collar."],
)
P.part(
    "trimmer",
    "Fader curve trimmer",
    "knob",
    dict(dia=t(7.85, "knob", 0.1), h=f(5.2, "top above the panel", 0.15)),
    look=dict(type="knob", style="smooth no_pointer", body_color=GLOSS, cap_color="#1b1b1d"),
    dims=dict(
        collar_dia=f(10.0, "collar at the foot", 0.15),
        collar_top_dia=f(9.3, "collar, upper edge", 0.2),
        collar_h=f(1.55, "collar", 0.15),
        dot_dia=p(1.18, "white dot, four readings on TP and DSTP", 0.1),
        dot_r=p(2.9, "dot from the middle, 2.7 and 3.1 on the two trimmers", 0.3),
        top_edge=f(0.4, "bevel of the upper edge, a bright line in AB1", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [5.0, 0], [5.0, 1.0], [4.65, 1.55], [0, 1.55]], colour=GLOSS),
            dict(rz=[[0, 1.5], [3.92, 1.5], [3.92, 4.8], [3.55, 5.2], [0, 5.2]], colour="#161618"),
            dict(cyl=[1.18, 0.06], at=[0, -2.9, 5.2], colour="#f4f4f4"),
        ],
        base="top face",
        c="drw",
        src="FRONT_D+TOP",
        tol=0.15,
    ),
    material="plastic",
    colour=GLOSS,
    finish="glossy; the turned top face mirrors light in two sectors",
    motion=dict(kind="rotate", axis="z", range_deg=est(270, "usual trimmer; the two printed signs stand at its ends", 40)),
    refs=[
        ("FRONT_D", "side outline"),
        ("TOP", "plan"),
        ("AB1", "smooth side, bright upper edge, white dot"),
        ("DSTP", "turned top"),
        ("TOP80", "plan at double resolution"),
    ],
    build=["Revolve knob and collar.", "Add the white dot."],
)

# ---- faders
WIDE = [[11.15, 1.25], [10.53, 14.68], [10.28, 15.75], [9.6, 16.5], [8.6, 16.75]]
NARROW = [[5.0, 1.25], [3.3, 15.85], [2.95, 16.5], [2.3, 16.75]]
both_sides = lambda L, s=0.0, top=0.0: [[x - s, min(z, 16.75 - top)] for x, z in L] + [
    [-(x - s), min(z, 16.75 - top)] for x, z in reversed(L)
]


def cap(low, across=False):
    "across: the long side of the cap stands along y (the crossfader), its line too"
    up, one, two = low - 1.25, 90 if across else 0, 0 if across else 90
    lift = lambda L: [[round(x, 3), round(z + up, 3)] for x, z in L]
    side = lambda a, b, h: [b, a, h] if across else [a, b, h]
    turn = lambda q, a: dict(q, turn=a) if a else q
    return [
        dict(
            pts=lift(both_sides(NARROW if across else WIDE)),
            d=22.5 if across else 10.0,
            within=dict(pts=lift(both_sides(WIDE if across else NARROW)), d=10.0 if across else 22.5, turn=90),
            colour=SOFT,
        ),
        dict(box=side(30, 1.1, 2.0), at=[0, 0, round(16.15 + up, 3)], cut=True),
        turn(dict(pts=lift(both_sides(WIDE, -0.03, 0.5)), d=1.0, colour="#f2f2f2"), one),
        dict(box=side(4.0, 1.2, 6.5), at=[0, 0, -4.0], colour="#c9c9cb", metal=True),
    ]


CAP_REFS = [
    ("FRONT_D", "seen along the slot, height, line"),
    ("TOP80", "plan at double resolution"),
    ("CAD44", "the same cap in the maker's CAD, true outline"),
    ("CAPS", "the cap on its own: both sides and underside"),
    ("XFCAP", "the cap beside its fader"),
    ("XFCAP2", "from the side"),
    ("AB1", SEEN),
]
long, short = f(22.3, "long side at the foot", 0.15), f(10.0, "short side at the foot", 0.1)
for id, name, low, typ in (
    ("fader_cap", "Channel fader cap", 1.25, "channel_fader"),
    ("crossfader_cap", "Crossfader cap", 1.4, "crossfader"),
):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=long if low < 1.3 else short,
                d=short if low < 1.3 else long,
                h=f(15.5 + low, "top above the panel", 0.15),
                color=SOFT,
                finish="satin",
                line=True,
                line_color="#f2f2f2",
            )
        ),
        look=dict(type=typ),
        dims=dict(
            base_above_panel=f(low, "underside above the panel", 0.15),
            top_w=c(17.2, "flat top, long side"),
            top_d=c(4.6, "flat top, short side"),
            corner_r=c(2.0, "upper corners seen along the slot"),
            line_w=t(1.0, "white line", 0.1),
            line_deep=f(0.6, "the line lies in a groove", 0.15),
            relief_w=photo(11.4, "CAPS", "maker's sign on both broad faces, across", 0.4),
            relief_h=photo(9.0, "CAPS", "maker's sign, height", 0.4),
            stem_w=photo(4.0, "XFCAP", "metal lever of the fader", 0.3),
        ),
        profile=dict(kind="solids", solids=cap(low, low > 1.3), base="top face", c="drw", src="CAD44+FRONT_D", tol=0.15),
        material="plastic, soft-touch black, white insert",
        colour=SOFT,
        finish="satin",
        detail=[
            "The white line runs over the top and down both narrow ends in a shallow groove."
            + ("" if low < 1.3 else " This cap stands across its slot: long side and line run from the player to the rear."),
            "Both broad faces carry the maker's sign as a relief of a few tenths of a millimetre: leave them plain.",
        ],
        motion=dict(
            kind="slide",
            axis="y" if low < 1.3 else "x",
            travel_mm=t(
                60.3 if low < 1.3 else 45.0,
                "length of the scale" if low < 1.3 else "slot less the lever; the outer scale lines stand 43 mm apart",
                1.5 if low < 1.3 else 5,
            ),
        ),
        mount="push fit on the lever",
        refs=CAP_REFS,
        build=[
            "Take the body that both outlines share.",
            "Round the edges by 0.5 mm.",
            "Cut the groove and lay in the white strip.",
        ],
        unknown=["travel of the fader itself"],
        same_as=None if low < 1.3 else "fader_cap",
    )
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "plate",
    dict(
        w=t(118.0, "plate, edge to edge", 0.2),
        d=t(29.6, "plate, edge to edge", 0.2),
        h=est(2.0, "thinner than the top plate; the opened unit in the guide shows a bent sheet", 1),
    ),
    look=dict(type="plate"),
    dims=dict(
        opening_w=p(118.95, "cut-out in the top plate", 0.2),
        opening_d=p(30.5, "cut-out in the top plate", 0.2),
        corner_r=p(1.5, "corner", 0.4),
        slot_w=p(3.02, "slot across", 0.15),
        slot_len=p(57.3, "slot", 0.2),
        gap=p(0.45, "dark line round the plate, thin light edge at the rear and the front", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[118.0, 29.6, 2.0], r=1.5, bevel=0.2, colour="#161617"),
            dict(box=[57.3, 3.02, 9.0], r=1.45, at=[-0.03, 0, -3.0], cut=True),
        ],
        base="its own underside",
        c="drw",
        src="TOP+TP",
        tol=0.2,
    ),
    material="metal plate, painted",
    colour="#161617",
    finish="as the top plate, white scale lines",
    detail=["Lies flush in the top plate and carries the crossfader; two screws hold it, so that the fader can be changed."],
    refs=[
        ("TOP", "outline, slot, scale"),
        ("XFPIC", "close"),
        ("XFGUIDE", "the plate taken out, with the fader under it"),
        ("TP", SEEN),
        ("AB1", "edge and gap"),
    ],
    build=["Cut the plate and its slot.", "Place it flush with the top face."],
    unknown=["its bent edge under the plate"],
)

# ---- switches
P.part(
    "slide_frame",
    "Slide switch body in its window",
    "bezel",
    dict(w=t(11.35, "window across", 0.1), d=t(7.0, "window along", 0.1), h=est(1.0, "black body under the plate", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=t(11.35, "window", 0.1),
        opening_d=t(7.0, "window", 0.1),
        opening_corner_r=t(1.0, "window", 0.3),
        floor_below_panel=est(2.5, "black floor seen beside the knob in TP", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[11.3, 6.95, 0.8], r=1.0, colour="#060607")],
        base="floor of the window",
        c="est",
        src="TP",
        tol=1,
    ),
    material="black plastic",
    colour="#060607",
    finish="matt",
    refs=[("TOP", "window"), ("TP", SEEN), ("CAD44", "the same window"), ("AB1", "depth")],
    build=["Cut the window, put a black floor 2.5 mm below the panel."],
)
P.part(
    "slide_knob",
    "Slide switch knob",
    "switch",
    dict(w=t(5.3, "foot, along the travel", 0.15), d=t(6.4, "foot, across", 0.15), h=f(2.95, "top above the panel", 0.2)),
    look=dict(type="switch", style="slide", cap_color=SOFT),
    dims=dict(
        top_w=t(4.6, "flat top along the travel", 0.2),
        top_d=t(5.75, "flat top across", 0.2),
        mark_w=p(1.35, "white mark; the drawing has 1.1", 0.1),
        mark_d=p(5.2, "white mark; the drawing has 4.75", 0.15),
        shoulder_h=f(2.3, "where the sides begin to slope", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-2.65, -2.0], [2.65, -2.0], [2.65, 2.3], [2.3, 2.95], [-2.3, 2.95], [-2.65, 2.3]],
                d=6.4,
                within=dict(
                    pts=[[-3.2, -2.0], [3.2, -2.0], [3.2, 2.3], [2.87, 2.95], [-2.87, 2.95], [-3.2, 2.3]], d=6.0, turn=90
                ),
                colour=SOFT,
            ),
            dict(box=[1.35, 5.2, 0.05], at=[0, 0, 2.95], colour="#f4f4f4"),
        ],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.15,
    ),
    material="plastic",
    colour=SOFT,
    finish="satin black, white mark",
    motion=dict(kind="slide", axis="x", travel_mm=c(4.0, "two or three places", 0.6)),
    refs=[
        ("TOP", "plan"),
        ("FRONT_D", "outline seen from the front"),
        ("CAD44", "the same knob, true plan"),
        ("TP", "facets and white mark"),
        ("AB1", SEEN),
    ],
    build=["Extrude the outline, slope the four upper edges.", "Add the white mark."],
)
P.part(
    "lever_well",
    "Black well of an input lever",
    "bezel",
    dict(w=t(20.8, "slot", 0.15), d=t(7.0, "slot", 0.15), h=est(1.0, "black floor", 0.5)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=t(20.8, "slot", 0.15),
        opening_d=t(7.0, "slot", 0.15),
        opening_corner_r=t(3.45, "round ends", 0.15),
        floor_below_panel=est(5.0, "no floor can be seen in the pictures", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[20.7, 6.9, 1.0], r=3.4, colour="#050506")],
        base="floor of the well",
        c="est",
        src="TP",
        tol=1,
    ),
    material="black plastic",
    colour="#050506",
    finish="matt",
    refs=[
        ("TOP", "slot"),
        ("TP", "bright cut edge of the plate"),
        ("AB1", "the lever in its slot"),
        ("TOP80", "the same slot at double resolution"),
    ],
    build=["Cut the slot with round ends; its edge shows as a light line 0.3 mm wide."],
)
LEVER = 11.0  # the drawing shows a shorter lever that leans by 32 degrees (corners of its tip 5.2 and 2.7 above the panel); the photos count here
P.part(
    "lever",
    "Input select lever",
    "lever",
    dict(
        dia=t(4.7, "across the lever, the same in BA and AB1", 0.15),
        h=photo(14.0, "BA+AB1+PP", "from 3 mm under the panel to the end, which stands 11.0 above the panel", 0.4),
    ),
    look=dict(type="switch", style="toggle", cap_color="#161618"),
    dims=dict(
        above_panel=photo(LEVER, "BA+AB1+PP", "upright lever, three photos with solved cameras agree within 0.3", 0.3),
        lean_deg=photo(29, "AB1", "to each side, lever of channel 2", 2),
        pivot_below_panel=photo(10.0, "AB1", "turning point, from the place of the leaning tip", 1.5),
        end_round=photo(0.4, "AB1", "bright round edge of the flat end", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[4.7, 14.0], bevel=0.4, colour="#161618")],
        base="3 mm under the top face",
        c="photo",
        src="BA+AB1+PP",
        tol=0.3,
    ),
    material="black plastic or black anodised metal",
    colour="#161618",
    finish="satin, smooth, one bright streak along it",
    detail=["A plain round pin with a flat end and a small round edge."],
    refs=[
        ("AB1", "three levers upright, one leaning"),
        ("BA", "from behind"),
        ("PP", "against the light"),
        ("TOP", "round end from above"),
        ("REAR_D", "leaning, drawn shorter"),
    ],
    build=[
        "Cylinder with a flat end, edge rounded by 0.4 mm.",
        "Three places: 29 degrees to the left, upright, 29 degrees to the right.",
    ],
    motion=dict(kind="flip", axis="x", range_deg=photo(58, "AB1", "three places", 4)),
)

# ---- keys
P.part(
    "key_cue",
    "CUE key",
    "button",
    dict(w=t(14.15, "key", 0.1), d=t(9.2, "key", 0.1), h=f(2.1, "top above the panel", 0.15)),
    look=dict(type="button", style="lit", light=CUE_LIT, cap_color=CUE_LIT),
    dims=dict(
        corner_r=t(1.9, "key", 0.2),
        top_edge=est(0.4, "soft bright edge in PP", 0.2),
        opening_w=t(15.0, "hole in the plate", 0.15),
        opening_d=t(10.2, "hole in the plate", 0.15),
        opening_corner_r=t(2.4, "hole in the plate", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -2.0], [0, 1.7], [0.12, 1.98], [0.4, 2.1]], w=14.15, d=9.2, r=1.9, colour=CUE_LIT, glow=0.45)],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.12,
    ),
    material="translucent plastic",
    colour=CUE_LIT,
    finish="satin, lit from inside",
    light=dict(colour="#5db4e6", where="the whole key, brighter in the middle", off="light grey-lilac, #a9b4c8"),
    motion=dict(kind="press", axis="z", travel_mm=TACT),
    printed="the word CUE in black",
    refs=[
        ("TOP", "plan"),
        ("FRONT_D", "height"),
        ("TP", "lit, from above"),
        ("DSTP", "switched off"),
        ("PP", "lit, sides"),
        ("FXPIC", "lit, close"),
    ],
    build=["Rounded box with soft edges.", "Print the word CUE on it."],
)


def key_round(id, name, lit, off, refs):
    P.part(
        id,
        name,
        "button",
        dict(dia=t(10.1, "key", 0.1), h=f(2.1, "middle of the top above the panel", 0.15)),
        look=dict(type="button", style="round_icon", light=lit),
        dims=dict(
            edge_h=f(1.7, "outer edge above the panel", 0.2),
            top_print_dia=t(8.04, "black disc", 0.1),
            opening_dia=p(11.0, "hole in the plate, 10.8 to 11.4", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[[0, -2.0], [5.05, -2.0], [5.05, 1.35], [4.75, 1.75], [4.02, 1.95], [2.0, 2.04], [0, 2.06]],
                    colour=lit,
                    glow=0.4,
                ),
                dict(rz=[[0, 1.8], [4.02, 1.8], [4.02, 1.98], [2.0, 2.08], [0, 2.1]], colour="#0e1412"),
            ],
            base="top face",
            c="drw",
            src="TOP+FRONT_D",
            tol=0.12,
        ),
        material="clear plastic, top printed black",
        colour=lit,
        finish="satin ring, glossy black disc",
        light=dict(colour=lit, where="the ring" + (" and the arrow" if "BEATS" in name else ""), off=off),
        motion=dict(kind="press", axis="z", travel_mm=TACT),
        printed="black disc" + ("; an arrow left clear on each key" if "BEATS" in name else "; no word on the key"),
        refs=refs,
        build=["Revolve the outline.", "Add the black disc."],
    )


RK = [
    ("TOP", "plan"),
    ("FRONT_D", "height and slightly domed top"),
    ("TP", "lit, from above"),
    ("DSTP", "switched off"),
    ("AB1", "from the side"),
]
key_round("key_round_green", "Round key, green ring (BEATS up and down, FADER START)", KEY_GREEN, "light grey-lilac ring", RK)
key_round("key_round_blue", "Round key, light blue ring (XF START)", KEY_BLUE, "light grey-lilac ring", RK)
P.part(
    "fx_dish",
    "Ring round the effect ON key",
    "bezel",
    dict(dia=t(23.64, "outer edge", 0.1), h=f(1.75, "inner edge above the panel", 0.15)),
    look=dict(type="ring"),
    dims=dict(
        edge_h=f(0.9, "outer edge above the panel", 0.1),
        inner_dia=t(17.28, "round the key", 0.15),
        slope_dia=f(18.4, "where the slope ends at the top", 0.2),
        opening_dia=est(20.0, "hidden under the ring", 2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[8.64, -1.0], [11.82, 0.0], [11.82, 0.9], [9.2, 1.75], [8.75, 1.75], [8.64, 1.6], [8.64, -1.0]],
        base="top face",
        c="drw",
        src="FRONT_D+TOP",
        tol=0.15,
    ),
    material="plastic",
    colour=GLOSS,
    finish="glossy black",
    refs=[("FRONT_D", "side outline"), ("TOP", "plan"), ("TP", SEEN), ("FXPIC", "close"), ("AB1", "slope and edge")],
    build=["Revolve the outline."],
)
P.part(
    "key_fx_on",
    "Effect ON key",
    "button",
    dict(dia=t(16.4, "lit ring, outer edge", 0.15), h=f(3.0, "middle of the top above the panel", 0.15)),
    look=dict(type="button", style="transport", light=KEY_GREEN),
    dims=dict(edge_h=f(2.05, "outer edge of the top, 1.9 to 2.2", 0.2), top_print_dia=t(12.04, "black disc", 0.1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, -2.0], [8.2, -2.0], [8.2, 1.4], [7.7, 2.1], [6.0, 2.62], [3.0, 2.9], [0, 2.95]],
                colour=KEY_GREEN,
                glow=0.5,
            ),
            dict(rz=[[0, 2.5], [6.02, 2.5], [6.02, 2.66], [3.0, 2.95], [0, 3.0]], colour="#04150f"),
        ],
        base="top face",
        c="drw",
        src="FRONT_D+TOP",
        tol=0.15,
    ),
    material="clear plastic, top printed black",
    colour=KEY_GREEN,
    finish="satin ring, glossy disc",
    light=dict(colour=KEY_GREEN, where="ring and the word ON", off="light grey-lilac ring"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual for a large key", 0.4)),
    printed="black disc with the word ON left clear",
    refs=[
        ("FRONT_D", "side outline"),
        ("TOP", "plan"),
        ("TP", "lit, from above"),
        ("DSTP", "switched off; the cap sits turned round there"),
        ("FXPIC", "lit, close"),
        ("PP", "lit, side"),
    ],
    build=["Revolve the outline.", "Add the black disc with the word left open."],
)


# ---- lamps, meters, display
def lamp(id, name, r0, h, lit, off, c_, src, refs, why):
    P.part(
        id,
        name,
        "led",
        dict(dia=t(2 * r0, "lens", 0.1), h=(f(h, why, 0.15) if c_ == "drw" else est(h, why, 0.2))),
        look=dict(type="lamp", style="led", light=lit),
        dims=dict(opening_dia=t(2 * r0 + 0.05, "hole", 0.15)),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[
                        [0, -1.5],
                        [r0, -1.5],
                        [r0, 0.1],
                        [round(0.77 * r0, 2), round(0.75 * h, 2)],
                        [round(0.4 * r0, 2), h],
                        [0, h],
                    ],
                    colour=lit,
                    glow=0.8,
                )
            ],
            base="top face",
            c=c_,
            src=src,
            tol=0.15,
        ),
        material="clear plastic lens",
        colour=off,
        finish="glossy",
        light=dict(colour=lit, where="whole lens, brightest in the middle", off="dark, clear"),
        refs=refs,
        build=["Revolve the outline."],
    )


lamp(
    "led_peak",
    "PEAK lamp",
    1.7,
    0.45,
    "#ff3b3f",
    "#4a1416",
    "drw",
    "TOP+FRONT_D",
    [("TOP", "plan"), ("FRONT_D", "height"), ("TP", "lit red"), ("DSTP", "off")],
    "above the panel",
)
lamp(
    "led_filter",
    "SOUND FILTER lamp",
    1.53,
    0.45,
    "#8fe36a",
    "#2c3a26",
    "est",
    "TOP",
    [("TOP", "plan"), ("TP", "lit light green"), ("EQPIC", "lit, close"), ("DSTP", "off")],
    "as the PEAK lamp; hidden behind the knobs in the drawings",
)
P.part(
    "meter_lens",
    "Level meter window",
    "lens",
    dict(w=t(5.2, "window", 0.1), d=t(75.6, "window", 0.15), h=f(0.8, "above the panel", 0.15)),
    look=dict(type="led_meter", style="dark window"),
    dims=dict(
        corner_r=t(2.6, "round ends", 0.1),
        opening_w=p(6.35, "slot in the plate", 0.15),
        opening_d=p(76.2, "slot in the plate", 0.15),
        opening_corner_r=p(3.15, "slot in the plate", 0.2),
        top_edge=f(0.7, "round shoulders", 0.2),
        leds_below_window_top=est(1.2, "the fields lie behind the smoky window", 0.8),
        led_w=p(2.0, "lit field", 0.1),
        led_d=p(5.0, "lit field", 0.15),
        led_pitch=p(6.02, "field to field", 0.02),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -2.0], [0, 0.2], [0.25, 0.55], [0.7, 0.8]], w=5.2, d=75.6, r=2.6, colour="#15100e", alpha=0.35)],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.12,
    ),
    material="smoky clear plastic",
    colour="#15100e",
    finish="glossy",
    light=dict(
        colour="#a5d62a, #ffd24a, #e8231c",
        where="twelve fields behind the window: 2 red at the rear, 2 amber, 8 yellow-green",
        off="grey-brown fields",
    ),
    refs=[
        ("TOP", "plan, twelve fields"),
        ("FRONT_D", "height"),
        ("TP", "ten fields lit, the two red ones off"),
        ("DSTP", "all off"),
        ("EQPIC", "close"),
        ("DYK", "close, tilted"),
    ],
    build=["Long window with round ends in a slot with a bright cut edge.", "Twelve lamps behind it."],
)
P.part(
    "display_window",
    "Display window",
    "lens",
    dict(w=t(47.4, "window", 0.2), d=t(129.2, "window", 0.2), h=f(0.3, "above the panel", 0.1)),
    look=dict(type="bezel", style="glass"),
    dims=dict(
        corner_r=t(3.5, "corner", 0.4),
        screen_below_top=est(1.0, "the text display and the segment glass look close under the surface in FXPIC", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[47.4, 129.2, 0.3], r=3.5, bevel=0.08, colour="#060607")],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.15,
    ),
    material="clear plastic, printed black from behind",
    colour="#060607",
    finish="high gloss, mirrors the light (grey field at the upper right in TP is a reflection)",
    detail=["White frame, the field EFFECTS / PARAM and a partner's word are printed behind the surface."],
    refs=[
        ("TOP", "outline"),
        ("DISP_D", "close, every field lit"),
        ("TP", SEEN),
        ("FXPIC", "close"),
        ("PP", "gloss"),
        ("DSTP", "switched off"),
    ],
    build=["Glossy black plate with two clear fields for the displays."],
)
P.part(
    "lcd_text",
    "Text display, 2 lines of 8 characters",
    "display",
    dict(w=p(34.78, "dark field", 0.2), d=p(16.6, "dark field", 0.2), h=est(0.3, "only its surface shows", 0.2)),
    look=dict(type="display", style="lcd"),
    dims=dict(
        cell_w=p(3.1, "one character", 0.1),
        cell_h=p(5.7, "one character", 0.1),
        cell_pitch=p(3.58, "character to character", 0.05),
        line_pitch=p(5.95, "line to line", 0.1),
        dots_across=5,
        dots_down=8,
    ),
    material="dot matrix LCD, white dots on grey cells",
    colour="#1d2122",
    finish="glossy",
    light=dict(colour="#eef0ef", where="dots of the letters; the 16 cells show as grey fields", off="black field"),
    refs=[("DISP_D", "16 cells"), ("TP", "lit: LOOP ROLL"), ("FXPIC", "lit, close")],
    build=["Dark plane, 16 grey cells, letters as light."],
)
P.part(
    "lcd_fx",
    "Segment display",
    "display",
    dict(w=p(26.1, "glass", 0.2), d=p(74.9, "glass", 0.2), h=est(0.3, "only its surface shows", 0.2)),
    look=dict(type="display", style="lcd"),
    dims=dict(
        digit_h=drw(7.0, "DISP_D", "figures", 0.1), digit_h_photo=p(7.09, "figures 128.0", 0.1), corner_r=p(1.5, "glass", 0.4)
    ),
    material="LCD, light signs on a black ground",
    colour="#131214",
    finish="glossy",
    light=dict(
        colour="#f4f5fb, #d46e5a",
        where="bars, figures and signs: white; tempo figures, channel fields and beat fields orange",
        off="black field",
    ),
    refs=[("DISP_D", "every field lit"), ("TP", "lit"), ("FXPIC", "lit, close"), ("DSTP", "off")],
    build=["Dark plane with the drawn fields as light."],
)


# ---- sockets on the top
def rca(barrel, insert, hole, long, base, flat=0.8):
    "gold barrel with a rolled edge, coloured insert, black collar"
    b, i, q = barrel / 2, insert / 2, hole / 2
    return (
        [
            dict(rz=[[0, 0], [base / 2, 0], [base / 2, flat], [b + 0.35, flat + 0.2], [0, flat + 0.2]], colour="#0c0c0d"),
            dict(
                rz=[[i, 0.6], [b, 0.6], [b, long - 0.55], [b - 0.25, long - 0.1], [b - 0.6, long], [i, long - 0.2], [i, 0.6]],
                colour="#c9a35a",
                metal=True,
            ),
        ],
        dict(rz=[[q, 0.6], [i, 0.6], [i, long - 0.35], [q + 0.06, long - 0.35], [q, 0.6]]),
        dict(cyl=[round(hole + 0.1, 2), 0.2], at=[0, 0, flat + 0.12], colour="#040404"),
    )


def rca_solids(colour, *a):
    x, y, z = rca(*a)
    return [dict(y, colour=colour), *x, z]  # the coloured insert first: the builder gives the first piece the colour of the style


for col, code, word in (("white", "#eceae6", "white"), ("blue", "#8fcdf2", "light blue")):
    P.part(
        f"rca_top_{col}",
        f"AUX socket on the top, RCA, {word}",
        "socket",
        dict(dia=t(8.25, "barrel", 0.1), h=f(5.3, "end above the panel", 0.15)),
        look=dict(type="socket", style="rca_white" if col == "white" else "rca", ring_color="#c9a35a", insert_color=code),
        dims=dict(
            hole_dia=t(3.36, "hole", 0.1),
            insert_dia=t(6.4, "coloured insert, 6.2 to 6.8", 0.3),
            opening_dia=p(10.7, "round opening in the plate, bright edge", 0.2),
        ),
        profile=dict(
            kind="solids",
            solids=rca_solids(code, 8.25, 6.4, 3.36, 6.3, 10.4),
            base="1.0 under the top face",
            c="drw",
            src="TOP+FRONT_D",
            tol=0.15,
        ),
        material="gold-plated barrel, plastic insert",
        colour="#c9a35a",
        finish="polished, rolled front edge",
        detail=["The black foot of the socket lies in a round opening of the plate."],
        standard="rca-jack",
        refs=[
            ("TOP", "rings"),
            ("FRONT_D", "height"),
            ("TP", "gold, white and light blue"),
            ("DSTP", "a real unit"),
            ("AB1", "from the side"),
        ],
        build=["Revolve barrel, insert and foot."],
    )
LOBES = [(-4.1, -0.05), (4.1, -0.05), (0.0, 4.15)]
P.part(
    "combo_mic",
    "MIC 1 combo socket",
    "socket",
    dict(dia=t(23.5, "ring, outer edge", 0.15), h=f(1.15, "ring above the panel", 0.15)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        ring_in_dia=t(20.4, "inner edge of the ring", 0.2),
        insert_dia=p(16.0, "disc with the opening", 0.15),
        middle_dia=p(7.8, "middle part of the opening", 0.3),
        lobe_dia=p(2.8, "three round lobes for the pins", 0.2),
        lobe_r=p(4.12, "lobes from the middle", 0.15),
        gap_w=p(6.0, "the ring is open at the rear for the release tab", 0.3),
        opening_dia=est(23.0, "the ring hides the edge of the hole", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[10.2, -0.5], [11.75, 0.0], [11.75, 0.85], [11.45, 1.15], [10.45, 1.15], [10.2, 0.9], [10.2, -0.5]],
                colour="#3a3a3d",
            ),
            dict(box=[6.0, 4.0, 4.0], at=[-0.1, -11.0, -1.0], cut=True),
            dict(cyl=[8.0 * 2, 3.0], at=[0, 0, -2.4], colour="#39393c"),
            dict(cyl=[7.8, 4.0], at=[0, 0, -1.4], cut=True),
        ]
        + [dict(cyl=[2.8, 6.0], at=[x, y, -1.6], cut=True) for x, y in LOBES]
        + [
            dict(cyl=[23.0, 0.4], at=[0, 0, -2.8], colour="#08080a"),
            dict(rz=[[0, -1.9], [1.6, -1.9], [3.85, -1.35], [3.85, -1.5], [0, -2.1]], colour="#55555a"),
            dict(box=[5.2, 3.0, 1.2], at=[0, -10.6, -1.0], r=0.4, colour="#0b0b0d"),
        ],
        base="top face",
        c="drw",
        src="TOP+TP",
        tol=0.25,
    ),
    material="black plastic, looks dark grey in light",
    colour="#39393c",
    finish="satin",
    detail=[
        "Dark round gap between ring and disc; release tab in the open part of the ring at the rear.",
        "Raised figures 2 (rear), 1 (right), 3 (front) beside the holes and a maker's word on the disc: leave the word out.",
        "The real unit under the dust cover (DSTP) has another combo socket: one round hole of 7.4 mm, contacts in three square windows, four small round holes; same ring and same place.",
    ],
    standard="xlr-combo",
    refs=[
        ("TP", "ring, gap, disc and three-lobed opening"),
        ("TOP", "rings"),
        ("TOP80", "rings at double resolution"),
        ("DSTP", "a real unit with another type of socket"),
        ("PP", SEEN),
    ],
    build=["Ring with its gap at the rear.", "Sunk disc with the three-lobed opening.", "Release tab."],
)
P.part(
    "jack_635",
    "Headphone jack on the top",
    "socket",
    dict(
        dia=t(10.52, "black rim", 0.1),
        h=f(0.75, "rim above the panel; hidden by keys in this drawing, read on the sister's", 0.25),
    ),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(
        hole_dia=t(6.46, "hole", 0.1),
        ring_out_dia=p(8.8, "gold ring, outer edge", 0.2),
        ring_in_dia=p(7.0, "gold ring, inner edge", 0.2),
        opening_dia=p(11.6, "hole in the plate, light arc round the rim", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[3.5, -5.0], [5.26, -5.0], [5.26, 0.45], [4.95, 0.75], [4.4, 0.75], [4.4, -1.0], [3.5, -1.0], [3.5, -5.0]],
                colour="#1a1a1b",
            ),
            dict(
                rz=[[3.23, -6.0], [4.4, -6.0], [4.4, 0.6], [4.1, 0.8], [3.5, 0.55], [3.23, -0.4], [3.23, -6.0]],
                colour="#c5a262",
                metal=True,
            ),
            dict(cyl=[6.46, 0.2], at=[0, 0, -6.0], colour="#030303"),
            dict(box=[2.8, 0.5, 2.0], at=[0, 2.75, -3.2], colour="#d9b98a", metal=True),
        ],
        base="top face",
        c="drw",
        src="TOP+TP",
        tol=0.2,
    ),
    material="black plastic rim, gold-plated ring and contact",
    colour="#1a1a1b",
    finish="satin rim, bright ring",
    standard="jack-6-35",
    refs=[("TOP", "rings"), ("TP", "gold ring and contact"), ("DSTP", "a real unit"), ("AB1", SEEN)],
    build=["Revolve rim and ring.", "Small contact inside at the front."],
)

# ---- screws
cross = lambda dia, z, deep=0.5, turn=0, part=0.5: [
    dict(box=[round(part * dia, 2), round(0.13 * dia, 2), 1.5], at=[0, 0, round(z - deep, 3)], turn=turn, cut=True),
    dict(box=[round(0.13 * dia, 2), round(part * dia, 2), 1.5], at=[0, 0, round(z - deep, 3)], turn=turn, cut=True),
]


def screw(
    id,
    name,
    dia,
    h,
    colour,
    finish,
    refs,
    src,
    tol=0.15,
    extra=(),
    dims=None,
    metal=False,
    detail=(),
    turn=20,
    rz=None,
    build=None,
    part=0.5,
):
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
                        [float(dia) / 2, round(float(h) * 0.35, 3)],
                        [round(float(dia) * 0.42, 3), round(float(h) * 0.72, 3)],
                        [round(float(dia) * 0.28, 3), round(float(h) * 0.93, 3)],
                        [0, float(h)],
                    ],
                    colour=colour,
                    metal=metal,
                )
            ]
            + cross(float(dia), float(h), min(0.9, 0.75 * float(h)), turn, part)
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
        build=build or ["Head by its outline, cross recess (Phillips)."],
    )


screw(
    "screw_top",
    "Screw of the top plate",
    t(5.0, "head, 4.8 to 5.2", 0.2),
    f(0.65, "domed head above the panel", 0.15),
    "#1c1c1d",
    "black",
    [("TOP", "place and size"), ("TOP80", "at double resolution"), ("TP", SEEN), ("AB1", "domed head from the side")],
    ("drw", "TOP+FRONT_D"),
)
screw(
    "screw_xf",
    "Screw of the crossfader plate",
    t(5.46, "head", 0.1),
    f(0.7, "domed head above the plate", 0.2),
    "#1c1c1d",
    "black",
    [("TOP", "place and size"), ("TOP80", "at double resolution"), ("XFPIC", SEEN), ("TP", SEEN)],
    ("drw", "TOP+FRONT_D"),
)
