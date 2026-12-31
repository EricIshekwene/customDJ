# ---- front wall ------------------------------------------------------------------------------------------------------------
YF = R2(D)
FK = 415.3
for x, z, id, nm, lab, sec in (
    (72.3, 50.4, "front.mic2_level", "Mic 2 level", "LEVEL", "mic 2"),
    (72.3, 27.1, "front.mic2_tone", "Mic 2 tone", "TONE", "mic 2"),
    (40.2, 27.1, "front.mic1_echo", "Mic 1 echo", "ECHO", "mic 1"),
    (107.4, 50.4, "front.contour_1", "Deck 1 fader contour", "DECK-1", "contour"),
    (142.5, 50.4, "front.contour_x", "Crossfader contour", "CROSSFADER", "contour"),
    (177.6, 50.4, "front.contour_2", "Deck 2 fader contour", "DECK-2", "contour"),
):
    P.put(
        "knob_small",
        id,
        (m9(x, "middle"), m9(z, "middle, above the desk")),
        sec,
        nm,
        face="front",
        face_y=FK,
        label=lab,
        scale=dict(dots=10, zero="open ring") if "contour" not in id else dict(ends=["Slow", "Fast"], dots=11),
        manual_ref="p.9",
        note="stands 1.2 mm further out than on the top: only one sheet under its nut",
    )
    P.place("knob_nut", id + ".nut", m9(x), YF, m9(z), face="front", rot=(31 * len(id)) % 60)
P.part(
    "tension_knob",
    "TENSION knob of the crossfader, knurled metal",
    "knob",
    dict(dia=m9(9.03), protrude=KN(10.0, "front of the knob before the plate", 0.8)),
    dims=dict(
        front_circle=m9(7.03, "edge of the front face"),
        knurl_pitch=photo(0.75, "B10", "fine straight knurl", 0.3),
        shaft_gap=est(1.5, "dark gap behind the knob", 1),
    ),
    look=dict(type="knob", style="small knurled silver cylinder", cap_color="#c6c8c9", body_color="#c6c8c9"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.6,
        base="face of the front plate",
        solids=[
            dict(cyl=[5.0, 1.6], at=[0, 0, 0], colour="#3a3b3c"),
            dict(rz=[[0, 1.5], [4.25, 1.5], [4.25, 9.2], [3.5, 10.0], [0, 10.0]]),
        ]
        + [
            dict(
                box=[0.45, 0.5, 7.4],
                at=[R2(4.27 * math.sin(math.radians(12 * i))), R2(4.27 * math.cos(math.radians(12 * i))), 1.6],
                turn=-12 * i,
            )
            for i in range(30)
        ],
    ),
    material="aluminium",
    colour="#c6c8c9",
    finish="bright, finely knurled, bevelled front",
    detail=["Turning it makes the crossfader run stiff or free.", "The standard edition has a black knob here."],
    motion=dict(kind="rotate", axis="z"),
    refs=[("FRONT", "straight on"), ("M9", "both circles"), ("B09", "from the left"), ("B10", "close up")],
    build=["Turn the cylinder with a bevel, knurl its side."],
    unknown=["number of ridges"],
)
P.put(
    "tension_knob",
    "front.tension",
    (m9(142.4, "middle"), m9(74.1, "middle, above the desk")),
    "contour",
    "Crossfader tension",
    face="front",
    face_y=YF,
    label="TENSION",
    manual_ref="p.9",
)
P.part(
    "toggle",
    "MIC ON toggle switch",
    "switch",
    dict(dia=front(6.5, "round nut"), protrude=KN(9.3, "tip of the lever", 0.8)),
    dims=dict(
        ring_dia=m9(5.32, "inner ring", 0.3),
        lever_dia=m9(2.9, "ball end of the lever", 0.4),
        swing_deg=est(12, "to each side", 4),
    ),
    look=dict(type="toggle", style="short metal bat"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.7,
        base="face of the front plate; lever points up",
        solids=[
            dict(rz=[[1.6, 0], [3.25, 0], [3.25, 1.4], [2.95, 1.7], [2.6, 1.7], [2.6, 2.6], [1.6, 2.6], [1.6, 0]], metal=True),
            dict(
                rz=[[0, 1.0], [1.05, 1.0], [1.2, 6.6], [1.45, 8.2], [1.2, 9.2], [0.6, 9.55], [0, 9.6]],
                axis=[0, -0.21, 0.98],
                metal=True,
            ),
        ],
    ),
    material="nickel-plated brass",
    colour="#c9c8c4",
    finish="polished nickel",
    detail=["Drawn with the lever up; the maker picture shows it down."],
    motion=dict(kind="flip", positions=["up", "down"]),
    refs=[("FRONT", "straight on"), ("M9", "outline"), ("B10", "on a real unit")],
    build=["Nut and short bushing, bat lever tilted by 12 degrees."],
    unknown=["which side is on"],
)
P.put(
    "toggle",
    "front.mic2_on",
    (m9(40.14, "middle"), m9(46.5, "middle, above the desk")),
    "mic 2",
    "Mic 2 on / off",
    face="front",
    face_y=YF,
    label="MIC ON",
    manual_ref="p.9",
)


