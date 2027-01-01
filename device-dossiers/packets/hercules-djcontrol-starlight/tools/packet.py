"""DJControl Starlight packet.  Run:  MEASURE_KIT=<kit folder> python3 -I tools/packet.py [out folder]   (needs the private raw folder; see sources.json)

No CAD, dimension sheet or line drawing of this unit is public, so pictures do the work:
  1. Eight test photos of one real unit (bonedo) were solved together: one camera each and one common set of printed marks on the top face.
     The scale is the published 340 x 100 mm; knob scales and jog rings were held to true circles.
  2. x and y of the printing come from that solution. Heights and outlines of raised pieces: the outlines first measured on the sister unit
     DJControl Mix were laid over the photos of the Starlight; they were kept where they fit and measured anew where they did not
     (crossfader cap, base, ports, jog print, all printing).
  3. A photo of another used unit (D9F) was kept out of the solution and used as the test: its printed marks fall within 0.15 mm (median, each axis).
Levels: z counts from the desk, h from the top face.
Order of this file: 1 sources, 2 body, 3 where everything stands, 4 shapes, 5 pieces, 6 places, 7 printing, 8 proof and words."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "hercules-djcontrol-starlight"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ==== 1. SOURCES ============================================================================================================
P.source(
    "PS",
    "manual/2911702_R_D001.pdf",
    page=1,
    title="Maker product sheet: 340 x 49 x 100 mm (W x H x D), 0.5 kg, sockets, sound, modes of the base light",
)
P.source(
    "PS2",
    "manual/34105-DJStarterKitDatasheet.pdf",
    page=1,
    title="Maker data sheet of the DJ Starter Kit with the Starlight: 340 x 49 x 100 mm, 0.50 kg",
)
P.source(
    "BON",
    url="https://www.bonedo.de/artikel/hercules-djcontrol-starlight-test",
    kind="page",
    title="bonedo test: 34 x 10 cm, just under 500 g, what each part does, 14 photos of a real unit",
)
P.source(
    "MX",
    url="https://manual.mixxx.org/2.3/en/hardware/controllers/hercules_djcontrol_starlight",
    kind="page",
    title="Mixxx manual: list of the controls and what they send",
)
P.source(
    "VDJ",
    url="https://virtualdj.com/manuals/hardware/hercules/starlight/controls.html",
    kind="page",
    title="VirtualDJ manual: controls and light modes of the base",
)
P.source(
    "SER",
    url="https://serato.com/dj/hardware/hercules-djcontrol-starlight",
    kind="page",
    title="Partner page with five maker pictures",
)
P.source(
    "MIX",
    url="https://www.thomannmusic.com/hercules_djcontrol_mix.htm",
    kind="page",
    title="Sister unit DJControl Mix (same mould for case, keys, knobs, jogs): where the outlines were first measured, see packet hercules-djcontrol-mix",
)
for k, f, t in (
    ("B00", "bonedo_00_Hercules_DJControl_Starlight_Test.jpg", "bonedo photo, lit unit from the front above"),
    ("B03", "bonedo_03_Hercules_DJControl_Starlight.jpg", "bonedo photo, what is in the box"),
    ("B04", "bonedo_04_Hercules_DJControl_Starlight.jpg", "bonedo photo, unlit unit from the front above"),
    ("B05", "bonedo_05_Hercules_DJControl_Starlight.jpg", "bonedo photo, left end"),
    ("B06", "bonedo_06_Hercules_DJControl_Starlight.jpg", "bonedo photo, right end"),
    ("B09", "bonedo_09_Hercules_DJControl_Starlight.jpg", "bonedo close-up, right jog wheel and tempo cap"),
    ("B11", "bonedo_11_Hercules_DJControl_Starlight.jpg", "bonedo close-up, mixer, base lit red"),
    ("B12", "bonedo_12_Hercules_DJControl_Starlight.jpg", "bonedo close-up, mixer, base lit blue"),
    ("B13", "bonedo_13_Hercules_DJControl_Starlight.jpg", "bonedo close-up, left deck"),
    ("D9F", "marktplaats_d9fc3405-ae38-4e73-aa00-400b31310df0.jpg", "Photo of another used unit straight from above"),
    (
        "UND",
        "marktplaats_a5669c7a-4032-4db1-b3d6-408bb100e1ca.jpg",
        "Photo of a third used unit, underside straight on: feet, screws, ribs, labels, lights and board behind the clear base",
    ),
    ("USB", "marktplaats_33a56929-9ded-49f6-8e35-cda841e4a964.jpg", "Photo of a used unit from the front with its USB cable"),
    ("OUT", "nitrocdn_Output.jpg", "Maker picture, left end straight on, base lit blue, cable plugged in"),
    ("DJK", "djkit_DJControlStarlight_Main1.jpg", "Maker picture 2,000 px from the front left, base lit blue"),
    ("TDR", "sera_hercules-dj-control-starlight-top-down-right-xl.jpg", "Maker picture 1,800 px from the front left"),
    ("REAR", "sera_hercules-dj-control-starlight-reverse-xl.jpg", "Maker picture from the rear, base lit blue"),
    ("FRONT", "sera_hercules-dj-control-starlight-front-xl.jpg", "Maker picture from the front, base lit green"),
    ("FLAT", "flixcart_-original-imahj23ywfv3e5y9.jpg", "Maker picture 2,000 px straight from above (early artwork)"),
):
    P.source(k, f, title=t)

ALL = "B00+B04+B13+B05+B06+B11+B12+B09"  # the pictures that were solved together
TOPS = "B00+B04+B13"  # the three that show most pieces
UNLIT = "B04+D9F"  # no glow

# reference with the part of the picture that shows the place (crop in px, worked out with the solved camera of that picture)
CAMERAS = ("B00", "B04", "B13", "B05", "B06", "B11", "B12", "B09", "D9F", "DJK", "TDR")
CAM = {k: json.load(open(f"{RAW}/work/cam-{k}.json")) for k in CAMERAS}


def px(key, x, y, h=0.0):
    c = CAM[key]
    v = [x - 169.75 - c["camera_position_mm"][0], 49.1 - y - c["camera_position_mm"][1], 25.25 + h - c["camera_position_mm"][2]]
    a, b, z = (sum(r[i] * v[i] for i in range(3)) for r in c["rotation"])
    return c["focal_px"] * a / z + c["centre_px"][0], c["focal_px"] * b / z + c["centre_px"][1]


def see(key, shows, x, y, r, h0=0.0, h1=0.0):
    q = [px(key, x + u, y + v, h) for u in (-r, r) for v in (-r, r) for h in (h0, h1)]
    w, d = CAM[key]["frame"]
    return (
        key,
        shows,
        [max(0, min(a for a, _ in q)), max(0, min(b for _, b in q)), min(w, max(a for a, _ in q)), min(d, max(b for _, b in q))],
    )


SAME = "same mould as the DJControl Mix; its outline laid over the photos of this unit fits"


def same(v, src, tol, how=""):
    """a size first measured on the Mix and confirmed by laying it over photos of the Starlight"""
    return photo(v, src, SAME + ("; " + how if how else ""), tol)


# ==== 2. BODY ===============================================================================================================
W = photo(339.5, "B00+B04+B05+B06", "top face, edge to edge; the walls lean out to 340 at the base", 0.4)
D = photo(
    98.2, "B00+B04+B05+B06", "top face, edge to edge, 97.95 to 98.4 in four photos; the walls lean out to 100 at the base", 0.3
)
H = photo(25.25, "OUT+B04+B05", "desk to top face: seam 20.2 below the top on three pictures plus the base and the feet", 0.4)
FOOT = photo(1.85, "OUT+B05+B06", "desk to the lower edge of the clear base", 0.3)
SEAM = photo(5.05, "OUT+B04+B05+B06", "line between the black shell and the clear base: 20.1 to 20.6 below the top face", 0.3)
RIM_W, RIM_D = pub(340, "PS", "the widest edge of the case: the rim of the clear base"), pub(
    100, "PS", "the widest edge of the case: the rim of the clear base"
)
CX, CY = 169.75, 49.1  # middle of the case
STEP = photo(2.85, "B04+UND", "the middle of the front stands back by this much", 0.2)
KNOB_TOP = same(19.0, "B11+B12+B13+B00", 0.3, "top of the white rib above the top face")
MILK, INK, WHITE, BLACK_TOP, CLEAR = "#9a9fa8", "#1b1a20", "#f2f2f4", "#222224", "#cdd6de"
LIT_BASE = "#1f7dff"


def corners(w, d, rl, rr, fr, fl, n=6):
    """rounded outline seen from above: x right, y toward the player, 0,0 = its middle; radii rear-left, rear-right, front-right, front-left"""
    L = []
    for x, y, r, a in (
        (-w / 2 + rl, -d / 2 + rl, rl, 180),
        (w / 2 - rr, -d / 2 + rr, rr, 270),
        (w / 2 - fr, d / 2 - fr, fr, 0),
        (-w / 2 + fl, d / 2 - fl, fl, 90),
    ):
        L += [
            [round(x + r * math.cos(math.radians(a + 90 * i / n)), 2), round(y + r * math.sin(math.radians(a + 90 * i / n)), 2)]
            for i in range(n + 1)
        ]
    return L


# the front edge steps back in a soft S on both sides of the middle: mm along the edge from the middle of the S (82.05 from the middle of the case), share of the step
S_CURVE = ((-9, 0), (-7, 0.09), (-5, 0.20), (-3, 0.33), (0, 0.50), (3, 0.67), (5, 0.80), (7, 0.91), (9, 1))


def case_outline(w, d, r):
    """the case from above, with the step in its front edge"""
    L = corners(w, d, r, r, r, r, 12)
    ramp = [[-82.05 + s, d / 2 - float(STEP) * f] for s, f in S_CURVE]  # left ramp, from the end toward the middle
    front = [[-x, y] for x, y in ramp] + ramp[::-1]
    return L[:39] + [[round(x, 2), round(y, 2)] for x, y in front] + L[39:]


P.identity = dict(
    brand="Hercules",
    model="DJControl Starlight",
    maker="Guillemot Corporation",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2018, "BON", "tested on 22 October 2018; the product sheet carries the year 2018 too", 0),
    status="sold since 2018",
    naming='Show as "in the style of a small 2-channel controller with a lit base"; never as the maker\'s product.',
    product_no="4780884",
    colours=["black with a clear base (the only colour found)"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=same(9.6, "B04+B13+UND", 0.4, "at the top face; 9.8 at the rim"),
    published=dict(
        width_mm=pub(340, "PS"),
        depth_mm=pub(100, "PS"),
        height_mm=pub(49, "PS", "no part of the unit reaches this height, see gaps"),
        weight_kg=pub(0.5, "PS"),
    ),
    measured=dict(
        rim_width_mm=RIM_W,
        rim_depth_mm=RIM_D,
        rim_above_desk_mm=same(4.65, "OUT+B05", 0.3, "the widest line, just under the seam"),
        seam_above_desk_mm=SEAM,
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=photo(
            44.25, "B11+B12+B13+B00", "desk to the top of the white rib on the knobs; their flat black top is at 43.6", 0.5
        ),
        front_step_back_mm=STEP,
        front_and_rear_wall_lean_deg=same(2.3, "OUT+B04", 0.5, "the walls lean out toward the desk"),
        end_wall_lean_deg=same(0.7, "B05+B06+B00", 0.5, "the walls lean out toward the desk"),
        top_edge_round_mm=same(1.0, "OUT+B05", 0.3, "soft edge all round the top face"),
        rim_corner_radius_mm=same(9.8, "UND+B05", 0.5),
    ),
    feet=dict(
        count=4,
        diameter_mm=10.1,
        centres_mm=[[5.75, 10.5], [333.75, 10.5], [5.75, 87.7], [333.75, 87.7]],
        note="clear collar 1.0 high and 11.7 wide, below it the black rubber",
    ),
    engine=dict(
        body_color="#1e1e20",
        face_color="#1e1e20",
        top_color=BLACK_TOP,
        legend_color=WHITE,
        legend_dim_color=WHITE,
        top_roughness=0.55,
        top_metalness=0.0,
        body_roughness=0.5,
        edge_round_mm=1.0,
    ),
    two_tone=dict(
        z_below_mm=5.05,
        color=CLEAR,
        note="everything under the seam is the clear base with coloured light behind it; tabs of it reach up into the black end walls",
    ),
    plan_outline=dict(
        top_face=case_outline(339.5, 98.2, 9.6),
        rim=case_outline(340, 100, 9.8),
        note="x right, y toward the player, 0,0 = middle of the case; the front edge steps back 2.85 mm between x 97 and 242.5",
    ),
)
P.materials = [
    dict(part="top cover", material="ABS (est)", finish="satin black with a very fine grain", color=BLACK_TOP, src="B13"),
    dict(
        part="base",
        material="clear plastic, polycarbonate or acrylic (est), underside milky",
        finish="edge clear and glossy, flat underside frosted",
        color=CLEAR,
        src="UND",
    ),
    dict(part="key caps", material="milky translucent plastic with a black printed top", finish="satin", color=MILK, src="B04"),
]
P.specs = dict(
    power="mini-USB, DC 5 V 0.5 A (type label)",
    weight_kg=0.5,
    audio="built-in, 24 bit / 44.1 kHz, 4 channels out",
    outputs="3.5 mm stereo jack for speakers (left end), 3.5 mm stereo jack for headphones (right end)",
    jog="touch-sensitive top",
    pads="4 per deck, 4 modes",
    software="Serato DJ Lite",
    base_light="4 RGB lights",
)
P.io = [
    dict(panel="left", what="mini-USB type B, 5 contacts", count=1),
    dict(panel="left", what="3.5 mm stereo jack, master out", count=1),
    dict(panel="right", what="3.5 mm stereo jack, headphones", count=1),
]

P.check("width of the case on photo B00, scale taken from its depth and the knob scales", 339.5, 340, "PS", 0.5)
P.check("depth of the case at the rim on photo B05 (top face 98.2 plus the lean of both walls)", 99.7, 100, "PS", 0.6)
P.check(
    "hole of the jack on three pictures of both ends against the plug size in the product sheet (the hole has to be a little wider)",
    3.7,
    3.5,
    "PS",
    8,
)
P.check(
    "overall height, desk to the highest point of the knobs (the published figure is not reached by any part, see gaps)",
    44.25,
    49,
    "PS",
    1,
)

# ==== 3. WHERE EVERYTHING STANDS (mm on the top face: x from the left edge, y from the rear edge) ===========================
# id, name, jog x, tempo slot x, pad columns x, transport keys x, y of the tempo cap, turning of the jog and of its print as on photo B00, first scale mark, zero mark
DECKS = (
    ("deck_left", "deck 1", 54.4, 14.4, (101.2, 125.15), (20.45, 44.3, 68.05), 39.7, 1.05, 197.0, 17.0, 35.4),
    ("deck_right", "deck 2", 285.1, 325.1, (214.3, 238.3), (271.35, 295.3, 319.25), 46.1, 13.7, 90.7, 16.7, 35.1),
)
JOG_Y, KEY_Y, MODE_Y, PAD_Y = 41.1, 87.0, 38.65, (56.15, 80.05)
# knob: place of the body; its printed scale sits 0.45 further to the front
KNOBS = (
    ("master", 125.3, 16.5, "MASTER", "Master volume", "12", 3),
    ("phones", 214.1, 16.5, "HEADPHONES", "Headphones volume", "13", 3),
    ("volume_1", 154.9, 26.45, "VOLUME", "Volume, deck 1", "11", 0),
    ("volume_2", 184.5, 26.45, "VOLUME", "Volume, deck 2", "11", 0),
    ("filter_1", 154.9, 51.55, "BASS / FILTER", "Bass or filter, deck 1", "10", 0),
    ("filter_2", 184.5, 51.55, "BASS / FILTER", "Bass or filter, deck 2", "10", 0),
)
SCALE = {
    "master": (125.26, 16.9),
    "phones": (214.05, 16.8),
    "volume_1": (154.88, 26.85),
    "volume_2": (184.5, 26.8),
    "filter_1": (154.92, 51.9),
    "filter_2": (184.55, 51.8),
}
# keys: size at the cover, size of the black print, which end is half round
KEY_SIZE = dict(
    pad=(19.8, 19.8, 17.85, 17.75, None),
    key_mode=(19.75, 6.75, 17.75, 4.85, None),
    key_sync=(19.7, 10.8, 17.7, 8.75, "left"),
    key_cue=(19.7, 10.8, 17.7, 8.75, None),
    key_play=(19.7, 10.8, 17.7, 8.75, "right"),
    key_phones_1=(17.6, 8.25, 15.7, 6.3, "left"),
    key_right_round=(17.6, 8.25, 15.7, 6.3, "right"),
    key_shift=(17.6, 8.25, 16.4, 7.05, "left"),
)
KEYS = {
    "mixer.phones_1": ("key_phones_1", 102.3, 9.95),
    "mixer.shift": ("key_shift", 102.25, 23.15),
    "mixer.phones_2": ("key_right_round", 237.1, 9.95),
    "mixer.vinyl": ("key_right_round", 237.1, 23.1),
}
for k, _, _, _, cols, keys, *_ in DECKS:
    KEYS.update(
        {
            f"{k}.sync": ("key_sync", keys[0], KEY_Y),
            f"{k}.cue": ("key_cue", keys[1], KEY_Y),
            f"{k}.play": ("key_play", keys[2], KEY_Y),
            f"{k}.mode_hotcue": ("key_mode", cols[0], MODE_Y),
            f"{k}.mode_loop": ("key_mode", cols[1], MODE_Y),
        }
    )
    KEYS.update({f"{k}.pad_{n + 1}": ("pad", cols[n % 2], PAD_Y[n // 2]) for n in range(4)})
ROUND_KEY = (169.7, 9.35)
TEMPO_SLOT, XF_SLOT = dict(y0=13.9, y1=56.65, w=2.35), dict(y=79.6, x0=148.4, x1=191.1, w=2.35)
SCREWS = ((86.45, 10.55), (157.65, 10.55), (253.05, 10.55), (83.5, 87.85), (169.75, 87.85), (255.85, 87.85))
USB_Y, USB_Z = 19.4, 8.95  # middle of the port on the left end
JACK_Y, JACK_Z = 71.6, 17.15  # middle of the jacks on both ends
TAB_USB, TAB_JACK = (19.35, 6.45), (71.6, 11.05)  # middle of the clear tabs on the ends
LEDS = ((46.3, 54.8), (129.8, 54.5), (210.7, 54.5), (292.6, 55.3))


# ==== 4. SHAPES: helpers that write the words of SHAPES.md. Every solid counts from the middle and the base of its piece =======
def ends(d, half, r):
    """corner radii rear-left, rear-right, front-right, front-left; half = 'left' or 'right': that end is half round"""
    a, b = (d / 2 if half == "left" else r), (d / 2 if half == "right" else r)
    return [round(v, 2) for v in (a, b, b, a)]


def block(w, d, steps, half=None, r=0.6, **look):
    """rounded block whose sides move in by [inset, height]; with a half-round end it is a longer pill, kept only inside the plain block"""
    plain_block = dict(inset=steps, w=w, d=d, r=r)
    if not half:
        return dict(plain_block, **look)
    return dict(
        inset=steps,
        w=w + d,
        d=d,
        r=round(d / 2, 3),
        at=[round(d / 2 if half == "left" else -d / 2, 3), 0, 0],
        within=plain_block,
        **look,
    )


def seat(o, e, n):
    """place of a solid on a slanted face: o = a point of the face, e = the direction it is pulled along, n = the way out of the face"""
    unit = lambda v: [q / math.hypot(*v) for q in v]
    cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    n = unit(n)
    up = unit([-n[2] * n[0], -n[2] * n[1], 1 - n[2] ** 2])
    turn = math.degrees(math.atan2(sum(a * b for a, b in zip(e, cross(n, up))), sum(a * b for a, b in zip(e, up))))
    return dict(at=[round(v, 3) for v in o], axis=[round(v, 5) for v in n], turn=round(turn, 2))


def on_wheel(deg, r, h):
    return [r * math.sin(math.radians(deg)), -r * math.cos(math.radians(deg)), h]  # degrees clockwise from the rear


def cuts_round(count, tip, end, side, pts, d):
    """the same slanted cut, count times round a wheel: pts pulled along the line tip to end; side = a third point (deg, r, h) of its flat flank"""
    L = []
    for k in range(count):
        a, b, c = (on_wheel(q[0] + 360 * k / count, q[1], q[2]) for q in (tip, end, side))
        u, v = [q - p for p, q in zip(a, b)], [q - p for p, q in zip(a, c)]
        n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
        if n[0] * a[0] + n[1] * a[1] < 0:
            n = [-q for q in n]
        L.append(dict(pts=pts, d=d, cut=True, **seat([(p + q) / 2 for p, q in zip(a, b)], u, n)))
    return L


def step_cut(height, inset, lean):
    """takes the middle of the front edge away: the S curve, pulled up along a wall that leans by so many degrees and passes this height"""
    c = math.cos(math.radians(lean))
    ramp = [[-93.35, 3.2 * c]] + [[-82.05 + s, round(float(STEP) * (1 - f) * c, 3)] for s, f in S_CURVE]
    return dict(
        pts=ramp + [[-x, z] for x, z in ramp[::-1]] + [[93.35, 14], [-93.35, 14]],
        d=60,
        at=[0, round(49.78 - float(STEP) - inset, 3), height],
        axis=[0, round(c, 5), round(math.sin(math.radians(lean)), 5)],
        cut=True,
    )


mirror = lambda L: [[-a, b] for a, b in L[::-1]] + [list(q) for q in L]  # half outline (from the top down) to a whole one

# ==== 5. PIECES =============================================================================================================
# ---- the case: black shell on a clear base with light behind it -------------------------------------------------------------
TRAY = case_outline(340, 100, 9.8)
RIB_Y, RIB_X = (10.5, 34.4, 64.5, 88.0), (84.6, 169.5, 255.1)  # ribs on the floor of the base
BASE = [dict(xy=TRAY, h=3.2, round=0.35), dict(xy=case_outline(334.6, 94.6, 7.2), h=6, at=[0, 0, 1.5], cut=True)]
BASE += [dict(box=[333.0, 0.8, 1.0], at=[0, round(y - CY, 2), 1.4]) for y in RIB_Y] + [
    dict(box=[0.8, 90.0 if x != 169.5 else 88.0, 1.0], at=[round(x - CX, 2), 0 if x != 169.5 else -1.0, 1.4]) for x in RIB_X
]
BASE += [dict(cyl=[7.6, 5.0], at=[round(x - CX, 2), round(y - CY, 2), 1.4]) for x, y in SCREWS] + [
    dict(cyl=[5.75, 9], at=[round(x - CX, 2), round(y - CY, 2), -1], cut=True) for x, y in SCREWS
]
LOOK_BASE = dict(colour=LIT_BASE, glow=0.4, alpha=0.45)
P.part(
    "bottom_case",
    "Clear base with the light behind it",
    "chassis",
    dict(w=RIM_W, d=RIM_D, h=SEAM - FOOT),
    dims=dict(
        corner_r=same(9.8, "UND+B05", 0.5, "at the rim"),
        widest_line_above_desk=same(4.65, "OUT+B05", 0.3),
        lower_edge_r=same(0.7, "OUT", 0.3, "soft lower edge"),
        front_step_back=STEP,
        screw_hole_dia=photo(5.75, "UND", "six round holes, each with a clear ring round it", 0.4),
        screw_post_dia=photo(7.6, "UND", "clear ring round the hole", 0.6),
        wall=photo(2.7, "UND", "outer edge to the inner line seen through the base", 0.6),
        floor=est(1.5, "thickness of the flat underside; not visible", 0.5),
        rib_w=photo(0.8, "UND", "fine lines", 0.3),
        rib_h=est(1.0, "they do not show from the side", 0.7),
        ribs_along_y=list(RIB_Y),
        ribs_across_x=list(RIB_X),
    ),
    profile=dict(
        kind="solids",
        base="1.85 above the desk",
        what="the outline seen from above with a soft edge, hollow from above, with four long and three cross ribs on its floor and six screw posts",
        solids=[dict(q, **(LOOK_BASE if not q.get("cut") else {})) for q in BASE],
        section=[
            [-49.3, 1.85],
            [-49.8, 2.1],
            [-50, 2.6],
            [-50, 4.65],
            [-49.8, 5.05],
            [49.8, 5.05],
            [50, 4.65],
            [50, 2.6],
            [49.8, 2.1],
            [49.3, 1.85],
        ],
        section_is="cut across the depth: y from the middle, z above the desk",
        c="photo",
        src="UND+OUT+B04+B05",
        tol=0.4,
    ),
    look=dict(type="chassis", light=LIT_BASE),
    material="clear plastic, polycarbonate or acrylic (est)",
    colour="off: clear with a cool grey tint, #cdd6de at the edge on a white desk, #a9a7ab underside with the board behind it",
    finish='edge clear and glossy; flat underside evenly frosted, "milky and half transparent" in the bonedo text',
    light=dict(
        colour="any RGB colour; blue #1f7dff, green #14b86a, red #ff2a2a and white seen",
        where="the whole rim glows, brightest beside the four lights at x 46, 130, 211 and 293; the light also falls on the desk",
        off="clear, cool grey",
        source="four RGB lights on the board (piece base_led)",
        modes=[
            "Beat 1: red on the first beat, blue on the next three, dark between the beats",
            "Beat 2: the same without going dark",
            "Master volume: white, brightness follows the volume",
            "Waveform colour: two lights per deck follow the colours of the track",
            "Cue point colour: two lights per deck fade in with the colour of the next cue point",
        ],
    ),
    detail=[
        "This is the special thing of the unit: everything below the seam is clear, 3.2 mm of the walls and the whole underside.",
        "Three tabs of the same moulding stand in cut-outs of the black end walls: a low one under the USB port, a tall one under each jack. They glow too.",
        "Through the frosted underside one sees the circuit board, four square lights, the two jog shafts with nut and spring, board screws and solder points, all soft.",
        "Faint half circles (marks of the mould ejectors), 5 to 8 mm wide, lie along the edges.",
        "On early maker pictures the base is clear like glass; the three real units have the frosted underside.",
    ],
    refs=[
        ("UND", "whole underside with ribs, screws and lights"),
        ("OUT", "left end straight on, lit blue"),
        ("B05", "left end, unlit"),
        ("B06", "right end, unlit"),
        ("DJK", "front and left end, lit blue"),
        ("FRONT", "front, lit green"),
        ("REAR", "rear, lit blue"),
        ("B11", "glow behind the mixer, red"),
    ],
    build=[
        "Pull the outline up from z 1.85 to 5.05 and shape the edge like the section.",
        "Hollow it from above: floor 1.5 mm, wall 2.7 mm.",
        "Add the ribs, the six screw posts, the three tabs and the four foot collars.",
        "Material: clear plastic with rough transmission on the underside; put four small area lights at the places of base_led.",
    ],
    unknown=["thickness of the floor", "height of the ribs", "depth of the screw holes"],
)
P.part(
    "main_board",
    "Circuit board above the base",
    "other",
    dict(
        w=photo(326, "UND", "light area seen through the base", 4),
        d=photo(88, "UND", "light area seen through the base", 4),
        h=est(1.6, "usual thickness of a board", 0.3),
    ),
    dims=dict(level_above_desk=est(9.0, "seen soft through the frosted base, so it stands some mm above it", 3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=case_outline(326, 88, 4), h=1.6),
            dict(cyl=[20, 4], at=[round(DECKS[0][2] - CX, 2), round(JOG_Y - CY, 2), -1], cut=True),
            dict(cyl=[20, 4], at=[round(DECKS[1][2] - CX, 2), round(JOG_Y - CY, 2), -1], cut=True),
        ],
        c="est",
        src="UND",
        tol=4,
    ),
    look=dict(type="other"),
    material="circuit board with a light coating",
    colour="#d9d9dc",
    finish="satin, almost white",
    detail=[
        "Only its pale face, rows of dark solder points in fours (one group under each key) and eight bright screw heads can be made out."
    ],
    refs=[("UND", "board behind the base")],
    build=[
        "One pale plate inside the case, 4 mm above the ribs, with a 20 mm hole round each jog shaft.",
        "Dark dots 0.8 mm wide in groups of four under the keys, soft through the base.",
    ],
    unknown=["true outline", "whether it is one board or several", "parts on its upper side"],
)
P.part(
    "base_led",
    "RGB light for the base",
    "lamp",
    dict(
        w=photo(5.4, "UND", "square body seen through the base", 0.6),
        d=photo(5.3, "UND", "square body seen through the base", 0.6),
        h=est(1.6, "usual height of a square RGB light of this size", 0.3),
    ),
    dims=dict(window_dia=est(3.6, "round window of such a light", 0.4)),
    profile=dict(
        kind="solids",
        base="the lower face of the board; the light points to the desk",
        solids=[dict(box=[5.2, 5.2, 1.6], colour="#f3f1ec"), dict(cyl=[3.6, 0.1], at=[0, 0, 1.55], colour="#7fb2ff", glow=1.0)],
        c="photo",
        src="UND",
        tol=0.6,
    ),
    look=dict(type="lamp", light=LIT_BASE),
    material="white plastic body, clear resin window",
    colour="#f3f1ec body",
    finish="satin",
    light=dict(colour="any RGB colour", where="down into the clear base", off="pale window"),
    detail=["Four in a row, two under each deck; metal pads show beside each."],
    refs=[
        ("UND", "four square lights behind the base"),
        ("BON", "text: four lights behind a milky, half transparent plastic sheet"),
        ("B11", "their glow, red"),
        ("DJK", "two bright spots in the front edge"),
    ],
    build=["Square white body with a round window, facing down.", "Give each its own light, about 60 degrees half angle."],
    unknown=["make and type"],
)
P.part(
    "jog_shaft",
    "Jog shaft with nut, seen through the base",
    "other",
    dict(
        dia=photo(9.0, "UND", "metal nut or cap, 8 to 10 wide", 1.0),
        h=est(6, "it reaches from the jog down through the board; the length is not visible", 4),
    ),
    dims=dict(washer_dia=photo(18.5, "UND", "dark round part behind it", 1.0)),
    profile=dict(
        kind="solids",
        base="the lower end of the shaft; the rest goes up",
        solids=[
            dict(cyl=[5.5, 6], metal=True, colour="#b99b7c"),
            dict(cyl=[9, 2.5], at=[0, 0, 1.5], metal=True, colour="#a9a6a2", bevel=0.3),
            dict(cyl=[18.5, 2], at=[0, 0, 4], colour="#141416"),
        ],
        c="photo",
        src="UND",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="metal shaft and nut, black plastic behind",
    colour="#b99b7c",
    finish="bright metal, soft behind the frosted base",
    detail=[
        "A thin wire coil about 8 mm wide with a straight tail stands 16 mm behind each shaft: the contact that feels the touch (est)."
    ],
    refs=[("UND", "both shafts")],
    build=["Short metal pin, a nut round it, a black disc behind."],
    unknown=["bearing", "how the turning is read"],
)
P.part(
    "touch_spring",
    "Wire spring beside the jog shaft",
    "other",
    dict(dia=photo(8.0, "UND", "coil", 1.0), h=est(3, "not visible from the side", 2)),
    dims=dict(wire_dia=est(0.8, "looks thinner than 1 mm", 0.3), tail=photo(9, "UND", "straight end", 2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.2, 0], [4.0, 0], [4.0, 3], [3.2, 3], [3.2, 0]], metal=True, colour="#b7ada0"),
            dict(path=[[-3.6, 0, 0.4], [-12, 1.5, 0.4]], dia=0.8, metal=True, colour="#b7ada0"),
        ],
        c="est",
        src="UND",
        tol=2,
    ),
    look=dict(type="other"),
    material="steel wire (est)",
    colour="#b7ada0",
    finish="bright, soft behind the base",
    refs=[("UND", "both springs behind the shafts")],
    build=["Small coil with one straight tail."],
    unknown=["its purpose: probably the contact that feels the touch on the jog"],
)
P.part(
    "board_screw",
    "Board screw seen through the base",
    "screw",
    dict(dia=photo(4.6, "UND", "round bright head", 0.8), h=est(1.8, "pan head of that width", 0.5)),
    profile=dict(
        kind="solids",
        base="the lower face of the board",
        solids=[dict(rz=[[0, 0], [2.3, 0], [2.2, 0.9], [1.5, 1.6], [0, 1.8]], metal=True, colour="#a9957a")],
        c="est",
        src="UND",
        tol=0.8,
    ),
    look=dict(type="screw", head="pan", drive="cross"),
    material="steel",
    colour="#a9957a",
    finish="bright metal, soft behind the base",
    refs=[("UND", "eight round heads between the ribs")],
    build=["Low round head."],
    unknown=["drive and thread"],
)

SIDE = [
    [-49.78, 0],
    [-49.37, 10.14],
    [-49.04, 18.25],
    [-48.9, 19.4],
    [-48.6, 19.95],
    [-48.1, 20.2],
    [48.1, 20.2],
    [48.6, 19.95],
    [48.9, 19.4],
    [49.04, 18.25],
    [49.37, 10.14],
    [49.78, 0],
]
through = lambda outline, x, y: dict(
    xy=outline, h=5, at=[round(x - CX, 2), round(y - CY, 2), 17], cut=True
)  # an opening in the top face
SHELL = [
    dict(
        inset=[[0, 0], [0.41, 10.14], [0.74, 18.25], [0.88, 19.4], [1.18, 19.95], [1.68, 20.2]],
        w=341.2,
        d=99.56,
        r=9.8,  # front and rear wall lean 2.3 degrees
        within=dict(
            inset=[[0, 0], [0.13, 10.14], [0.23, 18.25], [0.37, 19.4], [0.67, 19.95], [1.17, 20.2]], w=340, d=100.8, r=9.8
        ),
    ),  # end walls lean 0.7 degrees
    step_cut(9.125, 0.37, 2.32),
    step_cut(18.825, 0.81, 6.94),
    step_cut(19.675, 1.03, 28.6),
    step_cut(20.075, 1.43, 63.4),  # step in the front with the same soft top edge
    dict(xy=case_outline(336.7, 95.4, 8.2), h=19.8, at=[0, 0, -1], cut=True),
]  # hollow: top and walls 1.4
SHELL += [
    through(corners(KEY_SIZE[p][0] + 0.6, KEY_SIZE[p][1] + 0.6, *ends(KEY_SIZE[p][1] + 0.6, KEY_SIZE[p][4], 0.9)), x, y)
    for p, x, y in KEYS.values()
]
SHELL += [dict(cyl=[8.5, 5], at=[round(ROUND_KEY[0] - CX, 2), round(ROUND_KEY[1] - CY, 2), 17], cut=True)] + [
    dict(cyl=[60, 5], at=[round(deck[2] - CX, 2), round(JOG_Y - CY, 2), 17], cut=True) for deck in DECKS
]
SHELL += [through(corners(2.35, 42.75, 0.3, 0.3, 0.3, 0.3, 2), deck[3], 35.275) for deck in DECKS] + [
    through(corners(42.7, 2.35, 0.3, 0.3, 0.3, 0.3, 2), 169.75, 79.6)
]
NOTCH_USB = [[-5.25, -1], [5.25, -1], [5.15, 2.86], [-5.15, 2.86]]  # the tab and 0.06 of air
NOTCH_JACK = [[-4.87, -1], [4.87, -1], [4.55, 12.06], [-4.55, 12.06]]
MINI = lambda g: [
    [-3.9 - g, 1.95 + g],
    [3.9 + g, 1.95 + g],
    [3.9 + g, 0.65 - g * 0.6],
    [3.3 + g, 0.1 - g * 0.4],
    [3.3 + g, -1.95 - g],
    [-3.3 - g, -1.95 - g],
    [-3.3 - g, 0.1 - g * 0.4],
    [-3.9 - g, 0.65 - g * 0.6],
]  # mini-B outline seen from outside: x along the wall, y down
SHELL += [
    dict(pts=NOTCH_USB, d=6, at=[-170, round(TAB_USB[0] - CY, 2), 0], turn=90, cut=True),
    dict(pts=[[a, -b] for a, b in MINI(0.3)], d=6, at=[-170, round(USB_Y - CY, 2), round(USB_Z - 5.05, 2)], turn=90, cut=True),
]
SHELL += [
    q
    for x in (-170, 170)
    for q in (
        dict(pts=NOTCH_JACK, d=6, at=[x, round(TAB_JACK[0] - CY, 2), 0], turn=90, cut=True),
        dict(cyl=[6.3, 6], at=[x - 3, round(JACK_Y - CY, 2), round(JACK_Z - 5.05, 2)], axis=[1, 0, 0], cut=True),
    )
]
P.part(
    "top_cover",
    "Top cover, black shell with its four walls",
    "chassis",
    dict(w=W, d=D, h=H - SEAM),
    dims=dict(
        corner_r=same(9.6, "B04+B13", 0.4, "at the top face"),
        wall=same(1.4, "B11+B12", 0.4, "cut edge of the shell seen in the crossfader slot"),
        top_edge_r=same(1.0, "OUT+B05", 0.3),
        width_at_seam=same(340, "B05+B06", 0.4),
        depth_at_seam=same(99.56, "B05+B06", 0.4),
        front_step_back=STEP,
        gap_round_tabs=photo(0.06, "B05+B06", "a hairline", 0.06),
    ),
    profile=dict(
        kind="solids",
        base="the seam, 5.05 above the desk",
        what="a rounded block with leaning walls, less the step in the front, the hollow inside, one opening for every key, slot and jog, and the notches and round holes in the end walls",
        solids=SHELL,
        section=SIDE,
        section_is="cut across the depth: y from the middle, height above the seam",
        c="photo",
        src="B04+B05+B13+OUT",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#222224 top, #1e1e20 walls",
    finish="satin black, very fine even grain like fine sand paper; fine light specks of dust show easily",
    detail=[
        "One moulding: top face and four walls down to the seam at z 5.05. The walls lean out a little toward the desk: 2.3 degrees at the front and rear, 0.7 degrees at the ends.",
        "The front edge steps back 2.85 mm between the decks; each step is a soft S 18 mm long, centred 82 mm from the middle, over the whole height.",
        "A raised collar of the same moulding runs round each jog wheel (piece jog_collar).",
        "All openings are plain cuts with sharp upper edges that shine as a thin bright line; keys stand in them with a 0.3 mm dark gap.",
        "The rear wall is empty, no socket and no print.",
    ],
    refs=[
        ("D9F", "whole top face of another unit"),
        ("B04", "front wall, step, openings and printing, unlit"),
        ("B13", "edges, corner and grain"),
        ("B05", "left wall"),
        ("B06", "right wall"),
        ("REAR", "rear wall"),
    ],
    build=[
        "Make the rounded block: 340 x 99.56 at the seam, 339.5 x 98.2 at the top, top edge rounded 1 mm.",
        "Cut the step into the front.",
        "Shell it, 1.4 mm.",
        "Cut one opening for every piece from assembly.json (slot, opening), two notches with a port hole and a jack hole in the left wall, one notch with a jack hole in the right wall.",
        "Print the artwork.",
    ],
    unknown=["how it is held to the base: six screws from below are the only visible fixings"],
)

FLUSH = "flush: no step to the black wall can be seen; 0.1 keeps the two faces apart"
P.part(
    "case_tab_usb",
    "Clear tab under the USB port (left end)",
    "panel",
    dict(
        w=photo(10.2, "B05", "10.1 at the top, 10.4 at the seam", 0.3),
        hgt=photo(2.8, "B05", "seam to its straight top edge", 0.3),
        protrude=photo(0.1, "B05", FLUSH, 0.15),
    ),
    dims=dict(port_hole_margin=photo(0.3, "B05", "dark line round the shell of the port", 0.2)),
    profile=dict(
        kind="solids",
        base="1.4 behind the face of the wall",
        what="seen from outside: x along the wall, y down",
        solids=[
            dict(xy=[[-5.05, -1.4], [5.05, -1.4], [5.2, 1.4], [-5.2, 1.4]], h=1.42, at=[0, 0, -1.4], **LOOK_BASE),
            dict(
                xy=[[round(a + USB_Y - TAB_USB[0], 2), round(b + TAB_USB[1] - USB_Z, 2)] for a, b in MINI(0.3)],
                h=5,
                at=[0, 0, -3],
                cut=True,
            ),
        ],
        c="photo",
        src="B05",
        tol=0.3,
    ),
    look=dict(type="label", light=LIT_BASE),
    material="clear plastic, one moulding with the base",
    colour=CLEAR,
    finish="clear, lit from behind",
    detail=[
        "Its upper edge ends beside the port: the lower quarter of the port hole is cut into the clear tab, the rest into the black wall."
    ],
    refs=[("B05", "port and tab"), ("OUT", "right end of the tab beside the plug")],
    build=[
        "Part of the base: a low flat tongue that fills a notch in the black left wall.",
        "Cut the port hole through tab and wall together.",
    ],
)
P.part(
    "case_tab_jack",
    "Clear tab under a jack (one at each end)",
    "panel",
    dict(
        w=photo(9.3, "B05+B06+OUT", "9.0 at the top, 9.6 at the seam", 0.25),
        hgt=photo(12.0, "B05+B06+OUT", "seam to its flat top; 11.8 on OUT", 0.3),
        protrude=photo(0.1, "B05+B06", FLUSH, 0.15),
    ),
    dims=dict(
        jack_cut_dia=photo(
            6.3, "B05+B06+OUT", "the jack fills it without a visible gap; it stands half in the tab, half in the black wall", 0.3
        )
    ),
    profile=dict(
        kind="solids",
        base="1.4 behind the face of the wall",
        what="seen from outside: x along the wall, y down",
        solids=[
            dict(xy=[[-4.49, -6.0], [4.49, -6.0], [4.8, 6.0], [-4.8, 6.0]], h=1.42, at=[0, 0, -1.4], **LOOK_BASE),
            dict(cyl=[6.3, 6], at=[round(JACK_Y - TAB_JACK[0], 2), round(TAB_JACK[1] - JACK_Z, 2), -3], cut=True),
        ],
        c="photo",
        src="B05+B06+OUT",
        tol=0.25,
    ),
    look=dict(type="label", light=LIT_BASE),
    material="clear plastic, one moulding with the base",
    colour=CLEAR,
    finish="clear, lit from behind; the dark body of the jack shows through its upper half",
    refs=[
        ("B05", "tab at the left end"),
        ("B06", "tab at the right end"),
        ("OUT", "lit tab straight on"),
        ("DJK", "lit tab at an angle"),
    ],
    build=["Part of the base: a flat tongue that fills a notch in the black wall, cut round by the jack."],
)
P.part(
    "foot_collar",
    "Clear collar above each foot",
    "other",
    dict(dia=same(11.8, "UND+OUT", 0.4, "where it meets the base"), h=same(1.0, "OUT", 0.25, "base to rubber")),
    dims=dict(lower_dia=same(11.1, "OUT", 0.4, "it narrows a little toward the rubber")),
    profile=dict(
        kind="solids",
        base="the upper face of the rubber",
        solids=[dict(rz=[[0, 0], [5.15, 0], [5.42, 0.12], [5.55, 0.35], [5.9, 1.0], [0, 1.0]], **LOOK_BASE)],
        c="photo",
        src="OUT+UND",
        tol=0.25,
    ),
    look=dict(type="chassis", light=LIT_BASE),
    material="clear plastic, one moulding with the base",
    colour=CLEAR,
    finish="clear, a bright ring round the rubber from below",
    refs=[("OUT", "two collars from the side"), ("UND", "four collars from below"), ("B05", "collar at the left end")],
    build=["Low cone under the base with a soft lower edge, part of the base."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        dia=photo(
            10.1, "UND+OUT", "10.9 on OUT with its shadow, 10.6 on UND seen from close by, 10.1 on the same foot of the Mix", 0.5
        ),
        h=same(0.85, "OUT", 0.3, "what stands out of the collar"),
    ),
    profile=dict(kind="revolve", rz=[[0, 0], [4.75, 0], [5.05, 0.3], [5.05, 0.85], [0, 0.85]], c="photo", src="OUT+UND", tol=0.3),
    look=dict(type="foot"),
    material="rubber",
    colour="#18181a",
    finish="matt black, fine grain",
    refs=[("UND", "four feet from below"), ("OUT", "two feet from the side")],
    build=["Flat disc with a 0.3 mm edge radius, let into the collar."],
    unknown=["full thickness inside the collar"],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(
        dia=photo(3.8, "UND", "bright head inside the hole", 0.5),
        h=est(
            1.6, "a pan head of this width is that high (screw_pan_phillips_iso7045 in the parts library: 2.1 at 5.0 wide)", 0.5
        ),
    ),
    dims=dict(
        hole_dia=photo(5.75, "UND", "round hole in the base", 0.4),
        head_below_underside=est(
            6.0, "the heads look 1.4 % nearer to the middle of the photo than the holes should, so they lie several mm deep", 4.0
        ),
    ),
    profile=dict(
        kind="solids",
        base="the outer face of the head; the screw lies behind it",
        solids=[
            dict(rz=[[0, -1.6], [1.9, -1.6], [1.9, -0.9], [1.5, -0.3], [0.9, 0], [0, 0]]),
            dict(box=[2.2, 0.5, 2], at=[0, 0, -0.8], cut=True),
            dict(box=[0.5, 2.2, 2], at=[0, 0, -0.8], cut=True),
        ],
        c="est",
        src="UND",
        tol=0.5,
    ),
    look=dict(type="screw", head="pan", drive="cross"),
    material="steel",
    colour="#b4a083",
    finish="bright metal with a warm tint, cross recess",
    refs=[("UND", "six screws in deep holes")],
    build=["Six holes 5.75 mm wide in the underside, a pan head with a cross recess at the bottom of each."],
    unknown=["thread and length", "depth of the hole"],
)
P.part(
    "label_type",
    "Type label",
    "label",
    dict(w=photo(44.8, "UND", None, 0.5), d=photo(20.1, "UND", None, 0.4), h=est(0.1, "printed film", 0.05)),
    dims=dict(corner_r=photo(1.5, "UND", None, 0.4)),
    look=dict(type="label"),
    material="printed film",
    colour="#f1efe9",
    finish="satin white, black print",
    printed="maker logo zone with its name in Chinese (leave blank); GUILLEMOT CORPORATION; Model No : DJControl Starlight; the same line in Chinese; Made in China; Power 5V 0.5A; 5063309 upright at the left edge; approval marks FCC, CE, EAC, KC and the crossed bin (leave blank)",
    refs=[("UND", "middle of the underside, the front one of the two labels")],
    build=["Thin rounded sheet, stuck to the flat underside; the light base glows round it."],
)
P.part(
    "label_barcode",
    "Bar code label",
    "label",
    dict(w=photo(44.9, "UND", None, 0.5), d=photo(20.0, "UND", None, 0.4), h=est(0.1, "printed film", 0.05)),
    dims=dict(corner_r=photo(1.5, "UND", None, 0.4)),
    look=dict(type="label"),
    material="printed film",
    colour="#f1efe9",
    finish="satin white, black bars",
    printed="DJCONTROL STARLIGHT; a serial number and a bar code 31 x 8 mm: use a made-up pattern, never the one on the photo; 4780884 upright beside the bars",
    refs=[("UND", "middle of the underside, the rear label")],
    build=["Thin rounded sheet, stuck to the flat underside."],
)
P.part(
    "label_qc",
    "Inspection sticker",
    "label",
    dict(w=photo(11.8, "UND", None, 0.4), d=photo(7.9, "UND", None, 0.4), h=est(0.08, "thin sticker", 0.05)),
    dims=dict(corner_r=photo(3.9, "UND", "oval", 0.4)),
    look=dict(type="label"),
    material="printed film",
    colour="#efece4",
    finish="satin, black oval line and print",
    printed="Q.C. PASSED 1",
    refs=[("UND", "small oval in front of the type label")],
    build=["Thin oval sheet."],
)
P.part(
    "fader_body",
    "Black fader under a slot",
    "other",
    dict(
        w=same(2.35, "B04+B13", 0.3, "black over the whole width of the slot; how far it goes on under the cover is not visible"),
        d=same(
            42.75, "B04+B13", 0.4, "black over the whole length of the slot; how far it goes on under the cover is not visible"
        ),
        h=est(5, "hidden; as deep as fits between the top face and the board", 3),
    ),
    dims=dict(
        margin_under_cover=est(1.0, "so that no light shows past the edge", 0.5),
        top_below_cover=est(1.6, "black begins under the cut edge of the shell", 0.6),
    ),
    profile=dict(kind="solids", solids=[dict(box=[4.35, 44.75, 5])], c="est", src="B13", tol=1),
    look=dict(type="other"),
    material="not visible",
    colour="#08070b",
    finish="matt black",
    detail=[
        "Stands for the slide fader or dust strip under each slot: through the slot one sees only black, and a dot of the lit board now and then."
    ],
    refs=[
        see("B13", "black slot of the left tempo fader", 14.4, 46, 12, 0, 1),
        see("B04", "crossfader slot", 172, 79.6, 14, 0, 1),
        see("B06", "black slot of the right tempo fader", 325.1, 20, 9, 0, 1),
    ],
    build=["A black strip 1.6 mm under the top face, 1 mm larger than the slot on every side."],
    unknown=["kind and size of the fader"],
)

# ---- jog wheels ------------------------------------------------------------------------------------------------------------
P.part(
    "jog_collar",
    "Raised collar round the jog wheel",
    "panel",
    dict(
        dia=same(60.4, "B13+B04+B09+B00", 0.5, "foot of the slope"),
        h=same(1.3, "B13+B04+B09", 0.3, "inner edge above the top face"),
    ),
    dims=dict(
        inner_dia=same(57.2, "B13+B04+B09+B00", 0.4, "edge of the opening"),
        floor_below_face=est(1.0, "the gap under the wheel is black; its depth is not visible", 0.8),
    ),
    profile=dict(
        kind="revolve",
        what="ring: closed outline, radius and height above the top face; below 0 the floor under the wheel",
        rz=[[30.2, 0], [28.6, 1.3], [28.6, -1.0], [11.0, -1.0], [11.0, -1.4], [30.2, -1.4], [30.2, 0]],
        c="photo",
        src="B13+B04+B09",
        tol=0.3,
    ),
    look=dict(type="panel"),
    material="ABS (est), one moulding with the top cover",
    colour=BLACK_TOP,
    finish="satin black; its inner edge shines as a thin bright line",
    refs=[
        see("B13", "slope round the left jog", 54.4, JOG_Y, 31, 0, 3),
        see("B04", "collar of the right jog", 285.1, JOG_Y, 31, 0, 3),
        see("B09", "the collar close up", 285.1, JOG_Y, 31, 0, 3),
    ],
    build=[
        "Part of the top cover: a ring that slopes up from the top face to the edge of the opening, and a floor under the wheel."
    ],
)
RZ = [
    [0, 1.72],
    [27.6, 1.72],
    [27.75, 1.9],
    [27.75, 3.5],
    [27.4, 4.6],
    [27.0, 5.25],
    [25.6, 7.25],
    [24.7, 8.6],
    [24.1, 9.05],
    [23.8, 9.2],
    [23.55, 9.05],
    [23.45, 8.8],
    [23.1, 8.8],
    [23.08, 9.2],
    [0, 9.2],
]
# a facet is a flat cut: its lower edge runs 14 degrees along the band, its blade line rises from the tip (0 degrees) to the lip 18.9 degrees back; the leaf is the short flank behind that line
FACETS = cuts_round(13, (0, 27.3, 4.4), (-18.9, 24.3, 9.0), (-14, 27.35, 4.4), [[0, 0], [14, 0], [14, 7], [-7, 7], [-7, 1.7]], 13)
CHIPS = cuts_round(13, (0, 27.62, 3.9), (0, 27.49, 1.72), (13.5, 27.75, 1.72), [[0, 0], [9, 0], [9, 5], [0, 5]], 9)
UNROLL = "the slope unrolled round the wheel from photos B13, B04, B00 and B09"
P.part(
    "jog_rim",
    "Jog wheel, rim with twisted facets",
    "jog",
    dict(
        dia=same(55.5, "B13+B04+B09+B00", 0.4, "largest width, up to 3.5 mm above the top face"),
        top_dia=same(48.2, "B13+B04+B09+B00", 0.3, "upper lip"),
        h=same(9.2, "B13+B04+B09+B00", 0.3, "lip above the top face"),
    ),
    dims=dict(
        opening_dia=same(57.2, "B13+B04+B09+B00", 0.4, "hole in the cover"),
        gap=same(0.85, "B13+B04", 0.4, "between wheel and collar"),
        lower_edge_h=same(1.72, "B13+B04", 0.3, "the black band ends here above the top face"),
        band_top_h=same(4.25, "B13+B04", 0.3, "line between the upright band and the slope"),
        facet_count=photo(13, "B13+B04+B00+B09", "tips 27.5 to 27.8 degrees apart: " + UNROLL, 0),
        facet_pitch_deg=photo(27.7, "B13+B04+B00+B09", "360 / 13; measured 27.6", 0.2),
        blade_tip=same(27.3, "B13+B04", 0.4, "radius; the blade line of each facet ends on the band 4.4 above the top face"),
        blade_top=same(24.3, "B13+B04", 0.4, "radius; the blade line starts at the lip, 9.0 above the top face"),
        blade_turn_deg=same(18.9, "B13+B04+B09", 2.5, "the upper end lies this much further anticlockwise than the tip"),
        leaf_w=same(1.3, "B13", 0.4, "narrow leaf-shaped flank behind the blade line, widest half way up, closed at the tip"),
        facet_foot_deg=same(14, "B13", 3, "the flat facet meets the band over this angle, anticlockwise of the tip"),
        edge_step=same(0.26, "B13", 0.15, "at each tip the edge of the wheel steps by this much"),
        chip_deg=photo(
            13.5,
            "B13+B04+B09+B00",
            "bright three-cornered chip in the band: from the tip it runs down and out clockwise over 12 to 14 degrees; "
            + UNROLL,
            1.5,
        ),
        groove_w=same(0.6, "B13", 0.3, "dark ring between lip and disc, thin bright line on the lip"),
        groove_depth=est(0.4, "only its darkness is seen", 0.3),
    ),
    profile=dict(
        kind="revolve",
        what="turned outline (radius, height above the top face), then 13 flat facets on the slope and 13 three-cornered chips in the band; the tip of the first blade points to the rear",
        rz=RZ,
        solids=[dict(rz=RZ)] + FACETS + CHIPS,
        c="photo",
        src="B13+B04+B09+B00",
        tol=0.3,
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact cone_twisted gloss",
        facets=13,
        facet_twist_deg=19,
        rim_color="#101012",
        top_color="#2b2b2e",
        top_finish="satin",
        hub_dia=19.4,
        hub_color=WHITE,
    ),
    material="plastic",
    colour="#101012, mirrors the lit keys as blue and green streaks",
    finish="high gloss black slope, less glossy upright band below it",
    detail=[
        "The same piece on both decks: the facets turn the same way, they are not mirrored.",
        "Thirteen flat facets run round the slope like a slow screw. Between two of them stands a narrow leaf-shaped flank with a sharp bright line on its lower side; both meet in the tip.",
        "Below the facets stands an upright band, from 1.7 to about 4 above the top face.",
        "Under each tip a flat three-cornered chip runs down and out clockwise; it catches the light as a short bright stroke.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end; the top is touch-sensitive"),
    mount="stands in the round opening of the cover, black gap all round",
    refs=[
        see("B13", "facets of the left wheel", 54.4, JOG_Y, 31, 0, 10),
        see("B04", "facets of the right wheel", 285.1, JOG_Y, 31, 0, 10),
        see("B09", "facets close up", 285.1, JOG_Y, 31, 0, 10),
        see("D9F", "the wheel from above, another unit", 285.1, JOG_Y, 31, 0, 10),
        see("DJK", "maker picture, left wheel", 54.4, JOG_Y, 31, 0, 10),
    ],
    build=[
        "Revolve the profile.",
        "Cut 13 flat facets: each plane holds the blade line (tip to lip) and meets the top of the band 14 degrees anticlockwise of the tip; the short flank on the other side of the line is the leaf.",
        "Cut 13 three-cornered chips into the band, 0.26 deep at the step under the tip, running out 13.5 degrees clockwise.",
        "Lay the disc on top.",
    ],
    unknown=["what is under the wheel"],
)
P.part(
    "jog_disc",
    "Jog wheel, touch disc with its white print",
    "jog",
    dict(dia=same(46.1, "B13+B04+B09", 0.3), h=same(0.37, "B13+B04", 0.2, "stands above the lip of the rim")),
    dims=dict(
        top_above_cover=photo(
            9.6, "B00+B04+B13+B09+B05+B06", "level of the white rings, fitted together with the cameras: 9.62", 0.15
        ),
        edge_ring_outer_dia=photo(45.7, "B13+B04+B09+B00", "22.81 to 22.88 radius on six views", 0.15),
        edge_ring_inner_dia=photo(42.95, "B13+B04+B09+B00", "21.42 to 21.50 radius on six views", 0.15),
        centre_ring_outer_dia=photo(19.4, "B13+B04+B09+B00", "9.57 to 9.73 radius on six views", 0.15),
        centre_ring_inner_dia=photo(11.2, "B13+B04+B00", "5.50 to 5.62 radius", 0.2),
        pointer_tip_r=photo(8.6, "B13+B04+B00", "point of the notch", 0.2),
        pointer_half_angle_deg=photo(15.5, "B13+B00", "its two corners on the inner circle", 1.5),
    ),
    profile=dict(
        kind="revolve", rz=[[0, 0], [23.05, 0], [23.05, 0.2], [22.85, 0.37], [0, 0.37]], c="photo", src="B13+B04", tol=0.2
    ),
    look=dict(type="jog_plate"),
    material="plastic",
    colour="#2b2b2e",
    finish="satin black with very fine bright specks, like metal dust in the paint",
    printed="white ring along the edge (45.7 / 42.95 mm); white ring in the middle (19.4 / 11.2 mm) with a black pointed notch cut into it from the inside, so the black middle looks like a speech bubble",
    detail=[
        "The notch shows how far the wheel has turned. It is printed at any angle to the facets: the two wheels of one unit differ.",
        "The middle ring sits up to 0.5 mm beside the centre of the edge ring.",
    ],
    refs=[
        see("B13", "left disc close up: specks, rings, notch", 54.4, JOG_Y, 24, 9, 10),
        see("B04", "right disc", 285.1, JOG_Y, 24, 9, 10),
        see("B09", "right disc with a finger on it", 285.1, JOG_Y, 24, 9, 10),
        see("D9F", "left disc of another unit", 54.4, JOG_Y, 24, 9, 10),
    ],
    build=["Flat disc with a 0.2 mm edge radius.", "Print the two white rings and the notch."],
    unknown=["thickness below the lip"],
)

# ---- knob and fader caps ---------------------------------------------------------------------------------------------------
KNOB = [
    [7.95, 0.55],
    [7.95, 1.5],
    [7.8, 2.5],
    [7.72, 3],
    [7.5, 3.5],
    [6.9, 4],
    [6.3, 4.5],
    [6.0, 5],
    [5.8, 6],
    [5.75, 7],
    [5.7, 8],
    [5.65, 9],
    [5.6, 10],
    [5.5, 11],
    [5.45, 12],
    [5.38, 13],
    [5.33, 14],
    [5.23, 15],
    [5.18, 16],
    [5.09, 17],
    [5.0, 17.95],
    [4.87, 18.25],
    [4.55, 18.35],
]
GROOVE = lambda deg: dict(
    path=[[round(v, 3) for v in on_wheel(deg, r + 0.1, z)] for r, z in ((5.8, 6.1), (5.45, 12), (5.05, 17.5))], dia=0.8, cut=True
)  # round-bottomed, 0.3 deep
# the rib is a round bar 1.77 thick: 0.65 above the flat top, 0.35 out of the side, half-round at both ends; its middle line is given from the skirt to the top
RIB_LINE = (
    [[0, -5.3, 4.3], [0, -5.2, 7], [0, -4.92, 12], [0, -4.53, 17.3]]
    + [
        [0, round(-3.71 - 0.815 * math.cos(math.radians(a)), 3), round(17.3 + 0.815 * math.sin(math.radians(a)), 3)]
        for a in (22.5, 45, 67.5, 90)
    ]
    + [[0, -2.215, 18.115]]
)
KN = "B11+B12+B13+B00"
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=same(11.6, KN, 0.3, "body just above the skirt"),
        skirt_dia=same(15.9, KN, 0.3),
        h=same(18.35, KN, 0.3, "flat black top above the top face; the white rib stands 0.65 higher"),
        top_dia=same(9.75, KN, 0.3, "flat top"),
    ),
    dims=dict(
        gap_under_skirt=same(0.55, "B11+B12", 0.3),
        skirt_h=same(2.0, "B11+B12", 0.4, "upright part of the skirt"),
        rib_w=same(1.77, KN, 0.2, "white rib, a round bar"),
        rib_above_top=same(0.65, "B11+B13", 0.25),
        rib_out_of_side=same(0.35, "B13", 0.2, "the same from top to foot"),
        rib_top_h=KNOB_TOP,
        rib_start_r=same(1.33, "B13+B00", 0.3, "it begins this far from the middle of the top, with a half-round end"),
        rib_corner_r=same(1.7, "B13", 0.5, "over the edge"),
        rib_foot_h=same(3.4, "REAR", 0.8, "it runs down the side and ends in the skirt"),
        groove_count=photo(11, "B11+B12+B13", "with the rib 12 places at 30 degrees; seven counted on the visible half", 1),
        groove_pitch_deg=photo(30, "B11+B12", None, 2),
        groove_w=same(0.8, "B11", 0.3),
        groove_z0=photo(6.1, "B11", None, 0.8),
        groove_z1=same(17.5, "B11", 0.5),
        groove_depth=est(0.3, "fine lines, too small to measure", 0.2),
    ),
    profile=dict(
        kind="revolve",
        what="turned body (radius, height above the top face; the lower edge floats 0.55 mm), 11 upright grooves cut into it, and the white rib; the rib points to the rear",
        rz=KNOB,
        solids=[dict(rz=KNOB)]
        + [GROOVE(30 * k) for k in range(1, 12)]
        + [
            dict(path=RIB_LINE, dia=1.77, colour=WHITE),
            dict(ball=1.77, at=[0, -2.215, 17.23], colour=WHITE),
            dict(ball=1.77, at=[0, -5.3, 3.415], colour=WHITE),
        ],
        c="photo",
        src=KN,
        tol=0.25,
    ),
    look=dict(
        type="knob", style="knob_pointer fluted ring", cap_color="#262629", body_color="#1d1d20", pointer_color=WHITE, ribs=12
    ),
    material="plastic, soft touch (est)",
    colour="#1d1d20 body, #262629 top, rib #f2f2f4",
    finish="satin black, white rib",
    detail=[
        "The six knobs are alike.",
        "A round skirt sweeps up in a soft curve into a slightly tapered body; the skirt shines with a broad soft highlight.",
        "The white rib is a raised round bar: it starts 1.3 mm off the centre of the top, bends over the edge and runs down the side into the skirt. It is the highest point of the whole unit.",
        "Eleven fine upright grooves stand at the other 30 degree steps.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=photo(280, "B00+B04+B11", "end dots of the printed scale at 140 degrees left and right of the rear", 5),
    ),
    mount="push fit on the shaft (est)",
    refs=[
        see("B11", "knobs close up, grooves and skirt", 169.75, 40, 24, 0, 19),
        see("B13", "knob from above with its rib", 125.3, 16.5, 11, 0, 19),
        see("D9F", "the six knobs of another unit", 169.75, 34, 30, 0, 19),
        ("REAR", "the ribs from behind"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 11 grooves.",
        "Add the white rib: a round bar over the top, round the edge, down to the skirt.",
    ],
    unknown=["shaft and bore", "depth of the grooves"],
)
# the two fader caps: the body that a wide and a narrow outline share, and the white line as a thin plate through its middle
RIDGE = mirror(
    [
        [2.67, 13.6],
        [2.84, 13.26],
        [2.92, 12.42],
        [3.07, 11.41],
        [3.25, 10.23],
        [3.52, 9.05],
        [3.87, 8.04],
        [4.31, 7.03],
        [4.88, 6.10],
        [5.53, 5.27],
        [6.31, 4.51],
        [7.13, 4.03],
        [7.97, 3.70],
        [8.71, 3.41],
        [8.89, 2.32],
        [8.94, 1.15],
    ]
)
TEMPO_WIDE = [[-8.95, 1.15], [-8.9, 2.4], [-7.8, 13.2], [-7.5, 13.6], [7.5, 13.6], [7.8, 13.2], [8.9, 2.4], [8.95, 1.15]]
TEMPO_LINE = [
    [-8.98, 1.15],
    [-8.93, 2.4],
    [-7.83, 13.22],
    [-7.51, 13.64],
    [7.51, 13.64],
    [7.83, 13.22],
    [8.93, 2.4],
    [8.98, 1.15],
]
STEM = dict(w=est(1.4, "as on the Mix, where it shows under the crossfader cap", 0.5), d=est(4.0, "hidden by the cap", 2))
LINE = dict(line=True, line_color=WHITE)
TC = "B13+B09+B06+B04"
P.part(
    "tempo_cap",
    "Tempo fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=same(17.9, TC, 0.4, "across the slot, at the foot"),
            d=same(18.0, TC, 0.4, "along the slot, at the foot"),
            h=same(13.6, TC, 0.3, "ridge above the top face"),
            color="#1f1f22",
            finish="satin black",
            **LINE,
        )
    ),
    dims=dict(
        foot_above_cover=same(1.15, "B06+B13", 0.3, "its lower edge does not touch the cover"),
        ridge_d=photo(5.5, TC, "measured 5.4", 0.2),
        ridge_w=photo(15.5, TC, "measured 14.8 to 15.5", 0.4),
        line_w=photo(15.5, TC, "the line runs over the whole ridge", 0.4),
        line_d=photo(1.0, TC, None, 0.15),
        line_h=est(0.05, "filled groove, flush", 0.05),
        stem_w=est(1.4, "not visible", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="narrow = seen from the end of the unit, wide = seen from the front; heights above the top face",
        narrow=RIDGE,
        wide=TEMPO_WIDE,
        solids=[
            dict(pts=TEMPO_WIDE, d=30, within=dict(pts=RIDGE, d=30, turn=90)),
            dict(pts=TEMPO_LINE, d=1.0, colour=WHITE),
            dict(box=[1.4, 4, 4], at=[0, 0, -2.4], colour="#c9c4bb"),
        ],
        c="photo",
        src=TC,
        tol=0.3,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1f1f22",
    finish="satin black, the hollow flanks shine softly near the foot; white line",
    detail=[
        "A saddle: an upright ridge in the middle, both sides sweep out to thin lips.",
        "The white line runs along the ridge and straight down both ends to the foot.",
        "The ends lean in evenly from foot to ridge.",
    ],
    motion=dict(
        kind="slide",
        axis="y",
        travel_mm=photo(36.8, "B13+B04+B00", "first to last mark of the scale; the bonedo text rounds it to 40", 0.5),
    ),
    refs=[
        see("B13", "left cap close up", 14.4, 29.5, 13, 0, 14),
        see("B09", "right cap close up", 325.1, 33.5, 13, 0, 14),
        see("B06", "right cap from the end", 325.1, 36.4, 13, 0, 14),
        see("D9F", "cap from above, another unit", 14.4, 44, 14, 0, 14),
    ],
    build=[
        "Pull the narrow outline across the width and cut it with the wide outline.",
        "Round the edges 0.4 mm.",
        "Lay the white line 1 mm wide along the ridge and down both ends.",
    ],
    unknown=["stem and underside"],
)
WEDGE = mirror(
    [
        [1.75, 14.2],
        [1.95, 13.9],
        [2.02, 13.5],
        [2.09, 12],
        [2.15, 11],
        [2.29, 10],
        [2.48, 9],
        [2.68, 8],
        [2.94, 7],
        [3.19, 6],
        [3.34, 5],
        [3.42, 4],
        [3.45, 2.1],
    ]
)
XF_WIDE = [[-9.0, 2.1], [-7.9, 13.4], [-7.6, 13.95], [-7.0, 14.2], [7.0, 14.2], [7.6, 13.95], [7.9, 13.4], [9.0, 2.1]]
XF_LINE = [[-8.7, 2.1], [-7.6, 13.3], [-7.35, 13.7], [-6.9, 13.9], [6.9, 13.9], [7.35, 13.7], [7.6, 13.3], [8.7, 2.1]]
P.part(
    "xfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=same(18.0, "B04+B00", 0.4, "across the slot, at the foot"),
            d=photo(6.9, "B04+B00", "along the slot, at the foot; one millimetre narrower than on the Mix", 0.4),
            h=same(14.2, "B04+B00", 0.4, "top above the top face"),
            color="#1f1f22",
            finish="satin black",
            **LINE,
        )
    ),
    dims=dict(
        foot_above_cover=same(2.1, "B04", 0.4, "its lower edge floats above the cover"),
        top_d=photo(4.0, "B04+B00", "just under the rounded top; 3.5 on the flat", 0.3),
        top_w=same(15.5, "B04+B00", 0.4),
        line_w=photo(15.5, "B04+B00", "the line runs over the whole top", 0.4),
        line_d=photo(0.95, "B04+B00", None, 0.2),
        groove=est(0.3, "on the Mix the line lies this deep in a groove", 0.2),
        stem_w=STEM["w"],
        stem_d=STEM["d"],
    ),
    profile=dict(
        kind="solids",
        what="wide = seen along the slot (18 mm side), narrow = seen from the front (7 mm side); heights above the top face; x runs across the slot",
        wide=XF_WIDE,
        narrow=WEDGE,
        solids=[
            dict(pts=XF_WIDE, d=30, within=dict(pts=WEDGE, d=30, turn=90)),
            dict(box=[30, 0.95, 30], at=[0, 0, 0], cut=True),
            dict(pts=XF_LINE, d=0.97, colour=WHITE),
            dict(box=[1.4, 4, 5], at=[0, 0, -2.4], colour="#c9c4bb"),
        ],
        c="photo",
        src="B04+B00",
        tol=0.3,
    ),
    look=dict(type="crossfader"),
    material="plastic",
    colour="#1f1f22",
    finish="satin black, white line",
    detail=[
        "Slim wedge with hollow flanks: straight at the top, flaring out between 11 and 5 mm.",
        "The white line runs over the top and down both ends.",
    ],
    motion=dict(
        kind="slide",
        axis="x",
        travel_mm=photo(37.15, "B04+B00", "first to last mark of the scale; the bonedo text rounds it to 40", 0.5),
    ),
    refs=[
        see("B00", "cap, base of the unit lit", 182, 79.6, 12, 0, 15),
        see("B04", "cap at the left end of its slot", 151, 79.6, 12, 0, 15),
        see("D9F", "cap of another unit", 160, 79.6, 14, 0, 15),
        ("FRONT", "the narrow side from the front"),
    ],
    build=[
        "Pull the narrow outline along the 18 mm side and cut it with the wide outline.",
        "Round the edges 0.3 mm.",
        "White line over the top and down both ends.",
    ],
    unknown=["stem below the cover"],
)

# ---- keys and pads ---------------------------------------------------------------------------------------------------------
# A key is a milky block that glows; its top carries a black print with see-through letters, a rim of the block stays free round it.
KEY_H = photo(1.9, TOPS + "+B09+B11+B12", "level of the printed top, fitted on 21 keys in eight pictures: 1.80 to 1.97", 0.12)
LIT = dict(
    pad="#4a6bff",
    key_mode="#e6ebff",
    key_sync="#ff5a4a",
    key_cue="#ff6a55",
    key_play="#2dff9e",
    key_phones_1="#4a6bff",
    key_right_round="#4a6bff",
)  # rims on the photos of the real unit, SYNC from the maker picture
LETTER = dict(LIT, key_mode="#f6f7ff", key_shift=INK)
KEY_STEPS = [[0, -2.0], [0, 1.3], [0.2, 1.7], [0.6, 1.9]]  # sides go 2 mm down into the opening; soft bevel 0.6


def key(id, name, refs, words="", rim=MILK, look=None, detail=(), kind="button", on=True):
    w, d, pw, pd, half = KEY_SIZE[id]
    P.part(
        id,
        name,
        kind,
        dict(
            w=same(w, UNLIT, 0.3, "block at the level of the cover"),
            d=same(d, UNLIT, 0.3, "block at the level of the cover"),
            h=KEY_H,
            corner_r=same(0.6, UNLIT, 0.3, "plain corners"),
        ),
        dims=dict(
            opening_w=same(round(w + 0.6, 2), UNLIT, 0.3, "cut in the cover"),
            opening_d=same(round(d + 0.6, 2), UNLIT, 0.3, "cut in the cover"),
            opening_corner_radii=ends(d + 0.6, half, 0.9),
            corner_radii=ends(d, half, 0.6),
            print_w=photo(pw, TOPS, "black print on the top, fitted", 0.15),
            print_d=photo(pd, TOPS, "black print on the top, fitted", 0.2),
            print_corner_radii=ends(pd, half, 0.3),
            top_bevel=same(0.6, UNLIT, 0.3, "the sides lean in; the milky rim round the print is 0.7 to 0.9 wide from above"),
        ),
        profile=dict(
            kind="solids",
            base="the top face; below 0 the part inside the opening",
            what="milky block (drawn lit), black print on its top; the letters are printed at level 1.9",
            solids=[
                block(w, d, KEY_STEPS, half, colour=LIT[id], glow=0.55),
                block(pw, pd, [[0, 1.6], [0, 1.92]], half, 0.3, colour="#17171a"),
            ],
            c="photo",
            src="B04+" + TOPS,
            tol=0.25,
        ),
        look=dict(
            dict(type="button", style="framed"),
            light=LIT[id],
            cap_color="#17171a",
            hole=dict(w=round(w + 0.6, 2), d=round(d + 0.6, 2)),
            **(look or {}),
        ),
        material="milky translucent plastic with a printed top",
        colour=f"{rim} milky block, #17171a print",
        finish="satin block, print a little glossier than the cover",
        light=dict(colour=LIT[id], where="rim and letters glow, the black print stays dark", off=f"rim {rim}, letters #6b7078"),
        printed=words,
        detail=["Off, the block is light grey and the letters mid grey; colour comes only from the light.", *detail],
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "switch under the key; not visible", 0.3)),
        refs=refs,
        build=[
            "Block with the corner radii of corner_radii, sides leaning in to a 0.6 mm bevel.",
            "Black print 0.02 mm thick on the top, letters cut out so that the light shines through.",
            "Opening in the cover 0.3 mm larger all round.",
        ],
        unknown=["travel", "depth below the cover"],
    )


key(
    "pad",
    "Performance pad",
    [
        see("B04", "pads, off", 113.25, 68.1, 25, 0, 2),
        see("B00", "pads 1 and 2 lit, 3 and 4 off", 113.25, 68.1, 25, 0, 2),
        see("D9F", "pads of another unit, off", 226.25, 68.1, 25, 0, 2),
        ("MX", "pad modes"),
    ],
    "its number, 1 to 4, in the rear left corner",
    "#90909c",
    dict(type="performance_pad", style="pad_rgb framed", photo_color="#4a6bff"),
    ["Four on each deck, two by two.", "Unlit pads still show a faint blue rim beside lit ones."],
    "pad",
)
key(
    "key_mode",
    "Mode key (HOT CUE, LOOP)",
    [
        see("B13", "mode keys: HOT CUE lit, LOOP off", 113.25, 38.6, 24, 0, 2),
        see("B00", "mode keys of both decks", 226.25, 38.6, 24, 0, 2),
        ("VDJ", "pad modes"),
    ],
    "HOT CUE or LOOP",
    "#808592",
)
key(
    "key_sync",
    "SYNC key, left end half round",
    [
        see("B13", "transport keys, off", 44.35, KEY_Y, 36, 0, 2),
        see("B04", "SYNC key, off", 271.3, KEY_Y, 13, 0, 2),
        see("DJK", "SYNC key, lit", 20.4, KEY_Y, 13, 0, 2),
    ],
    "SYNC",
    "#7c828c",
)
key(
    "key_cue",
    "CUE key",
    [see("B00", "CUE and PLAY lit", 56.3, KEY_Y, 24, 0, 2), see("B13", "CUE key, off", 44.3, KEY_Y, 13, 0, 2)],
    "CUE",
    "#7c828c",
)
key(
    "key_play",
    "Play / pause key, right end half round",
    [see("B00", "PLAY lit", 68, KEY_Y, 13, 0, 2), see("B04", "PLAY off", 319.2, KEY_Y, 13, 0, 2)],
    "play / pause icon",
    "#7c828c",
)
key(
    "key_phones_1",
    "Headphones key of deck 1, left end half round",
    [
        see("B13", "headphones key lit and SHIFT key", 102.25, 16.5, 14, 0, 2),
        see("D9F", "both keys of another unit, off", 102.25, 16.5, 14, 0, 2),
    ],
    "headphones icon",
    "#90909c",
)
key(
    "key_right_round",
    "Headphones key of deck 2 and VINYL key, right end half round",
    [see("B00", "both keys lit", 237.1, 16.5, 14, 0, 2), see("B04", "both keys off", 237.1, 16.5, 14, 0, 2)],
    "headphones icon, or VINYL",
    "#90909c",
)
P.part(
    "key_shift",
    "SHIFT key, left end half round",
    "button",
    dict(
        w=same(17.6, UNLIT, 0.3, "block at the level of the cover"),
        d=same(8.25, UNLIT, 0.3, "block at the level of the cover"),
        h=photo(1.9, TOPS, "as the key behind it", 0.3),
        corner_r=same(0.6, UNLIT, 0.3, "plain corners"),
    ),
    dims=dict(
        opening_w=same(18.2, UNLIT, 0.3, "cut in the cover"),
        opening_d=same(8.85, UNLIT, 0.3, "cut in the cover"),
        opening_corner_radii=ends(8.85, "left", 0.9),
        corner_radii=ends(8.25, "left", 0.6),
        top_bevel=same(0.6, UNLIT, 0.3, "the sides lean in"),
    ),
    profile=dict(
        kind="solids",
        base="the top face; below 0 the part inside the opening",
        solids=[block(17.6, 8.25, KEY_STEPS, "left")],
        c="photo",
        src="B13+" + UNLIT,
        tol=0.25,
    ),
    look=dict(type="button", style="grey", cap_color="#cfd6de", photo_color="#cfd6de", hole=dict(w=18.2, d=8.85)),
    material="milky translucent plastic",
    colour="#cfd6de",
    finish="satin light grey, dark letters",
    printed="SHIFT in black letters #1b1a20; no black field",
    detail=["The only long key without a black print. No picture shows it lit."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "switch under the key; not visible", 0.3)),
    refs=[see("B13", "SHIFT key close up", 102.25, 23.15, 12, 0, 2), see("B04", "SHIFT key", 102.25, 23.15, 12, 0, 2)],
    build=[
        "Block with one half-round end and a 0.6 mm bevel.",
        "Print SHIFT on the top.",
        "Opening in the cover 0.3 mm larger all round.",
    ],
    unknown=["travel", "depth below the cover", "whether it has a light"],
)
P.part(
    "key_filter",
    "Round BASS / FILTER key",
    "button",
    dict(dia=photo(7.9, "B04+B13+D9F+B11", "between 7.7 and 8.0", 0.3), h=photo(1.9, "B11+B12+B13", None, 0.3)),
    dims=dict(opening_dia=photo(8.5, "D9F", "dark ring round it", 0.4), top_bevel=photo(0.5, "B13", "soft edge", 0.3)),
    profile=dict(
        kind="solids",
        base="the top face; below 0 the part inside the opening",
        solids=[dict(rz=[[0, -2], [3.95, -2], [3.95, 1.3], [3.8, 1.7], [3.45, 1.9], [0, 1.9]], colour="#f4f6fc", glow=0.4)],
        c="photo",
        src="B13+B04",
        tol=0.3,
    ),
    look=dict(type="button", style="round_icon", light="#f4f6fc", cap_color="#c8d2e0", hole_dia=8.5),
    material="milky translucent plastic",
    colour="#c8d2e0",
    finish="satin, no print",
    light=dict(colour="#f4f6fc", where="the whole key", off="light grey #c8d2e0"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "switch under the key; not visible", 0.3)),
    refs=[
        see("B13", "the key, off", 169.7, 9.35, 7, 0, 2),
        see("B00", "the key, lit", 169.7, 9.35, 9, 0, 2),
        see("B11", "the key behind the knobs", 169.7, 9.35, 9, 0, 2),
    ],
    build=["Low cylinder with a soft edge in a round opening."],
    unknown=["travel"],
)

# ---- the two ends ------------------------------------------------------------------------------------------------------------
P.part(
    "usb_mini",
    "Mini-USB port, type B",
    "socket",
    dict(
        w=photo(7.8, "B05", "outside of the metal shell at its wide part", 0.3),
        hgt=photo(4.0, "B05", "outside of the metal shell", 0.3),
        recess=photo(0.3, "B05", "the shell ends just inside the wall", 0.3),
    ),
    dims=dict(
        narrow_w=photo(6.65, "B05", "upper half of the shell; it widens on both sides just below the middle", 0.3),
        shell_t=photo(0.35, "B05", "bright rim", 0.15),
        tongue_w=photo(4.4, "B05", "pale block with five contacts, in the upper part", 0.4),
        tongue_h=photo(1.2, "B05", None, 0.4),
        contact_count=photo(5, "B05", "counted", 0),
        depth=est(6.5, "not visible", 1.0),
    ),
    profile=dict(
        kind="solids",
        base="the face of the wall; the port lies behind it",
        what="seen from outside: x along the wall, y down; the wide side is below",
        solids=[
            dict(
                xy=[[a, -b] for a, b in MINI(0)][::-1],
                holes=[[[a, -b] for a, b in MINI(-0.35)][::-1]],
                h=6.5,
                at=[0, 0, -6.8],
                metal=True,
                colour="#c9ccd0",
            ),
            dict(xy=[[a, -b] for a, b in MINI(-0.3)][::-1], h=1.5, at=[0, 0, -6.6], colour="#101012"),
            dict(box=[4.4, 1.2, 4.6], at=[0, -0.6, -5.3], colour="#b7bccb"),
        ]
        + [
            dict(box=[0.35, 0.15, 4.2], at=[round(-1.6 + 0.8 * i, 2), 0.05, -5.2], metal=True, colour="#c9a24a") for i in range(5)
        ],
        c="photo",
        src="B05",
        tol=0.3,
    ),
    look=dict(type="socket", style="usb_mini"),
    material="steel shell, pale plastic tongue, gold contacts",
    colour="#c9ccd0 shell, #101012 inside",
    finish="plated",
    detail=["Sound, control data and power go over this one port.", "The narrow side is up, the wide side down."],
    refs=[see("B05", "port close up", 0, USB_Y, 7, -19, -12), ("OUT", "cable plugged in"), ("BON", "mini-USB at the left end")],
    build=[
        "Metal shell with a step on both sides, 0.35 mm thick.",
        "Pale tongue with five contacts in the upper half.",
        "Dark gap 0.3 mm wide round it.",
    ],
    unknown=["depth"],
)
P.part(
    "jack_35",
    "3.5 mm stereo jack",
    "socket",
    dict(
        dia=photo(6.2, "B05+B06+OUT", "black plastic nose that fills the hole in the wall: 6.17, 6.28 and 6.16", 0.2),
        protrude=photo(0.3, "B05+B06+DJK", "its face lies about flush with the wall", 0.4),
    ),
    dims=dict(
        metal_ring_dia=photo(5.0, "B05+B06+OUT", "5.0, 5.0 and 4.84", 0.2),
        hole_dia=photo(3.7, "B05+B06+OUT", "takes a 3.5 mm plug", 0.2),
        depth=est(13, "usual depth of such a jack", 2),
    ),
    profile=dict(
        kind="solids",
        base="the face of the wall",
        what="seen from outside",
        solids=[
            dict(cyl=[6.2, 13], at=[0, 0, -12.7], bevel=0.2, colour="#131315"),
            dict(cyl=[5.0, 1.2], at=[0, 0, -0.8], metal=True, colour="#c4c7ca"),
            dict(cyl=[3.7, 14], at=[0, 0, -11], cut=True),
            dict(cyl=[3.6, 0.4], at=[0, 0, -11.2], colour="#09090a"),
        ],
        c="photo",
        src="B05+B06+OUT",
        tol=0.25,
    ),
    look=dict(type="socket", style="jack_35"),
    material="black plastic body, metal ring",
    colour="#131315 nose, #c4c7ca ring",
    finish="satin plastic, bright metal",
    detail=["The same jack at both ends: speakers at the left, headphones at the right."],
    refs=[
        see("B05", "left jack close up", 0, JACK_Y, 8, -18, -3),
        see("B06", "right jack close up", 339.5, JACK_Y, 8, -18, -3),
        ("OUT", "left jack straight on"),
    ],
    build=["Round black nose in a round hole, bright metal ring let into its face, 3.7 mm hole."],
    unknown=["depth", "make"],
)

# ---- what comes in the box ---------------------------------------------------------------------------------------------------
BLACK = "#17171a"
along = lambda q, x, z, **k: dict(q, at=[round(x, 2), 0, z], axis=[1, 0, 0], **k)  # a solid that lies along x
CABLE = [
    ("USB", "both plugs, cord and bend reliefs"),
    ("B03", "the cable from the box, coiled"),
    ("OUT", "mini-USB plug in the port"),
]
ring = lambda x0, z, r, n, step: [along(dict(cyl=[2 * r, 1.4]), x0 + i * step, z) for i in range(n)]
P.part(
    "usb_mini_plug",
    "USB cable, mini-USB plug",
    "other",
    dict(
        w=est(20, "grip; only the 8.5 mm that stand behind the cap are seen on B13", 4),
        d=photo(10.8, "OUT+B13", "width of the grip, plugged in", 0.5),
        h=photo(9.0, "OUT", "height of the grip, plugged in", 0.5),
    ),
    dims=dict(
        relief_dia=photo(7, "B13+OUT", "round neck behind the grip", 0.5),
        relief_len=est(8, "read off a small picture", 3),
        shell_w=est(6.9, "has to fit into the port", 0.3),
        shell_h=est(3.0, "has to fit into the port", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="the desk",
        what="contacts toward +x, cord toward -x",
        solids=[
            along(dict(inset=[[0.6, 0], [0, 0.6], [0, 19.4], [0.6, 20]], w=10.8, d=9.0, r=2.2), -10, 4.5),
            along(dict(cyl=[6.0, 8]), -17.8, 4.5),
        ]
        + ring(-17.5, 4.5, 3.5, 3, 2.6)
        + [along(dict(inset=[[0, 0], [0, 6]], w=6.9, d=3.0, r=0.4), 9.9, 4.5, metal=True, colour="#b9bcc0")],
        c="photo",
        src="OUT+B13",
        tol=1,
    ),
    look=dict(type="other"),
    material="moulded plastic",
    colour=BLACK,
    finish="satin",
    refs=CABLE,
    build=["Rounded block with a ribbed neck, metal shell at the front."],
    unknown=["length of the grip"],
)
P.part(
    "usb_a_plug",
    "USB cable, USB-A plug",
    "other",
    dict(
        w=photo(25, "USB", "grip, scale from the 12 mm shell", 3),
        d=photo(14, "USB", "the same", 1.5),
        h=est(8, "usual thickness", 1.5),
    ),
    dims=dict(
        relief_len=photo(7, "USB", "ribbed neck", 2),
        shell_len=photo(12, "USB", None, 1.5),
        shell_w=est(12.0, "standard size; gives the scale here", 0.1),
        shell_h=est(4.5, "standard size", 0.1),
    ),
    profile=dict(
        kind="solids",
        base="the desk",
        what="contacts toward +x, cord toward -x",
        solids=[
            along(dict(inset=[[0.6, 0], [0, 0.6], [0, 24.5], [0.5, 25]], w=14, d=8, r=1.6), -12.5, 4),
            along(dict(cyl=[6.0, 7]), -19.3, 4),
        ]
        + ring(-19, 4, 3.4, 3, 2.4)
        + [
            along(dict(inset=[[0, 0], [0, 12]], w=12.0, d=4.5, r=0.4), 12.5, 4, metal=True, colour="#b9bcc0"),
            along(dict(inset=[[0, 0], [0, 12]], w=11.0, d=1.9, r=0.2), 14, 4.8, cut=True),
            along(dict(inset=[[0, 0], [0, 11.6]], w=11.0, d=1.8, r=0.2), 12.5, 3.0, colour="#e4e2dc"),
        ]
        + [dict(box=[2.3, 2.3, 3], at=[17.7, y, 5.8], cut=True) for y in (-3, 3)],
        c="photo",
        src="USB",
        tol=2,
    ),
    look=dict(type="other"),
    material="moulded plastic",
    colour=BLACK,
    finish="satin",
    refs=CABLE,
    build=["Rounded block with a ribbed neck, metal shell with two square holes at the front."],
)


def coil(turns, rx, ry, n=16):
    """middle line of a coiled cord: long flat turns, one beside the other, with both ends led out"""
    L = [
        [
            -rx * math.cos(2 * math.pi * i / n) + 1.5 * math.sin(i),
            (ry + 1.3 * (i // n)) * math.sin(2 * math.pi * i / n),
            round(2.1 + 3.9 * (i / n), 2),
        ]
        for i in range(turns * n + 1)
    ]
    return [
        [round(v, 1) for v in q] for q in [[-rx - 18, -14, 4.5], [-rx - 6, -7, 3]] + L + [[-rx + 4, 16, 6], [-rx + 24, 34, 4]]
    ]


P.part(
    "usb_cord",
    "USB cable, cord",
    "cable",
    dict(dia=photo(4.2, "USB", "scale from the 12 mm shell of the plug", 0.5)),
    dims=dict(
        length=photo(850, "B03+USB", "about three turns of 210 mm and two ends; not stated by the maker", 200),
        coil_l=photo(90, "B03", "as it lies in the picture", 15),
        coil_w=photo(35, "B03", None, 10),
    ),
    profile=dict(
        kind="solids",
        base="the desk; the point is the middle of the coil",
        solids=[dict(path=coil(3, 43, 15), dia=4.2)],
        c="est",
        src="B03",
        tol=15,
    ),
    look=dict(type="other"),
    material="soft plastic",
    colour=BLACK,
    finish="satin black",
    refs=CABLE,
    detail=["On the photo a thin black tie holds the coil together."],
    build=["Round cord; it can lie in any shape."],
)

# ==== 6. PLACES =============================================================================================================
at = lambda x, y, tol=0.3, src=TOPS + "+D9F", how="fitted in eight photos of one unit": (
    photo(x, src, how, tol),
    photo(y, src, how, tol),
)
low = lambda x, y, tol=0.6: at(
    x, y, tol, "UND", "read on the straightened photo of the underside; pieces deep in the case look nearer to the middle there"
)
mid = photo(CX, "B00+B04", "middle of the case", 0.3), photo(CY, "B00+B04", "middle of the case", 0.3)

P.place("bottom_case", "body", *mid, FOOT)
P.place("top_cover", "cover", *mid, SEAM)
# the end walls lean 0.7 degrees: the tabs lie in that slanted face
for id, part, side, (y, z), src in (
    ("left.tab_usb", "case_tab_usb", -1, TAB_USB, "B05"),
    ("left.tab_jack", "case_tab_jack", -1, TAB_JACK, "B05+OUT"),
    ("right.tab_jack", "case_tab_jack", 1, TAB_JACK, "B06"),
):
    lean = round((z - 5.05) * 0.25 / 20.2, 3)
    P.place(
        part,
        id,
        -0.25 + lean if side < 0 else 339.75 - lean,
        photo(y, src, None, 0.4),
        photo(z, src, "middle of the tab above the desk", 0.3),
        parent="body",
        face="left" if side < 0 else "right",
        axis=(side * 0.99993, 0, 0.0122),
        note="the point is the middle of the tab on the face of the wall",
    )
for n, (x, y) in enumerate(((5.75, 10.5), (333.75, 10.5), (5.75, 87.7), (333.75, 87.7)), 1):
    P.place("foot_collar", f"foot_collar_{n}", *low(x, y), same(0.85, "OUT", 0.3), parent="body")
    P.place("foot", f"foot_{n}", *low(x, y), 0, parent="body")
for n, (x, y) in enumerate(SCREWS, 1):
    P.place(
        "case_screw",
        f"case_screw_{n}",
        *low(x, y, 0.8),
        est(7.85, "face of the head, 6 mm up in its hole; see head_below_underside", 4),
        parent="body",
        face="bottom",
    )
for part, x, y in (("label_barcode", 169.6, 28.2), ("label_type", 169.3, 48.95), ("label_qc", 168.65, 63.9)):
    P.place(part, "bottom." + part, *low(x, y, 0.5), photo(1.85, "OUT", "flat underside", 0.3), parent="body", face="bottom")
BOARD = 9.0
P.place("main_board", "board", *mid, est(BOARD, "lower face; it lies soft behind the base, some mm above it", 3), parent="body")
for n, (x, y) in enumerate(LEDS, 1):
    P.place(
        "base_led",
        f"base.led_{n}",
        *low(x, y, 1.2),
        est(BOARD, "on the lower face of the board", 3),
        parent="board",
        face="bottom",
    )
for n, (x, y) in enumerate(
    ((87.8, 60.0), (46.3, 75.2), (120.0, 28.2), (142.9, 59.0), (196.8, 59.0), (219.9, 28.3), (254.3, 60.0), (293.1, 74.8)), 1
):
    P.place(
        "board_screw",
        f"base.board_screw_{n}",
        *low(x, y, 1.2),
        est(BOARD, "on the lower face of the board", 3),
        parent="board",
        face="bottom",
    )
for k, x, sx, sy in (("deck_left", 54.4, 59.5, 24.7), ("deck_right", 285.1, 285.3, 24.7)):
    P.place(
        "jog_shaft",
        f"{k}.jog_shaft",
        *at(x, JOG_Y, 0.8, "UND", "in line with the jog above it; seen at 55.3 and 284.4"),
        est(6.8, "lower end, seen a little sharper than the board", 3),
        parent="body",
    )
    P.place(
        "touch_spring",
        f"{k}.touch_spring",
        *low(sx, sy, 1.5),
        est(6, "not visible from the side", 3),
        rot=180 if k == "deck_left" else 0,
        parent="body",
    )
DARK = est(18.65, "the black begins 1.6 below the top face; how deep the fader goes is not visible", 3)


def put_key(id, group, what, **kw):
    part, x, y = KEYS[id]
    P.put(part, id, at(x, y), group, what, cap=dict(w=KEY_SIZE[part][2], d=KEY_SIZE[part][3]), **kw)


# ---- decks -----------------------------------------------------------------------------------------------------------------
for k, name, jog, slot, _, _, cap_y, turn, turn_print, first, zero in DECKS:
    P.place("jog_collar", f"{k}.jog_collar", *at(jog, JOG_Y), H, parent="cover")
    P.put(
        "jog_rim",
        f"{k}.jog",
        at(jog, JOG_Y, 0.3, ALL, "white rings 41.3, collar 40.95: mean"),
        k,
        f"Jog wheel, {name}",
        manual_ref="5",
        rot_deg=turn,
    )
    P.place(
        "jog_disc",
        f"{k}.jog_disc",
        *at(jog, JOG_Y, 0.3, ALL),
        H + same(9.2, "B13+B04", 0.2, "lies on the lip of the rim"),
        parent=f"{k}.jog",
    )
    P.place("fader_body", f"{k}.tempo_body", *at(slot, 35.275, 0.3, "B13+B04+B06", "middle of the slot"), DARK, parent="cover")
    P.put(
        "tempo_cap",
        f"{k}.tempo",
        at(slot, cap_y, 0.3, "B00", f"as on photo B00; the zero mark is y {zero}"),
        k,
        f"Tempo fader, {name}",
        manual_ref="4",
        slot=dict(x=slot, **TEMPO_SLOT),
        marks=dict(count=11, pitch_mm=3.68, y_first=first, y_zero=zero),
    )
    put_key(f"{k}.sync", k, f"SYNC, with SHIFT OFF, {name}", cap_text="SYNC", sublabel="OFF", manual_ref="3")
    put_key(f"{k}.cue", k, f"CUE, with SHIFT back to the start, {name}", cap_text="CUE", sublabel="|◄", manual_ref="2")
    put_key(
        f"{k}.play", k, f"Play / pause, with SHIFT STUTTER, {name}", cap_icon="play_pause", sublabel="STUTTER", manual_ref="1"
    )
    put_key(f"{k}.mode_hotcue", k, f"HOT CUE mode, with SHIFT FX, {name}", cap_text="HOT CUE", sublabel="FX", manual_ref="7")
    put_key(f"{k}.mode_loop", k, f"LOOP mode, with SHIFT SAMPLER, {name}", cap_text="LOOP", sublabel="SAMPLER", manual_ref="7")
    for n in "1234":
        put_key(f"{k}.pad_{n}", k, f"Pad {n}, {name}", corner_text=n, manual_ref="8")
# ---- mixer -----------------------------------------------------------------------------------------------------------------
put_key(
    "mixer.phones_1",
    "mixer",
    "Headphones, deck 1; with SHIFT CUE MASTER",
    cap_icon="headphones",
    sublabel="CUE MASTER",
    manual_ref="6",
)
put_key(
    "mixer.phones_2",
    "mixer",
    "Headphones, deck 2; with SHIFT CUE + MIX",
    cap_icon="headphones",
    sublabel="CUE + MIX",
    manual_ref="6",
)
put_key("mixer.vinyl", "mixer", "VINYL mode", cap_text="VINYL", manual_ref="15")
put_key("mixer.shift", "mixer", "SHIFT", cap_text="SHIFT", legend_color=INK, manual_ref="S")
P.put(
    "key_filter",
    "mixer.bass_filter",
    at(*ROUND_KEY),
    "mixer",
    "BASS / FILTER choice for both decks",
    label="BASS / FILTER",
    manual_ref="14",
)
for id, x, y, label, what, ref, turn in KNOBS:
    P.put("knob", f"mixer.{id}", at(x, y, 0.3), "mixer", what, sublabel=label, manual_ref=ref, rot_deg=turn, angle_deg=turn)
P.place("fader_body", "mixer.crossfader_body", *at(CX, 79.6, 0.3, "B04+B00", "middle of the slot"), DARK, rot=90, parent="cover")
P.put(
    "xfader_cap",
    "mixer.crossfader",
    at(182.0, 79.6, 0.3, "B00", "as on photo B00; the middle of its way is x 169.75"),
    "mixer",
    "Crossfader",
    manual_ref="9",
    orientation="horizontal",
    slot=XF_SLOT,
    marks=dict(count=11, pitch_mm=3.715, x_first=151.15),
    cap=dict(
        w=photo(6.9, "B04+B00", "x: along the slot, at the foot", 0.4),
        d=same(18.0, "B04+B00", 0.4, "y: across the slot, at the foot"),
        h=same(14.2, "B04+B00", 0.4, "top above the top face"),
        color="#1f1f22",
        finish="satin black",
        **LINE,
    ),
)
P.put(
    "usb_mini",
    "left.usb",
    (photo(USB_Y, "B05", "middle of the shell", 0.3), photo(USB_Z, "B05", "middle of the shell above the desk", 0.3)),
    "left",
    "Mini-USB: sound, control and power",
    face="left",
    label=None,
)
P.put(
    "jack_35",
    "left.master_out",
    (photo(JACK_Y, "B05+OUT", "middle of the jack", 0.3), photo(JACK_Z, "B05+OUT", "middle of the jack above the desk", 0.3)),
    "left",
    "Master out for speakers, 3.5 mm stereo",
    face="left",
    manual_ref="M",
    label=None,
)
P.put(
    "jack_35",
    "right.headphones",
    (photo(JACK_Y, "B06", "middle of the jack; read 71.1", 0.4), photo(JACK_Z, "B06", "middle of the jack above the desk", 0.3)),
    "right",
    "Headphones, 3.5 mm stereo",
    face="right",
    manual_ref="H",
    label=None,
)

# ---- box contents, laid to the right of the unit as on photo B03 ---------------------------------------------------------------
loose = dict(parent="accessories", shown=False)
desk = lambda x, y: (est(x, "any place on the desk", 20), est(y, "any place on the desk", 20))
P.place("usb_cord", "box.usb_cord", *desk(440, 70), 0, note="the middle of the coil", **loose)
P.place("usb_mini_plug", "box.usb_mini_plug", *desk(353, 56), 0, rot=180, **loose)
P.place("usb_a_plug", "box.usb_a_plug", *desk(447, 104), 0, **loose)

# ==== 7. PRINTING ===========================================================================================================
# Boxes are the bounds of the ink: x0, y0, x1, y1 in mm on the top face (+-0.15): middle value of up to seven photos of two units, laid flat with the solved cameras.
# level = height above the top face: 0.01 on the cover, 1.9 on the keys, 9.6 on the jog discs.
S = "B00+B04+B13+D9F"
FACE, KEY_TOP = 0.01, 1.9


def say(text, x0, y0, x1, y1, color=WHITE, level=FACE, **k):
    P.print(
        "printed_text",
        [round(v, 2) for v in (x0, y0, x1, y1)],
        S,
        text=text,
        size_mm=round(y1 - y0, 2),
        text_size=round((y1 - y0) / 0.716, 2),
        color=color,
        text_color=color,
        level=level,
        **k,
    )


fill = lambda x0, y0, x1, y1, color=WHITE, r=0.1, level=FACE, **k: P.print(
    "printed_fill", [round(v, 2) for v in (x0, y0, x1, y1)], S, color=color, corner_r=r, level=level, **k
)


def plus(x, y, size, wide, what):
    """a plus sign out of two bars; the printed one is bolder than any font"""
    fill(x - size / 2, y - wide / 2, x + size / 2, y + wide / 2, r=0.05, what=what)
    fill(x - wide / 2, y - size / 2, x + wide / 2, y + size / 2, r=0.05, what=what)


bar = lambda x0, y0, x1, y1, **k: P.print(
    "printed_line", [round(v, 2) for v in (x0, y0, x1, y1)], S, color=WHITE, level=FACE, **k
)


def strokes(points, wide, color=WHITE, level=FACE, **k):
    """a line through the points, or a small solid shape when the points run round it"""
    xs, ys = [a for a, _ in points], [b for _, b in points]
    P.print(
        "printed_lines",
        [round(min(xs) - wide / 2, 2), round(min(ys) - wide / 2, 2), round(max(xs) + wide / 2, 2), round(max(ys) + wide / 2, 2)],
        S,
        points=[[round(a, 2), round(b, 2)] for a, b in points],
        line_mm=wide,
        color=color,
        level=level,
        **k,
    )


def arc(centre, r_outer, wide, *spans, rect=None, color=WHITE, level=FACE, **k):
    """parts of a ring; degrees clockwise from the rear"""
    P.print(
        "printed_arc",
        rect or [round(v, 2) for v in (centre[0] - r_outer, centre[1] - r_outer, centre[0] + r_outer, centre[1] + r_outer)],
        S,
        centre=[round(v, 2) for v in centre],
        arcs=[dict(a0=a, a1=b) for a, b in spans],
        r_outer=r_outer,
        w_centre=wide,
        w_ends=wide,
        color=color,
        level=level,
        **k,
    )


def turned_word(text, x, y, long, high, turn, **k):
    """a straight word turned about its middle: letters on a circle of 300 mm radius"""
    a, r = math.radians(turn), 300
    half = math.degrees(long / 2 / r)
    P.print(
        "printed_arc_text",
        [round(v, 2) for v in (x - long / 2, y - high / 2, x + long / 2, y + high / 2)],
        S,
        text=text,
        centre=[round(x + r * math.sin(a), 2), round(y - r * math.cos(a), 2)],
        r_mm=round(r + high / 2, 2),
        from_deg=round(180 + turn + half, 3),
        to_deg=round(180 + turn - half, 3),
        reads="from outside",
        size_mm=high,
        text_size=round(high / 0.716, 2),
        color=WHITE,
        level=FACE,
        rot_deg=turn,
        note="a straight word, turned about its middle; the box is the word before it is turned",
        **k,
    )


for w in (
    ("USB", 2.86, 5.42, 7.08, 7.14),
    ("0", 1.94, 34.17, 3.21, 36.12),
    ("TEMPO", 8.67, 62.38, 19.97, 64.92),
    ("0", 336.2, 34.08, 337.46, 36.0),
    ("TEMPO", 319.37, 62.28, 330.74, 64.75),
    ("1", 78.5, 8.5, 81.17, 14.3),
    ("2", 256.35, 8.5, 260.35, 14.58),
    ("MASTER", 2.6, 70.44, 11.15, 72.1),
    ("MASTER", 119.9, 27.2, 130.72, 29.23),
    ("HEADPHONES", 205.0, 26.95, 223.25, 29.03),
    ("VOLUME", 149.43, 37.2, 160.4, 39.14),
    ("VOLUME", 178.95, 37.1, 189.94, 39.04),
    ("BASS / FILTER", 145.92, 62.12, 164.08, 64.17),
    ("BASS / FILTER", 175.55, 62.02, 193.7, 64.1),
    ("BASS / FILTER", 160.56, 2.27, 178.72, 4.32),
):
    say(*w)
for x, y in ((3.4, 12.02), (336.14, 12.08)):
    fill(x - 1.35, y - 0.4, x + 1.35, y + 0.4, what="minus sign of the tempo scale")
for x, y in ((3.14, 57.29), (336.31, 57.25)):
    plus(x, y, 2.7, 0.8, "plus sign of the tempo scale")
bar(2.75, 7.75, 7.0, 8.0, note="line from USB to the port in the left end")
strokes([[2.85, 7.87], [1.75, 9.9]], 0.25, note="the same line, down to its arrow head")
strokes([[1.4, 10.55], [1.2, 9.6], [2.1, 10.1], [1.4, 10.55]], 0.2, note="arrow head, solid")
bar(1.6, 69.52, 11.2, 69.76, note="arrow to the master jack in the left end")
strokes([[1.15, 69.63], [1.95, 69.27], [1.95, 69.99], [1.15, 69.63]], 0.15, note="arrow head, solid")
bar(333.85, 70.38, 338.0, 70.64, note="arrow to the headphone jack in the right end")
strokes([[338.5, 70.51], [337.7, 70.1], [337.7, 70.92], [338.5, 70.51]], 0.15, note="arrow head, solid")
arc((335.4, 73.2), 1.62, 0.36, (-112, 112), note="band of the headphones sign")
for s in (-1, 1):
    strokes(
        [[335.4 + s * a, 73.2 + b] for a, b in ((1.5, 0.45), (0.95, 0.5), (0.95, 1.75), (1.2, 1.8), (1.55, 1.1), (1.5, 0.45))],
        0.25,
        note="ear pad of the headphones sign, a solid shape",
    )
# white strips with dark words: the second use of the key above them, with SHIFT
STRIP, DARK_WORD = "#f4f4f6", "#3a3a40"
for text, x0, y0, x1, y1, a, b, c, d in (
    ("CUE MASTER", 93.6, 15.72, 110.6, 18.28, 94.15, 16.36, 110.0, 17.9),
    ("CUE + MIX", 228.5, 15.5, 245.65, 18.17, 231.05, 16.2, 243.0, 17.72),
    ("FX", 92.6, 43.1, 109.75, 45.68, 99.85, 43.76, 102.5, 45.22),
    ("FX", 205.7, 42.97, 222.7, 45.44, 212.8, 43.66, 215.4, 45.05),
    ("SAMPLER", 116.7, 43.1, 133.85, 45.72, 119.55, 43.74, 131.05, 45.26),
    ("SAMPLER", 229.45, 42.95, 246.75, 45.44, 232.5, 43.54, 244.0, 45.08),
    ("OFF", 10.75, 93.5, 29.65, 96.25, 18.2, 94.18, 22.95, 95.72),
    ("OFF", 262.0, 93.62, 281.2, 96.38, 269.1, 94.3, 273.7, 95.85),
    ("STUTTER", 58.5, 93.65, 77.7, 96.4, 62.6, 94.22, 74.0, 95.92),
    ("STUTTER", 309.8, 93.4, 328.9, 96.13, 313.55, 94.0, 324.85, 95.7),
):
    fill(x0, y0, x1, y1, STRIP, r=0.3, what="white strip")
    say(text, a, b, c, d, DARK_WORD, on_strip=True)
for x0, y0, x1, y1, u, v in ((34.6, 93.58, 53.55, 96.32, 42.95, 94.15), (285.9, 93.5, 305.15, 96.27, 294.3, 94.0)):
    fill(x0, y0, x1, y1, STRIP, r=0.3, what="white strip under CUE")
    fill(u, v, u + 0.32, v + 1.65, DARK_WORD, 0.05, what='bar of the sign "to the start of the track", with SHIFT')
    say("◄", u + 0.6, v, u + 2.3, v + 1.65, DARK_WORD, on_strip=True, note="triangle of that sign")
# knob scales: ring, ends with a dot, seven marks 35 degrees apart
for id, (x, y) in SCALE.items():
    around = lambda r: [round(x - r, 2), round(y - r, 2), round(x + r, 2), round(y + r, 2)]
    marks = lambda r, dots, dia, dashes, end, note: P.print(
        "printed_dots",
        around(max(end, r + dia / 2)),
        S,
        centre=[x, y],
        r_mm=r,
        dot_mm=dia,
        angles_deg=dots,
        end_dashes=dict(angles_deg=dashes, r0=9.3, r1=end, w=0.33),
        color=WHITE,
        level=FACE,
        knob=f"mixer.{id}",
        note=note,
    )
    arc((x, y), 9.5, 0.4, (-140, 140), knob=f"mixer.{id}", note="angles run clockwise from the rear; middle line 9.30")
    marks(11.0, [], 0.33, [-105, -70, -35, 35, 70, 105], 11.0, "short marks")
    marks(11.3, [-140, 140], 1.2, [-140, 140], 11.3, "end marks with a dot")
    marks(10.78, [0], 0.75, [0], 10.78, "middle mark with a smaller dot")
    fill(x - 11.1, y + 9.1, x - 10.35, y + 9.55, what="minus")
    plus(x + 10.38, y + 9.09, 1.3, 0.45, "plus")
bar(169.52, 14.8, 169.86, 52.1, note="line from the round key down to the two BASS / FILTER knobs")
bar(164.35, 51.75, 175.15, 52.08, note="branch between the two scales")
# tempo scales (11 marks; the ends and the zero are longer), crossfader scale (11 marks; the ends and the middle are longer)
for y0, left, left_long, right, right_long in (
    (17.0, (5.3, 12.5), (3.95, 12.6), (16.45, 23.75), (16.45, 23.75)),
    (16.7, (315.75, 323.0), (315.75, 323.0), (327.1, 334.1), (327.1, 335.6)),
):
    for i in range(11):
        y, long = y0 + 3.675 * i, i in (0, 5, 10)
        for a, b in ((left_long if long else left), (right_long if long else right)):
            t = 0.22 if long else 0.17
            bar(a, y - t, b, y + t)
for i in range(11):
    x, long = 151.15 + 3.715 * i, i in (0, 5, 10)
    t = 0.22 if long else 0.16
    bar(x - t, 68.8 if long else 70.6, x + t, 77.85)
    bar(x - t, 82.0, x + t, 88.6)
# arrows and words in front of the jogs, and the two deck numbers with their sound waves
for jog, fwd, rev in ((54.4, (38.5, 72.2), (71.6, 71.55)), (285.1, (268.5, 71.7), (301.6, 71.95))):
    ray = lambda a, r: [jog + r * math.sin(math.radians(a)), JOG_Y - r * math.cos(math.radians(a))]
    for a0, a1, tip, s in ((200, 217.5, 217.5, 1), (140, 158, 140, -1)):
        q = [ray(a, r) for a in (a0, a1) for r in (32.6, 32.9)]
        arc(
            (jog, JOG_Y),
            32.9,
            0.3,
            (a0, a1),
            rect=[round(f(v[i] for v in q), 2) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1))],
            note="turning direction; angles run clockwise from the rear",
        )
        q = [ray(tip + s * 1.3, 32.7), ray(tip - s * 0.15, 32.3), ray(tip - s * 0.15, 33.1)]
        strokes(q + q[:1], 0.3, note="arrow head")
    turned_word("FWD +", *fwd, 7.7, 1.95, 31)
    turned_word("REV -", *rev, 6.8, 1.95, -30)
for x, digit in ((80.15, "1"), (258.4, "2")):
    around = [round(x - 6.6, 2), 4.2, round(x + 7.25, 2), 18.7]
    arc((x, 11.45), 4.95, 0.3, (31, 149), (-149, -31), rect=around, note=f"round bracket on both sides of the {digit}")
    for r, a0, a1 in ((6.35, 46, 89), (7.05, 71, 108), (6.4, -58, -44)):
        arc((x, 11.45), r + 0.15, 0.3, (a0, a1), rect=around, note="sound wave beside the deck number")
P.brand([22.95, 2.2, 41.3, 10.6], S, "maker logo with its R sign, behind the left jog, white")
P.brand([297.2, 4.6, 318.1, 9.8], "B06+B04+D9F", "logo of the partner app, behind the right jog, white")
P.brand([136.3, 2.35, 156.35, 8.2], S, "model name on two lines in plain bold capitals, white")
P.brand([42.5, 9.0, 70.0, 21.7], "B04+FRONT", "maker logo, white", face="front")
P.brand([271.8, 11.2, 302.3, 19.1], "B04+FRONT", "logo of the partner app, white", face="front")


def on_key(id, text, w, h, dx=0.0, dy=0.0, **k):
    """a word on a key, w x h, its middle dx, dy beside the middle of the key; lit it has the colour of the light, off it is grey"""
    part, x, y = KEYS[id]
    say(
        text,
        x + dx - w / 2,
        y + dy - h / 2,
        x + dx + w / 2,
        y + dy + h / 2,
        LETTER[part],
        KEY_TOP,
        off_color=INK if part == "key_shift" else "#6b7078",
        on=id,
        **k,
    )


for k in ("deck_left", "deck_right"):
    on_key(f"{k}.sync", "SYNC", 11.0, 3.0)
    on_key(f"{k}.cue", "CUE", 8.1, 3.0, dy=0.1)
    _, x, y = KEYS[f"{k}.play"]
    lit = dict(color=LETTER["key_play"], level=KEY_TOP, off_color="#6b7078", on=f"{k}.play")
    on_key(f"{k}.play", "►", 2.4, 2.6, dx=-3.55, note="triangle of the play / pause sign")
    strokes([[x + 0.35, y - 1.6], [x - 0.8, y + 1.6]], 0.3, **lit, note="slash of the play / pause sign")
    for u in (1.95, 3.9):
        fill(x + u, y - 1.4, x + u + 0.95, y + 1.4, r=0.05, **lit, what="bar of the play / pause sign")
    on_key(f"{k}.mode_hotcue", "HOT CUE", 14.3, 2.5)
    on_key(f"{k}.mode_loop", "LOOP", 8.85, 2.45)
    for n in "1234":
        on_key(f"{k}.pad_{n}", n, 1.47 if n == "1" else 2.5, 4.1, dx=-6.64 if n == "1" else -6.55, dy=-5.3)
for id in ("mixer.phones_1", "mixer.phones_2"):
    part, x, y = KEYS[id]
    lit = dict(color=LETTER[part], level=KEY_TOP, off_color="#6b7078", on=id)
    arc((x, y - 0.45), 1.95, 0.35, (-105, 105), **lit, note="band of the headphones sign")
    for s in (-1, 1):
        strokes(
            [[x + s * a, y + b] for a, b in ((1.72, 0.6), (1.24, 0.68), (1.24, 2.0), (1.5, 2.0), (1.8, 1.2), (1.72, 0.6))],
            0.5,
            **lit,
            note="ear pad of the headphones sign, a solid shape",
        )
on_key("mixer.vinyl", "VINYL", 9.2, 2.5)
on_key("mixer.shift", "SHIFT", 9.0, 2.45)
RINGS = "B13+B04+B09+B00"
for k, _, jog, *_, turn_print, _, _ in DECKS:
    box = lambda r: [round(v, 2) for v in (jog - r, JOG_Y - r, jog + r, JOG_Y + r)]
    for r, wide, what in (
        (22.85, 1.38, "white ring along the edge of the disc"),
        (9.7, 4.1, "white ring in the middle of the disc"),
    ):
        P.print(
            "printed_arc",
            box(r),
            RINGS,
            centre=[jog, JOG_Y],
            arcs=[dict(a0=0, a1=180), dict(a0=180, a1=360)],
            r_outer=r,
            w_centre=wide,
            w_ends=wide,
            color=WHITE,
            level=9.6,
            note=what,
        )
    tip, a, b = (
        [round(c + s * r * f(math.radians(turn_print + t)), 2) for c, s, f in ((jog, 1, math.sin), (JOG_Y, -1, math.cos))]
        for t, r in ((0, 8.6), (-15.5, 5.6), (15.5, 5.6))
    )
    inner = [round(c + s * 5.2 * f(math.radians(turn_print)), 2) for c, s, f in ((jog, 1, math.sin), (JOG_Y, -1, math.cos))]
    L = [tip, a, inner, b]
    P.print(
        "printed_icon",
        [min(q[0] for q in L), min(q[1] for q in L), max(q[0] for q in L), max(q[1] for q in L)],
        RINGS,
        icon="pointed notch",
        outline=L,
        color="#2b2b2e",
        level=9.61,
        note="black pointed notch cut into the middle ring from the inside, filled; its tip is 8.6 from the centre",
    )

# ==== 8. PROOF AND WORDS ====================================================================================================
P.flat_file(
    "FLAT",
    "work/flat.json",
    note="The picture is taken from close by, so tall pieces near the ends lean outward in it. It shows an early sample: TEMPO, the deck numbers and the words FX and SAMPLER stand a little differently, and the caps of the tempo faders and the crossfader stand elsewhere on their way.",
)
NOTE = "printed marks of the top face matched in eight photos of one unit and solved together; the figures here are for a plain camera without lens bend. For the test the camera was solved again without a fifth of the marks"
for k in CAMERAS:
    P.camera_file(
        k,
        f"work/cam-{k}.json",
        note={
            "D9F": "another real unit, never used for a place: this is the independent test. With the bend of the phone lens solved too, its marks fall within 0.15 mm in x and 0.12 mm in y (median)",
            "DJK": "maker picture of an early sample; test only",
            "TDR": "maker picture of an early sample; test only",
        }.get(k, NOTE),
    )

P.extra = dict(
    print_tolerance_mm=0.15,
    lettering=dict(
        src="B13",
        note="plain grotesque like Helvetica or Arial. SYNC, CUE, VINYL, SHIFT: regular to medium, strokes 0.40 mm at 2.5 to 3.0 high. HOT CUE: bold when lit. Pad numbers: narrow technical digits, strokes 0.40 at 4.1 high. Words on the cover: bold, strokes 0.45 to 0.55 at 2.05 high. Words on the white strips: thin, strokes 0.2 at 1.5 high, dark grey",
    ),
    pose=dict(
        note="how the pieces stand on photo B00; use it to compare a render with it. On B04 the tempo caps stand at y 38.0 and 36.5 and the crossfader at x 150.95; on B13 the left tempo cap at y 29.5",
        tempo_left_y=39.7,
        tempo_right_y=46.1,
        tempo_zero_y=[35.4, 35.1],
        crossfader_x=182.0,
        knobs_deg_clockwise_from_rear={f"mixer.{i}": t for i, *_, t in KNOBS},
        jogs_deg_clockwise_from_rear=dict(
            note="place of the first blade tip; they repeat every 27.7 degrees. The notch in the white print stands at any angle to it",
            deck_left_blades=1.05,
            deck_left_notch=197.0,
            deck_right_blades=13.7,
            deck_right_notch=90.7,
        ),
    ),
    lights=dict(
        note="colours read off the photos of the real unit (rim of the key, letter); the camera shows the blue keys more violet than the maker pictures do (#1fa8ff there)",
        **{k: [LIT[k], LETTER[k]] for k in LIT},
        key_filter="white",
        key_shift="no picture shows it lit",
        base="any RGB colour, see bottom_case",
    ),
    variants=[
        dict(name="sold unit", note="measured here on photos of four real units", words="white strips with dark words"),
        dict(
            name="early sample on the maker pictures",
            src="FLAT",
            note="same shapes; -FX and -SAMPLER printed white on black without strips, base clear like glass",
            words="some words up to 1.5 mm elsewhere",
        ),
    ],
)
P.gaps = [
    "No CAD file, dimension sheet or line drawing is public. The maker site, its support site and the quick start guides ask for a bot check and were left alone. The product sheet gives the outer size, the weight, the sockets and the light modes only.",
    "Published height 49 mm: nothing on the unit is that high. The white ribs of the knobs are the highest points, 44.25 mm above the desk. The sister unit Mix has the same published height and the same measured one. The measured heights are used.",
    'The case, keys, knobs, jogs and tempo caps come from the same mould as the DJControl Mix. Sizes marked "same mould" were first fitted on photos of the Mix, then laid over eight photos of the Starlight and kept because they fit within about 0.3 mm. They were not fitted again from nothing.',
    "Rear: only seen on a maker picture at a low angle and as an edge on photos: plain, no socket, no print.",
    "Underside: one photo of a used unit, straightened with the edges of the case. Pieces deeper in the case (screws, lights, shafts, board) look 1 to 2 % nearer to the middle; their places are good to about 1 mm, their depth is an estimate.",
    "Inside: no picture with the case open, no teardown, exploded view or parts list was found. Board, lights, shafts and springs are described as they show through the frosted base.",
    "Not visible anywhere: thickness of the base and its ribs, depth of the screw holes, key switches and their travel, the faders under their slots, shafts of the knobs.",
    "The jog wheels: the bonedo text says 65 mm across; the photos give 55.5 mm for the wheel and 60.4 mm for its raised collar. The measured sizes are used.",
    "The scales of the six knobs are printed 0.45 mm nearer to the player than the knobs stand; on the Mix they are centred. Measured on one unit, seen on a second.",
    "The wheel and its white rings: ring centre y 41.3, collar 40.95; the packet takes 41.1 for both.",
    "Colours come from photos with flash and from maker pictures; no colour chart was in any of them.",
    "USB cable: length not stated anywhere; about 850 mm was estimated from its coil. The leaflets and the box are not modelled.",
    "The bar code and serial number on the photographed unit were left out on purpose.",
    "SHIFT key: no picture shows whether it lights up.",
]
P.brief = dict(
    summary="A flat black bar of a controller, 340 x 100 mm, on a clear plastic base that glows in any colour: two small faceted glossy jog wheels with white rings, eight pads, six black knobs with white ribs, three black fader caps with white lines, black printed keys with glowing edges. Mini-USB port and speaker jack at the left end, headphone jack at the right end, nothing at the rear.",
    start_from="The dossier hercules-djcontrol-mix has the same case, keys, knobs, jogs and tempo caps: build both from one set of pieces. Different here: colours, clear lit base with its tabs, two jacks, mini-USB in place of USB-C, a narrower crossfader cap, the jog print, LOOP in place of SAMPLER, all printing.",
    new_shapes=[
        "Clear base: thin tray with ribs, screw posts, frosted underside, three tabs that reach up into the end walls; four RGB lights shine down into it from the board.",
        "Jack that stands half in the clear tab and half in the black wall.",
        "Case with a front edge that steps back 2.85 mm in two soft S curves.",
        "Jog wheel with 13 flat facets that wind round the slope like a slow screw.",
        "White ring with a pointed notch on the jog disc.",
        'USB cable (extra, parent "accessories", shown = false).',
    ],
)
P.play = [
    "Tempo fader: speed of the track; the middle mark 0 is the original speed.",
    "Jog wheel: with VINYL on, the top scratches and stops the track, the ring bends the speed; with VINYL off, both bend the speed. With SHIFT: fast search.",
    "SYNC: matches the tempo and beat of both tracks; with SHIFT (OFF) the original tempo comes back.",
    "CUE: sets the cue point when paused, jumps back to it when playing; with SHIFT it returns to the start of the track.",
    "Play / pause; with SHIFT (STUTTER) it starts again from the last position.",
    "SHIFT: second use of the other keys (dark words on the white strips).",
    "Headphones 1 and 2: listen to that deck; with SHIFT CUE MASTER (deck 1) and CUE + MIX (deck 2).",
    "VINYL: scratch mode of the jogs on or off.",
    "MASTER and HEADPHONES knobs: main and headphones volume, work in the unit itself. VOLUME knobs: volume of each deck.",
    "BASS / FILTER knobs: bass, or filter when the round key is lit.",
    "Round key: chooses bass or filter for both decks.",
    "HOT CUE, LOOP: what the pads do; with SHIFT FX and SAMPLER.",
    "Pads: hot cues, loops, effects, samples.",
    "Crossfader: blends deck 1 and deck 2.",
    "Base light: follows the beat, the volume, the colours of the track or of the next cue point (five programs, chosen in the software).",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
