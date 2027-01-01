"""Denon DJ MCX8000 packet (standalone player and controller with two raised, leaning screens, 2016).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-mcx8000"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ==== 1. sources =============================================================================================================
UG, QS = "manual/MCX8000-UserGuide-v1.1.pdf", "manual/MCX8000_-_Quickstart_Guide_-_v1.3.pdf"
P.source("UT", UG, page=6, title="User guide v1.1 p.6: top view drawing with call-out numbers", tag="drw", tol=0.2)
P.source("UTT", UG, page=7, title="User guide v1.1 p.7: what the controls of the top panel do")
P.source("UTD", UG, page=9, title="User guide v1.1 p.9: deck controls, what they do")
P.source(
    "UF", UG, page=12, title="User guide v1.1 p.12: front view drawing (upper) and rear view drawing (lower)", tag="drw", tol=0.3
)
P.source("SPEC", UG, page=50, title="User guide v1.1 p.50: specifications, sizes and weight")
P.source("QT", QS, page=4, title="Quickstart guide v1.3 p.4: top view drawing", tag="drw", tol=0.3)
P.source("QF", QS, page=8, title="Quickstart guide v1.3 p.8: front view drawing", tag="drw", tol=0.3)
P.source("QR", QS, page=9, title="Quickstart guide v1.3 p.9: rear view drawing", tag="drw", tol=0.3)
P.source("MIDI", "manual/Denon_DJ_MCX8000_MIDI_Command_List_v1.0.pdf", title="MIDI command list v1.0")
for key, file, title, tol in (
    ("TOP", "pcdn_01_MCX8000_hero_media_8x10.jpg", "Maker render, whole top straight on, 2.5 px per mm", 0.3),
    ("REAR", "pcdn_02_MCX8000_back_media_8x10.jpg", "Maker render, whole rear straight on, 2.67 px per mm", 0.3),
    (
        "HERO",
        "bonedo_MCX8000_headpic_bo-2048x1204.jpg",
        "Maker render, three-quarter view from the front left, camera solved",
        0.6,
    ),
    ("TOP2", "bonedo_01_MCX8000_hero_media_.jpg", "Maker render, whole top straight on (second copy, bonedo)", 0.4),
    ("R_FRONT", "bonedo_11_Denon_MCX8000-2048x1205.jpg", "Bonedo photo: whole front straight on", 0.8),
    ("R_REAR", "bonedo_10_Denon_MCX8000-2048x1205.jpg", "Bonedo photo: whole unit from the rear", 1),
    ("R_ANGLE", "bonedo_09_Denon_MCX8000-2048x1205.jpg", "Bonedo photo: whole unit from the front left, off", 1),
    ("R_TOP", "bonedo_04_Denon_MCX8000-2048x1205.jpg", "Bonedo photo: whole unit from above, off", 1),
    ("R_SEITE", "bonedo_Denon_MCX8000_seite-2048x1365.jpg", "Bonedo photo: right deck and right end wall", 0.8),
    (
        "R_USB",
        "bonedo_Denon_MCX8000_usb-2048x1205.jpg",
        "Bonedo photo: rear left corner with end wall, USB sockets and housing side",
        0.8,
    ),
    (
        "R_JOG",
        "bonedo_Denon_MCX8000_treller-2048x1205.jpg",
        "Bonedo photo: right jog, pitch fader and master column from above",
        0.5,
    ),
    (
        "R_FADER",
        "bonedo_Denon_MCX8000_fader-2048x1205.jpg",
        "Bonedo photo: channel faders, crossfader and phones section from above",
        0.5,
    ),
    ("R_LINK", "bonedo_Denon_MCX8000_link-2048x1205.jpg", "Bonedo photo: X-F LINK, sampler knob and DECK keys at an angle", 0.8),
    ("R_FX", "bonedo_Denon_MCX8000_efx-2048x1205.jpg", "Bonedo photo: right side of the left screen face with FX knobs", 0.8),
    (
        "R_KEY",
        "bonedo_Denon_MCX8000_key_pickip-2048x1205.jpg",
        "Bonedo photo: eject keys, KEY LOCK, pitch scale, left end wall",
        0.8,
    ),
    ("R_EQ", "bonedo_Denon_MCX8000_eqs-2048x1205.jpg", "Bonedo photo: channel knobs and meters", 0.8),
    ("R_TALK", "bonedo_Denon_MCX8000_Talkover-2048x1205.jpg", "Bonedo photo: mic column with MIC ON and TALK OVER", 0.8),
    ("R_COLOR", "bonedo_Denon_MCX8000_color-2048x1205.jpg", "Bonedo photo: left pads and front left corner", 0.8),
    ("DJW_SCREEN", "djworx_denon-dj-mcx-8000-review-8.jpg", "DJWORX photo: left screen face and USB column", 0.8),
    ("DJW_PADS", "djworx_denon-dj-mcx-8000-review-3.jpg", "DJWORX photo: pads, mode keys, loop keys, front corner", 0.8),
    ("DJW_REAR1", "djworx_denon-dj-mcx-8000-review-10.jpg", "DJWORX photo: rear wall, power to booth sockets", 0.8),
    ("DJW_REAR2", "djworx_denon-dj-mcx-8000-review-11.jpg", "DJWORX photo: rear wall, USB to line 3", 0.8),
    ("DJW_REAR3", "djworx_denon-dj-mcx-8000-review-12.jpg", "DJWORX photo: rear wall, master to LINK", 0.8),
    (
        "DJW_LETTER",
        "djworx_denon-dj-mcx-8000-review-14.jpg",
        "DJWORX photo: rear left corner close up, select knob, rim of the shell, screw",
        0.8,
    ),
    ("DJW_MIX", "djworx_denon-dj-mcx-8000-review-2.jpg", "DJWORX photo: mixer", 0.8),
    ("DJW_LOW", "djworx_denon-dj-mcx-8000-review-4.jpg", "DJWORX photo: faders at a low angle", 0.8),
    ("DJW_TOPMIX", "djworx_denon-dj-mcx-8000-review-9.jpg", "DJWORX photo: upper mixer with FX keys and input switches", 0.8),
    ("R_DARK", "djworx_denon-dj-mcx-8000-review-6.jpg", "DJWORX photo: whole unit lit in the dark, camera solved", 0.9),
    ("R_TEASER", "bonedo_Denon_MCX8000_teaser-2048x1205.jpg", "Bonedo photo: left deck at a low angle, camera solved", 1),
    ("HDS_ANGLE", "homedjstudio_Denon-MCX8000-Angle.jpg", "Shop photo: whole unit from the front right with its right end", 1.5),
    ("VDJ_REAR", "virtualdj_rearpanel.png", "VirtualDJ manual: rear with call-out numbers", 1),
):
    P.source(key, file, title=title, tag="photo", tol=tol)
u = lambda v, how, tol=0.2: drw(v, "UT", how, tol)
t = lambda v, how, tol=0.3: photo(v, "TOP", how, tol)
r = lambda v, how, tol=0.3: photo(v, "REAR", how, tol)
f = lambda v, how, tol=0.3: drw(v, "UF", how, tol)
K, KY = 1.6011260666842617, 1.6057408106515865


def ut(what, x0, y0, x1, y1):
    return ("UT", what, [32.22 + x0 / K, 100.57 + y0 / KY, 32.22 + x1 / K, 100.57 + y1 / KY])


def tp_(what, x0, y0, x1, y1):
    return (
        "TOP",
        what,
        [(x0 + 32.31) / 0.39897, (y0 / 1.00246 + 21.49) / 0.39799, (x1 + 32.31) / 0.39897, (y1 / 1.00246 + 21.49) / 0.39799],
    )


def rr(what, x0, z0, x1, z1):
    return ("REAR", what, [31.7 + 2.666 * (728 - x1), 204.5 - 2.666 * z1, 31.7 + 2.666 * (728 - x0), 204.5 - 2.666 * z0])


# ==== 2. body ================================================================================================================
W, D = pub(728, "SPEC"), u(
    404.37, "case without sockets and front knob; the drawing's own total with both is 432.8 mm against 432 published"
)
H = photo(41.5, "REAR", "top face above the desk on the straight rear picture, 2.666 px per mm", 0.3)
FOOT = r(1.9, "feet under the rear edge", 0.3)
DX = u(493.95, "right deck minus left deck: mean of the shapes of both decks")
WHITE, ORANGE, KEYOFF = "#ececee", "#e8542a", "#c4c8d2"
P.identity = dict(
    brand="Denon DJ",
    model="MCX8000",
    maker="inMusic Brands",
    category="all-in-one DJ player and controller",
    decks=2,
    mixer_channels=4,
    year_released=tp(2016, "R_TOP", "review and shop pages of January to June 2016"),
    status="discontinued",
    colours=["black"],
    naming='Show as "in the style of a 4-channel standalone player with two screens"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=u(0.6, "plan corner of the shell, drawn almost sharp", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=pub(432, "SPEC", "with the sockets at the rear and the contour knob at the front"),
        height_mm=pub(71, "SPEC", "feet to the tip of the SELECT/LOAD knobs"),
        weight_kg=pub(8.34, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=r(70.9, "tip of the SELECT/LOAD knob"),
        screen_housing_rear_top_mm=r(58.9, "rear upper edge of both screen housings"),
        end_wall_lower_edge_mm=r(17.2, "lower corner of the end walls", 0.5),
    ),
    feet=dict(count=5, size_mm=[54.5, 20], centres_mm=[[101.5, 25], [627.2, 25], [364.2, 25], [101.5, 330], [627.2, 330]]),
    engine=dict(
        body_color="#131315", face_color="#4a4b50", top_color="#17181a", legend_color=WHITE, top_roughness=0.55, top_metalness=0.1
    ),
)
P.materials = [
    dict(
        part="shell: top, ends and bottom",
        material="painted sheet steel (est)",
        finish="fine matt black powder coat",
        color="#131315",
        src="R_USB",
    ),
    dict(
        part="mixer plate",
        material="aluminium (est)",
        finish="black, brushed from rear to front",
        color="#1a1b1d",
        src="R_FADER+HERO",
    ),
    dict(
        part="front and rear plate",
        material="painted sheet metal (est)",
        finish="dark silver grey with a fine metal sparkle",
        color="#4a4b50",
        src="R_FRONT+DJW_LETTER",
    ),
    dict(part="screen face", material="acrylic (est)", finish="gloss black", color="#08080a", src="DJW_SCREEN"),
]
P.specs = dict(
    power="12 V DC, 5 A, centre positive; 26.6 W at most",
    weight_kg=8.34,
    screens="two 4.3 inch colour screens (size measured; the maker's list names no size)",
    standalone="plays from USB drives without a computer, or as a controller",
    pads="8 for each deck, RGB light, velocity",
    network="LINK, Ethernet",
)
P.io = [
    dict(panel="rear", what="BOOTH OUT, XLR male", count=2),
    dict(panel="rear", what="MASTER OUT balanced, XLR male", count=2),
    dict(panel="rear", what="MASTER OUT unbalanced, RCA pair", count=1),
    dict(panel="rear", what="LINE1 and LINE2 in, RCA pair", count=2),
    dict(panel="rear", what="LINE3/DVS and LINE4/DVS in, RCA pair with PHONO/LINE switch", count=2),
    dict(panel="rear", what="ground post", count=1),
    dict(panel="rear", what="MIC 1, XLR and 6.35 mm combo", count=1),
    dict(panel="rear", what="MIC 2, 6.35 mm", count=1),
    dict(panel="rear", what="STEREO/MONO switch", count=1),
    dict(panel="rear", what="USB B to the computer", count=1),
    dict(panel="rear", what="USB A, labelled USB HUB TO PC", count=1),
    dict(panel="rear", what="LINK, Ethernet", count=1),
    dict(panel="rear", what="12 V DC input", count=1),
    dict(panel="rear", what="POWER rocker switch", count=1),
    dict(panel="rear", what="lock slot", count=1),
    dict(panel="top", what="USB A for drives, USB 1 and USB 2", count=2),
    dict(panel="front", what="headphones 6.35 mm and 3.5 mm", count=2),
]
P.check("depth over the ground post and the contour knob, top drawing", 432.8, 432, "SPEC", 1)
P.check("overall height, straight rear picture", 70.9, 71, "SPEC", 1)
P.check("width to depth of the case, top render against the drawing", 728 / 404.37, 728 / 404.2, "TOP", 0.5)
P.check("jog ring, top render against the drawing", 167.6, 167.76, "UT", 0.5)
P.check(
    "front line of the fader scales, straight-down photo of the real mixer laid on its screws against the drawing",
    349.3,
    348.96,
    "R_FADER",
    0.2,
)
P.check("lit part of the screen against a standard 4.3 inch panel (95.04 mm)", 95.5, 95.04, "TOP", 1)

# ---- the leaning faces: read on the solved hero picture, both decks used as a stereo pair -----------------------------------
SLOPE = photo(0.1778, "HERO", "printed tags at the rear, middle and front of both screen faces", 0.006)
LEAN = photo(10.08, "HERO", "the same tags; the ellipse of the round keys on the top render gives 10.4", 0.4)
face_z = lambda y: 57.95 - 0.1778 * y
cs = math.cos(math.radians(10.08))
P.plane(
    "screen_l",
    (
        u(35.05, "left edge of the gloss plate"),
        u(4.1, "rear edge of the gloss plate"),
        photo(round(face_z(4.1), 2), "HERO", "plane through the printed tags", 0.5),
    ),
    LEAN,
    (u(164.15, "gloss plate F5292"), u(115.0, "113.22 in plan, divided by the cosine of the lean")),
    "HERO",
    "gloss face of the left screen housing",
    0.5,
)
P.plane(
    "screen_r",
    (
        u(529.0, "left plate + 493.95"),
        u(4.1, "rear edge of the gloss plate"),
        photo(round(face_z(4.1), 2), "HERO", "plane through the printed tags", 0.5),
    ),
    LEAN,
    (u(164.15, "as the left one"), u(115.0, "as the left one")),
    "HERO",
    "gloss face of the right screen housing",
    0.5,
)
STRIPLEAN = photo(
    -14.0,
    "HERO",
    "both ends of the first and the last printed line: 38.0 mm at y 124.6, 40.4 mm at y 133.2; it rises toward the player",
    2,
)
strip_z = lambda y: 39.19 + 0.25 * (y - 128.9)
for s, x in (("l", 34.4), ("r", 528.35)):
    P.plane(
        f"strip_{s}",
        (
            u(x, "left edge of the strip"),
            u(121.9, "rear edge of the strip"),
            photo(round(strip_z(121.9), 2), "HERO", "line through the printed marks", 0.5),
        ),
        STRIPLEAN,
        (u(165.6, "strip width"), u(14.5, "14.1 in plan")),
        "HERO",
        "needle strip in front of the screen face: rises toward the player",
        0.5,
    )

# ==== 3. case pieces =========================================================================================================
arc = lambda cx, cz, R, a0, a1, n=5: [
    [
        round(cx + R * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
        round(cz + R * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
    ]
    for i in range(n + 1)
]
half = [[-364, 18.6], [-364, 38.6]] + arc(-361.1, 38.6, 2.9, 180, 90)[1:]
low = [[-315, 6.9], [-362.9, 17.1]]
mir = lambda L: [[-x, z] for x, z in L[::-1]]
SHELL = half + mir(half) + mir(low) + low  # constant section of the case
bulge = [[-272.9, 1.9], [-282, 6.9]]
REAREDGE = half + mir(half) + mir(low) + mir(bulge) + bulge + low  # rear edge: the belly reaches down to the feet
inner = lambda bottom: [[-361.5, 19.5], [-361.5, 37.8], [-360.3, 39], [360.3, 39], [361.5, 37.8], [361.5, 19.5]] + bottom
FRONTPLATE = inner([[315.4, 9.6], [-315.4, 9.6]])
REARPLATE = inner([[315.4, 9.4], [282.2, 9.4], [273.0, 4.4], [-273.0, 4.4], [-282.2, 9.4], [-315.4, 9.4]])
REC = est(0.5, "the grey plates lie a little behind the black edge on the close-ups; the step can not be measured there", 0.4)
RIM = est(1.2, "depth of the edge frame as modelled: only its front face is visible", 0.8)
P.part(
    "case_shell",
    "Case shell: ends, bottom and the edge round the top plates",
    "chassis",
    dict(w=W, d=D - 2.4, h=r(34.6, "z 6.9 to 41.5")),
    dims=dict(
        edge_bend_r=u(2.9, "bend line 2.9 mm from each end", 0.3),
        end_lower_edge_z=r(17.2, "lower outer corner", 0.5),
        bottom_z=r(6.9, "flat bottom outside the belly", 0.4),
        bottom_slope_from_x=r(49, "where the slope of the ends meets the flat bottom", 0.8),
        pocket_w=u(722.2, "between the two bend lines"),
        pocket_d=u(398.4, "front edge of the top plates at y 401.4"),
        pocket_depth=est(8, "room for the sunk needle strips; the inside is not known", 3),
    ),
    profile=dict(
        kind="outline_xz",
        what="section of the case seen from the front, x from the middle, heights from the desk",
        pts=SHELL,
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="painted sheet steel (est)",
    colour="#131315",
    finish="fine matt black powder coat",
    detail=[
        "The top sheet of each deck runs over the end with a bend of about 2.9 mm and forms the end wall.",
        "Both ends stand on nothing: from 49 mm in, the bottom slopes up to the end wall, which is only 24 mm high.",
        "Each end wall carries large white lettering (a brand zone) and countersunk black hex screws.",
    ],
    refs=[
        rr("outline from behind", 0, 0, 728, 42),
        ("UF", "front and rear outline"),
        ("HERO", "front left corner and end wall"),
        ("R_USB", "the real shell: bend, end wall and rear edge"),
        ("R_SEITE", "right end wall"),
    ],
    build=[
        "Extrude the section along the depth.",
        "Round the two upper long edges with 2.9 mm.",
        "Sink the top for the three plates.",
    ],
    unknown=["sheet thickness", "inside", "seams of the bottom"],
)
P.place("case_shell", "body", 364, D / 2, 0)
P.part(
    "edge_front",
    "Black edge frame round the front plate",
    "strip",
    dict(w=W, d=RIM, h=r(34.6, "z 6.9 to 41.5")),
    dims=dict(visible_edge=r(2.4, "black line round the grey plate on the rear picture, 6 to 7 px", 0.3)),
    profile=dict(solids=[dict(pts=SHELL, d=1.2), dict(pts=FRONTPLATE, d=6, cut=True)], c="photo", src="REAR", tol=0.4),
    look=dict(type="strip"),
    material="painted sheet steel (est)",
    colour="#131315",
    finish="fine matt black",
    refs=[
        ("R_FRONT", "black line round the grey front plate"),
        ("HERO", "edge at the front left corner"),
        ("UF", "outline of the grey plate"),
    ],
    build=["Extrude the case section, cut the outline of the grey plate out."],
    unknown=["true depth of the fold"],
)
P.part(
    "edge_rear",
    "Black edge frame round the rear plate, with the belly",
    "strip",
    dict(w=W, d=RIM, h=r(39.6, "z 1.9 to 41.5")),
    dims=dict(
        visible_edge=r(2.4, "black line round the grey plate, 6 to 7 px", 0.3),
        belly_from_x=r(91.1, "lower corner of the belly", 0.5),
        belly_slope_from_x=r(82, "upper corner of the belly", 0.5),
    ),
    profile=dict(solids=[dict(pts=REAREDGE, d=1.2), dict(pts=REARPLATE, d=6, cut=True)], c="photo", src="REAR", tol=0.4),
    look=dict(type="strip"),
    material="painted sheet steel (est)",
    colour="#131315",
    finish="fine matt black",
    refs=[rr("edge and belly", 0, 0, 728, 42), ("DJW_LETTER", "edge close up"), ("UF", "outline of the grey plate")],
    build=["Extrude the rear outline, cut the outline of the grey plate out."],
    unknown=["true depth of the fold"],
)
P.place("edge_front", "edge_front", 364, D - 0.6, 0)
P.place("edge_rear", "edge_rear", 364, 0.6, 0)
P.part(
    "plate_front",
    "Front plate",
    "panel",
    dict(w=f(723, "plate outline, 722.9 on the rear picture"), d=est(0.7, "usual sheet", 0.3), h=f(29.4, "plate outline: 29.35")),
    dims=dict(step_behind_edge=REC),
    profile=dict(solids=[dict(pts=FRONTPLATE, d=0.7)], c="drw", src="UF", tol=0.4),
    look=dict(type="plate"),
    material="painted sheet metal (est)",
    colour="#4a4b50",
    finish="dark silver grey with fine metal sparkle",
    refs=[("UF", "outline"), ("R_FRONT", "the real plate straight on"), ("HERO", "at an angle")],
    build=["Extrude the outline 0.7 mm; let it in behind the black edge."],
    unknown=["step behind the edge"],
)
P.part(
    "plate_rear",
    "Rear plate",
    "panel",
    dict(w=r(723, "plate outline: 722.9"), d=est(0.7, "usual sheet", 0.3), h=r(34.6, "plate outline: z 4.4 to 39.0")),
    dims=dict(step_behind_edge=REC),
    profile=dict(solids=[dict(pts=REARPLATE, d=0.7)], c="photo", src="REAR", tol=0.4),
    look=dict(type="plate"),
    material="painted sheet metal (est)",
    colour="#4a4b50",
    finish="dark silver grey with fine metal sparkle",
    refs=[
        rr("whole plate", 0, 0, 728, 42),
        ("UF", "outline"),
        ("DJW_LETTER", "the real plate close up"),
        ("DJW_REAR2", "the real plate"),
    ],
    build=["Extrude the outline 0.7 mm; let it in behind the black edge."],
    unknown=["step behind the edge"],
)
P.place("plate_front", "plate_front", 364, D - 0.85, 0)
P.place("plate_rear", "plate_rear", 364, 0.85, 0)
PAN = [[-293, 1.9], [-302, 6.9], [302, 6.9], [293, 1.9]]
P.part(
    "belly",
    "Belly: the deeper middle of the bottom",
    "panel",
    dict(
        w=r(604, "seen under the rear edge: x 62 to 666", 2),
        d=est(360, "not visible on any picture; only that it ends behind the front edge", 40),
        h=r(5.0, "z 1.9 to 6.9", 0.4),
    ),
    profile=dict(solids=[dict(pts=[[x, z - 1.9] for x, z in PAN], d=360)], c="photo", src="REAR", tol=2),
    look=dict(type="plate"),
    material="painted sheet steel (est)",
    colour="#151517",
    finish="matt black",
    refs=[rr("lighter slope under the rear edge", 60, 0, 140, 12), ("R_FRONT", "dark body under the front edge")],
    build=["Flat tray with sloped ends under the case."],
    unknown=["front end", "vents and screws underneath"],
)
P.place("belly", "belly", 364, est(190, "it begins just behind the rear edge", 25), 1.9)
P.part(
    "foot",
    "Rubber foot, wide",
    "foot",
    dict(w=r(54.5, "x 73.5 to 128 on the rear picture", 0.5), d=est(20, "no picture shows the underside", 10), h=FOOT),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0d",
    finish="matt",
    refs=[
        rr("feet under the rear edge", 590, 0, 665, 6),
        ("R_FRONT", "dark feet below the front edge"),
        ("R_REAR", "from behind"),
    ],
    build=["Flat bar."],
    unknown=["depth", "whether it is a bar or a disc"],
)
P.part(
    "foot_mid",
    "Rubber foot, middle",
    "foot",
    dict(w=r(30, "x 348.8 to 378.7 on the rear picture", 0.5), d=est(20, "no picture shows the underside", 10), h=FOOT),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0d",
    finish="matt",
    refs=[rr("middle foot", 340, 0, 390, 6), ("R_REAR", "from behind")],
    build=["Flat bar."],
    unknown=["depth"],
)
for i, (x, y) in enumerate(((101.5, 25), (627.2, 25), (101.5, 330), (627.2, 330))):
    P.place("foot", f"foot_{i + 1}", r(x, "rear picture", 1), est(y, "no picture of the underside", 20), 0)
P.place("foot_mid", "foot_5", r(364.2, "rear picture", 1), est(25, "no picture of the underside", 20), 0)

PT = est(2, "as modelled; the sheet edge is not visible", 1)
for side, x0 in (("left", 2.9), ("right", 495.7)):
    P.part(
        f"plate_deck_{side}",
        f"Top plate of the {side} deck",
        "plate",
        dict(
            w=u(229.4, "x 2.9 to 232.3"),
            d=u(398.4, "front edge at y 401.4"),
            h=PT,
            corner_r=u(1, "corner at the mixer seam", 0.5),
        ),
        dims=dict(seam_to_mixer=u(1.7, "two lines at x 232.3 and 234.0", 0.2)),
        look=dict(type="plate"),
        material="painted sheet steel (est), one piece with the end wall",
        colour="#17181a",
        finish="fine matt black powder coat",
        refs=[
            ut("plate edges and openings", 0 if side == "left" else 495, 0, 233 if side == "left" else 728, 404),
            tp_("whole plate", 0 if side == "left" else 495, 0, 233 if side == "left" else 728, 404),
            ("R_SEITE", "the real plate"),
            ("DJW_PADS", "front corner"),
        ],
        build=["Flat plate with all openings of assembly.json."],
        unknown=["thickness"],
    )
    P.place(f"plate_deck_{side}", f"plate_deck_{side}", x0 + 114.7, 202.2, 39.5)
P.part(
    "plate_mixer",
    "Top plate of the mixer",
    "plate",
    dict(w=u(260.2, "x 234.0 to 494.2"), d=u(398.4, "front edge at y 401.4"), h=PT, corner_r=u(1, "corner", 0.5)),
    look=dict(type="plate"),
    material="aluminium (est)",
    colour="#1a1b1d",
    finish="black, brushed from rear to front, soft gloss",
    refs=[
        ut("plate edges and openings", 232, 0, 497, 404),
        tp_("brushed plate", 232, 0, 497, 404),
        ("R_FADER", "real brushed surface"),
        ("DJW_TOPMIX", "upper part"),
        ("DJW_MIX", "whole mixer"),
    ],
    build=["Flat plate with all openings of assembly.json; brushed along the depth."],
    unknown=["thickness"],
)
P.place("plate_mixer", "plate_mixer", 364.1, 202.2, 39.5)

# ---- screen housing: one piece with a leaning face and a sunk strip at its front ---------------------------------------------
B, M = 33.6, 69.9
SIDE = [[0.6, B], [0.6, 41.5], [2.7, 58.3], [3.5, 58.9], [118.6, 38.42], [120.4, 37.6], [139.3, 42.2], [139.7, 41.9], [139.7, B]]
SIDE = [[round(y - M, 2), round(z - B, 2)] for y, z in SIDE]
nx, nz = math.sin(math.radians(10.08)), math.cos(math.radians(10.08))
sx, sz = -math.sin(math.radians(14.04)), math.cos(math.radians(14.04))


def on_face(y, down):
    return [0.05, round(y - down * nx - M, 2), round(face_z(y) - down * nz - B, 2)]


def on_strip(y, down):
    return [0.05, round(y - down * sx - M, 2), round(strip_z(y) - down * sz - B, 2)]


P.part(
    "screen_housing",
    "Screen housing",
    "bezel",
    dict(
        w=u(172.5, "x 31.0 to 203.5"),
        d=u(139.1, "y 0.6 to 139.7"),
        h=r(25.3, "from its sunk lower edge to the rear upper edge", 0.5),
    ),
    dims=dict(
        opening_w=u(172.7, "as the housing", 0.3),
        opening_d=u(138, "housing without the rear edge of the case", 0.5),
        top_edge_w=u(170.3, "x 32.0 to 202.3"),
        rear_top_above_top_face=r(17.4, "58.9 against 41.5"),
        rim_above_gloss_plate=photo(1.5, "HERO", "rear edge 58.9 on the rear picture against the plane of the printed tags", 0.5),
        strip_step=est(0.35, "the strip lies a little below its frame on the close-ups", 0.3),
        lean_deg=LEAN,
    ),
    profile=dict(
        kind="solids",
        what="seen from its end: y from the middle toward the player, heights from its lower edge, which is 33.6 mm above the desk",
        solids=[
            dict(
                side=SIDE,
                w=172.5,
                within=dict(pts=[[-86.25, 0], [86.25, 0], [86.25, 7.9], [85.15, 25.3], [-85.15, 25.3], [-86.25, 7.9]], d=160),
            ),
            dict(box=[164.6, 115.6, 20], r=1.3, at=on_face(4.1 + 113.22 / 2, 1.0), axis=[0, nx, nz], cut=True),
            dict(box=[101, 60, 12], r=0.5, at=on_face(40.0, 6), axis=[0, nx, nz], cut=True),
            dict(box=[165.8, 14.7, 10], r=1.2, at=on_strip(128.95, 0.6), axis=[0, round(sx, 5), round(sz, 5)], cut=True),
        ],
        c="photo",
        src="HERO",
        tol=0.6,
    ),
    look=dict(type="bezel"),
    material="moulded plastic (est ABS)",
    colour="#16171a",
    finish="fine matt black",
    detail=[
        "The face leans 10 degrees toward the player and dives under the top plate at about y 95, so the front keys stand below the level of the deck.",
        "In front of the face the housing rises again: the needle strip lies on this counter slope and its frame meets the top plate at y 139.7.",
        "The rear wall leans in by about 2 mm and carries white lettering (a brand zone).",
    ],
    refs=[
        ut("outline, plate and strip", 28, 0, 207, 142),
        rr("rear wall and height", 520, 38, 700, 72),
        ("HERO", "both housings, used as a stereo pair"),
        ("R_USB", "side wall of the real housing"),
        ("DJW_SCREEN", "face and strip"),
        ("DJW_LETTER", "rear corner close up"),
    ],
    build=[
        "Extrude the side outline, taper both ends by 1.1 mm.",
        "Sink the bay of the gloss plate, the LCD bay and the strip.",
        "Break all outer edges with about 0.6 mm.",
    ],
    unknown=["parting to the top plate"],
)
circle = lambda x, y, dia, n=28: [
    [round(x + dia / 2 * math.cos(2 * math.pi * i / n), 3), round(y + dia / 2 * math.sin(2 * math.pi * i / n), 3)]
    for i in range(n)
]
rect = lambda x, y, w, d: [[x - w / 2, y - d / 2], [x + w / 2, y - d / 2], [x + w / 2, y + d / 2], [x - w / 2, y + d / 2]]
KEYS = [
    ("view", 50.4, 18.2, "m"),
    ("crates", 50.4, 39.2, "s"),
    ("zoom_in", 50.4, 58.9, "s"),
    ("single_cont", 50.4, 86.6, "s"),
    ("time", 50.4, 106.3, "s"),
    ("back", 183.8, 39.2, "s"),
    ("load_prep", 183.8, 58.9, "s"),
    ("tap", 183.8, 106.3, "m"),
]
to_plate = lambda x, y: (x - 117.13, (y - 4.1) / cs - 57.5)
HOLES = [circle(*to_plate(x, y), 11.21 if s == "m" else 8.71) for _, x, y, s in KEYS] + [
    rect(*to_plate(x, 106.1), 18.22, 8.9) for x in (83.8, 117.13, 150.46)
]
P.part(
    "screen_plate",
    "Gloss plate of the screen housing",
    "panel",
    dict(
        w=u(164.15, "F5292"),
        d=u(115.0, "113.22 in plan"),
        h=est(1.0, "usual overlay; its edge reads as thin", 0.4),
        corner_r=u(1.3, "F5292"),
    ),
    dims=dict(
        window_w=t(101.4, "outer edge of the sloped window frame"),
        window_d=t(60.1, "59.2 in plan"),
        key_opening_small=u(8.71, "key openings"),
        key_opening_view_tap=u(11.21, "key openings"),
        key_opening_on=u(18.22, "ON openings"),
    ),
    profile=dict(
        solids=[dict(xy=rect(0, 0, 164.15, 115.0), holes=[rect(*to_plate(117.05, 40.0), 101.4, 60.1)] + HOLES, h=1.0)],
        c="drw",
        src="UT",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="acrylic (est), printed",
    colour="#08080a",
    finish="high gloss black: knobs stand on their own mirror image",
    refs=[
        ut("plate and openings", 33, 2, 202, 119),
        tp_("plate straight on", 33, 2, 202, 119),
        ("DJW_SCREEN", "gloss with mirror images"),
        ("R_FX", "gloss close up"),
    ],
    build=["Plate with window and key openings.", "Print from the packet on it."],
)
P.part(
    "screen_frame",
    "Sloped frame of the screen window",
    "bezel",
    dict(
        w=t(101.2, "outer edge"),
        d=t(59.9, "outer edge, along the face"),
        h=est(1.6, "the frame slopes in to the glass; its depth reads as one to two mm", 0.7),
    ),
    dims=dict(picture_w=t(95.5, "inner edge"), picture_d=t(53.8, "53.0 in plan")),
    profile=dict(
        solids=[
            dict(xy=rect(0, 0, 101.2, 59.9), holes=[rect(0, 0, 95.5, 53.8)], h=0.4),
            dict(xy=rect(0, 0, 101.2, 59.9), holes=[rect(0, 0, 97.4, 55.8)], h=0.6, at=[0, 0, 0.4]),
            dict(xy=rect(0, 0, 101.2, 59.9), holes=[rect(0, 0, 99.3, 57.8)], h=0.6, at=[0, 0, 1.0]),
        ],
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic (est)",
    colour="#1c1d21",
    finish="satin dark grey",
    refs=[
        tp_("sloped frame round the picture", 64, 8, 170, 72),
        ("R_FX", "frame at an angle"),
        ("DJW_SCREEN", "frame at an angle"),
    ],
    build=["Rectangular frame whose four sides slope in to the glass."],
    unknown=["depth"],
)
P.part(
    "lcd",
    "Colour screen",
    "display",
    dict(w=t(95.5, "lit area"), d=t(53.8, "lit area, 53.0 in plan"), h=est(1.5, "usual thin panel", 0.8)),
    dims=dict(diagonal_mm=t(109.6, "4.3 inch", 0.5)),
    look=dict(type="display", style="lcd", accent="#2f8cff"),
    light=dict(colour="#cfe4ff", where="whole picture"),
    material="LCD behind glass",
    colour="#101216",
    finish="gloss",
    standard="lcd_4_3",
    refs=[
        tp_("lit screen", 64, 8, 170, 72),
        ("DJW_SCREEN", "real lit screen"),
        ("R_SEITE", "start picture"),
        ("UT", "outline F9917"),
    ],
    detail=["Show our own picture, never the maker's screen layout."],
    build=["Emissive panel with our own picture."],
    unknown=["pixels"],
)
P.part(
    "needle_strip",
    "NEEDLE DROP touch strip",
    "strip",
    dict(w=u(165.6, "x 34.4 to 200.0"), d=u(14.5, "14.1 in plan"), h=est(0.8, "overlay", 0.4)),
    look=dict(type="touch_strip"),
    dims=dict(
        mark_count=u(53, "printed lines from x 41.1 to 193.2", 0),
        mark_pitch=u(2.925, "spacing"),
        long_mark=u(8.6, "first and last line"),
        short_mark=u(5.8, "the others", 0.3),
    ),
    profile=dict(solids=[dict(box=[165.6, 14.5, 0.8], r=1.0, colour="#1e1f23")], c="drw", src="UT", tol=0.3),
    light=dict(colour="#3a6bff", where="a soft blue shine at the playing place on the render; off elsewhere"),
    material="printed plastic (est)",
    colour="#1e1f23",
    finish="satin dark grey",
    refs=[
        ut("strip with its 53 lines", 33, 120, 202, 141),
        tp_("strip straight on", 33, 120, 202, 141),
        ("DJW_SCREEN", "real strip"),
        ("R_KEY", "end of the strip"),
    ],
    build=["Flat strip let into the counter slope; lines from the printing list."],
    unknown=["how it is lit"],
)
P.part(
    "screw_hex",
    "Black countersunk hex screw",
    "screw",
    dict(dia=t(6.5, "dark ring round the head, 16 px"), h=est(0.35, "sits just proud of its countersink", 0.3)),
    dims=dict(socket_af=t(2.0, "hex hole", 0.4)),
    profile=dict(
        solids=[dict(rz=[[0, 0], [3.25, 0], [3.25, 0.12], [2.5, 0.35], [0, 0.35]]), dict(cyl=[2.1, 2], at=[0, 0, 0.1], cut=True)],
        c="photo",
        src="TOP",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="black steel",
    colour="#1b1b1d",
    finish="black, soft gloss",
    standard="M3 countersunk, hex socket (est)",
    refs=[
        tp_("screw beside the jog", 112, 328, 122, 338),
        ("DJW_LETTER", "rear screw close up"),
        ("R_KEY", "screws at an angle"),
        ("R_USB", "screw in the end wall"),
    ],
    build=["Countersunk head with a hex hole."],
)
SCREWS = [
    (13.6, 122.5),
    (223.4, 24.7),
    (223.0, 122.5),
    (77.4, 151.2),
    (156.8, 151.2),
    (37.9, 190.7),
    (196.7, 190.7),
    (227.4, 207.5),
    (37.9, 269.7),
    (196.7, 269.7),
    (77.4, 309.2),
    (156.4, 309.2),
    (227.4, 315.6),
    (116.9, 332.7),
    (51.1, 366.3),
    (183.1, 366.3),
    (116.9, 397.4),
]
RSCREWS = [(728 - x, y) for x, y in SCREWS[:3]] + [(714.6, 24.7)] + [(728 - x, y) for x, y in SCREWS[3:]]
MSCREWS = [
    (244.2, 24.7),
    (484.2, 24.7),
    (243.8, 122.3),
    (484.2, 122.5),
    (364.4, 33.0),
    (306.0, 83.8),
    (422.1, 83.8),
    (306.0, 180.9),
    (422.1, 180.9),
    (240.8, 246.2),
    (487.1, 246.2),
    (364.3, 247.1),
    (319.1, 326.2),
    (409.2, 326.2),
    (240.8, 366.3),
    (487.6, 366.3),
    (304.0, 396.2),
    (424.1, 396.2),
]
for tag, L in (("l", SCREWS), ("r", RSCREWS), ("m", MSCREWS)):
    for i, (x, y) in enumerate(L):
        P.place(
            "screw_hex",
            f"screw_top_{tag}{i + 1:02d}",
            t(x, "found on the top render", 0.4),
            t(y, "found on the top render", 0.4),
            0,
            on_top=True,
            face="top",
        )

# ==== 4. controls: the pieces ================================================================================================
TRAVEL = dict(kind="press", axis="z", travel_mm=est(0.5, "short click of a tact switch", 0.3))
KH = r(1.8, "tops of all keys at z 43.2 to 43.4; the hero picture agrees within 0.3", 0.3)


def key(
    id,
    name,
    w=None,
    d=None,
    dia=None,
    ow=None,
    od=None,
    odia=None,
    pw=None,
    pd=None,
    black=True,
    light="#ff3a1a",
    refs=(),
    detail=(),
    r_=1.0,
    spare=None,
    style=None,
    h=None,
):
    """a clear cap with a black printed field; its rim lights up"""
    h = h or KH
    hh = float(h)
    size = (
        dict(dia=u(dia, "cap"), h=h)
        if dia
        else dict(w=u(w, "cap", 0.3), d=u(d, "cap", 0.3), h=h, corner_r=u(r_, "cap corner", 0.3))
    )
    dims = (
        dict(opening_dia=u(odia, "opening"))
        if dia
        else dict(
            opening_w=u(ow, "opening", 0.3), opening_d=u(od, "opening", 0.3), opening_corner_r=u(1.1, "opening corner", 0.3)
        )
    )
    if dia:
        S = [dict(rz=[[0, 0], [dia / 2 + 0.15, 0], [dia / 2, hh - 0.35], [dia / 2 - 0.35, hh], [0, hh]], colour=KEYOFF)]
    else:
        S = [dict(inset=[[-0.12, 0], [0, hh - 0.35], [0.35, hh]], w=w, d=d, r=r_, colour=KEYOFF)]
    if black:
        dims.update(
            dict(print_dia=u(pw, "black field")) if dia else dict(print_w=u(pw, "black field"), print_d=u(pd, "black field"))
        )
        S.append(
            dict(cyl=[pw, 0.06], at=[0, 0, hh], colour="#0c0c0e")
            if dia
            else dict(box=[pw, pd, 0.06], r=0.5, at=[0, 0, hh], colour="#0c0c0e")
        )
    P.part(
        id,
        name,
        "button",
        size,
        dims=dims,
        profile=dict(solids=S, c="drw", src="UT", tol=0.3),
        look=dict(
            type="button",
            style=style or ("round framed" if dia else "framed") if black else "lit_full",
            light=light,
            cap_color="#0c0c0e" if black else KEYOFF,
        ),
        light=dict(colour=light, where="rim and lettering" if black else "whole cap"),
        material="milky translucent plastic" + (", black print on top" if black else ""),
        colour=KEYOFF,
        finish="satin; off, the rim is pale grey with a faint blue or pink tone",
        motion=TRAVEL,
        mount="tact switch on the board below (est)",
        detail=["Heights: 1.8 mm above the plate on the straight rear picture."] + list(detail),
        refs=list(refs),
        build=[
            "Clear cap with rounded upper edge.",
            (
                "Black printed field on top; the lettering stays clear and lights up."
                if black
                else "Black lettering on the milky cap."
            ),
        ],
        unknown=["height below the plate"],
        maker_part=spare,
    )


RED, BLUE, CYAN, GREEN = "#ff3a1a", "#2f7bff", "#35c8ff", "#3fe04a"
key(
    "key_round_s",
    "Small round key",
    dia=7.07,
    odia=8.71,
    pw=6.0,
    refs=[
        ut("three circles: opening, cap, black field", 12, 299, 42, 313),
        tp_("lit keys", 12, 299, 42, 313),
        ("R_KEY", "KEY LOCK close up"),
        ("HERO", "height"),
        rr("tops behind the edge", 260, 40, 275, 45),
    ],
    detail=[
        "Used for KEY LOCK, PITCH BEND, BEAT GRID, CRATES, ZOOM, SINGLE/CONT, TIME, BACK/CLR, LOAD PREP, channel FX 1 and 2, ECHO, TALK OVER and SPLIT CUE."
    ],
)
key(
    "key_round_m",
    "Round key with lettering",
    dia=9.54,
    odia=11.21,
    pw=8.6,
    refs=[
        ut("SLIP to VINYL", 210, 168, 225, 280),
        tp_("lit keys", 210, 168, 225, 280),
        ("R_JOG", "real keys"),
        ("HERO", "height"),
    ],
    detail=["Used for SLIP, CENSOR, VINYL, VIEW and TAP."],
)
key(
    "key_deck",
    "DECK select key",
    dia=9.54,
    odia=11.21,
    black=False,
    light="#4fa8ff",
    refs=[
        ut("DECK 1 and 3", 207, 210, 227, 250),
        tp_("lit keys", 207, 210, 227, 250),
        ("R_LINK", "real keys: one lit, one off"),
        ("R_JOG", "from above"),
    ],
)
key(
    "key_rect",
    "Small wide key",
    w=16.58,
    d=7.07,
    ow=18.22,
    od=8.71,
    pw=15.52,
    pd=6.01,
    refs=[
        ut("CUE and MIC ON", 245, 254, 310, 266),
        tp_("lit keys", 245, 254, 310, 266),
        ("R_LINK", "X-F LINK and CUE close up"),
        ("HERO", "height"),
    ],
    detail=["Used for MIC ON, channel CUE, X-F LINK and the FX ON keys."],
)
key(
    "key_shift",
    "SHIFT key",
    w=16.53,
    d=7.02,
    ow=18.2,
    od=8.7,
    black=False,
    light="#ffffff",
    refs=[ut("SHIFT", 15, 317, 38, 329), tp_("lit key", 15, 317, 38, 329), ("DJW_PADS", "real key"), ("R_JOG", "right key")],
)
key(
    "key_sync",
    "SYNC key",
    w=28.2,
    d=7.2,
    ow=29.8,
    od=8.8,
    pw=27.02,
    pd=6.01,
    light=BLUE,
    refs=[ut("SYNC", 192, 317, 226, 329), tp_("lit key", 192, 317, 226, 329), ("R_JOG", "right key"), ("R_FADER", "key off")],
)
key(
    "key_mode",
    "Pad mode key",
    w=23.62,
    d=7.61,
    ow=25.2,
    od=9.2,
    pw=22.32,
    pd=6.31,
    light=CYAN,
    refs=[
        ut("four mode keys", 56, 317, 178, 329),
        tp_("lit keys", 56, 317, 178, 329),
        ("DJW_PADS", "real keys"),
        ("R_JOG", "right keys"),
    ],
)
key(
    "key_auto_loop",
    "AUTO LOOP key",
    w=29.9,
    d=6.7,
    ow=31.5,
    od=8.3,
    pw=29.02,
    pd=5.5,
    light=BLUE,
    refs=[
        ut("AUTO LOOP", 8, 341, 45, 353),
        tp_("lit key", 8, 341, 45, 353),
        ("DJW_PADS", "real key"),
        ("R_COLOR", "real key lit"),
    ],
)
key(
    "key_loop",
    "Loop and PARAM key",
    w=11.1,
    d=6.7,
    ow=12.7,
    od=8.2,
    pw=10.01,
    pd=5.5,
    light=BLUE,
    refs=[
        ut("X1/2, X2 and PARAM", 8, 362, 45, 393),
        tp_("lit keys", 8, 362, 45, 393),
        ("DJW_PADS", "real keys"),
        ("R_COLOR", "real keys lit"),
    ],
)
for k, nm, li, y, no in (
    ("cue", "CUE key", "#ffffff", 350.53, "501-7K-2700"),
    ("play", "PLAY / PAUSE key", GREEN, 381.56, "501-7K-2699"),
):
    key(
        f"key_{k}",
        nm,
        w=28.1,
        d=23.1,
        ow=29.7,
        od=24.7,
        pw=26.52,
        pd=21.51,
        light=li,
        refs=[
            ut(nm, 192, y - 14, 226, y + 14),
            tp_("lit key", 192, y - 14, 226, y + 14),
            ("DJW_PADS", "real key"),
            ("R_FADER", "key off: spun look"),
        ],
        detail=[
            "The black field is a glued overlay with circular hairlines that show fan highlights.",
            "Cap and frame are one spare part with SYNC.",
        ],
        h=r(2.0, "lies with the other keys below z 43.6", 0.4),
    )
P.part(
    "key_eject",
    "USB eject key",
    "button",
    dict(dia=t(7.6, "black dome", 0.4), h=photo(1.8, "HERO", "as the other keys", 0.4)),
    dims=dict(opening_dia=u(8.71, "F9898")),
    profile=dict(rz=[[0, 0], [3.8, 0], [3.8, 1.1], [3.4, 1.6], [2.4, 1.8], [0, 1.8]], c="photo", src="HERO", tol=0.4),
    look=dict(type="button", style="rubber round", cap_color="#1a1b1d"),
    material="black plastic or rubber (est)",
    colour="#17181a",
    finish="satin black, no light",
    motion=TRAVEL,
    refs=[tp_("both keys", 6, 86, 30, 116), ("R_KEY", "real keys"), ("DJW_SCREEN", "real keys"), ("UT", "opening")],
    build=["Low dome."],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=t(24.2, "lit square, 60.7 px"),
        d=t(24.2, "lit square"),
        h=photo(1.9, "HERO", "upper edge against its footprint; the rear picture hides the pads", 0.4),
        corner_r=t(0.8, "corner", 0.4),
    ),
    dims=dict(opening_w=u(25.3, "outline", 0.3), opening_d=u(25.3, "outline", 0.3), pitch=u(31.03, "column spacing")),
    profile=dict(
        solids=[dict(inset=[[-0.15, 0], [0, 1.4], [0.5, 1.9]], w=24.2, d=24.2, r=0.8, colour="#e6e7ea")],
        c="photo",
        src="TOP",
        tol=0.3,
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#e6e7ea"),
    light=dict(colour="#b14cff", where="whole pad, any colour"),
    material="milky silicone rubber (est)",
    colour="#e6e7ea",
    finish="matt white when off",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "pressure pad", 0.3)),
    refs=[
        tp_("eight pads", 56, 334, 180, 398),
        ut("pad outlines", 56, 334, 180, 398),
        ("DJW_PADS", "real pads lit"),
        ("R_SEITE", "real pads off: white"),
    ],
    build=["Soft square block with rounded edge."],
)


def flutes(n, R0, z0, z1, w, colour):
    return [
        dict(
            box=[w, 0.5, z1 - z0],
            at=[round(R0 * math.sin(2 * math.pi * i / n), 3), round(-R0 * math.cos(2 * math.pi * i / n), 3), z0],
            turn=360 * i / n,
            colour=colour,
        )
        for i in range(1, n)
    ]


def knob(id, name, prof, colour, dia, h, skirt, line, refs, spare, detail, top, n=12, on=None):
    R0 = max(x for x, z in prof if z > float(h) * 0.3)
    Rt = top / 2
    S = (
        [dict(rz=prof, colour=colour)]
        + flutes(n, R0 - 0.15, 3.2, float(h) - 2.2, 0.9 if dia < 12 else 2.0, "#08080a" if colour != "#5d5f63" else "#3d3f43")
        + [
            dict(box=[1.0, 0.5, float(h) - 2.6], at=[0, -(R0 + 0.02), 2.4], colour=WHITE),
            dict(box=[1.0, Rt * 0.72, 0.12], at=[0, -(Rt - Rt * 0.36), float(h) - 0.06], colour=WHITE),
        ]
    )
    P.part(
        id,
        name,
        "knob",
        dict(dia=dia, h=h, skirt_dia=skirt, top_dia=u(top, "flat top", 0.4)),
        dims=dict(
            pointer_w=r(1.0, "white line, 2.7 px", 0.2),
            flutes=t(n, "grooves round the grip", 1),
            skirt_top=r(2.6, "upper edge of the skirt, z 44.1", 0.3),
            gap_below_skirt=photo(
                1.05,
                "R_SEITE",
                "0.8 on the solved real photo and on HERO; 1.06 on the maker drawing of the MC7000, which has the same spare part",
                0.3,
            ),
        ),
        profile=dict(solids=S, c="photo", src="REAR", tol=0.3),
        look=dict(type="knob", style="grey pointer" if colour == "#5d5f63" else "pointer", cap_color=colour, body_color=colour),
        material="plastic, soft touch (est)",
        colour=colour,
        finish="satin",
        motion=dict(kind="rotate", axis="z", range_deg=t(300, "from the MIN to the MAX dot", 4)),
        mount="push fit on a D shaft (est)",
        maker_part=None,
        detail=detail,
        refs=refs,
        build=["Revolve the profile.", "Cut the grooves.", "White line up the side and over the top edge."],
        unknown=["shaft bore"],
    )


EQ = [[0, 0], [3.7, 0], [3.7, 1.05], [6.8, 1.05], [6.75, 2.55], [5.55, 2.6], [5.15, 20.2], [4.7, 20.8], [3.2, 21.15], [0, 21.3]]
for id, nm, col, det in (
    ("knob_black", "Black knob", "#101113", ["Used for the EQ, mic, booth, master, sampler, phones, STOP TIME and FX knobs."]),
    ("knob_grey", "Grey LEVEL knob", "#5d5f63", ["The same shape as the black knob in grey; channel LEVEL only."]),
):
    knob(
        id,
        nm,
        EQ,
        col,
        r(11.2, "grip at its foot"),
        r(21.3, "z 41.5 to 62.8 with its crown"),
        u(13.61, "F3231: skirt"),
        1.0,
        [
            rr("knobs of the front row", 205, 40, 262, 65),
            ut("skirt circle", 332, 88, 354, 110),
            tp_("from above", 290, 88, 312, 142),
            ("R_JOG" if col == "#101113" else "R_EQ", "real knob"),
            ("HERO", "at an angle"),
        ],
        None,
        det,
        9.4,
    )
FI = [[0, 0], [3.8, 0], [3.8, 1.05], [8.3, 1.05], [8.24, 2.55], [7.0, 2.6], [6.0, 18.5], [5.5, 20.3], [4.6, 21.0], [0, 21.3]]
knob(
    "knob_filter",
    "Grey FILTER knob",
    FI,
    "#5d5f63",
    r(14.0, "grip at its foot"),
    r(21.3, "z 41.5 to 62.8"),
    u(16.61, "F2857: skirt"),
    1.0,
    [
        rr("grey knobs", 290, 40, 440, 65),
        ut("skirt circle", 330, 219, 356, 246),
        tp_("from above", 330, 219, 356, 246),
        ("R_FADER", "real knobs"),
        ("R_LINK", "at an angle"),
    ],
    None,
    ["Tapers from 14 mm at the foot to 11 mm under the crown."],
    10.2,
)
SEL = [[0, 0], [7.05, 0], [6.9, 1.0], [6.4, 13.2], [5.9, 14.6], [5.2, 15.2], [0, 15.4]]


def push(id, name, ring):
    S = (
        (
            [dict(rz=[[7.2, 0], [9.26, 0], [9.1, 0.9], [7.6, 1.1], [7.2, 1.1], [7.2, 0]], colour="#b9d4ff", glow=0.5)]
            if ring
            else []
        )
        + [dict(rz=SEL, colour="#101113")]
        + [
            dict(
                box=[0.5, 0.5, 10.6],
                at=[round(6.7 * math.sin(2 * math.pi * i / 20), 3), round(-6.7 * math.cos(2 * math.pi * i / 20), 3), 1.6],
                turn=18 * i,
                colour="#050506",
            )
            for i in range(20)
        ]
    )
    P.part(
        id,
        name,
        "encoder",
        dict(
            dia=u(14.1, "F4551: foot", 0.3),
            h=r(15.4, "tip at z 70.8 over the leaning face", 0.6),
            top_dia=u(10.94, "F4503: flat top"),
            **(dict(ring_dia=u(18.52, "F4405: lit ring")) if ring else {}),
        ),
        dims=dict(ribs=t(20, "teeth of the outline", 3)),
        profile=dict(solids=S, c="photo", src="REAR", tol=0.5),
        look=dict(type="encoder", style="lit_ring" if ring else "large", light=BLUE if ring else None, cap_color="#101113"),
        **(dict(light=dict(colour=BLUE, where="ring round the foot")) if ring else {}),
        material="plastic",
        colour="#101113",
        finish="satin black, ribbed side, smooth top",
        motion=dict(kind="rotate and press", axis="z", endless=True, travel_mm=est(0.7, "usual push encoder", 0.3)),
        refs=[
            ut("knob from above", 172, 5, 196, 32) if ring else ut("knob from above", 174, 78, 194, 98),
            rr("silhouette over the housing", 170, 56, 195, 72) if ring else tp_("from above", 172, 74, 196, 98),
            ("DJW_LETTER" if ring else "R_FX", "real knob"),
            ("DJW_SCREEN", "real knob"),
        ],
        build=["Revolve the profile, cut the ribs."],
        unknown=["shaft"],
    )


push("knob_select", "SELECT/LOAD knob with lit ring", True)
push("knob_beats", "BEATS knob", False)

CW, CN = [[-9.3, 1.8], [-9.3, 2.6], [-8.85, 16.0], [-8.4, 16.5], [8.4, 16.5], [8.85, 16.0], [9.3, 2.6], [9.3, 1.8]], [
    [-4.5, 1.8],
    [-4.5, 2.4],
    [-2.85, 16.1],
    [-2.5, 16.5],
    [2.5, 16.5],
    [2.85, 16.1],
    [4.5, 2.4],
    [4.5, 1.8],
]
P.part(
    "cap_fader",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=u(18.6, "F at 299.3, 326.7"),
            d=u(9.0, "y 322.2 to 331.2"),
            h=r(16.5, "top at z 58.0"),
            color="#0e0f11",
            line=True,
            line_color="#f0f0f0",
            shape="fin",
        )
    ),
    dims=dict(
        top_w=u(17.7, "upper edge"),
        top_d=u(5.7, "upper edge", 0.4),
        line_w=r(1.1, "white line, 3 px", 0.2),
        foot_above_plate=r(1.8, "lower edge at z 43.3", 0.3),
        stem_w=r(2.0, "neck under the crossfader cap", 0.4),
    ),
    profile=dict(
        solids=[
            dict(pts=CW, d=9.0, within=dict(side=CN, w=30)),
            dict(box=[1.8, 1.8, 2.2], at=[0, 0, 0], colour="#050506"),
            dict(box=[17.5, 1.1, 0.06], at=[0, 0, 16.5], colour=WHITE),
            dict(box=[0.06, 1.1, 13.6], at=[9.02, 0, 2.6], colour=WHITE),
            dict(box=[0.06, 1.1, 13.6], at=[-9.02, 0, 2.6], colour=WHITE),
        ],
        c="drw",
        src="UT",
        tol=0.4,
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#0e0f11",
    finish="satin black with a white line over top and ends",
    motion=dict(kind="slide", axis="y", travel_mm=u(45.0, "first to last scale line")),
    mount="push fit on the fader stem",
    maker_part=None,
    refs=[
        ut("cap on channel 1", 330, 318, 356, 336),
        rr("caps behind the knobs", 285, 40, 445, 65),
        ("DJW_LOW", "real caps"),
        ("R_FADER", "from above"),
        ("R_FRONT", "from the front"),
    ],
    build=["Body both outlines share.", "White line over the ridge and down both ends."],
    unknown=["stem opening"],
)
# section of spare part 100-7K-3215 as the MC7000 packet reads it from that maker's front view; laid on R_SEITE it runs along the real cap
PS = [
    [-10, 1.6],
    [-10, 2.85],
    [-8.32, 3.05],
    [-6.8, 3.65],
    [-5.5, 4.61],
    [-4.49, 5.85],
    [-3.86, 7.3],
    [-3.6, 8.85],
    [-3.6, 12.45],
    [-3.3, 13.35],
    [-2.6, 13.8],
]
PS += [[-y, z] for y, z in PS[::-1]]
P.part(
    "cap_pitch",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=u(16.5, "widest line", 0.4),
            d=u(20.0, "y 220.2 to 240.2"),
            h=r(13.8, "top at z 55.3"),
            color="#0e0f11",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    dims=dict(
        ridge_top_d=u(7.0, "F459 to F467: y 226.7 to 233.7"),
        lip_h=est(1.25, "z 2.85 less the gap; from the same spare part on the MC7000, confirmed by eye on R_SEITE", 0.5),
        line_w=u(1.0, "y 229.7 to 230.7"),
        foot_above_plate=r(1.6, "lower edge at z 43.1", 0.3),
    ),
    profile=dict(
        solids=[
            dict(side=PS, w=15.9),
            dict(box=[1.8, 6, 2], at=[0, 0, 0], colour="#050506"),
            dict(box=[16.0, 1.0, 0.08], at=[0, 0, 13.77], colour=WHITE),
            dict(box=[0.3, 1.0, 12.2], at=[8.08, 0, 1.6], colour=WHITE),
            dict(box=[0.3, 1.0, 12.2], at=[-8.08, 0, 1.6], colour=WHITE),
        ],
        c="drw",
        src="UT",
        tol=0.8,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#0e0f11",
    finish="satin black, white line over the ridge and down both ends",
    motion=dict(kind="slide", axis="y", travel_mm=u(100.1, "first to last scale line")),
    mount="push fit on the fader stem",
    refs=[
        ut("cap outline", 4, 218, 28, 242),
        rr("silhouette", 0, 40, 30, 58),
        ("R_SEITE", "real cap"),
        ("R_FRONT", "from the front"),
        ("HERO", "ridge and hollow flanks at an angle"),
    ],
    build=[
        "Section with a flat middle ridge and two hollow flanks, pulled along the width.",
        "White line over the ridge and down both ends.",
    ],
    unknown=["exact curve of the flanks"],
)
P.part(
    "switch_slide",
    "Input and crossfader assign switch",
    "switch",
    dict(
        w=u(13.5, "F1009: opening"),
        d=u(8.0, "F1009: opening"),
        h=photo(1.2, "R_LINK", "the small cap ends about level with the plate or just above", 0.7),
    ),
    dims=dict(
        opening_w=u(13.5, "opening"),
        opening_d=u(8.0, "opening"),
        cap_w=t(4.4, "moving cap", 0.4),
        cap_d=t(6.0, "moving cap", 0.5),
        line_w=t(1.2, "white line", 0.3),
    ),
    profile=dict(
        solids=[
            dict(box=[13.3, 7.8, 0.3], colour="#08080a"),
            dict(box=[4.4, 6.0, 1.2], r=0.3, colour="#17181a"),
            dict(box=[1.1, 4.8, 0.05], at=[0, 0, 1.2], colour=WHITE),
        ],
        c="drw",
        src="UT",
        tol=0.5,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#17181a",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="x", positions=3, travel_mm=t(4.2, "left to right place of the cap", 0.6)),
    refs=[
        ut("switch openings", 332, 66, 354, 84),
        tp_("input switches", 290, 66, 440, 80),
        ("R_LINK", "assign switch close up"),
        ("DJW_TOPMIX", "input switches"),
        ("R_FADER", "assign switches"),
    ],
    detail=["Channels 3 and 4: input PC or LINE; channels 1 and 2 have a middle place for the USB player."],
    build=["Dark slot with a small cap."],
    unknown=["depth of the slot"],
)
# jog
P.part(
    "jog_ring",
    "Light ring round the jog",
    "ring",
    dict(dia=u(167.76, "outer circle"), h=est(0.7, "the ring stands a little proud: two thin lines at its edges", 0.4)),
    dims=dict(
        inner_dia=u(152.9, "inner circle"),
        window_count=t(48, "counted by frequency at three radii", 0),
        window_inner_r=t(78.7, "inner edge"),
        window_outer_r=t(81.3, "outer edge"),
        window_w=t(6.6, "4.7 degrees", 0.4),
        first_window_deg=t(0, "a window stands exactly at the rear", 0.5),
        opening_dia=u(167.0, "ring let into the plate", 0.5),
    ),
    profile=dict(
        solids=[dict(rz=[[76.45, 0], [83.88, 0], [83.5, 0.5], [83.0, 0.7], [76.45, 0.7], [76.45, 0]], colour="#1d1e21")]
        + [
            dict(
                box=[6.6, 2.6, 0.05],
                at=[round(80 * math.sin(math.radians(7.5 * i)), 3), round(-80 * math.cos(math.radians(7.5 * i)), 3), 0.7],
                turn=7.5 * i,
                colour="#4f9dff",
                glow=1.0,
            )
            for i in range(48)
        ],
        c="photo",
        src="TOP",
        tol=0.3,
    ),
    look=dict(type="ring", style="led"),
    light=dict(colour="#3f8cff", where="48 windows; they show the playing place"),
    material="plastic",
    colour="#1d1e21",
    finish="satin dark grey, blue windows",
    refs=[
        ut("ring with windows", 30, 144, 204, 316),
        tp_("lit ring", 30, 144, 204, 316),
        ("R_JOG", "real ring: one window dark"),
        ("HERO", "at an angle"),
    ],
    build=["Flat ring with 48 windows, one every 7.5 degrees."],
)
SKIN = dict(
    rz=[[0, -1.9], [74.95, -1.9], [74.05, 0], [68.25, 12.39], [68.0, 12.7], [0, 12.7]]
)  # the side, .05 mm larger: what the inserts may fill
sc = []
for i in range(18):  # hollow, its blue floor, the lower grey arch
    a = math.radians(20 * i)
    at = lambda q, z: [round(q * math.sin(a), 3), round(-q * math.cos(a), 3), z]
    out = [round(0.905 * math.sin(a), 4), round(-0.905 * math.cos(a), 4), 0.425]
    sc += [dict(cyl=[16.4, 8], at=at(70.9, 2.82), axis=out, cut=True)]
for i in range(18):
    a = math.radians(20 * i)
    b = a + math.radians(10)
    at = lambda q, z, w: [round(q * math.sin(w), 3), round(-q * math.cos(w), 3), z]
    ax = lambda w: [round(0.905 * math.sin(w), 4), round(-0.905 * math.cos(w), 4), 0.425]
    sc += [
        dict(cyl=[16.3, 0.1], at=at(70.9, 2.82, a), axis=ax(a), colour="#2f55ff", glow=0.35),
        dict(cyl=[15.6, 0.8], at=at(72.86, -1.34, a), axis=ax(a), colour="#3b3e47", within=SKIN),
        dict(box=[1.65, 11.4, 0.3], at=at(71.0, 6.3, b), axis=ax(b), colour="#1b1d22"),
    ]
P.part(
    "jog_wheel",
    "Jog wheel",
    "jog",
    dict(
        dia=u(150.31, "foot of the side"),
        top_dia=t(136.6, "outer edge of the light rim", 0.5),
        h=photo(
            13.0,
            "R_SEITE",
            "both edges of the rim, front and rear, on the solved real photo and on HERO; 12.97 on the maker drawing of the MC7000",
            0.3,
        ),
        recess_dia=u(152.34, "well in the plate"),
    ),
    dims=dict(
        opening_dia=u(152.5, "well"),
        rim_inner_dia=u(129.8, "inner edge of the light rim"),
        rim_w=t(3.4, "light rim", 0.3),
        scallops=t(18, "counted on the unrolled top render", 0),
        scallop_w=t(15.7, "at the foot", 1),
        scallop_depth=est(1.6, "no picture shows it from the side", 0.8),
        rib_count=t(18, "between the scallops", 0),
        rib_w=t(1.65, "narrow strip between two hollows", 0.4),
    ),
    profile=dict(
        solids=[dict(rz=[[0, -2.0], [74.9, -2.0], [74.0, 0], [68.2, 12.39], [64.9, 12.39], [0, 12.39]], colour="#23252b")]
        + sc
        + [
            dict(
                rz=[[64.9, 12.0], [68.2, 12.0], [68.22, 12.4], [67.9, 12.75], [67.3, 13.0], [64.9, 13.0], [64.9, 12.0]],
                colour="#a4a7ab",
                metal=True,
            )
        ],
        c="drw",
        src="UT",
        tol=0.7,
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped",
        scallops=18,
        rim_color="#23252b",
        top_color="#141416",
        top_finish="grooved",
        led_ring=dict(dia=160, count=48, color="#3f8cff", z=0.7),
    ),
    light=dict(colour="#2f55ff", where="the clear side glows blue from below"),
    material="smoke-clear plastic side, metal rim and top (est)",
    colour="#23252b",
    finish="glossy smoke-clear side with 18 half-round finger places; light grey metal rim",
    motion=dict(kind="rotate", axis="z", endless=True, touch=True),
    refs=[
        ut("circles and finger places", 30, 144, 204, 316),
        tp_("from above", 30, 144, 204, 316),
        ("HERO", "side with finger places"),
        ("R_SEITE", "real jog"),
        ("R_FRONT", "real jogs from the front: height"),
        ("DJW_PADS", "real side"),
    ],
    build=["Revolve the side.", "Cut or emboss 18 half-round finger places with a thin rib between them.", "Light rim on top."],
    unknown=["depth of the finger places", "bearing"],
)


def wedge(r0, r1, w0, w1):
    return [[-w0 / 2, r0], [w0 / 2, r0], [w1 / 2, r1], [-w1 / 2, r1]]


P.part(
    "jog_plate",
    "Jog top plate with strobe print",
    "jog",
    dict(dia=u(129.6, "inside the rim"), h=est(0.25, "thin plate or film", 0.2)),
    dims=dict(
        inner_marks=t(48, "counted", 0),
        inner_marks_r0=t(5.5, "start"),
        inner_marks_r1=t(19.7, "end"),
        outer_marks=t(48, "counted", 0),
        outer_marks_r0=t(22.0, "start"),
        outer_marks_r1=t(30.8, "end"),
        outer_mark_w=t(1.5, "at its outer end", 0.2),
    ),
    profile=dict(
        solids=[dict(cyl=[129.6, 0.25], metal=True, colour="#1b1c1e")]
        + [
            dict(
                xy=[[round(x * math.cos(a) + q * math.sin(a), 3), round(x * math.sin(a) - q * math.cos(a), 3)] for x, q in W_],
                h=0.04,
                at=[0, 0, 0.25],
                colour="#d9dadc",
            )
            for i in range(48)
            for a in [math.radians(7.5 * i)]
            for W_ in (wedge(5.5, 19.7, 0.3, 1.0), wedge(22.0, 30.8, 0.6, 1.5))
        ],
        c="photo",
        src="TOP",
        tol=0.3,
    ),
    look=dict(type="jog_plate"),
    material="aluminium (est)",
    colour="#1b1c1e",
    finish="black, spun with fine grooves, fan highlights",
    refs=[
        tp_("print from above", 84, 197, 150, 263),
        ut("print", 84, 197, 150, 263),
        ("R_JOG", "real plate"),
        ("R_SEITE", "real plate at an angle"),
    ],
    build=["Spun black disc.", "Two rings of 48 light wedges from the centre print."],
)
# lights
P.part(
    "led_dot",
    "Small round light",
    "led",
    dict(dia=t(2.2, "white dot or lens", 0.4), h=est(0.2, "level or just proud", 0.2)),
    look=dict(type="lamp", style="round"),
    light=dict(colour="#ff2a1a", where="whole lens"),
    material="clear plastic",
    colour="#8a3a34",
    finish="satin",
    refs=[
        ut("lights beside USB 1 and USB 2", 10, 36, 30, 78),
        tp_("lit lights", 10, 36, 30, 78),
        ("R_LINK", "AUDIO and VIDEO lights"),
        ("DJW_SCREEN", "USB 1 light"),
    ],
    detail=["USB 1, USB 2, two PEAK, AUDIO, VIDEO and the centre light of each pitch fader."],
    build=["Small lens level with the plate."],
)
P.part(
    "led_arrow",
    "Takeover arrow beside the pitch fader",
    "led",
    dict(w=u(3.3, "triangle"), d=u(3.8, "triangle"), h=est(0.05, "window in the plate", 0.05)),
    profile=dict(xy=[[-1.65, 1.9], [0, -1.9], [1.65, 1.9]], c="drw", src="UT", tol=0.3),
    look=dict(type="lamp", style="triangle"),
    light=dict(colour="#ff6a1a", where="triangle"),
    material="clear window (est)",
    colour="#5a3a2a",
    finish="dark when off",
    refs=[ut("upper and lower arrow", 24, 172, 36, 288), ("HERO", "both lit orange"), ("R_KEY", "real arrow lit")],
    build=["Triangular window."],
)
P.part(
    "meter_channel",
    "Channel level meter",
    "led",
    dict(w=u(5.31, "F3826: window"), d=u(74.87, "F3826: window"), h=est(0.2, "window level with the plate", 0.2)),
    dims=dict(
        led_count=t(10, "1 red, 4 yellow, 5 green", 0),
        led_pitch=t(7.207, "spacing", 0.05),
        led_w=t(2.1, "light"),
        led_d=t(5.0, "light"),
        leds_below_window_top=est(0.1, "bars shine through a smoked window", 0.1),
    ),
    profile=dict(solids=[dict(box=[5.31, 74.87, 0.2], r=0.4, colour="#0c0d0f", alpha=0.3)], c="drw", src="UT", tol=0.3),
    look=dict(type="led_meter"),
    light=dict(colour="#58e03a", where="10 bars"),
    material="smoked window",
    colour="#0c0d0f",
    finish="gloss, bars faintly visible when off",
    refs=[
        ut("meter window", 322, 150, 332, 231),
        tp_("lit meters", 278, 150, 290, 231),
        ("R_EQ", "real meter off"),
        ("R_JOG", "real meter: red, 4 yellow, 5 green"),
    ],
    build=["Dark window with ten bars."],
)
P.part(
    "meter_master",
    "Master level meter, one row",
    "led",
    dict(w=u(5.81, "window"), d=u(53.25, "window"), h=est(0.2, "window level with the plate", 0.2)),
    dims=dict(
        led_count=t(7, "1 red, 2 yellow, 4 green", 0),
        led_pitch=t(7.207, "spacing", 0.05),
        led_w=t(2.1, "light"),
        led_d=t(5.0, "light"),
        leds_below_window_top=est(0.1, "bars shine through a smoked window", 0.1),
    ),
    profile=dict(solids=[dict(box=[5.81, 53.25, 0.2], r=0.4, colour="#0c0d0f", alpha=0.3)], c="drw", src="UT", tol=0.3),
    look=dict(type="led_meter"),
    light=dict(colour="#58e03a", where="7 bars"),
    material="smoked window",
    colour="#0c0d0f",
    finish="gloss",
    refs=[
        ut("both rows", 460, 150, 488, 212),
        tp_("lit rows", 460, 150, 488, 212),
        ("R_JOG", "real meter off"),
        ("R_LINK", "real meter"),
    ],
    build=["Dark window with seven bars."],
)
P.part(
    "usb_cover",
    "USB drive socket under a rubber cover",
    "socket",
    dict(
        w=u(10.0, "x 8.8 to 18.8"),
        d=u(22.0, "y 14.0 to 36.0"),
        h=photo(0.8, "HERO", "closed cover, slightly proud", 0.4),
        corner_r=u(1.4, "corner"),
    ),
    dims=dict(
        opening_w=u(10.0, "opening"),
        opening_d=u(22.0, "opening"),
        slot_w=est(5.0, "USB A socket standing on its side", 0.8),
        slot_d=est(13.0, "USB A socket", 0.8),
        tab_d=t(3.0, "pull tab beyond the cover", 0.6),
    ),
    profile=dict(
        solids=[
            dict(inset=[[0, 0], [0, 0.5], [0.4, 0.8]], w=9.8, d=21.8, r=1.4),
            dict(box=[5.2, 3.2, 0.7], r=0.6, at=[0, 11.8, 0]),
        ],
        c="drw",
        src="UT",
        tol=0.5,
    ),
    look=dict(type="socket", style="usb_a"),
    material="black rubber cover over a USB A socket",
    colour="#232427",
    finish="matt, USB sign in relief",
    motion=dict(kind="hinge", axis="x", note="the cover lifts at its front tab and stays on a strap"),
    standard="usb-a-receptacle",
    refs=[
        tp_("USB 1 open with a drive, USB 2 closed", 4, 4, 32, 78),
        ut("openings", 4, 10, 32, 78),
        ("R_USB", "both open with small drives"),
        ("DJW_SCREEN", "USB 1 open, USB 2 closed"),
    ],
    detail=["The socket stands upright: a drive plugs in from above."],
    build=["Rounded recess with a USB A socket; rubber lid with a pull tab."],
)
P.part(
    "xf_plate",
    "Removable crossfader plate",
    "panel",
    dict(
        w=u(104.7, "F1240"), d=u(24.6, "F1240"), h=est(0.3, "reads as let in, almost level", 0.3), corner_r=u(1.8, "corner", 0.4)
    ),
    look=dict(type="plate"),
    dims=dict(screw_spacing=t(88.6, "two screws at x 320.0 and 408.6", 0.4)),
    material="aluminium (est)",
    colour="#1a1b1d",
    finish="black, brushed like the mixer",
    refs=[ut("plate", 308, 368, 420, 400), tp_("plate", 308, 368, 420, 400), ("R_FADER", "real plate"), ("DJW_LOW", "low angle")],
    build=["Rounded plate with the slot and two hex screws."],
    unknown=["how deep it is let in"],
)
P.place("xf_plate", "xf_plate", 364.15, 384.1, 41.35)
for i, x in enumerate((320.0, 408.6)):
    P.place("screw_hex", f"screw_xf{i + 1}", t(x, "top render", 0.4), 384.2, 0.15, on_top=True, face="top")

# ==== 5. controls: places ====================================================================================================
W_, O_ = dict(color=WHITE), dict(color=ORANGE)
MIXDY = [
    (41, -0.1),
    (66, 0),
    (75, 0.1),
    (111, 0.12),
    (141, 0.35),
    (174, 0.5),
    (190, 0.2),
    (203, 0.3),
    (207, 0.65),
    (214, 0.7),
    (240, 0.9),
    (244, 1.0),
    (266, 1.04),
    (270, 1.15),
    (283, 1.2),
    (299, 1.3),
    (325, 1.25),
    (328, 1.4),
    (354, 1.44),
    (357, 1.75),
    (389, 1.84),
    (393, 2.05),
]
MICDY = [
    (42, -0.15),
    (55, -0.22),
    (75, 0.1),
    (110, 0.05),
    (140, 0),
    (144, 0.28),
    (155, 0.39),
    (174, 0.24),
    (177, 0),
    (210, 0.04),
    (240, 0.94),
    (244, 1.02),
    (284, 0.95),
    (389, 1.84),
    (393, 2.05),
]


def at_y(T, y):
    for (a, p), (b, q) in zip(T, T[1:]):
        if a <= y <= b:
            return p + (q - p) * (y - a) / (b - a)
    return T[0][1] if y < T[0][0] else T[-1][1]


def words(txt, x0, y0, x1, y1, src="UT", **kw):
    """mixer lettering was read on the maker's top render, which prints it up to 2 mm too far back; MIXDY moves it to the place in the
    maker's drawing. The straight-down photo of the real mixer (R_FADER) agrees with the drawing within 0.3 mm."""
    two = dict(size_mm=2.0, text_size=2.79) if isinstance(txt, list) else {}
    if src == "TOP" and 234 < x0 < 494:
        dy = at_y(MICDY if x1 < 277 else MIXDY, (y0 + y1) / 2)
        y0, y1, src = round(y0 + dy, 2), round(y1 + dy, 2), "UT"
    P.text(txt, [round(x0, 2), y0, round(x1, 2), y1], src, **{**W_, **two, **kw})