def slide(id, nm, w, h, vertical, src, tag, refs, block="#eceeef"):
    a, b = (w, h)
    L = max(a, b)
    v = b > a
    s = [dict(box=[a, b, 0.1], at=[0, 0, -1.6], colour="#0a0a0b")]
    s += [
        dict(
            xy=rrect(-a / 2 - 0.15, -b / 2 - 0.15, a / 2 + 0.15, b / 2 + 0.15, 0.2),
            holes=[rrect(-a / 2 + 0.1, -b / 2 + 0.1, a / 2 - 0.1, b / 2 - 0.1, 0.1)],
            h=1.6,
            at=[0, 0, -1.65],
            colour="#b9bab9",
            metal=True,
        )
    ]
    bl = [2.9, 2.1] if not v else [2.1, 2.9]
    off = [-0.95, 0] if not v else [0, 0.95]
    s += [dict(box=[*bl, 2.3], at=[*off, -1.5], colour=block)] + [
        dict(
            box=[0.25, 2.1, 0.25] if not v else [2.1, 0.25, 0.25],
            at=[R2(off[0] + (d if not v else 0)), R2(off[1] + (d if v else 0)), 0.75],
            colour=block,
        )
        for d in (-1.0, -0.5, 0, 0.5, 1.0)
    ]
    P.part(
        id,
        nm,
        "switch",
        dict(w=tag(a, "opening"), hgt=tag(b, "opening"), protrude=est(1.0, "the slider ends about 1 mm before the wall", 0.6)),
        dims=dict(
            slider_l=tag(2.9, "white slider", 0.5),
            slider_w=tag(2.1, "white slider", 0.3),
            travel=est(2.0, "usual for this switch", 0.5),
        ),
        look=dict(type="slide_switch", style="white ribbed slider in a dark slot"),
        profile=dict(kind="solids", c="drw", src=src, tol=0.5, base="face of the wall", solids=s),
        material="steel frame, white plastic slider",
        colour="#1a1a1b",
        finish="white satin slider, dark slot",
        detail=["Small ribs across the slider."],
        motion=dict(kind="slide", positions=2, travel_mm=est(2.0, "usual", 0.5)),
        refs=refs,
        build=["Slot in the wall, white ribbed block in it."],
        unknown=["switch type"],
    )


slide(
    "slide_front",
    "Slide switch of the front (REVERSE, SPLIT CUE)",
    6.03,
    3.22,
    False,
    "M9",
    m9,
    [("FRONT", "all four"), ("M9", "opening and slider"), ("B10", "on a real unit")],
)
for x, id, nm in (
    (107.375, "front.reverse_1", "Reverse deck 1 fader"),
    (142.5, "front.reverse_x", "Reverse crossfader"),
    (177.6, "front.reverse_2", "Reverse deck 2 fader"),
):
    P.put(
        "slide_front",
        id,
        (m9(x, "middle"), m9(21.04, "middle, above the desk")),
        "contour",
        nm,
        face="front",
        face_y=YF,
        label="REVERSE",
        sublabel="OFF ON",
        manual_ref="p.9",
    )
