# ---- 3b. pieces on the walls: x to the right and y downward as somebody sees that wall, height = out of the wall -------------
NICKEL, DARKNICKEL, BLACKPL = "#d3cfc8", "#6f6d69", "#0e0e0f"
q7 = lambda v, how, tol=0.25: photo(v, "BA", how + ", first read on the sister mixer RMX-22i with the same piece", tol)


def cross(dia, h, deep, turn, wide=0.9):
    "cross recess for a Phillips driver"
    L = round(0.59 * dia, 2)
    return [
        dict(box=[L, wide, deep + 1], at=[0, 0, round(h - deep, 3)], turn=turn, cut=True),
        dict(box=[wide, L, deep + 1], at=[0, 0, round(h - deep, 3)], turn=turn, cut=True),
        dict(cyl=[round(0.5 * dia, 2), 0.05], at=[0, 0, round(h - deep, 3)], colour="#040404"),
    ]


SCREW_REFS = [("REAR_D", "heads and places"), ("BA", SEEN), ("B_REAR", "straight on")]
P.part(
    "screw_top",
    "Sunk screw of the top plate",
    "screw",
    dict(dia=t(6.0, "bright sunk ring round the head", 0.1), h=est(0.05, "flush with the plate", 0.2)),
    look=dict(type="screw"),
    dims=dict(
        head_dia=t(5.0, "black head"), cross_w=t(2.7, "cross recess", 0.2), rim=t(0.5, "bright sunk ring between head and plate")
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [3.0, 0.02], [0, 0.02]], colour="#d9d2c6", metal=True),
            dict(rz=[[0, 0], [2.5, 0], [2.5, 0.03], [2.3, 0.05], [0, 0.05]], colour="#19191a", metal=True),
        ]
        + [dict(box=[2.7, 0.75, 0.02], at=[0, 0, 0.045], turn=a, colour="#040404") for a in (28, 118)],
        base="top face",
        c="drw",
        src="TOP_D+TP",
        tol=0.15,
    ),
    material="steel",
    colour="#19191a",
    finish="black, glossy",
    detail=[
        "Cross recess (Phillips); every screw stands at its own angle.",
        "A bright bare ring, the sunk edge of the hole, shows round every head, also in the black part (TP, B_KEYS).",
    ],
    refs=[
        ("TOP_D", "heads and places"),
        ("TP", SEEN),
        ("B_KEYS", "one between the effect keys, close"),
        ("B_HALF", "on the bare metal"),
    ],
    build=["Flat sunk head with cross recess."],
)


def pan(id, name, dia, h, tone, detail, refs, dims, dish=None, turn=20):
    s = [
        dict(
            rz=[[0, 0], [dia / 2, 0], [dia / 2, 0.45 * h], [0.43 * dia, 0.78 * h], [0.28 * dia, h], [0, h]],
            colour="#1a1a1b",
            metal=True,
        )
    ] + cross(dia, h, min(1.2, 0.7 * h), turn)
    if dish:
        for q in s:
            q["at"] = [*(q.get("at") or [0, 0, 0])[:2], round((q.get("at") or [0, 0, 0])[2] - dish, 3)]
        s = [
            dict(
                rz=[[4.35, 0.0], [4.35, -1.0], [2.0, -1.7], [2.0, -dish], [3.45, -dish], [4.2, -0.12], [4.35, 0.0]], colour=BLACK
            )
        ] + s
    P.part(
        id,
        name,
        "screw",
        tone,
        look=dict(type="screw"),
        dims=dims,
        profile=dict(kind="solids", solids=s, base="wall", c="photo", src=refs[0][0], tol=0.4),
        material="steel",
        colour="#1a1a1b",
        finish="black, glossy",
        detail=detail,
        refs=refs,
        build=["Round head by its outline, cross recess (Phillips)."]
        + (["Press a round dish into the wall, set the screw at its bottom."] if dish else []),
    )