def tag(txt, x, y, w, h, on=None, **kw):
    more = dict(on=on) if on else {}
    P.print(
        "printed_fill",
        [round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)],
        "UT",
        color=WHITE,
        corner_r=0.6,
        **more,
    )
    k = min(0.86, 1.02 * len(txt) * 0.72 * (h * 0.6) / w) if len(txt) < 3 else (w - (1.4 if len(txt) > 4 else 2.4)) / w
    P.text(
        txt,
        [round(x - w * k / 2, 2), round(y - h * 0.3, 2), round(x + w * k / 2, 2), round(y + h * 0.3, 2)],
        "UT",
        color="#0c0c0e",
        **more,
        **kw,
    )


dots = dict(dots=11, centre_mark=True, r_mm=8.8)

for S, dx, sec, FXN, DK in (("l", 0, "deck_left", "FX 1", ("1", "3")), ("r", 493.95, "deck_right", "FX 2", ("2", "4"))):
    q = "left" if S == "l" else "right"
    F_, N_ = f"screen_{S}", f"strip_{S}"
    a = f"{sec}."
    s2 = f"screen_{q}"
    m = (lambda x: x) if S == "l" else (lambda x: 728 - x)  # outer and inner columns are mirrored
    mt = lambda txt, x0, y0, x1, y1, **kw: words(txt, *((x0, y0, x1, y1) if S == "l" else (728 - x1, y0, 728 - x0, y1)), **kw)

    def shift(txt, x0, y0, x1, y1, on=None, **kw):
        words(txt, x0 + dx, y0, x1 + dx, y1, **(dict(on=on) if on else {}), **kw)

    X = lambda v, how="drawing", tol=0.2: u(round(v, 2), how, tol)
    # housing
    P.place("screen_housing", f"housing_{q}", X(117.25 + dx), 69.9, B)
    P.place("screen_plate", f"screen_plate_{q}", X(117.13 + dx), 60.71, -1.0, on=F_)
    P.place("screen_frame", f"screen_frame_{q}", t(117.05 + dx, "top render"), t(40.0, "top render"), -1.6, on=F_)
    P.put(
        "lcd",
        f"{s2}.display",
        (t(117.15 + dx, "top render"), t(39.8, "top render")),
        s2,
        f"Screen of the {q} deck",
        on=F_,
        h_seat=-3.0,
        manual_ref="50",
        screen=dict(x=117.15 + dx, y=39.8, w=95.5, d=53.8),
    )
    names = dict(
        view=("VIEW", "UTILITY", "COLUMN", "51", "View; hold for the utility menu"),
        crates=("CRATES", None, "PLAYLISTS", "54", "Crates / playlists"),
        zoom_in=("ZOOM IN", None, "ZOOM OUT", "57", "Zoom in / out"),
        single_cont=("SINGLE /CONT", None, "LOAD LOCK", "58", "Single or continuous play / load lock"),
        time=("TIME", None, None, "59", "Time display"),
        back=("BACK/CLR", None, None, "53", "Back / clear"),
        load_prep=("LOAD PREP", None, "OPEN PREP", "55", "Load to the prepare list / open it"),
        tap=("TAP", None, "FX MODE", "63", "FX tempo tap / FX mode"),
    )
    for id, x, y, sz in KEYS:
        lab, grp, sub, ref, nm = names[id]
        red = id == "tap"
        P.put(
            f"key_round_{sz}",
            f"{s2}.{id}",
            (
                t(x + dx, "ring on the top render, minus the lean of its height"),
                t(y, "ring on the top render, minus the lean of its height", 0.4),
            ),
            s2,
            nm,
            on=F_,
            light=RED if red else BLUE,
            manual_ref=ref,
            **(dict(cap_text=lab, cap_text_box_mm=[5.8, 1.5]) if sz == "m" else dict(label=lab)),
            **(dict(sublabel=sub) if sub else {}),
        )
        # lettering of these leaning keys is given with the key (cap_text): a print can only lie level or on the face itself
    P.put(
        "knob_select",
        f"{s2}.select_load",
        (u(183.79 + dx, "F4405"), t(18.4, "ring centre", 0.4)),
        s2,
        "Select / load",
        on=F_,
        label="SELECT/LOAD",
        manual_ref="52",
    )
    P.put(
        "knob_beats",
        f"{s2}.beats",
        (u(183.79 + dx, "drawing"), t(86.5, "foot of the knob", 0.6)),
        s2,
        "FX beats",
        on=F_,
        label="BEATS",
        manual_ref="62",
    )
    for i, x in enumerate((83.6, 117.1, 150.6)):
        P.put(
            "knob_black",
            f"{s2}.fx_{i + 1}",
            (t(x + dx, "middle of the dots"), t(87.0, "middle of the dots", 0.4)),
            s2,
            f"FX {i + 1} amount",
            on=F_,
            h=photo(21.3, "REAR", "tip at z 64.5 over the face", 0.6),
            scale=dict(dots, r_mm=8.6),
            manual_ref="60",
        )
        P.put(
            "key_rect",
            f"{s2}.fx_on_{i + 1}",
            (
                u((83.8, 117.13, 150.46)[i] + dx, "drawing"),
                t(106.1, "frame on the top render, minus the lean of its height", 0.4),
            ),
            s2,
            f"FX {i + 1} on / FX select",
            on=F_,
            cap_text="ON",
            cap_text_box_mm=[5.2, 2.0],
            sublabel="FX SELECT",
            light=RED,
            manual_ref="61",
        )
        shift("MIN", x - 9.9, 95.3, x - 4.7, 97.4, F_)
        shift("MAX", x + 4.5, 95.3, x + 10.7, 97.4, F_)
        P.print("printed_line", [x + dx - 0.3, 97.2, x + dx + 0.3, 101.0], "TOP", color=ORANGE, on=F_)
        tag("FX SELECT", (83.70, 117.03, 150.36)[i] + dx, 115.28, 17.3, 2.72, F_)
    P.print("printed_line", [184.2 + dx, 98.4, 184.8 + dx, 100.6], "TOP", color=ORANGE, on=F_)
    P.print(
        "printed_path",
        [83.3 + dx, 74.2, 129.0 + dx, 77.4],
        "TOP",
        points=[[83.3 + dx, 77.4], [83.3 + dx, 75.4], [84.5 + dx, 74.2], [128.8 + dx, 74.2]],
        line_mm=0.55,
        color=ORANGE,
        on=F_,
    )
    P.print(
        "printed_path",
        [140.0 + dx, 74.2, 184.8 + dx, 77.4],
        "TOP",
        points=[[140.0 + dx, 74.2], [183.6 + dx, 74.2], [184.8 + dx, 75.4], [184.8 + dx, 77.4]],
        line_mm=0.55,
        color=ORANGE,
        on=F_,
    )
    P.text(FXN, [130.0 + dx, 72.9, 138.7 + dx, 75.4], "TOP", color=ORANGE, on=F_)
    for w in (
        ("UTILITY", 44.5, 8.7, 56.6, 10.6),
        ("CRATES", 43.5, 31.5, 56.3, 33.5),
        ("ZOOM IN", 43.0, 51.5, 57.2, 53.5),
        (["SINGLE", "/CONT"], 44.3, 76.9, 55.7, 81.5),
        ("TIME", 46.6, 99.5, 53.8, 101.4),
        ("SELECT/LOAD", 175.0, 4.6, 194.2, 6.6),
        ("BACK/CLR", 176.6, 31.4, 193.0, 33.4),
        ("LOAD PREP", 175.8, 51.5, 193.6, 53.5),
        ("BEATS", 179.3, 95.4, 190.4, 97.6),
    ):
        shift(*w, F_)
    P.print("printed_line", [42.4 + dx, 9.4, 43.8 + dx, 9.9], "UT", color=WHITE, on=F_)
    for w in (
        ("COLUMN", 50.36, 25.86, 14.64),
        ("PLAYLISTS", 50.39, 46.13, 16.6),
        ("ZOOM OUT", 50.39, 66.35, 16.6),
        ("LOAD LOCK", 50.36, 94.38, 18.19),
        ("OPEN PREP", 183.69, 66.60, 18.22),
        ("FX MODE", 183.65, 115.28, 14.67),
    ):
        tag(w[0], w[1] + dx, w[2], w[3], 2.72, F_)
    P.put(
        "needle_strip",
        f"{s2}.needle_drop",
        (u(117.2 + dx, "strip"), u(128.95, "strip")),
        s2,
        "Needle drop: touch to jump in the track",
        on=N_,
        h_seat=-0.8,
        label="NEEDLE DROP",
        manual_ref="56",
    )
    P.print(
        "printed_lines",
        [41.1 + dx, 124.6, 193.2 + dx, 133.2],
        "UT",
        on=N_,
        points=[
            [
                round(41.1 + 2.925 * i + dx, 2),
                124.6 if i in (0, 52) else 126.0,
                round(41.1 + 2.925 * i + dx, 2),
                133.2 if i in (0, 52) else 131.8,
            ]
            for i in range(53)
        ],
        line_mm=0.4,
        color="#d5d6da",
    )
    shift("NEEDLE DROP", 104.6, 141.8, 129.4, 143.9)
    # jog
    P.place("jog_ring", f"{a}jog_ring", X(117.13 + dx), 230.21, 41.5)
    P.put("jog_wheel", f"{a}jog", (X(117.13 + dx), u(230.21, "circles")), sec, "Jog wheel", manual_ref="31")
    P.place("jog_plate", f"{a}jog_plate", X(117.13 + dx), 230.21, 54.0)
    # pads and mode keys
    for i, (lab, over, sub, li, ref) in enumerate(
        (
            ("CUE", "CUE LOOP", "FLIP", BLUE, "38"),
            ("ROLL", "SAVED LOOP", None, CYAN, "39"),
            ("SLICER", "SLICER LOOP", None, "#ff3aa8", "40"),
            ("SAMPLER", "VELOCITY SAMP.", None, "#9a3cff", "41"),
        )
    ):
        x = 70.55 + 31.03 * i + dx
        P.put(
            "key_mode",
            f"{a}mode_{lab.lower()}",
            (X(x), u(323.3, "F88 to F114")),
            sec,
            f"Pad mode {lab.title()}",
            cap_text=lab,
            label=over,
            light=li,
            manual_ref=ref,
            **(dict(sublabel=sub) if sub else {}),
        )
        P.text(
            lab,
            [x - (4.5, 5.6, 7.6, 10.3)[i], 322.0, x + (4.5, 5.6, 7.6, 10.3)[i], 324.7],
            "UT",
            color=li,
            level=1.87,
            on=f"{a}mode_{lab.lower()}",
        )
        words(over, x - (8.2, 10, 10.4, 12.8)[i], 315.3, x + (8.2, 10, 10.4, 12.8)[i], 317.3)
    tag("FLIP", 70.2 + dx, 330.9, 13.4, 3.4)
    for row, y in enumerate((350.8, 381.8)):
        for col in range(4):
            P.put(
                "pad",
                f"{a}pad_{row * 4 + col + 1}",
                (t(70.7 + 31.03 * col + dx, "lit square"), t(y, "lit square")),
                sec,
                f"Pad {row * 4 + col + 1}",
                manual_ref="37",
            )
    # inner column
    P.put(
        "knob_black",
        f"{a}stop_time",
        (X(m(217.2)), u(149.74, "F6183")),
        sec,
        "Stop time",
        label="STOP TIME",
        scale=dots,
        manual_ref="32",
    )
    mt("STOP TIME", 207.7, 161.4, 226.4, 163.4)
    mt("MIN", 207.5, 158.3, 212.4, 160.1) if S == "l" else words("MIN", 728 - 226.6, 158.3, 728 - 221.7, 160.1)
    mt("MAX", 221.6, 158.3, 227.0, 160.1) if S == "l" else words("MAX", 728 - 212.8, 158.3, 728 - 207.4, 160.1)
    for id, lab, y, sub, ref, nm in (
        ("slip", "SLIP", 174.76, None, "46", "Slip"),
        ("censor", "CENSOR", 195.28, "REV.", "47", "Censor / reverse"),
        ("vinyl", "VINYL", 273.51, None, "33", "Vinyl mode of the jog"),
    ):
        P.put(
            "key_round_m",
            f"{a}{id}",
            (X(m(217.22)), u(y, "circles")),
            sec,
            nm,
            cap_text=lab,
            light=RED,
            manual_ref=ref,
            **(dict(sublabel=sub) if sub else {}),
        )
        w = dict(slip=3.4, censor=3.9, vinyl=3.8)[id]
        P.text(lab, [m(217.22) - w, y - 0.95, m(217.22) + w, y + 0.95], "UT", color="#ff5a3a", level=1.87, on=f"{a}{id}")
    tag("REV.", m(217.0), 203.8, 7.6, 3.2)
    for k, y in zip(DK, (219.95, 240.47)):
        P.put("key_deck", f"{a}deck_{k}", (X(m(217.22)), u(y, "circles")), sec, f"Deck layer {k}", cap_text=k, manual_ref="26")
        P.text(k, [m(217.22) - 0.9, y - 1.5, m(217.22) + 0.9, y + 1.5], "UT", color="#101114", level=1.82, on=f"{a}deck_{k}")
    P.print("printed_frame", [m(217.25) - 8.0, 212.1, m(217.25) + 8.0, 248.5], "UT", color=WHITE, line_mm=0.5, corner_r=1.5)
    mt("DECK", 212.2, 229.3, 221.8, 231.5)
    for j, (id, lab, sub, ref) in enumerate((("grid_adjust", "ADJUST", "SET", "48"), ("grid_slide", "SLIDE", "CLR", "49"))):
        x = (201.21, 217.18)[j] if S == "l" else (510.82, 526.79)[j]
        P.put(
            "key_round_s",
            f"{a}{id}",
            (X(x), u(305.79, "circles")),
            sec,
            f"Beat grid {lab.lower()} / {'set' if j == 0 else 'clear'}",
            label=lab,
            sublabel=sub,
            group_label="BEAT GRID",
            light=RED,
            manual_ref=ref,
        )
        words(lab, x - (5.7, 4.5)[j], 297.7, x + (5.7, 4.5)[j], 299.6)
        tag(sub, x, 312.9, (8.9, 8.2)[j], 3.2)
    xg = m(209.28)
    P.print(
        "printed_frame", [xg - 14.6, 294.3, xg + 14.6, 316.6], "UT", color=ORANGE, line_mm=0.5, corner_r=1.5, title="BEAT GRID"
    )
    P.text("BEAT GRID", [xg - 9.7, 293.3, xg + 9.7, 295.6], "UT", color=ORANGE)
    P.put(
        "key_sync",
        f"{a}sync",
        (X(m(209.19)), u(323.26, "F199")),
        sec,
        "Sync / sync off",
        cap_text="SYNC",
        sublabel="OFF",
        light=BLUE,
        manual_ref="28",
    )
    P.text("SYNC", [m(209.19) - 6, 321.9, m(209.19) + 6, 324.5], "UT", color="#4a90ff", level=1.87, on=f"{a}sync")
    tag("OFF", m(209.2), 330.7, 8.4, 3.3)
    P.put(
        "key_cue",
        f"{a}cue",
        (X(m(209.22)), u(350.53, "F1590")),
        sec,
        "Cue; with SHIFT to the start of the track",
        cap_text="CUE",
        light="#ffffff",
        manual_ref="29",
    )
    P.text("CUE", [m(209.22) - 8.0, 348.0, m(209.22) + 8.0, 353.2], "UT", color=WHITE, level=2.07, on=f"{a}cue")
    P.print("printed_fill", [m(209.2) - 4.1, 363.9, m(209.2) + 4.1, 367.3], "UT", color=WHITE, corner_r=0.6)
    P.print(
        "printed_icon",
        [m(209.2) - 1.5, 364.6, m(209.2) + 1.5, 366.6],
        "UT",
        icon="to the start",
        outlines=[
            [[m(209.2) - 1.4, 364.6], [m(209.2) - 0.9, 364.6], [m(209.2) - 0.9, 366.6], [m(209.2) - 1.4, 366.6]],
            [[m(209.2) - 0.9, 365.6], [m(209.2) + 1.5, 364.6], [m(209.2) + 1.5, 366.6]],
        ],
        color="#0c0c0e",
    )
    P.put(
        "key_play",
        f"{a}play",
        (X(m(209.23)), u(381.56, "F1615")),
        sec,
        "Play / pause; with SHIFT stutter",
        cap_icon="play_pause",
        sublabel="STUTTER",
        light=GREEN,
        manual_ref="30",
    )
    tag("STUTTER", m(209.2), 396.4, 16, 3.3)
    xp = m(209.2)
    P.print(
        "printed_icon",
        [xp - 8, 378.9, xp + 8, 384.0],
        "UT",
        icon="play and pause",
        outlines=[
            [[xp - 8, 378.9], [xp - 3.4, 381.45], [xp - 8, 384.0]],
            [[xp - 2.2, 384.0], [xp - 1.4, 384.0], [xp + 1.2, 378.9], [xp + 0.4, 378.9]],
            [[xp + 3, 378.9], [xp + 4.8, 378.9], [xp + 4.8, 384], [xp + 3, 384]],
            [[xp + 6.2, 378.9], [xp + 8, 378.9], [xp + 8, 384], [xp + 6.2, 384]],
        ],
        color=GREEN,
        level=2.07,
        on=f"{a}play",
    )
    # outer column
    P.put(
        "key_round_s",
        f"{a}key_lock",
        (X(m(16.04)), u(149.75, "F9890")),
        sec,
        "Key lock / key sync",
        cap_icon="note",
        label="KEY LOCK",
        sublabel="KEY SYNC",
        light=RED,
        manual_ref="36",
    )
    mt("KEY LOCK", 7.5, 141.2, 24.8, 143.4)
    tag("KEY SYNC", m(15.9), 157.5, 18.2, 3.1)
    P.put(
        "cap_pitch",
        f"{a}pitch",
        (X(m(16.0)), u(230.2, "middle of the scale")),
        sec,
        "Pitch fader",
        slot=dict(x=m(16.0), y0=175.2, y1=285.2, w=2.9),
        scale=dict(x0=m(16.0) - 11, x1=m(16.0) + 11, y0=180.2, y1=280.3, ticks=41, major_every=5),
        manual_ref="34",
    )
    P.print(
        "printed_lines",
        [m(16.0) - 11.0, 180.2, m(16.0) + 11.0, 280.3],
        "UT",
        points=[
            L
            for i in range(41)
            for y in [round(180.2 + 2.5025 * i, 2)]
            for e in [11.0 if i % 5 == 0 else 10.6]
            for L in (
                [round(m(16.0) - e, 2), y, round(m(16.0) - 1.3, 2), y],
                [round(m(16.0) + 1.3, 2), y, round(m(16.0) + e, 2), y],
            )
        ],
        line_mm=0.45,
        color=WHITE,
    )
    P.put("led_arrow", f"{a}pitch_up", (X(m(28.4)), u(177.1, "triangle")), sec, "Pitch takeover: move up")
    P.put("led_arrow", f"{a}pitch_down", (X(m(28.4)), u(283.4, "triangle")), sec, "Pitch takeover: move down", rot_deg=180)
    P.put("led_dot", f"{a}pitch_centre", (X(m(28.5)), u(230.2, "light")), sec, "Pitch centre light", light="#3fe04a")
    P.print("printed_line", [m(32.9) - 1.3, 176.5, m(32.9) + 1.3, 177.0], "UT", color=WHITE)
    P.print(
        "printed_lines",
        [m(32.6) - 1.35, 281.9, m(32.6) + 1.35, 284.6],
        "UT",
        points=[[m(32.6) - 1.35, 283.3, m(32.6) + 1.35, 283.3], [m(32.6), 281.95, m(32.6), 284.65]],
        line_mm=0.5,
        color=WHITE,
    )
    for j, (id, lab) in enumerate((("bend_minus", "-"), ("bend_plus", "+"))):
        x = (18.53, 34.56)[j] if S == "l" else (693.44, 709.47)[j]
        P.put(
            "key_round_s",
            f"{a}{id}",
            (X(x), u(305.79, "F4833, F4834")),
            sec,
            f"Pitch bend {'down' if j == 0 else 'up'}; with SHIFT the range",
            cap_text=lab,
            group_label="PITCH BEND",
            light=RED,
            manual_ref="35",
        )
        P.print(
            "printed_lines",
            [x - 1.3, 304.5, x + 1.3, 307.1],
            "UT",
            points=[[x - 1.3, 305.79, x + 1.3, 305.79]] + ([[x, 304.49, x, 307.09]] if j else []),
            line_mm=0.5,
            color="#ff5a3a",
            level=1.87,
            on=f"{a}{id}",
        )
    P.print("printed_frame", [m(26.56) - 14.7, 299.2, m(26.56) + 14.7, 312.6], "UT", color=ORANGE, line_mm=0.5, corner_r=6.7)
    P.text("PITCH BEND", [m(26.5) - 11.1, 295.7, m(26.5) + 11.1, 298.0], "UT", color=ORANGE)
    tag("RANGE", m(26.45), 314.8, 13.3, 3.2)
    P.put(
        "key_shift",
        f"{a}shift",
        (X(m(26.4)), u(323.15, "F4816")),
        sec,
        "Shift",
        cap_text="SHIFT",
        light="#ffffff",
        manual_ref="27",
    )
    P.text("SHIFT", [m(26.4) - 5.8, 321.9, m(26.4) + 5.8, 324.5], "UT", color="#101114", level=1.82, on=f"{a}shift")
    xl = m(26.66)
    P.print("printed_frame", [xl - 19.95, 338.0, xl + 19.95, 379.4], "UT", color=ORANGE, line_mm=0.5, corner_r=1.5, title="LOOP")
    P.text("LOOP", [xl - 5.0, 336.9, xl + 5.0, 339.3], "UT", color=ORANGE)
    P.put(
        "key_auto_loop",
        f"{a}auto_loop",
        (X(m(26.55)), u(346.82, "F63")),
        sec,
        "Auto loop / reloop",
        cap_text="AUTO LOOP",
        sublabel="RELOOP",
        light=BLUE,
        manual_ref="42",
    )
    P.text("AUTO LOOP", [m(26.55) - 9.7, 345.7, m(26.55) + 9.7, 347.9], "UT", color="#4a90ff", level=1.87, on=f"{a}auto_loop")
    tag("RELOOP", m(26.4), 353.8, 14.4, 3.2)
    for j, (id, lab, sub, y, ref, nm) in enumerate(
        (
            ("loop_half", "X1/2", "LOOP IN", 367.54, "43", "Halve the loop / loop in"),
            ("loop_double", "X2", "LOOP OUT", 367.54, "44", "Double the loop / loop out"),
            ("param_left", "arrow_left", None, 388.26, "45", "Parameter back"),
            ("param_right", "arrow_right", None, 388.26, "45", "Parameter forward"),
        )
    ):
        x = (17.04, 36.06)[j % 2] if S == "l" else (691.94, 710.96)[j % 2]
        P.put(
            "key_loop",
            f"{a}{id}",
            (X(x), u(y, "F73 to F80")),
            sec,
            nm,
            light=BLUE,
            manual_ref=ref,
            **(dict(cap_text=lab, sublabel=sub) if sub else dict(cap_icon=lab)),
        )
        if sub:
            P.text(
                lab, [x - (3.0, 1.9)[j], y - 1.1, x + (3.0, 1.9)[j], y + 1.1], "UT", color="#4a90ff", level=1.87, on=f"{a}{id}"
            )
            tag(sub, x + (-0.2, 0.1)[j], 374.6, (14.7, 17.6)[j], 3.2)
        else:
            k = -1 if j == 2 else 1
            P.print(
                "printed_icon",
                [x - 1.5, y - 1.2, x + 1.5, y + 1.2],
                "UT",
                icon=lab,
                outline=[[x + 1.4 * k, y], [x - 1.4 * k, y - 1.2], [x - 1.4 * k, y + 1.2]],
                color="#4a90ff",
                level=1.87,
                on=f"{a}{id}",
            )
    xq = m(26.4) - 26.4
    words("PARAM 1", 17.5 + xq, 393.9, 30.5 + xq, 395.9)
    tag("2", 33.6 + xq, 394.9, 3.5, 3.2)
    P.brand([m(217.2) - 4.7, 48.5, m(217.2) + 4.7, 98.8], "UT", "player software logo, turned by 90 degrees")
