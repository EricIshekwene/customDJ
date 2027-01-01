"""Akai Professional MPC Live II packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Scale: the maker's drawings are true projections. The flat top face between the rounded edges is drawn as wide as the published 411.5 mm; with
that scale the drawn 6.35 mm jacks, knob feet and dials have the same sizes as in the drawing of the MPC One. The body with its rounded edges is
413.5 x 247.1 mm. y 0 is the rear end of the two corner flanges, x 0 the left edge, z 0 the desk."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("akai-mpc-live-ii", raw=os.environ.get("RAW", "/home/user/raw/akai-mpc-live-ii"), kit=KIT)
A, C = "MPC_Touch-UserGuide-v2.10.pdf", "MPC_Standalone_OS_-_User_Guide_-_v3.11.pdf"
P.source("M22", A, page=22, title="MPC user guide v2.10 p.22: MPC Live II, top view drawing", tag="drw", tol=0.15)
P.source("M25", A, page=25, title="MPC user guide v2.10 p.25: MPC Live II, rear view drawing", tag="drw", tol=0.15)


def words(key, file, page, title):
    P.source(key, url=next(q["url"] for q in P.saved if q["file"].endswith(file)) + f"#page={page}", title=title, kind="page")


words("M23", A, 23, "MPC user guide v2.10 p.23: what the controls on top do")
words("M24", A, 24, "MPC user guide v2.10 p.24: what the keys do")
words("M340", A, 340, "MPC user guide v2.10 p.340: specifications of the MPC Live II")
words("M341", A, 341, "MPC user guide v2.10 p.341: specifications, sockets and power")
P.source("S365", C, page=365, title="MPC standalone guide v3.11 p.365: the same top view drawing", tag="drw", tol=0.15)
P.source("S368", C, page=368, title="MPC standalone guide v3.11 p.368: the same rear view drawing", tag="drw", tol=0.15)


def pic(key, part, title, **k):
    P.source(key, part, title=title, **k)


pic("ORTHO", "live-ii-ortho-web_2.jpg", "Maker render: straight top view")
pic("ANGLE", "live-ii-angle-web_2.jpg", "Maker render: three-quarter view")
pic("HIGH", "live-ii-front-angle-web.jpg", "Maker render: from the front and above")
pic("FRONT", "live-ii-front-web.jpg", "Maker render: straight front view")
pic("RREAR", "live-ii-rear-web_2.jpg", "Maker render: straight rear view")
pic("LEFT", "live-ii-side-left-web.jpg", "Maker render: straight left side")
pic("RIGHT", "live-ii-side-right-web.jpg", "Maker render: straight right side")
pic("LS6", "LS-Image-6-scaled.jpg", "Maker picture from straight above, 2560 px")
pic("REAR", "futurecdn_KGATxJwX9oFEh4LBr47Tji.jpg", "Studio photo: straight rear view")
pic("TOPP", "futurecdn_ogsUhkdu7bvmue7TMgpWcf.jpg", "Studio photo: straight top view")
pic("KEYS", "futurecdn_8az9NuKUYm6sbc5E8QQSHj.jpg", "Studio photo: lower keys and grille close up")
pic("QLINK", "futurecdn_phtpdbnKtBNrwC8d6QjbZj.jpg", "Studio photo: Q-LINK key, lamps and first knob close up")
pic("KNOBS", "futurecdn_x4BhFYreGqdsw5fKcp96Rj.jpg", "Studio photo: knobs, data dial and right wall close up")
pic("CORNER", "futurecdn_y4q9XEsrZ7d47JBef59a8j.jpg", "Studio photo: master knob, upper keys and left wall close up")
pic("GRILLE", "engadget_1fd3b890-2dbd-11eb-96f7-9e243b7192ca.jpg", "Review photo: pads and speaker grille from above")
pic("PADS", "engadget_14083350-2dbe-11eb-8f2d-ea38de36edbe.jpg", "Review photo: lit pads at a slant")
pic("EREAR", "engadget_6ce0cc80-2dbe-11eb-9d33-56c61bb51a21.jpg", "Review photo: rear sockets, left half")
pic("UNDER", "marktplaats_b8e1a833-f25a-4fd2-98b9-27e77f82f02a.jpg", "Used unit (Gold edition): underside straight from below")
pic("BAY", "marktplaats_ce887cff-5067-4093-b568-b829e98c2bef.jpg", "Used unit: drive in the bay under the expansion cover")
pic("UTOP", "marktplaats_b8104f48-21c3-41bd-87bd-67327b1feb3b.jpg", "Used black unit, switched off, from above")
pic(
    "UREAR",
    "marktplaats_5e01865a-660d-436b-b8ab-ec7e749a0e78.jpg",
    "Used black unit: rear right with vent, USB, network and power",
)
pic("UREAR2", "marktplaats_91d466a0-951d-4ec1-9b4b-be536339edbf.jpg", "Used black unit: rear left with audio sockets")
pic("RETRO", "marktplaats_2822af48-669c-4b43-bf91-a66c9cf72a18.jpg", "Used Retro edition: front and left wall")
pic("RETRO2", "marktplaats_9c6c3067-3876-4231-bcdc-2bc689c10afd.jpg", "Used Retro edition: rear right corner")
pic("GOLD", "marktplaats_59d24885-924f-4636-bdf2-b8e32858e981.jpg", "Used Gold edition: whole top")
pic("RED", "marktplaats_3f4a2518-3509-4b52-9889-0afafe075020.jpg", "Used red special edition in its case")
SHOP = "https://www.mpcstuff.com/mpc-live-ii-mk2-stuff/"
P.source(
    "PARTS", url=SHOP, title="Parts shop: list of the single pieces of the MPC Live II with the maker's part numbers", kind="page"
)
T, K, R_ = P.drawing("work/top.json", "M22"), P.drawing("work/top-keys.json", "M22"), P.drawing("work/rear.json", "M25")
XT, XR = P.drawing("work/top-print.json", "M22"), P.drawing("work/rear-print.json", "M25")
t22 = lambda v, how, tol=0.15: drw(v, "M22", how, tol)
r25 = lambda v, how, tol=0.15: drw(v, "M25", how, tol)
ONE = "taken over from the MPC One (packet akai-mpc-one), where it was read on a photo from above; the socket looks the same here"
sin, cos = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
r2 = lambda L: [[round(v, 2) for v in q] for q in L]

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = t22(413.51, "outer width with the rounded edges; the flat top between them is 411.5 = the published width", 0.3), t22(
    247.07, "rear end of the corner flanges to the front edge", 0.3
)
FOOT = r25(2.82, "lower rim of the case above the soles of the feet")
CASE = r25(47.2, "lower rim to the top face")
H = FOOT + CASE
REARY = t22(2.27, "the 1.94 mm screw heads of the rear panel end at y 0.33", 0.2)
P.identity = dict(
    brand="Akai Professional",
    model="MPC Live II",
    maker="inMusic Brands",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=tp(2020, "KEYS", "studio photos and reviews of 2020"),
    status="second version of the MPC Live, with built-in speakers and CV/gate outputs",
    naming='Show as "in the style of a stand-alone pad sampler with speakers"; never as the maker\'s product.',
    colours=[
        "black: this packet",
        "light grey-white with red and black keys (Retro edition)",
        "gold (Gold edition)",
        "red with white graphics (special edition)",
    ],
)
P.extra["variants"] = [
    dict(name="MPC Live II", colour="black #1f2023", packet="this one"),
    dict(
        name="MPC Live II Retro edition",
        colour="off-white case, light grey pads, white, red and blue-grey keys",
        seen="five photos of one used unit (RETRO, RETRO2)",
        same="outline, places and sockets as far as the photos show; not measured",
    ),
    dict(
        name="MPC Live II Gold edition",
        colour="gold top, walls and grille, gold knob caps, black pads and keys",
        seen="six photos of one used unit (GOLD, UNDER)",
        same="outline, places and sockets as far as the photos show; its underside was measured for this packet",
    ),
    dict(
        name="MPC Live II red special edition",
        colour="red case with white graphics, black screen",
        seen="photos of one used unit in its case (RED)",
    ),
]
P.extra["not_this_one"] = (
    "The first MPC Live (2017) has no grille, no speakers and no CV jacks and is another case. Pictures of it and of the later MPC Live III were left out."
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t22(1.0, "corner of the outline", 0.2),
    published=dict(
        width_mm=pub(411.5, "M340", "the flat top; the body is 2 mm wider"),
        depth_mm=pub(243.8, "M340", "the flat top is drawn 243.5 deep"),
        height_mm=pub(45.7, "M340", "case between its rounded edges: drawn 46.0"),
        weight_kg=pub(3.38, "M340"),
    ),
    measured=dict(
        flat_top_width_mm=t22(411.5, "between the rounded edges"),
        flat_top_depth_mm=t22(243.5, "between the rounded edges"),
        edge_round_mm=t22(1.0, "edge and corners"),
        desk_to_pads_mm=H + r25(4.75, "top of a pad"),
        desk_to_knobs_mm=r25(62.02, "top of a Q-Link knob"),
        desk_to_dial_mm=r25(67.07, "top of the data dial"),
    ),
    feet=dict(count=4, size_mm=26.2, centres_mm=[[43.4, 34.8], [370.1, 34.8], [43.4, 214.3], [370.1, 214.3]]),
    engine=dict(
        body_color="#1c1d1f",
        face_color="#1c1d1f",
        top_color="#1f2023",
        legend_color="#e2e4e6",
        legend_dim_color="#c04a4e",
        top_roughness=0.55,
        top_metalness=0.0,
        edge_round_mm=1.0,
    ),
)
P.materials = [
    dict(
        part="cover (top, front and sides)",
        material="plastic (est: no source names it)",
        finish="fine satin black, soft reflections",
        color="#1f2023",
        src="KEYS",
    ),
    dict(
        part="bottom and rear panel",
        material="bent sheet metal (est: thin sharp bend on the pictures)",
        finish="satin black paint, fine grain",
        color="#1c1d1f",
        src="REAR",
    ),
    dict(
        part="speaker grille",
        material="perforated sheet metal",
        finish="satin black, bright glints on the hole edges",
        color="#17181a",
        src="GRILLE",
    ),
    dict(part="pads and keys", material="rubber", finish="matt", color="#17181a", src="CORNER"),
]
P.specs = dict(
    power="power supply 19 V 3.42 A or built-in battery, up to 4 hours",
    display="7 inch colour touch screen",
    buttons=pub(27, "M340", "lit keys"),
    pads=pub(16, "M340", "velocity- and pressure-sensitive, RGB light"),
    knobs=pub(4, "M340", "touch-sensitive, turn without end"),
    encoder=pub(1, "M340", "turn and push"),
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("phones, 6.35 mm", 1),
        ("line out, 6.35 mm TRS (master and outs 3 to 6)", 6),
        ("line in, 6.35 mm TRS", 2),
        ("phono or line in, RCA", 2),
        ("ground terminal", 1),
        ("CV/gate out, 3.5 mm, two gates per jack", 4),
        ("MIDI in, 5-pin DIN", 2),
        ("MIDI out, 5-pin DIN", 2),
        ("SD card slot", 1),
        ("USB 3.0 type A", 2),
        ("USB 3.0 type B", 1),
        ("network (Link), RJ45", 1),
        ("DC in 19 V", 1),
    )
]
P.check("width of the flat top", 411.5, 411.5, "M340", 0.5)
P.check("depth of the flat top", 243.5, 243.8, "M340", 0.5)
P.check("case height between the rounded edges", 46.0, 45.7, "M340", 1.0)
P.check("picture area of the screen, width", 152.82, 150, "M340", 2.5)
P.check("picture area of the screen, height", 95.82, 93, "M340", 3.5)
P.check("outer ring of the drawn 6.35 mm jack against the same jack in the MPC One guide drawing", 15.63, 15.62, "M25", 0.5)


# ---- helpers for shapes --------------------------------------------------------------------------------------------------
def bodies(id, solids, assumed=(), **k):
    """assumed: the numbers in these bodies that nobody measured; they only give the model a depth"""
    f = P.parts[id]["profile"] = P.parts[id]["profile"] or dict(kind="solids", c="drw", src="M25", tol=0.2)
    f.update(solids=solids, **k)
    if assumed:
        f["assumed"] = list(assumed)


def oval(w, h, n=16):  # upright slot with half-round ends
    r = w / 2
    return r2(
        [[r * cos(180 + 180 * i / n), -(h / 2 - r) + r * sin(180 + 180 * i / n)] for i in range(n + 1)]
        + [[r * cos(180 * i / n), (h / 2 - r) + r * sin(180 * i / n)] for i in range(n + 1)]
    )


def cut(q, lo, hi):  # the part of an outline between two upright lines
    for lim, s in ((lo, 1), (hi, -1)):
        n = []
        for (x0, z0), (x1, z1) in zip(q, q[1:] + q[:1]):
            i0, i1 = s * (x0 - lim) >= 0, s * (x1 - lim) >= 0
            if i0:
                n.append((x0, z0))
            if i0 != i1:
                t = (lim - x0) / (x1 - x0)
                n.append((lim, z0 + t * (z1 - z0)))
        q = n
        if not q:
            return None
    return [[round(x, 2), round(z, 2)] for x, z in q]


Wm, Dm = 413.51 / 2, 247.07 / 2  # middle of the unit

# ---- case pieces ---------------------------------------------------------------------------------------------------------
GX0, GX1, GY0 = 5.49, 408.0, 205.8  # window of the speaker grille
P.part(
    "top_cover",
    "Top cover: flat top face",
    "plate",
    dict(
        w=t22(411.5, "between the rounded edges"),
        d=t22(204.0, "y 1.8 to 205.8: the grille begins here", 0.2),
        h=est(2.0, "the top was not seen from below; usual wall of a moulded cover", 1.0),
    ),
    look=dict(type="plate"),
    material="plastic (est: no source names it)",
    colour="#1f2023",
    finish="satin black, fine and even",
    detail=[
        "In the real unit this is one moulding with cover_walls; the line where both bodies meet must not show.",
        "Round the four Q-Link knobs, the master knob and the data dial it is dished: 26.4 mm wide outside and 20.9 at the hole, 39.9 and 31.1 at the dial.",
        "Between the screen and the side wall, and in front of the pads, it is plain.",
    ],
    refs=[
        ("M22", "plan with every opening"),
        ("LS6", "whole top straight on"),
        ("KNOBS", "dishes round the knobs, natural colour"),
        ("KEYS", "surface close up"),
    ],
    build=[
        "Flat plate, set flush into cover_walls and joined with it.",
        "Cut one opening for every pad, key, lamp and knob (opening_ values of each piece) and for the screen.",
        "Sink a dish round each knob from the outer to the inner ring.",
    ],
    unknown=["thickness", "depth of the dishes"],
)
OUT = r2(
    [[1 + cos(a), 1 + sin(a)] for a in range(270, 179, -15)]
    + [[1 + cos(a), 46.2 + sin(a)] for a in range(180, 89, -15)]
    + [[412.51 + cos(a), 46.2 + sin(a)] for a in range(90, -1, -15)]
    + [[412.51 + cos(a), 1 + sin(a)] for a in range(360, 269, -15)]
)
P.part(
    "cover_walls",
    "Top cover: front frame, side walls and rear corners",
    "chassis",
    dict(w=W, d=D, h=CASE),
    look=dict(type="chassis"),
    dims=dict(
        edge_round=t22(1.0, "all outer edges and corners", 0.2),
        rear_flange_w=r25(9.87, "the cover turns this far round both rear corners"),
        rear_opening_x0=r25(9.87, "edge of the opening for the rear panel"),
        rear_opening_x1=r25(403.4, "edge of the opening for the rear panel"),
        rear_opening_top_z=r25(45.5, "edge of the opening for the rear panel", 0.3),
        top_rear_edge_y=t22(0.73, "rear edge of the top between the flanges"),
        grille_window_x0=t22(5.49, "opening for the speaker grille"),
        grille_window_x1=t22(408.0, "opening for the speaker grille", 0.3),
        grille_window_y0=t22(205.8, "opening for the speaker grille"),
        grille_window_bottom_z=photo(5.5, "FRONT", "lower frame under the grille on the straight front render", 0.5),
        wall_thickness=est(2.5, "walls were not seen from inside", 1.0),
    ),
    profile=dict(
        kind="solids",
        what="front_outline: the cover from the front, x from the left edge, z above its own lower rim (2.82 mm above the desk)",
        front_outline=OUT,
        c="drw",
        src="M25",
        tol=0.2,
    ),
    material="plastic (est: no source names it)",
    colour="#1f2023",
    finish="satin black, fine and even",
    detail=[
        "One moulding with top_cover, described as a second body because the flat top carries the openings and printing.",
        "The front is only a frame: 5.5 mm wide at both sides and about 2.7 mm high at the bottom. The speaker grille fills the whole window and runs round the front edge into the top.",
        "At the rear it turns 9.9 mm round both corners; between these flanges and under a 4.5 mm high upper lip lies the metal rear panel.",
        "Each side wall carries a sunk panel with slanted channels (side_grille).",
    ],
    refs=[
        ("M22", "plan"),
        ("M25", "rear outline"),
        ("FRONT", "front frame straight on"),
        ("CORNER", "rear left corner close up"),
        ("LEFT", "left wall"),
    ],
    build=[
        "Box 413.5 x 247.1 x 47.2 with 1 mm round edges, open at the bottom and at the rear, with a window in each side wall for side_grille.",
        "Window for the grille in the front wall and in the front 41 mm of the top.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
P.part(
    "bottom_panel",
    "Bottom and rear panel, one bent metal sheet",
    "chassis",
    dict(
        w=photo(409.0, "UNDER", "the dark sheet inside the rim of the cover", 1.5),
        d=photo(242.5, "UNDER", "y 2.3 to 244.8", 1.5),
        h=r25(42.0, "underside of the sheet to the upper edge of the rear panel", 0.5),
    ),
    look=dict(type="chassis"),
    dims=dict(
        sheet_thickness=est(1.2, "taken over from the MPC One, whose drawing shows the edge of the sheet", 0.3),
        rear_panel_w=r25(392.5, "the opening less a narrow gap", 0.5),
        rear_panel_top_z=r25(45.0, "the opening less a narrow gap", 0.5),
        rear_panel_set_back=REARY,
        underside_above_desk=r25(3.03, "lower line of the rear view", 0.3),
        bay_w=est(88.0, "the plate that covers it is 93.8 wide", 4),
        bay_d=est(121.0, "the plate that covers it is 127.6 long", 4),
    ),
    profile=dict(
        kind="section_yz",
        what="cut through the middle: y from the rear end of the unit, z above the desk",
        section_yz=[[2.27, 3.03], [244.8, 3.03], [244.8, 4.23], [3.47, 4.23], [3.47, 45.0], [2.27, 45.0]],
        c="drw",
        src="M25",
        tol=0.4,
    ),
    material="sheet steel or aluminium (est: the pictures show thin bent metal, not which one)",
    colour="#1c1d1f",
    finish="satin black paint with a fine grain",
    detail=[
        "Flat plate under the whole unit; the rear panel is the same sheet, bent up at the lower rear edge, as on the MPC One.",
        "An opening in its middle for the drive and the battery side is closed by the expansion cover.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("REAR", "rear panel straight on"),
        ("UREAR", "rear panel of a used black unit"),
        ("BAY", "bay under the expansion cover"),
    ],
    build=["Bend the section and pull it along x.", "Cut the sockets, the vent and the screw holes."],
    unknown=["which metal", "whether bottom and rear panel are really one sheet", "exact size of the bay"],
)
P.part(
    "foot",
    "Square rubber foot",
    "foot",
    dict(
        w=r25(26.22, "width in the rear view", 0.2),
        d=photo(26.4, "UNDER", "length on the picture from below", 1.0),
        h=FOOT + 0.21,
        corner_r=photo(1.5, "UNDER", "corner", 0.8),
    ),
    look=dict(type="foot"),
    material="rubber or foam",
    colour="#0e0f10",
    finish="matt",
    detail=["Flat square pads, stuck on; no screw shows."],
    refs=[
        ("UNDER", "all four from below"),
        ("M25", "both rear feet from behind"),
        ("REAR", "rear feet"),
        ("LEFT", "feet from the side"),
    ],
    build=["Rounded box 26.2 x 26.4 x 3.0."],
    unknown=["whether a shallow recess holds them"],
)
bodies(
    "foot",
    [dict(inset=[[0.3, 0], [0, 0.3], [0, 3.03]], w=26.22, d=26.4, r=1.5)],
    ["the lower edge is broken by 0.3"],
    c="photo",
    src="UNDER+REAR",
    tol=0.6,
)
P.part(
    "expansion_cover",
    "Expansion cover (drive bay)",
    "plate",
    dict(
        w=photo(93.8, "UNDER", "x 140.2 to 234.0", 1.0),
        d=photo(127.6, "UNDER", "y 62.3 to 189.9", 1.0),
        h=est(1.2, "as the bottom sheet", 0.4),
        corner_r=photo(5.0, "UNDER", "round corners", 1.0),
    ),
    look=dict(type="plate"),
    dims=dict(
        screw_count=photo(8, "UNDER", "four in dished recesses, four small ones outside them", 0),
        recess_dia=photo(13.0, "UNDER", "dished round recess of the four inner screws", 2.0),
    ),
    maker_part="1AMT150446201",
    material="sheet metal",
    colour="#1c1d1f",
    finish="satin black paint, as the bottom",
    detail=[
        "Covers the bay for a 2.5 inch drive (BAY).",
        "Four screws sit in round dished recesses, four small ones beside them.",
    ],
    refs=[("UNDER", "in place"), ("BAY", "what lies under it"), ("PARTS", "sold on its own under the number 1AMT150446201")],
    build=["Rounded plate 93.8 x 127.6, flush on the bottom sheet.", "Four dished recesses, eight screw holes."],
    unknown=["whether it lies flush or on the sheet"],
)
bodies(
    "expansion_cover",
    [dict(inset=[[0, 0], [0, 0.9], [0.3, 1.2]], w=93.8, d=127.6, r=5.0)]
    + [
        dict(rz=[[0, 0.6], [3.5, 0.6], [6.5, 1.3], [0, 1.3], [0, 0.6]], at=[x, y, 0], cut=True)
        for x in (-30.4, 30.4)
        for y in (47.0, -29.6)
    ],
    ["thickness 1.2", "depth of the dishes 0.6"],
    c="photo",
    src="UNDER",
    tol=1.0,
)
PAN = [[2.98, 0], [3.0, 0.46], [2.93, 0.9], [2.6, 1.4], [2.0, 1.78], [1.2, 1.94]]
P.part(
    "case_screw",
    "Case screw, pan head",
    "screw",
    dict(
        dia=photo(5.8, "REAR", "round head on the straight rear photo", 0.4),
        h=t22(1.94, "the heads of the rear panel from above"),
    ),
    look=dict(type="screw"),
    dims=dict(cross_slot_w=photo(1.0, "REAR", "cross recess", 0.3)),
    profile=dict(kind="revolve", rz=PAN, base="metal sheet", c="drw", src="M22", tol=0.3),
    material="steel",
    colour="#18181a",
    finish="black, half gloss",
    standard="screw_pan_phillips_iso7045",
    detail=["The same pan-head screw as on the MPC One."],
    refs=[("REAR", "six on the rear panel"), ("UNDER", "on the underside"), ("RREAR", "six on the rear panel")],
    build=["Revolve the profile.", "Cross recess in the middle."],
)
bodies(
    "case_screw",
    [
        dict(rz=PAN),
        dict(box=[0.97, 3.0, 2], r=0.3, at=[0, 0, 0.9], cut=True),
        dict(box=[3.0, 0.97, 2], r=0.3, at=[0, 0, 0.9], cut=True),
    ],
    ["length 3.0 and depth 1.0 of the cross recess"],
)
P.part(
    "bay_screw",
    "Small screw of the expansion cover",
    "screw",
    dict(dia=photo(4.0, "UNDER", "round head", 0.8), h=est(1.0, "low head, seen from below only", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#18181a",
    finish="black",
    refs=[("UNDER", "eight on the cover"), ("PARTS", "cover with its eight holes")],
    build=["Low round head with a cross recess."],
)
bodies(
    "bay_screw",
    [
        dict(cyl=[4.0, 1.0], bevel=0.3),
        dict(box=[0.7, 2.2, 1], at=[0, 0, 0.5], cut=True),
        dict(box=[2.2, 0.7, 1], at=[0, 0, 0.5], cut=True),
    ],
    ["height 1.0", "cross recess"],
    c="photo",
    src="UNDER",
    tol=0.8,
)
P.part(
    "type_label",
    "Silver label on the underside",
    "other",
    dict(w=photo(76.9, "UNDER", "width", 1.0), d=photo(50.8, "UNDER", "depth", 1.0), h=est(0.1, "printed foil", 0.05)),
    look=dict(type="other"),
    material="printed foil",
    colour="#b9bcc0",
    finish="silver, small dark text and approval marks",
    detail=[
        "Leave the words and the maker mark out.",
        "A white barcode label 71 x 16 mm lies in front of it and a black one 20 x 15 mm at its rear corner.",
    ],
    refs=[("UNDER", "three labels"), ("REAR", "not on the rear: the panel carries only printed words")],
    build=["Thin plate on the bottom sheet."],
)
P.part(
    "barcode_label",
    "White barcode label on the underside",
    "other",
    dict(w=photo(71.4, "UNDER", "width", 1.0), d=photo(15.9, "UNDER", "depth", 1.0), h=est(0.1, "printed paper", 0.05)),
    look=dict(type="other"),
    material="printed paper",
    colour="#e8e8e6",
    finish="matt white, black bars",
    refs=[("UNDER", "in front of the silver label"), ("PARTS", "list of the pieces; labels are not sold")],
    build=["Thin plate on the bottom sheet."],
)

# ---- speaker grille ------------------------------------------------------------------------------------------------------
GP, GR = 1.86, 1.60
P.part(
    "speaker_grille",
    "Speaker grille, perforated sheet bent round the front edge",
    "grille",
    dict(
        w=t22(401.5, "x 5.9 to 407.6", 0.4),
        d=t22(40.9, "y 206.1 to 247.0", 0.3),
        h=photo(45.1, "FRONT+LEFT", "from 5.5 above the desk to 0.6 above the top face", 0.7),
    ),
    look=dict(type="grille", style="round holes, staggered"),
    dims=dict(
        hole_pitch_x=photo(
            GP,
            "FRONT+LS6+KEYS",
            "centre to centre in one row, from the repeating pattern: 1.88 on the straight front render, 1.83 on the straight top picture, 1.87 on the studio close-up laid flat",
            0.04,
        ),
        row_pitch=photo(
            GR,
            "FRONT+LS6+KEYS",
            "row to row, every second row shifted by half a pitch: 1.63 on the front render, 1.58 on the top picture, 1.59 on the studio close-up",
            0.04,
        ),
        hole_dia=photo(1.35, "FRONT", "round holes", 0.2),
        first_row_y=photo(207.3, "LS6", "first row on the top, 1.5 mm in front of the window edge", 0.4),
        rows_on_top=photo(24, "LS6", "rows on the flat top, y 207.3 to 244.1", 1),
        first_row_z=photo(47.6, "FRONT", "highest row on the front", 0.5),
        rows_on_front=photo(26, "FRONT", "rows on the front, z 47.6 down to 7.6", 1),
        first_hole_x=photo(6.2, "FRONT", "first hole of the odd rows, 7.1 in the even ones", 0.4),
        holes_per_row=photo(216, "FRONT", "worked out from the pitch and the width, not counted", 5),
        bend_r=t22(1.07, "round front edge", 0.3),
        stands_above_top=photo(0.6, "LEFT+RIGHT", "its surface over the top face at the end of both side views", 0.4),
        sheet_thickness=est(1.0, "usual for this hole size", 0.3),
    ),
    profile=dict(kind="solids", c="photo", src="FRONT+LEFT+LS6", tol=0.5),
    material="perforated sheet metal (est: glints on the hole edges, no source names it)",
    colour="#17181a",
    finish="satin black paint, the edges of the holes glint",
    detail=[
        "One sheet: 40 mm deep on the top, then a tight bend, then 44 mm down the front.",
        "About 10 800 round holes in staggered rows, the same pattern on the top and on the front; one row lies on the bend.",
        "Behind it are two speakers; they can not be seen through the holes.",
    ],
    refs=[
        ("GRILLE", "top part and left end"),
        ("FRONT", "whole front straight on"),
        ("KEYS", "holes close up"),
        ("KNOBS", "right end"),
        ("LS6", "whole top part"),
    ],
    build=[
        "Bend a 1 mm sheet: flat top part, 1 mm radius, front part.",
        "Holes: x = 6.2 + 1.86 i in odd rows, 7.13 + 1.86 i in even rows, i = 0 to 215; rows at y = 207.3 + 1.6 k on the top and z = 47.6 - 1.6 k on the front. Use an image texture or real holes.",
        "Dark space behind it.",
    ],
    unknown=["how it is fixed"],
)
bodies(
    "speaker_grille",
    [
        dict(
            side=[
                [-20.45, 44.1],
                [-20.45, 45.1],
                [18.9, 45.1],
                [19.6, 44.9],
                [20.2, 44.4],
                [20.45, 43.6],
                [20.45, 0],
                [19.45, 0],
                [19.45, 43.2],
                [19.2, 43.9],
                [18.5, 44.1],
            ],
            w=401.5,
        )
    ],
    ["thickness of the sheet 1.0"],
    how="the holes are not in the bodies: cut or texture them by the rule in build and dims",
)

# ---- screen --------------------------------------------------------------------------------------------------------------
P.part(
    "screen",
    "Touch screen glass",
    "display",
    dict(
        w=t22(177.1, "x 183.5 to 360.6"),
        d=t22(111.3, "y 31.33 to 142.63"),
        h=est(0.0, "the glass looks flush with the top face on every picture", 0.3),
    ),
    look=dict(type="display", style="lcd", screen=dict(x=195.64, y=39.07, w=152.82, d=95.82), accent="#d33a44"),
    dims=dict(
        opening_w=K["screen.opening"].w,
        opening_d=K["screen.opening"].h,
        opening_corner_r=t22(1.12, "corner of the opening"),
        window_w=t22(152.82, "picture area"),
        window_d=t22(95.82, "picture area"),
        window_x=t22(272.05, "middle of the picture area"),
        window_y=t22(86.98, "middle of the picture area"),
        published_window_w=pub(150, "M340", "display 150 x 93 mm"),
        published_window_d=pub(93, "M340", "display 150 x 93 mm"),
        diagonal=pub(176, "M340", "6.9 inch"),
        glass_thickness=est(1.1, "usual cover glass of a 7 inch touch screen", 0.5),
    ),
    maker_part="1AOTUMOH9344MD-T",
    material="glass, printed black behind the border",
    colour="#08090a",
    finish="high gloss; off it is one black mirror",
    light=dict(where="picture area only", note="show our own generic picture, never the maker's screen"),
    refs=[
        ("M22", "opening, glass and picture area"),
        ("LS6", "straight on, switched on"),
        ("UTOP", "switched off: one black glass"),
        ("KEYS", "edge of the glass close up"),
    ],
    build=[
        "Cut the opening in the cover.",
        "Glass plate with a fine bevel, 0.35 mm gap all round, flush with the top.",
        "Emissive picture area behind it.",
    ],
    unknown=["thickness of the glass"],
)
bodies(
    "screen",
    [dict(inset=[[0, -1.1], [0, -0.15], [0.15, 0]], w=177.1, d=111.3, r=1.0)],
    ["thickness of the glass 1.1"],
    c="drw",
    src="M22",
    tol=0.15,
)

# ---- pads and keys -------------------------------------------------------------------------------------------------------
PAD = K["pad_1.base"]
PADH, SPLIT = r25(
    4.75, "top line of the pads in the rear view: 54.77 above the desk; the straight side render agrees within 0.4"
), photo(2.6, "LEFT", "the glowing part ends here: 2.4 to 2.8 on the left row of pads", 0.3)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=PAD.w, d=PAD.h, h=PADH, corner_r=PAD.r),
    look=dict(type="performance_pad", style="unlit rubber_grey", cap_color="#1b1c1e", photo_color="#70757a"),
    dims=dict(
        opening_w=K["pad_1.opening"].w,
        opening_d=K["pad_1.opening"].h,
        opening_corner_r=K["pad_1.opening"].r,
        top_w=K["pad_1.top"].w,
        top_d=K["pad_1.top"].h,
        clear_layer_h=SPLIT,
        wall_h=r25(3.76, "second line from the top in the rear view: here the round edge begins"),
        pitch=t22(38.42, "centre to centre, both ways"),
    ),
    profile=dict(kind="solids", c="drw", src="M22+M25", tol=0.2),
    material="rubber: a dark skin on a translucent lower layer",
    colour="#1b1c1e skin, #70757a lower layer",
    finish="matt, fine grain; the lower layer is milky",
    detail=[
        "Two layers as on the MPC One: a black skin lies on a milky body; from the side the lower half of the wall is the clear body.",
        "Lit, only the clear band round the foot glows; the top stays dark.",
        "All sixteen are the same.",
        "Bigger than those of the MPC One: 30.9 mm instead of 24.5.",
    ],
    light=dict(where="clear lower part of the wall, all round", states=["any RGB colour"], src="M340"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber over a pressure sensor, moves very little", 0.4)),
    refs=[
        ("M22", "plan"),
        ("M25", "side outline"),
        ("PADS", "lit pads at a slant"),
        ("CORNER", "skin and clear layer close up"),
        ("LEFT", "left row from the side"),
    ],
    build=[
        "Rounded box with the base size, upright to wall_h, then a 1 mm round edge.",
        "Split the wall at clear_layer_h into two materials: clear below, black above.",
        "Opening 0.4 mm larger on every side.",
    ],
    maker_part="1ARU1510638",
)
bodies(
    "pad",
    [
        dict(inset=[[0, -1.0], [0, 2.6]], w=30.92, d=30.92, r=1.0, colour="#70757a"),
        dict(inset=[[0, 2.6], [0, 3.76], [0.13, 4.25], [0.45, 4.6], [1.15, 4.75]], w=30.92, d=30.92, r=1.0, colour="#1b1c1e"),
    ],
    ["the clear layer goes on 1.0 below the top face"],
)


def key(id, name, like, h, refs, number, lettering, count, **kw):
    a, b, c = (K[f"{like}.{q}"] for q in ("opening", "base", "top"))
    P.part(
        id,
        name,
        "button",
        dict(w=b.w, d=b.h, h=h, corner_r=b.r),
        look=dict(type="button", style="rect", cap_color="#17181a", light="#ff8a3c", hole=dict(w=plain(a.w), d=plain(a.h))),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=a.r,
            top_w=c.w,
            top_d=c.h,
            edge_round=t22(1.0, "round upper edge, from both outlines"),
            wall_h=h - 1.0,
        ),
        material="black rubber with translucent lettering",
        colour="#17181a, lettering #9a9da1 when off",
        finish="matt, fine grain",
        detail=[
            "Soft block with a round upper edge and a flat top.",
            lettering,
            f"All {count} keys of this field are one rubber mat (part number {number}); in a model each key can be its own body.",
        ],
        light=dict(where="the lettering only", states=["off (grey)", "amber", "red", "green on PLAY"], src="KEYS"),
        motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual rubber key", 0.5)),
        refs=refs,
        build=[
            "Rounded box with the base size, 1 mm round edge at the top.",
            "Lettering flush in the top, a little transparent, lit from below.",
            "Opening 0.5 mm larger on every side.",
        ],
        maker_part=number,
        **kw,
    )
    w, d, r, t = plain(b.w), plain(b.h), plain(b.r), float(h)
    bodies(
        id,
        [dict(inset=[[0, -1.0]] + [[round(1 - cos(q), 2), round(t - 1 + sin(q), 2)] for q in (0, 30, 60, 90)], w=w, d=d, r=r)],
        ["goes on 1.0 below the top face"],
        c="drw",
        src="M22+M25",
        tol=0.3,
    )


KEYH = r25(2.62, "top line of the keys in the rear view: 52.65 above the desk", 0.3)
key(
    "key_wide",
    "Low wide key (upper rows and Q-LINK)",
    "bank_a",
    KEYH,
    [
        ("M22", "plan"),
        ("CORNER", "eight of them close up"),
        ("QLINK", "Q-LINK key close up"),
        ("PARTS", "mat of 12 keys, 1ARU151067301"),
    ],
    "1ARU151067301",
    "The bank keys carry a glowing bar 12.0 x 2.0 mm instead of words.",
    12,
)
key(
    "key_square",
    "Square key (lower rows)",
    "menu",
    KEYH,
    [("M22", "plan"), ("KEYS", "all fourteen close up"), ("LS6", "straight on, lit"), ("PARTS", "mat of 14 keys, 1ARU151067401")],
    "1ARU151067401",
    "Words of 2.6 mm high capitals, some on two lines.",
    14,
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
QRZ = [
    [9.0, 0],
    [8.94, 1.82],
    [8.82, 2.12],
    [8.69, 2.30],
    [8.33, 2.86],
    [7.98, 3.59],
    [7.61, 4.66],
    [7.28, 5.75],
    [6.99, 6.85],
    [6.75, 8.03],
    [6.52, 9.49],
    [6.42, 10.23],
    [6.24, 11.69],
    [6.14, 12.80],
    [6.07, 14.05],
    [6.03, 14.67],
    [5.73, 15.17],
    [5.08, 15.99],
]
SINK = 3.99
QL = r2([r, z - SINK] for r, z in QRZ)
SAME = "The same part as on the MPC One (one part number for both); outline and grooves come from the front drawing of that unit, the rings of this unit's plan have the same diameters."
METAL = "#5a5c5e"


def dished(outer, inner, foot):
    return dict(dish_dia=outer, opening_dia=inner, foot_dia=foot)


P.part(
    "qlink_knob",
    "Q-Link knob",
    "encoder",
    dict(
        dia=t22(18.0, "widest at the foot, below the top face"),
        h=r25(12.0, "rear view: 62.02 above the desk", 0.3),
        top_dia=t22(10.26, "flat top inside the chamfer"),
    ),
    look=dict(type="encoder", style="large fluted", cap_color=METAL, body_color="#121314", ribs=18),
    dims=dict(
        **dished(t22(26.36, "outer ring of the dish"), t22(20.15, "hole; the ring above it is 20.89"), t22(18.0, "foot")),
        foot_below_top_face=r25(3.99, "the 15.99 mm high knob ends 12.0 above the top face", 0.3),
        upper_rim_dia=r25(12.06, "widest near the top", 0.2),
        flute_count=t22(18, "counted in the plan", 0),
        pitch=t22(31.07, "four knobs in one column"),
    ),
    profile=dict(kind="revolve", rz=QL, base="top face", c="drw", src="M25", tol=0.3),
    material="plastic with a metal cap",
    colour=f"#121314 body, {METAL} cap",
    finish="satin black; cap of spun metal with fine rings",
    detail=[
        "Bell shape: wide foot, slim waist, upright upper part; the cap with its 45 degree chamfer is bright spun metal.",
        "18 fine grooves run from the cap down the side and fade out on the foot.",
        "It stands 4 mm deep in a dish of the cover, so only 12 mm show.",
        SAME,
        "No pointer line.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end, feels the finger"),
    refs=[
        ("M22", "plan with grooves and rings"),
        ("M25", "height behind the case"),
        ("KNOBS", "four knobs close up"),
        ("QLINK", "first knob close up"),
        ("RIGHT", "from the side"),
    ],
    build=[
        "Revolve the profile, split at the rim into black body and metal cap.",
        "Cut 18 V-shaped grooves.",
        "Dish and hole in the cover.",
    ],
    unknown=["shaft"],
    maker_part="1APT15106213",
)
at_ = lambda rz, z: next(a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(rz, rz[1:]) if a[1] <= z <= b[1])


def groove(rz, dia, heights, depth):
    return [(at_(rz, heights[0]) - depth(heights[0]) + dia / 2, 17)] + [(at_(rz, z) - depth(z) + dia / 2, z) for z in heights]


QW = lambda z: 0.68 * min(1, max(0, (7.98 - at_(QRZ, z)) / 1.95))
QG = groove(QRZ, 0.69, [14.6, 12.8, 10.23, 8.03, 5.75, 4.66, 3.59], lambda z: 0.345 - math.sqrt(0.345**2 - QW(z) ** 2 / 4))


def small_knob():
    i = next(n for n, q in enumerate(QL) if q[1] > 10.0)
    lo, hi = QL[: i + 1], [[0, QL[i][1]]] + QL[i:]
    return [dict(rz=lo), dict(rz=hi, colour=METAL, metal=True)] + [
        dict(path=r2([r * cos(20 * k), r * sin(20 * k), z - SINK] for r, z in QG), dia=0.69, cut=True) for k in range(18)
    ]


bodies("qlink_knob", small_knob())
LINE = r2(
    [[0.6, 0], [0, 0]][:0]
    + [[0, -1.0, 12.05], [0, -5.1, 12.05], [0, -6.05, 10.7], [0, -6.3, 7.6], [0, -6.8, 4.0], [0, -7.5, 0.8]]
)
P.part(
    "master_knob",
    "Master volume knob",
    "knob",
    dict(
        dia=t22(18.0, "widest at the foot, below the top face"),
        h=r25(12.51, "rear view: 62.02 and a rib up to 62.53 above the desk", 0.3),
        top_dia=t22(10.26, "flat top inside the chamfer"),
    ),
    look=dict(type="knob", style="pointer", cap_color=METAL, body_color="#121314"),
    dims=dict(
        **dished(t22(26.36, "outer ring of the dish"), t22(20.15, "hole; the ring above it is 20.89"), t22(18.0, "foot")),
        foot_below_top_face=r25(3.99, "as the Q-Link knobs", 0.3),
        pointer_w=photo(0.9, "CORNER", "white line", 0.2),
    ),
    profile=dict(kind="revolve", rz=QL, base="top face", c="drw", src="M25", tol=0.3),
    material="plastic with a metal cap",
    colour=f"#121314 body, {METAL} cap, white pointer",
    finish="satin black; cap of spun metal",
    detail=[
        "Same body, dish and hole as the Q-Link knobs.",
        "A white line runs from the middle of the cap over its edge down the side to the foot.",
        'Sold as "top right controls" of the MPC X and MPC Live II.',
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual volume control; no scale is printed", 20)),
    refs=[
        ("M22", "plan"),
        ("M25", "height, rib of the pointer"),
        ("CORNER", "close up with the white line"),
        ("UTOP", "in place"),
    ],
    build=["Copy qlink_knob.", "White line 0.9 mm wide on the cap and down the side."],
    unknown=["shaft"],
    maker_part="1ATWPT1510624601",
)
bodies("master_knob", small_knob() + [dict(path=LINE, dia=0.9, colour="#eceded")])
DRZ = [
    [14.0, 0],
    [13.05, 1.98],
    [12.88, 3.05],
    [12.72, 4.11],
    [12.58, 5.18],
    [12.46, 6.25],
    [12.26, 8.84],
    [12.06, 10.53],
    [11.93, 12.53],
    [11.86, 14.27],
    [10.59, 15.99],
]
UP = 1.06
DL = [[14.12, 0]] + r2([r, z + UP] for r, z in DRZ[1:])
P.part(
    "data_dial",
    "Data dial",
    "encoder",
    dict(
        dia=t22(28.24, "widest at the foot"),
        h=r25(17.05, "rear view: 67.07 above the desk", 0.3),
        top_dia=t22(21.36, "flat top inside the chamfer"),
    ),
    look=dict(type="encoder", style="large fluted", cap_color=METAL, body_color="#121314", ribs=15),
    dims=dict(
        opening_dia=t22(30.9, "hole; the ring above it is 31.12"),
        dish_dia=t22(39.87, "outer ring of the dish"),
        upper_rim_dia=r25(23.92, "at 15.3 mm height", 0.2),
        flute_count=t22(15, "counted in the plan", 0),
    ),
    profile=dict(kind="revolve", rz=DL, base="top face", c="drw", src="M25", tol=0.3),
    material="plastic with a metal cap",
    colour=f"#121314 body, {METAL} cap",
    finish="satin black; cap of spun metal with fine rings",
    detail=[
        "15 round finger grooves down the side; the cap with its chamfer is spun metal.",
        "It stands in a dished ring of the cover.",
        SAME + " Here it ends 1.1 mm higher above the top face.",
        "No pointer line.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual push of an encoder", 0.4)),
    refs=[
        ("M22", "plan with grooves and rings"),
        ("M25", "side outline above the case"),
        ("KNOBS", "close up"),
        ("RIGHT", "from the side"),
        ("LS6", "straight from above"),
    ],
    build=[
        "Revolve the profile, split at the rim into black body and metal cap.",
        "Cut 15 round grooves.",
        "Dish and hole in the cover.",
    ],
    unknown=["steps per turn"],
    maker_part="1APT15106214",
)
DG = groove(DRZ, 2.78, [14.27, 10.53, 6.25, 2.6], lambda z: 0.6 + 0.14 * (z - 2.6) / 11.67)
bodies(
    "data_dial",
    [dict(rz=DL[:-1]), dict(rz=[[0, DL[-2][1]]] + DL[-2:], colour=METAL, metal=True)]
    + [
        q
        for k in range(15)
        for q in (
            dict(path=r2([r * sin(24 * k), r * cos(24 * k), z + UP] for r, z in DG), dia=2.78, cut=True),
            dict(ball=2.78, at=r2([[DG[-1][0] * sin(24 * k), DG[-1][0] * cos(24 * k), 2.6 - 1.39 + UP]])[0], cut=True),
        )
    ],
)
P.part(
    "led_lens",
    "Q-Link lamp",
    "led",
    dict(dia=t22(3.02, "lens"), h=photo(0.1, "QLINK", "looks level with the top face", 0.2)),
    look=dict(type="led", light="#ff5a2a"),
    dims=dict(opening_dia=t22(3.23, "hole in the cover")),
    material="translucent red plastic",
    colour="#8e3038 off, #ffb000 to #ff3b20 on",
    finish="smooth",
    light=dict(colour="#ff5a2a", where="whole lens", note="the lit one looks yellow-orange with a red rim on the close-up"),
    refs=[
        ("M22", "four lamps under the Q-LINK key"),
        ("QLINK", "one lit, three off, close up"),
        ("KNOBS", "in place"),
        ("M23", "what they show"),
    ],
    build=["Round lens 3.0 mm in a 3.2 mm hole."],
)
bodies(
    "led_lens",
    [dict(cyl=[3.02, 1.1], at=[0, 0, -1.0], colour="#8e3038")],
    ["length of the lens 1.0"],
    c="drw",
    src="M22",
    tol=0.15,
)

# ---- rear pieces; height 0 is the face of the rear panel -------------------------------------------------------------------
out_ = lambda v, how, tol=0.3: t22(v, how, tol) + REARY  # drawn behind y 0; the panel lies 2.27 mm deeper
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(dia=r25(15.63, "round washer"), protrude=out_(5.21, "plan, end of the nose")),
    look=dict(type="socket", style="jack_6_35 hex black"),
    dims=dict(
        washer_dia=r25(15.63, "round washer on the panel"),
        washer_h=est(1.0, "as on the MPC One", 0.4),
        nut_af=est(
            13.8,
            "hexagon nut with cut corners and notches as on the MPC One: here the drawing shows its flats 6.3 from the middle at the notches",
            0.5,
        ),
        collar_dia=r25(11.8, "ring between nut and thread"),
        thread_dia=r25(9.08, "ring", 0.2),
        nose_dia=r25(7.36, "nose"),
        bore_dia=r25(6.35, "plug hole"),
    ),
    profile=dict(kind="solids", c="drw", src="M22+M25", tol=0.4),
    material="black plastic, metal contacts inside",
    colour="#141516",
    finish="satin",
    detail=[
        "A round washer lies on the panel, on it the hexagon nut with a notch in every flat, then the thread and a narrower nose.",
        "Every nut is turned differently.",
        "The phones jack is drawn 0.66 mm shorter than the others.",
    ],
    refs=[
        ("M25", "rear view"),
        ("M22", "plan behind the edge"),
        ("REAR", "nine of them straight on"),
        ("EREAR", "at a slant"),
        ("UREAR2", "on a used unit"),
    ],
    build=["Washer, hexagon nut with cut corners and six notches, thread, nose, plug hole."],
)
HEX = r2([6.9 * cos(a) - u * sin(a), 6.9 * sin(a) + u * cos(a)] for a in range(0, 360, 60) for u in (-3.65, 3.65))
UU = r2([[-1.2, 5.3]] + [[-1.2 * cos(a), 2.47 - 1.2 * sin(a)] for a in range(0, 181, 20)] + [[1.2, 5.3]])
bodies(
    "jack_635",
    [
        dict(cyl=[15.63, 1.0], bevel=0.2),
        dict(xy=HEX, h=4.3, at=[0, 0, 1.0], within=dict(rz=[[7.7, 0.5], [7.7, 3.8], [6.75, 4.75]])),
    ]
    + [dict(pts=UU, d=2.0, at=r2([[7.25 * sin(a), -7.25 * cos(a), 0]])[0], turn=a, cut=True) for a in range(30, 360, 60)]
    + [
        dict(rz=[[5.3, 1.0], [5.3, 6.0], [4.54, 6.4]]),
        dict(rz=[[3.75, 6.0], [3.68, 7.48]]),
        dict(cyl=[6.35, 9.0], at=[0, 0, -0.5], cut=True),
        dict(cyl=[6.6, 0.3], at=[0, 0, 0.3], colour="#050505"),
    ],
    [
        "thickness of the washer 1.0",
        "height of nut 5.3 and thread 6.4, scaled from the MPC One",
        "a dark disc 0.3 mm in front of the panel closes the plug hole",
    ],
)
P.part(
    "cv_jack",
    "3.5 mm CV/gate jack",
    "socket",
    dict(dia=r25(7.06, "outer ring"), protrude=est(0.0, ONE, 0.4)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        hole_dia=r25(7.56, "hole in the panel"),
        ring_inner_dia=r25(6.66, "inner edge of the ring"),
        collar_dia=r25(5.14, "inner step"),
        bore_dia=r25(3.63, "plug hole"),
    ),
    material="black plastic bush, metal contacts inside",
    colour="#141415",
    finish="satin black",
    refs=[("M25", "four circles"), ("REAR", "straight on"), ("RREAR", "straight on")],
    build=["Hole 7.56 mm, bush 7.06 mm level with the panel, funnel to the plug hole 3.6 mm."],
)
bodies(
    "cv_jack",
    [dict(rz=[[3.53, -3.0], [3.53, -0.2], [3.33, 0]]), dict(rz=[[1.81, -4.0], [1.81, -0.75], [2.57, 0], [2.6, 0.05]], cut=True)],
    ["depth of the step 0.75"],
)
P.part(
    "midi_din",
    "MIDI socket, 5-pin DIN",
    "socket",
    dict(dia=r25(14.12, "inner edge of the metal ring"), recess=est(1.8, ONE, 0.5)),
    look=dict(type="socket", style="din"),
    dims=dict(
        hole_dia=r25(18.15, "round hole in the panel"),
        insert_dia=r25(12.09, "black insert"),
        key_w=r25(2.62, "coding notch at the upper side"),
        pin_count=r25(5, "counted", 0),
        pin_circle_dia=est(7.0, "as on the MPC One, whose drawing shows it whole", 0.2),
    ),
    material="bright metal ring, black plastic insert",
    colour="#c4c6c9 metal ring, #1c1f24 insert",
    finish="bright metal round a dull black insert",
    detail=["The coding notch is at the top; the five contacts lie in the lower half."],
    standard="din_5_pcb_lumberg_0105_05",
    refs=[("M25", "rear view"), ("REAR", "four straight on, bright rings"), ("UREAR2", "on a used unit")],
    build=["Hole 18.15 mm, bright ring behind it, black insert with notch and five contacts."],
)
CON = ((-90, 120, 1.5), (-45, 135, 1.7), (0, 0, 1.7), (45, 45, 1.7), (90, 60, 1.5))
bodies(
    "midi_din",
    [
        dict(rz=[[7.06, -4.0], [8.6, -4.0], [8.6, -1.8], [7.06, -1.8], [7.06, -4.0]], colour="#c4c6c9", metal=True),
        dict(cyl=[12.09, 6.0], at=[0, 0.06, -8.7], colour="#1c1f24"),
        dict(box=[2.62, 3.4, 6.0], at=[0, -5.0, -8.0], cut=True),
    ]
    + [
        q
        for a, t, dia in CON
        for q in (
            dict(cyl=[dia, 5.0], at=r2([[-3.5 * sin(a), 0.06 + 3.5 * cos(a), -7.5]])[0], cut=True),
            dict(box=[0.8, 3.6, 5.0], at=r2([[-3.5 * sin(a), 0.06 + 3.5 * cos(a), -7.5]])[0], turn=t, cut=True),
        )
    ],
    ["depths of ring and insert", "depth of notch and contact holes"],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=r25(8.37, "metal sleeve"), protrude=out_(5.56, "plan, end of the sleeve")),
    look=dict(type="socket", style="rca"),
    dims=dict(
        hole_dia=r25(11.6, "hole in the panel"),
        collar_dia=r25(11.09, "black collar"),
        sleeve_inner_dia=r25(7.36, "inner edge of the sleeve"),
        insert_dia=r25(5.95, "coloured insert"),
        bore_dia=r25(3.33, "plug hole"),
    ),
    material="gold-coloured metal sleeve, coloured plastic insert",
    colour="#d3a95c sleeve; insert white (left) or #c9202c (right)",
    finish="bright metal",
    detail=["Upper one white (L), lower one red (R)."],
    refs=[
        ("M25", "rings in the rear view"),
        ("REAR", "both straight on, gold with white and red"),
        ("EREAR", "at a slant"),
        ("UREAR2", "on a used unit"),
    ],
    build=["Black collar in the hole, gold sleeve 8.4 mm wide, coloured insert with a 3.3 mm hole."],
)


def rca(c):
    return [
        dict(cyl=[11.09, 1.5], at=[0, 0, -1.0], colour="#141415"),
        dict(rz=[[3.68, 0], [4.18, 0], [4.18, 7.4], [4.0, 7.83], [3.68, 7.83], [3.68, 0]], colour="#d3a95c", metal=True),
        dict(rz=[[1.67, 0], [3.68, 0], [3.68, 6.9], [2.98, 7.3], [1.67, 7.3], [1.67, 0]], colour=c),
        dict(cyl=[3.33, 0.2], at=[0, 0, 1.0], colour="#050505"),
    ]


bodies("rca", rca("#e4e4e0"), ["length of the insert 7.3", "collar stands out 0.5"])
P.parts["rca_red"] = dict(
    P.parts["rca"],
    id="rca_red",
    name="RCA socket, red",
    same_as="rca",
    profile=dict(P.parts["rca"]["profile"], solids=rca("#c9202c")),
)
P.parts["rca"]["name"] += ", white"
P.part(
    "gnd_post",
    "Ground terminal (thumb screw)",
    "screw",
    dict(dia=r25(9.08, "knurled ring"), h=out_(12.12, "plan, end of the screw")),
    look=dict(type="screw"),
    dims=dict(
        ring_face_dia=r25(8.07, "face of the knurled ring"),
        neck_dia=r25(6.05, "post in the middle"),
        end_dia=r25(5.04, "its flat end"),
    ),
    material="brass-coloured metal",
    colour="#c9b48a",
    finish="bright, knurled ring",
    detail=["A knurled nut on a round post with a domed, spun end."],
    refs=[("M25", "five rings"), ("M22", "plan behind the edge"), ("REAR", "straight on"), ("EREAR", "at a slant")],
    build=["Knurled ring 9.1 mm wide, post 6 mm wide with a broken edge."],
    unknown=["where the knurled ring ends along its length"],
)
bodies(
    "gnd_post",
    [
        dict(rz=[[4.0, 0], [4.0, 3.5]], colour="#c9b48a", metal=True),
        dict(
            xy=r2([(4.54 if i % 2 else 4.3) * sin(6 * i), (4.54 if i % 2 else 4.3) * cos(6 * i)] for i in range(60)),
            h=6.0,
            at=[0, 0, 3.5],
            colour="#c9b48a",
            metal=True,
        ),
        dict(rz=[[3.03, 9.0], [3.03, 13.9], [2.52, 14.39]], colour="#c9b48a", metal=True),
    ],
    ["the ring runs from 3.5 to 9.5 mm", "count of the teeth"],
)
P.part(
    "speaker_switch",
    "Speaker switch",
    "switch",
    dict(
        w=r25(7.05, "upright slot in the panel"),
        hgt=r25(9.58, "upright slot in the panel"),
        protrude=out_(1.37, "plan, end of the button", 0.4),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(button_dia=r25(6.05, "round button"), travel=r25(3.5, "slot height less the button", 0.3)),
    material="metal-coloured button in a black slot",
    colour="#cececc",
    finish="silver, flat face with a broken edge; ribs show behind it in the slot",
    detail=["A round button that slides up for ON and down for OFF."],
    motion=dict(kind="slide", axis="z", travel_mm=r25(3.5, "slot height less the button", 0.3), stops=2),
    refs=[("M25", "slot and button"), ("REAR", "at OFF, straight on"), ("EREAR", "at a slant"), ("UREAR2", "on a used unit")],
    build=["Slot with half-round ends, black slider with ribs behind it, button 6 mm."],
    unknown=["depth of the slot"],
)
bodies(
    "speaker_switch",
    [
        dict(xy=oval(7.05, 9.58), h=0.3, at=[0, 0, -2.3], colour="#0b0b0c"),
        dict(cyl=[6.05, 5.5], at=[0, 1.76, -2.0], bevel=0.5, colour="#cececc", metal=True),
    ],
    ["depth of the slot 2.0"],
)
P.part(
    "line_phono_switch",
    "LINE / PHONO switch",
    "switch",
    dict(
        w=r25(5.54, "opening in the panel"),
        hgt=r25(4.04, "opening in the panel"),
        recess=photo(0.3, "REAR", "the slider looks level with the panel or a little behind it", 0.5),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(slider_w=r25(2.52, "slider"), slider_h=r25(3.03, "slider"), travel=r25(2.5, "opening less the slider", 0.3)),
    material="black plastic",
    colour="#141415",
    finish="satin, fine ribs on the slider",
    motion=dict(kind="slide", axis="x", travel_mm=r25(2.5, "opening less the slider", 0.3), stops=2),
    detail=["Drawn and photographed at the PHONO side."],
    refs=[("M25", "opening and slider"), ("REAR", "straight on"), ("RREAR", "straight on")],
    build=["Opening 5.5 x 4.0 mm, slider 2.5 x 3 mm with fine upright ribs."],
)
bodies(
    "line_phono_switch",
    [dict(box=[5.54, 4.04, 0.3], at=[0, 0, -2.0], colour="#0b0b0c")]
    + [dict(box=[0.35, 3.03, 1.4], at=[round(-0.9 + 0.6 * i, 2) + 1.0, 0, -1.7]) for i in range(4)]
    + [dict(box=[2.52, 3.03, 1.0], at=[1.0, 0, -1.7])],
    ["depth 1.7"],
)
P.part(
    "volume_knob",
    "Record volume knob at the rear",
    "knob",
    dict(dia=r25(10.6, "the grip"), protrude=out_(9.19, "plan, face of the knob")),
    look=dict(type="knob", style="smooth", body_color="#121213", cap_color="#1b1b1c"),
    dims=dict(
        hole_dia=r25(11.6, "hole in the panel"),
        face_dia=r25(8.57, "flat face inside the chamfer"),
        pointer_w=photo(1.3, "REAR", "white line", 0.3),
        pointer_len=photo(3.6, "REAR", "white line", 0.5),
    ),
    profile=dict(kind="revolve", rz=[[5.3, 0], [5.2, 10.45], [4.28, 11.46]], base="rear panel", c="drw", src="M22+M25", tol=0.4),
    material="plastic",
    colour="#121213",
    finish="satin black, fine knurl on the side, white pointer line",
    motion=dict(kind="rotate", axis="y", range_deg=est(270, "no scale is printed", 20)),
    detail=["The same small knob as on the MPC One; it stands 5 mm further out here."],
    refs=[("M25", "rear view"), ("M22", "plan behind the edge"), ("REAR", "straight on"), ("EREAR", "at a slant")],
    build=["Revolve the profile.", "Fine straight knurl on the side.", "White pointer line from r 1.5 mm to the rim."],
    maker_part="BART-K00701",
)
bodies(
    "volume_knob",
    [dict(rz=[[5.3, 0], [5.2, 10.45], [4.28, 11.46]]), dict(box=[1.3, 3.4, 0.12], at=[0, -2.8, 11.4], colour="#e8e8e8")],
    ["the pointer stands out 0.06"],
)
P.part(
    "sd_slot",
    "SD card slot",
    "socket",
    dict(w=r25(25.42, "slot"), hgt=r25(3.23, "slot"), recess=est(24.0, "depth of a full-size card slot", 6)),
    look=dict(type="socket", style="sd"),
    dims=dict(card_stands_out=out_(1.88, "plan: the drawn card behind the panel", 0.4)),
    material="opening in the panel, card guide behind it",
    colour="#050505",
    finish="dark, bright contacts show inside",
    refs=[("M25", "slot with a card"), ("REAR", "empty slot straight on"), ("RREAR", "straight on")],
    build=["Slot 25.4 x 3.2 mm through the panel, no card in it."],
)
bodies(
    "sd_slot",
    [dict(box=[25.42, 3.23, 0.2], at=[0, 0, -8.0])],
    ["a dark sheet 8 mm behind the panel stands for the inside of the slot"],
)
P.part(
    "usb_a_dual",
    "Double USB 3.0 type A socket",
    "socket",
    dict(
        w=r25(15.63, "outer edge"),
        hgt=r25(16.76, "outer edge"),
        recess=est(0.4, "its bright edge looks level with the panel on the straight photo", 0.5),
    ),
    look=dict(type="socket", style="usb_a blue"),
    dims=dict(
        corner_r=r25(1.56, "outer corners"),
        mouth_w=r25(12.61, "opening of one socket"),
        mouth_h=r25(5.2, "opening of one socket", 0.4),
        port_1_up=r25(4.27, "middle of the upper opening above the middle", 0.3),
        port_2_down=r25(4.32, "middle of the lower opening below the middle", 0.3),
        web_h=r25(3.4, "metal web between both", 0.3),
    ),
    material="metal shell, blue plastic tongues",
    colour="#ccccc7 shell, #2b86c9 tongues",
    finish="bright metal",
    detail=[
        "Two sockets in one shell; the blue tongue is in the upper half of each opening.",
        "The lips are bent outward on all sides.",
    ],
    maker_part=None,
    refs=[
        ("M25", "both openings"),
        ("REAR", "straight on, blue inside"),
        ("UREAR", "on a used unit"),
        ("PARTS", "sold on its own as double USB 3.0 socket"),
    ],
    build=["Shell 15.6 x 16.8 mm, two openings, blue tongues."],
)
bodies(
    "usb_a_dual",
    [dict(box=[15.4, 16.5, 9.0], r=1.5, at=[0, 0, -9.4], colour="#ccccc7", metal=True)]
    + [
        q
        for s in (-4.27, 4.32)
        for q in (
            dict(inset=[[0.6, -1.1], [0, -0.39]], w=13.8, d=6.2, r=0.6, at=[0, s, 0], cut=True),
            dict(box=[12.61, 5.0, 8.5], r=0.4, at=[0, s, -8.9], cut=True),
            dict(box=[10.4, 1.9, 7.6], at=[0, s - 0.95, -8.9], colour="#2b86c9"),
            dict(box=[12.6, 5.0, 0.2], at=[0, s, -8.9], colour="#1a2f6b"),
        )
    ],
    ["depth of the shell 8.5", "end of the tongues 1.3 behind the panel"],
)
P.part(
    "usb_b3",
    "USB 3.0 type B socket",
    "socket",
    dict(
        w=r25(13.11, "opening in the panel"),
        hgt=r25(13.43, "opening in the panel"),
        recess=est(1.2, "its frame lies a little behind the panel on the straight photo", 0.8),
    ),
    look=dict(type="socket", style="usb_b blue"),
    dims=dict(
        frame_w=r25(12.1, "metal frame"),
        frame_h=r25(12.6, "metal frame", 0.3),
        lower_mouth_w=r25(9.2, "wide lower part of the opening", 0.4),
        upper_mouth_w=r25(6.9, "narrow upper part of the opening", 0.3),
        tongue_w=r25(6.45, "lower blue tongue"),
        tongue_h=r25(3.71, "lower blue tongue"),
        upper_tongue_w=r25(5.65, "upper blue tongue"),
    ),
    material="metal frame, blue plastic inside",
    colour="#ccccc7 frame, #2b5fc0 inside, #51b4f0 tongues",
    finish="bright metal",
    detail=["Two openings in one: a wide lower part with sloped upper corners and a narrow upper part for the extra contacts."],
    refs=[
        ("M25", "rear view"),
        ("REAR", "straight on, blue inside"),
        ("UREAR", "on a used unit"),
        ("PARTS", "sold on its own as USB port"),
    ],
    build=["Opening 13.1 x 13.4 mm, metal frame, blue insert with two tongues."],
)
MOUTH = [[-4.6, 5.6], [-4.6, -1.0], [-3.45, -2.4], [-3.45, -5.9], [3.45, -5.9], [3.45, -2.4], [4.6, -1.0], [4.6, 5.6]]
bodies(
    "usb_b3",
    [
        dict(box=[12.1, 12.6, 0.5], r=0.5, at=[0, 0, -1.7], colour="#ccccc7", metal=True),
        dict(box=[12.0, 12.5, 8.0], r=0.5, at=[0, 0, -9.7], colour="#2b5fc0"),
        dict(xy=MOUTH, h=8.5, at=[0, 0, -9.2], cut=True),
        dict(box=[6.45, 3.71, 6.5], r=0.2, at=[0, 1.99, -9.2], colour="#51b4f0"),
        dict(box=[5.65, 1.9, 6.5], r=0.2, at=[0, -4.6, -9.2], colour="#51b4f0"),
    ],
    ["metal front 0.5 thick", "depth of the mouth 8.0", "height of the upper tongue 1.9"],
)
P.part(
    "rj45",
    "Network socket (Link)",
    "socket",
    dict(
        w=r25(16.88, "opening in the panel"),
        hgt=r25(14.63, "opening in the panel"),
        recess=est(1.0, "its frame lies a little behind the panel on the straight photo", 0.8),
    ),
    look=dict(type="socket", style="rj45"),
    dims=dict(
        mouth_w=r25(12.04, "opening for the plug"),
        notch_w=r25(6.3, "first step of the latch notch"),
        notch_end_w=r25(4.08, "second step of the latch notch"),
        lamp_w=r25(3.07, "lamp in each lower corner"),
        lamp_h=r25(1.92, "lamp in each lower corner"),
    ),
    material="bright metal shield, black plastic inside",
    colour="#c9cbc8 rim, #1a1a1b inside",
    finish="bright metal rim",
    standard="rj45_jack_bare",
    detail=[
        "Seen from behind, a green lamp sits in the lower left corner and a yellow one in the lower right corner.",
        "Four small springs of the shield show in the gap above it.",
    ],
    refs=[("M25", "rear view"), ("REAR", "straight on, two lamps"), ("UREAR", "on a used unit")],
    build=["Housing in the cut-out, plug opening with the latch notch, contacts at the upper side, two lamps."],
)
PLUG = [
    [-6.02, -4.2],
    [6.02, -4.2],
    [6.02, 2.6],
    [3.15, 2.6],
    [3.15, 4.4],
    [2.04, 4.4],
    [2.04, 6.2],
    [-2.04, 6.2],
    [-2.04, 4.4],
    [-3.15, 4.4],
    [-3.15, 2.6],
    [-6.02, 2.6],
]
bodies(
    "rj45",
    [
        dict(box=[15.9, 13.7, 0.4], r=0.5, at=[0, 0, -1.4], colour="#c9cbc8", metal=True),
        dict(box=[13.4, 11.4, 1], r=0.3, at=[0, 0.1, -1.7], cut=True),
        dict(box=[15.6, 13.4, 8.6], r=0.4, at=[0, 0, -10.0], colour="#1a1a1b"),
        dict(xy=PLUG, h=9.0, at=[0, 0, -9.5], cut=True),
        dict(box=[10.4, 2.6, 3.0], at=[0, -2.8, -9.6], colour="#101011"),
    ]
    + [
        dict(box=[3.07, 1.92, 0.3], r=0.2, at=[x, 4.6, -1.6], colour=c, glow=0.5)
        for x, c in ((-5.4, "#3fae49"), (5.4, "#d9b23a"))
    ],
    ["frame of the shield 1.2 wide", "depth of the plug opening 8.1"],
)
P.part(
    "dc_in",
    "DC power socket",
    "socket",
    dict(w=r25(9.48, "opening in the panel"), hgt=r25(11.5, "opening in the panel"), recess=est(0.9, ONE, 0.4)),
    look=dict(type="socket", style="dc"),
    dims=dict(
        housing_w=r25(9.08, "inner line of the drawing"),
        housing_h=r25(11.09, "inner line of the drawing"),
        hole_dia=r25(6.35, "plug opening"),
        pin_dia=r25(2.02, "centre pin"),
        hole_up=r25(0.97, "middle of the plug opening above the middle of the housing"),
        corner_r=r25(0.7, "housing"),
    ),
    material="black plastic, metal pin",
    colour="#121213",
    finish="satin",
    refs=[
        ("M25", "rear view"),
        ("REAR", "straight on"),
        ("UREAR", "on a used unit"),
        ("PARTS", "sold on its own, AK-MPC-PWRINPT"),
    ],
    build=["Opening 9.5 x 11.5 mm, housing 0.9 mm behind its face, round opening 6.35 mm with a pin of 2 mm."],
)
bodies(
    "dc_in",
    [
        dict(box=[9.08, 11.09, 9.0], r=0.7, at=[0, 0, -9.9]),
        dict(cyl=[6.35, 9.5], at=[0, -0.97, -9.4], cut=True),
        dict(cyl=[2.02, 7.5], at=[0, -0.97, -9.4], bevel=0.4, colour="#c4c6c9", metal=True),
    ],
    ["depth of the plug opening 8.5", "end of the pin 1.0 behind the housing"],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(dia=r25(9.33, "at the panel"), protrude=out_(3.04, "plan, face of the button")),
    look=dict(type="button", style="round_icon", cap_color="#dadfe3", cap_icon="power", body_color="#c9cbce"),
    dims=dict(
        hole_dia=r25(10.49, "hole in the panel"),
        end_dia=r25(9.09, "just before the edge"),
        face_dia=r25(8.07, "flat face"),
        icon_w=r25(4.83, "power sign on the face"),
        icon_line_w=r25(0.51, "lines of the sign"),
    ),
    profile=dict(kind="revolve", rz=[[4.67, 0], [4.55, 4.8], [4.04, 5.31]], base="rear panel", c="drw", src="M22+M25", tol=0.3),
    material="plastic",
    colour="#dadfe3",
    finish="light silver-grey, the power sign is a fine relief",
    motion=dict(kind="press", axis="y", travel_mm=est(2.0, "usual push switch", 1.0)),
    refs=[("M25", "rear view"), ("M22", "plan"), ("REAR", "straight on"), ("UREAR", "on a used unit")],
    build=["Revolve the profile.", "Power sign 4.8 mm wide on the face."],
    maker_part="1APT1510611001",
)
bodies(
    "power_button",
    [dict(rz=[[4.67, 0], [4.55, 4.8], [4.04, 5.31]], colour="#dadfe3")]
    + [
        dict(path=r2([2.15 * sin(a), -0.06 - 2.15 * cos(a), 5.16] for a in range(33, 328, 14)), dia=0.5, colour="#aeb3b8"),
        dict(path=[[0, -2.6, 5.16], [0, -0.42, 5.16]], dia=0.5, colour="#aeb3b8"),
    ],
    ["the power sign stands out 0.1"],
)
P.part(
    "cable_clamp",
    "Strain relief for the power cable",
    "other",
    dict(
        w=r25(9.18, "rear view"),
        hgt=r25(18.51, "rear view"),
        protrude=est(4.99, "the same clamp as on the MPC One, whose plan shows it", 0.6),
    ),
    look=dict(type="other"),
    dims=dict(
        top_r=r25(4.59, "the upper end is a half circle"),
        block_h=r25(5.22, "height of the thick lower end"),
        plate_h=est(1.89, "as on the MPC One", 0.4),
    ),
    profile=dict(kind="solids", c="drw", src="M25", tol=0.4),
    material="plastic or painted metal",
    colour="#141415",
    finish="black, half gloss, a bright glint on the block",
    detail=[
        "Upright plate with a half-round upper end; its lower end is a block. The thumb screw goes through the plate and holds the cable."
    ],
    refs=[("M25", "rear view"), ("REAR", "straight on"), ("RREAR", "straight on"), ("UREAR", "on a used unit")],
    build=["Pull the section 9.2 mm wide and round its upper end.", "Hole for clamp_screw."],
    unknown=["form of its rear side"],
)
ARCH = r2(
    [[-4.59, 10.2], [-4.59, -4.66]]
    + [[-4.59 * cos(a), -4.66 - 4.59 * sin(a)] for a in range(15, 180, 15)]
    + [[4.59, -4.66], [4.59, 10.2]]
)
bodies(
    "cable_clamp",
    [
        dict(
            pts=[[9.26, 0], [9.26, 4.99], [4.04, 4.99], [4.04, 2.75], [3.04, 1.89], [-10, 1.89], [-10, 0]],
            d=12,
            turn=90,
            within=dict(xy=ARCH, h=8, at=[0, 0, -1]),
        )
    ],
    ["all depths are those of the MPC One"],
)
P.part(
    "clamp_screw",
    "Thumb screw of the clamp",
    "screw",
    dict(dia=t22(8.06, "plan, knurled head"), h=out_(7.68, "plan, face of the head", 0.5)),
    look=dict(type="screw"),
    dims=dict(face_dia=r25(7.06, "flat face")),
    profile=dict(
        kind="revolve",
        rz=[[3.5, 1.89], [3.5, 3.89], [4.03, 3.89], [4.03, 9.45], [3.53, 9.95]],
        base="rear panel; the neck starts on the plate of the clamp",
        c="drw",
        src="M22",
        tol=0.4,
    ),
    material="metal",
    colour="#c9c3b7",
    finish="bright, spun face, knurled side",
    refs=[("M25", "rear view"), ("M22", "plan"), ("REAR", "bright screw straight on"), ("UREAR", "on a used unit")],
    build=["Revolve the profile, fine straight teeth on the head.", "It stands on the clamp."],
)
bodies(
    "clamp_screw",
    [
        dict(cyl=[7.0, 2.2], at=[0, 0, 1.79], colour="#c9c3b7", metal=True),
        dict(rz=[[4.03, 3.89], [4.03, 9.45], [3.53, 9.95]], colour="#c9c3b7", metal=True),
    ],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=r25(8.0, "edge of the pocket"),
        hgt=r25(12.02, "edge of the pocket"),
        recess=est(1.8, "taken over from the MPC One, read there on a photo from above", 0.5),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(slot_w=r25(3.03, "the slot stands upright"), slot_h=est(7.0, "standard slot", 0.3)),
    material="the sheet itself, pressed in (est)",
    colour="#1a1a1b",
    finish="satin black as the panel",
    standard="kensington_slot",
    detail=["A pocket with half-round ends and a soft edge; the upright slot is cut in its floor."],
    refs=[("M25", "nested outlines"), ("REAR", "straight on"), ("RREAR", "straight on")],
    build=["Pocket 8 x 12 mm, 1.8 mm deep, slot 3 x 7 mm in its floor."],
)
bodies(
    "kensington",
    [dict(box=[10.0, 14.0, 1.4], r=1, at=[0, 0, -3.2]), dict(xy=oval(3.03, 7.0), h=3.0, at=[0, 0, -4.0], cut=True)],
    ["depth of the pocket 1.8"],
)
VENT = [
    [round(x0 + 3.995 * i, 2), z] for x0, z in ((28.55, 31.4), (26.55, 34.9), (24.55, 38.4), (22.55, 41.95)) for i in range(22)
]  # x from the photo; the drawing starts 1.4 mm lower and has a pitch of 4.034
P.part(
    "rear_vent",
    "Vent field in the rear panel",
    "grille",
    dict(
        w=photo(92.3, "REAR", "field from end to end; drawn 93.2", 0.3),
        hgt=r25(12.97, "field from the lowest to the highest hole"),
        recess=est(1.2, "cut through the sheet", 0.3),
    ),
    look=dict(type="vent", style="round holes"),
    dims=dict(
        hole_dia=r25(2.42, "round hole"),
        hole_pitch=photo(3.995, "REAR", "along x, fitted on 88 holes; drawn 4.034", 0.03),
        row_pitch=r25(3.52, "upward; each row lies 2.0 mm further to the right end seen from behind"),
        hole_count=r25(88, "four rows of 22", 0),
    ),
    profile=dict(
        kind="openings", what="middle of each hole as x, z (above the desk)", holes=VENT, c="photo", src="REAR+M25", tol=0.3
    ),
    material="opening in the sheet",
    colour="#050505",
    finish="dark",
    refs=[("M25", "four rows"), ("REAR", "straight on"), ("UREAR", "on a used unit"), ("RREAR", "straight on")],
    build=["Cut a 2.42 mm hole at every point of profile.holes."],
)
bodies(
    "rear_vent",
    [dict(box=[92.3, 12.97, 0.2], at=[0, 0, -1.6])],
    ["a dark sheet 0.2 mm behind the panel stands for what is seen in the holes"],
)

# rear panel with its holes: x from the middle of the unit, height above the underside of the sheet (3.03 above the desk)
PM = (2.27 + 244.8) / 2
YB = 2.27 - PM
hole = lambda X, Z, w, h=None, r=0: (
    dict(cyl=[w, 5], at=[round(X - Wm, 2), round(YB + 3.6, 2), round(Z - 3.03, 2)], axis=[0, -1, 0], cut=True)
    if h is None
    else dict(box=[w, h, 5], r=r, at=[round(X - Wm, 2), round(YB + 3.6, 2), round(Z - 3.03, 2)], axis=[0, -1, 0], cut=True)
)
bodies(
    "bottom_panel",
    [
        dict(box=[392.5, 1.2, 41.97], at=[0, round(YB + 0.6, 2), 0]),
        dict(box=[409.0, 238.6, 1.2], r=0.5, at=[0, 1.9, 0]),
        dict(box=[392.5, 6, 1.2], at=[0, round(YB + 3, 2), 0]),
        dict(box=[88.0, 121.0, 4], r=4, at=[round(187.1 - Wm, 2), round(126.1 - PM, 2), -1], cut=True),
        hole(296.3, 15.62, 11.6),
        hole(263.48, 29.75, 11.6),
        hole(263.48, 15.63, 11.6),
        hole(365.9, 15.47, 7.05, 9.58, 3.5),
        hole(280.53, 14.11, 5.54, 4.04),
        hole(212.1, 33.23, 25.42, 3.23),
        hole(296.5, 32.77, 8.0, 12.02, 4.0),
    ]
    + [hole(x, 38.43, 7.56) for x in (190.41, 178.31, 166.21, 154.10)]
    + [hole(x, 19.46, 18.15) for x in (221.57, 200.4, 179.22, 158.03)]
    + [
        hole(121.27, 19.67, 15.63, 16.76, 1.5),
        hole(102.07, 18.16, 13.11, 13.43, 1.1),
        hole(63.93, 18.17, 16.88, 14.63, 0.5),
        hole(46.72, 16.78, 9.48, 11.5, 0.7),
        hole(33.95, 17.03, 10.49),
    ]
    + [hole(x, z, 2.42) for x, z in VENT],
    ["screw holes and the holes under the washers of the jacks are left out", "size of the drive bay"],
)

# ---- side walls ----------------------------------------------------------------------------------------------------------
Y0, Y1, Z0, Z1, HALF, B0, B1 = 2.8, 243.9, 6.25, 46.9, 7.0, 19.5, 33.3
TAN = 0.5802
mid = (
    lambda k, z: 9.93 + 22.56 * (k - 1) - TAN * (z - 8.11)
)  # middle of channel k (1 = at the rear) at the height z above the desk
CHANNELS, HOLES = {}, {}
for k in range(1, 13):
    for word, a, b in ((("_low", Z0, B0), ("_high", B1, Z1)) if k in (6, 7) else (("", Z0, Z1),)):
        q = cut([(mid(k, a) - HALF, a), (mid(k, a) + HALF, a), (mid(k, b) + HALF, b), (mid(k, b) - HALF, b)], Y0, Y1)
        if q:
            CHANNELS[f"channel_{k}{word}"] = q
for n in range(15):
    z = 8.11 + 2.652 * n
    HOLES[f"row_{n + 1}"] = [
        [round(y, 2), round(z, 2)]
        for k in range(1, 13)
        if not (k in (6, 7) and B0 - 0.6 <= z <= B1 + 0.6)
        for y in (mid(k, z) - 2.929, mid(k, z), mid(k, z) + 2.929)
        if Y0 + 0.85 <= y <= Y1 - 0.85
    ]
P.part(
    "side_grille",
    "Side wall with slanted channels",
    "grille",
    dict(
        w=photo(241.1, "LEFT", "window inside the flat frame, along the depth", 0.8),
        hgt=photo(40.65, "LEFT", "window inside the flat frame, upward", 0.8),
        recess=est(
            1.4, "floor of the channels behind the flat frame, as measured on the MPC One, whose wall has the same design", 0.4
        ),
    ),
    look=dict(type="grille", style="slanted bars with holes"),
    dims=dict(
        window_y0=photo(Y0, "LEFT", "inner edge of the frame at the rear", 0.4),
        window_y1=photo(Y1, "LEFT", "inner edge of the frame at the front", 0.4),
        window_z0=photo(Z0, "LEFT", "lower inner edge above the desk", 0.5),
        window_z1=photo(Z1, "LEFT", "upper inner edge above the desk", 0.5),
        slant_deg=photo(30.1, "LEFT", "from upright; the upper end lies further to the rear; fitted on 374 holes", 0.5),
        channel_pitch=photo(22.56, "LEFT", "along the depth, fitted on 374 holes", 0.1),
        channel_w=photo(14.0, "LEFT", "along the depth, at the face of the bars", 0.4),
        floor_w=photo(10.0, "LEFT", "along the depth, flat floor", 0.5),
        hole_dia=photo(1.7, "LEFT", "at half contrast", 0.2),
        hole_pitch=photo(2.929, "LEFT", "three holes side by side, along the depth", 0.04),
        row_pitch=photo(2.652, "LEFT", "upward; the render is 2 % taller than the drawing, taken out", 0.06),
        row_1_z=photo(8.11, "LEFT", "lowest row above the desk", 0.4),
        hole_count=photo(sum(map(len, HOLES.values())), "LEFT", "whole holes of the pattern", 8),
        blank_z0=photo(B0, "LEFT", "lower edge of the blank field", 0.5),
        blank_z1=photo(B1, "LEFT", "upper edge of the blank field", 0.5),
        bars_below_frame=est(0.5, "as on the MPC One", 0.3),
        floor_below_bars=est(0.9, "as on the MPC One", 0.3),
    ),
    profile=dict(
        kind="openings",
        what="left side wall: y from the rear end of the unit, z above the desk; the right one is its mirror image with the same y and z",
        frame=dict(window=[[Y0, Z0], [Y1, Z0], [Y1, Z1], [Y0, Z1]]),
        channels=CHANNELS,
        holes=HOLES,
        c="photo",
        src="LEFT",
        tol=0.4,
    ),
    material="plastic (est: no source names it)",
    colour="#1f2023",
    finish="satin black as the cover",
    detail=[
        "A flat frame about 3 mm wide runs all round.",
        "Inside it 12 channels slant by 30 degrees, the first and the last are cut by the frame; flat bars lie between them, with sloped sides down to the flat floors.",
        "Each floor carries small round holes, three side by side in 15 rows.",
        "Channels 6 and 7, counted from the rear, stop at a blank field from 19.5 to 33.3 mm above the desk; it carries the maker emblem in relief, which stays blank here.",
        "The same design as on the MPC One, with other numbers.",
    ],
    refs=[
        ("LEFT", "left side straight on"),
        ("RIGHT", "right side straight on: the mirror image"),
        ("KNOBS", "right wall close up"),
        ("CORNER", "left wall close up"),
        ("RETRO2", "right wall of a used Retro unit"),
    ],
    build=[
        "Flat wall, sunk by 0.5 mm inside profile.frame.window.",
        "Cut every outline of profile.channels 0.9 mm deeper, sides sloped from 14 mm at the bars to 10 mm at the floor.",
        "Cut a round hole of hole_dia at every point of profile.holes.",
        "Mirror it for the right side; leave the field in the middle blank.",
    ],
    unknown=["whether it is a panel of its own", "whether the holes go through"],
)
q = P.parts["side_grille"]
P.parts["side_grille_right"] = dict(
    q,
    id="side_grille_right",
    name="Side wall with slanted channels, right",
    same_as="side_grille",
    profile=dict(q["profile"], what="the same y and z as on the left wall; seen from its own side it is the mirror image"),
    detail=["Mirror image of side_grille."] + q["detail"],
)
q["name"] += ", left"
YM, ZM = (Y0 + Y1) / 2, (Z0 + Z1) / 2


def wall(s):  # s = 1: left wall, x toward the player; s = -1: right wall, x toward the rear. Height 0 is the face of the bars
    X, Z = (lambda y: round(s * (y - YM), 2)), (lambda z: round(ZM - z, 2))
    win = dict(box=[Y1 - Y0, Z1 - Z0, 4], at=[0, 0, -2.5])
    blank = [
        [X(mid(6, B0) - HALF), Z(B0)],
        [X(mid(7, B0) + HALF), Z(B0)],
        [X(mid(7, B1) + HALF), Z(B1)],
        [X(mid(6, B1) - HALF), Z(B1)],
    ]
    return (
        [dict(box=[Y1 - Y0, Z1 - Z0, 0.6], at=[0, 0, -1.5])]
        + [
            dict(
                pts=[[-5.45, -0.2], [-3.7, 0.9], [3.7, 0.9], [5.45, -0.2]],
                d=66,
                at=[X(mid(k, ZM) + 11.28), 0, -0.9],
                turn=-30.1 * s,
                within=win,
            )
            for k in range(0, 13)
        ]
        + [dict(xy=blank, h=1.2, at=[0, 0, -1.21])]
    )


for id, s in (("side_grille", 1), ("side_grille_right", -1)):
    bodies(
        id,
        wall(s),
        ["0.6 mm of material under the floors", "depths 0.5 and 0.9 from the MPC One"],
        how="the holes are not in the bodies: cut one of hole_dia at every point of profile.holes. The flat frame round the window is a part of cover_walls",
    )

# walls of the cover: x, y from the middle of the unit, height above its lower rim
bodies(
    "cover_walls",
    [
        dict(pts=r2([x - Wm, z] for x, z in OUT), d=260, within=dict(box=[413.6, 247.07, 60], r=1.0, at=[0, 0, -2])),
        dict(box=[408.5, 242.0, 45.2], r=1, at=[0, -0.03, -1], cut=True),
        dict(box=[411.5, 204.0, 5], at=[0, round(103.8 - Dm, 2), 45.2], cut=True),
        dict(box=[393.53, 8, 43.68], at=[0, round(1.0 - Dm, 2), -1], cut=True),
        dict(box=[393.53, 1.0, 60], at=[0, round(0.23 - Dm, 2), -1], cut=True),
        dict(
            box=[GX1 - GX0, 60, 60], at=[round((GX0 + GX1) / 2 - Wm, 2), round(GY0 + 30 - Dm, 2), round(5.5 - 2.82, 2)], cut=True
        ),
    ]
    + [dict(box=[8, Y1 - Y0, Z1 - Z0], at=[s * Wm, round(YM - Dm, 2), round(Z0 - 2.82, 2)], cut=True) for s in (-1, 1)]
    + [dict(box=[409, 1.5, 44], at=[0, round(204.4 - Dm, 2), 1.0], colour="#0a0a0b")],
    ["thickness of the top 2.0 and of the walls 2.5", "a dark wall behind the grille stands for the speaker box"],
    c="drw",
    src="M22+M25+FRONT",
    tol=0.5,
)

# ---- the pieces on their own ---------------------------------------------------------------------------------------------
PICS = "https://cdn11.bigcommerce.com/s-dl6a9h3u/images/stencil/1280x1280/products/"
for parts, number, p, shows in (
    (["qlink_knob"], "1APT15106213", "1760/5559/1APT15106213__97786.1712184103.jpg?c=2", "Q-Link knob on its own"),
    (
        ["data_dial"],
        "1APT15106214",
        "1597/5558/1APT15106214__81604.1793375967.jpg?c=2",
        "data dial; the shop shows a printed copy under this number",
    ),
    (["master_knob"], "1ATWPT1510624601", "1882/3178/1ATWPT1510624601__09272.1518552146.jpg?c=2", "black knob with a white line"),
    (["pad"], "1ARU1510638", "1706/3179/1ARU1510638__99147.1518554849.jpg?c=2", "set of 16 rubber pads"),
    (["key_wide"], "1ARU151067301", "4406/5623/1ARU151067301__00158.1700058487.png?c=2", "rubber mat with the 12 upper keys"),
    (["key_square"], "1ARU151067401", "4407/5622/1ARU151067401__52733.1700058474.png?c=2", "rubber mat with the 14 lower keys"),
    (
        ["expansion_cover"],
        "1AMT150446201",
        "1954/3622/1AMT150446201__86326.1565968352.jpg?c=2",
        "expansion cover with eight holes",
    ),
    (["power_button"], "1APT1510611001", "519/5580/1APT1510611001__94155.1689608160.png?c=2", "power button on its own"),
    (["volume_knob"], "BART-K00701", "1438/4892/BART-K00701__26355.1654019547.jpg?c=2", "small knob on its own"),
    (
        ["screen"],
        "1AOTUMOH9344MD-T",
        "2027/4925/1AOTUMOH9344MD-T__74419.1759866223.jpg?c=2",
        "touch glass and display as one block",
    ),
    (["usb_a_dual"], "MPC-DUALUSB", "2141/4986/MPC-DUALUSB__28516.1664388758.png?c=2", "double USB 3.0 socket (shop number)"),
    (["usb_b3"], "USB-PORT-MPC2", "2090/4670/USB-PORT-MPC2__65827.1642715680.jpg?c=2", "USB type B socket (shop number)"),
    (["dc_in"], "AK-MPC-PWRINPT", "4429/5738/AK-MPC-PWRINPT__54469.1720548997.png?c=2", "power socket (shop number)"),
):
    P.spare(parts[0], number, PICS + p, SHOP, shows)
P.extra["inside_parts"] = [
    dict(name=a, maker_part_no=b, page=SHOP, picture=PICS + c, note="picture seen, no size given")
    for a, b, c in (
        ("speaker, 1.8 inch, 10 W, 4 ohm", "1ASPK1R80100401", "2078/6271/PXL_20260820_194836135_2__86822.1787255464.jpg?c=2"),
        ("passive speaker", "1ASPK-PASSIVE007", "2077/4580/1ASPK-PASSIVE007__85103.1640890029.jpg?c=2"),
        ("board with the rear sockets", "1ATWPC19A00101", "2067/5476/TWPC21A00701__55530.1667849961.png?c=2"),
        ("board under the keys and knobs", "1ATWPC19A00301", "2080/4970/1ATWPC19A00301__55643.1662124131.png?c=2"),
        ("pad sensor board", "1ATWPC19A00201", "2079/5541/TWPC19A00201__54504.1682535833.png?c=2"),
        ("carrier board", "1AAL9-79-075214", "2142/5539/1AAL9-79-075214__96117.1681763157.jpg?c=2"),
        ("battery", "1ABTSB-DUPS-168", "1838/3312/1ABTSB-DUPS-168__28854.1529360386.jpg?c=2"),
        (
            "foil with 16 pressure sensors under the pads",
            "1AOTFSR16KEY-AD33",
            "1702/2789/1AOTFSR16KEY-AD33__61043.1497485790.JPG?c=2",
        ),
    )
]

# ---- placement -----------------------------------------------------------------------------------------------------------
P.place("top_cover", "case.cover", W / 2, t22(103.8, "y 1.8 to 205.8"), H - 2.0)
P.place("cover_walls", "case.walls", W / 2, D / 2, FOOT)
P.place(
    "bottom_panel",
    "case.bottom",
    W / 2,
    photo(round(PM, 2), "UNDER", "y 2.3 to 244.8", 0.8),
    r25(3.03, "underside of the sheet", 0.3),
)
P.place(
    "speaker_grille",
    "case.grille",
    t22(206.75, "middle of the window"),
    t22(226.6, "y 206.1 to 247.0"),
    photo(5.5, "FRONT", "lower edge", 0.5),
)
for n, (x, y) in enumerate(((43.37, 34.8), (370.14, 34.8), (43.37, 214.3), (370.14, 214.3)), 1):
    P.place("foot", f"foot.{n}", r25(x, "rear view", 0.3), photo(y, "UNDER", "straight underside picture", 1.0), r25(0, "desk"))
U = lambda px, py: (round(433.51 - px * 0.2267, 1), round(py * 0.2267 - 20, 1))
for n, q in enumerate(
    (
        (118, 131),
        (1376, 122),
        (1757, 121),
        (1877, 135),
        (485, 592),
        (131, 620),
        (131, 724),
        (485, 865),
        (1865, 678),
        (193, 988),
        (601, 983),
        (1003, 984),
        (1401, 985),
        (1803, 988),
        (129, 1131),
        (430, 1131),
        (742, 1131),
        (1007, 1131),
        (1259, 1130),
        (1570, 1131),
        (1865, 1131),
    ),
    1,
):
    x, y = U(*q)
    P.place(
        "case_screw",
        f"bottom.screw_{n}",
        photo(x, "UNDER", "straight underside picture", 1.2),
        photo(y, "UNDER", "straight underside picture", 1.2),
        r25(3.03, "underside of the sheet", 0.3),
        face="bottom",
    )
P.place(
    "expansion_cover",
    "bottom.bay_cover",
    photo(187.1, "UNDER", "x 140.2 to 234.0", 1.0),
    photo(126.1, "UNDER", "y 62.3 to 189.9", 1.0),
    r25(3.03, "on the bottom sheet", 0.4),
    face="bottom",
)
for n, q in enumerate(((950, 437), (1218, 437), (950, 775), (1219, 775), (901, 437), (1268, 436), (901, 851), (1270, 853)), 1):
    x, y = U(*q)
    P.place(
        "bay_screw",
        f"bottom.bay_screw_{n}",
        photo(x, "UNDER", "straight underside picture", 1.2),
        photo(y, "UNDER", "straight underside picture", 1.2),
        r25(2.43 if n < 5 else 1.83, "on the cover", 0.5),
        face="bottom",
    )
P.place(
    "type_label",
    "bottom.label",
    photo(94.0, "UNDER", "middle", 1.2),
    photo(109.2, "UNDER", "middle", 1.2),
    r25(3.03, "on the bottom sheet", 0.3),
    face="bottom",
)
P.place(
    "barcode_label",
    "bottom.barcode",
    photo(97.0, "UNDER", "middle", 1.2),
    photo(143.2, "UNDER", "middle", 1.2),
    r25(3.03, "on the bottom sheet", 0.3),
    face="bottom",
)
for n, (x, z) in enumerate(((398.2, 35.9), (277.7, 35.9), (256.8, 22.5), (143.9, 36.6), (125.5, 35.7), (16.9, 35.3)), 1):
    P.place(
        "case_screw",
        f"rear.screw_{n}",
        photo(x, "REAR+RREAR", "both straight rear pictures, laid on 25 printed words", 0.3),
        REARY,
        photo(z, "REAR+RREAR", "both straight rear pictures", 0.3),
        face="rear",
    )
P.put("screen", "screen", K["screen.opening"], "screen", "Touch screen", manual_ref="top 1")
for n in range(1, 17):
    P.put("pad", f"pad.{n}", K[f"pad_{n}.base"], "pads", f"Pad {n}", label=f"PAD {n}")
NAMES = dict(
    key_wide=dict(
        bank_a=("A", "E"),
        bank_b=("B", "F"),
        bank_c=("C", "G"),
        bank_d=("D", "H"),
        note_repeat=("NOTE REPEAT", "LATCH"),
        full_level=("FULL LEVEL", "HALF LEVEL"),
        levels_16=("16 LEVEL", "NOTES"),
        erase=("ERASE", None),
        undo=("UNDO", "REDO"),
        copy=("COPY", "DELETE"),
        step_seq=("STEP SEQ", "AUTOMATION"),
        tc=("T.C.", "ON/OFF"),
        q_link=("Q-LINK", None),
    ),
    key_square=dict(
        shift=("SHIFT", None),
        menu=("MENU", "BROWSE"),
        main=("MAIN", "GRID"),
        mix=("MIX", "SAMPLER"),
        mute=("MUTE", "SAMPLE EDIT"),
        next_seq=("NEXT SEQ.", "XYFX"),
        plus=("+", None),
        tap=("TAP", "MASTER"),
        rec=("REC", None),
        over_dub=("OVER DUB", None),
        stop=("STOP", None),
        play=("PLAY", None),
        play_start=("PLAY START", None),
        minus=("−", None),
    ),
)
for part, names in NAMES.items():
    for k, (word, second) in names.items():
        sec = (
            "q-link"
            if k == "q_link"
            else (
                "bank"
                if k.startswith("bank")
                else (
                    "pad keys"
                    if k in ("full_level", "levels_16", "copy", "erase", "note_repeat")
                    else (
                        "transport"
                        if k in ("rec", "over_dub", "stop", "play", "play_start")
                        else "data" if k in ("plus", "minus") else "modes"
                    )
                )
            )
        )
        name = {
            "minus": "Minus",
            "plus": "Plus",
            "tc": "Timing correct",
            "q_link": "Q-Link column",
            "bank_a": "Pad bank A or E",
            "bank_b": "Pad bank B or F",
            "bank_c": "Pad bank C or G",
            "bank_d": "Pad bank D or H",
        }.get(k, word.capitalize().rstrip("."))
        P.put(part, f"key.{k}", K[f"{k}.base"], sec, name, label=word, **({"sublabel": second} if second else {}))
for n in range(1, 5):
    P.put("qlink_knob", f"qlink.{n}", K[f"qlink_{n}"], "q-link", f"Q-Link knob {n}")
P.put("master_knob", "master", K["master"], "volume", "Master volume", label="MASTER")
P.put("data_dial", "dial", K["dial"], "data", "Data dial: turn, push = enter")
for n in range(1, 5):
    P.put("led_lens", f"led.qlink_{n}", K[f"lamp_{n}"], "q-link", f"Q-Link lamp {n}")
# both straight rear pictures, laid on 25 printed words (0.06 mm), show these sockets further from the power side than drawn: x + this many mm
DX = {
    "rear.midi_out_b": 0.45,
    "rear.midi_out_a": 0.45,
    "rear.midi_in_2": 0.45,
    "rear.midi_in_1": 0.45,
    "rear.usb_a": 0.5,
    "rear.usb_b": 0.8,
    "rear.link": 1.1,
    "rear.dc": 1.1,
    "rear.power": 1.0,
}


def rear(part, id, x, z, name, how="rear view", **k):
    P.put(
        part,
        id,
        (
            (
                photo(round(x + DX[id], 2), "REAR+RREAR", f"both straight rear pictures; the drawing has {x}", 0.4)
                if id in DX
                else r25(x, how)
            ),
            r25(z, how),
        ),
        "rear",
        name,
        face="rear",
        face_y=2.27,
        **k,
    )


rear("jack_635", "rear.phones", 382.24, 15.63, "Headphones", label="PHONES")
rear("speaker_switch", "rear.speaker", 365.9, 15.47, "Built-in speakers on or off", label="SPKR")
for id, x, z, name, label, group in (
    ("master_l", 349.56, 32.28, "Master out, left", "L", "MASTER"),
    ("master_r", 349.56, 15.64, "Master out, right", "R", "MASTER"),
    ("out_3", 332.62, 32.28, "Out 3", "3", "OUTS"),
    ("out_4", 332.62, 15.64, "Out 4", "4", "OUTS"),
    ("out_5", 315.68, 32.28, "Out 5", "5", "OUTS"),
    ("out_6", 315.68, 15.64, "Out 6", "6", "OUTS"),
    ("in_l", 244.07, 32.28, "Line in, left", "L", "IN"),
    ("in_r", 244.07, 15.64, "Line in, right", "R", "IN"),
):
    rear("jack_635", f"rear.{id}", x, z, name, label=label, group_label=group)
rear("kensington", "rear.lock", 296.5, 32.77, "Security slot")
rear("volume_knob", "rear.rec_vol", 296.3, 15.62, "Record volume", label="REC VOL")
rear("gnd_post", "rear.gnd", 280.58, 26.23, "Ground terminal for a turntable", label="GND")
rear("line_phono_switch", "rear.line_phono", 280.53, 14.11, "Line or phono input", label="LINE PHONO")
rear("rca", "rear.phono_l", 263.48, 29.75, "Phono or line in, left", label="L", group_label="PHONO")
rear("rca_red", "rear.phono_r", 263.48, 15.63, "Phono or line in, right", label="R", group_label="PHONO")
rear("sd_slot", "rear.sd", 212.1, 33.23, "SD card slot", label="SD CARD")
for n, x in (("1_5", 190.41), ("2_6", 178.31), ("3_7", 166.21), ("4_8", 154.10)):
    rear(
        "cv_jack",
        f"rear.cv_{n}",
        x,
        38.43,
        f'CV/gate out {n.replace("_", "/")}',
        label=n.replace("_", "/"),
        group_label="CV/GATE",
    )
for id, x, name, label, group in (
    ("midi_out_b", 221.12, "MIDI out B", "B", "MIDI OUT"),
    ("midi_out_a", 199.95, "MIDI out A", "A", "MIDI OUT"),
    ("midi_in_2", 178.77, "MIDI in 2", "2", "MIDI IN"),
    ("midi_in_1", 157.58, "MIDI in 1", "1", "MIDI IN"),
):
    rear("midi_din", f"rear.{id}", x, 19.46, name, label=label, group_label=group)
rear("usb_a_dual", "rear.usb_a", 120.77, 19.67, "Two USB sockets for drives and keyboards", group_label="USB")
rear("usb_b3", "rear.usb_b", 101.27, 18.16, "USB to the computer", label="USB")
rear("rj45", "rear.link", 62.83, 18.17, "Network socket", label="LINK")
rear("dc_in", "rear.dc", 45.62, 16.78, "Power supply 19 V", label="19V ⎓ 3.42A")
rear("power_button", "rear.power", 32.95, 17.03, "Power", label="POWER")
rear("rear_vent", "rear.vent", 67.5, 36.67, "Vent", "middle of the holes on the straight rear photo")
P.place("cable_clamp", "rear.clamp", r25(82.12, "rear view"), REARY, r25(15.43, "rear view"), face="rear")
P.place("clamp_screw", "rear.clamp_screw", r25(82.12, "rear view"), REARY, r25(18.11, "rear view"), face="rear")
for side, x in (("left", 0.5), ("right", 413.01)):
    P.place(
        "side_grille" if side == "left" else "side_grille_right",
        f"{side}.wall",
        x,
        photo(round(YM, 2), "LEFT", "middle of the window", 0.5),
        photo(round(ZM, 2), "LEFT", "middle of the window", 0.5),
        face=side,
    )
    P.brand([103, 20.5, 140, 32.5], "LEFT+RIGHT", "maker emblem in relief on the side wall", face=side)

# ---- printing ------------------------------------------------------------------------------------------------------------
WHITE, RED, KEYC = "#e2e4e6", "#c04a4e", "#9a9da1"
for f in XT.data["features"]:
    q = XT[f["id"]]
    on = f.get("on")
    if f.get("line"):
        P.print(
            "printed_line",
            q.rect,
            "M22",
            color=RED if f["colour"] == "red" else KEYC,
            line_mm=round(f["h"], 2),
            note=f["line"],
            **(dict(on=on) if on else {}),
        )
    else:
        P.text(f["text"], q, color={"red": RED, "key": KEYC}.get(f["colour"], WHITE), **(dict(on=on) if on else {}))
for n in range(1, 5):
    P.print(
        "recess_ring",
        [round(v, 2) for v in (382.75 - 13.18, 47.99 + 31.07 * (n - 1) - 13.18, 382.75 + 13.18, 47.99 + 31.07 * (n - 1) + 13.18)],
        "M22",
        dia=26.36,
        inner_dia=20.89,
        finish="as the top face",
        note="dish round the knob; slopes down toward the hole",
    )
P.print(
    "recess_ring",
    [11.03, 9.49, 37.39, 35.85],
    "M22",
    dia=26.36,
    inner_dia=20.89,
    finish="as the top face",
    note="dish round the master knob",
)
P.print(
    "recess_ring",
    [362.81, 161.4, 402.68, 201.27],
    "M22",
    dia=39.87,
    inner_dia=31.12,
    finish="as the top face",
    note="dish round the data dial",
)
P.brand([249.1, 10.7, 295.5, 23.7], "M22", "maker logo and lettering above the screen")
P.brand([246.4, 148.4, 298.5, 154.8], "M22", "model name in red below the screen")
P.brand([361.9, 33.0, 394.3, 42.1], "M25", "maker logo and lettering on the rear panel", face="rear")
P.print(
    "printed_fill",
    [341.31, 5.63, 359.19, 44.4],
    "M25",
    face="rear",
    color="#cacfcc",
    corner_r=0.3,
    note="light field behind both master outputs; its words are dark",
)
for f in XR.data["features"]:
    q = XR[f["id"]]
    if f.get("line"):
        P.print(
            "printed_line",
            q.rect,
            "M25" if f.get("tag") != "photo" else "REAR",
            face="rear",
            color=WHITE,
            line_mm=round(f["h"], 2),
            note=f["line"],
        )
    elif f.get("icon"):
        P.print(
            "printed_icon", q.rect, "M25", face="rear", icon=f["icon"], color=WHITE, line_mm=f["line_mm"], outlines=f["outlines"]
        )
    else:
        P.text(f["text"], q, face="rear", color="#1c1d1f" if f["colour"] == "dark" else WHITE)

# ---- cameras, gaps, brief ------------------------------------------------------------------------------------------------
for k, f, note in (("LS6", "flat-ls6", ""), ("ORTHO", "flat-ortho", "")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.flat_file(k, f"work/{f}.json", note=note)
CAMS = [
    ("ANGLE", "angle", None),
    ("HIGH", "high", None),
    ("CORNER", "corner", None),
    ("KEYS", "keys", None),
    ("KNOBS", "knobs", None),
    ("QLINK", "qlink", None),
    ("FRONT", "front", None),
    ("RIGHT", "right", None),
    ("LEFT", "left", None),
]
for k, f, note in CAMS:
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json", note=note)
P.gaps = [
    "Heights against photos: the drawing says 12.0 mm for the Q-Link knobs, 12.5 for the master knob and 17.05 for the data dial; studio close-ups read 11.0 to 12.3, 11.4 and 17.9 (own camera fits). Keys read 2.0 to 2.6 against 2.62. The drawing is used.",
    "The size in the task (411 x 244 x 46 mm) agrees with the published 411.5 x 243.8 x 45.7 mm (M340). These are the flat faces between the rounded edges: the body itself is 413.5 x 247.1 mm, 50.0 mm from the desk to the top face and 67.1 to the top of the data dial. Behind the rear edge the ground terminal stands out 12.1 mm, the record knob 9.2, the clamp screw 7.7, the jacks 5.2 and the power button 3.0.",
    "No teardown or service manual was found. A parts shop shows speakers, boards, battery, sensor foil and screen on their own (inside_parts in dossier.json) without sizes. Where the speakers sit behind the grille, ribs, screw posts and shafts are not known.",
    "The guide has no front view of this unit. The front comes from the straight maker render (FRONT) and photos; its grille is drawn as one plain field in the plan.",
    "Rear panel: the words lie on both straight rear pictures exactly as drawn, but the sockets between MIDI and the power button and the vent sit 0.4 to 1.4 mm further from the power side than drawn. The pictures are used for their x, good to 0.4 mm.",
    "The underside was measured on one photo of a used Gold edition, straightened on its four corners: screws, plate and labels are good to about 1.2 mm. That the black unit has the same underside is an assumption; the feet agree with the rear drawing of the black unit. Which of the round marks are screws and which are plain holes could not be told apart everywhere.",
    "Speaker grille: about 10 800 holes are given as a rule (pitch, rows, first hole), not one by one, and are not cut in the bodies. The hole pitch reads 1.83 to 1.88 mm and the row pitch 1.58 to 1.63 mm on three pictures (the pictures do not agree), so 1.86 and 1.60 are middles and the number of holes is not certain. Hole size is good to 0.2 mm; sheet thickness and how far it stands above the top (0.6 mm) are weak.",
    "Knobs: the outline of the Q-Link knob, the master knob and the data dial comes from the front drawing of the MPC One, which uses the same spare parts. Their rings and heights were read on the drawings of this unit.",
    "Taken over from the MPC One without a picture of its own here: depth of the MIDI ring, CV jacks, power socket, security slot, clamp and side wall relief, and the thickness of the bottom sheet. They are tagged est.",
    "Side walls: read on the straight left render. It is about 2 % taller than the drawing; that was taken out. The right wall was compared by eye on its own render and is the mirror image. The emblem in relief stays blank.",
    "No source names a material: plastic, rubber and metal are judged from the pictures. Thickness of the glass, travel of keys and pads are estimates.",
    "The metal cap of the knobs looks from #3b3c3b to #546372 on one close-up, depending on the light; #5a5c5e is an estimate for neutral light. The red printing (#c04a4e) is read on a lit close-up.",
    "Pages that turned the tool away and were left alone: thomann.de, zzounds.com and mpc-forums.com (bot check), sweetwater.com (403). The product page on akaipro.com is gone (404).",
    "Retro, Gold and red editions are described by colour only.",
]
P.brief = dict(
    summary="Wide black stand-alone pad sampler: 16 big rubber pads on the left, a 7 inch touch screen on the right, four sunk knobs and a big data dial at the right edge, 27 black rubber keys with glowing words, a perforated speaker grille that wraps round the whole front edge, slanted channels in both side walls and a full row of sockets at the rear.",
    start_from="The MPC One packet (akai-mpc-one): same knobs, dial, jacks, side wall design and bent bottom sheet. Pads are bigger, keys are black rubber with glowing words instead of milky caps, and grille, square feet and expansion cover are new.",
    new_shapes=[
        "Perforated sheet bent round the front edge, 401.5 mm wide, about 10 800 holes of 1.35 mm in staggered rows.",
        "Knobs that stand 4 mm deep in dished rings, with spun metal caps.",
        "Black rubber keys with a 1 mm round edge and glowing lettering.",
        "Double USB 3.0 socket with blue tongues and USB 3.0 type B socket with two openings.",
        "Ground terminal, RCA sockets, round slide button for the speakers.",
        "Vent of 88 round holes in four shifted rows.",
        "Bottom with 21 screws, four square feet and an expansion cover with dished screw recesses.",
    ],
)
P.play = [
    "Touch screen: shows and controls the chosen mode.",
    "Pads 1 to 16: play sounds, feel how hard they are hit and pressed; they light in any colour. Pad 1 is front left, pad 16 rear right.",
    "Bank keys A to D: pad banks; with SHIFT banks E to H.",
    "NOTE REPEAT repeats a held pad in time; FULL LEVEL makes every hit the hardest; 16 LEVEL spreads one sound over all pads; ERASE takes notes out while it plays.",
    "UNDO takes the last step back, COPY copies a pad; STEP SEQ and T.C. open their pages.",
    "Q-Link knobs: four parameters at a time; Q-LINK steps through the columns, the four lamps show which one.",
    "Data dial with plus and minus: changes the marked value; pressing the dial means enter.",
    "MENU, MAIN, MIX, MUTE, NEXT SEQ.: open that page; the white word under each key is its second page with SHIFT.",
    "REC arms recording, OVER DUB adds without erasing, STOP, PLAY, PLAY START: transport.",
    "MASTER: volume of outputs, phones and speakers.",
    "Rear: SPKR switches the built-in speakers, REC VOL sets the input level, LINE/PHONO chooses the kind of input, power button.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