pan(
    "screw_wall",
    "Screw with round head in the walls",
    5.9,
    2.0,
    dict(
        dia=r(6.27, "heads as drawn; the photos of the sister mixer give 5.6", 0.7),
        h=q7(2.0, "side of the head seen from above", 0.5),
    ),
    [
        "One kind on all walls: 2 at the upper edge of the front wall, 2 beside the microphone socket, 14 of this size on the rear panel, 1 near the rear edge of each side; the clamp's screw is the same.",
        "Every screw stands at its own angle.",
    ],
    SCREW_REFS + [("FR", "front wall"), ("S33_R", "side, sister mixer")],
    dict(cross_w=q7(3.3, "cross recess", 0.3)),
)
pan(
    "screw_dish",
    "Screw in a pressed dish in the sides",
    5.6,
    1.2,
    dict(
        dia=photo(8.7, "S33_R", "round dish, six of them, 8.0 to 9.0", 0.7),
        h=est(0.5, "the head stands at about the wall's surface", 0.5),
    ),
    [
        "The wall is pressed inward to a round dish and the screw sits at its bottom.",
        "Three in each side, 10 mm under the plate. Seen on the sister mixer RMX-33i with the same case; hidden under the plate in all photos of this mixer.",
    ],
    [("S33_R", "right side"), ("S33_L", "left side"), ("PP", "the same wall of this mixer, the dishes hidden by the plate")],
    dict(
        head_dia=photo(5.6, "S33_R", "screw head", 0.6),
        dish_deep=est(0.7, "as measured on the sister mixer RMX-44 BT", 0.4),
        cross_w=est(3.3, "as the other screws of the walls", 0.4),
    ),
    dish=0.7,
)

pan(
    "screw_small",
    "Small screw over the USB port",
    3.35,
    1.2,
    dict(dia=r(3.35, "head", 0.1), h=est(1.2, "round head like the others, smaller", 0.4)),
    ["One, 9.0 above the middle of the USB port."],
    [("REAR_D", "head, cross and place"), ("BA", SEEN), ("B_REAR", "straight on")],
    dict(cross_w=r(2.0, "cross recess", 0.2)),
)


def rca(insert, out):
    return [
        dict(
            rz=[[5.05, 0.0], [5.75, 0.0], [5.75, 0.25], [5.6, 0.4], [5.2, 0.4], [5.05, 0.2], [5.05, 0.0]],
            colour=DARKNICKEL,
            metal=True,
        ),
        dict(rz=[[0, 0], [5.05, 0], [5.05, 0.1], [4.8, 0.1], [4.8, 0.55], [4.3, 0.75], [0, 0.75]], colour=BLACKPL),
        dict(
            rz=[
                [3.1, 0.5],
                [4.02, 0.5],
                [4.02, out - 0.6],
                [3.85, out - 0.12],
                [3.5, out],
                [3.2, out - 0.1],
                [3.1, out - 0.3],
                [3.1, 0.5],
            ],
            colour=NICKEL,
            metal=True,
        ),
        dict(rz=[[1.65, 0.6], [3.1, 0.6], [3.1, out - 0.35], [2.1, out - 0.35], [1.65, out - 0.95], [1.65, 0.6]], colour=insert),
        dict(cyl=[3.3, 0.1], at=[0, 0, 0.75], colour="#030303"),
        dict(box=[0.4, 2.2, 1.2], at=[0, 0, 0.8], colour="#5a4a3a", metal=True),
    ]


def rca_flange(insert, out):
    inside = rca(insert, out)
    return (
        [
            inside[3],  # the coloured insert stands first: the builder tints the first piece red or white
            dict(rz=[[0, 0], [5.25, 0], [5.25, 0.08], [0, 0.08]], colour="#050505"),
            dict(
                rz=[[4.0, 0], [4.75, 0], [4.75, 1.05], [4.55, 1.3], [4.35, 1.3], [4.35, 0.9], [4.0, 0.9], [4.0, 0]],
                colour=NICKEL,
                metal=True,
            ),
            dict(box=[1.6, 1.4, 2.0], at=[-3.1, -3.3, 0.35], turn=-43, cut=True),
            dict(box=[1.5, 1.1, 0.9], at=[-3.05, -3.25, 0.1], turn=-43, colour="#080808"),
        ]
        + [inside[2]]
        + inside[4:]
    )