# USB column, left deck only
for k, y0, yl, col in (("1", 25.0, 40.3, WHITE), ("2", 59.2, 74.3, ORANGE)):
    P.put(
        "usb_cover",
        f"deck_left.usb_{k}",
        (u(13.8, "opening"), u(y0, "opening")),
        "usb",
        f"USB {k} for a drive",
        label=f"USB {k}",
        manual_ref="64",
    )
    P.put("led_dot", f"deck_left.usb_{k}_light", (u(13.6, "circle"), u(yl, "circle")), "usb", f"USB {k} light", light=RED)
    P.text(f"USB {k}", [18.1, yl - 1.0, 27.8, yl + 1.1], "UT", color=col)
    ye = 92.25 if k == "1" else 110.27
    P.put(
        "key_eject",
        f"deck_left.usb_{k}_eject",
        (u(13.8, "F9898"), u(ye, "F9898")),
        "usb",
        f"Eject USB {k}",
        label=f"USB {k} EJECT",
        manual_ref="65",
    )
    P.text(f"USB {k}", [19.8, ye - 2.0, 27.5, ye - 0.1], "UT", color=col)
    P.text("EJECT", [19.5, ye + 0.8, 28.1, ye + 2.7], "UT", color=col)


# ---- mixer ------------------------------------------------------------------------------------------------------------------
def kn(part, id, x, y, sec, name, lab, lo, hi, ly, ny, half_w, lx=None, ref=None, sc=None, lines=None):
    P.put(part, id, (u(x, "skirt circle"), u(y, "skirt circle")), sec, name, label=lab, scale=sc or dots, manual_ref=ref)
    for txt, (yy, hw) in zip(lines or [lab], [(ly + 2.8 * i, half_w) for i in range(len(lines or [lab]))]):
        words(txt, (lx or x) - hw, yy, (lx or x) + hw, yy + 2.1, "TOP")
    if lo:
        words(lo, x - 10.0, ny, x - 5.2, ny + 1.8, "TOP")
        words(hi, x + 3.9, ny, x + 9.2, ny + 1.8, "TOP")