P.put(
    "slide_front",
    "front.split_cue",
    (m9(205.51, "middle"), m9(44.37, "middle, above the desk")),
    "phones",
    "Split cue",
    face="front",
    face_y=YF,
    label="SPLIT CUE",
    manual_ref="p.9",
)
P.part(
    "phones_quarter",
    "Headphones socket 1/4 in, metal nose",
    "socket",
    dict(dia=front(9.0, "thread"), protrude=KN(6.6, "front ring", 0.8)),
    dims=dict(hole_dia=m9(6.42, "hole")),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.4,
        base="face of the front plate",
        solids=[
            dict(rz=[[3.21, -1.2], [4.5, -1.2], [4.5, 6.1], [4.1, 6.6], [3.45, 6.6], [3.21, 6.3], [3.21, -1.2]], metal=True),
            dict(cyl=[6.42, 0.5], at=[0, 0, 1.6], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#c4c6c8",
    finish="polished nickel",
    refs=[("FRONT", "straight on"), ("M9", "circles"), ("B10", "on a real unit"), ("B09", "from the left")],
    build=["Turn the thread tube, black inside."],
    standard="6.35 mm stereo jack",
)
P.part(
    "hex_nut",
    "Bright hexagon nut and washer of the 1/4 in headphones socket",
    "other",
    dict(dia=m9(15.05, "washer"), protrude=est(2.9, "washer and nut", 0.7)),
    dims=dict(corners=m9(13.9), flats=m9(12.04), hole_dia=front(9.1, "thread")),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.4,
        base="face of the front plate",
        solids=[
            dict(xy=circle(0, 0, 15.05, 40), holes=[circle(0, 0, 9.1, 30)], h=0.8),
            dict(xy=cuthex(12.04, 13.9), holes=[circle(0, 0, 9.1, 30)], h=2.1, at=[0, 0, 0.8]),
        ],
    ),
    material="nickel-plated steel",
    colour="#c9cbcd",
    finish="bright nickel",
    refs=[("FRONT", "straight on"), ("M9", "outline"), ("B10", "on a real unit")],
    build=["Flat washer, hexagon nut on it."],
)
P.put(
    "phones_quarter",
    "phones.jack_quarter",
    (m9(249.9, "middle"), m9(46.9, "middle, above the desk")),
    "phones",
    "Headphones 1/4 in",
    face="front",
    face_y=YF,
    label="HEADPHONES",
    manual_ref="p.9",
)
P.place("hex_nut", "phones.jack_quarter.nut", m9(249.9), YF, m9(46.9), face="front", rot=8)
P.part(
    "phones_mini",
    "Headphones socket 3.5 mm",
    "socket",
    dict(dia=m9(6.5, "metal ring"), protrude=est(0.6, "ring just before the plate", 0.5)),
    dims=dict(hole_dia=m9(3.5)),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.4,
        base="face of the front plate",
        solids=[
            dict(rz=[[1.75, -1.2], [3.25, -1.2], [3.25, 0.3], [2.95, 0.6], [2.0, 0.6], [1.75, 0.35], [1.75, -1.2]], metal=True),
            dict(cyl=[3.5, 0.3], at=[0, 0, -1.1], colour="#030303"),
        ],
    ),
    material="nickel-plated barrel",
    colour="#b9babb",
    finish="polished nickel",
    refs=[("FRONT", "straight on"), ("M9", "circles"), ("B10", "on a real unit")],
    build=["Thin ring, black inside."],
    standard="3.5 mm stereo jack",
)
P.put(
    "phones_mini",
    "phones.jack_mini",
    (m9(230.8, "middle"), m9(42.9, "middle, above the desk")),
    "phones",
    "Headphones 3.5 mm",
    face="front",
    face_y=YF,
    label="HEADPHONES",
    manual_ref="p.9",
)
BR, HX, HZ0, HZ1 = 8.0, 22.9 - 3.01, 16.91, 77.13
HP = (
    [[0, -4, 0], [0, R2(HX - BR), 0]]
    + [[0, R2(HX - BR + BR * math.sin(math.radians(a))), R2(BR - BR * math.cos(math.radians(a)))] for a in range(15, 91, 15)]
    + [[0, HX, R2(HZ1 - HZ0 - BR)]]
    + [
        [0, R2(HX - BR + BR * math.cos(math.radians(a))), R2(HZ1 - HZ0 - BR + BR * math.sin(math.radians(a)))]
        for a in range(15, 91, 15)
    ]
    + [[0, -4, R2(HZ1 - HZ0)]]
)
P.part(
    "handle",
    "Front handle: bent round bar",
    "other",
    dict(w=m9(6.02, "bar"), d=KN(26.9, "from inside the plate to the outer edge", 1), h=m9(66.24, "z 13.90 to 80.14")),
    dims=dict(
        bar_dia=m9(6.02),
        stand_out=KN(22.9, "outer edge before the front plate", 0.8),
        leg_pitch=m9(60.22, "middle of leg to middle of leg"),
        bend_r=photo(8.0, "B09", "middle line of both bends", 1.5),
    ),
    look=dict(type="handle"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M9",
        tol=0.6,
        base="middle of the lower leg at the face of the front plate",
        solids=[dict(path=HP, dia=6.02)],
    ),
    material="steel, bright",
    colour="#d3d5d6",
    finish="bright satin metal; the standard edition has black handles",
    detail=["One bar with two round bends, both legs go straight into the plate."],
    refs=[
        ("B09", "both, from the left"),
        ("LEFT", "both"),
        ("RIGHT", "both"),
        ("FRONT", "straight on"),
        ("M9", "width and height"),
        ("TOP", "stand-out from above"),
    ],
    build=["Bend a round bar of 6 mm to a U."],
    unknown=["how it is fixed inside"],
)
for n, x in (("left", 12.38), ("right", 272.6)):
    P.place(
        "handle",
        f"handle_{n}",
        m9(x, "middle of the bar"),
        YF,
        m9(HZ0, "middle of the lower leg"),
        note="x, y, z = middle of the lower leg at the face of the front plate",
    )