RCA_OUT = 6.0
RCA_REFS = [
    ("REAR_D", "rings and places"),
    ("BA", "foot, notch, sleeve, close"),
    ("B_REAR", "straight on, PHONO pairs closed with black caps"),
    ("U_REAR", "used unit"),
]
for col, code in (("white", "#e8e8ec"), ("red", "#d3323c")):
    P.part(
        f"rca_{col}",
        f"RCA socket with bright stepped foot, {col}",
        "socket",
        dict(dia=r(8.0, "sleeve"), protrude=q7(RCA_OUT, "length by the shift between base and end", 0.6)),
        look=dict(type="socket", style=f"rca_{col}"),
        dims=dict(
            foot_dia=r(9.5, "bright foot"),
            foot_h=q7(1.3, "bright foot", 0.4),
            hole_in_panel_dia=r(10.5, "dark gap round the foot"),
            notch_w=q7(1.6, "black notch in the foot", 0.3),
            insert_dia=r(6.0, "coloured ring at the end", 0.2),
            hole_dia=photo(3.3, "BA", "hole; the drawing shows 4.0 with its bevel", 0.4),
        ),
        profile=dict(kind="solids", solids=rca_flange(code, RCA_OUT), base="wall", c="drw", src="REAR_D+BA", tol=0.3),
        material="nickel-plated sleeve and foot, plastic insert",
        colour=NICKEL,
        finish="polished",
        standard="rca-jack",
        detail=[
            "All twelve sockets are this kind: a bright stepped foot with one black notch, turned to another side at every socket.",
            "New units carry black rubber caps, about 12 mm wide and 9 mm long, on the four PHONO sockets (B_REAR, B_TOP); they pull off.",
        ],
        refs=RCA_REFS,
        build=["Revolve foot, sleeve and insert, cut the notch."],
    )