XM = 255.01
words("MICROPHONE", 241.2, 18.7, 268.2, 21.0, "TOP")
for n, y in ((1, 0), (2, 99.09)):
    g = "mic"
    kn(
        "knob_black",
        f"mic.level_{n}",
        XM,
        32.58 + y,
        g,
        f"Mic {n} level",
        "LEVEL",
        "-∞",
        "+20",
        44.2 + y - (0.6 if n == 2 else 0),
        40.8 + y,
        5.4,
        ref="16",
    )
    kn("knob_black", f"mic.hi_{n}", XM, 65.61 + y, g, f"Mic {n} high", "HI", "-15", "+15", 76.4 + y, 73.7 + y, 1.9, ref="17")
    kn("knob_black", f"mic.low_{n}", XM, 98.65 + y, g, f"Mic {n} low", "LOW", "-15", "+15", 109.8 + y, 106.8 + y, 4.1, ref="17")
    P.put(
        "key_round_s",
        f"mic.echo_{n}",
        (u(268.77, "circles"), u(47.97 + (99.97 if n == 2 else 0), "circles")),
        g,
        f"Echo on mic {n}",
        label="ECHO",
        light=RED,
        manual_ref="18",
    )
    words("ECHO", 263.4, 54.6 + (99.3 if n == 2 else 0), 273.4, 56.8 + (99.3 if n == 2 else 0), "TOP")
    P.put(
        "led_dot",
        f"mic.peak_{n}",
        (t(268.8, "white dot"), t(26.7 + y, "white dot")),
        g,
        f"Mic {n} peak light",
        label="PEAK",
        light=RED,
    )
    words("PEAK", 265.4, 29.7 + y, 271.1, 31.4 + y, "TOP")
    for a0, a1 in ((32.7, 61.2), (69.6, 98.8)):
        P.print(
            "printed_path",
            [238.3, a0 + y, 241.5, a1 + y],
            "TOP",
            points=(
                [[241.5, a0 + y], [239.4, a0 + y], [238.3, a0 + y + 1.1], [238.3, a1 + y]]
                if a0 < 40
                else [[238.3, a0 + y], [238.3, a1 + y - 1.1], [239.4, a1 + y], [241.5, a1 + y]]
            ),
            line_mm=0.5,
            color=WHITE,
        )
    words(f"MIC {n}", 234.6, 64.6 + y - 0.5, 242.6, 66.7 + y - 0.5, "TOP")