P.part(
    "wall_screw_flat",
    "Bright flat head screw in the front plate",
    "screw",
    dict(dia=front(5.6, "head"), h=est(5.5, "length is hidden", 2)),
    dims=dict(cross_w=front(3.0, "cross", 0.4), head_h=est(1.7, "usual flat head", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.4,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0], [1.5, 0.3], [1.5, 3.8], [2.8, 5.25], [2.8, 5.55], [0, 5.55]])]
        + CROSS(3.0, 0.8, 5.55, 1.3),
    ),
    material="steel, nickel-plated",
    colour="#c3bfb6",
    finish="bright nickel, cross recess",
    refs=[("FRONT", "all three"), ("B10", "on a real unit")],
    build=["Turn the screw, cut the cross."],
    unknown=["thread and length"],
)
for i, (x, z) in enumerate(((30.3, 46.3), (217.9, 45.5), (192.7, 22.5)), 1):
    P.place(
        "wall_screw_flat",
        f"front_screw_{i}",
        front(x, "not in the drawing", 0.5),
        YF - 5.5,
        front(z, "above the desk", 0.5),
        face="front",
        rot=(29 * i) % 90,
    )
P.part(
    "wall_screw_pan",
    "Bright pan head screw in the rear wall and the ends",
    "screw",
    dict(dia=rear(5.5, "head", 0.3), h=est(8.0, "length is hidden", 2)),
    dims=dict(head_h=est(2.0, "usual pan head", 0.5), cross_w=rear(3.0, "cross", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.5,
        base="tip of the thread, 6 mm inside the wall",
        solids=[dict(rz=[[0, 0], [1.3, 0], [1.5, 0.3], [1.5, 6.0], [2.75, 6.0], [2.75, 6.9], [2.4, 7.55], [1.5, 7.9], [0, 8.0]])]
        + CROSS(3.0, 0.8, 8.0, 1.2),
    ),
    material="steel, nickel-plated",
    colour="#c3bfb6",
    finish="bright nickel, cross recess",
    detail=["The standard edition has black screws."],
    refs=[("REAR", "all in the rear wall"), ("B09", "the one in the left end"), ("M8", "the eight that hold sockets")],
    build=["Turn the screw, cut the cross."],
    unknown=["thread and length"],
)
RS = [
    (60.7, 38.0, "main right"),
    (80.6, 18.1, "main right"),
    (88.3, 38.0, "main left"),
    (108.2, 18.1, "main left"),
    (238.0, 70.2, "mic 1"),
    (258.1, 47.1, "mic 1"),
    (238.0, 38.6, "mic 2"),
    (258.1, 15.5, "mic 2"),
]
RS2 = [
    (55.0, 60.4, "USB"),
    (123.1, 60.3, "USB A"),
    (175.9, 60.3, "ground post"),
    (209.8, 60.3, "ground post"),
    (149.45, 29.1, "session sockets"),
    (183.1, 29.1, "deck 2 sockets"),
    (216.7, 29.1, "deck 1 sockets"),
    (267.4, 48.2, "line / mic switch 1"),
    (267.4, 18.1, "line / mic switch 2"),
]
for i, (x, z, w) in enumerate(RS, 1):
    P.place("wall_screw_pan", f"rear_screw_{i}", rvx(x), 6.0, m8(z, "above the desk"), face="rear", rot=(23 * i) % 90, note=w)
for i, (x, z, w) in enumerate(RS2, len(RS) + 1):
    P.place(
        "wall_screw_pan",
        f"rear_screw_{i}",
        rear(U(x), "not in the drawing", 0.6),
        6.0,
        rear(z, "above the desk", 0.6),
        face="rear",
        rot=(23 * i) % 90,
        note=w,
    )
ES = (401.2, 77.6)
for f, x in (("left", 6.0), ("right", 279.0)):
    P.place(
        "wall_screw_pan",
        f"end_screw_{f}",
        x,
        wall(ES[0], "from the rear edge"),
        wall(ES[1], "above the desk; 78 on the real unit, 76.5 on the maker picture", 1.0),
        face=f,
        rot=20,
    )

# ---- rear wall: sockets (own x runs to the right as one looks at the wall, own y down) --------------------------------------
P.part(
    "power_inlet",
    "Power inlet with rocker switch",
    "socket",
    dict(w=m8(32.11, "black frame"), hgt=m8(39.14, "black frame"), protrude=est(3.0, "usual frame; not seen from the side", 1)),
    dims=dict(
        well_w=m8(29.6, "switch well"),
        well_h=m8(14.6, "switch well"),
        rocker_w=m8(24.2),
        rocker_h=m8(11.3),
        inlet_w=m8(25.6, "opening for the plug"),
        inlet_h=m8(17.6, "opening for the plug"),
        pin_w=est(2.0, "IEC 60320", 0.2),
        pin_h=est(4.0, "IEC 60320", 0.3),
        pin_pitch=est(14.0, "IEC 60320", 0.2),
    ),
    look=dict(type="socket", style="iec_c14 with rocker"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-16.05, -19.57, 16.05, 19.57, 1.0),
                holes=[
                    rrect(-14.45, -18.18, 15.15, -3.61, 0.8),
                    [
                        [-12.3, 14.8],
                        [-10.3, 16.8],
                        [11.3, 16.8],
                        [13.3, 14.8],
                        [13.3, 4.5],
                        [8.0, -0.7],
                        [-7.0, -0.7],
                        [-12.3, 4.5],
                    ],
                ],
                h=3.0,
            ),
            dict(box=[29.6, 14.6, 0.3], at=[0.35, -10.9, 0], colour="#060606"),
            dict(box=[25.6, 17.6, 0.3], at=[0.5, 8.05, 0], colour="#050505"),
            dict(
                pts=[[-12.1, 0.3], [12.1, 0.3], [12.1, 1.4], [0, 2.4], [-12.1, 4.2]],
                d=11.3,
                at=[-0.2, -11.05, 0],
                colour="#131315",
            ),
            dict(box=[0.35, 3.2, 0.12], at=[9.6, -11.05, 1.6], colour="#d9dcdc"),
        ]
        + [
            dict(box=[2.0, 4.0, 2.4], at=[a, b, 0.3], colour="#b9b6ae", metal=True)
            for a, b in ((0.5, 5.8), (-6.5, 9.8), (7.5, 9.8))
        ],
    ),
    material="black plastic",
    colour="#101012",
    finish="satin black; O and I on the rocker",
    detail=[
        "Rocker on top: O at the left, I at the right as you look at it.",
        "Three-pin inlet below with two cut upper corners.",
    ],
    refs=[("REAR", "frame, rocker, pins"), ("M8", "all outlines")],
    build=["Frame with two openings.", "Tilted rocker in the upper one, three flat pins in the lower one."],
    standard="IEC 60320 C14 inlet",
    unknown=["how far the frame stands out"],
)
P.put(
    "power_inlet",
    "rear.ac_in",
    (rvx(32.015, "middle of the frame"), m8(30.63, "middle of the frame, above the desk")),
    "power",
    "Power inlet and switch",
    face="rear",
    face_y=0,
    sublabel="AC Input: 100-240V~50/60Hz 30W",
    manual_ref="p.8",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=m8(13.65, "opening in the wall"),
        hgt=m8(12.23, "opening in the wall"),
        protrude=est(0.5, "the shell ends about level with the wall", 0.5),
    ),
    dims=dict(shell_w=m8(12.04), shell_h=m8(11.43), mouth_w=m8(9.28), mouth_h=m8(8.68), tongue_w=m8(5.92), tongue_h=m8(3.72)),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(box=[13.65, 12.23, 0.04], colour="#050505"),
            dict(
                xy=rrect(-6.02, -5.7, 6.02, 5.7, 0.4, 2),
                holes=[[[-4.64, 4.34], [4.64, 4.34], [4.64, -2.4], [2.8, -4.34], [-2.8, -4.34], [-4.64, -2.4]]],
                h=0.5,
                colour="#b9bbbd",
                metal=True,
            ),
            dict(box=[9.2, 8.6, 0.06], colour="#7c3f00"),
            dict(box=[5.92, 3.72, 0.45], colour="#f5821f"),
        ],
    ),
    material="plated steel shell, orange plastic inside",
    colour="#b9bbbd",
    finish="bright nickel, orange tongue",
    detail=["The two upper corners of the mouth are cut."],
    refs=[("REAR", "both sockets"), ("M8", "places and sizes")],
    build=["Shell with the usual type B opening, orange tongue in the middle."],
    standard="USB type B",
)
for l, x in (("b", 67.985), ("a", 88.085)):
    P.put(
        "usb_b",
        f"usb.{l}",
        (rvx(x, "middle"), m8(61.4, "middle, above the desk")),
        "usb",
        f"USB {l.upper()} to the computer",
        face="rear",
        face_y=0,
        label=l.upper(),
        sublabel="USB",
        manual_ref="p.8",
    )