P.part(
    "jack_black",
    "3.5 mm socket, black",
    "socket",
    dict(dia=r(7.5, "ring", 0.2), protrude=q7(1.4, "ring out of the wall", 0.4)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(hole_dia=r(3.5, "hole", 0.1), funnel_dia=q7(5.0, "step inside the ring", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.75, 0], [3.75, 0], [3.75, 1.1], [3.45, 1.4], [2.9, 1.4], [2.5, 0.95], [2.1, 0.85], [1.75, 0.6], [1.75, 0]],
                colour="#141415",
            ),
            dict(cyl=[3.6, 0.1], colour="#020202"),
        ],
        base="wall",
        c="drw",
        src="REAR_D+TH_REAR",
        tol=0.3,
    ),
    material="black plastic",
    colour="#141415",
    finish="glossy",
    standard="jack-3-5",
    detail=["Used twice, for CONTROL of both channels."],
    refs=[("REAR_D", "rings"), ("BA", "close"), ("B_REAR", "straight on")],
    build=["Revolve the ring with its stepped funnel."],
)
P.part(
    "gnd_post",
    "GND post",
    "terminal",
    dict(
        dia=r(7.4, "knurled head", 0.1),
        protrude=t(11.1, "the end stands 1.96 behind the plate, the wall 9.1 in front of the plate's edge", 0.5),
    ),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        slot_w=q7(1.3, "slot across the end", 0.3),
        foot_ring_dia=q7(7.9, "thin ring at the wall", 0.3),
        knurl_count=est(27, "teeth counted on the sister mixer RMX-22i", 4),
        knurl_deep=q7(0.3, "teeth", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [3.95, 0],
                    [3.95, 0.35],
                    [2.6, 0.35],
                    [2.6, 0.7],
                    [3.72, 0.7],
                    [3.72, 10.75],
                    [3.45, 11.1],
                    [0, 11.1],
                ],
                colour=NICKEL,
                metal=True,
            )
        ]
        + [
            dict(
                box=[0.42, 0.6, 12.0],
                at=[round(3.72 * math.sin(2 * math.pi * k / 27), 3), round(-3.72 * math.cos(2 * math.pi * k / 27), 3), 0.7],
                turn=round(360 * k / 27, 2),
                cut=True,
            )
            for k in range(27)
        ]
        + [dict(box=[1.3, 9.0, 3.0], at=[0, 0, 9.6], turn=62, cut=True)],
        base="wall",
        c="drw",
        src="TOP_D+REAR_D",
        tol=0.3,
    ),
    material="nickel-plated steel",
    colour=NICKEL,
    finish="bright, straight knurl along the whole head, slot across the end",
    detail=["Every post stands at its own angle; the end is a little domed (top view of the drawing)."],
    refs=[
        ("REAR_D", "head and slot"),
        ("TOP_D", "length: it is all that stands out behind the plate"),
        ("BA", "knurl and slot, close"),
        ("B_REAR", "straight on"),
    ],
    build=["Turned post, 27 grooves, slot across the end."],
)
XL = [
    dict(rz=[[8.6, 0], [11.15, 0], [11.15, 0.8], [10.85, 1.1], [9.0, 1.1], [8.6, 0.7], [8.6, 0]], colour="#1b1b1c"),
    dict(cyl=[17.2, 0.12], colour="#070707"),
]
P.part(
    "xlr_male",
    "XLR plug, male",
    "socket",
    dict(dia=r(22.3, "ring", 0.1), protrude=q7(1.1, "ring out of the wall", 0.3)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        cup_dia=q7(17.2, "inner edge of the ring", 0.3),
        pin_dia=q7(2.3, "pins", 0.2),
        pin_circle_r=q7(4.0, "pins from the middle", 0.15),
        recess=est(12, "the pins stand in a deep cup; its floor is not visible", 4),
        flat=q7(1.0, "the ring is cut away toward its two screws", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=XL
        + [
            dict(cyl=[7.0, 3.0], at=[round(9.87 * 1.06, 2), round(-9.9 * 1.06, 2), 0.4], cut=True),
            dict(cyl=[7.0, 3.0], at=[round(-9.87 * 1.06, 2), round(9.9 * 1.06, 2), 0.4], cut=True),
        ]
        + [
            dict(cyl=[2.3, 0.6], at=[x, y, 0.05], bevel=0.5, colour="#c9a35a", metal=True)
            for x, y in ((0, -4.0), (-4.0, 0), (0, 4.0))
        ]
        + [
            dict(box=[0.35, 5.0, 0.5], at=[8.05, 0.2, 0.1], colour="#d8d6d2", metal=True),
            dict(box=[1.2, 1.6, 0.3], at=[-7.6, -3.2, 0.1], colour="#55544f", metal=True),
        ],
        base="wall",
        c="photo",
        src="BA+REAR_D",
        tol=0.3,
    ),
    material="black plastic, gold-plated pins with round ends",
    colour="#1b1b1c",
    finish="satin ring, dark cup",
    detail=[
        "Pins at the top, the left and the bottom as seen from behind; a bright contact strip at the right edge of the cup.",
        "In this drawing the pins are shown as short stubs on a dark floor: in the true socket they stand in a cup about 12 deep.",
        "A small round maker's sign lies in the cup: leave it out.",
    ],
    standard="xlr-male",
    refs=[("REAR_D", "ring, pins and place"), ("BA", "pins, ring, close"), ("B_REAR", "straight on")],
    build=["Revolve the ring, cut it toward both screws, sink the cup.", "Three gold pins with round ends, contact strip."],
)
P.part(
    "power_switch",
    "POWER rocker switch",
    "switch",
    dict(w=r(20.98, "frame", 0.1), hgt=r(15.0, "frame", 0.1), protrude=q7(5.4, "ridge of the rocker", 0.6)),
    look=dict(type="switch", style="rocker", cap_color="#17171a"),
    dims=dict(
        frame_h=q7(0.7, "frame out of the wall", 0.3),
        rocker_w=r(15.0, "rocker", 0.1),
        rocker_h=r(10.54, "rocker", 0.1),
        ridge_x=q7(4.2, "ridge to the right of the middle, seen from behind", 0.4),
        dot_dia=q7(1.7, "white dot", 0.2),
        dot_x=q7(1.5, "white dot to the right of the middle, seen from behind", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[20.98, 15.0, 0.7], r=0.5, bevel=0.2, colour="#1b1b1c"),
            dict(box=[15.2, 10.75, 3.0], at=[0, 0, 0.25], cut=True),
            dict(box=[15.15, 10.7, 0.06], at=[0, 0, 0.2], colour="#030303"),
            dict(
                pts=[[-7.5, 0.2], [-7.5, 1.4], [0.0, 3.9], [2.5, 4.75], [4.0, 5.35], [4.3, 5.3], [7.5, 1.1], [7.5, 0.2]],
                d=10.5,
                colour="#17171a",
            ),
            dict(cyl=[1.7, 0.06], at=[1.5, -0.4, 4.42], axis=[-0.31, 0, 0.95], colour="#f2f2f2"),
        ],
        base="wall",
        c="photo",
        src="BA+REAR_D",
        tol=0.5,
    ),
    material="black plastic",
    colour="#17171a",
    finish="fine texture",
    detail=[
        "Seen from behind the ON side is at the right, the OFF side at the left.",
        "In BA and B_REAR the ridge stands right of the middle: the switch is OFF there.",
    ],
    motion=dict(kind="rocker", axis="z", range_deg=est(16, "usual rocker", 6)),
    standard="rocker-switch",
    refs=[("REAR_D", "frame and rocker"), ("BA", "ridge, dot, frame, close"), ("B_REAR", "straight on")],
    build=["Frame, opening, rocker with its ridge, white dot."],
)
P.part(
    "dc_inlet",
    "DC socket",
    "socket",
    dict(w=r(8.38, "block"), hgt=r(10.39, "block"), protrude=q7(0.1, "flush with the wall", 0.3)),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=r(6.0, "hole"),
        hole_off_z=r(1.0, "hole above the middle of the block"),
        opening_w=r(9.4, "cut-out in the wall"),
        opening_h=r(11.4, "cut-out in the wall"),
        pin_dia=q7(1.9, "bright pin with a round end", 0.3),
        gap=r(0.5, "dark gap to the cut-out in the wall"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.4, 11.4, 0.03], colour="#020202"),
            dict(box=[8.38, 10.39, 3.0], r=0.3, at=[0, 0, -2.9], colour="#161617"),
            dict(cyl=[6.0, 4.0], at=[0, -1.0, -2.4], cut=True),
            dict(cyl=[5.95, 0.1], at=[0, -1.0, -2.4], colour="#030303"),
            dict(cyl=[1.9, 1.8], at=[0, -1.0, -2.3], bevel=0.7, colour="#cfcdc8", metal=True),
        ],
        base="wall",
        c="photo",
        src="REAR_D+BA",
        tol=0.3,
    ),
    material="black plastic, nickel-plated pin",
    colour="#161617",
    finish="matt",
    standard="dc-jack 5.5 mm plug",
    detail=["The plug's fit (5.5 x 2.1 or 2.5 mm) is not given anywhere."],
    refs=[("REAR_D", "block, hole, place"), ("BA", "block, hole and pin, close"), ("B_REAR", "straight on")],
    build=["Block with a round hole and a pin, flush in the wall."],
    unknown=["inner size of the plug"],
)
CLAMP_XY = [
    [-2.83, -3.97],
    [1.2, -3.6],
    [5.2, -3.35],
    [6.0, -2.9],
    [6.15, -2.4],
    [6.15, 3.5],
    [5.0, 3.9],
    [2.9, 4.05],
    [1.4, 3.75],
    [0.4, 3.05],
    [-2.6, 2.87],
] + [
    [round(-2.83 + 3.42 * math.cos(math.radians(a)), 2), round(-0.55 + 3.42 * math.sin(math.radians(a)), 2)]
    for a in range(105, 270, 15)
]
P.part(
    "cable_clamp",
    "Cable clamp",
    "other",
    dict(
        w=q7(12.5, "from the round end to the loop", 0.3),
        hgt=q7(8.1, "at the loop", 0.3),
        protrude=q7(4.5, "loop, by its shift against the wall", 1.5),
    ),
    look=dict(type="label"),
    dims=dict(
        band=q7(1.0, "thickness of the band, seen at the top of the loop", 0.3),
        loop_w=q7(4.0, "loop, outside", 0.5),
        hole_from_loop=q7(9.0, "screw to the edge of the loop", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=CLAMP_XY, h=1.2, colour="#dfe4ea"),
            dict(
                rz=[[1.25, 0], [2.05, 0], [2.05, 7.0], [1.25, 7.0], [1.25, 0]],
                at=[4.05, 4.0, 2.05],
                axis=[0, -1, 0],
                colour="#dfe4ea",
            ),
        ],
        base="wall",
        c="photo",
        src="BA+REAR_D",
        tol=0.6,
    ),
    material="nylon, milky white, a little see-through",
    colour="#dfe4ea",
    finish="smooth",
    detail=[
        "A band bent to a loop beside the screw, for the cable of the power supply; the loop is open toward the top and the bottom."
    ],
    refs=[("BA", "close"), ("REAR_D", "place and size"), ("B_REAR", "straight on")],
    build=["Band 1 mm thick with a round end, bent to a loop at the other end.", "One black screw holds it."],
)
P.part(
    "slide_rear_window",
    "Window of a slide switch in the rear wall",
    "bezel",
    dict(w=r(5.61, "window"), hgt=r(4.2, "window"), h=est(0.06, "only its floor shows", 0.05)),
    look=dict(type="bezel"),
    dims=dict(
        bright_w=q7(0.8, "strip of bright metal at the right end, on MIDI and FADER START", 0.3),
        bright_h=q7(2.8, "the same", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[5.61, 4.2, 0.02], colour="#050505"),
            dict(box=[0.7, 2.8, 0.04], at=[2.4, -0.4, 0.01], colour="#dedcd6", metal=True),
        ],
        base="wall",
        c="photo",
        src="BA+REAR_D",
        tol=0.3,
    ),
    material="cut-out in the wall, metal frame of the switch behind it",
    colour="#050505",
    finish="dark, one bright corner",
    refs=[("REAR_D", "window"), ("BA", "close"), ("B_REAR", "straight on")],
    build=["Cut the window; the bright frame of the switch shows beside the knob."],
)
P.part(
    "slide_rear_knob",
    "Knob of a slide switch in the rear wall",
    "switch",
    dict(w=r(2.3, "ribbed knob"), hgt=r(3.08, "ribbed knob"), protrude=q7(1.6, "out of the wall", 0.4)),
    look=dict(type="switch", style="slide", cap_color="#161617"),
    dims=dict(rib_count=est(4, "ribs seen in BA; the drawing hatches the knob", 1), rib_w=q7(0.4, "ribs", 0.15)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[2.3, 3.08, 1.2], bevel=0.1, colour="#161617")]
        + [dict(box=[0.3, 3.08, 0.4], at=[u, 0, 1.2], colour="#232324") for u in (-0.99, -0.33, 0.33, 0.99)],
        base="wall",
        c="photo",
        src="BA+REAR_D",
        tol=0.3,
    ),
    material="black plastic",
    colour="#161617",
    finish="matt, ribs up and down",
    motion=dict(kind="slide", axis="x", travel_mm=r(2.3, "from one end of the window's inner line to the other", 0.3)),
    refs=[("REAR_D", "place"), ("BA", "close, at ON and LN"), ("B_REAR", "straight on, at OFF and LN")],
    build=["Block with ribs."],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=r(3.15, "slot"), hgt=r(7.14, "slot"), recess=est(4, "usual depth", 2)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=r(0.8, "corner", 0.2)),
    profile=dict(
        kind="solids", solids=[dict(box=[3.15, 7.14, 0.05], r=0.8, colour="#020202")], base="wall", c="drw", src="REAR_D", tol=0.2
    ),
    material="opening in the rear panel",
    colour="#020202",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR_D", "slot"), ("BA", "close"), ("B_REAR", "straight on")],
    build=["Cut the slot."],
)
P.part(
    "dimple",
    "Pressed bump in the rear panel",
    "other",
    dict(dia=r(2.0, "bump", 0.3), h=q7(0.4, "by its shade", 0.3)),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [1.0, 0], [0.9, 0.3], [0.6, 0.4], [0, 0.4]], colour=BLACK)],
        base="wall",
        c="photo",
        src="BA+REAR_D",
        tol=0.2,
    ),
    material="part of the rear panel",
    colour=BLACK,
    finish="as the wall",
    detail=["Two of them stand beside the security slot."],
    refs=[("BA", "close"), ("REAR_D", "two small circles")],
    build=["Press two low bumps outward."],
)