kn("knob_black", "mic.echo_amount", XM, 231.46, "mic", "Mic echo amount", "MIC ECHO", "MIN", "MAX", 242.2, 239.2, 8.9, ref="19")
P.put(
    "key_rect",
    "mic.on",
    (u(XM, "F4702"), u(259.78, "F4702")),
    "mic",
    "Mic on; hold for talk over",
    cap_text="MIC ON",
    light=RED,
    manual_ref="20",
)
P.text("MIC ON", [XM - 6.2, 258.7, XM + 6.2, 260.9], "UT", color="#ff5a3a", level=1.87, on="mic.on")
P.print("printed_line", [254.2, 265.6, 254.7, 281.9], "R_FADER", color=WHITE)
words("TALK OVER", 246.0, 282.8, 263.3, 284.9, "TOP")
P.put(
    "key_round_s",
    "mic.talk_over",
    (u(XM, "circles"), u(292.32, "circles")),
    "mic",
    "Talk over / post",
    label="TALK OVER",
    sublabel="POST",
    light=RED,
    manual_ref="21",
)
tag("POST", 254.96, 300.38, 11.38, 3.62)
P.brand([237.6, 337.7, 272.3, 346.2], "UT", "software partner logo")
P.brand([302.8, 5.8, 424.9, 15.6], "TOP", "maker logo")
P.brand([325.7, 21.1, 402.4, 28.2], "TOP", "model lettering in the maker's own letters")
words("PROFESSIONAL STANDALONE", 246.4, 388.3, 297.9, 390.5, "TOP")
words("DJ PLAYER/CONTROLLER", 249.5, 391.9, 294.7, 394.2, "TOP")
for x, y0, y1 in ((277.25, 15.2, 363.3), (450.86, 15.2, 363.3), (320.65, 35.6, 360.0), (407.45, 35.6, 360.0)):
    P.print("printed_line", [x - (0.4 if y0 < 20 else 0.3), y0, x + (0.4 if y0 < 20 else 0.3), y1], "TOP", color=WHITE)