P.part(
    "usb_a",
    "USB type A socket, upright",
    "socket",
    dict(w=m8(7.02), hgt=m8(14.35), protrude=est(0.4, "the shell ends about level with the wall", 0.5)),
    dims=dict(tongue_w=m8(1.51, "black tongue"), wall=est(0.35, "usual shell", 0.1)),
    look=dict(type="socket", style="usb_a"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-3.51, -7.17, 3.51, 7.17, 0.5),
                holes=[rrect(-2.9, -6.55, 2.9, 6.55, 0.3)],
                h=0.4,
                colour="#b9bbbd",
                metal=True,
            ),
            dict(box=[5.8, 13.1, 0.04], colour="#050505"),
            dict(box=[1.51, 11.0, 0.3], at=[-0.82, 0, 0], colour="#17181b"),
        ],
    ),
    material="plated steel shell, black tongue",
    colour="#b9bbbd",
    finish="bright nickel, black inside",
    detail=["Stands on end; the tongue is on the left as you look at it."],
    refs=[("REAR", "both sockets"), ("M8", "places and sizes")],
    build=["Upright shell, tongue inside."],
    standard="USB type A",
)
for n, x in ((2, 110.85), (1, 135.4)):
    P.put(
        "usb_a",
        f"usb.controller_{n}",
        (rvx(x, "middle"), m8(62.9, "middle, above the desk")),
        "usb",
        f"USB for the TWELVE of deck {n}",
        face="rear",
        face_y=0,
        label=f"DECK-{n}",
        sublabel="TWELVE CONTROLLER",
        manual_ref="p.8",
    )