OPEN = [[-2.83, -4.11], [2.83, -4.11], [4.46, -2.49], [4.46, 4.09], [-4.44, 4.09], [-4.44, -2.49]]
P.part(
    "usb_b",
    "USB-B port",
    "socket",
    dict(w=r(11.1, "metal shell"), hgt=r(9.98, "metal shell"), protrude=photo(0.3, "BA", "nearly flush with the wall", 0.4)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_w=r(12.6, "cut-out in the wall"),
        opening_h=r(11.1, "cut-out in the wall"),
        hole_w=r(8.9, "opening"),
        hole_h=r(8.2, "opening; its upper corners are cut away by 1.6"),
        tongue_w=r(5.6, "tongue", 0.1),
        tongue_h=r(3.2, "tongue", 0.1),
        tongue_deep=est(1.5, "front of the tongue behind the edge of the shell", 1),
        deep=est(9.0, "usual depth", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12.6, 11.1, 0.03], colour="#050505"),
            dict(box=[11.1, 9.98, 9.3], r=0.3, at=[0, 0, -9.0], colour="#8b8a86", metal=True),
            dict(xy=OPEN, h=9.5, at=[0, 0, -8.5], cut=True),
            dict(xy=[[x * 0.99, y * 0.99] for x, y in OPEN], h=0.2, at=[0, 0, -8.5], colour="#c23a1c"),
        ]
        + [
            dict(
                xy=[[x, y] for x, y in OPEN],
                holes=[[[x * 0.94, y * 0.94] for x, y in OPEN]],
                h=7.6,
                at=[0, 0, -8.4],
                colour="#e2502a",
            ),
            dict(box=[5.6, 3.2, 6.8], at=[0, 0.03, -8.4], colour="#f0582c"),
        ],
        base="wall",
        c="drw",
        src="REAR_D+BA",
        tol=0.3,
    ),
    material="nickel-plated shell, orange-red plastic inside",
    colour="#8b8a86",
    finish="dull metal, bright orange-red inside",
    standard="usb-b",
    detail=[
        "The plastic inside is a strong orange red, the most striking spot of the rear wall.",
        "Contacts lie above and below the tongue.",
    ],
    refs=[("REAR_D", "shell, opening, tongue"), ("BA", "colour, close"), ("B_REAR", "straight on"), ("U_REAR", "used unit")],
    build=["Shell with its six-cornered opening, orange lining, tongue in the middle."],
)
# ---- front wall
q8 = lambda v, how, tol=0.3: photo(v, "PP", how + ", first read on the sister mixer RMX-22i with the same piece", tol)
HEX = [
    [round(14.0 / math.sqrt(3) * math.sin(math.radians(a)), 3), round(-14.0 / math.sqrt(3) * math.cos(math.radians(a)), 3)]
    for a in range(0, 360, 60)
]
P.part(
    "jack_635",
    "Headphones socket, 6.35 mm",
    "socket",
    dict(dia=f(18.0, "washer", 0.1), protrude=q8(7.56, "end ring out of the wall", 0.3)),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(
        washer_h=q8(0.9, "washer", 0.3),
        nut_af=f(14.0, "hexagon nut, across the flats", 0.2),
        nut_h=q8(2.4, "nut on its washer", 0.5),
        collar_dia=f(12.0, "black collar on the nut"),
        sleeve_dia=q8(10.9, "black sleeve", 0.3),
        end_ring_dia=f(10.0, "bright ring at the end"),
        hole_dia=f(6.3, "hole"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[18.06, 0.9], bevel=0.25, colour=NICKEL, metal=True),
            dict(xy=HEX, h=2.4, at=[0, 0, 0.9], colour=NICKEL, metal=True, round=0.35),
            dict(
                rz=[[3.2, 0.5], [6.0, 0.5], [6.0, 3.6], [5.45, 3.9], [5.45, 6.7], [5.1, 7.0], [3.2, 7.0], [3.2, 0.5]],
                colour="#101011",
            ),
            dict(
                rz=[[3.2, 6.0], [4.95, 6.0], [4.95, 7.3], [4.75, 7.56], [3.5, 7.56], [3.2, 7.3], [3.2, 6.0]],
                colour=NICKEL,
                metal=True,
            ),
            dict(cyl=[6.4, 0.1], at=[0, 0, 0.55], colour="#020202"),
        ],
        base="wall",
        c="photo",
        src="FRONT_D+PP+FR",
        tol=0.4,
    ),
    material="nickel-plated steel washer, nut and end ring, black plastic sleeve",
    colour=NICKEL,
    finish="polished",
    standard="jack-6-35",
    detail=["The nut has its corners at the top and the bottom in the drawing; the corners are rounded."],
    refs=[
        ("FRONT_D", "washer, nut, collar, hole"),
        ("PP", "depth"),
        ("AB2", "from the left"),
        ("FR", "straight on"),
        ("B_FRONT", "straight on"),
    ],
    build=["Washer, hexagon nut, black collar and sleeve, bright end ring."],
)
P.part(
    "jack_35",
    "3.5 mm socket with bright ring",
    "socket",
    dict(dia=f(10.0, "ring", 0.1), protrude=q8(1.6, "ring out of the wall: 1.65 and 1.52 on the two sockets", 0.3)),
    look=dict(type="socket", style="jack_3_5 metal"),
    dims=dict(
        ring_in_dia=f(8.0, "inner edge of the ring", 0.1),
        hole_dia=f(3.5, "hole", 0.1),
        notches=f(2, "small notches in the ring, left and right", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[4.05, 0], [5.02, 0], [5.02, 1.4], [4.85, 1.6], [4.2, 1.6], [4.05, 1.4], [4.05, 0]], colour=NICKEL, metal=True
            )
        ]
        + [
            dict(
                box=[0.5, 1.6, 0.5],
                at=[round(4.55 * math.sin(math.radians(a)), 3), round(-4.55 * math.cos(math.radians(a)), 3), 1.3],
                turn=a,
                cut=True,
            )
            for a in (90, 270)
        ]
        + [
            dict(
                rz=[[1.75, 0], [4.05, 0], [4.05, 1.3], [3.3, 1.2], [2.9, 0.8], [2.2, 0.6], [1.75, 0.2], [1.75, 0]],
                colour="#101011",
            ),
            dict(cyl=[3.6, 0.05], colour="#020202"),
        ],
        base="wall",
        c="photo",
        src="FRONT_D+PP",
        tol=0.4,
    ),
    material="nickel-plated ring nut, black plastic funnel",
    colour=NICKEL,
    finish="polished ring",
    standard="jack-3-5",
    detail=["Used twice: second headphones socket and AUX."],
    refs=[("FRONT_D", "rings"), ("PP", "AUX from the side"), ("FR", "straight on"), ("B_FRONT", "straight on")],
    build=["Ring nut with two notches, black stepped funnel."],
)
JACK_ARC = [
    [round(-3.75 * math.cos(math.radians(a)), 3), round(0.1 + 3.75 * math.sin(math.radians(a)), 3), 5.7]
    for a in range(12, 169, 13)
]
P.part(
    "combo_mic",
    "MIC combo socket, XLR and 6.35 mm",
    "socket",
    dict(dia=f(24.0, "body", 0.2), protrude=q8(5.7, "face of the disc, two photos together", 0.4)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        body_h=q8(4.25, "straight side of the body, two photos together", 0.4),
        ring_in_dia=q8(20.1, "inner edge of the sloping ring", 0.3),
        disc_dia=q8(15.9, "disc with the holes", 0.3),
        pin_from_middle=q8(4.15, "two holes at the sides; the third 4.4 above the middle", 0.3),
        pin_hole_dia=q8(2.6, "holes", 0.3),
        gap_w=q8(11.0, "at the bottom the sloping ring is missing over this width", 0.6),
        jack_r=q8(3.8, "lower edge of the hole for a 6.35 mm plug", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[10.05, 2.5], [12.0, 2.5], [12.0, 4.25], [10.05, 5.6], [10.05, 2.5]], colour="#1c1c1d"),
            dict(box=[11.0, 2.8, 4.0], at=[0, 10.75, 2.6], cut=True),
            dict(rz=[[0, 0], [12.0, 0], [12.0, 2.6], [0, 2.6]], colour="#0b0b0c"),
            dict(rz=[[11.7, 2.5], [12.0, 2.5], [12.0, 4.2], [11.7, 4.4], [11.7, 2.5]], colour="#1c1c1d"),
            dict(rz=[[0, 2.5], [7.95, 2.5], [7.95, 5.5], [7.75, 5.7], [0, 5.7]], colour="#1c1c1d"),
            dict(cyl=[2.6, 3.0], at=[-4.15, 0, 3.7], cut=True),
            dict(cyl=[2.6, 3.0], at=[4.15, 0, 3.7], cut=True),
            dict(cyl=[2.2, 3.0], at=[0, -4.4, 3.7], cut=True),
            dict(path=JACK_ARC, dia=0.7, cut=True),
        ]
        + [dict(cyl=[2.5, 0.05], at=[x, y, 3.72], colour="#030303") for x, y in ((-4.15, 0), (4.15, 0), (0, -4.4))],
        base="wall",
        c="photo",
        src="FRONT_D+PP+FR",
        tol=0.4,
    ),
    material="black plastic",
    colour="#1c1c1d",
    finish="satin",
    standard="xlr-combo",
    detail=[
        "The body stands well out of the wall; its front edge is a wide slope.",
        "Holes for pins at the left, the right and the top; a curved groove below joins the two side holes: the lower edge of the flap for the 6.35 mm plug.",
        "Fine raised figures 1, 2, 3 and maker's lettering on the disc: leave them out.",
    ],
    refs=[("FRONT_D", "body, disc, holes, screws"), ("PP", "depth"), ("FR", "straight on, close"), ("B_FRONT", "straight on")],
    build=["Revolve body, slope, groove and disc.", "Cut three holes and the curved groove, cut the slope away at the bottom."],
    unknown=["the figures and letters on the disc"],
)