P.print("printed_line", [363.75, 36.3, 364.35, 243.6], "TOP", color=WHITE)
P.print("printed_line", [363.75, 250.6, 364.35, 360.0], "R_FADER", color=WHITE)
for x, ch, inp, blue in (
    (299.30, 3, "LN3", False),
    (342.70, 1, "LN1", True),
    (386.10, 2, "LN2", True),
    (429.50, 4, "LN4", False),
):
    g = f"channel_{ch}"
    c = f"{g}."
    for k, off in ((1, -8.51), (2, 8.51)):
        P.put(
            "key_round_s",
            f"{c}fx_{k}",
            (u(x + off, "circles"), u(49.0, "circles")),
            g,
            f"Send channel {ch} to FX {k}",
            cap_text=str(k),
            group_label="FX",
            light=RED,
            manual_ref="10",
        )
        P.text(str(k), [x + off - 0.7, 48.0, x + off + 0.7, 50.0], "UT", color="#ff5a3a", level=1.87, on=f"{c}fx_{k}")
    P.print("printed_frame", [x - 15.72, 42.23, x + 15.72, 55.63], "UT", color=ORANGE, line_mm=0.5, corner_r=1.5, title="FX")
    P.text("FX", [x - 2.6, 41.1, x + 2.6, 43.4], "TOP", color=ORANGE)
    P.put(
        "switch_slide",
        f"{c}input",
        (u(x + 0.1, "opening"), t(72.6, "opening", 0.4)),
        g,
        f"Input of channel {ch}",
        labels=["PC", inp] if not blue else ["PC", "USB player", inp],
        label="PC",
        side_label=inp,
        manual_ref="1",
    )
    words("PC", x - 8.6, 65.3, x - 4.2, 67.2, "TOP")
    words(inp, x + 3.4, 65.3, x + 9.3, 67.2, "TOP")
    P.print(
        "printed_dots",
        [x - 3, 66, x + 2.5, 66.6],
        "TOP",
        points=[[x - 2.6, 66.3], [x + 2.1, 66.3]] + ([[x - 0.2, 66.3]] if blue else []),
        dot_mm=0.6,
        color=WHITE,
    )
    if blue:
        P.print(
            "printed_icon",
            [x - 1.9, 61.4, x + 1.7, 65.2],
            "TOP",
            icon="player sign (partner logo zone: leave blank)",
            color=WHITE,
            note="leave blank or use a neutral drive sign",
        )
    kn("knob_grey", f"{c}level", x, 98.64, g, f"Channel {ch} level", "LEVEL", "MIN", "MAX", 110.2, 106.8, 5.5, ref="2")
    kn("knob_black", f"{c}hi", x, 131.67, g, f"Channel {ch} high", "HI", "-∞", "+10", 141.6, 139.3, 1.8, ref="4")
    kn("knob_black", f"{c}mid", x, 164.71, g, f"Channel {ch} mid", "MID", "-∞", "+10", 174.7, 172.2, 3.5, ref="4")
    kn("knob_black", f"{c}low", x, 197.74, g, f"Channel {ch} low", "LOW", "-∞", "+6", 207.6, 205.1, 4.1, ref="4")
    kn(
        "knob_filter",
        f"{c}filter",
        x,
        231.46,
        g,
        f"Channel {ch} filter",
        "FILTER",
        None,
        None,
        243.3,
        0,
        5.9,
        ref="5",
        sc=dict(arc=True, arc_r_mm=10.6),
    )
    words("LPF", x - 11.2, 240.0, x - 6.1, 242.0, "TOP")
    words("HPF", x + 5.0, 240.0, x + 10.6, 242.0, "TOP")
    P.print(
        "printed_arc",
        [x - 11.2, 220.3, x + 11.2, 240.6],
        "UT",
        centre=[x, 231.46],
        r_outer=11.15,
        arcs=[
            dict(a0=0, a1=70, w0=0.45, w1=1.1),
            dict(a0=70, a1=143, w0=1.1, w1=2.6),
            dict(a0=290, a1=360, w0=1.1, w1=0.45),
            dict(a0=217, a1=290, w0=2.6, w1=1.1),
        ],
        color=WHITE,
    )
    P.put(
        "meter_channel",
        f"{c}meter",
        (u(x - 16.6, "F3826"), u(191.1, "F3826", 0.4)),
        g,
        f"Level meter of channel {ch}",
        leds=dict(
            columns=[round(x - 16.6, 2)],
            y0=158.7,
            count=10,
            pitch=7.207,
            w=2.1,
            d=5.0,
            colors=["#ff2020", "#ffc81e", "#ffc81e", "#ffc81e", "#ffc81e", "#58e03a", "#58e03a", "#58e03a", "#58e03a", "#58e03a"],
        ),
        manual_ref="3",
    )
    P.put(
        "key_rect",
        f"{c}cue",
        (u(x, "F4711"), u(259.78, "F4711")),
        g,
        f"Cue channel {ch} in the headphones",
        cap_text="CUE",
        light=BLUE if blue else RED,
        manual_ref="6",
    )
    P.text("CUE", [x - 3.5, 258.7, x + 3.5, 260.9], "UT", color="#4a90ff" if blue else "#ff5a3a", level=1.87, on=f"{c}cue")
    P.put(
        "switch_slide",
        f"{c}assign",
        (u(x, "F1009"), u(278.6, "F1009", 0.3)),
        g,
        f"Crossfader side of channel {ch}",
        label="THRU",
        side_labels=["L", "R"],
        manual_ref="8",
    )
    words("THRU", x - 3.6, 268.4, x + 3.2, 270.2, "TOP")
    words("L", x - 6.0, 270.8, x - 4.8, 272.5, "TOP")
    words("R", x + 4.3, 270.8, x + 5.9, 272.5, "TOP")
    P.print(
        "printed_dots",
        [x - 3, 272.3, x + 3, 273.1],
        "UT",
        points=[[x - 2.7, 272.7], [x, 272.7], [x + 2.6, 272.7]],
        dot_mm=0.6,
        color=WHITE,
    )
    P.print("printed_frame", [x - 12.49, 287.63, x + 12.49, 294.75], "UT", color=WHITE, line_mm=0.55, corner_r=1.0)
    words(str(ch), x - 1.5, 289.4, x + 1.5, 293.0)
    P.put(
        "cap_fader",
        f"{c}fader",
        (u(x, "cap"), u(326.7, "cap in the middle")),
        g,
        f"Volume of channel {ch}",
        slot=dict(x=x, y0=301.0, y1=352.0, w=2.6),
        scale=dict(x0=x - 10.1, x1=x + 10, y0=303.93, y1=348.96, ticks=11),
        sublabel="FADER START",
        manual_ref="7",
    )
    P.print(
        "printed_lines",
        [x - 10.1, 303.93, x + 10.0, 348.96],
        "UT",
        points=[
            L
            for i in range(11)
            for y in [round(303.93 + 4.503 * i, 2)]
            for L in ([round(x - 10.1, 2), y, round(x - 1.3, 2), y], [round(x + 1.25, 2), y, round(x + 9.95, 2), y])
        ],
        line_mm=0.65,
        color=WHITE,
    )
    tag("FADER START", x, 358.33, 23.57, 3.62)