P.part(
    "xlr_male",
    "XLR output, male, three gold pins",
    "socket",
    dict(dia=m8(22.28, "round body"), protrude=est(0.6, "its front stands about level with the wall", 1)),
    dims=dict(
        cup_dia=m8(16.06),
        cup_deep=est(13.0, "usual for such a socket", 3),
        pin_dia=m8(2.39),
        pin_from_middle=m8(4.06, "left and right; the lower one 4.0"),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(rz=[[8.03, -6], [11.14, -6], [11.14, 0.3], [10.8, 0.6], [8.3, 0.6], [8.03, 0.3], [8.03, -6]], colour="#121214"),
            dict(cyl=[16.06, 0.3], at=[0, 0, -5.9], colour="#070708"),
        ]
        + [
            dict(rz=[[0, -5.8], [1.195, -5.8], [1.195, -1.6], [0.8, -1.1], [0, -1.0]], at=[a, b, 0], colour="#c9a55c", metal=True)
            for a, b in ((-4.06, 0), (4.06, 0), (0, 4.0))
        ],
    ),
    material="black plastic, gold-plated pins",
    colour="#121214",
    finish="satin black, gold pins",
    refs=[("REAR", "both sockets"), ("M8", "places and sizes")],
    build=["Black ring with a deep cup, three gold pins."],
    standard="XLR-3 male",
    unknown=["depth of the cup"],
)
for s, x, lab in (("r", 70.63, "RIGHT"), ("l", 98.2, "LEFT")):
    P.put(
        "xlr_male",
        f"rear.main_out_{s}",
        (rvx(x, "middle"), m8(28.08, "middle, above the desk")),
        "main out",
        f"Main out, {lab.lower()}",
        face="rear",
        face_y=0,
        label=lab,
        sublabel="MAIN OUT",
        manual_ref="p.8",
    )
P.part(
    "jack_quarter",
    "BOOTH socket 1/4 in, black thread with a bright front ring",
    "socket",
    dict(dia=m8(11.14, "thread"), protrude=photo(5.9, "TOP", "front of the neck, seen from above", 0.8)),
    dims=dict(neck_dia=m8(9.74), ring_dia=m8(7.72), hole_dia=m8(6.52)),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[[3.26, -1], [5.4, -1], [5.4, 4.8], [4.87, 5.1], [4.87, 5.7], [4.3, 5.9], [3.26, 5.9], [3.26, -1]],
                colour="#101012",
            ),
            dict(rz=[[3.26, 5.2], [3.86, 5.2], [3.86, 6.0], [3.6, 6.1], [3.26, 5.95], [3.26, 5.2]], colour="#b8b8b4", metal=True),
            dict(cyl=[6.52, 0.5], at=[0, 0, 1.6], colour="#030303"),
        ],
    ),
    material="black plastic thread, nickel-plated ring",
    colour="#101012",
    finish="dull black, bright ring",
    refs=[("REAR", "both sockets"), ("M8", "places and circles"), ("TOP", "stand-out")],
    build=["Turn the thread tube, bright ring in its front, black inside."],
    standard="6.35 mm TRS jack",
)
P.part(
    "jack_nut",
    "Nut and washer of the BOOTH sockets",
    "other",
    dict(dia=m8(17.06, "washer"), protrude=est(3.0, "washer and nut", 0.8)),
    dims=dict(corners=m8(16.2), flats=m8(14.05), hole_dia=m8(11.14)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(xy=circle(0, 0, 17.06, 40), holes=[circle(0, 0, 11.0, 30)], h=0.8),
            dict(xy=cuthex(14.05, 16.2), holes=[circle(0, 0, 11.0, 30)], h=2.2, at=[0, 0, 0.8]),
        ],
    ),
    material="nickel-plated steel",
    colour="#c2c3c2",
    finish="bright nickel",
    refs=[("REAR", "both"), ("M8", "outline")],
    build=["Washer with a hexagon nut on it."],
)
for s, z in (("l", 41.16), ("r", 22.1)):
    P.put(
        "jack_quarter",
        f"booth.out_{s}",
        (rvx(123.14, "middle"), m8(z, "middle, above the desk")),
        "booth out",
        f'Booth out, {"left" if s == "l" else "right"}',
        face="rear",
        face_y=0,
        label=s.upper(),
        sublabel="BOOTH",
        manual_ref="p.8",
    )
    P.place("jack_nut", f"booth.out_{s}.nut", rvx(123.14), 0, m8(z), face="rear")