P.put(
    "cap_fader",
    "mixer.crossfader",
    (u(364.1, "cap in the middle"), u(384.15, "cap")),
    "crossfader",
    "Crossfader",
    orientation="horizontal",
    type="crossfader",
    slot=dict(y=384.15, x0=336.6, x1=391.8, w=2.6),
    manual_ref="9",
    z_base=41.65,
)
P.print(
    "printed_lines",
    [341.9, 373.75, 386.2, 394.65],
    "UT",
    points=[L for i in range(11) for x in [round(341.9 + 4.43 * i, 2)] for L in ([x, 373.75, x, 382.85], [x, 385.35, x, 394.65])],
    line_mm=0.65,
    color=WHITE,
    level=0.17,
)
XA = 473.70
words("MASTER", 465.2, 17.7, 481.2, 19.9, "TOP")
g = "master"
kn("knob_black", "master.master_level", XA, 32.58, g, "Master level", "LEVEL", "-∞", "+10", 44.1, 40.8, 5.5, ref="13")
kn("knob_black", "master.booth_level", XA, 65.62, g, "Booth level", "LEVEL", "-∞", "+10", 77.0, 73.6, 5.5, ref="14")
kn("knob_black", "master.booth_hi", XA, 98.64, g, "Booth high", "HI", "-15", "+15", 108.9, 106.9, 1.9, ref="15")
kn("knob_black", "master.booth_low", XA, 131.67, g, "Booth low", "LOW", "-15", "+15", 142.4, 139.6, 4.1, ref="15")
P.print("printed_frame", [457.97, 51.78, 489.33, 147.0], "UT", color=WHITE, line_mm=0.55, corner_r=1.3, title="BOOTH")
words("BOOTH", 466.2, 50.9, 480.1, 53.2, "TOP")
for k, x in (("l", 467.10), ("r", 480.31)):
    P.put(
        "meter_master",
        f"master.meter_{k}",
        (u(x, "window"), u(180.32, "window")),
        g,
        f"Master meter {k.upper()}",
        leds=dict(
            columns=[x],
            y0=158.7,
            count=7,
            pitch=7.207,
            w=2.1,
            d=5.0,
            colors=["#ff2020", "#ffc81e", "#ffc81e", "#58e03a", "#58e03a", "#58e03a", "#58e03a"],
        ),
        manual_ref="12",
    )
for i, (txt, w) in enumerate((("PEAK", 3.2), ("+10", 2.1), ("+6", 1.6), ("0", 0.8), ("-6", 1.5), ("-10", 2.1), ("-20", 2.3))):
    words(txt, 473.8 - w, round(157.8 + 7.207 * i, 2), 473.8 + w, round(159.5 + 7.207 * i, 2), "TOP")
words("L", 466.4, 207.4, 467.6, 209.3, "TOP")
words("dB", 471.8, 207.4, 475.8, 209.3, "TOP")
words("R", 479.6, 207.4, 481.3, 209.3, "TOP")
words("MASTER LEVEL", 459.3, 212.4, 488.0, 214.7, "TOP")
kn(
    "knob_black",
    "master.sampler_volume",
    XA,
    231.47,
    g,
    "Sampler volume",
    "SAMPLER VOLUME",
    "MIN",
    "MAX",
    242.2,
    239.0,
    7.3,
    ref="11",
    lines=["SAMPLER", "VOLUME"],
)
P.put(
    "key_rect",
    "master.xf_link",
    (u(XA, "drawing"), u(259.79, "drawing")),
    g,
    "Crossfader link: audio or video",
    cap_text="X-F LINK",
    light=RED,
    manual_ref="25",
)
P.text("X-F LINK", [XA - 6.9, 258.7, XA + 6.9, 260.9], "UT", color="#ff5a3a", level=1.87, on="master.xf_link")
words("AUDIO", 462.8, 265.3, 472.6, 267.3, "TOP")
words("VIDEO", 475.1, 265.3, 484.4, 267.3, "TOP")
P.put(
    "led_dot",
    "master.audio_light",
    (t(467.9, "lit dot"), t(271.9, "lit dot")),
    g,
    "Crossfader works on audio",
    label="AUDIO",
    light=RED,
)
P.put(
    "led_dot",
    "master.video_light",
    (t(480.0, "lit dot"), t(271.9, "lit dot")),
    g,
    "Crossfader works on video",
    label="VIDEO",
    light=GREEN,
)
g = "phones"
P.print("printed_frame", [457.97, 283.87, 489.33, 362.6], "UT", color=WHITE, line_mm=0.55, corner_r=1.3, title="PHONES")
words("PHONES", 465.7, 282.0, 482.2, 284.3, "TOP")
P.put(
    "key_round_s",
    "phones.split_cue",
    (u(XA, "circles"), u(292.33, "circles")),
    g,
    "Split cue",
    label="SPLIT CUE",
    light=RED,
    manual_ref="24",
)
words("SPLIT CUE", 464.8, 298.1, 482.6, 300.3, "TOP")
P.put("knob_black", "phones.mix", (u(XA, "skirt"), u(317.45, "skirt")), g, "Phones mix", label="MIX", scale=dots, manual_ref="23")
words("MIX", 470.7, 326.5, 477.0, 328.7, "TOP")
words("CUE", 464.2, 324.3, 469.2, 326.0, "TOP")
words("MASTER", 478.2, 324.3, 488.2, 326.0, "TOP")
kn("knob_black", "phones.level", XA, 346.48, g, "Phones level", "LEVEL", "MIN", "MAX", 356.0, 353.2, 5.4, ref="22")
P.brand([439.7, 383.3, 469.6, 396.2], "UT", "DVS badge of the software partner")


# ==== 6. front ===============================================================================================================
def socket(id, name, size, dims, solids, colour, finish, refs, style, std=None, light=None, **kw):
    P.part(
        id,
        name,
        kw.pop("kind", "socket"),
        size,
        dims=dims,
        profile=dict(solids=solids, c="photo", src="REAR", tol=0.4) if solids else None,
        look=dict(type=kw.pop("type", "socket"), style=style),
        material=kw.pop("material", "metal and black plastic"),
        colour=colour,
        finish=finish,
        refs=refs,
        build=kw.pop("build", ["Simple shapes from the sizes given."]),
        standard=std,
        **kw,
    )


ring = lambda ro, ri, z0, z1, **k: dict(rz=[[ri, z0], [ro, z0], [ro, z1 - 0.3], [ro - 0.3, z1], [ri, z1], [ri, z0]], **k)
hexa = lambda af: [
    [round(af / math.sqrt(3) * math.cos(math.radians(60 * i)), 3), round(af / math.sqrt(3) * math.sin(math.radians(60 * i)), 3)]
    for i in range(6)
]
socket(
    "jack_635",
    "6.35 mm jack with metal nut",
    dict(dia=r(17.9, "washer of MIC 2", 0.4), protrude=u(8.0, "nut and thread of MIC 2 behind the rear edge", 0.6)),
    dict(nut_af=r(14.6, "hex nut", 0.6), hole_dia=r(6.6, "opening", 0.3), washer_h=est(0.8, "thin washer", 0.3)),
    [
        ring(8.95, 4, 0, 0.8, colour="#8f8a72", metal=True),
        dict(xy=hexa(14.6), holes=[circle(0, 0, 7)], h=2.6, at=[0, 0, 0.8], colour="#a9a48c", metal=True),
        ring(4.6, 3.3, 0, 8.0, colour="#1b1c1e"),
    ],
    "#a9a48c",
    "nickel nut and washer, black sleeve",
    [("REAR", "MIC 2"), ("R_FRONT", "headphone jack on the front"), ("DJW_REAR3", "real MIC 2"), ("UF", "outline")],
    "jack_6_35 hex",
    "6.35 mm jack",
)
socket(
    "jack_35",
    "3.5 mm headphone jack",
    dict(dia=f(7.4, "ring", 0.3), protrude=est(1.0, "thin ring", 0.6)),
    dict(hole_dia=f(3.6, "opening", 0.3)),
    [ring(3.7, 1.8, 0, 1.0, colour="#8c8d90", metal=True)],
    "#8c8d90",
    "metal ring, black inside",
    [("UF", "ring and hole"), ("R_FRONT", "real jack"), ("VDJ_REAR", "manual")],
    "jack_3_5",
    "3.5 mm jack",
)
P.part(
    "knob_contour",
    "X FADER CONTOUR knob",
    "knob",
    dict(dia=u(10.6, "grip from above"), protrude=u(15.0, "y 404.4 to 419.4"), skirt_dia=u(16.7, "skirt from above")),
    dims=dict(
        gap=u(1.1, "wall to skirt", 0.3),
        skirt_h=u(2.8, "skirt", 0.3),
        flutes=u(12, "grooves", 1),
        pointer_w=u(1.1, "white line", 0.2),
    ),
    profile=dict(
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6, 0],
                    [6, 1.1],
                    [8.35, 1.1],
                    [8.3, 3.4],
                    [6.2, 4.4],
                    [5.3, 4.6],
                    [5.0, 13.6],
                    [4.4, 14.7],
                    [0, 15.0],
                ],
                colour="#101113",
            ),
            dict(box=[1.1, 0.5, 9.6], at=[0, -5.25, 4.6], colour=WHITE),
            dict(box=[1.1, 3.4, 0.1], at=[0, -3.2, 14.9], colour=WHITE),
        ]
        + flutes(12, 5.05, 5.2, 13.2, 0.5, "#050506"),
        c="drw",
        src="UT",
        tol=0.3,
    ),
    look=dict(type="knob", style="pointer", cap_color="#101113", body_color="#101113"),
    material="plastic",
    colour="#101113",
    finish="satin black, white line",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual range; the scale has 11 dots", 10)),
    refs=[
        ut("knob in front of the case", 460, 400, 488, 424),
        ("UF", "front view"),
        ("R_FRONT", "real knob"),
        ("HERO", "at an angle"),
    ],
    build=["Revolve, cut 12 grooves, white line."],
)
P.put(
    "jack_635",
    "front.phones_635",
    (f(254.8, "opening"), f(21.9, "opening", 0.5)),
    "front",
    "Headphones 6.35 mm",
    face="front",
    label="HEADPHONES",
    manual_ref="front 1",
)
P.put(
    "jack_35",
    "front.phones_35",
    (f(275.3, "opening"), f(21.9, "opening", 0.5)),
    "front",
    "Headphones 3.5 mm",
    face="front",
    manual_ref="front 1",
)
P.put(
    "knob_contour",
    "front.xf_contour",
    (f(473.6, "knob"), f(21.9, "knob", 0.5)),
    "front",
    "Crossfader curve",
    face="front",
    label="X FADER CONTOUR",
    manual_ref="front 2",
    scale=dict(dots=11, r_mm=9.4),
)
zf = lambda z: round(z + 9.65, 2)
P.text("HEADPHONES", [243, zf(24.2), 266.6, zf(26.3)], "UF", face="front", color=WHITE)
P.text("X FADER CONTOUR", [458.5, zf(25.1), 488.7, zf(27.2)], "UF", face="front", color=WHITE)
P.print("printed_line", [261.5, zf(12.1), 270.7, zf(12.4)], "UF", face="front", color=WHITE, dashed=True)
P.print(
    "printed_icon",
    [462.8, zf(1.6), 467.6, zf(3.8)],
    "UF",
    face="front",
    icon="slow curve: a flat X",
    color=WHITE,
    outlines=[[[462.8, zf(1.6)], [467.6, zf(3.8)]], [[462.8, zf(3.8)], [467.6, zf(1.6)]]],
    line_mm=0.4,
)
P.print(
    "printed_icon",
    [479.6, zf(1.6), 483.5, zf(3.6)],
    "UF",
    face="front",
    icon="fast curve: a square arch",
    color=WHITE,
    outline=[[480.1, zf(1.6)], [480.1, zf(3.6)], [483, zf(3.6)], [483, zf(1.6)]],
    line_mm=0.4,
)
P.brand(
    [47, 18.5, 187, 31.0],
    "UF",
    "maker logo; the zone covers the drawing, the photo and the render, which differ by up to 5 mm",
    face="front",
)
P.brand([545, 17.0, 681, 33.0], "UF", "logos of the player software and the software partner", face="front")
P.part(
    "mould_hole",
    "Small round mark in the front plate",
    "other",
    dict(dia=photo(2.9, "R_FRONT", "three small rings, 7 px", 0.5), h=est(0.1, "reads as a filled hole or a press mark", 0.1)),
    look=dict(type="mark"),
    material="as the plate",
    colour="#3c3d42",
    finish="as the plate",
    refs=[("R_FRONT", "three small rings at x 237, 366 and 495"), ("HERO", "front plate"), ("UF", "not drawn there")],
    build=["Shallow ring line."],
    unknown=["what it is for"],
)
for i, x in enumerate((236.8, 365.8, 495.0)):
    P.place(
        "mould_hole",
        f"front_mark_{i + 1}",
        photo(x, "R_FRONT", "2.387 px per mm", 1),
        403.9,
        photo(21.3, "R_FRONT", "ring", 0.8),
        face="front",
    )
for i, (x, z) in enumerate(
    ((16.8, 28.0), (112.0, 14.9), (212.1, 22.7), (313.0, 22.6), (415.0, 22.6), (515.9, 22.7), (616.0, 14.9), (711.2, 28.0))
):
    P.place(
        "screw_hex",
        f"screw_front_{i + 1}",
        photo(x, "R_FRONT+HERO", "mean of both halves and of both pictures, which differ by up to 4 mm", 2.5),
        403.9,
        photo(z, "R_FRONT+HERO", "mean of both pictures", 1.5),
        face="front",
    )

# ==== 7. rear ================================================================================================================
SHEETR = [("REAR", "straight on"), ("DJW_REAR2", "real sockets"), ("UF", "rear drawing"), ("VDJ_REAR", "manual")]
socket(
    "xlr_male",
    "XLR output, male",
    dict(dia=r(25.3, "black shell, 67 px"), protrude=u(4.8, "behind the rear edge", 0.6)),
    dict(inner_dia=r(19.5, "inner wall", 0.6), pin_dia=r(1.9, "pins", 0.4), pin_circle=r(8.0, "pins", 0.6)),
    [ring(12.65, 9.7, 0, 4.8, colour="#131316"), dict(cyl=[19.4, 0.5], colour="#0b0b0d")]
    + [dict(cyl=[1.9, 4.2], at=[x, y, 0.4], colour="#d8c98a", metal=True) for x, y in ((-3.95, 0), (3.95, 0), (0, 3.95))],
    "#131316",
    "satin black, gold pins",
    SHEETR,
    "xlr_male",
    "XLR 3 male, D size",
)
socket(
    "xlr_combo",
    "Mic 1: XLR and 6.35 mm combo socket",
    dict(dia=r(24.4, "black shell"), protrude=est(2.0, "flat round flange", 1)),
    dict(face_dia=r(17.6, "inner face", 0.6)),
    [
        ring(12.2, 8.9, 0, 2.0, colour="#131316"),
        dict(cyl=[17.7, 1.0], colour="#1a1a1d"),
        dict(cyl=[6.6, 0.3], at=[0, 0, 0.8], colour="#060607"),
        dict(box=[5.5, 2.6, 0.5], at=[0, -10.6, 1.7], colour="#050506"),
    ],
    "#131316",
    "satin black",
    [("REAR", "straight on"), ("DJW_REAR3", "real socket"), ("UF", "rear drawing"), ("VDJ_REAR", "manual")],
    "combo",
    "XLR combo",
)
for col, hexc in (("white", "#e8e8e8"), ("red", "#d0201c")):
    socket(
        f"rca_{col}",
        f"RCA socket, {col}",
        dict(dia=r(11.5, "black ring, 31 px"), protrude=u(4.2, "behind the rear edge; the metal sleeve reaches 8", 0.8)),
        dict(metal_dia=r(8.3, "metal sleeve", 0.3), hole_dia=r(3.2, "hole", 0.4)),
        [
            ring(5.75, 4.1, 0, 2.0, colour="#0f1012"),
            ring(4.15, 3.6, 0, 8.0, colour="#c9cacc", metal=True),
            ring(3.6, 1.6, 0, 7.2, colour=hexc),
        ],
        hexc,
        "nickel sleeve, coloured insert",
        SHEETR,
        f"rca_{col}",
        "RCA socket",
    )
socket(
    "usb_b",
    "USB B socket",
    dict(w=r(11.6, "metal shell, black gap round it"), hgt=r(10.7, "metal shell"), recess=est(0.3, "level with the plate", 0.3)),
    dict(opening_w=r(12.8, "opening"), opening_h=r(11.3, "opening")),
    [
        dict(box=[11.6, 10.7, 0.4], r=0.3, colour="#b9babc", metal=True),
        dict(box=[8.4, 7.6, 0.1], r=1.4, at=[0, 0, 0.4], colour="#c0581c"),
    ],
    "#b9babc",
    "metal shell; the insert is orange on the render and red on the real unit",
    SHEETR,
    "usb_b orange",
    "usb-b-receptacle",
)
socket(
    "usb_a_hub",
    "USB A socket, USB HUB TO PC",
    dict(w=r(14.6, "metal shell"), hgt=r(7.4, "metal shell"), recess=est(0.3, "level with the plate", 0.3)),
    dict(opening_w=r(15.0, "opening"), opening_h=r(7.8, "opening")),
    [
        dict(box=[14.6, 7.4, 0.4], r=0.3, colour="#b9babc", metal=True),
        dict(box=[12.6, 5.2, 0.1], at=[0, 0, 0.4], colour="#08080a"),
    ],
    "#b9babc",
    "metal shell, black inside",
    SHEETR,
    "usb_a",
    "usb-a-receptacle",
)
socket(
    "rj45",
    "LINK Ethernet socket",
    dict(w=r(16.8, "metal shell"), hgt=r(14.5, "metal shell"), recess=est(0.3, "level with the plate", 0.3)),
    dict(opening_w=r(17.1, "opening"), opening_h=r(14.7, "opening"), port_w=r(12.4, "opening for the plug", 0.5)),
    [
        dict(box=[16.8, 14.5, 0.4], r=0.3, colour="#c2b2a6", metal=True),
        dict(box=[12.4, 9.2, 0.1], at=[0, 1.6, 0.4], colour="#08080a"),
        dict(box=[6.2, 3.0, 0.1], at=[0, -4.2, 0.4], colour="#08080a"),
    ],
    "#c2b2a6",
    "metal shell",
    [("REAR", "straight on"), ("DJW_REAR3", "real socket"), ("UF", "rear drawing"), ("VDJ_REAR", "manual")],
    "rj45",
    "RJ45",
)
socket(
    "dc_jack",
    "12 V power input",
    dict(w=r(9.4, "black block"), hgt=r(11.5, "black block"), recess=est(0.2, "level with the plate", 0.3)),
    dict(hole_dia=r(6.0, "hole", 0.4), pin_dia=r(1.9, "pin", 0.4)),
    [
        dict(box=[9.4, 11.5, 0.4], r=0.3, colour="#0e0e10"),
        dict(cyl=[6.0, 0.05], at=[0, -1.0, 0.4], colour="#020203"),
        dict(cyl=[1.9, 0.3], at=[0, -1.0, 0.4], colour="#c9cacc", metal=True),
    ],
    "#0e0e10",
    "black, metal pin",
    [("REAR", "straight on"), ("DJW_REAR1", "with its plug"), ("UF", "rear drawing"), ("VDJ_REAR", "manual")],
    "dc",
    "DC jack 5.5 mm",
)
socket(
    "power_switch",
    "POWER rocker switch",
    dict(
        w=r(23.0, "outer frame"),
        hgt=r(17.7, "outer frame"),
        protrude=photo(2.5, "DJW_LETTER", "frame and rocker in front of the plate", 1),
    ),
    dict(rocker_w=r(16.3, "rocker"), rocker_h=r(14.6, "rocker")),
    [
        dict(box=[23, 17.7, 1.6], r=0.6, bevel=0.4, colour="#121214"),
        dict(box=[16.3, 14.6, 1.6], r=0.8, bevel=0.4, at=[0, 0, 0.9], axis=[0, -0.07, 0.9975], colour="#1c1c1f"),
    ],
    "#121214",
    "satin black",
    [("REAR", "straight on"), ("DJW_LETTER", "real switch"), ("DJW_REAR1", "real switch"), ("UF", "rear drawing")],
    "rocker",
    kind="switch",
    type="switch",
    material="black plastic",
    motion=dict(kind="rocker", axis="x", positions=2),
)
socket(
    "switch_rear",
    "Small slide switch on the rear",
    dict(w=r(5.8, "opening"), hgt=r(4.5, "opening"), protrude=photo(1.5, "DJW_REAR2", "small stud", 0.8)),
    dict(stud_w=r(2.6, "stud", 0.5)),
    [dict(box=[5.8, 4.5, 0.1], colour="#060607"), dict(box=[2.6, 3.6, 1.5], at=[-1.4, 0, 0], colour="#17181a")],
    "#17181a",
    "black",
    SHEETR,
    "slide",
    kind="switch",
    type="switch",
    material="black plastic",
    motion=dict(kind="slide", axis="x", positions=2, travel_mm=est(2.5, "half the opening", 0.6)),
)
socket(
    "ground_post",
    "Ground post",
    dict(dia=r(8.0, "round nut"), protrude=u(11.5, "y -11.5 on the top drawing, with a second line at -13.5", 1)),
    dict(neck_dia=est(4, "threaded pin", 1)),
    [
        ring(4.6, 1, 0, 1.0, colour="#9fa1a4", metal=True),
        dict(rz=[[0, 0], [2, 0], [2, 2.0], [4, 2.0], [4, 10.5], [3.0, 11.3], [0, 11.5]], colour="#c9cacc", metal=True),
    ],
    "#c9cacc",
    "polished metal",
    [("REAR", "straight on"), ut("from above", 228, -14, 246, 2), ("DJW_REAR3", "real post"), ("VDJ_REAR", "manual")],
    "ground",
    kind="terminal",
    type="terminal",
    material="nickel-plated metal",
)
socket(
    "cable_hook",
    "Cable hook for the power lead",
    dict(w=r(8.4, "tab"), hgt=r(17.2, "tab"), protrude=photo(9.0, "DJW_REAR2", "the hook stands out about one tab width", 2)),
    dict(tab_t=est(1.6, "bent plastic tab", 0.6)),
    [
        dict(box=[8.4, 11.4, 1.6], r=3.5, at=[0, -2.9, 0], colour="#17181a"),
        dict(box=[8.4, 1.6, 9.0], r=0.3, at=[0, 3.6, 0], colour="#17181a"),
        dict(box=[8.4, 5.6, 1.6], r=0.4, at=[0, 5.8, 7.4], colour="#17181a"),
        dict(cyl=[4.6, 1.2], at=[0, -4.8, 1.5], colour="#2a2b2e", metal=True),
    ],
    "#17181a",
    "satin black",
    [("REAR", "straight on"), ("DJW_REAR2", "real hook"), ("DJW_REAR1", "real hook with the lead"), ("UF", "rear drawing")],
    "hook",
    kind="other",
    type="hinge",
    material="black plastic, one cross screw",
)
socket(
    "lock_slot",
    "Lock slot",
    dict(w=r(4.3, "slot"), hgt=r(8.3, "slot"), recess=est(3, "usual lock slot", 1)),
    dict(corner_r=r(1.2, "corner", 0.4)),
    [dict(box=[4.3, 8.3, 0.05], r=1.2, colour="#020203")],
    "#020203",
    "hole in the plate",
    [("REAR", "straight on"), ("DJW_REAR3", "real slot"), ("UF", "rear drawing"), ("VDJ_REAR", "manual")],
    "kensington",
    "Kensington slot",
    material="opening",
)
P.part(
    "screw_cross",
    "Black cross screw on the rear",
    "screw",
    dict(dia=r(4.9, "head, 13 px"), h=u(1.8, "heads behind the rear edge", 0.4)),
    dims=dict(cross_w=r(2.6, "cross", 0.5)),
    profile=dict(
        solids=[
            dict(rz=[[0, 0], [2.45, 0], [2.4, 0.7], [1.7, 1.5], [0, 1.8]]),
            dict(box=[2.6, 0.5, 2], at=[0, 0, 1.0], cut=True),
            dict(box=[0.5, 2.6, 2], at=[0, 0, 1.0], cut=True),
        ],
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="black steel",
    colour="#1b1b1d",
    finish="black, soft gloss",
    refs=SHEETR,
    build=["Pan head with a cross."],
)
P.part(
    "screw_cross_s",
    "Small cross screw above USB B",
    "screw",
    dict(dia=r(3.2, "head, 8.5 px"), h=est(1.0, "small pan head", 0.5)),
    look=dict(type="screw"),
    material="black steel",
    colour="#1b1b1d",
    finish="black",
    refs=SHEETR,
    build=["Small pan head with a cross."],
)
R_ = lambda uu, z: (r(round(728 - uu, 2), "straight rear picture"), r(z, "straight rear picture"))


def back(part, id, uu, z, name, **kw):
    P.put(part, f"rear.{id}", R_(uu, z), "rear", name, face="rear", **kw)


back("power_switch", "power", 166.5, 15.1, "Power switch", label="POWER")
back("dc_jack", "dc", 188.3, 14.1, "Power input 12 V", label="12V DC 5A")
back("cable_hook", "cable_hook", 203.4, 25.7, "Cable hook")
back("usb_b", "usb_b", 217.3, 14.1, "USB to the computer", label="USB")
back("usb_a_hub", "usb_hub", 240.5, 12.8, "USB hub socket", label="USB HUB TO PC")
for id, uu, nm, lab in (
    ("booth_r", 278, "Booth out right", "R"),
    ("booth_l", 306, "Booth out left", "L"),
    ("master_xlr_r", 340.7, "Master out right, balanced", "R"),
    ("master_xlr_l", 368.7, "Master out left, balanced", "L"),
):
    back("xlr_male", id, uu, 21.6, nm, side_label=lab, group_label="BOOTH OUT" if "booth" in id else "MASTER OUT (BALANCED)")
    P.text(lab, [728 - uu - 10.2, 31.8, 728 - uu - 8.6, 33.7], "REAR", face="rear", color=WHITE)
    for k, (du, z) in enumerate(((-9.6, 34.3), (9.5, 8.9))):
        P.place("screw_cross", f"screw_{id}_{k + 1}", R_(uu + du, 0)[0], 0.3, r(z, "straight rear picture"), face="rear")
back("switch_rear", "stereo_mono", 392.5, 13.7, "Master stereo or mono", side_labels=["STEREO", "MONO"])
for id, uu, nm, lab in (
    ("master", 410, "Master out, unbalanced", "UNBALANCED"),
    ("line1", 435.1, "Line 1 in", "LINE1"),
    ("line2", 449.1, "Line 2 in", "LINE2"),
    ("line3", 469.7, "Line 3 / DVS in", "LINE3/DVS"),
    ("line4", 505.7, "Line 4 / DVS in", "LINE4/DVS"),
):
    back("rca_white", f"{id}_l", uu, 29.2, nm + ", left", side_label="L", group_label=lab)
    back("rca_red", f"{id}_r", uu, 15.2, nm + ", right", side_label="R", group_label=lab)
    s_ = -4.3 if id == "line2" else 5.6
    for tx, z in (("L", 34.8), ("R", 20.8)):
        P.text(tx, [728 - uu + s_ - 0.8, z - 0.9, 728 - uu + s_ + 0.8, z + 0.9], "REAR", face="rear", color=WHITE)
    w = len(lab) * 0.95
    P.text(
        lab,
        [
            728 - uu - w - (0.0 if id not in ("line3", "line4") else 7),
            5.6,
            728 - uu + w - (0.0 if id not in ("line3", "line4") else 7),
            7.6,
        ],
        "REAR",
        face="rear",
        color=WHITE,
    )
back("switch_rear", "phono_line_3", 487.0, 13.7, "Line 3: phono or line", side_labels=["PHONO", "LINE"])
back("switch_rear", "phono_line_4", 522.9, 13.7, "Line 4: phono or line", side_labels=["PHONO", "LINE"])
back("ground_post", "ground", 491.1, 33.9, "Ground for turntables")
back("jack_635", "mic2", 543.9, 15.2, "Mic 2 in", label="MIC 2")
back("xlr_combo", "mic1", 574.1, 20.1, "Mic 1 in", label="MIC 1")
back("lock_slot", "lock", 609.0, 22.8, "Lock slot")
back("rj45", "link", 655.6, 22.6, "LINK: network", label="LINK")
for i, (uu, z) in enumerate(
    ((149.2, 13.2), (257.3, 13.2), (416.9, 22.3), (442.0, 22.3), (476.8, 22.3), (512.7, 22.3), (563.9, 31.7), (583.9, 8.8))
):
    P.place("screw_cross", f"screw_rear_c{i + 1}", R_(uu, 0)[0], 0.3, r(z, "straight rear picture"), face="rear")
P.place("screw_cross_s", "screw_usb", R_(217.3, 0)[0], 0.3, r(23.2, "straight rear picture"), face="rear")
for i, (uu, z) in enumerate(((16.4, 27.7), (105.1, 12.8), (622.1, 12.9), (640.6, 20.4), (670.7, 20.4), (710.9, 27.7))):
    P.place("screw_hex", f"screw_rear_h{i + 1}", R_(uu, 0)[0], 0.3, r(z, "straight rear picture"), face="rear")
for tx, u0, u1, z0, z1 in (
    ("POWER", 160.2, 172.0, 27.2, 29.3),
    ("12V DC 5A", 179.8, 196.2, 27.2, 29.3),
    ("USB", 213.5, 220.4, 27.2, 29.3),
    ("USB HUB TO PC", 227.8, 252.2, 27.2, 29.3),
    ("BOOTH OUT", 273.2, 291.9, 35.6, 37.7),
    ("MASTER OUT", 381.6, 402.0, 35.6, 37.7),
    ("(BALANCED)", 383.2, 400.4, 32.1, 34.1),
    ("STEREO", 382.2, 391.8, 17.6, 19.2),
    ("MONO", 393.4, 401.1, 17.6, 19.2),
    ("PHONO", 477.5, 485.6, 16.4, 18.0),
    ("LINE", 487.0, 493.0, 16.4, 18.0),
    ("PHONO", 513.0, 521.4, 16.4, 18.0),
    ("LINE", 523.0, 528.6, 16.4, 18.0),
    ("MIC 2", 539.8, 548.5, 26.6, 28.8),
    ("MIC 1", 569.6, 577.7, 35.3, 37.5),
    ("LINK", 651.6, 658.7, 31.7, 33.8),
):
    P.text(tx, [728 - u1, z0, 728 - u0, z1], "REAR", face="rear", color=WHITE)
P.print(
    "printed_icon",
    [728 - 193.2, 23.6, 728 - 182.3, 26.0],
    "REAR",
    face="rear",
    icon="polarity sign: centre positive",
    color=WHITE,
)
P.print("printed_icon", [728 - 617.2, 20.2, 728 - 613.6, 25.2], "REAR", face="rear", icon="padlock", color=WHITE)
for uu, w in (
    (260.4, 0.5),
    (322.8, 0.5),
    (422.3, 0.5),
    (441.6, 0.3),
    (458.8, 0.3),
    (494.9, 0.3),
    (531.0, 0.5),
    (556.3, 0.3),
    (590.7, 0.5),
):
    P.print(
        "printed_line",
        [728 - uu - w / 2, 4.9, 728 - uu + w / 2, 37.0],
        "REAR",
        face="rear",
        color="#d5d6da" if w > 0.4 else "#8a8c90",
        dashed=True,
    )
P.brand([728 - 136.8, 21.0, 728 - 62.0, 28.2], "REAR", "model lettering", face="rear")
for uu in (62, 556):
    P.brand([728 - uu - 110.5, 46.0, 728 - uu, 55.2], "REAR", "maker logo on the rear wall of the screen housing", face="rear")

# ==== 8. ends ================================================================================================================
# read by meeting the ray of each mark with the end wall itself: right end on R_SEITE, left end on HERO; both ends agree within 3 mm
P.brand([136, 24.5, 267, 37.5], "HERO", "maker logo on the left end wall", face="left")
P.brand([136, 24.5, 267, 37.5], "R_SEITE", "maker logo on the right end wall", face="right")
for i, (y, how) in enumerate(
    (
        (40.4, "third screw on the photo of the right end"),
        (127.7, "second screw on the same photo"),
        (275.8, "275.9 on the right end, 275.7 on the left end"),
        (368.4, "seen on the left end only"),
    )
):
    for face, x in (("left", 0.1), ("right", 727.9)):
        P.place(
            "screw_hex",
            f"screw_{face}_{i + 1}",
            x,
            photo(y, "HERO" if i == 3 else "R_SEITE", how, 2.5),
            photo(26.8, "R_SEITE", "26.7 to 29.1", 2),
            face=face,
        )

# ==== 9. spare parts, proof, words ===========================================================================================
SHOP = "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-pro-mcx8000-spare-parts/"
CDN = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
for parts, number, picture, shows in (
    ("cap_fader", "100-22-2824", "370400/116272/100-22-2824__86745.1648483803.jpg", "fader cap on its own"),
    ("knob_black", "100-JC06-2634A", "362131/113432/100-JC06-2634A__13112.1550566794.jpg", "black knob on its own"),
    ("knob_grey", "100-7K-2634A", "362102/109142/knob-gain-level-denon-dj-3__23491.1544684408.jpg", "grey level knob on its own"),
    ("knob_filter", "100-7K-2633", "362101/109141/knob-filter-denon-dj-2__83510.1544684407.jpg", "grey filter knob on its own"),
    ("cap_pitch", "100-7K-3215", "362110/109144/knob-pitch-denon-dj-3__57930.1544684409.jpg", "pitch fader cap on its own"),
    (
        ["key_cue", "key_play", "key_sync"],
        "100-7K-3208",
        "380457/112069/play-pause-cue-sync-button-set-denon-mcx8000-8__20916.1544686667.jpg",
        "play, cue and sync caps as one moulding",
    ),
    ("key_play", "501-7K-2699", "362853/113437/501-7K-2699__58377.1550567213.jpg", "printed overlay of the play key"),
    (
        "key_cue",
        "501-7K-2700",
        "362854/109232/overlay-cue-button-denon-dj-1__66898.1544684490.jpg",
        "printed overlay of the cue key",
    ),
    ("key_rect", "100-7KC-2909", "362117/109145/button-small-cue-denon-dj-1__32175.1544684410.jpg", "small cue key"),
    ("key_round_s", "100-7KB-2910", "362115/117153/100-7KB-2910__96381.1697722175.png", "pitch plus key"),
):
    P.spare(parts, number, CDN + picture, SHOP, shows)
P.gaps = [
    "Bottom: no picture of the underside was found (looked for pictures on the maker's page, bonedo, DJWORX, Serato, DJ TechTools, VirtualDJ, Home DJ Studio, Mixdown, Audiofanzine, Marktplaats and in web searches; a search for a used unit in second-hand shops found none; eBay and Reverb pages were not opened). Depth and shape of the feet, the length of the belly, vents and bottom screws are estimates or unknown.",
    "Left and right end: only at an angle, never straight on. Lettering and screws there are good to about 2 to 3 mm.",
    "Inside: only the mixer circuit board of the parts shop; no picture of the opened unit.",
    "Front straight on: one real photo with lens distortion; it differs from the solved render by up to 4 mm, so the front screws are means, good to about 2.5 mm.",
    "Step of the grey front and rear plates behind the black edge, thickness of all sheets, depth of the finger places of the jog and the curve of the pitch cap's flanks are estimates.",
    "The drawing and the top render place the keys of the screen face up to 0.8 mm apart; the render was used.",
    "The top render prints the lettering, fader scales and frames of the front half of the mixer 1 to 2 mm too far back; the drawing was used, a straight-down photo of the real mixer confirms it within 0.3 mm.",
    "The drawing prints the rear and front plate 5 mm wider than they are (728 instead of 723); the maker's straight rear picture was used for both plates.",
    "Shops that refused (Thomann, Musicstore, Guitar Center, B&H, zZounds) were left alone; their pictures were not seen.",
]
P.brief = dict(
    summary="Wide, flat black 4-channel player and controller: two decks with jogs and pads, a brushed mixer in the middle, and at the rear of each deck a raised gloss screen face that leans 10 degrees and dives into the top at its front, where a needle strip rises back to the deck level.",
    start_from="denon-dj-prime-go for the leaning face with screen and keys, pioneer-dj-ddj-sb3 for decks and mixer layout. The MC7000 packet has the same knobs, pitch cap and jog side (same spare part numbers): their sections were taken from its drawings where two pictures of this unit confirm them.",
    new_shapes=[
        "screen_housing: leaning face, sunk front and counter slope with the needle strip",
        "jog_wheel: smoke-clear side with 18 half-round finger places",
        "case_shell with sloped lower ends and a belly",
        "cap_pitch: middle ridge with hollow flanks",
    ],
)
P.play = [
    "PLAY/PAUSE starts and stops the deck; with SHIFT it stutters.",
    "CUE sets and returns to the cue point; with SHIFT it goes to the start.",
    "The jog scratches in VINYL mode and bends the pitch otherwise; its 48 blue lights turn with the track.",
    "Touching the NEEDLE DROP strip jumps to that place in the track.",
    "Pads do cue, roll, slicer or sampler, chosen by the four mode keys.",
    "Turn SELECT/LOAD to browse, press it to load.",
    "DECK 1/3 and 2/4 switch the layer of a deck.",
    "Each channel can go to FX 1 and FX 2; the knobs under the screen set the effect.",
]
P.flat_file("TOP", "work/flat.json", "the layout laid over the maker's straight top render")
P.camera_file("HERO", "work/cam-hero.json")
P.camera_file("R_SEITE", "work/cam-seite.json")
P.camera_file("R_DARK", "work/cam-dark.json")
P.camera_file("R_TEASER", "work/cam-teaser.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