for id, nm, c in (
    ("rca_white", "RCA socket, gold, white insert (left)", "#eceef0"),
    ("rca_red", "RCA socket, gold, red insert (right)", "#c22a2c"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=m8(8.5, "barrel"), protrude=est(8.0, "usual for such a socket; not seen from the side", 1.5)),
        dims=dict(
            collar_dia=m8(11.54, "gold collar on the wall"),
            insert_dia=m8(6.32),
            hole_dia=m8(3.8, "pin hole; drawn 4.3 and 3.3", 0.6),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="drw",
            src="M8",
            tol=0.4,
            base="face of the rear wall",
            solids=[
                dict(rz=[[4.0, 0], [5.77, 0], [5.77, 0.7], [5.3, 1.1], [4.0, 1.1], [4.0, 0]], metal=True, colour="#c9a964"),
                dict(
                    rz=[
                        [3.16, 0.02],
                        [4.25, 0.02],
                        [4.25, 7.5],
                        [4.0, 7.85],
                        [3.65, 8.0],
                        [3.25, 7.8],
                        [3.16, 7.4],
                        [3.16, 0.02],
                    ],
                    colour="#c9a964",
                    metal=True,
                ),
                dict(rz=[[1.9, 0.02], [3.16, 0.02], [3.16, 6.9], [2.8, 7.2], [2.1, 7.2], [1.9, 6.9], [1.9, 0.02]], colour=c),
                dict(cyl=[3.8, 0.4], at=[0, 0, 1.4], colour="#030303"),
            ],
        ),
        material="gold-plated brass, plastic insert",
        colour="#c9a964",
        finish="polished gold, glossy insert",
        detail=["Insert white for left, red for right."],
        refs=[("REAR", "all twelve"), ("M8", "places and circles")],
        build=["Turn collar and barrel, put the insert in."],
        standard="RCA phono socket",
        unknown=["how far the barrel stands out"],
    )
for x, sec, a, nm in (
    (142.43, "session", "session.out", "Session out"),
    (156.5, "session", "session.in", "Session in"),
    (176.1, "deck 2 in", "input.deck2_aux", "Deck 2 aux in"),
    (190.1, "deck 2 in", "input.deck2_phcd", "Deck 2 phono or CD in"),
    (209.7, "deck 1 in", "input.deck1_aux", "Deck 1 aux in"),
    (223.7, "deck 1 in", "input.deck1_phcd", "Deck 1 phono or CD in"),
):
    for s, z, p in (("l", 36.2, "rca_white"), ("r", 22.1, "rca_red")):
        P.put(
            p,
            f"{a}_{s}",
            (rvx(x, "middle"), m8(z, "middle, above the desk")),
            sec,
            f'{nm}, {"left" if s == "l" else "right"}',
            face="rear",
            face_y=0,
            label=s.upper(),
            manual_ref="p.8",
        )
tp_ = lambda v, w, t=0.3: photo(v, "TOP", w, t)
P.part(
    "ground_post",
    "Phono ground post with knurled nut",
    "terminal",
    dict(dia=m8(12.74, "widest ring"), protrude=tp_(16.5, "front, seen from above", 0.5)),
    dims=dict(
        neck_dia=tp_(10.7, "knurled neck"),
        neck_to=tp_(4.75, "end of the neck"),
        ring_from=tp_(7.4, "wide knurled ring"),
        ring_to=tp_(11.1, "wide knurled ring"),
        front_dia=tp_(10.7, "smooth front part"),
        face_dia=m8(9.56),
    ),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [5.35, 0],
                    [5.35, 4.75],
                    [5.0, 4.9],
                    [5.0, 7.2],
                    [5.9, 7.4],
                    [6.37, 7.8],
                    [6.37, 10.7],
                    [6.0, 11.1],
                    [5.35, 11.2],
                    [5.35, 15.1],
                    [5.15, 15.9],
                    [4.78, 16.4],
                    [4.3, 16.5],
                    [0, 16.5],
                ],
                metal=True,
            )
        ]
        + [
            dict(
                box=[0.5, 0.35, 3.0],
                at=[R2(6.33 * math.sin(math.radians(10 * i))), R2(6.33 * math.cos(math.radians(10 * i))), 7.75],
                turn=-10 * i,
                metal=True,
            )
            for i in range(36)
        ],
    ),
    material="nickel-plated brass",
    colour="#c7c6c1",
    finish="satin nickel, fine knurl",
    detail=["A ground wire goes under the wide ring."],
    refs=[("TOP", "both from above behind the rear edge"), ("REAR", "both from the front"), ("M8", "four circles")],
    build=["Turn the outline, knurl the ring and the neck."],
    unknown=["number of ridges"],
)
for i, x in ((1, 165.38), (2, 197.2)):
    P.put(
        "ground_post",
        f"ground.{i}",
        (rvx(x, "middle"), m8(63.33, "middle, above the desk")),
        "phono grounds",
        f"Phono ground {i}",
        face="rear",
        face_y=0,
        sublabel="PHONO GROUNDS" if i == 1 else None,
        manual_ref="p.8",
    )
CLO = [(-4.6, 1.2), (4.6, 1.2), (0, -4.8)]
P.part(
    "mic_combo",
    "Mic input: XLR and 1/4 in combination socket",
    "socket",
    dict(dia=m8(23.58, "black ring"), protrude=tp_(4.7, "middle of the ring, seen from above", 0.6)),
    dims=dict(
        rim_h=tp_(2.9, "rim", 0.6),
        inner_dia=m8(15.6, "inner face", 0.5),
        jack_hole=m8(4.6, "middle hole", 0.5),
        pin_hole_dia=m8(2.6, "three holes that run into the middle one", 0.5),
    ),
    look=dict(type="socket", style="xlr_combo"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.6,
        base="face of the rear wall",
        solids=[
            dict(rz=[[7.8, 0], [11.79, 0], [11.79, 2.5], [11.3, 2.9], [9.0, 4.4], [8.3, 4.7], [7.8, 4.5], [7.8, 0]]),
            dict(cyl=[15.6, 3.0], bevel=0.3, colour="#1a1a1c"),
            dict(cyl=[4.6, 0.06], at=[0, 0, 2.98], colour="#020202"),
        ]
        + [dict(cyl=[2.6, 0.06], at=[a, b, 2.98], colour="#020202") for a, b in ((-3.6, 0), (3.6, 0), (0, 3.6))],
    ),
    material="black plastic",
    colour="#141416",
    finish="satin black",
    detail=["Three XLR holes run into the 1/4 in hole in the middle: a clover shape.", "No metal PUSH tab is seen on this unit."],
    refs=[("REAR", "both"), ("M8", "places and circles"), ("TOP", "stand-out from above")],
    build=["Ring, sunk black face with the clover hole."],
    standard="XLR / 1/4 in combination socket",
)
for n, z in ((1, 58.63), (2, 27.1)):
    P.put(
        "mic_combo",
        f"mic{n}.input",
        (rvx(248.04, "middle"), m8(z, "middle, above the desk")),
        "mic",
        f"Mic {n} input, XLR or 1/4 in",
        face="rear",
        face_y=0,
        label=f"MIC-{n}",
        manual_ref="p.8",
    )
slide("slide_rear_h", "Slide switch PH / CD", 6.02, 3.21, False, "M8", m8, [("REAR", "both"), ("M8", "opening")])
slide("slide_rear_v", "Slide switch LINE / MIC, upright", 3.21, 6.02, True, "M8", m8, [("REAR", "both"), ("M8", "opening")])
for n, x in ((2, 190.1), (1, 223.7)):
    P.put(
        "slide_rear_h",
        f"input.deck{n}_switch",
        (rvx(x, "middle"), m8(49.95, "middle, above the desk")),
        f"deck {n} in",
        f"Deck {n} input: PH or CD",
        face="rear",
        face_y=0,
        label="PH /CD",
        manual_ref="p.8",
    )
for n, z in ((1, 64.64), (2, 33.2)):
    P.put(
        "slide_rear_v",
        f"mic{n}.switch",
        (rvx(267.385, "middle"), m8(z, "middle, above the desk")),
        "mic",
        f"Mic {n} input: LINE or MIC",
        face="rear",
        face_y=0,
        label="LINE",
        sublabel="MIC",
        manual_ref="p.8",
    )
